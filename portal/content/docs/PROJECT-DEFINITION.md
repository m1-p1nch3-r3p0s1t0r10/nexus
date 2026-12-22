# NEXUS AI — Definición integral del proyecto

**Estado:** visión objetivo y especificación evolutiva. Este documento no afirma que todas las capacidades estén implementadas.  
**Versión documental:** 2.2. **Estado del código:** consultar [Implementation Status](implementation/IMPLEMENTATION-STATUS.md), que se actualiza contra commits y pruebas observados.

## 1. Resumen ejecutivo

NEXUS AI es una plataforma modular para definir proyectos, construir y gobernar agentes, planificar trabajo, ejecutar tareas mediante personas/agentes/automatizaciones, administrar memoria y herramientas, y verificar entregables con evidencia.

Se concibe como tres sistemas integrados:
- **Project OS:** convierte una intención en definición versionada con objetivos, alcance, requisitos, riesgos, decisiones, hitos y criterios de éxito.
- **Agent OS:** registra, configura, evalúa, versiona, publica y retira agentes, skills, perfiles de modelos y herramientas.
- **Execution OS:** planifica misiones, genera DAG de tareas, asigna capacidades, ejecuta workers aislados, controla efectos externos, recupera fallos y verifica resultados.

El Kernel conserva autoridad sobre el estado canónico. Los agentes proponen; el sistema valida; el Policy Engine autoriza; las personas aprueban acciones sensibles; la auditoría conserva evidencia.

## 2. Problema y oportunidad

Los equipos que usan múltiples modelos y automatizaciones suelen tener prompts dispersos, agentes sin versiones, permisos excesivos, contexto inconsistente, costes opacos, reintentos peligrosos y resultados sin evidencia. NEXUS centraliza gobierno y trazabilidad sin imponer un proveedor único.

## 3. Visión, misión y propuesta de valor

**Visión:** un sistema operativo de trabajo inteligente donde personas, agentes y servicios colaboran de forma segura, observable y reproducible.

**Misión:** ofrecer una plataforma común para diseñar, gobernar y ejecutar trabajo asistido por IA, desde la definición hasta la entrega verificada.

**Valor diferencial:** Kernel como autoridad; agentes y workflows versionados; ejecución aislada y recuperable; memoria con procedencia y ACL; modelos y herramientas intercambiables; control humano proporcional al riesgo; medición de coste, calidad y fiabilidad.

## 4. Objetivos

1. Definir proyectos con alcance, requisitos, riesgos y criterios verificables.
2. Administrar agentes como artefactos versionados, no como prompts sueltos.
3. Descomponer objetivos en misiones y DAG de tareas.
4. Ejecutar tareas con límites, aislamiento, identidad y trazabilidad.
5. Integrar modelos locales y hosted mediante un gateway.
6. Proporcionar memoria documental y semántica con ACL y provenance.
7. Gobernar herramientas, conectores y acciones externas.
8. Incorporar approvals humanos según riesgo.
9. Medir calidad, coste, latencia, fiabilidad y seguridad.
10. Mantener portabilidad entre entorno local, VPS y cloud.

## 5. No objetivos

- Entrenar modelos fundacionales propios.
- Permitir autonomía ilimitada o autoaprobación.
- Ejecutar código arbitrario en el host o exponer Docker socket.
- Garantizar determinismo o exactly-once frente a sistemas externos.
- Hacer Kubernetes, GPU o un proveedor cloud requisitos del MVP.
- Reemplazar necesariamente todos los sistemas de gestión de proyectos o repositorios.

## 6. Usuarios

| Perfil | Responsabilidad |
|---|---|
| Organization Owner | Organizaciones, seguridad, proveedores, límites |
| Project Owner | Objetivos, alcance, presupuesto y aceptación |
| Project Manager | Requisitos, hitos, misiones y seguimiento |
| Agent Builder | Agentes, skills, tools y evaluaciones |
| Operator | Workers, colas, ejecuciones y recuperación |
| Developer | Integración por API, SDK y CLI |
| Reviewer | Validación de resultados y evidencia |
| Auditor | Inspección de permisos, decisiones y trazas |
| Contributor | Resolución de tareas humanas |

## 7. Escenarios de uso

- Convertir una idea en Project Definition, roadmap, requisitos y backlog.
- Analizar un repositorio, proponer cambios, implementar tareas y abrir PR sujeto a revisión.
- Investigación multiagente con fuentes, citas y evaluación.
- Ingesta de documentos privados y recuperación de contexto autorizado por proyecto.
- Workflows programados con aprobación previa a escrituras externas.
- Modelos locales para datos sensibles y modelos hosted para tareas permitidas.
- Recuperación de misiones tras reinicio sin perder historial ni duplicar efectos.

## 8. Alcance funcional objetivo

### Project OS
Organizaciones, equipos, proyectos, membresías, plantillas, objetivos, alcance, restricciones, supuestos, riesgos, decisiones, requisitos, hitos, presupuesto, documentos, versiones, diffs, publicación y archivo.

### Agent OS
Catálogo, manifiestos, roles, capabilities, prompts, skills, schemas, perfiles de modelos, tools permitidas, límites, versiones inmutables, validación, evaluación, publicación, activación, deprecación y rollback.

### Planning OS
Misiones, planes versionados, DAG, subtareas, tareas humanas/agentic/automáticas, dependencias, estimación de recursos, asignación, prioridades, deadlines, presupuestos, replanificación, checkpoints y cierre.

### Execution OS
Scheduler, queue, workers, leases, heartbeat, fencing, attempts, sandbox, workspace, cancelación, reanudación compatible, artefactos, límites de recursos, logs, recuperación y reconciliación.

### Intelligence OS
Model Gateway, proveedores locales/hosted, perfiles, routing, fallback gobernado, embeddings, reranking, memoria, evaluaciones y medición de tokens/coste/latencia.

### Tool & Integration OS
Tool Registry, MCP, conectores, webhooks, Git, almacenamiento, correo, calendario, navegador, terminal y APIs externas; scopes, secretos por referencia, allowlists, dry-run, idempotencia y approvals.

### Governance & Trust OS
Identidad, RBAC/ABAC, Policy Engine, approvals, audit trail, cuotas, clasificación, seguridad, retención, incidentes y controles de cadena de suministro.

### Experience & Developer Platform
Portal documental, dashboard operativo, consola de proyectos/agentes/misiones, SDK Python/TypeScript, CLI, API versionada, webhooks y extensiones.

## 9. Arquitectura de referencia y decisiones de stack

- Monorepo único.
- Python + FastAPI para backend inicial.
- PostgreSQL como fuente de verdad.
- Redis para colas, coordinación y caché efímera.
- Qdrant para índices vectoriales reconstruibles.
- Docker Compose para desarrollo y MVP local.
- Next.js para portal documental y futura consola.
- Adaptadores para modelos, frameworks, runtimes y tools.
- Kernel como autoridad única de estado.
- Denegación por defecto y approvals según riesgo.

Las responsabilidades de Redis (colas/coordinación/caché) y Qdrant (índices vectoriales) describen la arquitectura objetivo. En el baseline actual ambos servicios están en Compose y se verifican mediante health checks; no hay colas de dominio en Redis ni embeddings/retrieval vectorial en Qdrant.

### Opciones futuras sujetas a ADR
Motor durable de workflows; adaptadores de proveedores; motor de políticas; object storage S3-compatible; observabilidad; proveedor OIDC; nodos GPU; Kubernetes solo si escala y operación lo justifican. Ningún framework de agentes es obligatorio. La primera implementación de runtime será nativa y neutral; un framework externo solo podrá incorporarse mediante adapter conforme.

Ninguna tecnología futura se considera elegida hasta documentar alternativas, coste total, complejidad operativa, seguridad, portabilidad y salida.

## 10. Principios no negociables

1. Los agentes no escriben directamente el estado canónico.
2. PostgreSQL es fuente de verdad; Redis/Qdrant son derivados.
3. Denegar por defecto y autorizar cada acción por scope.
4. Las acciones sensibles requieren aprobación humana.
5. Modelos, prompts recuperados, documentos y tools son no confiables.
6. Proyectos, agentes, skills, tools, modelos y workflows son versionables.
7. Cada resultado se conecta con entradas, versiones, decisiones y evidencias.
8. Efectos inciertos se reconcilian antes de reintentar.
9. Proveedores y runtimes se integran mediante adapters; no hay framework obligatorio.
10. El release depende de evidencia reproducible, no de declaraciones.

## 11. Roadmap de producto

| Etapa | Resultado | Condición de salida |
|---|---|---|
| E0 Foundation | Kernel, contratos, persistencia, health y CI | Dominio validado y pruebas |
| E1 Project OS | Proyectos, versiones, requisitos y decisiones | Snapshots y trazabilidad |
| E2 Agent OS | Registro y publicación de agentes/skills | Manifiestos y versiones validados |
| E3 Planning OS | Misiones, planes y DAG | Plan sin ciclos y con límites |
| E4 Execution Core | Native Runtime, workers y sandbox | Ejecución aislada y recuperable |
| E5 Intelligence | Model Gateway y memoria | Routing medido, ACL y provenance |
| E6 Governance | Tools, policy, approvals y auditoría | Acciones autorizadas y auditables |
| E7 Experience | Dashboard, SDK, CLI y webhooks | Flujos principales utilizables |
| E8 Production Readiness | Seguridad, observabilidad, backups y operación | Gates y restore drill |
| E9 Scale & Ecosystem | Workflows avanzados, conectores y nodos distribuidos | Capacidad y coste demostrados |

## 12. Métricas de éxito

- Misiones completadas con entregables aceptados.
- Resultados con evidencia y provenance válidas.
- Coste por misión y entregable aceptado.
- Tiempo desde definición hasta resultado.
- Tasa de recuperación de fallos.
- Efectos externos duplicados confirmados.
- Trazabilidad requisito → prueba → evidencia.
- Regresión por versión de agente/modelo.
- Tiempo de detección y recuperación de incidentes.
- Restauraciones de backup verificadas.

Las metas numéricas se fijan después de medir una línea base.

## 13. Restricciones y supuestos

- El MVP debe funcionar sin GPU y sin modelos locales.
- La GPU local es capacidad opcional, no dependencia del Kernel.
- Un VPS económico no se presume capaz de ejecutar a la vez modelos grandes, workers y todas las bases de datos.
- Secretos nunca se guardan en prompts, manifests, memoria o logs.
- La exposición pública queda bloqueada hasta demostrar identidad, aislamiento, sandbox, secretos, auditoría, rate limits y backups.
- La disponibilidad depende del perfil de despliegue y proveedores externos.

## 14. Riesgos principales

| Riesgo | Mitigación |
|---|---|
| Complejidad excesiva | Modular monolith primero |
| Costes de modelos | Budget ledger, cuotas y límites |
| Prompt injection | Separar instrucciones/datos y autorizar tools por llamada |
| Fallos de proveedor | Timeouts, circuit breakers y reconciliación |
| Duplicación de efectos | Idempotency keys y estados inciertos |
| Fuga entre proyectos | ACL antes de retrieval y tests negativos |
| Lock-in | Adapters, contratos y ADR |
| Acciones irreversibles | Approval ligado a payload, scope y expiración |

## 15. Criterio de éxito del proyecto

Release productivo inicial requiere: proyectos versionados; agentes publicados; misiones con DAG validado; workers aislados; gateways gobernados para modelos/tools; approvals y auditoría; memoria y artefactos con ACL; recuperación probada; métricas, alertas, backups y restauración; release gates respaldados por evidencia.

## 16. Modelo operativo, datos y calidad

El ciclo completo de trabajo, responsabilidades humanas, aceptación y cierre se especifica en [Product Operating Model](product/PRODUCT-OPERATING-MODEL.md). La clasificación, privacidad, retención, provenance y borrado se definen en [Data Governance and Privacy](product/DATA-GOVERNANCE-AND-PRIVACY.md). La evaluación de agentes se gobierna mediante datasets y gates en [Agent Evaluation and Quality](quality/AGENT-EVALUATION-AND-QUALITY.md).

## 17. Jerarquía documental

Este documento expresa visión y alcance. ADR aceptadas gobiernan elecciones técnicas. Contratos y requisitos detallados definen comportamiento verificable. Threat Model y políticas gobiernan seguridad. Roadmap/backlog ordenan implementación. Código y pruebas determinan el estado implementado. Toda contradicción requiere cambio trazable; no se resuelve por interpretación informal.
