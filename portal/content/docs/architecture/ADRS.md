# Architecture Decision Records

## ADR-001 — Monorepo
**Estado:** Aceptado.  
Mantener servicios, contratos, documentación e infraestructura en un repositorio único para facilitar cambios coordinados y trazabilidad.

## ADR-002 — FastAPI
**Estado:** Aceptado.  
Usar Python + FastAPI como backend inicial, con contratos HTTP explícitos y validación tipada.

## ADR-003 — Persistencia dividida por responsabilidad
**Estado:** Aceptado.  
PostgreSQL es la fuente de verdad; Redis se reserva para coordinación/caché efímera; Qdrant para índices vectoriales reconstruibles.

## ADR-004 — Docker Compose primero
**Estado:** Aceptado.  
Priorizar despliegue local reproducible y evitar Kubernetes durante el MVP.

## ADR-005 — Kernel como autoridad
**Estado:** Aceptado.  
El Kernel controla estados, transiciones, contratos y políticas. Los agentes no mutan directamente el estado global.

## ADR-006 — Adaptadores para modelos y runtimes
**Estado:** Aceptado.  
Proveedores, frameworks y runtimes se integran mediante adaptadores para reducir acoplamiento.

## ADR-007 — Denegación por defecto
**Estado:** Aceptado.  
Herramientas y acciones se autorizan explícitamente; las acciones sensibles pueden requerir aprobación humana.

## ADR-008 — Runtime de agentes independiente de frameworks
**Estado:** Aceptado.  
NEXUS no impone un framework de agentes. Los runtimes nativos, frameworks externos y runtimes remotos se integran mediante adaptadores que implementan contratos versionados propiedad de NEXUS. Kernel, estado canónico, identidad, autorización, memoria, presupuestos, auditoría y gateways permanecen bajo autoridad de NEXUS. Las capacidades específicas se exponen mediante extensiones declaradas; no se filtran tipos ni dependencias de framework al dominio. La conformidad y habilitación de cada adaptador requieren pruebas, revisión de seguridad y aprobación por entorno. Véase [Framework-Agnostic Agent Architecture](FRAMEWORK-AGNOSTIC-AGENT-ARCHITECTURE.md), [Agent Runtime Contracts](../agents/AGENT-RUNTIME-CONTRACTS.md) y [Adapter Conformance](../agents/ADAPTER-CONFORMANCE.md).
## ADR-009 — Motor de orquestación durable (propuesto; pendiente de decisión)
**Estado:** Propuesto para evaluación; no aceptado ni implementado.

NEXUS debe separar el contrato de orquestación del motor que persiste y reanuda workflows. El motor coordina timers, señales, retries, recuperación y pasos; no sustituye al Kernel ni se convierte en fuente de verdad de proyectos, permisos, approvals, presupuestos o resultados aceptados.

Evaluar comparativamente Temporal, Restate, Inngest, Hatchet y un baseline nativo mínimo. La evaluación debe medir recuperación tras caída, replay, señales/timers, cancelación, concurrencia, retries, deduplicación, efectos inciertos, versionado, observabilidad, aislamiento, residencia, coste total, complejidad operacional, licencias, portabilidad y estrategia de salida. No construir un motor general desde cero sin demostrar una ventaja material. La selección requiere benchmark reproducible, threat review, pruebas de fallo y aprobación explícita. Ningún candidato queda adoptado por aparecer en esta lista.

## ADR-010 — Monolito modular primero y extracción por evidencia (propuesto)
**Estado:** Propuesto; consistente con ADR-001 y ADR-004.

Mantener el Control Plane como monolito modular con límites de dominio y contratos internos explícitos. Separar un componente en servicio/proceso independiente solo cuando existan métricas o requisitos verificables de aislamiento, escalado, disponibilidad, despliegue independiente o blast radius que lo justifiquen. No crear microservicios por plano lógico. Workers y runtimes pueden ser procesos separados por seguridad y ciclo de vida. Kubernetes queda fuera del MVP salvo requisito demostrado.

## ADR-011 — Aprobaciones vinculadas a una operación inmutable (propuesto)
**Estado:** Propuesto; requiere contrato y pruebas antes de habilitar acciones externas sensibles.

Una aprobación debe referenciar actor, tenant, proyecto, recurso, operación tipada, hash canónico del payload, destino, scopes, nivel de riesgo, expiración y versión de política. Cualquier cambio del payload, destino, recurso, scopes o política invalida la aprobación. La aprobación autoriza una operación concreta; no concede permisos generales al agente ni reemplaza la autorización server-side al ejecutar.

## ADR-012 — Compositor de inferencia opcional detrás del Model Gateway (propuesto)
**Estado:** Propuesto para evaluación; no aceptado ni implementado.

**Contexto:** varios motores locales pueden ofrecer distintos perfiles de rendimiento, compatibilidad y uso de hardware. Un compositor como [NeuralSplice](https://github.com/joshuaswarren/neuralsplice) puede coordinar motores existentes, pero añade una superficie operativa y de seguridad propia.

**Decisión propuesta:** NEXUS conservará el Model Gateway y sus contratos como autoridad. Podrá incorporar un *Inference Compositor Adapter* opcional que traduzca el contrato de NEXUS a un compositor externo o a un motor de inferencia. El compositor no será dependencia del Kernel, Agent Manager, Task Manager, memoria, políticas ni auditoría. Su sustitución o retirada no debe cambiar los contratos de dominio.

**Límites obligatorios:**
- El Model Gateway decide elegibilidad por identidad, tenant, proyecto, finalidad, clasificación de datos, región, perfil y presupuesto antes de enrutar.
- El compositor solo ejecuta inferencia dentro del destino, modelos y capacidades permitidos por NEXUS; no concede permisos ni ejecuta tools por autoridad propia.
- No se aceptan destinos arbitrarios suministrados por agentes o usuarios. Los endpoints se registran, validan y permiten explícitamente; se bloquean destinos no autorizados y accesos a redes/servicios internos no aprobados.
- La transferencia de estado entre motores solo se habilita cuando arquitectura del modelo, tokenizer, geometría, formato, posición y exactitud hayan sido comprobados para la pareja concreta. Si no, se conserva la ejecución en un solo motor.
- La decodificación especulativa, división de capas y transferencia de caché quedan deshabilitadas por defecto hasta superar pruebas de conformidad, paridad y seguridad por modelo, motor, versión y hardware.
- Fallback entre motores/proveedores debe ser explícito, auditable y compatible con clasificación, residencia, consentimiento y presupuesto. Nunca degradar a un proxy y presentarlo como aceleración.
- Ningún resultado de benchmark del proveedor se convierte automáticamente en objetivo de rendimiento de NEXUS.

**Criterios para aceptar la decisión:** benchmark reproducible contra el motor nativo en el mismo hardware y modelo; paridad exacta cuando el modo lo requiera; pruebas de caída, cancelación, aislamiento y límites; threat review; licencia y cadena de suministro; exportación/retirada; y aprobación explícita. OECP-1 puede evaluarse como extensión opcional, pero su especificación pública se identifica como *Draft Proposal* y no será requisito del contrato NEXUS.

**Alternativas:** motores locales directos mediante Provider Adapter; compositor opcional; implementación propia de un compositor. No se selecciona producto ni se autoriza implementación mediante este ADR.

**Consecuencias:** se preserva neutralidad tecnológica y se obtiene una ruta de experimentación sin lock-in. El coste es mantener un adapter, una matriz de compatibilidad y evidencia por combinación. Véanse [Model Gateway](../intelligence/MODEL-GATEWAY-AND-MEMORY.md), [Integración y extensibilidad](../platform/INTEGRATION-AND-EXTENSIBILITY.md) y [requisitos no funcionales](../requirements/NONFUNCTIONAL-REQUIREMENTS.md).


## ADR-013 — Evaluación gobernada de tecnologías externas de inteligencia (propuesto)
**Estado:** propuesto para evaluación documental; no selecciona ni adopta proveedores.

**Contexto:** NEXUS puede beneficiarse de motores especializados de inferencia, memoria, optimización de prompts, evaluación, observabilidad y ejecución durable. La adopción directa de stacks completos puede duplicar Kernel, Agent Manager, Task Manager, Memory Manager o Tool Gateway y transferir autoridad fuera de NEXUS.

**Decisión propuesta:** evaluar cada componente mediante un adapter o interfaz propiedad de NEXUS. Mantener PostgreSQL como fuente canónica, Qdrant como índice derivado y Model Gateway/Memory Manager como puntos de control. La selección requiere ficha de repositorio, licencia del commit exacto, actividad/mantenimiento, dependencias, advisories, threat review, compatibilidad, coste operacional, benchmark reproducible y estrategia de salida.

**Criterios obligatorios:**
- No filtrar tipos, estados ni dependencias de proveedor al dominio o Kernel.
- No permitir que motores externos concedan permisos, cambien policy, aprueben operaciones ni acepten resultados canónicos.
- Aplicar tenant/project scope y ACL antes de retrieval; verificar borrado, retención y aislamiento.
- Fijar versiones/digests y revisar SBOM, procedencia, advisories y licencias de dependencias/modelos.
- Comparar alternativas bajo condiciones equivalentes y conservar resultados reproducibles.
- Separar evaluación offline de tráfico productivo; cualquier canary exige aprobación independiente y rollback.
- No introducir componentes redundantes sin evidencia: un motor de inferencia seleccionado por perfil, una plataforma principal de observabilidad y ningún vector store adicional sin benchmark.

**Alternativas:** construir capacidad interna mínima; integrar un componente mediante adapter; aplazar; rechazar por riesgo, licencia, coste o falta de ventaja. No se autoriza implementación ni instalación mediante este ADR.

**Consecuencias:** aumenta la disciplina de evaluación y reduce lock-in, a cambio de trabajo de benchmark, conformance y mantenimiento de adapters. Véase [External Technology Research](../intelligence/EXTERNAL-TECHNOLOGY-RESEARCH.md).