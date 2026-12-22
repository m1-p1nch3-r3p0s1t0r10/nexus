# Stack técnico

**Estado:** decisiones de stack base y responsabilidades objetivo. El uso operativo actual de cada dependencia se distingue en Implementation Status.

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
| Redis | Objetivo: coordinación/caché efímera; uso actual: comprobación de health, sin colas ni locks de dominio | Única copia de estado |
| Qdrant | Objetivo: índices vectoriales/retrieval; uso actual: comprobación de health, sin embeddings ni consultas vectoriales de negocio | Fuente canónica |

## Despliegue inicial
El Compose actual orquesta la API FastAPI y las dependencias PostgreSQL, Redis y Qdrant. No incluye workers ni servicio de migraciones. Los workers y el servicio migrator pertenecen a la topología objetivo y requieren implementación. La GPU es opcional para el Kernel. Los proveedores de modelos locales o comerciales se conectan mediante Model Gateway y pueden requerir credenciales/costes externos.

## Fuera del MVP
Kubernetes y el acoplamiento obligatorio a un framework de agentes específico.
