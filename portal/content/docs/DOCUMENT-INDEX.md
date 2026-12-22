# Índice documental

## Definición integral del producto
- `PROJECT-DEFINITION.md`: definición maestra, visión, objetivos, actores, alcance completo, principios, roadmap de producto y criterios de éxito.
- `PRODUCT-CAPABILITY-CATALOG.md`: catálogo funcional completo y priorización P0/P1/P2.
- `requirements/NONFUNCTIONAL-REQUIREMENTS.md`: requisitos de seguridad, fiabilidad, rendimiento, privacidad, operación y calidad.

## Arquitectura objetivo
- `PROJECT-CHARTER.md`: visión, objetivos, alcance y actores.
- `PRODUCT-REQUIREMENTS.md`: requisitos funcionales/no funcionales.
- `architecture/SYSTEM-ARCHITECTURE.md`: planos y componentes.
- `architecture/TECHNICAL-STACK.md`: tecnologías.
- `architecture/ADRS.md`: decisiones técnicas.
- `architecture/FRAMEWORK-AGNOSTIC-AGENT-ARCHITECTURE.md`: arquitectura de runtimes de agentes independiente de frameworks y límites de autoridad.
- `architecture/ARCHITECTURE-INVARIANTS.md`: reglas arquitectónicas verificables y pruebas exigidas.
- `architecture/REFERENCE-ARCHITECTURE.md`: planos, componentes, flujos, persistencia, eventos y topologías objetivo.
- `architecture/DOMAIN-MODEL.md`: agregados, estados, versionado, constraints y ciclo de vida de datos.
- `domain/DOMAIN-MODEL.md`: entidades, relaciones e invariantes.
- `domain/LIFECYCLE.md`: ciclo de vida.
- `agents/AGENT-SYSTEM.md`: modelo de agentes.
- `agents/AGENT-CATALOG.md`: roles iniciales.
- `agents/AGENT-CONTRACT.md`: contrato de ejecución del agente.
- `agents/AGENT-RUNTIME-CONTRACTS.md`: manifiesto, envelope, eventos, errores, resultado y versionado del runtime.
- `agents/ADAPTER-CONFORMANCE.md`: pruebas, seguridad, habilitación y evidencia exigida a adaptadores.
- `agents/SKILLS-SYSTEM.md`: habilidades.
- `memory/MEMORY-ARCHITECTURE.md`: arquitectura objetivo de memoria.
- `governance/SECURITY-AND-POLICIES.md`: seguridad.
- `governance/THREAT-MODEL.md`: amenazas STRIDE, límites de confianza y riesgos agentic.
- `governance/AUTHENTICATION.md`: GitHub OAuth, sesiones, allowlist y configuración por entorno del portal documental.
- `governance/TOOLS-AND-MCP.md`: herramientas.
- `api/API-STANDARDS.md`: convenciones API.
- `operations/DEPLOYMENT.md`: despliegue.
- `operations/OBSERVABILITY.md`: observabilidad.
- `operations/RELIABILITY-AND-RECOVERY.md`: outbox, leases, idempotencia, reintentos y recuperación.
- `delivery/ROADMAP.md`: doce sprints de la arquitectura objetivo.
- `delivery/DEFINITION-OF-DONE.md`: criterios de terminado.
- `delivery/RELEASE-GATES.md`: gates de promoción con evidencia.
- `templates/SPRINT-EXECUTION-RECORD.md`: registro obligatorio de aceptación, pruebas y evidencias por sprint.
- `templates/`: plantillas operativas (`ADR`, `AGENT-MANIFEST`, `MISSION`, `PROJECT-DEFINITION`, `TASK`).
- `../../../CHANGELOG.md`: historial de cambios del repositorio.
- `reference/HERMES-INSPIRED-ASSISTANT-CAPABILITIES.md`: mapa de capacidades de referencia; no es una dependencia adoptada.

## Baseline de implementación recibido
La carpeta `implementation/` preserva la documentación del paquete `nexus-ai-platform.zip` e incluye:
- `implementation/IMPLEMENTATION-GOVERNANCE.md`: proceso normativo, estados, matriz de pruebas y evidencia exigida para cada cambio.
- `implementation/IMPLEMENTATION-STATUS.md`: inventario verificado de capacidades, componentes y límites del baseline.
- `implementation/SPRINT-01.md`: objetivo, entregables y aceptación de Sprint 01.
- `implementation/API-CONTRACTS.md`: rutas HTTP documentadas para el baseline.
- `implementation/AGENT-CONTRACT.md`: contrato declarativo de agente.
- `implementation/MEMORY-ARCHITECTURE.md`: almacenamiento y flujos de memoria previstos.
- `implementation/LOCAL-DEVELOPMENT.md`: ejecución local.
- `implementation/SECURITY-BASELINE.md`: límites de seguridad.
- `implementation/PROJECT-DEFINITION.md`: definición de producto del paquete.
- `implementation/SPRINT-BACKLOG.md` y `implementation/SPRINT-ROADMAP.md`: backlog y roadmap incluidos en el paquete.

La documentación de `implementation/` describe el baseline recibido; no reemplaza la arquitectura objetivo. Consulta primero `implementation/IMPLEMENTATION-STATUS.md` para distinguir capacidades implementadas, parciales y pendientes.

## Glosario
- [Glosario de acrónimos y términos técnicos](GLOSSARY.md): definiciones de los acrónimos utilizados en la documentación. El portal enlaza automáticamente cada aparición en el texto explicativo.

## Gobierno documental
- `DOCUMENTATION-REVIEW.md`: hallazgos de la revisión integral, prioridades, jerarquía normativa y estados de implementación.
- `governance/DOCUMENTATION-STANDARDS.md`: jerarquía normativa, estados, trazabilidad, revisión y publicación documental.

## Planos operativos ampliados
- `execution/EXECUTION-PLANE.md`: Task/Execution/Attempt, leases, fencing, sandbox, retries, reconciliación y pruebas de aceptación.
- `intelligence/MODEL-GATEWAY-AND-MEMORY.md`: routing de modelos, presupuestos, provenance, ACL, retrieval, evaluación y borrado.
- `operations/ENVIRONMENT-MATRIX.md`: separación Local/CI/Preview/Production, configuración, OAuth y procedimiento de cambios seguros.
