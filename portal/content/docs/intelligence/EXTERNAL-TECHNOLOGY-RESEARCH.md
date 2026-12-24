# Investigación de tecnologías externas para mejorar NEXUS

**Fecha de corte de la investigación:** 2026-12-24  
**Estado:** investigación y propuesta documental; no es decisión de adopción ni evidencia de integración.  
**Rama de trabajo:** `docs/nexus-agent-platform-proposal`  
**Autoridad:** NEXUS conserva Kernel, contratos, identidad, autorización, estado canónico, presupuestos, memoria canónica, auditoría y políticas.

> **Regla de lectura:** la presencia de un repositorio en este documento significa que merece evaluación, no que NEXUS lo haya adoptado, instalado, probado o desplegado. Todas las capacidades y licencias deben verificarse contra el tag/commit exacto que se pretenda utilizar antes de aprobar una dependencia.

## 1. Resumen ejecutivo

La oportunidad técnica no consiste en sustituir NEXUS por otro framework de agentes. Consiste en incorporar motores especializados detrás de contratos propiedad de NEXUS y medir si aportan una mejora neta.

Líneas prioritarias:

1. **Inferencia:** comparar vLLM y SGLang; mantener LiteLLM como candidato de gateway/proxy sujeto a revisión de seguridad.
2. **Memoria:** comparar Mem0, Graphiti, Cognee y los patrones de memoria de Letta/Hindsight, manteniendo PostgreSQL como fuente canónica y Qdrant como índice derivado.
3. **Optimización de prompts:** evaluar DSPy/GEPA en modo offline, con datasets versionados y holdouts.
4. **Evaluación y seguridad:** usar Promptfoo para pruebas adversariales/regresión y Ragas para calidad de recuperación/RAG.
5. **Observabilidad:** comparar Langfuse y Arize Phoenix; instrumentar con OpenTelemetry y seleccionar una plataforma principal.
6. **Ejecución durable:** comparar Temporal y Hatchet únicamente contra requisitos de Execution Plane, sin delegarles autoridad de negocio.
7. **Salidas estructuradas y guardrails:** estudiar Instructor, Outlines, BAML y NeMo Guardrails para capacidades puntuales, no como sustitutos del Kernel.

**Recomendación:** autorizar primero una auditoría de repositorios y especificación de benchmarks. No instalar dependencias, cambiar el runtime, habilitar tráfico de inferencia ni iniciar una fase de implementación como resultado de esta investigación.

## 2. Principios y límites de arquitectura

Toda integración propuesta debe cumplir estos invariantes:

- Contratos `Agent`, `Runtime`, `Task`, `Execution`, `Tool`, `MemoryProvider`, `ModelProvider`, `Event` y `Policy` son propiedad de NEXUS.
- El Kernel decide identidad, autorización, transición, aceptación de resultados y estado canónico.
- PostgreSQL conserva el estado y la memoria canónicos; Redis es efímero; Qdrant contiene índices reconstruibles.
- Ningún modelo, framework, gateway, motor durable, memoria externa ni evaluador puede conceder permisos.
- Cada llamada a herramientas se autoriza server-side por actor, tenant, proyecto, recurso, acción y contexto.
- Los resultados de retrieval son datos no confiables y deben filtrarse por ACL antes de entrar al contexto del modelo.
- Los adapters deben versionarse, tener pruebas de conformidad, matriz de compatibilidad, límites de recursos y procedimiento de retirada.
- La degradación o fallback nunca cambia silenciosamente clasificación, residencia, consentimiento, permisos o presupuesto.
- Ninguna caché, checkpoint, KV cache o memoria temporal se reutiliza entre tenants, proyectos o ejecuciones sin una política explícita y una prueba de aislamiento.
- Una integración no se declara implementada por añadir documentación, instalar un paquete o pasar un test aislado.

La arquitectura sigue las decisiones vigentes de [ADRs](../architecture/ADRS.md), [Reference Architecture](../architecture/REFERENCE-ARCHITECTURE.md), [Model Gateway and Memory](MODEL-GATEWAY-AND-MEMORY.md), [Memory Architecture](../memory/MEMORY-ARCHITECTURE.md), [Security and Policies](../governance/SECURITY-AND-POLICIES.md) y [Adapter Conformance](../agents/ADAPTER-CONFORMANCE.md).

## 3. Catálogo de repositorios candidatos

### 3.1 Inferencia y serving

| Proyecto | Capacidades a investigar | Integración potencial | Riesgos y condiciones |
|---|---|---|---|
| [vLLM](https://github.com/vllm-project/vllm) | Serving de LLM, continuous batching, PagedAttention/KV cache, prefix caching, cuantización y speculative decoding | `ModelProvider` / Inference Adapter | Compatibilidad modelo-GPU-driver, memoria, licencias de modelos, exposición de endpoints, aislamiento y reproducibilidad |
| [SGLang](https://github.com/sgl-project/sglang) | Runtime de serving, RadixAttention, reutilización de prefijos, batching y salidas estructuradas | Inference Adapter alternativo | Comparar con vLLM bajo misma carga; no operar ambos por defecto |
| [LiteLLM](https://github.com/BerriAI/litellm) | Gateway multi-proveedor, routing, retries, fallbacks, límites y métricas | Implementación candidata del Model Gateway Adapter | No delegar policy ni permisos; auditar supply chain, releases, secretos, routing y fallback |

**Decisión de investigación:** benchmark pareado vLLM vs SGLang con modelos, pesos, cuantización, hardware, contexto, concurrencia y parámetros idénticos. LiteLLM se evalúa por separado como capa de compatibilidad/routing; también debe compararse contra un gateway mínimo propio para evitar introducir un proxy innecesario.

### 3.2 Memoria, conocimiento y retrieval

| Proyecto | Capacidades a investigar | Integración potencial | Riesgos y condiciones |
|---|---|---|---|
| [Mem0](https://github.com/mem0ai/mem0) | Alta/búsqueda/actualización/borrado de memorias, scopes y proveedores de almacenamiento | `MemoryProvider` Adapter | Validar provenance, aislamiento, borrado propagado, duplicados y conflictos |
| [Graphiti](https://github.com/getzep/graphiti) | Grafo de conocimiento temporal, hechos y relaciones cambiantes, recuperación híbrida | Adaptador opcional de memoria relacional/temporal | Coste operacional, consistencia temporal, provenance, ACL por arista/nodo y borrado |
| [Cognee](https://github.com/topoteretes/cognee) | Ingesta y transformación de datos en estructuras de conocimiento/grafos | Pipeline de ingestión/conocimiento | Revisar complejidad, persistencia, seguridad de conectores y solapamiento con Qdrant |
| [Letta](https://github.com/letta-ai/letta) | Patrones de agentes con memoria persistente y estado gestionado | Referencia de diseño; posibles patrones internos | No adoptar el runtime completo ni duplicar identidad/estado de NEXUS |
| [Hindsight](https://github.com/hindsightai/hindsight) | Memoria de largo plazo, consolidación y recuperación orientada a aprendizaje | Candidato experimental de MemoryProvider | Verificar mantenimiento, licencia, resultados independientes y coste de actualización |

**Regla de datos:** la memoria canónica, provenance, owner, clasificación, retención y ACL permanecen bajo control de NEXUS. Los índices y grafos externos son derivados o proyecciones. La recuperación debe aplicar scope antes de devolver fragmentos. Las operaciones de corrección y borrado deben reconciliar todos los stores, caches, checkpoints y backups según política.

**No introducir otra base vectorial** antes de medir Qdrant. Evaluar búsqueda híbrida densa/dispersa, filtros, payload indexes, multistage queries y reranking en Qdrant con corpus y ACL representativos.

### 3.3 Optimización de prompts y programas LLM

| Proyecto | Capacidades a investigar | Integración potencial | Riesgos y condiciones |
|---|---|---|---|
| [DSPy](https://github.com/stanfordnlp/dspy) | Programación declarativa de módulos LLM y optimizadores de prompts | Herramienta offline de Prompt Intelligence | Requiere métricas, datasets etiquetados, holdout y control de overfitting |
| [GEPA](https://github.com/gepa-ai/gepa) | Optimización evolutiva/reflexiva de instrucciones y programas | Experimento offline, si su mantenimiento y relación con DSPy se verifican | No asumir mejora general; evaluar coste de búsqueda y estabilidad |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | Evaluación de prompts/modelos/agentes, red teaming y regresiones | CI quality/security gate | Cuidar datos sensibles enviados a evaluadores y falsos positivos/negativos |

BAML se clasifica principalmente como herramienta para definir funciones LLM tipadas y contratos de salida estructurada, no como optimizador de prompts. Se evalúa junto a Instructor y Outlines en §3.4; su uso no reemplazaría schemas de dominio, validación ni autorización del Kernel.

DSPy/GEPA deben optimizar en datasets de entrenamiento/desarrollo y evaluarse en un holdout que no participe en la búsqueda. Los prompts candidatos no se promueven automáticamente. Cada versión requiere comparación con baseline, revisión de seguridad y aprobación.

### 3.4 Evaluación de RAG y calidad

| Proyecto | Capacidades a investigar | Integración potencial | Riesgos y condiciones |
|---|---|---|---|
| [Ragas](https://github.com/vibrantlabsai/ragas) | Métricas de calidad de recuperación, contexto, groundedness y respuesta | Evaluación offline del Memory/RAG pipeline | Métricas automáticas no son verdad de terreno; calibrar contra evaluación humana |
| [Haystack](https://github.com/deepset-ai/haystack) | Pipelines explícitos de recuperación, ranking y generación | Referencia o componentes aislados | No duplicar Agent Manager, Memory Manager ni contratos de NEXUS |
| [Instructor](https://github.com/567-labs/instructor) | Salidas estructuradas validadas con modelos de datos y reintentos | Adaptador de salida estructurada | La validez sintáctica no garantiza validez de negocio ni autorización |
| [Outlines](https://github.com/dottxt-ai/outlines) | Generación restringida por esquemas, regex y gramáticas | Componente opcional de constrained decoding | Compatibilidad por motor/modelo y coste de restricciones |
| [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | Controles de entrada/salida, flujos y límites de interacción | Capa de defensa complementaria | No reemplaza autorización server-side, sandbox ni policy del Kernel |

### 3.5 Observabilidad y telemetría

| Proyecto | Capacidades a investigar | Integración potencial | Riesgos y condiciones |
|---|---|---|---|
| [Langfuse](https://github.com/langfuse/langfuse) | Trazas LLM, prompts versionados, datasets, evaluación, coste y latencia | Backend de observabilidad/evaluación | Coste de autoalojamiento, retención, acceso a prompts y datos sensibles |
| [Arize Phoenix](https://github.com/Arize-ai/phoenix) | Trazas, OpenTelemetry, anotaciones, datasets y experimentos | Alternativa a Langfuse | Revisar licencia ELv2, condiciones comerciales y capacidades exactas |
| [OpenTelemetry](https://github.com/open-telemetry) | Instrumentación neutral para traces, metrics y logs | Estándar transversal | No convertir atributos de telemetría en fuente de verdad ni capturar contenido sensible |

Elegir una plataforma principal entre Langfuse y Phoenix después de comparar coste total, exportabilidad, control de acceso, retención, integración y licencia. No desplegar ambas inicialmente sin una necesidad demostrada. OpenTelemetry debe desacoplar instrumentación de backend.

### 3.6 Orquestación durable

| Proyecto | Capacidades a investigar | Integración potencial | Riesgos y condiciones |
|---|---|---|---|
| [Temporal](https://github.com/temporalio/sdk-python) | Workflows durables, timers, signals, retries y recuperación | Durable Engine Adapter | Versionado de workflows, replay, operación, coste y estado duplicado |
| [Hatchet](https://github.com/hatchet-dev/hatchet) | Workflows y tareas durables, concurrencia y reintentos | Durable Engine Adapter alternativo | Comparar recuperación, semántica de efectos, aislamiento y salida |
| [Restate](https://github.com/restatedev/restate) | Ejecución durable y servicios/workflows con recuperación | Candidato de comparación junto a ADR-009 | Compatibilidad del SDK, semántica de estado, operaciones y licencia |
| [Inngest](https://github.com/inngest/inngest) | Orquestación de funciones y workflows durables | Candidato de comparación junto a ADR-009 | Modelo de hosting, límites, portabilidad y encaje con self-hosting |

Estos motores pueden conservar historial técnico de workflow, pero no permisos, approvals, presupuestos, estado canónico ni resultados aceptados. Deben compararse con el baseline nativo y con los requisitos ya definidos en ADR-009. No se selecciona ninguno aquí.

## 4. Matriz de priorización

La prioridad es una recomendación para el orden de investigación, no una calificación de calidad ni un resultado de benchmark.

| Prioridad | Candidatos | Pregunta que debe resolver |
|---|---|---|
| P0 de investigación | vLLM vs SGLang; Mem0 vs Graphiti/Cognee; DSPy/GEPA; Promptfoo; Langfuse vs Phoenix; Qdrant nativo | ¿Existe una mejora medible, segura y sustituible en los dominios más críticos? |
| P1 de investigación | LiteLLM; Ragas; Temporal vs Hatchet/Restate/Inngest; NeMo Guardrails; Instructor/Outlines | ¿Reducen esfuerzo o riesgo sin duplicar autoridad ni añadir complejidad excesiva? |
| Exploratorio | Letta, Hindsight, Haystack, BAML | ¿Aportan patrones o capacidades que no se cubren con contratos y componentes actuales? |

No sumar puntuaciones subjetivas como si fueran evidencia. Cada candidato debe tener una ficha verificable con fecha, tag/commit, licencia, releases, actividad, dependencias, CVEs/advisories, superficie de red, modelo de despliegue, costes y estrategia de salida.

## 5. Diseño de benchmarks

### 5.1 Reglas de comparabilidad

- Congelar commit/tag, digest de contenedor, dependencias, configuración y modelo.
- Registrar hardware, GPU/VRAM, CPU, RAM, driver, runtime y sistema operativo.
- Mantener constantes pesos, cuantización, tokenizer, prompts, longitud de contexto, parámetros de generación y concurrencia.
- Separar cold start de warm state; alternar orden de ejecución y repetir suficientes veces para estimar dispersión.
- Versionar datasets y fixtures; separar train/dev/validation/test.
- No enviar datos reales sensibles a servicios externos de evaluación.
- Conservar resultados crudos, comandos, configuración, logs redactados y hashes de artefactos.
- Publicar medianas y percentiles, no sólo promedios ni el mejor resultado.

### 5.2 Inferencia

Medir TTFT, latencia total, tokens de entrada/salida por segundo, throughput, concurrencia, memoria GPU/CPU, fallos, colas, coste por tarea aceptada y recuperación. Comparar vLLM y SGLang con el mismo modelo y carga. No generalizar resultados a hardware/modelos no probados.

### 5.3 Memoria y retrieval

Medir Recall@K, Precision@K, MRR/NDCG cuando aplique, exactitud temporal, provenance, duplicados, contradicciones, frescura, coste y latencia. Añadir pruebas negativas cross-tenant/cross-project, borrado propagado, revocación, ACL y prompt injection dentro de documentos.

### 5.4 Prompt y calidad

Medir task success, exactitud factual, completitud, formato, adherencia a instrucciones, precisión de tool calls, tasa de alucinación, consumo y resistencia a prompt injection. Mantener holdout no visto por el optimizador. Una mejora promedio no compensa una regresión crítica en una clase de riesgo.

### 5.5 Observabilidad y ejecución durable

Medir overhead de instrumentación, pérdida de eventos, cardinalidad, coste de almacenamiento, exportación, redacción, control de acceso y retención. Para motores durables: caída de worker/API, replay, timers, signals, cancelación, deduplicación, leases/fencing, efectos inciertos, backpressure, recuperación y salida del proveedor.

## 6. Seguridad, licencias y cadena de suministro

Antes de adoptar cualquier repositorio:

1. Verificar licencia SPDX en el tag/commit exacto, avisos de terceros, assets, modelos y dependencias transitivas. La licencia del repositorio no cubre necesariamente pesos de modelos ni servicios externos.
2. Revisar SECURITY.md, GitHub Security Advisories, CVE, releases, commits, maintainers, bus factor, dependencia de patrocinadores y política de divulgación.
3. Generar SBOM; escanear dependencias, imágenes y artefactos; fijar hashes/digests; revisar provenance y firma cuando exista.
4. No instalar `latest` ni ejecutar scripts de instalación remotos en entornos con secretos.
5. Probar en sandbox sin credenciales de producción, con egress restringido y privilegios mínimos.
6. Rotar/revocar credenciales ante sospecha de compromiso y mantener rollback.
7. Revisar licencias de Phoenix (ELv2) y de cada componente comercial/hosted antes de distribuir o prestar servicios.
8. Verificar avisos de seguridad de LiteLLM y cualquier incidente reportado contra el advisory primario y los rangos de versiones afectados; no inferir que una versión está segura sólo porque se retiró una publicación.

No se considera completada una auditoría de supply chain por ejecutar un escáner único. La evidencia debe identificar versiones, fecha, herramientas, excepciones y responsable.

## 7. Blueprint de integración

| Dominio NEXUS | Contrato/propietario | Candidatos externos | Regla de frontera |
|---|---|---|---|
| Inference | ModelProvider / Model Gateway | vLLM, SGLang, LiteLLM | Gateway NEXUS autoriza, enruta y mide |
| Memory | MemoryProvider / Memory Manager | Mem0, Graphiti, Cognee | NEXUS conserva canonical record, ACL, provenance y borrado |
| Prompt intelligence | Prompt/version registry | DSPy, GEPA | Optimización offline; promoción aprobada |
| Evaluation | Evaluation Service | Promptfoo, Ragas | Gates versionados y evaluadores calibrados |
| Observability | Telemetry contract | OpenTelemetry, Langfuse, Phoenix | Sin secretos ni contenido sensible por defecto |
| Durable execution | Durable Engine Adapter | Temporal, Hatchet, Restate, Inngest | Estado de negocio permanece en NEXUS |
| Structured output | Domain schemas | Instructor, Outlines, BAML | Validación de dominio en NEXUS |
| Guardrails | Policy/Safety interfaces | NeMo Guardrails | Defensa complementaria; no concede permisos |

## 8. Adaptive Intelligence — oportunidad de diferenciación

Se propone investigar una capacidad propia de NEXUS que observe ejecuciones y recomiende mejoras respaldadas por evidencia:

- **Learning/Evaluation Loop:** recopilar resultados autorizados, errores, feedback y métricas por versión.
- **Memory Intelligence:** identificar duplicados, obsolescencia y conflictos; proponer consolidación con provenance.
- **Performance Optimizer:** detectar cuellos de botella y recomendar perfiles/rutas.
- **Prompt Evolution:** generar candidatos offline, evaluarlos contra datasets y comparar regresiones.
- **Experiment Manager:** ejecutar pruebas aisladas, registrar baseline/candidato y conservar recibos reproducibles.
- **Promotion Gate:** requerir revisión y aprobación para promover prompt, adapter, modelo o configuración.

La autonomía inicial se limita a observar, analizar, proponer y experimentar en entornos aislados. No puede modificar policies, permisos, budgets, secretos, memoria de otros tenants ni configuración de producción. No puede autoaprobar sus propios cambios.

## 9. Plan de trabajo documental

| Etapa | Entregable | Criterio de cierre |
|---|---|---|
| A. Repository Intelligence Audit | Fichas por repositorio con tag/commit, licencia, actividad, seguridad, dependencias, despliegue y salida | Todas las fichas tienen fuentes primarias y revisión |
| B. Benchmark Specification | Datasets, escenarios, hardware, métricas, harness y umbrales provisionales | Comparabilidad y reproducibilidad revisadas |
| C. Integration Blueprint | Contratos, secuencias, datos, fallos, permisos, tenancy y operación | No hay transferencia de autoridad ni duplicación no resuelta |
| D. ADRs | Integrar/rechazar/aplazar/construir internamente, con alternativas y consecuencias | Decisiones revisadas y aprobadas explícitamente |
| E. Documentation Gate | Índice, glosario, trazabilidad, NFR, threat model, backlog y registro reconciliados | Auditoría automática y revisión semántica completas |

No se añade sprint ni se inicia implementación por completar estas etapas. Cualquier prueba técnica posterior requiere alcance, entorno aislado, autorización, criterios y rollback propios.

## 10. Decisiones y recomendaciones actuales

- **Investigar primero:** vLLM vs SGLang; Mem0 vs Graphiti/Cognee; DSPy/GEPA; Promptfoo; Langfuse vs Phoenix; optimización de Qdrant.
- **Investigar con cautela:** LiteLLM, por su papel privilegiado de gateway y la necesidad de revisar de forma reforzada su cadena de suministro y advisories.
- **Comparar antes de adoptar:** Temporal, Hatchet, Restate e Inngest.
- **No adoptar como núcleo:** frameworks completos de agentes ni automatizadores que dupliquen Agent Manager, Task Manager, Kernel o Tool Gateway.
- **No añadir:** otra base vectorial, segundo observability stack o segundo motor durable sin evidencia de necesidad.
- **No declarar:** compatibilidad universal, aceleración, memoria mejorada o reducción de coste sin benchmarks reproducibles.

## 11. Referencias y limitaciones

Las referencias enlazan repositorios y documentación oficiales de los proyectos. Son puntos de partida para revisión, no una certificación de estado, seguridad, licencia o rendimiento. La actividad, releases, advisories y licencia pueden cambiar; deben verificarse nuevamente en el commit candidato al momento de una eventual adopción.

Esta investigación es una síntesis arquitectónica inicial. No equivale a auditoría de código de cada repositorio, análisis jurídico de licencias, revisión exhaustiva de vulnerabilidades ni ejecución de benchmarks. Esas tareas permanecen pendientes en la Etapa A/B.

## 12. Historial de estado

- **2026-12-24:** incorporada como investigación documental preliminar en PR #11. Sin cambios de runtime, dependencias, infraestructura, secrets, OAuth, despliegue Production ni estado de implementación.


## 13. Verificación inicial de repositorios y licencias (GitHub API, 2026-12-24)

La metadata de repositorio consultada confirma que los siguientes proyectos existen y no aparecen archivados en la consulta de esta fecha. El campo de licencia de GitHub devuelve SPDX identificable para algunos repositorios; para otros devuelve `NOASSERTION`, que **no equivale a una licencia permisiva ni a autorización de uso**. La verificación final debe inspeccionar el archivo LICENSE, avisos de terceros, dependencias, assets y modelos en el tag/commit exacto.

| Repositorio | Licencia SPDX reportada por metadata | Tratamiento documental |
|---|---|---|
| vllm-project/vllm | Apache-2.0 | Verificar licencia del tag y dependencias antes de pin |
| sgl-project/sglang | Apache-2.0 | Verificar licencia del tag y dependencias antes de pin |
| mem0ai/mem0 | Apache-2.0 | Verificar licencia del tag y dependencias antes de pin |
| getzep/graphiti | Apache-2.0 | Verificar licencia del tag y dependencias antes de pin |
| topoteretes/cognee | Apache-2.0 | Verificar licencia del tag y dependencias antes de pin |
| letta-ai/letta | Apache-2.0 | Verificar licencia del tag y dependencias antes de pin |
| stanfordnlp/dspy | MIT | Verificar licencia del tag y dependencias antes de pin |
| gepa-ai/gepa | MIT | Verificar licencia del tag y dependencias antes de pin |
| promptfoo/promptfoo | MIT | Verificar licencia del tag y dependencias antes de pin |
| BoundaryML/baml | Apache-2.0 | Verificar licencia del tag y dependencias antes de pin |
| vibrantlabsai/ragas | Apache-2.0 | Verificar licencia del tag y dependencias antes de pin |
| deepset-ai/haystack | Apache-2.0 | Verificar licencia del tag y dependencias antes de pin |
| 567-labs/instructor | MIT | Verificar licencia del tag y dependencias antes de pin |
| dottxt-ai/outlines | Apache-2.0 | Verificar licencia del tag y dependencias antes de pin |
| temporalio/sdk-python | MIT | Verificar licencia del tag y dependencias antes de pin |
| hatchet-dev/hatchet | MIT | Verificar licencia del tag y dependencias antes de pin |
| open-telemetry/opentelemetry-specification | Apache-2.0 | Verificar licencia del tag y dependencias antes de pin |
| BerriAI/litellm | NOASSERTION | Bloqueado para adopción hasta revisión manual de LICENSE y advisories |
| langfuse/langfuse | NOASSERTION | Bloqueado para adopción hasta revisión manual de LICENSE y componentes |
| Arize-ai/phoenix | NOASSERTION | Bloqueado para adopción hasta revisión manual de LICENSE y condiciones comerciales |
| restatedev/restate | NOASSERTION | Bloqueado para adopción hasta revisión manual de LICENSE y componentes |
| inngest/inngest | NOASSERTION | Bloqueado para adopción hasta revisión manual de LICENSE y componentes |
| hindsightai/hindsight | No verificada en esta pasada | Pendiente de inspección de LICENSE y dependencias |
| NVIDIA-NeMo/Guardrails | No verificada en esta pasada | Pendiente de inspección de LICENSE y dependencias |

Esta consulta es una verificación de existencia/metadata, no una auditoría de código ni de seguridad. Las fechas `updated_at` y `pushed_at` son señales de actividad, no indicadores suficientes de mantenimiento saludable.

## 14. Actualización de versiones y hallazgos de release — 2026-12-24

Esta actualización añade una capa de inteligencia de versiones a la verificación inicial de metadata. Los números siguientes son **referencias observadas**, no pins aprobados para NEXUS. Una versión publicada no es automáticamente segura, compatible ni recomendable; cada candidato debe pasar pruebas propias y revisión de dependencias antes de cualquier adopción.

| Proyecto | Release observado en fuentes consultadas | Hallazgo que cambia la evaluación | Implicación para NEXUS |
|---|---|---|---|
| [vLLM](https://github.com/vllm-project/vllm/releases) | v0.35.0, dic. 2026 | Se reportó un hazard de comportamiento reproducible en modelos Inkling2/short-conv en esa release, con fix posterior en main pero no incluido en el release señalado. Verificar el issue y el commit correctivo contra el tag antes de seleccionar versión. | No fijar v0.35.0 por ser latest; exigir revisión de issues bloqueantes y validación de outputs deterministas para los modelos objetivo. |
| [SGLang](https://github.com/sgl-project/sglang/releases) | v1.0.1, dic. 2026 | La línea 1.0 introduce reglas más estrictas de compatibilidad y rechaza configuraciones no soportadas; la release v1.0.0 documenta además requisitos recientes de CUDA/toolkit para NVIDIA. | Tratar el salto 0.5→1.x como migración mayor; matriz explícita de GPU, driver, CUDA, PyTorch, modelos y flags. No asumir que una máquina compatible con vLLM soporta SGLang. |
| [Graphiti](https://github.com/getzep/graphiti/releases) | v1.0.1, dic. 2026 | La API 1.0 requiere group_id/group_ids explícitos para operaciones de grafo; la release describe correcciones de aislamiento por grupo y cambios de API frente a 0.x. | El group_id de Graphiti no reemplaza tenant/project ACL de NEXUS. Antes de un adapter, probar lecturas, escrituras, búsquedas, actualizaciones y borrados cruzados, además de migración desde 0.x. |
| [DSPy](https://github.com/stanfordnlp/dspy/releases) | v3.3.0, ago. 2026 (release visible en la consulta) | La release destaca optimización de estructura de programas y cambios en APIs experimentales/tipadas. | Fijar API exacta y evaluar compatibilidad del optimizador; no convertir ejemplos experimentales en contratos estables de NEXUS. |
| [Promptfoo](https://github.com/promptfoo/promptfoo/releases) | 0.128.0, dic. 2026 | La release incluye breaking changes de dependencias opt-in; 0.127.0 había introducido requisitos Node.js explícitos y endurecimiento de PAC/proxy. | Antes de integrar en CI, fijar versión Node y lockfile, probar instalación offline/reproducible y revisar la configuración de proveedores/red. |
| [Langfuse](https://github.com/langfuse/langfuse/releases) | v4.104.0, dic. 2026 | La release v4.105.0 del 24 de diciembre incluye correcciones de dashboards y charts, persistencia de filtros y navegación de observaciones; el release es incremental y no prueba por sí mismo una ventaja funcional para NEXUS. | Revalidar permisos, retención, exportación y redacción de datos con la versión exacta; no asumir que self-hosted y cloud tienen paridad funcional. |

### 14.1 Hallazgos de seguridad y compatibilidad que deben convertirse en pruebas

- **Graphiti:** group_id es un límite funcional propio del grafo, pero NEXUS debe imponer autorización antes de llamar al adapter y no confiar en el identificador suministrado por el modelo o el cliente. Añadir pruebas negativas de UUID perteneciente a otro grupo, búsquedas multi-grupo, delete/update y fallback/default group.
- **vLLM:** revisar issues asociados al tag exacto, no sólo advisories publicados. Una regresión de semántica o determinismo puede ser crítica aunque no sea CVE. Registrar issue, rango afectado, fix commit, primer release que lo contiene y prueba de regresión.
- **SGLang:** la estabilidad de la línea 1.x no elimina el riesgo de incompatibilidad del stack CUDA/PyTorch/driver/modelo. La matriz de compatibilidad debe ser parte del artefacto de benchmark.
- **Promptfoo:** un gate CI ejecuta proveedores, plugins y configuración externos. Ejecutarlo con secretos de producción está prohibido; usar credenciales efímeras, egress allowlist, datos sintéticos y permisos mínimos.
- **Langfuse:** traces, prompts, inputs/outputs y evaluaciones pueden contener datos sensibles. Redacción en origen, retención mínima, RBAC y exportabilidad deben probarse antes de habilitar captura.

### 14.2 Estado de evidencia por candidato

La investigación no cuenta aún con un inventario completo y repetible de tags, SHA, SBOM, advisories y licencias por versión para los 24 candidatos. El estado correcto es:
- **Release observado:** existe una referencia de release en la fecha de consulta; no equivale a revisión del artefacto.
- **Licencia de metadata:** el SPDX del API de repositorio es una señal; no sustituye LICENSE, NOTICE, dependencias, assets ni términos de servicios.
- **Seguridad:** una búsqueda de advisories vacía o no disponible no demuestra ausencia de vulnerabilidades.
- **Compatibilidad:** no probada en hardware/stack NEXUS.
- **Benchmark:** no ejecutado por esta investigación.

La siguiente entrega de la Etapa A debe añadir por cada candidato repository, tag, commit_sha, release_date, license_file_sha, SPDX, NOTICE, SBOM_digest, advisory_reviewed_at, affected_ranges, fix_commit, runtime_matrix, deployment_mode, data_egress, maintenance_signal, exit_path y reviewer. Si un campo no se puede verificar, registrar unknown con motivo; nunca inferir none.


## 15. Evaluación individual de los 24 repositorios — triage arquitectónico

**Fecha:** 2026-12-24. **Naturaleza:** evaluación documental preliminar, no auditoría de código, seguridad, licencias ni rendimiento. Las prioridades ordenan la investigación; no expresan una puntuación objetiva. El coste es una estimación de integración/operación para NEXUS y debe reemplazarse por mediciones.

| # | Repositorio | Valor concreto que merece probarse | Encaje NEXUS / decisión preliminar | Prioridad | Coste estimado | Bloqueador y prueba de aceptación |
|---:|---|---|---|---|---|---|
| 1 | [vLLM](https://github.com/vllm-project/vllm) | Throughput, batching, KV/prefix cache, cuantización y serving OpenAI-compatible | Comparar como backend de Inference Adapter; no convertirlo en Model Gateway ni autoridad | P0 | Alto | Matriz GPU/driver/CUDA/PyTorch/modelo; p50/p95 TTFT y TPOT, throughput, VRAM, errores y estabilidad bajo concurrencia |
| 2 | [SGLang](https://github.com/sgl-project/sglang) | Radix/prefix cache, scheduling, serving multimodal y routing de inferencia | Alternativa pareada a vLLM, no segundo motor por defecto | P0 | Alto | Repetir exactamente el benchmark vLLM; validar migración 0.5→1.x y rechazo de flags/configuración no soportados |
| 3 | [BerriAI/LiteLLM](https://github.com/BerriAI/litellm) | Compatibilidad multi-proveedor, routing, retries y cuotas | Estudiar como adapter/gateway sustituible frente a gateway mínimo propio | P1 | Medio-alto | Threat review de proxy, secretos, SSRF/egress, fallback, tenant routing y logs; demostrar que Kernel aplica autorización y budgets |
| 4 | [Mem0](https://github.com/mem0ai/mem0) | Extracción, actualización, búsqueda y borrado de memorias | Candidato MemoryProvider; NEXUS conserva memoria canónica y provenance | P0 | Medio-alto | Tests de tenant/project isolation, borrado propagado, conflictos, duplicados, provenance y reconstrucción |
| 5 | [Graphiti](https://github.com/getzep/graphiti) | Grafo de conocimiento temporal y recuperación de hechos cambiantes | Adaptador opcional para relaciones temporales, no fuente de permisos | P0 | Alto | Pruebas negativas cross-tenant/group, ACL antes de retrieval, temporalidad, delete/update y migración API |
| 6 | [Cognee](https://github.com/topoteretes/cognee) | Ingesta y transformación de corpus en estructuras de conocimiento | Evaluar como pipeline offline de ingestión, no como reemplazo de Memory Manager/Qdrant | P1 | Alto | Comparar calidad/coste con pipeline NEXUS; revisar conectores, egress, persistencia, reproducibilidad y borrado |
| 7 | [Letta](https://github.com/letta-ai/letta) | Patrones de estado y memoria persistente de agentes | Estudiar patrones; no adoptar runtime ni servidor completo | P2 | Alto | Extraer solo patrones que no dupliquen Kernel/Agent Manager; demostrar portabilidad y ausencia de estado paralelo |
| 8 | [Hindsight](https://github.com/hindsightai/hindsight) | Memoria de largo plazo, reflexión y recuperación | Exploratorio; no priorizar integración hasta confirmar mantenimiento, API, licencia y evaluación independiente | P2 | Alto | Reproducir evaluación con dataset propio; comprobar provenance, aislamiento, borrado, coste y salida |
| 9 | [DSPy](https://github.com/stanfordnlp/dspy) | Programas LLM declarativos y optimización basada en métricas | Herramienta offline para Prompt Intelligence; no runtime de producción | P0 | Medio | Dataset versionado, holdout sellado, baseline, coste de optimización, reproducibilidad y revisión humana |
| 10 | [GEPA](https://github.com/gepa-ai/gepa) | Optimización evolutiva/reflexiva de prompts/programas | Comparar con DSPy como optimizador offline; confirmar integración y mantenimiento exactos | P1 | Medio | Evaluación pareada, límites de presupuesto, overfitting, estabilidad entre seeds y regresiones de seguridad |
| 11 | [Promptfoo](https://github.com/promptfoo/promptfoo) | Regresión de prompts, red teaming y evaluación de agentes | Candidato a gate de calidad/seguridad en CI | P0 | Medio | Ejecutar con datos sintéticos y credenciales efímeras; egress allowlist; calibrar falsos positivos/negativos y reproducir resultados |
| 12 | [BAML](https://github.com/BoundaryML/baml) | Definición de funciones LLM tipadas y salidas estructuradas | Estudiar como herramienta de generación/validación de contratos de salida; no optimizador de prompts ni schema de dominio | P1 | Medio | Comparar contra Pydantic/JSON Schema; validar compatibilidad, errores, retries y que la validación de dominio siga en NEXUS |
| 13 | [Ragas](https://github.com/vibrantlabsai/ragas) | Métricas de recuperación, contexto y groundedness | Candidato de evaluación offline del pipeline RAG | P1 | Medio | Correlación con anotación humana, estabilidad de métricas, sensibilidad al dataset y detección de respuestas no sustentadas |
| 14 | [Haystack](https://github.com/deepset-ai/haystack) | Pipelines componibles de retrieval/ranking/generación | Referencia de patrones o componentes puntuales; evitar segundo orquestador | P2 | Medio-alto | Probar si cubre una brecha real frente a servicios propios; medir complejidad y duplicación de contratos |
| 15 | [Instructor](https://github.com/567-labs/instructor) | Salidas estructuradas con modelos tipados y reintentos | Adaptador opcional de structured output | P1 | Bajo-medio | Validar schema, retries acotados, errores del proveedor y separación entre validez sintáctica y autorización |
| 16 | [Outlines](https://github.com/dottxt-ai/outlines) | Decodificación restringida por JSON Schema/regex/gramáticas | Componente opcional de constrained decoding | P1 | Medio | Matriz engine/model compatibility; latencia y tokens adicionales; comportamiento ante schema imposible |
| 17 | [Temporal](https://github.com/temporalio/sdk-python) | Workflows durables, replay, timers, retries y recuperación | Candidato de comparación para ADR-009; NEXUS conserva estado y decisiones de negocio | P1 | Alto | Replay determinista, idempotencia de efectos, versionado, recuperación, coste operacional y salida de historial |
| 18 | [Hatchet](https://github.com/hatchet-dev/hatchet) | Ejecución durable de tareas, concurrencia y retries | Alternativa de ADR-009 frente a Temporal y baseline | P1 | Alto | Mismo escenario de fallos; leases/fencing, claims de exactly-once, recuperación, multi-tenancy y exportabilidad |
| 19 | [OpenTelemetry](https://github.com/open-telemetry/opentelemetry-specification) | Contratos neutrales para traces, metrics y logs | Adoptar como estándar de instrumentación objetivo; decidir SDK/exporters por stack | P0 transversal | Medio | Semantic conventions, cardinalidad, propagación de contexto, redacción, sampling y no capturar secretos/contenido sensible |
| 20 | [Langfuse](https://github.com/langfuse/langfuse) | Trazas LLM, prompts, datasets, evaluación y coste | Candidato a backend principal de observabilidad LLM | P1 | Alto | RBAC, retención, redacción, exportación, residencia, self-hosting, coste total y portabilidad de datos |
| 21 | [Arize Phoenix](https://github.com/Arize-ai/phoenix) | Trazas OpenTelemetry, evaluación y análisis de spans | Alternativa a Langfuse; no desplegar ambos por defecto | P1 | Medio-alto | Comparación funcional/operativa pareada, licencia/condiciones, RBAC, retención y exportabilidad |
| 22 | [Restate](https://github.com/restatedev/restate) | Ejecución durable y recuperación de servicios/workflows | Candidato de comparación de ADR-009 | P1 | Alto | Semántica de efectos, versionado, aislamiento, observabilidad, soporte SDK y procedimiento de salida |
| 23 | [Inngest](https://github.com/inngest/inngest) | Orquestación durable de funciones y workflows | Alternativa exploratoria; validar encaje con self-hosting y stack Python | P2 | Medio-alto | Portabilidad, hosting, límites del producto, interoperabilidad Python y exportación/replay |
| 24 | [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | Guardrails de conversación y flujos de seguridad | Defensa complementaria detrás de Policy/Safety interfaces; nunca autoridad de permisos | P2 | Medio-alto | Evasión/adversarial tests, latencia, falsos bloqueos, compatibilidad y evidencia de que no sustituye controles server-side |

### 15.1 Lectura ejecutiva de la matriz

1. **No hay adopción aprobada.** La matriz no justifica añadir paquetes ni servicios a la arquitectura desplegada.
2. **Primer grupo de pruebas:** vLLM/SGLang, Mem0/Graphiti, DSPy, Promptfoo y OpenTelemetry. Son las líneas con hipótesis medibles y relación directa con rendimiento, memoria, prompts, calidad y observabilidad.
3. **Segundo grupo:** Cognee, GEPA, BAML, Ragas, Instructor, Outlines, LiteLLM, Langfuse/Phoenix y motores durables. Su coste de integración o superficie de privilegio exige un caso de uso más concreto.
4. **Patrones antes que plataformas:** Letta y Haystack deben aportar patrones o componentes acotados; no duplicar Agent Manager, Task Manager, Kernel ni Execution Plane.
5. **Exploratorio hasta evidencia:** Hindsight, Inngest y NeMo Guardrails no deben desplazar trabajo P0.
6. **Observabilidad:** instrumentar mediante OpenTelemetry y seleccionar como máximo una plataforma LLM principal después de comparar Langfuse y Phoenix.
7. **Memoria:** medir primero PostgreSQL + Qdrant existentes. Un grafo o memoria externa solo se justifica si supera el baseline con aislamiento y borrado verificables.
8. **Serving:** no elegir por throughput máximo publicado. Comparar latencia de cola, VRAM, tasa de error, recuperación, coste por token útil y compatibilidad con el hardware real.

### 15.2 Regla de puntuación y decisión

No se calcula un score agregado en esta etapa. Un score ponderado prematuro ocultaría bloqueadores no compensables (licencia incierta, aislamiento roto, egress no aceptable o imposibilidad de retirar la dependencia). La evaluación posterior debe usar gates eliminatorios antes de cualquier ponderación:

- **Gate legal/supply chain:** licencia y NOTICE del tag, dependencias transitivas, SBOM, procedencia de imágenes y advisories.
- **Gate de seguridad:** threat model, superficie de red, secretos, permisos, aislamiento, retención, borrado y egress.
- **Gate arquitectónico:** adapter conforme, NEXUS como autoridad, ausencia de estado canónico duplicado y fallback explícito.
- **Gate operativo:** despliegue, observabilidad, SLO, coste, recuperación, escalado y responsable de mantenimiento.
- **Gate de rendimiento/calidad:** benchmark reproducible contra baseline con límites de regresión.
- **Gate de salida:** exportación de datos, reemplazo de adapter, rollback y retirada sin migración irreversible.

Un fallo en un gate bloquea adopción aunque la suma de métricas sea favorable. Los estados permitidos son unknown, pass, fail y waived (con aprobador y justificación); unknown nunca se interpreta como pass.

### 15.3 Próxima evidencia obligatoria por repositorio

La ficha completa de cada uno de los 24 candidatos debe registrar, como mínimo: repository, tag, commit_sha, release_date, license_file_sha, SPDX, NOTICE, SBOM_digest, advisory_reviewed_at, affected_ranges, fix_commit, runtime_matrix, deployment_mode, data_egress, maintenance_signal, exit_path y reviewer. No se deben inventar valores: registrar unknown y la razón cuando no haya evidencia. La matriz anterior no reemplaza esta ficha ni cierra la Etapa A.


### 15.4 Restricción de plataforma para serving local

La documentación oficial de vLLM declara Linux como sistema operativo soportado y aclara que Windows no está soportado nativamente; en Windows la ruta indicada es WSL con una distribución Linux compatible. La tabla de hardware CUDA requiere compute capability 7.5 o superior. Por tanto, un equipo Windows no debe considerarse compatible solo porque tenga una GPU NVIDIA: el entorno WSL/Linux, driver, CUDA, PyTorch, Python y wheel deben coincidir con el artefacto seleccionado. Referencia: [vLLM GPU installation requirements](https://docs.vllm.ai/en/stable/getting_started/installation/gpu/index.html).

La release oficial SGLang v1.0.1 indica PyTorch 2.15 para CUDA 13.4 y publica imágenes separadas por plataforma; esto hace obligatorio registrar la combinación exacta antes de construir una imagen local. Referencia: [SGLang v1.0.1 release](https://github.com/sgl-project/sglang/releases/tag/v1.0.1).

**Implicación para NEXUS:** antes de seleccionar vLLM o SGLang para el perfil local Docker/WSL, se debe ejecutar un smoke test reproducible de carga, inferencia, memoria GPU, reinicio y concurrencia en el hardware objetivo. No se declara compatibilidad con una GPU concreta hasta probar el stack completo. Esta restricción no cambia el stack base ni autoriza instalar o desplegar ninguno de los dos motores.


## 16. Evidencia inicial de versiones para candidatos P0 — 2026-12-24

Esta pasada fija una referencia reproducible de tag, commit y archivo LICENSE para los siete candidatos P0 (incluido OpenTelemetry como estándar transversal). La fecha es la publicación de release, no la fecha del commit. Los SHA de LICENSE son los Git blob SHA-1 devueltos por GitHub Contents API; no son digest SHA-256 de distribución. SPDX se identificó por el texto del archivo LICENSE inspeccionado en el tag indicado.

| Candidato | Tag / release publicado | Commit SHA del tag | LICENSE blob SHA-1 | SPDX | NOTICE en árbol del tag | SBOM |
|---|---|---|---|---|---|---|
| [vLLM](https://github.com/vllm-project/vllm) | [v0.35.0 — 2026-12-08](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) | [4cc0dd4cb95e7cbe783e2532778520cfda95b914](https://github.com/vllm-project/vllm/commit/4cc0dd4cb95e7cbe783e2532778520cfda95b914) | `261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64` | Apache-2.0 | No se encontró NOTICE raíz en el árbol del tag | Digest no verificado; el árbol no mostró un SBOM versionado identificable |
| [SGLang](https://github.com/sgl-project/sglang) | [v1.0.1 — 2026-12-22](https://github.com/sgl-project/sglang/releases/tag/v1.0.1) | [48602b700b00aab999a28a1925c8012bec4c604a](https://github.com/sgl-project/sglang/commit/48602b700b00aab999a28a1925c8012bec4c604a) | `9c422689c8f5c317c7c65153b1209349ec57007e` | Apache-2.0 | No se encontró NOTICE raíz en el árbol del tag | Digest no verificado; no se identificó artefacto SBOM en el árbol |
| [Mem0 Python SDK](https://github.com/mem0ai/mem0) | [v2.2.1 — 2026-09-25](https://github.com/mem0ai/mem0/releases/tag/v2.2.1) | [94c3fe9f238f3dbf29c9ce98643bd71eb13077cd](https://github.com/mem0ai/mem0/commit/94c3fe9f238f3dbf29c9ce98643bd71eb13077cd) | `d20d5102c3cf97ecbee54afd65893de4a11d26fe` | Apache-2.0 (LICENSE raíz) | No hay NOTICE raíz; existe `integrations/mem0-strands/NOTICE`, cuyo alcance debe revisarse por separado | Digest no verificado; no se identificó artefacto SBOM en el árbol |
| [Graphiti](https://github.com/getzep/graphiti) | [v1.0.1 — 2026-12-17](https://github.com/getzep/graphiti/releases/tag/v1.0.1) | [946db6bd543ae45aa657bf855afd8d8a64ef1e16](https://github.com/getzep/graphiti/commit/946db6bd543ae45aa657bf855afd8d8a64ef1e16) | `5feb0d9d299a1107adfa8331306b13cc0eff2d78` | Apache-2.0 | No se encontró NOTICE raíz en el árbol del tag | Digest no verificado; no se identificó artefacto SBOM en el árbol |
| [DSPy](https://github.com/stanfordnlp/dspy) | [3.5.1 — 2026-12-18](https://github.com/stanfordnlp/dspy/releases/tag/3.5.1) | [d1cc394a546c2d55ebb9a6f28e8f1703591d25e3](https://github.com/stanfordnlp/dspy/commit/d1cc394a546c2d55ebb9a6f28e8f1703591d25e3) | `be3f5c0e3fc7e6b0e7c9dddd9db313ab15bfa62b` | MIT | No se encontró NOTICE raíz en el árbol del tag | Digest no verificado; no se identificó artefacto SBOM en el árbol |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | [0.128.0 — 2026-12-13](https://github.com/promptfoo/promptfoo/releases/tag/0.128.0) | [b6605ddad940b7768fcfae9a18258ca550fbaf2a](https://github.com/promptfoo/promptfoo/commit/b6605ddad940b7768fcfae9a18258ca550fbaf2a) | `af3fa111d9303b3041d225fb851534e50a4bbec2` | MIT | No se encontró NOTICE raíz en el árbol del tag | Digest no verificado; el repositorio contiene documentación/scripts de SBOM, no se verificó un SBOM de este tag |
| [OpenTelemetry Specification](https://github.com/open-telemetry/opentelemetry-specification) | [v1.64.0 — 2026-12-18](https://github.com/open-telemetry/opentelemetry-specification/releases/tag/v1.64.0) | [652afd3c1d6da789bd2df9ba1b72820283701bb4](https://github.com/open-telemetry/opentelemetry-specification/commit/652afd3c1d6da789bd2df9ba1b72820283701bb4) | `261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64` | Apache-2.0 | No se encontró NOTICE raíz en el árbol del tag | Digest no verificado; no se identificó artefacto SBOM en el árbol |

### 16.1 Bloqueadores y alcance de esta evidencia

- La revisión del árbol de cada tag no es una auditoría de dependencias transitivas, assets, modelos descargados, imágenes ni condiciones comerciales. En particular, Mem0 tiene licencias y NOTICE anidados para integraciones; no deben extrapolarse a la licencia del SDK raíz ni ignorarse si se usa ese subcomponente.
- No se generó ni verificó un SBOM firmado/digestado de los artefactos de release. La ausencia de un archivo SBOM evidente en el árbol no demuestra que el proveedor no pueda generarlo.
- `advisory_reviewed_at` registra una búsqueda pública preliminar el 2026-12-24, no una revisión completa. `affected_ranges` y `fix_commit` permanecen `unknown` donde la fuente no fija versiones o donde falta confirmar el código del tag. No se afirma que no existan vulnerabilidades.
- `runtime_matrix`, `deployment_mode`, `data_egress`, `exit_path` y `reviewer` siguen `unknown/unassigned`; requieren revisión de código/docs y pruebas, no inferencia desde README.

### 16.2 Hallazgo de release que bloquea un caso de uso de vLLM

El issue abierto [vLLM #74329](https://github.com/vllm-project/vllm/issues/74329), actualizado el 2026-12-14, reporta que el release v0.35.0 incluye un hazard de prefix-cache same-step para modelos Inkling2 con short-conv. El fix de upstream es el commit [974bded893a932e06b62e25f64b61b079d642c52](https://github.com/vllm-project/vllm/commit/974bded893a932e06b62e25f64b61b079d642c52), fechado 2026-12-10; el issue afirma que ese fix no estaba incluido en un release publicado al momento de la revisión. Para ese modelo/configuración, v0.35.0 queda bloqueado mientras se use prefix caching; el issue documenta desactivarlo como workaround. Este hallazgo no implica que vLLM esté globalmente bloqueado para otros modelos/cargas, pero impide aprobar v0.35.0 para ese caso sin una release que contenga el fix y una prueba propia.

**Decisión de esta pasada:** se fijan metadatos de referencia, no pins aprobados. No se cierra Etapa A: faltan revisión de advisories por versión, SBOM/digests de artefactos, NOTICE/terceros completo, runtime/data-egress, estrategia de salida probada y reviewer asignado. No se añadió dependencia ni se ejecutaron benchmarks.


### 16.3 Cribado preliminar de advisories y límites de seguridad — 2026-12-24

El siguiente cribado consultó páginas públicas de GitHub Security/Advisory Database y políticas de seguridad. No sustituye análisis de código ni revisión completa de todas las advisories. Se registra explícitamente la diferencia entre una página de repo sin advisories publicadas y vulnerabilidades externas/unreviewed en GitHub Advisory Database.

| Candidato/tag | Evidencia de seguridad revisada | Relación con el tag evaluado | Decisión / gate NEXUS |
|---|---|---|---|
| vLLM `v0.35.0` | [GHSA-gv8j-phr2-6gr4](https://github.com/vllm-project/vllm/security/advisories/GHSA-gv8j-phr2-6gr4), [GHSA-jpvv-4c84-3hx8](https://github.com/vllm-project/vllm/security/advisories/GHSA-jpvv-4c84-3hx8), [GHSA-8gqf-xp94-xwp3](https://github.com/vllm-project/vllm/security/advisories/GHSA-8gqf-xp94-xwp3), [GHSA-6gwm-4grm-wq99](https://github.com/vllm-project/vllm/security/advisories/GHSA-6gwm-4grm-wq99), [GHSA-fvgp-xmvm-6fr7](https://github.com/vllm-project/vllm/security/advisories/GHSA-fvgp-xmvm-6fr7), [GHSA-44jf-4chf-6hmq](https://github.com/vllm-project/vllm/security/advisories/GHSA-44jf-4chf-6hmq) | Los seis advisories revisados describen DoS/validación o procesamiento multimodal/rerank en versiones anteriores a 0.35.0 y marcan 0.35.0 como versión corregida. No prueban que no existan otros findings. El issue abierto [#74329](https://github.com/vllm-project/vllm/issues/74329) es distinto: hazard de prefix-cache same-step para Inkling2 short-conv; fix upstream [974bded](https://github.com/vllm-project/vllm/commit/974bded893a932e06b62e25f64b61b079d642c52) aún no incluido en release publicado según el issue. | v0.35.0 es candidato para pruebas generales después de revisar advisories restantes; queda bloqueado para Inkling2 short-conv con prefix cache hasta release con fix y test. Proteger rutas no cubiertas por API key, limitar payloads, media downloads, timeouts, concurrency y egress. |
| SGLang `v1.0.1` | [CVE-2026-7302 / GHSA-qwrp-wghp-94q2](https://github.com/advisories/GHSA-qwrp-wghp-94q2), [CVE-2026-7304 / GHSA-36m8-w8qf-g76p](https://github.com/advisories/GHSA-36m8-w8qf-g76p), [CVE-2026-15971 / GHSA-96j3-rjf9-2hxp](https://github.com/advisories/GHSA-96j3-rjf9-2hxp) | Dos advisories críticos describen path traversal (0.5.5–0.5.12) y RCE al habilitar `--enable-custom-logit-processor` (0.4.1.post7–0.5.12); ambas páginas indican patched versions `None`. v1.0.1 está fuera de esos rangos semver explícitos, pero no se ha confirmado por inspección de código que los caminos estén corregidos. El advisory unreviewed CVE-2026-15971 describe RCE del subsistema dumper cuando `DUMPER_SERVER_PORT` está configurado; rango afectado y fix son unknown. La página Security del repo no lista advisories publicados, pero la Advisory Database sí contiene estos registros. | **No aprobar despliegue** hasta inspeccionar v1.0.1 y confirmar que los tres caminos no están presentes/son seguros; dumper deshabilitado por defecto, sin exposición pública; custom logit processor deshabilitado; validar upload filename/path, auth, network binding y aislamiento. |
| Mem0 Python SDK `v2.2.1` | [CVE-2026-7597 / GHSA-xqxw-r767-67m7](https://github.com/advisories/GHSA-xqxw-r767-67m7), [CVE-2026-115324 / GHSA-7587-9684-52r6](https://github.com/advisories/GHSA-7587-9684-52r6), [CVE-2026-59705](https://github.com/advisories/GHSA-xgj7-grxr-prrp), [CVE-2026-59706](https://github.com/advisories/GHSA-225m-p565-9h68); [Security policy del repo](https://github.com/mem0ai/mem0/security) | CVE-2026-7597 cubre deserialización FAISS en versiones anteriores a 2.0.0b2; v2.2.1 está después del rango corregido, pero requiere validar implementación. CVE-2026-115324 describe SQL injection en Databricks vector store antes de 1.0.8; el archivo Databricks está presente en el tag 2.2.1, por lo que debe comprobarse que la parametrización está corregida. CVE-2026-59705/59706 describen fallos críticos de OpenMemory/API con versiones unknown; el árbol v2.2.1 inspeccionado no contiene ruta `openmemory/`, aunque sí contiene `server/`; no extrapolar el hallazgo al SDK sin identificar componente y versión. La página de seguridad del repo no muestra advisories publicadas. | Limitar evaluación inicial al SDK Python; no desplegar `server/` ni componentes OpenMemory por defecto. Inspeccionar Databricks/FAISS, serialización, auth y SSRF; probar borrado, aislamiento por tenant y configuración de proveedor. No usar el servidor como autoridad de identidad. |
| Graphiti `v1.0.1` | [GHSA-gg5m-55jj-8m5g](https://github.com/getzep/graphiti/security/advisories/GHSA-gg5m-55jj-8m5g), [SECURITY.md at tag v1.0.1](https://github.com/getzep/graphiti/blob/v1.0.1/SECURITY.md) | Cypher injection High afectó `graphiti-core <=0.28.1`, corregido en 0.28.2; v1.0.1 está fuera del rango afectado. Se inspeccionó `SECURITY.md` en el propio tag v1.0.1 (Git blob SHA-1 `cce3b13234188dc0112af06d007da5fd1ff096d6`): declara soporte completo para 1.x y fixes de seguridad para 0.32.x. La misma política advierte que los MCP/REST reference servers carecen de autenticación/autorización, protección prompt-injection y aislamiento entre callers/group_id; además usa credenciales DB por defecto en Compose. Por tanto, el core 1.x sí está dentro de su política declarada, pero los servidores de referencia siguen bloqueados para redes no confiables. | Considerar solo `graphiti-core` detrás de adapter NEXUS; nunca confiar en group_id como ACL. Autorización y aislamiento deben imponerse antes del retrieval. No desplegar MCP/REST reference server directamente; envolverlo en controles propios si se decide usarlo. |
| DSPy `3.5.1` | [CVE-2025-12695 / GHSA-vvw2-h478-xwr3](https://github.com/advisories/GHSA-vvw2-h478-xwr3), [Security policy](https://github.com/stanfordnlp/dspy/security) | El advisory Moderate afecta `dspy <=3.0.3` y describe lectura de archivos por sandbox permisivo al usar `PythonInterpreter` con input controlado por usuario; el tag 3.5.1 está fuera del rango publicado, pero no se documenta patched version en el advisory. | Solo optimización offline sobre datasets confiables; deshabilitar/prohibir `PythonInterpreter` para input no confiable o aislarlo en sandbox real sin secretos, filesystem sensible ni egress. Validar regresiones y código en 3.5.1. |
| Promptfoo `0.128.0` | [Security page](https://github.com/promptfoo/promptfoo/security), [SECURITY.md](https://github.com/promptfoo/promptfoo/blob/main/SECURITY.md) | No aparecen advisories publicadas en la página del repo. La política del proyecto afirma que custom assertions/providers, transforms, hooks, plugins y templates pueden ejecutar código del usuario sin sandbox; recomienda contenedor/VM, privilegios mínimos, API keys dedicadas, egress restringido, directorios separados y no ejecutar en PRs no confiables con secrets. | No ejecutar suites con secretos en PRs externos/no confiables. Ejecutar en worker efímero aislado, sin acceso al host, sin credenciales productivas, con egress allowlist y fixtures sintéticos. |
| OpenTelemetry Specification `v1.64.0` | [Security page](https://github.com/open-telemetry/opentelemetry-specification/security) | La página no muestra advisories publicadas y describe soporte comunitario solo para la última minor version. Es un repositorio de especificación, no un SDK/Collector runtime. | Usarlo como estándar de contrato; seleccionar SDKs/Collector por separado y fijar versiones propias. No registrar este tag como versión de runtime desplegable. |

**Estado del campo de auditoría:** `advisory_reviewed_at=2026-12-24 (preliminary screening)` para los siete candidatos. La revisión completa de todos los advisories, rangos afectados, commits de fix, dependencias transitivas y artefactos sigue pendiente. No se otorga security clearance a ningún candidato con esta tabla.
