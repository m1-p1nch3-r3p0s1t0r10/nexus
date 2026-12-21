# Release gates y criterios de promoción

**Regla:** un sprint terminado no equivale a una release lista para producción. Cada gate requiere evidencia reproducible asociada a un commit.

## Gate 0 — Desarrollo local

- `docker compose config` válido y arranque limpio desde volúmenes nuevos.
- Migraciones aplican desde cero y desde versión anterior soportada.
- Health/live y readiness distinguidos correctamente.
- Tests unitarios/API y lint aprobados.
- `.env` y secretos ausentes del repositorio.

## Gate 1 — Control Plane MVP

- Contratos OpenAPI versionados y errores uniformes.
- Kernel único escritor de estados.
- Transición y evento confirmados atómicamente.
- Validación DAG y dependencias probadas.
- Versiones de proyecto/agente fijadas en ejecución.
- Idempotencia concurrente probada para comandos críticos.
- Paginación estable y límites máximos aplicados.

## Gate 2 — Ejecución segura

- Workers aislados, no root, sin Docker socket ni credenciales globales.
- Límites efectivos de CPU, RAM, tiempo, iteraciones, tokens y coste.
- Red deshabilitada por defecto y allowlist por herramienta.
- Cancelación, lease, heartbeat, fencing y recuperación probados.
- Resultados validados antes de completar tareas.

## Gate 3 — Gobierno y multi-tenancy

- OIDC o mecanismo de identidad aprobado.
- RBAC/ABAC aplicado en cada lectura y escritura.
- Tests negativos cross-tenant para todos los recursos.
- Denegación por defecto y approvals para riesgo alto/crítico.
- Auditoría append-only con actor, decisión y resultado.
- Secretos referenciados, rotables y redactados.

## Gate 4 — Operación

- Métricas, logs y trazas con correlación end-to-end.
- Alertas para DB, workers, colas, presupuesto y proveedores.
- Backup cifrado y restauración demostrada.
- Migración y rollback ensayados en staging.
- Escaneo de dependencias, imágenes y configuración.
- Runbooks de incidentes y responsables definidos.

## Gate 5 — Producción

- Gates anteriores aprobados.
- Threat model revisado y riesgos residuales aceptados.
- Prueba de carga y límites operativos documentados.
- SLO definidos a partir de mediciones.
- Retención/borrado y privacidad revisados.
- Aprobación explícita de release y plan de rollback.

## Evidencia de promoción

Cada gate registra `gate_id`, `commit_sha`, `workflow_run`, `environment`, `result`, `evidence_urls`, `reviewer`, `approved_at` y `known_risks`. Estados: `not_started`, `in_progress`, `blocked`, `passed`, `waived`. Una excepción `waived` requiere motivo, alcance, responsable y expiración; no equivale a `passed`.
