# Requisitos del producto

Prioridades: P0 = MVP; P1 = siguiente evolución; P2 = posterior. Todos inician `planned` hasta evidencia.

## Funcionales
### Proyectos
- FR-PRJ-001 P0: crear, consultar, actualizar y archivar proyectos.
- FR-PRJ-002 P0: definir objetivo, contexto, alcance, restricciones y éxito.
- FR-PRJ-003 P0: versionar definición y publicar snapshots inmutables.
- FR-PRJ-004 P0: asociar misiones, artefactos, decisiones y memoria.

### Agentes
- FR-AGT-001 P0: registrar manifiestos declarativos.
- FR-AGT-002 P0: versionar prompts, modelo, capacidades, tools y límites.
- FR-AGT-003 P0: declarar capacidades y tipos de tarea.
- FR-AGT-004 P0: permisos explícitos con denegación por defecto.
- FR-AGT-005 P1: publicar, activar, deshabilitar y retirar versiones.

### Misiones y tareas
- FR-TSK-001 P0: crear misiones ligadas a proyecto y versión.
- FR-TSK-002 P0: descomponer misión en tareas.
- FR-TSK-003 P0: modelar dependencias dirigidas.
- FR-TSK-004 P0: detectar ciclos en DAG.
- FR-TSK-005 P0: asignar a agente compatible.
- FR-TSK-006 P0: validar transiciones en Kernel.
- FR-TSK-007 P0: registrar intentos, resultados, errores y artefactos.
- FR-TSK-008 P1: reintentos, cancelación cooperativa y approvals.

### Ejecución y herramientas
- FR-EXE-001 P0: ejecución referencia tarea y versión de agente.
- FR-EXE-002 P0: registrar proveedor, modelo y parámetros.
- FR-EXE-003 P0: imponer límites de tokens, tiempo, coste e iteraciones.
- FR-EXE-004 P0: publicar eventos de ciclo de vida.
- FR-TOL-001 P0: tools con schemas de entrada/salida.
- FR-TOL-002 P0: riesgo y permisos por herramienta.
- FR-TOL-003 P0: autorizar antes de ejecutar.
- FR-TOL-004 P1: adaptador MCP.

### Memoria y gobierno
- FR-MEM-001 P0: memoria de proyecto y ejecución.
- FR-MEM-002 P0: fuente, tipo, confianza, alcance y fecha.
- FR-MEM-003 P0: distinguir hechos, decisiones, hipótesis y datos temporales.
- FR-MEM-004 P1: recuperación semántica Qdrant.
- FR-GOV-001 P0: auditoría de acciones relevantes.
- FR-GOV-002 P0: denegar por defecto.
- FR-GOV-003 P0: cuotas por proyecto/misión/agente/ejecución.
- FR-GOV-004 P1: aprobación humana de acciones sensibles.

## No funcionales
- NFR-SEC: secretos fuera de prompts/logs; autenticación, autorización y sandbox antes de exposición remota.
- NFR-REL: operaciones críticas idempotentes; persistir antes de aceptar trabajo.
- NFR-MOD: frameworks y proveedores reemplazables.
- NFR-OBS: ejecución rastreable por correlation_id.
- NFR-TEST: reglas de dominio cubiertas por pruebas.
- NFR-PORT: desarrollo reproducible mediante Compose.

## Criterio de cierre de misión
Todas las tareas obligatorias completadas; criterios validados; artefactos accesibles; approvals resueltos; sin errores bloqueantes; resultado final y evento de cierre persistidos.

## Capacidades de asistente extensible (propuestas)
- CAP-001 P1: integrar múltiples proveedores/modelos mediante Model Gateway común.
- CAP-002 P1: asignar perfiles de modelo por agente/tarea con límites y medición de uso.
- CAP-003 P1: ingerir documentos/artefactos con versionado, permisos y procedencia.
- CAP-004 P1: búsqueda semántica sobre memorias y documentos autorizados.
- CAP-005 P1: catálogo versionado de tools, conectores y skills.
- CAP-006 P2: canales de mensajería desacoplados del Kernel.
- CAP-007 P1: workflows programados y disparados por eventos con ejecución durable.
- CAP-008 P1: métricas de uso, coste, latencia, errores y trazabilidad.
- CAP-009 P0: autorización por invocación, sandbox y aprobación según riesgo.
- CAP-010 P1: plantillas y comandos reutilizables sin permisos implícitos.

La fuente y el desglose de estas propuestas están en `reference/HERMES-INSPIRED-ASSISTANT-CAPABILITIES.md`. Son propuestas a priorizar, no compromisos de release adicionales al roadmap aprobado.
