# Arquitectura del sistema

## Modelo arquitectónico
NEXUS AI se organiza en tres planos:

- **Control Plane:** API, Kernel, Project Manager, Agent Manager, Mission/Task Manager, Policy Engine y Audit Manager.
- **Execution Plane:** Execution Manager, Orchestrator, Runtime Adapters, workers y Tool Manager.
- **Intelligence Plane:** Model Gateway, Memory Manager, embeddings, retrieval y proveedores de modelos.

## Componentes principales
- **API Gateway:** autenticación, validación, versionado y límites de entrada.
- **Kernel:** autoridad única para estados, transiciones, contratos y políticas.
- **Project Manager:** definición, versiones y snapshots de proyecto.
- **Agent Manager:** manifiestos, versiones, capacidades, skills y límites.
- **Mission/Task Manager:** DAG de tareas, dependencias, asignación y criterios de aceptación.
- **Execution Manager:** ciclo de vida, leases, reintentos, cancelación y recuperación.
- **Orchestrator:** coordinación de agentes y ejecución de planes.
- **Runtime Adapter:** aislamiento y abstracción del entorno de ejecución.
- **Model Gateway:** adaptadores de modelos, routing, cuotas y telemetría.
- **Memory Manager:** memoria con procedencia, alcance, confianza y retención.
- **Tool Manager:** catálogo, schemas, permisos y ejecución autorizada.
- **Policy Engine:** evaluación de políticas y approvals.
- **Event Manager:** eventos de dominio y entrega durable.
- **Audit Manager:** registro inmutable de acciones relevantes.

## Flujo de alto nivel
1. Un usuario crea o actualiza un proyecto.
2. El Project Manager persiste una versión.
3. Una misión se descompone en tareas y dependencias DAG.
4. El Agent Manager y las políticas determinan candidatos compatibles.
5. El Kernel valida asignación y transición.
6. Execution Manager crea un intento y solicita runtime.
7. El agente usa modelos y herramientas sólo mediante adaptadores autorizados.
8. El resultado se valida contra contrato y criterios.
9. El Kernel persiste el estado final; eventos y auditoría conservan trazabilidad.

## Límites de confianza
Los prompts, respuestas de modelos, documentos y resultados de herramientas son datos no confiables. Ningún agente modifica directamente estados globales ni amplía sus permisos. Las acciones externas requieren autorización explícita y, según riesgo, aprobación humana.

## Persistencia
PostgreSQL es la fuente transaccional canónica. Redis sirve para coordinación efímera, caché y locks con expiración. Qdrant mantiene índices vectoriales reconstruibles desde datos canónicos autorizados.

## MVP
Docker Compose local; PostgreSQL, Redis y Qdrant; Kernel, Agent Manager y Task Manager primero. Sin Kubernetes en la primera entrega.
