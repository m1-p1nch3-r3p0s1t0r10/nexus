# Sprint 01 — Foundation, Kernel, Agent Manager, Task Manager

## Objetivo
Tener una base ejecutable local y contratos iniciales para registrar agentes, crear misiones/tareas y hacer cumplir un ciclo de vida mínimo.

## Entregables
1. Servicio API FastAPI y documentación OpenAPI.
2. Persistencia SQLAlchemy en PostgreSQL.
3. Infraestructura local PostgreSQL + Redis + Qdrant.
4. Registro y actualización de agentes.
5. Misiones, tareas, asignación y dependencias.
6. Máquina de estados centralizada en `services/kernel.py`.
7. Pruebas automatizadas de los flujos principales.

## Criterios de aceptación
- `docker compose up --build -d` levanta los cuatro servicios.
- `/api/v1/health` informa el estado de las tres dependencias.
- Se pueden crear/listar agentes y misiones.
- Se pueden crear tareas asignadas y con dependencias.
- El Kernel rechaza transiciones ilegales y evita habilitar tareas con prerrequisitos pendientes.
- `pytest -q` ejecuta las pruebas sin necesitar servicios externos.

## Fuera de alcance
Dashboard, ejecución de agentes, gateway de modelos, memoria semántica, event bus, autenticación, control de acceso, multi-organización y despliegue cloud.
