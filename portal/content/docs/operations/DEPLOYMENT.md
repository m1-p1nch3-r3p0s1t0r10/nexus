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
