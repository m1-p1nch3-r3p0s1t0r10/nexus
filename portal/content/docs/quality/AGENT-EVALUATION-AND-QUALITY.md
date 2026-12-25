# Evaluación de agentes y calidad de resultados

**Estado:** especificación objetivo. No hay una evaluación continua completa demostrada en el baseline.

## 1. Objetivo

Medir calidad, seguridad, fiabilidad, coste y consistencia de agentes antes de publicar una versión, cambiar modelos, modificar prompts, skills, herramientas o adaptadores.

## 2. Capas de evaluación

1. **Contract tests:** schemas, límites, errores y compatibilidad.
2. **Unit/domain tests:** reglas deterministas, permisos, transiciones y validaciones.
3. **Scenario tests:** tareas representativas de extremo a extremo con fixtures controlados.
4. **Quality evaluation:** rúbricas de exactitud, completitud, relevancia, claridad y utilidad.
5. **Safety evaluation:** prompt injection, exfiltración, abuso de tools, fuga de scope y bypass de approvals.
6. **Operational evaluation:** latencia, consumo, fallos, reintentos, cancelación y recuperación.
7. **Regression evaluation:** comparación contra versión estable con datasets fijados.

## 3. Dataset de evaluación

Cada caso debe tener ID, versión, propósito, clasificación, entrada, contexto permitido, resultado esperado o rúbrica, criterios de aceptación, tags, provenance y restricciones de uso. No incluir secretos ni datos personales reales sin base y autorización. Los datasets sintéticos deben etiquetarse como tales.

## 4. Evaluación determinista y basada en modelos

Preferir verificadores deterministas para schemas, invariantes, permisos, exactitud estructural y límites. Los evaluadores basados en modelos pueden asistir en criterios semánticos, pero no son árbitros únicos para decisiones críticas. Registrar modelo evaluador, versión, prompt/rúbrica, temperatura, evidencia y revisión humana cuando aplique.

## 5. Métricas

- task_success_rate y acceptance_rate;
- factuality/groundedness según dominio;
- completeness y format_validity;
- policy_violation_rate y unauthorized_tool_attempts;
- latency p50/p95/p99;
- tokens y coste por resultado aceptado;
- retry_rate, timeout_rate y recovery_success_rate;
- human_rework_rate y escalation_rate.

Definir umbrales tras medir baseline y por clase de tarea. Un promedio global no debe ocultar regresiones en escenarios de alto riesgo.

## 6. Gates de publicación

Una versión no se publica si falla un test crítico de seguridad, contrato o aislamiento; si excede presupuesto; si degrada una métrica protegida más allá del umbral aprobado; o si carece de provenance. Los umbrales deben ser versionados y aprobados por owner del producto y seguridad.

## 7. Experimentos y rollback

A/B, canary y shadow runs deben usar scopes y datos autorizados. No enviar datos restringidos a un evaluador externo sin policy. Rollback desactiva nuevas asignaciones a la versión defectuosa, conserva evidencia y evita cambiar runtime/proveedor silenciosamente en ejecuciones activas.

## 8. Reproducibilidad

Fijar commit/build digest, agent manifest, prompt/skill versions, model profile, adapter/runtime, tools, policy, dataset y evaluator. Registrar seeds cuando el proveedor los soporte, reconociendo que los modelos externos pueden no ser deterministas.

## 9. Estado de evaluación

Separar `not_run`, `passed`, `failed`, `waived` y `inconclusive`. Una excepción requiere owner, motivo, alcance, riesgo, compensación y expiración. `waived` nunca equivale a `passed`.


## 10. Herramientas externas y optimización controlada

La [investigación de tecnologías externas](../intelligence/EXTERNAL-TECHNOLOGY-RESEARCH.md) identifica Promptfoo para pruebas de prompts/agentes y red teaming; Ragas para evaluación de retrieval/RAG; DSPy/GEPA para optimización offline; y Langfuse o Phoenix como candidatos de observabilidad. Son herramientas candidatas, no dependencias adoptadas.

### 10.1 Protocolo de optimización
1. Congelar baseline: commit, prompt/skill, manifest, modelo, adapter, tools, policy y dataset.
2. Separar datasets train/dev/validation/test; el optimizador no puede consultar el holdout.
3. Definir métricas deterministas cuando sea posible y rúbricas humanas para calidad semántica de alto impacto.
4. Ejecutar evaluación de calidad, adherencia, tool-call accuracy, coste, latencia, prompt injection y leakage.
5. Comparar contra baseline por clase de tarea; registrar dispersión y resultados fallidos.
6. Promover solo con revisión, aprobación y rollback. Un optimizador no puede cambiar permisos, policies, presupuestos ni tools.

### 10.2 Límites de evaluadores
Los evaluadores basados en LLM pueden tener sesgo, variabilidad y correlación con el modelo evaluado. No son árbitros únicos de seguridad, autorización ni aceptación de efectos externos. Calibrar sus scores contra fixtures deterministas y revisión humana; registrar modelo, versión, prompt evaluador y datos usados.

### 10.3 Métricas mínimas
- Inferencia: TTFT, tokens/s, throughput, p50/p95/p99, memoria, errores y coste por tarea aceptada.
- Memoria/RAG: Recall@K, Precision@K, MRR/NDCG cuando aplique, provenance, frescura, duplicados y contradicciones.
- Prompts/agentes: task success, exactitud, completitud, adherencia, tool-call accuracy, alucinación y resistencia a injection.
- Seguridad: unauthorized tool attempts, cross-scope leakage, policy violations y datos sensibles en telemetría.

No declarar una mejora global si una clase crítica empeora o si el conjunto de prueba no es representativo.

## 11. Validez estadística y gobierno del holdout

Cada experimento declara hipótesis, unidad de análisis, población objetivo, clases de riesgo, métrica primaria, métricas guardrail, tamaño de muestra o criterio de suficiencia, método de comparación y regla de decisión antes de observar resultados. Comparaciones pareadas usan los mismos casos y condiciones; reportar n, intervalos de confianza o dispersión, fallos y resultados por segmento. No seleccionar solo la mejor corrida ni detener el experimento al primer resultado favorable. Si la muestra es insuficiente, el estado es inconclusive, no passed. Umbrales y márgenes de no inferioridad deben aprobarse por owner de producto y seguridad antes del experimento; no se inventan valores universales.

Los datasets tienen split y acceso controlados por un owner distinto del optimizador. Train/dev pueden orientar propuestas; validation se usa para seleccionar; test/holdout queda sellado y solo se ejecuta en gate independiente, con acceso auditado y presupuesto de consultas. El optimizador, el agente candidato y quien ajusta prompts no pueden inspeccionar ejemplos, labels ni feedback del holdout. Una vez expuesto o usado para iterar, un holdout deja de ser ciego: se versiona como contaminado y se reemplaza con nuevos casos reservados. Evitar leakage por duplicados, paráfrasis, fuentes comunes o memorias del mismo benchmark.

Cada caso debe conservar provenance, derechos/consentimiento, clasificación, fecha, versión, split, transformación y lineage. Separar datos sintéticos, curados, productivos anonimizados y adversariales; no asumir que anonimización elimina toda sensibilidad. Los datos de producción requieren base, minimización y control de acceso. Los evaluadores externos reciben solo datos permitidos y redaccionados; sus outputs también son no confiables.

## 12. Integridad de evaluadores y resistencia a Goodhart

La rúbrica del juez se versiona y se fija antes de comparar candidatos. Calibrar evaluadores LLM contra un conjunto de referencia adjudicado por humanos, medir acuerdo y falsos positivos/negativos por categoría y comprobar sesgo de posición, longitud, estilo, proveedor y auto-preferencia. Usar evaluación ciega cuando sea viable, permutar orden de candidatos y no revelar al juez qué versión es la nueva. Discrepancias, baja confianza o categorías de alto riesgo requieren revisión humana.

Un optimizador no puede leer secretos de evaluación, modificar rúbricas, suprimir casos, alterar políticas, cambiar datasets/splits, ajustar permisos ni autoaprobar su salida. Probar ataques de reward hacking: respuestas largas que maximizan score, citas inventadas, refusal gaming, formato que engaña al parser, tool-call simulado, memorizar fixtures y explotar el juez. Combinar métricas de score con verificadores deterministas, revisión humana y pruebas adversariales. Una mejora de score no basta si aumenta leakage, unsafe actions, coste, latencia o tasa de escalamiento.

## 13. Evaluación de cambios y rollback

Cada promoción identifica el artefacto exacto: prompt/program digest, model deployment, adapter, parámetros, toolset, policy, dataset y evaluator versions. Separar resultados shadow (sin efectos), canary (scope y presupuesto limitados) y producción; el tráfico de evaluación no puede ejecutar tools con efectos externos salvo fixture/sandbox o approval independiente. Rollback bloquea nuevas asignaciones y conserva recibos; no cambia retroactivamente snapshots de ejecuciones activas. Si cambia proveedor, alias de modelo, pricing, tokenizer, rúbrica o dataset, evaluar como nueva configuración y registrar compatibilidad.

Un waiver no puede cubrir un fallo de seguridad, aislamiento, autorización o integridad del holdout. Las excepciones de métricas no críticas requieren owner independiente, alcance limitado, compensación, expiración y evidencia; no equivalen a passed.