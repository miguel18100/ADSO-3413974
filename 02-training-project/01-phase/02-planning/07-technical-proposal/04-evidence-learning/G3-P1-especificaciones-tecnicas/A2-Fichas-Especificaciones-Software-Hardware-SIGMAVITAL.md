# A2 - Fichas de Especificaciones de Software y Hardware

Proyecto: SIGMAVITAL  
Producto: G3-P1 - Especificaciones tÃ©cnicas  
VersiÃ³n documental: 1.0  
Estado: Propuesta preliminar pendiente de validaciÃ³n de capacidad y proveedores.

---

# Ficha 1. Software propio - SIGMAVITAL

## IdentificaciÃ³n

| Campo | EspecificaciÃ³n |
|---|---|
| Nombre | SIGMAVITAL |
| Tipo | AplicaciÃ³n web de gestiÃ³n operativa y administrativa |
| ClasificaciÃ³n | Software propio del proyecto |
| Arquitectura | Monolito modular de cuatro capas |
| Backend | PHP 8.3 / Laravel 11 |
| Frontend | React 18 / Vite |
| ComunicaciÃ³n | API REST sobre HTTPS |
| Tiempo real | WebSockets / Laravel Echo / Reverb, segÃºn diseÃ±o |
| Base de datos | MySQL 8.0 o MariaDB 10.4+ |
| Interfaz | SPA web |
| Estado | DiseÃ±o y especificaciÃ³n documentados; implementaciÃ³n integral no verificada |

## Especificaciones tÃ©cnicas

| N.Âº | CaracterÃ­stica | EspecificaciÃ³n |
|---|---|---|
| 1 | Arquitectura | Monolito modular con cuatro capas documentadas |
| 2 | Backend | PHP 8.3 y Laravel 11 |
| 3 | Frontend | React 18 y Vite |
| 4 | API | API REST con comunicaciÃ³n HTTPS |
| 5 | Base de datos | MySQL 8.0 o MariaDB 10.4+ con InnoDB |
| 6 | AutenticaciÃ³n | JWT, segÃºn diseÃ±o arquitectÃ³nico |
| 7 | Control de acceso | RBAC |
| 8 | ComunicaciÃ³n en tiempo real | WebSockets con Laravel Echo/Reverb, segÃºn propuesta |
| 9 | Interfaz | AplicaciÃ³n web SPA |
| 10 | Integridad documental | SHA-256, segÃºn diseÃ±o |
| 11 | Seguridad de credenciales | Argon2id o bcrypt, segÃºn especificaciÃ³n |
| 12 | Despliegue | Docker y Docker Compose, segÃºn propuesta |

## Funcionalidad contemplada

- GestiÃ³n de solicitudes y servicios.
- GestiÃ³n de ambulancias.
- Asignaciones de unidades y personal.
- GestiÃ³n de pacientes.
- GestiÃ³n de personal.
- GestiÃ³n de proveedores y contratos.
- GestiÃ³n financiera.
- PQRS.
- Novedades operativas.
- Documentos.
- AuditorÃ­a.

## Licenciamiento

SIGMAVITAL se identifica como software propio en el contexto del proyecto formativo.

La titularidad, licencia de distribuciÃ³n, derechos de autor y condiciones de
uso deberÃ¡n definirse y documentarse de acuerdo con la normativa aplicable
y la decisiÃ³n del equipo responsable.

No se declara una licencia comercial ni una licencia de cÃ³digo abierto
definitiva mientras no exista una decisiÃ³n formal documentada.

## Observaciones

Las caracterÃ­sticas anteriores se derivan de la documentaciÃ³n G1 y G2.
No constituyen una certificaciÃ³n de rendimiento, seguridad ni despliegue
productivo del sistema.

---

# Ficha 2. Software/servicio externo - Docker y Nginx

## IdentificaciÃ³n

| Campo | EspecificaciÃ³n |
|---|---|
| Nombre | Docker / Docker Compose / Nginx |
| Tipo | Software de infraestructura y despliegue |
| Uso | Empaquetamiento, configuraciÃ³n y publicaciÃ³n de la aplicaciÃ³n |
| AplicaciÃ³n | Entorno propuesto para SIGMAVITAL |
| Docker | Plataforma de contenedores |
| Docker Compose | OrquestaciÃ³n local o de infraestructura de contenedores |
| Nginx | Servidor web y proxy inverso, segÃºn configuraciÃ³n |
| Estado | SelecciÃ³n documentada; instalaciÃ³n productiva no verificada |

## Especificaciones tÃ©cnicas

| N.Âº | CaracterÃ­stica | EspecificaciÃ³n |
|---|---|---|
| 1 | Contenedores | Contenedores Docker |
| 2 | ConfiguraciÃ³n de servicios | Docker Compose |
| 3 | Servidor web | Nginx |
| 4 | PublicaciÃ³n web | HTTPS, puerto TCP 443 propuesto |
| 5 | Proxy inverso | Nginx, segÃºn configuraciÃ³n propuesta |
| 6 | SeparaciÃ³n de servicios | AplicaciÃ³n y base de datos en servicios separados |
| 7 | ConfiguraciÃ³n | Variables de entorno y archivos de configuraciÃ³n |
| 8 | Portabilidad | Despliegue en ambientes compatibles con Docker |
| 9 | Persistencia | VolÃºmenes cuando corresponda a los servicios |
| 10 | Red | Red interna entre servicios, segÃºn despliegue |
| 11 | GestiÃ³n | Docker CLI y Docker Compose |
| 12 | Estado | ConfiguraciÃ³n propuesta, pendiente de pruebas en entorno objetivo |

## Licenciamiento

- Docker Engine: revisar licencia y condiciones aplicables a la ediciÃ³n y
  modalidad de uso seleccionada.
- Docker Desktop: verificar condiciones comerciales vigentes si se utiliza.
- Docker Compose: verificar su distribuciÃ³n y condiciones segÃºn plataforma.
- Nginx: verificar licencia del componente y versiÃ³n seleccionada.

La selecciÃ³n final deberÃ¡ documentarse en el inventario de licencias de A4.

## Observaciones

Docker y Nginx se proponen como herramientas de infraestructura.
La versiÃ³n definitiva, configuraciÃ³n, proveedor y modalidad de despliegue
deberÃ¡n establecerse durante la implementaciÃ³n.

---

# Ficha 3. Hardware - Servidor de aplicaciÃ³n

## IdentificaciÃ³n

| Campo | EspecificaciÃ³n |
|---|---|
| Nombre | Servidor de aplicaciÃ³n SIGMAVITAL |
| Tipo | Hardware o instancia de infraestructura de cÃ³mputo |
| FunciÃ³n | Ejecutar servicios de aplicaciÃ³n y componentes web |
| Ambiente | Propuesta de despliegue |
| UbicaciÃ³n | Centro de datos, proveedor cloud o infraestructura institucional por definir |
| Estado | EspecificaciÃ³n preliminar |
| Dimensionamiento | Variante B como supuesto de diseño; pendiente de pruebas de carga |

## Especificaciones preliminares

| N.Âº | CaracterÃ­stica | EspecificaciÃ³n propuesta |
|---|---|---|
| 1 | CPU | 4 vCPU como punto inicial de estimaciÃ³n |
| 2 | RAM | 8 GB como punto inicial de estimaciÃ³n |
| 3 | Almacenamiento | SSD de 100 GB como punto inicial de estimaciÃ³n |
| 4 | Sistema operativo | Linux Server compatible con Docker |
| 5 | Conectividad | Interfaz de red con conectividad HTTPS |
| 6 | Ancho de banda | Hasta 100 Mbps como referencia inicial; ajustar segÃºn escenario de capacidad y validar mediante pruebas de carga |
| 7 | Servicios | Docker, aplicaciÃ³n backend y componentes web |
| 8 | PublicaciÃ³n | TCP 443 mediante configuraciÃ³n de servidor web/proxy |
| 9 | Disponibilidad | Depende del proveedor, arquitectura y SLA contratado |
| 10 | Escalabilidad | AmpliaciÃ³n de CPU, RAM y almacenamiento segÃºn demanda |
| 11 | Monitoreo | MÃ©tricas de CPU, RAM, almacenamiento, red y procesos |
| 12 | Respaldo | Respaldo de configuraciÃ³n y componentes que corresponda |

## JustificaciÃ³n

El servidor de aplicaciÃ³n deberÃ¡ ejecutar los componentes necesarios para
la operaciÃ³n de SIGMAVITAL, gestionar solicitudes de los clientes,
procesar reglas de negocio y comunicarse con el servidor de base de datos.

Las caracterÃ­sticas presentadas son una estimaciÃ³n preliminar.
No se consideran dimensionamiento definitivo ni capacidad garantizada.

## Validaciones pendientes

- Tomar como referencia la Variante B: 120 usuarios registrados, hasta 30 concurrentes y 2 sedes.
- Ejecutar pruebas de carga.
- Revisar consumo de memoria y CPU.
- Validar disponibilidad del proveedor.
- Confirmar almacenamiento.
- Definir monitoreo.
- Definir estrategia de recuperaciÃ³n.
- Confirmar costos y SLA.

---

# Ficha 4. Hardware - Servidor de base de datos

## IdentificaciÃ³n

| Campo | EspecificaciÃ³n |
|---|---|
| Nombre | Servidor de base de datos SIGMAVITAL |
| Tipo | Hardware o instancia de infraestructura de almacenamiento y cÃ³mputo |
| FunciÃ³n | Persistencia y gestiÃ³n de datos del sistema |
| Motor | MySQL 8.0 o MariaDB 10.4+ |
| Motor de almacenamiento | InnoDB |
| Ambiente | Propuesta de despliegue |
| UbicaciÃ³n | Infraestructura institucional o proveedor cloud por definir |
| Estado | EspecificaciÃ³n preliminar |
| Dimensionamiento | Variante B como supuesto de diseño; pendiente de validación técnica |

## Especificaciones preliminares

| N.Âº | CaracterÃ­stica | EspecificaciÃ³n propuesta |
|---|---|---|
| 1 | CPU | 4 vCPU como punto inicial de estimaciÃ³n |
| 2 | RAM | 8 GB como punto inicial de estimaciÃ³n |
| 3 | Almacenamiento | SSD de 100 GB como punto inicial de estimaciÃ³n, con reserva de crecimiento segÃºn A5 |
| 4 | Motor | MySQL 8.0 o MariaDB 10.4+ |
| 5 | Motor de almacenamiento | InnoDB |
| 6 | Red | Red privada con el servidor de aplicaciÃ³n |
| 7 | Puerto | TCP 3306 restringido a la red y servicios autorizados |
| 8 | Respaldos | Copias de seguridad periÃ³dicas |
| 9 | RecuperaciÃ³n | Procedimiento de restauraciÃ³n y validaciÃ³n |
| 10 | Integridad | Claves, restricciones y transacciones segÃºn diseÃ±o |
| 11 | Monitoreo | CPU, RAM, disco, conexiones y rendimiento de consultas |
| 12 | Seguridad | Acceso restringido, credenciales protegidas y controles de red |

## JustificaciÃ³n

El servidor de base de datos permitirÃ¡ almacenar, consultar y administrar
la informaciÃ³n persistente de SIGMAVITAL.

Se plantea una separaciÃ³n de red respecto al cliente, restringiendo la
comunicaciÃ³n al servidor de aplicaciÃ³n y a los servicios autorizados.

## Validaciones pendientes

- Confirmar volumen de datos.
- Dimensionar tomando como referencia la Variante B: 120 usuarios registrados, hasta 30 concurrentes y 2 sedes.
- Ejecutar pruebas de carga y consultas.
- Validar configuraciÃ³n del motor.
- Confirmar almacenamiento y crecimiento.
- Definir polÃ­tica de respaldos.
- Realizar pruebas de restauraciÃ³n.
- Confirmar costos y proveedor.
- Validar controles de acceso y seguridad.

---

# ComparaciÃ³n y trazabilidad de las cuatro fichas

| Ficha | Tipo | Elemento | Fuente / justificaciÃ³n |
|---|---|---|---|
| 1 | Software propio | SIGMAVITAL | G1 caracterizaciÃ³n, requisitos, G2 arquitectura y despliegue |
| 2 | Software/servicio | Docker y Nginx | G2 arquitectura y despliegue |
| 3 | Hardware | Servidor de aplicaciÃ³n | G2 despliegue; dimensionamiento preliminar |
| 4 | Hardware | Servidor de base de datos | G2 despliegue y diseÃ±o de datos; dimensionamiento preliminar |

## Limitaciones generales

- Las especificaciones de hardware son estimaciones iniciales.
- La Variante B se adopta como supuesto de diseño del equipo y no como asignación oficial del instructor.
- Los valores de CPU, RAM, almacenamiento y conectividad requieren validaciÃ³n.
- Las versiones tecnolÃ³gicas documentadas deben verificarse antes de contratar o desplegar.
- Las licencias y obligaciones se consolidarÃ¡n en el inventario A4.
- Los costos se calcularÃ¡n en el producto econÃ³mico correspondiente.
- No se declara infraestructura productiva implementada ni probada.

---

Documento elaborado como evidencia tÃ©cnica de A2 para G3-P1.


