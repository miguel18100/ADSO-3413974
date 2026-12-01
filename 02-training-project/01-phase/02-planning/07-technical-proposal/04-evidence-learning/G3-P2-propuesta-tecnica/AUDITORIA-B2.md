# Auditoría financiera y conciliación B2 - SIGMAVITAL

**Evidencia:** G3-P2 - Propuesta técnica
**Fecha de auditoría:** 1 de diciembre de 2026
**Horizonte presupuestal:** 36 meses
**Moneda:** COP

## 1. Objetivo

Verificar la consistencia de las partidas presupuestales, la estimación de costos y la proyección del flujo de caja a 36 meses para la propuesta técnica SIGMAVITAL.

## 2. Costos base verificados

| Concepto | Valor COP |
|---|---:|
| Talento humano | 8.640.000 |
| Infraestructura cloud | 6.912.000 |
| Almacenamiento backup | 216.000 |
| Monitoreo | 5.400.000 |
| Soporte y mantenimiento | 18.000.000 |
| Dominio y DNS (36 meses) | 300.000 |
| Capacitación | 300.000 |
| Licencias adicionales | 0 |
| Hardware adicional | 0 |
| **Costos base** | **39.768.000** |

## 3. Reserva, impuestos y estimación comercial

| Concepto | Valor COP |
|---|---:|
| Costos base | 39.768.000 |
| Reserva de riesgos (EV) | 1.900.000 |
| Subtotal | 41.668.000 |
| IVA (19%) | 7.916.920 |
| **Total estimado de costos** | **49.584.920** |
| Margen comercial aplicado | 15% |
| **Precio de venta estimado** | **58.335.200** |
| **Utilidad estimada** | **8.750.280** |

## 4. Conciliación del flujo de caja

Se realizó una reconstrucción independiente de los costos correspondientes a los 36 meses, considerando:

- Talento humano registrado en el primer periodo.
- Infraestructura cloud recurrente.
- Backup calculado a partir de cantidad y costo unitario.
- Monitoreo y soporte recurrentes.
- Dominio y DNS con pagos anuales en los meses 1, 13 y 25.
- Capacitación registrada como costo único.
- Licencias y hardware adicionales con valor provisional de cero.

Durante la auditoría se identificó una inconsistencia en la columna de backup del flujo mensual, que registraba únicamente el costo unitario sin multiplicarlo por la cantidad de almacenamiento.

Se corrigió la fórmula de backup en la hoja `Flujo36`, filas 5 a 40, para calcular:

`=Costos!F16*Costos!G16`

## 5. Resultado de conciliación

| Concepto | Valor COP |
|---|---:|
| Flujo reconstruido | 39.768.000 |
| Costos base reconstruidos | 39.768.000 |
| Diferencia | 0 |
| Resultado | CONCILIADO |

## 6. Validaciones realizadas

- Revisión de partidas y cantidades de costos.
- Revisión de costos recurrentes y únicos.
- Verificación de periodicidad del dominio.
- Corrección de la fórmula de backup en el flujo mensual.
- Reconstrucción matemática independiente del flujo de 36 meses.
- Comparación entre flujo reconstruido y costos base.
- Verificación de fórmulas de total y acumulado en la hoja `Flujo36`.

## 7. Limitaciones

La validación se realizó mediante reconstrucción matemática independiente y revisión de fórmulas usando Python y openpyxl.

No se contó con LibreOffice disponible en el entorno para ejecutar el recálculo automático de las fórmulas. Por tanto, se recomienda abrir el archivo en Microsoft Excel y guardar el libro para actualizar los valores calculados.

Los valores presupuestales, precios, servicios, reservas y estimaciones comerciales son preliminares y deben validarse con proveedores y contraparte antes de considerarse definitivos.

## 8. Conclusión

La conciliación matemática del presupuesto B2 y del flujo de caja proyectado a 36 meses presenta una diferencia de cero pesos colombianos después de la corrección de la fórmula de backup.

La evidencia queda técnicamente conciliada a nivel de estructura, fórmulas revisadas y reconstrucción matemática, pendiente de recálculo visual en Excel y validación comercial de los supuestos.
