# Definición del producto NEXUS AI

## Visión
NEXUS AI es un sistema operativo de agentes que permite definir proyectos, registrar agentes especializados, convertir objetivos en misiones y tareas, coordinar ejecución, administrar memoria, herramientas, modelos, permisos, recursos y auditoría desde un plano de control común.

## Principios
1. Kernel independiente de frameworks.
2. PostgreSQL como fuente de verdad.
3. Separación Control Plane / Execution Plane / Intelligence Plane.
4. Todo trabajo debe tener objetivo, contexto, responsable, límites y criterio de aceptación.
5. Memoria con alcance, procedencia, confianza y ciclo de vida.
6. Herramientas con privilegio mínimo y aprobación para efectos externos.
7. Estados y eventos observables; reintentos idempotentes.
8. Despliegue local primero; arquitectura híbrida como evolución.

## Entidades
Organization, User, Team, Project, ProjectVersion, Agent, AgentDefinition, AgentVersion, Mission, Task, TaskDependency, Execution, ExecutionEvent, Tool, ToolPermission, Policy, Approval, ModelProvider, ModelUsage, MemoryRecord, Artifact, DomainEvent.

## Definición de proyecto mínima
- Identidad y propósito
- Objetivo medible y usuarios
- Contexto, alcance incluido y excluido
- Restricciones, presupuesto y fechas
- Entregables y hitos
- Dependencias, riesgos y supuestos
- Criterios de aceptación y Definition of Done

## Memoria
- Working memory: contexto temporal de ejecución.
- Project memory: decisiones, hechos y documentos del proyecto.
- Agent memory: procedimientos y aprendizajes propios del agente.
- Semantic memory: índice vectorial para recuperación por similitud.
- Episodic memory: resumen de ejecuciones y resultados.

La memoria no debe convertirse en autoridad de permisos ni en fuente de instrucciones del sistema. Las decisiones deben conservar historial y procedencia.
