# Modelo de amenazas y límites de confianza

**Estado:** baseline de diseño; debe revisarse antes de cualquier exposición remota y en cada cambio relevante de capacidades. **Metodología:** STRIDE adaptado a una plataforma multiagente. No es certificación ni sustituye una evaluación profesional.

## 1. Activos

- Identidades, sesiones, API keys, OAuth tokens y secretos de proveedores.
- Datos de proyectos, documentos, memorias y artefactos.
- Estado de misiones/tareas y versiones de agentes.
- Herramientas conectadas, cuentas externas y efectos ejecutados.
- Políticas, aprobaciones, auditoría y registros de uso/coste.
- Disponibilidad de API, workers, bases de datos y proveedores.

## 2. Zonas de confianza

| Zona | Contenido | Confianza inicial |
|---|---|---|
| Cliente/API | Requests, archivos y headers | No confiable |
| Control Plane | API, Kernel, Policy Engine | Confiable bajo identidad y controles |
| Datos canónicos | PostgreSQL y migraciones | Confianza alta, acceso restringido |
| Coordinación | Redis y colas | Mensajes no confiables hasta validar |
| Índice semántico | Qdrant y fragmentos recuperados | No confiable como instrucción |
| Runtime aislado | Proceso/contenedor de agente | No confiable, aunque esté registrado |
| Proveedor de modelo | Prompt y respuesta | Externo/no confiable |
| Herramientas/conectores | APIs, MCP, navegador, Git, correo | Externo/no confiable |
| Operación | CI, imágenes, secretos, backups | Privilegio elevado |

Una conexión o registro en catálogo no implica confianza ni autorización.

## 3. Escenarios STRIDE y controles

| Amenaza | Escenario | Controles requeridos | Evidencia |
|---|---|---|---|
| Spoofing | Suplantación de usuario, agente o webhook | OIDC, identidad de servicio, firma, rotación y expiración | Tests de autenticación y replay |
| Tampering | Agente altera estado, manifiesto o artefacto | Kernel único escritor, versiones inmutables, hashes y ACL | Tests de permisos y hashes |
| Repudiation | Acción sin atribución | Audit log append-only, actor, decisión y correlation/causation IDs | Consulta de auditoría reproducible |
| Information disclosure | Memoria/documento cruza proyectos | ACL antes de retrieval, tenant filter, redacción y clasificación | Tests negativos cross-scope |
| Denial of service | Loop, prompt enorme, tool lenta o coste ilimitado | Cuotas, timeouts, concurrencia, circuit breakers y límites | Tests de carga y presupuesto |
| Elevation of privilege | Prompt injection induce tool privilegiada | Autorización por llamada, approval, sandbox y no delegar permisos al modelo | Tests de denegación y approval |

## 4. Riesgos propios de sistemas agentic

### Prompt injection y contaminación de contexto
Documentos, páginas web, correos, issues, resultados MCP y memorias son datos. No pueden redefinir system policy, conceder permisos ni solicitar secretos. Mantener separado el contenido recuperado de las instrucciones privilegiadas; conservar provenance y origen.

### Confused deputy
El runtime no debe usar credenciales del operador para cumplir una petición del agente. Cada llamada se evalúa con identidad del actor, agente, recurso, scope y política. Las credenciales se inyectan para una operación concreta y se revocan al terminar.

### Repetición de efectos
Un timeout puede ocurrir después de que el proveedor haya ejecutado la acción. Mantener clave idempotente, estado de reconciliación y registro saneado. No reintentar acciones no idempotentes sin reconciliar.

### Exfiltración por red o artefactos
Bloquear egress por defecto, limitar destinos, inspeccionar tipos/tamaños de archivos y evitar montar directorios del host. Los artefactos tienen propietario, clasificación, checksum y política de descarga.

### Cadena de suministro
Fijar versiones e imágenes, escanear dependencias e imágenes, proteger ramas/workflows, usar permisos mínimos en CI y no exponer secrets a código de PR no confiable. Revisar manifests y workflows como cambios de seguridad.

## 5. Requisitos mínimos antes de exposición remota

- Autenticación fuerte y sesiones/credenciales revocables.
- RBAC + autorización contextual (tenant, proyecto, recurso y riesgo).
- Aislamiento multi-tenant demostrado con pruebas negativas.
- Rate limits y cuotas por actor y organización.
- TLS, CORS restrictivo y gestión de secretos.
- Runtime sandbox con filesystem/red/CPU/RAM/tiempo limitados.
- Auditoría resistente a alteración y retención definida.
- Backups cifrados y prueba de restauración.
- Threat review, escaneo de dependencias/imágenes y respuesta a incidentes.
- No exponer PostgreSQL, Redis, Qdrant ni Docker daemon directamente.

## 6. Incidentes

Clasificar como `critical`, `high`, `medium` o `low` según confidencialidad, integridad, disponibilidad, alcance multi-tenant y efectos externos. Ante sospecha de compromiso: detener ejecuciones, revocar credenciales, aislar runtime, preservar evidencia, delimitar alcance y restaurar desde fuente confiable. Documentar causa raíz y acciones correctivas.

## 7. Riesgos abiertos del baseline

El baseline aún no demuestra OIDC, RBAC/ABAC efectivo, tenant isolation, sandbox, egress control, approval workflow ni audit append-only. El baseline no implementa autenticación de API mediante API key ni OIDC; no satisface estos requisitos. No desplegar el baseline públicamente.
## 8. Riesgos adicionales de orquestación agentic

| Escenario | Impacto | Controles requeridos |
|---|---|---|
| Replay repite una escritura externa | Efectos duplicados o pérdida económica | Idempotency ledger, hash de payload, reconciliación y política de replay |
| Worker pierde lease y confirma tarde | Corrupción o doble ejecución | Fencing token validado en cada commit y efecto |
| Agente actúa como confused deputy mediante tool/MCP | Acceso no autorizado | Identidad delegada, autorización por invocación y scopes mínimos |
| Aprobación reutilizada con payload alterado | Operación no consentida | Aprobación ligada a hash, destino, scopes, expiración y policy version |
| Prompt injection induce exfiltración | Fuga de datos y efectos externos | Clasificación, ACL, egress deny-by-default y Tool Gateway |
| Loop/retry amplifica coste o carga | Agotamiento de presupuesto/DoS | Límites jerárquicos, máximo de intentos, circuit breaker y kill switch |
| Motor/framework comprometido | Manipulación de workflow | Estado canónico NEXUS, adapters con privilegios mínimos y revocación |
| Conector malicioso/comprometido | Exfiltración y supply-chain compromise | Allowlist, SBOM, procedencia, aislamiento y revisión |

### 8.1 Reglas de respuesta
Un incidente debe poder detener nuevas claims, cancelar runtimes activos, revocar credenciales efímeras, suspender un adapter/conector, preservar historial y artefactos autorizados y reconciliar efectos externos inciertos. La recuperación no debe borrar evidencia ni marcar como fallida una operación cuyo efecto externo todavía se desconoce.


## 9. Amenazas de cancelación, aislamiento y policy temporal

| Escenario | Impacto | Controles requeridos | Evidencia |
|---|---|---|---|
| Cancel y complete compiten | Estado terminal contradictorio o efecto duplicado | CAS/versionado de agregado, fencing, resultado tardío no autoritativo | Tests concurrentes cancel/complete |
| Runtime ignora cancel o pierde stream | Proceso/credencial sigue activo | Deadline, terminate, revocación de grants, inspección y reconciliación | Tests de runtime colgado/desconectado |
| Worker obsoleto publica después de cancel | Corrupción de estado y efectos | Fencing comprobado en cada commit y gateway; no solo lease local | Test de fencing tardío |
| Tenant ID manipulado o FK cruzada | Exposición/modificación cross-tenant | Identidad server-side, FK compuesta, filtros obligatorios y RLS defensivo | Suite negativa multi-tenant en PostgreSQL |
| Cache/vector/outbox omite tenant | Fuga indirecta o redrive indebido | Namespace/ACL, claves tenant-scoped, filtros previos y service scopes | Tests cross-tenant en cada store |
| Policy cambia durante ejecución | Acción con permiso obsoleto | Snapshot para provenance y reautorización vigente por efecto | Test de revocación/cambio concurrente |
| Cache de policy queda obsoleta | Acción permitida tras revocación | Cache key por digest/contexto e invalidación verificable | Test de revocación y SLA |
| Aprobación antigua se reutiliza | Acción fuera de consentimiento | Hash/destino/scope/policy version y expiración | Replay con policy version antigua |

La respuesta a incidentes debe poder detener nuevas claims, invalidar fencing, revocar credenciales, cancelar runtimes y bloquear gateways sin borrar el historial. Si el estado de un efecto externo no puede conocerse, preservar `OUTCOME_UNKNOWN` y reconciliar antes de retry o cierre. La recuperación de datos no debe restaurar grants o credenciales revocados ni reactivar leases/caches de policy obsoletos.


## 10. Amenazas de identidad, delegación y contexto distribuido

| Amenaza | Escenario | Control requerido | Evidencia |
|---|---|---|---|
| Confusión de issuer/subject | Dos IdP emiten el mismo subject o cambia el email | Identidad compuesta por issuer + subject; no vincular por email | Tests de colisión y account-linking |
| Confused deputy por delegación | Agente usa permisos del operador o de otro tenant | Intersección de grants; actor original y principal efectivo separados | Tests de no-escalamiento |
| Audience confusion | Token del portal se acepta en API/workers | Audience distinta por servicio y validación estricta | Tests de token cross-audience |
| Context spoofing | Cliente falsifica tenant/user en headers o job payload | Contexto creado por servidor; headers/payload no autoritativos | Tests de header/job tampering |
| Stale authorization | Job en cola se ejecuta tras revocación | Revalidación de membresía, grants y policy al consumir y antes del efecto | Test enqueue → revoke → consume |
| Credential replay | API key/token o contexto delegado se reutiliza | Expiración, nonce, audience, rotación y revocación | Tests de replay/expiry |
| Break-glass abuse | Operador mantiene acceso elevado | Elevación temporal, motivo, aprobación y audit trail | Test de expiración y revisión |

Los eventos asíncronos deben conservar la atribución del actor original, principal efectivo, agente, servicio emisor y cadena de delegación. La identidad técnica que publica un mensaje no sustituye a la identidad que autorizó la operación. En una restauración o replay se reevalúan grants actuales; no restaurar credenciales, memberships o delegaciones revocadas. Ningún contexto propagado constituye un permiso permanente.


## 11. Amenazas de memoria, embeddings y datos derivados

| Amenaza | Escenario | Control requerido | Evidencia |
|---|---|---|---|
| Vector ACL bypass | Qdrant consulta candidatos sin filtro de tenant/ACL | Filtro server-side pre-retrieval más validación canónica por fragmento; deny si el filtro no se aplica | Tests multi-tenant sobre store real |
| Retrieval TOCTOU | Permiso se revoca después de buscar y antes de enviar al modelo | Revalidar ACL, policy y tombstone en prompt assembly justo antes de exponer contenido | Test revoke-between-search-and-use |
| Cache cross-scope | Cache key omite tenant, principal o policy version | Cache key tenant/scope/ACL/policy/source-version; revalidar cada hit | Collision tests entre tenants y roles |
| Embedding leakage | Embedding o reranker procesa secretos/datos restringidos | Minimización, clasificación heredada, secret scanning y provider policy | Canaries/secret tests en pipelines |
| Stale index | Qdrant conserva chunk superseded o borrado | Versiones vigentes, tombstones, deny-first y reconciliación | Out-of-order index/delete tests |
| Deletion incompleta | Purga vectorial/cache falla pero API declara éxito | Estado pending, retries/checkpoints, tombstone y evidencia por store | Store outage + delete test |
| Backup resurrection | Restore reintroduce memorias borradas tras el backup | Replay de ledger de borrados antes de reabrir servicios | Restore test con tombstone posterior |
| Provenance break | Resumen/chunk no puede vincularse a fuente | Grafo source→transform→derived y lineage obligatorio | Completeness/lineage tests |
| Prompt-context leakage | Fragmentos autorizados en query inicial se mezclan tras rerank/expand | Mantener filtros y authorization context en cada etapa; validar antes de prompt assembly | End-to-end retrieval tests |
| Export overreach | Export incluye fragmentos fuera de scope o copias derivadas | Autorización por recurso, manifest de export y expiración | Cross-tenant export tests |

Los embeddings y scores de similitud no son datos anónimos por defecto ni autoridad de autorización. Las memorias, resúmenes, chunks, índices, cachés y conjuntos de evaluación heredan clasificación y controles de la fuente. Ante fallo de policy, ACL, tombstone o store de autorización, no se devuelve contenido.

## 12. Amenazas de herramientas, MCP y perímetro de red

| Amenaza | Escenario | Control requerido | Evidencia |
|---|---|---|---|
| SSRF directa/indirecta | Tool, URL importada, webhook o servidor MCP accede a loopback, redes privadas, link-local o metadata cloud | Egress deny-by-default; proxy de salida; allowlist por hostname/puerto/protocolo; resolución y validación de cada destino | Tests de URL, DNS y destinos privados desde sandbox real |
| DNS rebinding / TOCTOU | Host permitido resuelve primero a IP pública y después a IP privada | Resolver y fijar IP validada por conexión; comprobar cada redirect y nueva resolución | DNS controlado con respuestas cambiantes y redirects |
| MCP server spoofing | Servidor sustituido, endpoint/transport alterado o identidad no verificada | Identidad autenticada del servidor, TLS; pinning/allowlist de endpoint y clave cuando aplique; rotación y revocación | Sustitución de endpoint/certificado y revocación |
| Manifest tampering | Descriptor/schema cambia sin revisión o entre validación y ejecución | Digest canónico de manifest y schemas; firma/procedencia verificable cuando exista; versión inmutable; revisión de cambios; pin por ejecución | Digest alterado, rollback y schema drift rechazados |
| Tool output injection | Resultado MCP/web/documento contiene instrucciones para inducir acciones | Salidas etiquetadas como datos no confiables; separar datos de instrucciones; validar schema/tamaño/tipo; preservar provenance | Prompt-injection corpus y tests de no-escalamiento |
| Data exfiltration | Tool lee datos autorizados para una tarea y los envía a destino no autorizado | Clasificación/taint por dato; decisión de egress por principal, propósito, destino y clasificación; minimización/redacción; approval para transferencia sensible | Canary secrets y pruebas a destinos bloqueados |
| Credential confusion | Credencial de usuario/portal se usa como service credential o para otro audience | Separar actor original, workload principal y principal efectivo; token por audiencia/operación; scopes por intersección | Tests cross-audience, cross-tenant y no-escalamiento |
| Sandbox escape / resource abuse | Tool explota proceso, filesystem, red, CPU, memoria o disco | No-root, aislamiento de kernel/VM según riesgo, filesystem efímero, sin host mounts/socket Docker, límites duros, seccomp/capabilities mínimos, egress control | Escape tests, resource exhaustion y aislamiento medido |
| Supply-chain compromise | Paquete, imagen, tool o adapter malicioso/comprometido | Version pinning, SBOM, provenance, firma verificada cuando exista, escaneo, revisión de licencias y kill switch | Artefacto no aprobado bloqueado y revocación |

### 12.1 Política de destinos de red

Toda conexión originada por runtime, Tool Gateway, adapter o MCP se ejecuta a través de una frontera de egress controlada. Se bloquean por defecto loopback, RFC1918, IPv6 unique-local, link-local, multicast, unspecified, broadcast, direcciones reservadas, endpoints de metadata cloud y puertos no aprobados. La allowlist se evalúa por operación y tenant; no basta con validar una URL al registrar la herramienta.

El componente de salida debe resolver DNS bajo control, validar todas las direcciones A/AAAA, conectar únicamente a una dirección validada y conservar hostname/SNI para TLS. Se rechazan cambios de destino entre validación y conexión, redirects a destinos no permitidos, userinfo en URLs y esquemas no aprobados. Revalidar cada redirect y cada conexión nueva. Proxies no aceptan cabeceras de destino suministradas por el agente.

### 12.2 Contexto de autorización y datos

Cada invocación transporta contexto autenticado de servidor: tenant, actor original, workload principal, principal efectivo, cadena de delegación, audience, scopes, recurso, propósito, policy version, expiración y correlation/causation IDs. El contexto no se construye desde el prompt ni se acepta como autoridad desde metadata MCP. El consumidor verifica integridad, audiencia, expiración y revocación; vuelve a autorizar justo antes del efecto externo.

Las etiquetas de sensibilidad/provenance acompañan inputs, resultados, artefactos y derivados. Una salida de tool nunca hereda confianza por provenir de un servidor registrado. Transferir datos a otra tool, modelo, tenant o destino externo es una nueva decisión de policy; ante clasificación desconocida o ausencia del servicio de autorización, denegar por defecto.

Estos controles son requisitos objetivo. El baseline no demuestra proxy egress, protección DNS rebinding, sandbox endurecido, verificación de firma ni Tool Gateway.
