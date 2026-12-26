# Requisitos del producto

**Estado:** requisitos objetivo; el estado real se controla en Implementation Status. Prioridades: P0 = control plane/MVP seguro; P1 = ejecución gobernada; P2 = expansión. Todo requisito inicia `planned` hasta que exista evidencia.

## 1. Proyectos
- FR-PRJ-001 P0: crear, consultar, actualizar y archivar proyectos.
- FR-PRJ-002 P0: definir objetivo, contexto, alcance, restricciones y éxito.
- FR-PRJ-003 P0: versionar definición y publicar snapshots inmutables.
- FR-PRJ-004 P0: asociar misiones, artefactos, decisiones y memoria.
- FR-PRJ-005 P1: ownership, membresías, diff y aprobación de versiones.

## 2. Agentes
- FR-AGT-001 P0: registrar manifiestos declarativos.
- FR-AGT-002 P0: versionar prompts, modelo, capacidades, tools y límites.
- FR-AGT-003 P0: declarar capacidades y tipos de tarea.
- FR-AGT-004 P0: permisos explícitos con denegación por defecto.
- FR-AGT-005 P1: publicar, activar, deshabilitar y retirar versiones.
- FR-AGT-006 P1: evaluar versiones con datasets y rúbricas fijadas.
- FR-AGT-007 P0: negociar capacidades del runtime sin dependencia obligatoria de framework.
- FR-AGT-008 P0: mantener identidad lógica de agente namespaced por tenant/owner, con ownership y referencias no reutilizables.
- FR-AGT-009 P0: publicar versiones inmutables de manifiestos con canonicalización, digest y closure de referencias ejecutables.
- FR-AGT-010 P0: separar capability claims, conformance, eligibility y authorization; validar la combinación exacta agente/runtime/adapter/contrato.
- FR-AGT-011 P0: asignar agentes mediante intersección de requisitos, capacidades conformes, policy, clasificación, región, presupuesto y disponibilidad; registrar decisión y razones.
- FR-AGT-012 P1: gobernar lifecycle de identidad y versión, suspensión, revocación, deprecación, retiro y aprobación mediante comandos autorizados y auditados.
- FR-AGT-013 P1: soportar upgrades, canary y rollback sin mutar snapshots ni reasignar silenciosamente ejecuciones en curso.
- FR-AGT-014 P1: componer Agent Teams y handoffs auditables sin herencia automática de grants, memoria ni credenciales.
- FR-AGT-015 P1: observar readiness/capacity con provenance y freshness, separadas del estado administrativo y de autorización.

## 3. Misiones y tareas
- FR-TSK-001 P0: crear misiones ligadas a proyecto y versión.
- FR-TSK-002 P0: descomponer misión en tareas.
- FR-TSK-003 P0: modelar dependencias dirigidas.
- FR-TSK-004 P0: detectar ciclos en DAG.
- FR-TSK-005 P0: asignar a actor compatible y autorizado.
- FR-TSK-006 P0: validar transiciones en Kernel.
- FR-TSK-007 P0: registrar intentos, resultados, errores y artefactos.
- FR-TSK-008 P1: reintentos, cancelación cooperativa y approvals.
- FR-TSK-009 P1: replanificación versionada con auditoría y presupuesto.

## 4. Ejecución y runtimes
- FR-EXE-001 P0: ejecución referencia tarea y versión de agente.
- FR-EXE-002 P0: registrar provenance efectiva de proveedor/modelo/parámetros por inferencia mediante Model Gateway; separar configuración observada por NEXUS, métricas medidas por Gateway y usage/cost reportados por proveedor; fijar deployment/model revision o declarar limitación de alias mutable.
- FR-EXE-003 P0: imponer límites de tokens, tiempo, coste e iteraciones.
- FR-EXE-004 P0: publicar eventos de ciclo de vida.
- FR-EXE-005 P1: ejecutar Native Runtime de referencia bajo contrato versionado.
- FR-EXE-006 P1: soportar adaptadores externos solo tras conformidad y security review.
- FR-EXE-007 P1: leases, fencing, cancelación coordinada por agregado (Task/Execution), reconciliación de efectos externos y recuperación; la cancelación de Task orquesta comandos idempotentes por Execution y no presupone atomicidad distribuida.
- FR-EXE-008 P1: aislamiento de filesystem, red, privilegios y recursos.

### Interpretación de requisitos P0 de ejecución

P0 no significa que toda capacidad de ejecución se entregue en S01. FR-EXE-001 define el registro canónico de Execution y sus snapshots en S06, sin ejecutar trabajo. FR-EXE-002 exige provenance efectiva de proveedor/modelo mediante Model Gateway en S08. FR-EXE-003 exige que cuotas base existan desde S01 y que los límites de runtime e inferencia se apliquen antes de habilitar workers o llamadas de modelo (S06/S08). FR-EXE-004 exige eventos de ciclo de vida en S06 y distingue esos eventos del outbox/dispatch durable de S07. Los workers, sandbox y ejecución real son P1: no se habilitan hasta que todos los controles P0 aplicables estén implementados y verificados.

## 5. Herramientas e integraciones
- FR-TOL-001 P0: tools con schemas de entrada/salida.
- FR-TOL-002 P0: riesgo y permisos por herramienta.
- FR-TOL-003 P0: autorizar antes de ejecutar y en cada invocación.
- FR-TOL-004 P1: adaptador MCP opcional.
- FR-TOL-005 P1: conectores con credenciales por referencia, scopes mínimos y revocación.
- FR-TOL-006 P1: idempotencia y reconciliación de efectos externos.

## 6. Memoria y gobierno
- FR-MEM-001 P0: memoria de proyecto y ejecución con tipos `working`, `episodic`, `semantic` y `procedural`, independientes del scope/ownership.
- FR-MEM-002 P0: fuente, tipo, confianza, alcance y fecha; `scope_type` explícito (`organization`, `project`, `agent`, `execution`, `user`) y separado de `memory_type`.
- FR-MEM-003 P0: distinguir hechos, decisiones, hipótesis y datos temporales mediante categorías semánticas, sin confundirlas con scopes o stores.
- FR-MEM-004 P1: recuperación semántica Qdrant como índice derivado.
- FR-GOV-001 P0: auditoría de acciones relevantes.
- FR-GOV-002 P0: denegar por defecto.
- FR-GOV-003 P0: cuotas por proyecto/misión/agente/ejecución.
- FR-GOV-004 P1: aprobación humana de acciones sensibles.
- FR-GOV-005 P1: clasificación, retención, exportación y borrado coordinado.
- FR-GOV-006 P0: aislamiento de tenant demostrado en todos los planos antes de habilitar ejecución o acceso multi-tenant remoto.

## 7. Calidad, experiencia y operación
- FR-QLT-001 P1: datasets de evaluación versionados y reproducibles.
- FR-QLT-002 P1: gates de publicación por seguridad, calidad, coste y regresión.
- FR-QLT-003 P1: holdout sellado, splits versionados, prevención de contaminación/leakage y evidencia estadística por segmento antes de promover modelos/prompts/agentes.
- FR-QLT-004 P1: integridad/calibración de evaluadores; jueces LLM no son autoridad única y no pueden alterar rúbricas, policy, datasets ni autoaprobar.
- FR-QLT-005 P1: reproducibilidad de experimentos y rollback por digest de prompt/model/adapter/dataset/evaluator; shadow/canary aislados de efectos externos.
- FR-OBS-001 P1: correlación de proyecto/misión/tarea/ejecución/model/tool.
- FR-OPS-001 P1: backups, restore drills y reconciliación.
- FR-OPS-002 P1: métricas de capacidad, presupuesto, latencia y coste.
- FR-UX-001 P1: dashboard operativo separado del portal documental.
- FR-DEV-001 P2: SDK y CLI que consumen APIs públicas sin acceso directo a stores.

## 8. Requisitos no funcionales

- NFR-SEC: secretos fuera de prompts/logs; autenticación, autorización y sandbox antes de exposición remota.
- NFR-REL: operaciones críticas idempotentes; persistir antes de aceptar trabajo.
- NFR-MOD: frameworks y proveedores reemplazables.
- NFR-OBS: ejecución rastreable por correlation_id.
- NFR-TEST: reglas de dominio cubiertas por pruebas.
- NFR-PORT: desarrollo reproducible mediante Compose.
- Catálogo detallado: [Non-functional Requirements](requirements/NONFUNCTIONAL-REQUIREMENTS.md).

## 9. Criterio de cierre de misión

Todas las tareas obligatorias completadas; criterios validados; artefactos accesibles; approvals resueltos; sin errores bloqueantes; resultado final, evidencia, coste y evento de cierre persistidos. La finalización reportada por un agente no equivale a aceptación de negocio.

## 10. Capacidades de asistente extensible

- CAP-001 P1: múltiples proveedores/modelos mediante Model Gateway.
- CAP-002 P1: perfiles de modelo por agente/tarea con límites y medición.
- CAP-003 P1: ingesta documental con versionado, permisos y provenance.
- CAP-004 P1: búsqueda semántica sobre memorias/documentos autorizados.
- CAP-005 P1: catálogo versionado de tools, conectores y skills.
- CAP-006 P2: canales de mensajería desacoplados del Kernel.
- CAP-007 P1: workflows programados y disparados por eventos.
- CAP-008 P1: métricas de uso, coste, latencia, errores y trazabilidad.
- CAP-009 P0: autorización server-side por actor, tenant, proyecto, recurso y operación en cada invocación; denegación por defecto.
- CAP-010 P1: plantillas y comandos reutilizables sin permisos implícitos.
- CAP-011 P1: clasificación, retención y borrado verificable.
- CAP-012 P1: evaluación y promoción controlada de agentes.
- CAP-013 P1: sandbox de ejecución con aislamiento efectivo de proceso, filesystem, red y recursos.
- CAP-014 P1: approvals para acciones sensibles, ligados a payload, destino, scopes, expiración y versión de policy.

La fuente de capacidades de referencia está en `reference/HERMES-INSPIRED-ASSISTANT-CAPABILITIES.md`. Son propuestas a priorizar, no dependencias ni compromisos de release automáticos.
## 11. Requisitos de orquestación, ejecución durable y gobierno

Todos los requisitos de esta sección comienzan en planned. Su inclusión no acredita implementación.

### Planning & orchestration
- FR-PLN-001 P0: producir un orden topológico determinista para DAG ya validados sin alterar la definición versionada.
- FR-PLN-002 P0: publicar versiones inmutables de plan; cada ejecución conserva plan y snapshots.
- FR-PLN-003 P1: replanificación controlada como nueva versión inmutable, con diff, motivo, autorización, digest semántico y reglas verificables de carry-forward/reuse de Tasks y outputs; no mutar snapshots ni duplicar efectos externos inciertos.
- FR-PLN-004 P0: separar `MissionPlanVersion`, `PlanTaskDefinition` y `PlanDependency` inmutables de las instancias operativas `Task`; cada Task referencia plan/node key y conserva su propio lifecycle.
- FR-PLN-005 P0: gobernar lifecycle de Mission en Kernel; cierre completed/failed/cancelled exige reconciliar nodos requeridos, Tasks, Executions y efectos externos.
- FR-SCH-001 P1: despachar solo Tasks elegibles mediante fairness jerárquica tenant/proyecto, cuotas, prioridad con aging, límites de concurrencia y backpressure.
- FR-SCH-002 P1: detectar y clasificar ciclos, dependencias imposibles, stalls operativos y starvation; no alterar DAG ni reasignar efectos inciertos para forzar progreso.
- FR-ORC-001 P1: integrar motor durable mediante adapter versionado sin filtrar tipos del motor al dominio.
- FR-ORC-002 P1: señales, timers, cancelación, recuperación y retries acotados.
- FR-ORC-003 P1: reconciliar estado canónico NEXUS con estado técnico y efectos externos.

### Execution & reliability
- FR-EXE-009 P0: separar Task, Execution y ExecutionAttempt como entidades con identidad y ciclo de vida diferenciados; es el modelo canónico mínimo previo a workers y ejecución aislada.
- FR-EXE-010 P1: validar resultados estructurados, schemas, artefactos, checksums, ACL y criterios antes de aceptar cierre.

### Governance & cost
- FR-POL-001 P0: autorización por actor, tenant, proyecto, acción, recurso y contexto.
- FR-APR-001 P1: approvals ligadas a payload hash, destino, scopes, expiración y policy version.
- FR-COST-001 P1: presupuesto jerárquico con reserva, metering y conciliación.
- FR-MDL-001 P1: catálogo de deployments y perfiles versionados; capabilities verificadas por combinación exacta de adapter/API/modelo/modalidad, no aceptadas como declaraciones sin conformance.
- FR-MDL-002 P1: routing/fallback explícito, auditable y compatible con clasificación, residencia, retención, consentimiento, capacidades y presupuesto; sin fallback para eludir policy o límites.
- FR-MDL-003 P1: recibos de inferencia y ledger append-only que distingan uso estimado, reportado y conciliado; streaming, cancelación, timeout, retries, cargos tardíos y pricing snapshot.
- FR-MDL-004 P1: reserva/concilación presupuestaria fail-closed, idempotente y protegida contra doble cargo, doble contabilización y liberación prematura tras outcome incierto.
- FR-TOL-007 P1: centralizar en Tool Gateway la validación y el enforcement de cada tool/MCP invocation; la autorización por invocación es una obligación P0 y ninguna herramienta con efectos externos se habilita antes de disponer de ese enforcement.
- FR-AUTO-001 P2: self-healing detecta/propone/simula por defecto; cambios requieren aprobación y enforcement.

### Developer & operator experience
- FR-EXP-001 P2: Execution Explorer muestra historial y evidencia con ACL.
- FR-EXP-002 P2: Workflow Studio edita definiciones versionadas y valida DAG antes de publicar.
- FR-EXP-003 P2: Agent Studio gestiona manifiestos, perfiles, evaluación y promoción.
- FR-EXP-004 P2: Approval Inbox y Cost Console operan sobre APIs gobernadas.
- FR-EXP-005 P2: SDK/CLI y webhooks usan autenticación, scopes, idempotencia y versionado.


## 12. Identidad, autorización y delegación

- **FR-IAM-001 P0:** autenticar principales humanos mediante issuer+subject estable; validar issuer, audience, firma, expiración, not-before y rotación de claves. Separar audiences de portal, API, workers y servicios.
- **FR-IAM-002 P0:** gestionar service principals distintos de usuarios/agentes, con owner, scope mínimo, credenciales de corta duración, expiración, rotación y revocación.
- **FR-IAM-003 P0:** construir contexto de actor, tenant y autorización exclusivamente server-side; validar membership y ownership por recurso. Headers, prompts, IDs y payloads no conceden autoridad.
- **FR-IAM-004 P0/P1:** delegación agentic preserva actor original y principal efectivo; permisos limitados por intersección entre actor, workload y policy. No elevar privilegios ni reutilizar credenciales humanas.
- **FR-IAM-005 P0/P1:** propagar contexto autenticado a jobs/eventos con integridad, audience y expiración; revalidar grants y policy al consumir y antes de efectos externos.
- **FR-IAM-006 P0:** revocar sesiones, memberships, service credentials y delegaciones; invalidar caches y bloquear nuevas acciones dentro de una ventana verificable.

Los requisitos son gates previos a exposición remota. Su prioridad exacta y reparto S01/S06/S07/S09/S12 deben conservar la dependencia: identidad y autorización base P0 en S01; propagación para ejecución cuando existan jobs; enforcement integrado de tools en S09. Ningún ID nuevo implica implementación.


### Requisitos ampliados — Memory OS y datos derivados
- FR-MEM-005 P0: aislamiento tenant/scope y autorización por fragmento antes de retrieval; revalidación canónica y de ACL antes de prompt assembly.
- FR-MEM-006 P0: provenance navegable source→chunk→embedding/cache/export; clasificación y retención heredadas por cada derivado.
- FR-MEM-007 P0: tombstone deny-first y borrado/restricción idempotente propagado a fuentes, índices, caches y derivados; estados por store y evidencia. Legal hold impeditivo bloquea purga física y mantiene solicitud abierta, sin declararla completada.
- FR-MEM-008 P0: restore/reindex no puede resucitar memorias borradas, revocadas o superseded; aplicar ledger posterior de tombstones/restricciones/legal holds/retención antes de habilitar retrieval. Backups retenidos quedan inaccesibles y no reindexables hasta expiración documentada.
- FR-MEM-009 P1: cache y retrieval context aislados por tenant/scope/ACL digest/policy/source version; revalidación en cada hit y prohibición de reutilizar contenido privado entre scopes.
- FR-MEM-010 P1: clasificación heredada para embeddings y datos de evaluación; redacción de secretos y control de transferencias a proveedores externos.
- FR-MEM-011 P1: indexación derivada confiable: commit canónico + desired generation + Outbox atómicos; embeddings/Qdrant solo post-commit, entrega at-least-once, Inbox/deduplicación, retries y DLQ/redrive auditado; no asumir exactly-once.
- FR-MEM-012 P0: fencing por source version/generación y precedencia de tombstone ante eventos atrasados, reintentos, backfill, reindex y restore; ninguna versión superseded, DELETE_PENDING o borrada puede hacerse visible.
- FR-MEM-013 P1: watermarks desired/applied, freshness observable y cutover de reindex seguro mediante snapshot/high-water mark/catch-up; SLO numéricos pendientes de medición y aprobación.

`memory_type` y `scope_type` son ejes ortogonales; la promoción de Working/Episodic a Semantic/Procedural es una transición versionada y aprobada, nunca un cambio implícito de scope.

Los gates P0 de autorización y aislamiento deben estar verificados antes de habilitar memoria multi-tenant o acceso remoto. La recuperación semántica P1 no puede habilitarse antes de los filtros ACL y las pruebas negativas de FR-MEM-005/006. Todos los requisitos permanecen planned hasta evidencia ejecutable.

### Tool, MCP y egress security
- **FR-TOL-008 P0:** cada Tool/MCP invocation conserva actor original, workload principal, principal efectivo y cadena de delegación autenticada; scopes efectivos son la intersección de grants y se revalidan antes del efecto.
- **FR-TOL-009 P0:** registrar servidores MCP y tools con identidad de servidor, endpoint/transport aprobado, owner, versiones inmutables, digest de manifests/schemas, capacidades declaradas, estado de revisión y revocación; el descubrimiento no concede autorización.
- **FR-TOL-010 P0:** toda salida de red de runtime/tools/adapters atraviesa egress deny-by-default; bloquear SSRF, rangos privados/link-local/metadata, DNS rebinding, redirects y puertos/protocolos no autorizados mediante validación por conexión.
- **FR-TOL-011 P1:** clasificar/proteger datos y provenance en inputs/outputs/artefactos; tratar outputs como no confiables; impedir prompt injection, secret leakage y transferencia a destinos/proveedores no autorizados.
- **FR-TOL-012 P1:** verificar integridad/provenance de artefactos, manifests, schemas, imágenes y dependencias; fijar versiones por ejecución y disponer de suspensión/kill switch y revocación.
- **FR-SEC-013 P0/P1:** sandbox de tools con aislamiento de proceso/filesystem/red y límites duros de CPU, memoria, disco y tiempo; sin host mounts, Docker socket ni credenciales globales. P0 para cualquier capacidad remota/externa de riesgo; despliegue funcional según S06/S09/S12.

Los requisitos no afirman soporte de un mecanismo concreto de firma o sandbox. Cuando una firma verificable no esté disponible, registrar la limitación y restringir el trust level y entorno.
