# NEXUS AI Documentation Portal

Portal de documentación Next.js 15 + React 19 + TypeScript con autenticación GitHub OAuth mediante Auth.js.

## Requisitos

- Node.js 20+
- Una GitHub OAuth App
- Credenciales y logins autorizados configurados en el entorno

## Configurar autenticación

Desde este directorio:

~~~bash
cp .env.example .env
~~~

Completa .env:

- AUTH_GITHUB_ID y AUTH_GITHUB_SECRET: credenciales de la OAuth App.
- AUTH_SECRET: secreto generado con openssl rand -base64 32.
- AUTH_URL: URL base del portal.
- AUTH_TRUST_HOST=true: confianza en el host reenviado por proxy/plataforma.
- NEXUS_ALLOWED_USERS: logins GitHub autorizados separados por coma. Si está vacío, el acceso se deniega.

En GitHub configura el callback como `${AUTH_URL}/api/auth/callback/github`. Para local: http://localhost:3000/api/auth/callback/github.

## Ejecutar localmente

~~~bash
npm install
npm run dev
~~~

Abre http://localhost:3000. El portal redirige a /login hasta completar el inicio de sesión.

## Docker

Crea .env desde .env.example y ejecuta:

~~~bash
docker compose up --build -d
~~~

Docker Compose carga el archivo .env sin incorporarlo a la imagen.

## Verificación

~~~bash
npm run check
npm run build
~~~

Consulta:
- content/docs/governance/AUTHENTICATION.md para configuración OAuth, callbacks, controles y límites de seguridad.
- content/docs/governance/DEPLOYMENT-AUTOMATION.md para validación y sincronización de Production.
- content/docs/operations/PREVIEW-OAUTH-SETUP.md para credenciales, callback y sincronización de Preview.

## GitHub Actions: validación de secretos OAuth

El workflow .github/workflows/portal-auth-secrets.yml valida la configuración OAuth y ejecuta type check y build de producción usando variables inyectadas desde GitHub Actions Secrets. Se ejecuta al actualizar main cuando cambian archivos relevantes del portal o el workflow, y también puede iniciarse manualmente.

Configura estos secretos en Settings → Secrets and variables → Actions → Repository secrets:

- AUTH_GITHUB_ID
- AUTH_GITHUB_SECRET
- AUTH_SECRET
- AUTH_URL
- NEXUS_ALLOWED_USERS

AUTH_TRUST_HOST=true se establece en el workflow. Los valores no se imprimen, guardan en archivos ni suben como artefactos. Si falta una variable obligatoria, el job falla indicando únicamente su nombre.

Este workflow valida y construye el portal; no sincroniza secretos hacia Vercel.

## Sincronización Production con Vercel

El workflow .github/workflows/vercel-env-sync.yml sincroniza variables OAuth de GitHub Actions al entorno Production del proyecto Vercel NEXUS mediante upsert.

Agrega también VERCEL_TOKEN a Repository Secrets. El workflow limita la sincronización a Production; no modifica Preview ni Development. Después de sincronizar, se requiere un nuevo deployment para que Vercel aplique las variables. La sincronización no dispara por sí sola un nuevo deployment.

## Sincronización Preview con Vercel

El workflow .github/workflows/vercel-preview-env-sync.yml usa credenciales dedicadas de Preview y limita la sincronización al target Preview y la rama configurada. Consulta PREVIEW-OAUTH-SETUP.md antes de modificar callback, secrets o branch. No reutilices credenciales de Production.

La sincronización de variables no equivale a un deployment ni a una prueba funcional del login. Verifica el deployment y completa el flujo OAuth en el navegador.

## Límite de alcance

Este portal es documentación protegida; no es el dashboard operativo y su OAuth no autentica el backend FastAPI ni habilita workers, runtimes o servicios de datos.
