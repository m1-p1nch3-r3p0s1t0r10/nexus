# Índice documental

## Entrada y gobierno del producto
- `PROJECT-CHARTER.md`: propósito, objetivos, alcance y actores.
- `PROJECT-DEFINITION.md`: definición maestra, visión, objetivos, alcance, principios, roadmap y criterios de éxito.
- `product/PRODUCT-OPERATING-MODEL.md`: ciclo operativo desde intake hasta cierre, roles, aprobaciones y métricas de producto.
- `PRODUCT-CAPABILITY-CATALOG.md`: catálogo integral de capacidades y prioridades.
- `PRODUCT-REQUIREMENTS.md`: requisitos funcionales y prioridades.
- `requirements/NONFUNCTIONAL-REQUIREMENTS.md`: atributos de calidad y requisitos verificables.
- `REQUIREMENT-TRACEABILITY.md`: relación entre requisitos, sprints y evidencia.

## Arquitectura y dominio
- `architecture/SYSTEM-ARCHITECTURE.md`: planos y componentes.
- `architecture/REFERENCE-ARCHITECTURE.md`: límites, flujos, persistencia, eventos y topologías.
- `architecture/TECHNICAL-STACK.md`: stack base y criterios de selección.
- `architecture/ADRS.md`: decisiones técnicas vigentes.
- `architecture/ARCHITECTURE-INVARIANTS.md`: reglas arquitectónicas comprobables.
- `architecture/FRAMEWORK-AGNOSTIC-AGENT-ARCHITECTURE.md`: independencia de runtimes y frameworks.
- `architecture/DOMAIN-MODEL.md`, `domain/DOMAIN-MODEL.md`, `domain/LIFECYCLE.md`: entidades, relaciones y ciclos de vida.

## Agentes, ejecución e inteligencia
- `agents/AGENT-SYSTEM.md`, `agents/AGENT-CATALOG.md`: sistema y roles de agentes.
- `agents/AGENT-CONTRACT.md`: contrato lógico del agente.
- `agents/AGENT-RUNTIME-CONTRACTS.md`: manifiesto, envelope, eventos, errores y resultado.
- `agents/ADAPTER-CONFORMANCE.md`: pruebas y habilitación de adaptadores.
- `agents/SKILLS-SYSTEM.md`: skills y límites.
- `execution/EXECUTION-PLANE.md`: Task/Execution/Attempt, leases, fencing, sandbox y recuperación.
- `intelligence/MODEL-GATEWAY-AND-MEMORY.md`, `memory/MEMORY-ARCHITECTURE.md`: modelos y memoria.

## API, integración y datos
- `api/API-STANDARDS.md`: convenciones normativas objetivo de API.
- `implementation/API-CONTRACTS.md`: inventario de rutas y comportamiento del baseline actualmente implementado.
- `api/API-AND-EVENT-CONTRACTS.md`: errores, idempotencia, eventos, webhooks y compatibilidad.
- `platform/INTEGRATION-AND-EXTENSIBILITY.md`: adapters, conectores, SDK, CLI y ciclo de vida de extensiones.
- `product/DATA-GOVERNANCE-AND-PRIVACY.md`: clasificación, provenance, privacidad, retención y borrado.

## Seguridad y operación
- `governance/SECURITY-AND-POLICIES.md`, `governance/THREAT-MODEL.md`: políticas, amenazas y límites de confianza.
- `governance/AUTHENTICATION.md`: autenticación del portal documental.
- `governance/TOOLS-AND-MCP.md`: herramientas y MCP.
- `operations/DEPLOYMENT.md`, `operations/ENVIRONMENT-MATRIX.md`: despliegue y entornos.
- `operations/PREVIEW-OAUTH-SETUP.md`: configuración OAuth aislada para Vercel Preview.
- `operations/OBSERVABILITY.md`, `operations/SRE-OPERATIONS-AND-CAPACITY.md`: telemetría, SLO, capacidad y costes.
- `operations/RELIABILITY-AND-RECOVERY.md`, `operations/DISASTER-RECOVERY-AND-BUSINESS-CONTINUITY.md`: resiliencia, backup y continuidad.

## Calidad, entrega y roadmap
- `quality/AGENT-EVALUATION-AND-QUALITY.md`: datasets, rúbricas, regresión y gates de calidad.
- `delivery/ROADMAP.md`: doce sprints objetivo.
- `implementation/SPRINT-BACKLOG.md`: backlog y aceptación por sprint.
- `delivery/DEFINITION-OF-DONE.md`, `delivery/RELEASE-GATES.md`: terminado y promoción.
- `implementation/IMPLEMENTATION-GOVERNANCE.md`, `implementation/IMPLEMENTATION-STATUS.md`: gobierno y estado observado del código.
- `templates/`: plantillas operativas.
- `reference/HERMES-INSPIRED-ASSISTANT-CAPABILITIES.md`: referencia de capacidades; no es una dependencia adoptada.

## Glosario y mantenimiento
- `GLOSSARY.md`: acrónimos y términos técnicos.
- `DOCUMENTATION-REVIEW.md`: hallazgos y evolución de revisiones.
- `governance/DOCUMENTATION-STANDARDS.md`: jerarquía, estados, trazabilidad y revisión.
- `../../../CHANGELOG.md`: historial del repositorio.

La carpeta `implementation/` preserva el baseline recibido y sus limitaciones. Consultar siempre `implementation/IMPLEMENTATION-STATUS.md` antes de afirmar que una capacidad está implementada. El portal documental no es el dashboard operativo.
