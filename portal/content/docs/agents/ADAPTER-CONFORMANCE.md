# Estándar de conformidad de adaptadores de runtime

**Estado:** normativo para adaptadores futuros. **Implementación:** suite automatizada pendiente.

## 1. Propósito

Ningún adaptador se habilita para cargas reales solo por compilar o ejecutar una demo. Debe superar pruebas comunes, revisión de seguridad y registro de compatibilidad.

## 2. Estados de un adaptador

- proposed: diseño en evaluación.
- development: implementación no habilitada para cargas reales.
- conformance-passing: suite aprobada para commit y versión identificados.
- security-reviewed: threat review y controles revisados.
- enabled: habilitado explícitamente por entorno/policy.
- deprecated: no acepta nuevas asignaciones; tiene ruta de salida.
- disabled: bloqueado para nuevas ejecuciones.

conformance-passing no implica enabled. La habilitación requiere policy, responsable y entorno.

## 3. Descriptor requerido

Cada adaptador publica ID/versión, contrato core, extensiones soportadas, framework/runtime y rangos exactos, modalidades, límites, streaming, cancelación, checkpoints, handoffs, paralelismo, formato de checkpoint, requisitos de red/CPU/memoria/filesystem, regiones/clasificación permitidas, modelo de aislamiento, política de logs/retención/redacción, dependencias/licencia/SBOM, errores y reconciliación.

No declarar capacidades parcialmente funcionales sin identificarlas como limitadas.

## 4. Matriz de pruebas

| Área | Pruebas requeridas |
|---|---|
| Contratos | Schemas válidos/ inválidos, campos críticos desconocidos, límites |
| Identidad | Aislamiento entre ejecuciones; rechazo de credenciales ajenas |
| Autorización | Grant ausente, vencido, revocado o fuera de scope |
| Estado | Adapter no puede mutar estado canónico |
| Concurrencia | Start/eventos duplicados, orden y fencing |
| Cancelación | Cooperativa, forzada, timeout y revocación |
| Resiliencia | Crash, restart, proveedor caído y outcome desconocido |
| Presupuesto | Tokens, coste, duración, llamadas y concurrencia excedidos |
| Datos | Redacción, ACL, clasificación, región y retención |
| Artefactos | MIME, checksum, tamaño, ACL y referencia |
| Observabilidad | Correlation IDs, errores normalizados y ausencia de secretos |
| Compatibilidad | Capacidades declaradas frente a pruebas reales |

## 5. Aislamiento

Un adapter revisado no convierte en confiable la carga de agente/framework. El adaptador no obtiene privilegios adicionales por envolver un framework.

Separar proceso, identidad, filesystem, red y credenciales. Prohibir acceso directo a bases de datos, Redis, Qdrant, Docker socket y credenciales globales. Las llamadas pasan por gateways con autorización por operación. Plugins de terceros requieren revisión de dependencias, licencia, CVE, SBOM y cadena de suministro.

## 6. Activación y rollback

Activación por adapter/version/entorno requiere:
1. suite de conformidad verde;
2. security review aprobada;
3. descriptor y matriz publicados;
4. presupuesto y límites configurados;
5. observabilidad y alertas;
6. canary o carga sintética sin datos sensibles;
7. aprobación del responsable del entorno.

Rollback deshabilita nuevas asignaciones, preserva auditoría y permite terminar/reconciliar ejecuciones existentes. No borrar checkpoints o resultados necesarios para auditoría.

## 7. Evidencia

Cada release adjunta commit/build digest, versión de contrato y descriptor, resultados de suite, SBOM y análisis de vulnerabilidades, threat review, entornos habilitados, límites, aprobador y plan de rollback.

Sin evidencia, el estado máximo es development.
