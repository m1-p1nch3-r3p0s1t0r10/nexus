# Registro de control documental

**Repositorio:** `m1-p1nch3-r3p0s1t0r10/nexus`  
**Fecha de inventario:** 2026-12-26  
**Alcance:** los 87 archivos Markdown del repositorio, no solo el portal documental.  
**Estado general:** auditoría en curso; no declarar corpus completo hasta que cada fila tenga revisión semántica cerrada y los checks automáticos pasen.

Este registro es la fuente central para responsable funcional, clasificación, estado de revisión y fecha. La fecha indica la última inspección/inventario, no aprobación ni revisión semántica completa. Los responsables son roles funcionales, no personas asignadas. La asignación individual deberá hacerse en el proceso de ejecución del proyecto.

## Estados de revisión

- **Inventario confirmado; revisión semántica integral pendiente:** archivo identificado y alcance/categoría clasificados; falta revisar todo su contenido, referencias, consistencia y comportamiento renderizado.
- **Revisión semántica en curso:** lectura y reconciliación iniciada, sin cierre.
- **Revisión focalizada cerrada:** el alcance técnico/estructural indicado se contrastó con fuentes y checks específicos; no equivale a cerrar el corpus completo.
- **Revisión cerrada:** contenido completo contrastado con las fuentes de verdad y referencias; requiere evidencia en la decisión de auditoría.
- **Histórico:** conservar para trazabilidad, marcar explícitamente como no normativo y enlazar la fuente vigente.
- **Plantilla:** validar que campos, instrucciones y ejemplo son utilizables y coherentes con los contratos actuales.

No se utilizará `Revisión cerrada` hasta que se cumplan simultáneamente: coherencia con ADRs/requisitos, estado de implementación correcto, enlaces y anchors válidos, referencias no obsoletas, propietario funcional y revisión registrada. Un documento objetivo debe identificarse como tal y no afirmar implementación.

## Registro por documento

| Documento | Responsable funcional | Tipo | Estado de revisión | Última inspección |
|---|---|---|---|---|
| [`governance/DOCUMENT-CONTROL-REGISTER.md`](DOCUMENT-CONTROL-REGISTER.md) | Documentation Governance | Registro de control | Revisión semántica en curso | 2026-12-24 |
| [`DOCUMENT-INDEX.md`](../DOCUMENT-INDEX.md) | Documentation Governance | Normative or target specification | Revisión semántica en curso | 2026-12-24 |
| [`DOCUMENTATION-REVIEW.md`](../DOCUMENTATION-REVIEW.md) | Documentation Governance | Observed status/audit | Revisión semántica en curso | 2026-12-25 |
| [`GLOSSARY.md`](../GLOSSARY.md) | Documentation Governance | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`PRODUCT-CAPABILITY-CATALOG.md`](../PRODUCT-CAPABILITY-CATALOG.md) | Product | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`PRODUCT-REQUIREMENTS.md`](../PRODUCT-REQUIREMENTS.md) | Product | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`PROJECT-CHARTER.md`](../PROJECT-CHARTER.md) | Product | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`PROJECT-DEFINITION.md`](../PROJECT-DEFINITION.md) | Product | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`REQUIREMENT-TRACEABILITY.md`](../REQUIREMENT-TRACEABILITY.md) | Quality & Requirements | Observed status/audit | Revisión semántica en curso | 2026-12-25 |
| [`agents/ADAPTER-CONFORMANCE.md`](../agents/ADAPTER-CONFORMANCE.md) | Agent Platform | Normative or target specification | Revisión semántica en curso | 2026-12-26 |
| [`agents/AGENT-CATALOG.md`](../agents/AGENT-CATALOG.md) | Agent Platform | Normative or target specification | Revisión semántica en curso | 2026-12-26 |
| [`agents/AGENT-CONTRACT.md`](../agents/AGENT-CONTRACT.md) | Agent Platform | Normative or target specification | Revisión semántica en curso | 2026-12-26 |
| [`agents/AGENT-RUNTIME-CONTRACTS.md`](../agents/AGENT-RUNTIME-CONTRACTS.md) | Agent Platform | Normative or target specification | Revisión semántica en curso | 2026-12-26 |
| [`agents/AGENT-REGISTRY-AND-LIFECYCLE.md`](../agents/AGENT-REGISTRY-AND-LIFECYCLE.md) | Agent Platform | Normative or target specification | Revisión semántica en curso | 2026-12-26 |
| [`agents/AGENT-SYSTEM.md`](../agents/AGENT-SYSTEM.md) | Agent Platform | Normative or target specification | Revisión semántica en curso | 2026-12-26 |
| [`agents/SKILLS-SYSTEM.md`](../agents/SKILLS-SYSTEM.md) | Agent Platform | Normative or target specification | Revisión semántica en curso | 2026-12-26 |
| [`api/API-AND-EVENT-CONTRACTS.md`](../api/API-AND-EVENT-CONTRACTS.md) | API & Platform | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`api/API-STANDARDS.md`](../api/API-STANDARDS.md) | API & Platform | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`architecture/ADRS.md`](../architecture/ADRS.md) | Architecture & Kernel | Normative or target specification | Revisión semántica en curso | 2026-12-23 |
| [`architecture/ARCHITECTURE-INVARIANTS.md`](../architecture/ARCHITECTURE-INVARIANTS.md) | Architecture & Kernel | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`architecture/DOMAIN-MODEL.md`](../architecture/DOMAIN-MODEL.md) | Architecture & Kernel | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`architecture/FRAMEWORK-AGNOSTIC-AGENT-ARCHITECTURE.md`](../architecture/FRAMEWORK-AGNOSTIC-AGENT-ARCHITECTURE.md) | Architecture & Kernel | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`architecture/REFERENCE-ARCHITECTURE.md`](../architecture/REFERENCE-ARCHITECTURE.md) | Architecture & Kernel | Normative or target specification | Revisión semántica en curso | 2026-12-23 |
| [`architecture/SYSTEM-ARCHITECTURE.md`](../architecture/SYSTEM-ARCHITECTURE.md) | Architecture & Kernel | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`architecture/TECHNICAL-STACK.md`](../architecture/TECHNICAL-STACK.md) | Architecture & Kernel | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`delivery/DEFINITION-OF-DONE.md`](../delivery/DEFINITION-OF-DONE.md) | Engineering Delivery | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`delivery/RELEASE-GATES.md`](../delivery/RELEASE-GATES.md) | Engineering Delivery | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`delivery/ROADMAP.md`](../delivery/ROADMAP.md) | Engineering Delivery | Normative or target specification | Revisión semántica en curso | 2026-12-24 |
| [`domain/DOMAIN-MODEL.md`](../domain/DOMAIN-MODEL.md) | Architecture & Kernel | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`domain/LIFECYCLE.md`](../domain/LIFECYCLE.md) | Architecture & Kernel | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`execution/EXECUTION-PLANE.md`](../execution/EXECUTION-PLANE.md) | Architecture & Kernel | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`governance/AUTHENTICATION.md`](../governance/AUTHENTICATION.md) | Security & Governance | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`governance/DEPLOYMENT-AUTOMATION.md`](../governance/DEPLOYMENT-AUTOMATION.md) | Security & Governance | Normative or target specification | Revisión semántica en curso | 2026-12-24 |
| [`governance/DOCUMENTATION-STANDARDS.md`](../governance/DOCUMENTATION-STANDARDS.md) | Security & Governance | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`governance/SECURITY-AND-POLICIES.md`](../governance/SECURITY-AND-POLICIES.md) | Security & Governance | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`governance/THREAT-MODEL.md`](../governance/THREAT-MODEL.md) | Security & Governance | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`governance/TOOLS-AND-MCP.md`](../governance/TOOLS-AND-MCP.md) | Security & Governance | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`implementation/AGENT-CONTRACT.md`](../implementation/AGENT-CONTRACT.md) | Engineering Delivery | Historical/reference | Histórico/referencia; precedencia revisada | 2026-12-22 |
| [`implementation/API-CONTRACTS.md`](../implementation/API-CONTRACTS.md) | Engineering Delivery | Observed status/audit | Revisión semántica en curso | 2026-12-25 |
| [`implementation/IMPLEMENTATION-GOVERNANCE.md`](../implementation/IMPLEMENTATION-GOVERNANCE.md) | Engineering Delivery | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`implementation/IMPLEMENTATION-STATUS.md`](../implementation/IMPLEMENTATION-STATUS.md) | Engineering Delivery | Observed status/audit | Revisión semántica en curso | 2026-12-25 |
| [`implementation/LOCAL-DEVELOPMENT.md`](../implementation/LOCAL-DEVELOPMENT.md) | Engineering Delivery | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`implementation/MEMORY-ARCHITECTURE.md`](../implementation/MEMORY-ARCHITECTURE.md) | Engineering Delivery | Historical/reference | Histórico/no normativo; superseded por memory/MEMORY-ARCHITECTURE.md | 2026-12-25 |
| [`implementation/PROJECT-DEFINITION.md`](../implementation/PROJECT-DEFINITION.md) | Product | Historical/reference | Histórico/referencia; precedencia revisada | 2026-12-22 |
| [`implementation/SECURITY-BASELINE.md`](../implementation/SECURITY-BASELINE.md) | Engineering Delivery | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`implementation/SPRINT-01.md`](../implementation/SPRINT-01.md) | Engineering Delivery | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`implementation/SPRINT-BACKLOG.md`](../implementation/SPRINT-BACKLOG.md) | Engineering Delivery | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`implementation/SPRINT-ROADMAP.md`](../implementation/SPRINT-ROADMAP.md) | Engineering Delivery | Historical/reference | Histórico/referencia; precedencia revisada | 2026-12-22 |
| [`intelligence/MODEL-GATEWAY-AND-MEMORY.md`](../intelligence/MODEL-GATEWAY-AND-MEMORY.md) | Architecture & Intelligence | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`intelligence/EXTERNAL-TECHNOLOGY-RESEARCH.md`](../intelligence/EXTERNAL-TECHNOLOGY-RESEARCH.md) | Architecture & Research | Research/proposal | Revisión semántica en curso | 2026-12-24 |
| [`memory/MEMORY-ARCHITECTURE.md`](../memory/MEMORY-ARCHITECTURE.md) | Architecture & Intelligence | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`operations/DEPLOYMENT.md`](../operations/DEPLOYMENT.md) | SRE & Operations | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`operations/DISASTER-RECOVERY-AND-BUSINESS-CONTINUITY.md`](../operations/DISASTER-RECOVERY-AND-BUSINESS-CONTINUITY.md) | SRE & Operations | Normative or target specification | Revisión semántica en curso | 2026-12-24 |
| [`operations/ENVIRONMENT-MATRIX.md`](../operations/ENVIRONMENT-MATRIX.md) | SRE & Operations | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`operations/OBSERVABILITY.md`](../operations/OBSERVABILITY.md) | SRE & Operations | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`operations/PREVIEW-OAUTH-SETUP.md`](../operations/PREVIEW-OAUTH-SETUP.md) | SRE & Operations | Normative or target specification | Revisión semántica en curso | 2026-12-24 |
| [`operations/RELIABILITY-AND-RECOVERY.md`](../operations/RELIABILITY-AND-RECOVERY.md) | SRE & Operations | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`operations/SRE-OPERATIONS-AND-CAPACITY.md`](../operations/SRE-OPERATIONS-AND-CAPACITY.md) | SRE & Operations | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`platform/INTEGRATION-AND-EXTENSIBILITY.md`](../platform/INTEGRATION-AND-EXTENSIBILITY.md) | Documentation Governance | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`product/DATA-GOVERNANCE-AND-PRIVACY.md`](../product/DATA-GOVERNANCE-AND-PRIVACY.md) | Product | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`product/PRODUCT-OPERATING-MODEL.md`](../product/PRODUCT-OPERATING-MODEL.md) | Product | Normative or target specification | Revisión focalizada cerrada | 2026-12-22 |
| [`quality/AGENT-EVALUATION-AND-QUALITY.md`](../quality/AGENT-EVALUATION-AND-QUALITY.md) | Quality & Requirements | Normative or target specification | Revisión semántica en curso | 2026-12-25 |
| [`reference/HERMES-INSPIRED-ASSISTANT-CAPABILITIES.md`](../reference/HERMES-INSPIRED-ASSISTANT-CAPABILITIES.md) | Architecture & Research | Historical/reference | Histórico/referencia; precedencia revisada | 2026-12-22 |
| [`requirements/NONFUNCTIONAL-REQUIREMENTS.md`](../requirements/NONFUNCTIONAL-REQUIREMENTS.md) | Quality & Requirements | Normative or target specification | Revisión semántica en curso | 2026-12-23 |
| [`templates/ADR.template.md`](../templates/ADR.template.md) | Document Owner of the target artifact | Template | Revisión focalizada cerrada | 2026-12-22 |
| [`templates/AGENT-MANIFEST.template.md`](../templates/AGENT-MANIFEST.template.md) | Document Owner of the target artifact | Template | Revisión focalizada cerrada | 2026-12-22 |
| [`templates/MISSION.template.md`](../templates/MISSION.template.md) | Document Owner of the target artifact | Template | Revisión focalizada cerrada | 2026-12-22 |
| [`templates/PROJECT-DEFINITION.template.md`](../templates/PROJECT-DEFINITION.template.md) | Product | Template | Revisión focalizada cerrada | 2026-12-22 |
| [`templates/SKILL.template.md`](../templates/SKILL.template.md) | Document Owner of the target artifact | Template | Revisión focalizada cerrada | 2026-12-22 |
| [`templates/SPRINT-EXECUTION-RECORD.md`](../templates/SPRINT-EXECUTION-RECORD.md) | Document Owner of the target artifact | Template | Revisión focalizada cerrada | 2026-12-22 |
| [`templates/TASK.template.md`](../templates/TASK.template.md) | Document Owner of the target artifact | Template | Revisión focalizada cerrada | 2026-12-22 |

## Documentación fuera del portal

| Documento | Responsable funcional | Tipo | Estado de revisión | Última inspección |
|---|---|---|---|---|
| [`CHANGELOG.md`](../../../../CHANGELOG.md) | Engineering Delivery | Change history | Revisión focalizada cerrada | 2026-12-24 |
| [`README.md`](../../../../README.md) | Product & Engineering | Entry/overview guide | Revisión focalizada cerrada | 2026-12-22 |
| [`agents/README.md`](../../../../agents/README.md) | Agent Platform | Entry/overview guide | Revisión focalizada cerrada | 2026-12-22 |
| [`agents/skills/developer/SKILL.md`](../../../../agents/skills/developer/SKILL.md) | Agent Platform | Skill definition | Revisión focalizada cerrada | 2026-12-22 |
| [`agents/skills/memory_curator/SKILL.md`](../../../../agents/skills/memory_curator/SKILL.md) | Agent Platform | Skill definition | Revisión focalizada cerrada | 2026-12-22 |
| [`agents/skills/planner/SKILL.md`](../../../../agents/skills/planner/SKILL.md) | Agent Platform | Skill definition | Revisión focalizada cerrada | 2026-12-22 |
| [`agents/skills/project_manager/SKILL.md`](../../../../agents/skills/project_manager/SKILL.md) | Agent Platform | Skill definition | Revisión focalizada cerrada | 2026-12-22 |
| [`agents/skills/researcher/SKILL.md`](../../../../agents/skills/researcher/SKILL.md) | Agent Platform | Skill definition | Revisión focalizada cerrada | 2026-12-22 |
| [`agents/skills/reviewer/SKILL.md`](../../../../agents/skills/reviewer/SKILL.md) | Agent Platform | Skill definition | Revisión focalizada cerrada | 2026-12-22 |
| [`portal/README.md`](../../../README.md) | Documentation Portal | Entry/overview guide | Revisión focalizada cerrada | 2026-12-22 |
| [`portal/content/NEXUS-AI-PROJECT-DEFINITION.md`](../../NEXUS-AI-PROJECT-DEFINITION.md) | Documentation Portal | Historical/reference | Histórico/referencia; precedencia revisada | 2026-12-22 |
| [`portal/content/README.md`](../../README.md) | Documentation Portal | Entry/overview guide | Revisión focalizada cerrada | 2026-12-22 |
| [`prompts/memory/curate.md`](../../../../prompts/memory/curate.md) | Agent Platform | Prompt artifact | Revisión focalizada cerrada | 2026-12-22 |
| [`prompts/project/definition.md`](../../../../prompts/project/definition.md) | Agent Platform | Prompt artifact | Revisión focalizada cerrada | 2026-12-22 |
| [`prompts/system/base.md`](../../../../prompts/system/base.md) | Agent Platform | Prompt artifact | Revisión focalizada cerrada | 2026-12-22 |
| [`prompts/tasks/decompose.md`](../../../../prompts/tasks/decompose.md) | Agent Platform | Prompt artifact | Revisión focalizada cerrada | 2026-12-22 |
| [`tools/README.md`](../../../../tools/README.md) | Tool Platform | Entry/overview guide | Revisión focalizada cerrada | 2026-12-22 |

## Proceso de cierre

1. Revisar el documento completo y todas sus referencias.
2. Contrastar afirmaciones de implementación con código, pruebas y despliegues del SHA indicado.
3. Corregir enlaces, anchors, términos y referencias históricas.
4. Registrar el resultado como `Revisión cerrada`, junto con PR/commit y evidencia.
5. Ejecutar `python scripts/audit_docs.py` y el build del portal.
6. Actualizar este registro y [Documentation Review](../DOCUMENTATION-REVIEW.md).
7. No fusionar la auditoría mientras existan filas pendientes, errores automáticos o contradicciones abiertas.

## Actualización de revisión — 2026-12-25

La revisión de seguridad de herramientas/MCP amplió los documentos governance/THREAT-MODEL.md, governance/TOOLS-AND-MCP.md, agents/AGENT-RUNTIME-CONTRACTS.md, platform/INTEGRATION-AND-EXTENSIBILITY.md, PRODUCT-REQUIREMENTS.md, PRODUCT-CAPABILITY-CATALOG.md, REQUIREMENT-TRACEABILITY.md e implementation/SPRINT-BACKLOG.md.

Alcance: identidad del servidor, contexto delegado, manifests/schemas con digest, trust lifecycle, SSRF/DNS rebinding/redirect, egress deny-by-default, outputs no confiables, clasificación/provenance, sandbox, supply chain y kill switch. La actualización de fecha refleja inspección focalizada; no equivale a revisión semántica integral cerrada. Todos los requisitos nuevos siguen planned.


## Actualización de revisión — 2026-12-25 (ownership y cancelación)

La inspección cruzada de `architecture/DOMAIN-MODEL.md`, `execution/EXECUTION-PLANE.md`, `agents/AGENT-RUNTIME-CONTRACTS.md`, `implementation/IMPLEMENTATION-STATUS.md` y el baseline FastAPI detectó y corrigió la tabla heredada de ownership de agregados y la omisión del estado `CANCELLATION_REQUESTED` en la máquina de Execution. Los documentos afectados ya figuran como revisión semántica en curso; esta actualización no cierra la revisión integral ni cambia estados de implementación.

La evidencia del código sigue limitada a Mission/Task/TaskDependency y transiciones básicas de Task; no se encontraron Execution/Attempt, snapshots, cancelación coordinada, Outbox/Inbox ni runtime. PR #11 continúa Draft. Los cambios son documentales y permanecen sujetos a CI y validación del Preview.


## Actualización de revisión — 2026-12-25 (cancelación y recuperación)

Se alinearon `RELIABILITY-AND-RECOVERY.md`, `REQUIREMENT-TRACEABILITY.md` y `SPRINT-BACKLOG.md` con la máquina de estados de `EXECUTION-PLANE.md`: Task `cancellation_requested`, Execution `CANCELLATION_REQUESTED`, Attempt `CANCELLING`; `CANCELLED` requiere terminación verificada y reconciliación, y la incertidumbre conserva `OUTCOME_UNKNOWN`. Las filas afectadas permanecen en revisión semántica en curso. No se marca ningún requisito como implementado; PR #11 sigue Draft y los cambios esperan CI/Preview del nuevo HEAD.


## Actualización de revisión — 2026-12-25 (snapshot y artefactos)

Se alinearon `EXECUTION-PLANE.md`, `AGENT-RUNTIME-CONTRACTS.md`, `DOMAIN-MODEL.md`, `REQUIREMENT-TRACEABILITY.md` y `SPRINT-BACKLOG.md`: captura optimista de referencias inmutables/aggregate versions sin transacción distribuida; staging y promoción server-side de artefactos; GC seguro de blobs huérfanos; rechazo de referencias de runtime no verificadas. Los criterios afectados permanecen en revisión semántica en curso. No se afirma implementación de snapshots, Storage Adapter ni GC.


## Actualización de revisión — 2026-12-25 (Model Gateway y evaluación)

Se reabrió la revisión semántica de `quality/AGENT-EVALUATION-AND-QUALITY.md` y se actualizaron `intelligence/MODEL-GATEWAY-AND-MEMORY.md`, `PRODUCT-REQUIREMENTS.md`, `PRODUCT-CAPABILITY-CATALOG.md`, `REQUIREMENT-TRACEABILITY.md` y `implementation/SPRINT-BACKLOG.md`. Alcance: provenance diferenciada, identidad exacta de modelo/deployment, conformance de capabilities, conciliación de usage/cost, holdout sellado, integridad de jueces, validez estadística y rollback. No equivale a cierre integral ni a implementación.


## Actualización de revisión — 2026-12-25 (Memory OS cross-store y borrado)

Se alinearon `memory/MEMORY-ARCHITECTURE.md`, `intelligence/MODEL-GATEWAY-AND-MEMORY.md`, `product/DATA-GOVERNANCE-AND-PRIVACY.md`, `operations/RELIABILITY-AND-RECOVERY.md`, `PRODUCT-REQUIREMENTS.md`, `PRODUCT-CAPABILITY-CATALOG.md`, `REQUIREMENT-TRACEABILITY.md`, `implementation/SPRINT-BACKLOG.md` e `IMPLEMENTATION-STATUS.md`. La revisión semántica de los documentos afectados permanece en curso. Los cambios no demuestran Outbox, ACL, embeddings, Qdrant retrieval, cache, tombstones, purge workers ni recovery implementados.


## Actualización de revisión — 2026-12-25 (Mission Planning y Scheduler)

Se reabrió la revisión semántica de `architecture/DOMAIN-MODEL.md`, `domain/DOMAIN-MODEL.md`, `execution/EXECUTION-PLANE.md`, `PRODUCT-REQUIREMENTS.md`, `PRODUCT-CAPABILITY-CATALOG.md`, `REQUIREMENT-TRACEABILITY.md`, `implementation/SPRINT-BACKLOG.md` e `IMPLEMENTATION-STATUS.md`. El alcance incluye plan/node/task ownership, lifecycle de Mission, replanificación, validación DAG, fairness y liveness del scheduler. Los requisitos FR-PLN-004/005 y FR-SCH-001/002 permanecen planned; no se cierra la revisión ni se acredita implementación.
