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