# Changelog

## 2026-12-26 — Agent Registry, identidad y lifecycle

- Añadida especificación de identidad namespaced, ownership, manifiestos inmutables y digest del closure ejecutable.
- Separados capability claims, conformance, eligibility y authorization; definidos assignment, delegación y handoffs auditables.
- Añadidos lifecycle de suspensión/revocación, upgrades/rollback, health/capacity y pruebas negativas.
- FR-AGT-008–015 y gates S03/S04/S06/S07/S09/S10/S12 alineados; baseline y brechas registrados. Todo permanece planned; sin cambios de implementación.


All notable repository changes are recorded here. This file tracks repository changes, not deployment status.

## 2026-12-25 — Mission Planning y Scheduler

- Separados MissionPlanVersion/PlanTaskDefinition/PlanDependency inmutables de Task instances y su lifecycle.
- Definido lifecycle de Mission, replanificación segura, ciclo testigo y orden topológico determinista.
- Especificados scheduler elegible, fairness tenant/proyecto, aging, cuotas, backpressure y detección de stalls/starvation.
- Añadidos FR-PLN-004/005 y FR-SCH-001/002 con gates S04/S07; baseline y brechas documentados, sin implementación.

## 2026-12-25 — Memory OS: taxonomía, indexación y borrado coherentes

- Separados memory_type, scope_type y categorías semánticas; Project/Agent se tratan como scopes.
- Alineado commit canónico + Outbox y generación de embeddings post-commit con Inbox/fencing.
- Prohibido servir versiones superseded/tombstoned durante reindexación.
- Separados deny lógico, purga online, legal hold y expiración de backups; restore aplica ledger antes de reabrir retrieval.
- Baseline de memoria documentado con evidencia del código; capacidades avanzadas siguen planned/no implementadas.
- Marcada la especificación heredada de memoria como histórica/no normativa, con precedencia explícita del documento canónico.

## 2026-12-25 — Model Gateway y evaluación robusta

- Separada la provenance de configuración NEXUS, mediciones Gateway y usage/cost declarados y conciliados por proveedor.
- Definidos deployment/model revision, conformance de capabilities, fallback gobernado y ledger append-only para streaming, retries y cargos tardíos.
- Añadidos holdout sellado, control de contaminación, suficiencia estadística, calibración de jueces y defensas frente a reward hacking.
- FR-EXE-002, FR-MDL-001–004 y FR-QLT-003–005 permanecen planned; cambios documentales sin implementación ni benchmarks.

## 2026-12-25 — Snapshot reproducible y artefactos confiables

- Definida captura optimista de snapshots entre agregados independientes, con aggregate-version fencing y commit local de Execution.
- Definido staging tenant-scoped y promoción server-side de artifact_refs; GC seguro de blobs huérfanos.
- Endurecido el cierre de cancelación: incertidumbre externa mantiene OUTCOME_UNKNOWN; clasificación administrativa no equivale a reconciliación.
- Especificación objetivo; no implica snapshots, Storage Adapter, runtime ni GC implementados.

## 2026-12-25 — Alineación de cancelación y recuperación

- Alineados Execution Plane, Reliability, Traceability y Sprint Backlog: Task `cancellation_requested`, Execution `CANCELLATION_REQUESTED`, Attempt `CANCELLING`.
- `CANCELLED` exige terminación verificada y reconciliación; la incertidumbre conserva `OUTCOME_UNKNOWN`; Task cierra tras reconciliar sus Executions.
- Especificación objetivo; no implica modelo Execution/Attempt ni cancelación implementados.

## 2026-12-25 — Ownership de agregados y cancelación de Execution

- Corregida la tabla de agregados: MissionPlanVersion posee el DAG, Task posee su lifecycle y Execution su snapshot/lifecycle con Attempts append-only.
- Alineada la máquina de estados de Execution con `CANCELLATION_REQUESTED`; el cierre exige terminación verificada y reconciliación, o conserva `OUTCOME_UNKNOWN`.
- Baseline inspeccionado: solo Mission/Task/TaskDependency básicos; sin Execution, Attempt, snapshots ni cancelación coordinada. Cambio documental, requisitos siguen planned.

## 2026-12-25 — Cancelación coordinada entre agregados

- Separados CancelTask (raíz Task) y CancelExecution (raíz Execution); eliminada la suposición de CAS/transacción compartida.
- Añadido cancellation_requested, coordinador durable idempotente por Execution y cierre de Task tras reconciliación.
- Definidos replay idempotente, 202 Accepted, fencing compatible con canal de control, resultados tardíos y pruebas de caída/redelivery entre agregados.
- Alineados Domain Model, Execution Plane, Product Requirements, Traceability, Sprint Backlog y Documentation Review.
- Todo sigue planned y documental; no se implementa ni fusiona. PR #11 permanece Draft.

## 2026-12-25 — Propiedad de agregados y límites transaccionales

- Aclarada la propiedad única de MissionPlanVersion/DAG, Task lifecycle, Execution durable, ExecutionAttempt técnico y RuntimeInstance efímero.
- Añadida matriz de raíz de agregado/estado gobernado y reglas de transacción local, coordinación multiagregado y efectos externos.
- Separadas aggregate_version, schema_version, event_id, causation_id y correlation_id; reforzada la frontera entre eventos de runtime, DomainEvents y Outbox.
- Corregida la numeración duplicada de la sección de identidad en Domain Model.
- Actualizada la auditoría y el registro; revisión semántica sigue abierta, PR #11 Draft. Cambio documental solamente, sin implementación ni merge.

## 2026-12-25 — Consistencia cross-store y carreras de indexación

- Cerrada la especificación objetivo de Outbox transaccional, entrega at-least-once, Inbox/deduplicación, retries/DLQ y redrive auditado.
- Añadidos source-version/index-generation fencing, precedencia deny-first del tombstone ante eventos atrasados y carreras update/delete/reindex/restore.
- Definidos desired/applied generation, watermarks, cache invalidation/revalidation y cutover de backfill con snapshot/high-water mark/catch-up.
- Ordenado restore: PostgreSQL canónico, ledger posterior de borrados/revocaciones, reconstrucción de Redis/Qdrant y pruebas negativas antes de reabrir tráfico.
- Añadidos FR-MEM-011–013 y gates S05/S06/S07/S10/S12; todos permanecen planned. SLO numéricos pendientes de medición; sin implementación ni cambio de prioridad.
- Revisión semántica continúa abierta; PR #11 Draft. Sin cambios en main, Production, OAuth o secretos.

## 2026-12-25 — Auditoría de Memory OS, aislamiento y borrado

- Ampliados Memory Architecture y Data Governance con autorización pre-retrieval y revalidación pre-prompt, provenance de derivados, clasificación heredada, cache isolation, tombstones deny-first, purga distribuida y restore anti-resurrection.
- Ampliado Threat Model con vector ACL bypass, retrieval TOCTOU, cache leakage, embedding leakage, stale index, deletion incompleta y backup resurrection.
- Añadidos FR-MEM-005–010, criterios S05 y trazabilidad; todos permanecen planned.
- El baseline conserva memoria relacional y búsqueda textual; Qdrant/Redis en Compose no demuestran retrieval vectorial ni cache de memoria. Sin implementación ni habilitación de acceso multi-tenant remoto.
- Revisión semántica reabierta; PR #11 permanece Draft. Sin cambios en main, Production, OAuth o secretos.

## 2026-12-25 — Auditoría de identidad, delegación y contexto multi-tenant

- Diferenciados principals humanos, de servicio, agente y delegados; especificados issuer+subject, audiences por servicio, lifecycle de memberships/credentials y revocación.
- Añadido contexto de autorización server-side y propagación segura a jobs/eventos; revalidación al consumir y antes de efectos externos.
- Ampliados Security & Policies, Threat Model, Domain Model, Product Requirements, Capability Catalog, Sprint Backlog y Requirement Traceability con FR-IAM-001–006.
- La autenticación GitHub OAuth del portal sigue separada de la identidad/autorización del API FastAPI. Todos los requisitos nuevos permanecen planned; no se implementó IAM ni se habilitó exposición remota.
- Revisión semántica abierta. PR #11 permanece Draft; sin merge, sin cambios en main/Production y sin implementación.

## 2026-12-24 — Contratos de Outbox y recuperación de eventos

- Especificado el commit atómico de agregado + DomainEvent + OutboxMessage; separado de la publicación asíncrona y de los efectos del consumidor.
- Añadidos estados de Outbox, claim/lease/fencing, ack ambiguo, entrega at-least-once, orden por agregado, Inbox/deduplicación y tratamiento de poison messages.
- Definidos redrive autorizado, retención, backup/restore, aislamiento tenant, métricas y pruebas de fallo/concurrencia.
- Separados los eventos observacionales del Runtime stream de DomainEvents confirmados y mensajes Outbox; secuencia monotónica por Attempt.
- Reabierta revisión semántica de API/Event Contracts. Baseline sigue sin Outbox/dispatcher/consumidores demostrados; requisitos permanecen partial/planned según trazabilidad. Cambio documental; PR #11 Draft.

## 2026-12-24 — Snapshots inmutables y reservas presupuestarias

- Aclarada la identidad: una Execution durable puede contener múltiples Attempts append-only; no se crea una Execution por retry técnico.
- Especificado el snapshot reproducible: referencias inmutables, digests, canonicalización versionada, captura consistente y persistencia atómica; secretos excluidos.
- Detallado el protocolo de reservas presupuestarias concurrentes: idempotencia, ledger append-only, consumo, conciliación, liberación compensatoria y tratamiento de cargos tardíos/outcomes inciertos.
- Añadidas pruebas requeridas para carreras, fallos parciales, replay, cambios de policy y efectos externos inciertos.
- Requisitos permanecen planned; cambio documental sin implementación ni adopción de dependencias. PR #11 sigue Draft; requiere CI y Preview del nuevo HEAD.

## 2026-12-24 — Reconciliación de ejecución P0/P1

- Desglosada la trazabilidad de FR-EXE-001–004: Execution/snapshots (S06), provenance de proveedor/modelo (S08), budgets aplicables (S01/S06/S08) y eventos de ciclo de vida/outbox (S06/S07).
- Aclarado que P0 es un gate previo a habilitar la capacidad, no ejecución autónoma en S01. El modelo canónico se entrega antes de workers; workers/sandbox siguen P1 y bloqueados por controles P0.
- Requisitos siguen `planned`. Cambio solo documental; requiere CI/Preview propios. Sin cambios en Production, OAuth o secretos; PR #11 sigue Draft.

## 2026-12-24 — Trazabilidad de autorización y Preview

- Separada la autorización server-side P0 de S01 (`FR-TOL-003`, `FR-POL-001`, `CAP-009`) del enforcement integrado en Tool Gateway P1 de S09 (`FR-TOL-007`); approvals quedan como fila independiente. Todos siguen `planned`.
- NEXUS CI y sincronización Preview del HEAD `090a76899a3966dda5a2c336a7ac204a6dbb656a` terminaron `success`; deployment `dpl_DAiNvFgqPn4CJup39Ce5FBgaEXJb` quedó `READY` y el alias Preview estable fue reasignado/verificado contra ese deployment.
- Los cambios documentales de esta reconciliación requieren CI y deployment propios. No se modificó Production, OAuth ni secretos; PR #11 sigue Draft y no se inició implementación.

# Changelog

## Unreleased — investigación de tecnologías externas

- Añadida investigación comparativa de repositorios para inferencia, memoria, optimización de prompts, evaluación, observabilidad, ejecución durable, salidas estructuradas y guardrails.
- Añadido ADR-013 propuesto para gobernar evaluación/adopción mediante adapters, benchmarks, revisión de licencias, seguridad y estrategia de salida; no selecciona proveedores.
- Ampliados Model Gateway, evaluación de agentes, glosario e índice documental con límites de autoridad, criterios de medición y referencias.
- Registrado el nuevo documento en el control documental como revisión semántica en curso; no se declara cerrada la auditoría del corpus.
- Segunda pasada de releases: referencias de versiones para vLLM, SGLang, Graphiti, DSPy, Promptfoo y Langfuse; añadidos hallazgos de compatibilidad/seguridad y campos de evidencia pendientes.
- Corregida la clasificación de BAML como herramienta de funciones tipadas/salidas estructuradas; releases observados no se tratan como pins aprobados.
- Documentación únicamente: sin dependencias, código de ejecución, configuración, secretos, OAuth ni despliegues Production.
- Añadida evaluación individual de los 24 repositorios candidatos: valor, encaje, prioridad, coste, bloqueadores y pruebas; se introducen gates eliminatorios y se mantienen como unknown los datos sin evidencia.
- Validación del HEAD 54a3d89f: NEXUS CI y sincronización aislada Preview SUCCESS; deployment dpl_H2Di1R3KBggmP2RUEKRtJkSkakD4 READY; alias Preview reasignado y verificado. Sin cambios en Production, sin merge y sin implementación.
- Aclarados requisitos de plataforma Linux/WSL para vLLM y el stack PyTorch/CUDA de SGLang v1.0.1; corregido enlace canónico del candidato Hindsight. Sin declaración de compatibilidad de hardware ni adopción.
- Reconciliado el Document Control Register: corregido un separador de línea que unía dos filas, actualizado el inventario a 2026-12-24 y confirmado el recuento de 87 documentos (62 revisiones focalizadas, 19 en revisión semántica y 6 históricos). Actualizada DOCUMENTATION-REVIEW con el estado operativo verificado del HEAD a0d4f8d; los cambios documentales requieren nueva ejecución de CI antes de considerarse validados.
- Eliminada de Preview OAuth Setup una referencia obsoleta a un deployment/commit concreto; el documento ahora define el alias estable como callback y trata el destino Vercel como dato operativo verificable. Actualizada su fecha de inspección en el registro.
- Ampliado el glosario con TOCTOU y SSRF, términos usados en controles de autorización y revisión de destinos de red; añadidos al autoenlace del renderer tras detectar el faltante en CI.
- Revalidado el HEAD e30af451: CI completo SUCCESS en pruebas FastAPI, auditoría documental de 87 archivos y type-check/build Next.js; sincronización aislada Preview SUCCESS; deployment dpl_9x7qcr3ECYWsQWCmQNJN8qPHN2PB READY y alias Preview estable verificado. Advertencias no bloqueantes: un enlace externo vLLM respondió 429 y Vercel señaló dependencias SWC faltantes en lockfile. Sin merge ni cambios Production.
- Endurecido el workflow de sincronización Preview: workflow_dispatch solo se ejecuta desde el branch documental autorizado; los Pull Requests también validan el branch de origen. `scripts/audit_docs.py` ahora comprueba los guards y el destino Preview para evitar regresiones. Documentado el gate y actualizado el índice para incluir ADR-013. Alineadas las fechas/alcance de auditoría y trazabilidad con la distinción entre baseline de código histórico y HEAD documental actual.
- Reconciliados los gates P0 de identidad, autorización deny-by-default, aislamiento de tenant y cuotas entre Product Requirements, Roadmap, Sprint Backlog y Requirement Traceability; el Tool Gateway/approvals sigue siendo gate S09 y ninguna tool externa se habilita antes de ese enforcement.

- Reabierta la revisión semántica de `DEPLOYMENT-AUTOMATION.md`: se corrigió la rama Preview obsoleta `docs/enterprise-completion-review` por `docs/nexus-agent-platform-proposal`, alineando triggers, guard manual, destino Preview y alias estable con el workflow vigente. El registro pasa a 61 revisiones focalizadas, 20 semánticas y 6 históricas; login posterior a la reasignación aún pendiente.

- Corregida la tabla de riesgos OAuth de `DOCUMENTATION-REVIEW.md`: separa la configuración histórica de PR #10, el branch autorizado de PR #11 y la reconfirmación funcional aún pendiente tras la reasignación del alias. No se declara login actual verificado.
- Validado el HEAD `966039c2`: NEXUS CI (FastAPI, auditoría documental y build/type-check Next.js) y sincronización aislada Preview SUCCESS; deployment `dpl_683anCFJsBdvTApRzuNSr8YevQHP` READY. Reasignado y verificado el alias Preview estable al deployment de ese SHA. OAuth interactivo tras la reasignación sigue pendiente de confirmación del usuario; sin merge, cambios Production ni implementación.

All notable repository changes are recorded here. This file tracks repository changes, not deployment status.

## 2026-12-25 — Identidad de eventos y comandos asíncronos

- Precisada la procedencia en DomainEvents: actor original, principal efectivo, workload y referencias de delegación/autorización sin incluir credenciales.
- Separadas las observaciones versionadas del runtime de los DomainEvents canónicos aceptados por Kernel.
- Definido el significado de 202 Accepted y la referencia idempotente de comando; aceptación no equivale a terminación.
- Cambio documental; no añade endpoints ni implica IAM, Outbox/Inbox, dispatcher o cancelación implementados.


## 2026-12-22 — Documentation integrity audit

- Rewrote Implementation Status against the merged repository commit, actual API routes, SQLAlchemy models, Compose, tests and workflows.
- Corrected the root README to distinguish the local backend baseline from the Vercel documentation portal.
- Replaced the legacy API inventory with observed routes and explicit implementation gaps.
- Updated S01/S04 backlog notes, release-gate status and requirement traceability with observed implementation states; cycle detection, Alembic migrations, durable event delivery and production backend remain unverified or unimplemented.
- Added explicit evidence and limits for PR #9 CI and the Vercel portal deployment.

## 2026-12-22 — Kernel atomic domain events

- Persisted agent, mission, task creation and task transition domain events in the same SQLAlchemy transaction as their corresponding successful Kernel commands.
- Added row locking for task transitions on databases that support SELECT FOR UPDATE.
- Rejected duplicate task dependency IDs.
- Added API tests for successful command events, rejected transitions without an event and duplicate dependency rejection.
- PR #9 merged as commit 34130347f910a08b0860b5012a3b7d779b1c56d2. CI ran on the PR head before merge; the Vercel Production deployment verifies the documentation portal only.

## 2026-12-22 — Enterprise documentation completion

- Added product operating model, data governance and privacy, API/event contract standard, agent evaluation, SRE/capacity, disaster recovery and integration/extensibility documentation.
- Expanded product requirements, capability catalog, non-functional requirements and traceability.
- Aligned delivery roadmap and sprint backlog with ADR-008: framework-neutral Native Runtime first; external frameworks remain optional adapters.
- Marked inherited baseline roadmap and project definition as historical references.
- Documentation-only change; no runtime, backend, authentication, sandbox, multi-tenancy or production security capability is implied by these documents.

## Unreleased — propuesta documental de evolución agentic

- Integrada en arquitectura vigente una propuesta de orquestación durable, Experience & Operations como superficie transversal y límites de autoridad entre NEXUS, motores, frameworks y gateways.
- Añadidos ADR-009 (motor durable), ADR-010 (modularidad) y ADR-011 (aprobaciones inmutables), todos propuestos y pendientes de aprobación.
- Ampliados Execution Plane, adapters/MCP, seguridad, threat model, Model Gateway, presupuestos, evaluación, requisitos y criterios de aceptación.
- Distribuidas las capacidades en S01–S12; no se crea sprint adicional ni se declara implementada ninguna capacidad nueva.
- Trazabilidad actualizada y 16 documentos (incluida la guía Preview OAuth) marcados para revisión semántica en el Document Control Register.
- Corregida la evidencia de CI/Preview y documentada la reasignación del alias Preview existente al branch de la propuesta, sin afirmar que el login posterior al cambio ya fue validado.
- Reconciliadas las prioridades P0/P1 del catálogo con requisitos y roadmap: autorización por invocación es P0; el Tool Gateway centralizado es P1 y bloquea el uso de herramientas con efectos externos hasta su entrega.
- Ordenados los identificadores CAP y explicitados uno por uno los NFR agentic en la matriz de trazabilidad.

## Unreleased — evaluación documental de compositor de inferencia

- Añadida evaluación de NeuralSplice como compositor de inferencia opcional detrás del Model Gateway, sin adoptarlo ni añadir dependencias o código de ejecución.
- Propuesto ADR-012 y alineadas arquitectura de referencia, Model Gateway, integración, requisitos no funcionales, catálogo de capacidades, trazabilidad y glosario.
- Registrada la capacidad como `planned` en S08; OECP-1 queda como protocolo externo preliminar opcional y no como contrato obligatorio de NEXUS.
- No se añade sprint ni se altera el estado de implementación; la revisión semántica y los gates del PR siguen abiertos.
- Corregida la fila de arquitectura del Inference Compositor Adapter; validación automática del HEAD anterior completada y registrada, con revisión visual/OAuth aún pendiente.

- Añadida primera captura versionada de siete candidatos P0: tags, fechas de release, commit SHA, Git blob SHA-1 de LICENSE y SPDX por texto inspeccionado; NOTICE raíz/artefactos SBOM no verificados y demás gates permanecen unknown. Registrado el issue vLLM #74329 y su fix upstream como bloqueo específico para Inkling2 short-conv con prefix cache en v0.35.0. No se adopta ni instala ningún candidato.

- Añadido cribado preliminar de advisories para los siete candidatos P0. Se identificaron gates críticos específicos de SGLang, límites de seguridad del Graphiti reference server, reportes GHAD de Mem0, riesgo de ejecución de código de Promptfoo y advisories corregidas en tags de vLLM/DSPy/Graphiti/Mem0. La revisión queda parcial; no hay security clearance ni adopción.

- Corrección de precisión: se inspeccionó SECURITY.md directamente en el tag Graphiti v1.0.1; ese tag sí declara soporte completo 1.x (y security-only para 0.32.x). Se eliminó la inferencia errónea tomada de SECURITY.md en main. Se mantiene el bloqueo de los reference servers por falta de authn/authz, protección de prompt injection y aislamiento group_id.

- Fijada la referencia de SECURITY.md de Graphiti a la URL del tag v1.0.1 y registrado su Git blob SHA-1 para evitar que cambios futuros en main alteren la evidencia histórica.

- Reconciliada la referencia de Langfuse en `EXTERNAL-TECHNOLOGY-RESEARCH.md`: la versión observada descrita es v4.105.0 (24 dic. 2026), no v4.104.0; se actualizó `DOCUMENTATION-REVIEW.md`. La ficha continúa preliminar y sin adopción.

- Separadas las máquinas de estado de Task, Execution, ExecutionAttempt y RuntimeInstance; normalizado el mapeo de resultados del runtime, el tratamiento de `OUTCOME_UNKNOWN` y la distinción entre retry técnico y nueva Execution. Cambio documental; no acredita implementación ni cierre de gates.

- Reconciliado `architecture/DOMAIN-MODEL.md` con los contratos de Execution Plane y Agent Runtime: estados separados para Execution, ExecutionAttempt y RuntimeInstance; Lease/fencing ortogonal; retry técnico separado de replanificación. El registro de control refleja revisión semántica en curso para los documentos afectados.


- Ampliados contratos de cancelación concurrente, resultados tardíos y fencing; separado "cancel solicitado" de terminación confirmada y reconciliación de efectos externos.
- Formalizado aislamiento tenant en relaciones/consultas, stores secundarios, caches, outbox, jobs y operaciones de soporte; añadido requisito de pruebas negativas en servicios reales.
- Definida consistencia temporal de PolicyVersion: snapshot para provenance, reautorización vigente por efecto, revocación, invalidación de cache y rollback mediante versión nueva.
- Actualizados Domain Model, Security and Policies, Threat Model, Requirement Traceability y Documentation Review. Requisitos siguen planned; cambio documental, sin implementación ni cambio de sprint.


- Corregida la contradicción de modelo en Reliability and Recovery: Execution es agregado durable; ExecutionAttempt es el intento técnico.
- Ampliado Disaster Recovery con PITR/WAL, manifiesto de consistencia PostgreSQL/artefactos, reconstrucción de Redis/Qdrant, reconciliación Outbox/Execution, fencing epoch nuevo y protección contra resurrección de revocaciones, borrados y cancelaciones.
- Reabierta revisión semántica de ambos documentos operativos; backups/restore drills y recovery runtime siguen sin evidencia de implementación.


- Definido contrato objetivo para migraciones versionadas, runner single-writer, expand/contract, backfills reanudables, compatibilidad app/esquema, detección de drift y rollback/forward-fix.
- Aclarado que el baseline declara Alembic en pyproject.toml/requirements.txt, pero carece de configuración, revisiones y migrator; el startup sigue usando SQLAlchemy create_all().
- Alineado el gate S01 y reabierta revisión semántica de Deployment, Technical Stack y Sprint Backlog. Sin implementación ni cambio de prioridad.


- Ampliados los contratos HTTP con compatibilidad/deprecación, OpenAPI diff, paginación estable, concurrencia, semántica de Idempotency-Key, errores, rate limits, correlación, privacidad y pruebas de conformidad.
- Corregida la evidencia de Alembic: sí figura en pyproject.toml y requirements.txt; faltan configuración, revisiones y runner, mientras API startup usa create_all(). Dependencia declarada no equivale a migraciones operativas.
- Reabiertas las revisiones semánticas de API Standards y del inventario API baseline. Sin implementación ni cambio de prioridad.

## 2026-12-25 — Seguridad de herramientas, MCP y egress

- Ampliado Threat Model con SSRF/DNS rebinding, spoofing de servidor MCP, manifest tampering, tool-output injection, exfiltración, confusión de credenciales y sandbox/resource abuse.
- Formalizado ToolManifest, estados de confianza sin bypass de policy, autenticación/ciclo de vida MCP, contexto delegado autenticado y ejecución segura por invocación.
- Añadidos FR-TOL-008–012 y FR-SEC-013, criterios de capacidad y trazabilidad, gates S09/S12 y pruebas negativas.
- Alineados Agent Runtime Contracts e Integration & Extensibility con identidad de servidor, digest de manifests/schemas, egress por conexión, clasificación/provenance y revocación.
- Todos los requisitos permanecen planned; no se implementaron Tool Gateway, MCP adapters, egress proxy, sandbox endurecido ni verificación de firmas. PR #11 permanece Draft; sin merge ni cambios en main/Production/OAuth/secretos.
