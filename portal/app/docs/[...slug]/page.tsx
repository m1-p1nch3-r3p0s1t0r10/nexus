import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { ArrowLeft, ArrowRight, FileText } from "lucide-react";
import DocsShell from "@/components/DocsShell";
import MarkdownContent from "@/components/MarkdownContent";
import { getAllDocs, getDocBySlug } from "@/lib/docs";
export function generateStaticParams() { return getAllDocs().map(doc => ({ slug: doc.slug.split("/") })); }
export async function generateMetadata({ params }: { params: Promise<{ slug: string[] }> }): Promise<Metadata> {
  const { slug } = await params; const path = slug.join("/");
  const doc = getAllDocs().find(item => item.slug === path); return { title: doc?.title || "Documento" };
}
export default async function DocumentPage({ params }: { params: Promise<{ slug: string[] }> }) {
  const { slug } = await params; const path = slug.join("/");
  const content = getDocBySlug(path); if (!content) notFound();
  const docs = getAllDocs(); const index = docs.findIndex(doc => doc.slug === path);
  const current = docs[index]; const previous = docs[index - 1]; const next = docs[index + 1];
  return <DocsShell docs={docs}><div className="document-topline"><Link href="/" className="back-link"><ArrowLeft size={14}/> Inicio</Link><span>/</span><span>{current.categoryLabel}</span></div>
    <div className="document-header"><div className="document-icon"><FileText size={20}/></div><div><div className="doc-category">{current.categoryLabel}</div><h1>{current.title}</h1><p>{current.description}</p></div></div>
    <div className="document-content"><MarkdownContent content={content}/></div>
    <div className="doc-pagination">{previous ? <Link href={`/docs/${previous.slug}`}><small><ArrowLeft size={12}/> ANTERIOR</small><strong>{previous.title}</strong></Link> : <span/>}{next ? <Link href={`/docs/${next.slug}`} className="next-doc"><small>SIGUIENTE <ArrowRight size={12}/></small><strong>{next.title}</strong></Link> : <span/>}</div>
  </DocsShell>;
}