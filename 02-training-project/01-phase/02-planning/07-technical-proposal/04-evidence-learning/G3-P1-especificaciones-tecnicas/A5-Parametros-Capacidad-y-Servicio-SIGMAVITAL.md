# A5. Parámetros de capacidad y servicio – SIGMAVITAL

## 1. Identificación

- **Proyecto:** SIGMAVITAL – Sistema Gestor de Ambulancias
- **Ficha:** 3413974
- **Evidencia:** G3-P1 – Especificaciones técnicas
- **Actividad:** A5 – Parámetros de capacidad y servicio
- **Fecha de elaboración:** 30 de noviembre de 2026
- **Estado:** Dimensionamiento preliminar sujeto a validación
- **Arquitectura propuesta:** Aplicación web con arquitectura de monolito modular, frontend React, backend Laravel y base de datos MySQL 8.0.

## 2. Objetivo

Definir parámetros iniciales de capacidad, rendimiento, disponibilidad, almacenamiento, infraestructura y operación para SIGMAVITAL, con el propósito de establecer criterios medibles que permitan orientar el dimensionamiento técnico de la solución.

Los valores presentados constituyen estimaciones de planificación y no resultados de pruebas de rendimiento, mediciones de producción o garantías contractuales.

## 3. Supuestos de dimensionamiento

Para la estimación inicial se consideran los siguientes supuestos:

- SIGMAVITAL será utilizado por personal administrativo y operativo relacionado con la gestión de ambulancias.
- La solución se implementará como una aplicación web.
- El frontend se desarrollará con React.
- El backend se desarrollará con PHP 8.3 y Laravel 11.
- La base de datos utilizará MySQL 8.0.
- Se plantea una arquitectura de despliegue separada en cliente, servidor de aplicación y servidor de base de datos.
- La comunicación entre cliente y servidor se realizará mediante HTTPS.
- La base de datos estará ubicada en una red privada y no deberá exponerse directamente a Internet.
- Los escenarios de capacidad son hipotéticos y deben confirmarse con el cliente o instructor.
- Los dimensionamientos de CPU, RAM, almacenamiento y ancho de banda son estimaciones iniciales que deberán validarse mediante pruebas.

## 3.1. Escenario seleccionado como referencia de planificación

Para el ejercicio de especificaciones técnicas, el equipo toma como referencia el escenario B, con los siguientes parámetros:

| Parámetro | Valor de referencia |
|---|---|
| Usuarios registrados | 120 |
| Usuarios concurrentes estimados | 30 |
| Sedes | 2 |
| Disponibilidad objetivo mensual | 99,5 % |
| Presupuesto de referencia para el primer año | COP 70.000.000 |

La Variante B corresponde a un supuesto de planificación seleccionado por el equipo. No constituye una asignación oficial del instructor, una capacidad de producción comprobada, un SLA contratado ni un presupuesto aprobado.

Los parámetros deberán validarse mediante pruebas técnicas, revisión de infraestructura y confirmación de los requerimientos definitivos.

---
## 4. Escenarios de capacidad

| Escenario | Usuarios registrados | Usuarios concurrentes estimados | Sedes | Disponibilidad objetivo | Presupuesto de referencia año 1 |
|---|---:|---:|---:|---:|---:|
| A | 60 | 15 | 1 | 99 % | COP 45.000.000 |
| B | 120 | 30 | 2 | 99,5 % | COP 70.000.000 |
| C | 250 | 60 | 3 | 99,5 % | COP 110.000.000 |
| D | 500 | 120 | 4 | 99,9 % | COP 160.000.000 |

**Nota:** Los presupuestos son valores de referencia del ejercicio de planificación y no representan cotizaciones comerciales. Los escenarios no han sido aprobados definitivamente.

## 5. Parámetros técnicos de capacidad

### 5.1 Usuarios y concurrencia

| Parámetro | Valor de referencia | Justificación |
|---|---|---|
| Usuarios registrados | 60 a 500, según escenario | Define la población potencial de usuarios de la plataforma. |
| Usuarios concurrentes | 15 a 120, según escenario | Estima la cantidad de usuarios que podrían utilizar la plataforma simultáneamente. |
| Relación de concurrencia | 25 % del total de usuarios | Supuesto inicial para estimar carga simultánea. |
| Crecimiento de usuarios | 20 % anual | Supuesto de planificación para evaluar crecimiento. |

**Fórmula de concurrencia estimada:**

Usuarios concurrentes = Usuarios registrados × Factor de concurrencia

Ejemplo para escenario B:

120 × 0,25 = 30 usuarios concurrentes estimados.

El factor de concurrencia deberá ajustarse con datos reales de utilización.

### 5.2 Capacidad de procesamiento

| Parámetro | Valor preliminar |
|---|---|
| CPU servidor de aplicación, escenarios A y B | 4 vCPU |
| CPU servidor de aplicación, escenarios C y D | 8 vCPU como punto inicial de evaluación |
| RAM servidor de aplicación, escenarios A y B | 8 GB |
| RAM servidor de aplicación, escenarios C y D | 16 GB como punto inicial de evaluación |
| CPU servidor de base de datos, escenarios A y B | 4 vCPU |
| CPU servidor de base de datos, escenarios C y D | 8 vCPU como punto inicial de evaluación |
| RAM servidor de base de datos, escenarios A y B | 8 GB |
| RAM servidor de base de datos, escenarios C y D | 16 GB como punto inicial de evaluación |

Estos valores son orientativos y no constituyen requerimientos definitivos. El dimensionamiento dependerá de las consultas, índices, transacciones, procesos de generación de reportes y pruebas de carga.

### 5.3 Almacenamiento

| Parámetro | Valor de referencia |
|---|---|
| Almacenamiento inicial estimado de datos de base de datos | 100 GB SSD como punto de partida |
| Tipo de almacenamiento | SSD |
| Reserva de crecimiento | 30 % sobre la estimación inicial |
| Capacidad estimada con reserva | 130 GB |
| Capacidad de referencia provisionada para el servidor de base de datos | 160 GB SSD, en coherencia con la ficha de infraestructura A2 y el presupuesto B2 |
| Copias de respaldo | Política de respaldo definida por el administrador |
| Monitoreo de ocupación | Revisión mensual |
| Almacenamiento de archivos y documentos | Evaluar almacenamiento separado de la base de datos |

**Fórmula de reserva de almacenamiento:**

Capacidad requerida = Almacenamiento estimado × (1 + porcentaje de reserva)

Ejemplo:

100 GB × 1,30 = 130 GB de capacidad estimada para planificación.

Para mantener la coherencia con el documento A2, se propone provisionar como referencia un almacenamiento SSD de 160 GB para el servidor de base de datos. Los 130 GB corresponden a la estimación de datos con reserva de crecimiento, mientras que los 160 GB representan la capacidad de almacenamiento provisionada de referencia, con margen adicional.

La estimación deberá considerar datos, índices, archivos temporales y registros. Los respaldos se almacenarán fuera de las instancias principales. Para una base de datos de referencia de 100 GB y 30 copias completas se reserva una capacidad externa conservadora de 3.000 GB (100 GB × 30); si se adopta respaldo incremental o deduplicación, el consumo real deberá medirse y podrá ser menor.

### 5.4 Ancho de banda

| Parámetro | Valor preliminar |
|---|---|
| Ancho de banda mínimo de referencia para escenario A | 20 Mbps |
| Ancho de banda mínimo de referencia para escenarios B y C | 50 Mbps |
| Ancho de banda mínimo de referencia para escenario D | 100 Mbps |
| Conectividad | Internet estable |
| Comunicación cliente-servidor | HTTPS |
| Comunicación servidor-base de datos | Red privada |

Los valores corresponden a referencias de planificación, no a resultados de medición. Deberán verificarse considerando el número de usuarios, tamaño de archivos, reportes, actualización de datos y uso de funcionalidades en tiempo real.

### 5.5 Rendimiento de la aplicación

| Indicador | Objetivo preliminar |
|---|---|
| Tiempo de respuesta de operaciones comunes | 95 % de solicitudes en 3 segundos o menos |
| Tiempo de respuesta de operaciones complejas | 95 % de solicitudes en 5 segundos o menos |
| Tiempo de carga inicial de la interfaz | 5 segundos o menos en condiciones de prueba definidas |
| Errores de solicitudes | Menos del 1 % durante pruebas de carga controladas |
| Pruebas de concurrencia | Ejecutadas según escenario de capacidad seleccionado |

Los tiempos deben evaluarse en pruebas controladas, definiendo previamente el ambiente, las operaciones, el volumen de datos y las condiciones de red.

### 5.6 Disponibilidad

| Escenario | Objetivo mensual de disponibilidad |
|---|---:|
| A | 99 % |
| B | 99,5 % |
| C | 99,5 % |
| D | 99,9 % |

La disponibilidad representa un objetivo de planificación. No implica que la infraestructura propuesta actualmente pueda garantizarlo.

La disponibilidad real dependerá de:

- Infraestructura contratada.
- Red y conectividad.
- Mantenimiento programado.
- Monitoreo.
- Redundancia.
- Recuperación ante fallos.
- Gestión de incidentes.

### 5.7 Seguridad y continuidad

| Parámetro | Requisito preliminar |
|---|---|
| Acceso a la plataforma | HTTPS |
| Protección de credenciales | Hash seguro de contraseñas |
| Acceso a base de datos | Restringido a la red privada |
| Copias de seguridad | Programadas y verificables |
| Recuperación de información | Procedimiento documentado |
| Gestión de accesos | Control de acceso por roles |
| Registro de eventos | Registro de eventos relevantes de seguridad y operación |
| Actualización de componentes | Proceso periódico de mantenimiento |

### 5.8 Continuidad operativa y recuperación

Se establecen los siguientes objetivos preliminares para orientar la estrategia de respaldo y recuperación de SIGMAVITAL. Estos parámetros deberán ser revisados según las necesidades operativas, los recursos disponibles y los riesgos identificados.

| Parámetro | Objetivo preliminar | Justificación |
|---|---|---|
| RPO (objetivo de punto de recuperación) | 24 horas | Establece la pérdida máxima de datos que se plantea aceptar en el escenario inicial. |
| RTO (objetivo de tiempo de recuperación) | 4 horas | Define el tiempo objetivo para recuperar el servicio después de una interrupción grave. |
| Frecuencia de respaldo | 1 respaldo completo o estrategia equivalente diaria | Permite disponer de un punto de recuperación periódico. |
| Retención de respaldos | 30 copias consecutivas | Requisito de diseño RNF-029 de G2; retención sujeta a prueba de capacidad y costo. |
| Almacenamiento de respaldo | Medio o ubicación independiente del servidor principal | Reduce el riesgo de pérdida simultánea de datos y respaldos. |
| Verificación de respaldos | Verificación periódica de integridad | Permite detectar respaldos incompletos o corruptos. |
| Prueba de restauración | Trimestral como propuesta inicial | Permite comprobar que el procedimiento de recuperación es ejecutable. |
| Responsable | Administrador de infraestructura o responsable designado | Asegura que exista una persona responsable de gestionar y verificar el proceso. |

#### 5.8.1 Definiciones

- **RPO (Recovery Point Objective):** periodo máximo de pérdida de información que se considera aceptable ante una interrupción. Para SIGMAVITAL se adopta como objetivo de diseño un RPO máximo de 24 horas, conforme al RNF-029 de G2.
- **RTO (Recovery Time Objective):** tiempo objetivo para recuperar el servicio después de una interrupción. Se adopta como objetivo de diseño un RTO máximo de 4 horas, conforme al RNF-029 de G2.
- **Respaldo:** copia de los datos y elementos necesarios para recuperar la información y los servicios.
- **Restauración:** proceso de recuperación de datos y componentes a partir de respaldos disponibles.

#### 5.8.2 Procedimiento preliminar de recuperación

1. Identificar y registrar el incidente.
2. Evaluar el alcance de la afectación de los servicios y los datos.
3. Aislar los componentes comprometidos cuando sea necesario.
4. Identificar el respaldo válido más reciente.
5. Preparar el ambiente de recuperación.
6. Restaurar la base de datos y los componentes necesarios.
7. Verificar la integridad de los datos recuperados.
8. Validar el funcionamiento de los módulos esenciales.
9. Habilitar nuevamente el servicio.
10. Documentar el incidente, las acciones realizadas y las oportunidades de mejora.

**Relación entre disponibilidad y recuperación:** el objetivo de disponibilidad de 99,5 % mensual permite aproximadamente 3,6 horas de indisponibilidad en un mes de 30 días. Un evento que consuma las 4 horas completas de RTO podría exceder ese presupuesto mensual. Por ello, disponibilidad y RTO son métricas distintas que deben medirse conjuntamente; el RTO no garantiza por sí solo el 99,5 %.

#### 5.8.3 Limitaciones

La política de diseño es respaldo automático diario, conservación de 30 copias consecutivas en ubicación externa separada del servidor principal, RPO máximo de 24 horas y RTO máximo de 4 horas. El almacenamiento presupuestado en A6/B2 contempla 3 TB de referencia (30 × 100 GB) y una provisión mensual para operaciones/recuperación. Los objetivos de RPO y RTO y la política de respaldos son propuestas preliminares. No se ha comprobado su cumplimiento mediante ejercicios de recuperación. Su implementación dependerá de los recursos de infraestructura, las herramientas disponibles, el volumen de datos, las condiciones de operación y los requerimientos definitivos del proyecto.

## 6. Indicadores y fórmulas de seguimiento

| Indicador | Fórmula | Frecuencia propuesta |
|---|---|---|
| Porcentaje de disponibilidad | (Tiempo total - tiempo de indisponibilidad) / tiempo total × 100 | Mensual |
| Porcentaje de utilización de CPU | CPU utilizada / CPU disponible × 100 | Diaria |
| Porcentaje de utilización de RAM | RAM utilizada / RAM disponible × 100 | Diaria |
| Porcentaje de almacenamiento utilizado | Espacio utilizado / espacio total × 100 | Mensual |
| Tasa de errores | Solicitudes fallidas / solicitudes totales × 100 | Durante pruebas y monitoreo |
| Concurrencia observada | Usuarios simultáneos registrados | Durante pruebas y operación |
| Tiempo de respuesta | Tiempo transcurrido entre solicitud y respuesta | Durante pruebas y monitoreo |

## 7. Validación de los parámetros

Los parámetros propuestos deberán validarse mediante:

1. Confirmación del escenario de usuarios con el cliente o instructor.
2. Revisión de los requerimientos funcionales y no funcionales.
3. Pruebas de carga con herramientas apropiadas.
4. Pruebas de concurrencia.
5. Medición de tiempos de respuesta.
6. Monitoreo de CPU, RAM, almacenamiento y red.
7. Revisión de consultas SQL y utilización de índices.
8. Verificación de mecanismos de respaldo y recuperación.
9. Ajuste del dimensionamiento de infraestructura.
10. Documentación de los resultados obtenidos.

## 8. Limitaciones

- No se han ejecutado pruebas de carga reales.
- No se dispone de mediciones de producción.
- No se ha confirmado el escenario definitivo de capacidad.
- Los valores de infraestructura corresponden a estimaciones preliminares.
- Los valores de disponibilidad son objetivos y no garantías.
- El almacenamiento depende del volumen real de datos y archivos.
- Los valores de ancho de banda deben validarse con las características de operación.
- La arquitectura propuesta deberá evaluarse mediante pruebas antes de su implementación definitiva.

## 9. Conclusión

Los parámetros definidos en A5 permiten establecer una base inicial de planificación para el dimensionamiento de SIGMAVITAL, considerando usuarios, concurrencia, infraestructura, almacenamiento, conectividad, rendimiento, disponibilidad y seguridad.

La definición de escenarios facilita evaluar diferentes niveles de crecimiento de la solución. Sin embargo, las estimaciones deberán ser verificadas mediante pruebas técnicas, confirmación de necesidades del cliente y validación de la infraestructura antes de establecer requisitos definitivos.

## 10. Declaración de apoyo mediante inteligencia artificial

Se utilizó inteligencia artificial como herramienta de apoyo para organizar, estructurar y revisar los parámetros preliminares de capacidad y servicio. Las estimaciones, supuestos y propuestas deberán ser revisados, validados y ajustados por los integrantes del equipo de trabajo.
