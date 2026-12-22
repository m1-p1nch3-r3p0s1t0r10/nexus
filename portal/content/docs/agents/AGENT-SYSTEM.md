# Sistema de agentes

**Estado:** especificación objetivo; manifiestos y skills declarativos no ejecutan agentes ni hacen cumplir permisos. **Alcance:** identidad, configuración y lifecycle de agentes.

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

## Runtime y framework

El agente declara requisitos y preferencias de runtime en su manifiesto. NEXUS selecciona el runtime mediante Runtime Manager y adaptadores conformes. No existe un framework obligatorio. El dominio no importa dependencias externas de agentes. Las capacidades opcionales (streaming, checkpoints, handoffs, paralelismo y multimodalidad) deben declararse y negociarse antes de iniciar una ejecución. Los permisos efectivos siempre los resuelve NEXUS; las capacidades declaradas no conceden autoridad. Véanse [arquitectura agnóstica](../architecture/FRAMEWORK-AGNOSTIC-AGENT-ARCHITECTURE.md) y [contratos de runtime](AGENT-RUNTIME-CONTRACTS.md).
