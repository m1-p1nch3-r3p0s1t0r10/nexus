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

Una `Task` representa trabajo lógico. Una `Execution` representa un intento concreto. Un retry crea un nuevo intento asociado a la misma tarea; no sobrescribe la historia.

Campos mínimos de Execution: `id`, `task_id`, `attempt`, `status`, `agent_id`, `agent_version_id`, `project_version_id`, `runtime_id`, `lease_owner`, `lease_expires_at`, `heartbeat_at`, `started_at`, `finished_at`, `correlation_id`, `input_hash`, `result_ref`, `error_code`. Restricción única recomendada: `(task_id, attempt)`. Estados de ejecución y tarea son distintos.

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
