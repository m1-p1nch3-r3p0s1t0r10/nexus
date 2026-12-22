# Matriz de entornos y configuración

**Estado:** guía de configuración objetivo y baseline conocido. Los nombres concretos deben mantenerse alineados con `.env.example`, Compose, workflows y configuración del portal.

## 1. Entornos

| Entorno | Propósito | Datos | Acceso | Regla |
|---|---|---|---|---|
| Local | Desarrollo individual | Datos sintéticos | Desarrollador | Puede usar Compose y credenciales locales |
| CI | Tests reproducibles | Fixtures efímeros | Workflow de confianza | Sin secretos de producción en PRs no confiables |
| Preview | Revisión aislada de portal/cambios | Datos no productivos | Equipo autorizado | OAuth/secrets pueden estar limitados a un `gitBranch` concreto; confirmar callback y scope antes de probar login |
| Production | Portal/documentación y, en el futuro, servicios aprobados | Datos reales según clasificación | Acceso restringido | Cambios mediante PR, gates y despliegue auditado |

El portal Next.js alojado en Vercel es el portal documental. No equivale al backend agentic, workers, PostgreSQL, Redis ni Qdrant desplegados en producción.

## 2. Clases de configuración

| Clase | Ejemplos | Tratamiento |
|---|---|---|
| Pública | URL pública, feature flag no sensible | Variable no secreta |
| Secreta | OAuth client secret, session secret, token de proveedor | Secret manager; nunca commit/log |
| Operativa | Nivel de log, región, límites | Variable validada y documentada |
| Derivada | URL construida a partir del entorno | Calcular desde una fuente declarada; evitar duplicidad |
| Efímera | Token de job, credencial runtime | TTL mínimo y revocación |

No incluir valores secretos en ejemplos. Usar placeholders explícitos y explicar quién los provisiona.

## 3. Portal OAuth — configuración conocida

El portal usa GitHub OAuth y allowlist de usuarios. Las variables del flujo documentado son:
- `AUTH_GITHUB_ID`
- `AUTH_GITHUB_SECRET` (secreto)
- `AUTH_SECRET` (secreto de sesión)
- `AUTH_URL` (URL canónica del portal)
- `AUTH_TRUST_HOST`
- `NEXUS_ALLOWED_USERS`
- `VERCEL_TOKEN` (solo automatización CI → Vercel; no variable de runtime del portal)

Los nombres de secrets de GitHub Actions y variables de Vercel deben coincidir con los workflows. No usar prefijo reservado `GITHUB_` para secrets personalizados de Actions. No mostrar valores al depurar; validar presencia y formato sin imprimir contenido.

## 4. Reglas de separación

- Production no reutiliza bases de datos, tokens ni OAuth callbacks de Preview/Local.
- CI nunca obtiene secretos de Production para ejecutar código de un fork o PR no confiable.
- La allowlist se evalúa en servidor; ocultar botones no es control de acceso.
- Rotación debe considerar solapamiento, actualización del proveedor y revocación de valor anterior.
- Los tokens de CI tienen scopes mínimos y no se inyectan en jobs que no los requieren.
- Variables de entorno no reemplazan autorización por recurso ni sandbox.
- Cambiar variables de Production no garantiza que un deployment existente las consuma; se requiere deployment posterior y verificación.

## 5. Procedimiento de cambio seguro

1. Identificar entorno y propietario de la variable.
2. Clasificar como pública, secreta, operativa o efímera.
3. Actualizar secret manager y proveedor OAuth si corresponde.
4. Validar presencia con workflow sin imprimir valores.
5. Sincronizar solo el entorno aprobado.
6. Crear deployment nuevo mediante proceso autorizado.
7. Verificar readiness, logs y flujo funcional.
8. Documentar commit, run IDs, deployment y resultado.
9. Revocar credenciales anteriores tras confirmar el cambio.

## 6. Recuperación

Si OAuth falla: comprobar URL canónica, callback exacto del proveedor, allowlist, host trust, variables presentes en el deployment activo y logs saneados. No desactivar SSO/Deployment Protection para ocultar el error. No copiar secretos a issues, chats, capturas o logs.

## 7. Estado actual y límites

El portal documental tiene autenticación GitHub OAuth y allowlist configurada; la sesión funcional fue comprobada manualmente tras el deployment de diciembre de 2026. Esto no implica que el backend NEXUS tenga identidad, RBAC, aislamiento multi-tenant ni autenticación de producción. La automatización de sincronización descrita se limita a las variables declaradas en el workflow; confirmar el scope antes de ampliarla.
