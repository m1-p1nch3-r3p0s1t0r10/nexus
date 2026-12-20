# NEXUS AI — Definición integral del proyecto

> Documento maestro de navegación. La especificación mantenible se encuentra dividida en documentos especializados dentro de `docs/`.

## Propósito
NEXUS AI es una plataforma modular para coordinar proyectos realizados por personas y agentes de IA. Convierte objetivos en misiones y tareas, asigna agentes especializados, controla ejecuciones, valida resultados y conserva memoria institucional.

## Decisiones técnicas aprobadas
- Monorepo único.
- Backend Python + FastAPI.
- PostgreSQL como fuente de verdad; Redis para coordinación/caché efímera; Qdrant para índices vectoriales reconstruibles.
- Docker Compose local primero.
- Prioridad de implementación: Kernel + Agent Manager + Task Manager.
- Proveedores de modelos, frameworks, runtimes y conectores mediante adaptadores.
- Sin Kubernetes en el MVP.

## Arquitectura
Tres planos:
1. **Control Plane:** API, Kernel, Project Manager, Agent Manager, Mission/Task Manager, Policy Engine y Audit Manager.
2. **Execution Plane:** Execution Manager, Orchestrator, workers, Runtime Adapters y Tool Manager.
3. **Intelligence Plane:** Model Gateway, Memory Manager, embeddings y recuperación semántica.

El Kernel es la autoridad sobre estados, contratos y políticas. Los agentes proponen acciones y resultados; no modifican directamente el estado global ni amplían sus permisos.

## Dominio
Project y ProjectVersion; Agent y AgentVersion; Mission; Task y TaskDependency; Execution y ExecutionAttempt; Artifact; MemoryRecord; Tool; Approval; Policy; AuditEvent.

Las dependencias de tareas forman un DAG. Cada ejecución fija la versión del agente y la configuración efectiva. Las acciones externas requieren autorización y, según el riesgo, aprobación humana.

## Agentes iniciales
- Project Manager: definición y alcance del proyecto.
- Planner: descomposición en misiones y DAG de tareas.
- Researcher: investigación con fuentes y procedencia.
- Developer: implementación en workspace autorizado.
- Reviewer: validación basada en criterios y evidencia.
- Memory Curator: clasificación y consolidación de memoria.

## Seguridad
Denegación por defecto, mínimo privilegio, separación de funciones, validación de schemas, sandbox, secretos por referencia, límites de coste/tiempo/tokens/iteraciones, auditoría y aprobación humana para acciones sensibles. Prompts, resultados de modelos, documentos y datos externos son contenido no confiable.

## Memoria
PostgreSQL conserva los registros canónicos y su procedencia. Qdrant es un índice reconstruible y Redis es efímero. Los registros incluyen tipo, alcance, fuente, confianza, sensibilidad y retención. La recuperación siempre aplica permisos antes de devolver contenido.

## Roadmap
1. Foundation & Kernel.
2. Project Definition.
3. Agent Registry.
4. Mission & Task Manager.
5. Memory System.
6. Runtime & Workers.
7. Multi-agent Orchestration.
8. Model Gateway.
9. Tools & Governance.
10. Observability.
11. Dashboard & SDK.
12. Hardening & Release.

## Índice de especificación
- [Project Charter](docs/PROJECT-CHARTER.md)
- [Requisitos del producto](docs/PRODUCT-REQUIREMENTS.md)
- [Matriz de trazabilidad](docs/REQUIREMENT-TRACEABILITY.md)
- [Arquitectura del sistema](docs/architecture/SYSTEM-ARCHITECTURE.md)
- [Stack técnico](docs/architecture/TECHNICAL-STACK.md)
- [ADRs](docs/architecture/ADRS.md)
- [Modelo de dominio](docs/domain/DOMAIN-MODEL.md)
- [Ciclo de vida](docs/domain/LIFECYCLE.md)
- [Sistema de agentes](docs/agents/AGENT-SYSTEM.md)
- [Catálogo de agentes](docs/agents/AGENT-CATALOG.md)
- [Contrato de agente](docs/agents/AGENT-CONTRACT.md)
- [Skills](docs/agents/SKILLS-SYSTEM.md)
- [Memoria](docs/memory/MEMORY-ARCHITECTURE.md)
- [Seguridad y políticas](docs/governance/SECURITY-AND-POLICIES.md)
- [Tools y MCP](docs/governance/TOOLS-AND-MCP.md)
- [Estándares API](docs/api/API-STANDARDS.md)
- [Despliegue](docs/operations/DEPLOYMENT.md)
- [Observabilidad](docs/operations/OBSERVABILITY.md)
- [Roadmap](docs/delivery/ROADMAP.md)
- [Definition of Done](docs/delivery/DEFINITION-OF-DONE.md)
- [Referencia de capacidades de asistente](docs/reference/HERMES-INSPIRED-ASSISTANT-CAPABILITIES.md)
- [Plantillas](docs/templates/)

## Estado de implementación
Esta definición describe el producto objetivo; no implica que todos los módulos estén implementados. Los requisitos empiezan como `planned` y sólo pasan a `verified` con evidencia reproducible.
