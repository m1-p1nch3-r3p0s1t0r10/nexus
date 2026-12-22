# Estándares de API

**Estado:** estándar normativo objetivo para evolución de la API. No todas las convenciones están implementadas en el baseline actual. Para rutas y comportamiento observado, consultar [API Contracts — baseline](../implementation/API-CONTRACTS.md) y el OpenAPI generado por la versión ejecutada.

## Principios

- API versionada bajo `/api/v1`.
- Schemas Pydantic y OpenAPI como contrato verificable.
- Validación estricta de entrada y salida.
- Errores uniformes con código y correlation ID.
- Paginación por cursor y límites máximos.
- Idempotencia para comandos con efectos.
- No exponer modelos internos ni secretos.
- Autorización por recurso y acción, no solo autenticación.

## Convenciones objetivo

- JSON UTF-8.
- Timestamps UTC en ISO-8601.
- IDs opacos y estables.
- `PATCH` para actualizaciones parciales.
- `409` para conflicto de estado/versión/idempotencia.
- `422` para payload o regla de dominio inválida.
- `429` para cuotas/rate limits.
- `X-Correlation-ID` para seguimiento.

## Seguridad

Cada request debe verificar identidad, scope y policy en servidor. No confiar en tenant/project IDs proporcionados por el cliente sin validar ownership. No devolver stack traces ni detalles internos.

## Evolución

Cambios incompatibles requieren nueva versión mayor o ruta versionada. Los cambios aditivos deben conservar compatibilidad. Documentar deprecación, ventana de migración y ejemplos.

## Estado de implementación

En el código inspeccionado no se encontró middleware de correlation ID, paginación por cursor, procesamiento de Idempotency-Key, rate limiting ni autenticación/autorización backend. Estas convenciones son requisitos pendientes, no capacidades actuales.

## Referencia normativa ampliada

Para envelope de error, idempotencia concurrente, eventos, outbox, webhooks firmados y compatibilidad consumidor/proveedor, consultar [API and Event Contracts](API-AND-EVENT-CONTRACTS.md).
