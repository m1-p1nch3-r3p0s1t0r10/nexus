# Despliegue

**Estado:** guía de despliegue objetivo y desarrollo local. La topología desplegada actualmente se limita al Compose descrito en este documento y en Implementation Status.

## Entornos
`local`, `test`, `staging`, `production`.

## Servicios locales
El Compose observado incluye `api`, `postgres`, `redis` y `qdrant`. No incluye `worker` ni `migrate`; ambos son componentes objetivo pendientes. Model gateway, observabilidad avanzada y runtime GPU también son capacidades futuras, no perfiles actualmente disponibles.

## Variables

Configuración del backend presente en `.env.example` y `apps/api/app/core/config.py`:

- `APP_NAME`, `APP_ENV`, `API_V1_PREFIX`
- `DATABASE_URL`, `REDIS_URL`, `QDRANT_URL`, `CORS_ORIGINS`

`NEXUS_API_HOST`, `NEXUS_API_PORT` y `LOG_LEVEL` no están definidos por el `Settings` actual; no configurarlos como si fueran opciones soportadas. El host/puerto de Uvicorn se definen en el comando del contenedor. Los secretos reales deben permanecer fuera del repositorio.

## Backups
PostgreSQL diario y antes de migraciones; pruebas de restauración. Qdrant reconstruible desde memoria canónica; snapshots aceleran recuperación. Redis no almacena estado único. Artefactos respaldados según criticidad.

## Releases
Migraciones compatibles, backup, health/readiness, rollback documentado, imágenes fijadas y revisión de vulnerabilidades.

## Perfiles y disponibilidad
El despliegue inicial sigue siendo local con Docker Compose. Los perfiles VPS/cloud y operación 24/7 son opciones posteriores, sujetas a dimensionamiento, coste, seguridad, backups y monitoreo. No se presupone que un VPS económico pueda ejecutar simultáneamente todos los modelos, workers y bases de datos. Separar el Control Plane de nodos de inferencia cuando sea necesario.

Los canales, conectores y runtimes opcionales se habilitan por perfil/configuración; no deben ser dependencias obligatorias para iniciar Kernel y Task Manager.


## Migraciones de esquema y compatibilidad de releases

**Estado actual:** `pyproject.toml` y `requirements.txt` declaran Alembic (rango `>=1.13,<2.0`). Sin embargo, el árbol inspeccionado no contiene configuración Alembic, revisiones versionadas, comando migrator ni job de migración; el startup de API ejecuta SQLAlchemy `create_all()`. La dependencia declarada no demuestra que Alembic esté configurado o se use. No existe todavía un proceso de migración versionado y controlado; `create_all()` no sustituye migraciones ni gestiona cambios destructivos, backfills o compatibilidad.

### Contrato objetivo de migración

1. Cada cambio de esquema debe incluir una revisión versionada, revisada y ligada al commit de aplicación. La base registra una única revisión vigente; el despliegue informa revisión esperada y aplicada.
2. Un único migrator por base/entorno ejecuta cambios. Debe adquirir un lock de migración (por ejemplo, advisory lock PostgreSQL), verificar precondiciones, registrar inicio/fin y fallar de forma visible ante drift. No ejecutar migraciones concurrentemente desde cada réplica API.
3. La migración debe ser determinista, idempotente frente a reintentos seguros y observable. Las operaciones no transaccionales deben identificarse explícitamente y tener pasos de recuperación propios.
4. La estrategia por defecto es **expand → migrate/backfill → switch → contract**:
   - Expand: añadir estructuras compatibles, nullable/defaults seguros e índices sin bloquear escrituras más de lo aceptable.
   - Migrate/backfill: transformar datos por lotes reanudables, con checkpoint, límites, métricas y verificación de conteos/invariantes.
   - Switch: desplegar código que lee/escribe el nuevo formato y verificarlo antes de cambiar autoridad.
   - Contract: eliminar columnas/constraints antiguas solo después de demostrar que ninguna versión activa las necesita.
5. Durante despliegues rolling, la matriz de compatibilidad debe declarar qué versiones de aplicación leen/escriben cada revisión de esquema. No arrancar una versión que requiera un esquema futuro ni permitir que código antiguo escriba formatos incompatibles.
6. Los cambios de enums, constraints, índices, claves, datos tenant-scoped y formatos serializados requieren plan explícito de compatibilidad y backfill. Evitar locks largos; usar operaciones concurrentes cuando PostgreSQL lo requiera y el runner soporte el modo no transaccional.
7. Las revisiones deben incluir pruebas desde base vacía y upgrade desde la revisión soportada anterior con datos representativos; comprobar downgrade solo si está expresamente diseñado y probado. Añadir pruebas de lock contention, timeout, interrupción/reanudación y drift.
8. El pipeline de release ejecuta migrator como etapa separada antes de activar código dependiente; valida backup recuperable, compatibilidad, revisión aplicada, smoke tests y readiness. Si falla, bloquear promoción y conservar evidencia.

Alembic ya está declarado como dependencia del proyecto; no debe describirse como ausente del manifiesto. Su configuración, revisiones, runner, políticas y uso efectivo siguen sin existir en el baseline inspeccionado. La decisión de utilizarlo como mecanismo oficial requiere confirmar ADR/owner y completar configuración, pruebas y gates; no confundir dependencia declarada con migraciones operativas.

### Rollback y recuperación

- **Rollback de aplicación:** volver al binario anterior solo si el esquema expandido es backward-compatible con ese binario y no se han eliminado/transformado datos que necesite.
- **Rollback de migración:** no asumir que existe un downgrade seguro. Las revisiones destructivas o con pérdida de información no se revierten automáticamente. Preferir una nueva migración forward-fix compensatoria.
- **Backfill parcial:** detener el job, preservar checkpoint y métricas, corregir el defecto y reanudar idempotentemente; no restaurar una copia antigua de DB para corregir un lote parcial sin análisis de efectos concurrentes.
- **Contract/destructive change:** exigir ventana aprobada, backup/PITR validado, inventario de consumidores, verificación de retención y plan de recuperación. Si no hay reversión lógica segura, el rollback es restore/PITR coordinado con reconciliación de efectos posteriores.
- **Drift o revisión desconocida:** fail closed; no auto-marcar como aplicada ni ejecutar `create_all()` para “reparar” el esquema.

### Evidencia de cierre

S01 no se cierra hasta demostrar migración inicial reproducible, upgrade desde revisión previa, compatibilidad de versión N/N-1 durante despliegue, migrator single-writer, backfill reanudable, bloqueo por drift, rollback de aplicación compatible y forward-fix de una migración fallida. Registrar commit, revisión de esquema, dataset sintético, duración, locks, checksums/conteos, resultado y aprobadores.

Estos contratos son objetivo. No prueban que el baseline tenga migraciones, rollback, runner, PITR ni pruebas de compatibilidad.
