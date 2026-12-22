# NEXUS AI — Definición integral

**Versión:** 1.0.0 · **Estado:** Definición objetivo · **Tipo:** Agent Operating System

NEXUS AI administra el ciclo completo de trabajo de agentes: definición de proyectos, misiones, planificación, tareas, asignación, ejecución controlada, validación, memoria y auditoría. No es un chatbot ni un conjunto de prompts: es una plataforma de control, coordinación, ejecución y gobierno.

## Decisiones acordadas
- Monorepo único.
- Python + FastAPI.
- PostgreSQL como fuente de verdad; Redis para coordinación/caché; Qdrant para índices vectoriales.
- Docker Compose local primero.
- Prioridad: Kernel + Agent Manager + Task Manager.
- Arquitectura desacoplada de frameworks, proveedores y runtimes.

La descripción de Redis como coordinación/caché y Qdrant como índice vectorial expresa la arquitectura objetivo. En el baseline actual ambos servicios se incluyen en Compose y se consultan desde health checks; no hay colas/locks de dominio en Redis ni embeddings/retrieval vectorial de negocio en Qdrant.

## Principios
1. El Kernel es autoridad sobre estados, contratos y políticas.
2. Los agentes no son propietarios del estado global.
3. Toda ejecución es identificable, trazable, limitada y recuperable.
4. Denegación por defecto y mínimo privilegio.
5. Toda salida es no confiable hasta validarse.
6. La memoria conserva procedencia, alcance, confianza y retención.
7. PostgreSQL es canónico; Redis/Qdrant no sustituyen la base transaccional.
8. No marcar una capacidad como verificada sin evidencia.

## Lectura recomendada
1. `docs/PROJECT-CHARTER.md`
2. `docs/PRODUCT-REQUIREMENTS.md`
3. `docs/architecture/SYSTEM-ARCHITECTURE.md`
4. `docs/domain/DOMAIN-MODEL.md`
5. `docs/agents/AGENT-SYSTEM.md`
6. `docs/memory/MEMORY-ARCHITECTURE.md`
7. `docs/governance/SECURITY-AND-POLICIES.md`
8. `docs/delivery/ROADMAP.md`

## Gobierno documental

La cobertura, responsables funcionales y estado de revisión de cada documento se controlan en `docs/governance/DOCUMENT-CONTROL-REGISTER.md`. La auditoría automática se ejecuta con `python scripts/audit_docs.py` desde la raíz del repositorio. Un check verde no sustituye la revisión semántica ni la verificación de enlaces externos.

## Estado
Esta documentación especifica el producto objetivo. No afirma que todos los módulos estén implementados. Cada requisito debe tener estado `planned`, `in_progress`, `implemented` o `verified`, con evidencia para `verified`.
