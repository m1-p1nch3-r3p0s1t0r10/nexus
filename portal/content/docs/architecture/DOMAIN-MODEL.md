# Modelo de dominio objetivo

**Estado:** modelo conceptual para evolución. Los agregados descritos no implican que existan en el esquema actual.

## 1. Jerarquía

~~~text
Organization
  ├── Users / Teams / Memberships
  ├── Projects
  │    ├── ProjectVersions / Requirements / Decisions / Documents
  │    ├── Agents / AgentVersions / Skills
  │    ├── Missions / MissionPlanVersions
  │    │    └── Tasks / TaskDependencies
  │    │         └── Executions / ExecutionAttempts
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
| Mission | MissionPlanVersion, Task, TaskDependency | DAG acíclico y plan versionado |
| Task | Execution, Assignment, Dependency | transición validada por Kernel |
| Execution | ExecutionAttempt, Lease, RuntimeInstance | intentos separados, fencing y límites |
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

## 4. Versiones inmutables

Una ejecución fija referencias exactas a project_version, mission_plan_version, agent_version, skill_versions, tool_versions, model_profile_version, runtime_profile y policy_version cuando aplique.

Los objetos publicados no se editan in-place. Los cambios crean nueva versión con autor, motivo, diff, hash y approval cuando corresponda.

## 5. Estados de dominio propuestos

- Project: draft, active, on_hold, completed, archived.
- Agent version: draft, validated, reviewed, published, deprecated, retired.
- Mission: draft, planned, awaiting_approval, ready, running, completed, failed, cancelled.
- Task: pending, blocked, ready, running, completed, failed, cancelled.
- Execution (agregado durable): queued, active, validating, retry_wait, succeeded, failed, cancelled, rejected, expired, outcome_unknown.
- ExecutionAttempt (historial append-only): pending, claimed, starting, running, cancelling, validating, succeeded, failed, cancelled, timed_out, rejected, lost, outcome_unknown.
- RuntimeInstance (recurso efímero): provisioning, ready, running, stopping, terminated, failed, unknown.
- Lease/fencing: propiedad temporal ortogonal a los estados; su expiración no demuestra que el runtime haya terminado.
- Approval: pending, approved, rejected, expired, revoked, consumed.

Task conserva los estados de negocio listados y sus transiciones son validadas exclusivamente por Kernel. Execution es el agregado durable; ExecutionAttempt conserva cada intento inmutable; RuntimeInstance representa el proceso efímero; Lease/fencing controla propiedad temporal y no sustituye ningún estado. Los nombres y mapeos detallados se especifican en [Execution Plane](../execution/EXECUTION-PLANE.md) y [Agent Runtime Contracts](../agents/AGENT-RUNTIME-CONTRACTS.md). Un retry técnico crea otro Attempt dentro de la misma Execution; una replanificación crea una nueva Execution con snapshot nuevo. Un resultado `succeeded` del runtime requiere validación antes de aceptar Execution; `outcome_unknown` bloquea retry hasta reconciliación. Estos estados y transiciones deben materializarse en schemas/contratos versionados antes de migraciones. Approval no equivale a estado de ejecución.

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


## 9. Identidad y delegación — entidades objetivo

El modelo IAM debe distinguir HumanPrincipal, ServicePrincipal, AgentPrincipal y DelegationGrant; ExternalIdentity se identifica por issuer + subject. Membership y Role/AttributeGrant son relaciones versionadas con estado, vigencia, emisor y motivo. Session/Credential registra audience, scopes, expiración, rotación y revocación sin persistir secretos en claro.

DelegationGrant relaciona actor original, principal efectivo, agente/workload, tenant, recurso, acciones, audience, scopes, expiración, nonce y cadena de delegación. Sus permisos efectivos son la intersección de grants del actor, workload y policy vigente. La identidad técnica que consume un job no reemplaza al actor que autorizó la operación.

Estas son entidades conceptuales; no implican tablas, modelos SQLAlchemy ni middleware IAM presentes en el baseline.
