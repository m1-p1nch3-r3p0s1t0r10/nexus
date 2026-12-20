# NEXUS AI — Agent Operating System

**Monorepo · Python/FastAPI · PostgreSQL · Redis · Qdrant · Docker Compose · Next.js documentation portal**

NEXUS AI is a modular agent operating system for defining projects, registering specialized agents, creating missions and dependent tasks, managing memory and recording domain events. The Kernel is the authority for task lifecycle transitions.

## Repository layout

- `apps/api`: FastAPI control-plane baseline.
- `agents`: six declarative built-in agent manifests and skills.
- `prompts`: system and task prompts.
- `schemas`: JSON Schemas for projects, agents and task contracts.
- `policies`: declarative default policy (not yet enforced by a sandbox).
- `project-templates`, `mission-templates`, `task-templates`: reusable templates.
- `examples`, `tests`: sample payloads and automated tests.
- `portal`: Next.js documentation site; content lives in `portal/content/docs`.

## Current implementation status

The integrated code is a local-development control-plane baseline: FastAPI routes, SQLAlchemy models, basic Kernel transitions, agent/project/mission/task records, relational text memory, domain-event records, manifests, schemas and tests.

Not implemented yet: isolated agent runtime/workers, real embedding generation and vector retrieval, durable orchestration, model gateway, tool/MCP execution, effective RBAC/ABAC or sandbox enforcement, OIDC authentication, multi-tenant isolation, production migrations and operational dashboard. Redis and Qdrant are included in Compose and health checks; their presence does not mean all platform flows use them.

## Run locally (Windows PowerShell)

```powershell
Copy-Item .env.example .env
docker compose up --build -d
docker compose ps
```

API: http://localhost:8000/docs  
Health: http://localhost:8000/api/v1/health  
Qdrant dashboard: http://localhost:6333/dashboard  
Portal: see `portal/README.md`.

## Tests

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
python -m pytest -q
```

## Main API

- `GET/POST /api/v1/agents`
- `GET/POST /api/v1/missions`
- `POST /api/v1/missions/{mission_id}/tasks`
- `GET/POST /api/v1/projects`
- `GET/POST /api/v1/agent-definitions`
- `GET/POST /api/v1/memories` and `GET /api/v1/memories/search?q=...`
- `GET /api/v1/events`
- `POST /api/v1/tasks/{task_id}/transition`

## Architecture invariants

- PostgreSQL is the source of truth.
- Redis is ephemeral coordination/cache, not canonical persistence.
- Qdrant is a rebuildable vector index; original memory remains relational.
- Agent manifests and policies are declarative, not runtime enforcement.
- The Kernel owns lifecycle transitions; model output cannot change global state.
- Docker Compose is the local baseline; this release is not production-ready.

## Security warning

Local development only. Do not expose these ports to the Internet or reuse sample credentials. Before production, add reviewed Alembic migrations, authentication/authorization, tenant isolation, secrets management, isolated workers/sandbox, policy enforcement, audit hardening, backups and security review. Never commit `.env`.
