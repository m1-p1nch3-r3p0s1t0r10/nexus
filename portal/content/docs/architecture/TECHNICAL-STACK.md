# Stack técnico

## Decisiones base
- **Backend:** Python + FastAPI.
- **Persistencia relacional:** PostgreSQL.
- **Coordinación y caché:** Redis.
- **Búsqueda vectorial:** Qdrant.
- **Desarrollo y despliegue inicial:** Docker Compose local.
- **Repositorio:** monorepo único.

## Principios de selección
1. Contratos tipados y validación en límites.
2. Componentes sustituibles mediante interfaces/adaptadores.
3. Persistencia transaccional para estados de negocio.
4. Infraestructura local reproducible.
5. Observabilidad y pruebas desde el inicio.

## Responsabilidades de almacenamiento
| Tecnología | Responsabilidad | No debe ser |
|---|---|---|
| PostgreSQL | Fuente de verdad, entidades, estados, auditoría | Sustituida por caché |
| Redis | Locks, colas efímeras, caché, coordinación | Única copia de estado |
| Qdrant | Índices vectoriales y recuperación semántica | Fuente canónica |

## Despliegue inicial
Docker Compose orquesta API, workers y dependencias. La GPU es opcional para el Kernel. Los proveedores de modelos locales o comerciales se conectan mediante Model Gateway y pueden requerir credenciales/costes externos.

## Fuera del MVP
Kubernetes y el acoplamiento obligatorio a un framework de agentes específico.
