import Link from "next/link";
import { ArrowRight, Bot, Boxes, Database, GitBranch, ShieldCheck, Workflow } from "lucide-react";
import DocsShell from "@/components/DocsShell";
import { getAllDocs } from "@/lib/docs";

const pillars = [
  { icon: Boxes, title: "Kernel & Control Plane", text: "Autoridad central de estados, contratos, políticas y coordinación." },
  { icon: Bot, title: "Agent Manager", text: "Registro, definición, ciclo de vida y ejecución controlada de agentes." },
  { icon: Workflow, title: "Task Manager", text: "Misiones, tareas, dependencias, planificación y recuperación." },
  { icon: Database, title: "Memory System", text: "PostgreSQL como fuente de verdad, Redis efímero y Qdrant vectorial." },
  { icon: ShieldCheck, title: "Governance", text: "Mínimo privilegio, denegación por defecto y aprobaciones sensibles." },
  { icon: GitBranch, title: "Delivery", text: "Roadmap incremental de 12 sprints, Docker Compose y trazabilidad." }
];

export default function HomePage() {
  const docs = getAllDocs();
  const featured = ["PROJECT-CHARTER", "SYSTEM-ARCHITECTURE", "ROADMAP", "AGENT-SYSTEM", "SECURITY-AND-POLICIES"];
  const quickLinks = featured.map((slug) => docs.find((d) => d.slug.endsWith(slug))).filter(Boolean);

  return (
    <DocsShell docs={docs}>
      <div className="hero">
        <div className="eyebrow"><span className="eyebrow-line" /> TECHNICAL KNOWLEDGE BASE</div>
        <h1>Construyendo el <span>sistema operativo</span> de agentes.</h1>
        <p className="hero-copy">NEXUS AI es una plataforma agentic modular, trazable y gobernada. Esta documentación reúne su visión, arquitectura, contratos, operación y plan de entrega.</p>
        <div className="hero-actions">
          <Link href="/docs/PROJECT-DEFINITION" className="primary-link">Leer definición del proyecto <ArrowRight size={16} /></Link>
          <span className="hero-meta"><span className="status-dot" /> {docs.length} documentos disponibles</span>
        </div>
        <div className="hero-grid">
          <div><small>ARQUITECTURA</small><strong>Hybrid · Modular</strong></div>
          <div><small>BACKEND</small><strong>Python + FastAPI</strong></div>
          <div><small>DATA LAYER</small><strong>PostgreSQL · Redis · Qdrant</strong></div>
          <div><small>DEPLOYMENT</small><strong>Docker first</strong></div>
        </div>
      </div>

      <section className="section-block">
        <div className="section-heading"><div><span className="section-kicker">01 / FUNDAMENTOS</span><h2>Los pilares de NEXUS</h2></div><p>Una base técnica diseñada para ejecutar trabajo autónomo con límites explícitos.</p></div>
        <div className="pillar-grid">
          {pillars.map(({ icon: Icon, title, text }) => <div className="pillar-card" key={title}><div className="pillar-icon"><Icon size={19} /></div><h3>{title}</h3><p>{text}</p></div>)}
        </div>
      </section>

      <section className="section-block quick-section">
        <div className="section-heading"><div><span className="section-kicker">02 / EMPIEZA AQUÍ</span><h2>Documentos esenciales</h2></div><span className="muted-count">{docs.length} archivos Markdown</span></div>
        <div className="quick-list">
          {quickLinks.map((doc, index) => doc && <Link href={`/docs/${doc.slug}`} className="quick-item" key={doc.slug}><span className="quick-number">0{index + 1}</span><span className="quick-info"><strong>{doc.title}</strong><small>{doc.description}</small></span><ArrowRight size={17} /></Link>)}
        </div>
      </section>
    </DocsShell>
  );
}
