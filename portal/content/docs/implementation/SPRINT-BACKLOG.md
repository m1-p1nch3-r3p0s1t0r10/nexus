# Sprint backlog and acceptance criteria

## Sprint 01 — Foundation
- FastAPI application, DB session, Docker Compose and health checks.
- Agent, mission, task models and state transition validation.
- Acceptance: API starts, schema is created for local dev, unit/API tests pass.

## Sprint 02 — Project Definition
- Project entity, project template and JSON schema.
- Store objective, context, scope, constraints, deliverables, risks and DoD.
- Acceptance: create/list/read projects; reject duplicate keys; project events emitted.

## Sprint 03 — Agent Definitions
- Versioned YAML manifests, JSON schema, role/capability/tool declarations.
- Built-in project manager, planner, researcher, developer, reviewer and memory curator.
- Acceptance: validate manifests and register catalog without executing arbitrary content.

## Sprint 04 — Mission and Task Planning
- Mission templates, task contracts, DAG validation, task tree and assignment strategy.
- Acceptance: no cycles, dependency readiness enforced, each task has acceptance criteria.

## Sprint 05 — Memory
- Canonical relational store, scopes, metadata, provenance and textual search.
- Qdrant collection lifecycle and embedding adapter (provider explicitly configured).
- Acceptance: persistence survives restart; search respects project/agent filters; vector failure does not lose canonical memory.

## Sprint 06 — Runtime
- Worker process, sandbox contract, task lease/heartbeat/cancel, artifact directory.
- Acceptance: worker executes only allowlisted tools under CPU/RAM/time limits.

## Sprint 07 — Orchestration
- Redis queue, durable execution adapter, LangGraph runtime adapter, retry/idempotency.
- Acceptance: retry does not duplicate side effects; process restart resumes or safely marks interrupted work.

## Sprint 08 — Model Gateway
- Provider abstraction, Ollama/local and hosted model adapters, token/cost ledger.
- Acceptance: provider switch via config; quotas stop runaway calls.

## Sprint 09 — Tools and Governance
- Tool registry, MCP adapter, RBAC/ABAC, approval inbox and policy decision point.
- Acceptance: deny-by-default and audit every privileged action.

## Sprint 10 — Observability
- OpenTelemetry traces, structured logs, execution timeline and metrics.
- Acceptance: trace mission -> task -> agent -> model/tool calls.

## Sprint 11 — Dashboard and SDK
- Project/agent/mission/task/memory/approval screens; Python and TypeScript clients.
- Acceptance: core operations possible without direct DB access.

## Sprint 12 — Hardening and Release
- Alembic migrations, tenant isolation/RLS, backups, CI, security review and deployment profiles.
- Acceptance: reproducible build, restore drill, threat model sign-off and documented operations.
