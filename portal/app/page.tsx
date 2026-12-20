import Link from "next/link";

const sections = [
  ["Arquitectura", "architecture/SYSTEM-ARCHITECTURE"],
  ["Agentes", "agents/AGENT-SYSTEM"],
  ["Roadmap", "delivery/ROADMAP"],
  ["Seguridad y políticas", "governance/SECURITY-AND-POLICIES"],
  ["Memoria", "memory/MEMORY-ARCHITECTURE"],
  ["Definición del proyecto", "PROJECT-DEFINITION"]
];

export default function Home() {
  return <main style={{maxWidth:1000,margin:"60px auto",padding:24,fontFamily:"system-ui"}}>
    <p style={{color:"#65d6c3",letterSpacing:3}}>TECHNICAL KNOWLEDGE BASE</p>
    <h1 style={{fontSize:48}}>NEXUS AI <span style={{color:"#65d6c3"}}>Documentation</span></h1>
    <p>Documentación integral de la plataforma agentic: arquitectura, contratos, agentes, memoria, gobernanza y entrega.</p>
    <h2>Explorar documentación</h2><ul>{sections.map(([name,path])=><li key={path} style={{padding:10}}><Link href={"/docs/"+path}>{name} →</Link></li>)}</ul>
  </main>;
}
