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
 | Model Gateway -> Provider Adapter -> Hosted / Local / Compositor opcional |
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
| Model Gateway | Routing, redacción, cuotas, metering y selección de Provider/Inference Adapter | Ignorar privacidad, presupuesto o control de destino |\n| Inference Compositor Adapter | Traducir contratos NEXUS a un compositor de inferencia opcional y exponer capacidades verificadas | Decidir permisos, ejecutar tools, poseer estado canónico o declarar aceleración sin evidencia |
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
## 11. Evolución propuesta: orquestación y experiencia sin romper los planos

Esta ampliación conserva la separación lógica de Control Plane, Execution Plane e Intelligence Plane.

### 11.1 Orchestration capabilities dentro del Execution Plane
La orquestación durable es una capacidad lógica del Execution Plane, coordinada por el Control Plane:
- Workflow Definition Registry: definiciones y versiones inmutables.
- Planner: valida DAG, dependencias, ciclos, orden topológico y restricciones.
- Scheduler/Dispatcher: entrega trabajo elegible sin ser autoridad de estado.
- Durable Engine Adapter: traduce contratos NEXUS a un motor durable seleccionado.
- Reconciler: compara estado canónico con ejecuciones, leases y efectos externos.
- Retry/Recovery Manager: aplica políticas por clase de error y efecto secundario.
- Signal/Timer Manager: espera eventos, callbacks, vencimientos y approvals.
- Concurrency/Rate Controller: límites por organización, proyecto, misión, agente, modelo y herramienta.

El motor externo puede conservar historial técnico; PostgreSQL/NEXUS conserva el estado de negocio canónico. El estado del motor no concede permisos ni acepta resultados por sí mismo.

### 11.2 Experience & Operations como superficie transversal
La experiencia operativa no es un cuarto plano de confianza ni una autoridad paralela. Es una superficie cliente sobre APIs gobernadas:
- Mission/Workflow Studio para definir y validar planes.
- Execution Explorer para inspeccionar eventos, intentos, logs y artefactos autorizados.
- Agent Studio para manifiestos, versiones, perfiles y evaluaciones.
- Approval Inbox para decisiones ligadas a operaciones inmutables.
- Cost & Usage Console para presupuestos, consumo y límites.
- Policy/Audit Console para revisar decisiones, denegaciones y evidencia.
- SDK, CLI, API y webhooks para automatización externa.

El portal documental actual no es ninguna de estas consolas ni un dashboard operativo.

### 11.3 Límites de autoridad y propiedad
| Capacidad | Autoridad / propietario | Regla |
|---|---|---|
| Estado de negocio, identidad y permisos | NEXUS Control Plane + PostgreSQL | Fuente canónica |
| Plan validado y versión de misión | NEXUS Planner/Kernel | Inmutable por ejecución |
| Historial técnico de workflow | Motor durable mediante adapter | No sustituye estado de negocio |
| Proceso y razonamiento | Runtime/framework adapter | No muta estado global |
| Modelos e inferencia | Model Gateway | Autorización, metering y presupuesto en NEXUS |
| Herramientas y MCP | Tool Gateway | Autorizar cada invocación |
| Memoria original y provenance | Memory Manager + PostgreSQL | Índices vectoriales derivados |
| Checkpoints | Runtime/artifact store gobernado | Versionados, cifrados, ACL y TTL |
| Aprobaciones y auditoría | NEXUS | No delegar a framework ni motor |

### 11.4 Evaluación de motores
No construir un motor general desde cero como primera opción. Ejecutar benchmark de Temporal, Restate, Inngest y Hatchet frente a un baseline nativo mínimo. Evaluar recuperación, señales/timers, retries, cancelación, versionado, deduplicación, efectos inciertos, observabilidad, operación, coste, licencia, residencia y salida. La integración elegida debe ser sustituible mediante Durable Engine Adapter. El motor no puede almacenar la única copia de permisos, approvals, presupuestos o estado aceptado. Decisión pendiente de ADR-009.

### 11.5 Despliegue y modularidad
Mantener monolito modular para API/Kernel inicialmente. Separar workers y runtimes por aislamiento y ciclo de vida. Evitar microservicios prematuros y Kubernetes en el MVP. Extraer servicios solo con evidencia de capacidad, seguridad, disponibilidad o escalado.

### 11.6 Reglas de no adopción
- No hacer obligatorio CrewAI, LangGraph, AutoGen, OpenAI Agents SDK ni otro framework.
- No equiparar workflow automation con ejecución agentic segura.
- No usar el LLM como scheduler, árbitro de permisos o fuente de estado.
- No habilitar self-healing con permisos de escritura autónomos.
- No habilitar marketplace público antes de sandbox, supply-chain review, procedencia y revocación.
- No prometer exactly-once distribuido; diseñar efectos idempotentes y reconciliables.

## 12. Composición de inferencia opcional

El Intelligence Plane puede incorporar un *Inference Compositor Adapter* detrás del Model Gateway. [NeuralSplice](https://github.com/joshuaswarren/neuralsplice) es un candidato de referencia para evaluación, no una dependencia adoptada. El componente externo coordina motores de inferencia; NEXUS conserva la política de selección, el presupuesto, la autorización, la trazabilidad y la relación con la ejecución.

### 12.1 Frontera de integración

```text
Agent Runtime
    |
NEXUS Model Gateway
    |-- identity / tenant / project / purpose / classification
    |-- model profile / region / budget / audit / usage
    |
Inference Provider Adapter
    |-- direct provider endpoint
    |-- local engine endpoint
    |-- optional inference compositor
            |-- approved inference engines
            |-- approved hardware routes
```

El agente nunca se conecta directamente al compositor ni selecciona su endpoint. El Model Gateway emite una solicitud acotada y conserva el registro de proveedor, modelo, perfil, destino lógico, versión del adapter, consumo y resultado.

### 12.2 Propiedad y límites
- NEXUS es dueño de identidad, permisos, presupuesto, estado de negocio, snapshots y auditoría.
- El compositor es responsable únicamente de planificar y ejecutar inferencia entre motores que NEXUS le haya permitido utilizar.
- El estado interno del motor, la caché de atención y los checkpoints técnicos no sustituyen el estado canónico ni la memoria de NEXUS.
- La integración debe poder apagarse y sustituirse por un Provider Adapter directo sin migrar el dominio.
- Los protocolos externos, incluido [OECP-1](https://github.com/joshuaswarren/neuralsplice/blob/main/docs/standard/SPEC.md), se encapsulan en el adapter. No se exponen tipos externos a Kernel, Agent Manager ni contratos públicos de dominio.

### 12.3 Habilitación gradual
1. **Discovery only:** inventariar motores y capacidades; sin enrutar tráfico real.
2. **Shadow/benchmark:** comparar rutas en datos de prueba no sensibles; sin cambiar la respuesta del usuario.
3. **Canary controlado:** habilitar por proyecto, modelo, versión y entorno con límites y rollback.
4. **Enabled:** solo tras conformidad, revisión de seguridad, paridad y rendimiento demostrados.

La ruta debe fallar cerrada ante incompatibilidad de tokenizer, estado, modelo, protocolo, destino o presupuesto. El proxy simple puede ser útil como compatibilidad, pero nunca debe contabilizarse como aceleración.

### 12.4 Compatibilidad y evidencia
La matriz de compatibilidad debe distinguir endpoint compatible, adapter implementado, función experimental y ruta medida. Un adapter existente no implica split funcional ni mejora de rendimiento. Cada claim de optimización requiere recibos reproducibles con commit, versiones, modelo y cuantización, hardware, contexto, dataset/prompts, concurrencia, temperatura, warm/cold state, latencia de primer token, tokens/s, memoria y comparación pareada. Cuando se exige exactitud, comparar IDs de tokens y no solo texto.

### 12.5 Alcance de plataforma
NeuralSplice documenta una ruta de instalación para Windows 11 y declara verificación en RTX 4070 Ti; esto no sustituye una prueba en cada GPU, driver, versión de Windows y modelo objetivo. Su Neural Conductor se documenta como específico de Apple Neural Engine. NEXUS no debe anunciar soporte de una capacidad por inferirlo de la compatibilidad general del repositorio. Véanse [compatibilidad de motores](https://github.com/joshuaswarren/neuralsplice/blob/main/docs/engine-compatibility.md), [benchmarks](https://github.com/joshuaswarren/neuralsplice/blob/main/docs/BENCHMARKS.md) y [quickstart](https://github.com/joshuaswarren/neuralsplice/blob/main/docs/quickstart.md).
