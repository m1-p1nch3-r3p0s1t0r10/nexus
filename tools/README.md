# Tool registry contract

**Estado:** contrato objetivo del catálogo de herramientas; no existe un Tool Manager ejecutable en el baseline actual. MCP no concede permisos.

Each tool must declare stable key/version, description, JSON input/output schemas, execution adapter, required permissions, side-effect class, timeout, retry policy and audit requirements.

Side-effect classes: read, workspace_write, external_write, publish, delete and financial. Only read and explicitly scoped workspace operations may be eligible for unattended execution. Other classes require policy evaluation and, where configured, human approval. MCP servers are untrusted adapters and do not grant authority.
