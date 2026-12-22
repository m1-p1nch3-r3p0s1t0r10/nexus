# Architecture Decision Records

## ADR-001 — Monorepo
**Estado:** Aceptado.  
Mantener servicios, contratos, documentación e infraestructura en un repositorio único para facilitar cambios coordinados y trazabilidad.

## ADR-002 — FastAPI
**Estado:** Aceptado.  
Usar Python + FastAPI como backend inicial, con contratos HTTP explícitos y validación tipada.

## ADR-003 — Persistencia dividida por responsabilidad
**Estado:** Aceptado.  
PostgreSQL es la fuente de verdad; Redis se reserva para coordinación/caché efímera; Qdrant para índices vectoriales reconstruibles.

## ADR-004 — Docker Compose primero
**Estado:** Aceptado.  
Priorizar despliegue local reproducible y evitar Kubernetes durante el MVP.

## ADR-005 — Kernel como autoridad
**Estado:** Aceptado.  
El Kernel controla estados, transiciones, contratos y políticas. Los agentes no mutan directamente el estado global.

## ADR-006 — Adaptadores para modelos y runtimes
**Estado:** Aceptado.  
Proveedores, frameworks y runtimes se integran mediante adaptadores para reducir acoplamiento.

## ADR-007 — Denegación por defecto
**Estado:** Aceptado.  
Herramientas y acciones se autorizan explícitamente; las acciones sensibles pueden requerir aprobación humana.

## ADR-008 — Runtime de agentes independiente de frameworks
**Estado:** Aceptado.  
NEXUS no impone un framework de agentes. Los runtimes nativos, frameworks externos y runtimes remotos se integran mediante adaptadores que implementan contratos versionados propiedad de NEXUS. Kernel, estado canónico, identidad, autorización, memoria, presupuestos, auditoría y gateways permanecen bajo autoridad de NEXUS. Las capacidades específicas se exponen mediante extensiones declaradas; no se filtran tipos ni dependencias de framework al dominio. La conformidad y habilitación de cada adaptador requieren pruebas, revisión de seguridad y aprobación por entorno. Véase [Framework-Agnostic Agent Architecture](FRAMEWORK-AGNOSTIC-AGENT-ARCHITECTURE.md), [Agent Runtime Contracts](../agents/AGENT-RUNTIME-CONTRACTS.md) y [Adapter Conformance](../agents/ADAPTER-CONFORMANCE.md).
