# Requisitos no funcionales y atributos de calidad

**Estado:** baseline de objetivos. Los valores cuantitativos se fijarán tras medir una línea base real; no son SLO contractuales todavía.

## 1. Seguridad
- NFR-SEC-001: autenticar usuarios y service identities; sesiones/tokens revocables.
- NFR-SEC-002: autorización RBAC + atributos por tenant, proyecto, recurso, acción y contexto.
- NFR-SEC-003: aislamiento demostrado entre organizaciones en DB, búsqueda, colas, artefactos y logs.
- NFR-SEC-004: runtime sandbox sin privilegios, con límites y egress deny-by-default.
- NFR-SEC-005: secretos fuera de código, prompts, memoria, artefactos y logs.
- NFR-SEC-006: approvals high/critical vinculados a payload exacto.
- NFR-SEC-007: auditoría append-only y protección contra alteración.
- NFR-SEC-008: dependencias, imágenes, workflows y artefactos sujetos a supply-chain checks.

## 2. Fiabilidad y recuperación
- NFR-REL-001: cambios de estado y outbox atómicos.
- NFR-REL-002: consumidores toleran entrega duplicada.
- NFR-REL-003: leases y fencing evitan doble ownership efectivo.
- NFR-REL-004: fallos de workers no corrompen Task ni borran attempts.
- NFR-REL-005: efectos externos inciertos requieren reconciliación antes de retry.
- NFR-REL-006: PostgreSQL tiene backups y restauraciones verificadas.
- NFR-REL-007: Qdrant y Redis reconstruibles desde fuentes canónicas.
- NFR-REL-008: migraciones y despliegues tienen rollback/forward-fix documentado.

## 3. Rendimiento y capacidad
- NFR-PERF-001: API y workers escalan independientemente cuando la carga lo justifique.
- NFR-PERF-002: tareas largas no bloquean requests HTTP ni transacciones DB.
- NFR-PERF-003: cuotas por tenant/proyecto evitan noisy neighbors.
- NFR-PERF-004: colas exponen profundidad, antigüedad y tasa de procesamiento.
- NFR-PERF-005: retrieval aplica filtros de seguridad antes de devolver resultados.
- NFR-PERF-006: benchmarks documentan dataset, hardware, concurrencia, p50/p95/p99 y coste.

## 4. Escalabilidad
- NFR-SCALE-001: separar control plane de nodos de inferencia/ejecución.
- NFR-SCALE-002: componentes stateless cuando sea razonable.
- NFR-SCALE-003: paginación por cursor para colecciones grandes.
- NFR-SCALE-004: backpressure y cuotas evitan crecimiento ilimitado de colas.
- NFR-SCALE-005: índices vectoriales pueden particionarse y reindexarse.

## 5. Mantenibilidad y extensibilidad
- NFR-MAINT-001: módulos con contratos y dependencias unidireccionales.
- NFR-MAINT-002: adapters aíslan proveedores externos.
- NFR-MAINT-003: APIs, eventos, manifests y schemas versionados.
- NFR-MAINT-004: ADR para decisiones técnicas de impacto.
- NFR-MAINT-005: cada feature tiene pruebas, documentación y Definition of Done.
- NFR-MAINT-006: distinguir implemented, partial, planned y deprecated.

## 6. Portabilidad
- NFR-PORT-001: entorno local reproducible con Docker Compose.
- NFR-PORT-002: configuración por entorno y secretos externos.
- NFR-PORT-003: modelos hosted/locales mediante adapters.
- NFR-PORT-004: GPU no es dependencia del Kernel.
- NFR-PORT-005: backup/exportación y formatos abiertos reducen lock-in.

## 7. Privacidad
- NFR-PRIV-001: minimizar datos enviados a proveedores.
- NFR-PRIV-002: clasificación, finalidad, retención y borrado definidos.
- NFR-PRIV-003: retrieval sólo devuelve datos autorizados.
- NFR-PRIV-004: exportación y borrado coordinados entre DB, vector store, object store y caches.
- NFR-PRIV-005: telemetría no captura prompts/documentos completos por defecto.

## 8. Observabilidad
- NFR-OBS-001: correlation_id y trace context cruzan API, outbox, worker, model y tool.
- NFR-OBS-002: métricas de latencia, throughput, errores, colas, coste y uso.
- NFR-OBS-003: logs estructurados, redacción y retención definida.
- NFR-OBS-004: cada ejecución muestra snapshots, decisiones, tools, modelos, attempts y artifacts.
- NFR-OBS-005: alertas vinculadas a runbooks y responsables.

## 9. Compatibilidad y accesibilidad
- NFR-COMP-001: contratos versionados y política de deprecación.
- NFR-COMP-002: errores tipados sin filtrar detalles internos sensibles.
- NFR-ACC-001: UI navegable por teclado, semántica y contraste adecuados.
- NFR-I18N-001: soporte de español e inglés; timestamps UTC y presentación localizada.

## 10. Verificación

Cada requisito debe tener owner, prioridad, método de verificación, prueba y evidencia. No fijar disponibilidad/latencia objetivo sin medir hardware, proveedor y perfil de despliegue. Los primeros SLO se aprueban mediante ADR.
