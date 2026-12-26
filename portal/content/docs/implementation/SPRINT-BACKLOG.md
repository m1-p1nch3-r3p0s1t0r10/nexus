# Backlog de sprints y criterios de aceptación

**Norma:** aplicar [Implementation Governance](IMPLEMENTATION-GOVERNANCE.md), [Definition of Done](../delivery/DEFINITION-OF-DONE.md) y [Release Gates](../delivery/RELEASE-GATES.md). Los criterios deben convertirse en pruebas/evidencia registradas. El estado de cada elemento se consulta en [Implementation Status](IMPLEMENTATION-STATUS.md).

## S01 — Foundation & Kernel

- API versionada, configuración por entorno, Compose, health y CI.
- Entidades iniciales y transiciones del Kernel.
- Identidad de usuarios y service identities del backend; autorización server-side deny-by-default, límites de tenant y ownership en cada acceso; cuotas base y auditoría mínima.
- Aceptación objetivo: arranque limpio, esquema de base de datos gestionado por migraciones, pruebas de transición válida/inválida, autorización positiva/negativa, aislamiento cross-tenant y límites antes de exposición remota, lint y build.
- No habilitar ejecución autónoma ni herramientas con efectos externos en S01; el Tool Gateway/approval enforcement integrado corresponde a S09.
- **Estado observado:** baseline local parcial. El API usa SQLAlchemy create_all() en startup; no hay configuración/scripts Alembic, historial de revisiones ni migrator en el árbol inspeccionado. La ruta health es agregada; no hay liveness/readiness separadas. Consultar Implementation Status.

## S02 — Project OS

- Definición, schema, plantillas, snapshots, ownership, riesgos, requisitos y decisiones.
- Aceptación: versiones inmutables, validación estricta, historial y eventos atómicos.

## S03 — Agent Registry

- Identidad lógica namespaced y ownership; manifiestos canonicalizados/versionados; schemas, prompts, skills y dependencias fijados por digest.
- Lifecycle autorizado de identidad/versión; trust/conformance evidence; capabilities claims separados de eligibility y authorization.
- Aceptación: aislamiento tenant/owner; schema y digest reproducibles; versiones publicadas inmutables; transiciones autorizadas/auditadas; revocación y cache invalidation; suite negativa de manifest tampering, capability spoofing, replay, actor no autorizado y referencias cross-tenant.
- No activar por commit/YAML ni ejecutar contenido al registrar; aprobación, activación y autorización son decisiones separadas.
- **Estado observado:** AgentDefinition almacena key/version integer/manifest JSON con validación mínima de name/role/system_prompt; agentes operativos son filas mutables sin AgentVersion. No hay Registry, digest, ownership, lifecycle completo ni conformance.

## S04 — Mission & Task Planning

- Misiones, tareas, DAG, detección de ciclos, dependencias, asignación y criterios de aceptación.
- Aceptación: `MissionPlanVersion` inmutable con `PlanTaskDefinition`/`PlanDependency` separados de Task instances; node_key y digest; validación de grafo completo, ciclo testigo, orden topológico O(V+E) determinista, ramas required/optional/conditional, lifecycle de Mission en Kernel y replanificación con diff/carry-forward seguro. Probar ciclos directos/indirectos, referencias cross-plan/tenant, orden estable, Task no elegible antes de aceptación de predecesores, cancelación/fallo y cierre de misión sin efectos inciertos.
- **Estado observado:** gestión básica de misiones/tareas y aristas de dependencia. El Kernel valida existencia, misma misión y duplicados, pero no detecta ciclos ni genera orden topológico. No hay lifecycle de misión ni plan versionado. El gate S04 permanece abierto.

## S05 — Memory & Data Governance

- Memoria canónica, scope, provenance, clasificación, retención, borrado y búsqueda.
- Adapter vectorial opcional, reconstruible desde fuentes canónicas.
- Aceptación: `memory_type` separado de `scope_type`; tenant/owner/ACL/purpose/provenance/retention server-side; escritura canónica + Outbox en un commit y generación de embeddings solo post-commit; Qdrant/Redis derivados; retrieval solo source version vigente y generación completa. Borrado: tombstone/deny inmediato, purga online idempotente con evidencia por store, legal hold impeditivo mantiene caso abierto y bloquea purga física, `DELETED` distinto de `BACKUP_EXPIRY_PENDING`; restore aplica ledger antes de workers/retrieval. Pruebas reales cross-scope, Qdrant outage, update/delete/reindex races, backups y redacción.

## S06 — Native Runtime & Workers

- Modelo canónico Task/Execution/Attempt con snapshots inmutables; contratos runtime versionados y fixtures; Native Runtime de referencia sin framework; worker, lease, heartbeat, cancelación y sandbox.
- Aceptación: suite de conformidad, aislamiento de filesystem/red/privilegios, límites y fencing; snapshot consistente mediante referencias inmutables y aggregate-version fencing (sin transacción entre raíces); commit local de Execution; artifacts en staging tenant-scoped con digest/MIME/tamaño/ACL server-side, promoción inmutable y GC seguro de huérfanos; rechazo de outputs no válidos.

- **Cancelación S06/S07:** CancelTask escribe solo Task (`cancellation_requested`); CancelExecution cambia solo Execution a `CANCELLATION_REQUESTED`; Attempt entra en `CANCELLING`. El coordinador durable emite comandos idempotentes por Execution activa. Execution solo cierra `CANCELLED` tras terminación verificada y resultado terminal verificable/compensación confirmada de cada efecto externo; clasificaciones administrativas no sustituyen reconciliación y conserva `OUTCOME_UNKNOWN` ante incertidumbre. Task cierra solo tras reconciliar todas las Executions. Probar caída entre agregados, redelivery Outbox, múltiples Executions, resultado incierto y carrera cancel/complete. No exigir transacción distribuida.

## S07 — Durable Orchestration

- Scheduler, outbox, dispatcher, cola, recuperación, retries, reconciliación y deduplicación.
- Aceptación: elegibilidad por dependencias/identity/policy/capability/approval/budget; fairness tenant/proyecto con aging, cuotas y límites de concurrencia; backpressure y admission control; stalls/starvation/dependency-impossible detection; no slot deadlock entre padres e hijos; caída commit/publish/ack, entrega duplicada, worker obsoleto y efecto incierto probados.
- El motor de workflows puede ser nativo o un adapter opcional aprobado; no se impone framework.

## S08 — Model Gateway

- Contrato de proveedor, perfiles, routing, fallback gobernado, modelos locales/hosted y usage ledger.
- Aceptación: cambio de proveedor por configuración/adaptador, clasificación, presupuesto, metering y timeout. Recibo distingue configuración observada, métricas Gateway y usage/cost reportados/conciliados; deployment/model revision fijada; capabilities verificadas por combinación exacta; fallback sin downgrade de privacidad/consentimiento/coste; ledger append-only e idempotente con streaming, retries, timeout y cargos tardíos; no liberar reserva con outcome incierto.

## S09 — Tools & Governance

- Tool Registry, schemas, policy decision/enforcement, approvals, credenciales efímeras y adaptadores MCP opcionales.
- Aceptación: denegación por defecto, scope, expiración, replay, aprobación ligada a payload y auditoría.

## S10 — Observability & Evaluation

- Logs, métricas, trazas, datasets, rúbricas, evaluaciones de seguridad y alertas.
- Aceptación: correlación end-to-end, regresión por versión y ausencia de secretos en telemetría. Holdout sellado y splits gobernados; optimizador sin acceso a test; jueces calibrados y evaluación ciega; muestra suficiente y resultados por segmento con intervalos/dispersión; ataques de reward hacking; shadow/canary sin efectos externos; promoción y rollback ligados a digests.

## S11 — Experience & Developer Platform

- Dashboard operativo separado del portal documental, SDK Python/TypeScript, CLI, webhooks y OpenAPI.
- Aceptación: operaciones por API/SDK, authz, paginación, idempotencia y compatibilidad.

## S12 — Production Readiness

- Revisión de amenazas, aislamiento, hardening, backups, restore drill, carga, runbooks, release gates y rollback.
- Aceptación: gates aplicables aprobados, restauración verificada, riesgos residuales aceptados y aprobación explícita de release.

## Reglas de ejecución

1. Un sprint puede dividirse en varios PRs; cada PR debe tener un alcance revisable.
2. Ningún PR debe combinar cambios de seguridad de alto riesgo con refactors no relacionados.
3. Una capacidad puede permanecer parcial o bloqueada aunque el sprint avance.
4. Las excepciones requieren owner, motivo, riesgo, mitigación y expiración.
5. La selección de un framework o proveedor requiere ADR; no se asume por aparecer en ejemplos o conversaciones.
## Criterios de aceptación ampliados (sin sprint adicional)

La propuesta se distribuye dentro de los doce sprints vigentes. No se crea S13 ni se alteran los gates de cierre.

### Criterios de aceptación ampliados por sprint
- **S01:** migraciones revisadas; identidad backend; autorización y aislamiento probados antes de exposición. El gate de migraciones incluye runner single-writer, historial versionado, expand/contract, backfill reanudable, compatibilidad N/N-1, detección de drift y pruebas de upgrade/rollback o forward-fix.
- **S02:** snapshots de proyecto inmutables y referencias versionadas.
- **S03:** manifiestos y capacidades declarativas validados; registro no ejecuta contenido.
- **S04:** DAG acíclico, orden topológico determinista, MissionPlanVersion/PlanTaskDefinition/PlanDependency inmutables, Task instances separadas, lifecycle de Mission y replanificación controlada con carry-forward seguro.
- **S05:** ACL/provenance/retención; retrieval no amplía scope.
- **S06:** primero modelo canónico Task/Execution/Attempt y snapshots inmutables (P0, sin ejecutar trabajo); después Native Runtime, worker lease/fencing, cancelación, validación de resultados y sandbox real (P1). Gate: ningún worker se habilita si faltan identidad/autorización, budgets aplicables, idempotencia y contratos versionados.
- **S07:** benchmark y ADR de motor durable; adapter neutral, outbox/dispatcher, recuperación y reconciliación; scheduler con fairness tenant/proyecto, aging, cuotas, backpressure, detección de stalls/starvation y pruebas de no-deadlock.
- **S08:** Model Gateway, perfiles permitidos, provenance efectiva de proveedor/modelo/parámetros, presupuesto jerárquico, enforcement de límites, metering y conciliación. Gate: no se permite inferencia si no puede aplicarse la policy y el budget efectivo.
- **S09:** Tool Gateway, MCP opcional, autorización por llamada y approvals ligadas a payload.
- **S10:** trazas end-to-end, audit, datasets y regresión.
- **S11:** consolas operativas, SDK y CLI solo sobre APIs estables y gobernadas; portal documental separado.
- **S12:** failure/chaos tests, threat review, backup/restore, capacity, remediación con approval/enforcement y release gates.

### Dependencias bloqueantes
No comenzar ejecución agentic autónoma antes de identidad/autorización, aislamiento, migraciones, idempotencia y contratos de ejecución. No activar tools con efectos externos antes de Tool Gateway y approval policy. No habilitar UI visual antes de contratos y permisos. No seleccionar motor durable sin ADR-009 y benchmark. Estas dependencias no autorizan a saltarse el orden ni a marcar sprints cerrados sin evidencia.


### Gate de migraciones S01 — detalle verificable

- La API no modifica el esquema al arrancar. Un job migrator separado aplica una revisión exacta y reporta revisión previa/nueva.
- La base mantiene historial de revisiones; migraciones concurrentes se serializan con lock y timeout explícitos.
- La suite prueba DB vacía y upgrade desde revisión soportada anterior con datos representativos, incluyendo interrupción durante backfill y reanudación.
- La política de compatibilidad define la matriz aplicación/esquema para rolling deploy y el periodo N/N-1. Las migraciones contract se separan del release que introduce expand.
- No se promete downgrade automático. Una migración no reversible requiere forward-fix o restore/PITR aprobado y reconciliación de writes posteriores.
- El release bloquea promoción ante drift, revisión desconocida, backup no verificable, fallo de migración o código incompatible.
- La elección de Alembic se mantiene como recomendación pendiente de aprobación; no forma parte del baseline instalado.


### Gate de identidad y delegación S01 — detalle verificable

Antes de exposición remota, S01 debe demostrar autenticación backend y autorización deny-by-default. La aceptación incluye: issuer+subject estable; audience separada por servicio; validación criptográfica y temporal; lifecycle de memberships; service principals no compartidos; contexto tenant/actor construido server-side; ownership por recurso; RBAC+ABAC; revocación y propagación segura a jobs. Los agentes reciben identidad subordinada y delegación limitada por la intersección de permisos, nunca credenciales humanas reutilizables.

Pruebas bloqueantes: token inválido/expirado/audience incorrecta, revocación, tenant spoofing, IDOR/BOLA, escalamiento por delegación, revocación entre enqueue/consume, credencial de servicio expirada y cache stale. No aceptar solo mocks para aislamiento y enforcement: probar contra PostgreSQL y los stores/IdP seleccionados. La autenticación GitHub del portal documental no satisface este gate ni autentica el API FastAPI.


### Gate ampliado S05 — Memory OS y datos derivados

S05 debe entregar memoria canónica con tenant/scope/owner/ACL, clasificación, provenance y retención por record/chunk. Antes de retrieval se construye el filtro autorizado; antes de prompt assembly se revalida permiso, versión de fuente y tombstone. Qdrant es derivado reconstruible; Redis no puede compartir contenido privado entre scopes y cada cache hit revalida policy. La indexación se publica desde outbox y debe ser idempotente y version-aware.

El borrado crea tombstone deny-first, bloquea lecturas y cache hits de inmediato, y coordina purga de PostgreSQL, Qdrant, Redis, object storage, exports y otros derivados identificables. Un store indisponible conserva estado pending y retries; no se declara borrado completo. Restore/reindex aplica ledger de tombstones posterior al backup antes de reabrir retrieval.

Pruebas bloqueantes: dos tenants y ACL distintas; retrieval y reranking cross-scope; revocación entre search y prompt assembly; cache collision; chunk stale/out-of-order; secret canaries; Qdrant/Redis outage durante delete; export parcial; restore anti-resurrection. No aceptar solo mocks para enforcement: usar PostgreSQL y stores reales seleccionados. El baseline actual no demuestra embeddings, vector retrieval, ACL, cache de memoria ni borrado distribuido.


#### Consistencia cross-store y recuperación de S05/S06/S07/S12

- S05: escritura canónica + Outbox en una transacción; consumidores idempotentes con Inbox/event ID; versionado de fuente/generación y fencing para rechazar eventos duplicados, atrasados o stale.
- S05: tombstone deny-first prevalece ante update, retry, backfill y reindex concurrentes; comprobar estado canónico antes y después de cada write derivado. Legal hold bloquea purga física sin declarar borrado; separar `DELETE_PENDING`, estados por store, `DELETED` online y `BACKUP_EXPIRY_PENDING`.
- S05/S10: reportar desired/applied generation y watermark; retrieval solo usa generación completa y autorizada; cache hit revalida policy/tombstone y nunca depende solo de TTL.
- S06/S07: dispatcher con leases/fencing, backoff, checkpoint, DLQ/quarantine, redrive auditado y reconciliación de ack ambiguo; no prometer exactly-once.
- S12: backfill/reindex con snapshot + high-water mark + catch-up + cutover fenced; nunca servir source versions superseded/stale; restore aplica primero ledger de tombstones/revocaciones/restricciones/legal holds/retención y reconstruye stores derivados antes de reabrir tráfico; backups retenidos no se reindexan.
- Pruebas con servicios reales seleccionados: crash entre commit/publish, ack perdido, duplicados, orden invertido, worker viejo, poison/DLQ, delete/update race, tombstone durante reindex, cache invalidation fallida, restore y backup resurrection. Métricas de lag, backlog, DLQ y propagación; umbrales aprobados con evidencia.

### Gate ampliado S09 — Tool Gateway, MCP y egress

Antes de habilitar una tool o servidor MCP con acceso a datos privados o efectos externos, demostrar: identidad de servidor/endpoint; manifiesto y schemas versionados con digest; estado de revisión aprobado; actor original/workload/principal efectivo; scopes por intersección; autorización por invocación y revalidación antes del efecto; credenciales efímeras; aprobación ligada a payload/destino cuando aplique; auditoría y revocación.

El egress debe bloquear por defecto y prevenir SSRF/DNS rebinding: loopback, redes privadas, link-local, IPv6 unique-local, metadata cloud, redirects, CNAME/DNS cambiante, puertos y protocolos no aprobados. Validar DNS/IP por conexión, no solo al registrar URL. Todo output de tool/MCP se valida, clasifica y marca como no confiable; no puede alterar policy, permisos ni instrucciones privilegiadas. La transferencia de datos sensibles a otro proveedor/destino requiere policy y, según riesgo, approval independiente.

Pruebas bloqueantes con componentes reales: endpoint spoofing/certificado revocado; manifest/schema drift; token cross-audience; delegación revocada; tenant spoofing; SSRF/DNS rebinding/redirect; prompt injection y secret canaries; egress deny; sandbox escape/resource exhaustion; kill switch y outcome incierto. Ninguna tool de riesgo se habilita si falla un control.

### Gate ampliado S12 — hardening y respuesta a incidentes

Repetir threat review y pruebas adversariales con inventario real de adapters/tools, versiones, manifests, imágenes, dependencias, destinos y scopes. Demostrar SBOM/provenance disponible, pinning, escaneo, revocación, suspensión de servidor y kill switch; validar runbooks de filtración de secretos, compromiso de MCP, SSRF, sandbox escape y exfiltración. Registrar excepciones con owner, riesgo, mitigación y expiración; no liberar con P0 abierto.
