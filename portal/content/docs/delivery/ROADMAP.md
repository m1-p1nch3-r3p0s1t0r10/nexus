# Roadmap — 12 sprints

Este roadmap representa la **arquitectura objetivo**. Para el estado observado en el baseline de código recibido, consulta [Estado de implementación](../implementation/IMPLEMENTATION-STATUS.md). La presencia de un servicio, manifiesto, dependencia o documento no demuestra por sí sola que la capacidad esté operativa.

## S01 Foundation & Kernel
Monorepo, FastAPI, configuración, Compose, DB, health, contratos y reglas iniciales. Aceptación: entorno reproducible y reglas probadas. El baseline recibido incluye API de control, modelos, ciclo de vida básico y pruebas; consulta el informe de implementación para sus límites.

## S02 Project Definition
Project Manager, schema, plantillas, versiones y validación. Aceptación: crear, validar, publicar snapshot y consultar historial.

## S03 Agent Registry
Manifiestos, schemas, prompts, skills, versiones y catálogo. Aceptación: validar/publicar/activar/retirar y fijar versión en ejecución. El baseline contiene manifiestos declarativos y catálogo; no ejecuta agentes.

## S04 Mission & Task Manager
Misiones, tareas, DAG, detector de ciclos, asignación y aceptación. Aceptación: ciclo rechazado y dependencias respetadas. El baseline contiene tareas y dependencias básicas; el DAG completo y la detección de ciclos permanecen como trabajo por completar.

## S05 Memory System
Store canónico, Qdrant, clasificación, provenance y retención. Aceptación: DB sobrevive fallo de Qdrant; búsqueda respeta scope. El baseline aporta memoria relacional y búsqueda textual; embeddings e indexación semántica real quedan pendientes.

## S06 Runtime & Workers
Protocolo, runtime adapter, heartbeat, timeout, límites y sandbox. Aceptación: ejecutar tarea y detener timeout sin acceso host.

## S07 Multi-agent Orchestration
Scheduler, colas, outbox, retries, cancelación y recuperación. Aceptación: misión multiagente y reanudación sin duplicados.

## S08 Model Gateway
Model Manager, routing, fallback, usage metering y adaptador local. Aceptación: cambiar proveedor sin cambiar dominio y medir uso.

## S09 Tools & Governance
Tool Manager, MCP, Policy Engine, risk levels, approvals y audit. Aceptación: denegación por defecto y aprobación high-risk. Las políticas YAML del baseline son declarativas y todavía no hacen enforcement dentro de un runtime aislado.

## S10 Observability
Logs, OpenTelemetry, métricas, trazas y paneles. Aceptación: traza completa de ejecución.

## S11 Dashboard & SDK
UI, proyectos, agentes, misiones, tareas, ejecuciones, approvals y SDKs. Aceptación: flujo MVP desde UI/API. El portal documental no equivale al dashboard operativo.

## S12 Hardening & Release
Pruebas carga, threat review, backup/restore, docs y release automation. Aceptación: checklist producción, sin vulnerabilidades críticas y restore probado.

## Dependencias
S02 depende S01; S03 depende contratos S01; S04 depende S02/S03; S05 tras modelo de dominio; S06 depende S03/S04; S07 depende S04/S06; S08 puede avanzar paralelo a S06; S09 integra S06/S07; S10 transversal; S11 APIs estables; S12 integra todo.

## Trazabilidad del mapa de capacidades
La referencia `../reference/HERMES-INSPIRED-ASSISTANT-CAPABILITIES.md` agrupa capacidades transversales por sprint: S01 infraestructura/configuración; S03 prompts, skills y perfiles; S05 memoria/archivos; S06–S07 sandbox y workflows; S08 modelos/medición; S09 tools, MCP y conectores; S10 observabilidad; S11 canales/UI/SDK; S12 hardening. No altera el orden ni las dependencias de los doce sprints.
