# NEXUS AI — Documento maestro de navegación (referencia histórica)

**Estado:** documento heredado de definición inicial. No usar como fuente normativa para arquitectura, roadmap, backlog ni estado de implementación. La documentación especializada actual está indexada en [Document Index](docs/DOCUMENT-INDEX.md).

## Propósito

NEXUS AI es una plataforma modular para coordinar proyectos realizados por personas y agentes de IA. Su visión integra Project OS, Agent OS y Execution OS bajo la autoridad del Kernel, con contratos y adaptadores neutrales a frameworks.

## Decisiones vigentes

- Monorepo único.
- Python + FastAPI como backend inicial.
- PostgreSQL como fuente canónica; Redis para coordinación efímera; Qdrant como índice vectorial derivado.
- Docker Compose primero para desarrollo local; Kubernetes no es requisito del MVP.
- Kernel como autoridad única sobre estado de dominio.
- Arquitectura independiente de frameworks de agentes; Native Runtime neutral como referencia futura y frameworks externos como adapters opcionales.
- Seguridad deny-by-default y permisos/approvals gobernados por NEXUS.

La fuente normativa de decisiones es [ADRs](docs/architecture/ADRS.md), especialmente ADR-008.

## Arquitectura objetivo

La arquitectura lógica contempla:
1. **Control Plane:** API, Kernel, proyectos, agentes, misiones, tareas, políticas, approvals, eventos y auditoría.
2. **Execution Plane:** scheduler, workers, adapters, sandbox, tools y artefactos.
3. **Intelligence Plane:** Model Gateway, memoria, embeddings, retrieval y proveedores de modelos.

Estos planos son objetivo arquitectónico; no implican que todos sus componentes existan en el código.

## Agentes de referencia

- Project Manager
- Planner
- Researcher
- Developer
- Reviewer
- Memory Curator

Los manifiestos son declarativos y no ejecutan agentes por sí mismos.

## Documentación normativa

- [Project Charter](docs/PROJECT-CHARTER.md)
- [Project Definition](docs/PROJECT-DEFINITION.md)
- [Product Requirements](docs/PRODUCT-REQUIREMENTS.md)
- [Capability Catalog](docs/PRODUCT-CAPABILITY-CATALOG.md)
- [Requirement Traceability](docs/REQUIREMENT-TRACEABILITY.md)
- [Document Index](docs/DOCUMENT-INDEX.md)
- [System Architecture](docs/architecture/SYSTEM-ARCHITECTURE.md)
- [ADRs](docs/architecture/ADRS.md)
- [Architecture Invariants](docs/architecture/ARCHITECTURE-INVARIANTS.md)
- [Implementation Status](docs/implementation/IMPLEMENTATION-STATUS.md)
- [Delivery Roadmap](docs/delivery/ROADMAP.md)
- [Sprint Backlog](docs/implementation/SPRINT-BACKLOG.md)
- [Glossary](docs/GLOSSARY.md)

## Regla de estado

La arquitectura describe el destino. El código, las pruebas y la evidencia asociada determinan qué está implementado y verificado. Consultar siempre [Implementation Status](docs/implementation/IMPLEMENTATION-STATUS.md) antes de asumir disponibilidad.
