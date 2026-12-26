# Requisitos no funcionales y atributos de calidad

**Estado:** objetivos normativos; los valores cuantitativos se fijarán tras medir una línea base real. No son SLO contractuales todavía.

Cada requisito debe tener owner, prioridad, método de verificación, pruebas y evidencia. El estado de implementación se mantiene en `implementation/IMPLEMENTATION-STATUS.md`.

## 1. Seguridad
- NFR-SEC-001: autenticar usuarios y service identities; sesiones/tokens revocables.
- NFR-SEC-002: autorización RBAC + atributos por tenant, proyecto, recurso, acción y contexto.
- NFR-SEC-003: aislamiento demostrado entre organizaciones en DB, búsqueda, colas, artefactos y logs.
- NFR-SEC-004: runtime sandbox sin privilegios, con límites y egress deny-by-default.
- NFR-SEC-005: secretos fuera de código, prompts, memoria, artefactos y logs.
- NFR-SEC-006: approvals high/critical vinculados a payload exacto.
- NFR-SEC-007: auditoría append-only y protección contra alteración.
- NFR-SEC-008: dependencias, imágenes, workflows y artefactos sujetos a supply-chain checks.
- NFR-SEC-009: cada tool call se autoriza en servidor; las capabilities declaradas no conceden permisos.
- NFR-SEC-010: extensiones de terceros aisladas, versionadas y desactivables.

## 2. Fiabilidad y recuperación
- NFR-REL-001: cambios de estado y outbox atómicos.
- NFR-REL-002: consumidores toleran entrega duplicada.
- NFR-REL-003: leases y fencing evitan doble ownership efectivo.
- NFR-REL-004: fallos de workers no corrompen Task ni borran attempts.
- NFR-REL-005: efectos externos inciertos requieren reconciliación antes de retry.
- NFR-REL-006: PostgreSQL tiene backups y restauraciones verificadas.
- NFR-REL-007: Qdrant y Redis reconstruibles desde fuentes canónicas.
- NFR-REL-008: migraciones y despliegues tienen rollback/forward-fix documentado.
- NFR-REL-009: los perfiles de servicio definen RPO/RTO aprobados y probados.
- NFR-REL-010: backpressure impide crecimiento ilimitado de colas.

## 3. Rendimiento y capacidad
- NFR-PERF-001: API y workers escalan independientemente cuando la carga lo justifique.
- NFR-PERF-002: tareas largas no bloquean requests HTTP ni transacciones DB.
- NFR-PERF-003: cuotas por tenant/proyecto evitan noisy neighbors.
- NFR-PERF-004: colas exponen profundidad, antigüedad y tasa de procesamiento.
- NFR-PERF-005: retrieval aplica filtros de seguridad antes de devolver resultados.
- NFR-PERF-006: benchmarks documentan dataset, hardware, concurrencia, p50/p95/p99 y coste.
- NFR-PERF-007: presupuestos y límites se aplican antes y durante ejecución.
- NFR-PERF-008: degradación de proveedor no bloquea operaciones canónicas no dependientes.

## 4. Escalabilidad
- NFR-SCALE-001: separar control plane de nodos de inferencia/ejecución.
- NFR-SCALE-002: componentes stateless cuando sea razonable.
- NFR-SCALE-003: paginación por cursor para colecciones grandes.
- NFR-SCALE-004: backpressure y cuotas evitan crecimiento ilimitado de colas.
- NFR-SCALE-005: índices vectoriales pueden particionarse y reindexarse.
- NFR-SCALE-006: arquitectura modular permite escalar por perfil sin requerir microservicios prematuros.

## 5. Mantenibilidad y extensibilidad
- NFR-MAINT-001: módulos con contratos y dependencias unidireccionales.
- NFR-MAINT-002: adapters aíslan proveedores externos.
- NFR-MAINT-003: APIs, eventos, manifests y schemas versionados.
- NFR-MAINT-004: ADR para decisiones técnicas de impacto.
- NFR-MAINT-005: cada feature tiene pruebas, documentación y Definition of Done.
- NFR-MAINT-006: distinguir implemented, partial, planned y deprecated.
- NFR-MAINT-007: el dominio y Kernel no dependen de tipos ni paquetes de frameworks de agentes.
- NFR-MAINT-008: cada extensión tiene descriptor, owner, compatibilidad y lifecycle.

## 6. Portabilidad
- NFR-PORT-001: entorno local reproducible con Docker Compose.
- NFR-PORT-002: configuración por entorno y secretos externos.
- NFR-PORT-003: modelos hosted/locales mediante adapters.
- NFR-PORT-004: GPU no es dependencia del Kernel.
- NFR-PORT-005: backup/exportación y formatos abiertos reducen lock-in.
- NFR-PORT-006: contratos de runtime independientes de lenguaje/framework.

## 7. Privacidad y gobierno de datos
- NFR-PRIV-001: minimizar datos enviados a proveedores.
- NFR-PRIV-002: clasificación, finalidad, retención y borrado definidos.
- NFR-PRIV-003: retrieval sólo devuelve datos autorizados.
- NFR-PRIV-004: exportación y borrado coordinados entre DB, vector store, object store y caches.
- NFR-PRIV-005: telemetría no captura prompts/documentos completos por defecto.
- NFR-PRIV-006: fallback de proveedor respeta clasificación, región y consentimiento/policy aplicable.
- NFR-PRIV-007: borrados se propagan a índices y derivados y no se revierten durante restore sin reconciliación.
- NFR-PRIV-008: toda colección de datos declara owner, finalidad, provenance y lifecycle.

## 8. Observabilidad
- NFR-OBS-001: correlation_id y trace context cruzan API, outbox, worker, model y tool.
- NFR-OBS-002: métricas de latencia, throughput, errores, colas, coste y uso.
- NFR-OBS-003: logs estructurados, redacción y retención definida.
- NFR-OBS-004: cada ejecución muestra snapshots, decisiones, tools, modelos, attempts y artifacts.
- NFR-OBS-005: alertas vinculadas a runbooks y responsables.
- NFR-OBS-006: SLI/SLO tienen definición, ventana, owner y evidencia de medición.

## 9. Compatibilidad y accesibilidad
- NFR-COMP-001: contratos versionados y política de deprecación.
- NFR-COMP-002: errores tipados sin filtrar detalles internos sensibles.
- NFR-COMP-003: pruebas de compatibilidad entre versiones de adapters y contratos.
- NFR-ACC-001: UI navegable por teclado, semántica y contraste adecuados.
- NFR-I18N-001: soporte de español e inglés; timestamps UTC y presentación localizada.

## 10. Calidad de agentes
- NFR-QUAL-001: versiones publicables se evalúan con datasets y rúbricas versionados.
- NFR-QUAL-002: pruebas de seguridad incluyen prompt injection, tool abuse y fuga de scope.
- NFR-QUAL-003: resultados de evaluadores se vinculan a commit, manifest, modelo y adapter exactos.
- NFR-QUAL-004: evaluadores basados en modelos no son único árbitro para acciones críticas.
- NFR-QUAL-005: regresiones bloquean publicación según umbrales aprobados.

## 11. Verificación
Los requisitos se verifican con tests de contrato, unitarios, integración, negativos, concurrencia, carga, recuperación y revisión humana según riesgo. Cada evidencia debe identificar commit, workflow, entorno y resultado. No fijar disponibilidad/latencia objetivo sin medir hardware, proveedor y perfil de despliegue. Los primeros SLO se aprueban mediante ADR.
## 12. Durabilidad, gobierno de coste y portabilidad agentic

- NFR-DUR-001: operaciones de negocio aceptadas sobreviven reinicios de API, scheduler y workers; verificar mediante pruebas de caída/recuperación.
- NFR-DUR-002: intentos usan lease y fencing; worker obsoleto no confirma estado ni efectos.
- NFR-DUR-003: efectos externos con riesgo de duplicación usan idempotencia o reconciliación explícita; no prometer exactly-once distribuido.
- NFR-DUR-004: retries clasificados, acotados y presupuestados; efectos inciertos no se reintentan a ciegas.
- NFR-COST-001: presupuestos jerárquicos con reserva, metering y conciliación.
- NFR-COST-002: distinguir coste estimado, consumo reportado y cargo confirmado.
- NFR-PORT-007: contratos de dominio no dependen de tipos de frameworks, proveedores o motores.
- NFR-PORT-008: adapters tienen versión, pruebas de conformidad, matriz de compatibilidad y retirada.
- NFR-PORT-009: salida de motor preserva exportación de estado canónico, referencias, eventos y artefactos autorizados.
- NFR-OPS-001: operaciones críticas pueden detener claims, cancelar runtimes, revocar credenciales y suspender adapters.
- NFR-OBS-007: trazas correlacionan misión, tarea, execution, attempt, agente, modelo, tool call y approval sin secretos.

Son objetivos normativos, no evidencia de implementación ni SLO. Los valores cuantitativos se aprueban después de medir capacidad y coste reales.

## 13. Composición de inferencia y optimización verificable

- NFR-SEC-011: los adapters de inferencia solo pueden comunicarse con destinos registrados y permitidos; deben rechazar destinos arbitrarios, acceso a redes internas no aprobadas y credenciales fuera de scope.
- NFR-REL-011: una incompatibilidad, timeout o fallo de compositor debe permitir fallback explícito a una ruta permitida o rechazo seguro, sin perder estado canónico ni cambiar silenciosamente clasificación, residencia o presupuesto.
- NFR-PERF-009: una ruta de inferencia optimizada solo se promueve con benchmark pareado reproducible contra una referencia nativa bajo el mismo modelo, pesos, cuantización, hardware, prompts, contexto y concurrencia; registrar latencia de primer token, tokens/s, latencia total, memoria, coste y dispersión.
- NFR-PORT-010: la integración de compositores y protocolos de motores debe permanecer detrás de adapters versionados propiedad de NEXUS; ningún protocolo o compositor externo será dependencia del Kernel ni del contrato de dominio.
- NFR-QUAL-006: cuando una optimización afirme preservar exactitud determinista, la prueba compara IDs de tokens contra la referencia; igualdad de texto no basta para demostrar paridad interna.
- NFR-OBS-008: toda solicitud debe registrar el modo efectivo (directo, proxy o composición), motor y modelo efectivos, versión del adapter, ruta seleccionada, consumo, latencia y resultado, sin registrar secretos ni contenido sensible innecesario.

Estos requisitos son objetivos normativos. No acreditan implementación, soporte universal ni rendimiento de NeuralSplice o de otro compositor.
