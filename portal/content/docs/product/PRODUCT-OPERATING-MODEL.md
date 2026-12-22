# Modelo operativo del producto NEXUS AI

**Estado:** especificación objetivo. **Implementación:** parcial; consultar [estado real](../implementation/IMPLEMENTATION-STATUS.md).

## 1. Propósito

Definir cómo una organización gobierna el trabajo desde una solicitud hasta un resultado aceptado. NEXUS es una plataforma de control y ejecución de trabajo asistido por IA; no sustituye el juicio, la responsabilidad ni las aprobaciones de las personas.

## 2. Ciclo de vida de extremo a extremo

1. **Intake:** registrar solicitante, necesidad, contexto, clasificación, urgencia y resultado esperado.
2. **Definition:** crear o actualizar una definición de proyecto versionada; explicitar alcance, exclusiones, restricciones, riesgos, presupuesto y aceptación.
3. **Approval:** validar propietario, presupuesto, datos, políticas y permisos requeridos.
4. **Planning:** generar una misión y un DAG versionado; cada tarea declara entradas, salida, responsable, dependencias, límites y criterios.
5. **Dispatch:** seleccionar actor humano o agente compatible. La compatibilidad técnica no concede autorización.
6. **Execution:** crear un intento aislado con versiones y límites fijados; toda interacción con modelos y herramientas pasa por gateways.
7. **Verification:** validar schemas, evidencia, calidad, policy y aceptación humana cuando corresponda.
8. **Delivery:** publicar artefactos con permisos, hashes, procedencia y vínculo a la misión.
9. **Learning:** proponer mejoras a skills, plantillas o políticas sin modificar automáticamente artefactos aprobados.
10. **Closeout:** cerrar misión, reconciliar costes, registrar auditoría y conservar datos según retención.

## 3. Responsabilidades humanas

| Rol | Responsabilidad | No puede delegar implícitamente |
|---|---|---|
| Organization Owner | Identidad, límites organizacionales y proveedores | Aprobación de acciones de proyecto |
| Project Owner | Alcance, presupuesto y aceptación final | Riesgo de negocio |
| Project Manager | Plan, dependencias, coordinación y seguimiento | Autorización de permisos |
| Agent Builder | Manifiestos, skills y evaluaciones | Aprobación de publicación |
| Operator | Salud de workers, colas y recuperación | Cambiar evidencia o auditoría |
| Reviewer | Calidad y evidencia de entregables | Autorización técnica |
| Security/Auditor | Revisión independiente y controles | Operación diaria del runtime |
| Contributor | Trabajo humano asignado | Permisos fuera de su scope |

Los roles son perfiles de responsabilidad. Su traducción a RBAC/ABAC debe ser explícita y verificable.

## 4. Objetos de gobierno

Toda misión debe referenciar: proyecto y snapshot; actor solicitante; plan y versión; tareas; versiones de agentes, skills, tools y perfiles de modelo; policy aplicable; approvals; presupuesto; ejecuciones; artefactos; evidencia; y decisión de aceptación.

## 5. Criterios de aceptación de negocio

La misión no se cierra solo porque el agente haya terminado. Debe satisfacer criterios verificables, entregar artefactos accesibles al destinatario, resolver approvals, reconciliar efectos externos y registrar resultado y coste. Los criterios subjetivos requieren un reviewer humano identificado.

## 6. Excepciones y escalamiento

Las excepciones deben tener motivo, alcance, propietario, riesgo, controles compensatorios, vencimiento y evidencia. No se admiten excepciones silenciosas ni permanentes. Un bloqueo de seguridad prevalece sobre disponibilidad o conveniencia.

## 7. Métricas de producto

Medir tiempo a primer resultado verificable, tasa de aceptación en primera revisión, coste por resultado aceptado, porcentaje de tareas con evidencia completa, tasa de retrabajo, intervenciones humanas por nivel de riesgo y satisfacción del propietario. Definir metas después de obtener línea base; no inventar objetivos numéricos sin datos.

## 8. Límites

NEXUS no garantiza corrección semántica por el mero hecho de validar un schema; la evaluación de calidad debe ser específica al dominio. La responsabilidad final de decisiones de negocio, legales, financieras o de seguridad permanece en los actores autorizados.
