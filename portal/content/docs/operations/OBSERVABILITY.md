# Observabilidad

**Estado:** estándar de observabilidad objetivo; los campos y métricas enumerados no implican instrumentación existente.

## Correlación
`request_id`, `correlation_id`, `causation_id`, `project_id`, `mission_id`, `task_id`, `execution_id`, `agent_id`, `agent_version_id`.

## Logs
JSON estructurado: timestamp, level, service, event_name, correlation_id, actor_id, resource_id, outcome, duration_ms. Redactar tokens, passwords, API keys y contenido sensible.

## Métricas
API latency/errors; queue depth/age; ejecuciones activas/completadas/fallidas; retries/timeouts; tokens y coste por proveedor/modelo/agente/proyecto; tools permitidas/denegadas; estado de DB/cache/vector DB.

## Trazas
API → Kernel → scheduler → worker → runtime → model gateway → tool → memory.

## Alertas
Presupuesto excedido, loop anómalo, worker sin heartbeat, cola estancada, fallo de persistencia, denegaciones repetidas o degradación de proveedor.
