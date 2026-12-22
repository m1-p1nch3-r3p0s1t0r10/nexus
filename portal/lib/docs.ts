import fs from "node:fs";
import path from "node:path";

const DOCS_ROOT = path.join(process.cwd(), "content", "docs");
export type DocItem = { slug: string; title: string; category: string; categoryLabel: string; description: string };
const CATEGORY_LABELS: Record<string, string> = {
  "": "General",
  agents: "Agentes",
  api: "API",
  architecture: "Arquitectura",
  delivery: "Entrega",
  domain: "Dominio",
  execution: "Ejecución",
  governance: "Gobernanza",
  implementation: "Implementación",
  intelligence: "Inteligencia",
  memory: "Memoria",
  operations: "Operaciones",
  platform: "Plataforma",
  product: "Producto",
  quality: "Calidad",
  reference: "Referencia",
  requirements: "Requisitos",
  templates: "Plantillas"
};
function titleFromFilename(filename: string) {
  return filename.replace(/\.md$/i, "").replace(/[-_]/g, " ").replace(/\b\w/g, c => c.toUpperCase());
}
function collectMarkdown(dir: string, prefix = ""): DocItem[] {
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap(entry => {
    const absolute = path.join(dir, entry.name);
    const relative = prefix ? prefix + "/" + entry.name : entry.name;
    if (entry.isDirectory()) return collectMarkdown(absolute, relative);
    if (!entry.isFile() || !entry.name.endsWith(".md")) return [];
    const slug = relative.replace(/\.md$/i, "");
    const raw = fs.readFileSync(absolute, "utf8");
    const firstHeading = raw.match(/^#\s+(.+)$/m)?.[1]?.trim();
    const description = raw.split(/\r?\n/).find(line => line.trim() && !line.trim().startsWith("#"))
      ?.replace(/[\`*_]/g, "").trim().slice(0, 150) ?? "Documentación del proyecto NEXUS AI.";
    const category = prefix.split("/")[0] || "";
    return [{ slug, title: firstHeading || titleFromFilename(entry.name), category,
      categoryLabel: CATEGORY_LABELS[category] || "Documentación", description }];
  });
}
export function getAllDocs(): DocItem[] {
  return collectMarkdown(DOCS_ROOT).sort((a,b) =>
    a.categoryLabel.localeCompare(b.categoryLabel, "es") || a.title.localeCompare(b.title, "es"));
}
export function getDocBySlug(slug: string) {
  const safeSlug = slug.split("/").filter(Boolean).join(path.sep);
  const fullPath = path.resolve(DOCS_ROOT, safeSlug + ".md");
  if (!fullPath.startsWith(path.resolve(DOCS_ROOT) + path.sep) || !fs.existsSync(fullPath)) return null;
  return fs.readFileSync(fullPath, "utf8");
}