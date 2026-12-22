# API contracts — inventario del baseline actual

**Estado:** inventario observado del baseline en `main`; no es contrato futuro ni garantía de disponibilidad productiva.

**Alcance:** rutas FastAPI observadas en el commit \`34130347f910a08b0860b5012a3b7d779b1c56d2\`. Este documento es un inventario del comportamiento existente, no la especificación completa de la API objetivo. El OpenAPI generado por la aplicación es la referencia de schemas de la versión ejecutada.

Base path: \`/api/v1\`.

## 1. Rutas observadas

| Method | Endpoint | Purpose |
|---|---|---|
| GET | \`/health\` | Comprueba PostgreSQL, Redis y Qdrant y devuelve estado agregado |
| POST | \`/agents\` | Crear agente |
| GET | \`/agents\` | Listar agentes |
| GET | \`/agents/{agent_id}\` | Consultar agente |
| PATCH | \`/agents/{agent_id}\` | Actualizar parcialmente un agente |
| POST | \`/agent-definitions\` | Crear definición declarativa |
| GET | \`/agent-definitions\` | Listar definiciones |
| POST | \`/projects\` | Crear proyecto |
| GET | \`/projects\` | Listar proyectos |
| GET | \`/projects/{project_id}\` | Consultar proyecto |
| POST | \`/missions\` | Crear misión |
| GET | \`/missions\` | Listar misiones |
| GET | \`/missions/{mission_id}\` | Consultar misión |
| POST | \`/missions/{mission_id}/tasks\` | Crear tarea y dependencias |
| GET | \`/missions/{mission_id}/tasks\` | Listar tareas de una misión |
| GET | \`/tasks/{task_id}\` | Consultar tarea |
| POST | \`/tasks/{task_id}/transition\` | Solicitar transición de estado |
| POST | \`/memories\` | Guardar memoria relacional |
| GET | \`/memories/search?q=...\` | Buscar texto; filtro opcional por project_id |
| GET | \`/events\` | Consultar eventos con filtros por agregado y límite |

## 2. Máquina de estados de tareas

El Kernel declara las transiciones permitidas. El estado inicial de una tarea nueva es \`PENDING\`; las transiciones se solicitan mediante \`POST /tasks/{task_id}/transition\`.

~~~text
DRAFT -> PENDING -> READY -> RUNNING -> COMPLETED
   |        |         |        |-----> FAILED -> READY
   |        |         |        \`-----> CANCELLED
   |        |         \`--------------> BLOCKED -> READY
   |        \`------------------------> BLOCKED / CANCELLED
   \`---------------------------------> CANCELLED
~~~

La transición a \`READY\` comprueba que las dependencias registradas estén completadas. Una transición no permitida devuelve conflicto. El Kernel registra \`task.transitioned\` en la misma transacción de la transición.

## 3. Dependencias

Al crear una tarea:
- la misión debe existir;
- los IDs de dependencia no pueden repetirse;
- cada dependencia debe ser otra tarea existente de la misma misión;
- se rechaza una referencia a la propia tarea.

**Limitación conocida:** el código actual no detecta ciclos directos o indirectos y no genera un orden topológico. No declarar el DAG como validado hasta implementar y probar esas propiedades.

## 4. Eventos de dominio observados

Los tipos registrados por los flujos actuales incluyen:
- \`project.created\`
- \`agent_definition.created\`
- \`agent.created\`
- \`mission.created\`
- \`task.created\`
- \`task.transitioned\`
- \`memory.stored\`

Los eventos se guardan como filas relacionales en la misma transacción de sus operaciones de origen cuando el flujo llama a \`record_event\`. No hay outbox/dispatcher ni publicación durable implementada.

## 5. Capacidades de contrato aún no implementadas

No asumir soporte actual para:
- autenticación backend, autorización por recurso o tenant;
- paginación por cursor;
- \`X-Correlation-ID\`;
- \`Idempotency-Key\`;
- rate limiting;
- endpoints de liveness/readiness separados;
- actualización/archivo/versionado de proyectos;
- lifecycle de misiones y planes versionados;
- executions, attempts, workers, approvals, tools o Model Gateway.

La especificación objetivo de errores, versionado, idempotencia, eventos y webhooks se encuentra en [API and Event Contracts](../api/API-AND-EVENT-CONTRACTS.md). Esos requisitos no deben confundirse con comportamiento existente.
