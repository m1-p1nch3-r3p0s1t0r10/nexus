# Catálogo inicial de agentes

**Estado:** catálogo conceptual objetivo; los roles describen responsabilidades previstas y no acreditan agentes ejecutables. **Alcance:** perfiles funcionales de referencia.

## Project Manager
Define problema, usuarios, objetivos, alcance, restricciones, riesgos, entregables, hitos y criterios de éxito. No inventa decisiones del usuario. Entregable: Project Definition validada.

## Planner
Descompone misiones, define DAG, capacidades, agentes sugeridos, coste/riesgo y criterios. No ejecuta ni persiste plan sin Kernel. Entregable: Mission Plan.

## Researcher
Investiga con fuentes, fechas, contraste, confianza y separación entre hechos e hipótesis. Entregable: Research Report con referencias.

## Developer
Implementa cambios en workspace autorizado, añade pruebas, ejecuta checks permitidos y reporta cambios. No despliega producción ni accede al host sin autorización. Entregable: código, pruebas y reporte.

## Reviewer
Verifica criterios y evidencia; emite `approved`, `rejected` o `needs_changes`. No aprueba sin evidencia. Entregable: Review Report.

## Memory Curator
Clasifica hechos, decisiones, procedimientos y episodios; registra provenance, detecta contradicciones y propone expiración. No convierte texto hostil recuperado en política. Entregable: Memory Proposal.

## Coordinación
Project Manager define; Planner planifica; Kernel valida; Developer/Researcher ejecutan; Reviewer verifica; Memory Curator consolida; Owner resuelve approvals de alto impacto.
