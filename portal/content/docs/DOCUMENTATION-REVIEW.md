# Revisión integral de documentación NEXUS AI

**Fecha:** 20 de diciembre de 2026. **Base:** paquete extraído `nexus-reviewed.zip` (138 archivos; 56 Markdown). **Alcance:** coherencia, arquitectura, seguridad, contratos, roadmap, implementación, operaciones, agentes, memoria, plantillas y portal. Esta revisión es documental; no afirma que código o infraestructura hayan cambiado.

## 1. Resultado ejecutivo

La documentación tiene una base sólida: decisiones técnicas explícitas, separación entre arquitectura objetivo y baseline, seis agentes declarativos, contratos, roadmap de doce sprints, seguridad por diseño y un estado de implementación que reconoce límites importantes.

El mayor riesgo no es la falta de visión, sino la distancia entre especificación y evidencia. Algunos criterios de aceptación no contemplan concurrencia, fallos parciales, aislamiento o recuperación.

## 2. Hallazgos priorizados

### P0 — Resolver antes de ejecutar agentes o exponer la API

1. **Idempotencia concurrente:** ADR-010 reconoce que dos requests simultáneos con la misma clave pueden duplicar efectos. Se añadió una especificación de reserva atómica y recuperación.
2. **Autorización y multi-tenancy:** se definen permisos y `organization_id` conceptual, pero el baseline no demuestra identidad, RBAC/ABAC ni aislamiento.
3. **Runtime no confiable:** sandbox se menciona, pero falta una frontera de ejecución demostrada: proceso, filesystem, red y credenciales.
4. **Efectos externos inciertos:** un timeout no permite saber si una tool ejecutó la acción. Se define reconciliación antes de retry.
5. **Producción:** API key opcional, manifests y contenedores declarados no equivalen a seguridad operativa.

### P1 — Resolver antes de orquestación durable

1. Separar Task (trabajo lógico) de Execution (intento e historial).
2. DomainEvent transaccional no es event bus: se necesita outbox/dispatcher y deduplicación.
3. Un heartbeat expirado no demuestra que el worker anterior murió: se requiere fencing token.
4. Fijar versiones de proyecto, agente, skill, tool y contratos por ejecución.
5. Propagar IDs de correlación sin registrar contenido sensible.

### P2 — Gobernanza documental

1. Definir jerarquía normativa de documentos y ADR.
2. Separar estado de decisión (`proposed`, `accepted`) de estado de implementación (`planned`, `in_progress`, `partial`, `implemented`, `verified`, `blocked`).
3. Exigir evidencia para `verified`.
4. Vincular cada requisito con test, endpoint, migración o evidencia operacional.
5. Evitar roadmap y backlog como fuentes independientes.

## 3. Documentos nuevos

| Documento | Propósito |
|---|---|
| `architecture/ARCHITECTURE-INVARIANTS.md` | Convierte decisiones en reglas y pruebas mínimas |
| `governance/THREAT-MODEL.md` | Zonas de confianza, STRIDE y riesgos agentic |
| `operations/RELIABILITY-AND-RECOVERY.md` | Outbox, retries, idempotencia, leases y fallos |
| `delivery/RELEASE-GATES.md` | Criterios objetivos de promoción |

## 4. Coherencia y precisión

- Conservar separación entre arquitectura objetivo, baseline y capacidades futuras.
- Alembic ya forma parte del baseline: no debe volver a aparecer como tarea totalmente pendiente de Sprint 12.
- Los eventos de dominio en PostgreSQL no equivalen a entrega durable a consumidores hasta implementar outbox/dispatcher.
- Redis/Qdrant en Compose no prueban uso operativo de colas o embeddings.
- El portal documental no equivale al dashboard operativo.
- La API key opcional no es autenticación de producción.
- Búsqueda textual de memorias no es recuperación semántica.

## 5. Jerarquía documental propuesta

1. `PROJECT-CHARTER.md`: propósito, objetivos y alcance.
2. `PRODUCT-REQUIREMENTS.md`: requisitos normativos y prioridades.
3. ADR aceptadas: decisiones técnicas vigentes.
4. Arquitectura, dominio, contratos y seguridad: especificación normativa.
5. `implementation/IMPLEMENTATION-STATUS.md`: realidad observada en código.
6. Roadmap/backlog: secuencia de trabajo.
7. Templates, ejemplos y referencias: material no normativo salvo aprobación explícita.

Ante conflicto, ejemplo o referencia no sobrescribe un requisito o ADR aceptada. Un ADR nuevo debe indicar qué decisión supersede.

## 6. Estados normalizados

**Decisión:** `proposed`, `accepted`, `deprecated`, `superseded`.

**Implementación:** `planned`, `in_progress`, `partial`, `implemented`, `verified`, `blocked`.

`implemented` significa que existe código; `verified` exige evidencia reproducible de tests o ejecución. No inferir `verified` por presencia de archivos.

## 7. Límites de la revisión

Se revisó el contenido documental y estructura extraída. No se ejecutó CI, PostgreSQL, Docker, build Next.js ni prueba de penetración. Los resultados de tests citados por el estado de implementación deben confirmarse en el workflow asociado al commit promovido.


## 8. Revisión ampliada de definición integral (20 de diciembre de 2026)

Se amplió la definición de NEXUS AI para cubrir no sólo el MVP, sino también la visión futura del producto. Los documentos nuevos y actualizados describen alcance, capacidades, arquitectura objetivo, modelo de dominio, requisitos de calidad y evolución posterior al primer ciclo de doce sprints.

### Entregables de esta revisión
- `PROJECT-DEFINITION.md`: documento maestro con problema, visión, misión, objetivos, no-objetivos, usuarios, escenarios, alcance funcional, stack confirmado, opciones futuras, principios, roadmap de producto, métricas, restricciones y riesgos.
- `PRODUCT-CAPABILITY-CATALOG.md`: catálogo de funcionalidades de Project OS, Agent OS, Planning, Execution, Intelligence, Tooling/MCP, Memory, approvals, artefactos, observabilidad e interfaces, priorizado P0/P1/P2.
- `architecture/REFERENCE-ARCHITECTURE.md`: planos, límites de módulos, flujos de comandos, ejecución durable, persistencia, eventos, seguridad y topologías local/VPS/híbrida.
- `architecture/DOMAIN-MODEL.md`: agregados, relaciones, estados propuestos, snapshots inmutables, constraints y ciclo de borrado/retención.
- `requirements/NONFUNCTIONAL-REQUIREMENTS.md`: requisitos de seguridad, fiabilidad, rendimiento, escalabilidad, privacidad, observabilidad, compatibilidad y accesibilidad.
- `DOCUMENT-INDEX.md` y `implementation/SPRINT-ROADMAP.md`: índice y relación entre doce sprints iniciales y evolución de largo plazo.

### Hallazgos que quedan como decisiones futuras
1. Seleccionar motor durable de workflows mediante ADR.
2. Elegir object storage, identity provider, policy engine, sandbox y sistema de colas con análisis comparativo.
3. Definir estrategia formal de tenancy y residencia de datos antes de SaaS multi-tenant.
4. Aprobar SLO cuantitativos sólo después de obtener benchmarks y línea base.
5. Especificar modelo de evaluación de agentes, datasets y gates de publicación.
6. Definir contratos de exportación/importación, borrado coordinado y retención.

### Límite de esta revisión
Es una ampliación documental y de diseño. No implementa por sí misma los módulos futuros, no cambia el estado de seguridad del runtime, no despliega backend/workers ni declara producción lista. El documento `implementation/IMPLEMENTATION-STATUS.md` sigue siendo la referencia para el estado del código observado.


## 9. Fortalecimiento de documentación operativa (22 de diciembre de 2026)

Se añadieron guías de diseño con contratos, límites y criterios de aceptación para cerrar vacíos entre la arquitectura de referencia y la implementación futura:

- `execution/EXECUTION-PLANE.md`: separa Task, Execution y ExecutionAttempt; define claim, lease, fencing, sandbox, reconciliación de efectos inciertos y pruebas de concurrencia/recuperación.
- `intelligence/MODEL-GATEWAY-AND-MEMORY.md`: define routing gobernado, privacidad, presupuestos, metering, provenance, ACL antes de retrieval, evaluación y borrado coordinado.
- `governance/DOCUMENTATION-STANDARDS.md`: formaliza jerarquía normativa, estados independientes de decisión/implementación, evidencia, trazabilidad y checklist de revisión.
- `operations/ENVIRONMENT-MATRIX.md`: diferencia Local, CI, Preview y Production; documenta clases de configuración, OAuth del portal y cambios seguros por entorno.
- `DOCUMENT-INDEX.md`: incorpora las nuevas rutas para navegación.

### Estado y límites

Estos entregables son especificaciones documentales. No implementan workers, sandbox, Model Gateway, embeddings, RBAC, aislamiento multi-tenant ni backend productivo. El estado de código continúa gobernado por `implementation/IMPLEMENTATION-STATUS.md`. La validación de portal/links y CI debe adjuntarse al PR antes de considerar estos cambios listos para integrar.
