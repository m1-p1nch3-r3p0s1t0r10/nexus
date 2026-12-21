# NEXUS AI Documentation Portal

Portal de documentación Next.js 15 + React 19 + TypeScript con autenticación GitHub OAuth mediante Auth.js.

## Requisitos

- Node.js 20+
- Una GitHub OAuth App
- Credenciales y logins autorizados configurados en el entorno

## Configurar autenticación

Desde este directorio:

```bash
cp .env.example .env
```

Completa `.env`:

- `GITHUB_CLIENT_ID` y `GITHUB_CLIENT_SECRET`: credenciales de la OAuth App.
- `AUTH_SECRET`: secreto generado con `openssl rand -base64 32`.
- `AUTH_URL`: URL base del portal.
- `AUTH_TRUST_HOST=true`: confianza en el host reenviado por proxy/plataforma.
- `GITHUB_ALLOWED_USERS`: logins GitHub autorizados separados por coma. Si está vacío, el acceso se deniega.

En GitHub configura el callback como `<AUTH_URL>/api/auth/callback/github`. Para local: `http://localhost:3000/api/auth/callback/github`.

## Ejecutar localmente

```bash
npm install
npm run dev
```

Abre http://localhost:3000. El portal redirige a `/login` hasta completar el inicio de sesión.

## Docker

Crea `.env` desde `.env.example` y ejecuta:

```bash
docker compose up --build -d
```

Docker Compose carga el archivo `.env` sin incorporarlo a la imagen.

## Verificación

```bash
npm run check
npm run build
```

Consulta:
- `content/docs/governance/AUTHENTICATION.md` para configuración OAuth, callbacks, controles y límites de seguridad.
- `content/docs/governance/DEPLOYMENT-AUTOMATION.md` para el proceso completo de GitHub Actions, gestión de secretos, sincronización GitHub → Vercel, publicación y diagnóstico.

## GitHub Actions: validación de secretos OAuth

El workflow `.github/workflows/portal-auth-secrets.yml` valida la configuración OAuth y ejecuta el type check y el build de producción usando variables de entorno inyectadas desde **GitHub Actions Secrets**. Se ejecuta al actualizar `main` cuando cambian archivos del portal o el propio workflow, y también puede iniciarse manualmente desde Actions.

Configura estos secretos en **Settings → Secrets and variables → Actions → Repository secrets**:

- `GITHUB_CLIENT_ID`
- `GITHUB_CLIENT_SECRET`
- `AUTH_SECRET`
- `AUTH_URL`
- `GITHUB_ALLOWED_USERS`

`AUTH_TRUST_HOST=true` se establece en el workflow. Los valores secretos no se imprimen, no se guardan en archivos y no se suben como artefactos. Si falta una variable obligatoria, el job falla indicando únicamente el nombre de la variable.

Este workflow valida y construye el portal dentro de GitHub Actions; no sincroniza secretos hacia Vercel.

## Sincronización de variables con Vercel

El workflow `.github/workflows/vercel-env-sync.yml` sincroniza las variables OAuth de GitHub Actions con el entorno **Production** del proyecto Vercel NEXUS mediante la API oficial y operación upsert.

Agrega también `VERCEL_TOKEN` a Repository Secrets. El workflow limita la sincronización a Production; no modifica Preview ni Development. Después de sincronizar, se requiere un nuevo deployment para que Vercel aplique las variables. La sincronización no dispara por sí sola un nuevo deployment.

Consulta la guía de automatización enlazada arriba para los pasos completos, callbacks por entorno, controles de seguridad y solución de problemas.
