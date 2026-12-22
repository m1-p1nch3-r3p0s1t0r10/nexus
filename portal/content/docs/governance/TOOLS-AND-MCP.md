# Tool Manager y MCP

**Estado:** contrato y política objetivo; Tool Manager, MCP adapters y sandbox ejecutable no están implementados en el baseline.

Una herramienta es una capacidad invocable. MCP es protocolo de integración, no autorización.

## ToolDefinition
`id`, `name`, `version`, `description`, `input_schema`, `output_schema`, `risk_level`, `required_permissions`, `timeout_seconds`, `idempotent`, `network_policy`, `owner`, `enabled`.

## Invocación
Runtime propone → validar schema → Policy Engine autoriza → approval si aplica → ejecutar en sandbox/adaptador → validar salida → registrar ToolInvocation → devolver resultado saneado.

## MCP
Registrar servidor y versión; validar tools y schemas; no confiar en descripciones como policy; autorizar cada llamada; restringir transporte/red/credenciales; auditar cambios; deshabilitar servidores comprometidos.

## Idempotencia
Herramientas con efectos externos aceptan idempotency key. Si no es posible garantizarla, clasificar riesgo y exigir confirmación/reconciliación antes de reintentar.

## Familias de integración
El catálogo puede incorporar búsqueda web/navegador controlado, terminal en sandbox, filesystem limitado, mensajería, correo/calendario, documentos, Git y CI. Cada integración se habilita de forma independiente y con scopes mínimos. Canales como Telegram o una futura interfaz móvil no son autoridades de dominio: autentican al usuario y delegan operaciones a la API/Kernel.

## Conectores externos
Los conectores de productividad y desarrollo usan adaptadores y credenciales referenciadas. Deben declarar scopes OAuth, propietario, datos accesibles, política de retención, riesgo, límites y procedimiento de revocación. Webhooks requieren autenticación/firma, protección contra replay y deduplicación. La conexión de una cuenta no autoriza automáticamente a todos los agentes.
