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
