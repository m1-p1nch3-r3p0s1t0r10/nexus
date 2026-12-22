# Registro de ejecución de sprint

**Tipo:** plantilla de trabajo. **Uso:** copiar y completar con datos aprobados; no constituye un artefacto aprobado ni concede permisos.

- Sprint: `Sxx — nombre`
- Periodo: `YYYY-MM-DD` a `YYYY-MM-DD`
- Responsable: `rol/persona`
- Estado: `planned | in_progress | blocked | verified`
- Commit SHA: `sha`
- Pull Request: `URL`
- Workflow / run: `URL`

## Objetivo y alcance

- Objetivo: `...`
- Requisitos/IDs: `...`
- Fuera de alcance: `...`

## Criterios de aceptación y evidencia

| ID | Criterio verificable | Prueba/comando | Resultado | Evidencia | Estado |
|---|---|---|---|---|---|
| AC-01 | `...` | `...` | `...` | `URL o artefacto` | `passed/failed/not_run` |

## Seguridad y arquitectura

- Invariantes revisados: `...`
- Amenazas/riesgos revisados: `...`
- Permisos y límites: `...`
- Revisión independiente requerida/completada: `...`

## Calidad

- Tests: `comando, total, aprobados/fallidos`
- Lint/typecheck/build: `...`
- Migraciones/compatibilidad: `...`
- Pruebas negativas/concurrencia/recuperación: `...`

## Documentación y operación

- Documentos actualizados: `...`
- Configuración/secrets: `...`
- Observabilidad/runbook: `...`
- Rollback/restore: `...`

## Defectos y riesgos residuales

| Riesgo/defecto | Severidad | Mitigación | Responsable | Fecha objetivo |
|---|---|---|---|---|
| `...` | `...` | `...` | `...` | `...` |

## Decisión de cierre

- [ ] Todos los criterios tienen evidencia reproducible.
- [ ] No quedan bloqueadores críticos/altos sin excepción aprobada.
- [ ] `IMPLEMENTATION-STATUS.md` refleja el estado real.
- [ ] Changelog y contratos/documentación están actualizados.
- [ ] Release gate aplicable evaluado por separado.

**Decisión:** `verified | blocked | carry_over`

**Aprobador y fecha:** `...`