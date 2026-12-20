# Estándares API

- Base path `/api/v1`; JSON UTF-8; UUID; timestamps ISO-8601 UTC.
- OpenAPI es contrato publicable.
- `Idempotency-Key` para comandos con efectos; `X-Correlation-ID` para trazabilidad.
- Paginación por cursor en colecciones grandes.

## Recursos previstos
| Recurso | Endpoints |
|---|---|
| Projects | `GET/POST /projects`, `GET/PATCH /projects/{id}` |
| Versions | `GET/POST /projects/{id}/versions` |
| Agents | `GET/POST /agents`, `GET/PATCH /agents/{id}` |
| Agent versions | `POST /agents/{id}/versions`, `POST /agents/{id}/publish` |
| Missions | `GET/POST /missions`, `GET/PATCH /missions/{id}` |
| Tasks | `GET/POST /tasks`, `POST /tasks/{id}/assign` |
| Executions | `GET /executions`, `POST /executions/{id}/cancel` |
| Memory | `GET/POST /memory`, `POST /memory/search` |
| Tools | `GET/POST /tools`, `POST /tools/{id}/enable` |
| Approvals | `GET /approvals`, `POST /approvals/{id}/resolve` |
| Health | `GET /health/live`, `GET /health/ready` |

## Error
```json
{"error":{"code":"TASK_INVALID_TRANSITION","message":"Transition not allowed","correlation_id":"uuid","details":{}}}
```
No stack traces, secrets ni datos internos. GET no produce efectos; status se cambia mediante comandos dedicados; DELETE lógico salvo policy explícita. Cambios incompatibles requieren versión nueva/deprecación.
