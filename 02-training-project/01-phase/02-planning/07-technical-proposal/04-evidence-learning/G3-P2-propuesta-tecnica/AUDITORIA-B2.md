# Auditoría financiera y conciliación B2 - SIGMAVITAL

**Evidencia:** G3-P2 - Propuesta técnica
**Fecha de auditoría:** 2 de diciembre de 2026
**Horizonte presupuestal:** 36 meses
**Moneda:** COP
**Estado:** fórmulas y cifras conciliadas con el libro B2; cotizaciones formales y validación comercial pendientes.

## 1. Objetivo y alcance

Se verificó la coherencia de las hojas `Resumen`, `Parametros`, `Costos`, `Riesgos`, `Flujo36`, `Escenarios`, `Trazabilidad` y `B5_Ajustes`. Se contrastaron las fórmulas del libro con los valores almacenados en caché y se reconstruyeron los totales principales. Los valores son estimaciones académicas, no cotizaciones ni compromisos contractuales.

## 2. Supuestos de dimensionamiento

- Dos instancias cloud separadas: aplicación y base de datos.
- Cada instancia: 4 vCPU, 8 GiB RAM y 160 GiB SSD.
- Precio de referencia: USD 48 por instancia/mes; TRM académica: COP 4.000/USD; equivalente: COP 192.000 por instancia/mes.
- Almacenamiento externo: 3.000 GB de referencia para 30 copias completas de 100 GB.
- Almacenamiento externo de referencia: USD 0,015/GB-mes; equivalente: COP 60/GB-mes.
- Operación de respaldos: provisión interna de COP 70.000/mes.
- RPO objetivo: máximo 24 horas; RTO objetivo: máximo 4 horas.
- Variante B (120 usuarios, 30 concurrentes, dos sedes y tope anual de COP 70.000.000) continúa como supuesto del equipo, pendiente de confirmación oficial.

## 3. Costos base verificados a 36 meses

| Concepto | Cálculo | Valor COP |
|---|---|---:|
| Talento humano | Actividades únicas de Costos!J5:J14 | 8.640.000 |
| Servidor cloud de aplicación | 192.000 × 36 | 6.912.000 |
| Servidor cloud de base de datos | 192.000 × 36 | 6.912.000 |
| Almacenamiento externo de respaldos | 3.000 × 60 × 36 | 6.480.000 |
| Operación y recuperación de respaldos | 70.000 × 36 | 2.520.000 |
| Monitoreo | 150.000 × 36 | 5.400.000 |
| Soporte y mantenimiento | 500.000 × 36 | 18.000.000 |
| Dominio y DNS | 100.000 × 3 años | 300.000 |
| Capacitación adicional | Costo único | 300.000 |
| Licencias comerciales adicionales | Valor provisional | 0 |
| Hardware físico | Excluido; despliegue cloud | 0 |
| **Costos base** | **SUM(Costos!J5:J24)** | **55.464.000** |

**Corrección respecto del borrador anterior:** el cálculo de servidores se había consignado como COP 384.000 por instancia/mes. El libro B2 usa COP 192.000 por instancia/mes (USD 48 × TRM 4.000). La cifra anterior duplicaba el valor mensual de cada instancia y no coincidía con las fórmulas del libro. También se habían transcrito valores de respaldo y soporte que no correspondían al rango vigente de la hoja `Costos`.

## 4. Reserva, IVA y precio comercial base

| Concepto | Fórmula | Valor COP |
|---|---|---:|
| Costos base | `Resumen!B8` | 55.464.000 |
| Reserva de riesgos | `Riesgos!E12` | 1.900.000 |
| Subtotal antes de IVA | B8 + B9 | 57.364.000 |
| IVA supuesto (19 %) | B10 × 19 % | 10.899.160 |
| **Costo total estimado** | B10 + B11 | **68.263.160** |
| Margen sobre precio de venta | Parámetro B13 | 15 % |
| **Precio comercial base v1.0** | B12 / (1 − 15 %) | **80.309.600** |
| Utilidad estimada | Precio − costo total | 12.046.440 |

La fórmula del precio corresponde a margen sobre el precio de venta, no a recargo sobre el costo.

## 5. Conciliación del escenario B5 y precio ajustado v1.1

| Concepto | Valor COP |
|---|---:|
| Precio comercial base v1.0 | 80.309.600 |
| Reportes operativos (costo único) | 700.000 |
| Fortalecimiento de respaldos (costo único) | 500.000 |
| **Costos adicionales antes de IVA** | **1.200.000** |
| IVA incremental supuesto (19 %) | 228.000 |
| **Incremento del costo total** | **1.428.000** |
| **Costo total ajustado 36 meses** | **69.691.160** |
| Margen comercial estimado (15 % del precio de venta) | 12.298.440 |
| **Precio comercial ajustado v1.1** | **81.989.600** |
| Plazo base | 35 días hábiles |
| Días adicionales propuestos | 3 días hábiles |
| **Plazo ajustado v1.1** | **38 días hábiles** |

La fórmula de `B5_Ajustes!B8` recalcula el precio aplicando IVA al costo adicional y margen sobre el precio de venta. No suma directamente COP 1.200.000 al precio comercial.

Los cambios B5 se documentan como escenario académico. La confirmación escrita de una contraparte distinta del autor sigue pendiente y no debe presentarse como obtenida.

## 6. Primeros 12 meses y tope de referencia

| Concepto | Valor COP |
|---|---:|
| Costos base de los primeros 12 meses, antes de reserva e IVA | 24.448.000 |
| Reserva de riesgos | 1.900.000 |
| IVA supuesto (19 %) | 5.006.120 |
| **Costo primeros 12 meses base** | **31.354.120** |
| Incremento B5 con IVA | 1.428.000 |
| **Costo primeros 12 meses ajustado v1.1** | **32.782.120** |
| Tope anual supuesto de Variante B | 70.000.000 |
| Margen disponible frente al tope (base) | 38.645.880 |
| **Margen disponible frente al tope (ajustado)** | **37.217.880** |

La comparación se realiza entre el costo de los primeros 12 meses y el tope anual. No se compara el TCO de 36 meses con un límite de un año. El escenario B sigue pendiente de confirmación oficial.

## 7. Flujo de caja y trazabilidad

La hoja `Flujo36` distribuye los costos únicos y recurrentes en 36 meses. El dominio se registra en los meses 1, 13 y 25. La hoja `Trazabilidad` relaciona los componentes de arquitectura con rubros presupuestales o declara expresamente las exclusiones: hardware físico y licencias comerciales adicionales con valor provisional cero.

Se verificó que el flujo y el resumen usan las mismas partidas. La reconstrucción independiente coincide con los valores almacenados en el libro. La apertura y revisión visual en Excel fue confirmada por el aprendiz el 2 de diciembre de 2026; se recomienda conservar el libro guardado después del recálculo.

## 8. Reserva de riesgos

La reserva COP 1.900.000 corresponde a la suma de los valores esperados de siete riesgos: probabilidad × impacto. Representa aproximadamente 3,43 % del costo base. El porcentaje queda por debajo del rango referencial 5 %–15 % indicado en la rúbrica; se conserva la suma EV, porque la contingencia debe derivarse de los riesgos identificados y no aumentarse artificialmente para alcanzar un porcentaje. La diferencia queda expresamente explicada.

## 9. Limitaciones y pendientes

- Los precios cloud y de almacenamiento son referencias públicas, no cotizaciones formales.
- La TRM COP 4.000/USD es una hipótesis académica.
- El IVA del 19 % es un supuesto general; su aplicación debe validarse por rubro.
- El costo mensual de operación de respaldos es una provisión interna.
- Licencias comerciales adicionales se mantienen en cero provisional hasta confirmar versiones y obligaciones.
- La Variante B requiere confirmación oficial del instructor.
- Capacidad, disponibilidad, RPO y RTO no se consideran demostrados hasta ejecutar pruebas de carga y restauración.
- El escenario B5 necesita confirmación escrita de una contraparte académica distinta del autor para cumplir el criterio de validación.

## 10. Conclusión

El libro B2 y la estimación A6 quedan conciliados en COP 55.464.000 de costo base, COP 1.900.000 de reserva, COP 57.364.000 antes de IVA, COP 68.263.160 de costo total y COP 80.309.600 de precio comercial base. El escenario académico B5 eleva el costo total a COP 69.691.160, el precio comercial a COP 81.989.600 y el plazo a 38 días hábiles.

La auditoría corrige el borrador anterior que duplicaba el costo mensual de las instancias cloud y arrastraba valores comerciales incompatibles con el libro. La validación de mercado, la confirmación de variante y la confirmación escrita de la contraparte continúan pendientes.
