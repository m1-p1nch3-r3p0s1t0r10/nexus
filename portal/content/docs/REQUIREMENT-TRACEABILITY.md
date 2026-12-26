# Matriz de trazabilidad

**Baseline de código inspeccionado en `main`:** `34130347f910a08b0860b5012a3b7d779b1c56d2` (22 dic 2026). Es la fotografía de implementación usada para clasificar brechas; no es el HEAD actual de la rama documental.  
**Regla:** esta matriz enlaza requisitos con entregas y evidencia esperada. El estado observado no equivale al cierre de sprint ni a aprobación de producción. La fuente técnica detallada es [Implementation Status](implementation/IMPLEMENTATION-STATUS.md).

| Requisito/capacidad | Dominio | Sprint objetivo | Estado observado | Evidencia / brecha principal |
|---|---|---:|---|---|
| FR-PRJ | Project | S02 | `partial` | API crea/lista/consulta proyectos; no hay versiones inmutables, update/archive ni ownership por tenant. |
| FR-AGT | Agent | S03 | `partial` | Manifiestos declarativos y Agent Definitions básicas; no hay ciclo completo de versionado/publicación/evaluación. |
| FR-TSK | Mission/Task | S04 | `partial` | API de misión/tarea, transiciones y dependencias básicas; no hay detección de ciclos, orden topológico, plan versionado ni lifecycle de misión. |
| FR-MEM-001–003 / FR-GOV-005 | Memory/Data | S05 | `partial` | Persistencia relacional y búsqueda textual observadas; ACL, lineage de derivados, embeddings/retrieval, borrado distribuido y restore anti-resurrection no demostrados. FR-MEM-004 y FR-MEM-005–010 permanecen planned según sus gates desglosados abajo. |
| FR-EXE-001 | Execution record & snapshots | S06 | `planned` | Crear Execution ligada a Task y snapshot de referencias inmutables; capturar aggregate versions con validación optimista/fencing sin asumir transacción entre raíces. Commit atómico dentro de Execution; object storage usa staging, digest/ACL verificados y GC seguro de huérfanos. El registro canónico no habilita worker/runtime. Modelo y pruebas pendientes. |
| FR-EXE-002 | Provider/model provenance | S08 | `planned` | Registrar proveedor, modelo y parámetros efectivos por inferencia a través del Model Gateway; no aceptar metadatos declarados por el agente como evidencia. |
| FR-EXE-003 | Execution budgets | S01/S06/S08 | `planned` | Cuotas base y autorización antes de exposición en S01; límites de ejecución antes de worker en S06 y budgets/metering de inferencia en S08. No habilitar ejecución si algún límite aplicable no puede imponerse. |
| FR-EXE-004 | Execution lifecycle events | S06/S07 | `planned` | Eventos de dominio vinculados a Execution/Attempt; distinguir registro transaccional de outbox/dispatch durable y probar atomicidad, duplicados y recuperación antes de declarar entrega durable. |
| FR-EXE-005/006 | Runtime | S06 | `planned` | No se encontró Native Runtime, SPI ejecutable ni adapters conformes. |
| FR-EXE-007/008 + FR-TOL-006 + CAP-013 | Execution & reliability | S06–S09 | `planned` | No hay workers, leases, fencing, sandbox ni recuperación durable; idempotencia y reconciliación de efectos externos pendientes. El bloqueo de fila de Task no sustituye estos controles. |
| FR-TOL-001/002 | Tool schema & risk | S09 | `planned` | No existe Tool Registry con schemas versionados, clasificación de riesgo ni catálogo gobernado. No habilitar tools por el solo hecho de declararlas. |
| FR-TOL-003 | Per-invocation authorization | S01/S09 | `planned` | La política base deny-by-default y autorización server-side son gates P0 de S01; el enforcement integrado en Tool Gateway se completa en S09. Ninguna tool con efectos externos antes de ambos controles. |
| FR-GOV-001 | Audit | S01/S09 | `partial` | Hay registros DomainEvent relacionales para operaciones seleccionadas; no hay auditoría append-only completa ni Outbox/dispatcher. |
| FR-GOV-002 | Policy | S01/S09 | `planned` | Deny-by-default y autorización server-side base son gate P0 de S01; enforcement centralizado para tools/MCP se integra en S09. El baseline no demuestra enforcement efectivo. |
| FR-GOV-003 | Quotas & budgets | S01/S08/S09 | `planned` | Límites jerárquicos y reservas deben impedir sobreconsumo antes y durante ejecución; no existe ledger/conciliación completa. |
| FR-GOV-004 | Approval | S09 | `planned` | No existe workflow de approvals implementado. |
| FR-GOV-006 | Tenant isolation | S01/S05/S09/S12 | `planned` | P0: no hay organización/tenant enforcement ni pruebas negativas cross-tenant; debe preceder a la exposición multi-tenant. Cierre exige ownership server-side, integridad referencial tenant-scoped, filtros en todos los stores/jobs y suite negativa real en PostgreSQL/Redis/Qdrant/object storage. |
| FR-QLT | Quality | S10 | `planned` | CI ejecuta pruebas de plataforma y build del portal; no hay datasets/rúbricas ni evaluación continua de agentes. |
| FR-OBS / FR-OPS | Operations | S10/S12 | `partial` | Existe un health agregado de dependencias; trazas, SLI/SLO medidos, alertas, backups y restore drills no están verificados. Cierre de recuperación exige PITR/WAL probado, manifiesto DB+artefactos, rebuild Redis/Qdrant, reconciliación Outbox/Execution y prueba de no resurrección de revocaciones/cancelaciones. |
| FR-UX / FR-DEV | Experience | S11 | `partial` | Portal documental Next.js disponible; dashboard operativo, SDK y CLI no implementados. |
| NFR | Cross-cutting | S01–S12 | `partial` | La suite CI actual y la configuración local cubren una parte; seguridad, fiabilidad, aislamiento, rendimiento y recuperación requieren evidencia adicional por NFR. |
| Data governance | Privacy | S05/S12 | `planned` | Existe especificación de clasificación, provenance, retención y borrado; no hay enforcement completo ni revisión jurídica por mercado. |
| API/event contracts | Platform | S01/S07/S11 | `partial` | Hay rutas y registros de eventos básicos; paginación por cursor, correlation ID, idempotency, Outbox, schemas versionados y webhooks firmados pendientes. |
| Integration lifecycle | Extensibility | S06–S11 | `planned` | No hay descriptor/conformance/security lifecycle ejecutable para extensiones. |

## Estados de trazabilidad

- `unmapped`: requisito sin componente o entrega asignada.
- `planned`: asignación definida, sin implementación demostrable.
- `in_progress`: existe PR/rama o trabajo activo con alcance identificable.
- `partial`: existe una parte, faltan criterios del requisito.
- `implemented`: código integrado que satisface el alcance definido, aún sin verificación completa.
- `verified`: criterios probados con evidencia reproducible.
- `blocked`: impedimento y condición de desbloqueo documentados.

La existencia de una fila, un documento o una prueba no cambia automáticamente el estado. Actualizar esta matriz cuando se aprueben requisitos, se cierre un sprint o cambie la arquitectura. Un requisito compuesto puede necesitar desglosarse en filas más pequeñas si sus partes tienen estados diferentes.

**Interpretación de P0 para ejecución:** P0 significa requisito obligatorio antes de habilitar la capacidad correspondiente, no que deba entregarse íntegramente en S01. S06 puede entregar primero el modelo canónico y sus snapshots sin workers; S08 aporta provenance y budgets efectivos de inferencia. Los workers/sandbox siguen siendo P1 de S06 y no pueden activarse hasta que los gates P0 aplicables estén verificados.

**Distinción de prioridad para tools:** FR-TOL-003 y FR-POL-001 establecen la autorización server-side por invocación como control P0 de S01; FR-TOL-007 entrega el enforcement integrado en Tool Gateway como capacidad P1 de S09. La autorización base no sustituye el gateway completo, y el gateway no puede habilitarse antes de que exista la base P0.
## Requisitos incorporados por la propuesta de plataforma agentic

Los siguientes requisitos quedan asignados al roadmap, pero permanecen planned hasta que exista implementación y evidencia verificable.

| Requisito/capacidad | Dominio | Sprint objetivo | Estado observado | Evidencia / condición de cierre |
|---|---|---:|---|---|
| FR-TSK-004 | DAG cycle validation | S04 | planned | Validar grafo completo y rechazar ciclos directos/indirectos con ciclo testigo antes de publicar |
| FR-PLN-001 | Deterministic planner | S04 | planned | Orden topológico O(V+E) estable y reproducible sin mutar definición del plan |
| FR-PLN-002 | Immutable plan versions | S04 | planned | Versiones inmutables con digest, schema version, referencias exactas y snapshots por Execution |
| FR-PLN-003 | Controlled replanning | S04 | planned | Nueva versión con diff, motivo, autorización, digest semántico y carry-forward/reuse seguro sin duplicar efectos inciertos |
| FR-PLN-004 | Plan/task ownership | S04 | planned | MissionPlanVersion/PlanTaskDefinition/PlanDependency separados de Task instances con plan_version_id/node_key/instance_key |
| FR-PLN-005 | Mission lifecycle | S04/S06 | planned | Transiciones de Mission en Kernel; completion/failure/cancel solo tras reconciliar nodos requeridos, Tasks, Executions y efectos externos |
| FR-SCH-001 | Scheduler fairness & admission | S07 | planned | Elegibilidad, fairness tenant/proyecto, aging, quotas, límites de concurrencia, admission control y backpressure |
| FR-SCH-002 | Scheduler liveness | S07 | planned | Clasificar dependencia imposible, stalls, lease expiry y starvation; pruebas de no-deadlock, fencing y recuperación |
| FR-ORC-001/002/003 | Durable orchestration | S07 | planned | ADR-009 aprobado, benchmark, adapter, recovery/failure tests y reconciliación |
| FR-TSK-007 + FR-EXE-009/010 | Execution model | S06 | planned | Task/Execution/Attempt con identidad diferenciada, historial de intentos, resultados/errores/artefactos y validación estructurada por Kernel |
| FR-POL-001 + CAP-009 | Authorization | S01 | planned | Authz por actor, tenant, proyecto, recurso y contexto en cada invocación; pruebas negativas server-side |
| FR-APR-001 + CAP-014 | Approval governance | S09 | planned | Approval ligado a hash canónico, destino, scopes, expiración y versión de policy; pruebas de replay, cambio de payload y separación de funciones |
| FR-TOL-007 | Tool Gateway enforcement | S09 | planned | Enforcement centralizado de schemas, policy y autorización en cada tool/MCP invocation; la autorización base P0 de FR-TOL-003/FR-POL-001 debe existir desde S01; no habilitar tools con efectos externos antes de S09 |
| FR-AUTO-001 | Safe remediation | S10/S12 | planned | Detección/propuesta/simulación, aprobación independiente y enforcement; sin autoaprobación ni cambios autónomos de policy |
| FR-COST-001 | Cost governance | S08 | planned | Budget reservations, usage ledger, conciliación y concurrencia |
| FR-EXE-002 / FR-MDL-001 | Model provenance & capability conformance | S08 | `planned` | Recibo distingue configuración NEXUS, métricas Gateway y usage/cost reportados; model deployment revision fijada o alias resuelto; capabilities probadas por adapter/API/model/modalidad; unknown bloquea requisitos obligatorios. |
| FR-MDL-002 | Routing and fallback governance | S08 | `planned` | Fallback conserva clasificación, residencia, retención, consentimiento, capacidades y techo de coste; no elude policy, denegación, rate limit o budget; cada cambio de target queda auditado. |
| FR-MDL-003/004 | Usage evidence & budget reconciliation | S08 | `planned` | Ledger append-only con estimado/reportado/conciliado y pricing snapshot; streaming/timeouts/retries/cargos tardíos; idempotencia, reserva y no liberación ante outcome incierto. |
| FR-QLT-003 | Holdout integrity | S10 | `planned` | Splits versionados, owner independiente, holdout sellado, detección de contaminación/duplicados y acceso auditado; una exposición invalida el holdout. |
| FR-QLT-004 | Evaluator integrity | S10 | `planned` | Jueces calibrados contra adjudicación humana; sesgo/false positives/negatives medidos; no son árbitros únicos ni pueden cambiar rúbrica/policy/dataset o autoaprobar. |
| FR-QLT-005 | Experiment reproducibility & rollback | S10/S12 | `planned` | Prompt/model/adapter/dataset/evaluator digest fijados; muestra y dispersión/intervalos, guardrails por segmento; shadow/canary aislados y rollback probado. |
| FR-EXP-001–005 | Operator experience | S11 | planned | APIs estables, authz, auditoría, contratos y pruebas UI/SDK |
| NFR-DUR-001, NFR-DUR-002, NFR-DUR-003, NFR-DUR-004; NFR-COST-001, NFR-COST-002; NFR-PORT-007, NFR-PORT-008, NFR-PORT-009; NFR-OPS-001; NFR-OBS-007 | Quality attributes | S06–S12 | planned | Failure tests, límites, compatibilidad, exportación, correlación y runbooks |

No elevar un requisito compuesto a verified si algún criterio esencial no se ha probado. Desglosar la fila cuando sus subcapacidades tengan estados distintos.

## Trazabilidad adicional — composición de inferencia

| Requisito/capacidad | Dominio | Sprint objetivo | Estado observado | Evidencia / condición de cierre |
|---|---|---:|---|---|
| Composición opcional de inferencia | Intelligence / Model Gateway | S08 | `planned` | Requiere ADR-012, adapter NEXUS, destinos allowlisted, matriz por motor/modelo/hardware, paridad determinista, benchmark pareado, threat review y fallback sin cambio de política. NeuralSplice es solo candidato de evaluación. |
| NFR-SEC-011, NFR-REL-011, NFR-PERF-009, NFR-PORT-010, NFR-QUAL-006, NFR-OBS-008 | Quality attributes | S08/S10/S12 | `planned` | Pruebas de destinos, aislamiento, recuperación, paridad, benchmarks reproducibles, compatibilidad y telemetría sin secretos. |

Estas filas no alteran el estado de implementación ni añaden un sprint al roadmap. La capacidad permanece `planned` hasta que exista implementación aprobada y evidencia verificable.


## Criterios transversales ampliados — cancelación y policy temporal

| Requisito relacionado | Sprint | Estado | Criterio adicional de aceptación |
|---|---:|---|---|
| FR-EXE-007/008 + FR-EXE-009/010 | S06/S07 | `planned` | CancelTask CAS sobre Task (`cancellation_requested`) y CancelExecution CAS sobre Execution (`CANCELLATION_REQUESTED`); Attempt usa `CANCELLING`. Coordinador durable idempotente vía Outbox/Inbox; `CANCELLED` solo tras terminación verificada y reconciliación; conservar `OUTCOME_UNKNOWN` ante incertidumbre. Cierre de Task solo tras reconciliar todas las Executions; fencing, revocación de grants y efectos externos; probar caída entre agregados, duplicados y carrera cancel/complete. |
| FR-GOV-002 / FR-POL-001 | S01/S09 | `planned` | Snapshot de policy para provenance separado de reautorización vigente por cada efecto; revocación/cache invalidation y policy rollback inmutable probados. |
| FR-GOV-006 | S01/S05/S09/S12 | `planned` | Tenant ownership y FK/consultas/cache/colas/stores aislados; suite negativa cross-tenant en servicios reales y restauración sin grants obsoletos. |
| FR-EXE-001 / Artifact integrity | S06/S12 | `planned` | Runtime solo propone artifact_refs; staging tenant-scoped, digest server-side, MIME/tamaño/clasificación/ACL validados antes de promoción inmutable; GC no elimina blobs referenciados; pruebas de huérfanos, spoofing y cross-tenant. |

Estos criterios amplían requisitos existentes; no crean capacidades implementadas ni cambian sprint/prioridad.


## Trazabilidad adicional — identidad y delegación

| Requisito | Área / sprint | Estado | Criterio de aceptación |
|---|---|---|---|
| FR-IAM-001 | Identity / S01 | planned | Principal humano identificado por issuer+subject; validación de issuer, audience, firma, expiración y rotación; tests negativos reales. |
| FR-IAM-002 | Identity / S01 | planned | Service principals separados de usuarios y agentes; credenciales con owner, scope, expiración, rotación y revocación. |
| FR-IAM-003 | Authorization / S01 | planned | Contexto de tenant y actor construido server-side; IDs/headers/payloads del cliente no son autoridad; ownership validado por recurso. |
| FR-IAM-004 | Delegation / S01/S09 | planned | Delegación conserva actor original y principal efectivo; scopes limitados por intersección; no privilege escalation ni ciclos. |
| FR-IAM-005 | Distributed execution / S06/S07/S09 | planned | Contexto propagado a jobs/eventos con integridad, audience y expiración; consumidores revalidan grants y policy antes del efecto. |
| FR-IAM-006 | Revocation / S01/S09/S12 | planned | Revocación de sesión, membership, service credential y delegación bloquea nuevas acciones; cache invalidation y ventanas medidas. |

Estos identificadores formalizan criterios de aceptación documentales; no afirman que existan entidades IAM, middleware, OIDC del API o enforcement implementado. Deben reconciliarse con Product Requirements y Capability Catalog antes de aprobar baseline de requisitos.


## Trazabilidad adicional — Memory OS, privacidad y datos derivados

| Requisito | Dominio / sprint | Estado observado | Criterio de aceptación |
|---|---|---|---|
| FR-MEM-005 | Memory authorization / S01-S05 | planned | `memory_type` y `scope_type` ortogonales; tenant/scope/ACL derivadas de AuthorizationContext server-side y aplicadas antes de retrieval; revalidación canónica por fragmento antes de prompt assembly; pruebas reales cross-tenant, spoofing y revocación TOCTOU. |
| FR-MEM-006 | Memory provenance / S05 | planned | Lineage source→chunk→embedding/cache/export con source version/hash, owner, classification, purpose y retention; cada derivado localizable. |
| FR-MEM-007 | Erasure / S05-S12 | planned | Commit canónico `DELETE_PENDING` + tombstone + Outbox bloquea lecturas/cache/prompt/index inmediatamente; purga idempotente con estados por store y evidencia. Legal hold impeditivo bloquea purga física y mantiene caso abierto; `DELETED` solo tras conciliar fuentes/stores online; backup expiry separado como `BACKUP_EXPIRY_PENDING`, inaccesible y no reindexable. |
| FR-MEM-008 | Recovery / S05/S12 | planned | Restore aplica ledger posterior de tombstones, restricciones, revocaciones, legal holds y retención antes de habilitar workers/retrieval; backup-retained data permanece inaccesible/no reindexable; pruebas anti-resurrection. |
| FR-MEM-009 | Cache isolation / S05/S10 | planned | Cache key incluye tenant/scope/ACL/policy/source version; cada hit revalida; cero reuse cross-scope. |
| FR-MEM-010 | Classification / S05/S08/S10 | planned | Embeddings/evaluation heredan clasificación; secret scanning, minimización y provider policy; no envío externo no autorizado. |

La matriz existente FR-MEM/FR-GOV-005 se desglosa para distinguir persistencia textual parcial, autorización de retrieval, provenance, borrado distribuido, restauración y cache. El baseline no demuestra los requisitos nuevos ni habilita retrieval vectorial.


## Trazabilidad adicional — consistencia de indexación y stores derivados

| Requisito | Dominio / sprint | Estado observado | Criterio de aceptación |
|---|---|---|---|
| FR-MEM-011 | Outbox/index delivery / S05-S07 | planned | Registro canónico + desired generation + Outbox en una transacción; solo tras commit se genera embedding/indexa; entrega at-least-once, Inbox/dedup, retries, DLQ, checkpoints y redrive auditado; pruebas crash/ack ambiguo. |
| FR-MEM-012 | Version fencing / S05-S12 | planned | Source version/generación monotónica; eventos stale/duplicados no-op; `superseded`, `DELETE_PENDING` y tombstone nunca visibles; tombstone prevalece ante update/delete/reindex/restore; pruebas con workers concurrentes y write race. |
| FR-MEM-013 | Freshness/reindex / S05/S10/S12 | planned | Desired/applied generation y watermarks; retrieval solo de generación completa y source version vigente; nunca stale-serving de versión superseded; backfill con snapshot/high-water mark/catch-up/cutover fenced; métricas/SLO aprobados. |

Estos requisitos amplían FR-MEM-005–010. `memory_type` (working/episodic/semantic/procedural) y `scope_type` (organization/project/agent/execution/user) son ejes separados. La entrega at-least-once no es exactly-once; la idempotencia y fencing son obligatorios. El retraso de una proyección puede reducir disponibilidad/resultados, nunca relajar autorización ni permitir datos stale. La solicitud de borrado, deny lógico, purga online y expiración de backups son estados distintos y no pueden resumirse en un único booleano.

## Trazabilidad — Tool/MCP trust boundary y egress

| Requisito | Sprint objetivo | Estado | Evidencia de aceptación |
|---|---:|---|---|
| FR-TOL-008 | S01/S09 | planned | Actor original/workload/principal efectivo y cadena de delegación autenticados; scopes por intersección; revocación y reautorización antes del efecto. |
| FR-TOL-009 | S03/S09 | planned | Registro MCP con identidad/endpoints aprobados, owner, manifest/schema digest, versionado, review state y revocación; tool nueva o drift bloqueados. |
| FR-TOL-010 | S06/S09/S12 | planned | Egress deny-by-default; SSRF, DNS rebinding, redirect, rangos privados/link-local/metadata y puertos no permitidos bloqueados desde sandbox real. |
| FR-TOL-011 | S05/S08/S09/S10 | planned | Provenance/clasificación conservadas; outputs no confiables; prompt injection, secret canaries y transferencia externa no autorizada bloqueados. |
| FR-TOL-012 | S03/S06/S09/S12 | planned | Digest/provenance de manifests, schemas, imágenes y dependencias; pinning por ejecución, suspensión y kill switch auditados. |
| FR-SEC-013 | S06/S09/S12 | planned | Aislamiento real de proceso/filesystem/red y cuotas duras; sin host mounts/socket Docker/credenciales globales; escape y resource-exhaustion tests. |

Estos requisitos refinan FR-TOL-001/002/007, FR-IAM-001–006 y FR-APR-001; no crean una fase adicional ni cambian las prioridades de los gates. Ninguno está demostrado en el baseline.


## Trazabilidad adicional — Agent Registry y lifecycle

| Requisito | Dominio | Sprint objetivo | Estado observado | Evidencia / condición de cierre |
|---|---|---:|---|---|
| FR-AGT-008 | Agent identity & ownership | S01/S03 | `planned` | Identidad namespaced por tenant/owner, referencias no reutilizables, ownership server-side y pruebas negativas cross-tenant; el modelo actual usa nombre global único y no demuestra tenant ownership. |
| FR-AGT-009 | Immutable manifest versions | S03 | `planned` | Versiones publicadas inmutables, canonicalización determinista, digest y closure de prompts/schemas/skills/dependencias fijado; AgentDefinition actual solo almacena JSON mutable con version integer. |
| FR-AGT-010 | Capability conformance | S03/S06 | `planned` | Claims separados de conformance, eligibility y autorización; evidencia exacta por agent/adapter/runtime/contract/environment y pruebas de claims falsos o incompatibles. |
| FR-AGT-011 | Assignment eligibility | S04/S06/S07 | `planned` | Selección determinista por capacidades conformes, policy, clasificación, región, presupuesto, concurrencia y disponibilidad; registrar razones y fijar Assignment/RuntimeBinding. |
| FR-AGT-012 | Registry lifecycle & revocation | S01/S03/S09 | `planned` | Transiciones autorizadas/auditadas, suspensión/revocación efectiva, invalidación de grants y carreras con asignación; no basta actualizar un enum o etiqueta YAML. |
| FR-AGT-013 | Safe rollout & rollback | S03/S06/S10/S12 | `planned` | Versiones nuevas no mutan ejecuciones fijadas; shadow/canary sin side effects, rollback detiene nuevas asignaciones y preserva in-flight work/auditoría. |
| FR-AGT-014 | Teams & handoffs | S04/S06/S09 | `planned` | Composición versionada, handoff con provenance/contexto mínimo, receptor revalida permisos; grants y credenciales nunca se heredan automáticamente. |
| FR-AGT-015 | Runtime readiness & capacity | S06/S07/S10 | `planned` | Health/capacity autenticados, con origen/timestamp/TTL, separados de estado administrativo; Scheduler aplica backpressure y no trata disponibilidad como autorización. |

Todos los requisitos permanecen `planned`; la inspección del baseline no encontró Registry, lifecycle completo, Runtime Manager, Agent Teams ni asignación por conformance. La especificación se desarrolla en [Agent Registry, identidad y ciclo de vida](agents/AGENT-REGISTRY-AND-LIFECYCLE.md).
