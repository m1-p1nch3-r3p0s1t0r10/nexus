# Invariantes arquitectónicos

**Estado:** normativo para el diseño; la implementación debe demostrar cada invariante con pruebas.

Este documento convierte las decisiones arquitectónicas en reglas comprobables. Si una implementación contradice una regla, debe corregirse o registrarse una ADR que explique el cambio.

## 1. Autoridad y límites

1. El Kernel es el único componente autorizado para cambiar estados de dominio.
2. Los agentes producen propuestas, planes y resultados; nunca escriben directamente el estado canónico.
3. La API autentica, valida y delega. No contiene reglas de dominio duplicadas.
4. Los adaptadores traducen protocolos externos; no deciden permisos ni estados.
5. El Policy Engine decide autorización; el runtime aplica aislamiento. Ninguno sustituye al otro.
6. El Event Manager publica hechos ocurridos; no es una fuente alternativa de estado.

## 2. Persistencia y transacciones

- PostgreSQL es la fuente de verdad para proyectos, agentes, misiones, tareas, ejecuciones, permisos, aprobaciones, auditoría y memoria canónica.
- Toda transición de estado y su evento de dominio se confirman en una misma transacción.
- Para entrega fiable a procesos externos, escribir el mensaje outbox en la transacción de negocio. Un dispatcher entrega después con semántica al menos una vez; consumidores deduplican.
- Redis puede perderse y reconstruirse. Ninguna operación se considera persistida si solo existe en Redis.
- Qdrant es un índice derivado. Su indisponibilidad no debe borrar ni invalidar el registro canónico.
- **Objetivo normativo:** Alembic debe ser el mecanismo de evolución del esquema en entornos compartidos, con migraciones revisadas y pruebas de upgrade. **Estado observado:** el repositorio inspeccionado declara la dependencia Alembic, pero no contiene configuración ni scripts de migración; el startup actual ejecuta `Base.metadata.create_all()` sin un control de entorno. Esto es una brecha que debe cerrarse antes de compartir o desplegar el backend. `create_all` no sustituye migraciones.

## 3. Identidad, tenant y autorización

Cada objeto protegido debe tener un propietario/ámbito explícito. Antes de implementar multi-tenancy, los contratos y tablas deben definir cómo se propaga `organization_id` y cómo se valida en cada consulta. No se debe inferir aislamiento por UUID no adivinable.

Toda operación sensible se autoriza en el servidor usando actor, organización, proyecto, recurso, acción, entorno y nivel de riesgo. La autorización se verifica en cada invocación, no solo al registrar una herramienta o conectar una cuenta.

## 4. Ejecución confiable

- Cada intento tiene `execution_id`, número de intento, versión fijada de agente, versión de proyecto, límites y correlación.
- Un lease con vencimiento y heartbeat determina quién puede ejecutar una tarea. La expiración permite recuperación, no prueba por sí sola que el proceso anterior haya muerto.
- El runtime recibe solo contexto y credenciales estrictamente necesarios.
- El runtime no monta el socket Docker, home del host ni secretos globales.
- Red saliente deshabilitada por defecto; allowlist explícita por herramienta y entorno.
- La salida se valida contra schema, criterios y evidencia antes de que el Kernel acepte el resultado.

## 5. Idempotencia y efectos externos

Una clave idempotente se vincula a actor/tenant, operación, recurso, clave y hash canónico del request. Reutilizarla con otro contenido produce conflicto. La reserva ocurre antes del efecto y tiene estados (`in_progress`, `completed`, `failed/retryable`) y vencimiento definidos.

Para un efecto externo con resultado incierto, no se repite a ciegas: se consulta/reconcilia el proveedor o se solicita intervención. Idempotencia HTTP no garantiza idempotencia del proveedor externo.

## 6. Contratos y versionado

- Los contratos de entrada/salida se versionan y validan en los límites.
- Una ejecución fija versiones de proyecto, agente, skill, tool y contrato usados.
- Cambios incompatibles requieren versión mayor o endpoint nuevo; las deprecaciones tienen periodo y fecha de retirada.
- Los campos desconocidos críticos se rechazan; extensiones no críticas van en un namespace explícito.
- Los timestamps se almacenan en UTC y se exponen en ISO-8601.

## 7. Independencia de frameworks y runtimes

- El dominio y Kernel no importan paquetes, tipos ni excepciones de frameworks de agentes.
- Todo runtime se integra mediante contratos versionados propiedad de NEXUS.
- Los adaptadores traducen protocolos y no autorizan operaciones ni mutan estado canónico.
- Runtime Manager solo selecciona adaptadores habilitados y compatibles con capacidades, clasificación, región y policy.
- Herramientas, modelos y memoria se consumen mediante gateways gobernados; no hay acceso directo desde frameworks a stores canónicos.
- Las capacidades específicas se declaran como extensiones versionadas y pueden reducir portabilidad.
- Cambiar runtime no cambia permisos, snapshots ni autoridad de estado.
- Ningún adapter se habilita sin suite de conformidad, revisión de seguridad y aprobación por entorno.

## 8. Evidencia de cumplimiento

| Invariante | Prueba mínima exigida |
|---|---|
| Kernel único escritor | Tests de transición y revisión de acceso a repositorios |
| Evento atómico | Test de rollback: si falla evento, falla transición |
| Outbox durable | Test de caída/reinicio del dispatcher y deduplicación |
| Aislamiento por tenant | Tests negativos cross-tenant en cada recurso |
| Denegación por defecto | Tests sin permiso, permiso vencido y recurso fuera de scope |
| Sandbox | Test de filesystem, red, privilegios y límites |
| Idempotencia concurrente | Dos requests simultáneos producen un solo efecto |
| Memoria canónica | Qdrant caído no impide persistencia ni causa pérdida |
| Versiones fijadas | Ejecución reproducible con manifiestos inmutables |
| Recuperación | Reinicio durante ejecución sin duplicar efectos |

## 9. Cambios a estas reglas

Una excepción requiere ADR con contexto, alternativa, riesgos, migración, impacto de seguridad y fecha de revisión. Una limitación temporal del baseline no se convierte en decisión arquitectónica implícita.
