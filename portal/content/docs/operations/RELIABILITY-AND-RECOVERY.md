# Fiabilidad, recuperación e idempotencia

**Estado:** diseño objetivo para S06–S07; algunos fundamentos existen en el baseline, pero no equivalen a ejecución durable.

## 1. Objetivos

- No perder trabajo aceptado por una caída de proceso.
- No duplicar efectos externos por reintentos.
- Recuperar tareas abandonadas con evidencia.
- Mantener PostgreSQL como autoridad.
- Hacer observable cada transición y cada intento.

Los SLO se fijarán cuando exista carga representativa. No declarar porcentajes de disponibilidad sin medición.

## 2. Task frente a Execution

Una `Task` representa trabajo lógico. Una `Execution` es el agregado durable que materializa una planificación/snapshot concreto de esa Task. Una `ExecutionAttempt` es cada intento técnico inmutable dentro de esa Execution; un retry técnico crea un nuevo Attempt, no una Execution nueva. Una replanificación o cambio semántico de snapshot crea una nueva Execution. `RuntimeInstance` representa el proceso efímero y `Lease`/fencing representa propiedad temporal, no estado de dominio.

La cancelación sigue la misma separación de ownership: Task entra en `cancellation_requested` al aceptar CancelTask; cada Execution afectada entra en `CANCELLATION_REQUESTED` al aceptar CancelExecution y su Attempt activo usa `CANCELLING`. Execution solo queda `CANCELLED` tras confirmar terminación del runtime y reconciliar efectos externos; si queda incertidumbre, se conserva `OUTCOME_UNKNOWN`. Task solo cierra su cancelación después de reconciliar todas las Executions requeridas. No existe commit atómico entre esas raíces.

Campos mínimos de Execution: `id`, `task_id`, `status`, referencias/digests del snapshot, `created_at`, `updated_at`, `correlation_id` y versión del agregado. Campos de ExecutionAttempt: `id`, `execution_id`, secuencia/número, `status`, `agent_version_id`, `runtime_instance_id`, `lease_id`/fencing metadata, `heartbeat_at`, `started_at`, `finished_at`, `input_hash`, `result_ref`, `error_code` y provenance. Restricción única recomendada: `(execution_id, attempt_number)` y unicidad de identidad de snapshot según contrato. Estados de Task, Execution, Attempt y RuntimeInstance son máquinas separadas; véase [Domain Model](../architecture/DOMAIN-MODEL.md) y [Execution Plane](../execution/EXECUTION-PLANE.md).

## 3. Outbox y entrega de eventos

1. La transacción del Kernel persiste cambio de estado y evento/outbox.
2. Un dispatcher reclama mensajes pendientes con lease.
3. Publica con `event_id` estable.
4. Marca entrega tras confirmación.
5. Si cae después de publicar y antes de marcar, puede publicar otra vez.
6. Los consumidores deduplican por `event_id`.

La semántica es al menos una vez. No prometer exactly-once distribuido. Los handlers deben ser idempotentes.

## 4. Leases, heartbeat y recuperación

- El worker adquiere lease mediante operación atómica y con vencimiento.
- Renueva heartbeat a intervalos menores que el TTL.
- Si expira, un reconciler marca intento como `lost`/`timed_out` según evidencia y policy.
- Antes de relanzar, verifica si existe efecto externo incierto.
- El worker antiguo pierde autoridad al expirar el lease; escrituras finales validan `lease_owner` y fencing token/version.
- El fencing token evita que un worker pausado escriba después de que otro adquiera la tarea.

## 5. Política de reintentos

| Clase | Ejemplo | Acción |
|---|---|---|
| Transitorio seguro | 429, conexión rechazada antes de enviar | Backoff exponencial con jitter |
| Límite temporal | Timeout sin efecto externo conocido | Reconciliar y luego retry limitado |
| Permanente | Schema inválido, permiso denegado | No retry automático |
| Presupuesto | Coste/tokens excedidos | Detener y requerir decisión |
| Efecto incierto | Timeout tras enviar correo/commit | No repetir; reconciliar o approval |
| Worker perdido | Heartbeat expirado | Marcar intento y aplicar recovery policy |

Todos los retries tienen máximo de intentos, deadline total, presupuesto y causa registrada. No usar retry infinito.

## 6. Idempotencia de comandos

El registro idempotente debe incluir scope (tenant/actor), método, ruta/operación, clave, hash del body, estado, respuesta, timestamps y expiración.

1. Validar identidad y permisos.
2. Reservar la clave con constraint único antes de ejecutar.
3. Si está `completed` y el hash coincide, reproducir respuesta.
4. Si está `in_progress`, devolver estado/conflicto controlado; no ejecutar otra vez.
5. Si el hash no coincide, devolver `409`.
6. Confirmar resultado junto con el efecto local cuando sea posible.
7. Definir recuperación de reservas abandonadas sin repetir efectos externos.

No se encontró implementación de `Idempotency-Key` ni un registro idempotente en el baseline. Por tanto, no existe garantía de idempotencia para comandos y ninguna acción externa irreversible debe depender de una deduplicación que aún no está implementada.

## 7. Matriz de fallos

| Fallo | Resultado esperado | Recuperación |
|---|---|---|
| API reinicia antes de commit | No existe cambio aceptado | Cliente reintenta con misma clave |
| API cae después del commit | Estado y outbox existen | Dispatcher continúa |
| Dispatcher cae tras publicar | Puede haber duplicado | Consumer deduplica |
| Worker muere | Lease expira | Reconciler decide retry |
| Qdrant no disponible | Memoria canónica se conserva | Reindexación posterior |
| Redis no disponible | Se degrada coordinación | No perder estado canónico |
| Modelo no disponible | Ejecución falla/reintenta según policy | Fallback configurado |
| Tool con efecto incierto | Estado `reconciliation_required` | Consulta externa o aprobación |
| PostgreSQL no disponible | No aceptar mutaciones | Readiness falla; restaurar DB |

## 8. Pruebas de recuperación

Matar API antes/después de commit; matar dispatcher entre publish y ack; matar worker durante ejecución; expirar lease y probar fencing; desconectar Qdrant y reindexar; desconectar Redis; simular 429/timeout/resultado incierto; restaurar backup en entorno aislado. Registrar escenario, versión, resultado esperado, evidencia y limitaciones.


## 9. Recuperación determinista después de reinicio o restauración

La recuperación es un procedimiento de reconciliación, no un simple reinicio de procesos. PostgreSQL conserva el estado canónico; Redis, Qdrant, leases, colas y caches no pueden promoverse a autoridad durante un restore.

### 9.1 Punto consistente y restauración de PostgreSQL

- Definir por perfil RPO/RTO para cada clase de datos y un punto de recuperación común entre PostgreSQL y artefactos. Registrar backup ID, timeline/WAL LSN o punto PITR, versión de esquema, commit de aplicación y manifiesto de artefactos.
- Para PITR, exigir backup base válido y continuidad de WAL archivado hasta el objetivo elegido; validar timeline y evitar restauraciones parciales que mezclen transacciones incompatibles.
- Restaurar primero en entorno aislado/quarantined, sin workers, dispatchers, webhooks ni egress de herramientas. Verificar integridad referencial, constraints, conteos/consistencia de agregados, auditoría, tombstones y migraciones antes de habilitar tráfico.
- Aplicar migraciones solo desde una versión aprobada y compatible con el binario que se va a arrancar. No ejecutar create_all como sustituto de migraciones ni saltar fases expand/contract.
- No aceptar mutaciones hasta completar validación y autorización explícita de reanudación.

### 9.2 Artefactos y consistencia cross-store

Cada artefacto canónico se referencia por ID/version, tenant, clasificación, checksum, tamaño, MIME y ubicación/version inmutable. El backup debe preservar object versions y manifiestos. Después de restaurar, verificar que cada referencia activa resuelve a bytes cuyo checksum coincide; referencias faltantes o divergentes se ponen en cuarentena y bloquean la Execution dependiente.

El manifiesto de recuperación enlaza el punto PostgreSQL con el conjunto de versiones de artefactos. Si los stores no permiten snapshot coordinado, definir ventana/estrategia de consistencia y reconciliar objetos creados después del punto DB o referencias DB sin objeto. No asumir atomicidad distribuida.

### 9.3 Redis, colas, leases y fencing

Redis se reconstruye desde el estado canónico y mensajes durables confirmados; no restaurar locks, leases, claims, heartbeat, rate-limit counters ni grants efímeros como si fueran autoridad vigente. Al entrar en recovery, invalidar todas las generaciones de fencing anteriores y emitir una nueva época de recuperación. Ningún worker anterior puede confirmar escrituras aunque reaparezca después de una partición.

Las colas volátiles se reconstruyen desde Outbox/estado canónico; no se reinyectan ciegamente mensajes capturados en una copia de Redis. Los claims/leases quedan sin dueño hasta que el reconciler los vuelva a asignar con fencing nuevo.

### 9.4 Qdrant y otros índices derivados

Qdrant se trata como índice derivado. Mantener inventario de fuente canónica, versión de esquema/colección, modelo de embedding, versión/configuración, dimensión y digest de cada pipeline. Tras restore, marcar colecciones como stale/unavailable hasta verificar consistencia o reconstruir desde registros canónicos con ACL/tenant. No permitir retrieval parcial que omita filtros de autorización. Comparar conteos, IDs, tenant scope y checksums/metadatos; registrar diferencias y fecha de watermark. La reindexación debe ser idempotente y reanudable.

### 9.5 Reconciliación de Execution, Attempt y Outbox

1. Congelar nuevos starts y efectos externos; mantener Control Plane en modo recovery.
2. Revalidar Tasks/Executions/Attempts contra el punto recuperado, audit trail, Outbox/Inbox y evidencia del proveedor/runtime.
3. Tratar Attempts que estaban claimed, starting, running, cancelling o con heartbeat vencido en el corte como OUTCOME_UNKNOWN hasta demostrar terminación o ausencia de efecto. No inferir fallo ni reintentar por ausencia de heartbeat.
4. Reconciliar operaciones externas por idempotency key y consulta al proveedor cuando exista. Si no puede determinarse el resultado, mantener bloqueo y escalar; no replay ciego.
5. Volver a publicar Outbox solo con event_id estable y deduplicación Inbox; distinguir mensajes ya aceptados por destino de los no publicados. La restauración puede causar redelivery; at-least-once sigue siendo la garantía.
6. No restaurar approvals, credentials, tool grants, sessions ni memberships revocados después del backup. Aplicar un journal/tombstone de revocaciones y borrados posterior al punto restaurado antes de habilitar acciones.
7. Invalidar snapshots/caches de policy para enforcement nuevo; conservar referencias históricas para auditoría, pero reautorizar cada efecto contra la policy vigente.
8. Verificar que Tasks canceladas no se reactivan, Attempts terminales no se reabren, leases antiguos no recuperan autoridad y los efectos externos inciertos no se duplican.

### 9.6 Criterios de salida de recovery

La reanudación requiere aprobación de incident commander y owners de datos/seguridad, evidencia de integridad DB+artefactos, migraciones compatibles, revocaciones aplicadas, stores derivados frescos o deshabilitados de forma segura, outbox reconciliado, inventario de outcomes inciertos, fencing renovado, smoke tests y registro de RPO/RTO real. Si una comprobación falla, mantener modo degradado o cuarentena; no degradar silenciosamente controles.

Pruebas obligatorias: PITR con WAL; backup incompleto/corrupto; mismatch DB/artefacto; Redis perdido; Qdrant reconstruido; caída durante reindexación; Attempt activo en el punto de corte; Outbox aceptado sin ack local; revocación posterior al backup; borrado/tombstone posterior; worker antiguo que reaparece; restore repetido idempotente. Todo drill registra commit, versiones, dataset sintético, evidencia, duración, RPO/RTO, desviaciones y aprobadores.

Este contrato es objetivo. El baseline no demuestra backups automatizados, WAL/PITR, object versioning coordinado, reconstrucción operativa de Redis/Qdrant, reconciler, fencing recovery ni restore drills.


## 10. Consistencia operativa entre stores y reconstrucción de índices

### 10.1 Garantías y autoridad

PostgreSQL conserva el estado canónico y la generación deseada. La transacción de dominio escribe el cambio y su Outbox en conjunto. La publicación Outbox es at-least-once; los consumidores deben ser idempotentes mediante Inbox/event ID y secuencia por agregado. No existe garantía exactly-once distribuida. Qdrant y Redis son proyecciones derivadas y reconstruibles; no deciden permisos, borrado ni versión vigente.

### 10.2 Versionado, fencing y orden

Cada evento lleva event_id, aggregate_id, aggregate_sequence, source_version, index_generation, tenant/scope y tipo de operación. El consumidor registra la última secuencia/generación aplicada y rechaza duplicados, eventos atrasados y generaciones que ya no son deseadas. Los writes a Qdrant usan identidad determinista y condición/fencing equivalente para impedir que un worker antiguo sobrescriba una versión nueva. La secuencia no sustituye la revalidación canónica.

Una actualización marca la versión previa como `superseded` y establece la nueva generación deseada en PostgreSQL. Una eliminación aprobada crea `DELETE_PENDING`/tombstone, incrementa generation y escribe Outbox en el mismo commit canónico; el deny comienza desde ese commit, antes de la purga. Legal hold impeditivo mantiene el caso abierto y bloquea la purga física, sin permitir uso adicional fuera de policy. En cualquier carrera, el tombstone prevalece; workers comprueban versión/estado antes y después del write y antes del ack. Si PostgreSQL o autorización no están disponibles, no se publica ni sirve el dato.

### 10.3 Dispatcher, Inbox, poison messages y redrive

El dispatcher reclama mensajes con lease y fencing, publica y registra ack; un ack ambiguo puede provocar redelivery, por lo que el consumidor deduplica. Errores transitorios tienen retry/backoff; poison messages pasan a DLQ/quarantine con evidencia y alerta. El redrive es una operación privilegiada y auditada, preserva event ID y payload original, y vuelve a ejecutar validaciones de tenant, versión, tombstone y policy. No se edita manualmente un mensaje para hacerlo pasar. Checkpoints hacen reanudable el procesamiento y evitan pérdida silenciosa.

### 10.4 Freshness, cache e index cutover

El estado canónico declara `desired_generation`; cada proyección reporta `applied_generation` y watermark. Retrieval solo usa una generación completa, autorizada y compatible con la source version vigente. Nunca sirve una source version `superseded`, tombstoned o `DELETE_PENDING` para ocultar lag de indexación. Redis incluye tenant/scope/principal o ACL digest, policy/source version y generación; cada hit revalida autorización y tombstone. TTL no reemplaza invalidación ni revocación. Si no se demuestra frescura/permiso, se omite el resultado o se falla cerrado.

Un backfill/reindex registra snapshot y high-water mark, procesa el snapshot, consume eventos posteriores hasta alcanzar el watermark y hace cutover bajo fencing. Se valida integridad, conteos, versiones, ACL, tombstones y consultas negativas antes de retirar la generación anterior. La generación anterior puede mantenerse físicamente para rollback/recovery, pero no se expone a retrieval si su source version fue superseded, borrada o restringida. Los eventos concurrentes con cutover se ordenan por secuencia y no hacen rollback de generación.

### 10.5 Restauración coordinada

El orden obligatorio de recuperación es: restaurar PostgreSQL a punto consistente; aplicar ledger posterior de tombstones, revocaciones, restricciones, legal holds y cambios de retención; mantener retrieval y workers bloqueados; reconstruir Outbox/Inbox desde evidencia durable; reconstruir Redis vacío y Qdrant desde canónicos reconciliados; ejecutar reconciliación de versiones y generaciones; verificar consultas negativas, estados de purga y permisos; habilitar consumidores; finalmente reabrir tráfico gradualmente. Los objetos retenidos por backup expiry/legal hold permanecen inaccesibles y no se reindexan. Ningún snapshot derivado se restaura como autoridad. La secuencia se integra con §9 y no permite resurrección por replay, backup o backfill.

### 10.6 SLI, SLO y pruebas

Instrumentar profundidad y edad del Outbox, tiempo de publicación, lag por consumidor/store, duplicados, eventos fuera de orden, retries, DLQ, generaciones stale, duración de backfill/cutover, propagación de tombstone/cache invalidation y tasa de retrieval degradado. Los SLO numéricos y presupuestos de error quedan pendientes de medición representativa y aprobación; no se declaran objetivos arbitrarios.

Pruebas bloqueantes: crash después de commit y antes de publish; publish con ack perdido; duplicate/out-of-order delivery; worker viejo tras lease expiry; actualización concurrente con delete; tombstone durante reindex; poison message y redrive; DLQ persistente; Redis invalidation fallida; Qdrant outage; backfill con writes concurrentes; cutover interrumpido; restore desde backup anterior a borrado/revocación; y verificación de que ningún dato stale/no autorizado llega al prompt. El baseline no demuestra dispatcher, Inbox, DLQ, fencing de indexación, watermarks, cache de memoria ni recovery operativo.
