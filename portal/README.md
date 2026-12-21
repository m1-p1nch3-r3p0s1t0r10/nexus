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

Consulta `content/docs/governance/AUTHENTICATION.md` para el procedimiento completo, despliegue en Vercel, callbacks y límites de seguridad.
