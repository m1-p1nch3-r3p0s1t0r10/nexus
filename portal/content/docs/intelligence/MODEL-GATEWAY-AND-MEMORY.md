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

### Provenance y evidencia de inferencia
La respuesta del proveedor no es la fuente de verdad de su propia identidad ni de su consumo. El Gateway registra un recibo de inferencia ligado a request_id, Execution/Attempt, correlation_id, adapter identity/version/digest, endpoint lógico aprobado, proveedor y deployment identificados por configuración del servidor, modelo solicitado y modelo efectivo, versión/digest de pesos cuando sea observable, perfil y parámetros efectivos, modalidad, región/residencia, timestamps, outcome, retries, latencia y referencias al ledger. Distinguir tres clases: (1) configuración y decisión observadas por NEXUS; (2) métricas medidas localmente por el adapter/Gateway; (3) usage/cost declarados por el proveedor y conciliados posteriormente. Cada campo lleva source, observed_at y confidence/status; nunca presentar datos declarados como verificados. Si el proveedor oculta el deployment exacto, registrar esa limitación y no afirmar reproducibilidad bit a bit.

Los identificadores de modelo deben resolverse a un deployment/model revision fijado por allowlist al crear la solicitud. Un alias mutable se registra como alias solicitado más target efectivo y momento de resolución; no se usa como identidad inmutable del snapshot. Un cambio de target crea una nueva versión de perfil/configuración y pasa por evaluación/gate. El Gateway no acepta model IDs, endpoints, región, headers de proveedor ni parámetros de seguridad arbitrarios procedentes del prompt/agente.

### Uso, streaming y conciliación
El recibo separa tokens/unidades estimados, reportados por proveedor y conciliados; input/output/cache/reasoning tokens solo cuando el proveedor define su semántica. Registrar finish reason, truncamiento, cancelación, respuesta parcial y usage final ausente. En streaming, el cierre de conexión no equivale a cero consumo ni a generación completada: mantener estado de conciliación y reserva abierta hasta resultado o ventana de incertidumbre definida por adapter. Reintentos usan un nuevo provider request ID y registran relación causal; nunca sumar dos veces el mismo recibo ni asumir idempotencia del proveedor sin evidencia contractual. La reserva presupuestaria cubre retries y cargos tardíos; un timeout después de enviar la solicitud requiere consultar/reconciliar antes de liberar saldo o repetir si el riesgo de doble cargo/resultado no es aceptable.

### Verificación de capacidades
Las capacidades del adapter/proveedor son declaraciones sujetas a conformance por combinación exacta de adapter, provider API/version, model deployment, modalidad y parámetros. Una capacidad no probada se marca unknown/unsupported, no true. La suite cubre context limits reales, structured output, tool calling, streaming, cancelación, usage semantics, retención, residencia, rate limits, idempotencia, errores y comportamiento ante timeout. El Gateway falla cerrado para requisitos obligatorios no verificados; los cambios de proveedor/modelo no pueden degradar en silencio la clase de seguridad o el tratamiento de datos.

## 3. Contrato de proveedor

Cada adapter declara capacidades, modalidades, contexto máximo, límites, región, política de retención conocida, soporte de streaming, tool calling, embeddings, idempotencia si aplica, errores tipados y metadatos de coste. El proveedor no puede devolver instrucciones que alteren system policy, ACL ni presupuesto.

## 4. Memory OS

### Tipos y scopes
Tipo y scope son dimensiones independientes. Los tipos son `working` (contexto temporal de Execution/Attempt), `episodic` (eventos/resultados), `semantic` (conocimiento consolidado con provenance) y `procedural` (procedimientos aprobados/versionados). `fact`, `decision`, `preference`, `constraint`, `hypothesis`, `procedure`, `episode` y `reference` son categorías semánticas. Los scopes son `organization`, `project`, `agent`, `execution` y `user`; Project y Agent describen ownership/scope, no tipos de memoria. Working no se promueve automáticamente a scope duradero.

Cada registro contiene tenant, owner, scope, purpose, source/provenance, author, timestamp, clasificación, sensibilidad, confidence, versión, ACL/version, retención y lifecycle. El texto recuperado es dato no confiable, no instrucción privilegiada.

### Ingesta e indexación
1. Autenticar actor y validar acceso a la fuente y finalidad.
2. Registrar source reference, hash y versión; clasificar y minimizar.
3. En una transacción PostgreSQL persistir registro canónico, desired generation y evento Outbox.
4. Tras el commit, dispatcher entrega al menos una vez; Inbox deduplica y valida tenant, versión, generation y tombstone.
5. El consumidor genera embedding con modelo/configuración fijados e indexa Qdrant idempotentemente.
6. Verificar applied generation y marcarla visible solo tras comprobar ACL, source version y tombstone.
7. Registrar errores/estado sin contenido sensible y permitir retry/rebuild desde PostgreSQL.

No generar embeddings ni escribir Qdrant dentro de la transacción canónica. PostgreSQL es fuente de verdad. Qdrant contiene índices reconstruibles; Redis es caché no autoritativa. La caída de esos stores no impide persistir memoria canónica ni relaja autorización.

### Retrieval
1. Construir filtro de ACL/tenant/proyecto antes de consultar.
2. Aplicar filtros por tipo, versión, frescura y clasificación.
3. Buscar texto/vector/híbrido solo dentro del scope autorizado.
4. Re-rankear y deduplicar sin ampliar permisos.
5. Devolver fragmentos con provenance y confidence.
6. Registrar referencias utilizadas, no contenido sensible completo.

La autorización posterior al retrieval no es suficiente: el filtro debe aplicarse antes de que los fragmentos puedan llegar al contexto del modelo.

### Consolidación y borrado
La consolidación de episodios en memoria semántica/procedural es una propuesta versionada y requiere validación/aprobación del owner antes de publicar conocimiento persistente. La corrección, expiración o solicitud de borrado sigue el workflow de [Memory Architecture](../memory/MEMORY-ARCHITECTURE.md): tombstone y deny-first en el commit canónico, purga idempotente de derivados, estados por store y reconciliación. `DELETED` solo indica que fuentes y stores online bajo control están purgados/inaccesibles; backups sujetos a retención documentada se registran como `BACKUP_EXPIRY_PENDING`, inaccesibles y no reindexables. Un legal hold impeditivo mantiene el caso abierto y bloquea la purga física; nunca se presenta como borrado completado. La recuperación aplica el ledger de borrados/restricciones posterior al backup antes de reabrir retrieval.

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

## 11. Composición opcional de motores de inferencia

El Model Gateway puede enrutar a un *Inference Compositor Adapter* que coordine motores de inferencia locales o remotos. [NeuralSplice](https://github.com/joshuaswarren/neuralsplice) es una referencia para evaluación técnica, no un proveedor seleccionado ni una dependencia obligatoria.

### 11.1 Contrato y flujo
El Model Gateway sigue siendo la única entrada autorizada para solicitudes de modelos. El adapter debe declarar:
- identidad, versión y digest del adapter; contrato NEXUS soportado;
- endpoint lógico registrado, región y clasificación admitida;
- motores y modelos disponibles, identificadores exactos y formatos;
- modalidades, contexto máximo, streaming, cancelación y límites;
- capacidades de composición verificadas por combinación, no por producto en general;
- compatibilidad de tokenizer y estado cuando se solicite transferencia;
- métricas de latencia, consumo, errores, retries y modo efectivo de ejecución.

La respuesta normalizada incluye proveedor/compositor, motor efectivo, modelo, versión, perfil, modo efectivo (directo, proxy o composición), identificador de solicitud, uso, latencia y error tipado. Los campos desconocidos no se interpretan como capacidades disponibles.

### 11.2 Seguridad y privacidad
El Model Gateway aplica autorización, clasificación, redacción, residencia y presupuesto antes de enviar la solicitud. Solo se enruta a destinos preconfigurados y permitidos. No aceptar URL, host, puerto, archivo de modelo ni nombre de motor arbitrario desde el prompt o la salida del agente. El adapter no recibe credenciales globales ni acceso a PostgreSQL, Redis, Qdrant, Docker socket o secretos del host.

Los logs registran decisiones y métricas sin guardar prompts, secretos ni contenido sensible innecesario. Un fallback debe cumplir exactamente las restricciones de privacidad, residencia, consentimiento y presupuesto del perfil original; de lo contrario, se rechaza y se solicita intervención.

### 11.3 Exactitud y estado de sesión
La caché de atención y otros estados internos pertenecen al motor/compositor. No son memoria de NEXUS ni estado de negocio exportable por defecto. La transferencia entre motores requiere coincidencia comprobada de tokenizer, vocabulario, arquitectura, capas, geometría, codificación, posición, estado recurrente cuando aplique y protocolo. La falta de una propiedad o de una prueba obliga a permanecer en un único motor.

La decodificación especulativa y la verificación por lotes se habilitan solo por modelo, motor, versión y hardware después de comparar contra una referencia nativa. En modos deterministas, la aceptación requiere paridad de IDs de tokens; una comparación de texto no es suficiente. La ejecución normal debe seguir disponible cuando la optimización no califique.

### 11.4 Rendimiento y promoción
No promover una ruta por un benchmark publicado por un tercero. Ejecutar pruebas pareadas con mismo modelo/pesos/cuantización, hardware, prompts, longitud de contexto, concurrencia y parámetros. Registrar arranque frío y caliente por separado, latencia de primer token, tokens por segundo, latencia total, memoria, coste, errores y dispersión. Repetir en orden alternado y conservar recibos. Una mejora solo es válida para la matriz exacta que se probó.

### 11.5 Estado de adopción
Esta sección es especificación objetivo. No demuestra que exista el adapter, que NeuralSplice esté instalado, que sus protocolos estén integrados ni que se haya obtenido una mejora en hardware NEXUS. La evaluación debe pasar por ADR-012, conformance, threat review y aprobación por entorno.


## 12. Investigación de proveedores y componentes externos

La comparación de motores y librerías se mantiene en [External Technology Research](EXTERNAL-TECHNOLOGY-RESEARCH.md). Los candidatos actuales incluyen vLLM/SGLang para serving; LiteLLM para routing/proxy; Mem0, Graphiti y Cognee para memoria/conocimiento; DSPy/GEPA para optimización offline; Promptfoo/Ragas para evaluación; y Langfuse/Phoenix con OpenTelemetry para observabilidad. Ninguno queda adoptado por aparecer en la lista.

### 12.1 Reglas de selección del Model Gateway
- Comparar vLLM y SGLang bajo el mismo modelo, pesos, cuantización, hardware, contexto y concurrencia. Elegir por perfil medido, no por claims generales.
- LiteLLM, si supera revisión de supply chain, solo implementa routing/protocol compatibility detrás del Model Gateway; NEXUS conserva elegibilidad, policy, presupuesto, redacción, residencia, auditoría y fallback permitido.
- Fijar versiones y digests. Revisar advisories primarios y rangos afectados antes de cada adopción/actualización. No instalar `latest` ni exponer secretos amplios al proxy.
- Una caché de prefijos/KV o respuestas debe incluir scope, clasificación, versión de modelo/prompt y política; no puede reutilizar contexto privado entre tenants, proyectos o ejecuciones.

### 12.2 Reglas de selección de memoria
- Mem0/Graphiti/Cognee se evalúan como backends o servicios derivados detrás de MemoryProvider, no como autoridad de ACL o fuente canónica.
- PostgreSQL conserva registro, provenance, clasificación, owner, retención y tombstones; Qdrant/grafos son índices/proyecciones reconstruibles.
- Medir retrieval temporal, precisión, duplicados, contradicciones, frescura, coste y latencia; probar cross-tenant negatives y borrado propagado.
- Optimizar primero Qdrant existente (búsqueda híbrida, filtros, reranking y payload indexes) antes de introducir otra base vectorial.

### 12.3 Optimización de prompts
DSPy/GEPA son candidatos para optimización offline, no autoridades de producto ni dependencias adoptadas. El optimizador recibe únicamente un contrato de tarea, ejemplos permitidos, métricas y límites; no recibe secretos, credenciales, policy interna no necesaria, permisos, tool grants ni datos de holdout. Los prompts, demos, ejemplos recuperados y feedback se consideran datos no confiables: una instrucción embebida no puede modificar el objetivo, policy, split ni permisos del optimizador.

Cada experimento fija prompt/program version y digest, canonicalización, dataset/split digest, métricas y rúbricas, modelo/deployment, parámetros, optimizer/version, código/commit, entorno, seed cuando aplique y límites de coste/iteraciones. Separar cambios de texto, selección de ejemplos, estrategia de prompting, modelo y parámetros; si se cambian simultáneamente, registrar el diseño factorial/ablation o no atribuir causalidad a un único cambio. El optimizador no puede editar el evaluator, bajar umbrales, borrar casos fallidos, consultar labels del holdout, cambiar toolset/policy ni publicar automáticamente.

La función objetivo es multiobjetivo y con restricciones: calidad por clase de tarea, seguridad, adherencia, groundedness, formato, coste, latencia y estabilidad. Seguridad, autorización, aislamiento, privacidad y ausencia de leakage son guardrails no compensables: no se pueden intercambiar por una mejora de calidad o coste. Registrar frontera de Pareto o trade-offs y explicar por qué una candidata domina o no domina al baseline. Un prompt más corto, mayor score del juez o menor coste aislado no prueba una mejora global.

Las propuestas se guardan como artefactos inmutables en estado draft, se evalúan primero en train/dev y luego mediante gate independiente sobre validation/holdout sellado. La promoción requiere comparación estadística suficiente, revisión humana, aprobación de owner y seguridad, digest fijado y rollback. El runtime registra el prompt version/digest realmente renderizado; el prompt no puede sobreescribir system policy, authorization context ni el contrato del Kernel. No optimizar mediante captura de chain-of-thought privado; usar salidas estructuradas, evidencia observable y rúbricas permitidas.

### 12.4 Estado
Esta sección amplía la especificación de evaluación. No demuestra que existan adapters, proveedores conectados, retrieval semántico, optimización automática ni benchmarks ejecutados.



## 13. Protocolo de reserva concurrente de presupuesto

La frase "comprobar y reservar" requiere una operación atómica para evitar que dos solicitudes observen simultáneamente el mismo saldo disponible. La implementación deberá usar transacción serializable, bloqueo de fila con orden determinista o compare-and-swap respaldado por una restricción de unicidad; el mecanismo elegido se documentará en el diseño de persistencia.

Cada reserva contiene al menos: `reservation_id`, tenant y scope, actor/servicio, recurso presupuestario, Execution/Attempt o correlation ID, policy version, unidad/cantidad, moneda cuando aplique, idempotency key, estado, expiración, timestamps y referencias al ledger. La clave idempotente se limita al scope autorizado y queda ligada al hash canónico de la solicitud.

Estados mínimos de reserva: `RESERVED`, `PARTIALLY_CONSUMED`, `CONSUMED`, `RELEASED`, `EXPIRED` y `RECONCILIATION_REQUIRED`. Una reserva expirada no se libera solo por reloj si existe una operación externa posiblemente aceptada; primero se reconcilia. Los ajustes y liberaciones generan ledger entries compensatorias, nunca borran movimientos previos.

El gateway debe fallar cerrado cuando no pueda confirmar una reserva requerida o cuando el ledger esté inconsistente. Los proveedores que reportan uso/cargos con retraso requieren una ventana de conciliación y un margen de seguridad definidos por policy. No se puede garantizar un límite monetario estricto si el proveedor no ofrece cotización, límite duro o mecanismo de corte fiable; esa limitación debe declararse por adapter y el perfil debe bloquearse o aceptar explícitamente un techo de riesgo.

Criterios de aceptación: carrera de dos o más solicitudes por el saldo restante; replay de la misma clave; misma clave con payload distinto; caída entre reserva y envío; timeout tras envío; cargo tardío; expiración con outcome incierto; liberación duplicada; y cambio de policy con reservas activas. Esta sección es contrato pendiente, no evidencia de implementación.

## 14. Contrato de evidencia y cambios de modelo

Toda inferencia produce un registro append-only o una referencia a evidencia inmutable; correcciones de usage se registran como ajustes enlazados, nunca sobrescribiendo el recibo original. El ledger conserva moneda/unidad, tarifa y versión de pricing aplicada, fuente de tarifa, estimación, cargo reportado, cargo conciliado, impuestos/fees cuando estén disponibles y estado de disputa. No convertir tokens en coste con una tarifa actual si la ejecución usó otra; conservar el pricing snapshot o declarar que el coste es estimado.

Una solicitud que cambia de proveedor/modelo por fallback conserva la decisión original, motivo, policy y consentimiento; el target efectivo se registra como nuevo intento de inferencia dentro de la misma operación lógica. El fallback solo se permite si perfil, clasificación, región, retención, capacidades, coste máximo y consentimiento son compatibles. De lo contrario, detener y escalar. No usar fallback para eludir un límite, rate limit, policy denial o evaluación fallida.

Los datos de inferencia se minimizan: no persistir prompt/output completo en el ledger por defecto. La evidencia puede referenciar artefactos clasificados con ACL y retención, redacción aplicada y hashes canónicos, pero un hash no sustituye consentimiento ni autorización. La telemetría no debe incluir secretos, contenido privado o datos personales innecesarios.
