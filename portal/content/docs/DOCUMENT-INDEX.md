# Índice documental

## Arquitectura objetivo
- `PROJECT-CHARTER.md`: visión, objetivos, alcance y actores.
- `PRODUCT-REQUIREMENTS.md`: requisitos funcionales/no funcionales.
- `architecture/SYSTEM-ARCHITECTURE.md`: planos y componentes.
- `architecture/TECHNICAL-STACK.md`: tecnologías.
- `architecture/ADRS.md`: decisiones técnicas.
- `domain/DOMAIN-MODEL.md`: entidades, relaciones e invariantes.
- `domain/LIFECYCLE.md`: ciclo de vida.
- `agents/AGENT-SYSTEM.md`: modelo de agentes.
- `agents/AGENT-CATALOG.md`: roles iniciales.
- `agents/AGENT-CONTRACT.md`: contrato de ejecución.
- `agents/SKILLS-SYSTEM.md`: habilidades.
- `memory/MEMORY-ARCHITECTURE.md`: arquitectura objetivo de memoria.
- `governance/SECURITY-AND-POLICIES.md`: seguridad.
- `governance/TOOLS-AND-MCP.md`: herramientas.
- `api/API-STANDARDS.md`: convenciones API.
- `operations/DEPLOYMENT.md`: despliegue.
- `operations/OBSERVABILITY.md`: observabilidad.
- `delivery/ROADMAP.md`: doce sprints de la arquitectura objetivo.
- `delivery/DEFINITION-OF-DONE.md`: criterios de terminado.
- `templates/`: plantillas operativas.
- `reference/HERMES-INSPIRED-ASSISTANT-CAPABILITIES.md`: mapa de capacidades de referencia; no es una dependencia adoptada.

## Baseline de implementación recibido
La carpeta `implementation/` preserva la documentación del paquete `nexus-ai-platform.zip` e incluye:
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
