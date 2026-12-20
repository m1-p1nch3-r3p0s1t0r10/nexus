# Contrato de agente

## Input
```json
{
  "execution_id":"uuid", "task_id":"uuid", "mission_id":"uuid",
  "project_id":"uuid", "project_version_id":"uuid",
  "agent_id":"uuid", "agent_version_id":"uuid",
  "objective":"string", "instructions":"string", "context":[],
  "allowed_tools":[],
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
Runtime valida input/output. Campos críticos desconocidos se rechazan. Salidas son no confiables. Agente no determina estado final. Kernel verifica contrato y criterios. No incluir secretos ni datos innecesarios en contexto.
