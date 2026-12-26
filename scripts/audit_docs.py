#!/usr/bin/env python3
"""Deterministic local Markdown link, anchor, index and glossary audit."""
from __future__ import annotations

import argparse
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "portal" / "content" / "docs"
INDEX = DOCS / "DOCUMENT-INDEX.md"
CONTROL_REGISTER = DOCS / "governance" / "DOCUMENT-CONTROL-REGISTER.md"
GLOSSARY = DOCS / "GLOSSARY.md"
RENDERER = ROOT / "portal" / "components" / "MarkdownContent.tsx"
MARKDOWN_LINK = re.compile(r"!?(?:\[[^\]]*\])\((?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$", re.M)
CODE_BLOCK = re.compile(r"(^|\n)(`{3,}|~{3,})[\s\S]*?\n\2[^\n]*(?=\n|$)")
INLINE_CODE = re.compile(r"`[^`]*`")
HTML_TAG = re.compile(r"<[^>]+>")
PUNCT = re.compile(r"[^\w\- ]", re.UNICODE)


def clean_markdown(text: str) -> str:
    return INLINE_CODE.sub("", CODE_BLOCK.sub("", text))


def slugify(value: str) -> str:
    value = HTML_TAG.sub("", value).strip().lower()
    value = PUNCT.sub("", value)
    return re.sub(r"\s+", "-", value).strip("-")


def heading_anchors(text: str) -> set[str]:
    anchors: set[str] = set()
    counts: defaultdict[str, int] = defaultdict(int)
    for match in HEADING.finditer(clean_markdown(text)):
        base = slugify(match.group(1))
        count = counts[base]
        counts[base] += 1
        anchors.add(base if count == 0 else f"{base}-{count}")
    # Explicit HTML anchors are also valid targets.
    anchors.update(re.findall(r'<a\s+(?:id|name)="([^"]+)"', text, re.I))
    return anchors


def markdown_files() -> list[Path]:
    excluded = {".git", "node_modules", ".next", ".venv", "venv"}
    return [p for p in ROOT.rglob("*.md") if not any(part in excluded for part in p.parts)]


def resolve_link(source: Path, target: str) -> tuple[Path | None, str]:
    target = unquote(target.strip())
    if not target or target.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
        return None, ""
    path_part, _, fragment = target.partition("#")
    if not path_part:
        return source, fragment
    candidate = (ROOT / path_part.lstrip("/")) if path_part.startswith("/") else (source.parent / path_part)
    candidate = candidate.resolve()
    if candidate.is_dir():
        candidate = candidate / "README.md"
    return candidate, fragment


def check_external_url(url: str) -> tuple[str, str, int | None]:
    request = Request(url, method="HEAD", headers={"User-Agent": "NEXUS-Documentation-Link-Audit/1.0"})
    try:
        with urlopen(request, timeout=12) as response:
            return url, "ok", response.status
    except HTTPError as exc:
        if exc.code in {401, 403, 405, 429} or exc.code >= 500:
            return url, "inconclusive", exc.code
        return url, "broken", exc.code
    except (URLError, TimeoutError, ValueError) as exc:
        return url, "inconclusive", None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-external", action="store_true", help="probe external HTTP links; restricted/rate-limited hosts are reported as inconclusive")
    args = parser.parse_args()
    errors: list[str] = []
    external_urls: set[str] = set()
    files = markdown_files()
    anchors_by_file = {p.resolve(): heading_anchors(p.read_text(encoding="utf-8")) for p in files}

    for source in files:
        content = clean_markdown(source.read_text(encoding="utf-8"))
        for match in MARKDOWN_LINK.finditer(content):
            target = match.group(1) or match.group(2) or ""
            if target.startswith(("http://", "https://")):
                external_urls.add(target)
                continue
            if target.startswith(("mailto:", "tel:", "data:")):
                continue
            dest, fragment = resolve_link(source, target)
            if dest is None:
                continue
            if not dest.is_file():
                errors.append(f"{source.relative_to(ROOT)}: destino inexistente: {target}")
                continue
            if fragment and fragment not in anchors_by_file.get(dest.resolve(), set()):
                errors.append(f"{source.relative_to(ROOT)}: anchor inexistente: {target}")

    docs = {p.resolve() for p in DOCS.rglob("*.md") if p.resolve() != INDEX.resolve()}
    index_text = clean_markdown(INDEX.read_text(encoding="utf-8"))
    indexed: set[Path] = set()
    for match in MARKDOWN_LINK.finditer(index_text):
        target = match.group(1) or match.group(2) or ""
        dest, _ = resolve_link(INDEX, target)
        if dest and dest.is_file():
            indexed.add(dest.resolve())
    for missing in sorted(docs - indexed):
        errors.append(f"DOCUMENT-INDEX.md: documento no indexado: {missing.relative_to(ROOT)}")

    control_text = clean_markdown(CONTROL_REGISTER.read_text(encoding="utf-8"))
    controlled: set[Path] = set()
    for match in MARKDOWN_LINK.finditer(control_text):
        target = match.group(1) or match.group(2) or ""
        dest, _ = resolve_link(CONTROL_REGISTER, target)
        if dest and dest.is_file():
            controlled.add(dest.resolve())
    all_markdown = {path.resolve() for path in files}
    for missing in sorted(all_markdown - controlled):
        errors.append(f"DOCUMENT-CONTROL-REGISTER.md: archivo Markdown sin registro: {missing.relative_to(ROOT)}")

    category_dirs = {
        p.parent.relative_to(DOCS).parts[0]
        for p in DOCS.rglob("*.md")
        if p.parent != DOCS
    }
    docs_source = (ROOT / "portal" / "lib" / "docs.ts").read_text(encoding="utf-8")
    category_block = re.search(r"const CATEGORY_LABELS[^=]*=\s*\{(.*?)\};", docs_source, re.S)
    category_labels = {quoted or bare for quoted, bare in re.findall(r'"([^"]+)"\s*:|([A-Za-z_-]+)\s*:', category_block.group(1))} if category_block else set()
    for category in sorted(category_dirs - category_labels):
        errors.append(f"portal/lib/docs.ts: categoría sin etiqueta de navegación: {category}")

    preview_workflow = (ROOT / ".github" / "workflows" / "vercel-preview-env-sync.yml").read_text(encoding="utf-8")
    required_preview_guards = [
        "github.event_name == 'workflow_dispatch' && github.ref == 'refs/heads/docs/nexus-agent-platform-proposal'",
        "github.event_name == 'pull_request' && github.event.pull_request.head.ref == 'docs/nexus-agent-platform-proposal'",
        'target: ["preview"]',
        "gitBranch: process.env.PREVIEW_BRANCH",
        "PREVIEW_BRANCH: docs/nexus-agent-platform-proposal",
    ]
    for guard in required_preview_guards:
        if guard not in preview_workflow:
            errors.append(f"Preview OAuth workflow: falta guard/configuración requerida: {guard}")
    if 'target: ["production"]' in preview_workflow.lower():
        errors.append("Preview OAuth workflow: no debe escribir en Production")

    glossary = GLOSSARY.read_text(encoding="utf-8")
    headings = [m.group(1).strip() for m in re.finditer(r"^###\s+(.+)$", glossary, re.M)]
    renderer = RENDERER.read_text(encoding="utf-8")
    block = re.search(r"const GLOSSARY_TERMS = \[(.*?)\];", renderer, re.S)
    terms = set(re.findall(r'"([^"]+)"', block.group(1))) if block else set()
    allowed_manual = {"Adapter (adaptador)", "Checkpoint", "Execution Envelope", "Runtime"}
    for heading in headings:
        if heading not in terms and heading not in allowed_manual:
            errors.append(f"MarkdownContent.tsx: término sin autoenlace: {heading}")

    warnings: list[str] = []
    if args.check_external and external_urls:
        with ThreadPoolExecutor(max_workers=6) as pool:
            results = list(pool.map(check_external_url, sorted(external_urls)))
        for url, status, code in results:
            if status == "broken":
                errors.append(f"URL externa rota ({code}): {url}")
            elif status == "inconclusive":
                warnings.append(f"URL externa no verificable automáticamente ({code or 'network'}): {url}")
        print(f"External URLs checked: {len(results)}; reachable: {sum(1 for _, status, _ in results if status == 'ok')}; inconclusive: {len(warnings)}")
    for warning in warnings:
        print(f"WARNING: {warning}")

    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        print(f"\nDocument audit failed: {len(errors)} issue(s) across {len(files)} Markdown files.")
        return 1
    print(f"Documentation audit passed: {len(files)} Markdown files; relative links, anchors, index coverage and glossary terms verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
