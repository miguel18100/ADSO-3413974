# G3-P2 · Propuesta técnica · SIGMAVITAL

## 1. Identificación

| Campo | Valor |
|---|---|
| Producto | P2 - Propuesta técnica y validación |
| Usuario de GitHub | @miguel18100 |
| Ficha | 3413974 |
| Caso de estudio | SIGMAVITAL |
| Fecha de actualización | 2026-12-02 |
| Estado | Documentación revisada; B5 pendiente de validación real y cotizaciones pendientes |

## 2. Trabajo realizado

Se está construyendo la propuesta técnica y comercial de SIGMAVITAL, con análisis de proveedores, presupuesto detallado, flujo financiero y documentación de trazabilidad.

## 3. Entregables

### B1. Análisis comparativo de proveedores
- [x] Comparativo de proveedores de infraestructura.
- [x] Comparativo de alternativas de almacenamiento y respaldo.
- [x] Documento de análisis comparativo.

Archivo: `B1-Comparativo-Proveedores-SIGMAVITAL.md`

### B2. Presupuesto detallado
- [x] Presupuesto de costos de talento humano.
- [x] Estimación de infraestructura y servicios recurrentes.
- [x] Proyección de flujo de caja a 36 meses.
- [x] Inclusión de reserva de riesgos, IVA y margen.
- [x] Revisión matemática independiente.
- [x] Corrección de inconsistencia en fórmula de backup.
- [x] Conciliación matemática del flujo con diferencia de cero.
- [x] Recalcular y verificar visualmente en Excel (confirmado por el aprendiz el 2026-12-02).

Archivos:
- `B2-Presupuesto-Detallado-SIGMAVITAL.xlsx`
- `AUDITORIA-B2.md`

### B3. Propuesta técnica versión 1.0
- [x] Documento de propuesta técnica v1.0 en Markdown y PDF (8 páginas, dentro del rango de 6 a 12 exigido).
- [x] Diagramas de arquitectura y despliegue.
- [x] EDT, actividades, dependencias, cronograma y ruta crítica documentados.
- [x] Riesgos, recursos, costos y alcance documentados.

### B4. Presentación
- [x] Presentación técnica y comercial de 10 diapositivas.
- [x] Guion de exposición.
- [x] Estrategia de negociación con objeciones y respuestas.

### B5. Validación con contraparte
- [x] Acta de escenario académico simulado, con fecha 2026-12-01.
- [x] Cuatro sugerencias documentadas y clasificadas en escenario simulado.
- [ ] Confirmación escrita de una contraparte académica distinta del autor (compañero o instructor), pendiente; no se declara confirmación inexistente.

### B6. Requisitos contractuales
- [x] Checklist contractual.
- [x] Matriz TOR.
- [x] ANS propuesto con disponibilidad, tiempos de respuesta, RTO, RPO y retención.

### B7. Propuesta ajustada versión 1.1
- [x] Registro de cambios v1.1 y propuesta ajustada en Markdown y PDF (26 páginas; la rúbrica no fija extensión para B7).
- [x] Ajustes técnicos y comerciales documentados como escenario académico.
- [x] Presupuesto y propuesta conciliados; precios/cotizaciones pendientes de formalización.

## 4. Auditoría de B2

El presupuesto fue recalculado para reflejar dos instancias cloud separadas, 3.000 GB de respaldo de referencia (30 copias × 100 GB), operación de respaldos, monitoreo y soporte. Se actualizó el flujo de caja de 36 meses y la comparación del tope exclusivamente con el costo de los primeros 12 meses.

La hoja conserva fórmulas y fuerza el recálculo al abrirse en Excel. Los valores comerciales siguen siendo estimaciones y no cotizaciones.

La auditoría documenta los supuestos, las fórmulas revisadas y las limitaciones de la verificación. Los valores comerciales y las estimaciones deben validarse con proveedores y contraparte.

## 5. Fuentes y herramientas

| Herramienta | Uso | Verificación |
|---|---|---|
| Git y GitHub | Control de versiones y trazabilidad | Historial de commits |
| Python y openpyxl | Revisión matemática y fórmulas del presupuesto | Reconstrucción independiente |
| ChatGPT | Apoyo en revisión, organización, auditoría y documentación | Revisión y validación de resultados |

## 6. Historial de trabajo

| Fecha | Actividad |
|---|---|
| 2026-12-02 | Conciliación de arquitectura, respaldos, presupuesto B2 y flujo de caja. |
| 2026-12-02 | Actualización de B1, B3, B4, B6 y B7 con las cifras conciliadas. |
| 2026-12-01 | Actualización del README de seguimiento. |

## 7. Declaración de autoría

La documentación y los entregables de esta evidencia se desarrollan a partir del trabajo del proyecto SIGMAVITAL. Se emplearon herramientas de apoyo para revisión, organización, cálculos y documentación. Los resultados deben ser revisados y explicados por el autor durante la sustentación.

Se mantiene la trazabilidad del trabajo mediante Git y GitHub.


## 8. Pendientes que requieren evidencia externa

- Confirmar oficialmente con el instructor la variante asignada. La Variante B sigue siendo un supuesto del equipo.
- Obtener cotizaciones formales y validar región, impuestos, soporte y SLA.
- Conseguir confirmación escrita de la contraparte académica que participó en B5 (compañero o instructor, distinta del autor). La simulación académica es válida como metodología de aprendizaje, pero el criterio C5 exige contraparte identificable y confirmación escrita.
- Ejecutar pruebas de carga y restauración para demostrar los objetivos de capacidad, RPO y RTO.
- Ratificar por escrito la decisión de licencia propietaria propuesta en A4.
