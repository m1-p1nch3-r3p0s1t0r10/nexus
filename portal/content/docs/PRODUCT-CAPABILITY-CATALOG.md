# Catálogo integral de capacidades de NEXUS AI

**Estado:** especificación objetivo. Una capacidad no se considera implementada por estar descrita aquí. La prioridad es orientativa y debe reflejarse en backlog, requisito, pruebas y release gates.

## 1. Modelo de producto

NEXUS AI combina Project OS, Agent OS y Execution OS. Su ciclo central es: intención → definición → planificación → autorización → ejecución → verificación → aprendizaje → auditoría.

## 2. Organización, identidad y acceso
- Organizaciones, equipos, usuarios, invitaciones, service accounts y membresías.
- Proyectos con roles y permisos propios.
- OIDC/OAuth, sesiones revocables, API keys de servicio con expiración y rotación.
- RBAC más atributos de tenant, proyecto, clasificación, entorno, riesgo y recurso.
- Auditoría de cambios de identidad, permisos y configuración.
- Aislamiento multi-tenant en API, workers, memoria, archivos, eventos y búsqueda.

## 3. Project OS
- Asistente de definición que pregunta y registra decisiones sin inventarlas.
- Objetivos, indicadores, alcance incluido/excluido, restricciones, supuestos, dependencias y riesgos.
- Versiones inmutables, diff, aprobación/publicación y rollback lógico.
- Requisitos, ADR, hitos, presupuesto, documentos, tareas y entregables vinculados.
- Plantillas por tipo de proyecto y perfiles de gobernanza.
- Matriz de trazabilidad requisito → capacidad → tarea → prueba → evidencia.
- Estado de salud, desviación de alcance, presupuesto y fechas.
- Archivo, retención y exportación portable.

## 4. Agent OS
- Registro de agentes con manifiestos versionados e inmutables.
- Roles, capacidades, skills, modelos, tools, permisos, límites y schemas.
- Ciclo draft → validate → review → publish → activate → deprecate → retire.
- Perfiles por entorno/proyecto y compatibilidad de runtime.
- Evaluaciones, datasets, rúbricas y gates de publicación.
- Holdout sellado y splits con owner separado; detección de contaminación, leakage y duplicados.
- Evaluadores calibrados contra referencias humanas, evaluación ciega y análisis de sesgos.
- Promoción con tamaño de muestra/intervalos/segmentos, métricas guardrail y rollback por digest.
- Optimizadores aislados: no acceden al holdout ni pueden cambiar rúbricas, policy, permisos o autoaprobar.
- Skills reutilizables que no conceden permisos.

## 5. Planning OS
- Misiones con lifecycle canónico y planes versionados inmutables; Task instances separadas de definiciones de nodos.
- `MissionPlanVersion` contiene `PlanTaskDefinition` y `PlanDependency`; el DAG se valida completo antes de publicar.
- Detección de ciclos con ciclo testigo, orden topológico determinista y condiciones required/optional/conditional explícitas.
- Tareas humanas, agentic y automáticas con contratos input/output comunes.
- Asignación por capacidad, especialización, disponibilidad, coste, latencia y policy.
- Replanificación con diff/digest, carry-forward seguro de Tasks/outputs y reconciliación de efectos externos.
- Planes versionados y aprobables antes de ejecutar; cierre de misión solo tras aceptación de resultados y reconciliación.

## 6. Execution OS y runtimes
- Scheduler y workers desacoplados de la API.
- Elegibilidad por dependencias aceptadas, identidad/policy, capacidades, approvals, budgets y cuotas.
- Fairness jerárquica por tenant/proyecto, prioridad con aging, admission control y backpressure.
- Detección de ciclos, dependencias imposibles, stalls, lease expiries y starvation.
- Separación Task, Execution y ExecutionAttempt.
- Leases, heartbeat, fencing, cancelación, recuperación y reconciliación.
- Native Runtime de referencia y adaptadores de frameworks/runtimes externos opcionales.
- Workspace efímero, artefactos exportables y límites efectivos.
- Límites CPU, RAM, disco, red, tiempo, iteraciones, tokens, concurrencia y coste.
- Egress y filesystem deny-by-default.
- Reproducibilidad mediante snapshots de proyecto, agente, skills, tools, modelo y configuración.
- Pausa/reanudación solo para runtimes que soporten checkpoints seguros.

## 7. Orquestación y workflows
- Workflows por evento, schedule/cron o solicitud humana.
- Workflows versionados con triggers, condiciones, ramas, retries, timeouts y compensaciones.
- Orquestación jerárquica o colaborativa con límites de delegación.
- Submisiones con presupuesto y permisos explícitos, nunca ampliados implícitamente.
- Human-in-the-loop como nodo de workflow.
- Ejecución durable, recuperación tras reinicio y deduplicación.
- Límites de profundidad, iteraciones y fan-out para evitar loops.

## 8. Model Gateway
- Adaptadores para proveedores hosted y modelos locales.
- Catálogo de modelos: capacidades, contexto, modalidad, latencia y coste.
- Routing por tarea, agente, privacidad, presupuesto y disponibilidad.
- Fallback explícito; no cambiar proveedor silenciosamente si afecta privacidad/coste.
- Perfiles de generación versionados.
- Registro de tokens, coste estimado/real, latencia y errores.
- Cuotas y presupuestos jerárquicos con alertas y parada.
- Redacción y clasificación antes de enviar contexto externo.
- Evaluaciones de calidad y comparación de modelos.
- Recibos de inferencia con procedencia diferenciada: configuración Gateway, métricas medidas y usage/cost reportados/conciliados.
- Identidad exacta de deployment/model revision; aliases mutables resueltos y auditados.
- Conformance de capacidades por adapter/API/model/deployment/modalidad; desconocido no equivale a soportado.
- Fallback gobernado por clasificación, residencia, consentimiento, capacidad y presupuesto; nunca elude denegaciones o límites.
- Ledger append-only con usage estimado/reportado/conciliado, pricing snapshot, streaming y cargos tardíos.

## 9. Tooling, conectores y MCP
- Tool Registry con schemas, versiones, propietario, riesgo, idempotencia y permisos.
- Adaptadores MCP; MCP no reemplaza autorización.
- Conectores opcionales: Git, almacenamiento, correo, calendario, web, bases de datos y mensajería.
- OAuth scopes mínimos y credenciales aisladas por tenant/proyecto.
- Allowlist de destinos, rate limits, timeout y validación de salida.
- Dry-run para escrituras cuando el proveedor lo permita.
- Idempotency keys, reconciliación y compensación.
- Herramientas habilitadas por entorno; ninguna conexión concede acceso global.

## 10. Memory OS y conocimiento
- Tipos de memoria working, episodic, semantic y procedural; scopes independientes organization, project, agent, execution y user.
- Ingesta documental, extracción/OCR opcional, clasificación, hash, versionado y chunking.
- Provenance, autor, fuente, confianza, sensibilidad, fecha y retención.
- Búsqueda textual, semántica e híbrida; ACL antes de retrieval.
- Re-ranking, deduplicación, frescura y evaluación de relevancia.
- Consolidación de episodios como propuestas; aprobación si cambia conocimiento persistente.
- Corrección, expiración, exportación y borrado coordinado en PostgreSQL, Qdrant, Redis y artefactos; tombstone deny-first, legal hold, estados por store, purga online y backup expiry separados.
- Defensa contra prompt injection y contaminación de memoria.

## 11. Data Governance y privacidad
- Inventario de datos, owner, finalidad, clasificación y procedencia.
- Políticas por tipo de dato, tenant, región y proveedor.
- Retención, legal hold, exportación, corrección y borrado de datos derivados.
- Prevención de reintroducción de datos borrados durante restauraciones.
- Minimización y redacción antes de inferencia externa.

## 12. Artefactos y documentos
- Archivos en object storage/volumen controlado; metadata en PostgreSQL.
- Versiones, checksums, MIME detectado, tamaño, clasificación y propietario.
- Análisis de malware en proceso aislado cuando aplique; nunca ejecutar archivos por defecto.
- ACL en lectura, descarga, indexación y enlaces temporales.
- Trazabilidad a ejecución, tarea, agente y fuentes.
- Retención, borrado, exportación y cuotas.

## 13. Human-in-the-loop y approvals
- Bandeja con actor, acción, recurso, riesgo, contexto, diff y expiración.
- Estados pending, approved, rejected, expired, revoked y consumed.
- Approval vinculado a payload/hash exacto, scope y validez temporal.
- Approval no transferible ni reutilizable para payload distinto.
- Separación de funciones para evitar autoaprobación.
- Escalamiento, delegación, notificaciones y timeout explícito.
- Acciones high/critical sujetas a policy y approval.

## 14. Observabilidad, auditoría y operación
- Timeline proyecto → misión → tarea → ejecución → modelo/tool.
- Logs estructurados, métricas, trazas distribuidas y correlation/causation IDs.
- Auditoría append-only de acciones, permisos, decisiones y efectos.
- Cost dashboard por organización/proyecto/agente/modelo/tool.
- Alertas de anomalías, loops, presupuesto, colas, workers, DB y proveedores.
- Runbooks, backups, restore drills, retención y exportación de auditoría.
- Estado operativo/readiness por componente; SLI/SLO aprobados con datos.

## 15. Interfaces y extensibilidad
- Dashboard separado del portal documental.
- UI de proyectos, agentes, misiones, tareas, ejecuciones, memoria, tools y approvals.
- SDK Python/TypeScript y CLI.
- API REST versionada y webhooks firmados.
- Canales conversacionales como interfaces, nunca como autoridad de estado.
- Plugins/adapters con contratos y permisos explícitos.
- Importación/exportación de definiciones versionadas.

## 16. Priorización
| Prioridad | Capacidades | Resultado |
|---|---|---|
| P0 — Control Plane seguro | Proyectos y snapshots; agentes/manifiestos; misión/tarea y DAG acíclico determinista; Kernel; identidad y autorización server-side; tenant isolation; migraciones; modelo canónico Task/Execution/Attempt; idempotencia/reconciliación; auditoría, cuotas y registro transaccional de eventos/outbox | Administrar y validar trabajo con estado canónico, permisos y recuperación básica antes de habilitar ejecución autónoma |
| P1 — Ejecución gobernada | Native Runtime; workers aislados, leases/fencing, sandbox y cancelación; dispatcher/colas y entrega durable desde outbox; Durable Engine Adapter; Tool Gateway/MCP; approvals; Model Gateway y usage ledger; memoria semántica, artefactos y observabilidad | Ejecutar tareas y efectos externos con aislamiento, autorización por invocación, coste medido, trazabilidad y recuperación |
| P2 — Plataforma extensible | Workflows programados, conectores/canales, SDK/CLI, dashboard, evaluaciones avanzadas, marketplace privado, multi-región | Escalar adopción y operación |

## 17. Reglas de aceptación por capacidad

Cada feature debe especificar actor/scope; entrada/salida y schema; estados/transiciones; errores/retries/timeouts; efectos secundarios e idempotencia; datos/provenance/retención; eventos/auditoría; métricas/alertas; pruebas positivas, negativas, concurrencia y recuperación; evidencia vinculada a commit.

## 18. Fuera de alcance explícito
- Autonomía ilimitada y autoaprobación.
- Entrenar modelos fundacionales como responsabilidad del producto.
- Código arbitrario en host o acceso al socket Docker.
- Dependencia obligatoria de proveedor, framework, GPU o nube.
- Exactly-once distribuido garantizado.
- Tratar prompts, memoria recuperada o manifests como controles de seguridad.

## 19. Métricas de valor

Tasa de tareas aceptadas con evidencia; tasa de éxito/recuperación; tiempo a primer resultado verificable; coste por misión completada; ratio de reintentos/efectos duplicados; approvals pendientes/expirados; cobertura de trazabilidad; regresión de agentes/modelos; tiempo de recuperación y restauraciones verificadas. Las metas se fijan después de medir línea base.
## 20. Capacidades propuestas para una plataforma de control y ejecución agentic

Esta ampliación refina las capacidades existentes; no las marca como implementadas.

### P0 — Fundamentos
- Planner DAG determinista: validación, detección de ciclos, orden topológico, restricciones, plan versionado y replanificación controlada.
- Scheduler justo y resiliente: colas jerárquicas tenant/proyecto, cuotas, aging, backpressure, límites de concurrencia, detección de stalls/starvation y recuperación fenced.
- Mission lifecycle: transiciones canónicas derivadas de resultados aceptados y reconciliación de Tasks/Executions; no cierre prematuro.
- Identity & Authorization: identidad humana/de servicio, tenant/project scope, RBAC + atributos, denegación por defecto y enforcement server-side.
- Execution domain: Task, Execution y Attempt separados, snapshots inmutables y aceptación por Kernel.
- Idempotency & Recovery: reserva atómica, hash de payload, deduplicación, reconciliación de efectos inciertos y outbox si se requiere publicación durable.
- Database lifecycle: migraciones revisadas, upgrade, compatibilidad y rollback/restore.

### P1 — Ejecución gobernada
- Worker Pool: claim, lease, heartbeat, fencing, cancelación, límites y backpressure.
- Sandbox: aislamiento real de proceso, filesystem, red, CPU, RAM, disco y tiempo; sin privilegios del host.
- Durable Engine Adapter: interfaz neutral para motor seleccionado mediante ADR y benchmark.
- Tool Gateway + MCP: autorización por invocación, schemas, credenciales efímeras, rate limits, idempotencia y audit.
- Model Gateway: perfiles, routing permitido, privacidad, budgets, usage ledger y conciliación.
- Approval Manager: aprobaciones puntuales ligadas a payload, destino, scopes y policy version.
- OpenTelemetry y audit correlacionados de extremo a extremo.

### P2 — Inteligencia y experiencia
- Memory OS con ACL, provenance, clasificación, retención, borrado y retrieval reconstruible.
- Agent Teams y delegación acotada, con handoffs auditables y sin permisos heredados implícitamente.
- Evaluation Studio: datasets versionados, pruebas adversariales, regresión y promoción controlada.
- Mission/Workflow Studio, Execution Explorer, Agent Studio, Approval Inbox y Cost Console sobre APIs gobernadas.
- SDK/CLI, webhooks firmados y catálogo privado de extensiones con revisión de supply chain.

## 21. Reglas de priorización reforzadas
No invertir primero en editor visual, marketplace público, multiagente universal ni self-healing autónomo. Primero demostrar seguridad, durabilidad, aislamiento, reproducibilidad, coste controlado y recuperación. Una interfaz solo expone operaciones con contrato, autorización, auditoría y criterios de aceptación.

## 22. Composición opcional de motores de inferencia

- Inference Compositor Adapter detrás del Model Gateway para coordinar motores locales/remotos sin transferir autoridad.
- Discovery de capacidades por motor, modelo, versión, formato y hardware; distinguir proxy, inferencia gestionada y optimizaciones verificadas.
- Routing sujeto a identidad, clasificación, región, perfil y presupuesto de NEXUS.
- Transferencia de estado y decodificación especulativa solo tras conformidad y paridad por combinación.
- Fallback explícito, auditoría y ruta directa alternativa; el compositor debe poder retirarse sin migrar el dominio.
- NeuralSplice es candidato de evaluación, no tecnología adoptada ni capacidad implementada.


## 23. Contratos de identidad y delegación

La capacidad Identity & Authorization incluye principals humanos, de servicio, agente y delegados; issuer+subject; audience por servicio; lifecycle de memberships y credenciales; contexto server-side; RBAC + ABAC; ownership por recurso; delegación con privilegio limitado; revocación y revalidación en procesos asíncronos.

**Criterio de aceptación:** pruebas negativas de token, audience, issuer, tenant spoofing, IDOR/BOLA, service credential revocada, escalamiento por delegación, contexto expirado y revocación entre enqueue/consume. La autenticación OAuth del portal documental es un dominio separado y no satisface la identidad del API de plataforma.


## 24. Memory OS — aislamiento, provenance y borrado

La capacidad Memory OS debe separar `memory_type` de `scope_type`, aplicar tenant/scope/ACL antes de retrieval, revalidar permisos antes de prompt assembly, mantener lineage de fuente y derivados, heredar clasificación/retención a embeddings y caches, y ejecutar tombstone deny-first con purga idempotente y reconciliación. Outbox se confirma con el registro canónico; embeddings e indexación ocurren post-commit. Las versiones superseded/tombstoned no se sirven durante reindex. Los índices vectoriales son reconstruibles y no tienen autoridad de permisos. Legal hold, purga online y backup expiry tienen estados distintos; backup/restore y reindex respetan ledger de borrados para impedir resurrección.

Gates: FR-MEM-005–008 son P0 para cualquier memoria multi-tenant/remota; FR-MEM-009–010 habilitan capacidades P1 solo después de los controles base. Aceptación exige pruebas cross-tenant en Qdrant/Redis y contexto final, revocación entre retrieval y uso, store outage durante borrado, export limitado, y restore desde backup anterior al tombstone. La memoria semántica sigue siendo planned y no se habilita por disponer de Qdrant en Compose.

## 25. Tool & MCP Trust Boundary

La capacidad Tool Gateway + MCP incorpora identidad separada de cliente, servidor MCP, actor humano, workload y principal efectivo; manifiestos versionados con digest; schemas fijados; permisos por invocación; credenciales efímeras; egress control; clasificación/provenance; sandbox; auditoría y kill switch.

**Criterio de aceptación:** no ejecutar servidores/tools en estado unverified; no aceptar cambios de manifest/schema sin nueva revisión; no permitir SSRF/DNS rebinding/redirect a destinos privados; no reenviar credenciales humanas; no permitir que outputs alteren policy o provoquen escalamiento; bloquear egress no aprobado; revocar servidor/adapter y credenciales sin perder auditoría. Pruebas deben ejecutarse con componentes reales seleccionados, no solo mocks.

FR-TOL-008–012 y FR-SEC-013 son planned. MCP no es un mecanismo de autorización y el baseline no incluye Tool Gateway, egress proxy, sandbox ni verificación de firmas.

## Agent Registry y gobierno de versiones
- Identidades lógicas namespaced con ownership y aislamiento tenant.
- Manifiestos inmutables con canonicalización, digest y closure de referencias ejecutables.
- Lifecycle autorizado de draft/validated/reviewed/approved/published/active/suspended/revoked/deprecated/retired.
- Capability claims, conformance, eligibility y authorization como decisiones separadas.
- Asignación reproducible por Kernel con razones, snapshots y RuntimeBinding fijado.
- Agent Teams y handoffs auditables sin herencia de grants ni memoria privada.
- Upgrade, canary, rollback y revocación sin mutar ejecuciones en curso.
- Readiness/capacity con provenance y freshness; no equivale a autorización.