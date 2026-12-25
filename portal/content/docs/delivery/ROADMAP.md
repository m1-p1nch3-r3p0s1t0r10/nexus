# Roadmap de entrega — NEXUS AI

**Tipo:** secuencia de implementación objetivo. **Fuente de estado:** [Implementation Status](../implementation/IMPLEMENTATION-STATUS.md).  
Los sprints son unidades de entrega y pueden dividirse en PRs pequeños. Ninguna tecnología opcional constituye una dependencia obligatoria salvo ADR aceptada.

## Principios de planificación

- Priorizar un monolito modular y límites claros antes de distribuir servicios.
- Entregar primero contratos, persistencia, autoridad del Kernel y pruebas.
- Construir un Native Runtime de referencia neutral a frameworks; integrar runtimes externos solo mediante adaptadores conformes y cuando exista caso de uso.
- Tratar seguridad, privacidad, observabilidad, documentación y pruebas como trabajo transversal.
- No promover una capacidad por estar en Compose, manifiesto o documentación: requiere evidencia.

## Secuencia de doce sprints

| Sprint | Resultado | Entregables principales | Gate de salida |
|---|---|---|---|
| S01 Foundation | Base reproducible y segura del Control Plane | API, configuración, DB/migraciones, health/CI, Kernel, contratos base, identidad de backend, autorización server-side y límites de tenant | Arranque limpio; pruebas de dominio, identidad, denegación por defecto y aislamiento; sin exposición remota si falla cualquier gate |
| S02 Project OS | Definición versionada de proyectos | snapshots, requisitos, riesgos, decisiones, ownership y validación | Versiones inmutables y trazabilidad |
| S03 Agent Registry | Catálogo gobernado | manifiestos, schemas, capabilities, skills, perfiles y lifecycle | Validación, versionado y publicación controlada |
| S04 Planning OS | Planes ejecutables verificables | misiones, tareas, DAG, dependencias, asignación y aceptación | Ciclos rechazados y plan versionado |
| S05 Memory & Data Governance | Memoria segura y datos gobernados | store canónico, provenance, clasificación, retención, búsqueda textual y adapter vectorial | ACL, borrado y fallo de índice probados |
| S06 Native Runtime & Workers | Primera ejecución aislada | schemas runtime versionados, Native Runtime, worker, lease, heartbeat, cancelación, validación de resultados y sandbox | Conformidad, aislamiento y límites demostrados |
| S07 Durable Orchestration | Ejecución recuperable | scheduler, outbox, cola/dispatcher, fencing, retries, reconciliación y workflows | Caídas/reintentos no duplican efectos |
| S08 Model Gateway | Inferencia gobernada | interfaz de proveedor, adaptadores local/hosted, routing, privacidad, cuotas y metering | Proveedor sustituible y coste medido |
| S09 Tools & Governance | Acciones autorizadas | Tool Registry, adaptadores MCP opcionales, Policy Engine, approvals y auditoría | Deny-by-default y pruebas negativas |
| S10 Observability & Evaluation | Calidad y operación medibles | logs, métricas, trazas, datasets, evaluaciones y alertas | Evidencia de regresión y diagnóstico end-to-end |
| S11 Experience & Developer Platform | Interfaces de operación | dashboard, SDK, CLI, webhooks y documentación API | Flujos completos con autorización |
| S12 Production Readiness | Release controlado | threat review, hardening, backups/restore, carga, runbooks, remediación gobernada, gates y rollback | Gates aplicables aprobados y restore probado |

## Dependencias

S01 precede a los demás y debe entregar identidad de servicio, autorización server-side, límites de tenant, auditoría mínima y cuotas base antes de exponer APIs o permitir ejecución remota. S02 y S03 pueden avanzar en paralelo tras los contratos base. S04 requiere proyectos y agentes declarativos. S05 define los límites de datos antes de retrieval. S06 requiere contratos de agente y tareas; primero entrega el modelo canónico Task/Execution/Attempt y snapshots P0 sin workers, y solo después los componentes P1 de runtime aislado. S07 depende de contratos de ejecución y eventos; el outbox/dispatcher durable no se presume por tener eventos transaccionales. S08 puede desarrollarse en paralelo con S06, pero debe aportar provenance efectiva y enforcement de budgets de inferencia antes de habilitar llamadas de modelo. S09 integra Tool Registry/Gateway, schemas y riesgo de herramientas, autorización por invocación y approvals. La política base y el deny-by-default se establecen en S01; ninguna tool con efectos externos se habilita antes del enforcement centralizado de S09. S10 es transversal; S11 consume APIs estables; S12 verifica el conjunto.

## Frameworks y motores opcionales

No se selecciona ni se exige LangGraph, LangChain, Temporal, LiteLLM, OPA ni otro producto por este roadmap. Se podrán evaluar como adaptadores o componentes opcionales mediante ADR, con criterios de coste, seguridad, operación, compatibilidad y salida. La implementación de referencia comienza sin framework externo.

## Evolución posterior

Después del primer ciclo, la evolución puede incluir workflows programados avanzados, marketplace privado, canales, nodos distribuidos, multi-región, facturación, políticas de residencia, evaluación continua y catálogo de extensiones. Cada iniciativa requiere requisito, owner, análisis de riesgos, decisión técnica y capacidad operativa demostrada.

## Gestión del roadmap

El backlog detallado es el [Sprint Backlog](../implementation/SPRINT-BACKLOG.md). Los cambios de prioridad requieren registrar motivo, dependencias, impacto y aprobación del product owner. Las fechas se fijan solo cuando capacidad y disponibilidad del equipo sean conocidas.
## Criterios de priorización y puertas de capacidad

La secuencia de doce sprints se mantiene. La propuesta no añade un ciclo paralelo ni adelanta interfaces visuales sobre las garantías del runtime.

| Orden | Capacidad | Dependencias | Criterio para habilitar |
|---|---|---|---|
| P0 | Migraciones, identidad, autorización, tenant isolation, DAG determinista, modelo canónico Task/Execution/Attempt con snapshots, idempotencia y eventos/outbox | DB y Kernel | Pruebas de upgrade, autorización negativa, ciclos, modelo de dominio, concurrencia y atomicidad |
| P1 | Workers, leases/fencing, sandbox, cancelación y reconciliación | Modelo canónico P0 y contratos runtime | Conformance, aislamiento y failure tests |
| P1 | Durable Engine Adapter y motor seleccionado | Contratos + ADR-009 | Benchmark, threat review, recovery y salida probada |
| P1 | Tool Gateway, MCP, approvals y Model Gateway | Identidad, policy, runtime | Autorización por llamada, aprobación ligada a payload y budgets |
| P1 | OpenTelemetry, evaluación, usage ledger y audit | Ejecución trazable | Correlación, redacción y regresión |
| P2 | Agent Studio, Workflow Studio, Execution Explorer y consolas | APIs estables y permisos | Operaciones gobernadas; portal documental separado |
| P2 | Marketplace privado y extensiones distribuidas | Supply chain, sandbox y lifecycle | Procedencia, revocación y revisión de seguridad |

### Puerta de entrada a UI visual
No iniciar un editor visual completo hasta que exista modelo versionado de workflow, validación DAG determinista, APIs estables, permisos por recurso y representación de errores/recovery. Antes, priorizar formularios estructurados, API y CLI.

### Métricas de decisión
Medir éxito por misión, recuperación, duplicación de efectos, tiempo de recuperación, coste por resultado aceptado, latencia p50/p95, utilización de workers, denegaciones, approvals expiradas, regresiones y carga operativa. Establecer metas numéricas solo tras obtener línea base.
