# Agent Manifest Template

**Tipo:** plantilla de trabajo. **Uso:** copiar y completar con datos aprobados; no constituye un artefacto aprobado ni concede permisos.

```yaml
id: example-agent
name: Example Agent
version: 1.0.0
status: draft
role: specialist
purpose: "Outcome owned by this agent"
system_prompt: prompts/system.md
capabilities: [example.capability]
skills: [skills/example/SKILL.md]
model:
  preferred: local/default
  fallbacks: []
  temperature: 0.2
tools:
  allowlist: []
permissions:
  filesystem: workspace_only
  network: deny
  shell: deny
  secrets: reference_only
  can_approve: false
limits:
  max_iterations: 8
  timeout_seconds: 300
  max_input_tokens: 20000
  max_output_tokens: 4000
  max_cost_usd: 1.0
memory_policy:
  read_scopes: [task, project]
  write_scopes: [episodic_proposal]
  persist_without_review: false
input_schema: schemas/input.schema.json
output_schema: schemas/output.schema.json
evaluation:
  acceptance_checks: []
  required_reviewer: false
```

El manifiesto no concede permisos por sí mismo: el servidor valida policy.
