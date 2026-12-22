import React from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import rehypeHighlight from "rehype-highlight";

type MarkdownNode = {
  type: string;
  value?: string;
  url?: string;
  children?: MarkdownNode[];
  data?: { hProperties?: Record<string, unknown> };
};

const GLOSSARY_TERMS = [
  "CI/CD", "ISO-8601", "ISO 8601", "I/O", "IA", "OpenAPI",
  "ABAC", "ACL", "ADR", "AI", "API", "CAP", "CI", "CLI",
  "CPU", "CORS", "CRUD", "DAG", "DB", "FR", "GPU", "HTTP",
  "ID", "JSON", "LLM", "MCP", "MVP", "NFR", "OIDC", "OPA",
  "OAuth", "OS", "PR", "RAM", "RBAC", "REST", "RLS", "SDK", "SHA",
  "SLO", "SQL", "STRIDE", "TLS", "TTL", "UI", "URL", "UTC",
  "TS", "UUID", "UTF-8", "VPS", "YAML",
  "CVE", "HMAC", "IaC", "JSON Schema", "JWT", "MIME", "ORM", "PII",
  "RAG", "RPO", "RTO", "SLA", "SLI", "SPI", "SBOM", "SRE", "SSE"
];

const NON_TEXT_NODES = new Set([
  "link", "linkReference", "image", "imageReference",
  "inlineCode", "code", "html", "definition"
]);

function glossarySlug(term: string) {
  return term.toLocaleLowerCase("en").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
}

function splitTextNode(value: string, pattern: RegExp): MarkdownNode[] | null {
  const nodes: MarkdownNode[] = [];
  let cursor = 0;
  pattern.lastIndex = 0;
  let match: RegExpExecArray | null;

  while ((match = pattern.exec(value)) !== null) {
    const start = match.index + match[1].length;
    const term = match[2];
    const end = start + term.length;
    if (start > cursor) nodes.push({ type: "text", value: value.slice(cursor, start) });
    nodes.push({
      type: "link",
      url: `/docs/GLOSSARY#${glossarySlug(term)}`,
      children: [{ type: "text", value: term }]
    });
    cursor = end;
  }

  if (nodes.length === 0) return null;
  if (cursor < value.length) nodes.push({ type: "text", value: value.slice(cursor) });
  return nodes;
}

function remarkGlossary() {
  const alternatives = [...GLOSSARY_TERMS].sort((a, b) => b.length - a.length);
  const pattern = new RegExp(
    "(^|[^\\\\p{L}\\\\p{N}_])(" + alternatives.join("|") + ")(?=$|[^\\\\p{L}\\\\p{N}_])",
    "giu"
  );

  return (tree: MarkdownNode) => {
    const headingCounts = new Map<string, number>();
    const collectText = (node: MarkdownNode): string => {
      if (node.type === "text") return node.value ?? "";
      return (node.children ?? []).map(collectText).join("");
    };
    const visit = (node: MarkdownNode) => {
      if (node.type === "heading") {
        const base = glossarySlug(collectText(node));
        const count = headingCounts.get(base) ?? 0;
        headingCounts.set(base, count + 1);
        node.data = {
          ...node.data,
          hProperties: {
            ...node.data?.hProperties,
            id: count === 0 ? base : base + "-" + count
          }
        };
      }
      if (!node.children || NON_TEXT_NODES.has(node.type)) return;
      const next: MarkdownNode[] = [];
      for (const child of node.children) {
        if (child.type === "text" && typeof child.value === "string") {
          next.push(...(splitTextNode(child.value, pattern) ?? [child]));
        } else {
          visit(child);
          next.push(child);
        }
      }
      node.children = next;
    };
    visit(tree);
  };
}
function textFromReactNode(node: React.ReactNode): string {
  return React.Children.toArray(node).map(child => {
    if (typeof child === "string" || typeof child === "number") return String(child);
    if (React.isValidElement<{ children?: React.ReactNode }>(child)) return textFromReactNode(child.props.children);
    return "";
  }).join("");
}

export default function MarkdownContent({ content }: { content: string }) {
  return (
    <article className="markdown-body">
      <ReactMarkdown remarkPlugins={[remarkGfm, remarkGlossary]} rehypePlugins={[rehypeHighlight]} >
        {content}
      </ReactMarkdown>
    </article>
  );
}
