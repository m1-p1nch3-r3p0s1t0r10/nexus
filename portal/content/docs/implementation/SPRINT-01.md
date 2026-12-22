# Sprint 01 — Foundation, Kernel, Agent Manager, Task Manager

**Estado del documento:** definición histórica de alcance y aceptación del baseline inicial. No constituye por sí sola evidencia de cierre del sprint ni de que todos los criterios estén satisfechos. El estado verificable se mantiene en [Implementation Status](IMPLEMENTATION-STATUS.md).

## Objetivo

Tener una base ejecutable local y contratos iniciales para registrar agentes, crear misiones/tareas y hacer cumplir un ciclo de vida mínimo.

## Entregables objetivo

1. Servicio API FastAPI y documentación OpenAPI.
2. Persistencia SQLAlchemy en PostgreSQL.
3. Infraestructura local PostgreSQL + Redis + Qdrant.
4. Registro y actualización de agentes.
5. Misiones, tareas, asignación y dependencias.
6. Máquina de estados centralizada en services/kernel.py.
7. Pruebas automatizadas de los flujos principales.

## Criterios de aceptación originales

- docker compose up --build -d levanta API y las tres dependencias.
- /api/v1/health informa el estado de PostgreSQL, Redis y Qdrant.
- Se pueden crear/listar agentes y misiones.
- Se pueden crear tareas asignadas y con dependencias.
- El Kernel rechaza transiciones ilegales y evita habilitar tareas con prerrequisitos pendientes.
- pytest -q ejecuta las pruebas sin necesitar servicios externos.

## Diferencias conocidas respecto al objetivo

El baseline actual no demuestra migraciones Alembic configuradas, detección de ciclos, lifecycle de misión, autenticación/autorización backend, workers, ejecución de agentes, sandbox ni event bus durable. Consultar Implementation Status y Release Gates antes de considerar satisfecho el sprint.
