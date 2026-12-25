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

## 11. Adaptador de compositor de inferencia

Un compositor de inferencia es una extensión opcional del Model Gateway, no un Agent Runtime ni un motor durable de workflows. Puede seleccionar y coordinar motores que ejecutan modelos; no planifica misiones, no asigna agentes, no ejecuta herramientas y no cambia el estado canónico.

### 11.1 Descriptor específico
Además del descriptor general de extensión, debe declarar:
- proveedor/compositor, versión, digest y contrato NEXUS;
- endpoints registrados y destinos de red permitidos;
- engines, modelos, versiones, formatos y hardware comprobados;
- modalidades, contexto, streaming, cancelación, límites y modos efectivos;
- soporte real de discovery, proxy, inferencia gestionada, composición de capas, decodificación especulativa y transferencia de estado, cada uno por separado;
- restricciones de tokenizer, arquitectura y formato de estado;
- telemetría, modo degradado, fallback, procedimiento de apagado y evidencia de paridad.

Una etiqueta de compatibilidad OpenAI no acredita capacidades avanzadas. Una lista de motores soportados por el proyecto externo no acredita conformidad de cada motor ni mejora en el hardware de NEXUS.

### 11.2 Protocolo externo opcional
[OECP-1](https://github.com/joshuaswarren/neuralsplice/blob/main/docs/standard/SPEC.md) puede evaluarse como extensión de interoperabilidad para discovery, capacidades, ejecución y transferencia de estado. La especificación pública se identifica como propuesta preliminar (*Draft Proposal*); NEXUS no la adopta como contrato normativo ni exige que los proveedores la implementen. El adapter debe fijar versión, subconjunto soportado, negociación, errores, límites y pruebas de conformidad. Las extensiones desconocidas o no verificadas se rechazan de forma segura.

### 11.3 Pruebas adicionales de conformidad
- El destino no puede ser alterado por prompt, agente o usuario sin autorización.
- Se rechazan hosts/puertos fuera de allowlist y destinos internos no aprobados.
- El adapter no obtiene permisos de tools ni credenciales del host.
- Un modo proxy se identifica como proxy y no como aceleración.
- Una ruta optimizada demuestra paridad contra referencia y benchmark pareado.
- Fallback respeta clasificación, región, presupuesto y consentimiento.
- Timeout, cancelación, crash, respuesta parcial y estado incierto se reconcilian.
- Deshabilitar el adapter permite continuar con un Provider Adapter directo sin alterar estado canónico.

### 11.4 Evidencia y activación
La evidencia incluye commit y artefacto fijados, versiones de motores, modelo y cuantización, hardware, configuración, dataset, métricas, pruebas negativas, SBOM, licencias, threat review y plan de rollback. La habilitación es por entorno y perfil; discovery no habilita tráfico. La evaluación de NeuralSplice se mantiene como `proposed` hasta completar estas pruebas y ADR-012.

## 11. Frontera de red, identidad y procedencia de extensiones

Los adapters y conectores no pueden abrir conexiones arbitrarias desde el proceso de control. Toda salida de red pasa por un egress boundary con deny-by-default, allowlist por operación, validación DNS/IP en el momento de conexión, bloqueo de redes privadas/link-local/metadata, validación de redirects y límites de protocolo/puerto. La validación de URL en el registro no sustituye la validación por conexión; se deben prevenir SSRF y DNS rebinding.

La identidad del servidor externo se verifica por TLS y endpoint aprobado; cuando exista distribución firmada, se valida firma/provenance y digest. Versiones, schemas, manifests, imágenes y dependencias quedan fijados por ejecución. Cambios de identidad, digest, capabilities o scopes reinician revisión y conformidad. Los conectores MCP no reciben autoridad por descubrimiento ni por aparecer en catálogo.

Cada adapter declara separación de actor humano, workload y principal efectivo, audiences, scopes, TTL, datos que procesa, destinos, subprocesadores y política de retención. Las credenciales se obtienen por referencia y se inyectan para una operación; jamás se comparten entre tenants ni se pasan al prompt. Resultados y artefactos mantienen provenance y clasificación; transferirlos a otro proveedor o destino requiere una nueva decisión de policy.

La aceptación exige pruebas de endpoint spoofing, certificado/credencial revocados, schema/manifest drift, SSRF/DNS rebinding/redirect, egress no autorizado, prompt injection en outputs, secret canaries, aislamiento real y kill switch. Estos controles permanecen objetivo/planned; no se afirma que los adapters existentes los apliquen.
