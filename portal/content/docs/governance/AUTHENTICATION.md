# Autenticación del portal documental

## Objetivo y alcance

El portal Next.js protege la página principal y todos los documentos mediante GitHub OAuth. Auth.js administra el flujo OAuth y las sesiones firmadas; el portal no almacena contraseñas ni necesita una tabla de usuarios para esta primera versión.

La autorización se limita a una allowlist explícita de logins GitHub. Autenticarse con GitHub, por sí solo, no concede acceso.

## Configuración por entorno

La configuración se carga desde variables de entorno. En desarrollo y Docker se utiliza `portal/.env` (creado a partir de `.env.example`). Este archivo está excluido de Git. En Vercel se deben definir las variables en Project Settings → Environment Variables, separando Development, Preview y Production.

| Variable | Requerida | Descripción |
|---|---:|---|
| `GITHUB_CLIENT_ID` | Sí | Client ID de la GitHub OAuth App. |
| `GITHUB_CLIENT_SECRET` | Sí | Client secret; nunca debe exponerse al navegador. |
| `AUTH_SECRET` | Sí | Secreto criptográfico de Auth.js, único por entorno. |
| `AUTH_URL` | Sí en despliegues con URL fija | URL pública base del portal, sin ruta final. |
| `AUTH_TRUST_HOST` | Sí para proxy/plataforma | Habilita confianza explícita en el host reenviado por la plataforma. |
| `GITHUB_ALLOWED_USERS` | Sí | Logins GitHub autorizados, separados por coma. La lista vacía deniega todos los accesos. |

No uses prefijo `NEXT_PUBLIC_` para secretos. No agregues valores reales al repositorio, documentación, imágenes Docker ni logs.

## Crear la GitHub OAuth App

1. En GitHub abre Settings → Developer settings → OAuth Apps → New OAuth App.
2. Define Homepage URL con la URL del portal.
3. Define Authorization callback URL como `<AUTH_URL>/api/auth/callback/github`.
4. Guarda el Client ID y genera un Client Secret.
5. Copia ambos valores al archivo de entorno local o al entorno correspondiente de Vercel.
6. Añade los logins autorizados a `GITHUB_ALLOWED_USERS`.

Para desarrollo local, el callback es `http://localhost:3000/api/auth/callback/github`. Para producción debe coincidir exactamente con el dominio configurado en la OAuth App.

## Ejecución local

Desde `portal/`:

```bash
cp .env.example .env
# Edita .env con los valores de tu GitHub OAuth App y tu login autorizado.
npm install
npm run dev
```

Abre `http://localhost:3000`. El middleware redirige a `/login`; el botón inicia el flujo GitHub y Auth.js procesa el callback.

Genera `AUTH_SECRET` con:

```bash
openssl rand -base64 32
```

## Docker

Docker Compose carga `portal/.env` mediante `env_file`. Crea ese archivo antes de iniciar el servicio:

```bash
cp .env.example .env
docker compose up --build -d
```

No copies el archivo de secretos dentro de la imagen ni lo incluyas en el contexto versionado.

## Vercel

Configura las variables en el proyecto Vercel para cada entorno. Para Production, `AUTH_URL` debe coincidir con el dominio estable registrado en GitHub. La URL callback correspondiente es `https://<dominio>/api/auth/callback/github`.

Los deployments Preview necesitan una estrategia de callback compatible con la URL registrada en GitHub; una OAuth App no acepta automáticamente cualquier URL de preview. No se debe asumir que el callback de producción sirve para todos los previews.

Si Vercel Deployment Protection/SSO está habilitado, esa capa se ejecuta antes que la autenticación del portal. GitHub OAuth no la reemplaza ni la modifica.

## Controles implementados

- Sesiones JWT firmadas por Auth.js; no se persisten tokens en localStorage.
- Middleware protege rutas de página y deja pasar los endpoints internos de Auth.js y los recursos estáticos.
- Allowlist de logins comparados sin distinguir mayúsculas/minúsculas.
- Denegación por defecto cuando `GITHUB_ALLOWED_USERS` está vacía o el perfil no contiene un login válido.
- Client secret y secreto de sesión solo se leen en el servidor.
- El botón de salida invalida la sesión de Auth.js.

## Automatización CI/CD de autenticación

El repositorio incorpora dos workflows complementarios:

- `.github/workflows/portal-auth-secrets.yml`: valida la presencia de los cinco valores OAuth almacenados en GitHub Actions Secrets, instala dependencias y ejecuta `npm run check` y `npm run build`. Se dispara por cambios relevantes en `main` y manualmente.
- `.github/workflows/vercel-env-sync.yml`: requiere `VERCEL_TOKEN` además de los cinco valores OAuth y sincroniza las variables hacia Vercel Production mediante upsert. Las cinco variables OAuth se envían como cifradas y `AUTH_TRUST_HOST=true` como variable no secreta.

El workflow de sincronización no modifica Preview ni Development y no inicia un deployment automáticamente. Tras sincronizar, debe generarse un nuevo deployment de Production. La configuración completa de GitHub OAuth, secretos, callbacks, ejecución de workflows, publicación, rotación y diagnóstico está en [Automatización de autenticación y despliegue](./DEPLOYMENT-AUTOMATION.md).

## Límites y pendientes

Esta integración autentica usuarios individuales de GitHub; no implementa RBAC por organización, equipos, permisos por documento ni auditoría de lectura. La allowlist es una política de acceso simple para el portal, no el sistema de autorización multi-tenant de NEXUS AI.

Rotar `GITHUB_CLIENT_SECRET` y `AUTH_SECRET` ante cualquier exposición. Al cambiar `AUTH_SECRET`, las sesiones existentes dejan de ser válidas. Para revocar a un usuario, elimínalo de `GITHUB_ALLOWED_USERS`, sincroniza el cambio y vuelve a desplegar.
