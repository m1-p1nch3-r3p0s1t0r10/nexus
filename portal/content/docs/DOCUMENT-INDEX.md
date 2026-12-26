# Índice documental

Este índice distingue documentos normativos, especificaciones objetivo, inventario de implementación y referencias históricas. Antes de afirmar que una capacidad está disponible, consultar [Implementation Status](implementation/IMPLEMENTATION-STATUS.md).

## Entrada, producto y gobierno

- [Project Charter](PROJECT-CHARTER.md): propósito, objetivos, alcance y actores del producto objetivo.
- [Project Definition](PROJECT-DEFINITION.md): definición maestra, objetivos, alcance, principios y roadmap de producto.
- [Product Operating Model](product/PRODUCT-OPERATING-MODEL.md): ciclo operativo desde intake hasta cierre, roles, aprobaciones y métricas.
- [Product Capability Catalog](PRODUCT-CAPABILITY-CATALOG.md): catálogo integral de capacidades y prioridades.
- [Product Requirements](PRODUCT-REQUIREMENTS.md): requisitos funcionales y prioridades.
- [Non-functional Requirements](requirements/NONFUNCTIONAL-REQUIREMENTS.md): atributos de calidad y requisitos verificables.
- [Requirement Traceability](REQUIREMENT-TRACEABILITY.md): relación entre requisitos, sprints y evidencia.

## Arquitectura y dominio

- [System Architecture](architecture/SYSTEM-ARCHITECTURE.md): planos y componentes lógicos objetivo.
- [Reference Architecture](architecture/REFERENCE-ARCHITECTURE.md): límites, flujos, persistencia, eventos y topologías objetivo.
- [Technical Stack](architecture/TECHNICAL-STACK.md): stack base y criterios de selección.
- [ADRs](architecture/ADRS.md): decisiones técnicas vigentes.
- [Architecture Invariants](architecture/ARCHITECTURE-INVARIANTS.md): reglas arquitectónicas comprobables.
- [Framework-Agnostic Agent Architecture](architecture/FRAMEWORK-AGNOSTIC-AGENT-ARCHITECTURE.md): neutralidad de runtimes y frameworks.
- [Architecture Domain Model](architecture/DOMAIN-MODEL.md), [Domain Model](domain/DOMAIN-MODEL.md) y [Lifecycle](domain/LIFECYCLE.md): entidades, relaciones y ciclos de vida objetivo.

## Agentes, ejecución e inteligencia

- [Agent System](agents/AGENT-SYSTEM.md) y [Agent Catalog](agents/AGENT-CATALOG.md): sistema y roles de agentes.
- [Agent Contract](agents/AGENT-CONTRACT.md): contrato lógico del agente.
- [Agent Runtime Contracts](agents/AGENT-RUNTIME-CONTRACTS.md): manifiesto, envelope, eventos, errores y resultado.
- [Agent Registry and Lifecycle](agents/AGENT-REGISTRY-AND-LIFECYCLE.md): identidad, ownership, versionado, conformance, asignación, handoffs, revocación y rollback.
- [Adapter Conformance](agents/ADAPTER-CONFORMANCE.md): pruebas y habilitación de adaptadores.
- [Skills System](agents/SKILLS-SYSTEM.md): skills y límites.
- [Execution Plane](execution/EXECUTION-PLANE.md): Task/Execution/Attempt, leases, fencing, sandbox y recuperación.
- [Model Gateway and Memory](intelligence/MODEL-GATEWAY-AND-MEMORY.md) y [Memory Architecture](memory/MEMORY-ARCHITECTURE.md): modelos y memoria objetivo.
- [External Technology Research](intelligence/EXTERNAL-TECHNOLOGY-RESEARCH.md): evaluación preliminar de repositorios externos para inferencia, memoria, prompts, evaluación, observabilidad y ejecución durable; no implica adopción.

## API, integración y datos

- [API Standards](api/API-STANDARDS.md): convenciones normativas objetivo.
- [API and Event Contracts](api/API-AND-EVENT-CONTRACTS.md): errores, idempotencia, eventos, webhooks y compatibilidad objetivo.
- [API Contracts — baseline](implementation/API-CONTRACTS.md): inventario de rutas y comportamiento observado actualmente.
- [Integration and Extensibility](platform/INTEGRATION-AND-EXTENSIBILITY.md): adapters, conectores, SDK, CLI y ciclo de vida de extensiones.
- [Data Governance and Privacy](product/DATA-GOVERNANCE-AND-PRIVACY.md): clasificación, provenance, privacidad, retención y borrado.

## Seguridad y operación

- [Security and Policies](governance/SECURITY-AND-POLICIES.md) y [Threat Model](governance/THREAT-MODEL.md): políticas, amenazas y límites de confianza.
- [Portal Authentication](governance/AUTHENTICATION.md): autenticación GitHub OAuth del portal; no autentica el backend.
- [Deployment Automation](governance/DEPLOYMENT-AUTOMATION.md): workflows y sincronización de Production del portal.
- [Tools and MCP](governance/TOOLS-AND-MCP.md): herramientas y protocolo de integración.
- [Deployment](operations/DEPLOYMENT.md) y [Environment Matrix](operations/ENVIRONMENT-MATRIX.md): despliegue y entornos.
- [Preview OAuth Setup](operations/PREVIEW-OAUTH-SETUP.md): configuración OAuth aislada para Vercel Preview.
- [Observability](operations/OBSERVABILITY.md) y [SRE Operations and Capacity](operations/SRE-OPERATIONS-AND-CAPACITY.md): telemetría, SLO, capacidad y costes.
- [Reliability and Recovery](operations/RELIABILITY-AND-RECOVERY.md) y [Disaster Recovery and Business Continuity](operations/DISASTER-RECOVERY-AND-BUSINESS-CONTINUITY.md): resiliencia, backup y continuidad.

## Calidad, entrega y roadmap

- [Agent Evaluation and Quality](quality/AGENT-EVALUATION-AND-QUALITY.md): datasets, rúbricas, regresión y gates de calidad.
- [Delivery Roadmap](delivery/ROADMAP.md): doce sprints objetivo.
- [Sprint Backlog](implementation/SPRINT-BACKLOG.md): backlog y aceptación por sprint.
- [Definition of Done](delivery/DEFINITION-OF-DONE.md) y [Release Gates](delivery/RELEASE-GATES.md): criterios de terminado y promoción.
- [Implementation Governance](implementation/IMPLEMENTATION-GOVERNANCE.md): proceso obligatorio para cambios.
- [Implementation Status](implementation/IMPLEMENTATION-STATUS.md): estado observado del código y evidencia.

## Desarrollo local y referencias heredadas

- [Local Development](implementation/LOCAL-DEVELOPMENT.md): ejecución local y límites actuales de esquema/migraciones.
- [Security Baseline](implementation/SECURITY-BASELINE.md): baseline de seguridad heredado; leer junto al Threat Model y Implementation Status.
- [Sprint 01](implementation/SPRINT-01.md): alcance y aceptación originales; no es evidencia de cierre.
- [Legacy Project Definition](implementation/PROJECT-DEFINITION.md): resumen histórico sustituido por la definición maestra.
- [Legacy Agent Contract](implementation/AGENT-CONTRACT.md): contrato conceptual heredado; no implica runtime.
- [Legacy Memory Architecture](implementation/MEMORY-ARCHITECTURE.md): diseño de memoria objetivo heredado.
- [Legacy Sprint Roadmap](implementation/SPRINT-ROADMAP.md): referencia histórica; la secuencia vigente está en Delivery Roadmap.
- [Hermes-Inspired Assistant Capabilities](reference/HERMES-INSPIRED-ASSISTANT-CAPABILITIES.md): referencia de capacidades; no es una dependencia adoptada.

## Plantillas

- [ADR template](templates/ADR.template.md)
- [Agent Manifest template](templates/AGENT-MANIFEST.template.md)
- [Mission template](templates/MISSION.template.md)
- [Project Definition template](templates/PROJECT-DEFINITION.template.md)
- [Skill template](templates/SKILL.template.md)
- [Sprint Execution Record](templates/SPRINT-EXECUTION-RECORD.md)
- [Task template](templates/TASK.template.md)

## Glosario y mantenimiento

- [Glossary](GLOSSARY.md): acrónimos y términos técnicos; el portal enlaza los términos configurados en MarkdownContent.
- [Documentation Review](DOCUMENTATION-REVIEW.md): hallazgos y evolución de auditorías.
- [Documentation Standards](governance/DOCUMENTATION-STANDARDS.md): jerarquía, estados, trazabilidad y revisión.
- [Document Control Register](governance/DOCUMENT-CONTROL-REGISTER.md): responsables funcionales, clasificación y estado de revisión de cada documento.
- [Repository Changelog](../../../CHANGELOG.md): historial de cambios del repositorio.

La carpeta implementation conserva tanto el inventario actual como documentos heredados; cada documento se etiqueta según su alcance. El portal documental no es el dashboard operativo.
## Propuesta de evolución de la plataforma

La propuesta está integrada en la documentación vigente:
- [Reference Architecture](architecture/REFERENCE-ARCHITECTURE.md): orquestación durable y superficie de operaciones.
- [Architecture Decision Records](architecture/ADRS.md): ADR-009 a ADR-013; ADR-009 a ADR-013 están propuestos y pendientes de decisión, con ADR-012 para compositor opcional y ADR-013 para evaluación gobernada de tecnologías externas.
- [Execution Plane](execution/EXECUTION-PLANE.md): motor durable, efectos inciertos y replay.
- [Integration & Extensibility](platform/INTEGRATION-AND-EXTENSIBILITY.md): gobierno de adapters, MCP y supply chain.
- [Security & Policies](governance/SECURITY-AND-POLICIES.md) y [Threat Model](governance/THREAT-MODEL.md): autorización por invocación y approvals inmutables.
- [Model Gateway & Memory](intelligence/MODEL-GATEWAY-AND-MEMORY.md): presupuestos y evaluación.
- [Product Capability Catalog](PRODUCT-CAPABILITY-CATALOG.md) y [Product Requirements](PRODUCT-REQUIREMENTS.md): prioridades y requisitos.
- [Roadmap](delivery/ROADMAP.md) y [Sprint Backlog](implementation/SPRINT-BACKLOG.md): distribución en los doce sprints existentes.
- [Requirement Traceability](REQUIREMENT-TRACEABILITY.md): requisitos nuevos en planned.

Las adiciones son especificación y propuesta; no demuestran implementación ni sustituyen [Implementation Status](implementation/IMPLEMENTATION-STATUS.md).
