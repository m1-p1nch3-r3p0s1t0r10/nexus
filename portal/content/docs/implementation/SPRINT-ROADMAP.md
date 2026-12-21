# NEXUS AI — Roadmap integral

Este documento ordena la entrega técnica de doce sprints del baseline. No limita la visión de producto completa: consulta PROJECT-DEFINITION.md para las etapas futuras E0–E9 y PRODUCT-CAPABILITY-CATALOG.md para capacidades P0/P1/P2. El estado de implementación debe contrastarse con implementation/IMPLEMENTATION-STATUS.md. La presencia de un servicio, manifiesto o dependencia no demuestra que su capacidad esté operativa.

| Sprint | Objetivo | Entregables | Criterio de salida |
|---|---|---|---|
| 01 Foundation | Kernel, agentes y tareas | FastAPI, SQLAlchemy, Compose, estados, dependencias, tests | API arranca y valida el dominio |
| 02 Project OS | Definición del proyecto | Project Registry, plantilla, alcance, objetivos, DoD, eventos | Proyecto versionable y consultable |
| 03 Agent Registry | Definición de agentes | Manifiestos YAML, versionado, roles, capabilities, límites | Agentes declarativos validables |
| 04 Mission & Task Planning | Misiones y descomposición | Árbol de tareas, dependencias DAG, contratos I/O, asignación | Plan verificable sin ciclos |
| 05 Memory System | Memoria | Memoria relacional, búsqueda textual, Qdrant adapter, retención | Memorias filtradas por proyecto y procedencia |
| 06 Runtime | Ejecución | Worker sandbox, contratos, heartbeat, cancelación | Ejecutar tareas aisladas con límites |
| 07 Orchestration | Coordinación | LangGraph adapter, colas Redis, reintentos idempotentes | Recuperación y coordinación multiagente |
| 08 Model Gateway | Modelos | LiteLLM adapter, Ollama, cuotas y medición | Proveedor intercambiable y gasto registrado |
| 09 Tools & Governance | Herramientas y políticas | MCP registry, RBAC/ABAC, aprobación humana, OPA | Acciones sujetas a políticas auditables |
| 10 Observability | Operación | OpenTelemetry, trazas, métricas, auditoría | Diagnóstico de cada ejecución |
| 11 UI & SDK | Interfaz y clientes | Dashboard, SDK Python/TS, CLI | Administración desde UI y API |
| 12 Hardening & Release | Producción | Alembic, RLS, backups, threat model, CI/CD | Release reproducible y seguro |

## Dependencias y límites
- PostgreSQL es la fuente de verdad; Redis no sustituye persistencia transaccional.
- Qdrant almacena índices vectoriales, no la única copia de memoria.
- El texto recuperado de memoria y documentos es dato no confiable.
- LangGraph será un runtime de agente; un motor durable (Temporal) puede incorporarse para procesos largos, sin competir con el Kernel como autoridad del estado.
- El MVP local no requiere GPU para el plano de control. Ollama puede ejecutarse en el host con la RTX 4070 cuando se habilite.


## Evolución posterior al roadmap de 12 sprints

Los doce sprints organizan el primer ciclo de construcción. Una vez cerrados los gates de producción, la evolución futura contempla: workflows durables y programados; marketplace privado de agentes/skills; conectores y canales; SDK/CLI completos; evaluaciones continuas y optimización de routing; multi-tenant avanzado; nodos de ejecución e inferencia distribuidos; políticas de residencia y despliegue multi-región; facturación/cuotas por organización; y ecosistema de extensiones. Cada iniciativa requiere requisitos, threat review, ADR cuando cambie arquitectura y evidencia de aceptación. Ninguna se presume comprometida para el MVP.
