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
| Licencia | Pendiente de decisión formal |
| Modelo de costo | Desarrollo propio; esfuerzo de construcción y mantenimiento |
| Costo de adquisición | No determinado |
| Obligaciones | Definir titularidad, licencia, atribuciones y derechos de distribución |
| Estado | Propuesta académica |

### C2. Motor de base de datos

| Campo | Descripción |
|---|---|
| Componente | MySQL 8.0 |
| Tipo | Sistema de gestión de bases de datos relacional |
| Función | Almacenamiento y gestión de los datos del sistema |
| Cantidad | 1 instancia lógica inicial propuesta |
| Licencia | Verificar las condiciones de licencia de la edición seleccionada; MySQL Community y las ediciones comerciales pueden tener condiciones diferentes |
| Modelo de costo | Depende de la edición, modalidad de despliegue y servicios asociados |
| Costo | Pendiente de validación o cotización, según la edición seleccionada |
| Obligaciones | Cumplir las condiciones de licencia, uso, distribución y avisos aplicables |
| Estado | Tecnología propuesta; edición y condiciones pendientes de verificación |

### C3. Contenedorización y ejecución local

| Campo | Descripción |
|---|---|
| Componente | Docker Engine y Docker Compose |
| Tipo | Herramientas de contenedorización y administración de servicios |
| Función | Facilitar la construcción, configuración y ejecución de los contenedores del entorno de desarrollo |
| Cantidad | 1 entorno de configuración inicial |
| Licencia | Verificar por separado la licencia de Docker Engine, Docker Compose y cualquier edición o producto adicional utilizado |
| Modelo de costo | Depende del producto, edición, modalidad de uso y condiciones aplicables a la organización |
| Costo | Pendiente de validación |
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
| Cantidad | 1 servidor de referencia inicial |
| Características preliminares | 4 vCPU, 8 GB RAM y 100 GB SSD |
| Licencia | No aplica a hardware; software instalado sujeto a sus licencias |
| Modelo de costo | Compra, alquiler, nube o infraestructura existente |
| Costo | Pendiente de cotización |
| Obligaciones | Seguridad, mantenimiento, disponibilidad y soporte |
| Estado | Dimensionamiento preliminar |

### C6. Infraestructura de servidor de base de datos

| Campo | Descripción |
|---|---|
| Componente | Servidor de base de datos |
| Tipo | Infraestructura virtual o física |
| Función | Almacenamiento y procesamiento de datos |
| Cantidad | 1 servidor de referencia inicial |
| Características preliminares | 4 vCPU, 8 GB RAM y 150 GB SSD |
| Licencia | No aplica a hardware; software instalado sujeto a sus licencias |
| Modelo de costo | Compra, alquiler, nube o infraestructura existente |
| Costo | Pendiente de cotización |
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

## 5. Decisión preliminar sobre la licencia del software propio

SIGMAVITAL se identifica como software propio en desarrollo académico. A la fecha de revisión, no se ha formalizado una licencia de distribución para el software.

### 5.1. Recomendación provisional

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
| Modelo de distribución | Definir si el software será propietario, abierto u otro modelo permitido | Pendiente de decisión |
| Compatibilidad de dependencias | Revisar condiciones de los componentes incorporados | Pendiente de verificación |
| Licencia seleccionada | Documentar la licencia aprobada por los responsables | Pendiente |
| Archivo y avisos | Incorporar el archivo de licencia y avisos correspondientes, si aplica | Pendiente |
| Revisión final | Verificar que la documentación y el repositorio reflejen la decisión | Pendiente |

### 5.3. Estado de la decisión

La licencia de SIGMAVITAL permanece pendiente de formalización. La recomendación provisional es no otorgar una licencia abierta sin una decisión explícita de los responsables del proyecto.

Esta recomendación no constituye una decisión jurídica definitiva ni sustituye la revisión de titularidad y derechos de los autores.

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

| Código | Componente | Cantidad de referencia | Tipo o modalidad | Modelo de cobro y cálculo | Costo de licencia | Estado |
|---|---|---:|---|---|---|---|
| C1 | SIGMAVITAL | 1 producto | Software propio; licencia pendiente de decisión | No se calcula por usuario hasta definir el modelo de distribución | Por definir | Titularidad y licencia pendientes de formalización |
| C2 | Motor de base de datos MySQL 8.0 | 1 instancia | Edición por seleccionar; condiciones de licencia pendientes de verificar | Según edición y modalidad de despliegue | Por cotizar si aplica modalidad comercial | Confirmar edición y licencia seleccionadas |
| C3 | Docker Engine / Docker Compose | 1 entorno de despliegue | Herramientas y condiciones por verificar por separado | Según producto, edición y tipo de organización | Por validar | Confirmar versiones y condiciones de uso aplicables |
| C4 | Nginx | 1 instancia | Software de código abierto; licencia BSD-2-Clause por verificar en la versión seleccionada | Sin cobro de licencia previsto para la distribución abierta; operación incluida en infraestructura | COP 0 como supuesto de licencia; no equivale a costo total cero | Verificar versión y avisos |
| C5 | Servidor de aplicación | 1 servidor | Infraestructura contratada | Costo mensual del proveedor × 12 meses | Incluido en infraestructura; cotización pendiente | Por cotizar |
| C6 | Servidor de base de datos | 1 servidor | Infraestructura contratada | Costo mensual del proveedor × 12 meses | Incluido en infraestructura; cotización pendiente | Por cotizar |

### 7.2. Dimensionamiento de dependencias de software

Las siguientes dependencias complementan los componentes principales. MySQL y Nginx se registran únicamente en la sección 7.1 (C2 y C4), por lo que no se vuelven a contabilizar en esta tabla.

| Código | Dependencia | Cantidad de referencia | Licencia o condición | Modelo de cobro | Costo de licencia estimado | Verificación pendiente |
|---|---|---:|---|---|---|---|
| D1 | Laravel 11 | 1 proyecto backend | MIT, sujeto a confirmar versión utilizada | Sin cobro de licencia previsto para el framework | COP 0 como supuesto de licencia; no incluye desarrollo ni soporte | Revisar licencia de la versión y dependencias instaladas |
| D2 | React 18 | 1 proyecto frontend | MIT, sujeto a confirmar versión utilizada | Sin cobro de licencia previsto para la biblioteca | COP 0 como supuesto de licencia; no incluye desarrollo ni soporte | Revisar licencia de la versión y dependencias instaladas |
| D3 | Vite | 1 herramienta de construcción | MIT, sujeto a confirmar versión utilizada | Sin cobro de licencia previsto para la herramienta | COP 0 como supuesto de licencia; no incluye desarrollo ni soporte | Confirmar versión y licencia del paquete |

**Criterio para evitar doble contabilización:** MySQL y Nginx se encuentran registrados como componentes C2 y C4. Docker / Docker Compose se encuentra registrado como C3. Las dependencias D1 a D3 corresponden exclusivamente a Laravel, React y Vite. Cada componente deberá contabilizarse una sola vez en la consolidación económica de A6.

La cantidad de referencia expresa proyectos o entornos de uso y no equivale necesariamente a cantidad de licencias comerciales. La modalidad y las condiciones definitivas deben comprobarse contra las versiones y ediciones que se seleccionen.

### 7.3. Método de cálculo y supuestos económicos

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
- La licencia de SIGMAVITAL está pendiente de decisión.
- Este inventario no constituye asesoría jurídica ni certificación de cumplimiento.

## 10. Conclusión

El inventario identifica los componentes tecnológicos principales,
las dependencias propuestas y los aspectos que deben verificarse
antes de implementar o distribuir SIGMAVITAL.

La gestión de licencias, costos, versiones, obligaciones y procedencia
de los componentes deberá mantenerse como parte del proceso de desarrollo
y mantenimiento del sistema.

## 11. Registro de revisión

- Evidencia: G3-P1 A4.
- Estado: Inventario preliminar documentado y revisado.
- Alcance de la revisión: componentes, dependencias, licencias, costos, obligaciones y decisión preliminar sobre la licencia del software propio.
- Decisión sobre licencia del software propio: pendiente de formalización; se recomienda no otorgar una licencia abierta hasta que exista una decisión explícita.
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
