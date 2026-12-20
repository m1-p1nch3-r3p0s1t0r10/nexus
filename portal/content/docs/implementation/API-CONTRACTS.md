# API contracts — Sprint 01

Base URL: `/api/v1`

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Estado de PostgreSQL, Redis y Qdrant |
| POST | `/agents` | Registrar agente |
| GET | `/agents` | Listar agentes |
| GET | `/agents/{agent_id}` | Consultar agente |
| PATCH | `/agents/{agent_id}` | Actualizar rol, descripción, estado o config |
| POST | `/missions` | Crear misión |
| GET | `/missions` | Listar misiones |
| GET | `/missions/{mission_id}` | Consultar misión |
| POST | `/missions/{mission_id}/tasks` | Crear tarea y dependencias |
| GET | `/missions/{mission_id}/tasks` | Listar tareas de misión |
| GET | `/tasks/{task_id}` | Consultar tarea |
| POST | `/tasks/{task_id}/transition` | Solicitar transición de estado |

## Máquina de estados de tareas

```text
PENDING -> READY -> RUNNING -> COMPLETED
    |        |        |-----> FAILED -> READY
    |        |        `-----> CANCELLED
    |        `--------------> BLOCKED -> READY
    `-----------------------> CANCELLED
```

La transición a `READY` verifica que todas las tareas prerequisito estén en `COMPLETED`. Las transiciones terminales (`COMPLETED`, `CANCELLED`) no pueden reabrirse.
