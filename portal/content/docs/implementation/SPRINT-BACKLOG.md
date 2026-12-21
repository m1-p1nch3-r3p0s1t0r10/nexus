# Sprint backlog and acceptance criteria


> **Norma obligatoria:** ejecutar cada sprint conforme a [Gobierno de implementación](IMPLEMENTATION-GOVERNANCE.md), [Definition of Done](../delivery/DEFINITION-OF-DONE.md) y [Release Gates](../delivery/RELEASE-GATES.md). Los criterios de abajo son mínimos: cada uno debe convertirse en prueba/evidencia registrada en el [registro de sprint](../templates/SPRINT-EXECUTION-RECORD.md). No cerrar un sprint con criterios `not_run`.

## Sprint 01 — Foundation
- FastAPI application, DB session, Docker Compose and health checks.
- Agent, mission, task models and state transition validation.
- Acceptance: API starts from a clean environment; Alembic migration applies; live/ready behave correctly; unit/API tests and lint pass; evidence is attached to the sprint record.

## Sprint 02 — Project Definition
- Project entity, project template and JSON schema.
- Store objective, context, scope, constraints, deliverables, risks and DoD.
- Acceptance: create/list/read/update projects; reject duplicate keys and invalid payloads; event is atomic with mutation; API contract and tests are recorded.

## Sprint 03 — Agent Definitions
- Versioned YAML manifests, JSON schema, role/capability/tool declarations.
- Built-in project manager, planner, researcher, developer, reviewer and memory curator.
- Acceptance: valid/invalid manifests are tested; versions are immutable; catalog registration never executes content; schema and security evidence are recorded.

## Sprint 04 — Mission and Task Planning
- Mission templates, task contracts, DAG validation, task tree and assignment strategy.
- Acceptance: cycles and illegal transitions are rejected; dependency readiness is enforced under concurrent requests; every task has measurable acceptance criteria.

## Sprint 05 — Memory
- Canonical relational store, scopes, metadata, provenance and textual search.
- Qdrant collection lifecycle and embedding adapter (provider explicitly configured).
- Acceptance: persistence survives restart; scope/tenant filters are enforced; vector failure cannot lose canonical memory; provenance and deletion behavior are tested.

## Sprint 06 — Runtime
- Worker process, sandbox contract, task lease/heartbeat/cancel, artifact directory.
- Acceptance: worker executes only allowlisted tools in a verified isolated runtime; network/filesystem/secrets are constrained; CPU/RAM/time limits and cancellation are tested.

## Sprint 07 — Orchestration
- Redis queue, durable execution adapter, LangGraph runtime adapter, retry/idempotency.
- Acceptance: concurrent retries do not duplicate side effects; leases, heartbeat, fencing, outbox delivery and restart recovery are tested.

## Sprint 08 — Model Gateway
- Provider abstraction, Ollama/local and hosted model adapters, token/cost ledger.
- Acceptance: provider switch is configuration-only; token/cost accounting is auditable; quotas, timeouts, redaction and runaway-call stops are tested.

## Sprint 09 — Tools and Governance
- Tool registry, MCP adapter, RBAC/ABAC, approval inbox and policy decision point.
- Acceptance: deny-by-default is enforced in code; RBAC/ABAC and approval paths have negative tests; every privileged action is auditable and attributable.

## Sprint 10 — Observability
- OpenTelemetry traces, structured logs, execution timeline and metrics.
- Acceptance: traces correlate mission -> task -> agent -> model/tool calls; secrets are redacted; alerts and retention are verified.

## Sprint 11 — Dashboard and SDK
- Project/agent/mission/task/memory/approval screens; Python and TypeScript clients.
- Acceptance: core operations work through documented APIs/SDKs without direct DB access; authz, errors, pagination and client compatibility are tested.

## Sprint 12 — Hardening and Release
- Completar tenant isolation/RLS, backups, CI hardening, security review and deployment profiles.
- Validar migraciones Alembic existentes en upgrades desde versiones soportadas, rollback ensayado en staging y restore drill.
- Acceptance: reproducible build, isolation and cross-tenant negative tests, restore drill, migration/rollback rehearsal, threat-model sign-off, all applicable release gates passed and operational runbooks approved.