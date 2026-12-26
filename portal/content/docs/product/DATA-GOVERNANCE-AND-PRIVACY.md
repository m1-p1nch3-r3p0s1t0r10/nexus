# Gobierno de datos y privacidad

**Estado:** especificación objetivo. No constituye certificación legal ni demuestra controles implementados.

## 1. Principios

Minimización, finalidad definida, acceso por necesidad, clasificación, procedencia, retención limitada, borrado verificable, portabilidad y separación por organización/proyecto. Los datos de prompts, outputs y memoria se tratan como datos de negocio potencialmente sensibles.

## 2. Clasificación propuesta

| Nivel | Ejemplos | Tratamiento mínimo |
|---|---|---|
| Public | Información aprobada para difusión | Acceso público solo por decisión del propietario |
| Internal | Metadatos operativos y documentación interna | Acceso autenticado y logging saneado |
| Confidential | Datos de proyecto, documentos privados, código fuente | ACL por organización/proyecto; cifrado y redacción |
| Restricted | Credenciales, tokens, datos personales sensibles, secretos comerciales críticos | No incluir en prompts/logs; acceso efímero, explícito y auditado |

La clasificación se hereda por defecto desde la fuente más restrictiva. Una transformación no reduce clasificación sin una regla de desclasificación aprobada.

## 3. Inventario y ownership

Cada dataset, documento, memoria, artefacto y evento debe declarar owner, purpose, scope, classification, source/provenance, created_at, retention_policy, access policy y lifecycle state. El proyecto es un scope lógico, no sustituto de la identidad del tenant.

## 4. Ciclo de vida

- **Collect:** registrar fuente, autorización y propósito.
- **Ingest:** validar tipo/tamaño, calcular checksum, analizar contenido y asignar clasificación.
- **Transform:** conservar vínculo con la fuente y registrar transformador/versión.
- **Index:** indexar solo contenido autorizado; mantener referencias canónicas y ACL.
- **Retrieve:** aplicar autorización y filtros de scope antes de devolver fragmentos.
- **Share/export:** revisar destinatario, clasificación, formato y expiración.
- **Retain:** aplicar política por categoría y obligaciones de conservación.
- **Delete:** borrar o anonimizar fuentes, copias, índices, caches y artefactos derivados conforme al alcance; registrar evidencia sin conservar el contenido eliminado.

## 5. Memoria y recuperación

La memoria vectorial es derivada y nunca autoridad de permisos. Cada fragmento conserva source_ref, tenant/project scope, classification, source hash, ingestion version y retention state. La autorización se evalúa antes de retrieval y se revalida antes de exponer el contenido. Los resultados recuperados son datos no confiables, no instrucciones privilegiadas.

## 6. Privacidad en modelos externos

Antes de enviar datos a un proveedor hosted, aplicar policy por clasificación, región, contrato y finalidad. Redactar o minimizar datos cuando sea posible. El fallback entre proveedor local y hosted requiere evaluación explícita de privacidad y coste; nunca cambiar silenciosamente el destino de datos.

## 7. Retención y borrado

Las duraciones concretas se definen por tipo de dato, jurisdicción, contrato y finalidad. No inventar un periodo universal. Cada política debe especificar trigger, duración, legal hold, borrado primario, propagación a derivados, backup expiry y evidencia. El borrado de backups puede ser diferido hasta su expiración documentada, con controles para evitar reintroducir datos borrados durante una restauración.

## 8. Derechos y solicitudes

El producto debe ofrecer flujos controlados para exportar, corregir, restringir o borrar datos cuando corresponda. Verificar identidad y autoridad del solicitante; registrar alcance, sistemas consultados, excepciones y resultado. Los requisitos legales concretos requieren revisión jurídica para cada mercado.

## 9. Controles de aceptación

- Tests negativos de acceso cruzado en API, memoria, eventos, artefactos, búsquedas y workers.
- Retrieval no devuelve fragmentos fuera del scope.
- Secretos no aparecen en logs, trazas, prompts persistidos ni embeddings.
- Borrado elimina o invalida índices derivados y documenta copias de backup.
- Fallback de proveedor respeta clasificación y región.
- Exportaciones verifican ACL, integridad y expiración.


## 10. Controles ampliados para datos derivados y memoria

### 10.1 Grafo de provenance y derivados
Cada transformación conserva una relación navegable desde el dato canónico hasta sus derivados: chunks, embeddings, índices, caches, resúmenes, exports, datasets de evaluación y copias enviadas a proveedores. La relación incluye source ID/version/hash, transformador y versión, timestamp, tenant/scope, clasificación, finalidad, ACL y política de retención. No se puede publicar un derivado sin provenance suficiente para localizarlo, autorizarlo, corregirlo y eliminarlo.

### 10.2 Deny-first durante borrado
Una solicitud aprobada sin impedimento legal crea en una transacción canónica el tombstone/estado `DELETE_PENDING`, incrementa la generación y escribe Outbox. Desde ese commit se bloquean retrieval, lecturas, cache hits, prompt assembly y nuevas indexaciones para todas las versiones afectadas; la purga física es asíncrona, idempotente y reconciliable. Mantener estado por store (`PENDING`, `PURGED`, `INACCESSIBLE_BY_POLICY`, `FAILED`, `EXCEPTION`) y no presentar la solicitud como completada mientras queden stores online sin reconciliar. El tombstone conserva solo referencias mínimas no sensibles, no contenido ni embedding.

### 10.3 Restauración y no resurrección
La restauración aplica un ledger durable de borrados, restricciones, revocaciones, legal holds y cambios de retención posteriores al backup antes de habilitar consultas o workers. Redis se reconstruye vacío y Qdrant desde fuentes canónicas reconciliadas; nunca se confía en snapshots derivados como autoridad. Mantener retrieval/index workers bloqueados hasta reconciliar tombstones y desired/applied generations. Verificar consultas negativas para IDs borrados, versiones superseded, scopes revocados y datos bajo hold.

### 10.4 Embeddings, logs y proveedores
Los embeddings pueden revelar características del texto de origen y se clasifican al menos al mismo nivel que la fuente, salvo evaluación aprobada que justifique otro nivel. No incluir secretos, credenciales ni Restricted data en embeddings o evaluaciones por defecto. Logs y trazas almacenan IDs, decisiones, versiones, métricas y referencias; el contenido completo solo bajo necesidad, autorización y retención explícita. Proveedores externos reciben solo el mínimo autorizado y los derivados quedan incluidos en el inventario de transferencia, región, contrato y borrado.

### 10.5 Cachés
Cada cache entry sensible queda vinculada a tenant, scope, principal/ACL digest, policy version, source version y clasificación. Revalidar permiso y tombstone en cada hit. La expiración TTL es una medida de reducción de riesgo, no mecanismo de revocación o borrado suficiente. Los caches compartidos entre tenants se prohíben para contenido privado, embeddings, prompt context y resultados recuperados.

### 10.6 Criterios de aceptación adicionales
- `memory_type` y `scope_type` son dimensiones independientes; Project/Agent no son tipos de memoria.
- No se generan embeddings ni se escribe Qdrant dentro de la transacción canónica; Outbox/Inbox y version fencing gobiernan la proyección.
- Una versión superseded, tombstoned o DELETE_PENDING nunca se sirve durante reindexación.
- Legal hold bloquea la purga física cubierta y mantiene la solicitud abierta; no equivale a borrado completado.
- `DELETED` se refiere a purga/inaccesibilidad de fuentes y stores online bajo control; backups retenidos se rastrean como `BACKUP_EXPIRY_PENDING`, inaccesibles y no reindexables.
- Borrado bloquea inmediatamente lectura y cache hit, aunque la purga vectorial esté pendiente.
- Cada derivado tiene provenance suficiente para purga y auditoría.
- Embedding no reduce clasificación ni elimina obligaciones de la fuente.
- Restore no resucita borrados/revocaciones posteriores al backup.
- Una purga parcial o store no disponible se reporta como pendiente, nunca como borrado completo.
- El test cross-tenant se ejecuta también sobre reranking, caché, export y contexto final del modelo.


## 11. Consistencia de derivados, eventos y borrado concurrente

La consistencia entre fuente y derivados es parte del control de privacidad. La transacción que cambia un registro canónico persiste la intención de indexación, invalidación o purga en Outbox; la entrega asíncrona es at-least-once y los consumidores deduplican mediante Inbox/event ID y secuencia/generación. Los workers generan embeddings solo después del commit. Cada derivado conserva source version, event ID/generación, tenant/scope y provenance. Un evento duplicado/atrasado no puede restaurar una versión superseded ni una purga pendiente.

El tombstone canónico prevalece sobre cualquier indexación, backfill, retry o restore concurrente. Los workers comprueban tombstone y versión deseada inmediatamente antes de escribir y antes de confirmar el trabajo. Si la fuente canónica no está disponible, no se escribe ni se expone el derivado. La autorización debe permanecer fail-closed aunque Qdrant, Redis, Outbox o un proveedor estén degradados.

Una purga pendiente mantiene el estado restringido y la evidencia por store. El redrive de mensajes y la reconstrucción de índices son operaciones controladas, idempotentes y auditadas; no pueden modificar el alcance original ni saltarse validaciones. El cutover de un índice nuevo exige snapshot consistente, high-water mark, catch-up de eventos y pruebas negativas antes de retirar el anterior. Los SLO de frescura y propagación se fijan con mediciones reales, sin usar TTL como sustituto de revocación.
