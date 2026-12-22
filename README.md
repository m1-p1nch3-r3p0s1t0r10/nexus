# NEXUS AI — Agent Operating System

**Monorepo · Python/FastAPI · SQLAlchemy · PostgreSQL · Redis · Qdrant · Docker Compose · Next.js documentation portal**

NEXUS AI is a modular agent operating system under development. Its objective is to define projects, register specialized agents, plan missions and dependent tasks, govern execution, manage memory and preserve auditable state. The Kernel is the authority for domain transitions.

> **Current maturity:** local Control Plane baseline plus documentation portal. The repository is not a production-ready agent execution platform. Read [Implementation Status](portal/content/docs/implementation/IMPLEMENTATION-STATUS.md) before treating any capability as available.

## Repository layout

- apps/api: FastAPI control-plane baseline.
- agents: declarative built-in agent manifests and skills.
- prompts: system and task prompts.
- schemas: JSON Schemas and contract material.
- policies: declarative policy examples; not runtime enforcement.
- project-templates, mission-templates, task-templates: reusable templates.
- examples, tests: sample payloads and automated tests.
- portal: Next.js documentation portal; content lives in portal/content/docs.

## Current implementation status

The backend is a **local-development baseline** with FastAPI routes, SQLAlchemy models, basic Kernel transitions, partial agent/project/mission/task management, relational text memory and relational domain-event records. The latest PR validation run reported 11 passing tests. See the implementation-status document for exact evidence and limitations.

The portal is a separate Next.js application with GitHub OAuth authentication and an allowlist. Its Vercel deployment does not host or prove the backend.

### Not implemented or not verified

- Agent runtime, scheduler, workers, isolated sandbox or durable orchestration.
- DAG cycle detection, topological planning, mission lifecycle or reproducible plan versions.
- Outbox, event dispatcher, durable event delivery or consumer deduplication.
- Real embeddings or vector retrieval; Qdrant is currently checked by health only.
- Redis-backed queues or scheduler; Redis is currently checked by health only.
- Model Gateway, tool/MCP execution, approvals or effective policy enforcement.
- Backend OIDC authentication, RBAC/ABAC or multi-tenant isolation.
- Backend production deployment, operational monitoring, backup/restore drills or production hardening.

Alembic is listed as a Python dependency, but the inspected repository does not contain Alembic configuration or migration scripts. The API currently calls SQLAlchemy Base.metadata.create_all() at startup. Do not treat this as a reviewed migration process or production database lifecycle.

## Run locally (Windows PowerShell)

~~~powershell
Copy-Item .env.example .env
docker compose up --build -d
docker compose ps
~~~

API docs: http://localhost:8000/docs  
Health: http://localhost:8000/api/v1/health  
Qdrant dashboard: http://localhost:6333/dashboard  
Portal: see portal/README.md.

The Compose file binds service ports to localhost for local development. Do not expose the API or its dependencies to the Internet.

## Documentation quality gate

The documentation integrity audit runs in GitHub Actions and can be executed locally:

~~~powershell
python scripts/audit_docs.py
python scripts/audit_docs.py --check-external
~~~

It validates relative Markdown links, anchors, index coverage, glossary auto-link terms, navigation categories and coverage of all repository Markdown files in the Document Control Register. The external mode probes public URLs; access-controlled or rate-limited responses are reported as inconclusive. Document ownership and review status are tracked in [Document Control Register](portal/content/docs/governance/DOCUMENT-CONTROL-REGISTER.md). Automated checks do not replace semantic review or authenticated browser review.

## Tests

~~~powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
python -m pytest -q
~~~

The latest PR #9 CI evidence is linked from Implementation Status. Test counts can change; use the workflow result rather than assuming a fixed count.

## Main API routes currently present

- GET /api/v1/health
- GET/POST /api/v1/agents, GET/PATCH /api/v1/agents/{agent_id}
- GET/POST /api/v1/agent-definitions
- GET/POST /api/v1/projects, GET /api/v1/projects/{project_id}
- GET/POST /api/v1/missions, GET /api/v1/missions/{mission_id}
- GET/POST /api/v1/missions/{mission_id}/tasks
- GET /api/v1/tasks/{task_id}, POST /api/v1/tasks/{task_id}/transition
- POST /api/v1/memories, GET /api/v1/memories/search
- GET /api/v1/events

This is a route inventory, not a guarantee of production readiness, authentication or complete CRUD behavior.

## Architecture invariants

- PostgreSQL is the intended source of truth.
- Redis is intended for ephemeral coordination/cache, not canonical persistence.
- Qdrant is intended as a rebuildable vector index; original memory remains relational.
- Agent manifests and policies are declarative, not runtime enforcement.
- The Kernel owns lifecycle transitions; model output cannot change global state.
- Docker Compose is the local baseline; backend production deployment is not established.

## Security warning

Local development only. The FastAPI baseline does not yet provide effective backend authentication/authorization, tenant isolation or agent sandboxing. Do not expose it publicly or use sample credentials outside local development. Before production, implement and verify migrations, identity and authorization, tenant isolation, secrets management, isolated workers/sandbox, policy enforcement, audit hardening, backups, restore procedures and a security review. Never commit .env.
