# Project Definition — NEXUS AI

Este archivo es el punto de entrada a la definición vigente del proyecto. Para evitar divergencias, la especificación normativa está dividida en documentos especializados.

## Identidad
- Nombre: NEXUS AI
- Tipo: Agent Operating System / plataforma de orquestación agentic
- Repositorio: monorepo
- Estado: definición y construcción incremental
- Prioridad actual: Kernel, Agent Manager y Task Manager

## Problema y visión
Los agentes suelen operar con contexto, memoria, herramientas, permisos y tareas fragmentados. NEXUS AI centraliza contratos, estado, coordinación, ejecución, memoria y gobierno para permitir colaboración humano-agente con resultados verificables.

## Alcance MVP
- Definición/versionado de proyectos.
- Registro y versionado de agentes.
- Misiones, tareas y dependencias DAG.
- Kernel como autoridad de estados.
- Asignación básica y ejecución controlada.
- Memoria canónica y recuperación inicial.
- API FastAPI y PostgreSQL, Redis, Qdrant.
- Auditoría básica y Docker Compose local.

## Restricciones
- Monorepo único.
- PostgreSQL es la fuente de verdad.
- Redis no guarda estado único.
- Qdrant es reconstruible.
- Frameworks, modelos y runtimes se integran mediante adaptadores.
- Denegación por defecto y mínimo privilegio.
- Sin Kubernetes en la primera entrega.

## Documentos normativos
- [Project Charter](PROJECT-CHARTER.md)
- [Requisitos del producto](PRODUCT-REQUIREMENTS.md)
- [Matriz de trazabilidad](REQUIREMENT-TRACEABILITY.md)
- [Arquitectura](architecture/SYSTEM-ARCHITECTURE.md)
- [Stack](architecture/TECHNICAL-STACK.md)
- [Decisiones](architecture/ADRS.md)
- [Dominio](domain/DOMAIN-MODEL.md)
- [Agentes](agents/AGENT-SYSTEM.md)
- [Roadmap](delivery/ROADMAP.md)
- [Seguridad](governance/SECURITY-AND-POLICIES.md)

## Criterio de verdad
Ante discrepancias, las decisiones aceptadas en ADR y los requisitos versionados prevalecen sobre ejemplos o documentos de referencia. Las propuestas futuras deben identificarse como propuestas y aprobarse antes de convertirse en compromiso.
