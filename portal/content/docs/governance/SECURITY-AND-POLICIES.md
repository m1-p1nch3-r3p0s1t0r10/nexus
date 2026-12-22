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
