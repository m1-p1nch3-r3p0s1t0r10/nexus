# Sistema de agentes

## Definición
Agente = identidad de ejecución versionada con rol, propósito, instrucciones, capacidades, skills, modelo, tools, permisos, límites, schemas de entrada/salida y política de memoria. No es autoridad del sistema ni puede autoampliar permisos.

## Manifiesto
Campos requeridos: `id`, `name`, `version`, `role`, `purpose`, `system_prompt`, `capabilities`, `skills`, `model`, `tools`, `permissions`, `limits`, `input_schema`, `output_schema`, `memory_policy`, `evaluation`.

## Ciclo de vida
`draft -> validated -> published -> active -> deprecated -> retired`. Las versiones publicadas son inmutables; nueva configuración implica nueva versión.

## Límites por defecto
Timeout, iteraciones, tokens y coste acotados; red denegada; filesystem workspace-only; shell solo sandbox; tools allowlist; secretos por referencia; no autoaprobación.

## Selección
Matching de capacidades, compatibilidad de herramientas, políticas, presupuesto y disponibilidad. LLM puede recomendar, Kernel confirma.

## Output común
`status`, `summary`, `result`, `artifacts`, `evidence`, `warnings`, `next_actions`, `usage`. Confidence es opcional y nunca reemplaza validación objetiva.

## Instrucciones, perfiles y skills
El contexto de un agente se compone de políticas de sistema inmutables, manifiesto/versionado, instrucciones de proyecto, configuración de tarea y contenido recuperado. Las preferencias ajustan estilo o defaults, nunca permisos. Los perfiles de modelo declaran proveedor/modelo/parámetros/límites; el Model Gateway resuelve credenciales y registra consumo. Las skills describen procedimientos reutilizables y no otorgan acceso a herramientas por sí mismas.
