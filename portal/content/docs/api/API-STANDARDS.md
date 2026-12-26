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


## Responsabilidad y precedencia documental

Este archivo define el resumen de convenciones y los principios que deben cumplir todas las APIs. Los detalles normativos ejecutables (versionado, compatibilidad, deprecación, paginación, semántica de comandos, concurrencia, idempotencia, errores, límites, correlación, privacidad y pruebas) viven en API and Event Contracts, que prevalece ante cualquier diferencia de detalle. El inventario de endpoints existentes vive en API Contracts — baseline y no debe mezclarse con capacidades objetivo.

## Gate de aceptación por endpoint

Antes de publicar un endpoint, su ficha declara: owner; versión y OpenAPI schema; método/semántica; authn/authz y tenant scope; request/response; errores; paginación/filtros/orden si aplica; idempotencia/retry; concurrencia; límites; clasificación/retención de datos; eventos/efectos; deprecación; ejemplos; pruebas provider/consumer y requisito/ADR relacionado. La ausencia de una dimensión se justifica como no aplicable, no se omite silenciosamente.

**Estado:** estos gates son normativos; no afirman que los endpoints del baseline los cumplan.
