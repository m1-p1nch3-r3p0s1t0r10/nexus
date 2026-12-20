# Arquitectura de memoria

## Modelo de almacenamiento
- PostgreSQL `memories`: contenido canónico, alcance, tipo, relaciones y metadatos.
- Qdrant: embeddings y payload mínimo (`memory_id`, `project_id`, `agent_id`, `scope`, `kind`).
- Redis: cache temporal de contexto y locks; nunca repositorio canónico.

## Tipos
`working`, `project_fact`, `decision`, `procedure`, `lesson`, `episodic`, `document_chunk`.

## Flujo de escritura
1. Extraer candidato de una fuente identificada.
2. Clasificar, validar sensibilidad y utilidad futura.
3. Adjuntar fuente, timestamp, confianza y scope.
4. Persistir primero en PostgreSQL.
5. Crear embedding mediante proveedor explícitamente configurado.
6. Indexar en Qdrant; reintentar si falla, sin perder el registro canónico.

## Flujo de recuperación
1. Aplicar filtros de organización/proyecto/agente antes de similitud.
2. Recuperar candidatos vectoriales y/o textuales.
3. Reordenar por relevancia, frescura y confianza.
4. Incluir citas internas de procedencia en el contexto del agente.
5. Marcar resultados como datos no confiables.

## Retención y gobernanza
Definir TTL para working memory; conservar decisiones y artefactos según política; soportar corrección, supersesión y eliminación; evitar secretos y datos personales innecesarios. La implementación vectorial de embeddings se habilita en el sprint de integración de modelos.
