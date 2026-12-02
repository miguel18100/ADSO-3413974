# A4. Inventario de componentes, licencias y dependencias de SIGMAVITAL

## 1. Identificación

- Proyecto: SIGMAVITAL
- Producto: Sistema Gestor de Ambulancias
- Evidencia: G3-P1 - A4 Inventario de componentes y licencias
- Tipo: Inventario técnico, documental y preliminar
- Estado: Propuesta académica; licencias, costos y despliegue sujetos a verificación

## 2. Objetivo

Identificar los principales componentes tecnológicos propuestos para
SIGMAVITAL, documentar sus funciones, cantidades de referencia, licencias,
modelos de costo, obligaciones y dependencias, y establecer una decisión
preliminar sobre la licencia del software propio.

Este inventario no implica que todos los componentes se encuentren
instalados, adquiridos, desplegados o contratados.

## 3. Inventario de componentes tecnológicos

### C1. SIGMAVITAL - Software propio

| Campo | Descripción |
|---|---|
| Componente | SIGMAVITAL |
| Tipo | Aplicación de software propia del proyecto |
| Función | Gestión de procesos administrativos y operativos relacionados con ambulancias |
| Cantidad | 1 sistema lógico |
| Tecnología propuesta | PHP 8.3, Laravel 11, React 18 y Vite |
| Licencia | Propietario / todos los derechos reservados, propuesta sujeta a ratificación escrita del equipo |
| Modelo de costo | Desarrollo propio; esfuerzo de construcción y mantenimiento |
| Costo de adquisición | COP 0 por licencia en el escenario propietario; esfuerzo de desarrollo estimado en A6: COP 8.640.000 |
| Obligaciones | Definir titularidad, licencia, atribuciones y derechos de distribución |
| Estado | Propuesta académica |

### C2. Motor de base de datos

| Campo | Descripción |
|---|---|
| Componente | MySQL 8.0 |
| Tipo | Sistema de gestión de bases de datos relacional |
| Función | Almacenamiento y gestión de los datos del sistema |
| Cantidad | 1 instancia lógica inicial propuesta |
| Licencia | MySQL Community Server: GPLv2; verificar obligaciones y edición exacta. Ediciones comerciales tienen condiciones distintas |
| Modelo de costo | Licencia Community sin tarifa por usuario; el servicio cloud se cobra por instancia mensual |
| Costo | COP 0 de licencia para Community como supuesto; cotizar si se requiere edición comercial o soporte |
| Obligaciones | Cumplir las condiciones de licencia, uso, distribución y avisos aplicables |
| Estado | Tecnología propuesta; edición y condiciones pendientes de verificación |

### C3. Contenedorización y ejecución local

| Campo | Descripción |
|---|---|
| Componente | Docker Engine y Docker Compose |
| Tipo | Herramientas de contenedorización y administración de servicios |
| Función | Facilitar la construcción, configuración y ejecución de los contenedores del entorno de desarrollo |
| Cantidad | 1 entorno de configuración inicial |
| Licencia | Docker Engine/Moby y Docker Compose: Apache-2.0 en sus proyectos abiertos; Docker Desktop es producto distinto con términos/suscripción propios |
| Modelo de costo | Gratuito para Engine/Compose open source; suscripción por usuario/organización solo si se adopta Docker Desktop o servicios comerciales |
| Costo | COP 0 de licencia para Engine/Compose open source; Docker Desktop excluido |
| Obligaciones | Revisar las condiciones de uso, distribución y posibles requisitos de suscripción de cada producto |
| Estado | Herramientas propuestas; condiciones pendientes de verificación |
### C4. Servidor web y proxy

| Campo | Descripción |
|---|---|
| Componente | Nginx |
| Tipo | Servidor web y proxy |
| Función | Entrega de contenido y gestión de solicitudes web |
| Cantidad | 1 instancia propuesta |
| Licencia | BSD-2-Clause, sujeto a verificar versión y distribución |
| Modelo de costo | Software de código abierto; infraestructura y operación pueden generar costos |
| Costo de adquisición | No estimado |
| Obligaciones | Conservar avisos aplicables y verificar condiciones de distribución |
| Estado | Tecnología propuesta |

### C5. Infraestructura de servidor de aplicación

| Campo | Descripción |
|---|---|
| Componente | Servidor de aplicación |
| Tipo | Infraestructura virtual o física |
| Función | Ejecución de backend, frontend y servicios asociados |
| Cantidad | 1 instancia cloud independiente |
| Características preliminares | 4 vCPU, 8 GiB RAM y 160 GiB SSD |
| Licencia | No aplica a hardware; software instalado sujeto a sus licencias |
| Modelo de costo | Suscripción cloud mensual por instancia |
| Costo | COP 384.000/mes; COP 4.608.000 a 12 meses; COP 13.824.000 a 36 meses (DigitalOcean USD 48 × TRM 4.000) |
| Obligaciones | Seguridad, mantenimiento, disponibilidad y soporte |
| Estado | Dimensionamiento preliminar |

### C6. Infraestructura de servidor de base de datos

| Campo | Descripción |
|---|---|
| Componente | Servidor de base de datos |
| Tipo | Infraestructura virtual o física |
| Función | Almacenamiento y procesamiento de datos |
| Cantidad | 1 instancia cloud independiente |
| Características preliminares | 4 vCPU, 8 GiB RAM y 160 GiB SSD |
| Licencia | No aplica a hardware; software instalado sujeto a sus licencias |
| Modelo de costo | Suscripción cloud mensual por instancia |
| Costo | COP 384.000/mes; COP 4.608.000 a 12 meses; COP 13.824.000 a 36 meses (DigitalOcean USD 48 × TRM 4.000) |
| Obligaciones | Protección de datos, copias de seguridad, mantenimiento y control de acceso |
| Estado | Dimensionamiento preliminar |

## 4. Inventario de dependencias y software

### D1. Laravel

| Campo | Descripción |
|---|---|
| Dependencia | Laravel |
| Función | Framework backend |
| Versión propuesta | 11 |
| Licencia | MIT, verificar versión |
| Uso | Desarrollo de servicios y lógica del backend |
| Obligaciones | Conservar avisos y cumplir condiciones de licencia |
| Verificación | Revisar licencia oficial y archivo de dependencias |

### D2. React

| Campo | Descripción |
|---|---|
| Dependencia | React |
| Función | Biblioteca para interfaz de usuario |
| Versión propuesta | 18 |
| Licencia | MIT, verificar versión |
| Uso | Construcción de interfaces web |
| Obligaciones | Cumplir condiciones de licencia y avisos aplicables |
| Verificación | Revisar licencia oficial y archivo de dependencias |

### D3. Vite

| Campo | Descripción |
|---|---|
| Dependencia | Vite |
| Función | Herramienta de desarrollo y construcción frontend |
| Versión propuesta | Por validar |
| Licencia | MIT, verificar versión |
| Uso | Construcción y preparación del frontend |
| Obligaciones | Cumplir condiciones de licencia |
| Verificación | Revisar licencia y versión utilizada |

### D4. MySQL

| Campo | Descripción |
|---|---|
| Dependencia | MySQL |
| Función | Motor de base de datos |
| Versión propuesta | 8.0 |
| Licencia | Verificar condiciones aplicables a la versión y modalidad de uso |
| Uso | Persistencia de datos |
| Obligaciones | Cumplir condiciones de licencia y distribución |
| Verificación | Revisar documentación y licencia oficial |

### D5. Nginx

| Campo | Descripción |
|---|---|
| Dependencia | Nginx |
| Función | Servidor web y proxy |
| Versión propuesta | Por validar |
| Licencia | BSD-2-Clause, verificar versión |
| Uso | Publicación y proxy de servicios |
| Obligaciones | Conservar avisos de licencia aplicables |
| Verificación | Revisar licencia y versión |

## 5. Decisión propuesta sobre la licencia del software propio

SIGMAVITAL se identifica como software propio en desarrollo académico. A la fecha de revisión, no se ha formalizado una licencia de distribución para el software.

### 5.1. Decisión propuesta

Se propone clasificar SIGMAVITAL como **software propietario / todos los derechos reservados** mientras el equipo no apruebe expresamente una licencia de código abierto. Esta opción evita conceder por defecto permisos de copia, modificación, redistribución o explotación comercial a terceros.

La decisión es una propuesta documental para ratificación expresa de los autores y responsables del proyecto. No presume que una sola persona sea titular exclusiva de los derechos. Antes de publicar un archivo LICENSE o conceder permisos, se debe acordar por escrito la titularidad y el alcance de los derechos de cada autor.


Se recomienda no declarar ni aplicar una licencia de código abierto al software propio hasta que los autores y responsables del proyecto acuerden formalmente las condiciones de uso, modificación y distribución.

Mientras se adopta dicha decisión:

- No se debe atribuir al proyecto una licencia MIT, GPL, Apache u otra licencia sin autorización y decisión documentada.
- La publicación del repositorio no debe interpretarse como una autorización general para reutilizar, modificar o redistribuir el software.
- Se deben identificar los autores, aportes y derechos que correspondan.
- Las licencias de las dependencias deben analizarse independientemente de la licencia del software propio.
- La decisión definitiva deberá documentarse en el repositorio y reflejarse en los avisos y archivos de licencia que correspondan.

### 5.2. Criterios para la decisión definitiva

| Criterio | Acción requerida | Estado |
|---|---|---|
| Titularidad y autoría | Identificar autores, aportes y derechos correspondientes | Pendiente de formalización |
| Modelo de distribución | Propietario / todos los derechos reservados, sujeto a ratificación escrita de autores | Propuesto; ratificación pendiente |
| Compatibilidad de dependencias | Revisar condiciones de los componentes incorporados | Pendiente de verificación |
| Licencia seleccionada | Documentar la licencia propietaria ratificada por los responsables | Pendiente de ratificación |
| Archivo y avisos | Incorporar el archivo de licencia y avisos correspondientes, si aplica | Pendiente |
| Revisión final | Verificar que la documentación y el repositorio reflejen la decisión | Pendiente |

### 5.3. Estado y justificación

| Aspecto | Decisión propuesta | Justificación / condición |
|---|---|---|
| Modelo de distribución | Propietario / todos los derechos reservados | No conceder derechos de redistribución o modificación sin autorización |
| Archivo LICENSE público | No publicar hasta ratificación | Evita declarar una licencia sin acuerdo de los autores |
| Titularidad | Pendiente de acuerdo escrito del equipo | Deben identificarse aportes y derechos de cada autor |
| Uso de dependencias abiertas | Permitido solo respetando sus licencias | Mantener avisos, atribuciones y compatibilidad |
| Revisión | Antes de publicar o distribuir | Verificar autoría, dependencias y obligaciones |

**Conclusión:** para la evidencia G3-P1 se adopta como decisión propuesta el modelo propietario / todos los derechos reservados, sujeto a ratificación escrita del equipo. No se declara una licencia de código abierto ni se presume titularidad individual exclusiva.

## 6. Dimensionamiento de referencia - Variante B

SIGMAVITAL toma como referencia la Variante B, seleccionada por el equipo
como supuesto de diseño para este ejercicio formativo. Los parámetros de
planificación son:

| Parámetro | Valor de referencia |
|---|---|
| Usuarios registrados | 120 |
| Usuarios concurrentes en pico | 30 |
| Sedes | 2 |
| Objetivo de disponibilidad mensual | 99,5 % |
| Límite de presupuesto de referencia para el primer año | COP 70.000.000 |

Estos valores son supuestos de planificación y no constituyen asignación
oficial del instructor, capacidad comprobada, SLA contratado ni presupuesto
aprobado. Las características de los servidores C5 y C6 son dimensionamientos
iniciales que deberán validarse mediante pruebas de carga, monitoreo,
evaluación de recursos y cotización del proveedor.

---

## 7. Matriz de dimensionamiento de componentes y licencias

Los valores de esta matriz corresponden a un dimensionamiento académico preliminar para la Variante B. Las cantidades representan la configuración propuesta y no acreditan compras, instalaciones ni contratos vigentes.

### 7.1. Componentes principales

| Código | Componente | Cantidad y fórmula | Tipo / modelo de cobro | Costo de licencia | Costo de uso y periodo | Obligación / alerta |
|---|---|---|---|---:|---|---|
| C1 | SIGMAVITAL | 1 producto propio | Propietario propuesto; desarrollo único y mantenimiento separado | COP 0 por licencia en el modelo propietario | Esfuerzo de desarrollo A6: COP 8.640.000; no volver a sumar | Ratificar titularidad y derechos de todos los autores; no publicar licencia abierta sin acuerdo |
| C2 | MySQL Community 8.0 | 1 instancia BD por entorno de producción | GPLv2; modelo gratuito para Community, no por usuario | COP 0 provisional | Instancia cloud incluida en C6; no duplicar | Verificar versión/edición y obligaciones de distribución; cotizar si se requiere edición comercial |
| C3 | Docker Engine / Compose | 1 entorno por ambiente inicial | Apache-2.0 en proyectos abiertos; no confundir con Docker Desktop | COP 0 para Engine/Compose | Operación incluida en infraestructura; Docker Desktop no incluido | Conservar avisos; si se usa Desktop, revisar suscripción por usuario/organización |
| C4 | Nginx Open Source | 1 proxy por entorno | BSD-2-Clause | COP 0 para OSS | Incluido en instancia de aplicación C5 | Conservar avisos; Nginx Plus es producto comercial distinto |
| C5 | Servidor cloud de aplicación | 1 instancia (1 rol de aplicación) | Suscripción por instancia mensual | No aplica a hardware | COP 384.000/mes; COP 4.608.000/12 meses; COP 13.824.000/36 meses | Referencia DigitalOcean USD 48 × TRM 4.000; cotización, región, transferencia y SLA pendientes |
| C6 | Servidor cloud de base de datos | 1 instancia (1 rol de BD separado) | Suscripción por instancia mensual | No aplica a hardware | COP 384.000/mes; COP 4.608.000/12 meses; COP 13.824.000/36 meses | Referencia DigitalOcean USD 48 × TRM 4.000; acceso solo por red privada; cotización y SLA pendientes |

Los costos de C5 y C6 son referencias de precio público consultadas el 2026-12-02 y se encuentran armonizados con A6/B2. Los costos de licencia cero aplican únicamente a las ediciones abiertas indicadas; no incluyen infraestructura, operación, soporte ni asesoría. Si se cambia la edición o modalidad, se debe recalcular la licencia y el TCO.

### 7.2. Dimensionamiento de dependencias de software

Se inventarían seis dependencias/componentes de la pila tecnológica declarada en A2 y B3. Las versiones exactas deberán fijarse en los archivos de bloqueo o manifiestos cuando se consolide el código ejecutable. No se presume que una versión se encuentre instalada solo por estar propuesta.

| Código | Dependencia | Cantidad de referencia | Licencia / condición | Modelo de cobro | Costo de licencia | Alerta de compatibilidad / acción |
|---|---|---:|---|---|---:|---|
| D1 | Laravel 11 | 1 proyecto backend | MIT, confirmar versión exacta | Gratuito; no incluye desarrollo ni soporte | COP 0 | Laravel 11 requiere PHP 8.2 o superior; se propone PHP 8.3. Verificar extensiones Composer y dependencias |
| D2 | React 18 | 1 proyecto frontend | MIT, confirmar versión exacta | Gratuito | COP 0 | Verificar compatibilidad con versión de Node.js, Vite y navegadores soportados |
| D3 | Vite | 1 herramienta de construcción | MIT, confirmar versión exacta | Gratuito | COP 0 | Fijar versión de Node.js compatible en package.json/lockfile y CI |
| D4 | PHP 8.3 | 1 runtime de aplicación | PHP License v3.01 | Gratuito; infraestructura/soporte separados | COP 0 | Verificar extensiones requeridas por Laravel 11 y configuración de producción |
| D5 | MySQL Community 8.0 | 1 instancia de base de datos | GPLv2; revisar obligaciones y edición | Sin tarifa de licencia para Community; instancia cloud se presupuesta aparte | COP 0 provisional | Revisar obligaciones si se distribuye software/binarios; probar driver MySQL y versión exacta |
| D6 | Nginx Open Source | 1 proxy por entorno | BSD-2-Clause | Sin tarifa de licencia prevista; operación incluida en infraestructura | COP 0 | Conservar avisos y validar módulos/versión; no confundir Nginx OSS con Nginx Plus |

Docker Engine y Docker Compose se registran en C3 como herramientas de despliegue (Apache-2.0 en los proyectos abiertos). Docker Desktop y servicios comerciales no se incluyen en el costo; si se adoptan, se debe recalcular por usuario y modalidad. Los componentes C2, C3 y C4 no se vuelven a sumar como partidas de infraestructura; los servidores cloud C5 y C6 sí se presupuestan por separado.



### 7.3. Método de cálculo y supuestos económicos

Para el escenario B utilizado como supuesto de planificación, las cantidades se calculan así:

| Componente | Fórmula de cantidad | Resultado de referencia |
|---|---|---:|
| Sistema propio SIGMAVITAL | 1 instancia lógica del producto | 1 |
| Base de datos | 1 instancia por entorno de producción propuesto | 1 |
| Docker / Compose | 1 entorno de despliegue por ambiente | 1 inicial |
| Nginx | 1 punto de entrada web por entorno | 1 inicial |
| Servidor de aplicación | 1 instancia de aplicación | 1 |
| Servidor de base de datos | 1 instancia de persistencia separada | 1 |
| Usuarios concurrentes de diseño | 120 usuarios × 25 % | 30 usuarios |
| Respaldos retenidos | 1 copia diaria × 30 días consecutivos | 30 copias |
| Capacidad externa conservadora de respaldo | 100 GB por copia × 30 copias completas | 3.000 GB |

Las cantidades de infraestructura y almacenamiento son dimensionamiento preliminar, no licencias adquiridas ni recursos desplegados. Si se emplean copias incrementales/deduplicadas, el consumo real se medirá y el presupuesto se ajustará con evidencia.


Para la infraestructura cloud seleccionada como referencia, el cálculo queda así: servidor de aplicación = 1 instancia × COP 384.000/mes × 12 o 36 meses; servidor de base de datos = 1 instancia × COP 384.000/mes × 12 o 36 meses. El valor mensual de COP 384.000 se obtiene de USD 48 × TRM COP 4.000. La cantidad de nodos se deriva de la arquitectura separada: 1 nodo de aplicación + 1 nodo de base de datos = 2 instancias.

Para los componentes que requieran pago, se utilizarán las siguientes fórmulas:

- Licencia por usuario: cantidad de usuarios licenciados × tarifa por usuario × periodo contratado.
- Licencia por servidor o instancia: cantidad de instancias × tarifa por instancia × periodo contratado.
- Suscripción: tarifa periódica × número de periodos.
- Infraestructura: tarifa mensual del recurso × 12 meses para el primer año.
- Costos por consumo: consumo estimado × tarifa unitaria del proveedor.

En los casos en que no exista una tarifa oficial confirmada, el costo se registra como "por validar" o "por cotizar". No se interpreta un costo de licencia de COP 0 como ausencia de costos de infraestructura, operación, soporte, mantenimiento o administración.

### 7.4. Relación con el presupuesto de referencia

| Concepto | Valor o condición |
|---|---|
| Variante de planificación | B, adoptada como supuesto del equipo |
| Usuarios registrados | 120 |
| Usuarios concurrentes | 30 |
| Sedes | 2 |
| Límite presupuestario de referencia del primer año | COP 70.000.000 |
| Estado de precios | Estimaciones preliminares; cotizaciones definitivas pendientes |
| Estado de licencias | Sujetas a confirmación de versiones, ediciones y condiciones de uso |

El presupuesto de referencia no constituye una aprobación comercial ni una cotización. Los costos de licencias, infraestructura y operación deberán consolidarse en A6 evitando duplicar valores que ya estén incluidos en el costo de los servidores o servicios contratados.


## 8. Obligaciones y controles propuestos

- Mantener un inventario actualizado de componentes, versiones y dependencias.
- Registrar la procedencia de cada componente incorporado.
- Verificar las licencias de las versiones efectivamente utilizadas.
- Conservar avisos de copyright, licencia y atribución cuando corresponda.
- Documentar la licencia del software propio una vez formalizada.
- Revisar compatibilidad entre licencias de componentes y el modelo de distribución seleccionado.
- Registrar cambios, actualizaciones y sustituciones de componentes.
- Documentar costos de adquisición, operación, mantenimiento y soporte.
- Evitar incorporar componentes cuya licencia, procedencia o condiciones de uso no hayan sido revisadas.
- Mantener evidencia de las verificaciones realizadas, incluyendo enlaces a fuentes oficiales y fecha de consulta.
- Revisar el inventario antes de publicar nuevas versiones o distribuir el software.

### 8.1. Registro de verificación pendiente

| Elemento | Acción | Evidencia requerida | Estado |
|---|---|---|---|
| SIGMAVITAL | Formalizar modelo y licencia de distribución | Decisión documentada y archivo de licencia, si aplica | Pendiente |
| MySQL 8.0 | Confirmar edición, versión exacta y condiciones de licencia aplicables | Documentación oficial y licencia de la edición seleccionada | Pendiente |
| Docker Engine / Docker Compose | Confirmar versiones, licencias y condiciones de uso de cada herramienta | Documentación oficial y términos de licencia correspondientes | Pendiente |
| Nginx | Confirmar versión y avisos aplicables | Documentación y licencia de la versión | Pendiente |
| Laravel | Confirmar versión y licencia de la dependencia | Registro de dependencias y fuente oficial | Pendiente |
| React | Confirmar versión y licencia de la dependencia | Registro de dependencias y fuente oficial | Pendiente |
| Vite | Confirmar versión y licencia de la dependencia | Registro de dependencias y fuente oficial | Pendiente |
| Infraestructura | Validar recursos y costos | Cotización, propuesta de proveedor o escenario documentado | Pendiente |
| Inventario general | Actualizar versiones, procedencia y cambios | Inventario revisado | Pendiente |

## 9. Limitaciones y supuestos

- Los componentes descritos son una propuesta tecnológica.
- No se declara que los componentes estén instalados o desplegados.
- Los costos no están confirmados ni cotizados.
- Las licencias deben verificarse sobre las versiones efectivamente seleccionadas.
- Las características de hardware son referencias preliminares.
- La licencia propietaria de SIGMAVITAL está propuesta y pendiente de ratificación escrita por los autores.
- Este inventario no constituye asesoría jurídica ni certificación de cumplimiento.

## 10. Conclusión

El inventario identifica seis componentes principales, seis dependencias de la pila tecnológica, modelos de cobro, cantidades calculadas, costos de infraestructura y obligaciones de licencia. Los costos se armonizan con A6 y B2.

La gestión de licencias, costos, versiones, obligaciones y procedencia
de los componentes deberá mantenerse como parte del proceso de desarrollo
y mantenimiento del sistema.

## 11. Registro de revisión

- Evidencia: G3-P1 A4.
- Estado: Inventario preliminar documentado y revisado; seis componentes y seis dependencias registradas.
- Alcance de la revisión: componentes, dependencias, licencias, costos, obligaciones y decisión preliminar sobre la licencia del software propio.
- Decisión propuesta sobre licencia del software propio: propietario / todos los derechos reservados, pendiente de ratificación escrita de los autores.
- Próxima actividad: verificar versiones, licencias, costos, procedencia y modelo de distribución.
- Evidencia de validación futura: fuentes oficiales, registros de dependencias, decisión de licencia y cotizaciones o estimaciones documentadas.




## 12. Referencias técnicas oficiales

Las siguientes fuentes se proponen para verificar las características,
versiones, licencias y condiciones de uso de los componentes incluidos
en este inventario. La validación definitiva deberá realizarse sobre
las versiones y ediciones efectivamente seleccionadas.

1. Laravel. (s. f.). *Documentación oficial de Laravel 11*.
   https://laravel.com/docs/11.x

2. Laravel. (s. f.). *Licencia del framework Laravel*.
   https://github.com/laravel/framework/blob/11.x/LICENSE

3. Meta. (s. f.). *Documentación oficial de React*.
   https://react.dev/

4. Meta. (s. f.). *Licencia del proyecto React*.
   https://github.com/facebook/react/blob/main/LICENSE

5. Vite. (s. f.). *Documentación oficial de Vite*.
   https://vite.dev/

6. Vite. (s. f.). *Licencia del proyecto Vite*.
   https://github.com/vitejs/vite/blob/main/LICENSE

7. Oracle. (s. f.). *MySQL 8.0 Reference Manual*.
   https://dev.mysql.com/doc/refman/8.0/en/

8. Oracle. (s. f.). *MySQL Licensing Information*.
   https://www.mysql.com/about/legal/licensing/

9. Docker. (s. f.). *Docker Engine documentation*.
   https://docs.docker.com/engine/

10. Moby Project. (s. f.). *Licencia del proyecto Moby*.
    https://github.com/moby/moby/blob/master/LICENSE

11. Docker. (s. f.). *Docker Compose documentation*.
    https://docs.docker.com/compose/

12. Docker. (s. f.). *Licencia del proyecto Docker Compose*.
    https://github.com/docker/compose/blob/main/LICENSE

13. NGINX. (s. f.). *Documentación oficial de NGINX*.
    https://nginx.org/en/docs/

14. NGINX. (s. f.). *Licencia de NGINX*.
    https://nginx.org/LICENSE

**Nota de verificación:** los enlaces a ramas principales de repositorios
pueden cambiar con el tiempo. Para la validación final se deberá consultar
la licencia correspondiente a la versión exacta utilizada y conservar
la evidencia de esa revisión.
