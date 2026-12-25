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

### 5.1 Identidad, delegación y autorización en eventos

- `actor_ref` identifica al principal autenticado que originó el comando (humano, servicio o agente), mediante referencia opaca y estable; nunca contiene token, email, nombre ni claims sin filtrar.
- Cuando la operación se ejecuta bajo delegación, el envelope incluye `effective_principal_ref`, `workload_ref` cuando aplique y `delegation_chain_ref` como referencias auditables. `authorization_context_ref` enlaza el contexto íntegro validado por NEXUS (tenant, audience, scopes, recurso, propósito, expiración y versión de policy) sin copiar credenciales ni convertir el evento en un grant.
- Para operaciones del sistema, `actor_ref` representa un ServicePrincipal explícito; no se omite ni se suplanta con el worker que entrega el mensaje. El principal que publica/consume el evento se registra por separado en telemetría operacional.
- Las referencias de identidad y autorización son evidencia de procedencia, no autorización vigente. Cada consumidor valida tenant, integridad, audience y estado del recurso; antes de un efecto protegido vuelve a evaluar membership, grants, delegación, policy y revocación vigentes.
- `causation_id` identifica el comando o evento inmediato que produjo el hecho; `correlation_id` agrupa el flujo completo. La cadena de delegación no se reconstruye a partir de texto del payload ni de headers aportados por el runtime.

Los eventos representan hechos ya confirmados. Cuando una mutación requiera publicación durable, guardar evento/outbox en la misma transacción que el cambio. Entrega at-least-once; consumidores deduplican por event_id y toleran reordenamiento cuando el contrato lo permita.

### 5.2 Diferencia entre eventos de runtime y eventos de dominio

Los eventos de runtime pertenecen al contrato del adapter y usan su propio `contract_version`, secuencia por Attempt e identidad del emisor. Son observaciones o solicitudes no autoritativas. Los DomainEvents usan `schema_version`, identifican la raíz de agregado y solo se emiten después de una transición canónica aceptada por Kernel. No se reutiliza un identificador ni se convierte un evento de runtime en DomainEvent por copiar su payload; Kernel valida y produce un hecho nuevo con `causation_id` hacia la observación aceptada.

### 5.3 Aceptación asíncrona de comandos

Cuando un comando inicia coordinación durable o trabajo que no termina dentro de la request, la API responde `202 Accepted` con un envelope estable que incluye `command_id`, `command_type`, `resource_ref`, `accepted_at`, `status` inicial, `correlation_id` y una referencia consultable de estado/progreso cuando exista. El 202 confirma que NEXUS aceptó y registró el comando; no confirma ejecución, terminación, cancelación ni éxito del efecto externo. El cliente consulta el recurso/estado canónico y no infiere finalización del código HTTP.

Una repetición idempotente devuelve la referencia y el resultado de aceptación originales; no crea un segundo coordinador ni duplica efectos. Misma clave con hash distinto produce conflicto. Si la API no puede confirmar si el comando fue registrado, devuelve un error/referencia de correlación que permita reconciliar; no invita a repetir con una clave nueva. Los endpoints concretos, schemas y políticas de retención deben publicarse antes de habilitar cada comando.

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


## 11. Versionado, compatibilidad y ciclo de vida de contratos HTTP

### 11.1 Versiones y reglas de cambio

- La versión mayor pública se expresa en el path (/api/v1). La versión del documento/OpenAPI y la versión del producto no sustituyen la versión del contrato HTTP.
- Un cambio es incompatible si elimina o renombra campos/rutas, cambia tipos o unidades, estrecha validaciones, altera códigos/semántica de errores, cambia ordenación/paginación o modifica efectos/estados observables. Requiere nueva versión mayor o endpoint nuevo.
- Cambios aditivos son compatibles solo si los clientes toleran campos desconocidos y no dependen del orden de propiedades. No convertir un campo opcional en obligatorio ni cambiar silenciosamente defaults.
- Las respuestas conservan semántica dentro de una versión mayor. Los campos deprecados permanecen funcionales durante la ventana publicada.
- No reutilizar identificadores, enums ni significados retirados. Los enums extensibles requieren que clientes manejen valores desconocidos de forma segura; si no pueden, el contrato fija el conjunto cerrado y versiona cambios.
- Cada release publica OpenAPI versionado, changelog, fecha de disponibilidad, ventana de soporte, fecha de sunset y guía de migración. La política de soporte (versiones simultáneas y duración) debe aprobarse y publicarse; este estándar no inventa una duración global.

### 11.2 Deprecación y retirada

La deprecación requiere owner, motivo, consumidores conocidos, alternativa, fecha de anuncio, fecha mínima de retirada, métricas de uso y plan de migración. Cuando aplique, enviar los headers Deprecation y Sunset y enlazar documentación de migración. Retirar solo tras cumplir la ventana aprobada, comunicar a consumidores afectados y comprobar telemetría de uso. Una vulnerabilidad crítica puede exigir retirada acelerada mediante proceso de incidente, con justificación y comunicación auditables.

### 11.3 OpenAPI y control de cambios

OpenAPI es artefacto generado desde la versión concreta de la aplicación, no una especificación manual divergente. CI debe:
1. generar y validar OpenAPI desde build reproducible;
2. detectar cambios incompatibles frente al artefacto de la versión base;
3. exigir aprobación de API owner para excepciones/version bump;
4. validar schemas y ejemplos válidos/ inválidos;
5. ejecutar pruebas provider y consumer contract;
6. publicar el artefacto junto al commit/release y checksum.

La documentación objetivo no reemplaza el OpenAPI observado. Ningún endpoint futuro se anuncia como disponible hasta existir en el artefacto del release.

## 12. Paginación, filtros y orden determinista

- Las colecciones grandes usan cursor opaco, no offsets crecientes como mecanismo primario.
- El orden debe ser explícito, estable y total: incluir un desempate único e inmutable (por ejemplo, ID) para evitar duplicados u omisiones entre páginas.
- El cursor queda ligado a tenant/actor autorizado, filtros normalizados, orden, versión de consulta y, cuando se requiera consistencia, snapshot/watermark. No puede reutilizarse con otro ámbito o query.
- El cursor no revela SQL, claves internas ni datos sensibles; debe ser firmado o protegido contra manipulación, validado y tener expiración definida por policy.
- limit tiene default y máximo publicados por endpoint; valores fuera de rango se rechazan o normalizan según contrato, nunca de forma silenciosa e inconsistente.
- La respuesta de colección define items, next_cursor y has_more (o un envelope equivalente único); no prometer total count si su cálculo es costoso o inconsistente.
- Filtros y sort fields usan allowlists por endpoint. Fechas usan UTC e intervalos explícitos; no concatenar filtros del cliente en SQL.
- Pruebas cubren inserciones concurrentes, borrados, empates de sort, cursor expirado/manipulado y aislamiento tenant.

## 13. Semántica de comandos, concurrencia y reintentos

- GET, HEAD y OPTIONS no producen efectos de dominio. Los comandos usan método/ruta documentados y no se ocultan mutaciones en lecturas.
- PUT representa reemplazo completo idempotente del recurso según contrato; PATCH representa modificación parcial. Debe distinguirse campo omitido, null explícito y valor vacío. La semántica de arrays (reemplazo, merge o append) se define por campo.
- Transiciones de estado son comandos explícitos del Kernel; no se permiten escrituras directas de estado mediante PATCH genérico.
- Para recursos versionados, ETag/If-Match o expected_version implementa concurrencia optimista. Versión obsoleta produce 412 Precondition Failed si se usa HTTP conditional request, o 409 Conflict si el contrato usa conflicto de dominio; no mezclar ambas semánticas.
- Reintentar automáticamente solo métodos/operaciones idempotentes o comandos con clave idempotente válida. Para timeout tras envío, el cliente trata el resultado como incierto y consulta/reconcilia antes de crear otro comando.
- El servidor documenta límites de request, timeout, tamaño de payload, frecuencia y concurrencia por endpoint/plan. Los valores son configuración versionada y visible, no constantes supuestas por clientes.

## 14. Idempotency-Key: alcance y persistencia

La clave se exige en comandos no naturalmente idempotentes y se acepta opcionalmente en otros comandos cuando el contrato lo permita. Su registro persistente contiene principal/tenant, operación, recurso objetivo, key hash, hash canónico del request, estado, resultado/status replayable, timestamps y vencimiento.

- El scope incluye actor autenticado, tenant, método/operación y recurso; una clave no se comparte entre tenants ni endpoints.
- La reserva es atómica antes del efecto. Dos requests concurrentes con la misma clave y mismo hash producen un solo efecto; el segundo espera o recibe conflicto/en-progreso con instrucción de reintento documentada.
- La misma clave con distinto hash produce 409 y alerta de uso incorrecto.
- Los replays devuelven el resultado original de forma segura, respetando autorización vigente para consultar el resultado. No filtrar cuerpos sensibles a otro actor.
- Retención supera la ventana máxima de reintentos y reconciliación definida para la operación; no se purga una clave mientras exista un efecto externo incierto.
- Los estados terminales, errores retryable y expiración tienen reglas explícitas. La expiración no autoriza repetir un efecto externo cuyo resultado no se haya reconciliado.
- Idempotencia de API no implica exactly-once en proveedores externos; cada adapter define su clave/reconciliación o bloquea retry ante OUTCOME_UNKNOWN.

## 15. Errores, rate limits y operación del cliente

El envelope de error usa nombres estables y campos tipados. code es una taxonomía legible por máquina, no texto libre; message es saneado y no debe ser parseado por clientes. details solo contiene campos permitidos por schema y nunca stack traces, SQL, tokens o datos de otros tenants.

- 400: sintaxis/encoding/request envelope inválido.
- 401: autenticación ausente o inválida; incluir WWW-Authenticate cuando aplique.
- 403: autenticado pero no autorizado.
- 404: inexistente o no visible, según política anti-enumeración.
- 409: conflicto de dominio, idempotency-key reutilizada con otro hash o transición incompatible.
- 412: precondición HTTP (If-Match) no satisfecha.
- 413: payload demasiado grande.
- 415: media type no soportado.
- 422: contenido válido sintácticamente pero inválido contra schema/regla de dominio.
- 429: cuota/rate limit; incluir Retry-After cuando exista una ventana de reintento segura.
- 5xx: fallo no atribuible al request; respuesta con correlation_id y retryable veraz.

Los límites se aplican por actor/tenant, credencial, endpoint y coste/riesgo cuando corresponda; no confiar en IP como única identidad. Documentar headers de cuota cuando estén habilitados. El cliente respeta Retry-After, usa backoff con jitter y no reintenta comandos no idempotentes sin clave/reconciliación.

## 16. Correlación, trazabilidad y privacidad

X-Correlation-ID se valida por longitud/charset y se genera si falta; nunca se usa como identidad o autorización. Se propaga a logs, spans, eventos y llamadas downstream. traceparent se acepta según W3C Trace Context y se sanea; no debe transportar secretos ni PII.

Logs y errores registran actor/tenant/resource IDs seudónimos cuando sea posible, ruta template, versión de contrato, status, latency y correlation/trace IDs. No registrar Authorization, cookies, API keys, Idempotency-Key en claro, prompts privados, payloads completos ni documentos sensibles. La retención y acceso a telemetría siguen las políticas de privacidad y auditoría.

## 17. Seguridad del contrato y pruebas de conformidad

Cada endpoint declara autenticación requerida, scopes/acciones, ownership y reglas tenant, clasificación de datos, límites, idempotencia, concurrencia, códigos de error, efectos secundarios y política de retry. Las rutas administrativas y de soporte tienen autorización separada y auditoría.

Suite mínima: schema fuzzing y límites; mass assignment; IDOR/BOLA y cross-tenant; replay; concurrencia; idempotency collision; ETag stale; cursor tampering/expiry; rate limit; error redaction; deprecation headers; compatibilidad N/N-1; contract tests con consumidor; OpenAPI diff. Las pruebas deben ejecutarse contra la implementación y stores reales pertinentes, no solo mocks.

Estos apartados son contratos objetivo. El inventario API Contracts — baseline, el OpenAPI de la aplicación ejecutada y IMPLEMENTATION-STATUS.md siguen siendo la fuente para determinar qué está disponible hoy.
