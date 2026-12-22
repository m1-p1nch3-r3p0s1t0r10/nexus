# Matriz de trazabilidad

**Regla:** esta matriz enlaza requisitos con entregas y evidencia esperada. No indica que un sprint o capacidad esté terminado. La evidencia real debe registrar commit, workflow, entorno y resultado.

| Requisito/capacidad | Dominio | Sprint objetivo | Evidencia de aceptación |
|---|---|---:|---|
| FR-PRJ | Project | S02 | API, migraciones, snapshots y pruebas |
| FR-AGT | Agent | S03 | Manifiestos, versionado, schema y publicación |
| FR-TSK | Mission/Task | S04 | DAG, estados, asignación y retries |
| FR-MEM / FR-GOV-005 | Memory/Data | S05 | Scope, provenance, clasificación, retención y borrado |
| FR-EXE-005/006 | Runtime | S06 | Schemas, Native Runtime, adapter y suite de conformidad |
| FR-EXE-007/008 | Execution | S06–S07 | Worker, lease, fencing, sandbox y recuperación |
| FR-TOL | Tool | S09 | Schemas, policy, idempotencia y audit |
| FR-GOV-001/002/004/006 | Governance | S09/S12 | Audit, deny-by-default, approvals y tests cross-tenant |
| FR-QLT | Quality | S10 | Datasets, rúbricas, regresión y safety tests |
| FR-OBS / FR-OPS | Operations | S10/S12 | Métricas, trazas, alertas, restore drill y runbooks |
| FR-UX / FR-DEV | Experience | S11 | Flujos UI/SDK/CLI y pruebas de autorización |
| NFR | Cross-cutting | S01–S12 | Evidencia por requisito y release gate |
| Data governance | Privacy | S05/S12 | Matriz de clasificación, retención y borrado coordinado |
| API/event contracts | Platform | S01/S07/S11 | OpenAPI, schemas, compatibilidad, dedupe y webhook tests |
| Integration lifecycle | Extensibility | S06–S11 | Descriptor, SBOM, conformidad, security review y disable plan |

## Estados de trazabilidad

- `unmapped`: requisito sin componente o entrega asignada.
- `planned`: asignación definida, sin trabajo iniciado.
- `in_progress`: existe PR/rama o trabajo activo.
- `implemented`: código integrado.
- `verified`: criterios probados con evidencia reproducible.
- `blocked`: impedimento y condición de desbloqueo documentados.

La existencia de una fila, un documento o una prueba no cambia automáticamente el estado. Actualizar esta matriz cuando se aprueben requisitos, se cierre un sprint o cambie la arquitectura.
