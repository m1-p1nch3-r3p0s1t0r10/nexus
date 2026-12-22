# Contratos de API, eventos e integración

**Estado:** estándar objetivo para interfaces nuevas. La API desplegada y sus OpenAPI son la fuente de verdad del comportamiento implementado.

## 1. Principios de contrato

Contratos explícitos, versionados, documentados, compatibles, validados en ambos extremos y neutrales a frameworks. No exponer modelos ORM, tipos de proveedores ni objetos de runtimes externos como contratos públicos.

## 2. API HTTP

- Prefijo versionado: `/api/v1`; cambios incompatibles requieren nueva versión mayor.
- JSON UTF-8, timestamps UTC ISO-8601 y UUID/IDs opacos.
- Validación estricta de campos críticos, tamaños, profundidad y cardinalidad.
- Paginación por cursor para colecciones; límites máximos documentados.
- `PATCH` para cambios parciales; concurrencia optimista mediante versión/ETag donde aplique.
- Idempotency-Key para comandos con semántica definida y scope por actor/tenant/operación.
- Correlation ID aceptado o generado y propagado en respuestas, logs y eventos.
- No mantener transacciones abiertas durante llamadas a modelos o servicios externos.

## 3. Sobre de error

Formato recomendado: `code`, `message` saneado, `correlation_id`, `retryable`, `details` validado y opcional `retry_after_seconds`. No devolver stack traces, SQL, secretos ni datos de otro tenant.

| HTTP | Uso |
|---|---|
| 400 | Request mal formado |
| 401 | Identidad ausente/no válida |
| 403 | Identidad válida sin permiso |
| 404 | Recurso inexistente o no visible según política |
| 409 | Conflicto de estado, versión o clave idempotente |
| 422 | Schema o regla de dominio inválida |
| 429 | Cuota/rate limit |
| 5xx | Fallo interno o dependencia |

## 4. Idempotencia

Reservar la clave de forma atómica antes del efecto. La misma clave y mismo hash devuelve el resultado registrado; la misma clave con payload diferente produce conflicto; una operación en curso no crea un segundo efecto. Los efectos externos inciertos se reconcilian antes de repetir. No prometer exactly-once.

## 5. Eventos

Envelope mínimo: event_id, event_type, schema_version, aggregate_type, aggregate_id, aggregate_version, tenant_id, actor_ref, occurred_at, correlation_id, causation_id y payload mínimo. Evitar PII, secretos y documentos completos.

Los eventos representan hechos ya confirmados. Cuando una mutación requiera publicación durable, guardar evento/outbox en la misma transacción que el cambio. Entrega at-least-once; consumidores deduplican por event_id y toleran reordenamiento cuando el contrato lo permita.

## 6. Webhooks

Firmar el cuerpo canónico, incluir timestamp y event_id, validar ventana anti-replay, reintentar con backoff limitado y ofrecer secret rotation. Los receptores deben deduplicar. No incluir secretos ni datos sensibles innecesarios. Las suscripciones se limitan por tenant/proyecto y evento.

## 7. Compatibilidad y deprecación

Cambios aditivos no deben alterar semántica existente. Campos nuevos críticos requieren estrategia de compatibilidad. Publicar changelog, fecha de deprecación, sustituto y ventana de migración. Mantener pruebas de contrato consumidor/proveedor.

## 8. Seguridad

Autenticar cada request y webhook; autorizar por recurso/acción/contexto; validar scopes en cada invocación; aplicar rate limits; proteger contra replay; no confiar en headers de identidad no firmados. MCP y otros protocolos de integración no sustituyen el Policy Engine.

## 9. Evidencia

Cada contrato debe tener schema, ejemplos válidos e inválidos, pruebas, owner, versión, política de compatibilidad, documentación OpenAPI y correlación con requisito/ADR. El contrato publicado debe corresponder al commit liberado.
