# A2 - Fichas de Especificaciones de Software y Hardware

Proyecto: SIGMAVITAL  
Producto: G3-P1 - Especificaciones técnicas  
Versión documental: 1.0  
Estado: Propuesta preliminar pendiente de validación de capacidad y proveedores.

---

# Ficha 1. Software propio - SIGMAVITAL

## Identificación

| Campo | Especificación |
|---|---|
| Nombre | SIGMAVITAL |
| Tipo | Aplicación web de gestión operativa y administrativa |
| Clasificación | Software propio del proyecto |
| Arquitectura | Monolito modular de cuatro capas |
| Backend | PHP 8.3 / Laravel 11 |
| Frontend | React 18 / Vite |
| Comunicación | API REST sobre HTTPS |
| Tiempo real | WebSockets / Laravel Echo / Reverb, según diseño |
| Base de datos | MySQL 8.0 |
| Interfaz | SPA web |
| Estado | Diseño y especificación documentados; implementación integral no verificada |

## Especificaciones técnicas

| N.º | Característica | Especificación |
|---|---|---|
| 1 | Arquitectura | Monolito modular con cuatro capas documentadas |
| 2 | Backend | PHP 8.3 y Laravel 11 |
| 3 | Frontend | React 18 y Vite |
| 4 | API | API REST con comunicación HTTPS |
| 5 | Base de datos | MySQL 8.0 con InnoDB |
| 6 | Autenticación | JWT, según diseño arquitectónico |
| 7 | Control de acceso | RBAC |
| 8 | Comunicación en tiempo real | WebSockets con Laravel Echo/Reverb, según propuesta |
| 9 | Interfaz | Aplicación web SPA |
| 10 | Integridad documental | SHA-256, según diseño |
| 11 | Seguridad de credenciales | Argon2id o bcrypt, según especificación |
| 12 | Despliegue | Docker y Docker Compose, según propuesta |

## Funcionalidad contemplada

- Gestión de solicitudes y servicios.
- Gestión de ambulancias.
- Asignaciones de unidades y personal.
- Gestión de pacientes.
- Gestión de personal.
- Gestión de proveedores y contratos.
- Gestión financiera.
- PQRS.
- Novedades operativas.
- Documentos.
- Auditoría.

## Licenciamiento

SIGMAVITAL se identifica como software propio en el contexto del proyecto formativo.

La titularidad, licencia de distribución, derechos de autor y condiciones de
uso deberán definirse y documentarse de acuerdo con la normativa aplicable
y la decisión del equipo responsable.

No se declara una licencia comercial ni una licencia de código abierto
definitiva mientras no exista una decisión formal documentada.

## Observaciones

Las características anteriores se derivan de la documentación G1 y G2.
No constituyen una certificación de rendimiento, seguridad ni despliegue
productivo del sistema.

---

# Ficha 2. Software/servicio externo - Docker y Nginx

## Identificación

| Campo | Especificación |
|---|---|
| Nombre | Docker / Docker Compose / Nginx |
| Tipo | Software de infraestructura y despliegue |
| Uso | Empaquetamiento, configuración y publicación de la aplicación |
| Aplicación | Entorno propuesto para SIGMAVITAL |
| Docker | Plataforma de contenedores |
| Docker Compose | Orquestación local o de infraestructura de contenedores |
| Nginx | Servidor web y proxy inverso, según configuración |
| Estado | Selección documentada; instalación productiva no verificada |

## Especificaciones técnicas

| N.º | Característica | Especificación |
|---|---|---|
| 1 | Contenedores | Contenedores Docker |
| 2 | Configuración de servicios | Docker Compose |
| 3 | Servidor web | Nginx |
| 4 | Publicación web | HTTPS, puerto TCP 443 propuesto |
| 5 | Proxy inverso | Nginx, según configuración propuesta |
| 6 | Separación de servicios | Aplicación y base de datos en servicios separados |
| 7 | Configuración | Variables de entorno y archivos de configuración |
| 8 | Portabilidad | Despliegue en ambientes compatibles con Docker |
| 9 | Persistencia | Volúmenes cuando corresponda a los servicios |
| 10 | Red | Red interna entre servicios, según despliegue |
| 11 | Gestión | Docker CLI y Docker Compose |
| 12 | Estado | Configuración propuesta, pendiente de pruebas en entorno objetivo |

## Licenciamiento

- Docker Engine: revisar licencia y condiciones aplicables a la edición y
  modalidad de uso seleccionada.
- Docker Desktop: verificar condiciones comerciales vigentes si se utiliza.
- Docker Compose: verificar su distribución y condiciones según plataforma.
- Nginx: verificar licencia del componente y versión seleccionada.

La selección final deberá documentarse en el inventario de licencias de A4.

## Observaciones

Docker y Nginx se proponen como herramientas de infraestructura.
La versión definitiva, configuración, proveedor y modalidad de despliegue
deberán establecerse durante la implementación.

---

# Ficha 3. Hardware - Servidor de aplicación

## Identificación

| Campo | Especificación |
|---|---|
| Nombre | Servidor de aplicación SIGMAVITAL |
| Tipo | Hardware o instancia de infraestructura de cómputo |
| Función | Ejecutar servicios de aplicación y componentes web |
| Ambiente | Propuesta de despliegue |
| Ubicación | Centro de datos, proveedor cloud o infraestructura institucional por definir |
| Estado | Especificación preliminar |
| Dimensionamiento | Variante B como supuesto de diseño; pendiente de pruebas de carga |

## Especificaciones preliminares

| N.º | Característica | Especificación propuesta |
|---|---|---|
| 1 | CPU | 4 vCPU como punto inicial de estimación |
| 2 | RAM | 8 GB como punto inicial de estimación |
| 3 | Almacenamiento | SSD de 100 GB como punto inicial de estimación |
| 4 | Sistema operativo | Linux Server compatible con Docker |
| 5 | Conectividad | Interfaz de red con conectividad HTTPS |
| 6 | Ancho de banda | 50 Mbps como referencia del escenario B; validar mediante pruebas de carga |
| 7 | Servicios | Docker, aplicación backend y componentes web |
| 8 | Publicación | TCP 443 mediante configuración de servidor web/proxy |
| 9 | Disponibilidad | Depende del proveedor, arquitectura y SLA contratado |
| 10 | Escalabilidad | Ampliación de CPU, RAM y almacenamiento según demanda |
| 11 | Monitoreo | Métricas de CPU, RAM, almacenamiento, red y procesos |
| 12 | Respaldo | Respaldo de configuración y componentes que corresponda |

## Justificación

El servidor de aplicación deberá ejecutar los componentes necesarios para
la operación de SIGMAVITAL, gestionar solicitudes de los clientes,
procesar reglas de negocio y comunicarse con el servidor de base de datos.

Las características presentadas son una estimación preliminar.
No se consideran dimensionamiento definitivo ni capacidad garantizada.

## Validaciones pendientes

- Tomar como referencia la Variante B: 120 usuarios registrados, hasta 30 concurrentes y 2 sedes.
- Ejecutar pruebas de carga.
- Revisar consumo de memoria y CPU.
- Validar disponibilidad del proveedor.
- Confirmar almacenamiento.
- Definir monitoreo.
- Definir estrategia de recuperación.
- Confirmar costos y SLA.

---

# Ficha 4. Hardware - Servidor de base de datos

## Identificación

| Campo | Especificación |
|---|---|
| Nombre | Servidor de base de datos SIGMAVITAL |
| Tipo | Hardware o instancia de infraestructura de almacenamiento y cómputo |
| Función | Persistencia y gestión de datos del sistema |
| Motor | MySQL 8.0 |
| Motor de almacenamiento | InnoDB |
| Ambiente | Propuesta de despliegue |
| Ubicación | Infraestructura institucional o proveedor cloud por definir |
| Estado | Especificación preliminar |
| Dimensionamiento | Variante B como supuesto de diseño; pendiente de validación técnica |

## Especificaciones preliminares

| N.º | Característica | Especificación propuesta |
|---|---|---|
| 1 | CPU | 4 vCPU como punto inicial de estimación |
| 2 | RAM | 8 GB como punto inicial de estimación |
| 3 | Almacenamiento | SSD de 150 GB como capacidad provisionada de referencia, conforme al dimensionamiento de A5 |
| 4 | Motor | MySQL 8.0 |
| 5 | Motor de almacenamiento | InnoDB |
| 6 | Red | Red privada con el servidor de aplicación |
| 7 | Puerto | TCP 3306 restringido a la red y servicios autorizados |
| 8 | Respaldos | Copias de seguridad periódicas |
| 9 | Recuperación | Procedimiento de restauración y validación |
| 10 | Integridad | Claves, restricciones y transacciones según diseño |
| 11 | Monitoreo | CPU, RAM, disco, conexiones y rendimiento de consultas |
| 12 | Seguridad | Acceso restringido, credenciales protegidas y controles de red |

## Justificación

El servidor de base de datos permitirá almacenar, consultar y administrar
la información persistente de SIGMAVITAL.

Se plantea una separación de red respecto al cliente, restringiendo la
comunicación al servidor de aplicación y a los servicios autorizados.

## Validaciones pendientes

- Confirmar volumen de datos.
- Dimensionar tomando como referencia la Variante B: 120 usuarios registrados, hasta 30 concurrentes y 2 sedes.
- Ejecutar pruebas de carga y consultas.
- Validar configuración del motor.
- Confirmar almacenamiento y crecimiento.
- Definir política de respaldos.
- Realizar pruebas de restauración.
- Confirmar costos y proveedor.
- Validar controles de acceso y seguridad.

---

# Comparación y trazabilidad de las cuatro fichas

| Ficha | Tipo | Elemento | Fuente / justificación |
|---|---|---|---|
| 1 | Software propio | SIGMAVITAL | G1 caracterización, requisitos, G2 arquitectura y despliegue |
| 2 | Software/servicio | Docker y Nginx | G2 arquitectura y despliegue |
| 3 | Hardware | Servidor de aplicación | G2 despliegue; dimensionamiento preliminar |
| 4 | Hardware | Servidor de base de datos | G2 despliegue y diseño de datos; dimensionamiento preliminar |

## Limitaciones generales

- Las especificaciones de hardware son estimaciones iniciales.
- La Variante B se adopta como supuesto de diseño del equipo y no como asignación oficial del instructor.
- Los valores de CPU, RAM, almacenamiento y conectividad requieren validación.
- Las versiones tecnológicas documentadas deben verificarse antes de contratar o desplegar.
- Las licencias y obligaciones se consolidarán en el inventario A4.
- Los costos se calcularán en el producto económico correspondiente.
- No se declara infraestructura productiva implementada ni probada.

---

Documento elaborado como evidencia técnica de A2 para G3-P1.


