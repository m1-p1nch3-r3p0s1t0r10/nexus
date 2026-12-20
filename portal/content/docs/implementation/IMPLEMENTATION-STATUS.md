# Estado de implementación — baseline recibido

## Fuente y alcance
Este documento registra la inspección del paquete `nexus-ai-platform.zip` recibido el 20 de diciembre de 2026. Se documenta el contenido del paquete; no implica que el código se haya incorporado al repositorio principal ni que cada capacidad esté lista para producción.

## Resumen
El paquete contiene una base funcional del plano de control NEXUS AI con FastAPI, SQLAlchemy, configuración local y Docker Compose. Incluye modelos y rutas para agentes, misiones, tareas, proyectos, definiciones de agentes, memorias y eventos; manifiestos YAML; esquemas JSON; prompts; plantillas; ejemplos y pruebas automatizadas.

El README del paquete identifica expresamente esta entrega como baseline de control plane y declara fuera de alcance el runtime aislado de agentes, embeddings reales, autenticación, enforcement de políticas a nivel de proceso y dashboard.

## Componentes observados

| Área | Evidencia en el paquete | Estado documentado |
|---|---|---|
| API | FastAPI, OpenAPI y rutas bajo `/api/v1` | Implementado como API de control |
| Persistencia | SQLAlchemy; entidades Agent, Mission, Task, Project, AgentDefinition, MemoryRecord y DomainEvent | Modelos presentes |
| Kernel | `services/kernel.py`, transiciones de estado y validación de dependencias | Reglas básicas implementadas |
| Agent Registry | Manifiestos YAML y schemas | Catálogo declarativo; no ejecuta agentes |
| Project Registry | CRUD de proyectos y plantilla/schema de definición | Base de registro presente |
| Mission / Task Manager | Modelos, rutas, asignación y dependencias | Gestión básica presente; el backlog aún contempla DAG completo |
| Memory | Tabla relacional y búsqueda textual | Persistencia textual; embeddings y recuperación vectorial aún no habilitados |
| Eventos | Entidad y endpoints de consulta | Registro básico; no equivale a un event bus durable |
| Infraestructura | Compose para API, PostgreSQL, Redis y Qdrant | Servicios declarados; Redis/Qdrant no implican que todos los flujos los utilicen |
| Seguridad | Política YAML, permisos declarativos y baseline | No constituye enforcement de sandbox o autorización real |
| Pruebas | Archivos de pruebas pytest | Suite incluida; ejecutar en el entorno objetivo para confirmar resultado |
| UI | Portal de documentación separado | El paquete de plataforma no incluye dashboard de operaciones |

## API expuesta
Prefijo: `/api/v1`. El paquete documenta rutas para:
- Health.
- CRUD básico de agentes.
- Misiones y tareas por misión.
- Proyectos.
- Definiciones/manifiestos de agentes.
- Memorias y búsqueda textual.
- Consulta de eventos.

La lista exacta de métodos y rutas se conserva en [API Contracts](API-CONTRACTS.md). La documentación OpenAPI en ejecución es la referencia para los schemas concretos de la versión desplegada.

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
El Kernel declara transiciones para `DRAFT`, `PENDING`, `READY`, `RUNNING`, `BLOCKED`, `FAILED`, `COMPLETED` y `CANCELLED`. Para pasar una tarea a `READY`, verifica que las dependencias registradas estén completadas. Las transiciones ilegales se rechazan.

## Stack y ejecución local
- Python 3.11 o superior.
- FastAPI y Uvicorn.
- SQLAlchemy y psycopg.
- PostgreSQL 16, Redis 7 y Qdrant 1.13.2 declarados en Compose.
- Pydantic Settings y PyYAML.
- pytest y Ruff como dependencias de desarrollo.

El paquete incluye `.env.example`, Dockerfile, Docker Compose y Makefile. La configuración por defecto de la aplicación contiene SQLite como fallback; el despliegue Compose debe configurar la URL PostgreSQL. La API crea tablas al iniciar para facilitar desarrollo, lo que debe sustituirse por migraciones Alembic revisadas antes de producción.

## Seguridad y límites conocidos
- El README y `SECURITY-BASELINE.md` clasifican la entrega como desarrollo local; no exponerla a Internet.
- Los manifiestos describen permisos y límites, pero no aplican una sandbox real.
- No se observa autenticación OIDC ni autorización RBAC/ABAC aplicada.
- No se implementa aislamiento multi-tenant/RLS.
- No se incluye runtime de ejecución de agentes, worker sandbox ni gateway de modelos.
- Qdrant está en Compose, pero los embeddings reales se posponen.
- Las credenciales de ejemplo son solo locales.
- El `nexus.db` y los directorios de caché/bytecode incluidos en el ZIP son artefactos de ejecución y no deben tratarse como documentación ni incorporarse al control de versiones.

## Relación con la arquitectura objetivo
Esta entrega concreta la primera capa del Control Plane y algunos contratos iniciales. No sustituye la arquitectura objetivo ni cierra los sprints posteriores. Mantener como pendientes explícitos:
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
