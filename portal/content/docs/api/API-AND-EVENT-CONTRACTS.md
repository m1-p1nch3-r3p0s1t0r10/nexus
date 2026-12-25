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


## 10. Outbox transaccional y entrega de eventos

El registro de un DomainEvent dentro de la transacción de negocio no equivale a una Outbox ni acredita publicación durable. Cuando un caso de uso exige notificación asíncrona, el cambio de agregado, el DomainEvent y el OutboxMessage se escriben en una única transacción de la base canónica. Si el commit falla, ninguno queda confirmado; si el commit tiene éxito, el mensaje queda disponible para entrega eventual. La publicación externa nunca ocurre dentro de la transacción de negocio.

### 10.1 Modelo y estados del mensaje

El registro Outbox debe incluir, como mínimo: `message_id`, `event_id`, `tenant_id`, `aggregate_type/id/version`, `event_type`, `schema_version`, payload mínimo o referencia inmutable, `occurred_at`, `available_at`, `attempt_count`, `lease_owner`, `lease_until`, `last_error_code`, `published_at` y timestamps. La unicidad de `event_id` y de la clave de publicación definida por contrato debe imponerse en persistencia.

Estados conceptuales: `PENDING`, `CLAIMED`, `PUBLISHED`, `RETRY_WAIT`, `DEAD_LETTER` y `CANCELLED` (solo cuando la semántica del evento permita cancelación). El claim usa una operación atómica y lease con fencing; un dispatcher que perdió el lease no puede confirmar el mensaje. Un mensaje no se marca `PUBLISHED` hasta recibir confirmación del destino según el contrato del adapter. Si el destino acepta y la confirmación se pierde, la entrega puede repetirse: el consumidor debe deduplicar por `event_id`.

### 10.2 Orden, duplicados y consumidores

La entrega es at-least-once, no exactly-once. Se garantiza orden solo dentro del agregado y únicamente cuando el contrato lo requiera: el dispatcher no debe publicar la versión N+1 mientras una versión anterior obligatoria siga sin resolver. Consumidores que toleren reordenamiento validan `aggregate_version`, ignoran versiones ya aplicadas y detectan gaps; los que requieran orden estricto retienen/reconcilian el gap antes de aplicar eventos posteriores.

Cada consumidor mantiene Inbox/idempotency record en la misma transacción que sus efectos locales. Una repetición de `event_id` no duplica el efecto; misma clave con hash de payload distinto es conflicto y genera alerta. Los efectos externos del consumidor requieren idempotency key propia o estado `OUTCOME_UNKNOWN` y reconciliación antes de retry.

### 10.3 Reintentos, poison messages y recuperación

El dispatcher aplica backoff exponencial con jitter, máximo de intentos y límites de edad/retención configurables por tipo de evento. Errores permanentes, schema incompatible o payload inválido se aíslan en `DEAD_LETTER` con diagnóstico saneado y alerta; no se descartan ni se reintentan indefinidamente. El replay/redrive requiere autorización, motivo, actor, destino y versión de schema; conserva el mensaje original y registra una nueva acción de redrive auditable.

La recuperación incluye reclaim de leases vencidos, fencing de publishers obsoletos, detección de mensajes atascados, reconciliación de confirmaciones ambiguas, backup/restore y replay controlado. No purgar eventos/outbox antes de la ventana de retención, auditoría y confirmación de consumidores establecida por policy. El aislamiento tenant se aplica en claim, lectura, métricas, redrive y administración; el dispatcher no recibe permisos globales implícitos.

### 10.4 Observabilidad y pruebas obligatorias

Medir backlog/edad máxima, throughput, retries, dead-letter, lease expirations, publish latency, gaps por agregado y lag por consumidor. Correlacionar message/event/aggregate/tenant IDs sin exponer payload sensible.

Tests mínimos: rollback entre mutación/event/outbox; commit seguido de caída antes de publicar; destino acepta pero ACK se pierde; dispatcher duplicado y lease expirado; worker antiguo intenta confirmar; N+1 antes de N; consumidor recibe duplicados/reordenados/gaps; mismo event_id con payload distinto; poison message y redrive autorizado; restore/replay; aislamiento cross-tenant. Estos criterios son objetivos contractuales, no evidencia de Outbox, dispatcher, broker, Inbox ni entrega implementados.
