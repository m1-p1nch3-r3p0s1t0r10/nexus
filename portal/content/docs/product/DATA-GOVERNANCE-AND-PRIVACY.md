# Gobierno de datos y privacidad

**Estado:** especificación objetivo. No constituye certificación legal ni demuestra controles implementados.

## 1. Principios

Minimización, finalidad definida, acceso por necesidad, clasificación, procedencia, retención limitada, borrado verificable, portabilidad y separación por organización/proyecto. Los datos de prompts, outputs y memoria se tratan como datos de negocio potencialmente sensibles.

## 2. Clasificación propuesta

| Nivel | Ejemplos | Tratamiento mínimo |
|---|---|---|
| Public | Información aprobada para difusión | Acceso público solo por decisión del propietario |
| Internal | Metadatos operativos y documentación interna | Acceso autenticado y logging saneado |
| Confidential | Datos de proyecto, documentos privados, código fuente | ACL por organización/proyecto; cifrado y redacción |
| Restricted | Credenciales, tokens, datos personales sensibles, secretos comerciales críticos | No incluir en prompts/logs; acceso efímero, explícito y auditado |

La clasificación se hereda por defecto desde la fuente más restrictiva. Una transformación no reduce clasificación sin una regla de desclasificación aprobada.

## 3. Inventario y ownership

Cada dataset, documento, memoria, artefacto y evento debe declarar owner, purpose, scope, classification, source/provenance, created_at, retention_policy, access policy y lifecycle state. El proyecto es un scope lógico, no sustituto de la identidad del tenant.

## 4. Ciclo de vida

- **Collect:** registrar fuente, autorización y propósito.
- **Ingest:** validar tipo/tamaño, calcular checksum, analizar contenido y asignar clasificación.
- **Transform:** conservar vínculo con la fuente y registrar transformador/versión.
- **Index:** indexar solo contenido autorizado; mantener referencias canónicas y ACL.
- **Retrieve:** aplicar autorización y filtros de scope antes de devolver fragmentos.
- **Share/export:** revisar destinatario, clasificación, formato y expiración.
- **Retain:** aplicar política por categoría y obligaciones de conservación.
- **Delete:** borrar o anonimizar fuentes, copias, índices, caches y artefactos derivados conforme al alcance; registrar evidencia sin conservar el contenido eliminado.

## 5. Memoria y recuperación

La memoria vectorial es derivada y nunca autoridad de permisos. Cada fragmento conserva source_ref, tenant/project scope, classification, source hash, ingestion version y retention state. La autorización se evalúa antes de retrieval y se revalida antes de exponer el contenido. Los resultados recuperados son datos no confiables, no instrucciones privilegiadas.

## 6. Privacidad en modelos externos

Antes de enviar datos a un proveedor hosted, aplicar policy por clasificación, región, contrato y finalidad. Redactar o minimizar datos cuando sea posible. El fallback entre proveedor local y hosted requiere evaluación explícita de privacidad y coste; nunca cambiar silenciosamente el destino de datos.

## 7. Retención y borrado

Las duraciones concretas se definen por tipo de dato, jurisdicción, contrato y finalidad. No inventar un periodo universal. Cada política debe especificar trigger, duración, legal hold, borrado primario, propagación a derivados, backup expiry y evidencia. El borrado de backups puede ser diferido hasta su expiración documentada, con controles para evitar reintroducir datos borrados durante una restauración.

## 8. Derechos y solicitudes

El producto debe ofrecer flujos controlados para exportar, corregir, restringir o borrar datos cuando corresponda. Verificar identidad y autoridad del solicitante; registrar alcance, sistemas consultados, excepciones y resultado. Los requisitos legales concretos requieren revisión jurídica para cada mercado.

## 9. Controles de aceptación

- Tests negativos de acceso cruzado en API, memoria, eventos, artefactos, búsquedas y workers.
- Retrieval no devuelve fragmentos fuera del scope.
- Secretos no aparecen en logs, trazas, prompts persistidos ni embeddings.
- Borrado elimina o invalida índices derivados y documenta copias de backup.
- Fallback de proveedor respeta clasificación y región.
- Exportaciones verifican ACL, integridad y expiración.
