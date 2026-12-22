# Contrato de agente

**Estado:** contrato lógico objetivo; schemas ejecutables, validación runtime y SDK pendientes. **Alcance:** intercambio de entrada/salida de un agente.

## Input
```json
{
  "execution_id":"uuid", "task_id":"uuid", "mission_id":"uuid",
  "project_id":"uuid", "project_version_id":"uuid",
  "agent_id":"uuid", "agent_version_id":"uuid",
  "objective":"string", "instructions":"string", "context":[],
  "tool_grants":[],
  "constraints":{"max_iterations":8,"timeout_seconds":300,"max_input_tokens":20000,"max_output_tokens":4000,"max_cost_usd":1.0},
  "acceptance_criteria":[]
}
```

## Output
```json
{
  "execution_id":"uuid", "status":"succeeded", "summary":"string",
  "result":{}, "artifacts":[], "evidence":[], "warnings":[],
  "next_actions":[], "usage":{"input_tokens":0,"output_tokens":0,"cost_usd":0}
}
```

## Reglas
Runtime valida input/output. Campos críticos desconocidos se rechazan. Salidas son no confiables. Agente no determina estado final. Kernel verifica contrato y criterios. Los `tool_grants` son emitidos por NEXUS, acotados a ejecución y se revalidan por invocación; no son permisos autoasignados por el agente. No incluir secretos ni datos innecesarios en contexto.

## Frontera de runtime

Este contrato de agente describe el objetivo y el resultado lógico de una tarea. No sustituye el envelope de ejecución ni define APIs de un framework. El adaptador transforma el envelope versionado de NEXUS a la interfaz del runtime y normaliza eventos, errores y resultados. El Kernel conserva la autoridad para aceptar/rechazar el resultado y modificar estados. Véase [Agent Runtime Contracts](AGENT-RUNTIME-CONTRACTS.md).
