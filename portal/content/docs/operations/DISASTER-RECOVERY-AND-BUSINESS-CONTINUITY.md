# Recuperación ante desastres y continuidad operativa

**Estado:** diseño objetivo. No afirma que existan backups automatizados ni restore drills verificados.

## 1. Objetivos

Preservar estado canónico, recuperar operación de forma controlada, limitar pérdida de datos y evitar reintroducir datos eliminados. Cada perfil de despliegue debe aprobar RPO y RTO propios; los valores se determinan según criticidad, coste y pruebas, no por defecto documental.

## 2. Clasificación de componentes

| Componente | Naturaleza | Recuperación |
|---|---|---|
| PostgreSQL | Estado canónico | Backup consistente y recuperación point-in-time si está configurada |
| Object storage | Artefactos canónicos | Versionado/replicación y verificación de checksum |
| Redis | Efímero/reconstruible | Recrear; reconciliar trabajos desde PostgreSQL |
| Qdrant | Índice derivado | Reindexar desde memoria/documentos canónicos |
| Logs/traces | Evidencia operativa | Retención y exportación según criticidad |
| Secret manager | Configuración sensible | Recuperación de acceso con rotación y doble control |
| Configuración IaC | Declarativa | Reaplicar desde revisión aprobada |

## 3. Backups

Definir para cada dataset frecuencia, retención, cifrado, ubicación separada, acceso, inmutabilidad cuando sea posible, monitorización y prueba de restauración. Ejecutar backup antes de migraciones de riesgo. Los secretos no se exportan en backups de documentación.

## 4. Procedimiento de recuperación

1. Declarar incidente y nombrar incident commander.
2. Detener mutaciones o ejecuciones que puedan agravar corrupción.
3. Identificar último punto consistente y alcance afectado.
4. Preservar logs, auditoría y snapshots necesarios.
5. Restaurar PostgreSQL y artefactos a entorno aislado.
6. Validar integridad, migraciones, ownership, ACL y checksums.
7. Reconciliar outbox, ejecuciones, leases y efectos externos inciertos.
8. Reconstruir Redis/Qdrant desde fuentes canónicas.
9. Rotar credenciales si hubo exposición.
10. Ejecutar smoke tests y aprobación de reanudación.
11. Documentar RPO/RTO reales, pérdida, causa y acciones correctivas.

## 5. Pruebas de continuidad

Realizar restore drill periódico y tras cambios de arquitectura. Probar pérdida de nodo, corrupción lógica, credenciales revocadas, proveedor indisponible y reconstrucción de índices. El drill debe registrar fecha, commit/config, backup ID, duración, integridad, RPO/RTO observados, defectos y aprobador.

## 6. Protección frente a borrados

Los procesos de restore deben aplicar tombstones y registros de borrado posteriores al backup para no reintroducir información que ya debía eliminarse. Las retenciones legales deben revisarse antes de purgar.

## 7. Criterio de preparación

No declarar continuidad probada hasta restaurar en entorno aislado, verificar datos y ejecutar flujo funcional. Un backup exitoso sin restore drill no demuestra recuperabilidad.


## 8. Consistencia temporal y recuperación por componente

El orden de restauración no implica que todos los componentes compartan un snapshot distribuido. Mantener un manifiesto de recuperación que relacione backup PostgreSQL (backup ID, timeline, WAL LSN/PITR target, schema version), versiones de artefactos, versión de aplicación y watermarks de índices derivados. Cualquier discrepancia entre el punto canónico y los stores secundarios se reconcilia antes de reanudar.

- **PostgreSQL:** restaurar backup base + WAL continuo al punto aprobado; verificar constraints, integridad, tenant ownership y auditoría.
- **Object storage:** restaurar versiones inmutables referenciadas por el manifiesto; verificar checksum/size/MIME/ACL. Cuarentena ante objeto ausente o distinto.
- **Redis:** recrear desde fuentes canónicas. Descartar locks, leases, claims, sesiones, grants y contadores efímeros antiguos.
- **Qdrant:** reconstruir desde datos canónicos con el pipeline/version de embeddings registrado; no servir índices incompletos o sin ACL.
- **Outbox/Inbox:** reconciliar IDs y ACKs; permitir redelivery idempotente, no exactly-once.
- **Secret manager/identidad:** recuperar acceso con doble control y rotar credenciales potencialmente expuestas; reaplicar revocaciones posteriores al backup.

### 8.1 Reglas de no-regresión de seguridad

La restauración no puede resucitar permisos. Antes de habilitar egress o workers, aplicar revocaciones, tombstones, expiraciones y cambios de membresía posteriores al punto restaurado. Invalidar tokens/sesiones, grants, approvals consumidas/revocadas y cachés de policy según journal autoritativo. Si no existe fuente confiable de revocaciones posteriores, mantener el sistema aislado hasta reconciliarla.

No reactivar Tasks canceladas ni reabrir Attempts terminales. Los Attempts activos en el punto de corte se consideran inciertos hasta reconciliar runtime/proveedor. El fencing epoch debe avanzar; todo worker de una generación anterior queda rechazado. Efectos externos no reversibles requieren consulta, idempotency key o revisión humana antes de cualquier repetición.

### 8.2 RPO/RTO y evidencia

RPO y RTO se fijan por dataset y perfil de despliegue, con criticidad y dependencias explícitas. Medir pérdida real y tiempo total desde declaración hasta servicio validado, incluyendo restauración, reindexación, reconciliación y aprobación; no medir solo el tiempo de levantar PostgreSQL. Registrar backup, PITR target, commit, esquema, manifiesto, checksums, watermarks, defectos y aprobadores. Un backup exitoso no demuestra recuperabilidad; solo un restore drill integral puede hacerlo.
