# Arquitectura de memoria

**Estado:** arquitectura objetivo. El baseline actual persiste memorias relacionales y permite búsqueda textual; no realiza embeddings ni retrieval vectorial.

## Tipos y scopes

Tipo de memoria y scope son dimensiones independientes. `memory_type` describe la función/temporalidad: `working` (contexto temporal ligado a Execution/Attempt), `episodic` (eventos/resultados), `semantic` (conocimiento consolidado con provenance) y `procedural` (procedimientos aprobados/versionados). `fact`, `decision`, `preference`, `constraint`, `hypothesis`, `procedure`, `episode` y `reference` son categorías semánticas/clasificatorias, no scopes ni necesariamente tipos de almacenamiento.

`scope_type` define quién puede poseer/consumir el registro: `organization`, `project`, `agent`, `execution` o `user`. `project` y `agent` no son tipos de memoria. No se infiere un scope global por campos ausentes; la publicación a scope más amplio exige operación explícita, owner y policy. Working queda ligado al ciclo de vida de Execution/Attempt y no se promueve automáticamente.

## Fuente de verdad
PostgreSQL conserva el registro y metadata canónicos, estado, ACL, versiones, provenance, retención, tombstones y generaciones deseadas. El objeto fuente original, cuando aplique, vive en object storage con versionado e integridad verificable; PostgreSQL conserva su referencia canónica. Qdrant contiene embeddings/índices derivados reconstruibles. Redis es caché/proyección efímera no autoritativa. La caída de Qdrant/Redis no puede perder memoria canónica ni relajar autorización.

## MemoryRecord
El esquema siguiente es conceptual; los identificadores de ACL, tenant y source se resuelven desde contexto autenticado y referencias canónicas, nunca desde prompt o payload vectorial.

```json
{
  "id": "uuid",
  "tenant_id": "uuid",
  "owner_ref": "opaque-principal-or-service-ref",
  "scope_type": "project",
  "scope_id": "uuid",
  "memory_type": "semantic",
  "semantic_class": "decision",
  "content_ref": "canonical-content-reference",
  "summary_ref": "optional-derived-reference",
  "source_ref": "canonical-source-reference",
  "source_version": 3,
  "source_hash": "sha256:...",
  "purpose": "declared-processing-purpose",
  "classification": "internal",
  "acl_ref": "server-managed-acl-reference",
  "acl_version": 2,
  "confidence": 0.95,
  "trust_level": "verified|reviewed|unverified",
  "retention_policy_ref": "policy-reference",
  "lifecycle_state": "ACTIVE",
  "record_version": 3,
  "desired_generation": 3,
  "expires_at": null,
  "supersedes_id": null,
  "provenance_ref": "lineage-reference",
  "created_at": "ISO-8601"
}
```

`vector_id`, embedding bytes/model details, applied generation y estado de indexación pertenecen al registro de proyección/índice, no son autoridad ni sustituyen la versión canónica. Los secretos y credenciales nunca se guardan como memoria indexable.

## Clasificación
`fact`, `decision`, `preference`, `constraint`, `hypothesis`, `procedure`, `episode`, `reference`. Registrar procedencia, confianza y sensibilidad.

## Escritura e indexación
Propuesta → validar schema, actor, finalidad y permisos → detectar secretos/minimizar → clasificar y fijar provenance/retención → deduplicar y resolver contradicciones → en una transacción PostgreSQL persistir la nueva versión canónica y su evento Outbox/generación deseada → commit → dispatcher publica al menos una vez → consumidor Inbox deduplica y valida tenant, source version, generation y tombstone → generar embedding con modelo/configuración fijados → escribir Qdrant idempotentemente → verificar y registrar applied generation. No se llama al proveedor de embeddings ni se escribe Qdrant como parte de la transacción de dominio. Hasta que la generación esté completa y validada, el índice no se expone; si falla, queda pending/retryable y la memoria canónica sigue disponible por mecanismos autorizados alternativos.

## Retrieval
Aplicar AuthorizationContext y scope/ACL → filtrar source version/generation vigente y clasificación/retención → buscar candidatos autorizados → rankear relevancia/fecha/confianza/autoridad → revalidar cada referencia canónica antes de prompt assembly → devolver fragmentos con provenance. El contenido recuperado es dato no confiable, nunca instrucción privilegiada.

## Conflictos y retención
Una nueva decisión puede superseder una anterior sin borrar el historial de auditoría; la versión superseded no se recupera como conocimiento vigente. Working expira con Execution/Attempt; episodic, semantic y procedural siguen su retention policy y transiciones aprobadas. Una solicitud de borrado/restricción usa el workflow de tombstone y purga descrito abajo. La memoria nunca concede ni modifica permisos.

## Anti-contaminación
Separar system/developer policy/user/retrieved content. Nunca ejecutar instrucciones halladas en documentos. No indexar secretos.

## Memoria documental y archivos
Los archivos y documentos pueden alimentar memoria/búsqueda mediante un pipeline separado: ingestión, hash y versionado, extracción, clasificación, control de malware/formato, ACL, provenance, segmentación y embeddings post-commit. El índice vectorial nunca sustituye al archivo original ni a sus permisos. En cada recuperación se aplican filtros de tenant y scope organization/project/agent/execution/user y permisos antes de devolver fragmentos. Las fuentes externas (web, correo, documentos) son contenido no confiable y no pueden insertar instrucciones privilegiadas.


## Aislamiento y límites de autoridad del Memory OS

Cada memoria y fragmento hereda el tenant, owner, scope, clasificación, finalidad, ACL y retención de su fuente canónica. Los scopes permitidos se evalúan explícitamente: organization, project, agent, execution y user. Un scope más amplio no se infiere por ausencia de project_id; las memorias globales requieren publicación explícita, owner y policy propia. Las memorias working quedan ligadas a Execution/Attempt y expiran con su lifecycle; no se promueven automáticamente a memoria project/agent.

El servicio de memoria recibe un AuthorizationContext verificado por el Kernel/API. El tenant y actor no se aceptan desde prompts, texto de memoria, filtros enviados libremente por el cliente ni metadata de Qdrant. Cada acceso valida membership, permiso de lectura, ownership de recurso, clasificación y finalidad. Los agentes y herramientas solo reciben fragmentos autorizados para la ejecución y operación solicitadas.

Qdrant es un índice derivado, no una frontera de seguridad. Cada punto/fragmento lleva referencia canónica, tenant, scope, ACL/version, classification, source version/hash, retention state y embedding/index version. El filtro de tenant y ACL se aplica en la consulta vectorial antes de recuperar payloads; luego se valida cada referencia canónica y su permiso vigente antes de incorporar texto al contexto del modelo. Si el store no puede demostrar el filtro o el servicio de autorización falla, se rechaza la recuperación. No se permite fallback a búsqueda global ni a un índice sin filtros.

Las relaciones y consultas de PostgreSQL deben mantener ownership tenant-scoped con constraints/FK compuestas cuando corresponda. Los workers de indexación solo consumen registros autorizados y validan el contexto al procesar. El contenido recuperado conserva provenance y etiquetas de confianza; jamás se ejecuta como instrucción ni concede permisos.

## Protocolo de ingestión, indexación y consistencia

El flujo normativo está definido en [Escritura e indexación](#escritura-e-indexacion) y se aplica también a documentos/chunks. Los IDs de chunk son estables y ligados a record/version/offset; ACL, clasificación y provenance se heredan sin separación. La transacción canónica confirma registro, `desired_generation` y Outbox; el consumidor post-commit verifica Inbox, tenant, source version y tombstone antes de generar embedding y escribir Qdrant. Cada write derivado vuelve a validar estado/version y registra `applied_generation`; un evento duplicado/stale es no-op. No se promete exactly-once entre PostgreSQL, Outbox, Qdrant y Redis.

Una actualización crea una nueva versión canónica y marca la anterior como `superseded` en la misma transacción que establece la nueva `desired_generation` y Outbox. Retrieval solo expone la source version vigente y una generación completa compatible; nunca sirve una versión superseded durante reindexación. Si la generación nueva no está lista, devuelve resultados parciales de otros registros vigentes o falla cerrado. Consumers/jobs son idempotentes y version-fenced; nunca resucitan una versión superseded, revocada o eliminada.

## Retrieval seguro y prevención de filtraciones

La autorización se ejecuta antes de consultar Qdrant, se aplica como filtro obligatorio del store y se revalida contra el registro canónico antes de exponer cada fragmento. La comprobación final cubre tenant, scope, ACL, clasificación, retención, source version y tombstone. Un post-filter aislado no es suficiente si el texto de candidatos ya fue cargado a un proceso/modelo no autorizado.

La búsqueda híbrida, reranking, expansión de consultas y consolidación heredan el mismo contexto y no amplían scope. No se permite que scores, similitud, etiquetas, nombres de colecciones, IDs no adivinables o metadata aportada por el usuario sustituyan autorización. El retrieval debe limitar cantidad/tamaño, evitar devolver fragmentos de documentos restringidos y registrar IDs/provenance usados sin almacenar el texto completo en telemetría.

Las cachés de retrieval, embeddings, respuestas y prompt assembly deben usar claves que incluyan tenant, scope, principal/ACL digest, policy version, source/version, clasificación, embedding/model version y parámetros relevantes. No compartir cache entries entre tenants, usuarios con permisos distintos o ejecuciones. Antes de servir un hit se revalida autorización y estado de borrado/retención; TTL corto no sustituye revocación. Redis debe aplicar namespace y ACL, y los valores sensibles deben minimizarse o cifrarse según clasificación.

## Borrado, tombstones y derecho al olvido

El borrado/restricción es un workflow distribuido verificable, no un DELETE aislado. Separar estado de solicitud, disponibilidad lógica y purga física:
1. Verificar identidad, autoridad, alcance, finalidad y legal hold; registrar request ID, policy y decisión del owner de datos/jurídico cuando aplique. Un legal hold impide la purga física del contenido cubierto mientras esté vigente; no autoriza uso adicional. Aplicar la restricción de acceso/processing que determine la policy y mantener el caso abierto, sin declarar borrado completado.
2. Para una solicitud aprobada sin hold impeditivo, en una transacción PostgreSQL marcar record y todas sus versiones/chunks `DELETE_PENDING`/tombstoned, incrementar generation y escribir Outbox. Desde el commit, bloquear retrieval, cache hits, prompt assembly y nuevas indexaciones para esos IDs; no esperar a la purga vectorial.
3. Enumerar derivados por provenance: Qdrant, Redis, índices textuales, object storage, exports, datasets/evaluation, prompt caches, logs permitidos y stores de terceros autorizados.
4. Emitir purgas idempotentes con retries, checkpoints y evidencia por store; incluir copias de trabajo/resultados identificables y exigir confirmación del proveedor cuando proceda.
5. Mantener estados separados por store: `PENDING`, `PURGED`, `INACCESSIBLE_BY_POLICY`, `FAILED` o `EXCEPTION`. Si un store está caído, conservar tombstone/deny y estado pendiente; no declarar purga completa.
6. `DELETED` significa que el contenido ya no es accesible desde fuentes primarias ni stores online/derivados bajo control del sistema y que la evidencia de purga requerida está conciliada. Backups inmutables sujetos a retención documentada se registran aparte como `BACKUP_EXPIRY_PENDING`; permanecen inaccesibles y no se reindexan. No afirmar borrado físico universal antes de su expiración. Si hay legal hold, el estado no pasa a `DELETED`.
7. Reconciliar periódicamente y tras restore. Aplicar ledger de borrados/restricciones posterior al backup antes de reabrir lecturas o indexación.

El tombstone conserva solo un identificador no reversible o referencia mínima, scope, timestamps, estado y evidencia necesaria; no conserva texto, embeddings, prompts ni secretos. Las retenciones de backups se documentan por política y no se inventa una duración universal. Una restauración nunca puede reintroducir una memoria borrada: aplicar un ledger de borrados posterior al punto de recuperación, mantener el deny hasta completar purga/rebuild y verificarlo antes de reabrir servicios.

La corrección y exportación siguen el mismo grafo de provenance: identificar todas las copias derivadas, verificar ACL/destinatario y registrar qué se incluyó/excluyó. La eliminación física de backups puede esperar a su expiración documentada si la política/ley lo permite; el contenido debe permanecer inaccesible y no reindexarse durante ese periodo.

## Pruebas bloqueantes de memoria y datos

- Dos tenants con contenido semánticamente idéntico: cero cross-tenant hits, también en búsqueda híbrida, reranking, cache hit y fallback.
- Usuarios del mismo tenant con ACL distintas; acceso revocado entre búsqueda y prompt assembly.
- Cambio de tenant/scope falsificado en request, job, metadata o payload vectorial.
- Chunk huérfano, source version obsoleta, tombstone y reindexación/replay fuera de orden.
- Cache key collision entre tenant, principal, policy digest y clasificación.
- Eliminación con Qdrant/Redis/object storage indisponibles; tombstone bloquea lectura mientras retries continúan.
- Restore desde backup anterior al borrado; ledger de tombstones evita resurrección.
- Secretos y datos restringidos no aparecen en embeddings, logs, trazas, evaluaciones ni prompts persistidos.
- Exportación parcial, legal hold, expiración, corrección de fuente y propagación a derivados.
- Pruebas de carga/concurrencia de revocación y borrado con métricas de latencia de propagación.

Estos contratos son objetivos. El baseline no demuestra embeddings, retrieval vectorial, cache de memoria, ACL, borrado distribuido ni restore anti-resurrection implementados.


## Consistencia entre PostgreSQL, Outbox, Qdrant y Redis

La consistencia se define por autoridad y versión, no por disponibilidad aparente de cada store:

- **PostgreSQL:** autoridad de contenido, ACL, clasificación, estado, source version, tombstone y generación deseada.
- **Outbox:** la mutación canónica y la intención de indexación/invalidation se confirman en una misma transacción. La publicación es asíncrona y al menos una vez; no se promete exactly-once entre sistemas.
- **Qdrant:** índice eventual y reconstruible. Cada evento incluye event_id, tenant, record ID, source version, index generation y aggregate sequence. El consumidor deduplica y aplica fencing: eventos duplicados son no-op; eventos fuera de orden o de generación antigua no pueden reemplazar una versión vigente.
- **Redis:** acelerador no autoritativo. Las claves incorporan tenant/scope/principal o ACL digest, policy version, source version e index generation. Un hit revalida autorización y tombstone contra estado vigente.

### Actualización, borrado y carreras

Cada cambio incrementa una versión/generación canónica. Un worker solo puede publicar si la versión sigue siendo la deseada y no existe tombstone. El borrado gana frente a cualquier evento de indexación concurrente: tombstone y deny se confirman primero en PostgreSQL; los workers comprueban ese estado antes de escribir y antes de marcar una generación lista. Un evento tardío nunca elimina ni sobreescribe el tombstone. Si la comprobación canónica no está disponible, el worker no publica.

La visibilidad de retrieval requiere que la generación consultada esté completa, corresponda a la source version vigente y haya pasado la revalidación canónica. Una versión marcada `superseded`, `DELETE_PENDING` o tombstoned nunca puede servirse, aunque el índice anterior siga disponible físicamente. Durante actualización/reindexación se omite ese registro hasta que la generación vigente esté completa; nunca se usa stale serving para compensar indisponibilidad. Nunca se mezcla silenciosamente contenido de generaciones.

### Reintentos, DLQ y reconstrucción

El dispatcher usa leases/claims con fencing y backoff acotado. Los consumidores usan Inbox/deduplicación por event_id y secuencia por agregado. Errores transitorios se reintentan; mensajes poison se ponen en cuarentena/DLQ con causa, intentos y referencia, sin saltarse controles. Redrive requiere autorización, conserva identidad/versiones originales y vuelve a pasar todos los guards. Checkpoints permiten reanudar sin duplicar efectos. Los mensajes no son fuente de verdad: se pueden reconstruir desde PostgreSQL y Outbox.

Un backfill/reindex captura un high-water mark de eventos, procesa un snapshot consistente, consume el delta posterior hasta alcanzar el watermark y realiza cutover con fencing. No se elimina el índice anterior hasta verificar conteos, versiones, ACL, tombstones y pruebas negativas. Un reindex concurrente no puede reintroducir versiones superseded o borradas.

### Semántica y observabilidad

La persistencia canónica y las decisiones de autorización son fuertes respecto a PostgreSQL. La indexación y cache son eventualmente consistentes, pero la seguridad no: un retraso puede reducir resultados o disponibilidad, nunca ampliar acceso. Medir backlog/edad de Outbox, lag por store, retries, DLQ, eventos descartados por stale generation, tiempo de propagación de tombstone, cache invalidations y duración de rebuild. Los SLO/umbrales se aprueban con carga real; no se inventan cifras. Alertas de lag o DLQ no autorizan a desactivar filtros ni a servir datos stale.
