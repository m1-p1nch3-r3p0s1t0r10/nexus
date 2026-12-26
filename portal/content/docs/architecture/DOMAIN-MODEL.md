# Modelo de dominio objetivo

**Estado:** modelo conceptual para evolución. Los agregados descritos no implican que existan en el esquema actual.

## 1. Jerarquía

~~~text
Organization
  ├── Users / Teams / Memberships
  ├── Projects
  │    ├── ProjectVersions / Requirements / Decisions / Documents
  │    ├── Agents / AgentVersions / Skills
  │    ├── Missions
  │    │    └── MissionPlanVersions (PlanTaskDefinitions + PlanDependencies)
  │    │         └── Task instances → Executions → ExecutionAttempts
  │    ├── Memories / Artifacts
  │    └── Policies / Approvals
  ├── ToolConnections / ModelProviders / UsageLedger
  └── AuditEvents / DomainEvents / Outbox
~~~

## 2. Agregados

| Agregado | Entidades relacionadas | Invariantes |
|---|---|---|
| Organization | User, Team, Membership, ServiceAccount | aislamiento tenant y membresía explícita |
| Project | ProjectVersion, ProjectDecision, Requirement, Milestone | versiones publicadas inmutables |
| Agent | AgentVersion, SkillVersion, EvaluationRun | versión publicada validada |
| Mission | MissionPlanVersion | lifecycle de misión; publica versiones inmutables de plan y coordina su progreso |
| MissionPlanVersion | PlanTaskDefinition, PlanDependency | composición y DAG inmutable; validación acíclica y orden determinista |
| Task | Assignment vigente, referencia a PlanTaskDefinition | instancia operativa de un nodo del plan; lifecycle de negocio gobernado por Kernel; no posee el DAG ni Execution |
| Execution | ExecutionAttempt, Lease, RuntimeInstance (recursos subordinados) | snapshot y lifecycle durable; intentos append-only y fencing |
| Tool | ToolVersion, ToolConnection, ToolInvocation | autorización por llamada |
| Model | Provider, ModelProfile, ModelInvocation | perfil fijado y usage contabilizado |
| Memory | MemoryRecord, MemoryChunk, EmbeddingRef | provenance, scope, retención y ACL |
| Artifact | ArtifactVersion, ArtifactAccess | checksum, clasificación y propietario |
| Approval | ApprovalRequest, ApprovalDecision | payload hash, scope y expiración |
| Policy | PolicyVersion, PolicyDecision | decisión y versión trazables |
| Audit | AuditEvent | append-only desde aplicación |

## 3. Campos transversales

Para entidades tenant-scoped: id, organization_id, project_id cuando aplique, created_at, updated_at, created_by, version, status y clasificación. Usar UUID/ULID de forma consistente y timestamps UTC.

No duplicar project_id si una relación canónica ya lo determina; los filtros de seguridad deben seguir siendo explícitos y comprobables.

Constraints objetivo de planning: `UNIQUE(mission_id, plan_version_number)`, `UNIQUE(plan_version_id, node_key)` para definiciones, `UNIQUE(plan_version_id, from_node_key, to_node_key)` para aristas y `UNIQUE(plan_version_id, node_key, instance_key)` para Task instances. Las FK compuestas deben garantizar mismo tenant, misión y plan version. Los fan-outs se acotan por policy y no se aceptan claves arbitrarias o ilimitadas generadas por un agente.

## 4. Versiones inmutables

Una ejecución fija referencias exactas a project_version, mission_plan_version, agent_version, skill_versions, tool_versions, model_profile_version, runtime_profile y policy_version cuando aplique.

Los objetos publicados no se editan in-place. Los cambios crean nueva versión con autor, motivo, diff, hash y approval cuando corresponda.

## 5. Estados de dominio propuestos

- Project: draft, active, on_hold, completed, archived.
- Agent version: draft, validated, reviewed, published, deprecated, retired.
- Mission: draft, planned, awaiting_approval, ready, running, blocked, completed, failed, cancellation_requested, cancelled.
- Task: pending, blocked, ready, running, cancellation_requested, completed, failed, cancelled.
- Execution (agregado durable): queued, active, cancellation_requested, validating, retry_wait, succeeded, failed, cancelled, rejected, expired, outcome_unknown.
- ExecutionAttempt (historial append-only): pending, claimed, starting, running, cancelling, validating, succeeded, failed, cancelled, timed_out, rejected, lost, outcome_unknown.
- RuntimeInstance (recurso efímero): provisioning, ready, running, stopping, terminated, failed, unknown.
- Lease/fencing: propiedad temporal ortogonal a los estados; su expiración no demuestra que el runtime haya terminado.
- Approval: pending, approved, rejected, expired, revoked, consumed.

Task conserva los estados de negocio listados y sus transiciones son validadas exclusivamente por Kernel. Execution es el agregado durable; ExecutionAttempt conserva cada intento inmutable; RuntimeInstance representa el proceso efímero; Lease/fencing controla propiedad temporal y no sustituye ningún estado. Los nombres y mapeos detallados se especifican en [Execution Plane](../execution/EXECUTION-PLANE.md) y [Agent Runtime Contracts](../agents/AGENT-RUNTIME-CONTRACTS.md). Un retry técnico crea otro Attempt dentro de la misma Execution; una replanificación crea una nueva Execution con snapshot nuevo. Un resultado `succeeded` del runtime requiere validación antes de aceptar Execution; `outcome_unknown` bloquea retry hasta reconciliación. Estos estados y transiciones deben materializarse en schemas/contratos versionados antes de migraciones. Approval no equivale a estado de ejecución.

## 5.1 Semántica de plan, nodo y Task

`MissionPlanVersion` es un snapshot inmutable de la definición de trabajo. Contiene `PlanTaskDefinition` (nodos con `node_key` estable dentro de la misión, tipo, input/output contract, criterios de aceptación, restricciones y digest) y `PlanDependency` (aristas dirigidas entre node keys). Por defecto, todas las dependencias entrantes requeridas son AND; semánticas OR/conditional solo se admiten mediante grupos y condiciones declarativas versionadas, evaluadas por Kernel y con resultado auditable. Las aristas pertenecen a la versión del plan, no a filas Task mutables.

`Task` es la instancia operativa de un `PlanTaskDefinition` para una versión concreta del plan. Conserva `plan_version_id`, `node_key`, `instance_key`, lifecycle, assignment vigente, aggregate_version y referencias a una o más Executions. Para nodos estáticos, `instance_key` es `default`; fan-out dinámico requiere una regla declarativa, fuente de items validada, claves deterministas y límites de expansión. Una Task no cambia su node definition ni edita aristas del DAG. El mapeo entre Task y plan version/node key/instance key es explícito e inmutable.

Al publicar una nueva MissionPlanVersion, la versión anterior permanece consultable. La replanificación calcula diff por node_key y digest semántico. Una Task anterior solo puede reutilizarse si definición, inputs, dependencias efectivas, criterios de aceptación y outputs requeridos son compatibles y se conserva provenance; en otro caso se crea una Task nueva. Tasks/Executions activas no se reescriben ni se reasignan implícitamente. Todo carry-forward/reuse debe quedar registrado y aprobado según policy; efectos externos ya realizados no se repiten por el solo hecho de replanificar.

### 5.2 Lifecycle de Mission

Mission es la raíz que publica planes y gobierna su lifecycle; su progreso se actualiza mediante transiciones del Kernel causadas por hechos aceptados de Tasks/Executions, no por mutaciones directas de agentes ni por una consulta ad hoc del scheduler.

- `DRAFT → PLANNED`: existe una MissionPlanVersion validada y publicada.
- `PLANNED → AWAITING_APPROVAL` o `READY`: según approval policy y presupuesto.
- `READY → RUNNING`: se acepta al menos una Task ejecutable/Execution.
- `READY/RUNNING → BLOCKED → READY`: existe una causa durable que impide progreso y se reanuda solo tras resolverla y revalidar policy/dependencias.
- `RUNNING → COMPLETED`: todas las Tasks requeridas están completadas y aceptadas, sin Tasks activas, bloqueos ni efectos externos inciertos.
- `RUNNING → FAILED`: existe una Task requerida irrecuperable conforme a retry/replan policy, y el Kernel acepta el fallo de la misión.
- `DRAFT/PLANNED/AWAITING_APPROVAL/READY/RUNNING → CANCELLATION_REQUESTED → CANCELLED`: la cancelación solo cierra cuando las Tasks/Executions requeridas y efectos externos se han reconciliado; la aceptación inicial no equivale a terminación.
- Una misión con una dependencia requerida imposible o un hold de policy puede pasar a `BLOCKED` con causa y owner explícitos; vuelve a `READY` solo tras resolver la causa y revalidar. Aprobación pendiente usa `AWAITING_APPROVAL`. Saturación/capacidad temporal no convierte la misión en FAILED ni bloquea un worker: permanece READY/RUNNING sin claim hasta recuperar capacidad.

La misión no se considera completada porque todas las Tasks existentes estén terminales si faltan nodos requeridos del plan o una aceptación de resultado. Las Tasks opcionales y ramas condicionales deben declarar explícitamente su semántica en el plan publicado.

## 6. Constraints e índices

- Unicidad de slugs dentro de organización y claves idempotentes dentro de su scope.
- FK y comportamiento de borrado explícitos.
- Índices tenant + recurso + estado + timestamps.
- Índices del scheduler por elegibilidad, prioridad y disponibilidad.
- Índices únicos para event_id, idempotency key y versión de agregado.
- Consultas siempre tenant-scoped; RLS puede ser defensa adicional, no reemplazo de autorización de aplicación.

## 7. Borrado y retención

Workflow de borrado: bloquear accesos y nuevas ejecuciones; enumerar artefactos, chunks, embeddings y caches; aplicar retención legal/operativa; eliminar o anonimizar canónicos; purgar índices y caches; registrar tombstone sin conservar contenido borrado; verificar resultado y reportar copias/retenciones pendientes.

## 8. Migraciones

Migraciones pequeñas, revisadas y compatibles con despliegue progresivo. No eliminar columnas usadas por versiones activas sin fase expand/contract. Backup y restore test antes de cambios destructivos. Seeds idempotentes. Cada migración requiere test de upgrade y procedimiento de forward-fix; downgrade cuando sea seguro.


## 9. Integridad tenant y propiedad de recursos

Las relaciones tenant-scoped deben impedir asociaciones cruzadas en la propia base de datos, no solo en validación de API. Cuando dos entidades contienen `organization_id`, usar FK compuestas que incluyan tenant y clave del recurso; cuando el tenant se herede, la consulta y el join deben demostrar la misma pertenencia. Las restricciones únicas, claves idempotentes y referencias de artefactos incluyen tenant/scope. RLS, si se adopta, es defensa adicional y su contexto debe establecerse por transacción autenticada; no confiar en una variable de sesión persistente en pools.

Redis, Qdrant, object storage, cache, Outbox, Inbox y auditoría aplican namespace/ACL tenant. Los jobs de sistema no tienen acceso global implícito. Las operaciones cross-tenant de soporte requieren rol explícito, motivo, ticket/correlation ID y auditoría.

## 10. Consistencia temporal de PolicyVersion

Una Execution conserva las referencias de policy y decisiones que explican su snapshot, pero no recibe una exención permanente de las políticas actuales. Antes de cada efecto se reevalúan identidad, membership, grants, policy publicada vigente, aprobación y presupuesto. Una revocación bloquea acciones futuras y activa cancelación/reconciliación según el riesgo; nunca reescribe decisiones históricas. PolicyVersion es inmutable; rollback publica otra versión. La clave de cache debe incluir digest y contexto de autorización. El detalle normativo está en [Security and Policies](../governance/SECURITY-AND-POLICIES.md).


## 11. Identidad y delegación — entidades objetivo

El modelo IAM debe distinguir HumanPrincipal, ServicePrincipal, AgentPrincipal y DelegationGrant; ExternalIdentity se identifica por issuer + subject. Membership y Role/AttributeGrant son relaciones versionadas con estado, vigencia, emisor y motivo. Session/Credential registra audience, scopes, expiración, rotación y revocación sin persistir secretos en claro.

DelegationGrant relaciona actor original, principal efectivo, agente/workload, tenant, recurso, acciones, audience, scopes, expiración, nonce y cadena de delegación. Sus permisos efectivos son la intersección de grants del actor, workload y policy vigente. La identidad técnica que consume un job no reemplaza al actor que autorizó la operación.

Estas son entidades conceptuales; no implican tablas, modelos SQLAlchemy ni middleware IAM presentes en el baseline.


## 12. Propiedad de agregados y límites transaccionales

La tabla de agregados de §2 identifica invariantes, no una jerarquía de objetos que deban persistirse o actualizarse todos en una sola transacción. Cada agregado tiene una única raíz de escritura y un límite transaccional canónico:

| Raíz de agregado | Estado que gobierna | Fuera de su límite |
|---|---|---|
| Organization | organización, membresías y pertenencia tenant | proyectos y ejecuciones |
| Project | metadatos y versiones de proyecto, requisitos y decisiones | estado operativo de misiones/tareas |
| Agent | manifiesto, versiones y publicación del agente | procesos runtime y ejecuciones |
| Mission | lifecycle de misión y puntero a plan vigente | definición inmutable del DAG y lifecycle de Tasks |
| MissionPlanVersion | definición inmutable de nodos/aristas y digest del plan | lifecycle mutable de Mission y Tasks |
| Task | estado de negocio de una instancia de PlanTaskDefinition y assignment vigente | topología del plan y estado interno de Execution |
| Execution | snapshot de ejecución, estado durable y referencias a intentos | proceso externo RuntimeInstance |
| Tool | definición/versiones de herramienta y conexión gobernada | efecto concreto de cada invocación |
| Model | proveedor, perfil/versiones y política de uso | petición externa en curso |
| Memory | registro canónico, scope, ACL, provenance, retención y tombstone | chunks, embeddings y caches reconstruibles |
| Artifact | metadata/versiones, checksum, clasificación y ownership | blobs físicos gestionados por Storage Adapter |
| Approval | solicitud, decisión, hash aprobado, scope y consumo | ejecución del efecto aprobado |
| Policy | versiones publicadas y decisiones evaluadas | permisos persistentes implícitos en snapshots |
| Audit | registro append-only de auditoría | estado mutable de dominio |

Artifact se crea como metadata/version canónica solo después de validar el objeto staged. La carga a object storage y el commit de la referencia en PostgreSQL no son una transacción distribuida: usar staging content-addressed, verificación previa, commit local de metadata/referencia y GC de huérfanos con período de gracia. La promoción conserva digest, tenant, owner, clasificación, ACL y provenance; el runtime solo propone referencias.

La relación Mission → Task no concede propiedad doble: MissionPlanVersion contiene PlanTaskDefinitions y PlanDependencies; Task es la instancia operativa y raíz del lifecycle mutable de un nodo del plan. Execution es una raíz separada creada/referenciada por el proceso de orquestación; Task no escribe directamente los intentos ni el runtime. Lease y RuntimeInstance son recursos subordinados al ciclo de vida de Execution, no agregados de negocio independientes salvo que una implementación futura justifique otro límite mediante ADR.

La cancelación respeta estos límites: una solicitud de Task escribe primero su propia intención/estado cancellation_requested; un coordinador durable emite comandos idempotentes para cada Execution activa, y cada uno modifica su propia raíz. El cierre de Task se confirma con otra transición CAS solo después de que todas las Executions requeridas alcancen un estado terminal compatible y no quede efecto externo incierto. Una clasificación administrativa no equivale a reconciliación. Una Execution cancelada directamente tampoco cambia Task dentro de su transacción. Si existe un efecto externo incierto, Task no se declara cancelled; permanece cancellation_requested hasta reconciliación. Véase [Execution Plane](../execution/EXECUTION-PLANE.md).

### 12.1 Reglas de escritura

1. Una transacción local modifica una raíz de agregado y sus entidades subordinadas, valida sus invariantes y aumenta su aggregate_version de forma monotónica.
2. El DomainEvent describe el hecho confirmado de esa raíz. Si requiere publicación durable, el OutboxMessage se persiste en la misma transacción. No se publica a red, broker, modelo o adapter antes del commit.
3. No se intenta una transacción ACID distribuida entre PostgreSQL, Redis, Qdrant, object storage, proveedores o runtimes. Los cambios entre límites se coordinan mediante Outbox/Inbox, procesos durables, idempotencia, compensación y reconciliación explícita.
4. Si un caso de uso necesita cambiar más de un agregado, el orquestador define orden, estados intermedios, timeout, cancelación, resultado incierto y compensación. No se presupone atomicidad entre agregados; la consistencia eventual debe ser visible y segura.
5. Un read model/proyección puede combinar agregados, pero no puede convertirse en autoridad para mutaciones ni saltarse autorización tenant/ACL. La escritura vuelve a la raíz canónica y valida su versión.
6. Una llamada externa nunca mantiene abierta la transacción de dominio. Se registra intención durable, se ejecuta fuera de la transacción y se reconcilia su resultado.

### 12.2 Versiones y correlación de eventos

aggregate_version es monotónica por raíz y ordena cambios confirmados de ese agregado; schema_version versiona la forma del evento y evoluciona independientemente. event_id identifica una instancia lógica del evento; causation_id identifica el comando/evento causante y correlation_id agrupa el flujo distribuido. Ninguno sustituye identidad, autorización ni idempotency key.

Los consumidores aplican Inbox/deduplicación en la misma transacción que su efecto local, verifican tenant y versión, y tratan gaps/reordenamiento según el contrato del evento. Un evento de runtime es una observación no autoritativa; solo una transición aceptada por Kernel puede generar DomainEvent y Outbox. Los detalles de envelope, orden, retención y redrive se rigen por [API and Event Contracts](../api/API-AND-EVENT-CONTRACTS.md).

Estas fronteras son objetivo de diseño. No afirman que los agregados, Outbox, Inbox, procesos durables ni sus transacciones estén implementados en el baseline.
