# Arquitectura de referencia objetivo de NEXUS AI

**Estado:** diseño objetivo; no implica que todos los componentes estén implementados o desplegados.

## 1. Planos arquitectónicos

- **Control Plane:** identidad, API, Kernel, proyectos, agentes, misiones, tareas, políticas, approvals, eventos y auditoría.
- **Execution Plane:** scheduler, colas, workers, runtime adapters, sandbox, tools y artefactos.
- **Intelligence Plane:** Model Gateway, perfiles, memoria, embeddings, retrieval y evaluación.
- **Transversal:** seguridad, observabilidad, configuración, secretos, cuotas, retención y gobernanza.

El plano de control puede iniciar como monolito modular FastAPI. Separación lógica no obliga a desplegar un microservicio por módulo.

## 2. Diagrama lógico

~~~text
 Web / CLI / SDK / Webhooks / Human operators
                      |
                API Gateway
                      |
             Identity & Sessions
                      |
                Policy Engine
                      |
 +--------------------+---------------------+
 |                CONTROL PLANE             |
 | Kernel | Project | Agent | Mission/Task   |
 | Approval | Audit | Event/Outbox | Quotas |
 +--------------------+---------------------+
                      |
                 PostgreSQL
                      |
            Scheduler / Dispatcher
                      |
 +--------------------+---------------------+
 |                EXECUTION PLANE            |
 | Queue -> Execution Manager -> Worker     |
 |              Runtime Adapter             |
 |             Isolated Sandbox             |
 | Tool Manager / MCP / Artifact Manager    |
 +--------------------+---------------------+
                      |
 +--------------------+---------------------+
 |               INTELLIGENCE PLANE         |
 | Model Gateway -> Hosted / Local Models   |
 | Memory Manager -> PostgreSQL + Qdrant   |
 | Embeddings / Retrieval / Evaluation      |
 +------------------------------------------+

Redis: queues, coordination and ephemeral cache; never canonical state.
Object storage: artifacts and large immutable payloads.
Observability: logs, metrics, traces and audit across all planes.
~~~

## 3. Responsabilidades y fronteras

| Módulo | Responsabilidad | No debe hacer |
|---|---|---|
| API Gateway | HTTP, schemas, rate limits, correlation IDs | Reglas de dominio |
| Identity Adapter | Verificar identidad y sesiones | Sustituir autorización por recurso |
| Kernel | Comandos, invariantes, transiciones y estado canónico | Ejecutar modelos/tools |
| Project Manager | Definición, requisitos, decisiones y versiones | Mutar ejecución fuera del Kernel |
| Agent Manager | Manifiestos, versiones y capabilities | Confiar/activar al registrar |
| Mission/Task Manager | Planes, DAG y dependencias | Reclamar workers directamente |
| Policy Engine | Actor, acción, recurso, contexto y riesgo | Ejecutar la acción |
| Approval Manager | Solicitar y consumir approvals | Aprobar payload distinto |
| Scheduler | Encontrar trabajo elegible | Ser fuente de verdad |
| Execution Manager | Attempts, leases, heartbeat y recuperación | Confiar en output del agente |
| Runtime Adapter | Crear entornos aislados | Exponer host o Docker socket |
| Tool Manager | Validar e invocar tools | Confiar en permisos del agente |
| Model Gateway | Routing, redacción, cuotas y metering | Ignorar privacidad o presupuesto |
| Memory Manager | Ingesta, retrieval, provenance y retención | Conceder permisos |
| Artifact Manager | Metadata, storage, checksums y ACL | Servir sin autorización |
| Event Manager | Outbox, dispatch y deduplicación | Crear estado canónico paralelo |
| Audit Manager | Evidencia append-only | Alterar historial |
| Evaluation Service | Benchmarks y regresión | Publicar versiones sin autorización |

## 4. Flujo de comando y estado

1. API valida formato, autenticación y límites.
2. Identity Adapter entrega identidad verificada.
3. Policy Engine evalúa permiso sobre recurso y contexto.
4. Handler convierte request en comando de dominio.
5. Kernel valida versión esperada, invariantes y transición.
6. PostgreSQL confirma cambio, evento de dominio y outbox en una transacción.
7. Dispatcher publica at-least-once.
8. Consumidores deduplican por event ID y procesan idempotentemente.
9. Auditoría registra decisión y resultado.

No mantener transacciones SQL abiertas durante llamadas a LLM, APIs externas o workers.

## 5. Ejecución durable

Separar Task lógica, Execution concreta, ExecutionAttempt individual y RuntimeInstance temporal. Cada intento conserva worker, lease, timestamps, resultado y error.

Un lease expira; un fencing token creciente impide que un worker antiguo confirme después de perder propiedad. Heartbeat informa salud, no extiende permisos. Cancelar debe terminar el runtime además de marcar intención. Un timeout externo puede dejar un efecto incierto: reconciliar antes de reintentar.

## 6. Persistencia y consistencia

- **PostgreSQL:** fuente canónica para entidades, estados, versiones, policies, approvals, outbox, usage ledger y auditoría.
- **Redis:** colas, coordinación efímera, cache y rate limiting. Reconstruible; nunca almacena estado único.
- **Qdrant:** índice vectorial derivado. Cada punto conserva referencias y scope. ACL y filtros tenant/proyecto antes de retornar contenido.
- **Object storage:** artefactos grandes, archivos y snapshots. PostgreSQL conserva metadata/ACL. URLs firmadas de corta duración o proxy autenticado.

## 7. Eventos y contratos

Envelope de evento: event_id, event_type, schema_version, aggregate_type/id/version, tenant_id, actor, occurred_at, correlation_id, causation_id y payload mínimo. Versionar schemas, tolerar duplicados, mantener compatibilidad de consumidores y no incluir secretos ni documentos completos.

Snapshot de ejecución: project version, mission plan version, agent version, skill versions, tool versions, model profile version, runtime profile, policy version, input hash y límites aplicados.

## 8. Seguridad y límites de confianza

- Modelos, prompts recuperados, documentos, MCP servers y tools son fuentes no confiables.
- Cada tool call se autoriza por actor, agente, tenant, proyecto, acción y recurso.
- Runtime recibe credenciales temporales sólo para operación autorizada.
- Sandbox sin root, sin Docker socket, filesystem limitado, egress bloqueado por defecto y límites de CPU/RAM/disco/tiempo.
- Aislamiento multi-tenant en API, DB, Qdrant, colas, artefactos y logs.
- Secretos por referencia en vault/secret manager; redacción y rotación.
- Approval de alto riesgo vinculado al hash del payload, scope, actor y expiración.
- Auditoría de denegaciones, approvals, llamadas, cambios de policy y efectos externos.

## 9. Topologías de despliegue

| Perfil | Diseño |
|---|---|
| Local MVP objetivo | Docker Compose objetivo: API, worker, PostgreSQL, Redis, Qdrant, migrator y portal opcional. El Compose observado hoy contiene solo API, PostgreSQL, Redis y Qdrant; worker y migrator siguen pendientes. |
| VPS single-node | Contenedores separados, TLS reverse proxy, firewall, backups externos y monitorización |
| Híbrido | Control Plane central; workers y GPU nodes separados; inferencia local/privada |
| Escala futura | Separación por dominio, colas durables, réplicas, object storage y orquestación cuando métricas lo justifiquen |

Un VPS económico puede alojar control plane ligero; no asumir que ejecutará modelos grandes y todos los servicios simultáneamente. Kubernetes no es requisito inicial.

## 10. ADR pendientes antes de elegir tecnología

Motor durable de workflows; object storage y lifecycle; identity provider; motor/lenguaje de policy; tecnología de sandbox; sistema de colas; observabilidad y retención; embeddings/reranking; multi-region/residencia; firma de artefactos y controles supply-chain.
