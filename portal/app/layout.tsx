import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = { title: "NEXUS AI — Documentation", description: "Documentación técnica, arquitectura, agentes y roadmap de NEXUS AI." };

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="es"><body>{children}</body></html>;
}
