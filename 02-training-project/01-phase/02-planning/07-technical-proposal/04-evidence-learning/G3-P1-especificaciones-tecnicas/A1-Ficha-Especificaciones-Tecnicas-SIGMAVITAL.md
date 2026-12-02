# A1 - Ficha de Especificaciones Técnicas de SIGMAVITAL

## 1. Identificación de la solución

| Campo | Especificación |
|---|---|
| Nombre del proyecto | SIGMAVITAL |
| Nombre de la solución | Sistema Gestor de Ambulancias (SGA) |
| Tipo de solución | Aplicación web de gestión operativa y administrativa |
| Dominio funcional | Gestión de servicios de ambulancias y atención prehospitalaria |
| Documento | A1 - Ficha de Especificaciones Técnicas |
| Fase | G3 - Propuesta técnica |
| Producto | G3-P1 - Especificaciones técnicas |
| Versión documental | 1.0 |
| Estado | Propuesta técnica documentada, pendiente de validación integral |
| Moneda de referencia | COP |
| Fuente principal | Documentación de análisis G1 y arquitectura G2 del proyecto SIGMAVITAL |

## 2. Objetivo de la solución

SIGMAVITAL tiene como objetivo centralizar y gestionar información relacionada con
la operación de servicios de ambulancias, facilitando el registro, seguimiento,
asignación, control y trazabilidad de las actividades operativas y administrativas.

La solución contempla módulos relacionados con solicitudes, servicios,
ambulancias, asignaciones de personal, pacientes, proveedores, contratos,
documentos, novedades operativas, visitantes, PQRS, gestión financiera y auditoría.

## 3. Características técnicas generales

| Característica | Especificación |
|---|---|
| Tipo de arquitectura | Monolito modular |
| Arquitectura lógica | Cuatro capas documentadas |
| Backend | PHP 8.3 con Laravel 11 |
| Frontend | React 18 con Vite |
| Comunicación frontend-backend | API REST sobre HTTPS |
| Comunicación en tiempo real | WebSockets, Laravel Echo y Reverb, según propuesta |
| Motor de base de datos | MySQL 8.0 |
| Motor de almacenamiento | InnoDB |
| Persistencia | PDO/MySQL, según documentación arquitectónica |
| Infraestructura propuesta | Docker y Docker Compose |
| Servidor web | Nginx |
| Protocolo web | HTTPS |
| Puerto web propuesto | TCP 443 |
| Puerto de base de datos | TCP 3306, en red privada |
| Correo electrónico | SMTP con TLS, puerto 587 propuesto |
| Autenticación | JWT, según arquitectura documentada |
| Control de acceso | RBAC (control de acceso basado en roles) |
| Seguridad de contraseñas | Argon2id o bcrypt, según documentación |
| Integridad documental | Hash SHA-256, según diseño |
| Interfaz | Aplicación web tipo SPA |
| Despliegue | Modelo propuesto de tres nodos |
| Estado de implementación | Las tecnologías y configuraciones corresponden a documentación de propuesta; no se declara despliegue productivo verificado |

## 4. Componentes funcionales contemplados

| Componente | Descripción |
|---|---|
| Gestión de solicitudes | Registro y seguimiento de solicitudes de servicios |
| Gestión de servicios | Control del ciclo operativo de los servicios |
| Gestión de ambulancias | Administración y consulta de unidades |
| Asignaciones | Asignación de unidades y personal |
| Gestión de pacientes | Registro y gestión de información asociada a pacientes |
| Gestión de personal | Administración de personal vinculado a operaciones |
| Gestión de proveedores | Registro y gestión de proveedores |
| Contratos | Administración de contratos y relaciones con proveedores |
| Gestión financiera | Registro y control de movimientos y documentos financieros |
| PQRS | Gestión de peticiones, quejas, reclamos y sugerencias |
| Novedades operativas | Registro y seguimiento de novedades |
| Auditoría | Trazabilidad de actividades y registros |

## 5. Arquitectura de despliegue propuesta

La propuesta documentada contempla tres nodos principales:

1. Cliente: navegador web desde el dispositivo del usuario.
2. Servidor de aplicación: backend, frontend y componentes de aplicación.
3. Servidor de base de datos: persistencia de datos en una red privada.

La comunicación entre cliente y aplicación se propone mediante HTTPS.
La conexión entre aplicación y base de datos se plantea sobre TCP 3306
dentro de una red privada, evitando el acceso directo del cliente a la base de datos.

Esta configuración corresponde a la arquitectura propuesta y requiere validación
en el entorno real de despliegue.

## 6. Seguridad técnica propuesta

- Autenticación mediante el mecanismo JWT documentado.
- Control de acceso basado en roles (RBAC).
- Protección de credenciales mediante Argon2id o bcrypt.
- Comunicación web cifrada mediante HTTPS/TLS.
- Restricción de acceso directo a la base de datos.
- Registro y trazabilidad de eventos de auditoría.
- Integridad documental mediante SHA-256.
- Protección de información personal conforme al marco normativo aplicable.
- Aplicación de políticas de acceso y restricciones sobre información sensible.

Las medidas descritas son requisitos y decisiones documentadas que deberán
validarse mediante pruebas y evidencia de implementación.

## 7. Requisitos de infraestructura

La infraestructura se dimensionará tomando como referencia la Variante B,
seleccionada por el equipo como supuesto de diseño para este ejercicio:
120 usuarios registrados, hasta 30 usuarios concurrentes en el pico de demanda,
2 sedes, objetivo de disponibilidad mensual del 99,5 % y límite de presupuesto
de referencia de COP 70.000.000 para el primer año. Estos parámetros son
supuestos de planificación y no constituyen una asignación oficial del instructor
ni una validación de capacidad en producción. El dimensionamiento definitivo
deberá contrastarse con pruebas de carga, requisitos técnicos y condiciones
del proveedor seleccionado.

La propuesta contempla:

- Servidor de aplicación.
- Servidor o servicio de base de datos.
- Red privada entre aplicación y base de datos.
- Servicio de almacenamiento documental.
- Servicio de correo electrónico.
- Contenedores Docker para facilitar despliegue y configuración.
- Servidor web Nginx.
- Mecanismos de respaldo y recuperación.

No se declara capacidad de hardware, rendimiento ni disponibilidad productiva
como verificados mientras no existan pruebas o evidencias correspondientes.


### 7.1. Parámetros medibles de capacidad y servicio

Se adoptan como objetivos preliminares los parámetros del escenario B
documentado en A5. Estos valores orientan las pruebas y el dimensionamiento,
pero no representan resultados de rendimiento ni garantías de servicio.

| Indicador | Objetivo de referencia | Método de validación |
|---|---|---|
| Usuarios registrados | 120 | Confirmación del escenario de planificación |
| Usuarios concurrentes | 30 | Prueba de concurrencia |
| Sedes | 2 | Validación del alcance operativo |
| Disponibilidad mensual | 99,5 % | Monitoreo y cálculo mensual |
| Operaciones comunes | 95 % de solicitudes en máximo 3 segundos | Prueba de rendimiento |
| Operaciones complejas | 95 % de solicitudes en máximo 5 segundos | Prueba de rendimiento |
| Carga inicial de interfaz | Máximo 5 segundos | Prueba de carga de interfaz |
| Tasa de errores | Menor al 1 % durante pruebas controladas | Registro y análisis de solicitudes fallidas |
| RPO | 24 horas | Ejercicio de respaldo y recuperación |
| RTO | Máximo 4 horas | Ejercicio documentado de restauración y medición del tiempo de recuperación |

Los objetivos deberán validarse en un entorno de pruebas definido,
con condiciones documentadas de hardware, red, volumen de datos y carga.
La disponibilidad mensual del 99,5 % es un objetivo de planificación,
no un SLA contratado ni una garantía de operación. El objetivo de RTO de 4 horas
se mantiene como requisito de diseño heredado de G2; no demuestra por sí solo
que se alcance el 99,5 % mensual. Una interrupción de 4 horas en un mes de 30 días
superaría el presupuesto aproximado de indisponibilidad de 3,6 horas permitido
por el 99,5 %, por lo que ambos objetivos deben verificarse conjuntamente.

Fuente de parámetros: A5 - Parámetros de capacidad y servicio de SIGMAVITAL.

## 8. Referencias y trazabilidad documental

Esta ficha se construye a partir de los documentos técnicos previamente elaborados:

| Fuente | Relación con esta ficha |
|---|---|
| G1-P1 - Caracterización de la solución | Contexto, objetivo y alcance general |
| G1-P1 - Matriz de requisitos y casos de uso | Funcionalidades y necesidades del sistema |
| G2-P1 - A1 Requisitos y decisiones tecnológicas | Selección y justificación tecnológica |
| G2-P1 - A4 Software Architecture Decisions | Arquitectura lógica, capas y decisiones de diseño |
| G2-P1 - A6 Deployment Specification | Arquitectura de despliegue y comunicaciones |
| G2-P2 - Diseño de datos | Modelo de datos, persistencia y consideraciones de seguridad |

## 9. Supuestos y restricciones

- La solución se plantea como una aplicación web.
- La arquitectura documentada corresponde a un monolito modular.
- La infraestructura se dimensionará con base en la Variante B, seleccionada por el equipo como supuesto de diseño, y deberá validarse mediante pruebas y evaluación técnica.
- Las tecnologías propuestas deben verificarse en el entorno de implementación.
- Los costos de infraestructura, licencias y servicios deberán detallarse en los productos posteriores.
- La capacidad, rendimiento y disponibilidad no se consideran certificados sin pruebas.
- El tratamiento de información personal deberá ajustarse a las obligaciones legales aplicables.
- La Variante B se adopta como supuesto de diseño del equipo para orientar las estimaciones; se deberá documentar que no corresponde a una asignación oficial del instructor.

## 10. Estado de validación

| Elemento | Estado |
|---|---|
| Caracterización funcional | Documentada en G1 |
| Requisitos funcionales y no funcionales | Documentados en G1 |
| Decisiones tecnológicas | Documentadas en G2 |
| Arquitectura de software | Documentada en G2 |
| Diseño de despliegue | Documentado en G2 |
| Tecnologías seleccionadas | Documentadas como propuesta |
| Despliegue productivo | No verificado |
| Pruebas de rendimiento | Pendientes de validación según entorno |
| Capacidad de referencia | Variante B: 120 usuarios, 30 concurrentes, 2 sedes; supuestos de diseño pendientes de validación técnica |
| Validación integral de esta ficha | Pendiente |

## 11. Conclusión

SIGMAVITAL cuenta con una base documental de análisis, requisitos,
arquitectura de software y diseño de datos que permite consolidar
una propuesta técnica inicial.

Esta ficha integra las características generales de la solución,
la arquitectura tecnológica documentada, los componentes funcionales,
los aspectos de seguridad, las necesidades de infraestructura y
las fuentes de trazabilidad.

Las especificaciones deberán complementarse con las fichas de componentes,
las referencias normativas, el inventario de licencias, el análisis de capacidad
y la estimación económica de G3-P1.

---

## 12. Formato estandarizado de ficha técnica aplicado

El formato propio se basa en los campos de identificación y especificación técnica de la plantilla de la guía G3. Se utiliza como estructura común para la solución y para las cuatro fichas detalladas de A2.

| N.º | Campo | Valor documentado para SIGMAVITAL | Unidad | Método de verificación |
|---:|---|---|---|---|
| 1 | Identificación | SIGMAVITAL | Proyecto | Revisión de README y repositorio |
| 2 | Descripción | Aplicación web de gestión de ambulancias | 1 solución | Revisión de alcance |
| 3 | Característica: usuarios | 120 | usuarios registrados | Confirmación de variante de planificación |
| 4 | Característica: concurrencia | 30 | usuarios simultáneos | Prueba de carga |
| 5 | Característica: sedes | 2 | sedes | Validación de alcance |
| 6 | Característica: disponibilidad | 99,5 | % mensual | Monitoreo mensual |
| 7 | Característica: respuesta común | 3 | segundos, p95 | Prueba de rendimiento |
| 8 | Característica: respuesta compleja | 5 | segundos, p95 | Prueba de rendimiento |
| 9 | Característica: RPO | 24 | horas | Simulación de recuperación |
| 10 | Característica: RTO | 4 | horas | Prueba de restauración cronometrada |
| 11 | Cantidad y unidad | 1 | sistema lógico | Inventario del proyecto |
| 12 | Normas / estándares | Ley 1581/2012, Decreto 1074/2015, Ley 23/1982, Decisión 351/1993, ISO/IEC 25010:2023 | referencias | Matriz A3 |
| 13 | Garantía | 90 | días calendario propuestos | Condición comercial de B7; pendiente de aprobación |
| 14 | Compatibilidad | Navegadores modernos y API HTTPS | navegadores / protocolo | Pruebas de compatibilidad |
| 15 | Observaciones | Diseño documentado; no se certifica producción | — | Revisión de evidencias |

**Control del formato:** cada ficha de A2 debe conservar identificación, descripción, característica con valor, unidad, método de verificación, cantidad, unidad de cantidad, norma o estándar aplicable, garantía/soporte, compatibilidad y observaciones. Los valores son objetivos de diseño y no resultados medidos.

Documento elaborado como evidencia técnica del producto G3-P1.
