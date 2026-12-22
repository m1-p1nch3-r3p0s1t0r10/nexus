# Project Charter — NEXUS AI

**Estado:** charter del producto objetivo. El alcance descrito aquí es la dirección aprobada del producto; no es un inventario de capacidades implementadas. Para el estado del código, consultar [Implementation Status](implementation/IMPLEMENTATION-STATUS.md).

## Resumen

NEXUS AI es un sistema operativo modular para administrar proyectos realizados por personas y agentes de IA. Su objetivo es convertir objetivos en misiones y tareas, asignar agentes especializados, controlar ejecuciones, validar resultados y conservar memoria institucional.

## Problema

Los agentes actuales suelen tener prompts, contexto, tareas, memoria, herramientas y permisos fragmentados. Se pierde trazabilidad, el estado se vuelve inconsistente, los costes no se controlan y cambiar de framework implica reescribir lógica.

## Visión

Una plataforma extensible donde humanos y equipos de agentes colaboran en proyectos complejos con objetivos verificables, memoria persistente, seguridad y auditoría.

## Objetivos de producto

- Definir y versionar proyectos.
- Crear misiones medibles y descomponerlas en tareas dependientes.
- Registrar agentes, capacidades, skills, modelos, herramientas y límites.
- Asignar trabajo por capacidades, políticas y disponibilidad.
- Ejecutar en runtimes aislados.
- Administrar modelos locales y comerciales mediante adaptadores.
- Gestionar memoria de proyecto, agente y ejecución.
- Controlar permisos, aprobaciones, presupuestos y auditoría.
- Recuperar ejecuciones después de fallos.

## Objetivos técnicos

API-first, contratos tipados, arquitectura modular, PostgreSQL transaccional, Redis efímero, Qdrant vectorial, Docker Compose para desarrollo local, observabilidad y adaptadores intercambiables.

## MVP objetivo (no equivale al baseline actual)

El MVP objetivo contempla proyectos y versiones; registro de agentes; misiones y tareas con DAG acíclico; Kernel de estados; asignación básica; memoria de proyecto/ejecución; API REST; persistencia PostgreSQL; servicios derivados Redis/Qdrant según capacidades habilitadas; auditoría y ejecución local mediante Docker.

La implementación actual es más limitada: no tiene versiones inmutables de proyecto/agente, detección de ciclos, ejecución agentic, migraciones Alembic configuradas ni enforcement de seguridad. Consultar [Implementation Status](implementation/IMPLEMENTATION-STATUS.md).

## No objetivos iniciales

No reemplaza un sistema operativo general; no ejecuta código arbitrario sin sandbox; no entrena modelos fundacionales; no permite autonomía irrestricta; no requiere Kubernetes; no permite autoasignación de permisos ni autoaprobación.

## Actores

Owner, Project Manager, Operator, Developer, Auditor, Agent y Service Account.

## Métricas de éxito objetivo

- Cada misión/tarea tiene ID, estado persistido y criterios verificables.
- Cada ejecución registra agente/versión, modelo, runtime y correlación.
- Ninguna herramienta se ejecuta sin autorización.
- Reintentos no duplican efectos externos.
- Coste, tokens, latencia y fallos son medibles.
- Un runtime nuevo se integra sin cambiar el dominio.

Estas métricas requieren componentes aún no implementados; no se reportan como resultados actuales.

## Restricciones y supuestos

El entorno inicial es local. La GPU es opcional para el Kernel. Proveedores externos pueden tener costes y requerir credenciales. PostgreSQL es fuente de verdad; Qdrant es índice reconstruible; Redis no contiene estado único.

## Riesgos

Loops, prompt injection, pérdida de estado, duplicación de acciones, costes, contaminación de memoria, acoplamiento tecnológico y exposición de secretos. Mitigaciones objetivo: límites, aislamiento, idempotencia, provenance, adaptadores y secret manager.
