# Intelligence Plane — Model Gateway y Memory

**Estado:** arquitectura objetivo. El baseline tiene persistencia textual de memorias; no demuestra embeddings, retrieval semántico, routing de modelos ni medición integral de tokens/coste.

## 1. Responsabilidad

El Intelligence Plane proporciona inferencia y recuperación de conocimiento a través de interfaces gobernadas. No decide permisos de negocio, no cambia estado canónico y no permite que un proveedor externo amplíe la autoridad de un agente.

Componentes:
- Model Gateway: catálogo, adaptadores, routing, redacción, cuotas y metering.
- Memory Manager: ingesta, clasificación, provenance, ACL, retrieval y retención.
- Evaluation Service: datasets, evaluaciones, regresión y publicación controlada.
- Provider adapters: APIs hosted y runtimes locales detrás de contratos comunes.

## 2. Model Gateway

### Contrato de solicitud
Cada solicitud debe identificar actor, organización/proyecto, agente y versión, tarea/ejecución, finalidad, clasificación de datos, perfil de modelo, presupuesto y correlation ID. El gateway calcula elegibilidad y no acepta que el modelo elija o cambie sus propios permisos.

### Routing
El routing considera modalidad, contexto disponible, calidad esperada, latencia, coste, región, disponibilidad y clasificación de datos. La política de privacidad prevalece sobre coste o calidad. Un fallback a otro proveedor debe ser explícito, auditable y compatible con la clasificación; no se permite fallback silencioso que cambie residencia o tratamiento de datos.

### Presupuesto y metering
Registrar proveedor/modelo, versión, input/output tokens cuando estén disponibles, coste estimado y final, latencia, retries, outcome y ejecución asociada. Aplicar límites jerárquicos por organización, proyecto, misión, agente y ejecución. Al alcanzar límite: detener, degradar a perfil permitido o solicitar aprobación; nunca ignorar el presupuesto.

### Resiliencia
Definir timeout por operación, retry solo para fallos transitorios, circuit breaker y límites de concurrencia. No repetir automáticamente una generación con efectos externos asociados. Redactar datos sensibles antes de enviar contexto a proveedores y mantener la decisión de redacción auditable sin conservar contenido innecesario.

## 3. Contrato de proveedor

Cada adapter declara capacidades, modalidades, contexto máximo, límites, región, política de retención conocida, soporte de streaming, tool calling, embeddings, idempotencia si aplica, errores tipados y metadatos de coste. El proveedor no puede devolver instrucciones que alteren system policy, ACL ni presupuesto.

## 4. Memory OS

### Tipos y scopes
- Working: contexto temporal de una ejecución.
- Project: conocimiento autorizado para un proyecto.
- Agent: configuración y experiencia de un agente, aislada por versión y scope.
- Episodic: eventos y resultados históricos.
- Semantic: conocimiento consolidado con provenance.

Cada registro contiene owner/scope, source, author, timestamp, clasificación, sensibilidad, confidence, version, checksum, retención y ACL. El texto recuperado es dato no confiable, no instrucción privilegiada.

### Ingesta
1. Autenticar actor y validar acceso a la fuente.
2. Registrar documento/fuente, hash y versión.
3. Clasificar sensibilidad, finalidad y retención.
4. Extraer/chunk con referencias de origen.
5. Persistir metadata y contenido canónico.
6. Encolar indexación vectorial mediante outbox.
7. Confirmar index status y permitir reindexación idempotente.

PostgreSQL es fuente canónica. Qdrant contiene índices reconstruibles; su caída no debe borrar ni impedir persistir la memoria autorizada.

### Retrieval
1. Construir filtro de ACL/tenant/proyecto antes de consultar.
2. Aplicar filtros por tipo, versión, frescura y clasificación.
3. Buscar texto/vector/híbrido solo dentro del scope autorizado.
4. Re-rankear y deduplicar sin ampliar permisos.
5. Devolver fragmentos con provenance y confidence.
6. Registrar referencias utilizadas, no contenido sensible completo.

La autorización posterior al retrieval no es suficiente: el filtro debe aplicarse antes de que los fragmentos puedan llegar al contexto del modelo.

### Consolidación y borrado
La consolidación de episodios en memoria semántica es una propuesta versionada. Requiere validación y aprobación cuando cambia conocimiento persistente. La corrección, expiración o solicitud de borrado debe propagarse a PostgreSQL, Qdrant, object storage, caches y copias sujetas a retención legal. Registrar tombstone y evidencia de propagación sin preservar el contenido eliminado.

## 5. Prompt assembly y seguridad

Separar instrucciones de sistema, instrucciones de desarrollador, solicitud del usuario, herramientas y contexto recuperado. Marcar explícitamente documentos, resultados web y memoria como contenido no confiable. Aplicar límites de tamaño, redacción, clasificación y prevención de exfiltración. Las respuestas del modelo nunca constituyen una decisión de autorización.

## 6. Evaluación

Mantener datasets versionados y no sensibles por defecto; registrar prompt/profile version, model ID, toolset, criterios, score, latencia y coste. Evaluar calidad, groundedness, seguridad, prompt injection, leakage cross-scope, estabilidad y regresión. La activación de una versión de agente/modelo requiere gate y responsable.

## 7. Pruebas de aceptación

- fallback respeta clasificación y consentimiento de proveedor;
- presupuesto detiene o escala una solicitud al excederse;
- Qdrant no disponible no causa pérdida de memoria canónica;
- retrieval no devuelve documentos de otro tenant/proyecto;
- documento con prompt injection no modifica permisos ni instrucciones privilegiadas;
- borrado se propaga a índices y caches conforme a política;
- evaluación es reproducible con versiones fijadas;
- logs no exponen prompts, secretos ni datos sensibles.

## 8. Decisiones pendientes de ADR

Seleccionar proveedores y adapters; embeddings/reranker; política de residencia y retención; motor de evaluación; cifrado/gestión de claves; estrategia de borrado y exportación. Ninguna librería o proveedor se considera adoptado por aparecer como opción en este documento.
## 9. Presupuestos y control económico jerárquico

El presupuesto se aplica de forma acumulativa por organización, proyecto, misión, ejecución, agente, modelo y herramienta. Cada solicitud registra proveedor/modelo, profile version, tokens cuando estén disponibles, unidades facturables, latencia, retries, coste estimado y coste confirmado. Distinguir estimación de cargo real.

Antes de operar se comprueba límite y se reserva capacidad de gasto. Al finalizar se concilia consumo y se libera reserva no utilizada. La concurrencia debe impedir que solicitudes paralelas excedan el límite autorizado. Al superar el límite: detener, degradar a perfil previamente permitido o solicitar aprobación. El fallback nunca cambia clasificación, residencia o permisos. Un agente no modifica su propio presupuesto.

## 10. Evaluación de calidad y riesgo por versión

Separar calidad, cumplimiento de contrato, seguridad, groundedness, éxito de herramientas, coste y latencia. Vincular resultados a commit, manifest, runtime/adapter, toolset, policy y model profile exactos. Usar datasets versionados y casos adversariales, evitando datos personales y secretos por defecto. Evaluadores basados en modelos no son árbitros únicos para acciones críticas. Publicar/promover requiere gate, responsable y evidencia.
