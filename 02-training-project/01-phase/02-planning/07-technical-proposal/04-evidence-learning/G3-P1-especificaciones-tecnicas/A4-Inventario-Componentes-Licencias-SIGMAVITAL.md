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

### 7.1. Registro de verificación pendiente

| Elemento | Acción | Evidencia requerida | Estado |
|---|---|---|---|
| SIGMAVITAL | Formalizar modelo y licencia de distribución | Decisión documentada y archivo de licencia, si aplica | Pendiente |
| MySQL / MariaDB | Confirmar motor, versión y condiciones aplicables | Documentación oficial de la versión seleccionada | Pendiente |
| Docker / Compose | Confirmar herramientas, ediciones y condiciones de uso | Documentación oficial de las herramientas seleccionadas | Pendiente |
| Nginx | Confirmar versión y avisos aplicables | Documentación y licencia de la versión | Pendiente |
| Laravel | Confirmar versión y licencia de la dependencia | Registro de dependencias y fuente oficial | Pendiente |
| React | Confirmar versión y licencia de la dependencia | Registro de dependencias y fuente oficial | Pendiente |
| Vite | Confirmar versión y licencia de la dependencia | Registro de dependencias y fuente oficial | Pendiente |
| Infraestructura | Validar recursos y costos | Cotización, propuesta de proveedor o escenario documentado | Pendiente |
| Inventario general | Actualizar versiones, procedencia y cambios | Inventario revisado | Pendiente |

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
- Estado: Inventario preliminar documentado y revisado.
- Alcance de la revisión: componentes, dependencias, licencias, costos, obligaciones y decisión preliminar sobre la licencia del software propio.
- Decisión sobre licencia del software propio: pendiente de formalización; se recomienda no otorgar una licencia abierta hasta que exista una decisión explícita.
- Próxima actividad: verificar versiones, licencias, costos, procedencia y modelo de distribución.
- Evidencia de validación futura: fuentes oficiales, registros de dependencias, decisión de licencia y cotizaciones o estimaciones documentadas.
