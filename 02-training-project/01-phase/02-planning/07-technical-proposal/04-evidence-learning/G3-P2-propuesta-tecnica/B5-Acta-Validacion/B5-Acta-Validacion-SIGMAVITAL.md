# B5 – ACTA DE VALIDACIÓN DE LA PROPUESTA TÉCNICA SIGMAVITAL



**Proyecto:** SIGMAVITAL – Sistema de Gestión Integral de Operaciones de Ambulancias

**Producto:** G3-P2 – Propuesta técnica

**Documento:** B5 – Acta de validación con sugerencias y ajustes

**Fecha de elaboración:** 1 de diciembre de 2026

**Versión:** 1.0 – Borrador de validación

**Modalidad:** Revisión técnica y negociación simulada para fines académicos

**Estado:** Escenario académico simulado; pendiente de validación y confirmación escrita por contraparte académica distinta del autor (compañero o instructor)



---



## 1. Objetivo de la reunión



Analizar la propuesta técnica y económica presentada para el proyecto SIGMAVITAL, identificar observaciones de carácter técnico, operativo, económico y de seguridad, evaluar las sugerencias planteadas y establecer ajustes que permitan mejorar la propuesta antes de su presentación definitiva.



## 2. Participantes



| Participante | Rol | Participación |

|---|---|---|

| Equipo desarrollador SIGMAVITAL | Equipo técnico y proponente | Presentación y análisis de la propuesta |

| Representante simulado de la entidad solicitante | Contraparte / cliente | Formulación de observaciones |

| Responsable técnico | Evaluación de arquitectura y tecnología | Análisis de ajustes |

| Responsable de planificación | Evaluación de costos y cronograma | Revisión de impactos |



**Nota:** Los participantes y las intervenciones de la contraparte corresponden a un escenario de negociación académica simulado. La validación con una contraparte académica distinta del autor y la confirmación escrita de una contraparte deberán realizarse antes de presentar este documento como un acta formal de aceptación.



## 3. Contexto de la revisión



Durante la revisión de la propuesta SIGMAVITAL se analizaron los componentes de arquitectura, infraestructura, seguridad, respaldo de información, funcionalidades, presupuesto estimado y cronograma de implementación.



La propuesta inicial contempla una solución basada en React para la interfaz de usuario, PHP 8.3 y Laravel 11 para el backend, MySQL 8 como sistema de gestión de bases de datos y Docker como mecanismo de despliegue y administración de los componentes.



La propuesta inicial presenta un presupuesto estimado de **COP $80.309.600** y un plazo de ejecución estimado de **35 días hábiles**.



## 4. Sugerencias y observaciones recibidas



### Sugerencia 1. Fortalecer los reportes operativos



**Clasificación:** Aceptada.



**Observación:** Se propone mejorar la capacidad de consulta y seguimiento de las operaciones de ambulancias mediante reportes que permitan visualizar información relacionada con servicios, disponibilidad, estado de las operaciones y registros históricos.



**Justificación:** La disponibilidad de información organizada facilita la toma de decisiones administrativas y operativas.



**Prioridad:** Alta.



**Ajuste propuesto:** Incorporar un módulo de reportes operativos con filtros por fecha, estado del servicio y datos relevantes para la gestión.



**Impacto estimado:**

- Costo adicional: COP $700.000.

- Tiempo adicional: 2 días hábiles.

- Riesgo: Bajo, condicionado a la disponibilidad de datos y definición de reportes.



### Sugerencia 2. Mejorar el procedimiento de respaldo y recuperación



**Clasificación:** Aceptada.



**Observación:** Se recomienda especificar con mayor claridad los procedimientos de respaldo de la base de datos, verificación de copias y recuperación ante incidentes.



**Justificación:** El respaldo periódico y la verificación de restauración permiten reducir los riesgos asociados a pérdida de información o indisponibilidad del sistema.



**Prioridad:** Alta.



**Ajuste propuesto:** Documentar el procedimiento de respaldo, incorporar controles de verificación y establecer un procedimiento de recuperación de información.



**Impacto estimado:**

- Costo adicional: COP $500.000.

- Tiempo adicional: 1 día hábil.

- Riesgo: Bajo, sujeto a disponibilidad de infraestructura y almacenamiento.



### Sugerencia 3. Ampliar el alcance de la aplicación móvil



**Clasificación:** Negociada.



**Observación:** Se solicita que el sistema tenga una experiencia más cómoda para usuarios que accedan desde teléfonos móviles.



**Justificación:** Algunos usuarios pueden necesitar consultar información desde dispositivos móviles durante sus actividades.



**Ajuste propuesto:** Se contempla la adaptación responsive de las pantallas principales, sin comprometer la construcción de una aplicación móvil nativa independiente en esta etapa.



**Prioridad:** Media.



**Impacto estimado:**

- Costo adicional: COP $0 en esta negociación, sujeto a que la adaptación responsive básica esté dentro del alcance existente.

- Tiempo adicional: 0 días adicionales previstos, mediante reorganización de actividades de diseño y pruebas.

- Riesgo: Medio, debido a la necesidad de validar las diferentes resoluciones y navegadores.



**Condición:** Funcionalidades móviles avanzadas o una aplicación nativa independiente deberán evaluarse como ampliación de alcance.



### Sugerencia 4. Incorporar una plataforma de monitoreo avanzada



**Clasificación:** Rechazada en el alcance actual.



**Observación:** Se propone incorporar un sistema avanzado de monitoreo con infraestructura adicional, alertas automatizadas y herramientas especializadas de observabilidad.



**Justificación de la decisión:** La propuesta actual contempla controles básicos de monitoreo y seguimiento. La incorporación de una plataforma avanzada implica infraestructura, configuración, mantenimiento y costos adicionales que no se consideran prioritarios para la primera versión.



**Prioridad:** Baja para la primera versión.



**Decisión:** No incluir esta funcionalidad en la versión inicial.



**Impacto estimado de no aceptar:**

- Costo adicional en la versión actual: COP $0.

- Tiempo adicional: 0 días.

- Riesgo residual: Se mantendrán los mecanismos básicos de monitoreo planteados.



**Alternativa:** Evaluar esta funcionalidad en una futura fase de evolución del sistema.



## 5. Clasificación de las sugerencias



| N.º | Sugerencia | Clasificación | Prioridad |

|---|---|---|---|

| 1 | Mejorar los reportes operativos | Aceptada | Alta |

| 2 | Fortalecer respaldo y recuperación | Aceptada | Alta |

| 3 | Adaptación responsive para dispositivos móviles | Negociada | Media |

| 4 | Monitoreo avanzado especializado | Rechazada | Baja |



## 6. Ajustes técnicos acordados en el escenario de negociación



### Ajuste técnico 1. Incorporación de reportes operativos



| Parámetro | Propuesta v1.0 | Propuesta ajustada |

|---|---|---|

| Reportes operativos | Consultas básicas | Reportes operativos con filtros por fecha y estado |

| Costo estimado | Incluido en alcance básico | + COP $700.000 |

| Tiempo | 35 días hábiles | + 2 días hábiles |



**Motivo del ajuste:** Mejorar la capacidad de análisis y seguimiento de los procesos operativos.



### Ajuste técnico 2. Fortalecimiento del respaldo y recuperación



| Parámetro | Propuesta v1.0 | Propuesta ajustada |

|---|---|---|

| Respaldo de información | Esquema de respaldo planteado | Procedimiento documentado, verificación y recuperación |

| Costo estimado | Incluido en propuesta inicial | + COP $500.000 |

| Tiempo | 35 días hábiles | + 1 día hábil |



**Motivo del ajuste:** Reducir el riesgo de pérdida de información y fortalecer el procedimiento de recuperación ante incidentes.



## 7. Impacto consolidado de los ajustes



| Concepto | Propuesta v1.0 | Ajustes | Propuesta ajustada v1.1 |

|---|---:|---:|---:|

| Presupuesto | $80.309.600 | $1.200.000 de costos antes de IVA | $81.989.600 (precio recalculado con IVA y margen) |

| Tiempo de ejecución | 35 días hábiles | 3 días hábiles | 38 días hábiles |



**Nota:** Las cifras corresponden a estimaciones académicas del escenario de negociación y deberán verificarse contra el presupuesto detallado, cronograma, alcance contractual y ANS de la versión 1.1.



## 8. Riesgos identificados



| Riesgo | Nivel | Mitigación |

|---|---|---|

| Incremento del alcance | Medio | Control de cambios y aprobación de nuevos requerimientos |

| Retrasos en desarrollo | Medio | Reorganización del cronograma y priorización |

| Pérdida de información | Alto | Respaldos y pruebas de recuperación |

| Incompatibilidad móvil | Medio | Pruebas en navegadores y resoluciones |

| Costos de infraestructura adicionales | Medio | Evaluación de recursos y monitoreo de consumo |



## 9. Decisiones del escenario de negociación



1. Se acepta la incorporación de reportes operativos con filtros.

2. Se acepta fortalecer el procedimiento de respaldo y recuperación.

3. Se negocia la adaptación responsive de las pantallas principales, sin incorporar una aplicación nativa independiente.

4. Se rechaza la incorporación de monitoreo avanzado especializado en la primera versión.

5. Los cambios de costo y plazo deberán reflejarse en la propuesta técnica v1.1, presupuesto, cronograma y ANS.

6. Las decisiones documentadas en esta acta son simuladas y no constituyen aceptación contractual real.



## 10. Confirmación de la contraparte



**Estado de confirmación:** Pendiente.



Este espacio deberá diligenciarse cuando la contraparte académica distinta del autor (compañero o instructor) revise el documento y confirme por escrito los acuerdos, observaciones y cambios de alcance.



| Campo | Información |

|---|---|

| Nombre de la contraparte | Pendiente |

| Rol | Pendiente |

| Fecha de confirmación | Pendiente |

| Medio de confirmación | Pendiente |

| Usuario GitHub / identificador | Pendiente |

| Observaciones finales | Pendiente |



**Confirmación escrita:** Pendiente de evidencia real.



## 11. Conclusión



El escenario de validación permitió identificar mejoras orientadas a fortalecer los reportes operativos y los procedimientos de respaldo y recuperación de SIGMAVITAL. También permitió delimitar el alcance de la adaptación móvil y establecer una decisión frente a la incorporación de monitoreo avanzado.



Los ajustes propuestos incorporan COP $1.200.000 de costos adicionales antes de IVA y 3 días hábiles. Al recalcular IVA y margen sobre el precio de venta, la estimación académica v1.1 asciende a COP $81.989.600 y 38 días hábiles.



Los cambios deberán incorporarse en la propuesta técnica v1.1, el presupuesto y los ANS, y deberán ser verificados por el equipo antes de su entrega definitiva.



---



**Elaborado por:** Equipo de desarrollo SIGMAVITAL

**Documento académico:** G3-P2 – B5

**Versión:** 1.0 – Borrador de validación

**Fecha:** 1 de diciembre de 2026

**Estado:** Pendiente de confirmación real de contraparte
