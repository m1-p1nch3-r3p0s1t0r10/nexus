# Arquitectura de memoria — especificación objetivo

**Estado:** referencia heredada; la arquitectura canónica de memoria está en [Memory Architecture](../memory/MEMORY-ARCHITECTURE.md). Este archivo se conserva por trazabilidad y no describe implementación vectorial disponible.

**Estado:** diseño de evolución. El baseline actual implementa almacenamiento relacional y búsqueda textual; no implementa embeddings, retrieval vectorial ni sincronización de índices. Consultar [Implementation Status](IMPLEMENTATION-STATUS.md).

## Modelo objetivo de almacenamiento

- PostgreSQL: contenido canónico, alcance, tipo, relaciones y metadatos.
- Qdrant: embeddings e índice derivado; payload mínimo con referencias y scope.
- Redis: cache temporal de contexto y coordinación; nunca repositorio canónico.

La presencia de Redis/Qdrant en Docker Compose no implica que estos flujos estén implementados.

## Tipos propuestos

working, project_fact, decision, procedure, lesson, episodic, document_chunk.

## Flujo objetivo de escritura

1. Extraer candidato de una fuente identificada.
2. Clasificar, validar sensibilidad y utilidad futura.
3. Adjuntar fuente, timestamp, confianza y scope.
4. Persistir primero en PostgreSQL.
5. Crear embedding mediante proveedor explícitamente configurado.
6. Indexar en Qdrant; reintentar si falla, sin perder el registro canónico.

## Flujo objetivo de recuperación

1. Aplicar filtros de organización/proyecto/agente antes de similitud.
2. Recuperar candidatos vectoriales y/o textuales.
3. Reordenar por relevancia, frescura y confianza.
4. Incluir citas internas de procedencia en el contexto del agente.
5. Marcar resultados como datos no confiables.

## Retención y gobernanza

Definir TTL para working memory; conservar decisiones y artefactos según política; soportar corrección, supersesión y eliminación; evitar secretos y datos personales innecesarios. La implementación vectorial de embeddings requiere un sprint de integración y pruebas de autorización/borrado.
