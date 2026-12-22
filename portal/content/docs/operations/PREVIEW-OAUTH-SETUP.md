# Configuración OAuth aislada para Vercel Preview

## Objetivo

El entorno Preview utiliza una GitHub OAuth App y secretos distintos de Production. No reutilizar el Client ID, Client Secret ni AUTH_SECRET de producción.

## Callback URI

Para el alias estable de la rama de revisión documental:

`https://nexus-git-docs-enterprise-completion-review-my-crew1.vercel.app/api/auth/callback/github`

La GitHub OAuth App debe registrar exactamente esta Authorization callback URL. La Homepage URL debe ser:

`https://nexus-git-docs-enterprise-completion-review-my-crew1.vercel.app`

La URL de preview individual puede cambiar por deployment; se utiliza el alias de rama para mantener estable el callback.

## Registro de la aplicación

1. Abrir GitHub → Settings → Developer settings → OAuth Apps → New OAuth App.
2. Nombre sugerido: `NEXUS AI — Preview`.
3. Homepage URL: usar la URL indicada arriba.
4. Authorization callback URL: usar el callback exacto indicado arriba.
5. Registrar la aplicación y generar un Client Secret.
6. No compartir el Client Secret en issues, PRs, chat, documentación ni logs.

La creación/registro en GitHub debe realizarla un usuario autorizado desde la interfaz de GitHub; el repositorio no puede crear una OAuth App mediante su API de contenidos.

## Secrets de GitHub Actions

En el repositorio → Settings → Secrets and variables → Actions → Repository secrets, añadir:

| Secret | Contenido |
|---|---|
| `AUTH_PREVIEW_GITHUB_ID` | Client ID de la OAuth App Preview |
| `AUTH_PREVIEW_GITHUB_SECRET` | Client Secret de la OAuth App Preview |
| `AUTH_PREVIEW_SECRET` | Secreto aleatorio independiente, al menos 32 bytes |
| `NEXUS_PREVIEW_ALLOWED_USERS` | Logins GitHub autorizados separados por coma |

El workflow reutiliza `VERCEL_TOKEN` existente, pero no reutiliza credenciales OAuth de producción. No imprimir valores secretos en logs.

## Sincronización

Después de guardar los cuatro secrets:

1. Ir a GitHub → Actions → **Sync GitHub Secrets to Vercel Preview**.
2. Elegir **Run workflow** sobre la rama `docs/enterprise-completion-review`.
3. Confirmar que el job termina correctamente.
4. Crear un nuevo deployment Preview de esa rama para incorporar las variables.
5. Probar login y callback.

El workflow escribe variables únicamente para el target Preview y la rama `docs/enterprise-completion-review`. Configura `AUTH_TRUST_HOST=true` para Auth.js detrás del proxy de Vercel. No cambia Production.

**Alcance de rama:** estos secrets y esta OAuth App no habilitan automáticamente otros branches Preview. Cada branch alias adicional requiere registrar su callback exacto en una OAuth App compatible y ampliar de forma revisada el scope de `gitBranch` del workflow. No reutilizar el callback de `docs/enterprise-completion-review` para `docs/documentation-integrity-audit` ni para URLs de deployment efímero.

## Flujo exclusivo para la auditoría documental

Este flujo mantiene independiente el login del Preview de auditoría. No modifica ni reutiliza la OAuth App, los secrets ni el callback de `docs/enterprise-completion-review`.

- Homepage URL: `https://nexus-git-docs-documentation-integrity-audit-my-crew1.vercel.app`
- Authorization callback URL: `https://nexus-git-docs-documentation-integrity-audit-my-crew1.vercel.app/api/auth/callback/github`
- Nombre sugerido de la OAuth App: `NEXUS AI — Documentation Audit Preview`

Crear una nueva OAuth App desde GitHub → Settings → Developer settings → OAuth Apps → New OAuth App. Registrar exactamente las dos URL anteriores y generar un Client Secret propio.

Añadir estos cuatro Repository secrets adicionales; no sobrescribir los secrets del Preview existente:

| Secret | Contenido |
|---|---|
| `AUTH_AUDIT_PREVIEW_GITHUB_ID` | Client ID de la OAuth App exclusiva de auditoría |
| `AUTH_AUDIT_PREVIEW_GITHUB_SECRET` | Client Secret de esa aplicación |
| `AUTH_AUDIT_PREVIEW_SECRET` | Secreto aleatorio independiente, de al menos 32 bytes |
| `NEXUS_AUDIT_PREVIEW_ALLOWED_USERS` | Logins GitHub autorizados separados por coma |

El workflow `.github/workflows/vercel-audit-preview-env-sync.yml` admite `workflow_dispatch` y un disparador de Pull Request limitado al evento de añadir una etiqueta. Para que funcione antes de integrar este cambio en `main`, la ejecución se habilita mediante la etiqueta explícita `run-audit-preview-sync` aplicada al PR #10; el job valida además que el PR provenga de `docs/documentation-integrity-audit`. Si el workflow ya está disponible desde la rama por defecto, también puede iniciarse con `workflow_dispatch` seleccionando la rama de auditoría. Reutiliza el `VERCEL_TOKEN` ya existente, pero escribe exclusivamente variables con target `preview` y `gitBranch=docs/documentation-integrity-audit`. No escribe variables Production ni modifica la rama Preview anterior.

Después de registrar la OAuth App y guardar los cuatro secrets:

1. Abrir el PR #10 y añadir la etiqueta `run-audit-preview-sync` (crear esa etiqueta si aún no existe).
2. Comprobar que el workflow **Sync NEXUS audit Preview OAuth to Vercel** termina correctamente.
3. Crear o volver a desplegar un deployment Preview desde el último commit de esa rama para que tome las variables.
4. Probar el login y la navegación autenticada en el alias de auditoría.

No ejecutar el workflow antes de configurar los cuatro secrets. No copiar credenciales entre Production, Preview existente y Preview de auditoría.

## Seguridad y limitaciones

- La allowlist Preview debe ser explícita; una lista vacía deniega el acceso.
- No activar Preview OAuth con credenciales de producción.
- Proteger el acceso a Preview mediante la política de acceso de Vercel además de OAuth.
- El callback de GitHub OAuth admite una URL de callback registrada; no asumir que cualquier URL de deployment efímero será válida.
- Si cambia el alias de rama o el proyecto Vercel, actualizar la OAuth App y el workflow en el mismo cambio revisado.
- Al cerrar la revisión, retirar o deshabilitar la OAuth App Preview y sus secrets si ya no se necesitan.
