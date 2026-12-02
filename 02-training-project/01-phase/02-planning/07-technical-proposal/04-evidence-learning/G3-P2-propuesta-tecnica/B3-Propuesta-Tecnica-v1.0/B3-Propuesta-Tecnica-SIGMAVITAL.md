# PROPUESTA TÉCNICA Y COMERCIAL – SIGMAVITAL

**Producto:** G3-P2 · B3 – Propuesta técnica v1.0
**Fecha:** 1 de diciembre de 2026
**Variante de planificación:** B (supuesto del equipo, pendiente de confirmación oficial)
**Moneda:** pesos colombianos (COP)
**Estado:** propuesta académica preliminar, no constituye cotización ni contrato vinculante.

## 1. Resumen ejecutivo

SIGMAVITAL es una solución web para centralizar la gestión de ambulancias, usuarios, servicios, recursos y trazabilidad operativa. Se propone una aplicación con frontend React, backend Laravel/PHP y base de datos MySQL, organizada como monolito modular y desplegada en dos instancias cloud separadas: aplicación y base de datos. La solución incorpora control de acceso por roles, comunicación HTTPS, registro de eventos, respaldos externos y procedimientos de recuperación.

La referencia de dimensionamiento es el escenario B: 120 usuarios registrados, 30 concurrentes y dos sedes. El horizonte económico es de 36 meses. El costo total estimado, incluidos reserva e IVA supuesto, es COP $68.263.160; el precio comercial de referencia con margen del 15 % sobre el precio de venta es COP $80.309.600. El cronograma inicial se estima en 35 días hábiles. Los valores son estimaciones académicas y requieren confirmación de variante, cotizaciones y aprobación de las partes.

## 2. Comprensión de la necesidad

La operación de ambulancias requiere información centralizada, consulta oportuna de servicios y recursos, control de usuarios y registro de actividades. La dispersión de datos dificulta la trazabilidad, la coordinación y la generación de reportes.

**Objetivo:** proponer una plataforma web que permita administrar la información operativa de SIGMAVITAL con acceso por roles, persistencia centralizada y controles básicos de seguridad y continuidad.

**Beneficios esperados:** mayor trazabilidad de operaciones; consulta centralizada; reducción de registros duplicados; disponibilidad de información para seguimiento; y generación de reportes para apoyar decisiones. Estos beneficios son objetivos del proyecto, no resultados medidos.

## 3. Alcance de la propuesta

**Incluye:** autenticación y autorización por roles; gestión de usuarios; registro y consulta de ambulancias y servicios; administración de información operativa; reportes básicos; persistencia MySQL; interfaz web adaptable; documentación técnica; despliegue y capacitación inicial.

**Excluye:** aplicación móvil nativa independiente; plataforma avanzada de observabilidad; compra de hardware físico; integraciones con terceros no aprobadas; migración masiva de datos sin inventario; y funcionalidades que no estén en los requerimientos aceptados.

**Supuestos y restricciones:** escenario B (120 usuarios, 30 concurrentes, dos sedes) como hipótesis; infraestructura cloud; conectividad estable; tarifas convertidas con TRM académica de COP $4.000/USD; IVA del 19 % como supuesto sujeto a revisión tributaria; disponibilidad 99,5 % como objetivo, no garantía. La variante y el alcance deben confirmarse antes de contratar.

## 4. Solución y arquitectura

Se propone un monolito modular de cuatro capas: presentación, aplicación, dominio e infraestructura. React presenta las vistas; Laravel expone servicios y API REST; el dominio concentra reglas de negocio; e infraestructura implementa persistencia MySQL, correo, archivos, registros y respaldos.

**Despliegue:** (1) navegador del usuario; (2) servidor cloud de aplicación con Nginx, frontend y backend; (3) instancia cloud separada para MySQL 8 en red privada; (4) almacenamiento externo para copias. El tráfico web utiliza HTTPS/TLS; la conexión a MySQL no se expone a Internet. Los diagramas editables y SVG se entregan en `Diagrama-Despliegue-SIGMAVITAL.drawio` y `.svg`.

![Diagrama de despliegue SIGMAVITAL](Diagrama-Despliegue-SIGMAVITAL.svg)

**Controles propuestos:** roles y permisos; contraseñas con hash seguro; validación de entradas y consultas parametrizadas; protección frente a XSS/CSRF según el flujo; secretos fuera del código; registro de eventos; restricción de acceso a la base de datos; respaldos externos y pruebas de restauración. La configuración final debe probarse.

## 5. Especificaciones técnicas

| Elemento | Especificación de referencia | Verificación propuesta |
|---|---|---|
| Frontend | React 18 | Revisión de versión y pruebas funcionales |
| Backend | PHP 8.3 / Laravel 11 | Composer y pruebas de API |
| Base de datos | MySQL 8 / InnoDB | Versión, conexión y pruebas CRUD |
| Arquitectura | Monolito modular, cuatro capas | Revisión de estructura y dependencias |
| Aplicación cloud | 4 vCPU, 8 GiB RAM, 160 GiB SSD | Panel del proveedor y métricas |
| Base de datos cloud | 4 vCPU, 8 GiB RAM, 160 GiB SSD | Panel del proveedor y métricas |
| Concurrencia | 30 usuarios simultáneos | Prueba de carga controlada |
| Rendimiento | 95 % de operaciones comunes ≤ 3 s | Medición p95 en ambiente definido |
| Disponibilidad | Objetivo mensual 99,5 % | Monitoreo y cálculo mensual |
| RPO / RTO | Objetivos ≤ 24 h / ≤ 4 h | Prueba documentada de restauración |
| Respaldo | 30 copias completas de referencia, 100 GB cada una | Inventario y prueba de recuperación |
| Comunicación | HTTPS/TLS; MySQL en red privada | Escaneo de configuración y puertos |

Los parámetros se derivan de A2 y A5. Son objetivos de diseño, no resultados demostrados. El almacenamiento provisionado de 160 GB debe mantenerse coherente en A2, A5 y B2. El respaldo externo de 3.000 GB es una estimación conservadora (30 × 100 GB), pendiente de medición y cotización.

## 6. Metodología y cronograma

Se propone ejecución incremental: levantamiento, diseño, construcción, integración, pruebas, despliegue y aceptación. Las duraciones son días hábiles consecutivos estimados; no incluyen festivos ni esperas de aprobación.

| ID | Actividad | Duración | Predecesoras | ES | EF | LS | LF | Holgura |
|---|---|---:|---|---:|---:|---:|---:|---:|
| T01 | Validación de requerimientos | 3 | — | 0 | 3 | 0 | 3 | 0 |
| T02 | Planificación detallada | 2 | T01 | 3 | 5 | 3 | 5 | 0 |
| T03 | Diseño de interfaz y prototipo | 4 | T01 | 3 | 7 | 7 | 11 | 4 |
| T04 | Arquitectura y ambiente | 4 | T02 | 5 | 9 | 5 | 9 | 0 |
| T05 | Diseño de base de datos | 3 | T02 | 5 | 8 | 6 | 9 | 1 |
| T06 | Desarrollo frontend | 5 | T03,T04 | 9 | 14 | 11 | 16 | 2 |
| T07 | Desarrollo backend/API | 7 | T04,T05 | 9 | 16 | 9 | 16 | 0 |
| T08 | Integración frontend-backend | 4 | T06,T07 | 16 | 20 | 16 | 20 | 0 |
| T09 | Pruebas de seguridad | 3 | T08 | 20 | 23 | 20 | 23 | 0 |
| T10 | Pruebas funcionales | 4 | T08 | 20 | 24 | 21 | 25 | 1 |
| T11 | Pruebas de rendimiento | 2 | T09 | 23 | 25 | 23 | 25 | 0 |
| T12 | Correcciones y ajustes | 4 | T10,T11 | 25 | 29 | 25 | 29 | 0 |
| T13 | Preparación de despliegue | 2 | T12 | 29 | 31 | 29 | 31 | 0 |
| T14 | Documentación y capacitación | 3 | T13 | 31 | 34 | 31 | 34 | 0 |
| T15 | Aceptación final | 1 | T13,T14 | 34 | 35 | 34 | 35 | 0 |

**Ruta crítica calculada:** T01 → T02 → T04 → T07 → T08 → T09 → T11 → T12 → T13 → T14 → T15 = 35 días hábiles. Holgura cero en actividades críticas. T03, T05, T06 y T10 tienen holguras de 4, 1, 2 y 1 días. Se actualizará la línea base si cambian alcance o dependencias.

## 7. Equipo y responsabilidades

| Rol | Responsabilidades principales |
|---|---|
| Líder de proyecto | Coordinación, cronograma, acuerdos, riesgos y revisión de entregables |
| Analista | Requerimientos, documentación y trazabilidad |
| Desarrollo e integración | Backend, API, integración y persistencia |
| Diseño técnico y QA | Arquitectura, pruebas, seguridad y revisión técnica |

La asignación es una propuesta de organización; las responsabilidades definitivas se acuerdan con el equipo. La aceptación de entregables debe quedar registrada.

## 8. Costos y condiciones económicas

Presupuesto B2 conciliado a 36 meses:

| Rubro | Valor COP |
|---|---:|
| Talento humano (único) | $8.640.000 |
| Servidor cloud de aplicación (36 meses) | $6.912.000 |
| Servidor cloud de base de datos (36 meses) | $6.912.000 |
| Almacenamiento externo de respaldos (36 meses) | $6.480.000 |
| Operación y recuperación de respaldos (36 meses) | $2.520.000 |
| Monitoreo (36 meses) | $5.400.000 |
| Soporte y mantenimiento (36 meses) | $18.000.000 |
| Dominio y DNS (3 años) | $300.000 |
| Capacitación adicional | $300.000 |
| **Costo base** | **$55.464.000** |
| Reserva de riesgos (suma de valores esperados) | $1.900.000 |
| Subtotal antes de IVA | $57.364.000 |
| IVA supuesto (19 %) | $10.899.160 |
| **Costo total estimado** | **$68.263.160** |
| Margen estimado (15 % del precio de venta) | $12.046.440 |
| **Precio comercial de referencia** | **$80.309.600** |

El flujo de caja B2 distribuye costos únicos y recurrentes a 36 meses. El costo estimado de los primeros 12 meses, con reserva e IVA, es COP $31.354.120; frente al tope supuesto de COP $70.000.000, queda un margen de COP $38.645.880. El tope de Variante B no está confirmado oficialmente.

La contingencia de COP $1.900.000 es la suma de los valores esperados de siete riesgos; equivale aproximadamente al 3,43 % del costo base. Se conserva el cálculo basado en riesgos y se explica que queda por debajo del rango referencial de 5 %–15 %, sin forzar un porcentaje arbitrario. Los precios cloud, TRM e IVA son supuestos sujetos a cotización y revisión.

## 9. Riesgos

| ID | Riesgo | Prob. | Impacto COP | Valor esperado COP | Respuesta |
|---|---|---:|---:|---:|---|
| R01 | Indisponibilidad cloud | 20 % | $1.000.000 | $200.000 | Mitigar con monitoreo y recuperación |
| R02 | Pérdida o corrupción de datos | 10 % | $2.000.000 | $200.000 | Respaldos y restauración probada |
| R03 | Vulnerabilidad o acceso no autorizado | 20 % | $1.500.000 | $300.000 | Controles y pruebas de seguridad |
| R04 | Retraso en ruta crítica | 30 % | $1.500.000 | $450.000 | Seguimiento de dependencias |
| R05 | Cambio de alcance | 30 % | $1.000.000 | $300.000 | Control formal de cambios |
| R06 | Falla de integración | 25 % | $1.000.000 | $250.000 | Pruebas de interfaces |
| R07 | Aumento de tarifas | 20 % | $1.000.000 | $200.000 | Revisar proveedores y consumo |
| **Total reserva** | | | | **$1.900.000** | |

Los riesgos se revisarán durante el proyecto. El valor esperado es una exposición estimada, no un gasto garantizado.

## 10. Garantías y soporte

Se propone garantía técnica de 90 días calendario desde la aceptación formal, limitada a defectos reproducibles atribuibles a componentes incluidos en el alcance. No cubre nuevas funcionalidades, cambios de alcance ni fallas de terceros.

| Prioridad | Ejemplo | Respuesta inicial objetivo |
|---|---|---|
| Crítica | Servicio general indisponible | ≤ 4 horas hábiles |
| Alta | Función principal afectada | ≤ 8 horas hábiles |
| Media | Afectación parcial con alternativa | ≤ 1 día hábil |
| Baja | Consulta o solicitud menor | ≤ 2 días hábiles |

Los tiempos son objetivos propuestos, no garantías de solución. Se requiere canal de registro, responsable, prioridad, seguimiento y cierre. El ANS B6 debe formalizar las métricas y compensaciones antes de contratar.

## 11. Condiciones comerciales y propiedad intelectual

La contratación se propone por alcance y entregables. El precio de referencia es COP $80.309.600, sujeto a cotizaciones, impuestos y aprobación. Se propone pago por hitos: 20 % planificación, 20 % diseño, 30 % desarrollo e integración, 20 % pruebas y aceptación, 10 % entrega y capacitación.

Los derechos morales se respetan conforme a la ley. La titularidad o cesión de derechos patrimoniales de los entregables se definirá por escrito. Los componentes de terceros conservan sus licencias y obligaciones. La información se tratará con confidencialidad, acceso por roles y controles de seguridad. Todo cambio de alcance requiere análisis de costo, plazo y aprobación documentada.

## 12. Vigencia y anexos

La oferta se propone con vigencia de 30 días calendario desde su presentación. La ejecución depende de confirmar variante, alcance, disponibilidad de recursos, cotizaciones, cronograma y condiciones contractuales. Los objetivos de rendimiento, disponibilidad, RPO y RTO requieren pruebas y no son garantías demostradas.

**Anexos y referencias:** A1–A6 (especificaciones técnicas); B1 (comparativo de proveedores); B2 (presupuesto detallado); diagrama editable y SVG de despliegue; B6 (checklist contractual, matriz TOR y ANS). La aprobación debe registrarse por escrito antes de iniciar la ejecución.

**Declaración:** documento académico de planificación. Los precios no son cotizaciones ni compromisos contractuales. La variante B es un supuesto pendiente de confirmación oficial.
