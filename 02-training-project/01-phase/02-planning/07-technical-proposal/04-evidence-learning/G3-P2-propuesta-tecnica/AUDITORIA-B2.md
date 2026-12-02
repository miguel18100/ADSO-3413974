# Auditoría financiera y conciliación B2 - SIGMAVITAL

**Evidencia:** G3-P2 - Propuesta técnica
**Fecha de auditoría:** 2 de diciembre de 2026
**Horizonte presupuestal:** 36 meses
**Moneda:** COP
**Estado:** Conciliación matemática de fórmulas y supuestos; cotizaciones y recálculo visual en Excel pendientes.

## 1. Objetivo

Verificar la consistencia entre A6 y B2, las partidas presupuestales, el cálculo de la contingencia, el IVA, el margen y la proyección de flujo de caja a 36 meses.

## 2. Decisiones de dimensionamiento usadas

- Dos instancias cloud separadas: servidor de aplicación y servidor de base de datos.
- Cada instancia se dimensiona preliminarmente con 4 vCPU, 8 GiB RAM y 160 GiB SSD.
- Referencia DigitalOcean: USD 48 por instancia/mes; dos instancias: USD 96/mes.
- Almacenamiento externo: 3.000 GB de referencia para 30 copias completas de 100 GB.
- Cloudflare R2: USD 0,015/GB-mes, equivalente a COP 60/GB-mes con TRM 4.000.
- Provisión operativa de respaldos: COP 70.000/mes.
- RTO objetivo: máximo 4 horas; RPO máximo 24 horas; 30 copias consecutivas.
- Variante B (120 usuarios, 30 concurrentes, 2 sedes y tope anual de COP 70.000.000) continúa como supuesto del equipo, pendiente de confirmación oficial.

## 3. Costos base verificados a 36 meses

| Concepto | Fórmula | Valor COP |
|---|---|---:|
| Talento humano | Horas × tarifa por perfil | 8.640.000 |
| Servidor de aplicación | 384.000 × 36 | 13.824.000 |
| Servidor de base de datos | 384.000 × 36 | 13.824.000 |
| Almacenamiento externo | 3.000 GB × 60 × 36 | 6.480.000 |
| Operación de respaldos | 70.000 × 36 | 2.520.000 |
| Monitoreo | 150.000 × 36 | 5.400.000 |
| Soporte y mantenimiento | 500.000 × 36 | 18.000.000 |
| Dominio y DNS | 100.000 × 3 años | 300.000 |
| Capacitación | Costo único | 300.000 |
| Licencias comerciales adicionales | Supuesto provisional | 0 |
| Hardware físico | No incluido; se utiliza cloud | 0 |
| **Costos base** |  | **69.288.000** |

## 4. Reserva, impuestos y precio comercial base

| Concepto | Valor COP |
|---|---:|
| Costos base | 69.288.000 |
| Reserva de riesgos (suma EV de siete riesgos) | 1.900.000 |
| Subtotal antes de IVA | 71.188.000 |
| IVA estimado (19 %) | 13.525.720 |
| **Costo total estimado 36 meses** | **84.713.720** |
| Margen sobre precio de venta | 15 % |
| **Precio comercial base v1.0** | **99.663.200** |
| Utilidad estimada | 14.949.480 |

Fórmula de precio con margen sobre el precio de venta: `costo total / (1 - 0,15)`.

## 5. Escenario de ajustes B5

Los ajustes B5 son un escenario académico y siguen pendientes de confirmación escrita por una contraparte real.

| Concepto | Valor COP |
|---|---:|
| Reportes operativos (costo único propuesto) | 700.000 |
| Fortalecimiento de respaldos (costo único propuesto) | 500.000 |
| Costos adicionales antes de IVA | 1.200.000 |
| IVA sobre adicionales (19 %) | 228.000 |
| Incremento del costo total | 1.428.000 |
| Costo total ajustado 36 meses | 86.141.720 |
| **Precio comercial ajustado v1.1** | **101.343.200** |

El precio ajustado se recalcula aplicando IVA y margen del 15 % sobre el precio de venta. No se suma el costo de COP 1.200.000 directamente al precio comercial.

## 6. Costo de los primeros 12 meses y tope de variante

| Concepto | Valor COP |
|---|---:|
| Costos base de los primeros 12 meses | 29.056.000 |
| Reserva de riesgos | 1.900.000 |
| Subtotal antes de IVA | 30.956.000 |
| IVA estimado (19 %) | 5.881.640 |
| **Total primeros 12 meses base** | **36.837.640** |
| Costos B5 propuestos + IVA | 1.428.000 |
| **Total primeros 12 meses ajustado v1.1** | **38.265.640** |
| Tope anual de referencia Variante B | 70.000.000 |
| Diferencia base frente al tope | -33.162.360 |
| **Diferencia ajustada v1.1 frente al tope** | **-31.734.360** |

La comparación se realiza entre el costo de los primeros 12 meses y el tope anual. El TCO de 36 meses no se compara con el tope de un año. La Variante B no está confirmada oficialmente.

## 7. Conciliación del flujo de caja

El flujo de caja `Flujo36` distribuye:
- Talento humano y capacitación como costos únicos en el mes 1.
- Servidor de aplicación y base de datos como costos mensuales.
- Almacenamiento externo y operación de respaldos como costos mensuales.
- Monitoreo y soporte como costos mensuales.
- Dominio y DNS en los meses 1, 13 y 25.
- Licencias comerciales y hardware físico como valores provisionales de cero.

La hoja conserva fórmulas para costo mensual, total del mes y acumulado. El libro está configurado para recalcular fórmulas al abrirse en Excel.

## 8. Riesgos y contingencia

La reserva de COP 1.900.000 corresponde a la suma de los valores esperados de siete riesgos compartidos con A6. Cada valor esperado se calcula como probabilidad × impacto. La reserva no se fuerza a un porcentaje arbitrario; se muestra su proporción sobre el subtotal y se explica si queda fuera del rango referencial del 5 % al 15 %.

## 9. Limitaciones

- Los precios de infraestructura y almacenamiento son referencias públicas, no cotizaciones formales.
- La TRM de COP 4.000/USD es la referencia del ejercicio, no una tasa de cambio garantizada.
- El IVA del 19 % es un supuesto general; su aplicación debe revisarse por rubro.
- El costo de operaciones/recuperación de respaldos de COP 70.000/mes es una provisión interna.
- Las licencias comerciales adicionales se dejan en cero provisionalmente hasta confirmar versiones y condiciones.
- No se ejecutó un recálculo visual en Microsoft Excel en este entorno; abrir y guardar el libro para validar los valores calculados.
- La capacidad, disponibilidad, RPO y RTO no se consideran demostrados hasta ejecutar pruebas.

## 10. Conclusión

A6 y B2 quedan armonizados documentalmente en arquitectura de dos instancias, 30 copias consecutivas, RTO máximo de 4 horas, RPO máximo de 24 horas, costos de 12 y 36 meses y reserva de riesgos de COP 1.900.000. La conciliación matemática se basa en las fórmulas y supuestos descritos. La validación comercial, la confirmación de Variante B y las pruebas técnicas siguen pendientes.
