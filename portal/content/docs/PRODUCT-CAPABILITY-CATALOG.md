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
- Aislamiento multi-tenant demostrado en API, workers, memoria, archivos, eventos y búsqueda.

## 3. Project OS

- Asistente de definición que pregunta y registra decisiones sin inventarlas.
- Objetivos, indicadores de éxito, alcance incluido/excluido, restricciones, supuestos, dependencias y riesgos.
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
- Perfiles por entorno/proyecto sin duplicar identidad lógica.
- Compatibilidad declarada de modelos, tools y runtimes.
- Skills reutilizables con procedencia, versión, pruebas y responsable.
- Evaluaciones offline/online, datasets, puntuación, regresión y comparación de versiones.
- Historial de cambios, aprobación y rollback.

## 5. Mission, Task y Planning

- Objetivos de misión, criterios de éxito, deadline, prioridad, riesgo y presupuesto.
- Descomposición asistida en tareas jerárquicas y DAG.
- Validación de ciclos, dependencias, recursos, bloqueos y condiciones de salida.
- Tareas humanas, agentic y automáticas con contratos comunes.
- Asignación por capacidad, especialización, disponibilidad, coste, latencia y policy.
- Replanificación controlada ante fallo o cambio de contexto.
- Planes versionados y aprobables antes de ejecutar.
- Checkpoints, compensaciones y cierre de misión con reporte.

## 6. Execution OS y runtimes

- Scheduler y workers desacoplados de la API.
- Separación Task, Execution y ExecutionAttempt.
- Leases, heartbeat, fencing, cancelación, recuperación y reconciliación.
- Runtime adapters para contenedores/procesos aislados y runtime GPU opcional.
- Workspace efímero, artefactos exportables y límites efectivos.
- Límites CPU, RAM, disco, red, tiempo, iteraciones, tokens, concurrencia y coste.
- Egress y filesystem deny-by-default.
- Reproducibilidad mediante snapshots de proyecto, agente, skills, tools, modelo y configuración.
- Pausa/reanudación sólo para runtimes que soporten checkpoints seguros.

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

- Memoria working, project, agent, episodic y semantic con scopes separados.
- Ingesta documental, extracción/OCR opcional, clasificación, hash, versionado y chunking.
- Provenance, autor, fuente, confianza, sensibilidad, fecha y retención.
- Búsqueda textual, semántica e híbrida; ACL antes de retrieval.
- Re-ranking, deduplicación, frescura y evaluación de relevancia.
- Consolidación de episodios como propuestas; aprobación si cambia conocimiento persistente.
- Corrección, expiración, exportación y borrado coordinado en PostgreSQL, Qdrant y artefactos.
- Defensa contra prompt injection y contaminación de memoria.

## 11. Artefactos y documentos

- Archivos en object storage/volumen controlado; metadata en PostgreSQL.
- Versiones, checksums, MIME detectado, tamaño, clasificación y propietario.
- Análisis de malware en proceso aislado cuando aplique; nunca ejecutar archivos por defecto.
- ACL en lectura, descarga, indexación y enlaces temporales.
- Trazabilidad a ejecución, tarea, agente y fuentes.
- Retención, borrado, exportación y cuotas.

## 12. Human-in-the-loop y approvals

- Bandeja con actor, acción, recurso, riesgo, contexto, diff y expiración.
- Estados pending, approved, rejected, expired, revoked y consumed.
- Approval vinculado a payload/hash exacto, scope y validez temporal.
- Approval no transferible ni reutilizable para payload distinto.
- Separación de funciones para evitar autoaprobación.
- Escalamiento, delegación, notificaciones y timeout explícito.
- Acciones high/critical sujetas a policy y approval.

## 13. Observabilidad, auditoría y operación

- Timeline proyecto → misión → tarea → ejecución → modelo/tool.
- Logs estructurados, métricas, trazas distribuidas y correlation/causation IDs.
- Auditoría append-only de acciones, permisos, decisiones y efectos.
- Cost dashboard por organización/proyecto/agente/modelo/tool.
- Alertas de anomalías, loops, presupuesto, colas, workers, DB y proveedores.
- Runbooks, backups, restore drills, retención y exportación de auditoría.
- Estado operativo/readiness por componente.

## 14. Interfaces y extensibilidad

- Dashboard separado del portal documental.
- UI de proyectos, agentes, misiones, tareas, ejecuciones, memoria, tools y approvals.
- SDK Python/TypeScript y CLI.
- API REST versionada y webhooks/event subscriptions firmados.
- Canales conversacionales como interfaces, nunca como autoridad de estado.
- Plugins/adapters con contratos y permisos explícitos.
- Importación/exportación de definiciones versionadas.

## 15. Priorización de producto

| Prioridad | Capacidades | Resultado |
|---|---|---|
| P0 — Control Plane seguro | Proyectos/versiones, agentes/versiones, misión/tarea/DAG, Kernel, identidad base, contratos, auditoría mínima y cuotas | Administrar trabajo sin ejecutar agentes arbitrariamente |
| P1 — Ejecución gobernada | Workers aislados, leases/fencing, outbox, Model Gateway, Tool Registry, approvals, memoria semántica, artefactos y observabilidad | Ejecutar tareas con límites, trazabilidad y recuperación |
| P2 — Plataforma extensible | Workflows programados, conectores/canales, SDK/CLI, dashboard, evaluaciones avanzadas, marketplace privado, multi-región | Escalar adopción y operación |

## 16. Reglas de aceptación por capacidad

Cada feature debe especificar: actor/scope; entrada/salida y schema; estados/transiciones; errores/retries/timeouts; efectos secundarios e idempotencia; datos/provenance/retención; eventos/auditoría; métricas/alertas; pruebas positivas, negativas, concurrencia y recuperación; evidencia vinculada a commit.

## 17. Fuera de alcance explícito

- Autonomía ilimitada y autoaprobación.
- Entrenar modelos fundacionales como responsabilidad del producto.
- Código arbitrario en host o acceso al socket Docker.
- Dependencia obligatoria de proveedor, framework, GPU o nube.
- Exactly-once distribuido garantizado.
- Tratar prompts, memoria recuperada o manifests como controles de seguridad.

## 18. Métricas de valor

Tasa de tareas aceptadas con evidencia; tasa de éxito/recuperación; tiempo a primer resultado verificable; coste por misión completada; ratio de reintentos/efectos duplicados; approvals pendientes/expirados; cobertura de trazabilidad; regresión de agentes/modelos; tiempo de recuperación y restauraciones verificadas.

Las metas numéricas se fijarán después de medir línea base.
