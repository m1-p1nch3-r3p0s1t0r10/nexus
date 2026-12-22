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
