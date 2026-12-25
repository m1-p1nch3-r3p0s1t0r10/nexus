# Seguridad y políticas

**Estado:** política de seguridad objetivo. Los controles descritos requieren implementación y pruebas; no constituyen enforcement disponible en el baseline.

## Amenazas
Usuario no autenticado; agente comprometido; prompt injection; tool maliciosa; exfiltración; loops/coste; acceso cruzado entre proyectos; secretos en logs/memoria.

## Principios
Denegar por defecto, mínimo privilegio, separación de funciones, validación server-side, aislamiento, auditoría, secretos fuera de prompts y aprobación humana según riesgo.

## Permisos
`project:read/write/archive`; `agent:read/manage/publish`; `mission:create/approve`; `task:read/assign/cancel`; `execution:start/stop`; `memory:read/propose/approve`; `tool:invoke:<id>`; `approval:resolve`.

Aplicar RBAC + atributos: organización, proyecto, clasificación, riesgo, entorno y actor.

## Riesgo de herramientas
Low: lectura pública autorizada. Medium: escritura reversible en workspace. High: acción externa o modificación relevante. Critical: irreversible, financiera o administrativa. High/Critical requieren aprobación según policy.

## Sandbox
Contenedor efímero, no root, filesystem limitado, CPU/RAM/tiempo acotados, red deshabilitada por defecto, sin socket Docker ni home/credenciales montados, exportación controlada de artefactos.

## Secretos
Solo referencias; inyección en proceso autorizado; redacción de logs; rotación/revocación; nunca en prompts ni memoria vectorial.

## Auditoría
Actor, acción, recurso, decisión policy, timestamp, correlation_id, resultado y evidencia. Append-only desde aplicación.

## Límites
Tokens, coste, duración, iteraciones, tool calls, tamaño de artefactos y concurrencia por organización/proyecto/misión/agente/ejecución. Al exceder: detener o pedir aprobación.

## Incidentes
Detener ejecuciones, revocar credenciales, preservar evidencia, delimitar alcance, restaurar desde fuente confiable y documentar causa raíz.

## Canales, webhooks y conectores
- Los canales de chat autentican al actor y delegan al Kernel; nunca ejecutan comandos fuera del flujo de autorización.
- OAuth scopes mínimos y credenciales por referencia; revocación y rotación documentadas.
- Webhooks firmados/autenticados, con timestamp, protección anti-replay, idempotency key y rate limits.
- Browser, terminal y filesystem son capacidades de alto riesgo: aislamiento, allowlists, límites y auditoría obligatorios.
- El contenido de páginas, correos, issues y archivos puede contener prompt injection; se trata como dato no confiable.
- La conexión de un servicio externo no concede acceso transversal a todos los proyectos ni agentes.
## Autorización de acciones agentic y aprobaciones

El modelo de lenguaje nunca es autoridad de autorización. La intención expresada en prompt, plan o respuesta no concede permisos. Toda acción se autoriza server-side en el momento de ejecutarse.

### 12.1 Flujo de decisión y enforcement
1. El agente emite una propuesta tipada: actor, agente, tenant, proyecto, herramienta, operación, recurso y payload.
2. Policy Decision Point evalúa identidad verificada, membresía, scopes, clasificación, entorno, riesgo, límites y presupuesto.
3. La decisión es allow, approval_required o deny, con policy version y motivo auditable.
4. Tool Gateway aplica la decisión; no acepta una decisión enviada por el agente.
5. El conector ejecuta con credencial efímera y scope mínimo.
6. NEXUS registra solicitud, decisión, aprobación, resultado y evidencia.

La autorización se comprueba de nuevo en el punto de enforcement para evitar TOCTOU entre aprobación y ejecución.

### 12.2 Objeto de aprobación inmutable
Una aprobación sensible queda ligada a identidad del aprobador/solicitante, tenant, proyecto, recurso, destino, operación tipada, hash canónico del payload, scopes, clasificación, riesgo, expiración, nonce anti-replay y versión de política. Si cambia payload, recurso, destino, scope, clasificación o política aplicable, la aprobación queda invalidada. No convertir una aprobación puntual en permiso permanente.

### 12.3 Autonomía segura y recuperación
El agente puede detectar, diagnosticar, proponer y simular una corrección. No puede modificar sus políticas, ampliar credenciales, aprobar su acción ni desplegar cambios por sí mismo. La remediación con efecto externo requiere autorización y, según riesgo, aprobación humana independiente.

Estos son requisitos objetivo. El baseline no demuestra Policy Engine efectivo, Approval Manager, Tool Gateway ni sandbox; consultar Implementation Status.


## 13. Aislamiento tenant y ownership obligatorio

El tenant se deriva exclusivamente de una identidad autenticada y membresía/credencial verificada por el servidor. Nunca se acepta `organization_id`, `tenant_id`, project ID, actor ID o scope privilegiado desde un prompt, parámetro libre o claim no validado. Cada lectura, escritura, búsqueda, exportación, evento, artefacto, reserva, lease, outbox claim, redrive y operación administrativa aplica tenant + autorización de recurso en server-side.

Invariantes de persistencia:
- Cada entidad tenant-scoped lleva `organization_id` explícito o una relación canónica cuya integridad se demuestra con FK compuesta; relaciones entre entidades verifican que ambas pertenecen al mismo tenant.
- Índices únicos e idempotency keys incluyen tenant/scope. IDs globalmente únicos no sustituyen autorización.
- Las consultas siempre filtran tenant antes de devolver filas; filtros de UI, UUID no adivinables y project_id opcional no son controles de seguridad.
- RLS en PostgreSQL puede actuar como defensa adicional, pero no reemplaza autorización de aplicación. Si se usa, el tenant context se establece por transacción desde identidad verificada, con conexión/transaction pooling probado; evitar contexto de sesión filtrado entre requests.
- Redis, Qdrant, object storage, logs, backups y caches aplican namespace/ACL tenant. El vector search filtra ACL antes de recuperar contenido y nunca confía en metadata aportada por el usuario.
- Outbox/dispatcher y jobs internos usan credenciales de servicio con scope mínimo; claims, métricas, retries y dead-letter permanecen tenant-scoped. Las operaciones globales requieren permiso explícito, justificación y auditoría.

Pruebas negativas obligatorias con dos o más tenants: ID directo ajeno; FK cruzada; cambio de tenant en payload; filtros omitidos; búsqueda vectorial y textual; cache key collision; idempotency key colisionada; eventos/outbox y redrive; artefactos y signed URLs; backup/restore; export/delete; acceso de operador y service account. Deben ejecutarse contra PostgreSQL real y servicios de datos usados, no solo mocks.

## 14. Revocación y consistencia temporal de policy

Las versiones publicadas de policy y sus decisiones son inmutables. Cada decisión referencia digest/version, actor, tenant, recurso, operación y contexto relevante. La policy del snapshot permite explicar la configuración de origen, pero no constituye autorización perpetua: antes de cada efecto externo se reevalúan membresía, grants, policy vigente, approval y budget. Una revocación de identidad, tenant, tool, adapter o credencial bloquea nuevas acciones y cancela/limita trabajo activo según política; no borra decisiones pasadas ni revierte efectos externos ya aceptados.

La publicación requiere revisión independiente, pruebas de allow/deny, vigencia y rollback mediante nueva versión. Los caches incluyen digest de policy y contexto de autorización; invalidación y revocación deben tener SLA probado. Fallo, conflicto o policy ausente implica deny. Estos requisitos no están implementados en el baseline.
