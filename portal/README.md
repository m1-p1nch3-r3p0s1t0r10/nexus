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
- `AUTH_TRUST_HOST=true` (configuración no secreta para el proxy de Auth.js; se establece automáticamente en Vercel).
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

Consulta `content/docs/governance/AUTHENTICATION.md` para el procedimiento completo, despliegue en Vercel, callbacks y límites de seguridad.

## GitHub Actions: secretos OAuth

El workflow `.github/workflows/portal-auth-secrets.yml` valida la configuración OAuth y ejecuta el type check y el build de producción usando variables de entorno inyectadas desde **GitHub Actions Secrets**. Se ejecuta al actualizar `main` cuando cambian archivos del portal o el propio workflow, y también puede iniciarse manualmente desde Actions.

Configura estos secretos en **Settings → Secrets and variables → Actions → Repository secrets**:

- `GITHUB_CLIENT_ID`
- `GITHUB_CLIENT_SECRET`
- `AUTH_SECRET`
- `AUTH_URL`
- `GITHUB_ALLOWED_USERS`

`AUTH_TRUST_HOST` se establece como `true` en el workflow. Los valores secretos no se imprimen, no se guardan en archivos y no se suben como artefactos. Si falta una variable obligatoria, el job falla indicando únicamente el nombre de la variable.

**Importante:** este workflow valida y construye el portal dentro de GitHub Actions; no sincroniza automáticamente secretos hacia Vercel. La aplicación desplegada en Vercel necesita tener las mismas variables configuradas en los entornos correspondientes de Vercel.

## Sincronización automática de secretos con Vercel

El workflow `.github/workflows/vercel-env-sync.yml` sincroniza los secretos OAuth de GitHub Actions con las variables de entorno del proyecto Vercel NEXUS. Usa la API oficial de Vercel con operación upsert, de modo que crea o actualiza las variables sin imprimir sus valores.

### Configuración inicial

Agrega un secreto adicional en **GitHub → Settings → Secrets and variables → Actions → Repository secrets**:

- `VERCEL_TOKEN`: token de acceso de Vercel con permisos sobre el proyecto NEXUS.

El workflow ya tiene configurados el Project ID y Team ID del proyecto vinculado. No guardes el token en el repositorio ni en archivos `.env`.

### Variables sincronizadas

Se sincronizan a **Production** como variables cifradas:

- `GITHUB_CLIENT_ID`
- `GITHUB_CLIENT_SECRET`
- `AUTH_SECRET`
- `AUTH_URL`
- `GITHUB_ALLOWED_USERS`

El workflow se puede ejecutar manualmente desde **Actions → Sync GitHub Secrets to Vercel → Run workflow**. También se ejecuta cuando el propio workflow cambia en `main`.

### Alcance y despliegues

La sincronización actualiza las variables de **Production**. No modifica Preview ni Development: el callback de GitHub OAuth debe coincidir con la URL registrada en la OAuth App, y copiar sin más la URL de producción a previews puede romper el flujo de autenticación. Después de sincronizar, Vercel requiere un nuevo deployment para que los cambios de variables surtan efecto.

El token de Vercel solo se usa en el job de sincronización. Los valores de las variables no se escriben en archivos, artefactos ni logs.
