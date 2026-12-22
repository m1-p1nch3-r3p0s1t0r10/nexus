# Modelo de dominio

**Estado:** modelo conceptual objetivo; no todos los agregados o invariantes están representados en el esquema actual.

## Entidades principales
- **Project:** contenedor de objetivos, alcance, restricciones y configuración.
- **ProjectVersion:** snapshot inmutable de una definición publicada.
- **Agent:** identidad lógica de un agente.
- **AgentVersion:** manifiesto versionado de prompt, modelo, capacidades, tools y límites.
- **Mission:** objetivo ejecutable ligado a un proyecto y versión.
- **Task:** unidad de trabajo con criterios de aceptación y dependencias.
- **TaskDependency:** relación dirigida entre tareas; el conjunto debe formar un DAG.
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
3. Las dependencias de tareas no pueden contener ciclos.
4. Sólo el Kernel valida transiciones de estado.
5. Las acciones externas requieren autorización vigente.
6. Los artefactos y memorias conservan procedencia y alcance.
7. Redis y Qdrant no sustituyen registros canónicos.
8. Los reintentos deben preservar idempotencia frente a efectos externos.

## Estados
Los estados válidos y sus transiciones se definen en el ciclo de vida y los contratos del Kernel; no deben inferirse desde el texto libre de un agente.
