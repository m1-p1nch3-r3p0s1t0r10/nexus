# Ciclo de vida

**Estado:** flujo de negocio objetivo; no implica que la orquestación, asignación o ejecución estén implementadas.

```mermaid
flowchart TD
 A[Project Definition] --> B[Review]
 B --> C[Mission]
 C --> D[Plan]
 D --> E[Kernel Validation]
 E --> F[Task DAG]
 F --> G[Assignment]
 G --> H[Execution]
 H --> I[Result Validation]
 I -->|accepted| J[Complete]
 I -->|rejected| K[Retry / Replan]
 J --> L[Mission Progress]
 L --> M[Memory Consolidation]
```

## Project definition
Capturar problema, usuarios, objetivos, alcance, exclusiones, restricciones, entregables, hitos, riesgos, supuestos y aceptación. Publicar snapshot versionado.

## Mission planning
Planner propone tareas, dependencias, capacidades, agentes sugeridos, estimaciones, límites, criterios y riesgos. Es una propuesta; Kernel valida antes de persistir.

## Assignment
Elegibilidad: agente activo, capacidad compatible, tools disponibles, policy allow, presupuesto disponible, carga y versión válida. Registrar motivo de selección.

## Execution
Runtime recibe IDs, objetivo, instrucciones, contexto mínimo, referencias autorizadas, tools permitidas, límites y output contract. Nunca recibe credenciales globales.

## Validation
Validar schema, criterios, evidencia, artefactos, pruebas y revisión según riesgo.

## Recovery
Errores transitorios: backoff y límite. Validación fallida: revisar/replanificar. Acción externa incierta: reconciliar idempotency key. Presupuesto excedido: detener y solicitar decisión.
