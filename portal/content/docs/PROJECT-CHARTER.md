# Project Charter — NEXUS AI

## Resumen
NEXUS AI es un sistema operativo modular para administrar proyectos realizados por personas y agentes de IA. Convierte objetivos en misiones y tareas, asigna agentes especializados, controla ejecuciones, valida resultados y conserva memoria institucional.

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
API-first, contratos tipados, arquitectura modular, PostgreSQL transaccional, Redis efímero, Qdrant vectorial, Docker Compose, observabilidad y adaptadores intercambiables.

## MVP
Proyectos y versiones; registro de agentes; misiones y tareas con DAG; Kernel de estados; asignación básica; memoria de proyecto/ejecución; API REST; PostgreSQL, Redis y Qdrant; auditoría básica; Docker local.

## No objetivos iniciales
No reemplaza un SO general; no ejecuta código arbitrario sin sandbox; no entrena modelos fundacionales; no permite autonomía irrestricta; no requiere Kubernetes; no permite autoasignación de permisos ni autoaprobación.

## Actores
Owner, Project Manager, Operator, Developer, Auditor, Agent y Service Account.

## Métricas de éxito
- Cada misión/tarea tiene ID, estado persistido y criterios verificables.
- Cada ejecución registra agente/versión, modelo, runtime y correlación.
- Ninguna herramienta se ejecuta sin autorización.
- Reintentos no duplican efectos externos.
- Coste, tokens, latencia y fallos son medibles.
- Un runtime nuevo se integra sin cambiar el dominio.

## Restricciones y supuestos
El entorno inicial es local. La GPU es opcional para el Kernel. Proveedores externos pueden tener costes y requerir credenciales. PostgreSQL es fuente de verdad; Qdrant es índice reconstruible; Redis no contiene estado único.

## Riesgos
Loops, prompt injection, pérdida de estado, duplicación de acciones, costes, contaminación de memoria, acoplamiento tecnológico y exposición de secretos. Mitigaciones: límites, aislamiento, idempotencia, provenance, adaptadores y secret manager.
