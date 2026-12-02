# B6 – Acuerdo de Nivel de Servicio (ANS) SIGMAVITAL



**Proyecto:** SIGMAVITAL

**Producto:** G3-P2 – Propuesta técnica

**Documento:** Acuerdo de Nivel de Servicio (ANS)

**Versión:** 1.1 – Propuesta académica actualizada

**Fecha:** 2 de diciembre de 2026

**Estado:** Propuesto – Pendiente de aprobación



## 1. Objetivo



Establecer métricas preliminares para evaluar la disponibilidad, atención de incidentes y gestión del soporte técnico de SIGMAVITAL, definiendo metas, ventanas de medición, fuentes de información y mecanismos de seguimiento.



Este ANS constituye una propuesta académica y no representa un compromiso contractual vigente hasta que sea revisado y aprobado formalmente por las partes.



## 2. Alcance



El ANS contempla la evaluación de los siguientes aspectos:



- Disponibilidad del sistema.

- Tiempo de respuesta inicial ante incidentes.

- Seguimiento de incidentes y solicitudes de soporte.

- Registro y seguimiento de incumplimientos.

- Evaluación periódica del servicio.



## 3. Horario propuesto de soporte



| Tipo de atención | Ventana propuesta | Canal |

|---|---|---|

| Incidentes críticos | 7 días a la semana, 24 horas, sujeto a aprobación y disponibilidad contractual | Canal de incidentes definido |

| Incidentes altos, medios y bajos | Lunes a viernes, 8:00 a. m. – 6:00 p. m. | Sistema de tickets o correo de soporte |

| Seguimiento y revisión | Revisión mensual | Informe de seguimiento |



Las ventanas descritas son propuestas y deberán acordarse formalmente con la contraparte.



## 4. Métricas del ANS



### ANS-01. Disponibilidad mensual del sistema



| Campo | Definición |

|---|---|

| Indicador | Disponibilidad mensual del sistema |

| Meta propuesta | 99,5 % mensual, sujeta a aprobación formal |

| Unidad | Porcentaje |

| Periodicidad | Mensual |

| Fuente | Registro de monitoreo, logs de servidor y comprobaciones de disponibilidad |

| Responsable de medición | Responsable técnico |

| Ventana | Mes calendario |

| Exclusiones propuestas | Mantenimiento programado previamente informado y eventos externos documentados, sujeto a acuerdo |



**Fórmula:**



Disponibilidad (%) = ((Tiempo total del periodo − Tiempo de indisponibilidad no excluida) / Tiempo total del periodo) × 100



**Objetivo:** Medir la disponibilidad del sistema durante el periodo acordado.



### ANS-02. Tiempo de respuesta inicial para incidentes críticos



| Campo | Definición |

|---|---|

| Indicador | Tiempo de respuesta inicial a incidentes críticos |

| Meta propuesta | Máximo 4 horas calendario, dentro de la ventana crítica 24/7 propuesta |

| Unidad | Horas calendario |

| Periodicidad | Por incidente |

| Fuente | Registro de tickets y marcas de tiempo |

| Responsable de medición | Responsable de soporte |

| Ventana | Horario de atención crítica propuesto, sujeto a aprobación |



**Definición:** Tiempo transcurrido entre la recepción y registro de un incidente crítico y la primera respuesta documentada del equipo de soporte.



**Objetivo:** Garantizar que los incidentes críticos sean atendidos oportunamente.



**Nota:** La respuesta inicial no equivale a resolución del incidente.



### ANS-03. Tiempo de respuesta inicial para incidentes de alta prioridad



| Campo | Definición |

|---|---|

| Indicador | Tiempo de respuesta inicial a incidentes de prioridad alta |

| Meta propuesta | Máximo 8 horas hábiles |

| Unidad | Horas hábiles |

| Periodicidad | Por incidente |

| Fuente | Sistema de tickets |

| Responsable de medición | Responsable de soporte |

| Ventana | Horario de soporte propuesto |



**Definición:** Tiempo transcurrido entre el registro del incidente y la primera respuesta documentada durante la ventana de soporte acordada.



**Objetivo:** Reducir el tiempo de atención inicial de problemas que afectan funcionalidades importantes.



### ANS-04. Tiempo de respuesta inicial para incidentes de prioridad media



| Campo | Definición |

|---|---|

| Indicador | Tiempo de respuesta inicial a incidentes de prioridad media |

| Meta propuesta | Máximo 1 día hábil |

| Unidad | Horas hábiles |

| Periodicidad | Por incidente |

| Fuente | Sistema de tickets |

| Responsable de medición | Responsable de soporte |

| Ventana | Horario de soporte propuesto |



**Definición:** Tiempo transcurrido entre el registro y la primera respuesta documentada durante la ventana de soporte.



### ANS-05. Tiempo de respuesta inicial para incidentes de prioridad baja

| Campo | Definición |
|---|---|
| Indicador | Tiempo de respuesta inicial a incidentes de prioridad baja |
| Meta propuesta | Máximo 2 días hábiles |
| Unidad | Días hábiles |
| Periodicidad | Por incidente |
| Fuente | Sistema de tickets |
| Responsable de medición | Responsable de soporte |
| Ventana | Horario de soporte propuesto |

**Definición:** Tiempo transcurrido entre el registro del incidente y la primera respuesta documentada durante la ventana de soporte acordada.

**Objetivo:** Establecer un plazo de atención inicial para consultas, ajustes menores e inconvenientes sin afectación significativa.


### ANS-06. Objetivo de tiempo de recuperación (RTO)

| Campo | Definición |
|---|---|
| Indicador | Tiempo objetivo de recuperación del servicio (RTO) |
| Meta propuesta | Máximo 4 horas |
| Unidad | Horas calendario |
| Periodicidad | Por incidente crítico con interrupción |
| Fuente | Registro del incidente, bitácora de recuperación y prueba de restauración |
| Responsable de medición | Responsable de infraestructura |
| Ventana | Desde la declaración del incidente hasta la restauración del servicio validada |

**Definición:** tiempo objetivo máximo para recuperar el servicio después de una interrupción grave. Es un objetivo de diseño heredado del RNF-029 de G2, no una recuperación probada ni garantía contractual.

### ANS-07. Objetivo de punto de recuperación (RPO) y retención

| Campo | Definición |
|---|---|
| Indicador | RPO y retención de respaldos |
| Meta propuesta | RPO máximo 24 horas; 30 copias consecutivas |
| Unidad | Horas / copias |
| Periodicidad | Respaldo automático diario; revisión de inventario diaria |
| Fuente | Logs de respaldo, inventario del almacenamiento externo y actas de restauración |
| Responsable de medición | Responsable de infraestructura / datos |
| Ventana | Retención móvil de 30 copias consecutivas |
| Prueba | Restauración trimestral documentada |

**Definición:** se propone un respaldo automático diario en ubicación externa separada del servidor principal, conservando 30 copias consecutivas. El cumplimiento del RPO y la capacidad de retención deberán probarse mediante ejercicios de restauración.

## 5. Tabla consolidada de métricas



| ID | Métrica | Meta propuesta | Periodicidad | Fuente |

|---|---|---|---|---|

| ANS-01 | Disponibilidad | 99,5 % mensual (objetivo sujeto a aprobación) | Mensual | Logs y monitoreo |

| ANS-02 | Respuesta inicial crítica | ≤ 4 horas calendario | Por incidente | Tickets |

| ANS-03 | Respuesta inicial alta | ≤ 8 horas hábiles | Por incidente | Tickets |

| ANS-04 | Respuesta inicial media | ≤ 1 día hábil | Por incidente | Tickets |
| ANS-05 | Respuesta inicial baja | ≤ 2 días hábiles | Por incidente | Tickets |
| ANS-06 | RTO | ≤ 4 horas calendario | Por incidente crítico | Bitácora y prueba de restauración |
| ANS-07 | RPO / retención | ≤ 24 horas / 30 copias consecutivas | Diario / trimestral | Logs de respaldo e inventario externo |



**Compatibilidad entre metas:** una disponibilidad de 99,5 % en un mes de 30 días admite aproximadamente 3,6 horas de indisponibilidad. Un único incidente que consuma las 4 horas completas del RTO podría incumplir la meta mensual de disponibilidad. Ambas métricas se miden por separado y deberán validarse conjuntamente; el RTO no garantiza por sí solo el 99,5 %.

## 6. Clasificación de incidentes



| Prioridad | Descripción | Ejemplo |

|---|---|---|

| Crítica | Indisponibilidad total o afectación general que impide el funcionamiento principal | Sistema completamente inaccesible |

| Alta | Afectación importante de una funcionalidad principal sin alternativa viable | Funcionalidad operativa principal bloqueada |

| Media | Afectación parcial que permite continuar con alternativas | Error parcial en un módulo |

| Baja | Consulta, ajuste menor o inconveniente sin afectación significativa | Solicitud informativa |



La clasificación definitiva deberá acordarse entre las partes.



## 7. Compensaciones y acciones ante incumplimiento



Las siguientes compensaciones son propuestas académicas sujetas a revisión y negociación contractual. No se consideran obligaciones vigentes sin aprobación formal.



| Incumplimiento | Acción propuesta |

|---|---|

| Disponibilidad mensual inferior a 99,5 % y hasta 99,0 % | Informe de causa y plan de mejora; posible crédito del 2 % del valor mensual de soporte, sujeto a aprobación |

| Disponibilidad inferior a 99,0 % | Informe de causa, plan de mejora y posible crédito del 5 % del valor mensual de soporte, sujeto a aprobación |

| Incumplimiento de respuesta crítica | Revisión del incidente y plan de mejora; posible crédito del 1 % del valor mensual de soporte por evento, sujeto a negociación |

| Incumplimientos recurrentes | Revisión de causas, acciones correctivas y evaluación conjunta |



### Condiciones para las compensaciones



- Las compensaciones deberán calcularse sobre el valor mensual del servicio de soporte, si este existe y está contractualmente separado.

- Los créditos no deberán aplicarse automáticamente sin revisión de las condiciones contractuales.

- Se deberán documentar los incidentes, causas, ventanas de medición y exclusiones.

- Los porcentajes son propuestas académicas y deberán negociarse.

- Las compensaciones deberán establecer límites y condiciones de aplicación en un eventual contrato.



## 8. Procedimiento de seguimiento



1. Registrar los incidentes en el sistema de tickets.

2. Clasificar cada incidente según su prioridad.

3. Registrar fecha, hora, responsable y acciones ejecutadas.

4. Medir los tiempos de respuesta inicial.

5. Consolidar las métricas mensualmente.

6. Comparar resultados con las metas propuestas.

7. Documentar incumplimientos y causas.

8. Proponer acciones correctivas.

9. Presentar el informe de seguimiento a las partes.

10. Revisar y ajustar el ANS cuando se aprueben cambios de alcance.



## 9. Informe mensual de seguimiento



El informe deberá contener:



- Periodo evaluado.

- Disponibilidad mensual.

- Número de incidentes registrados.

- Incidentes por prioridad.

- Tiempo de respuesta inicial por prioridad.

- Incidentes que incumplieron las metas.

- Causas identificadas.

- Acciones correctivas.

- Recomendaciones de mejora.



## 10. Aprobación



| Parte | Nombre / responsable | Fecha | Estado |

|---|---|---|---|

| Equipo proponente SIGMAVITAL | Pendiente | Pendiente | Pendiente |

| Contraparte | Pendiente | Pendiente | Pendiente |



**Estado del documento:** Propuesta académica de ANS, pendiente de validación y aprobación formal.



---



**Elaborado por:** Equipo proponente SIGMAVITAL

**Versión:** 1.1

**Fecha:** 2 de diciembre de 2026
