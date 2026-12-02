# PROPUESTA TÉCNICA Y COMERCIAL - SIGMAVITAL

**Versión:** 1.1
**Fecha:** 2 de diciembre de 2026
**Proyecto:** SIGMAVITAL - Sistema Gestor de Ambulancias
**Ficha:** 3413974
**Documento:** B7 - Propuesta técnica ajustada

---

## 1. Resumen ejecutivo

SIGMAVITAL es una propuesta de solución tecnológica orientada a la gestión y organización de los procesos relacionados con la operación de servicios de ambulancias. La iniciativa busca centralizar la información operativa, facilitar la administración de recursos y mejorar la trazabilidad de las actividades mediante una plataforma web.

La propuesta contempla el desarrollo de una aplicación web basada en una arquitectura monolítica modular, organizada en capas para favorecer el mantenimiento, la separación de responsabilidades, la seguridad y la evolución del sistema. La solución plantea una interfaz web desarrollada con React, un backend basado en PHP y Laravel, y un sistema de almacenamiento relacional MySQL.

Para el despliegue se propone un entorno contenerizado con Docker, servicios de aplicación y base de datos con separación lógica y controles de acceso, además de mecanismos de respaldo, monitoreo y soporte técnico.

La presente propuesta integra los requerimientos y decisiones técnicas documentadas en las fases previas de análisis, diseño de arquitectura, evaluación preliminar de proveedores y elaboración del presupuesto. Los recursos tecnológicos, costos, cronograma y condiciones descritos constituyen una estimación de planificación que deberá validarse antes de una contratación o implementación productiva.

La versión 1.1 incorpora los ajustes del escenario de negociación académica documentado en B5: reportes operativos con filtros por fecha y estado del servicio, fortalecimiento del procedimiento de respaldo y recuperación, y adaptación responsive de las pantallas principales. Estos ajustes corresponden al escenario académico documentado en B5 y están pendientes de confirmación por una contraparte real.

El objetivo es presentar una alternativa técnica, organizativa y económica viable para orientar la construcción, implementación y futura operación de SIGMAVITAL.

## 2. Comprensión de la necesidad

### 2.1. Contexto de la necesidad

La gestión de servicios de ambulancias requiere coordinar información, recursos, asignaciones, seguimiento de actividades y comunicación entre los actores involucrados en la operación. La dispersión de información, la dependencia de procesos manuales y la ausencia de una plataforma centralizada pueden dificultar el seguimiento, la consulta y el control de las actividades.

SIGMAVITAL se plantea como una solución informática que permita estructurar estos procesos dentro de una plataforma centralizada, proporcionando herramientas de gestión, consulta, control y trazabilidad.

### 2.2. Necesidades identificadas

La solución propuesta busca atender las siguientes necesidades funcionales y técnicas:

- Centralizar la información relacionada con la operación del sistema.
- Facilitar la administración de los registros y procesos del negocio.
- Permitir el acceso a funcionalidades de acuerdo con los roles y permisos definidos.
- Facilitar la consulta y seguimiento de la información operativa.
- Mantener registros de auditoría para las operaciones relevantes.
- Disponer de mecanismos de generación de reportes y documentos.
- Facilitar la comunicación de alertas y notificaciones.
- Proporcionar una arquitectura mantenible y escalable.
- Proteger la información mediante autenticación, autorización y mecanismos de seguridad.
- Disponer de mecanismos de respaldo y recuperación de información.
- Facilitar el monitoreo técnico y la gestión de incidentes.

### 2.3. Objetivo de la solución

Diseñar e implementar una plataforma web modular que permita gestionar los procesos operativos de SIGMAVITAL mediante una arquitectura organizada, segura y mantenible, centralizando la información y facilitando la administración, consulta, seguimiento y trazabilidad de los registros asociados al sistema.

### 2.4. Beneficios esperados

Se proyectan los siguientes beneficios:

- **Centralización:** consolidación de la información en un sistema común.
- **Trazabilidad:** seguimiento de las operaciones y registros relevantes.
- **Organización:** estructuración de los procesos y módulos de la plataforma.
- **Seguridad:** aplicación de controles de acceso y protección de datos.
- **Mantenibilidad:** separación de responsabilidades mediante arquitectura por capas.
- **Disponibilidad operativa:** planificación de infraestructura, monitoreo y respaldo.
- **Evolución:** posibilidad de ampliar funcionalidades sin comprometer la organización general del sistema.
- **Control:** facilidad para consultar información y generar reportes de apoyo a la gestión.

Los beneficios anteriores son objetivos esperados de la solución y no resultados de una implementación productiva actualmente verificada.

## 3. Alcance de la propuesta

### 3.1. Alcance incluido

La propuesta comprende la planificación técnica para desarrollar, configurar y preparar la implementación de SIGMAVITAL, incluyendo los siguientes elementos:

1. Diseño e implementación de una interfaz web con React, incluyendo adaptación responsive de las pantallas principales para dispositivos y resoluciones compatibles.
2. Desarrollo de servicios backend con PHP 8.3 y Laravel 11, según la base técnica definida en la arquitectura.
3. Organización de la solución bajo una arquitectura monolítica modular de cuatro capas.
4. Implementación de mecanismos de autenticación y autorización por roles.
5. Integración con una base de datos relacional MySQL 8.
6. Gestión de reglas de negocio y operaciones mediante componentes de dominio.
7. Implementación de servicios de consulta, registro y gestión de información.
8. Preparación de mecanismos de generación de reportes operativos, incluyendo filtros por fecha y estado del servicio, además de generación de documentos.
9. Integración de mecanismos de notificación y procesamiento de tareas.
10. Preparación de contenedores Docker para la ejecución de la solución.
11. Configuración propuesta de servidor web, servicios de aplicación y almacenamiento de datos.
12. Planificación de mecanismos de respaldo y recuperación.
13. Propuesta de monitoreo, registro de eventos y gestión de incidentes.
14. Pruebas funcionales, técnicas y de seguridad previstas en el plan de implementación.
15. Documentación técnica, de despliegue y operación.
16. Capacitación básica a los responsables designados para la administración y operación del sistema.
17. Acompañamiento y soporte técnico conforme a las condiciones que se acuerden.

### 3.2. Alcance excluido

No se consideran incluidos, salvo aprobación posterior y formalización de alcance:

- Compra de equipos físicos o infraestructura local especializada.
- Integración con sistemas externos no identificados en el alcance inicial.
- Desarrollo de aplicaciones móviles nativas independientes.
- Implementación de una plataforma avanzada de monitoreo; se mantiene el monitoreo básico mediante logs y mecanismos previstos en la arquitectura.
- Integraciones con dispositivos médicos, telemetría o hardware especializado.
- Servicios de conectividad, telecomunicaciones o infraestructura del cliente no presupuestados.
- Migraciones masivas de información histórica que no hayan sido evaluadas.
- Licencias comerciales o servicios externos que no estén expresamente contemplados.
- Funcionalidades adicionales que requieran modificación de los requerimientos aprobados.
- Certificaciones externas o auditorías especializadas no contempladas.
- Garantía de disponibilidad o tiempos de respuesta de proveedores externos fuera del control del equipo.
- Operación permanente de personal presencial.
- Costos adicionales derivados de cambios de alcance, consumos extraordinarios o servicios de terceros.

### 3.3. Supuestos de planificación

La propuesta se construye bajo los siguientes supuestos:

- El cliente facilitará la información necesaria para validar los requerimientos.
- Los responsables del negocio participarán en las actividades de revisión y aceptación.
- Se dispondrá de un ambiente de pruebas previo a la puesta en producción.
- La infraestructura cloud será contratada y configurada conforme a la aprobación final.
- Los servicios externos, precios, características y disponibilidad serán verificados antes de su contratación.
- Los requerimientos funcionales y técnicos podrán ajustarse durante el proceso de validación.
- La información utilizada para pruebas deberá contar con autorización y medidas apropiadas de protección.
- La implementación productiva estará condicionada a las pruebas, aprobación y configuración definitiva de los servicios.

### 3.4. Restricciones

- El presupuesto corresponde a una estimación de planificación.
- Los costos de infraestructura y servicios externos pueden variar.
- La implementación dependerá de la disponibilidad de recursos técnicos y responsables del cliente.
- El alcance funcional estará sujeto a los requerimientos previamente documentados y aprobados.
- La arquitectura descrita representa una solución propuesta y no certifica que la infraestructura se encuentre desplegada o en producción.
- La puesta en producción requerirá validación de seguridad, funcionamiento, respaldos, recuperación y aceptación.

---

## 4. Solución técnica propuesta

### 4.1. Descripción general de la solución

SIGMAVITAL se plantea como una aplicación web de gestión construida bajo el enfoque de arquitectura monolítica modular y separación de responsabilidades en cuatro capas. Este enfoque permite organizar los componentes de presentación, aplicación, dominio e infraestructura, evitando acoplamientos innecesarios y facilitando el mantenimiento y evolución de la solución.

La arquitectura contempla una interfaz web para los usuarios, un backend centralizado encargado de gestionar las solicitudes, una capa de dominio que concentra las reglas de negocio y una capa de infraestructura responsable de la persistencia y comunicación con servicios externos.

La solución no plantea inicialmente una arquitectura de microservicios, sino un monolito modular que permita mantener una organización estructurada y facilitar futuras ampliaciones.

### 4.2. Modelo arquitectónico

La solución se organiza en cuatro capas:

#### Capa 1. Presentación

Esta capa corresponde a la interfaz de usuario desarrollada con React 18. Su responsabilidad es proporcionar los elementos visuales y mecanismos de interacción para que los usuarios accedan a las funcionalidades de SIGMAVITAL.

Sus componentes contemplan:

- Interfaz web adaptable a los dispositivos y resoluciones compatibles.
- Formularios y componentes para gestión y consulta de información.
- Navegación entre módulos.
- Validaciones iniciales de interacción.
- Consumo de servicios API del backend.
- Visualización de información y estados de las operaciones.
- Comunicación en tiempo real mediante WebSocket cuando la funcionalidad lo requiera.

La presentación no realizará conexiones directas a la base de datos. Las operaciones sobre la información se efectuarán a través de los servicios de aplicación.

#### Capa 2. Aplicación

Esta capa estará implementada mediante PHP y Laravel 11. Actuará como punto de coordinación entre la interfaz, las reglas de negocio y la infraestructura.

Responsabilidades principales:

- Exponer endpoints REST para las operaciones de la aplicación.
- Validar solicitudes recibidas.
- Aplicar autenticación y autorización.
- Coordinar los casos de uso.
- Administrar las operaciones mediante servicios de aplicación y componentes de coordinación.
- Gestionar las respuestas de la API.
- Coordinar generación de documentos y procesamiento de tareas.
- Gestionar las comunicaciones y alertas que correspondan.
- Facilitar el registro de eventos y operaciones relevantes.

Se contempla el uso de una fachada de gestión denominada `GestionServicioFacade` como mecanismo de coordinación de servicios y operaciones, de acuerdo con la arquitectura documentada.

#### Capa 3. Dominio

Esta capa concentra las reglas de negocio de SIGMAVITAL y busca mantener independencia respecto de los frameworks, mecanismos de almacenamiento y servicios externos.

Sus responsabilidades incluyen:

- Representación de entidades y conceptos del negocio.
- Aplicación de reglas y validaciones de dominio.
- Definición de restricciones operativas.
- Gestión de estados y consistencia de las operaciones.
- Aplicación de reglas relacionadas con asignaciones.
- Protección de la integridad de los registros.
- Definición de contratos y abstracciones que permitan desacoplar el dominio de la infraestructura.

Las reglas de negocio documentadas en la arquitectura deberán implementarse y verificarse mediante pruebas antes de considerarse operativas.

#### Capa 4. Infraestructura

Esta capa proporciona los mecanismos técnicos que permiten a la aplicación persistir información, acceder a servicios externos y ejecutar operaciones de soporte.

Se contempla:

- Persistencia de información en MySQL 8.
- Implementación de repositorios y mecanismos de acceso a datos.
- Uso de PDO y mecanismos de persistencia definidos mediante interfaces.
- Gestión de documentos y archivos.
- Servicios de correo electrónico.
- Procesamiento de tareas.
- Registro técnico y monitoreo.
- Mecanismos de respaldo y recuperación.
- Integración con servicios externos cuando se autoricen.

La infraestructura implementará los contratos definidos por las capas superiores, favoreciendo la inversión de dependencias y la separación de responsabilidades.

### 4.3. Flujo general de funcionamiento

El flujo de operación propuesto será el siguiente:

1. El usuario accede a la aplicación web desde un navegador.
2. La interfaz React presenta las funcionalidades disponibles según la sesión y los permisos.
3. El usuario ejecuta una operación desde la interfaz.
4. La aplicación envía una solicitud al backend mediante HTTPS.
5. Laravel recibe la solicitud, aplica validaciones, autenticación y autorización.
6. La capa de aplicación coordina el caso de uso correspondiente.
7. Las reglas del dominio verifican las condiciones y restricciones del proceso.
8. La infraestructura ejecuta las operaciones de persistencia o comunicación requeridas.
9. MySQL recibe las operaciones de consulta o modificación de información autorizadas.
10. El backend devuelve una respuesta estructurada a la interfaz.
11. La interfaz actualiza la información presentada al usuario.
12. Cuando corresponda, los procesos asíncronos, alertas, documentos o eventos complementarios se ejecutan mediante los mecanismos previstos.

Este flujo deberá validarse durante la implementación y las pruebas de integración.

### 4.4. Componentes principales

| Componente | Tecnología o mecanismo | Responsabilidad |
|---|---|---|
| Interfaz web | React 18 | Presentación, navegación e interacción |
| API y backend | PHP 8.3 / Laravel 11 | Gestión de solicitudes y casos de uso |
| Servicios de aplicación | Laravel y componentes de aplicación | Coordinación de operaciones |
| Dominio | Entidades, reglas y abstracciones | Aplicación de reglas de negocio |
| Persistencia | MySQL 8 / InnoDB | Almacenamiento de información |
| Acceso a datos | Repositorios e interfaces | Abstracción de persistencia |
| Comunicación | HTTPS / REST | Intercambio de información |
| Tiempo real | WebSocket | Comunicación de eventos cuando aplique |
| Contenedores | Docker | Empaquetamiento y ejecución de componentes |
| Servidor web | Nginx | Gestión de solicitudes web y proxy |
| Procesamiento | Workers y colas | Tareas asíncronas previstas |
| Documentos | Repositorio de archivos | Almacenamiento de documentos |
| Correo | SMTP con TLS | Envío de mensajes y notificaciones |
| Respaldo | Servicio externo de almacenamiento | Copias de seguridad y recuperación |
| Monitoreo | Logs y mecanismos de monitoreo | Observabilidad y seguimiento técnico |

### 4.5. Arquitectura de despliegue propuesta

La arquitectura de despliegue plantea una separación entre los clientes, el servidor de aplicación y el almacenamiento de datos.

#### Nodo 1. Cliente

Representa los navegadores web utilizados por los usuarios para acceder a SIGMAVITAL.

Se contempla:

- Navegador web compatible.
- Interfaz React.
- Comunicación segura HTTPS.
- Comunicación WebSocket segura cuando corresponda.
- Acceso mediante mecanismos de autenticación.

#### Nodo 2. Servidor de aplicación

Este nodo alojará los servicios que permiten ejecutar la aplicación.

Se propone:

- Docker como mecanismo de contenerización.
- Nginx como servidor web y proxy.
- Aplicación backend Laravel.
- Componentes de aplicación y dominio.
- Servicios de procesamiento de tareas.
- Mecanismos de comunicación en tiempo real.
- Logs y herramientas de monitoreo.

El servidor de aplicación será el punto de procesamiento central de las solicitudes de los usuarios.

#### Nodo 3. Servidor de base de datos

Este nodo alojará el sistema de almacenamiento relacional.

Se contempla:

- MySQL 8.
- Motor InnoDB.
- Red privada o comunicación restringida.
- Acceso únicamente desde los componentes autorizados de la aplicación.
- Gestión de usuarios y privilegios.
- Respaldos periódicos.
- Procedimientos de recuperación.

La base de datos no estará expuesta directamente a los usuarios finales ni al navegador.

#### Servicios externos

La solución contempla servicios externos de apoyo, sujetos a configuración y contratación:

- Almacenamiento de copias de seguridad.
- Servicio de correo electrónico.
- Servicios de infraestructura cloud.
- Servicios de monitoreo cuando se requieran.

### 4.6. Seguridad de la solución

La seguridad se considera un componente transversal de la arquitectura.

Se propone:

- Comunicación cifrada mediante HTTPS.
- Uso de TLS en las comunicaciones expuestas.
- Autenticación mediante mecanismos de sesión o tokens según el diseño de implementación.
- JWT con vigencia máxima prevista de ocho horas y control de inactividad de quince minutos, conforme a la decisión arquitectónica documentada.
- Autorización basada en roles y permisos.
- Gestión segura de credenciales.
- Protección frente a inyección SQL mediante mecanismos de consulta parametrizada y abstracciones de persistencia.
- Validación de datos recibidos.
- Protección frente a ataques comunes como XSS y CSRF.
- Gestión segura de secretos y variables de entorno.
- Restricción de acceso a la base de datos.
- Registro de eventos relevantes.
- Protección de respaldos.
- Revisión de dependencias y configuración antes del despliegue productivo.

Las medidas anteriores constituyen controles propuestos que deberán implementarse, probarse y verificarse.

### 4.7. Disponibilidad, respaldo y recuperación

La arquitectura contempla mecanismos orientados a reducir los riesgos asociados a la pérdida de información y las interrupciones del servicio.

Se propone:

- Generación de copias de respaldo de la base de datos con la frecuencia que se defina y apruebe para la operación.
- Almacenamiento externo de las copias, con controles de acceso y protección de la información.
- Cifrado de los respaldos según las capacidades del servicio y la configuración implementada.
- Verificación documentada de la integridad de las copias generadas.
- Ejecución de pruebas de restauración para comprobar que los respaldos pueden recuperarse.
- Registro de fecha, resultado, responsable y observaciones de las operaciones de respaldo y restauración.
- Documentación del procedimiento de recuperación y de los pasos para atender fallos.
- Definición y validación de la frecuencia de respaldo y del periodo de retención según el volumen de información y los requisitos operativos aprobados.
- Conservación de evidencias de las verificaciones y pruebas realizadas.
- Mantenimiento del monitoreo básico de servicios y del registro de errores.

La arquitectura de despliegue documentada plantea como objetivos de planificación un RPO de hasta 24 horas y un RTO de hasta 4 horas. Estos valores deberán validarse mediante pruebas, configuración de infraestructura y aprobación de los responsables antes de asumirlos como compromisos operativos.
Como objetivo de planificación, se propone una disponibilidad mensual del 99,5 %, sujeta a aprobación, definición de las condiciones de medición y validación de la infraestructura y los servicios contratados. Este valor no constituye una garantía de disponibilidad en esta etapa.

La disponibilidad mensual del 99,5 % equivale, en un mes de 30 días, a un margen aproximado de 3,6 horas de indisponibilidad. Por tanto, el RTO objetivo de hasta 4 horas no demuestra por sí solo el cumplimiento de ese nivel de disponibilidad: ambos indicadores deberán revisarse conjuntamente, definir sus ventanas de medición, exclusiones y mecanismos de atención, y validarse mediante pruebas y acuerdos de servicio antes de ofrecerlos como compromisos.

### 4.8. Diagramas de arquitectura y despliegue

La propuesta incorpora como anexos gráficos los diagramas derivados de la arquitectura previamente documentada en G2-P1.

**Figura 1. Diagrama de arquitectura de SIGMAVITAL**

Archivo: `Diagrama-Arquitectura-SIGMAVITAL.svg`

Este diagrama representa la organización de la solución en sus capas de presentación, aplicación, dominio e infraestructura, junto con los componentes y relaciones principales.

**Figura 2. Diagrama de despliegue de SIGMAVITAL**

Archivo: `Diagrama-Despliegue-SIGMAVITAL.svg`

Este diagrama representa los nodos previstos para la ejecución de la solución, los componentes de despliegue y las comunicaciones entre cliente, aplicación, base de datos y servicios externos.

Los archivos editables `.drawio` correspondientes se adjuntan para facilitar su revisión y modificación.

Los diagramas representan el modelo técnico propuesto y no certifican la existencia de una infraestructura productiva.

## 5. Especificaciones técnicas

### 5.1. Especificaciones de software

| Elemento | Especificación propuesta |
|---|---|
| Frontend | React 18 |
| Backend | PHP 8.3 |
| Framework backend | Laravel 11 |
| Base de datos | MySQL 8 |
| Motor de almacenamiento | InnoDB |
| Arquitectura | Monolítica modular de cuatro capas |
| API | REST |
| Comunicación web | HTTPS |
| Comunicación en tiempo real | WebSocket / WSS |
| Contenerización | Docker |
| Servidor web | Nginx |
| Acceso a datos | Repositorios e interfaces de persistencia |
| Autenticación | Mecanismo de autenticación definido en la arquitectura |
| Autorización | Roles y permisos |
| Gestión de tareas | Workers y procesamiento asíncrono previsto |
| Correo electrónico | SMTP con TLS |
| Gestión de documentos | Repositorio de archivos |
| Registro | Logs técnicos y de operaciones |
| Respaldo | Copias periódicas y almacenamiento externo |

### 5.2. Especificaciones de infraestructura

Como referencia preliminar de infraestructura cloud se contempla un servidor de 4 vCPU, 8 GiB de memoria RAM y 160 GiB de almacenamiento SSD, tomando como candidato de evaluación a DigitalOcean.

Esta configuración constituye una referencia de planificación basada en la evaluación de proveedores realizada en B1 y deberá verificarse mediante pruebas de carga, estimación de consumo, revisión de servicios y validación de costos.

| Recurso | Especificación de referencia |
|---|---|
| Infraestructura | Cloud |
| Proveedor candidato | DigitalOcean |
| CPU | 4 vCPU |
| Memoria RAM | 8 GiB |
| Almacenamiento | 160 GiB SSD |
| Transferencia | Referencia preliminar de 5 TB |
| Sistema de ejecución | Contenedores Docker |
| Servidor web | Nginx |
| Base de datos | MySQL 8 |
| Conectividad | HTTPS y red privada para servicios internos |
| Respaldo | Servicio externo de almacenamiento |
| Monitoreo | Logs y métricas de infraestructura y aplicación |

La selección final de infraestructura dependerá de la validación de los costos, región, disponibilidad, características del proveedor, seguridad, necesidades de operación y rendimiento esperado.

### 5.3. Especificaciones de comunicación

| Comunicación | Protocolo | Puerto de referencia | Uso |
|---|---|---|---|
| Navegador a aplicación | HTTPS | TCP 443 | Solicitudes web y API |
| Comunicación en tiempo real | WSS | TCP 443 | Eventos en tiempo real |
| Aplicación a base de datos | MySQL | TCP 3306 | Persistencia de información |
| Envío de correo | SMTP STARTTLS | TCP 587 | Notificaciones por correo |
| Transferencia de respaldos | HTTPS/SFTP según configuración | Según servicio | Copias externas |

Los puertos y protocolos indicados representan la configuración prevista. Su habilitación deberá limitarse de acuerdo con las reglas de seguridad y la infraestructura final.

### 5.4. Especificaciones de seguridad

| Control | Especificación propuesta |
|---|---|
| Transporte web | HTTPS |
| Transporte seguro | TLS |
| Autenticación | JWT según decisiones arquitectónicas |
| Vigencia del token | Hasta 8 horas, sujeto a implementación |
| Inactividad | 15 minutos, sujeto a implementación |
| Autorización | RBAC |
| Contraseñas | Hash seguro |
| Consultas | Consultas parametrizadas |
| Validación | Validación de entradas |
| Protección web | Controles frente a XSS y CSRF |
| Base de datos | Acceso restringido |
| Secretos | Variables de entorno y gestión segura |
| Auditoría | Registro de eventos relevantes |
| Respaldos | Cifrado y acceso restringido |

### 5.5. Especificaciones de almacenamiento y respaldo

Se plantea la utilización de almacenamiento externo para respaldos y archivos según las necesidades de la aplicación.

Como candidato preliminar de almacenamiento de respaldo se evaluó Cloudflare R2 en B1. La selección definitiva dependerá del costo real, almacenamiento requerido, transferencia, retención, características del servicio y validación de la estrategia de recuperación.

Se propone:

- Generación de copias de respaldo de la base de datos con la frecuencia que se apruebe.
- Almacenamiento externo de copias con controles de acceso.
- Protección y cifrado de la información respaldada, según la configuración disponible.
- Verificación de integridad de las copias y registro de sus resultados.
- Pruebas documentadas de restauración y comprobación de la información recuperada.
- Registro de fecha, resultado, responsable y observaciones de cada operación.
- Procedimiento documentado para generar, verificar, recuperar y restaurar respaldos.
- Definición y validación de la frecuencia y el periodo de retención antes de la operación.
- Conservación de evidencias de las pruebas de restauración.

La cantidad de almacenamiento, retención y frecuencia deberá ajustarse al volumen de datos y a los requisitos operativos aprobados.

### 5.6. Especificaciones de rendimiento y operación

Los parámetros de rendimiento definitivos deberán establecerse mediante pruebas y mediciónes de la solución implementada.

Se propone evaluar:

- Tiempo de respuesta de las operaciones principales.
- Tiempo de procesamiento de solicitudes.
- Capacidad de concurrencia.
- Consumo de CPU y memoria.
- Rendimiento de consultas.
- Rendimiento de la base de datos.
- Capacidad de procesamiento de tareas.
- Comportamiento de los servicios durante picos de uso.
- Capacidad de recuperación ante fallos.
- Integridad de los registros.

La arquitectura contempla mecanismos de optimización mediante índices de base de datos, separación de responsabilidades, procesamiento asíncrono de tareas y mecanismos de escalamiento de infraestructura cuando se requieran.

### 5.7. Criterios de validación técnica

Antes de considerar la solución apta para producción, se deberán verificar los siguientes aspectos:

- Funcionamiento de los módulos definidos en el alcance.
- Validación de los reportes operativos y de sus filtros por fecha y estado del servicio.
- Verificación de la adaptación responsive de las pantallas principales en dispositivos y resoluciones compatibles.
- Correcta implementación de las reglas de negocio.
- Integración entre frontend, backend y base de datos.
- Funcionamiento de autenticación y autorización.
- Validación de seguridad.
- Pruebas de API.
- Pruebas funcionales.
- Pruebas de integración.
- Pruebas de rendimiento.
- Verificación documentada de la generación e integridad de respaldos.
- Pruebas documentadas de restauración y comprobación de la información recuperada.
- Validación de logs y monitoreo.
- Verificación de configuración de infraestructura.
- Revisión de documentación.
- Aceptación por parte de los responsables del proyecto.

El cumplimiento de estos criterios será evaluado durante las etapas de implementación y validación, por lo que no se considera confirmado en esta propuesta.

---

## 6. Metodología de implementación y cronograma

### 6.1. Metodología de trabajo

La implementación propuesta de SIGMAVITAL se desarrollará mediante un enfoque incremental, organizado por fases y actividades verificables. La metodología permitirá revisar los entregables de cada etapa, identificar desviaciones y validar progresivamente la solución.

Se propone trabajar con las siguientes fases:

1. Planificación y validación de requerimientos.
2. Diseño técnico y preparación de infraestructura.
3. Desarrollo de componentes frontend y backend.
4. Integración de componentes.
5. Pruebas funcionales, técnicas y de seguridad.
6. Corrección de hallazgos.
7. Preparación del despliegue.
8. Capacitación, documentación y aceptación.

Cada fase contará con actividades, dependencias, entregables y criterios de revisión.

### 6.2. Estructura de desglose del trabajo (EDT/WBS)

La siguiente estructura desglosa el trabajo en actividades que permitirán controlar la ejecución de la implementación.

| WBS | Actividad | Entregable |
|---|---|---|
| 1.0 | Planificación del proyecto | Plan de implementación |
| 1.1 | Validación de requerimientos | Requerimientos validados |
| 1.2 | Planificación detallada | Plan de trabajo |
| 2.0 | Diseño y preparación | Diseño técnico |
| 2.1 | Diseño de interfaz y prototipo | Prototipo revisado |
| 2.2 | Diseño de arquitectura y ambiente | Arquitectura y ambiente definidos |
| 2.3 | Diseño de base de datos | Modelo de datos revisado |
| 3.0 | Desarrollo | Componentes implementados |
| 3.1 | Desarrollo frontend | Interfaz implementada |
| 3.2 | Desarrollo backend y API | Servicios implementados |
| 4.0 | Integración | Componentes integrados |
| 4.1 | Integración frontend-backend | Integración funcional |
| 5.0 | Validación | Resultados de pruebas |
| 5.1 | Pruebas de seguridad | Informe de pruebas de seguridad |
| 5.2 | Pruebas funcionales | Informe funcional |
| 5.3 | Pruebas de rendimiento | Informe de rendimiento |
| 5.4 | Correcciones y ajustes | Hallazgos atendidos |
| 6.0 | Preparación de entrega | Entorno preparado |
| 6.1 | Preparación de despliegue | Plan de despliegue |
| 6.2 | Documentación y capacitación | Manuales y capacitación |
| 6.3 | Aceptación final | Acta o registro de aceptación |

### 6.3. Cronograma de actividades

El cronograma ajustado se estima en 38 días hábiles, tomando como referencia jornadas de trabajo consecutivas y las dependencias definidas para las actividades. Incorpora dos actividades derivadas del escenario de negociación académica B5: desarrollo de reportes operativos y fortalecimiento del procedimiento de respaldo. No incluye festivos, interrupciones, tiempos de aprobación externos ni retrasos por cambios de alcance.

| ID | Actividad | Duración (días hábiles) | Predecesoras |
|---|---|---:|---|
| T01 | Validación de requerimientos | 3 | — |
| T02 | Planificación detallada | 2 | T01 |
| T03 | Diseño de interfaz y prototipo | 4 | T01 |
| T04 | Diseño de arquitectura y preparación del ambiente | 4 | T02 |
| T05 | Diseño y revisión de base de datos | 3 | T02 |
| T06 | Desarrollo frontend | 5 | T03, T04 |
| T07 | Desarrollo backend y API | 7 | T04, T05 |
| T16 | Desarrollo de reportes operativos con filtros por fecha y estado del servicio | 2 | T06, T07 |
| T08 | Integración frontend-backend y reportes | 4 | T06, T07, T16 |
| T09 | Pruebas de seguridad | 3 | T08 |
| T10 | Pruebas funcionales | 4 | T08 |
| T11 | Pruebas de rendimiento | 2 | T09 |
| T12 | Correcciones y ajustes | 4 | T10, T11 |
| T13 | Preparación de despliegue | 2 | T12 |
| T17 | Fortalecimiento y verificación del procedimiento de respaldo | 1 | T13 |
| T14 | Documentación y capacitación | 3 | T13, T17 |
| T15 | Aceptación final | 1 | T13, T14 |

### 6.4. Análisis de dependencias y ruta crítica

Para calcular la ruta crítica se utiliza un modelo de programación por actividades con dependencias, duración estimada en días hábiles y análisis de tiempos tempranos y tardíos.

Se consideran:

- **Inicio temprano (ES):** momento más temprano en el que puede iniciar una actividad.
- **Fin temprano (EF):** momento más temprano en el que puede finalizar.
- **Inicio tardío (LS):** momento máximo en el que puede iniciar sin retrasar el proyecto.
- **Fin tardío (LF):** momento máximo en el que puede finalizar sin retrasar el proyecto.
- **Holgura:** tiempo que puede retrasarse una actividad sin afectar la duración total planificada.

La holgura se calcula mediante:

**Holgura = LS - ES**

### 6.5. Cálculo de tiempos y holguras

| ID | Duración | ES | EF | LS | LF | Holgura |
|---|---:|---:|---:|---:|---:|---:|
| T01 | 3 | 0 | 3 | 0 | 3 | 0 |
| T02 | 2 | 3 | 5 | 3 | 5 | 0 |
| T03 | 4 | 3 | 7 | 7 | 11 | 4 |
| T04 | 4 | 5 | 9 | 5 | 9 | 0 |
| T05 | 3 | 5 | 8 | 6 | 9 | 1 |
| T06 | 5 | 9 | 14 | 11 | 16 | 2 |
| T07 | 7 | 9 | 16 | 9 | 16 | 0 |
| T16 | 2 | 16 | 18 | 16 | 18 | 0 |
| T08 | 4 | 18 | 22 | 18 | 22 | 0 |
| T09 | 3 | 22 | 25 | 22 | 25 | 0 |
| T10 | 4 | 22 | 26 | 23 | 27 | 1 |
| T11 | 2 | 25 | 27 | 25 | 27 | 0 |
| T12 | 4 | 27 | 31 | 27 | 31 | 0 |
| T13 | 2 | 31 | 33 | 31 | 33 | 0 |
| T17 | 1 | 33 | 34 | 33 | 34 | 0 |
| T14 | 3 | 34 | 37 | 34 | 37 | 0 |
| T15 | 1 | 37 | 38 | 37 | 38 | 0 |

Los tiempos se expresan desde el inicio del proyecto, tomando el día 0 como punto de referencia para los cálculos.

### 6.6. Ruta crítica identificada

La ruta crítica de la planificación ajustada está conformada por:

**T01 → T02 → T04 → T07 → T16 → T08 → T09 → T11 → T12 → T13 → T17 → T14 → T15**

| Actividad crítica | Duración |
|---|---:|
| T01 - Validación de requerimientos | 3 días |
| T02 - Planificación detallada | 2 días |
| T04 - Diseño de arquitectura y ambiente | 4 días |
| T07 - Desarrollo backend y API | 7 días |
| T16 - Desarrollo de reportes operativos | 2 días |
| T08 - Integración frontend-backend y reportes | 4 días |
| T09 - Pruebas de seguridad | 3 días |
| T11 - Pruebas de rendimiento | 2 días |
| T12 - Correcciones y ajustes | 4 días |
| T13 - Preparación de despliegue | 2 días |
| T17 - Fortalecimiento y verificación de respaldos | 1 día |
| T14 - Documentación y capacitación | 3 días |
| T15 - Aceptación final | 1 día |
| **Duración total estimada** | **38 días hábiles** |

Las actividades de esta ruta presentan holgura cero bajo el modelo de planificación utilizado. Cualquier retraso en una de ellas podría afectar la fecha estimada de finalización, por lo que deberán recibir seguimiento prioritario.

Las actividades T03, T05, T06 y T10 cuentan con holguras estimadas de 4, 1, 2 y 1 días respectivamente. Estas holguras no deben considerarse tiempo libre, sino margen de planificación sujeto al cumplimiento de sus dependencias.

### 6.7. Hitos del proyecto

| Hito | Descripción | Referencia |
|---|---|---|
| H1 | Requerimientos y planificación validados | Finalización T02 |
| H2 | Diseño técnico aprobado | Finalización T04 y T05 |
| H3 | Desarrollo de componentes y reportes finalizado | Finalización T06, T07 y T16 |
| H4 | Integración completada | Finalización T08 |
| H5 | Validaciones y pruebas completadas | Finalización T11 y T12 |
| H6 | Despliegue preparado y procedimiento de respaldo verificado | Finalización T13 y T17 |
| H7 | Capacitación y documentación finalizadas | Finalización T14 |
| H8 | Aceptación final | Finalización T15 |

### 6.8. Seguimiento y control del cronograma

Se propone realizar seguimiento periódico al cronograma mediante:

- Revisión del avance de las actividades.
- Comparación de duración estimada frente a duración real.
- Verificación de entregables.
- Control de actividades críticas.
- Registro de riesgos y bloqueos.
- Revisión de dependencias.
- Identificación de retrasos.
- Ajuste del cronograma mediante aprobación de cambios.
- Registro de acuerdos y decisiones.

La planificación ajustada de 38 días hábiles corresponde a la versión 1.1. La estimación inicial de 35 días hábiles pertenece a la línea base de la versión 1.0. La planificación ajustada deberá validarse con la disponibilidad del equipo, recursos, requerimientos y condiciones reales de implementación.

---

## 7. Equipo de trabajo y responsabilidades

La ejecución de la propuesta técnica requiere una distribución organizada de responsabilidades entre los integrantes del equipo de trabajo. La siguiente asignación se plantea como una propuesta de roles y funciones para facilitar la planificación, coordinación, implementación, seguimiento y validación de SIGMAVITAL.

### 7.1. Integrantes y roles propuestos

| Integrante | Rol propuesto | Responsabilidades |
|---|---|---|
| Nicolás Esteban Aldana Doria | Líder y coordinador del proyecto | Coordinar actividades, seguimiento del cronograma, gestión de acuerdos, comunicación del equipo y revisión general de entregables. |
| Juan José Horta Méndez | Analista de requerimientos y documentación | Apoyar la revisión de requerimientos, elaboración y organización de documentación, trazabilidad y revisión de entregables. |
| Juan Miguel Muñoz Castañeda | Desarrollador y responsable de integración | Apoyar el desarrollo de componentes, integración de módulos, revisión técnica y validación de funcionamiento. |
| Miguel Ángel Estrada Torrentes | Diseñador técnico y apoyo en pruebas | Apoyar el diseño técnico, documentación de arquitectura, preparación de pruebas, análisis de resultados y revisión de aspectos técnicos. |

### 7.2. Coordinación del equipo

Se propone realizar reuniones periódicas de seguimiento para revisar el estado de las actividades, identificar bloqueos, validar entregables y tomar decisiones relacionadas con el alcance y cronograma.

La coordinación del equipo deberá considerar:

- Seguimiento de las actividades asignadas.
- Revisión de los entregables y criterios de aceptación.
- Registro de avances, bloqueos y riesgos.
- Comunicación de cambios que puedan afectar el alcance o cronograma.
- Coordinación de las actividades de integración y pruebas.
- Revisión final de la documentación y propuesta técnica.

### 7.3. Responsabilidad compartida

Los integrantes del equipo participarán en la revisión de la propuesta técnica, la identificación de riesgos, la validación de entregables y la preparación de la documentación final. La distribución de roles podrá ajustarse de acuerdo con la disponibilidad, capacidades y necesidades del proyecto.

La asignación descrita constituye una propuesta organizativa y no implica que todas las actividades hayan sido ejecutadas o que los roles se encuentren formalmente asignados.

---
## 8. Propuesta económica

La propuesta económica de SIGMAVITAL se estructura a partir del presupuesto de referencia elaborado en el Producto 2 (B2), considerando los recursos humanos, infraestructura tecnológica, servicios de respaldo, monitoreo, soporte, dominio y capacitación.

Los valores presentados corresponden a una estimación presupuestal y comercial, por lo que deberán validarse mediante cotizaciones, disponibilidad de recursos y condiciones contractuales antes de formalizar la contratación.

### 8.1. Resumen de costos estimados

| Concepto | Valor estimado (COP) |
|---|---:|
| Talento humano | $8.640.000 |
| Infraestructura cloud (36 meses) | $6.912.000 |
| Servicio de respaldo (36 meses) | $216.000 |
| Monitoreo (36 meses) | $5.400.000 |
| Soporte (36 meses) | $18.000.000 |
| Dominio y DNS (3 años) | $300.000 |
| Capacitación | $300.000 |
| Licencias | $0 |
| Hardware | $0 |
| **Costo base estimado** | **$55.464.000** |

### 8.2. Contingencia y costos tributarios

El presupuesto contempla una reserva para contingencias estimada mediante el análisis de riesgos y necesidades potenciales de ejecución.

| Concepto | Valor estimado (COP) |
|---|---:|
| Costo base | $55.464.000 |
| Reserva de contingencia estimada | $1.900.000 |
| **Subtotal antes de IVA** | **$57.364.000** |
| IVA estimado (19%) | $10.899.160 |
| **Total estimado del proyecto** | **$68.263.160** |

La reserva de contingencia corresponde a una estimación para atender posibles desviaciones, necesidades adicionales o situaciones no previstas. Su utilización estará sujeta a evaluación y autorización.

### 8.3. Precio comercial estimado

Como referencia comercial, se considera un margen del 15% sobre el precio comercial, calculado de manera que cubra el costo total estimado.

| Concepto | Valor estimado (COP) |
|---|---:|
| Costo total estimado | $68.263.160 |
| Margen comercial estimado (15%) | $12.046.440 |
| **Precio comercial base (version 1.0)** | **$80.309.600** |

Para reflejar los ajustes definidos en el escenario de negociación académica B5, se presenta el siguiente ajuste comercial sobre el precio base de la versión 1.0:

| Concepto | Valor estimado (COP) |
|---|---:|
| Precio comercial base de la versión 1.0 | $80.309.600 |
| Costo adicional B5 antes de IVA | $1.200.000 |
| IVA estimado del costo adicional (19%) | $228.000 |
| Costo adicional B5 con IVA | $1.428.000 |
| Costo total estimado ajustado de la versión 1.1 | $69.691.160 |
| Margen comercial estimado de la versión 1.1 (15%) | $12.298.440 |
| Incremento del precio comercial por B5 | $1.680.000 |
| **Precio comercial ajustado de la versión 1.1** | **$81.989.600** |

El ajuste B5 comprende reportes operativos ($700.000) y fortalecimiento del procedimiento de respaldo ($500.000), para un incremento de costos de $1.200.000 antes de IVA. Al incluir el IVA estimado del 19% ($228.000), el costo adicional asciende a $1.428.000. El costo total estimado ajustado de la versión 1.1 es de $69.691.160 COP. Para conservar el margen comercial del 15% sobre el precio de venta, el precio comercial aumenta $1.680.000 frente a la versión 1.0, pasando de $80.309.600 a $81.989.600 COP. El margen comercial estimado de la versión 1.1 es de $12.298.440 COP. Estos valores son estimaciones y quedan sujetos a validación tributaria y confirmación por una contraparte real.

El precio comercial estimado constituye una referencia para la presentación de la propuesta y deberá ajustarse conforme a las condiciones de negociación, alcance contractual, obligaciones tributarias y acuerdos con el cliente.

### 8.4. Escenarios de referencia

Se contemplan escenarios de valor comercial para facilitar el análisis de alternativas y la evaluación de posibles ajustes al alcance de SIGMAVITAL.

| Escenario | Valor de referencia (COP) |
|---|---:|
| Escenario A | $45.000.000 |
| Escenario B | $70.000.000 |
| Escenario C | $110.000.000 |
| Escenario D | $160.000.000 |

Los escenarios son referencias de análisis y no representan ofertas definitivas ni cotizaciones formalizadas. Su evaluación deberá considerar las funcionalidades, recursos, servicios, niveles de soporte y condiciones requeridas en cada alternativa.

### 8.5. Consideraciones presupuestales

- Los valores de infraestructura y servicios recurrentes se proyectan para un horizonte de 36 meses, cuando aplica.
- Los costos de cloud, respaldo, monitoreo, soporte y dominio están sujetos a cambios de tarifas, proveedores, condiciones de servicio y tasas de conversión.
- La estimación no constituye una cotización formal de proveedores.
- La infraestructura propuesta deberá validarse antes de la contratación y despliegue.
- Los valores de contingencia y margen comercial se consideran en el modelo presupuestal de referencia.
- La propuesta económica deberá revisarse si se modifica el alcance funcional, técnico, temporal o contractual.

La estimación económica se encuentra relacionada con el presupuesto detallado del Producto 2 (B2), que constituye el soporte de cálculo de los valores presentados.

---
## 9. Gestión de riesgos

La gestión de riesgos de SIGMAVITAL tiene como propósito identificar, evaluar, priorizar y establecer respuestas frente a situaciones que puedan afectar el alcance, cronograma, presupuesto, seguridad, calidad o disponibilidad de la solución propuesta.

La matriz presentada constituye una evaluación preventiva y estimada de riesgos. Su seguimiento deberá realizarse durante las fases de planificación, desarrollo, integración, pruebas, despliegue y operación.

### 9.1. Metodología de evaluación

Para la estimación de los riesgos se utiliza el análisis de probabilidad e impacto económico potencial.

- **Probabilidad (P):** posibilidad estimada de ocurrencia del riesgo, expresada como porcentaje.
- **Impacto económico (I):** costo potencial estimado asociado a la materialización del riesgo.
- **Valor esperado (VE):** estimación monetaria de exposición al riesgo.

La fórmula utilizada es:

**VE = Probabilidad × Impacto económico**

La probabilidad se expresa en forma decimal para efectuar el cálculo.

### 9.2. Matriz de riesgos

| ID | Riesgo identificado | Probabilidad | Impacto estimado (COP) | Valor esperado (COP) | Respuesta propuesta |
|---|---|---:|---:|---:|---|
| R01 | Indisponibilidad de infraestructura cloud o servicios externos | 20% | $1.000.000 | $200.000 | Monitoreo, revisión de disponibilidad, procedimientos de recuperación y evaluación del proveedor. |
| R02 | Pérdida, corrupción o inaccesibilidad de información | 10% | $2.000.000 | $200.000 | Copias de respaldo periódicas, verificación de integridad y pruebas de restauración. |
| R03 | Vulnerabilidades de seguridad o acceso no autorizado | 20% | $1.500.000 | $300.000 | Validaciones de seguridad, control de acceso, autenticación, revisión de dependencias y pruebas. |
| R04 | Retrasos en actividades críticas del cronograma | 30% | $1.500.000 | $450.000 | Seguimiento de ruta crítica, revisión de dependencias, control de bloqueos y gestión de cambios. |
| R05 | Cambios de alcance o nuevos requerimientos | 30% | $1.000.000 | $300.000 | Formalizar cambios, evaluar impacto en tiempo y costo y obtener aprobación antes de ejecutarlos. |
| R06 | Fallas de integración entre frontend, backend y base de datos | 25% | $1.000.000 | $250.000 | Integración incremental, pruebas de interfaces, validación de contratos y revisión técnica. |
| R07 | Incremento de costos de proveedores o servicios tecnológicos | 20% | $1.000.000 | $200.000 | Revisar tarifas, evaluar alternativas, controlar consumos y actualizar las estimaciones presupuestales. |
| **Total** | | | | **$1.900.000** | |

### 9.3. Priorización de riesgos

Los riesgos identificados deberán priorizarse de acuerdo con su probabilidad de ocurrencia, impacto potencial, dependencia de actividades críticas y capacidad de afectar los objetivos del proyecto.

Se propone prestar atención prioritaria a:

- **R04:** retrasos en actividades críticas, debido a su posible impacto sobre la duración estimada de 38 días hábiles de la versión 1.1.
- **R05:** cambios de alcance, debido a su efecto sobre los costos, actividades y entregables.
- **R03:** seguridad de la información, por su relación con la confidencialidad, integridad y disponibilidad de los datos.
- **R02:** pérdida o inaccesibilidad de información, por la necesidad de mantener mecanismos de respaldo y recuperación.
- **R06:** integración de componentes, por su dependencia del funcionamiento conjunto de frontend, backend e infraestructura.

La priorización deberá revisarse periódicamente y actualizarse conforme se obtenga información real del proyecto.

### 9.4. Plan de respuesta y seguimiento

Las respuestas propuestas contemplan medidas preventivas, controles de seguimiento y acciones de contingencia.

| Riesgo | Acción preventiva | Acción de contingencia |
|---|---|---|
| R01 | Monitoreo de servicios y evaluación de infraestructura. | Activar procedimientos de recuperación y revisar alternativas de servicio. |
| R02 | Copias de respaldo verificadas y políticas de conservación. | Restaurar respaldos y evaluar integridad de la información recuperada. |
| R03 | Pruebas de seguridad y controles de acceso. | Aislar el componente afectado, corregir la vulnerabilidad y revisar registros. |
| R04 | Seguimiento de ruta crítica y dependencias. | Replanificar actividades y asignar recursos según aprobación. |
| R05 | Control de alcance y aprobación de cambios. | Ajustar cronograma y presupuesto mediante revisión formal. |
| R06 | Pruebas progresivas de integración. | Corregir interfaces, contratos o dependencias y repetir pruebas. |
| R07 | Seguimiento de tarifas y consumos. | Ajustar recursos, revisar proveedores o solicitar aprobación presupuestal. |

### 9.5. Relación con la reserva de contingencia

La estimación del valor esperado de los riesgos identificados asciende a $1.900.000 COP, valor que se utiliza como referencia para la reserva de contingencia considerada en el presupuesto del Producto 2 (B2).

Esta relación permite conectar la evaluación preventiva de riesgos con la planificación económica de la propuesta. No obstante, el valor esperado constituye una estimación y no garantiza que los costos reales de materialización de los riesgos sean iguales o inferiores a la reserva.

La reserva deberá ser administrada mediante revisión, autorización y registro de su utilización. En caso de que los riesgos materializados superen el valor previsto, será necesario evaluar ajustes al presupuesto y al alcance.

### 9.6. Seguimiento y actualización

Se propone revisar la matriz de riesgos durante las reuniones de seguimiento y en los principales hitos del cronograma.

El seguimiento deberá incluir:

- Revisión de la probabilidad y el impacto estimado.
- Identificación de riesgos nuevos.
- Registro de riesgos materializados.
- Seguimiento de las acciones preventivas y correctivas.
- Evaluación de la utilización de la reserva de contingencia.
- Actualización de responsables y acciones.
- Comunicación de riesgos que afecten el cronograma, alcance o presupuesto.

La matriz constituye una herramienta de planificación que deberá actualizarse durante la ejecución de SIGMAVITAL.

---
## 10. Garantía y soporte

La propuesta contempla un esquema de garantía técnica y soporte orientado a atender defectos atribuibles a los componentes desarrollados, acompañar la estabilización de la solución y facilitar la continuidad de los servicios tecnológicos, sujeto a las condiciones que se establezcan en el acuerdo contractual.

Las condiciones descritas constituyen una propuesta de servicio y deberán formalizarse antes de su aplicación.

### 10.1. Garantía técnica propuesta

Se propone establecer un periodo inicial de garantía de 90 días calendario, contados a partir de la aceptación formal de la solución, sujeto a aprobación contractual.

Durante este periodo, se contempla atender defectos reproducibles atribuibles a los componentes desarrollados dentro del alcance aprobado.

La garantía propuesta comprende:

- Corrección de defectos funcionales atribuibles al desarrollo entregado.
- Revisión de errores reproducibles en componentes de la aplicación.
- Ajustes correctivos derivados de defectos identificados dentro del alcance.
- Verificación de correcciones mediante pruebas.
- Registro de las incidencias atendidas.

La garantía no contempla automáticamente nuevas funcionalidades, cambios de alcance, modificaciones solicitadas después de la aceptación, fallas atribuibles a servicios de terceros ni daños ocasionados por intervenciones no autorizadas.

### 10.2. Esquema de soporte propuesto

Se propone un esquema de soporte técnico orientado a la recepción, clasificación, seguimiento y atención de incidentes y solicitudes relacionadas con SIGMAVITAL.

| Nivel | Tipo de atención | Descripción |
|---|---|---|
| Nivel 1 | Atención inicial | Registro de solicitudes, clasificación, identificación básica y comunicación con el usuario. |
| Nivel 2 | Atención técnica | Análisis de errores, revisión de componentes, configuración y problemas de aplicación. |
| Nivel 3 | Atención especializada | Análisis de problemas complejos, arquitectura, infraestructura, integración o base de datos. |

### 10.3. Clasificación y tiempos de respuesta propuestos

Los siguientes tiempos corresponden a objetivos de respuesta inicial, no a tiempos garantizados de solución.

| Prioridad | Descripción | Tiempo de respuesta inicial propuesto |
|---|---|---|
| Crítica | Indisponibilidad general o afectación severa del servicio. | Hasta 4 horas hábiles. |
| Alta | Funcionalidad principal afectada con impacto significativo. | Hasta 8 horas hábiles. |
| Media | Problema parcial o afectación con alternativa de operación. | Hasta 1 día hábil. |
| Baja | Solicitud menor, consulta o inconveniente sin impacto crítico. | Hasta 2 días hábiles. |

Los tiempos deberán revisarse, negociarse y formalizarse en el acuerdo de soporte. La atención dependerá de los canales definidos, disponibilidad del equipo y condiciones contractuales.

### 10.4. Mantenimiento

Se proponen las siguientes actividades de mantenimiento:

| Tipo de mantenimiento | Actividades propuestas |
|---|---|
| Correctivo | Corrección de defectos y errores identificados. |
| Preventivo | Revisión de dependencias, registros, configuración y componentes tecnológicos. |
| Adaptativo | Ajustes derivados de cambios en plataformas, infraestructura o servicios externos, sujetos a aprobación. |
| Evolutivo | Incorporación de nuevas funcionalidades o mejoras mediante evaluación y aprobación de alcance. |

Las actividades adaptativas y evolutivas que impliquen nuevos requerimientos, recursos o costos deberán evaluarse y formalizarse antes de su ejecución.

### 10.5. Canales y registro de soporte

Se propone utilizar canales de comunicación formalmente acordados para recibir, registrar y hacer seguimiento a las solicitudes de soporte.

Cada solicitud deberá registrar, cuando aplique:

- Identificador de la solicitud.
- Fecha y hora de registro.
- Descripción del incidente o requerimiento.
- Prioridad asignada.
- Responsable de atención.
- Estado de seguimiento.
- Acciones realizadas.
- Fecha de cierre y resultado.

El canal y herramienta de registro deberán definirse antes del inicio del servicio.

### 10.6. Alcance y exclusiones

El soporte propuesto se limita a los componentes y servicios incluidos en el alcance contractual de SIGMAVITAL.

Se consideran exclusiones sujetas a revisión contractual:

- Nuevas funcionalidades no incluidas en el alcance aprobado.
- Intervenciones sobre sistemas externos no administrados por el equipo.
- Fallas derivadas de modificaciones realizadas por terceros sin autorización.
- Problemas de conectividad, infraestructura o servicios externos fuera del control del equipo, salvo las actividades de diagnóstico que se acuerden.
- Recuperación de información cuando no existan respaldos disponibles o las condiciones de recuperación excedan los servicios contratados.
- Servicios adicionales que impliquen nuevos costos o recursos no presupuestados.

### 10.7. Continuidad y recuperación

Se propone mantener procedimientos documentados de respaldo, monitoreo y recuperación que permitan atender situaciones de indisponibilidad o pérdida de información.

Los objetivos de recuperación de referencia definidos en la arquitectura propuesta son:

- **RTO objetivo:** hasta 4 horas.
- **RPO objetivo:** hasta 24 horas.

Estos valores son objetivos de diseño sujetos a validación mediante pruebas de recuperación, disponibilidad de infraestructura, configuración de respaldos y condiciones del servicio contratado. No constituyen garantías de recuperación verificadas.

La estrategia de continuidad deberá incluir revisión de respaldos, procedimientos de restauración, evaluación de dependencias y registro de resultados de pruebas.

---
## 11. Condiciones comerciales y propiedad intelectual

Las condiciones comerciales y de propiedad intelectual establecen los criterios propuestos para la formalización, aceptación, utilización y administración de los entregables de SIGMAVITAL. Estas condiciones deberán acordarse entre las partes antes de iniciar una contratación o ejecución formal.

### 11.1. Condiciones comerciales

La propuesta económica presentada en la sección 8 constituye una estimación de costos y precio de referencia para la implementación y prestación de los servicios asociados a SIGMAVITAL.

Las condiciones comerciales propuestas son:

| Condición | Descripción propuesta |
|---|---|
| Modalidad de contratación | Contratación por alcance y entregables definidos. |
| Valor comercial ajustado de la propuesta | $81.989.600 COP, sujeto a confirmación. |
| Moneda | Pesos colombianos (COP). |
| Duración estimada de implementación | 38 días hábiles, según cronograma ajustado de la versión 1.1. |
| Servicios tecnológicos | Sujetos a las configuraciones, consumos y tarifas de proveedores. |
| Soporte y garantía | Según las condiciones propuestas en la sección 10. |
| Cambios de alcance | Requieren evaluación técnica, económica y aprobación. |
| Forma de pago | Deberá acordarse y formalizarse entre las partes. |

El valor estimado no constituye una oferta contractual definitiva ni una cotización vinculante. Su formalización deberá contemplar la revisión de costos, impuestos, condiciones de proveedores, alcance y demás aspectos comerciales.

### 11.2. Propuesta de esquema de pagos

Se propone un esquema de pagos asociado al cumplimiento de entregables y avances verificables del proyecto.

| Hito de pago | Entregable asociado | Porcentaje propuesto |
|---|---|---:|
| P1 | Aprobación del alcance y planificación | 20% |
| P2 | Diseño técnico y arquitectura aprobados | 20% |
| P3 | Desarrollo e integración de componentes | 30% |
| P4 | Pruebas, validación y aceptación | 20% |
| P5 | Entrega final, documentación y capacitación | 10% |
| **Total** | | **100%** |

Los porcentajes anteriores son una distribución comercial propuesta y deberán ser aprobados y formalizados. Los pagos estarán sujetos a los procedimientos de aceptación, facturación y demás condiciones acordadas.

### 11.3. Propiedad intelectual

Se propone establecer las siguientes condiciones generales de propiedad intelectual, sujetas a revisión y formalización contractual:

- Los entregables específicos desarrollados para SIGMAVITAL deberán contar con condiciones de titularidad, uso o cesión de derechos claramente establecidas en el acuerdo contractual.
- Los componentes, herramientas, librerías, frameworks y tecnologías de terceros conservarán las condiciones de sus respectivas licencias.
- El uso de software de código abierto deberá respetar las licencias, obligaciones y restricciones aplicables.
- Los documentos técnicos, diagramas, manuales, diseños y demás entregables deberán entregarse conforme al alcance aprobado.
- Los derechos sobre herramientas, componentes preexistentes, metodologías y recursos utilizados por el equipo deberán identificarse y diferenciarse de los entregables específicos del proyecto.

La titularidad o cesión de derechos patrimoniales, cuando corresponda, deberá formalizarse mediante los instrumentos jurídicos aplicables.

### 11.4. Uso y acceso a la solución

Se propone que la organización destinataria de SIGMAVITAL disponga de acceso a la solución y a los entregables incluidos en el alcance aprobado, de acuerdo con las condiciones de uso, administración y titularidad que se formalicen.

El acceso a la solución deberá contemplar, cuando aplique:

- Acceso a la aplicación según roles y permisos establecidos.
- Entrega de documentación técnica y funcional.
- Información sobre configuración e instalación.
- Procedimientos de respaldo y recuperación.
- Información sobre dependencias y licencias.
- Credenciales administrativas mediante mecanismos seguros de entrega.
- Procedimientos de transición o transferencia de conocimiento.

### 11.5. Confidencialidad y protección de información

Las partes deberán establecer compromisos de confidencialidad y protección de la información relacionados con el uso, desarrollo, pruebas, administración y operación de SIGMAVITAL.

Se propone:

- Limitar el acceso a la información según responsabilidades y necesidades.
- Evitar la divulgación no autorizada de información.
- Utilizar mecanismos de autenticación y control de acceso.
- Proteger la información durante la transmisión y almacenamiento.
- Evitar el uso de datos reales en pruebas cuando no resulte necesario.
- Gestionar incidentes de seguridad mediante procedimientos definidos.
- Establecer condiciones para la devolución, conservación o eliminación de información al finalizar la relación contractual, según corresponda.

Las obligaciones aplicables deberán definirse de acuerdo con la legislación, el contrato y las políticas de la organización destinataria.

### 11.6. Aceptación de entregables

Se propone que cada entregable sea revisado por la parte destinataria conforme a los criterios de aceptación establecidos en el alcance y cronograma.

El proceso de aceptación deberá contemplar:

1. Presentación del entregable.
2. Revisión técnica y funcional.
3. Registro de observaciones.
4. Corrección de observaciones atribuibles al alcance acordado.
5. Verificación de correcciones.
6. Aprobación formal del entregable.

La aceptación deberá quedar documentada mediante los mecanismos definidos entre las partes.

### 11.7. Cambios y modificaciones contractuales

Las modificaciones al alcance, cronograma, presupuesto, especificaciones o condiciones comerciales deberán registrarse, evaluarse y aprobarse antes de su ejecución.

El proceso propuesto contempla:

- Registro de la solicitud de cambio.
- Análisis de impacto técnico.
- Evaluación de impacto económico y temporal.
- Revisión de riesgos.
- Aprobación o rechazo.
- Actualización de documentos y planificación, cuando corresponda.

Los cambios aprobados deberán reflejarse en la documentación de control del proyecto.

---
## 12. Vigencia de la propuesta y anexos

### 12.1. Vigencia

La presente propuesta técnica, identificada como versión 1.1 y fechada el 2 de diciembre de 2026, incorpora los ajustes del escenario de negociación académica B5 y actualiza la planificación y estimación comercial del proyecto SIGMAVITAL. Su formalización queda pendiente de confirmación por una contraparte real.

Se propone una vigencia comercial de treinta (30) días calendario contados a partir de la fecha de presentación, sujeta a confirmación por parte de las partes interesadas. Transcurrido este periodo, los valores, disponibilidad de recursos, condiciones de prestación del servicio y estimaciones de cronograma podrán ser revisados y actualizados.

### 12.2. Condiciones de interpretación

Los valores económicos, tiempos, recursos tecnológicos, configuraciones, niveles de servicio y condiciones descritos en este documento corresponden a estimaciones y planteamientos técnicos de carácter preliminar.

La implementación definitiva estará condicionada a:

- La aprobación formal de la propuesta.
- La confirmación del alcance y los requerimientos.
- La disponibilidad de recursos humanos y tecnológicos.
- La validación de costos, proveedores y condiciones comerciales.
- La aprobación del cronograma definitivo.
- La formalización de los acuerdos contractuales aplicables.

Los elementos descritos como objetivos de disponibilidad, seguridad, recuperación, soporte y rendimiento deberán verificarse mediante pruebas y acuerdos correspondientes, y no se consideran resultados garantizados en esta etapa.

### 12.3. Anexos y documentos de referencia

La presente propuesta se complementa con los documentos y evidencias elaborados dentro del proceso de planificación técnica del proyecto SIGMAVITAL, particularmente:

- **A1 a A6 – Evidencias de especificaciones técnicas de G3-P1:** fichas, referencias, inventario de componentes y licencias, parámetros de capacidad y servicio, y estimación económica, según la estructura de evidencias del producto.
- **B1 – Comparativo de proveedores y recursos tecnológicos:** análisis preliminar de alternativas de infraestructura, almacenamiento y servicios.
- **B2 – Presupuesto detallado:** estimación de costos, escenarios económicos, contingencia, impuestos y margen de referencia.
- **B3 – Propuesta técnica y comercial base v1.0:** línea base técnica, de alcance, cronograma y costos del proyecto.
- **B4 – Presentación de la propuesta:** material de exposición y estrategia de negociación; su presentación efectiva deberá respaldarse con la evidencia correspondiente.
- **B5 – Acta de validación/negociación:** registro del escenario académico de ajustes; la aceptación por una contraparte real permanece pendiente.
- **B6 – Checklist y matriz de ANS:** propuesta de niveles de servicio y criterios de seguimiento, sujeta a revisión y formalización.
- **B7 – Propuesta técnica ajustada v1.1:** presente documento, que integra alcance, arquitectura, especificaciones, cronograma, equipo, costos, riesgos, soporte y condiciones comerciales.

Los documentos complementarios deberán conservar su identificación, versión y ubicación dentro de la estructura documental del proyecto, de manera que faciliten la trazabilidad y revisión de la propuesta.

### 12.4. Aprobación

La aprobación de esta propuesta deberá registrarse mediante el mecanismo acordado entre las partes interesadas, incluyendo la aceptación del alcance, cronograma, presupuesto, entregables y condiciones aplicables.

La aprobación formal permitirá establecer la línea base para la ejecución y el seguimiento del proyecto, así como para el control de los cambios posteriores.

---
**Control de cambios**

| Versión | Fecha | Descripción |
|---|---|---|
| 1.0 | 2026-12-01 | Creación inicial y desarrollo de las secciones 1 a 6 |
| 1.1 | 2026-12-02 | Ajustes de la negociación académica B5: reportes T16, fortalecimiento del procedimiento de respaldo T17, cronograma de 38 días hábiles y actualización comercial a $81.989.600 COP. Pendiente de confirmación por contraparte real. |
