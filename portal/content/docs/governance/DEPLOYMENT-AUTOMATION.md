# Automatización de autenticación y despliegue del portal

## Propósito

Documentar el flujo operativo que conecta GitHub OAuth, GitHub Actions y Vercel para proteger el portal documental de NEXUS AI, validar su configuración y mantener las variables de Production sincronizadas sin almacenar credenciales en el repositorio.

Este procedimiento cubre únicamente el portal Next.js. No despliega ni habilita por sí mismo el backend FastAPI, los workers, PostgreSQL, Redis, Qdrant ni el runtime de agentes.

## Arquitectura del flujo

```text
GitHub OAuth App
  └─ Client ID / Client Secret + callback URL
       │
       ▼
GitHub Actions Repository Secrets
  ├─ Portal Auth Secrets Validation
  │    └─ valida variables → npm install → npm run check → npm run build
  │
  └─ Sync GitHub Secrets to Vercel
       └─ Vercel REST API (upsert)
            └─ Vercel Project / Production Environment
                 └─ nuevo deployment para aplicar los cambios
```

GitHub Actions actúa como plano de validación y como origen de configuración. Vercel almacena las variables cifradas de producción y ejecuta el portal. Los valores no deben pasar por commits, archivos versionados, artefactos ni logs.

## Componentes y responsabilidades

| Componente | Responsabilidad |
|---|---|
| GitHub OAuth App | Identidad del proveedor OAuth y callback autorizado. |
| Auth.js | Flujo OAuth, sesión JWT y callback del portal. |
| `GITHUB_ALLOWED_USERS` | Allowlist de logins GitHub autorizados; autenticarse no implica autorización. |
| GitHub Actions Secrets | Almacén de entrada para CI y sincronización. |
| `portal-auth-secrets.yml` | Comprueba presencia de configuración y valida type check/build. |
| `vercel-env-sync.yml` | Crea o actualiza variables del entorno Production en Vercel. |
| Vercel | Almacena variables de entorno y sirve deployments del portal. |

## Variables y clasificación

| Variable | GitHub Actions Secret | Vercel Production | Tipo en Vercel | Uso |
|---|---:|---:|---|---|
| `GITHUB_CLIENT_ID` | Sí | Sí | encrypted | Identificador de la OAuth App. |
| `GITHUB_CLIENT_SECRET` | Sí | Sí | encrypted | Credencial privada OAuth. |
| `AUTH_SECRET` | Sí | Sí | encrypted | Firma/cifrado de sesiones Auth.js. |
| `AUTH_URL` | Sí | Sí | encrypted | URL canónica pública del portal. |
| `GITHUB_ALLOWED_USERS` | Sí | Sí | encrypted | Logins permitidos separados por coma. |
| `AUTH_TRUST_HOST` | No; se define en workflow | Sí | plain | Confianza en el host reenviado por la plataforma. |
| `VERCEL_TOKEN` | Sí | No | — | Autenticación del workflow ante la API de Vercel. |

Aunque Client ID, AUTH_URL y allowlist no siempre se consideran secretos criptográficos, el flujo los mantiene en GitHub Actions Secrets y los sincroniza como `encrypted` para tener una única fuente operativa y evitar exponer configuración en logs. `AUTH_TRUST_HOST` no es secreto y se define como `plain`.

## Configuración inicial paso a paso

### 1. Crear o revisar la GitHub OAuth App

En GitHub abre **Settings → Developer settings → OAuth Apps** y crea o selecciona la aplicación de NEXUS.

Configura:
- **Homepage URL:** URL estable del portal.
- **Authorization callback URL:** `<AUTH_URL>/api/auth/callback/github`.

Para desarrollo local:
- Homepage: `http://localhost:3000`
- Callback: `http://localhost:3000/api/auth/callback/github`

Para Production, el callback debe usar exactamente el dominio público configurado en `AUTH_URL`. La URL callback no debe contener comodines.

Guarda el Client ID y genera un Client Secret. No pegues credenciales en issues, Pull Requests, chat, documentación ni archivos versionados.

### 2. Preparar los secretos del repositorio

En GitHub abre:

**Repository → Settings → Secrets and variables → Actions → Repository secrets**

Crea estos secretos con los nombres exactos:

1. `GITHUB_CLIENT_ID`
2. `GITHUB_CLIENT_SECRET`
3. `AUTH_SECRET`
4. `AUTH_URL`
5. `GITHUB_ALLOWED_USERS`

Genera un `AUTH_SECRET` robusto, por ejemplo:

```bash
openssl rand -base64 32
```

En `GITHUB_ALLOWED_USERS`, usa los logins de GitHub separados por comas, sin asumir que cualquier usuario autenticado está autorizado. Una lista vacía debe denegar el acceso.

Añade también:

6. `VERCEL_TOKEN`

Crea el token desde **Vercel → Account Settings → Tokens** y limita su alcance y duración a lo necesario. El token debe tener acceso al proyecto NEXUS del equipo propietario. No lo guardes en el repositorio, en `.env`, ni lo compartas por chat.

### 3. Configuración local

Desde `portal/`:

```bash
cp .env.example .env
```

Completa las variables locales en `portal/.env`. Este archivo es solo para desarrollo y no debe versionarse. Para local, utiliza el callback localhost de la OAuth App correspondiente. Si se utiliza una OAuth App separada para desarrollo y producción, conserva credenciales y callbacks independientes.

Ejecuta:

```bash
npm install
npm run check
npm run build
npm run dev
```

### 4. Configurar Vercel

El proyecto Vercel de NEXUS se identifica en el workflow mediante:
- Project ID: `prj_zp4dm6t9RctaL2mFnFd09Uq4cXEH`
- Team ID: `team_96QeO7WBav6SI0KEQ5QD70sN`

No cambies esos identificadores salvo que el proyecto o equipo Vercel se migre. La protección SSO/Deployment Protection existente es una capa independiente; no debe deshabilitarse como parte de este procedimiento.

## Workflows de GitHub Actions

### Validación del portal: `.github/workflows/portal-auth-secrets.yml`

Responsabilidades:
1. Se ejecuta en `push` a `main` cuando cambian archivos de `portal/**` o el propio workflow.
2. También admite ejecución manual mediante `workflow_dispatch`.
3. Inyecta los cinco secretos OAuth como variables de entorno del job.
4. Comprueba que estén presentes sin imprimir sus valores.
5. Configura Node.js 22.
6. Instala dependencias.
7. Ejecuta `npm run check`.
8. Ejecuta `npm run build`.

Si falta una variable, el job falla mostrando únicamente el nombre de la variable ausente. Este workflow valida y compila; no publica ni sincroniza secretos con Vercel.

### Sincronización Vercel: `.github/workflows/vercel-env-sync.yml`

Responsabilidades:
1. Se ejecuta manualmente mediante `workflow_dispatch`.
2. También se ejecuta en `push` a `main` cuando cambia el propio archivo de workflow.
3. Comprueba la presencia de `VERCEL_TOKEN` y los cinco valores OAuth.
4. Llama a la API de Vercel para crear o actualizar las variables (`upsert=true`).
5. Configura los cinco valores OAuth como `encrypted` y `AUTH_TRUST_HOST=true` como `plain`.
6. Limita el target de las variables a `production`.
7. Informa del resultado y cantidad de variables sin mostrar sus valores.

El workflow no modifica Preview ni Development. Las URLs de callback OAuth son dependientes del entorno y deben configurarse de forma deliberada; copiar automáticamente el `AUTH_URL` de Production a Preview puede producir callbacks inválidos.

## Procedimiento de publicación

Una vez que los cambios de autenticación y workflows estén integrados en `main`:

1. Confirma que los seis GitHub Actions Secrets están creados.
2. Ejecuta **Actions → Portal Auth Secrets Validation → Run workflow** y verifica que el job termine correctamente.
3. Ejecuta **Actions → Sync GitHub Secrets to Vercel → Run workflow**.
4. Verifica que la sincronización termine correctamente.
5. Inicia un nuevo deployment de Production en Vercel para que el runtime reciba las variables actualizadas.
6. Comprueba el login GitHub, callback, acceso de un usuario permitido y denegación de un usuario no incluido en la allowlist.
7. Verifica el logout y el acceso directo a rutas protegidas.

La sincronización de variables no equivale a un deployment. El workflow actual no inicia automáticamente un nuevo deployment después del upsert.

## Estado operativo y dependencias pendientes

El flujo descrito está implementado en la rama de trabajo asociada al PR **#5 — `feat/docs-github-oauth`**. La integración requiere que dicho PR sea revisado e integrado en `main` antes de que los workflows estén disponibles en la rama de producción.

La configuración del secreto `VERCEL_TOKEN` es una acción manual del administrador del repositorio. Hasta que se cree y agregue:
- la validación de OAuth puede ejecutarse si los cinco secretos OAuth están presentes;
- la sincronización Vercel fallará en su validación inicial;
- no debe afirmarse que las variables están sincronizadas ni que Production fue actualizado.

No se considera completado el despliegue de autenticación hasta que se verifique un deployment posterior a la sincronización y se prueben los flujos de acceso.

## Seguridad, rotación y recuperación

- Nunca imprimas valores de secretos ni uses comandos de depuración que los expandan.
- No uses `echo $SECRET`, volcados de entorno, `set -x` ni artefactos con archivos de configuración.
- Mantén `.env` fuera de Git y no incluyas secretos en imágenes Docker.
- Usa tokens Vercel de mínimo privilegio y revócalos al dejar de necesitarlos.
- Ante exposición, rota inmediatamente el Client Secret OAuth, `AUTH_SECRET` y `VERCEL_TOKEN`; actualiza los GitHub Actions Secrets y vuelve a ejecutar la sincronización.
- Rotar `AUTH_SECRET` invalida sesiones existentes; informa de ese efecto operativo.
- Para revocar a un usuario, retíralo de `GITHUB_ALLOWED_USERS`, sincroniza y despliega de nuevo.
- Conserva GitHub branch protection y revisiones antes de integrar cambios de autenticación o workflows.
- No compartas secretos en Pull Request, comentarios, capturas ni mensajes.
- La protección SSO de Vercel permanece independiente y no debe deshabilitarse para resolver errores OAuth.

## Diagnóstico

| Síntoma | Posible causa | Acción |
|---|---|---|
| Validation workflow indica secreto ausente | Nombre incorrecto o secreto no configurado | Revisar Repository Secrets y coincidencia exacta del nombre. |
| OAuth devuelve callback mismatch | Callback URL y `AUTH_URL` no coinciden | Corregir Authorization callback URL en GitHub OAuth App. |
| Login funciona local pero no en Production | Variables no configuradas o deployment anterior | Revisar Production env y generar deployment nuevo. |
| Sync devuelve HTTP 401/403 | Token inválido, expirado o sin permisos | Rotar/recrear `VERCEL_TOKEN` con acceso al equipo/proyecto. |
| Sync no encuentra proyecto | Project ID o Team ID incorrectos | Confirmar el proyecto Vercel vinculado antes de editar el workflow. |
| Usuario autenticado recibe acceso denegado | Login no está en allowlist o variable mal formada | Revisar `GITHUB_ALLOWED_USERS` y volver a sincronizar/desplegar. |
| Preview no completa OAuth | Callback de Preview no registrado | Definir estrategia OAuth específica para Preview; no copiar ciegamente Production. |

## Referencias internas

- [Autenticación del portal](./AUTHENTICATION.md)
- [README del portal](../../../README.md)
- [GitHub Actions: validación OAuth](../../../../.github/workflows/portal-auth-secrets.yml)
- [GitHub Actions: sincronización Vercel](../../../../.github/workflows/vercel-env-sync.yml)
- [Documentación de variables de entorno de Vercel](https://vercel.com/docs/projects/environment-variables)
- [API de Vercel para crear/actualizar variables](https://vercel.com/docs/rest-api/projects/create-one-or-more-environment-variables)
