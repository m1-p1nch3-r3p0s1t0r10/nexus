# Estado de implementación — baseline integrado

## Fuente y alcance
Este documento registra la inspección del paquete `nexus-ai-platform.zip` recibido el 20 de diciembre de 2026 y su incorporación al monorepo en la rama `feat/nexus-nextjs-docs-portal`. La integración incluye código fuente, manifiestos, contratos, prompts, plantillas, ejemplos y pruebas. No incluye la base de datos SQLite ni cachés/bytecode del ZIP. La integración no implica que todas las capacidades estén listas para producción.

## Resumen
El monorepo contiene ahora una base funcional del plano de control NEXUS AI con FastAPI, SQLAlchemy, configuración local y Docker Compose. Incluye modelos y rutas para agentes, misiones, tareas, proyectos, definiciones de agentes, memorias y eventos; seis manifiestos YAML y sus skills; esquemas JSON; prompts; plantillas; ejemplos y pruebas automatizadas.

La suite del paquete original reportó 8 pruebas aprobadas antes de la integración; la suite actual tiene 35. La versión integrada debe validarse de nuevo mediante el workflow `NEXUS CI` (jobs de plataforma y portal) antes de fusionar el PR. El baseline sigue fuera de alcance para runtime aislado, embeddings reales, autenticación, enforcement de políticas a nivel de proceso y dashboard operativo.

## Componentes observados

| Área | Evidencia en el repositorio | Estado documentado |
|---|---|---|
| API | FastAPI, OpenAPI y rutas bajo `/api/v1`; sondas `/health/live` y `/health/ready`; sobre de error estándar y `X-Correlation-ID`; `Idempotency-Key`; paginación por cursor; `PATCH`; asignación de tareas; clave de API opcional; logs JSON por petición | Implementado como API de control; autenticación real (OIDC/RBAC) pendiente |
| Persistencia | SQLAlchemy; Agent, Mission, Task, Project, AgentDefinition, MemoryRecord y DomainEvent | Modelos presentes |
| Kernel | `apps/api/app/services/kernel.py`, transiciones, validación de dependencias y `find_cycle` (detección de ciclos al crear tareas) | Reglas básicas implementadas; DAG completo (replanificación, asignación por capacidades) pendiente |
| Agent Registry | Seis manifiestos YAML y JSON Schema | Catálogo declarativo; no ejecuta agentes |
| Project Registry | CRUD de proyectos, `PATCH`, versiones inmutables (snapshots) y schema/plantilla | Base de registro presente; sin diff entre versiones ni publicación con aprobación |
| Mission / Task Manager | Modelos, rutas, asignación y dependencias | Gestión básica; DAG completo pendiente |
| Memory | Tabla relacional y búsqueda textual | Persistencia textual; embeddings y recuperación vectorial aún no habilitados |
| Eventos | Entidad y endpoint de consulta; el Kernel registra `agent.created`, `mission.created`, `task.created` y `task.transitioned` en la misma transacción que el cambio | Registro básico transaccional; no equivale a event bus durable |
| Infraestructura | Compose para API, PostgreSQL, Redis, Qdrant y `migrate` (Alembic); imagen de la API sin root y con `HEALTHCHECK` | Servicios declarados; Redis/Qdrant no implican que todos los flujos los utilicen |
| Migraciones | Alembic con migración baseline `0001`; prueba que falla si los modelos divergen de las migraciones; verificación contra PostgreSQL en CI | Implementado; la migración se generó y probó en SQLite localmente y en PostgreSQL solo mediante CI |
| Seguridad | Política YAML, permisos declarativos y baseline | No constituye enforcement de sandbox o autorización real |
| Pruebas | pytest en `tests/` (35 pruebas: API, Kernel, eventos, contrato HTTP, ciclos, paginación, idempotencia, versiones, asignación, API key, logs, migraciones y validación de manifiestos contra JSON Schema); Ruff en CI | Suite incluida; validación de cada PR mediante `NEXUS CI` |
| UI | Portal Next.js en `portal/` | Portal documental; no es dashboard operativo |

## API expuesta
Prefijo: `/api/v1`. El código incluye rutas para:
- Health de PostgreSQL, Redis y Qdrant.
- Crear, listar, consultar y actualizar agentes.
- Crear y consultar misiones y tareas.
- Transiciones de estado de tareas.
- Crear, listar y consultar proyectos.
- Crear y listar definiciones de agentes.
- Guardar y buscar memorias por texto.
- Consultar eventos de dominio.

La lista de endpoints se conserva en [API Contracts](API-CONTRACTS.md). OpenAPI en ejecución es la referencia de schemas de la versión desplegada.

## Modelo de dominio observado
- `Agent`: identidad, rol, descripción, estado y configuración.
- `Mission`: título, objetivo, estado, prioridad y límite presupuestario.
- `Task`: misión, padre opcional, agente asignado, estado, prioridad, inputs y resultados.
- `TaskDependency`: prerequisitos entre tareas.
- `Project`: key, nombre, descripción, objetivo, estado y definición JSON.
- `AgentDefinition`: key, versión, manifiesto y estado activo.
- `MemoryRecord`: scope, kind, contenido, metadatos y referencia opcional a punto Qdrant.
- `DomainEvent`: agregado, tipo, payload y timestamp.

## Ciclo de vida del trabajo
El Kernel declara transiciones para `DRAFT`, `PENDING`, `READY`, `RUNNING`, `BLOCKED`, `FAILED`, `COMPLETED` y `CANCELLED`. Para pasar una tarea a `READY`, verifica que las dependencias registradas estén completadas. Las transiciones ilegales se rechazan. Al crear una tarea, el Kernel rechaza con 422 las dependencias que formarían un ciclo (`find_cycle`). Hoy las dependencias solo se declaran al crear la tarea, por lo que el guard protege futuros endpoints que permitan editarlas. Cada creación y transición emite un evento de dominio.

## Stack y ejecución local
- Python 3.11 o superior.
- FastAPI y Uvicorn.
- SQLAlchemy y psycopg.
- PostgreSQL 16, Redis 7 y Qdrant 1.13.2 declarados en Compose.
- Pydantic Settings y PyYAML.
- pytest y Ruff como dependencias de desarrollo.
- Next.js 15 y React 19 para el portal documental.

El monorepo incluye `.env.example`, Dockerfile, Docker Compose y Makefile. La configuración por defecto de la aplicación contiene SQLite como fallback; Compose configura PostgreSQL. Fuera de Compose, la API crea tablas al iniciar si `AUTO_CREATE_TABLES=true` (por defecto, solo para desarrollo). Compose lo desactiva y aplica las migraciones Alembic mediante el servicio `migrate`.

## Seguridad y límites conocidos
- Esta entrega es para desarrollo local; no exponerla a Internet.
- Los manifiestos describen permisos y límites, pero no aplican una sandbox real.
- No hay autenticación OIDC ni autorización RBAC/ABAC aplicada.
- No se implementa aislamiento multi-tenant/RLS.
- No se incluye runtime de ejecución de agentes, worker sandbox ni gateway de modelos.
- Qdrant está en Compose, pero los embeddings reales se posponen.
- Las credenciales de ejemplo son solo locales; no subir `.env`.
- Se excluyeron `nexus.db`, `__pycache__`, `.pyc` y `.pytest_cache` del control de versiones.

## Relación con la arquitectura objetivo
Esta entrega concreta una primera capa del Control Plane y algunos contratos iniciales. No sustituye la arquitectura objetivo ni cierra los sprints posteriores. Mantener como pendientes explícitos:
1. Versionado y publicación inmutable de definiciones de **agentes** (las versiones inmutables de proyecto ya existen).
2. Reglas de asignación por capacidades y replanificación del DAG (la detección de ciclos ya existe).
3. Persistencia de memoria con procedencia y embeddings configurables.
4. Runtime, workers y sandbox de herramientas.
5. Orquestación durable, leases, heartbeats, cancelación y reintentos idempotentes.
6. Model Gateway y medición de tokens/costos.
7. Tool Registry, MCP, Policy Engine y approvals con enforcement real.
8. Observabilidad distribuida, dashboard y SDK.
9. Autenticación real, aislamiento multi-tenant, backups y hardening de producción (las migraciones Alembic ya existen).

## Regla de trazabilidad
Cuando el código y la arquitectura objetivo difieran, registrar el estado real como **implementado**, **parcial**, **planeado** o **no implementado**. No elevar una capacidad a implementada solo porque exista un manifiesto, un servicio en Compose, una dependencia instalada o un documento de diseño.

## Revisión documental complementaria
La revisión integral del paquete extraído identificó riesgos y precisó criterios de arquitectura, seguridad, recuperación y promoción. Consulta [DOCUMENTATION-REVIEW](../DOCUMENTATION-REVIEW.md), [Invariantes arquitectónicos](../architecture/ARCHITECTURE-INVARIANTS.md), [Modelo de amenazas](../governance/THREAT-MODEL.md), [Fiabilidad y recuperación](../operations/RELIABILITY-AND-RECOVERY.md) y [Release gates](../delivery/RELEASE-GATES.md). Estos documentos son mejoras de especificación: no implican que outbox, fencing, sandbox, OIDC, RBAC/ABAC o multi-tenancy ya estén implementados.

## Gobierno obligatorio de cambios

Toda implementación nueva debe cumplir [Gobierno de implementación](IMPLEMENTATION-GOVERNANCE.md), registrar evidencia por sprint y superar los criterios de [Definition of Done](../delivery/DEFINITION-OF-DONE.md). El cierre de sprint no equivale a autorización de producción.