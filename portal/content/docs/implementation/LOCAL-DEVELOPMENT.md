# Desarrollo local

1. Copia `.env.example` a `.env`.
2. Ejecuta `docker compose up --build -d`.
3. Abre `http://localhost:8000/docs`.
4. Usa `docker compose logs -f api` para consultar logs.
5. Ejecuta `docker compose down` para detener servicios; `docker compose down -v` elimina volúmenes y datos.

## Base de datos y esquema

La API ejecuta `Base.metadata.create_all(bind=engine)` durante el startup. Esto es una comodidad de desarrollo y no una estrategia de migración de producción.

Aunque Alembic figura como dependencia en `pyproject.toml`, el repositorio inspeccionado no contiene `alembic.ini`, scripts de migración ni servicio migrator en Compose. Antes de compartir o desplegar el backend se debe implementar un flujo de migraciones revisadas, probar upgrade desde cero y desde la versión soportada y retirar `create_all()` del startup productivo.

## Seguridad local

El Compose enlaza los puertos a localhost. Mantén ese límite; no expongas API, PostgreSQL, Redis o Qdrant a Internet. No uses las contraseñas de ejemplo fuera de local y no versionees `.env`.
