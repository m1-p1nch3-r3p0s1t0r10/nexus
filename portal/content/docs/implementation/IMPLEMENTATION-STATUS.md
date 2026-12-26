# Estado de implementación — inspección del monorepo

**Última inspección:** 22 de diciembre de 2026.  
**Commit inspeccionado en `main`:** `34130347f910a08b0860b5012a3b7d779b1c56d2`.  
**Alcance:** inspección estática de rutas, modelos, servicios, configuración, Compose, pruebas y workflows. No equivale a una auditoría de seguridad, prueba de carga ni validación de producción del backend.

## 1. Resumen ejecutivo

El repositorio contiene un **baseline local de Control Plane** basado en FastAPI y SQLAlchemy, un portal documental Next.js con autenticación GitHub OAuth y una especificación amplia de la arquitectura objetivo.

El backend **no está desplegado como servicio productivo**. Vercel aloja el portal documental; ese deployment no incluye ni acredita el despliegue del API FastAPI, PostgreSQL, Redis, Qdrant, workers o runtimes.

La implementación actual permite operaciones CRUD parciales sobre agentes, proyectos, misiones, tareas y definiciones de agentes, almacenamiento/búsqueda textual de memorias y registro relacional de eventos. No es todavía un Agent Operating System ejecutor: no hay scheduler, workers, runtime de agentes, sandbox ni orquestación durable.

## 2. Evidencia de inspección y validación

| Elemento | Evidencia observada | Resultado / límite |
|---|---|---|
| Commit inspeccionado | `34130347f910a08b0860b5012a3b7d779b1c56d2` en `main` | Fuente de esta revisión |
| PR #9 | [PR #9](https://github.com/m1-p1nch3-r3p0s1t0r10/nexus/pull/9) | Integrado mediante squash |
| CI de PR #9 | [Workflow 51150391069](https://github.com/m1-p1nch3-r3p0s1t0r10/nexus/actions/runs/51150391069) | 11 pruebas aprobadas; jobs de API y portal exitosos en el SHA de PR `79e2172f61afd22cc43e58c1f741b5bc3dd04ca0` |
| Advertencias CI | Logs del job FastAPI | 1 advertencia de deprecación Starlette/httpx; Actions reportó advertencia de Node.js 20 en acciones |
| Vercel | Deployment `dpl_3L1f5rcwSEHDjTf4T72huQzLCipF` | `READY` para el portal Next.js en Production, asociado al commit de merge |
| Backend en Production | No se encontró deployment de FastAPI/worker en esta revisión | No desplegado ni verificado como servicio productivo |

La CI de PR se ejecutó sobre el SHA de la rama antes del merge. El deployment READY de Vercel corresponde al portal, no al backend.

## 3. Componentes y estado real

| Área | Implementación observada | Estado |
|---|---|---|
| API | FastAPI, prefijo `/api/v1`, OpenAPI generado, rutas descritas abajo | Parcial; solo baseline local |
| Persistencia | Modelos SQLAlchemy para agentes, proyectos, definiciones, misiones, tareas, dependencias, memorias y eventos | Implementado como modelos locales |
| Kernel | Validación de transiciones de tareas; creación de agentes, misiones y tareas; asignación básica de agente activo | Parcial |
| Dependencias de tareas | Valida existencia, misma misión, referencia propia y duplicados | Parcial; no detecta ciclos ni calcula orden topológico |
| Concurrencia de transición | `SELECT ... FOR UPDATE` al cargar tarea | Implementado en código; no existe prueba concurrente dedicada |
| Eventos | Registros relacionales creados en la misma sesión/transacción para comandos implementados | Registro transaccional básico; no hay outbox ni dispatcher |
| Proyectos | Crear, listar y consultar | Parcial; no hay edición, archivo ni versiones inmutables |
| Agentes | Crear, listar, consultar y actualizar parcialmente | Parcial; no hay publicación/versionado de agente |
| Agent Definitions | Crear y listar; validación mínima de presencia de `name`, `role` y `system_prompt` | Catálogo declarativo básico |
| Misiones | Crear, listar y consultar | Parcial; no hay comandos de transición de misión |
| Tareas | Crear/listar por misión, consultar y solicitar transición | Parcial |
| Memoria | `MemoryRecord` relacional; `MemoryService.store` persiste project/agent/scope/kind/content/metadata; búsqueda `ILIKE` con filtro opcional `project_id`; ruta registra `memory.stored` como DomainEvent | Parcial; sin tenant/ACL enforcement observado, embeddings, Outbox de indexación, retrieval vectorial, cache, tombstones ni borrado distribuido |
| Redis | Servicio en Compose y comprobación de conectividad en health | Infraestructura disponible; no se usa como cola/scheduler en los flujos inspeccionados |
| Qdrant | Servicio en Compose y comprobación de conectividad en health | Infraestructura disponible; no se usa para embeddings/retrieval en los flujos inspeccionados |
| Portal | Next.js 15 / React 19, Auth.js, GitHub OAuth y allowlist | Implementado para documentación; no es dashboard operativo |
| Agentes iniciales | Manifiestos YAML y skills declarativas | Catálogo; no ejecuta agentes |
| CI | Workflow NEXUS CI con pruebas FastAPI y typecheck/build del portal | Validación del PR #9 aprobada |

La inspección del flujo de memoria confirma que `POST /memories` valida existencia de Project/Agent, llama a `MemoryService.store`, registra `memory.stored` en DomainEvent y confirma la sesión; `GET /memories/search` ejecuta búsqueda textual con filtro opcional por proyecto. Esto no es Outbox/dispatcher ni prueba de autorización tenant/ACL. El modelo `MemoryRecord` contiene project_id, agent_id, scope, kind, content, metadata y qdrant_point_id opcional; no contiene las generaciones, tombstones, provenance/ACL version ni estados de purga especificados como objetivo.

## 4. API observada

Prefijo: `/api/v1`.

| Método | Ruta | Comportamiento observado |
|---|---|---|
| GET | `/health` | Comprueba PostgreSQL, Redis y Qdrant; devuelve estado agregado |
| POST / GET | `/agents` | Crear y listar agentes |
| GET / PATCH | `/agents/{agent_id}` | Consultar y actualizar parcialmente un agente |
| POST / GET | `/agent-definitions` | Crear y listar definiciones declarativas |
| POST / GET | `/projects` | Crear y listar proyectos |
| GET | `/projects/{project_id}` | Consultar proyecto |
| POST / GET | `/missions` | Crear y listar misiones |
| GET | `/missions/{mission_id}` | Consultar misión |
| POST / GET | `/missions/{mission_id}/tasks` | Crear y listar tareas de una misión |
| GET | `/tasks/{task_id}` | Consultar tarea |
| POST | `/tasks/{task_id}/transition` | Solicitar transición de tarea |
| POST | `/memories` | Guardar memoria relacional |
| GET | `/memories/search?q=...` | Buscar texto; permite filtro opcional por project_id |
| GET | `/events` | Consultar eventos con filtros por agregado y límite acotado |

No se observaron en el código inspeccionado endpoints de actualización/archivo de proyectos, transición de misiones, planificación/versionado de planes, ejecuciones, intentos, workers, approvals, tools ni Model Gateway.

## 5. Kernel, misiones, tareas y dependencias

- Las misiones se crean con estado `PENDING`; las tareas se crean con estado inicial `PENDING`.
- Las transiciones de tareas se validan contra `ALLOWED_TRANSITIONS`.
- Al solicitar `READY`, el Kernel comprueba que todas las dependencias estén completadas.
- Al crear una tarea, las dependencias deben existir, pertenecer a la misma misión y no repetirse. El código también rechaza una referencia a la propia tarea.
- **No hay detección de ciclos en el código actual.** Tampoco hay orden topológico, plan reproducible, versionado de planes ni replanificación.
- No hay lifecycle de misión ni reconciliación del estado de misión a partir de sus tareas.

La lectura del modelo y rutas confirma límites adicionales: `Mission` no contiene `project_id`, `plan_version_id` ni una máquina de estados propia; usa el enum compartido `WorkStatus` y la API solo crea/lista/consulta misiones. `Task` no referencia una definición de nodo ni una versión de plan; `TaskDependency` almacena aristas directamente entre filas Task. No existen `MissionPlanVersion`, `PlanTaskDefinition` ni `PlanDependency` en SQLAlchemy. La creación actual solo permite que una Task nueva apunte a Tasks ya existentes de la misma misión; esto impide ciertos ciclos por la forma del endpoint, pero no es un validador general de DAG y no protege futuras operaciones de edición/importación. No hay endpoint para editar dependencias ni publicar/replanificar planes.

El `priority` de Mission/Task se persiste y ordena el listado de Tasks, pero no existe scheduler ni semántica de prioridad/fairness/aging. No se observan colas de elegibilidad, cuotas jerárquicas, admission control, backpressure, leases, heartbeats, worker claims, detección de starvation/stalls ni reconciliación de deadlocks. La ruta de transición de Task permite solicitar estados del enum compartido; el Kernel valida la transición y dependencias al solicitar READY, pero no implementa aceptación estructurada de resultados ni lifecycle de Mission.
- `SELECT ... FOR UPDATE` reduce carreras en motores que soportan bloqueo de filas; la suite actual no demuestra concurrencia real en PostgreSQL.

## 6. Eventos de dominio

El servicio `record_event` añade un registro `DomainEvent` a la sesión SQLAlchemy. En los flujos inspeccionados se registran estos tipos:

- `project.created`
- `agent_definition.created`
- `agent.created`
- `mission.created`
- `task.created`
- `task.transitioned`
- `memory.stored`

Los eventos creados dentro de la misma transacción de negocio se confirman junto con esa mutación. Sin embargo:

- No existe tabla/flujo Outbox demostrado.
- No existe dispatcher, cola de publicación ni consumidor.
- No existe garantía de entrega a sistemas externos.
- No debe llamarse a este registro un event bus durable.
- La cobertura de rollback/evento fallido y la deduplicación de consumidores están pendientes.

## 7. Persistencia y migraciones

- SQLAlchemy define los modelos relacionales.
- `pyproject.toml` declara la dependencia de Alembic, pero en el árbol inspeccionado no se encontraron `alembic.ini`, directorio de migraciones ni scripts de migración.
- `docker-compose.yml` no define un servicio migrator.
- `apps/api/app/main.py` ejecuta `Base.metadata.create_all(bind=engine)` durante el startup de la aplicación.
- Por tanto, **no debe afirmarse que las migraciones Alembic estén implementadas o verificadas**. La dependencia instalada no constituye un sistema de migraciones.
- La estrategia de migraciones revisadas, upgrade desde cero/versión anterior y promoción de esquema sigue pendiente antes de producción.

## 8. API: límites y controles no observados

En los archivos inspeccionados no se encontró implementación de:

- autenticación OIDC/JWT del backend ni autorización RBAC/ABAC;
- aislamiento multi-tenant o RLS;
- middleware de `X-Correlation-ID`;
- paginación por cursor;
- procesamiento de `Idempotency-Key`;
- endpoints separados de liveness y readiness;
- rate limiting por actor/tenant;
- auditoría append-only resistente a alteración.

La ruta `/api/v1/health` es un único chequeo agregado de dependencias; no equivale a liveness/readiness separadas. La autenticación GitHub OAuth del portal protege el portal documental y no autentica la API FastAPI.

## 9. Infraestructura local

`docker-compose.yml` declara API, PostgreSQL 16, Redis 7 y Qdrant 1.13.2. Los puertos de las dependencias y API están enlazados a localhost. No hay worker, scheduler, dispatcher ni migrator declarados en el Compose inspeccionado.

El Compose es una base de desarrollo local, no una topología productiva endurecida. El backend no debe exponerse públicamente: no tiene autenticación/autorización efectiva ni sandbox.

## 10. Pruebas verificadas y brechas

La suite ejecutada por CI en el PR #9 reportó **11 passed, 1 warning**. Las pruebas actuales cubren creación/listado básico de agentes, duplicados, dependencias completadas antes de READY, transiciones inválidas, registro de eventos en comandos seleccionados, ausencia de evento en transición rechazada, dependencias duplicadas, proyectos, definiciones y memoria textual.

No se observaron pruebas dedicadas para:
1. detección de ciclos directos o indirectos;
2. concurrencia de transiciones en PostgreSQL;
3. rollback atómico cuando falla la escritura del evento;
4. migraciones Alembic;
5. aislamiento tenant/cross-project y autorización;
6. idempotencia concurrente;
7. outbox, dispatcher, retries o recuperación;
8. runtime, sandbox, workers y límites;
9. embeddings, Qdrant retrieval o borrado de derivados;
10. lifecycle y reconciliación de misiones.

No afirmar que esas pruebas existen hasta que estén en el repositorio y pasen en CI.

## 11. Portal y autenticación

El portal Next.js está desplegado en Vercel y utiliza GitHub OAuth con Auth.js y allowlist de logins. Production y Preview tienen configuración OAuth separada. Esta autenticación protege el acceso al portal; no debe confundirse con identidad/autorización de la plataforma backend.

Deployment de portal verificado en Production para el commit inspeccionado: `dpl_3L1f5rcwSEHDjTf4T72huQzLCipF`, estado `READY`. El deployment no ejecuta el backend FastAPI.

## 12. Pendientes que bloquean nuevas fases

Antes de iniciar una fase funcional nueva, mantener la documentación alineada y definir evidencia para, como mínimo:

1. migraciones reales Alembic y estrategia de upgrade;
2. detección de ciclos y plan DAG determinista;
3. lifecycle de misión y relación con tareas;
4. contratos API reales frente a contratos objetivo;
5. identidad, autorización y aislamiento;
6. idempotencia y atomicidad demostrables;
7. outbox/dispatcher si se requiere publicación durable;
8. runtime, workers y sandbox antes de ejecución agentic;
9. pruebas reproducibles y matriz de trazabilidad;
10. estado de producción separado del estado del portal.

## 13. Regla de interpretación

- **Implementado:** el código existe en el commit inspeccionado.
- **Verificado:** el criterio correspondiente pasó en una prueba identificable y reproducible; indicar commit, workflow y entorno.
- **Parcial:** existe una parte, pero no satisface el requisito completo.
- **Planeado:** aparece en arquitectura, requisitos o backlog sin implementación demostrada.
- **No implementado:** no se encontró implementación en el alcance inspeccionado.

La arquitectura objetivo, un manifiesto, una dependencia declarada, un servicio en Compose o un documento no demuestran por sí solos que una capacidad funcione.

## 14. Agent Registry, identidad y asignación — inspección del baseline

Inspección estática de los archivos de API/modelos/schemas/servicios y pruebas del baseline `34130347f910a08b0860b5012a3b7d779b1c56d2`, contrastados con la rama documental actual:

| Área | Evidencia observada | Estado / límite |
|---|---|---|
| Agent identity | `Agent.id` UUID; `name` tiene unique global; role, description, enum `active/inactive/archived`, config JSON y timestamps | CRUD mutable; sin tenant namespace, owner, identidad externa ni lifecycle completo |
| Agent API | POST/list/get/PATCH sobre fila Agent | PATCH muta campos directamente; sin comandos de publish/approve/suspend/revoke/retire ni historial append-only |
| Agent schema | AgentCreate name/role/description/config; AgentUpdate role/description/status/config | Sin manifest schema version, version, digest, capability evidence o policy refs |
| AgentDefinition | key unique, version integer y manifest JSON; create/list; validación solo de name/role/system_prompt | Catálogo declarativo mínimo; no inmutabilidad, digest, schema formal, ownership, aprobación ni conformance |
| Assignment | `create_task` acepta `assigned_agent_id` si Agent existe y status ACTIVE | No valida capabilities, contrato, adapter/runtime, clasificación, región, presupuesto, concurrencia, readiness ni delegación |
| Built-in manifests | YAML bajo `agents/`; test verifica campos obligatorios y `max_iterations > 0` | No demuestra carga runtime, canonicalización, firma, schema validation completa, ejecución o enforcement de permisos |
| Runtime/Registry | No hay Agent Registry, Runtime Manager, Agent Team/handoff ejecutable ni worker/runtime de agentes | No implementado en el baseline inspeccionado |

La ruta de agentes y la ruta de definiciones no forman un Registry unificado: la primera administra identidades operativas mutables; la segunda almacena manifiestos declarativos con validación mínima. No inferir equivalencia entre ambas. Tampoco inferir enforcement de seguridad a partir de campos `permissions` o `capabilities` en YAML/JSON.

**Límite temporal:** esta sección documenta el baseline `main` indicado, no una inspección de implementación nueva ni un test funcional del HEAD documental. Los requisitos FR-AGT-008–015 permanecen `planned`.