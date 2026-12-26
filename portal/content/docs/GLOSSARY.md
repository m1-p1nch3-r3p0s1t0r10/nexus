# Glosario de acrónimos y términos técnicos

Este glosario reúne los acrónimos utilizados en la documentación de NEXUS AI. El portal enlaza automáticamente cada aparición en el texto explicativo, los encabezados y las tablas con la definición correspondiente. Para preservar la sintaxis y los ejemplos, no se transforman los bloques de código, el código en línea, las URL ni los enlaces que ya existen.

## Arquitectura, agentes y requisitos

### ABAC
*Attribute-Based Access Control* — control de acceso basado en atributos. Autoriza según atributos del actor, recurso, acción y contexto.

### ADR
*Architecture Decision Record* — registro de decisión arquitectónica que documenta contexto, decisión, alternativas y consecuencias.

### AI
*Artificial Intelligence* — inteligencia artificial. En NEXUS AI identifica la plataforma y los modelos inteligentes que puede integrar.

### CAP
Prefijo de los identificadores de capacidades del producto (por ejemplo, CAP-001). Es una convención de trazabilidad, no un protocolo ni un componente ejecutable.

### DAG
*Directed Acyclic Graph* — grafo dirigido acíclico. Representa dependencias entre tareas sin ciclos.

### FR
*Functional Requirement* — requisito funcional. Identifica una capacidad o comportamiento que el sistema debe ofrecer.

### LLM
*Large Language Model* — modelo de lenguaje de gran tamaño, utilizado para interpretar instrucciones y producir resultados.

### MCP
*Model Context Protocol* — protocolo para conectar aplicaciones de IA con herramientas y fuentes de contexto mediante una interfaz común.

### MVP
*Minimum Viable Product* — producto mínimo viable; primera versión que permite validar el valor esencial del producto.

### NFR
*Non-Functional Requirement* — requisito no funcional, como seguridad, fiabilidad, rendimiento, mantenibilidad o portabilidad.

## Interfaces, datos y desarrollo

### API
*Application Programming Interface* — interfaz de programación de aplicaciones que permite la comunicación entre componentes.

### CLI
*Command-Line Interface* — interfaz de línea de comandos.

### CRUD
*Create, Read, Update, Delete* — operaciones básicas de creación, lectura, actualización y eliminación de datos.

### DB
*Database* — base de datos. En NEXUS, PostgreSQL es la fuente principal de verdad.

### IA
*Inteligencia Artificial* — campo que estudia y desarrolla sistemas capaces de realizar tareas que normalmente requieren capacidades cognitivas humanas.

### ID
*Identifier* — identificador utilizado para distinguir de forma única una entidad o recurso.

### I/O
*Input/Output* — entrada y salida de datos.

### JSON
*JavaScript Object Notation* — formato ligero de intercambio de datos estructurados.

### OpenAPI
Especificación abierta para describir contratos de API HTTP de forma legible por personas y máquinas.

### SDK
*Software Development Kit* — kit de desarrollo de software que facilita integrar una plataforma desde un lenguaje o entorno.

### SQL
*Structured Query Language* — lenguaje utilizado para consultar y manipular bases de datos relacionales.

### UI
*User Interface* — interfaz de usuario.

### URL
*Uniform Resource Locator* — dirección que identifica la ubicación de un recurso.

### TS
Abreviatura común de TypeScript, lenguaje de programación basado en JavaScript con tipado estático.

### UTF-8
*Unicode Transformation Format — 8-bit* — codificación de caracteres Unicode de longitud variable, ampliamente utilizada para texto y documentos web.

### UUID
*Universally Unique Identifier* — identificador universalmente único, utilizado para identificar recursos con baja probabilidad de colisión.

### YAML
*YAML Ain't Markup Language* — formato de serialización legible, utilizado para configuración y manifiestos.

## Seguridad, identidad y control

### ACL
*Access Control List* — lista de control de acceso que define qué sujetos pueden realizar acciones sobre un recurso.

### CORS
*Cross-Origin Resource Sharing* — mecanismo que controla qué orígenes web pueden acceder a recursos de otro origen.

### OIDC
*OpenID Connect* — capa de identidad y autenticación construida sobre OAuth 2.0.

### OPA
*Open Policy Agent* — motor de políticas de propósito general que evalúa decisiones de autorización. Es una opción tecnológica, no una dependencia adoptada.

### RBAC
*Role-Based Access Control* — control de acceso basado en roles y permisos asignados a esos roles.

### RLS
*Row-Level Security* — seguridad a nivel de fila en una base de datos; restringe qué registros puede consultar o modificar cada actor.

### STRIDE
Modelo de análisis de amenazas: *Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service* y *Elevation of Privilege* (suplantación, alteración, repudio, divulgación, denegación de servicio y elevación de privilegios).

### TLS
*Transport Layer Security* — protocolo criptográfico que protege la comunicación en tránsito.

### TOCTOU
*Time Of Check To Time Of Use* — condición de carrera en la que un recurso, estado o permiso cambia entre su validación y su uso. NEXUS debe volver a comprobar la autorización en el punto de enforcement.

### SSRF
*Server-Side Request Forgery* — vulnerabilidad que permite inducir a un servidor a realizar solicitudes hacia destinos no previstos, incluidos servicios internos. Mitigar con destinos allowlisted, validación de DNS/IP y controles de egress.

## Protocolos, operación e infraestructura

### CI
*Continuous Integration* — integración continua: validación automática de cambios mediante compilación y pruebas.

### CI/CD
*Continuous Integration / Continuous Delivery (or Deployment)* — integración continua y entrega o despliegue continuos.

### CPU
*Central Processing Unit* — unidad central de procesamiento.

### GPU
*Graphics Processing Unit* — unidad de procesamiento gráfico, útil para cargas paralelas como la inferencia de modelos.

### HTTP
*Hypertext Transfer Protocol* — protocolo de transferencia utilizado por la web y por las API.

### ISO 8601
Norma internacional para representar fechas y horas con formatos inequívocos. También aparece escrita como ISO-8601.

### OAuth
*Open Authorization* — marco de autorización delegado; OAuth 2.0 permite que una aplicación obtenga acceso limitado a recursos sin recibir la contraseña del usuario.

### OS
*Operating System* — sistema operativo que administra los recursos de un equipo.

### PR
*Pull Request* — solicitud de integración de cambios en una rama de un repositorio.

### RAM
*Random Access Memory* — memoria de acceso aleatorio utilizada temporalmente por los procesos.

### REST
*Representational State Transfer* — estilo arquitectónico para diseñar servicios web basados en recursos y operaciones HTTP.

### SHA
*Secure Hash Algorithm* — familia de funciones hash; en Git, un SHA identifica un objeto o commit mediante su resumen criptográfico.

### SLI
*Service Level Indicator* — indicador cuantitativo que mide un aspecto del servicio, por ejemplo latencia o disponibilidad.

### SLO
*Service Level Objective* — objetivo de nivel de servicio definido mediante indicadores medibles.

### SLA
*Service Level Agreement* — acuerdo formal de nivel de servicio entre proveedor y cliente. No debe declararse sin compromiso contractual y capacidad demostrada.

### TTL
*Time To Live* — tiempo de vida máximo de un dato, caché, lease u otro recurso temporal.

### UTC
*Coordinated Universal Time* — tiempo universal coordinado, referencia común para almacenar y comparar marcas de tiempo.

### VPS
*Virtual Private Server* — servidor privado virtual, una instancia virtualizada de servidor.

### RPO
*Recovery Point Objective* — pérdida máxima de datos, medida en tiempo, que se acepta ante una recuperación.

### RTO
*Recovery Time Objective* — tiempo objetivo para restaurar un servicio después de una interrupción.

## Agentes, runtimes y cadena de suministro

### SPI
*Service Provider Interface* — interfaz mediante la cual una plataforma permite conectar implementaciones intercambiables que cumplen un contrato definido.

### SBOM
*Software Bill of Materials* — inventario legible por máquina de los componentes y dependencias incluidos en un artefacto de software.

### CVE
*Common Vulnerabilities and Exposures* — identificador público normalizado para vulnerabilidades de ciberseguridad conocidas.

### Adapter (adaptador)
Componente de traducción que conecta una interfaz externa con los contratos internos de NEXUS sin transferir autoridad ni filtrar dependencias externas al dominio.

### Checkpoint
Punto de recuperación versionado de una ejecución. Su portabilidad depende de un formato compatible y de pruebas explícitas.

### Execution Envelope
Sobre de ejecución creado por NEXUS que fija identidad, versiones, contexto autorizado, capacidades, límites y referencias para un intento.

### Runtime
Proceso o motor que ejecuta el comportamiento de un agente dentro de los límites asignados por NEXUS.

## Convenciones de lectura

- **P0**, **P1** y **P2** expresan prioridad de un requisito; no son acrónimos.
- **S01–S12** identifican sprints del roadmap.
- **CAP**, **FR** y **NFR** forman parte de identificadores de capacidades o requisitos.
- Los verbos HTTP como GET, POST, PATCH y DELETE son métodos del protocolo, no acrónimos que requieran una definición independiente.
- Los nombres de tecnologías en ejemplos no implican adopción; las decisiones vigentes están en ADR.


## Términos adicionales de ingeniería y operación

### HMAC
*Hash-based Message Authentication Code* — código de autenticación de mensajes basado en una función hash y una clave secreta; puede utilizarse para verificar integridad y autenticidad de webhooks.

### IaC
*Infrastructure as Code* — administración y aprovisionamiento de infraestructura mediante archivos declarativos y controlados por versiones.

### JSON Schema
Especificación para describir y validar la estructura, tipos, restricciones y campos de documentos JSON.

### IAM
*Identity and Access Management* — gestión de identidades y accesos: ciclo de vida de principales, credenciales, membresías, roles, atributos y revocación.

### IdP
*Identity Provider* — proveedor de identidad que autentica principales y emite tokens o assertions verificables por los servicios consumidores.

### JWT
*JSON Web Token* — formato compacto de token que transporta claims y puede protegerse mediante firma o cifrado. Su uso requiere validar emisor, audiencia, expiración y firma.


### MIME
*Multipurpose Internet Mail Extensions* — estándar que identifica tipos de contenido de archivos y mensajes, por ejemplo application/json o image/png.

### ORM
*Object-Relational Mapping* — técnica que representa tablas y relaciones de una base de datos mediante objetos del lenguaje de programación.

### PII
*Personally Identifiable Information* — información que identifica o puede permitir identificar a una persona, directa o indirectamente.

### RAG
*Retrieval-Augmented Generation* — generación aumentada por recuperación; incorpora contexto recuperado de fuentes autorizadas antes de solicitar una respuesta a un modelo.

### SRE
*Site Reliability Engineering* — disciplina de ingeniería enfocada en fiabilidad, operación medible, automatización y gestión de riesgos de servicios.

### SSE
*Server-Sent Events* — mecanismo HTTP para transmitir eventos del servidor al cliente a través de una conexión persistente unidireccional.

### OECP
*Open Engine Composition Protocol* — protocolo propuesto para negociar capacidades y coordinar operaciones entre un compositor y motores de inferencia. OECP-1 se mantiene como propuesta preliminar externa; no es un contrato adoptado por NEXUS.


## Inteligencia, inferencia y evaluación

### DSPy
Biblioteca para programar y optimizar pipelines y módulos que utilizan modelos de lenguaje; en NEXUS se considera una herramienta experimental offline, no un runtime obligatorio.

### GEPA
*Genetic-Pareto* — enfoque de optimización evolutiva de instrucciones/programas LLM. La implementación y el significado exacto deben verificarse en la versión candidata.

### KV cache
*Key-Value Cache* — caché de claves y valores de atención que reutiliza estados internos durante inferencia; es estado técnico del motor y no memoria canónica de NEXUS.

### MRR
*Mean Reciprocal Rank* — métrica de ranking que promedia el inverso de la posición del primer resultado relevante.

### NDCG
*Normalized Discounted Cumulative Gain* — métrica de ranking que pondera relevancia y posición de los resultados.

### OTel
Abreviatura de OpenTelemetry, proyecto de instrumentación neutral para trazas, métricas y logs.

### SPDX
*Software Package Data Exchange* — estándar para identificar licencias y metadatos de componentes de software.

### TTFT
*Time To First Token* — tiempo transcurrido desde una solicitud de generación hasta el primer token de salida.

### Continuous batching
Técnica de serving que incorpora y retira solicitudes de inferencia dinámicamente para mejorar utilización y throughput.

### Prefix caching
Reutilización de prefijos/contextos ya procesados por un motor de inferencia; requiere scope y claves que impidan reutilización no autorizada entre tenants o ejecuciones.

### Red teaming
Pruebas adversariales diseñadas para descubrir fallos de seguridad, abuso, filtración o comportamiento no deseado.
