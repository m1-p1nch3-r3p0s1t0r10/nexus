# Mapa de capacidades de un asistente autónomo — referencia Hermes

## Propósito y procedencia
Este documento incorpora al diseño de NEXUS AI las capacidades visibles en la infografía “How to Build Your Own AI Assistant with Hermes”, atribuida en la imagen a Sivasankar Natarajan y compartida por la cuenta Shiva.bytes. Se usa como mapa de referencia funcional, no como especificación técnica verificada de Hermes ni como decisión de adoptar ese producto.

La infografía organiza un asistente en cinco áreas: infraestructura y configuración; cerebro y memoria; herramientas e integraciones; tareas y workflows; automatización y confiabilidad. NEXUS adopta esa organización como catálogo de capacidades, pero mantiene sus decisiones arquitectónicas ya aprobadas: monorepo, FastAPI, PostgreSQL + Redis + Qdrant y Docker local primero.

## 1. Infraestructura y configuración
Capacidades identificadas: elegir entorno VPS/cloud/Linux; desplegar con Docker/Docker Compose; configurar variables, claves API, almacenamiento y preferencias; mantener disponibilidad continua cuando el entorno lo permita.

Aplicación en NEXUS: Docker Compose local como referencia; separar API/Kernel, workers, bases de datos y runtimes; secretos por referencias; perfiles VPS/cloud opcionales; health/readiness, volúmenes y backups. No implica que NEXUS requiera VPS, 24/7 o proveedor concreto.

## 2. Cerebro, modelos y memoria
Capacidades identificadas: modelos comerciales y open source; selección y parámetros; memoria de archivos, largo plazo y base vectorial; system prompt, preferencias, instrucciones y reglas.

Aplicación en NEXUS:
- Model Gateway con adaptadores, catálogo, routing, fallback explícito, límites y medición.
- Model profiles con proveedor, modelo, parámetros, capacidades y política de datos; credenciales fuera del contexto.
- PostgreSQL como registro canónico, Qdrant como índice reconstruible y Redis como caché.
- Separación de políticas, configuración de agente, instrucciones del proyecto y contexto recuperado.
- Archivos con metadatos, versión, permisos, hash y procedencia.

Los proveedores nombrados en la referencia son ejemplos, no una lista cerrada ni una selección contratada.

## 3. Herramientas e integraciones
Capacidades identificadas: búsqueda web, navegador, terminal, filesystem, mensajería y aplicaciones externas.

NEXUS define un Tool & Integration Catalog con adaptadores tipados/versionados. Cada integración declara schemas, permisos, riesgo, timeout, idempotencia, política de red, propietario y estado. Toda invocación sigue: solicitud → validación → Policy Engine → aprobación si aplica → ejecución aislada → validación de salida → auditoría. La conexión no concede permisos globales.

## 4. Tareas, workflows y skills
Las misiones expresan objetivos; las tareas son unidades ejecutables con dependencias DAG, entradas, salidas y criterios. Skills son procedimientos versionados y no conceden permisos. Comandos son disparadores declarativos, no shell libre. El Planner propone; Kernel valida antes de persistir.

## 5. Automatización, observabilidad y confiabilidad
Scheduler para tareas programadas, eventos y webhooks autenticados; workflows durables con reintentos, cancelación, timeout, deduplicación e idempotency keys; límites de tokens/coste/tiempo/iteraciones; logs, métricas y trazas correlacionadas; paneles, alertas y dead-letter handling; auditoría append-only.

## Matriz de capacidades y componentes NEXUS

| Área | Capacidades de referencia | Componentes NEXUS | Prioridad propuesta |
|---|---|---|---|
| Infraestructura | Deploy, configuración, storage, disponibilidad | Docker Compose, Config, API, Workers, Deployment | P0 básico; cloud posterior |
| Modelos | Proveedores, selección, parámetros, fallback | Model Gateway, Model Registry, Resource Manager | P1 |
| Memoria | Archivos, vector search, largo plazo | Memory Manager, PostgreSQL, Qdrant, Artifact Manager | P0 básica / P1 semántica |
| Instrucciones | System prompt, preferencias, reglas | Agent Manager, Policy Engine, Prompt Registry | P0 |
| Herramientas | Web, browser, terminal, filesystem | Tool Manager, Sandbox, MCP adapters | P0 catálogo/contrato |
| Mensajería | Telegram y canales | Channel Gateway, Webhooks, API | P2 |
| Apps externas | Gmail/Workspace, Notion, GitHub | Connector adapters, OAuth/secret references | P1/P2 |
| Trabajo | Tasks, reports, analysis, skills, templates | Project/Mission/Task Manager, Skills Registry | P0 |
| Automatización | Schedules, triggers, workflows | Scheduler, Orchestrator, Event Manager | P1 |
| Confiabilidad | Logs, analytics, errors, permissions | Observability, Audit, Policy, Resource Manager | P0 controles básicos |

## Requisitos derivados propuestos
CAP-001 proveedores/modelos comunes; CAP-002 perfiles por agente/tarea; CAP-003 ingestión documental con provenance; CAP-004 búsqueda semántica autorizada; CAP-005 catálogo de tools/conectores/skills; CAP-006 canales desacoplados; CAP-007 workflows durables; CAP-008 métricas; CAP-009 autorización/sandbox/approval; CAP-010 plantillas y comandos sin permisos implícitos. Son propuestas sujetas a priorización, ADR y aceptación.

## Decisiones y límites
1. No adoptar Hermes automáticamente.
2. No permitir acceso irrestricto al host, terminal, navegador, correo o repositorios.
3. No confundir skill con permiso, prompt con política ni conexión con autorización.
4. Canales son interfaces; identidad, autorización, estado y auditoría siguen en NEXUS.
5. Datos externos son no confiables y pueden contener prompt injection.
6. Cron jobs y webhooks requieren identidad, autenticación, deduplicación, límites y auditoría.
7. Disponibilidad 24/7 depende de infraestructura, presupuesto y operación.

## Relación con el roadmap
S01 infraestructura; S03 prompts/skills/perfiles; S05 memoria/archivos; S06–S07 sandbox/workflows; S08 modelos/medición; S09 tools/MCP/conectores; S10 observabilidad; S11 UI/SDK/canales; S12 hardening.

## Fuente
Imagen proporcionada por el usuario: “How to Build Your Own AI Assistant with Hermes”, Sivasankar Natarajan; compartida por Shiva.bytes. Transcripción organizada a partir del contenido visible. No se verificaron externamente afirmaciones sobre productos, proveedores, costes o despliegue.
