# Estándares y gobierno de documentación

**Estado:** normativo para cambios documentales del repositorio.

## 1. Fuentes de verdad y jerarquía

1. Project Charter y Project Definition: propósito y alcance.
2. Product Requirements y NFR: requisitos normativos.
3. ADR aceptadas: decisiones técnicas vigentes.
4. Arquitectura, dominio, contratos y seguridad: comportamiento y límites.
5. Implementation Status: realidad demostrada por código y pruebas.
6. Roadmap/backlog: orden de trabajo, nunca evidencia de implementación.
7. Ejemplos, referencias y plantillas: material auxiliar.

Una referencia no puede contradecir un requisito o ADR aceptada. Ante conflicto, registrar el conflicto y abrir cambio trazable; no resolverlo borrando silenciosamente el historial.

## 2. Estados controlados

### Estado de decisión
- `proposed`: en evaluación, no vinculante.
- `accepted`: decisión vigente.
- `deprecated`: se desaconseja y tiene ruta de salida.
- `superseded`: reemplazada por otra decisión identificada.

### Estado de implementación
- `planned`: no existe implementación demostrable.
- `in_progress`: trabajo activo con alcance identificable.
- `partial`: existe una parte, faltan criterios.
- `implemented`: código/configuración existe.
- `verified`: pruebas/evidencia reproducibles satisfacen criterios.
- `blocked`: impedimento documentado.

No usar `verified` por existencia de archivos, variables, workflow o deployment únicamente. Indicar evidencia y commit/entorno.

## 3. Encabezado mínimo de documentos normativos

Cada documento normativo debe identificar estado, alcance, referencias normativas, decisiones pendientes y criterios de verificación cuando aplique. El responsable funcional, clasificación documental y fecha/estado de revisión pueden residir en el [Document Control Register](DOCUMENT-CONTROL-REGISTER.md), que es la fuente central para estos metadatos. Si el documento se consume fuera del portal, debe conservar también metadatos esenciales en su propio encabezado.

Los documentos de diseño deben declarar explícitamente que no implican implementación. Los documentos de estado deben indicar fecha, commit inspeccionado, rutas y pruebas observadas. El registro central debe actualizarse junto con cada cambio documental relevante.

## 4. Identificadores y trazabilidad

Usar identificadores estables: FR/NFR para requisitos, CAP para capacidades, ADR para decisiones, SEC para controles y TEST para pruebas cuando el catálogo correspondiente exista. No inventar IDs en conflicto ni reciclar identificadores retirados.

Toda capacidad P0/P1 debe poder recorrer la cadena:
`requisito → capacidad → componente/contrato → tarea/PR → prueba → evidencia → estado`.

La matriz de trazabilidad debe enlazar a artefactos reales. Si no existe prueba o evidencia, declararlo como gap y no como verificado.

## 5. Enlaces y glosario

- Usar rutas relativas dentro del portal.
- Verificar cada enlace nuevo contra el árbol del repositorio.
- Usar acrónimos definidos en `GLOSSARY.md`; añadir entrada antes de introducir uno nuevo repetidamente.
- Mantener un solo término canónico por concepto; listar alias si son necesarios.
- Evitar enlaces duplicados y títulos ambiguos.

## 6. Diagramas y contratos

Los diagramas deben incluir límites de confianza, dirección de flujo, autoridad de estado y stores canónicos/derivados. Los diagramas de diseño no deben etiquetarse como despliegue real. Los contratos deben definir actor/scope, schema, errores, idempotencia, versionado, paginación, límites y efectos secundarios.

## 7. Revisión de cambios

Checklist para cada PR documental:
- [ ] Se inspeccionó el documento existente antes de modificarlo.
- [ ] No se presenta una capacidad planificada como implementada.
- [ ] Los términos coinciden con el modelo de dominio y contratos.
- [ ] Se actualizaron índice, enlaces, glosario y trazabilidad afectados.
- [ ] Los ejemplos no incluyen secretos, datos personales ni endpoints internos sensibles.
- [ ] Los diagramas reflejan la arquitectura vigente.
- [ ] Se registraron decisiones pendientes y riesgos.
- [ ] Se validó el build del portal y los enlaces relevantes.

## 8. Cadencia de mantenimiento

Revisar estado de implementación en cada release y tras cambios de arquitectura, seguridad o contratos. Revisar roadmap en cada planificación de sprint. Revisar threat model antes de exposición remota o incorporación de una nueva capacidad de alto riesgo. Revisar ADR aceptadas cuando cambien sus supuestos.

## 9. Regla de publicación

La documentación pública o accesible mediante portal no debe contener secretos, tokens, direcciones privadas, diagramas de red sensibles ni procedimientos que debiliten controles. El acceso al portal no sustituye la clasificación de datos del repositorio.
