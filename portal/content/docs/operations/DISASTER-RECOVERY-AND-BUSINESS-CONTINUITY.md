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
