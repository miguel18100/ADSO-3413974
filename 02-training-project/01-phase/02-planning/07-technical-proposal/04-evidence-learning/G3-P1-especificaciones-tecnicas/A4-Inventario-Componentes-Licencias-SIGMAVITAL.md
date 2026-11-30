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
| Componente | MySQL 8.0 / alternativa MariaDB compatible |
| Tipo | Software de gestión de bases de datos |
| Función | Almacenamiento y gestión de datos del sistema |
| Cantidad | 1 instancia lógica inicial propuesta |
| Licencia | Verificar licencia y condiciones de distribución de la versión seleccionada |
| Modelo de costo | Dependiente de la versión, modalidad de uso y servicios asociados |
| Costo | Pendiente de cotización o validación |
| Obligaciones | Cumplir condiciones de licencia, uso y distribución |
| Estado | Tecnología propuesta |

### C3. Contenedor y orquestación local

| Campo | Descripción |
|---|---|
| Componente | Docker y Docker Compose |
| Tipo | Herramientas de contenedorización |
| Función | Facilitar configuración, empaquetado y ejecución de componentes |
| Cantidad | 1 entorno de configuración inicial |
| Licencia | Verificar licencias y condiciones de cada herramienta y edición |
| Modelo de costo | Depende de herramienta, edición y uso |
| Costo | Pendiente de validar |
| Obligaciones | Revisar condiciones de uso comercial y redistribución |
| Estado | Propuesta |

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

SIGMAVITAL se identifica como software propio en desarrollo académico.
Sin embargo, a la fecha de elaboración de este inventario no se establece
una licencia definitiva para su distribución.

### Decisión pendiente

- Definir si el software se distribuirá como software propietario,
  libre o de código abierto.
- Confirmar los derechos de los autores y participantes.
- Revisar las dependencias y sus condiciones.
- Documentar la licencia seleccionada.
- Incluir los avisos de licencia correspondientes.
- Verificar la compatibilidad de las licencias de los componentes
  incorporados.

### Estado

La decisión de licencia permanece pendiente de aprobación y documentación.
No se declara que SIGMAVITAL esté licenciado bajo MIT, GPL, Apache u
otra licencia específica.

## 6. Matriz resumida

| Código | Componente | Cantidad | Licencia / condición | Costo |
|---|---|---:|---|---|
| C1 | SIGMAVITAL | 1 | Licencia propia pendiente | Desarrollo por estimar |
| C2 | Motor de base de datos | 1 instancia | Verificar versión y condiciones | Por validar |
| C3 | Docker / Compose | 1 entorno | Verificar ediciones y condiciones | Por validar |
| C4 | Nginx | 1 instancia | BSD-2-Clause, verificar | Infraestructura por validar |
| C5 | Servidor de aplicación | 1 | Hardware / infraestructura | Por cotizar |
| C6 | Servidor de base de datos | 1 | Hardware / infraestructura | Por cotizar |

## 7. Obligaciones y controles propuestos

- Mantener un inventario actualizado de componentes.
- Registrar versiones de software y dependencias.
- Revisar las licencias antes de distribuir el sistema.
- Conservar avisos de copyright y licencia cuando corresponda.
- Documentar componentes propios y de terceros.
- Revisar compatibilidad entre licencias.
- Registrar cambios y actualizaciones.
- Documentar costos de adquisición, operación y mantenimiento.
- Evitar utilizar componentes cuya licencia o procedencia no haya sido revisada.

## 8. Limitaciones y supuestos

- Los componentes descritos son una propuesta tecnológica.
- No se declara que los componentes estén instalados o desplegados.
- Los costos no están confirmados ni cotizados.
- Las licencias deben verificarse sobre las versiones efectivamente seleccionadas.
- Las características de hardware son referencias preliminares.
- La licencia de SIGMAVITAL está pendiente de decisión.
- Este inventario no constituye asesoría jurídica ni certificación de cumplimiento.

## 9. Conclusión

El inventario identifica los componentes tecnológicos principales,
las dependencias propuestas y los aspectos que deben verificarse
antes de implementar o distribuir SIGMAVITAL.

La gestión de licencias, costos, versiones, obligaciones y procedencia
de los componentes deberá mantenerse como parte del proceso de desarrollo
y mantenimiento del sistema.

## 10. Registro de revisión

- Evidencia: G3-P1 A4.
- Estado: Inventario preliminar documentado.
- Próxima actividad: Verificar versiones, licencias, costos y decisión
  de distribución del software propio.
