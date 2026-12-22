# Backlog de sprints y criterios de aceptación

**Norma:** aplicar [Implementation Governance](IMPLEMENTATION-GOVERNANCE.md), [Definition of Done](../delivery/DEFINITION-OF-DONE.md) y [Release Gates](../delivery/RELEASE-GATES.md). Los criterios deben convertirse en pruebas/evidencia registradas. El estado de cada elemento se consulta en [Implementation Status](IMPLEMENTATION-STATUS.md).

## S01 — Foundation & Kernel

- API versionada, configuración por entorno, Compose, health y CI.
- Entidades iniciales y transiciones del Kernel.
- Aceptación objetivo: arranque limpio, esquema de base de datos gestionado por migraciones, pruebas de transición válida/inválida, lint y build.
- **Estado observado:** baseline local parcial. El API usa SQLAlchemy create_all() en startup; no hay configuración/scripts Alembic en el árbol inspeccionado. La ruta health es agregada; no hay liveness/readiness separadas. Consultar Implementation Status.

## S02 — Project OS

- Definición, schema, plantillas, snapshots, ownership, riesgos, requisitos y decisiones.
- Aceptación: versiones inmutables, validación estricta, historial y eventos atómicos.

## S03 — Agent Registry

- Manifiestos, JSON Schemas, roles, capabilities, skills, límites y ciclo de vida.
- Aceptación: schemas positivos/negativos, versión inmutable y registro sin ejecutar contenido.

## S04 — Mission & Task Planning

- Misiones, tareas, DAG, detección de ciclos, dependencias, asignación y criterios de aceptación.
- Aceptación: ciclos directos e indirectos rechazados, transiciones válidas, concurrencia y plan reproducible.
- **Estado observado:** gestión básica de misiones/tareas y aristas de dependencia. El Kernel valida existencia, misma misión y duplicados, pero no detecta ciclos ni genera orden topológico. No hay lifecycle de misión ni plan versionado. El gate S04 permanece abierto.

## S05 — Memory & Data Governance

- Memoria canónica, scope, provenance, clasificación, retención, borrado y búsqueda.
- Adapter vectorial opcional, reconstruible desde fuentes canónicas.
- Aceptación: tests cross-scope, Qdrant no disponible sin pérdida, borrado de derivados y redacción.

## S06 — Native Runtime & Workers

- Contratos runtime versionados y fixtures; Native Runtime de referencia sin framework; worker, lease, heartbeat, cancelación y sandbox.
- Aceptación: suite de conformidad, aislamiento de filesystem/red/privilegios, límites y fencing.

## S07 — Durable Orchestration

- Scheduler, outbox, dispatcher, cola, recuperación, retries, reconciliación y deduplicación.
- Aceptación: caída entre commit/publish/ack, entrega duplicada, worker obsoleto y efecto incierto probados.
- El motor de workflows puede ser nativo o un adapter opcional aprobado; no se impone framework.

## S08 — Model Gateway

- Contrato de proveedor, perfiles, routing, fallback gobernado, modelos locales/hosted y usage ledger.
- Aceptación: cambio de proveedor por configuración/adaptador, clasificación, presupuesto, metering y timeout.

## S09 — Tools & Governance

- Tool Registry, schemas, policy decision/enforcement, approvals, credenciales efímeras y adaptadores MCP opcionales.
- Aceptación: denegación por defecto, scope, expiración, replay, aprobación ligada a payload y auditoría.

## S10 — Observability & Evaluation

- Logs, métricas, trazas, datasets, rúbricas, evaluaciones de seguridad y alertas.
- Aceptación: correlación end-to-end, regresión por versión y ausencia de secretos en telemetría.

## S11 — Experience & Developer Platform

- Dashboard operativo separado del portal documental, SDK Python/TypeScript, CLI, webhooks y OpenAPI.
- Aceptación: operaciones por API/SDK, authz, paginación, idempotencia y compatibilidad.

## S12 — Production Readiness

- Revisión de amenazas, aislamiento, hardening, backups, restore drill, carga, runbooks, release gates y rollback.
- Aceptación: gates aplicables aprobados, restauración verificada, riesgos residuales aceptados y aprobación explícita de release.

## Reglas de ejecución

1. Un sprint puede dividirse en varios PRs; cada PR debe tener un alcance revisable.
2. Ningún PR debe combinar cambios de seguridad de alto riesgo con refactors no relacionados.
3. Una capacidad puede permanecer parcial o bloqueada aunque el sprint avance.
4. Las excepciones requieren owner, motivo, riesgo, mitigación y expiración.
5. La selección de un framework o proveedor requiere ADR; no se asume por aparecer en ejemplos o conversaciones.
