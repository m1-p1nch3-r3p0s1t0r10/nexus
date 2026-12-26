# Contratos de Agent Runtime

**Estado:** especificación normativa objetivo; schemas ejecutables y SDK pendientes.  
**Relacionado:** [Framework-Agnostic Agent Architecture](../architecture/FRAMEWORK-AGNOSTIC-AGENT-ARCHITECTURE.md), ADR-008 y [Agent Contract](AGENT-CONTRACT.md).

## 1. Propósito y principios

Definir la frontera estable entre NEXUS y cualquier proceso que ejecute un agente. Los contratos son propiedad de NEXUS, versionados y neutrales al lenguaje/framework. JSON/HTTP, gRPC o IPC son transportes posibles; el transporte no cambia la semántica.

Se estandarizan identidad, contexto autorizado, capacidades, ciclo de vida, eventos, errores y resultados observables; no el razonamiento interno.

Principios obligatorios:
1. Schemas explícitos, tipados, versionados y validados en ambos lados.
2. Identificadores y snapshots inmutables por ejecución.
3. Sin credenciales en payloads; solo referencias efímeras.
4. Acceso únicamente a herramientas, memoria y contexto autorizados.
5. Runtime produce propuestas/resultados; Kernel decide transiciones.
6. Ningún tipo o excepción de framework cruza esta frontera.
7. Campos críticos desconocidos se rechazan; extensiones usan namespaces.
8. Límites de tamaño, profundidad, cardinalidad, tiempo y frecuencia.

## 2. Agent Manifest

Campos conceptuales requeridos:
- manifest_version, agent_id, agent_version;
- name, role, purpose;
- input_schema, output_schema;
- capabilities;
- runtime.requirements y runtime.preferences;
- runtime.compatibility para contratos y extensiones;
- model_profile_ref, tool_profile_ref, memory_policy_ref;
- limits: iteraciones, duración, tokens, coste y concurrencia;
- evaluation_profile_ref.

El manifiesto no contiene secretos, API keys ni permisos autoasignados. Declarar una capacidad no concede autorización. Los permisos efectivos se resuelven en NEXUS.

## 3. Execution Envelope

NEXUS crea y autentica el sobre. El runtime no puede sustituir sus campos:

    {
      "contract": "nexus.agent-runtime/v1",
      "execution_id": "uuid",
      "attempt_id": "uuid",
      "fencing_token": 17,
      "task_id": "uuid",
      "mission_id": "uuid",
      "project_id": "uuid",
      "agent": {
        "id": "agent-id",
        "version": "1.2.0",
        "manifest_digest": "sha256:..."
      },
      "runtime": {
        "adapter_id": "adapter-id",
        "adapter_version": "1.0.0",
        "profile": "runtime-profile"
      },
      "deadline": "2026-12-22T20:00:00Z",
      "correlation_id": "uuid",
      "input": {},
      "context_refs": [],
      "tool_grants": [],
      "memory_scope_refs": [],
      "model_profile_ref": "model-profile-id",
      "budget": {
        "max_iterations": 8,
        "max_duration_seconds": 300,
        "max_input_tokens": 20000,
        "max_output_tokens": 4000,
        "max_cost": {"amount": 1.0, "currency": "USD"}
      },
      "required_capabilities": ["tools.invoke.v1"],
      "extensions": {}
    }

Ejemplo ilustrativo: schemas reales deberán fijar formatos, firmas, tamaños y validaciones. Grants y referencias no son secretos reutilizables; cada operación se autoriza nuevamente.

## 4. Interfaz mínima

Semántica equivalente requerida, independiente del lenguaje:

    RuntimeAdapter
      describe() -> RuntimeDescriptor
      validate(manifest, contract_version) -> ValidationReport
      start(execution_envelope) -> RuntimeHandle
      stream(handle) -> EventStream
      cancel(handle, reason, deadline) -> CancellationReport
      inspect(handle) -> RuntimeStatus
      terminate(handle) -> TerminationReport

Start debe ser idempotente para la misma clave de inicio y attempt. Stream puede no emitir contenido si no se declara esa capacidad. Cancel es cooperativo primero y forzado según política después. Terminate no equivale a aceptar el resultado.

## 5. Eventos normalizados

Todo evento incluye event_id, contract_version, execution_id, attempt_id, sequence, occurred_at, correlation_id y type.

Tipos mínimos:
- runtime.started
- agent.progress
- agent.message (opcional, saneado y limitado)
- tool.requested
- tool.completed
- approval.requested
- checkpoint.created (si la extensión está habilitada)
- usage.reported
- runtime.warning
- runtime.completed
- runtime.failed
- runtime.cancelled

tool.requested es una solicitud, no una autorización. NEXUS valida identidad, grant, policy, schema, presupuesto e idempotencia antes de ejecutar. Eventos duplicados se deduplican; los eventos no mutan estado por sí solos.

## 6. Resultado normalizado

Incluye execution_id, attempt_id, fencing_token, contract_version, status, timestamps, summary saneado, output validable, artifact_refs con checksum/MIME/tamaño/ACL, evidence_refs, usage, warnings, error normalizado y extensions.

`artifact_refs` son propuestas del runtime: sus campos de owner, tenant, clasificación, ACL, checksum declarado o URL no se consideran autoridad. NEXUS obtiene el objeto por un canal de staging autorizado y calcula/valida digest, tamaño y MIME; aplica clasificación, escaneo requerido y ACL server-side antes de promover una versión inmutable. El runtime nunca puede publicar directamente en el namespace canónico ni convertir un resultado en visible para otros principals.

Estados propuestos del resultado de runtime: `succeeded`, `failed`, `cancelled`, `timed_out`, `rejected` y `unknown` (`unknown_outcome` en errores). Son observaciones del proceso, no estados de Task ni de Execution. `succeeded` conduce a validación; solo el Kernel puede aceptar el resultado y cerrar la Execution. `failed`, `cancelled`, `timed_out` y `rejected` se registran en el Attempt y la policy determina si la Execution termina o pasa a `RETRY_WAIT`. `unknown`/`unknown_outcome` debe quedar como `OUTCOME_UNKNOWN`, con efectos externos bloqueados para retry hasta completar reconciliación. `EXPIRED` es un estado del Control Plane previo al inicio y nunca lo declara el runtime. El runtime no declara una Task completada ni cambia estado de negocio. Kernel acepta, rechaza o solicita corrección según criterios y policy.

## 7. Errores y retry

| Código | Significado | Tratamiento por defecto |
|---|---|---|
| invalid_request | Sobre/schema inválido | No retry |
| unsupported_capability | Capacidad requerida ausente | Resolver selección |
| policy_denied | Operación denegada | No retry |
| rate_limited | Límite temporal | Según Retry-After y policy |
| provider_unavailable | Proveedor no disponible | Condicional |
| timeout | Deadline excedido | Reconciliar efectos |
| cancelled | Cancelación solicitada | No retry |
| resource_exhausted | Límite de runtime/budget | No retry automático |
| runtime_crash | Proceso terminó inesperadamente | Nuevo attempt condicional |
| invalid_output | Resultado inválido | No aceptar |
| unknown_outcome | Efecto posiblemente realizado | Reconciliar; nunca retry ciego |

La clasificación del runtime es observación; Execution Plane aplica la política de reintento. Un nuevo retry técnico crea otro `attempt_id` dentro de la misma `execution_id`; replanificación o cambio de snapshot requiere una nueva Execution. Nunca reabrir un Attempt terminal.

## 8. Extensiones y versionado

Extensiones namespaced y versionadas pueden incluir streaming.v1, checkpoint.v1, handoff.v1, parallelism.v1, multimodal.v1 y human-review.v1. Son ejemplos, no adopciones.

Capacidades requeridas ausentes bloquean ejecución. Preferencias solo afectan ranking. Extensiones desconocidas se ignoran únicamente si son opcionales. Cada ejecución fija versiones exactas de contratos, adapter, runtime, agente y extensiones. Cambios incompatibles requieren major y matriz de compatibilidad; no inferir compatibilidad por nombre o versión aproximada del framework.

## 9. Seguridad

Autenticar runtime con identidad efímera ligada a execution_id y attempt_id. Autorizar cada llamada. Proteger integridad del envelope/eventos, limitar replay, validar secuencias/fencing, usar TLS en red y redactar prompts, outputs y datos personales de logs. Runtime no recibe secretos globales ni acceso directo a stores canónicos.

## 10. Suite mínima de conformidad

- Manifiesto y capability negotiation válidos/ inválidos.
- Envelope alterado, vencido o con firma inválida rechazado.
- Start duplicado no crea segundo proceso.
- Eventos duplicados no duplican efectos.
- Tool request sin grant, grant vencido o de otro scope denegado.
- Output fuera de schema/tamaño rechazado.
- Fencing obsoleto no confirma resultado.
- Cancelación termina proceso y revoca credenciales.
- Crash/timeout activa reconciliación antes de retry.
- Budget excedido bloquea nuevas llamadas.
- Logs no exponen secretos ni contenido sensible.
- Runtime sin capacidad requerida no inicia.
- Compatibilidad contractual demostrada por matriz y tests.

Cada ejecución de suite produce evidencia versionada con adapter, commit, contract versions y resultados. Una demo manual no es suficiente.

## 11. Implementación incremental

1. Publicar schemas versionados y fixtures.
2. Implementar Native Runtime de referencia sin framework.
3. Crear adapter de ejemplo aislado.
4. Ejecutar suite contra ambos.
5. Integrar Runtime Manager y registry de adapters.
6. Añadir otro adapter solo si existe necesidad y pruebas.
7. Posponer migración/checkpoints avanzados hasta disponer de evidencia.

No es necesario instalar ni seleccionar hoy un framework externo.


## 12. Secuencia y entrega de eventos del runtime

La secuencia del Execution Envelope es monotónica dentro de cada `attempt_id`; el runtime no puede reiniciarla ni reutilizarla con otro Attempt. NEXUS valida identidad, fencing token, contrato y secuencia antes de aceptar un evento. Duplicados con el mismo event ID/hash son idempotentes; mismo ID con contenido distinto se rechaza y audita. Los gaps se tratan según el tipo de evento: eventos de progreso pueden tolerar pérdida/reordenamiento si el contrato lo declara; eventos que representen una transición o efecto requieren reconciliación y no se aplican fuera de orden.

Los eventos emitidos por el runtime son observaciones/solicitudes, no DomainEvents confirmados. Kernel valida y decide si una observación produce transición canónica; la persistencia de esa transición y su OutboxMessage sigue el contrato transaccional de API/Event Contracts. No confundir stream de runtime, DomainEvent, OutboxMessage y entrega al consumidor.

La desconexión del stream no demuestra que el runtime haya terminado. NEXUS consulta/termina el RuntimeInstance, reconcilia operaciones en curso y registra un outcome explícito. Los checkpoints y replay solo están disponibles cuando la extensión está negociada y el snapshot/adapter garantizan compatibilidad; nunca reproducir efectos externos sin idempotencia o reconciliación.

## 13. Seguridad de herramientas y contexto delegado

El Execution Envelope no concede por sí mismo permiso para invocar herramientas. Cada ToolInvocation referencia un contexto de autorización verificable y de corta duración que preserve actor_principal, workload_principal, effective_principal, delegation_chain, tenant_id, audience, scopes, resource, purpose, policy_version, expires_at y correlation/causation IDs. El contexto se origina en NEXUS, no en el agente, runtime, prompt o metadata MCP.

El adapter verifica integridad, audience, expiración y estado de revocación; el Tool Gateway reevalúa autorización al ejecutar el efecto. Los permisos efectivos son la intersección de grants del actor, workload, delegación y policy. No se transfieren bearer tokens del portal ni credenciales humanas. El runtime recibe únicamente referencias a credenciales efímeras por operación, nunca secretos globales.

El manifiesto de runtime/adapter fija versión, digest de schemas y capacidades; cualquier cambio requiere nueva conformidad. Las salidas de runtime/tool/MCP son datos no confiables, con provenance y clasificación preservadas; no pueden alterar policy, contexto, scopes ni estado canónico. El adapter no resuelve URLs ni destinos fuera de la política de egress del Tool Gateway.

La suite de conformidad añade: token cross-audience; delegación vencida/revocada; principal/tenant spoofing; digest/schema alterado; output con prompt injection; intento SSRF y redirect; egress bloqueado; secreto canario; kill switch y revocación durante ejecución.
