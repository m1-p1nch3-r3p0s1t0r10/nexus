# Desarrollo local

1. Copia `.env.example` a `.env`.
2. `docker compose up --build -d`.
3. Abre `http://localhost:8000/docs`.
4. `docker compose logs -f api` para logs.
5. `docker compose down` para detener; `docker compose down -v` elimina volúmenes y datos.

La API crea tablas al iniciar por conveniencia de desarrollo. Antes de producción, usar Alembic y migraciones revisadas. No usar las contraseñas de ejemplo fuera de local.
