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
