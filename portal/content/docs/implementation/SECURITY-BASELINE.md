# Baseline de seguridad

Estado actual: entorno local de desarrollo. No exponer a Internet.

Antes de producción: autenticación OIDC, autorización RBAC/ABAC, aislamiento multi-tenant y RLS, secretos gestionados, TLS, sandbox por ejecución, límites de CPU/RAM/tiempo, red saliente denegada por defecto, escaneo de artefactos, validación de entradas, protección contra prompt injection, aprobación humana para side effects, rate limits, auditoría append-only, backups y restauración probada.

Los manifiestos incluidos describen permisos deseados; todavía no constituyen una sandbox real. El runtime debe hacer cumplir los permisos fuera del proceso del LLM.
