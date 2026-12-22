# Contrato lógico de agente — especificación objetivo

**Estado:** referencia heredada y auxiliar; no es una segunda fuente normativa. El contrato lógico vigente está en [Agent Contract](../agents/AGENT-CONTRACT.md) y el envelope interoperable en [Agent Runtime Contracts](../agents/AGENT-RUNTIME-CONTRACTS.md).

**Estado:** contrato conceptual de referencia. No existe todavía un runtime que entregue este sobre o ejecute agentes en el baseline actual. Para contratos futuros neutrales a frameworks, consultar [Agent Runtime Contracts](../agents/AGENT-RUNTIME-CONTRACTS.md).

Un agente es una definición versionada, no un prompt suelto. Campos conceptuales mínimos: key, version, name, role, system_prompt, model profile, capabilities, tools, permissions, limits y approvals.

Toda ejecución futura deberá recibir execution_id, project_id, mission_id, task_id, input validado, contexto/memoria autorizados, herramientas concedidas y deadline. Deberá devolver status, summary, output, artifacts, evidence, usage, risks y next_actions.

El agente no puede ampliar sus permisos, acceder a herramientas no concedidas ni marcar una tarea completada sin cumplir sus criterios de aceptación. El Kernel conserva la autoridad sobre estado y aceptación del resultado.

**Límite actual:** los manifiestos y contratos declarativos no constituyen ejecución, aislamiento, autorización efectiva ni versionado/publicación completo de agentes.
