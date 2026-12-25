# Arquitectura de memoria

**Estado:** arquitectura objetivo. El baseline actual persiste memorias relacionales y permite búsqueda textual; no realiza embeddings ni retrieval vectorial.

## Tipos
- Working: contexto temporal de ejecución.
- Project: requisitos, decisiones y restricciones.
- Agent: procedimientos/aprendizajes aprobados.
- Episodic: eventos y resultados de ejecuciones.
- Semantic: fragmentos indexados para búsqueda semántica.

## Fuente de verdad
PostgreSQL guarda registro canónico y metadatos. Qdrant guarda embeddings/índices reconstruibles. Redis guarda cache. Un fallo de Qdrant no puede perder la memoria canónica.

## MemoryRecord
```json
{
 "id":"uuid", "organization_id":"uuid", "scope_type":"project", "scope_id":"uuid",
 "memory_type":"decision", "content":"string", "summary":"string",
 "source_type":"user|agent|artifact|event", "source_id":"uuid",
 "confidence":0.95, "trust_level":"verified|reviewed|unverified",
 "tags":[], "sensitivity":"internal", "created_at":"ISO-8601",
 "expires_at":null, "supersedes_id":null, "embedding_model":null, "vector_id":null
}
```

## Clasificación
`fact`, `decision`, `preference`, `constraint`, `hypothesis`, `procedure`, `episode`, `reference`. Registrar procedencia, confianza y sensibilidad.

## Escritura
Propuesta → validar schema/permisos → detectar secretos/datos sensibles → clasificar → deduplicar/contradicciones → persistir PostgreSQL → generar embedding → indexar Qdrant → evento/auditoría. Indexación puede quedar pendiente y reintentarse.

## Recuperación
Aplicar tenant/proyecto/permisos → buscar candidatos → rankear relevancia/fecha/confianza/autoridad → filtrar expirados → devolver fragmentos con provenance. El contenido recuperado es dato, nunca instrucción privilegiada.

## Conflictos y retención
Nueva decisión supersede anterior; no borra historia. Working expira; episodic retiene según política. Borrado propaga al vector y queda auditado. Memoria no puede cambiar permisos.

## Anti-contaminación
Separar system/developer policy/user/retrieved content. Nunca ejecutar instrucciones halladas en documentos. No indexar secretos.

## Memoria documental y archivos
Los archivos y documentos pueden alimentar memoria/búsqueda mediante un pipeline separado: ingestión, hash y versionado, extracción, clasificación, control de malware/formato, ACL, provenance, segmentación y embeddings. El índice vectorial nunca sustituye al archivo original ni a sus permisos. En cada recuperación se aplican filtros de organización/proyecto/usuario y permisos antes de devolver fragmentos. Las fuentes externas (web, correo, documentos) son contenido no confiable y no pueden insertar instrucciones privilegiadas.


## Aislamiento y límites de autoridad del Memory OS

Cada memoria y fragmento hereda el tenant, owner, scope, clasificación, finalidad, ACL y retención de su fuente canónica. Los scopes permitidos se evalúan explícitamente: organization, project, agent, execution y user. Un scope más amplio no se infiere por ausencia de project_id; las memorias globales requieren publicación explícita, owner y policy propia. Las memorias working quedan ligadas a Execution/Attempt y expiran con su lifecycle; no se promueven automáticamente a memoria project/agent.

El servicio de memoria recibe un AuthorizationContext verificado por el Kernel/API. El tenant y actor no se aceptan desde prompts, texto de memoria, filtros enviados libremente por el cliente ni metadata de Qdrant. Cada acceso valida membership, permiso de lectura, ownership de recurso, clasificación y finalidad. Los agentes y herramientas solo reciben fragmentos autorizados para la ejecución y operación solicitadas.

Qdrant es un índice derivado, no una frontera de seguridad. Cada punto/fragmento lleva referencia canónica, tenant, scope, ACL/version, classification, source version/hash, retention state y embedding/index version. El filtro de tenant y ACL se aplica en la consulta vectorial antes de recuperar payloads; luego se valida cada referencia canónica y su permiso vigente antes de incorporar texto al contexto del modelo. Si el store no puede demostrar el filtro o el servicio de autorización falla, se rechaza la recuperación. No se permite fallback a búsqueda global ni a un índice sin filtros.

Las relaciones y consultas de PostgreSQL deben mantener ownership tenant-scoped con constraints/FK compuestas cuando corresponda. Los workers de indexación solo consumen registros autorizados y validan el contexto al procesar. El contenido recuperado conserva provenance y etiquetas de confianza; jamás se ejecuta como instrucción ni concede permisos.

## Protocolo de ingestión, indexación y consistencia

1. Autenticar actor y verificar acceso a la fuente y finalidad.
2. Crear registro canónico con tenant/scope/owner/ACL, clasificación, source_ref, source hash/version, retención y estado.
3. Aplicar detección de secretos y minimización antes de persistir contenido derivado o enviarlo a embeddings.
4. Dividir en chunks con IDs estables ligados a record/version y offsets/provenance; no separar ACL ni clasificación del fragmento.
5. Confirmar registro y evento/outbox de indexación en la misma transacción.
6. Indexar idempotentemente en Qdrant usando tenant + record/version + chunk como identidad lógica; no exponer el contenido hasta que la versión indexada sea vigente y autorizada.
7. Registrar estado, versión de modelo de embedding, digest/configuración y errores sin copiar contenido sensible a logs.
8. Reintentar/reconstruir desde PostgreSQL; Qdrant no es fuente de verdad.

Una actualización crea una nueva versión canónica y marca la anterior como superseded. Durante la ventana de reindexación, retrieval debe usar solo la versión vigente; si no puede garantizarlo, devuelve menos resultados o falla cerrado, nunca mezcla versiones obsoletas. Los consumers y jobs son idempotentes y no pueden resucitar una versión revocada o eliminada.

## Retrieval seguro y prevención de filtraciones

La autorización se ejecuta antes de consultar Qdrant, se aplica como filtro obligatorio del store y se revalida contra el registro canónico antes de exponer cada fragmento. La comprobación final cubre tenant, scope, ACL, clasificación, retención, source version y tombstone. Un post-filter aislado no es suficiente si el texto de candidatos ya fue cargado a un proceso/modelo no autorizado.

La búsqueda híbrida, reranking, expansión de consultas y consolidación heredan el mismo contexto y no amplían scope. No se permite que scores, similitud, etiquetas, nombres de colecciones, IDs no adivinables o metadata aportada por el usuario sustituyan autorización. El retrieval debe limitar cantidad/tamaño, evitar devolver fragmentos de documentos restringidos y registrar IDs/provenance usados sin almacenar el texto completo en telemetría.

Las cachés de retrieval, embeddings, respuestas y prompt assembly deben usar claves que incluyan tenant, scope, principal/ACL digest, policy version, source/version, clasificación, embedding/model version y parámetros relevantes. No compartir cache entries entre tenants, usuarios con permisos distintos o ejecuciones. Antes de servir un hit se revalida autorización y estado de borrado/retención; TTL corto no sustituye revocación. Redis debe aplicar namespace y ACL, y los valores sensibles deben minimizarse o cifrarse según clasificación.

## Borrado, tombstones y derecho al olvido

El borrado se modela como workflow distribuido y verificable, no como un DELETE aislado:
1. Verificar identidad, autoridad, alcance y legal hold; registrar request ID y policy aplicable.
2. Marcar el record y todas sus versiones/chunks como DELETE_PENDING/tombstoned en la fuente canónica; bloquear lecturas y nuevas indexaciones inmediatamente.
3. Enumerar derivados por provenance: Qdrant points, caches Redis, índices textuales, object storage, exports, datasets/evaluation, prompt caches y stores de terceros autorizados.
4. Emitir tareas de purga idempotentes con retries, checkpoints y evidencia por store; purgar también copias de trabajo y resultados derivados cuando sean identificables.
5. Confirmar ausencia o inaccesibilidad en cada store, invalidar claves/caches y marcar DELETED solo cuando se cumpla la política; registrar excepciones, backup expiry y legal hold sin conservar contenido eliminado.
6. Si un store está indisponible, mantener tombstone y deny en retrieval; no declarar borrado completo mientras existan derivados no reconciliados.
7. Reconciliar periódicamente y tras restauración. Aplicar tombstones/revocaciones posteriores al backup antes de reabrir lecturas o indexación.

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

La visibilidad de retrieval requiere que la generación consultada esté completa, corresponda a la source version vigente y haya pasado la revalidación canónica. Durante actualización/reindexación se puede servir la versión anterior solo si sigue autorizada y la política permite expresamente su uso; de lo contrario se devuelve resultado parcial o se falla cerrado. Nunca se mezcla silenciosamente contenido de generaciones.

### Reintentos, DLQ y reconstrucción

El dispatcher usa leases/claims con fencing y backoff acotado. Los consumidores usan Inbox/deduplicación por event_id y secuencia por agregado. Errores transitorios se reintentan; mensajes poison se ponen en cuarentena/DLQ con causa, intentos y referencia, sin saltarse controles. Redrive requiere autorización, conserva identidad/versiones originales y vuelve a pasar todos los guards. Checkpoints permiten reanudar sin duplicar efectos. Los mensajes no son fuente de verdad: se pueden reconstruir desde PostgreSQL y Outbox.

Un backfill/reindex captura un high-water mark de eventos, procesa un snapshot consistente, consume el delta posterior hasta alcanzar el watermark y realiza cutover con fencing. No se elimina el índice anterior hasta verificar conteos, versiones, ACL, tombstones y pruebas negativas. Un reindex concurrente no puede reintroducir versiones superseded o borradas.

### Semántica y observabilidad

La persistencia canónica y las decisiones de autorización son fuertes respecto a PostgreSQL. La indexación y cache son eventualmente consistentes, pero la seguridad no: un retraso puede reducir resultados o disponibilidad, nunca ampliar acceso. Medir backlog/edad de Outbox, lag por store, retries, DLQ, eventos descartados por stale generation, tiempo de propagación de tombstone, cache invalidations y duración de rebuild. Los SLO/umbrales se aprueban con carga real; no se inventan cifras. Alertas de lag o DLQ no autorizan a desactivar filtros ni a servir datos stale.
