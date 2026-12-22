# Gobierno obligatorio de implementación

**Estado:** normativo para todo cambio nuevo.

Este documento convierte la arquitectura, el modelo de amenazas, los invariantes y los release gates en controles del ciclo de desarrollo. Aplica a código, infraestructura, contratos, prompts, manifiestos, políticas y documentación. No declara implementados los controles que todavía no existen.

## 1. Jerarquía de autoridad

Ante contradicciones, resolver en este orden y registrar un ADR cuando cambie una decisión: (1) ADR aprobado; (2) invariantes arquitectónicos; (3) contratos de dominio/API y políticas de seguridad; (4) requisitos del producto; (5) backlog del sprint; (6) notas y ejemplos. El estado real del código se documenta en `IMPLEMENTATION-STATUS.md`; nunca inferir implementación a partir del diseño.

## 2. Flujo obligatorio por cambio

1. **Definir:** enlazar requisito, riesgo, sprint y criterio de aceptación. Identificar comportamiento normal, límites, fallos y efectos secundarios.
2. **Diseñar:** comprobar invariantes, límites de confianza, datos afectados, permisos, idempotencia, concurrencia y compatibilidad. Crear/actualizar ADR si la decisión es nueva o cambia.
3. **Implementar:** mantener al Kernel como autoridad de estados; usar transacciones y contratos tipados; no confiar en salida de modelos, manifiestos ni argumentos de herramientas sin validación.
4. **Probar:** añadir pruebas positivas, negativas, de límites, concurrencia y recuperación según el riesgo. Las pruebas deben fallar ante la regresión que pretenden evitar.
5. **Documentar:** actualizar API/OpenAPI, arquitectura, threat model, runbooks, changelog y estado de implementación cuando aplique.
6. **Revisar:** revisión independiente para cambios de seguridad, permisos, ejecución de herramientas, aislamiento, persistencia o migraciones.
7. **Evidenciar:** asociar resultados a un SHA de commit y workflow. Sin evidencia no se marca `verified`.

## 3. Estados permitidos

| Estado | Significado | Evidencia mínima |
|---|---|---|
| `planned` | Diseñado, sin implementación | requisito/ADR/backlog |
| `in_progress` | Trabajo iniciado | PR o rama y alcance |
| `implemented` | Código integrado, aún no validado completamente | commit y revisión de código |
| `verified` | Criterios probados en entorno definido | commit, workflow, tests y resultados |
| `blocked` | No puede avanzar por dependencia/riesgo | causa, responsable y condición de desbloqueo |
| `deprecated` | Ya no debe usarse | reemplazo y plan de retirada |

No usar `complete`, `production-ready` ni equivalentes como sinónimo de `implemented`. Un control documentado pero no aplicado debe figurar como pendiente.

## 4. Controles transversales obligatorios

- **Kernel y dominio:** toda transición pasa por el Kernel; validar máquina de estados, ownership, dependencias y concurrencia. Ningún agente modifica directamente el estado global.
- **Persistencia:** PostgreSQL es la fuente canónica. Cambios de esquema requieren Alembic, upgrade desde cero y desde versión soportada, y prueba de compatibilidad. Redis es efímero; Qdrant es índice reconstruible.
- **Eventos:** cuando una mutación requiera evento, cambio y evento deben ser atómicos. Para publicación asíncrona durable, usar outbox; no presentar el registro actual de eventos como bus durable.
- **Idempotencia:** antes de habilitar acciones externas, implementar reserva atómica de claves, conflicto por hash distinto, recuperación de reservas y reconciliación. El baseline no contiene ledger/Idempotency-Key ni ofrece garantía de deduplicación; no atribuirle una carrera específica a una implementación inexistente.
- **Agentes/modelos:** entradas y salidas no confiables; validar schema, límites, procedencia y permisos. El prompt no es una frontera de seguridad.
- **Herramientas/runtime:** deny-by-default, allowlist, identidad de ejecución acotada, secretos por referencia, límites efectivos y aislamiento comprobado. Un manifiesto declarativo no es enforcement.
- **Multi-tenancy:** cada lectura/escritura debe comprobar tenant y autorización; añadir pruebas negativas cross-tenant. No declarar aislamiento hasta probarlo en todas las rutas y trabajos asíncronos.
- **Observabilidad:** correlación de misión, tarea, agente, ejecución y tool call; redactar secretos y datos sensibles.
- **Cambios de API:** compatibilidad, versionado, paginación, límites, errores uniformes y OpenAPI actualizada.

## 5. Matriz mínima de pruebas por tipo de cambio

| Cambio | Pruebas requeridas |
|---|---|
| Estado/Kernel/DAG | transiciones válidas e inválidas, dependencias, ciclos, concurrencia |
| DB/modelos/migraciones | upgrade limpio, upgrade desde versión soportada, drift y rollback/restore cuando aplique |
| API | contrato, authz positiva/negativa, validación, límites, errores y paginación |
| Idempotencia/eventos | duplicados concurrentes, payload conflictivo, atomicidad y recuperación |
| Agentes/prompts/modelos | schema inválido, prompt injection, salida excesiva, timeout y presupuesto |
| Tools/runtime | tool no permitida, acceso a secretos, red, filesystem, límites y cancelación |
| Multi-tenant | acceso cruzado denegado en API, workers, memoria, eventos y artefactos |
| Portal/SDK | typecheck, build, navegación, contratos y compatibilidad |

## 6. Evidencia requerida en cada Pull Request

Cada PR debe incluir:

- requisito/issue y sprint;
- resumen de diseño y ADR relacionado (o `N/A` justificado);
- archivos/contratos afectados y migraciones;
- riesgos y controles de seguridad;
- pruebas ejecutadas con comandos y resultado;
- lint, typecheck y build aplicables;
- impacto operativo, configuración y rollback;
- documentación y changelog actualizados;
- limitaciones conocidas;
- SHA y enlace al workflow una vez ejecutado.

No aceptar afirmaciones como “tests pasan” sin indicar qué suite se ejecutó y en qué entorno. No marcar pruebas no ejecutadas como aprobadas.

## 7. Bloqueadores de merge

Bloquear el merge si ocurre cualquiera de estos casos: secretos o credenciales; bypass del Kernel; autorización ausente en una ruta protegida; fuga cross-tenant; ejecución arbitraria o escape de sandbox; migración destructiva sin plan; evento requerido no atómico; duplicación de efecto externo; test crítico fallido; contrato incompatible sin versionado; o documentación que declare como operativo algo no implementado.

Las excepciones requieren aprobación explícita, justificación, alcance, mitigación, responsable y fecha de expiración. Una excepción no convierte un gate fallido en aprobado.

## 8. Cierre de sprint

Un sprint solo puede cerrarse cuando todos sus criterios de aceptación tienen evidencia, los defectos críticos están resueltos, el estado real está actualizado y existe un registro de ejecución basado en `../templates/SPRINT-EXECUTION-RECORD.md`. El cierre de sprint no autoriza promoción a producción: se aplican por separado los [Release Gates](../delivery/RELEASE-GATES.md).