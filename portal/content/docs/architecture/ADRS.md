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
## ADR-009 — Motor de orquestación durable (propuesto; pendiente de decisión)
**Estado:** Propuesto para evaluación; no aceptado ni implementado.

NEXUS debe separar el contrato de orquestación del motor que persiste y reanuda workflows. El motor coordina timers, señales, retries, recuperación y pasos; no sustituye al Kernel ni se convierte en fuente de verdad de proyectos, permisos, approvals, presupuestos o resultados aceptados.

Evaluar comparativamente Temporal, Restate, Inngest, Hatchet y un baseline nativo mínimo. La evaluación debe medir recuperación tras caída, replay, señales/timers, cancelación, concurrencia, retries, deduplicación, efectos inciertos, versionado, observabilidad, aislamiento, residencia, coste total, complejidad operacional, licencias, portabilidad y estrategia de salida. No construir un motor general desde cero sin demostrar una ventaja material. La selección requiere benchmark reproducible, threat review, pruebas de fallo y aprobación explícita. Ningún candidato queda adoptado por aparecer en esta lista.

## ADR-010 — Monolito modular primero y extracción por evidencia (propuesto)
**Estado:** Propuesto; consistente con ADR-001 y ADR-004.

Mantener el Control Plane como monolito modular con límites de dominio y contratos internos explícitos. Separar un componente en servicio/proceso independiente solo cuando existan métricas o requisitos verificables de aislamiento, escalado, disponibilidad, despliegue independiente o blast radius que lo justifiquen. No crear microservicios por plano lógico. Workers y runtimes pueden ser procesos separados por seguridad y ciclo de vida. Kubernetes queda fuera del MVP salvo requisito demostrado.

## ADR-011 — Aprobaciones vinculadas a una operación inmutable (propuesto)
**Estado:** Propuesto; requiere contrato y pruebas antes de habilitar acciones externas sensibles.

Una aprobación debe referenciar actor, tenant, proyecto, recurso, operación tipada, hash canónico del payload, destino, scopes, nivel de riesgo, expiración y versión de política. Cualquier cambio del payload, destino, recurso, scopes o política invalida la aprobación. La aprobación autoriza una operación concreta; no concede permisos generales al agente ni reemplaza la autorización server-side al ejecutar.
