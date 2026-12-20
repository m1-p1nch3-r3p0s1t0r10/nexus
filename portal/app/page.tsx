import Link from "next/link";
import { ArrowRight, BookOpen, Boxes, ShieldCheck, Workflow } from "lucide-react";
import DocsShell from "@/components/DocsShell";
import { getAllDocs } from "@/lib/docs";

const highlights = [
  { title: "Arquitectura modular", description: "Kernel, planos de control, ejecución e inteligencia.", icon: Boxes },
  { title: "Orquestación de agentes", description: "Misiones, tareas, capacidades y contratos verificables.", icon: Workflow },
  { title: "Gobernanza y seguridad", description: "Permisos explícitos, políticas, aprobaciones y auditoría.", icon: ShieldCheck }
];
export default function Home() {
  const docs = getAllDocs();
  const featured = ["PROJECT-CHARTER", "architecture/SYSTEM-ARCHITECTURE", "agents/AGENT-SYSTEM", "delivery/ROADMAP", "governance/SECURITY-AND-POLICIES", "memory/MEMORY-ARCHITECTURE"];
  const selected = featured.map(slug => docs.find(doc => doc.slug === slug)).filter((doc): doc is NonNullable<typeof doc> => Boolean(doc));
  return <DocsShell docs={docs}>
    <section className="hero">
      <div className="eyebrow"><span className="status-dot"/> AGENT OPERATING SYSTEM</div>
      <h1>Construyendo una nueva forma de <em>coordinar inteligencia.</em></h1>
      <p>NEXUS AI convierte objetivos en misiones, tareas y ejecuciones trazables, coordinando agentes especializados bajo contratos, memoria y políticas de seguridad.</p>
      <div className="hero-actions"><Link href={selected[0] ? `/docs/${selected[0].slug}` : "#documentacion"} className="primary-link"><BookOpen size={16}/> Explorar documentación <ArrowRight size={15}/></Link><span className="hero-meta">MONOREPO · FASTAPI · POSTGRESQL</span></div>
    </section>
    <section className="feature-grid">{highlights.map(({title,description,icon:Icon})=><article className="feature-card" key={title}><Icon size={20}/><h2>{title}</h2><p>{description}</p></article>)}</section>
    <section className="section-block" id="documentacion"><div className="section-heading"><div><span className="eyebrow">KNOWLEDGE BASE</span><h2>Documentación del proyecto</h2></div><span className="doc-count">{docs.length} documentos</span></div>
      <div className="doc-card-grid">{selected.map(doc=><Link href={`/docs/${doc.slug}`} className="doc-card" key={doc.slug}><span className="doc-card-category">{doc.categoryLabel}</span><strong>{doc.title}</strong><p>{doc.description}</p><span className="doc-card-link">Leer documento <ArrowRight size={14}/></span></Link>)}</div>
    </section>
    <div className="home-note">La documentación es la fuente de referencia del diseño y las decisiones técnicas de NEXUS AI.</div>
  </DocsShell>;
}