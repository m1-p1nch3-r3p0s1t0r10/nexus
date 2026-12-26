# Configuración OAuth aislada para Vercel Preview

## Estado vigente de Preview — PR #11 (24 de diciembre de 2026)

El alias estable `nexus-git-docs-enterprise-completion-review-my-crew1.vercel.app` se conserva como hostname de Preview para el branch `docs/nexus-agent-platform-proposal`. Su deployment de destino cambia conforme se validan nuevos commits; el ID/URL técnica del deployment debe comprobarse en Vercel y no tratarse como configuración permanente. La Homepage URL y el callback OAuth siguen usando el alias estable indicado abajo; no se requiere registrar un hostname de callback adicional mientras se conserve ese alias.

Las variables de entorno de Preview se sincronizan desde los GitHub Actions secrets dedicados y quedan delimitadas al branch `docs/nexus-agent-platform-proposal`: `AUTH_GITHUB_ID`, `AUTH_GITHUB_SECRET`, `AUTH_SECRET`, `AUTH_URL`, `NEXUS_ALLOWED_USERS` y `AUTH_TRUST_HOST`. El workflow `.github/workflows/vercel-preview-env-sync.yml` acepta Pull Requests cuyo branch de origen sea exactamente `docs/nexus-agent-platform-proposal`; para `workflow_dispatch`, el job exige `github.ref == refs/heads/docs/nexus-agent-platform-proposal`. La condición se aplica dentro del job y el destino de escritura permanece fijado a Preview y al mismo `gitBranch`. No documentar ni compartir valores secretos. Esta actualización no modifica Production ni los valores de secretos. **Pendiente:** probar el login GitHub y la navegación autenticada en el alias después de la reasignación; el estado READY y el apuntador del alias no demuestran por sí solos que OAuth funciona.

Los pasos de sincronización de abajo describen la configuración vigente de `docs/nexus-agent-platform-proposal` y el flujo histórico de PR #10. No ejecutar el flujo histórico de auditoría para PR #11 ni crear una OAuth App adicional salvo que cambie el hostname del alias.

## Objetivo

El entorno Preview utiliza una GitHub OAuth App y secretos distintos de Production. No reutilizar el Client ID, Client Secret ni AUTH_SECRET de producción.

## Callback URI

Para el alias estable conservado y actualmente asignado al branch `docs/nexus-agent-platform-proposal`:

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

## Sincronización de variables Preview — `docs/nexus-agent-platform-proposal`

Después de guardar los cuatro secrets:

1. Ir a GitHub → Actions → **Sync GitHub Secrets to Vercel Preview**.
2. Elegir **Run workflow** sobre la rama `docs/nexus-agent-platform-proposal`.
3. Confirmar que el job termina correctamente.
4. Crear un nuevo deployment Preview de esa rama para incorporar las variables.
5. Probar login y callback.

El workflow escribe variables únicamente para el target Preview y la rama `docs/nexus-agent-platform-proposal`. El job se niega a ejecutar si un `workflow_dispatch` se inicia desde otra rama; no basta con elegir un branch de destino en Vercel. `scripts/audit_docs.py` comprueba estáticamente ambos guards, el target Preview y el branch fijo para detectar regresiones; no simula la autorización del runner de GitHub. Configura `AUTH_TRUST_HOST=true` para Auth.js detrás del proxy de Vercel. No cambia Production.

**Alcance de rama:** las variables Preview deben limitarse al branch que se despliega. Un branch diferente puede reutilizar el callback registrado únicamente si se conserva y reasigna el mismo alias estable y se configuran sus variables Preview de forma aislada. Un hostname/alias distinto requiere registrar su propio callback exacto. Nunca usar URLs de deployment efímero como callback permanente.

## Configuración histórica — auditoría documental PR #10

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
