# A4. Inventario de componentes, licencias y dependencias de SIGMAVITAL

## 1. IdentificaciÃ³n

- Proyecto: SIGMAVITAL
- Producto: Sistema Gestor de Ambulancias
- Evidencia: G3-P1 - A4 Inventario de componentes y licencias
- Tipo: Inventario tÃ©cnico, documental y preliminar
- Estado: Propuesta acadÃ©mica; licencias, costos y despliegue sujetos a verificaciÃ³n

## 2. Objetivo

Identificar los principales componentes tecnolÃ³gicos propuestos para
SIGMAVITAL, documentar sus funciones, cantidades de referencia, licencias,
modelos de costo, obligaciones y dependencias, y establecer una decisiÃ³n
preliminar sobre la licencia del software propio.

Este inventario no implica que todos los componentes se encuentren
instalados, adquiridos, desplegados o contratados.

## 3. Inventario de componentes tecnolÃ³gicos

### C1. SIGMAVITAL - Software propio

| Campo | DescripciÃ³n |
|---|---|
| Componente | SIGMAVITAL |
| Tipo | AplicaciÃ³n de software propia del proyecto |
| FunciÃ³n | GestiÃ³n de procesos administrativos y operativos relacionados con ambulancias |
| Cantidad | 1 sistema lÃ³gico |
| TecnologÃ­a propuesta | PHP 8.3, Laravel 11, React 18 y Vite |
| Licencia | Pendiente de decisiÃ³n formal |
| Modelo de costo | Desarrollo propio; esfuerzo de construcciÃ³n y mantenimiento |
| Costo de adquisiciÃ³n | No determinado |
| Obligaciones | Definir titularidad, licencia, atribuciones y derechos de distribuciÃ³n |
| Estado | Propuesta acadÃ©mica |

### C2. Motor de base de datos

| Campo | DescripciÃ³n |
|---|---|
| Componente | MySQL 8.0 / alternativa MariaDB compatible |
| Tipo | Software de gestiÃ³n de bases de datos |
| FunciÃ³n | Almacenamiento y gestiÃ³n de datos del sistema |
| Cantidad | 1 instancia lÃ³gica inicial propuesta |
| Licencia | Verificar licencia y condiciones de distribuciÃ³n de la versiÃ³n seleccionada |
| Modelo de costo | Dependiente de la versiÃ³n, modalidad de uso y servicios asociados |
| Costo | Pendiente de cotizaciÃ³n o validaciÃ³n |
| Obligaciones | Cumplir condiciones de licencia, uso y distribuciÃ³n |
| Estado | TecnologÃ­a propuesta |

### C3. Contenedor y orquestaciÃ³n local

| Campo | DescripciÃ³n |
|---|---|
| Componente | Docker y Docker Compose |
| Tipo | Herramientas de contenedorizaciÃ³n |
| FunciÃ³n | Facilitar configuraciÃ³n, empaquetado y ejecuciÃ³n de componentes |
| Cantidad | 1 entorno de configuraciÃ³n inicial |
| Licencia | Verificar licencias y condiciones de cada herramienta y ediciÃ³n |
| Modelo de costo | Depende de herramienta, ediciÃ³n y uso |
| Costo | Pendiente de validar |
| Obligaciones | Revisar condiciones de uso comercial y redistribuciÃ³n |
| Estado | Propuesta |

### C4. Servidor web y proxy

| Campo | DescripciÃ³n |
|---|---|
| Componente | Nginx |
| Tipo | Servidor web y proxy |
| FunciÃ³n | Entrega de contenido y gestiÃ³n de solicitudes web |
| Cantidad | 1 instancia propuesta |
| Licencia | BSD-2-Clause, sujeto a verificar versiÃ³n y distribuciÃ³n |
| Modelo de costo | Software de cÃ³digo abierto; infraestructura y operaciÃ³n pueden generar costos |
| Costo de adquisiciÃ³n | No estimado |
| Obligaciones | Conservar avisos aplicables y verificar condiciones de distribuciÃ³n |
| Estado | TecnologÃ­a propuesta |

### C5. Infraestructura de servidor de aplicaciÃ³n

| Campo | DescripciÃ³n |
|---|---|
| Componente | Servidor de aplicaciÃ³n |
| Tipo | Infraestructura virtual o fÃ­sica |
| FunciÃ³n | EjecuciÃ³n de backend, frontend y servicios asociados |
| Cantidad | 1 servidor de referencia inicial |
| CaracterÃ­sticas preliminares | 4 vCPU, 8 GB RAM y 100 GB SSD |
| Licencia | No aplica a hardware; software instalado sujeto a sus licencias |
| Modelo de costo | Compra, alquiler, nube o infraestructura existente |
| Costo | Pendiente de cotizaciÃ³n |
| Obligaciones | Seguridad, mantenimiento, disponibilidad y soporte |
| Estado | Dimensionamiento preliminar |

### C6. Infraestructura de servidor de base de datos

| Campo | DescripciÃ³n |
|---|---|
| Componente | Servidor de base de datos |
| Tipo | Infraestructura virtual o fÃ­sica |
| FunciÃ³n | Almacenamiento y procesamiento de datos |
| Cantidad | 1 servidor de referencia inicial |
| CaracterÃ­sticas preliminares | 4 vCPU, 8 GB RAM y 150 GB SSD |
| Licencia | No aplica a hardware; software instalado sujeto a sus licencias |
| Modelo de costo | Compra, alquiler, nube o infraestructura existente |
| Costo | Pendiente de cotizaciÃ³n |
| Obligaciones | ProtecciÃ³n de datos, copias de seguridad, mantenimiento y control de acceso |
| Estado | Dimensionamiento preliminar |

## 4. Inventario de dependencias y software

### D1. Laravel

| Campo | DescripciÃ³n |
|---|---|
| Dependencia | Laravel |
| FunciÃ³n | Framework backend |
| VersiÃ³n propuesta | 11 |
| Licencia | MIT, verificar versiÃ³n |
| Uso | Desarrollo de servicios y lÃ³gica del backend |
| Obligaciones | Conservar avisos y cumplir condiciones de licencia |
| VerificaciÃ³n | Revisar licencia oficial y archivo de dependencias |

### D2. React

| Campo | DescripciÃ³n |
|---|---|
| Dependencia | React |
| FunciÃ³n | Biblioteca para interfaz de usuario |
| VersiÃ³n propuesta | 18 |
| Licencia | MIT, verificar versiÃ³n |
| Uso | ConstrucciÃ³n de interfaces web |
| Obligaciones | Cumplir condiciones de licencia y avisos aplicables |
| VerificaciÃ³n | Revisar licencia oficial y archivo de dependencias |

### D3. Vite

| Campo | DescripciÃ³n |
|---|---|
| Dependencia | Vite |
| FunciÃ³n | Herramienta de desarrollo y construcciÃ³n frontend |
| VersiÃ³n propuesta | Por validar |
| Licencia | MIT, verificar versiÃ³n |
| Uso | ConstrucciÃ³n y preparaciÃ³n del frontend |
| Obligaciones | Cumplir condiciones de licencia |
| VerificaciÃ³n | Revisar licencia y versiÃ³n utilizada |

### D4. MySQL

| Campo | DescripciÃ³n |
|---|---|
| Dependencia | MySQL |
| FunciÃ³n | Motor de base de datos |
| VersiÃ³n propuesta | 8.0 |
| Licencia | Verificar condiciones aplicables a la versiÃ³n y modalidad de uso |
| Uso | Persistencia de datos |
| Obligaciones | Cumplir condiciones de licencia y distribuciÃ³n |
| VerificaciÃ³n | Revisar documentaciÃ³n y licencia oficial |

### D5. Nginx

| Campo | DescripciÃ³n |
|---|---|
| Dependencia | Nginx |
| FunciÃ³n | Servidor web y proxy |
| VersiÃ³n propuesta | Por validar |
| Licencia | BSD-2-Clause, verificar versiÃ³n |
| Uso | PublicaciÃ³n y proxy de servicios |
| Obligaciones | Conservar avisos de licencia aplicables |
| VerificaciÃ³n | Revisar licencia y versiÃ³n |

## 5. DecisiÃ³n preliminar sobre la licencia del software propio

SIGMAVITAL se identifica como software propio en desarrollo acadÃ©mico. A la fecha de revisiÃ³n, no se ha formalizado una licencia de distribuciÃ³n para el software.

### 5.1. RecomendaciÃ³n provisional

Se recomienda no declarar ni aplicar una licencia de cÃ³digo abierto al software propio hasta que los autores y responsables del proyecto acuerden formalmente las condiciones de uso, modificaciÃ³n y distribuciÃ³n.

Mientras se adopta dicha decisiÃ³n:

- No se debe atribuir al proyecto una licencia MIT, GPL, Apache u otra licencia sin autorizaciÃ³n y decisiÃ³n documentada.
- La publicaciÃ³n del repositorio no debe interpretarse como una autorizaciÃ³n general para reutilizar, modificar o redistribuir el software.
- Se deben identificar los autores, aportes y derechos que correspondan.
- Las licencias de las dependencias deben analizarse independientemente de la licencia del software propio.
- La decisiÃ³n definitiva deberÃ¡ documentarse en el repositorio y reflejarse en los avisos y archivos de licencia que correspondan.

### 5.2. Criterios para la decisiÃ³n definitiva

| Criterio | AcciÃ³n requerida | Estado |
|---|---|---|
| Titularidad y autorÃ­a | Identificar autores, aportes y derechos correspondientes | Pendiente de formalizaciÃ³n |
| Modelo de distribuciÃ³n | Definir si el software serÃ¡ propietario, abierto u otro modelo permitido | Pendiente de decisiÃ³n |
| Compatibilidad de dependencias | Revisar condiciones de los componentes incorporados | Pendiente de verificaciÃ³n |
| Licencia seleccionada | Documentar la licencia aprobada por los responsables | Pendiente |
| Archivo y avisos | Incorporar el archivo de licencia y avisos correspondientes, si aplica | Pendiente |
| RevisiÃ³n final | Verificar que la documentaciÃ³n y el repositorio reflejen la decisiÃ³n | Pendiente |

### 5.3. Estado de la decisiÃ³n

La licencia de SIGMAVITAL permanece pendiente de formalizaciÃ³n. La recomendaciÃ³n provisional es no otorgar una licencia abierta sin una decisiÃ³n explÃ­cita de los responsables del proyecto.

Esta recomendaciÃ³n no constituye una decisiÃ³n jurÃ­dica definitiva ni sustituye la revisiÃ³n de titularidad y derechos de los autores.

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
| Límite de presupuesto de referencia para el primer año | COP .000.000 |

Estos valores son supuestos de planificación y no constituyen asignación
oficial del instructor, capacidad comprobada, SLA contratado ni presupuesto
aprobado. Las características de los servidores C5 y C6 son dimensionamientos
iniciales que deberán validarse mediante pruebas de carga, monitoreo,
evaluación de recursos y cotización del proveedor.

---

## 7. Matriz resumida

| CÃ³digo | Componente | Cantidad | Licencia / condiciÃ³n | Costo |
|---|---|---:|---|---|
| C1 | SIGMAVITAL | 1 | Licencia propia pendiente | Desarrollo por estimar |
| C2 | Motor de base de datos | 1 instancia | Verificar versiÃ³n y condiciones | Por validar |
| C3 | Docker / Compose | 1 entorno | Verificar ediciones y condiciones | Por validar |
| C4 | Nginx | 1 instancia | BSD-2-Clause, verificar | Infraestructura por validar |
| C5 | Servidor de aplicaciÃ³n | 1 | Hardware / infraestructura | Por cotizar |
| C6 | Servidor de base de datos | 1 | Hardware / infraestructura | Por cotizar |

## 8. Obligaciones y controles propuestos

- Mantener un inventario actualizado de componentes, versiones y dependencias.
- Registrar la procedencia de cada componente incorporado.
- Verificar las licencias de las versiones efectivamente utilizadas.
- Conservar avisos de copyright, licencia y atribuciÃ³n cuando corresponda.
- Documentar la licencia del software propio una vez formalizada.
- Revisar compatibilidad entre licencias de componentes y el modelo de distribuciÃ³n seleccionado.
- Registrar cambios, actualizaciones y sustituciones de componentes.
- Documentar costos de adquisiciÃ³n, operaciÃ³n, mantenimiento y soporte.
- Evitar incorporar componentes cuya licencia, procedencia o condiciones de uso no hayan sido revisadas.
- Mantener evidencia de las verificaciones realizadas, incluyendo enlaces a fuentes oficiales y fecha de consulta.
- Revisar el inventario antes de publicar nuevas versiones o distribuir el software.

### 8.1. Registro de verificaciÃ³n pendiente

| Elemento | AcciÃ³n | Evidencia requerida | Estado |
|---|---|---|---|
| SIGMAVITAL | Formalizar modelo y licencia de distribuciÃ³n | DecisiÃ³n documentada y archivo de licencia, si aplica | Pendiente |
| MySQL / MariaDB | Confirmar motor, versiÃ³n y condiciones aplicables | DocumentaciÃ³n oficial de la versiÃ³n seleccionada | Pendiente |
| Docker / Compose | Confirmar herramientas, ediciones y condiciones de uso | DocumentaciÃ³n oficial de las herramientas seleccionadas | Pendiente |
| Nginx | Confirmar versiÃ³n y avisos aplicables | DocumentaciÃ³n y licencia de la versiÃ³n | Pendiente |
| Laravel | Confirmar versiÃ³n y licencia de la dependencia | Registro de dependencias y fuente oficial | Pendiente |
| React | Confirmar versiÃ³n y licencia de la dependencia | Registro de dependencias y fuente oficial | Pendiente |
| Vite | Confirmar versiÃ³n y licencia de la dependencia | Registro de dependencias y fuente oficial | Pendiente |
| Infraestructura | Validar recursos y costos | CotizaciÃ³n, propuesta de proveedor o escenario documentado | Pendiente |
| Inventario general | Actualizar versiones, procedencia y cambios | Inventario revisado | Pendiente |

## 9. Limitaciones y supuestos

- Los componentes descritos son una propuesta tecnolÃ³gica.
- No se declara que los componentes estÃ©n instalados o desplegados.
- Los costos no estÃ¡n confirmados ni cotizados.
- Las licencias deben verificarse sobre las versiones efectivamente seleccionadas.
- Las caracterÃ­sticas de hardware son referencias preliminares.
- La licencia de SIGMAVITAL estÃ¡ pendiente de decisiÃ³n.
- Este inventario no constituye asesorÃ­a jurÃ­dica ni certificaciÃ³n de cumplimiento.

## 10. Conclusión

El inventario identifica los componentes tecnolÃ³gicos principales,
las dependencias propuestas y los aspectos que deben verificarse
antes de implementar o distribuir SIGMAVITAL.

La gestiÃ³n de licencias, costos, versiones, obligaciones y procedencia
de los componentes deberÃ¡ mantenerse como parte del proceso de desarrollo
y mantenimiento del sistema.

## 11. Registro de revisión

- Evidencia: G3-P1 A4.
- Estado: Inventario preliminar documentado y revisado.
- Alcance de la revisiÃ³n: componentes, dependencias, licencias, costos, obligaciones y decisiÃ³n preliminar sobre la licencia del software propio.
- DecisiÃ³n sobre licencia del software propio: pendiente de formalizaciÃ³n; se recomienda no otorgar una licencia abierta hasta que exista una decisiÃ³n explÃ­cita.
- PrÃ³xima actividad: verificar versiones, licencias, costos, procedencia y modelo de distribuciÃ³n.
- Evidencia de validaciÃ³n futura: fuentes oficiales, registros de dependencias, decisiÃ³n de licencia y cotizaciones o estimaciones documentadas.



