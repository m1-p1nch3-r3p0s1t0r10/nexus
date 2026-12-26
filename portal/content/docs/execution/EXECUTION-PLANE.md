# Execution Plane — diseño operativo y contratos

**Estado:** arquitectura objetivo. El baseline actual no incluye scheduler durable, workers aislados ni sandbox de producción. Este documento especifica el comportamiento requerido antes de habilitar ejecución autónoma.

## 1. Propósito y límites

El Execution Plane convierte tareas aprobadas en intentos controlados. No es autoridad de negocio: recibe trabajo elegible desde el Control Plane, ejecuta dentro de límites explícitos y devuelve resultados para validación del Kernel.

Responsabilidades:
- reclamar trabajo y administrar concurrencia;
- crear una Execution durable y un registro append-only por cada ExecutionAttempt;
- fijar versiones de proyecto, agente, skill, tool, modelo y contratos;
- provisionar y terminar runtimes aislados;
- imponer límites de CPU, memoria, disco, red, tiempo, tokens, coste y llamadas;
- capturar logs, métricas, artefactos y resultados;
- recuperar fallos sin duplicar efectos externos.

No debe:
- modificar directamente estados canónicos;
- recibir secretos globales o credenciales del operador;
- montar el socket Docker, home del host o filesystem irrestricto;
- confiar en prompts, output de modelos o mensajes de cola;
- reintentar efectos externos inciertos sin reconciliación.

## 2. Modelo de ejecución

| Entidad | Significado | Mutabilidad |
|---|---|---|
| Task | Unidad lógica de trabajo dentro de una misión | Estado gobernado por Kernel |
| Execution | Solicitud concreta de ejecutar una Task bajo snapshots fijados | Registro durable; identidad estable |
| ExecutionAttempt | Un intento numerado de una Execution | Historial append-only |
| RuntimeInstance | Proceso/contenedor efímero asignado a un intento | Ciclo de vida temporal |
| Lease | Propiedad temporal de un intento por un worker | Renovable y expirable |
| Artifact | Salida referenciada por metadata, checksum y ACL | Versionado/inmutable |
| Checkpoint | Estado recuperable validado por runtime | Versionado y condicionado por capacidad |

Una Task puede tener varias Executions por replanificación explícita. Una Execution puede tener varios Attempts por política de retry. No sobrescribir intentos previos. La creación de una nueva Execution representa una nueva decisión de negocio/plan; un retry técnico crea un nuevo Attempt dentro de la misma Execution.

## 3. Máquina de estados propuesta y propiedad del estado

Las máquinas de estado de Task, Execution, ExecutionAttempt y RuntimeInstance son distintas. No reutilizar un único campo `status` para representar entidades diferentes.

- **Task:** estado de negocio gobernado exclusivamente por el Kernel. El resultado de una Execution/Attempt es evidencia de entrada; nunca cambia Task directamente. La taxonomía de Task se referencia en [Domain Model](../architecture/DOMAIN-MODEL.md); sus transiciones deben formalizarse en contratos del Kernel antes de migraciones.
- **Execution (agregado durable):** `QUEUED → ACTIVE → VALIDATING → SUCCEEDED`. `ACTIVE` cubre uno o más attempts y no expone estados internos del worker. Estados no exitosos o de control: `RETRY_WAIT` (hay retry autorizado pendiente), `CANCELLATION_REQUESTED` (cancelación aceptada y coordinación en curso), `CANCELLED`, `FAILED` (política agotada o fallo no reintentable), `REJECTED`, `EXPIRED` (no comenzó antes de su fecha límite de elegibilidad) y `OUTCOME_UNKNOWN` (hay efecto externo sin reconciliar). Desde `QUEUED`, `ACTIVE` o `RETRY_WAIT`, una cancelación aceptada pasa a `CANCELLATION_REQUESTED`; solo termina en `CANCELLED` cuando runtime y efectos externos están reconciliados, o permanece/termina en `OUTCOME_UNKNOWN` si persiste incertidumbre. `RETRY_WAIT → ACTIVE` solo mediante decisión del orquestador/Kernel según policy; no crear un attempt por el mero redelivery de un mensaje.
- **ExecutionAttempt (historial append-only):** `PENDING → CLAIMED → STARTING → RUNNING → CANCELLING → VALIDATING → SUCCEEDED`. Ramas terminales: `FAILED`, `CANCELLED`, `TIMED_OUT`, `REJECTED`, `LOST` y `OUTCOME_UNKNOWN`. `CANCELLING` es transitorio; la cancelación no se considera completada hasta verificar la terminación o registrar un resultado incierto. Un attempt terminal nunca se reabre ni se sobrescribe.
- **RuntimeInstance (recurso efímero):** `PROVISIONING → READY → RUNNING → STOPPING → TERMINATED`; `FAILED` y `UNKNOWN` son resultados alternos. Su estado describe el proceso/contenedor, no el estado canónico de Execution ni Task.
- **Lease/fencing:** es un registro de propiedad temporal ortogonal, no un estado de ejecución. Un lease puede expirar mientras el runtime siga vivo. Solo el fencing token vigente puede confirmar escrituras.

Mapeo obligatorio: `succeeded` del runtime pasa a `VALIDATING`, nunca directamente a `SUCCEEDED` de Execution; `failed`, `cancelled`, `timed_out` y `rejected` producen el outcome correspondiente del Attempt, y la policy decide retry/estado agregado; `unknown`/`unknown_outcome` produce `OUTCOME_UNKNOWN` y bloquea retry hasta reconciliar. `EXPIRED` es una decisión del Control Plane antes de iniciar, no un resultado que el runtime pueda declarar.

Un attempt fallido no cambia automáticamente la Task a READY. El Kernel aplica una transición autorizada según policy, límite de intentos y resultado de reconciliación. La cancelación es una intención durable que debe propagarse al runtime y verificarse.

## 4. Protocolo de claim y lease

1. Dispatcher publica un identificador de trabajo, nunca autoridad ni secretos.
2. Worker solicita claim con identidad de servicio.
3. El Control Plane valida elegibilidad, policy, concurrencia y versión esperada.
4. Se reserva el intento y se incrementa un fencing token monotónico.
5. Worker recibe lease, expiración, snapshot y presupuesto mínimo.
6. Heartbeat renueva lease si el worker sigue autorizado.
7. Cada escritura de resultado incluye fencing token; tokens antiguos son rechazados.
8. Al expirar lease, reconciliador inspecciona runtime y efectos antes de reasignar.

La expiración no demuestra que el proceso anterior terminó. Nunca permitir que un worker con fencing token obsoleto confirme resultados.

## 5. Retries, idempotencia y efectos inciertos

Clasificar fallos como transitorios, permanentes, cancelación, timeout, límite de presupuesto o resultado incierto. Aplicar backoff exponencial con jitter y máximo de intentos; no reintentar errores de autorización, schema o policy sin cambio explícito.

Cada llamada con efecto externo lleva operation ID e idempotency key vinculados a actor, tenant, tool, operación y hash canónico del payload. Si el proveedor no ofrece idempotencia, registrar estado `unknown` y ejecutar reconciliación (consulta de estado, búsqueda por referencia o intervención humana). Nunca asumir que timeout equivale a fallo.

## 6. Sandbox y capacidades

Perfil de runtime debe declarar:
- identidad de servicio efímera;
- usuario no privilegiado, root filesystem de solo lectura cuando sea viable;
- workspace temporal por intento y límites de almacenamiento;
- red saliente bloqueada por defecto con allowlist de destinos;
- sin Docker socket, host mounts ni credenciales heredadas;
- CPU, RAM, procesos, duración, concurrencia y tamaño de salida;
- credenciales de alcance mínimo inyectadas por operación y retiradas al finalizar;
- destrucción verificable y limpieza de temporales.

El contenedor por sí solo no es prueba suficiente de aislamiento. La implementación requiere threat review y pruebas negativas del runtime.

## 7. Abstracción de runtime

Execution Plane invoca runtimes mediante el contrato neutral de NEXUS y no mediante APIs directas de un framework. El Runtime Manager resuelve un adaptador elegible antes del inicio; la ejecución fija adapter ID/versión, runtime/build, contrato, extensiones y capacidades negociadas. El adaptador no puede cambiar permisos, estados canónicos, presupuestos ni políticas. Solicitudes de herramientas y memoria se enrutan por gateways gobernados. Capacidades no soportadas bloquean el inicio si son obligatorias. Véanse [Framework-Agnostic Agent Architecture](../architecture/FRAMEWORK-AGNOSTIC-AGENT-ARCHITECTURE.md) y [Agent Runtime Contracts](../agents/AGENT-RUNTIME-CONTRACTS.md).

## 8. Contrato mínimo de resultado

Todo resultado debe incluir `execution_id`, `attempt_id`, `fencing_token`, estado terminal, timestamps UTC, versión del contrato, resumen saneado, referencias de artefactos, métricas de uso, correlation ID y evidencia de validación. Validar schema, tamaño, MIME, checksum, ACL y criterios de aceptación antes de aceptar el resultado.

Los `artifact_refs` entregados por Runtime son referencias no confiables, no publicación canónica. El Storage Adapter recibe cada objeto en staging/quarantine con tenant, Execution, Attempt y límites asociados; verifica ownership, digest calculado por el servidor, tamaño real, MIME detectado, clasificación, ACL y análisis de contenido requerido por policy. Solo después de validar y promover el objeto a una versión inmutable puede el Kernel aceptar su referencia como parte del resultado. El runtime no puede elegir tenant, owner, clasificación, ACL, URL pública ni estado de publicación. Una referencia inválida rechaza el resultado correspondiente; un blob staged huérfano se limpia mediante GC seguro sin borrar versiones referenciadas. Las URLs de acceso son temporales y se emiten tras autorización vigente.

## 9. Observabilidad y auditoría

Correlacionar Task → Execution → Attempt → Worker → Model/Tool → Artifact. Emitir eventos para claim, lease renewal/expiry, runtime start/stop, tool invocation, timeout, cancellation, retry, reconciliation y finalización. No registrar prompts, secretos ni documentos completos por defecto.

## 10. Pruebas de aceptación obligatorias

- dos workers compiten por la misma Execution y solo uno obtiene claim válido;
- worker antiguo no puede confirmar tras perder lease;
- reinicio del dispatcher no pierde trabajo outbox;
- mensaje duplicado no produce un segundo efecto;
- timeout después de efecto externo conduce a reconciliación, no retry ciego;
- cancelación termina runtime y revoca credenciales;
- red, filesystem, CPU, RAM y tiempo respetan límites;
- resultado con schema inválido o artefacto no autorizado se rechaza;
- PostgreSQL conserva historial si Redis o Qdrant no están disponibles.

## 11. Secuencia de implementación

1. Separar Task, Execution y Attempt en dominio y migraciones.
2. Implementar outbox transaccional y dispatcher deduplicable.
3. Implementar claim atómico, lease y fencing token.
4. Añadir worker local de desarrollo con identidad de servicio.
5. Añadir runtime adapter y pruebas de aislamiento antes de ejecutar código no confiable.
6. Incorporar cancelación, reconciliación, artefactos y presupuestos.
7. Ejecutar chaos/failure tests y completar release gates.

No marcar esta capacidad como `verified` hasta adjuntar CI, pruebas de concurrencia, evidencia de aislamiento y recuperación reproducible.
## 12. Orquestación durable y motores externos

**Estado:** objetivo; el baseline no incluye motor durable, scheduler ni workers funcionales.

NEXUS mantiene una frontera de orquestación propia y permite que un motor durable externo gestione la mecánica de workflows. La interfaz conceptual DurableEngineAdapter tendrá contratos y schemas versionados antes de implementar adaptadores.

Responsabilidades que permanecen en NEXUS: estado canónico de misión/tarea/ejecución aceptada, permisos y approvals; validación del DAG y snapshots; políticas de retry, presupuestos, límites, auditoría y reconciliación; aceptación/rechazo de resultados.

Responsabilidades delegables: historial técnico de workflow, timers, señales, espera/reanudación, coordinación durable de pasos y recuperación del proceso. Los IDs externos se almacenan como referencias junto con adapter/version; nunca son identidad primaria de misión o ejecución.

### 12.1 Semántica de entrega y efectos
Asumir entrega al menos una vez cuando motor o cola puedan repetir trabajo. Cada paso con efecto externo debe definir clave idempotente, hash canónico de solicitud, reserva/resultado atómico cuando NEXUS controla el efecto, conflicto por misma clave con payload distinto y estado de reconciliación cuando haya timeout después del envío. Reconciliar antes de reintentar si el proveedor no ofrece idempotencia fiable.

No declarar exactly-once end-to-end. Separar retry técnico, retry de negocio y nueva ejecución. Los retries deben tener máximo, backoff, jitter y clasificación de errores. Nunca reintentar ciegamente efectos externos inciertos.

### 12.2 Versionado y replay
Cada ejecución fija workflow/plan version, project snapshot, agent/skill/tool versions, model profile, runtime/adapter, policy version, input hash y límites. Cambios posteriores no reescriben snapshots activos. Distinguir replay de historial, reejecución de pasos puros y repetición de efectos externos; estos últimos requieren deduplicación o reconciliación.

### 12.3 Criterios de selección
La prueba comparativa debe incluir caída de worker/dispatcher, mensaje duplicado, señal tardía, cancelación, timeout con efecto externo incierto, cambio de versión, rollback, aislamiento de tenants y recuperación desde backup. Registrar latencia, throughput, coste, complejidad operativa y esfuerzo de migración. La decisión se formaliza en ADR-009.


## 13. Snapshot de ejecución y reproducibilidad

La creación de una Execution debe fijar un conjunto coherente de referencias inmutables antes de que cualquier worker pueda reclamarla. El snapshot incluye, cuando aplique: versión de proyecto y misión/plan; Task y dependencias relevantes; agente y digest del manifiesto; versiones de skills, tools y schemas; perfil y versión de modelo; adapter/runtime/profile; policy y decision references; clasificación, contexto autorizado, input hash y límites efectivos.

Reglas del snapshot:
- Cada referencia apunta a una versión inmutable o a un objeto direccionado por contenido; no se admite una etiqueta mutable como `latest` como identidad reproducible.
- Registrar digest criptográfico, algoritmo, versión de canonicalización y origen de cada objeto relevante. El hash del input se calcula sobre una representación canónica versionada, no sobre serialización incidental.
- Capturar cada referencia desde una versión publicada e inmutable y registrar el `aggregate_version` observado de cada raíz mutable relevante. No asumir una transacción ACID entre raíces distintas: usar lectura optimista/version fencing, volver a comprobar las versiones antes del commit de Execution y abortar/reintentar si alguna cambió. La coherencia semántica del conjunto debe definirse por las referencias exactas del plan y sus dependencias, no por una lectura parcial de estados mutables.
- Persistir el snapshot y el registro inicial de Execution en una única transacción del agregado Execution. Para contenido en object storage, subir primero a staging con clave tenant-scoped y content-addressed, verificar disponibilidad, checksum, tamaño, clasificación y ACL; después confirmar referencias canónicas. No describir la escritura del blob y el commit PostgreSQL como una transacción atómica distribuida. Los objetos staged sin referencia canónica se consideran huérfanos y se purgan mediante GC con período de gracia, comprobación de referencias y auditoría.
- Una Execution ya creada no cambia su snapshot. Una corrección material o replanificación requiere una nueva Execution. Una nueva versión de policy no reescribe el snapshot: la autorización vigente se reevalúa en cada efecto; si cambia la semántica del trabajo o el conjunto de acciones permitido, el Kernel debe decidir si bloquea, solicita nueva aprobación o crea una nueva Execution.
- Los secretos nunca forman parte del snapshot. Se registran referencias de credenciales efímeras y scopes, con resolución y autorización en tiempo de operación.

La suite debe probar mutación posterior de proyecto/agente/policy, referencias inexistentes, digest incorrecto, carrera de publicación durante snapshot, cambio de `aggregate_version` entre lectura y commit, fallo entre staging de objeto y commit canónico, GC que nunca elimine blobs referenciados y recuperación de snapshots con referencias incompletas.

## 14. Presupuestos de ejecución y reservas

Los presupuestos efectivos se resuelven antes de crear o activar trabajo ejecutable y se aplican de forma acumulativa a todos los límites heredados (organización, proyecto, misión, agente y Execution). Un límite local no puede ampliar el límite de un ancestro. La reserva debe cubrir el consumo máximo permitido o una unidad conservadora definida por policy; la ausencia de un límite requerido bloquea el inicio.

Protocolo mínimo:
1. Calcular la política efectiva y la versión exacta aplicable.
2. En una transacción serializable o mecanismo equivalente de compare-and-swap, comprobar límites y crear reservas con clave idempotente vinculada a tenant, Execution, Attempt, tipo de recurso y ventana.
3. Rechazar reservas duplicadas con payload distinto; la repetición idéntica devuelve el mismo resultado.
4. Antes de cada operación facturable, comprobar y consumir la reserva disponible; nunca confiar en el contador reportado por el runtime.
5. Conciliar uso observado contra unidades reservadas, registrar estimado y cargo confirmado por separado y liberar únicamente el remanente verificable.
6. Si la conciliación es incierta, mantener la reserva en estado pendiente y bloquear gasto adicional que pudiera superar el límite.
7. Registrar actor, decisión, policy version, ledger entries y motivo de denegación sin almacenar datos sensibles innecesarios.

La concurrencia debe probarse con múltiples workers y solicitudes simultáneas contra un presupuesto pequeño: el total comprometido nunca puede superar el límite efectivo. Los tests también deben cubrir retries idempotentes, caída entre reserva/consumo/conciliación, cargos tardíos del proveedor y cambio de policy mientras una reserva está activa. La política de migración de reservas activas debe ser explícita; una policy nueva no reescribe silenciosamente la reserva ya comprometida.

Estos contratos son especificación objetivo; no afirman que existan snapshots transaccionales, ledger, reservas concurrentes ni enforcement en el baseline.


## 15. Consistencia de dominio, Outbox y recuperación

El flujo normativo separa tres momentos: (a) commit atómico del cambio canónico y sus eventos/outbox; (b) entrega asíncrona al menos una vez; (c) efecto/ack del consumidor con deduplicación o reconciliación. Un registro DomainEvent persistido dentro de SQLAlchemy no demuestra por sí solo outbox, dispatcher ni entrega externa.

Para cada comando que cambie Task/Execution/Attempt, el Kernel valida estado esperado y versión del agregado, aplica transición y escribe evento y OutboxMessage en la misma transacción. La restricción única sobre versión/evento evita que dos comandos concurrentes publiquen dos hechos incompatibles para la misma versión. La transacción no abarca llamadas a broker, runtime, tools o proveedores.

El dispatcher reclama lotes mediante operación atómica y lease con fencing; renueva la propiedad mientras publica; confirma únicamente si conserva fencing vigente y el destino respondió según su contrato. Si el proceso cae después de que el destino aceptó pero antes del ack local, el mensaje se vuelve elegible y puede duplicarse: el consumidor deduplica por event_id. Orden estricto se aplica por aggregate_id cuando se declare requerido; un gap bloquea ese agregado, no necesariamente toda la cola. Mensajes poison se aíslan en dead-letter y requieren redrive autorizado y auditable.

La política debe fijar retención, backoff, límites de reintentos, alertas, redrive, backup/restore, aislamiento tenant y procedimiento para reconciliar outcomes inciertos. Los eventos no contienen secretos ni payload completo por defecto. Tests de fallo deben demostrar atomicidad, entrega repetida segura, fencing, orden/gaps, deduplicación, DLQ, redrive y recuperación.

El estado implementado del baseline se describe en Implementation Status: DomainEvent relacional en comandos seleccionados, sin Outbox, dispatcher, cola ni consumidor demostrados. Este apartado define el objetivo; no eleva FR-GOV-001 ni API/event contracts de partial.


## 16. Cancelación coordinada, concurrencia y resultado tardío

La cancelación es un comando del Control Plane, no una señal que el runtime pueda declarar. Debe distinguirse la cancelación de una Task (intención de negocio que puede abarcar varias Executions) de la cancelación de una Execution concreta. Task y Execution son agregados distintos: **nunca se actualizan con una supuesta transacción atómica compartida**.

### 16.1 Autoridad y límites de escritura

- CancelTask modifica únicamente la raíz Task mediante CAS sobre aggregate_version. Registra cancellation_requested, actor, motivo tipado, deadline y correlation ID; escribe su DomainEvent y Outbox en la misma transacción. cancellation_requested es un estado no terminal de Task. La aceptación significa que comenzó la coordinación, no que todos los procesos o efectos hayan cesado.
- El coordinador durable descubre las Executions activas asociadas y emite un CancelExecution idempotente por cada una. Cada comando modifica únicamente la raíz Execution mediante CAS y persiste su propio DomainEvent/Outbox. El progreso entre Task y Executions se coordina por eventos/proceso durable, con deduplicación, reintentos y reconciliación.
- CancelExecution directo modifica únicamente Execution. El Kernel recalcula después el estado de Task mediante una transición independiente; no escribe Task desde la transacción de Execution ni viceversa.
- Cada comando valida actor, tenant, ownership, estado, versión esperada y autorización vigente. La clave idempotente se limita por tenant, actor/principal, tipo de comando y recurso objetivo. Misma clave y mismo hash devuelve el resultado registrado; mismo scope con payload distinto produce conflicto.
- Un OutboxMessage se confirma con la mutación de su propio agregado. No se llama al runtime ni a proveedores dentro de esa transacción.

### 16.2 Protocolo de cancelación de Execution

1. Mediante CAS, pasar Execution a `CANCELLATION_REQUESTED` y persistir cancellation_requested_at, actor, motivo, deadline, versión y correlation ID. La transición invalida nuevas claims/starts y operaciones externas nuevas para esa Execution.
2. Revocar o incrementar el fencing token en el punto de autoridad para impedir escrituras del worker antiguo. El canal de control para solicitar cancelación permanece disponible; el fencing no debe impedir al Control Plane detener/reconciliar el runtime.
3. Enviar cancelación cooperativa al RuntimeInstance con deadline. Si no confirma, aplicar terminación forzada según policy y capacidad del adapter. Desconexión o timeout no demuestra terminación.
4. Revocar grants y credenciales efímeras del Attempt; bloquear nuevas invocaciones y limpiar recursos temporales según política.
5. Reconciliar cada operación externa en vuelo. Cancelar el proceso no revierte una escritura, pago, mensaje o llamada ya aceptada por el proveedor.
6. Un resultado tardío con fencing obsoleto no puede mutar Task/Execution ni producir efectos adicionales. Se conserva como observación auditada y abre reconciliación cuando contradiga el estado conocido o implique un efecto posiblemente realizado.
7. Execution solo pasa a `CANCELLED` cuando la terminación del runtime está confirmada y cada operación externa en vuelo tiene un resultado terminal verificable o una compensación confirmada. Una clasificación administrativa como `accepted`, `notified` o `waived` no equivale a reconciliación del efecto. Si el proveedor no permite determinar si el efecto ocurrió, Execution/Attempt permanece `OUTCOME_UNKNOWN`/en reconciliación y la cancelación no puede presentarse como completada.

### 16.3 Cierre de cancelación de Task

Task permanece cancellation_requested mientras el coordinador procesa sus Executions. Solo pasa a cancelled mediante una transición CAS propia cuando todas las Executions que debían detenerse alcanzaron un estado terminal compatible y no existe efecto externo sin resolver que requiera mantener el caso abierto. Si alguna Execution queda OUTCOME_UNKNOWN, Task permanece cancellation_requested, se escala/reconcilia y no se presenta como cancelada. Una Task sin Execution activa puede pasar a cancelled tras validar que no existe trabajo pendiente de iniciar.

La carrera cancel/complete se resuelve por el agregado que recibe el comando: para Execution, gana la primera transición terminal/CAS válida; para Task, la intención de cancelación se registra en Task y el cierre espera la coordinación. Si una Execution completó antes de aceptar su cancelación, el coordinador la registra como ya completada y no intenta reescribirla. Si cancelación fue aceptada primero, un completion tardío no se acepta con fencing obsoleto; se reconcilia cualquier efecto que el proveedor pudiera haber realizado. No existe "cancel wins" retroactivo después de un commit terminal.

### 16.4 API y observabilidad

Los comandos de cancelación responden de forma asíncrona: 202 Accepted con command_id, estado observado, recurso, correlation_id y referencia consultable del estado/progreso. Un replay idéntico devuelve el resultado idempotente original; versión esperada obsoleta produce 412 (If-Match) o 409 (expected_version de dominio), según el contrato elegido. Un recurso no visible puede responder 404 según política anti-enumeración. El 202 confirma aceptación del comando, nunca la terminación.

Registrar por separado cancel_requested, dispatch a cada Execution, runtime acknowledgement, terminación verificada, revocación de grants, operaciones externas reconciliadas, resultados tardíos y cierre final. Correlacionar Task, Execution, Attempt y command ID sin registrar secretos ni payloads sensibles.

Tests obligatorios: cancel Task con cero/una/múltiples Executions; cancel Execution directo; duplicados y misma clave con payload distinto; caída del coordinador entre Task y Execution; Outbox redelivery; cancel/cancel y cancel/complete concurrentes; lease expirado y worker antiguo; cancel durante start/tool/provider call; runtime que ignora cancel; proveedor acepta antes del timeout; resultado tardío con fencing viejo; efecto irreversible; recuperación tras reinicio; Task no se cierra mientras haya outcome incierto.

Este contrato es objetivo. No implica que el baseline disponga de endpoints de cancelación, coordinador durable, worker, lease, runtime, revocación o reconciliación implementados.

## 17. Versionado y consistencia de decisiones de policy

Toda decisión de policy es inmutable y referencia una versión publicada exacta, su digest, motor/versión de evaluación, contexto normalizado, identidad del actor/servicio, tenant/project/resource, operación, scopes, clasificación, riesgo, budget y resultado (allow/approval_required/deny). El contexto debe ser mínimo y redactado; la decisión no almacena secretos ni payload sensible completo.

La policy efectiva se resuelve por jerarquía y precedencia explícita (organización → proyecto → misión/agente → recurso/operación). Una policy descendiente puede restringir, nunca ampliar un permiso o límite impuesto por un ancestro. Conflictos o ausencia de una policy obligatoria fallan cerrados. No se permite que una etiqueta mutable sustituya el ID/digest de versión.

Semántica temporal:
- La creación de Execution fija las policy versions y decisiones relevantes para reproducibilidad; esto no congela autorizaciones futuras.
- Cada efecto sensible vuelve a autorizarse en el punto de enforcement con policy vigente, identidad/grants vigentes y contexto actual (TOCTOU). Se conservan tanto la policy fijada al snapshot como la policy evaluada al ejecutar.
- Revocación, cambio de membresía, cambio de clasificación o incidente de seguridad puede invalidar grants/aprobaciones pendientes y bloquear una Execution activa. Un cambio de policy no reescribe decisiones históricas.
- Una aprobación solo sirve para el hash, destino, scopes y policy version ligados. Si cambia cualquier dimensión material o la policy exige revalidación, debe obtenerse una nueva aprobación.
- Para acciones ya aceptadas por un proveedor, un cambio posterior de policy no revierte el efecto; abre el flujo de compensación/reconciliación aplicable.

Publicación de policy requiere autor, revisor independiente, motivo, diff, pruebas positivas/negativas, compatibilidad, fecha de vigencia y mecanismo de rollback. El rollback publica una nueva versión que referencia la anterior; nunca altera ni borra versiones históricas. Cachear decisiones solo con clave que incluya policy digest, identidad, tenant, recurso, operación y atributos relevantes; revocaciones invalidan cache/grants de forma acotada y verificable.

Criterios: policy ancestor restrictiva; conflicto deny/allow; ausencia de policy; cambio durante Execution; revocación de membership/grant; aprobación ligada a versión antigua; cache stale; rollback; re-evaluación concurrente; auditoría y replay. Contrato objetivo, no Policy Engine implementado.


## 18. Mission Planning, DAG y Scheduler

### 18.1 Definición inmutable del plan

El objeto que se valida y publica es `MissionPlanVersion`, compuesto por `PlanTaskDefinition` y `PlanDependency`. Cada nodo tiene un `node_key` estable dentro de la misión, tipo, input/output contract, criterios de aceptación, restricciones de capacidad, política de error y condición (required/optional/conditional) explícita. Cada arista referencia dos node_keys de la misma versión y expresa una dependencia necesaria para hacer elegible al sucesor.

Una `Task` no es una arista ni la definición del nodo: es la instancia operativa de un nodo para una MissionPlanVersion concreta. La Task posee su estado de negocio y assignment; el plan posee la topología inmutable. Una Task solo puede pasar a `READY` cuando todos sus predecesores requeridos tienen resultado aceptado por Kernel, no por el mero hecho de que un worker informe éxito. Las ramas condicionales deben declarar cómo se evalúan, quién tiene autoridad y qué ocurre con nodos no seleccionados.

### 18.2 Validación y orden topológico

Al crear/publicar una versión de plan, el Planner valida:
1. node_key único, referencias completas y schemas/input-output compatibles;
2. aristas sin duplicados, autorreferencias ni referencias a otro plan/tenant;
3. ausencia de ciclos en el grafo completo, incluidos ciclos indirectos;
4. dependencias y condiciones coherentes con nodos required/optional/conditional;
5. capacidades, límites, approvals y policy declarados sin ejecutar tools ni agentes.

La validación de ciclos debe ejecutarse sobre el grafo completo al publicar, no confiar solo en validaciones incrementales del endpoint de creación. Usar algoritmo topológico O(V+E) (Kahn) y, si quedan nodos, obtener un ciclo testigo para diagnóstico. El orden topológico es determinista: entre nodos simultáneamente disponibles se usa orden estable declarado en el plan y luego node_key normalizado como desempate. El algoritmo no modifica el plan ni ejecuta nodos. El plan publicado conserva digest, versión de schema, orden resultante y evidencia de validación.

### 18.3 Elegibilidad y admisión de trabajo

Una Task solo entra a la cola elegible si:
- pertenece a la versión de plan publicada y vigente para esa Mission;
- todas las dependencias requeridas están aceptadas;
- Mission/Task no están en cancelación, fallo terminal ni estado suspendido;
- actor, tenant, ownership, delegación y policy están autorizados;
- AgentVersion/Runtime/Model/Tools cumplen capacidades y trust gates requeridos;
- approvals, clasificación, residencia, retención y presupuesto están resueltos;
- existen cuotas y slots de concurrencia sin superar límites de organización, proyecto, misión, agente y Execution.

La admisión reserva capacidad/presupuesto de forma atómica e idempotente antes del claim. La Task no ocupa worker slots mientras espera dependencias, approvals, presupuesto o capacidad. No se mantiene un worker bloqueado esperando una Task hija: el scheduler solo despacha trabajo elegible, evitando el deadlock clásico de pools agotados por padres que esperan hijos.

### 18.4 Prioridad, fairness y backpressure

Prioridad de Mission/Task es una señal de orden, nunca una autorización ni un bypass de cuotas. Para el contrato actual de entrada (rango 1–5), `1` significa prioridad más alta y `5` más baja; el valor predeterminado es `3`. El scheduler aplica límites jerárquicos y fairness entre tenants y proyectos (por ejemplo, weighted/deficit round-robin con pesos configurados), y usa prioridad dentro de cada cola justa. Aging eleva gradualmente tareas que esperan; deadlines pueden influir dentro de límites aprobados, sin permitir starvation de tenants de menor peso ni superar presupuestos. Los empates se resuelven de forma estable por eligible_at, mission_id y task_id/node_key. Pesos, aging, ventanas y límites son configuración versionada y medible; no se fijan números universales sin benchmark.

Backpressure: limitar admisión y profundidad de cola por tenant/proyecto; propagar saturación como estado reintentable con retry_after cuando proceda; rechazar o pausar nuevas admisiones antes de agotar DB/worker pools; preservar tareas ya aceptadas; y evitar retries en tormenta mediante backoff exponencial con jitter, circuit breakers por dependencia y límites de redrive. Una cola saturada no debe convertir una Task en FAILED.

### 18.5 Detección de ciclos, bloqueos y starvation

No mezclar cuatro situaciones:
- **Ciclo estático:** error de validación del DAG; impide publicar MissionPlanVersion y devuelve ciclo testigo.
- **Dependencia imposible:** un predecesor requerido terminó FAILED/CANCELLED o fue omitido sin regla condicional válida; la Task sucesora queda BLOCKED y el Kernel exige retry, replanificación o intervención, no un bypass silencioso.
- **Stall operativo:** Task elegible sin progreso, lease expirado, worker sin heartbeat o dependencia externa no disponible; se detecta por edad/watermark y se reconcilia el runtime/efecto antes de reasignar.
- **Starvation/fairness violation:** Task/tenant supera umbrales de espera configurados pese a ser elegible; genera alerta y revisión de cuotas/aging, no altera dependencias ni prioridad de forma no auditada.

La expiración de lease no demuestra que el runtime haya terminado. Se incrementa fencing y se inspeccionan runtime y efectos externos antes de liberar/reasignar. No se resuelve un bloqueo borrando aristas, marcando predecesores completed o ejecutando sucesores a la fuerza.

### 18.6 Replanificación versionada

Una replanificación produce una nueva MissionPlanVersion inmutable con autor, motivo, diff, digest, aprobación y presupuesto. La versión anterior y sus Tasks/Executions quedan auditables. El Kernel calcula qué nodos pueden reutilizarse mediante node_key y digest semántico de definición, inputs, dependencias, criterios y outputs; si no hay equivalencia demostrable, crea nuevas Task instances. No se reutilizan outputs cuyo lineage o dependencias hayan cambiado. Las Executions activas no reciben nuevos inputs ni mutan su snapshot; se cancelan/reconcilian o se dejan terminar según policy. Efectos externos inciertos bloquean duplicación hasta reconciliación.

### 18.7 Lifecycle de Mission y cierre

Mission pasa a RUNNING al iniciar trabajo aceptado. COMPLETED exige que todos los nodos required seleccionados estén completados y sus resultados aceptados, no queden Tasks/Executions activas y no haya efectos externos inciertos. FAILED requiere un nodo required irrecuperable bajo policy y decisión del Kernel. CANCELLED requiere coordinación y reconciliación de todas las Tasks/Executions relevantes. La aceptación de cancelación es asíncrona y no terminal. Nodos optional/conditional omitidos cuentan solo conforme a la semántica publicada del plan.

### 18.8 Pruebas y métricas obligatorias

Pruebas: ciclo directo/indirecto/multinodo; graph grande; topological order estable entre ejecuciones; node_key duplicado; arista cross-version/tenant; rama condicional; Task sucesora no elegible antes de aceptación; replan concurrente con Task/Execution activa; reuse con digest idéntico y rechazo con cambio de input/dependency; padres/hijos con pool pequeño sin slot deadlock; fairness entre tenants/proyectos; aging sin starvation; presupuesto/cuota concurrente; cola saturada/backpressure; predecesor terminal fallido; lease expirado con runtime vivo; worker obsoleto fenced; scheduler restart y reconstrucción de elegibilidad.

Métricas: tamaño/edad de cola por tenant/proyecto/prioridad; tiempo elegible→claim y claim→start; espera por dependencia/approval/budget/capacidad; fairness/weighted share; starvation candidates; cycle/validation rejects; replan rate; blocked-task age; lease expiry/reconciliation; duplicate claims; backpressure/rejected admissions y throughput. Los SLOs se fijan tras medir baseline representativo.

Este apartado es especificación objetivo. No implica Planner, scheduler, fair queue, plan versioning, mission lifecycle ni deadlock detector implementados en el baseline.

