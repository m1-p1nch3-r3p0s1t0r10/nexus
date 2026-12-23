# Integración y extensibilidad de NEXUS AI

**Estado:** arquitectura objetivo; conectores y SDK se habilitan por etapas y revisión.

## 1. Principios

Las extensiones conectan capacidades sin transferir autoridad. Contratos NEXUS son la frontera estable; proveedores, frameworks, runtimes y protocolos son detalles sustituibles. Ninguna integración es obligatoria para operar el Kernel.

## 2. Tipos de extensión

- **Agent Runtime Adapter:** ejecuta agentes mediante contratos versionados.
- **Model Provider Adapter:** traduce peticiones al proveedor de inferencia.
- **Tool Adapter:** expone una operación validada al Tool Gateway.
- **MCP Adapter:** traduce recursos/herramientas MCP sin delegar autorización.
- **Storage Adapter:** almacena artefactos y snapshots.
- **Identity Adapter:** verifica identidades y tokens externos.
- **Event/Channel Adapter:** entrega notificaciones o eventos a sistemas externos.
- **Evaluation Adapter:** integra verificadores/datasets externos.

## 3. Descriptor de extensión

Cada extensión declara ID, owner, versión semver, contract versions, capabilities requeridas/provistas, permisos solicitados, scopes de datos, endpoints, red/egress, dependencias, licencia, SBOM, límites, telemetría, política de actualización, soporte, lifecycle y compatibilidad.

No se acepta una extensión cuyo descriptor se autoasigne privilegios. El Policy Engine calcula permisos efectivos.

## 4. Ciclo de vida

proposed → reviewed → development → conformance-passing → security-reviewed → enabled → deprecated → disabled/retired.

Conformance y security review son estados distintos. Enabled requiere aprobación por entorno, propietario, límites y monitorización. Retirar una extensión bloquea nuevas asignaciones y define cómo finalizar/reconciliar operaciones existentes.

## 5. Versiones y compatibilidad

Fijar versiones exactas por ejecución. Publicar matriz de compatibilidad, política de deprecación y migración. No actualizar automáticamente extensiones críticas en producción. Cambios incompatibles requieren major o nueva versión de contrato.

## 6. Límites de confianza

Todo output de proveedor, servidor MCP, runtime y conector es no confiable. Las llamadas pasan por gateway con schema validation, authorization, rate limit, timeout, idempotency, audit y redacción. No permitir acceso directo a DB, colas o credenciales globales.

## 7. Aislamiento y supply chain

Aislar procesos y red; fijar dependencias; escanear vulnerabilidades; revisar licencias; generar SBOM; verificar procedencia y firma de artefactos cuando esté disponible. No ejecutar extensiones de terceros con privilegios del host.

## 8. SDK y CLI

SDK Python/TypeScript y CLI futuros deben consumir APIs públicas, respetar autenticación, scopes, paginación, idempotencia, errores y versionado. No ofrecer acceso privilegiado a stores internos ni saltarse el Kernel.

## 9. Criterios de aceptación

Cada extensión tiene descriptor versionado, tests de contrato, tests negativos de permisos, threat review, SBOM/dependencias, límites configurados, observabilidad, owner y procedimiento de desactivación. La conexión de un proveedor no equivale a habilitarlo para todos los proyectos.
## 10. Gobierno de conectores, frameworks y motores de workflow

Toda integración sigue un único ciclo de vida normativo: proposed → reviewed → development → conformance-passing → security-reviewed → enabled → deprecated → disabled/retired (véase §4). No se introduce una segunda máquina de estados. El registro identifica owner, versión, scopes, clasificación de datos, entornos permitidos, límites, región, dependencias, licencia, riesgos, evidencia de conformidad y procedimiento de revocación.

### 10.1 Evaluación mínima
- Compatibilidad con contratos NEXUS y pruebas de conformidad.
- Autorización por operación y separación entre identidad humana y service identity.
- Aislamiento de red, filesystem, procesos y secretos.
- Manejo de timeout, retry, duplicados, cancelación y resultados inciertos.
- Telemetría, redacción, coste y límites.
- Versionado, compatibilidad, rollback y desactivación.
- Licencias, SBOM, procedencia, vulnerabilidades y mantenimiento.
- Portabilidad de datos y estrategia de salida.

### 10.2 Conectores MCP y herramientas
MCP es un protocolo de interoperabilidad, no un sistema de autorización. Tool Gateway valida identidad, tenant, proyecto, herramienta, operación, recurso, schema, clasificación, presupuesto y riesgo en cada invocación. Los scopes anunciados por un servidor MCP no amplían los permisos del actor. El resultado de una herramienta es dato no confiable, se valida contra contrato y se registra con correlation/causation IDs. Credenciales temporales se entregan solo para la operación autorizada.

### 10.3 Motor durable y frameworks
Un motor durable y un framework de agentes son categorías distintas: el primero coordina persistencia/reanudación de workflows; el segundo organiza razonamiento dentro de un intento. Ambos son adapters opcionales. La adopción requiere ADR independiente y no cambia la autoridad del Kernel ni la propiedad canónica de datos.
