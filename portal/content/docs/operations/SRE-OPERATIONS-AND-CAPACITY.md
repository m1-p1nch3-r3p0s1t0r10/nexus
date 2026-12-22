# Ingeniería de confiabilidad, capacidad y costes

**Estado:** estándar operativo objetivo. Los SLO y umbrales numéricos permanecen pendientes de una línea base real.

## 1. Modelo de servicio

Separar disponibilidad del Control Plane, capacidad del Execution Plane, disponibilidad de proveedores externos y frescura de índices derivados. Un proveedor LLM degradado no debe hacer parecer caído el registro canónico de proyectos.

## 2. Indicadores y objetivos

Medir disponibilidad de API, latencia por endpoint, tasa de errores, edad/profundidad de cola, tiempo de espera, ejecución completada, recuperación, errores de proveedor, lag de outbox, DB saturation, coste y presupuesto. Definir SLI/SLO por servicio y perfil de despliegue después de observar tráfico representativo.

Los objetivos iniciales deben especificar ventana, población, exclusiones, método de cálculo y propietario. No publicar porcentajes de disponibilidad ni garantías de SLA sin datos y capacidad operativa.

## 3. Presupuestos de error

Cuando un servicio incumple su objetivo, priorizar estabilidad y reducción de riesgo sobre nuevas features. Limitar cambios, revisar dependencias, reducir concurrencia y activar degradación controlada. Las decisiones quedan registradas.

## 4. Capacidad

Dimensionar por separado API, workers, PostgreSQL, Redis, Qdrant, object storage y nodos de inferencia. Medir CPU, memoria, disco, IOPS, conexiones, cola, concurrencia, tokens/minuto y límites del proveedor. Realizar pruebas de carga y saturación con datos sintéticos antes de elevar concurrencia.

## 5. Cuotas y coste

Aplicar límites jerárquicos por organización, proyecto, misión, agente y ejecución: tokens de entrada/salida, coste, tiempo, iteraciones, tool calls, artefactos, concurrencia y frecuencia. Reservar presupuesto antes de ejecutar y contabilizar consumo real después. Alertas en umbrales configurables; detener o pedir aprobación al exceder. Distinguir estimado de coste facturado.

## 6. Degradación

- Redis degradado: no aceptar trabajo que dependa de una cola no durable; proteger estado PostgreSQL.
- Qdrant degradado: búsqueda vectorial degradada; memoria canónica permanece disponible.
- Proveedor de modelo caído: fallback solo si policy, clasificación y presupuesto lo permiten.
- Object storage degradado: impedir publicar artefactos incompletos.
- Worker saturado: backpressure, no acumular trabajo ilimitado.
- DB degradada: readiness no disponible y mutaciones rechazadas con error controlado.

## 7. Operación diaria

Revisar errores, colas, leases vencidos, ejecuciones bloqueadas, presupuesto, fallos de proveedores, auditoría, backups y alertas. Los runbooks deben especificar señal, impacto, diagnóstico seguro, mitigación, escalamiento, recuperación y evidencia posterior.

## 8. Gestión de cambios

Cambios de infraestructura, policy, migraciones, secretos y despliegues requieren PR/revisión, ventana cuando aplique, validación de salud, plan de reversión y registro. Nunca incluir secretos en tickets o logs.

## 9. Capacidad VPS y modo híbrido

Un nodo económico no se presume capaz de ejecutar simultáneamente API, todas las bases, workers intensivos y modelos grandes. Mantener Control Plane ligero; separar inferencia y workers pesados a nodos dedicados cuando las mediciones lo justifiquen. GPU opcional y sin dependencia del Kernel.
