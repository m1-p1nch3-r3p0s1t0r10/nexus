"use client";
import Link from "next/link";
import { useMemo, useState } from "react";
import { usePathname } from "next/navigation";
import { signOut, useSession } from "next-auth/react";
import { BookOpen, ChevronDown, FileText, Menu, Search, X, LogOut } from "lucide-react";
import type { DocItem } from "@/lib/docs";

export default function DocsShell({ docs, children }: { docs: DocItem[]; children: React.ReactNode }) {
  const pathname = usePathname();
  const { data: session, status } = useSession();
  const [query, setQuery] = useState("");
  const [mobileOpen, setMobileOpen] = useState(false);
  const groups = useMemo(() => {
    const q = query.trim().toLocaleLowerCase("es");
    return docs.filter(doc => !q || `${doc.title} ${doc.categoryLabel} ${doc.description} ${doc.slug}`.toLocaleLowerCase("es").includes(q))
      .reduce<Record<string, DocItem[]>>((acc, doc) => { (acc[doc.categoryLabel] ||= []).push(doc); return acc; }, {});
  }, [docs, query]);
  const sidebar = <aside className="sidebar">
    <Link href="/" className="brand" onClick={() => setMobileOpen(false)}><span className="brand-mark">N</span><span><strong>NEXUS AI</strong><small>PROJECT KNOWLEDGE BASE</small></span></Link>
    <div className="search-wrap"><Search size={16}/><input value={query} onChange={e => setQuery(e.target.value)} placeholder="Buscar documentación..." aria-label="Buscar documentación"/><kbd>/</kbd></div>
    <div className="nav-caption">DOCUMENTACIÓN</div><nav className="doc-nav">
      <Link href="/" className={`nav-home ${pathname === "/" ? "active" : ""}`} onClick={() => setMobileOpen(false)}><BookOpen size={16}/> Visión general</Link>
      {Object.entries(groups).map(([category, items]) => <section className="nav-group" key={category}>
        <div className="nav-group-title"><ChevronDown size={13}/>{category}<span>{items.length}</span></div>
        {items.map(doc => <Link key={doc.slug} href={`/docs/${doc.slug}`} className={`nav-link ${pathname === `/docs/${doc.slug}` ? "active" : ""}`} onClick={() => setMobileOpen(false)} title={doc.title}><FileText size={14}/><span>{doc.title}</span></Link>)}
      </section>)}
      {Object.keys(groups).length === 0 && <p className="empty-search">No hay documentos que coincidan.</p>}
    </nav><div className="sidebar-footer"><span className="status-dot"/> Documentación del proyecto<small>Monorepo · FastAPI · PostgreSQL</small></div>
  </aside>;
  return <div className="app-shell"><div className="mobile-topbar"><Link href="/" className="mobile-brand"><span className="brand-mark">N</span><strong>NEXUS AI</strong></Link><button className="icon-button" onClick={() => setMobileOpen(!mobileOpen)} aria-label="Abrir menú">{mobileOpen ? <X size={20}/> : <Menu size={20}/>}</button></div>
    {sidebar}{mobileOpen && <div className="mobile-overlay" onClick={() => setMobileOpen(false)}/>}<main className="main-area"><header className="topbar"><div className="crumb"><span>Knowledge Base</span><span className="crumb-slash">/</span><span>Proyecto NEXUS AI</span></div><div className="topbar-right"><span className="topbar-pill"><span className="status-dot"/> PROJECT DOCS</span>{status === "authenticated" && <div className="session-controls"><span title={session.user?.githubLogin}>{session.user?.name || session.user?.githubLogin || "GitHub user"}</span><button className="logout-button" onClick={() => signOut({ redirectTo: "/login" })} aria-label="Cerrar sesión"><LogOut size={14}/> Salir</button></div>}</div></header><div className="content-area">{children}</div><footer className="page-footer"><span>NEXUS AI · Documentación técnica</span><span>Diseñado para evolucionar con el proyecto</span></footer></main></div>;
}
