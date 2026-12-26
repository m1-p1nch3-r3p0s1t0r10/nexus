# Modelo de dominio

**Estado:** modelo conceptual objetivo; no todos los agregados o invariantes están representados en el esquema actual.

**Precedencia:** este resumen no sustituye la especificación normativa de [architecture/DOMAIN-MODEL.md](../architecture/DOMAIN-MODEL.md). Los nodos y dependencias pertenecen a una versión inmutable del plan; Task es una instancia operativa distinta.

## Entidades principales
- **Project:** contenedor de objetivos, alcance, restricciones y configuración.
- **ProjectVersion:** snapshot inmutable de una definición publicada.
- **Agent:** identidad lógica de un agente.
- **AgentVersion:** manifiesto versionado de prompt, modelo, capacidades, tools y límites.
- **Mission:** raíz del objetivo, lifecycle y publicación de planes.
- **MissionPlanVersion:** snapshot inmutable del DAG publicado.
- **PlanTaskDefinition:** definición de nodo con `node_key`, contratos y criterios de aceptación.
- **PlanDependency:** arista dirigida entre nodos de una versión; el grafo debe ser acíclico.
- **Task:** instancia operativa de un nodo para una versión concreta; gobierna lifecycle y assignment, no el DAG.
- **Execution:** instancia de ejecución asociada a una tarea y versión de agente.
- **ExecutionAttempt:** intento individual, con límites, tiempos y resultado.
- **Artifact:** archivo o salida producida con metadatos y procedencia.
- **MemoryRecord:** registro de memoria con tipo, fuente, confianza, alcance y retención.
- **Tool:** capacidad externa declarada con schema, riesgo y permisos.
- **Approval:** autorización humana asociada a una acción sensible.
- **Policy:** regla evaluable por el Policy Engine.
- **AuditEvent:** evento de auditoría de una acción relevante.

## Invariantes
1. Cada misión referencia un proyecto y una versión.
2. Cada ejecución referencia una tarea y una versión de agente.
3. Cada MissionPlanVersion publicada contiene un DAG acíclico; no se editan sus nodos/aristas in-place.
4. Cada Task instancia un PlanTaskDefinition y no modifica la definición ni las dependencias del plan.
5. Sólo el Kernel valida transiciones de estado.
6. Las acciones externas requieren autorización vigente.
7. Los artefactos y memorias conservan procedencia y alcance.
8. Redis y Qdrant no sustituyen registros canónicos.
9. Los reintentos deben preservar idempotencia frente a efectos externos.

## Estados
Los estados válidos y sus transiciones se definen en el ciclo de vida y los contratos del Kernel; no deben inferirse desde el texto libre de un agente.
