# Automatización de autenticación y despliegue del portal

**Estado:** procedimientos operativos vigentes para el portal documental. No despliegan ni habilitan el backend agentic de NEXUS.

## 1. Alcance y separación de entornos

Este flujo administra GitHub OAuth, GitHub Actions y las variables del proyecto Vercel `nexus`. El portal Next.js y su autenticación son independientes del backend FastAPI, workers, PostgreSQL, Redis, Qdrant y runtimes.

- **Production:** credenciales OAuth propias, allowlist y variables sincronizadas al target Production.
- **Preview:** credenciales OAuth separadas y variables limitadas por `gitBranch`.
- **Local:** `portal/.env` creado desde `portal/.env.example`; nunca se versiona.
- **CI:** valida presencia de secretos y construye el portal; no imprime valores.

La protección SSO/Deployment Protection de Vercel es una capa independiente y permanece activa. No deshabilitarla para resolver errores OAuth.

## 2. Variables administradas

| Variable | Origen | Destino | Tipo | Función |
|---|---|---|---|---|
| `AUTH_GITHUB_ID` | GitHub Actions Secret | Vercel Production | encrypted | Client ID OAuth |
| `AUTH_GITHUB_SECRET` | GitHub Actions Secret | Vercel Production | encrypted | Client Secret OAuth |
| `AUTH_SECRET` | GitHub Actions Secret | Vercel Production | encrypted | Firma de sesión Auth.js |
| `AUTH_URL` | GitHub Actions Secret | Vercel Production | encrypted | URL canónica del portal |
| `NEXUS_ALLOWED_USERS` | GitHub Actions Secret | Vercel Production | encrypted | Allowlist de logins |
| `AUTH_TRUST_HOST` | Definido por workflow | Vercel Production | plain | Proxy/host confiable |
| `VERCEL_TOKEN` | GitHub Actions Secret | Solo workflow | — | Acceso API Vercel |

La sincronización Preview usa secretos independientes: `AUTH_PREVIEW_GITHUB_ID`, `AUTH_PREVIEW_GITHUB_SECRET`, `AUTH_PREVIEW_SECRET` y `NEXUS_PREVIEW_ALLOWED_USERS`, además de `VERCEL_TOKEN`. No reutiliza secretos OAuth de Production.

## 3. GitHub OAuth App

La GitHub OAuth App debe tener una Homepage URL estable y un callback exacto:

```text
${AUTH_URL}/api/auth/callback/github
```

La URL debe coincidir con el dominio público del entorno. No usar callbacks de deployment efímero. Preview necesita su propia OAuth App/callback o una estrategia explícita compatible con el proveedor.

## 4. Workflows reales del repositorio

### 4.1 Validación del portal — `.github/workflows/portal-auth-secrets.yml`

- Trigger: `push` a `main` cuando cambia `portal/**` o el workflow; también `workflow_dispatch`.
- Comprueba presencia de `AUTH_GITHUB_ID`, `AUTH_GITHUB_SECRET`, `AUTH_SECRET`, `AUTH_URL` y `NEXUS_ALLOWED_USERS`.
- Configura `AUTH_TRUST_HOST=true` en el job.
- Ejecuta Node.js 22, `npm install`, `npm run check` y `npm run build`.
- No sincroniza variables a Vercel ni crea un deployment.

### 4.2 Sincronización Production — `.github/workflows/vercel-env-sync.yml`

- Trigger: `workflow_dispatch`; también `push` a `main` cuando cambia este workflow.
- Requiere `VERCEL_TOKEN` y los cinco secretos OAuth de Production.
- Hace upsert de cinco variables OAuth al target `production`.
- Define `AUTH_TRUST_HOST=true` como variable `plain`.
- No modifica Preview ni Development.
- No inicia un deployment automáticamente.

Si se rota o cambia un secreto, ejecutar manualmente el workflow de sincronización. Después, generar un nuevo deployment Production y verificar el login; el upsert por sí solo no cambia las variables que consume un deployment existente.

### 4.3 Sincronización Preview — `.github/workflows/vercel-preview-env-sync.yml`

- Trigger: `workflow_dispatch`; también `pull_request` hacia `main` cuando cambian el workflow o `PREVIEW-OAUTH-SETUP.md`.
- El job solo continúa para `workflow_dispatch` iniciado desde `refs/heads/docs/nexus-agent-platform-proposal` o para un Pull Request cuyo branch de origen sea exactamente `docs/nexus-agent-platform-proposal`.
- Usa los cuatro secrets Preview dedicados y `VERCEL_TOKEN`.
- Sincroniza solo target `preview`, con `gitBranch=docs/nexus-agent-platform-proposal`.
- Usa el alias estable `nexus-git-docs-enterprise-completion-review-my-crew1.vercel.app` como `AUTH_URL`; el alias debe apuntar al deployment READY del HEAD auditado.
- No modifica Production y no despliega automáticamente. La sincronización de variables no equivale a un login verificado.

**Límite de rama:** callback, secretos y workflow están configurados para `docs/nexus-agent-platform-proposal`. Otro branch Preview no queda autenticado automáticamente. Para otro branch se requiere callback OAuth exacto, secretos dedicados y ampliación revisada del scope; no reutilizar el callback ni los secretos de este branch.

## 5. Configuración inicial o rotación

1. Crear/revisar la OAuth App del entorno y registrar el callback exacto.
2. Guardar los secretos con los nombres documentados en GitHub Actions Repository Secrets.
3. Ejecutar **Portal Auth Secrets Validation** y confirmar check/build correctos.
4. Ejecutar manualmente **Sync GitHub Secrets to Vercel** cuando sea necesario actualizar Production.
5. Confirmar que el upsert terminó correctamente sin exponer valores.
6. Crear un nuevo deployment del target correcto.
7. Probar usuario permitido, usuario no permitido, callback, logout y acceso directo a rutas protegidas.
8. Registrar workflow run, commit, deployment y resultado sin copiar secretos.

Para Preview, seguir [Preview OAuth Setup](../operations/PREVIEW-OAUTH-SETUP.md) y usar únicamente los secrets dedicados.

## 6. Estado operativo comprobado

- PR #5 integró GitHub OAuth y workflows de validación/sincronización.
- La sincronización Production fue ejecutada y verificada; el deployment posterior del portal quedó READY y el usuario confirmó el login GitHub y acceso a la documentación.
- La configuración OAuth Preview se sincronizó históricamente para `docs/enterprise-completion-review`; esa evidencia no acredita el branch actual. Para PR #11, la sincronización está delimitada a `docs/nexus-agent-platform-proposal`; el login después de la última reasignación del alias sigue pendiente de confirmación funcional.
- Estas pruebas validan la autenticación del portal, no identidad ni autorización del backend FastAPI.
- Los workflows no son una garantía de deployment: verificar siempre el estado real del deployment y su commit.

## 7. Seguridad y recuperación

- No imprimir secretos, usar `set -x`, volcar el entorno ni adjuntar archivos `.env` a artifacts.
- Usar un token Vercel con el alcance mínimo necesario y revocarlo cuando deje de necesitarse.
- Mantener Production y Preview separados.
- Ante exposición, rotar OAuth Client Secret, `AUTH_SECRET` y `VERCEL_TOKEN`; sincronizar y desplegar de nuevo.
- Rotar `AUTH_SECRET` invalida sesiones existentes.
- Para revocar un usuario, quitar su login de la allowlist, sincronizar el entorno correcto y desplegar.
- No desactivar SSO/Deployment Protection como solución temporal.
- No declarar sincronización o login verificado por la mera presencia de variables.

## 8. Diagnóstico

| Síntoma | Causa probable | Acción |
|---|---|---|
| Secret ausente | Nombre incorrecto o no configurado | Revisar Repository Secrets sin revelar valores |
| Callback mismatch | Callback OAuth y `AUTH_URL` distintos | Corregir URL exacta en la OAuth App |
| Login funciona local, no en Production | Variables o deployment desactualizados | Verificar target Production y crear deployment nuevo |
| Sync HTTP 401/403 | Token inválido o permisos insuficientes | Rotar token y revisar acceso al proyecto/equipo |
| Preview callback falla | Branch no coincide con `gitBranch` configurado | Usar OAuth App/callback del branch correspondiente |
| Usuario autenticado es denegado | Login fuera de allowlist | Revisar allowlist del entorno correcto |

## Referencias

- [Portal Authentication](./AUTHENTICATION.md)
- [Portal README](../../../README.md)
- [Preview OAuth Setup](../operations/PREVIEW-OAUTH-SETUP.md)
- [Vercel environment variables](https://vercel.com/docs/projects/environment-variables)
- [Vercel environment variable API](https://vercel.com/docs/rest-api/projects/create-one-or-more-environment-variables)
