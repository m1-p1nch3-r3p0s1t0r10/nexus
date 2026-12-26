# Revisión integral de documentación NEXUS AI

**Última revisión documental:** 25 de diciembre de 2026. **Baseline de código inspeccionado:** commit `34130347f910a08b0860b5012a3b7d779b1c56d2` en `main`; es una fotografía histórica del backend, no el HEAD actual del PR. Las validaciones de documentación/portal/Preview se registran por SHA en las secciones operativas de esta auditoría. No implica auditoría legal, certificación de seguridad ni prueba de carga.

## 1. Resultado ejecutivo

NEXUS AI especifica una plataforma modular de Project OS, Agent OS y Execution OS, con Control Plane, Execution Plane e Intelligence Plane. La autoridad del Kernel, PostgreSQL como fuente de verdad, seguridad deny-by-default y neutralidad de frameworks son los principios rectores.

La auditoría encontró que varias afirmaciones heredadas de estado de implementación eran más avanzadas que el código real. Se corrigieron los documentos de estado e inventario API para evitar que arquitectura objetivo se presente como funcionalidad disponible. La documentación sigue en revisión hasta validar todos los enlaces, referencias, contratos y documentos históricos.

## 2. Estado de cierre de la auditoría

La auditoría base cubrió 86 archivos Markdown. La rama de propuesta incorpora un documento adicional y el registro central corregido contiene **87 filas de documento**, incluida su propia entrada. El recuento se obtiene directamente de las filas del registro: **61 revisiones focalizadas cerradas, 20 documentos en revisión semántica en curso y 6 documentos históricos/referenciales**. El registro distingue revisión focalizada de cierre semántico integral; por tanto, las 61 revisiones focalizadas no autorizan declarar completo el corpus.

El workflow [51175481600](https://github.com/m1-p1nch3-r3p0s1t0r10/nexus/actions/runs/51175481600) aprobó los controles automáticos de la auditoría base sobre los 86 archivos. Para el HEAD `a0d4f8d632831e2526235eec87999712daa5a4bc`, el workflow [51682095621](https://github.com/m1-p1nch3-r3p0s1t0r10/nexus/actions/runs/51682095621) terminó en `success`: pruebas FastAPI, auditoría documental y type check/build Next.js. El workflow aislado de sincronización Preview [51682095599](https://github.com/m1-p1nch3-r3p0s1t0r10/nexus/actions/runs/51682095599) también terminó en `success`.

Para la auditoría documental anterior (PR #10), el gate que permanecía abierto era la **revisión visual autenticada del Preview de aquel branch**. La OAuth App Preview existente está limitada a `docs/enterprise-completion-review`; no se debe reutilizar su callback en otros branches. Para la propuesta actual (PR #11), la revisión visual del Preview autenticado y el acceso al contenido mediante GitHub OAuth se confirmaron con capturas del usuario en la portada, Model Gateway and Memory y External Technology Research. El alias `nexus-git-docs-enterprise-completion-review-my-crew1.vercel.app` apunta al deployment del branch `docs/nexus-agent-platform-proposal`; la OAuth App conserva el callback de ese alias y las variables Preview están delimitadas a dicho branch. La revisión semántica de los documentos modificados continúa abierta; la comprobación visual no sustituye la revisión integral del corpus. No crear otro callback ni modificar la configuración OAuth por esta verificación.

No fusionar el PR ni iniciar una nueva fase funcional hasta cerrar la revisión semántica y reconciliar el registro documental. El HEAD `a0d4f8d632831e2526235eec87999712daa5a4bc` pasó CI y su deployment Preview llegó a `READY`; el alias estable se reasignó y verificó contra ese deployment. El acceso OAuth/renderizado autenticado se confirmó previamente en el Preview anterior; no se considera repetida esa prueba tras la reasignación. Esta auditoría no constituye auditoría legal, certificación de seguridad ni prueba de carga.

## 3. Hallazgos prioritarios de la auditoría contra código

| Prioridad | Hallazgo | Tratamiento requerido |
|---|---|---|
| P0 | Implementation Status afirmaba detección de ciclos, suite de 35 pruebas y migraciones Alembic; el código inspeccionado no demuestra esas capacidades | Corregir Implementation Status y README; mantener S04 y Gate 0/1 abiertos |
| P0 | El API ejecuta `Base.metadata.create_all()` en startup; no se encontró configuración ni scripts Alembic, aunque la dependencia está declarada | Documentar limitación y no promover backend |
| P0 | El portal Vercel podía confundirse con despliegue del backend | Separar explícitamente estado del portal y estado del backend |
| P0 | La documentación de API mencionaba cursor pagination, correlation ID e idempotency como estándares sin distinguir que no están implementados | Separar contrato objetivo del inventario real |
| P1 | El Kernel valida dependencias y transiciones, pero no detecta ciclos ni calcula orden topológico | Mantener criterios S04 pendientes |
| P1 | La suite CI actual ejecutó 11 pruebas; no prueba concurrencia PostgreSQL, rollback de eventos, migraciones, tenant isolation ni DAG acíclico | Registrar brechas y exigir pruebas antes de cerrar gates |
| P1 | Los eventos son filas relacionales; no hay Outbox/dispatcher ni entrega durable | Evitar llamarlo event bus |
| P1 | Redis y Qdrant aparecen en Compose y health checks, pero no se usan en los flujos funcionales inspeccionados | No afirmar colas o retrieval vectorial operativos |
| P1 | OAuth del portal no autentica el backend | Mantener separación explícita |
| P2 | Documentos heredados contienen definiciones/roadmaps previos al modelo documental actual | Marcar como históricos y enlazar fuentes normativas |
| P2 | Metadatos de responsable y fecha de revisión no eran consistentes en todo el corpus | Resuelto: Document Control Register cubre los 87 archivos Markdown con responsable funcional, clasificación, estado y fecha |
| P2 | Los anchors de encabezados no se generaban de forma consistente en la vista Markdown | Se añadieron IDs estables para H1–H6 y un check automático de anchors en CI |
| P2 | La configuración OAuth Preview debe permanecer delimitada al branch autorizado de PR #11; los registros del branch `docs/enterprise-completion-review` corresponden al flujo histórico de PR #10 | Resuelto documentalmente: workflow, guía de setup y automatización fijan `docs/nexus-agent-platform-proposal`, target `preview` y guard de `workflow_dispatch`; el login después de la última reasignación del alias aún requiere reconfirmación funcional |
| P2 | La autenticación y navegación visual se confirmaron previamente en el Preview de PR #11, pero no se han reconfirmado después de la reasignación más reciente del alias | Pendiente: repetir login GitHub y navegación autenticada en el alias estable; READY y alias apuntando al deployment correcto no sustituyen esta prueba |

## 4. Entregables de la revisión documental

Los documentos de producto, datos, contratos, calidad, SRE, continuidad e integración siguen siendo especificaciones objetivo. No implican que sus componentes estén implementados.

Cambios realizados en esta auditoría:
- Reescritura de `implementation/IMPLEMENTATION-STATUS.md` usando evidencia del código y del workflow.
- Corrección del README raíz para separar baseline local, portal y backend.
- Actualización de `implementation/API-CONTRACTS.md` como inventario de rutas reales.
- Actualización del backlog S01/S04 y Release Gates para reflejar brechas y gates abiertos.
- Creación de `scripts/audit_docs.py` y job CI para enlaces relativos, anchors, cobertura del índice, registro de control, glosario, categorías y URLs externas.
- Registro central de responsables funcionales, clasificación y estado de revisión de los 86 archivos Markdown.
- Corrección de IDs de encabezados H1–H6 y etiquetas de todas las categorías de navegación.
- Reconciliación de configuración y servicios con `.env.example`, `Settings`, `docker-compose.yml` y workflows reales.
- Clarificación de Redis/Qdrant como dependencias disponibles sin colas/embeddings funcionales.
- Reescritura de Deployment Automation para reflejar los workflows reales y el estado verificado de Production/Preview OAuth.
- Revisión focalizada de los 86 documentos: contratos, arquitectura, producto, seguridad, operaciones, skills, prompts, plantillas, referencias e inventarios de implementación.

## 5. Coherencia arquitectónica

- ADR-008 gobierna la neutralidad de frameworks: Native Runtime como referencia futura; frameworks externos, si se requieren, son adapters opcionales.
- Ningún adapter obtiene autoridad sobre Kernel, políticas, memoria canónica, presupuestos o auditoría.
- PostgreSQL es la fuente canónica; Redis está destinado a coordinación efímera; Qdrant es un índice reconstruible.
- El registro actual de DomainEvent no es un bus durable y no tiene Outbox/dispatcher.
- La presencia de Qdrant/Redis en Compose no demuestra que los flujos semánticos o colas estén operativos.
- El portal documental en Vercel no equivale a backend NEXUS productivo.
- La autenticación GitHub OAuth del portal no proporciona identidad ni autorización al API FastAPI.

## 6. Jerarquía normativa

1. Project Charter y Project Definition: propósito y alcance.
2. Product Requirements y NFR: requisitos.
3. ADR aceptadas: decisiones vigentes.
4. Arquitectura, dominio, contratos, seguridad y datos: reglas normativas.
5. Implementation Status: realidad observada en código.
6. Roadmap y backlog: orden de entrega.
7. Ejemplos, referencias y plantillas: material auxiliar.

Una ADR aceptada gobierna decisiones técnicas; el estado del código gobierna las afirmaciones de implementación. Un ejemplo nunca crea una decisión.

## 7. Estados normalizados

**Decisión:** `proposed`, `accepted`, `deprecated`, `superseded`.  
**Implementación:** `planned`, `in_progress`, `partial`, `implemented`, `verified`, `blocked`.  
**Evaluación:** `not_run`, `passed`, `failed`, `waived`, `inconclusive`.

`implemented` requiere código integrado; `verified` exige evidencia reproducible, commit, entorno y pruebas. Una excepción `waived` no equivale a `passed`.

## 8. Pendientes que requieren decisión o implementación

1. Completar contratos JSON Schema versionados y fixtures de runtime.
2. Implementar Native Runtime de referencia y suite ejecutable de conformidad.
3. Implementar migraciones Alembic reales y retirar create_all() del startup de producción.
4. Completar DAG acíclico, orden topológico, lifecycle de misión y plan versionado.
5. Implementar una garantía de idempotencia verificable antes de habilitar efectos externos; el baseline no tiene ledger ni `Idempotency-Key`.
6. Implementar outbox, dispatcher, leases y fencing.
7. Demostrar sandbox y autorización por invocación.
8. Implementar identidad, RBAC/ABAC y aislamiento por tenant.
9. Definir políticas legales de privacidad/retención por mercado y categoría.
10. Obtener benchmarks para fijar SLO, capacidad y costes.
11. Ejecutar restore drills y registrar RPO/RTO observados.
12. Implementar evaluación continua y gates de publicación.
13. Revisión de navegación autenticada del Preview del branch `docs/documentation-integrity-audit` (PR #10), pendiente en aquella auditoría. La autenticación Preview está configurada exclusivamente para `docs/enterprise-completion-review`; no reutilizar su callback en otros branches. El PR #11 tiene un gate independiente de Preview autenticado para `docs/nexus-agent-platform-proposal`, descrito en §10.

## 9. Alcance y limitaciones de esta revisión

Esta auditoría corrige afirmaciones contra el código inspeccionado y armoniza parte de la documentación. No implementa workers, runtime SPI, sandbox, Model Gateway, embeddings, RBAC/ABAC, multi-tenancy, backups ni dashboard operativo. Tampoco constituye certificación de seguridad, privacidad o cumplimiento normativo. Para estado técnico real, consultar [Implementation Status](implementation/IMPLEMENTATION-STATUS.md).
## 10. Propuesta de evolución de capacidades agentic — revisión documental

Se incorporó una propuesta dentro de la documentación vigente, sin crear un roadmap paralelo ni modificar el estado de implementación. Las ampliaciones cubren arquitectura de orquestación durable, motores candidatos, adapters, ejecución/recovery, gobierno de MCP/tools, aprobación ligada a payload, budgets, evaluación, experiencia operativa, requisitos y trazabilidad. La revisión cruzada detectó y corrigió colisiones de IDs, prioridades incoherentes con S01–S12, una taxonomía duplicada del ciclo de vida de integraciones, numeración de sprint engañosa y duplicaciones de trazabilidad.

Decisiones abiertas:
- ADR-009: selección de motor durable, pendiente de benchmark y aprobación.
- ADR-010: modularidad y criterios de extracción, propuesto y pendiente de aprobación.
- ADR-011: contrato de aprobación inmutable, propuesto y pendiente de aprobación.

No se seleccionó ni adoptó Temporal, Restate, Inngest, Hatchet o framework alguno. Se mantiene ADR-008 y la neutralidad tecnológica. No se añadió un sprint; la propuesta se distribuye en S01–S12.

**Evidencia inicial de la propuesta:** el baseline `b2e26d6be3a0c109b09aba10db9d07671ba71344` pasó el workflow [51474687292](https://github.com/m1-p1nch3-r3p0s1t0r10/nexus/actions/runs/51474687292) en sus tres jobs (auditoría documental, pruebas FastAPI y type check/build del portal Next.js); su deployment `dpl_J4xnXwGVewr8JztbZVp2nhwBC1CV` llegó a `READY`. Esta evidencia corresponde exclusivamente a ese SHA y no sustituye los checks del HEAD más reciente del PR. Las correcciones posteriores de documentación y workflow deben validarse contra el HEAD vigente antes de cerrar la revisión. El alias estable solicitado es `https://nexus-git-docs-enterprise-completion-review-my-crew1.vercel.app`; su callback registrado es `https://nexus-git-docs-enterprise-completion-review-my-crew1.vercel.app/api/auth/callback/github`. El alias conserva el hostname y debe verificarse siempre contra el deployment `READY` más reciente del branch `docs/nexus-agent-platform-proposal`; un alias correcto sobre un deployment anterior no demuestra que muestre el último contenido. El workflow [51494581291](https://github.com/m1-p1nch3-r3p0s1t0r10/nexus/actions/runs/51494581291) sincronizó correctamente seis variables exclusivamente al target Preview del branch `docs/nexus-agent-platform-proposal`; no cambió Production ni registró valores secretos. El login OAuth posterior a la reasignación del alias aún requiere prueba funcional; no declarar autenticación verificada. La revisión semántica de los 16 documentos modificados más el registro de control continúa abierta. Las correcciones cruzadas alinean el modelo Task/Execution/Attempt P0, separan autorización por invocación P0 del Tool Gateway centralizado P1, distinguen el registro transaccional de outbox P0 de su dispatcher/entrega durable P1 y enumeran explícitamente los IDs NFR en trazabilidad. No se modificó el lockfile ni se cambiaron valores de secretos o Production. No iniciar implementación ni fusionar por el solo hecho de incorporar estos requisitos.

## 11. Evaluación documental de NeuralSplice para NEXUS

Se inspeccionó el repositorio público [joshuaswarren/neuralsplice](https://github.com/joshuaswarren/neuralsplice), su arquitectura, matriz de compatibilidad, quickstart, benchmarks, contrato OECP-1 y límites de seguridad/operación. La evaluación distingue declaraciones del README, documentación por componente y evidencia experimental; no equivale a una auditoría independiente del código, revisión de seguridad del proveedor ni reproducción de todos sus benchmarks.

Hallazgo: NeuralSplice es un compositor de inferencia, no un orquestador de agentes ni un motor de workflows de NEXUS. Su posible encaje está detrás del Model Gateway mediante un adapter sustituible. La documentación externa distingue motores con smoke/validación Tier 1 de adaptadores experimentales o discovery-only; también advierte que un adapter no implica aceleración. OECP-1 se declara propuesta preliminar para adopción por motores, no estándar adoptado por NEXUS. Neural Conductor se documenta como exclusivo de Apple Neural Engine en el estado revisado.

Cambios documentales integrados en esta rama:
- ADR-012 propuesto para compositor de inferencia opcional, sin adopción de producto.
- Reference Architecture y Model Gateway: frontera, propiedad, routing, seguridad, exactitud, evidencia y retiro.
- Integration & Extensibility: descriptor, protocolo externo opcional y pruebas de conformidad.
- Non-functional Requirements: NFR-SEC-011, NFR-REL-011, NFR-PERF-009, NFR-PORT-010, NFR-QUAL-006 y NFR-OBS-008.
- Product Capability Catalog y Requirement Traceability: capacidad `planned`, asignada a S08; no se añade sprint ni se adelanta implementación.
- Glossary y `MarkdownContent.tsx`: OECP incorporado al glosario y al autoenlace del portal; la auditoría documental confirmó el mapeo.

La propuesta no instala NeuralSplice, no añade dependencias ni código de ejecución, no selecciona proveedor, no habilita tráfico ni cambia el estado de ninguna capacidad implementada. ADR-012 permanece propuesto. Se corrigió una fila de tabla que contenía un salto de línea literal y se normalizó la descripción del PR. Para el HEAD `400f7433f288a5ec1bcc1c753d469663eaf617c6`, NEXUS CI (pruebas FastAPI, type check/build Next.js y auditoría de enlaces, anchors, índice y glosario) terminó en `success`; la sincronización de variables aisladas a Preview también terminó en `success`. La compilación de Next.js conservó la advertencia conocida de dependencias SWC ausentes del lockfile, aunque finalizó correctamente y generó 74 páginas. El deployment Preview quedó `READY` y el alias solicitado fue reasignado a ese deployment. La revisión semántica no se cierra todavía: falta inspección visual del portal y prueba funcional del login OAuth en el Preview autenticado. No fusionar ni iniciar implementación hasta cerrar esos puntos.


## 12. Investigación de tecnologías externas — ampliación documental

Se incorporó [External Technology Research](intelligence/EXTERNAL-TECHNOLOGY-RESEARCH.md) como evaluación preliminar de proyectos para serving de inferencia, memoria, optimización de prompts, evaluación, observabilidad, ejecución durable, salidas estructuradas y guardrails. La propuesta se conecta con Model Gateway, Memory Manager, evaluación, ADRs, glosario e índice.

La revisión inicial de metadata de GitHub confirmó la existencia y actividad reciente de múltiples repositorios candidatos y registró los identificadores SPDX disponibles. Para repositorios cuya metadata devuelve `NOASSERTION` o no se verificó en esta pasada, la licencia queda pendiente de inspección manual en el tag/commit candidato; no se presume permiso de uso. No se ha completado auditoría de código, revisión jurídica, SBOM, threat review exhaustiva ni benchmark.

ADR-013 se añadió como propuesta de evaluación gobernada, sin seleccionar proveedores. Los candidatos permanecen no adoptados; no se añadieron dependencias, código de runtime, infraestructura, secretos ni cambios de Production. El nuevo documento se registra como revisión semántica en curso. El corpus actual suma 87 archivos Markdown y requiere ejecutar nuevamente auditoría documental y build del portal sobre el HEAD final.

**Validación del HEAD 65d474dc20a4d4b79d127cfc87c7911648788f85 (2026-12-24):** NEXUS CI terminó en `success`: pruebas FastAPI, auditoría documental sobre 87 archivos Markdown y build/type check del portal. La sincronización aislada a Preview terminó en `success`; el deployment `dpl_5qjB4Eg8X5T6Po41xHVMh27oDYy3` quedó `READY`. El alias solicitado `nexus-git-docs-enterprise-completion-review-my-crew1.vercel.app` se reasignó y verificó contra ese deployment. La inspección HTTP sin sesión de la ruta de investigación devolvió la pantalla de login GitHub (HTTP 200), por lo que confirma el gate de autenticación, pero no el acceso autenticado al contenido. La prueba funcional de OAuth con una cuenta autorizada y la inspección visual autenticada siguen pendientes. No se modificó Production ni se fusionó el PR.


## 13. Verificación del Preview autenticado y HEAD final — 2026-12-24

El usuario confirmó visualmente el acceso GitHub OAuth y la renderización de la portada, del documento Model Gateway and Memory y de la investigación External Technology Research en el Preview del branch `docs/nexus-agent-platform-proposal`. La inspección visual cubre navegación y renderizado en móvil; no equivale a una prueba de penetración ni certifica el flujo OAuth fuera del entorno observado.

Para el HEAD `281a5550d9b379876a91af8735fd514cc701300c`, el workflow NEXUS CI terminó en `success` y el workflow de sincronización aislada a Vercel Preview terminó en `success`. El deployment `dpl_GyhSKoHabFEk8jpq1V3tJCTRa3AT` está `READY`; el alias `nexus-git-docs-enterprise-completion-review-my-crew1.vercel.app` se verificó apuntando a ese deployment. No se modificó Production ni se fusionó el PR.

La revisión semántica del corpus permanece abierta: el registro central conserva 19 documentos en revisión semántica en curso. La investigación externa es una propuesta preliminar y no una auditoría de código/licencias completa ni evidencia de benchmarks. La redundancia visual del título H1 observada en páginas documentales queda registrada como incidencia de presentación por evaluar; no se cambió el renderer en esta revisión. El PR #11 continúa Draft y no autoriza implementación.


## 14. Segunda pasada de investigación externa — 2026-12-24

Se amplió `intelligence/EXTERNAL-TECHNOLOGY-RESEARCH.md` con una matriz de releases observados, hallazgos de compatibilidad/seguridad y un esquema mínimo de evidencia por candidato. Se corrigió la clasificación de BAML: se describe como herramienta de funciones tipadas/salidas estructuradas y se agrupa conceptualmente con Instructor y Outlines, no como optimizador de prompts.

Hallazgos incorporados: vLLM v0.35.0 requiere revisión de un issue de comportamiento reportado para Inkling2/short-conv y verificación del primer release que contenga el fix; SGLang v1.0.x exige una matriz de compatibilidad explícita y manejo de migración mayor; Graphiti v1.0.1 introduce group_id/group_ids obligatorios y cambios de API, por lo que se requieren pruebas negativas de aislamiento; Promptfoo 0.128.0 introduce breaking changes de dependencias opt-in y requiere fijar Node/lockfile; Langfuse v4.105.0 es el release visible al 24 de diciembre y no constituye evidencia de ventaja para NEXUS.

Los releases son observaciones de referencia, no pins aprobados. La investigación todavía no aporta SHA completos de todos los tags, SBOM, revisión exhaustiva de advisories, matriz de compatibilidad propia ni benchmarks ejecutados. Por ello, la Etapa A/B sigue abierta. Las fuentes primarias consultadas incluyen páginas oficiales de releases de [vLLM](https://github.com/vllm-project/vllm/releases), [SGLang](https://github.com/sgl-project/sglang/releases), [Graphiti](https://github.com/getzep/graphiti/releases), [DSPy](https://github.com/stanfordnlp/dspy/releases), [Promptfoo](https://github.com/promptfoo/promptfoo/releases) y [Langfuse](https://github.com/langfuse/langfuse/releases). No se añadió dependencia ni código de runtime.


## 15. Matriz individual de 24 repositorios y estado de validación — 2026-12-24

Se incorporó al documento [External Technology Research](intelligence/EXTERNAL-TECHNOLOGY-RESEARCH.md) una evaluación individual de los 24 candidatos: valor técnico esperado, encaje con contratos NEXUS, decisión preliminar, prioridad, coste estimado, bloqueadores y pruebas de aceptación. La clasificación es triage arquitectónico, no un score ni una aprobación de dependencia.

Resultado de la priorización: benchmark pareado de vLLM/SGLang; comparación de memoria Mem0/Graphiti contra PostgreSQL + Qdrant; optimización offline DSPy/GEPA; Promptfoo para regresión/red teaming; OpenTelemetry como estándar transversal. LiteLLM, Cognee, motores durables, structured output y observabilidad LLM quedan sujetos a gates específicos. Letta/Haystack se limitan a patrones; no se propone duplicar Agent Manager, Task Manager, Kernel o Execution Plane.

Se añadieron gates eliminatorios legal/supply-chain, seguridad, arquitectura, operación, rendimiento/calidad y salida. Los campos no verificados permanecen unknown; no se fabrican SHA, SBOM, licencias por tag, advisories ni benchmarks. La Etapa A sigue abierta.

**Validación del HEAD 54a3d89f753596f739eb600e56cb9c07c5dc4672:** NEXUS CI finalizó success en auditoría documental, build/type check Next.js y pruebas FastAPI. El workflow de sincronización aislada a Preview también finalizó success. El deployment dpl_H2Di1R3KBggmP2RUEKRtJkSkakD4 quedó READY; el alias nexus-git-docs-enterprise-completion-review-my-crew1.vercel.app fue reasignado y verificado contra ese deployment. La autenticación GitHub y renderizado visual del Preview fueron confirmados previamente por el usuario; la reasignación del alias no se presenta como una nueva prueba de login.

El PR #11 continúa Draft. No se fusionó, no se modificó Production y no se inició implementación. La revisión semántica del corpus sigue abierta; la matriz individual no equivale a cierre documental.


Se añadió una restricción de plataforma para serving local: vLLM requiere Linux/WSL y el artefacto SGLang v1.0.1 declara una combinación específica PyTorch/CUDA. Se corrigió el enlace canónico del candidato Hindsight para que coincida con el catálogo. Estas precisiones no constituyen una validación de hardware ni una adopción.


## 16. Reconciliación del registro y estado operativo — 2026-12-24

Se detectó y corrigió un separador de línea literal en la tabla del Document Control Register que había unido las filas de Model Gateway and Memory y External Technology Research. Tras corregirlo, el registro contiene 87 filas verificables: 61 revisiones focalizadas cerradas, 20 revisiones semánticas en curso y 6 referencias históricas. Se actualizó la fecha de inventario a 2026-12-24. Esta corrección mejora la legibilidad y exactitud del registro; no cambia los estados de revisión ni cierra documentos.

**Última validación operativa antes de esta reconciliación documental:** HEAD `a0d4f8d632831e2526235eec87999712daa5a4bc`; NEXUS CI run [51682095621](https://github.com/m1-p1nch3-r3p0s1t0r10/nexus/actions/runs/51682095621) SUCCESS en los tres jobs; sincronización aislada Preview run [51682095599](https://github.com/m1-p1nch3-r3p0s1t0r10/nexus/actions/runs/51682095599) SUCCESS; deployment `dpl_7fSBJGmNwshz1chXKj21vFpsY5RY` READY. El alias `nexus-git-docs-enterprise-completion-review-my-crew1.vercel.app` fue reasignado y leído de vuelta apuntando a ese deployment. La URL técnica es `https://nexus-2mr0uy60j-my-crew1.vercel.app`.

La actualización de este registro, esta revisión y el changelog genera un nuevo commit documental. Los checks deben repetirse sobre el nuevo HEAD antes de considerar validado el contenido actualizado. El PR #11 permanece Draft; no se fusionó, no se modificó Production y no se inició implementación. La revisión semántica permanece abierta y la Etapa A de los 24 repositorios sigue sin completar evidencia de tags/SHA, licencias, SBOM, advisories, matrices de runtime y benchmarks propios.


## 17. Revalidación posterior a correcciones de integridad y glosario — 2026-12-24

El HEAD `8046becb1ccb161d2f2bb8022936ea7e9a513cb6` pasó NEXUS CI run [51683006866](https://github.com/m1-p1nch3-r3p0s1t0r10/nexus/actions/runs/51683006866): FastAPI platform tests, Documentation integrity audit y Next.js documentation portal (type check y production build), todos en `success`. La auditoría cubrió 87 archivos Markdown; 46 de 47 URLs externas fueron accesibles y una quedó inconclusa por HTTP 429 en la documentación oficial de vLLM, sin tratarla como enlace roto. La sincronización aislada Preview run [51683006890](https://github.com/m1-p1nch3-r3p0s1t0r10/nexus/actions/runs/51683006890) terminó en `success`.

La auditoría detectó inicialmente que TOCTOU y SSRF estaban definidos en el glosario pero no configurados en el autoenlace de `MarkdownContent.tsx`. Se añadieron ambos términos al renderer y la auditoría posterior pasó. El deployment `dpl_7LvJF6aMPeCVNV9bWioD3jwPCEg7` quedó `READY`; el alias estable `nexus-git-docs-enterprise-completion-review-my-crew1.vercel.app` se reasignó y verificó contra él. La autenticación GitHub y navegación autenticada no se consideran reconfirmadas tras esta reasignación; requieren comprobación funcional del usuario.

Vercel reportó una advertencia no bloqueante de dependencias SWC ausentes en el lockfile, aunque compiló y generó las 75 páginas estáticas. Se conserva como observación de reproducibilidad para revisión posterior; no se modificaron dependencias ni lockfiles. La redundancia visual H1 registrada previamente permanece pendiente de evaluación. El PR #11 continúa Draft; no se fusionó, no se modificó Production y no se inició implementación.

Esta sección documenta la validación del HEAD indicado. Cualquier commit posterior vuelve a requerir CI y Preview propios antes de considerar validado el nuevo HEAD.


## 18. Revisión de aislamiento de workflow Preview y reconciliación del índice — 2026-12-24

La revisión del workflow `.github/workflows/vercel-preview-env-sync.yml` detectó que la condición del job aceptaba cualquier `workflow_dispatch`, aunque el flujo de Pull Request estaba limitado al branch de NEXUS. Se endureció el gate: una ejecución manual solo continúa cuando `github.ref` es exactamente `refs/heads/docs/nexus-agent-platform-proposal`; el evento Pull Request requiere el mismo branch de origen. El workflow conserva secretos dedicados de Preview, fija el destino a target `preview` y `gitBranch=docs/nexus-agent-platform-proposal`, y no escribe Production. Se añadió una aserción estática a `scripts/audit_docs.py` para impedir regresiones en los guards de `workflow_dispatch` y `pull_request`, así como en el destino Preview. Esta aserción verifica el contenido del workflow, pero no equivale a ejecutar un dispatch negativo/positivo en GitHub; esa prueba operativa permanece pendiente.

Se actualizó el índice para incluir ADR-013, que ya existe en `architecture/ADRS.md` y permanece propuesto. Se corrigió la fecha y el alcance del encabezado de esta auditoría para distinguir la inspección histórica del backend en `main` de las validaciones operativas del PR. La matriz de trazabilidad conserva `34130347...` como baseline de código inspeccionado; no se presenta como HEAD actual. El registro conserva 87 filas (62 focalizadas, 19 semánticas en curso y 6 históricas), sin elevar estados por esta revisión parcial.

El HEAD previo `e30af451b7f036b0bd682289637c74c5aec2b561` pasó NEXUS CI y sincronización Preview; deployment `dpl_9x7qcr3ECYWsQWCmQNJN8qPHN2PB` quedó READY y el alias estable fue verificado contra él. Este nuevo cambio documental/de workflow crea un nuevo HEAD y debe validarse nuevamente. PR #11 sigue Draft; no merge, no cambios Production y no implementación.


## 19. Reconciliación de gates P0 entre producto, roadmap y trazabilidad — 2026-12-24

La revisión cruzada detectó que algunos requisitos P0 de autorización, denegación por defecto y aislamiento aparecían asignados solo a S09 en la matriz, aunque el backlog ya exigía identidad, autorización y aislamiento antes de exposición remota. Se armonizaron Roadmap y S01 para declarar identidad de servicio, autorización server-side deny-by-default, límites de tenant, auditoría mínima y cuotas base como gates previos a exposición. S09 conserva la integración centralizada de Tool Registry/Gateway, schemas/riesgo y approvals; ninguna tool con efectos externos se habilita antes de ese enforcement.

Se amplió Requirement Traceability para incluir FR-EXE-001–004, FR-TSK-007 y separar FR-TOL-001/002 de FR-TOL-003. FR-GOV-002 se asigna a S01/S09 y FR-GOV-003 a S01/S08/S09. Los estados permanecen `planned` donde no hay evidencia de implementación; no se modificó código de runtime. Esta reconciliación no cierra los documentos ni cambia el orden de los doce sprints.


## 20. Primera captura de evidencia versionada para candidatos P0 — 2026-12-24

Se verificaron tags/releases publicados, commit SHA del tag, fecha de publicación y Git blob SHA-1 del LICENSE raíz para vLLM v0.35.0, SGLang v1.0.1, Mem0 Python SDK v2.2.1, Graphiti v1.0.1, DSPy 3.5.1, Promptfoo 0.128.0 y OpenTelemetry Specification v1.64.0. Los textos LICENSE inspeccionados corresponden a Apache-2.0 para vLLM/SGLang/Mem0/Graphiti/OpenTelemetry y MIT para DSPy/Promptfoo. La búsqueda del árbol de tags no identificó NOTICE raíz salvo un NOTICE anidado en la integración Mem0 Strands; tampoco verificó un SBOM de release con digest. Se documentan los detalles y límites en §16 de External Technology Research.

Hallazgo específico: vLLM issue #74329 permanece abierto y reporta hazard de prefix cache same-step en v0.35.0 para Inkling2 short-conv; fix commit 974bded89... existe en main, pero el issue indica que aún no estaba en release publicado. Bloquea únicamente ese caso de uso/configuración del tag, no todos los usos de vLLM.

La evidencia no cierra Etapa A: advisories, dependencias transitivas, assets/modelos, SBOM firmado, runtime matrix, egress, estrategia de salida y reviewer permanecen pendientes/unknown. Los tags no se convierten en pins aprobados ni en adopciones.


## 21. Cribado preliminar de advisories para candidatos P0 — 2026-12-24

Se revisaron advisories públicos seleccionados para los siete candidatos P0 y sus políticas de seguridad. Se identificaron vulnerabilidades corregidas antes del tag evaluado (vLLM 0.35.0, Graphiti >0.28.2, DSPy 3.5.1, Mem0 2.2.1), pero también incertidumbres que impiden una aprobación automática: SGLang mantiene advisories críticos con rangos sin versión corregida declarada y un CVE de dumper con rango desconocido; Graphiti declara en [SECURITY.md del tag v1.0.1](https://github.com/getzep/graphiti/blob/v1.0.1/SECURITY.md) que 1.x recibe todos los fixes, pero sus servidores de referencia no tienen authz ni aislamiento; Mem0 tiene reportes GHAD no revisados que afectan OpenMemory/API y requieren delimitar componentes; Promptfoo ejecuta código de configuración sin sandbox y necesita aislamiento estricto en CI. El detalle, links y decisiones están en §16.3 de External Technology Research.

El cribado es parcial, no un cierre de advisories. `advisory_reviewed_at` se registra como screening preliminar 2026-12-24; no hay security clearance, no se adoptan dependencias y se mantienen pendientes las pruebas de código/versiones.


## 22. Reconciliación de instrucciones OAuth Preview heredadas — 2026-12-24

La revisión semántica detectó que `governance/DEPLOYMENT-AUTOMATION.md` seguía describiendo `docs/enterprise-completion-review` como branch y callback Preview, aunque el workflow vigente y `operations/PREVIEW-OAUTH-SETUP.md` están limitados a `docs/nexus-agent-platform-proposal`. La guía se corrigió para reflejar el guard de `workflow_dispatch`, la validación del branch de origen en Pull Requests, el target exclusivo `preview`, el `gitBranch` autorizado y el alias estable como `AUTH_URL`. La evidencia histórica del branch anterior queda explícitamente separada de la configuración actual.

El hallazgo demuestra que la revisión focalizada anterior de esta guía no era suficiente para cerrar su coherencia temporal. Su estado se reabrió como `Revisión semántica en curso`; el registro queda en **61 revisiones focalizadas cerradas, 20 en revisión semántica y 6 históricos**. La corrección documental requiere nueva auditoría CI y build del portal en el nuevo HEAD. No se cambió ninguna variable, secreto, OAuth App, deployment ni entorno Vercel. La prueba de login del alias actual sigue pendiente de confirmación funcional del usuario.


## 23. Reconciliación de riesgos OAuth residuales — 2026-12-24

Una segunda lectura de la tabla de riesgos detectó que las filas P2 todavía describían la configuración del branch antiguo como si fuera la vigente y afirmaban que no existía validación visual para PR #11. Ambas formulaciones eran inconsistentes con el historial posterior del mismo documento y con `DEPLOYMENT-AUTOMATION.md`, `PREVIEW-OAUTH-SETUP.md` y el workflow. Se actualizaron para distinguir el flujo histórico de PR #10, la configuración actualmente delimitada a `docs/nexus-agent-platform-proposal` y la prueba funcional que sí se confirmó previamente, pero que debe repetirse tras la reasignación más reciente del alias.

La corrección no afirma que el login actual esté probado. La sincronización Preview del HEAD `2c4451327e832eb8a431d2a0f5c44cf02e8efc4a` terminó correctamente; NEXUS CI run `51686023621` sigue en curso con auditoría documental y pruebas FastAPI aprobadas, y build Next.js en progreso. Deployment Vercel `dpl_6CRujX28dSxRzRWCj29X92hZeVeJ` permanece BUILDING. El alias estable continúa apuntando al deployment READY anterior `dpl_6qFX7B4TtynFBqbed7a1ojRGWAUi`; no se reasigna hasta que el nuevo deployment esté READY y CI termine satisfactoriamente.


## 24. Validación del HEAD 966039c2 y actualización del alias Preview — 2026-12-24

El HEAD `966039c2ac42bdadab5cd200c29f128a449c8d14` de `docs/nexus-agent-platform-proposal` completó NEXUS CI run [51686183030](https://github.com/m1-p1nch3-r3p0s1t0r10/nexus/actions/runs/51686183030) con los tres jobs en `success`: pruebas FastAPI, type check/build de Next.js y auditoría de integridad documental. La sincronización aislada de variables Preview run [51686183164](https://github.com/m1-p1nch3-r3p0s1t0r10/nexus/actions/runs/51686183164) también terminó en `success`.

El deployment Vercel `dpl_683anCFJsBdvTApRzuNSr8YevQHP`, asociado exactamente a ese SHA y branch, llegó a `READY`. Después de comprobar CI y deployment, el alias estable `nexus-git-docs-enterprise-completion-review-my-crew1.vercel.app` fue reasignado a ese deployment y la consulta posterior confirmó la asociación. El deployment anterior dejó de ser el destino del alias. Esta operación afectó únicamente al alias Preview; no se modificó Production ni se fusionó PR #11.

La autenticación GitHub OAuth y la navegación protegida después de esta última reasignación siguen pendientes de confirmación funcional del usuario. Los checks automáticos no prueban el login interactivo. PR #11 permanece Draft; la revisión semántica del corpus y la Etapa A/B de evaluación externa continúan abiertas. No iniciar implementación ni declarar documentación completa por esta validación.


## 25. Reconciliación de release de Langfuse — 2026-12-24

La revisión semántica de `intelligence/EXTERNAL-TECHNOLOGY-RESEARCH.md` detectó que la fila de Langfuse identificaba `v4.104.0` como release observado, pero describía cambios publicados en `v4.105.0` el 24 de diciembre. Se corrigió la fila para identificar `v4.105.0` como la referencia observada al corte de esta revisión y se conservó la advertencia de que un release incremental no demuestra una ventaja para NEXUS. La ficha sigue siendo investigación preliminar: no es pin aprobado, adopción ni validación de compatibilidad. Los gates de Etapa A/B permanecen abiertos.


## 26. Reconciliación de trazabilidad de autorización y Tool Gateway — 2026-12-24

La revisión cruzada de `PRODUCT-REQUIREMENTS.md`, `PRODUCT-CAPABILITY-CATALOG.md`, `REQUIREMENT-TRACEABILITY.md`, `ROADMAP.md` y `SPRINT-BACKLOG.md` confirmó que la autorización server-side por invocación es un control P0 de S01 (`FR-TOL-003`, `FR-POL-001`, `CAP-009`), mientras que la integración del enforcement centralizado en Tool Gateway es una entrega P1 de S09 (`FR-TOL-007`). La matriz de trazabilidad agrupaba FR-TOL-007 con approvals, lo que ocultaba esta separación de dependencias y podía interpretarse como si el gateway completo fuera un control P0 o como si S09 pudiera posponerse sin condición.

Se separaron las filas de approvals y Tool Gateway, y se documentó explícitamente la secuencia: autorización base P0 primero; enforcement integrado de tools/MCP en S09 después; ninguna herramienta con efectos externos antes de ambos controles. Los requisitos permanecen `planned`; no se ha demostrado implementación ni cierre de sprint. La revisión semántica de arquitectura, contratos y criterios de aceptación continúa abierta.

El HEAD `090a76899a3966dda5a2c336a7ac204a6dbb656a` completó NEXUS CI (auditoría documental, portal Next.js y pruebas FastAPI) y sincronización Preview con `success`; el deployment `dpl_DAiNvFgqPn4CJup39Ce5FBgaEXJb` llegó a `READY`. El alias Preview estable `nexus-git-docs-enterprise-completion-review-my-crew1.vercel.app` se reasignó y verificó contra ese deployment. Esto solo valida el HEAD anterior; los commits documentales de esta sección deberán pasar sus propios checks. No se modificó Production, no se cambió OAuth ni secretos, y PR #11 permanece Draft.


## 27. Reconciliación de prioridades P0 y secuencia de ejecución — 2026-12-24

La revisión cruzada de `PRODUCT-REQUIREMENTS.md`, `PRODUCT-CAPABILITY-CATALOG.md`, `REQUIREMENT-TRACEABILITY.md`, `ROADMAP.md`, `SPRINT-BACKLOG.md` y `REFERENCE-ARCHITECTURE.md` detectó que FR-EXE-001–004 se agrupaban como una sola entrega S06/S08 pese a cubrir snapshots de Execution, provenance de inferencia, budgets y eventos. La clasificación P0 podía interpretarse erróneamente como ejecución activa desde S01 o, en sentido contrario, como permiso para aplazar controles hasta después de habilitar workers.

Se desglosó la trazabilidad por requisito y se aclaró que P0 es un gate obligatorio previo a habilitar la capacidad, no una promesa de entrega íntegra en S01. S06 entrega primero el modelo canónico y snapshots sin workers; S08 aporta provenance y enforcement de budgets de inferencia; S06/S07 distinguen eventos de ciclo de vida de la entrega durable outbox/dispatcher. Los workers y sandbox permanecen P1 y bloqueados por los controles P0 aplicables. Los requisitos continúan `planned`; no se acredita implementación ni aprobación de arquitectura.

Esta corrección es documental. No cambia prioridades aprobadas, no inicia ejecución, no altera Production, OAuth ni secretos. Los cambios deben superar CI y Preview en su propio HEAD; PR #11 permanece Draft.


## 28. Reconciliación de máquinas de estado de ejecución — 2026-12-24

La revisión cruzada de `execution/EXECUTION-PLANE.md` y `agents/AGENT-RUNTIME-CONTRACTS.md` detectó que la máquina descrita como `Execution` incluía estados operativos de claim/start/run que pertenecen al `ExecutionAttempt`, mientras que el contrato de runtime exponía `unknown` sin una traducción normativa a estado canónico. Tampoco quedaban explicitados los estados del recurso `RuntimeInstance` ni la naturaleza ortogonal de Lease/fencing. Esta ambigüedad podía provocar que retries técnicos se confundieran con nuevas Executions, que un `succeeded` del runtime se aceptara sin validación o que un resultado incierto se reintentara antes de reconciliar.

Se separaron las máquinas de estado del agregado `Execution`, del historial append-only `ExecutionAttempt`, del recurso efímero `RuntimeInstance` y del lease/fencing. La comparación con `architecture/DOMAIN-MODEL.md` reveló que su estado previo `Execution attempt` usaba una taxonomía incompatible (`created`, `queued`, `reconciliation_required`) y omitía el agregado Execution y RuntimeInstance. Se armonizó el modelo de dominio con los estados y responsabilidades de los contratos de Execution Plane y Agent Runtime. Se definió el mapeo de resultados del runtime, el uso de `OUTCOME_UNKNOWN`, la condición de validación antes de aceptar éxito y la diferencia entre retry técnico (nuevo Attempt) y replanificación (nueva Execution). Task permanece bajo autoridad exclusiva del Kernel; el modelo de dominio lista sus estados de negocio, mientras las transiciones deben formalizarse en contratos del Kernel y no inferirse del runtime.

La corrección es documental y mantiene los requisitos como `planned`; no demuestra schemas ejecutables, migraciones, workers, scheduler, runtime, sandbox ni reconciliación implementados. El registro de control devuelve `architecture/DOMAIN-MODEL.md`, `execution/EXECUTION-PLANE.md` y `agents/AGENT-RUNTIME-CONTRACTS.md` a revisión semántica en curso para una nueva lectura integral. No se modifica prioridad, sprint, Production, OAuth ni secretos. PR #11 continúa Draft y los cambios deben superar CI/Preview en el nuevo HEAD.


## 29. Reconciliación de snapshots y presupuestos concurrentes — 2026-12-24

La lectura cruzada de `EXECUTION-PLANE.md`, `DOMAIN-MODEL.md`, `AGENT-RUNTIME-CONTRACTS.md`, `MODEL-GATEWAY-AND-MEMORY.md`, `SPRINT-BACKLOG.md` y `REQUIREMENT-TRACEABILITY.md` confirmó que los contratos ya distinguían Execution, Attempt, RuntimeInstance y Lease, pero no formalizaban suficientemente la consistencia de la captura de snapshots ni el protocolo atómico de reservas presupuestarias. La expresión "comprobar y reservar" no definía cómo impedir que solicitudes concurrentes comprometieran el mismo saldo; tampoco se precisaba cómo tratar reservas vencidas con efectos externos inciertos.

Se ampliaron Execution Plane y Model Gateway para especificar referencias/digests inmutables, canonicalización versionada, captura consistente, persistencia atómica, separación de secretos y creación de nueva Execution ante cambios semánticos. Se añadieron estados y claves idempotentes de reserva, ledger append-only, consumo, conciliación, liberación compensatoria, manejo de cargos tardíos y pruebas de concurrencia/timeout. Se corrigió además una frase ambigua que podía sugerir una Execution nueva por cada Attempt.

Los requisitos FR-EXE-001/003 y FR-COST-001 permanecen `planned`; los cambios no demuestran snapshots, ledger, reservas, transacciones serializables ni enforcement implementados. La auditoría semántica de los contratos continúa abierta para validar ownership tenant, transición de Task, eventos/outbox, cancelación y consistencia entre versiones de policy. No se inicia implementación ni se cambia el alcance de sprints. PR #11 permanece Draft; no se modifica Production, OAuth ni secretos.


## 30. Contrato transaccional de eventos y recuperación Outbox — 2026-12-24

La revisión cruzada de `API-AND-EVENT-CONTRACTS.md`, `EXECUTION-PLANE.md`, `AGENT-RUNTIME-CONTRACTS.md` y `IMPLEMENTATION-STATUS.md` detectó que el contrato declaraba atomicidad evento/outbox y entrega at-least-once sin especificar el modelo operativo suficiente para demostrar esas garantías. Faltaban estados de mensaje, claim/lease/fencing, ack ambiguo, orden por agregado, Inbox del consumidor, dead-letter/redrive, retención y recuperación. También era necesario separar eventos de observación del runtime, DomainEvents confirmados y mensajes Outbox.

Se amplió el contrato API/Event con el ciclo transaccional, esquema mínimo, estados, orden, deduplicación, reintentos, poison messages, recuperación, aislamiento tenant y pruebas negativas/de fallo. Execution Plane especifica la transacción del Kernel y el dispatcher; Agent Runtime define secuencia por Attempt y aclara que el stream del runtime no muta el estado canónico por sí mismo. Se reabrió la revisión semántica de API/Event Contracts en el Document Control Register.

La evidencia de baseline sigue siendo distinta del objetivo: `IMPLEMENTATION-STATUS.md` registra DomainEvent relacional en comandos seleccionados, pero no Outbox, dispatcher, cola de publicación ni consumidores. La matriz mantiene FR-GOV-001 y API/event contracts como `partial`; no se declara entrega durable ni garantía exactly-once. Esta reconciliación no implementa componentes ni cambia sprints. PR #11 permanece Draft; sin merge, cambios en Production, OAuth o secretos.


## 31. Cancelación, aislamiento tenant y consistencia temporal de policy — 2026-12-24

La auditoría cruzada de Execution Plane, Agent Runtime, Domain Model, Security and Policies, Threat Model, Requirement Traceability y Implementation Status identificó tres contratos insuficientemente cerrados. Primero, cancelación no distinguía la aceptación de la solicitud de la terminación real del runtime ni resolvía la carrera cancel/complete y los efectos externos ya aceptados. Segundo, el aislamiento tenant estaba expresado como principio, pero faltaban invariantes verificables para FK compuestas, stores secundarios, caches, jobs, outbox/redrive y restauración. Tercero, la policy fijada en un snapshot podía confundirse con autorización permanente, sin una regla explícita de reautorización al momento de cada efecto ni semántica de revocación/cache.

Se ampliaron Execution Plane con un protocolo idempotente de cancelación, fencing, deadline, revocación, resultados tardíos y reconciliación; Security and Policies con ownership server-side, integridad tenant y policy versions inmutables; Threat Model con escenarios y evidencia; Domain Model con constraints tenant y consistencia temporal; Traceability con criterios de aceptación adicionales. No se creó un requisito nuevo ni se modificaron prioridades o sprints.

Implementation Status sigue indicando que el baseline no demuestra autenticación/autorización del API, aislamiento tenant/RLS, cancelación runtime, workers, leases, fencing ni policy engine. Por ello FR-GOV-006, FR-GOV-002/FR-POL-001 y los requisitos de ejecución permanecen `planned`; los contratos añadidos son especificación objetivo, no evidencia de implementación. La revisión semántica continúa abierta y el PR #11 permanece Draft. No se toca main, Production, OAuth ni secretos.


## 32. Recuperación integral y consistencia entre stores — 2026-12-24

La revisión de Reliability and Recovery, Disaster Recovery and Business Continuity, Execution Plane, Agent Runtime Contracts, Domain Model, Implementation Status y la trazabilidad encontró una contradicción de modelo: Reliability describía Execution como intento individual, mientras el modelo canónico define Execution como agregado durable y ExecutionAttempt como unidad técnica de retry. Se corrigió la taxonomía.

La revisión también detectó que el procedimiento de disaster recovery enumeraba componentes, pero no definía un protocolo suficientemente determinista para un punto de recuperación común, WAL/PITR, artefactos versionados, Redis/leases, reconstrucción de Qdrant, Outbox/Inbox y efectos externos inciertos. Se ampliaron ambos documentos con manifiesto de recuperación, restauración aislada, invalidación de fencing antiguo, rebuild de stores derivados, aplicación de tombstones/revocaciones posteriores al backup y gates explícitos de reanudación. Se aclaró que restaurar un backup no puede resucitar grants revocados, Tasks canceladas ni Attempts terminales.

El baseline sigue sin demostrar backups automatizados, WAL/PITR, versionado coordinado de artefactos, reconstrucción/reconciliación operativa ni restore drills. FR-OPS/FR-OBS y NFR operativos permanecen parciales/planeados según la evidencia existente; no se declara continuidad probada. El registro devuelve ambos documentos a revisión semántica. Sin cambios de implementación, prioridad o sprint; PR #11 continúa Draft.


## 33. Migraciones, compatibilidad de esquema y rollback — 2026-12-25

La auditoría de `DEPLOYMENT.md`, `TECHNICAL-STACK.md`, `SPRINT-BACKLOG.md`, `IMPLEMENTATION-STATUS.md`, `docker-compose.yml` y `Makefile` confirma que el baseline usa SQLAlchemy `create_all()` en el startup de API y no contiene configuración/revisiones Alembic ni un servicio migrator en Compose, aunque pyproject.toml y requirements.txt sí declaran la dependencia Alembic. La guía de despliegue decía “migraciones compatibles” como requisito, pero no definía cómo versionarlas, serializarlas, probarlas ni recuperarse de una aplicación parcial.

Se incorporó un contrato objetivo de migraciones: runner separado single-writer, historial de revisión, lock, expand/contract, backfill por lotes reanudable, compatibilidad explícita entre versiones de aplicación y esquema, bloqueo ante drift, pruebas desde DB vacía y upgrade desde versión previa, y rollback de aplicación condicionado a compatibilidad. Se aclaró que downgrade no es universalmente seguro y que los cambios destructivos requieren forward-fix o restore/PITR coordinado. Alembic está declarado como dependencia; su uso oficial sigue pendiente de aprobación/configuración y no hay migraciones operativas.

Se alineó S01 y su gate de aceptación sin crear sprint ni cambiar prioridad. El baseline permanece sin migraciones versionadas, runner, estrategia de rollback ni pruebas de compatibilidad; no se elevó el estado de implementación. La revisión semántica se reabre para Deployment, Technical Stack y Sprint Backlog. PR #11 sigue Draft; no hubo cambios de código, main, Production, OAuth o secretos.


## 34. Contratos HTTP: versionado, compatibilidad y semántica operativa — 2026-12-25

La auditoría cruzada de API-AND-EVENT-CONTRACTS.md, API-STANDARDS.md, el inventario observado implementation/API-CONTRACTS.md, invariantes y código identificó que la guía existente fijaba principios generales, pero no cerraba decisiones necesarias para construir clientes interoperables: clasificación de cambios incompatibles, política de deprecación, semántica de cursor, concurrencia HTTP, diferencia entre omitido/null, alcance/retención de Idempotency-Key, errores 412/413/415, rate-limit/retry, correlación y privacidad de telemetría.

Se amplió el contrato normativo con esas reglas, gate por endpoint, OpenAPI diff en CI, pruebas provider/consumer, cursor ligado a ámbito y filtros, comandos y concurrencia optimista, reserva atómica y replay de idempotencia, códigos de error y headers, backoff seguro, trazabilidad y pruebas de seguridad. Los valores de límites y ventanas de soporte deben aprobarse y publicarse por endpoint/plan; no se inventaron umbrales globales.

Se alineó API-STANDARDS como resumen y fuente de navegación al contrato ampliado, y se reabrió su revisión semántica. El inventario del baseline permanece separado y se reabre para reconciliar sus rutas con OpenAPI/código vigente antes de cerrar. Ningún requisito se marca implementado por haber añadido la especificación.

**Corrección de precisión heredada:** la inspección directa de pyproject.toml y requirements.txt confirma que Alembic sí está declarado como dependencia (>=1.13,<2.0). La brecha real es ausencia de configuración, revisiones, runner y uso operativo; el startup sigue ejecutando create_all(). Se corrigieron las afirmaciones inexactas en Deployment y Technical Stack. La dependencia declarada no prueba migraciones configuradas ni habilita promoción del backend.

PR #11 continúa Draft; cambio documental solamente, sin implementación, merge, cambios en main, Production, OAuth o secretos.


## 35. Auditoría de identidad, delegación y contexto multi-tenant — 2026-12-25

La revisión de AUTHENTICATION.md, SECURITY-AND-POLICIES.md, THREAT-MODEL.md, DOMAIN-MODEL.md, contratos API/Event, backlog y trazabilidad confirma una distinción crítica: GitHub OAuth autentica el portal documental mediante allowlist, pero no autentica ni autoriza el API FastAPI. El baseline no demuestra OIDC/API auth, RBAC/ABAC, memberships, service principals, tenant middleware, policy engine ni revocación efectiva.

Se ampliaron los contratos para distinguir principal humano, service principal, agent principal y delegated principal; fijar issuer+subject, audience por servicio, lifecycle de memberships/credentials, contexto server-side, delegación por intersección de permisos, revalidación en consumidores asíncronos y revocación temporal. El threat model ahora cubre issuer collision, audience confusion, context spoofing, stale authorization, credential replay y break-glass abuse. El backlog detalla el gate P0 de S01 y la matriz de trazabilidad registra FR-IAM-001–006 como planned.

La reconciliación documental incorporó FR-IAM-001–006 en Product Requirements y Requirement Traceability, amplió el Capability Catalog y Domain Model, y añadió IAM/IdP al glosario con autoenlaces del portal. La revisión semántica permanece abierta: falta verificar consistencia integral con los contratos API/Event y el inventario de implementación, además de CI del HEAD final y Preview del contenido actualizado. No se autoriza implementación ni exposición remota. La especificación añadida no constituye evidencia de controles implementados.


## 36. Auditoría de Memory OS, aislamiento y borrado de datos derivados — 2026-12-25

La inspección de MEMORY-ARCHITECTURE.md, DATA-GOVERNANCE-AND-PRIVACY.md, MODEL-GATEWAY-AND-MEMORY.md e IMPLEMENTATION-STATUS.md confirma que el baseline conserva memorias relacionales y búsqueda textual. Qdrant y Redis están declarados en Compose, pero no hay evidencia de embeddings/retrieval vectorial ni cache de memoria funcional. La documentación ya exigía clasificación, provenance y borrado, pero no cerraba completamente los protocolos de consistencia y seguridad para índices derivados.

Se ampliaron contratos para separar memoria canónica de índices reconstruibles; definir scopes explícitos y autorización antes de retrieval y justo antes de prompt assembly; heredar ACL/clasificación/retención a chunks y embeddings; exigir cache keys con tenant/scope/ACL/policy/source version; y coordinar borrado con tombstone deny-first, retries/checkpoints, evidencia por store y ledger de borrados durante restore/reindex. El threat model incluye ACL bypass, retrieval TOCTOU, cache leakage, embedding leakage, stale index, deletion incompleta, backup resurrection y provenance break. S05 recibe criterios de aceptación y FR-MEM-005–010 se incorporan a requisitos y trazabilidad.

La revisión semántica permanece abierta: se debe reconciliar la política de borrado con Disaster Recovery, contratos Outbox, Data Governance, retención de backups y capacidades reales de cada store/proveedor. No hay evidencia de implementación de ACL, embeddings, Qdrant retrieval, cache de memoria, tombstones ni borrado distribuido. Todos los requisitos nuevos permanecen planned; no se habilita memoria semántica ni acceso multi-tenant remoto.


## 37. Consistencia transaccional y concurrencia de stores derivados — 2026-12-25

La revisión de Memory Architecture, Data Governance, Reliability and Recovery, Sprint Backlog, Product Requirements y Requirement Traceability detectó que los documentos describían Outbox y reconstrucción de índices, pero no cerraban suficientemente la semántica de eventos duplicados/fuera de orden, carreras update/delete, fencing de workers, frescura de índices ni cutover de backfill. Esos huecos podían permitir que un evento atrasado o un worker antiguo reintrodujera una versión superseded o borrada.

Se especificó PostgreSQL como autoridad de estado/generación deseada; Outbox transaccional con entrega at-least-once; Inbox/deduplicación; secuencia por agregado; version fencing; precedencia absoluta de tombstone; desired/applied generation y watermarks; DLQ/quarantine y redrive auditado; reindex por snapshot + high-water mark + catch-up + cutover fenced; e invalidación/revalidación de cache. Se ordenó el restore para aplicar primero el ledger de borrados/revocaciones y reconstruir Redis/Qdrant desde canónicos reconciliados antes de reabrir tráfico.

Se añadieron FR-MEM-011–013 y criterios de S05/S06/S07/S10/S12. La consistencia de proyecciones es eventual; la autorización y el borrado son fail-closed. No se inventaron SLO numéricos: quedan sujetos a medición representativa. Los requisitos permanecen planned. El baseline no demuestra dispatcher/Inbox/DLQ, fencing de indexación, watermarks, cache de memoria ni restore coordinado. La revisión semántica continúa abierta y no se inicia implementación.


## 38. Propiedad de agregados y límites transaccionales — 2026-12-25

La lectura cruzada de Domain Model, API and Event Contracts, Agent Runtime Contracts, Integration and Extensibility, Threat Model, Reliability and Recovery, Requirement Traceability y Sprint Backlog detectó una ambigüedad de modelado: Mission y Task compartían referencias a dependencias, mientras Task y Execution podían interpretarse como propietarios del mismo lifecycle. También faltaba expresar en un único lugar la regla de transacción local frente a coordinación entre agregados y stores.

Se corrigió Domain Model para separar propiedad del DAG versionado (MissionPlanVersion), lifecycle de negocio (Task), ejecución durable (Execution), intento técnico (ExecutionAttempt) y proceso externo (RuntimeInstance). Se añadieron raíces de escritura, entidades subordinadas, límites transaccionales, regla de una raíz por transacción, coordinación multiagregado mediante procesos durables/Outbox/Inbox, y distinción entre aggregate_version, schema_version, event_id, causation_id y correlation_id. Se corrigió además la numeración duplicada de la sección de identidad.

La revisión confirma alineación conceptual con los contratos existentes: runtime emite observaciones, Kernel acepta transiciones canónicas, DomainEvent registra hechos confirmados y Outbox entrega at-least-once; MCP/adapters no adquieren autoridad; efectos externos inciertos requieren reconciliación. No se declara consistencia distribuida ACID ni exactly-once.

Pendientes de cierre semántico: contrastar esta propiedad con todos los contratos de ejecución, APIs de misión/tarea, snapshots, cancelación y recuperación; validar que los requisitos/estados y la matriz de trazabilidad cubren cada frontera; inspeccionar el baseline de código para no presentar el modelo como implementado. Las nuevas reglas son objetivo documental, no implementación. PR #11 permanece Draft; no se inicia desarrollo ni se fusiona.


## 39. Cancelación coordinada sin atomicidad entre agregados — 2026-12-25

La revisión de Execution Plane, Domain Model, Reliability and Recovery, Agent Runtime Contracts, Product Requirements y Requirement Traceability encontró una contradicción: el protocolo anterior describía una transición CAS sobre "Task/Execution", pero el modelo define ambas como raíces independientes y prohíbe transacciones ACID compartidas. La redacción podía inducir a implementar una cancelación que actualizara ambas entidades en una sola transacción o a cerrar Task antes de reconciliar todas sus Executions.

Se fijó la separación: CancelTask registra cancellation_requested en Task y publica Outbox en su propia transacción; un coordinador durable emite CancelExecution idempotente por cada Execution activa; cada Execution cambia solo su propia raíz; el cierre de Task ocurre mediante CAS independiente cuando todas las Executions requeridas son terminales y no queda incertidumbre externa. La cancelación directa de Execution tampoco modifica Task en su misma transacción. Se añadieron semántica de fencing sin bloquear el canal de control, respuestas asíncronas 202, replay idempotente y pruebas de caída/redelivery entre agregados.

Se incorporó cancellation_requested a los estados de Task y Execution y se alinearon Product Requirements, Traceability y Sprint Backlog. Los requisitos permanecen planned. No se afirma que exista coordinador, endpoint, worker, lease, runtime ni reconciliación implementados. La auditoría semántica sigue abierta; PR #11 permanece Draft y no se inicia implementación ni merge.

## 40. Auditoría de Tool/MCP trust boundary y egress

Se amplió la especificación de herramientas y MCP para cubrir autenticación de servidor, identidad separada de actor/workload/principal efectivo, manifests y schemas inmutables con digest, niveles de confianza, revocación, outputs no confiables, provenance/clasificación, egress deny-by-default, SSRF, DNS rebinding, redirects, sandbox y supply chain.

Se añadieron FR-TOL-008–012 y FR-SEC-013, criterios de aceptación en S09/S12 y trazabilidad explícita. Las pruebas requeridas incluyen endpoint spoofing, cross-audience/delegation, manifest drift, SSRF/DNS rebinding, prompt injection, secret canaries, egress, sandbox escape, kill switch y revocación.

**Estado:** especificación documental ampliada; todos los requisitos permanecen planned. No se afirma implementación de Tool Gateway, MCP adapters, egress proxy, sandbox endurecido ni verificación de firmas. La revisión semántica del corpus continúa abierta; PR #11 permanece Draft.


## 41. Identidad de eventos y aceptación asíncrona de comandos — 2026-12-25

La revisión cruzada de API/Event Contracts, Domain Model, Agent Runtime Contracts, Execution Plane y los requisitos IAM detectó que el envelope de DomainEvent identificaba al actor con `actor_ref`, pero no expresaba de forma normativa cómo conservar actor original, principal efectivo, workload y cadena de delegación. También faltaba hacer explícito que las observaciones del runtime usan un contrato/secuencia propios y no son DomainEvents, y que una respuesta `202 Accepted` confirma aceptación del comando, no terminación del trabajo.

Se amplió API/Event Contracts para definir referencias opacas de procedencia (`actor_ref`, `effective_principal_ref`, `workload_ref`, `delegation_chain_ref`, `authorization_context_ref`), separar evidencia de autorización vigente y exigir revalidación de tenant, grants, policy y revocación antes de efectos protegidos. Se precisó la diferencia entre `contract_version` del runtime y `schema_version` de DomainEvent, con Kernel como única autoridad para convertir una observación validada en transición canónica. Se añadió el envelope objetivo de aceptación asíncrona con `command_id`, recurso, estado inicial y correlación.

La reconciliación es consistente con FR-IAM-003/004/005, la propiedad de agregados y la cancelación coordinada. No se añaden capacidades implementadas ni nuevos endpoints disponibles: los schemas concretos y endpoints deben publicarse antes de habilitar comandos. El baseline sigue sin demostrar IAM, Outbox/Inbox, dispatcher ni API de cancelación. Revisión semántica de API/Event Contracts continúa abierta; PR #11 Draft.


## 42. Reconciliación de ownership de agregados y estado de cancelación de Execution — 2026-12-25

La auditoría cruzada de `architecture/DOMAIN-MODEL.md`, `execution/EXECUTION-PLANE.md`, `agents/AGENT-RUNTIME-CONTRACTS.md`, `IMPLEMENTATION-STATUS.md` y los modelos/servicios FastAPI encontró dos inconsistencias de contrato. La tabla de agregados de §2 del Domain Model todavía colocaba Task y TaskDependency dentro de Mission, y Execution dentro de Task, aunque §12 ya define raíces de escritura independientes y asigna el DAG a MissionPlanVersion. Además, Domain Model incluía `cancellation_requested` en Execution, pero la máquina de estados de Execution Plane no lo declaraba como estado explícito.

Se alineó la tabla §2 con los límites transaccionales de §12: Mission posee la versión inmutable del plan/DAG; Task gobierna su lifecycle de negocio; Execution gobierna snapshot y lifecycle durable con Attempts append-only y recursos runtime subordinados. Se incorporó `CANCELLATION_REQUESTED` a la máquina de Execution y se definió la ruta de salida a `CANCELLED` solo después de verificar terminación y reconciliar efectos externos, o `OUTCOME_UNKNOWN` cuando persista incertidumbre. El protocolo de cancelación ahora registra explícitamente esa transición CAS.

La inspección del baseline confirma que esto sigue siendo especificación objetivo: el modelo SQLAlchemy actual solo contiene Mission, Task y TaskDependency básicos; no existen agregados Execution/Attempt, estados de cancelación coordinada, snapshots ni runtime. La API observada solo expone lectura/transición básica de Task; no hay endpoints de cancelación ni Execution. No se elevan estados de requisitos ni se afirma implementación. PR #11 continúa Draft y la revisión semántica de los documentos afectados permanece abierta.


## 43. Alineación de cancelación entre ejecución, trazabilidad y recuperación — 2026-12-25

La revisión extendida de `EXECUTION-PLANE.md`, `DOMAIN-MODEL.md`, `RELIABILITY-AND-RECOVERY.md`, `SPRINT-BACKLOG.md` y `REQUIREMENT-TRACEABILITY.md` verificó que la separación de raíces ya estaba descrita, pero los criterios de aceptación de S06/S07 y la documentación de recuperación no nombraban de forma uniforme los estados de cancelación de cada nivel.

Se alinearon los criterios: Task usa `cancellation_requested`; Execution usa `CANCELLATION_REQUESTED`; Attempt usa `CANCELLING`; Execution solo alcanza `CANCELLED` tras terminación verificada y reconciliación, y conserva `OUTCOME_UNKNOWN` si existe incertidumbre. Task cierra por transición propia solo después de reconciliar todas las Executions requeridas. No se introduce atomicidad distribuida ni se cambia prioridad/sprint.

Los cambios son contractuales. El baseline no tiene modelo Execution/Attempt ni cancelación coordinada; los requisitos permanecen planned. La revisión semántica continúa abierta y PR #11 sigue Draft.


## 44. Snapshot consistente, staging de artefactos y cierre estricto de cancelación — 2026-12-25

La auditoría cruzada de `execution/EXECUTION-PLANE.md`, `agents/AGENT-RUNTIME-CONTRACTS.md`, `architecture/DOMAIN-MODEL.md`, `operations/RELIABILITY-AND-RECOVERY.md`, `REQUIREMENT-TRACEABILITY.md` y `implementation/SPRINT-BACKLOG.md` detectó tres riesgos de interpretación:

1. La captura de snapshot hablaba de una operación consistente sin explicar cómo evitar mezclar versiones entre raíces independientes, pese a que el modelo prohíbe transacciones ACID distribuidas.
2. El flujo de artefactos enumeraba checksum/MIME/ACL, pero no separaba claramente la referencia propuesta por Runtime de la versión canónica promovida por NEXUS ni definía el tratamiento de blobs staged huérfanos.
3. La frase “clasificados conforme a una política explícita” en el cierre de cancelación podía interpretarse como autorización para cerrar `CANCELLED` sin resultado verificable del proveedor.

Correcciones: snapshot mediante referencias inmutables, captura de aggregate versions y revalidación optimista/fencing antes del commit local de Execution; no se asume atomicidad entre raíces. Object storage usa staging tenant-scoped/content-addressed, verificación server-side y promoción de metadata/referencia dentro de la transacción local; GC de huérfanos con período de gracia y comprobación de referencias. Artifact refs de Runtime son datos no confiables y no pueden fijar tenant, owner, ACL ni publicación. Execution solo cierra `CANCELLED` con terminación runtime confirmada y resultado terminal verificable o compensación confirmada para cada efecto externo; incertidumbre conserva `OUTCOME_UNKNOWN`. Se actualizaron los gates S06 y la trazabilidad.

Baseline: la inspección de `IMPLEMENTATION-STATUS.md` sigue sin demostrar Execution/Attempt, snapshots, Storage Adapter, staging/promoción de artefactos, GC ni runtime. Cambios documentales; requisitos permanecen planned. La revisión semántica integral continúa abierta y PR #11 permanece Draft.


## 45. Model Gateway, provenance de inferencia y evaluación resistente a contaminación — 2026-12-25

La auditoría cruzada de `intelligence/MODEL-GATEWAY-AND-MEMORY.md`, `quality/AGENT-EVALUATION-AND-QUALITY.md`, `PRODUCT-REQUIREMENTS.md`, `PRODUCT-CAPABILITY-CATALOG.md`, `REQUIREMENT-TRACEABILITY.md`, `SPRINT-BACKLOG.md` y el baseline de `IMPLEMENTATION-STATUS.md` detectó riesgos que la especificación previa no cerraba:

1. El registro de proveedor/modelo/uso no distinguía de forma normativa configuración observada por NEXUS, métricas medidas por Gateway y consumo/coste declarados por el proveedor. Tampoco resolvía aliases mutables ni fijaba qué hacer con deployment exacto desconocido.
2. Las capabilities declaradas por un adapter podían confundirse con capacidades verificadas para una combinación concreta de API, modelo, modalidad y versión.
3. Streaming, timeout después del envío, retries y cargos tardíos podían producir doble contabilización, liberar reservas antes de tiempo o asumir que una desconexión equivalía a cero consumo.
4. El protocolo de optimización protegía el holdout en principio, pero no definía ownership separado, contaminación tras exposición, suficiencia estadística, sesgos del juez ni ataques de reward hacking.

Correcciones: recibo de inferencia con fuente/confianza/tiempo de observación por campo; separación entre target solicitado y deployment efectivo; aliases resueltos y auditados; capabilities unknown hasta conformance exacta; ledger append-only con usage estimado/reportado/conciliado y pricing snapshot; reconciliación de timeout/stream/cargos tardíos antes de retry o liberar reserva; fallback que no elude policy, presupuesto ni restricciones de datos. En evaluación se añadieron splits con owner independiente, holdout sellado y rotación por contaminación, protocolo estadístico predeclarado, intervalos/dispersión y análisis por segmento, calibración y sesgos de jueces LLM, ataques de reward hacking y gates de shadow/canary/rollback ligados a digests.

Se alinearon FR-EXE-002, FR-MDL-001–004, FR-QLT-003–005, Capability Catalog, trazabilidad y gates S08/S10. Los requisitos permanecen `planned`. El baseline documentado no demuestra Model Gateway, proveedores conectados, usage ledger, evaluación continua ni optimización automática. No se instalaron dependencias ni se ejecutó benchmark; no se inicia implementación.


## 46. Consistencia semántica de Memory OS, borrado y recuperación cross-store — 2026-12-25

La auditoría cruzada de `memory/MEMORY-ARCHITECTURE.md`, `intelligence/MODEL-GATEWAY-AND-MEMORY.md`, `product/DATA-GOVERNANCE-AND-PRIVACY.md`, `operations/RELIABILITY-AND-RECOVERY.md`, `api/API-AND-EVENT-CONTRACTS.md`, `PRODUCT-REQUIREMENTS.md`, `PRODUCT-CAPABILITY-CATALOG.md`, `REQUIREMENT-TRACEABILITY.md`, `implementation/SPRINT-BACKLOG.md` e `IMPLEMENTATION-STATUS.md` detectó cuatro ambigüedades:

1. Taxonomía: algunos documentos enumeraban Project/Agent como tipos de memoria mientras otros los usaban como scopes. Se separó `memory_type` (working/episodic/semantic/procedural), `scope_type` (organization/project/agent/execution/user) y categorías semánticas (fact/decision/preference/etc.). La promoción entre tipos/scope requiere transición explícita, versionada y aprobada.
2. Orden de escritura: un flujo resumido podía leerse como generación de embedding antes de registrar el Outbox. El contrato ahora exige commit atómico del registro canónico + desired generation + Outbox; generación de embeddings y escritura Qdrant ocurren post-commit mediante dispatcher/Inbox idempotentes. No hay transacción distribuida ni exactly-once.
3. Frescura: se permitía potencialmente servir la versión anterior durante reindexación, en contradicción con el requisito de no exponer versiones superseded. Se unificó el contrato: retrieval solo usa source version vigente y generación completa; nunca stale-serving de versiones superseded, tombstoned o DELETE_PENDING. Una generación anterior puede permanecer físicamente para recuperación, pero no es visible.
4. Borrado/retención: se separaron solicitud, deny lógico, purga online y expiración de backups. Tombstone/deny se aplica en el commit canónico antes de la purga; estados por store son auditables. Legal hold impeditivo bloquea la purga física y mantiene el caso abierto, sin declarar borrado completado. `DELETED` cubre fuentes y stores online bajo control; backups retenidos se registran como `BACKUP_EXPIRY_PENDING`, inaccesibles y no reindexables. Restore aplica primero ledger posterior de tombstones, restricciones, revocaciones, holds y retención.

Se actualizaron Memory Architecture, Model Gateway and Memory, Data Governance, Reliability and Recovery, Product Requirements, Capability Catalog, Requirement Traceability, Sprint Backlog e Implementation Status. El documento heredado `implementation/MEMORY-ARCHITECTURE.md` se marcó explícitamente histórico/no normativo y superseded por la arquitectura canónica. La inspección directa del código confirmó que el baseline solo persiste `MemoryRecord` relacional, búsqueda `ILIKE` por proyecto y evento `memory.stored`; no demuestra Outbox de indexación, tenant/ACL enforcement, embeddings, retrieval Qdrant, caché, tombstones ni borrado distribuido.

Los requisitos FR-MEM-001–013 continúan según sus prioridades/gates y todos los requisitos nuevos permanecen `planned`; la persistencia textual existente sigue parcial. No se implementó código ni se ejecutaron pruebas de memoria. La revisión semántica integral continúa abierta y PR #11 permanece Draft.


## 47. Mission Planning, DAG, lifecycle y fairness del Scheduler — 2026-12-25

La auditoría de `architecture/DOMAIN-MODEL.md`, `domain/DOMAIN-MODEL.md`, `execution/EXECUTION-PLANE.md`, `PRODUCT-REQUIREMENTS.md`, `PRODUCT-CAPABILITY-CATALOG.md`, `REQUIREMENT-TRACEABILITY.md`, `implementation/SPRINT-BACKLOG.md`, `IMPLEMENTATION-STATUS.md` y el código FastAPI detectó una ambigüedad persistente: MissionPlanVersion se describía como propietaria del DAG, pero el árbol y algunos resúmenes todavía presentaban Tasks/TaskDependencies como si fueran las definiciones inmutables del plan. También faltaba especificar de forma integral el lifecycle de Mission, fairness, backpressure y la diferencia entre ciclos, dependencias imposibles, stalls y starvation.

Se fijó la separación normativa:
- `MissionPlanVersion` contiene `PlanTaskDefinition` y `PlanDependency` inmutables. Los nodos usan `node_key` estable, contratos, criterios, restricciones y digest.
- `Task` es la instancia operativa de un nodo para una versión de plan; conserva lifecycle, assignment y referencias a Executions, pero no modifica el DAG.
- La replanificación crea una versión nueva, conserva historial y usa diff/digest semántico para decidir carry-forward. No reutiliza outputs incompatibles ni duplica efectos externos inciertos.
- Mission tiene lifecycle gobernado por Kernel. COMPLETED/FAILED/CANCELLED exige condiciones de cierre explícitas, aceptación de nodos requeridos y reconciliación de Tasks/Executions/efectos externos.
- Planner valida el grafo completo antes de publicar, rechaza ciclos con ciclo testigo y genera orden topológico determinista O(V+E).
- Scheduler solo reclama Tasks elegibles; aplica fairness jerárquica tenant/proyecto, cuotas, prioridad con aging, límites de concurrencia, admission control y backpressure. Distingue ciclos estáticos, dependencias imposibles, stalls/lease expiry y starvation. No mantiene workers ocupados esperando tareas hijas ni reasigna runtime/efectos inciertos sin reconciliación.

Se añadieron FR-PLN-004/005 y FR-SCH-001/002, se ampliaron los gates S04/S07, la trazabilidad y el Capability Catalog. La inspección del baseline confirmó que Mission no tiene project_id/plan_version/lifecycle propio, que TaskDependency apunta directamente a Task, que no existen MissionPlanVersion/PlanTaskDefinition/PlanDependency en SQLAlchemy y que no hay scheduler, fairness, cuotas, backpressure ni detector de stalls/starvation. El endpoint actual solo crea aristas hacia Tasks preexistentes de la misma misión; eso limita ciertos ciclos en el flujo de creación actual, pero no sustituye un validador completo de DAG.

Todos los requisitos nuevos permanecen `planned`; no se modificó código ni se ejecutaron pruebas funcionales de Planner/Scheduler. Las revisiones semánticas de los documentos afectados permanecen abiertas y PR #11 continúa Draft.


## 48. Agent Manager y Agent Registry — identidad, lifecycle y asignación

Se revisaron los contratos existentes de agente/runtime, la arquitectura agnóstica, manifiestos YAML, schemas/modelos/rutas/servicios del baseline, pruebas de catálogo, Product Requirements, Capability Catalog, Traceability, Sprint Backlog e Implementation Status.

### Hallazgos y decisiones

1. **Identidad fragmentada:** `Agent` representa una fila mutable con nombre global único y estados `active/inactive/archived`; `AgentDefinition` es otro modelo con key, version integer y manifest JSON. No existe una identidad lógica namespaced ni un Registry que conecte de forma canónica ambas representaciones.
2. **Versionado insuficiente:** `AgentDefinition` no demuestra inmutabilidad de versiones, canonicalización, digest ni closure de prompts/schemas/skills/dependencias. Un número entero no acredita integridad del contenido.
3. **Validación insuficiente:** el endpoint de definiciones solo exige `name`, `role` y `system_prompt`; la prueba YAML comprueba presencia de campos y `max_iterations > 0`. No demuestra schema validation completa, firma, provenance, conformance o ejecución.
4. **Lifecycle incompleto:** PATCH puede cambiar status/config de Agent directamente. No se observaron comandos de aprobación/publicación/suspensión/revocación/retiro, separación de funciones ni invalidación de grants.
5. **Asignación débil:** `create_task` solo comprueba que el agente asignado exista y esté ACTIVE. No verifica capacidades, runtime/adapter, contrato, policy, tenant, clasificación, región, presupuesto, concurrencia o readiness.
6. **Seguridad de capabilities:** claims del manifiesto no equivalen a conformance, eligibility ni authorization. El Registry no concede permisos; Kernel revalida policy y grants por operación.
7. **Teams y upgrades:** no se encontró Agent Team/handoff ejecutable, rollout/canary ni rollback con snapshots fijados. Se especifican sin herencia de grants/contexto y sin mutar ejecuciones in-flight.
8. **Health y capacity:** estado administrativo, salud de runtime y capacidad de admisión deben ser señales distintas con provenance/freshness; no se observó este plano.

### Cambios documentales

- Nuevo `agents/AGENT-REGISTRY-AND-LIFECYCLE.md` con modelo de identidad/ownership, manifiesto/digest, claims/conformance/eligibility/authorization, lifecycle, selección, delegación, teams/handoffs, upgrades, health/capacity, pruebas negativas y gates.
- FR-AGT-008–015 añadidos a Product Requirements y trazabilidad individual con sprints y evidencia.
- S03 ampliado con aceptación verificable y estado observado; Capability Catalog e Implementation Status alineados.
- Registro documental y changelog actualizados. Todos los requisitos nuevos permanecen `planned`; no se modificó backend, schemas, base de datos ni runtime.

### Límites de evidencia

La inspección de código se refiere al baseline `34130347f910a08b0860b5012a3b7d779b1c56d2` en `main`, no demuestra ausencia de cambios posteriores en otros commits ni comportamiento en producción. No se ejecutaron pruebas funcionales nuevas del API ni pruebas cross-tenant/concurrencia. Los checks CI del HEAD documental deben repetirse después de estos cambios. La revisión semántica del corpus permanece abierta; PR #11 sigue Draft y no se autoriza implementación ni merge.