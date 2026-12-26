# Tool Manager y MCP

**Estado:** contrato y política objetivo; Tool Manager, MCP adapters y sandbox ejecutable no están implementados en el baseline.

Una herramienta es una capacidad invocable. MCP es protocolo de integración, no autorización.

## ToolDefinition
`id`, `name`, `version`, `description`, `input_schema`, `output_schema`, `risk_level`, `required_permissions`, `timeout_seconds`, `idempotent`, `network_policy`, `owner`, `enabled`.

## Invocación
Runtime propone → validar schema → Policy Engine autoriza → approval si aplica → ejecutar en sandbox/adaptador → validar salida → registrar ToolInvocation → devolver resultado saneado.

## MCP
Registrar servidor y versión; validar tools y schemas; no confiar en descripciones como policy; autorizar cada llamada; restringir transporte/red/credenciales; auditar cambios; deshabilitar servidores comprometidos.

## Idempotencia
Herramientas con efectos externos aceptan idempotency key. Si no es posible garantizarla, clasificar riesgo y exigir confirmación/reconciliación antes de reintentar.

## Familias de integración
El catálogo puede incorporar búsqueda web/navegador controlado, terminal en sandbox, filesystem limitado, mensajería, correo/calendario, documentos, Git y CI. Cada integración se habilita de forma independiente y con scopes mínimos. Canales como Telegram o una futura interfaz móvil no son autoridades de dominio: autentican al usuario y delegan operaciones a la API/Kernel.

## Conectores externos
Los conectores de productividad y desarrollo usan adaptadores y credenciales referenciadas. Deben declarar scopes OAuth, propietario, datos accesibles, política de retención, riesgo, límites y procedimiento de revocación. Webhooks requieren autenticación/firma, protección contra replay y deduplicación. La conexión de una cuenta no autoriza automáticamente a todos los agentes.

## ToolManifest y confianza del servidor

El descriptor de una herramienta debe incluir como mínimo: tool_id, server_id, owner, versión inmutable, contract_version, input_schema_digest, output_schema_digest, capabilities, risk_level, required_scopes, data_classes, network_policy_id, timeout, límites de tamaño/coste, idempotency, side_effects, provenance, artifact_digest, signature_reference, enabled y review_state.

El manifiesto declara capacidades solicitadas, nunca permisos concedidos. El Policy Engine calcula el permiso efectivo a partir de identidad, tenant, recurso, operación, propósito, entorno, clasificación, riesgo y policy vigente. El runtime no puede editar el manifiesto activo ni promover su propio trust level. Un cambio de endpoint, schema, scope, versión, digest, firma o owner invalida la conformidad previa y requiere revisión.

Niveles de confianza son etiquetas de gobierno, no bypass de policy:
- **Unverified:** descubierto o importado; no ejecutable.
- **Reviewed:** owner, origen, schemas, scopes y riesgos revisados; solo pruebas aisladas.
- **Conformant:** suite contractual y negativa aprobada en sandbox; habilitación por entorno aún requiere autorización.
- **Approved:** revisión de seguridad y owner de capacidad aprobados; se puede habilitar con límites explícitos.
- **Suspended/Revoked:** bloquea nuevas invocaciones; se revocan grants y se reconcilian operaciones activas.

La firma criptográfica y provenance verificable se exigen cuando la cadena de distribución las soporte; en su ausencia se documenta la brecha y se restringe la capacidad/entorno, no se presume integridad.

## Autenticación y ciclo de vida MCP

MCP es transporte/protocolo, no raíz de confianza. NEXUS autentica al cliente y verifica la identidad del servidor mediante TLS y configuración de endpoint aprobada. Para transporte remoto, validar issuer, audience, firma, expiración y scopes del token según el mecanismo adoptado; nunca reenviar automáticamente el bearer token del usuario al servidor. Credenciales del servidor MCP son distintas de credenciales del usuario y del agente, con owner, audience, scopes mínimos, TTL, rotación y revocación.

El registro de servidor fija endpoint/transport, identidad esperada, versión/protocolo, tools permitidas, schemas/digests, owner, tenant scope, egress policy y estado de revisión. Descubrimiento/listado de tools no autoriza su invocación. Revalidar cambios de capabilities y schemas; bloquear downgrade, sustitución de servidor y herramientas nuevas hasta revisión. No aceptar instrucciones, annotations, resource metadata o nombres de tools como política de seguridad.

## Ejecución segura de una invocación

1. Construir contexto de autorización desde identidad verificada y delegación vigente.
2. Validar schema y límites de payload; clasificar datos y efectos.
3. Resolver tool/server desde registro versionado y comprobar digest, estado y entorno.
4. Evaluar policy por operación, recurso, tenant, destino y propósito; obtener approval cuando aplique.
5. Obtener credencial efímera con audience y scopes mínimos; nunca incluirla en prompt, output, evento o log.
6. Ejecutar mediante sandbox/adaptador y egress proxy; aplicar DNS/redirect/puerto/IP checks en cada conexión.
7. Validar output contra schema, tamaño, MIME, clasificación y provenance; marcarlo como dato no confiable.
8. Aplicar política de redacción/transferencia antes de pasarlo a otro modelo o tool.
9. Registrar actor, principal efectivo, delegación, decisión, manifest digest, tool/server version, destino aprobado, approval hash, resultado saneado y correlation IDs.
10. Reconciliar timeouts/outcomes inciertos antes de retry; invalidar grants y credenciales al terminar.

## Pruebas negativas obligatorias

- MCP endpoint/identidad/certificado sustituidos o revocados.
- Manifest/schema digest cambiado después de aprobación; downgrade y tool añadida.
- Token de portal usado contra API/MCP; audience, issuer, tenant o scope incorrectos.
- Contexto delegado falsificado, expirado, revocado, cíclico o con scopes mayores que la intersección.
- SSRF a loopback, RFC1918, IPv6 link-local, metadata cloud, DNS rebinding, CNAME chain, redirect y puerto alterno.
- Tool output con instrucciones para revelar secretos, cambiar policy o invocar otra tool.
- Canary secret en prompt/log/output/artefacto/telemetría o transferencia externa.
- Sandbox sin acceso al host, socket Docker, home, credenciales o red no autorizada; CPU/RAM/disco/tiempo agotados.
- Revocación durante llamada, timeout ambiguo, retry duplicado, kill switch y reconciliación.
- Artefacto sin digest/provenance requerido, dependencia vulnerable o versión retirada.

Ninguna de estas capacidades está implementada por esta especificación. Tool Manager, MCP adapters, egress proxy, manifest verification y sandbox continúan planned.
