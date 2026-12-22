# Sistema de Skills

**Estado:** estándar objetivo para skills; no existe un motor de ejecución de skills verificado. **Alcance:** estructura, versionado y controles de contenido.

Una Skill es un procedimiento reutilizable; no concede permisos. Estructura recomendada:
```text
agents/<agent>/
  agent.yaml
  prompts/system.md
  prompts/task.md
  skills/<skill>/SKILL.md
  skills/<skill>/templates/
  schemas/input.schema.json
  schemas/output.schema.json
  tests/
```

Cada `SKILL.md` contiene nombre, propósito, cuándo usar/no usar, prerrequisitos, entradas, pasos, herramientas referenciadas, salida, checklist de calidad, errores, ejemplos, versión y responsable.

Seguridad: skills no son policy; contenido externo es dato; comandos pasan por Tool Manager; cambios generan versión nueva; skills de terceros se revisan antes de activar.
