# Contrato de agente

Un agente es una definición versionada, no un prompt suelto. Campos mínimos: `key`, `version`, `name`, `role`, `system_prompt`, `model`, `capabilities`, `tools`, `permissions`, `limits`, `approvals`.

Toda ejecución debe recibir `execution_id`, `project_id`, `mission_id`, `task_id`, input validado, memoria recuperada, herramientas permitidas y deadline. Debe devolver `status`, `summary`, `output`, `artifacts`, `evidence`, `usage`, `risks` y `next_actions`.

El agente no puede ampliar sus permisos, acceder a herramientas no declaradas ni marcar una tarea completada sin cumplir sus criterios de aceptación.
