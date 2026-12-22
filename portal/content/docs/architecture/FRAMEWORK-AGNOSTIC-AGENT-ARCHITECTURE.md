# Arquitectura de agentes independiente de frameworks

**Estado:** normativo para la arquitectura objetivo. **Implementación:** pendiente de SPI ejecutable, adaptadores y pruebas. **ADR:** ADR-008.

## 1. Decisión

NEXUS no requiere ni adopta un framework de agentes obligatorio. Los frameworks son motores opcionales que se conectan mediante adaptadores versionados a contratos propiedad de NEXUS.

El Kernel, dominio, contratos canónicos, políticas, identidad, estado, auditoría, memoria canónica y autorización permanecen bajo control de NEXUS. Un framework puede organizar razonamiento y coordinación interna, pero no adquiere autoridad sobre el sistema.

**Regla normativa:** ningún paquete, tipo, ciclo de vida, estado, objeto de memoria o excepción de un framework externo puede convertirse en dependencia del dominio central o del Kernel.

Se admiten agentes nativos, agentes basados en frameworks, runtimes personalizados, agentes remotos, agentes que utilicen MCP y composiciones híbridas. Los nombres de frameworks son ejemplos de posibles adaptadores, no una selección ni una adopción tecnológica.

## 2. Objetivos y límites

- Sustituir un runtime sin reescribir dominio, Kernel o misiones.
- Ejecutar versiones fijadas con contratos estables y resultados verificables.
- Mantener autorización, límites, presupuestos y auditoría fuera del framework.
- Permitir capacidades específicas mediante extensiones explícitas.
- Verificar compatibilidad con una suite común de conformidad.

No se pretende reducir todos los frameworks a la característica común más pequeña, garantizar migración sin adaptación ni estandarizar el razonamiento interno. Un framework no puede omitir políticas para conservar compatibilidad.

## 3. Responsabilidades

| Componente | Responsabilidad |
|---|---|
| Kernel / Control Plane | Fuente de verdad; valida transiciones, políticas y aceptación de resultados |
| Agent Registry | Identidad, manifiesto, versión y capacidades requeridas/provistas |
| Runtime Manager | Selecciona runtime y adaptador elegible |
| Agent Runtime Contract | API estable para iniciar, observar, cancelar y finalizar ejecuciones |
| Framework Adapter | Traduce contratos NEXUS al framework y viceversa |
| Execution Plane | Claim, lease, fencing, aislamiento, cancelación, límites y recuperación |
| Model Gateway | Modelos, credenciales, privacidad, presupuesto y metering |
| Tool Gateway | Autorización por invocación, schemas, idempotencia y auditoría |
| Memory Manager | ACL, provenance, retrieval y memoria canónica |
| Policy Engine | Autorización por actor, recurso, acción, scope, entorno y riesgo |

El framework controla únicamente su proceso interno dentro de la ejecución asignada. No controla Kernel, scheduler, identidades, permisos ni registros canónicos.

## 4. Arquitectura lógica

    NEXUS CONTROL PLANE
    Kernel | Policy Engine | Agent Registry | Runtime Manager
                         |
              Contratos y envelope autorizado
                         |
                   EXECUTION PLANE
       Lease | Fencing | Sandbox | Limits | Cancellation
                         |
                  AGENT RUNTIME SPI
            +------------+------------+
            |            |            |
         Native      Framework     Remote /
         Runtime     Adapters      Custom
            |            |            |
            +------------+------------+
                         |
             Gateways gobernados de NEXUS
          Model Gateway | Tool Gateway | Memory
                         |
        Providers / MCP / modelos locales / APIs

PostgreSQL permanece canónico; Redis es efímero; índices vectoriales y checkpoints son derivados y versionados. Ningún runtime accede directamente a stores o credenciales privilegiadas.

## 5. Contrato y capacidades

El contrato normativo se define en [Agent Runtime Contracts](../agents/AGENT-RUNTIME-CONTRACTS.md). Todo runtime debe validar manifiestos, aceptar un envelope inmutable, iniciar y observar ejecuciones, emitir eventos normalizados, soportar cancelación, reportar uso y errores, y producir resultados estructurados.

Capacidades opcionales —streaming, checkpoint/resume, handoff, paralelismo, multimodalidad y human-in-the-loop— se declaran explícitamente. No se presumen por el nombre del framework.

Se separan:
- **Core contract:** comportamiento portable obligatorio.
- **Capability extensions:** interfaces opcionales, versionadas y namespaced.

Si una función específica no tiene equivalente común, el adaptador puede exponerla como extensión. Los agentes que dependan de ella dejan de ser portables a runtimes que no la soporten. Nunca se exponen tipos internos del framework en contratos públicos, eventos canónicos o tablas de dominio.

## 6. Manifiesto y selección

Cada agente declara capacidades obligatorias, preferencias, compatibilidad de contrato/adaptador y política de fallback. El Registry valida el manifiesto. Runtime Manager selecciona únicamente adaptadores instalados, habilitados y compatibles, considerando clasificación de datos, región, disponibilidad, coste, latencia, aislamiento, licencia y capacidades.

Un modelo o framework no puede elegirse a sí mismo, ampliar sus capacidades ni activar fallback incompatible. Las preferencias afectan ranking, nunca autorización.

## 7. Estado, memoria y checkpoints

El estado de misión, tarea, ejecución, aprobación, permisos y resultado aceptado pertenece a NEXUS. El historial interno del framework no es automáticamente memoria canónica. El acceso a memoria ocurre mediante Memory Gateway con scope autorizado.

Los checkpoints son artefactos de runtime con versión, cifrado, ACL, TTL y referencia al runtime/schema de origen. No son portables salvo que exista formato explícito de exportación/importación y pruebas. Ante incompatibilidad, reanudar desde un límite seguro o iniciar un nuevo intento conforme a política; nunca reinterpretar bytes desconocidos.

## 8. Seguridad

Prompts, outputs, tool calls, mensajes remotos, checkpoints y metadatos del framework son datos no confiables. El adaptador no es una frontera de seguridad.

Controles obligatorios: deny-by-default; autorización por invocación; identidad efímera por ejecución; credenciales por referencia y mínimo privilegio; límites de red/filesystem/CPU/RAM/tiempo/tokens/coste; sin Docker socket, host mounts ni secretos globales; schemas y payloads validados; idempotencia y reconciliación; aprobación humana para acciones sensibles; auditoría; cancelación y revocación verificables.

## 9. Fallos y migración

Errores normalizados: invalid_request, unsupported_capability, policy_denied, rate_limited, provider_unavailable, timeout, cancelled, resource_exhausted, runtime_crash, invalid_output y unknown_outcome.

Execution Plane decide retry y reconciliación. Cambiar runtime entre intentos requiere preservar snapshots, comprobar manifiesto/capacidades, clasificación, región y presupuesto, decidir explícitamente la compatibilidad del checkpoint, registrar runtime/adaptador/modelo/toolset de cada intento y ejecutar pruebas de aceptación. No cambiar runtime durante un intento activo ni usar fallback silencioso.

## 10. Observabilidad

Registrar runtime lógico, adapter ID/versión, framework/versión cuando aplique, contrato, extensiones, manifiesto, build digest, modelo y toolset fijados, consumo, errores, correlation ID y outcome. Minimizar y redactar datos internos del framework.

La auditoría debe responder quién seleccionó el runtime, por qué era elegible, qué versión ejecutó, qué capacidades utilizó y qué evidencia justificó aceptar o rechazar el resultado.

## 11. Criterios de aceptación

- Dominio y Kernel funcionan en tests sin instalar frameworks externos.
- Dos adaptadores distintos pueden ejecutar un agente portable contra el core contract.
- Ningún adaptador puede mutar estado canónico ni saltarse gateways/policies.
- Capacidades ausentes bloquean la ejecución antes del inicio.
- Salidas inválidas o fuera de límites son rechazadas.
- Cancelación, fencing, retry e idempotencia siguen bajo Execution Plane.
- Auditoría identifica runtime y adapter exactos.
- Cambio de runtime no altera permisos ni clasificación.
- Suite de conformidad se ejecuta en CI para cada adaptador.

Esta especificación no demuestra que SPI, Runtime Manager, sandbox, adaptadores, checkpoints portables o ejecución multi-framework ya existan. Su implementación exige PRs y pruebas verificables.
