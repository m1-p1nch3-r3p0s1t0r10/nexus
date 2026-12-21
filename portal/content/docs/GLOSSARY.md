# Glosario de acrónimos y términos técnicos

Este glosario reúne los acrónimos utilizados en la documentación de NEXUS AI. Los enlaces se generan automáticamente en el contenido Markdown del portal: al seleccionar un acrónimo se abre su definición. Se enlaza el texto explicativo, los encabezados y las tablas; se preservan sin cambios los bloques de código, el código en línea, las URL y los enlaces ya existentes.

## Arquitectura, agentes y requisitos

| Término | Definición |
|---|---|
| <a id="abac"></a>**ABAC** | *Attribute-Based Access Control* — control de acceso basado en atributos. Autoriza según atributos del actor, recurso, acción y contexto. |
| <a id="adr"></a>**ADR** | *Architecture Decision Record* — registro de decisión arquitectónica que documenta contexto, decisión, alternativas y consecuencias. |
| <a id="ai"></a>**AI** | *Artificial Intelligence* — inteligencia artificial. En NEXUS AI identifica la plataforma de agentes y los modelos inteligentes que puede integrar. |
| <a id="cap"></a>**CAP** | Prefijo de los identificadores de capacidades del producto (por ejemplo, CAP-001); no representa un protocolo ni un componente ejecutable. |
| <a id="dag"></a>**DAG** | *Directed Acyclic Graph* — grafo dirigido acíclico. Representa dependencias entre tareas sin ciclos. |
| <a id="fr"></a>**FR** | *Functional Requirement* — requisito funcional. Identifica una capacidad o comportamiento que el sistema debe ofrecer. |
| <a id="llm"></a>**LLM** | *Large Language Model* — modelo de lenguaje de gran tamaño, utilizado para interpretar instrucciones y producir resultados. |
| <a id="mcp"></a>**MCP** | *Model Context Protocol* — protocolo para conectar aplicaciones de IA con herramientas y fuentes de contexto mediante una interfaz común. |
| <a id="mvp"></a>**MVP** | *Minimum Viable Product* — producto mínimo viable; primera versión que permite validar el valor esencial del producto. |
| <a id="nfr"></a>**NFR** | *Non-Functional Requirement* — requisito no funcional, como seguridad, fiabilidad, rendimiento, mantenibilidad o portabilidad. |

## Interfaces, datos y desarrollo

| Término | Definición |
|---|---|
| <a id="api"></a>**API** | *Application Programming Interface* — interfaz de programación de aplicaciones que permite la comunicación entre componentes. |
| <a id="cli"></a>**CLI** | *Command-Line Interface* — interfaz de línea de comandos. |
| <a id="crud"></a>**CRUD** | *Create, Read, Update, Delete* — operaciones básicas de creación, lectura, actualización y eliminación de datos. |
| <a id="db"></a>**DB** | *Database* — base de datos. En NEXUS, PostgreSQL es la fuente principal de verdad. |
| <a id="fr"></a>**FR** | *Functional Requirement* — requisito funcional; véase la sección de arquitectura y requisitos. |
| <a id="id"></a>**ID** | *Identifier* — identificador único o clave usada para distinguir una entidad o recurso. |
| <a id="io"></a>**I/O** | *Input/Output* — entrada y salida de datos. |
| <a id="json"></a>**JSON** | *JavaScript Object Notation* — formato ligero de intercambio de datos estructurados. |
| <a id="openapi"></a>**OpenAPI** | Especificación abierta para describir contratos de API HTTP de forma legible por personas y máquinas. |
| <a id="sdk"></a>**SDK** | *Software Development Kit* — kit de desarrollo de software que facilita integrar una plataforma desde un lenguaje o entorno. |
| <a id="sql"></a>**SQL** | *Structured Query Language* — lenguaje utilizado para consultar y manipular bases de datos relacionales. |
| <a id="ui"></a>**UI** | *User Interface* — interfaz de usuario. |
| <a id="url"></a>**URL** | *Uniform Resource Locator* — dirección que identifica la ubicación de un recurso. |
| <a id="uuid"></a>**UUID** | *Universally Unique Identifier* — identificador universalmente único, utilizado para identificar recursos con baja probabilidad de colisión. |
| <a id="yaml"></a>**YAML** | *YAML Ain't Markup Language* — formato de serialización legible, utilizado para configuración y manifiestos. |

## Seguridad, identidad y control

| Término | Definición |
|---|---|
| <a id="acl"></a>**ACL** | *Access Control List* — lista de control de acceso que define qué sujetos pueden realizar acciones sobre un recurso. |
| <a id="cors"></a>**CORS** | *Cross-Origin Resource Sharing* — mecanismo que controla qué orígenes web pueden acceder a recursos de otro origen. |
| <a id="oidc"></a>**OIDC** | *OpenID Connect* — capa de identidad y autenticación construida sobre OAuth 2.0. |
| <a id="opa"></a>**OPA** | *Open Policy Agent* — motor de políticas de propósito general que evalúa decisiones de autorización. |
| <a id="rbac"></a>**RBAC** | *Role-Based Access Control* — control de acceso basado en roles y permisos asignados a esos roles. |
| <a id="rls"></a>**RLS** | *Row-Level Security* — seguridad a nivel de fila en una base de datos; restringe qué registros puede consultar o modificar cada actor. |
| <a id="stride"></a>**STRIDE** | Modelo de análisis de amenazas: *Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service* y *Elevation of Privilege* (suplantación, alteración, repudio, divulgación, denegación de servicio y elevación de privilegios). |
| <a id="tls"></a>**TLS** | *Transport Layer Security* — protocolo criptográfico que protege la comunicación en tránsito. |

## Protocolos, operación e infraestructura

| Término | Definición |
|---|---|
| <a id="ci"></a>**CI** | *Continuous Integration* — integración continua: validación automática de cambios mediante compilación y pruebas. |
| <a id="ci-cd"></a>**CI/CD** | *Continuous Integration / Continuous Delivery (or Deployment)* — integración continua y entrega o despliegue continuos. |
| <a id="cpu"></a>**CPU** | *Central Processing Unit* — unidad central de procesamiento. |
| <a id="gpu"></a>**GPU** | *Graphics Processing Unit* — unidad de procesamiento gráfico, útil para cargas paralelas como inferencia de modelos. |
| <a id="http"></a>**HTTP** | *Hypertext Transfer Protocol* — protocolo de transferencia utilizado por la web y por las API. |
| <a id="iso-8601"></a>**ISO 8601 / ISO-8601** | Norma internacional para representar fechas y horas con formatos inequívocos. |
| <a id="os"></a>**OS** | *Operating System* — sistema operativo que administra los recursos de un equipo. |
| <a id="pr"></a>**PR** | *Pull Request* — solicitud de integración de cambios en una rama de un repositorio. |
| <a id="ram"></a>**RAM** | *Random Access Memory* — memoria de acceso aleatorio utilizada temporalmente por los procesos. |
| <a id="rest"></a>**REST** | *Representational State Transfer* — estilo arquitectónico para diseñar servicios web basados en recursos y operaciones HTTP. |
| <a id="sha"></a>**SHA** | *Secure Hash Algorithm* — familia de funciones hash; en Git, un SHA identifica un objeto o commit mediante su resumen criptográfico. |
| <a id="slo"></a>**SLO** | *Service Level Objective* — objetivo de nivel de servicio, definido mediante indicadores medibles de fiabilidad o rendimiento. |
| <a id="ttl"></a>**TTL** | *Time To Live* — tiempo de vida máximo de un dato, caché, lease u otro recurso temporal. |
| <a id="utc"></a>**UTC** | *Coordinated Universal Time* — tiempo universal coordinado, referencia común para almacenar y comparar marcas de tiempo. |
| <a id="vps"></a>**VPS** | *Virtual Private Server* — servidor privado virtual, una instancia virtualizada de servidor. |

## Convenciones de lectura

- Los prefijos **P0**, **P1** y **P2** expresan prioridad del requisito; no son acrónimos.
- Los códigos **S01–S12** identifican sprints del roadmap.
- Los prefijos **CAP**, **FR** y **NFR** forman parte de identificadores de requisitos o capacidades.
- Los verbos HTTP como GET, POST, PATCH y DELETE son métodos del protocolo, no acrónimos que requieran una definición independiente.
