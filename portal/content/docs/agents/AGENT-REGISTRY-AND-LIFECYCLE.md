# Agent Registry, identidad y ciclo de vida

**Estado:** especificación objetivo; no existe un Registry ejecutable ni un lifecycle completo demostrado en el baseline inspeccionado.  
**Autoridad:** NEXUS Kernel/Control Plane.  
**Relacionado:** [Agent System](AGENT-SYSTEM.md), [Agent Runtime Contracts](AGENT-RUNTIME-CONTRACTS.md), [Adapter Conformance](ADAPTER-CONFORMANCE.md), [Framework-Agnostic Agent Architecture](../architecture/FRAMEWORK-AGNOSTIC-AGENT-ARCHITECTURE.md), [Domain Model](../architecture/DOMAIN-MODEL.md).

## 1. Propósito y límites

El Agent Registry es el catálogo canónico de identidades lógicas de agente, manifiestos inmutables, versiones, capacidades declaradas, evidencia de validación, ownership y estado de publicación. No ejecuta agentes, no concede permisos y no sustituye Runtime Manager, Policy Engine, Execution Plane ni Tool Gateway.

El Registry pertenece a NEXUS. Los manifiestos pueden almacenarse como archivos versionables en Git para revisión y distribución, pero la autoridad de identidad, aprobación, revocación y asignación en tiempo de ejecución debe ser validada por el Control Plane. Un archivo YAML, una skill, una etiqueta `active` o una firma válida no constituye por sí sola autorización para ejecutar.

Reglas:
1. Identidad lógica, versión de manifiesto, runtime/adaptador y ejecución son entidades distintas.
2. Toda ejecución fija una versión inmutable y su digest; nunca resuelve silenciosamente a `latest`.
3. Las capacidades declaradas son claims sujetos a validación y conformance, no permisos.
4. El Kernel resuelve la elegibilidad y la autorización vigente en cada asignación e invocación.
5. Un agente externo o framework no puede registrar, aprobar, activar ni ampliar sus propios privilegios.
6. Un cambio de prompt, instrucciones, schemas, herramientas, modelo, política de memoria, límites o runtime compatibility produce una nueva versión.
7. La retirada/revocación impide nuevas asignaciones; las ejecuciones activas se cancelan o reconcilian conforme a policy, sin borrar evidencia.

## 2. Modelo de identidad y ownership

| Concepto | Propósito | Inmutable |
|---|---|---|
| AgentIdentity | Identidad lógica estable del agente dentro de un tenant/namespace | Sí; no se reutiliza |
| AgentVersion | Versión publicada de un manifiesto | Sí |
| AgentManifest | Configuración declarativa completa, canonicalizada | Sí por versión |
| ManifestDigest | SHA-256 del contenido canonicalizado y referencias fijadas | Sí |
| AgentOwner | Principal/organización responsable del ciclo de vida | Cambios auditados y autorizados |
| CapabilityClaim | Capacidad requerida/provista declarada por la versión | Sí por versión |
| ValidationEvidence | Resultado de schema, policy, conformance y revisión | Append-only |
| Assignment | Decisión de asignación a una Task/Execution concreta | Sí como registro histórico |
| RuntimeBinding | Runtime/adaptador exacto seleccionado para una Execution | Sí por Execution/Attempt |

Las claves de identidad deben estar namespaced por tenant y owner. No usar el nombre visible como clave global ni como mecanismo de autorización. Los identificadores externos se guardan como referencias con issuer, subject, audience y tenant; nunca se confunden con principals internos. Las referencias no son grants.

Restricciones objetivo:
- `UNIQUE(tenant_id, agent_key)` para identidad lógica.
- `UNIQUE(agent_id, version)` y `UNIQUE(agent_id, manifest_digest)` para versiones.
- Toda FK entre identidad, versión, owner, assignment y execution debe preservar tenant/namespace.
- Un cambio de owner requiere autorización del owner actual y del receptor, evento auditado y revisión de grants; no cambia retroactivamente la autoría de versiones/ejecuciones pasadas.
- Eliminación física de una identidad referenciada no está permitida; se usa retired/revoked y retención según policy.

## 3. Manifiesto versionado

El manifiesto debe tener schema versionado y canonicalización determinista. Campos mínimos:

- `manifest_schema_version`, `agent_key`, `agent_version`, `name`, `role`, `purpose`, `owner_ref`.
- Referencias/digests de prompts, instrucciones, skills y templates; no depender de rutas mutables sin digest.
- `input_schema_ref/digest`, `output_schema_ref/digest`, compatibilidad de contratos y extensiones.
- `capabilities.required` y `capabilities.provided`, con versión, parámetros y evidencia.
- Requisitos/preferencias de runtime, adapter y framework; versiones/rangos exactos y exclusiones conocidas.
- Referencias de perfiles de modelo, tools y memoria; no secretos ni credenciales.
- Límites: duración, iteraciones, tokens, coste/moneda, concurrencia, tamaño de payload y recursos.
- Clasificación de datos admitida, regiones/residencia, retención y requisitos de aislamiento.
- Perfil de evaluación, resultados de validación, procedencia de artefactos y dependencias.
- Fecha de creación, changelog, motivo del cambio, autor y aprobadores.

El manifiesto no puede contener credenciales, tokens, grants activos, políticas autoaprobadas ni URLs/targets arbitrarios que evadan gateways. Los secretos se resuelven mediante referencias autorizadas fuera del manifiesto. Los valores desconocidos en campos críticos se rechazan; las extensiones opcionales usan namespaces y versiones explícitas.

### Canonicalización y supply chain

El digest cubre el manifiesto canonicalizado y el closure de referencias ejecutables (prompts, schemas, skills, artefactos, dependencias y configuración relevante). Un digest del YAML raíz no basta si apunta a contenido mutable. Registrar origen Git/release, commit/tag, build digest, firma/attestation cuando exista, SBOM y revisión de vulnerabilidades. Ausencia de evidencia se expresa como `unknown`/pendiente, nunca como aprobado.

Las firmas verifican integridad/procedencia del artefacto, no la confianza del autor ni su autorización. La política de confianza, ownership y aprobación se evalúa por separado.

## 4. Capabilities: declaración, validación y autorización

Separar cuatro conceptos:
- **Claim:** lo que el manifiesto dice que el agente puede hacer.
- **Conformance:** lo que una versión concreta ha demostrado en una suite identificada.
- **Eligibility:** si la combinación agente/runtime/adapter/entorno satisface los requisitos de una Task.
- **Authorization:** si el principal, tenant, recurso, acción y contexto pueden realizar la operación ahora.

La asignación requiere la intersección de capacidades requeridas por Task, capacidades conformes del AgentVersion, capacidades probadas del RuntimeAdapter, capacidades disponibles del entorno y restricciones de policy. Las preferencias solo ordenan candidatos elegibles. Ninguna capacidad concede scopes, permisos o acceso a tools.

La evidencia de conformance debe identificar agent version/digest, adapter/runtime version/digest, contract version, test suite/version, entorno, fecha, resultados y excepciones. Un resultado de conformance no se transfiere automáticamente a otra versión, modalidad, región o combinación de runtime.

## 5. Lifecycle de identidad y versiones

Identidad lógica:
`active -> suspended -> active`, o `active/suspended -> retired`; una revocación de seguridad puede pasar a `revoked`. `retired` y `revoked` son terminales para nuevas asignaciones. La identidad no se reactiva mediante la creación de una versión nueva; una nueva identidad requiere nueva key y lineage explícito.

Versión de manifiesto:
`draft -> validated -> reviewed -> approved -> published -> active`.
Desde estados no terminales puede volver a `draft` cuando cambia el contenido, creando una versión/digest nuevo. `published` es inmutable. `active` significa elegible para nuevas asignaciones bajo policy, no ejecución permanente ni permiso global.
Estados de control adicionales:
- `suspended`: bloqueo temporal de nuevas asignaciones por owner/policy.
- `revoked`: compromiso o riesgo de seguridad; no nuevas asignaciones y revocación de grants/credenciales relacionados.
- `deprecated`: sustitución planificada con fecha y ruta de migración; no implica revocación inmediata.
- `retired`: fuera de servicio; no nuevas asignaciones.
- `quarantined`: evidencia insuficiente, integridad dudosa o revisión pendiente; no elegible.

Las transiciones son comandos autorizados del Control Plane con actor, motivo, timestamp, policy version, digest, correlación y evidencia. El runtime no cambia el estado del Registry. Ninguna etiqueta YAML o commit directo puede activar una versión sin validación y aprobación requeridas.

## 6. Asignación, selección y delegación

La selección es una decisión reproducible del Control Plane:
1. Cargar requisitos y snapshot de Task/Execution.
2. Enumerar versiones publicadas y permitidas para tenant/owner.
3. Excluir versiones no activas, suspendidas, revocadas, expiradas o no conformes.
4. Verificar contrato, schemas, capabilities, runtime/adapter, modalidad y extensiones requeridas.
5. Aplicar clasificación, región, residencia, aislamiento, disponibilidad, cuotas, presupuesto y concurrencia.
6. Evaluar policy y grants del principal efectivo; el agente no aporta grants propios.
7. Rankear únicamente los candidatos elegibles por preferencias declaradas y señales observables.
8. Registrar candidatos excluidos y razones normalizadas, decisión, versión/digest elegidos y evidencia.
9. Fijar Assignment y RuntimeBinding en la Execution; cambios posteriores no mutan el snapshot.

LLM/Planner puede proponer agentes y explicar criterios, pero no puede autoasignarse, modificar el Registry ni convertir una preferencia en elegibilidad. Una asignación fallida no debe revelar a un tenant información sobre agentes privados de otro tenant.

La identidad del agente es una workload identity subordinada. Debe distinguirse del actor humano originador, del principal efectivo delegado, del tenant y del runtime process identity. Delegación con audience, scopes, expiry y cadena verificable; revalidación por operación y revocación efectiva. No se copian tokens del usuario a prompts o contextos.

## 7. Teams, handoffs y composición

Un Agent Team es una composición declarativa versionada de AgentVersion refs, roles, capacidades requeridas, límites, orden/handoffs y reglas de fallo. No es un principal ni un nuevo perímetro de permisos. Cada miembro conserva identidad, assignment y ejecución auditables; el equipo solo agrega coordinación.

Un handoff debe registrar origen/destino, execution/attempt, motivo, objetivo, contexto mínimo autorizado, artifacts/evidence refs, deadline, presupuesto restante, correlation/causation y policy decision. El receptor vuelve a validar su elegibilidad y autorización. No hereda automáticamente tool grants, memoria privada, credenciales, permisos ni confianza del emisor.

Paralelismo y fan-out requieren límites de cardinalidad, concurrencia, profundidad, coste y tiempo. Los resultados parciales se reconcilian antes de aceptar el resultado compuesto. Un agente no puede autoaprobar su propio output ni aprobar a un peer cuando la separación de funciones lo prohíbe.

## 8. Upgrades, rollback y ejecuciones en curso

La publicación de una versión nueva no altera asignaciones existentes. Rollout por entorno/tenant/canal puede usar shadow o canary sin side effects, con métricas y criterios preaprobados. Promoción exige conformance, security review, evaluación de calidad, budget y owner approval. Rollback detiene nuevas asignaciones a la versión afectada; no cambia snapshots de ejecuciones ya iniciadas.

Para una ejecución en curso:
- Mantener fijados AgentVersion/digest, prompt/skill/schema refs, runtime/adapter, contrato, modelo/tool profiles y policy snapshot.
- Una revocación urgente bloquea nuevos efectos mediante revalidación de grants; cancelar o reconciliar el trabajo en curso según riesgo.
- No cambiar de agente/runtime dentro de un Attempt.
- Migrar/reanudar solo desde checkpoint explícitamente compatible, verificado y autorizado; si no, terminar/reconciliar y crear nueva Execution/Attempt conforme a policy.
- Preservar auditoría y artefactos requeridos; no borrar historial para simular rollback.

## 9. Health, capacidad y disponibilidad

Separar estado administrativo del Registry, salud del proceso runtime y capacidad de admisión:
- `registered/approved/active` no significa que un runtime esté sano.
- `ready` indica contrato/capacidades comprobados para una combinación y entorno concretos.
- `available_capacity` es una medición con timestamp, unidad, origen y TTL; no una promesa ni autorización.
- `degraded/unavailable` afecta selección y backpressure, no reescribe el estado de la identidad.
- Las señales de health remotas son no confiables hasta autenticación, freshness y provenance.

El Scheduler aplica cuotas tenant/proyecto, fairness, concurrencia, aging, límites de recursos y circuit breakers. Nunca debe reservar workers indefinidamente para agentes no disponibles ni saltarse la policy por falta de capacidad.

## 10. Seguridad y pruebas negativas obligatorias

- Tenant isolation: enumeración, lectura, asignación, handoff, cambio de owner y resolución de refs cross-tenant.
- Manifest integrity: digest mismatch, path traversal, referencias mutables, symlink/zip traversal, firma ausente/incorrecta y artefacto sustituido.
- Lifecycle: actor no autorizado, transición ilegal, replay, doble aprobación, revocación concurrente con asignación y cache stale.
- Capabilities: claim falso, versión incompatible, extensión desconocida requerida, conformance expirada o de otra combinación.
- Delegación: audience incorrecta, scope excesivo, cadena rota, principal revocado y credencial vencida.
- Assignment: agente suspendido/no disponible, presupuesto insuficiente, región/clasificación incompatible, concurrencia excedida y carrera de activación/revocación.
- Handoff: grants no heredados, context leakage, ciclos, fan-out ilimitado, receptor no elegible y output hostil.
- Upgrade/rollback: ejecución fijada, nueva versión defectuosa, revocación de emergencia, checkpoint incompatible y rollback durante in-flight work.
- Supply chain: dependencia comprometida, SBOM incompleto, provenance ausente, firma inválida y adapter/runtime sustituido.

Las pruebas deben ejecutarse contra servicios y stores reales de integración cuando se afirme aislamiento, concurrencia, atomicidad o revocación. Tests unitarios y checks estáticos no demuestran enforcement distribuido.

## 11. Evidencia y auditoría

Cada decisión relevante registra tenant, actor originador, principal efectivo, workload identity, AgentIdentity, AgentVersion/digest, owner, manifest/schema/contract versions, adapter/runtime/build digests, capabilities y conformance evidence, policy decision/version, Assignment, Execution/Attempt, motivo, timestamp, correlation/causation y resultado.

Los eventos son append-only o corregidos mediante eventos compensatorios; no reescribir decisiones pasadas. Minimizar prompts, outputs y datos personales; la auditoría registra referencias/digests cuando sea suficiente. Retención, legal hold, borrado y restauración siguen las políticas de datos de NEXUS.

## 12. Gates de adopción

Una versión no recibe nuevas asignaciones hasta satisfacer todos los gates aplicables:
1. Schema y referencias completas, canonicalización y digest reproducibles.
2. Ownership verificado y tenant isolation probado.
3. Contrato y capabilities validados para la combinación exacta.
4. Security review, supply-chain evidence y límites de aislamiento.
5. Evaluation profile aprobado y regresiones críticas superadas.
6. Policy, presupuesto, región, clasificación y cuotas configurados.
7. Observabilidad, runbook, rollback y responsable identificados.
8. Aprobación explícita del owner/entorno.

La conformidad no implica aprobación; la aprobación no implica activación; la activación no implica disponibilidad; la disponibilidad no implica autorización para una operación concreta.

## 13. Estado del baseline inspeccionado

En el código inspeccionado para esta auditoría:
- `Agent` es una fila SQLAlchemy con UUID, nombre global único, rol, descripción, estado `active/inactive/archived`, config JSON y timestamps.
- `AgentCreate` acepta name, role, description y config; no hay AgentVersion ni digest.
- `POST /agents`, `GET /agents`, `GET /agents/{id}` y `PATCH /agents/{id}` operan sobre esa fila mutable.
- `PATCH` aplica campos del schema directamente; no se observó lifecycle de publicación, aprobación, suspensión o revocación.
- `AgentDefinition` almacena key, version entera y manifest JSON; el endpoint valida únicamente presencia de name, role y system_prompt y expone create/list. No demuestra schema formal, versionado inmutable, ownership/tenant, aprobación, digest ni conformance.
- Los manifiestos YAML del repositorio son archivos declarativos y una prueba verifica presencia de campos y max_iterations positivo; no existe motor que los cargue, valide contra contratos completos, firme o ejecute.
- La asignación actual de Task acepta un Agent activo; no verifica capacidades, contrato, runtime, clasificación, región, presupuesto, disponibilidad ni delegación.
- No se encontró Agent Registry, Runtime Manager, Agent Team/handoff ejecutable ni worker/runtime de agentes en el baseline.

Esta sección es una inspección estática del commit base documentado en [Implementation Status](../implementation/IMPLEMENTATION-STATUS.md), no una afirmación de que el código del PR documental implemente esas capacidades. Reinspeccionar código y tests antes de promover requisitos.

## 14. Criterios de aceptación del Registry

- Identidades namespaced con ownership y aislamiento tenant probado.
- Versiones inmutables, digest reproducible y closure de referencias fijado.
- Lifecycle autorizado, auditado y con revocación efectiva.
- Capabilities claims separados de conformance, eligibility y authorization.
- Asignación determinista y explicable; el Kernel conserva la decisión.
- Agent Teams/handoffs sin herencia de grants ni fuga de contexto.
- Upgrade/rollback conserva snapshots e in-flight work.
- Health/capacity con provenance y freshness.
- Tests negativos de seguridad, supply chain, concurrencia y aislamiento.
- Dos adapters independientes consumen el mismo contrato sin dependencias de framework en el dominio.

