import { signIn } from "@/auth";
import { Github, ShieldCheck } from "lucide-react";

export default function LoginPage() {
  return (
    <main className="login-page">
      <section className="login-card">
        <div className="login-mark">N</div>
        <div className="login-eyebrow">NEXUS AI · KNOWLEDGE BASE</div>
        <h1>Acceso a la documentación</h1>
        <p>Inicia sesión con GitHub para consultar la documentación técnica y la arquitectura de NEXUS AI.</p>
        <form
          action={async () => {
            "use server";
            await signIn("github", { redirectTo: "/" });
          }}
        >
          <button className="github-login" type="submit">
            <Github size={18} /> Continuar con GitHub
          </button>
        </form>
        <div className="login-security"><ShieldCheck size={15} /> Acceso limitado a cuentas autorizadas</div>
      </section>
    </main>
  );
}
