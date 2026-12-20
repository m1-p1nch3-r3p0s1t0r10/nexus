# Estado de implementación — baseline integrado

## Fuente y alcance
Este documento registra la inspección del paquete `nexus-ai-platform.zip` recibido el 20 de diciembre de 2026 y su incorporación al monorepo en la rama `feat/nexus-nextjs-docs-portal`. La integración incluye código fuente, manifiestos, contratos, prompts, plantillas, ejemplos y pruebas. No incluye la base de datos SQLite ni cachés/bytecode del ZIP. La integración no implica que todas las capacidades estén listas para producción.

## Resumen
El monorepo contiene ahora una base funcional del plano de control NEXUS AI con FastAPI, SQLAlchemy, configuración local y Docker Compose. Incluye modelos y rutas para agentes, misiones, tareas, proyectos, definiciones de agentes, memorias y eventos; seis manifiestos YAML y sus skills; esquemas JSON; prompts; plantillas; ejemplos y pruebas automatizadas.

La suite del paquete original se ejecutó localmente antes de la integración y reportó 8 pruebas aprobadas. La versión integrada debe validarse de nuevo mediante el workflow `NEXUS CI` (jobs de plataforma y portal) antes de fusionar el PR. El baseline sigue fuera de alcance para runtime aislado, embeddings reales, autenticación, enforcement de políticas a nivel de proceso y dashboard operativo.

## Componentes observados

| Área | Evidencia en el repositorio | Estado documentado |
|---|---|---|
| API | FastAPI, OpenAPI y rutas bajo `/api/v1` | Implementado como API de control básica |
| Persistencia | SQLAlchemy; Agent, Mission, Task, Project, AgentDefinition, MemoryRecord y DomainEvent | Modelos presentes |
| Kernel | `apps/api/app/services/kernel.py`, transiciones y validación de dependencias | Reglas básicas implementadas; sin detección completa de ciclos |
| Agent Registry | Seis manifiestos YAML y JSON Schema | Catálogo declarativo; no ejecuta agentes |
| Project Registry | CRUD de proyectos y schema/plantilla | Base de registro presente |
| Mission / Task Manager | Modelos, rutas, asignación y dependencias | Gestión básica; DAG completo pendiente |
| Memory | Tabla relacional y búsqueda textual | Persistencia textual; embeddings y recuperación vectorial aún no habilitados |
| Eventos | Entidad y endpoint de consulta | Registro básico; no equivale a event bus durable |
| Infraestructura | Compose para API, PostgreSQL, Redis y Qdrant | Servicios declarados; Redis/Qdrant no implican que todos los flujos los utilicen |
| Seguridad | Política YAML, permisos declarativos y baseline | No constituye enforcement de sandbox o autorización real |
| Pruebas | pytest en `tests/` | Suite incluida; validación de esta rama pendiente en CI |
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
El Kernel declara transiciones para `DRAFT`, `PENDING`, `READY`, `RUNNING`, `BLOCKED`, `FAILED`, `COMPLETED` y `CANCELLED`. Para pasar una tarea a `READY`, verifica que las dependencias registradas estén completadas. Las transiciones ilegales se rechazan. El baseline aún no implementa detección general de ciclos en el grafo de dependencias.

## Stack y ejecución local
- Python 3.11 o superior.
- FastAPI y Uvicorn.
- SQLAlchemy y psycopg.
- PostgreSQL 16, Redis 7 y Qdrant 1.13.2 declarados en Compose.
- Pydantic Settings y PyYAML.
- pytest y Ruff como dependencias de desarrollo.
- Next.js 15 y React 19 para el portal documental.

El monorepo incluye `.env.example`, Dockerfile, Docker Compose y Makefile. La configuración por defecto de la aplicación contiene SQLite como fallback; Compose configura PostgreSQL. La API crea tablas al iniciar para facilitar desarrollo, lo que debe sustituirse por migraciones Alembic revisadas antes de producción.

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
1. Versionado completo y publicación inmutable de definiciones.
2. DAG con detección de ciclos y reglas de asignación completas.
3. Persistencia de memoria con procedencia y embeddings configurables.
4. Runtime, workers y sandbox de herramientas.
5. Orquestación durable, leases, heartbeats, cancelación y reintentos idempotentes.
6. Model Gateway y medición de tokens/costos.
7. Tool Registry, MCP, Policy Engine y approvals con enforcement real.
8. Observabilidad distribuida, dashboard y SDK.
9. Migraciones, autenticación, aislamiento, backups y hardening de producción.

## Regla de trazabilidad
Cuando el código y la arquitectura objetivo difieran, registrar el estado real como **implementado**, **parcial**, **planeado** o **no implementado**. No elevar una capacidad a implementada solo porque exista un manifiesto, un servicio en Compose, una dependencia instalada o un documento de diseño.
