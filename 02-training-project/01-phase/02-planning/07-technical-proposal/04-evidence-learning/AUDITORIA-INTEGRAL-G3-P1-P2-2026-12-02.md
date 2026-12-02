# Auditoría integral y registro de correcciones - G3-P1 + G3-P2

**Proyecto:** SIGMAVITAL
**Ficha:** 3413974 – ADSO
**Fecha:** 2 de diciembre de 2026
**Base de revisión:** ZIP `ADSO-3413974-main (12).zip`, guía de aprendizaje G3, rúbrica G3 y evidencias G3-P1/G3-P2 incluidas en el paquete.

## 1. Resultado ejecutivo

Se realizó una corrección documental y matemática de G3-P1 y G3-P2. Se armonizaron especificaciones, arquitectura, respaldos, presupuesto, ANS, propuesta técnica y presentación. Los archivos corregidos conservan las rutas del repositorio.

**Resultado:** las evidencias quedan documentalmente más consistentes y con una propuesta base alineada. No se declara que el proyecto esté validado en producción ni que exista aprobación real de una contraparte.

## 2. Correcciones realizadas en G3-P1

| Archivo | Corrección |
|---|---|
| A1 - Ficha técnica | Se amplió a 15 campos con valor, unidad y método de verificación. Se corrigió RTO a 4 horas y se explicó su relación con disponibilidad 99,5 %. |
| A2 - Fichas de software/hardware | Se reestructuraron cuatro fichas con formato común y características medibles, valor, unidad y método de verificación. Se especificaron dos instancias cloud separadas. |
| A3 - Referencias legales y técnicas | Se completó registro de fuentes, enlaces y fecha de consulta; se añadió referencia a Ley 1915 de 2018 como modificación de derechos de autor. |
| A4 - Inventario/licencias | Se completaron seis componentes y seis dependencias, con modelo de cobro, cantidades, costos y obligaciones. Se propone licencia propietaria, pendiente de ratificación escrita de los autores. |
| A5 - Capacidad/servicio | Se armonizaron 30 copias consecutivas, capacidad conservadora de 3.000 GB, RPO ≤24 h y RTO ≤4 h. Se documentó que el 99,5 % mensual permite unas 3,6 horas de indisponibilidad en 30 días. |
| A6 - Estimación económica | Se actualizaron fórmulas, infraestructura, respaldos, siete riesgos y método bottom-up; se armonizó con B2. |

## 3. Correcciones realizadas en G3-P2

| Archivo | Corrección |
|---|---|
| B1 - Comparativo de proveedores | Se normalizó la comparación a dos instancias cloud y 3 TB de respaldo, se completaron TCO a 36 meses en COP, matrices ponderadas y fuentes/fechas. |
| B2 - Presupuesto | Se reconstruyeron partidas y flujo de caja a 36 meses; se añadió columna de nodo/componente del diagrama, cálculo de primeros 12 meses y escenario ajustado B5. |
| B3 - Propuesta técnica v1.0 | Se condensó en 12 secciones, con EDT/cronograma/CPM, arquitectura, costos, riesgos y soporte. Se exportó a PDF de 6 páginas. |
| B4 - Presentación | Se actualizó el precio, la arquitectura de dos instancias y los compromisos RTO/RPO. Se conserva presentación de 10 diapositivas y se actualizó el generador. |
| B5 - Acta de validación | Se actualizaron cifras. El documento sigue identificado como simulación académica; no se inventó contraparte ni aprobación real. |
| B6 - Checklist/TOR/ANS | Se limpiaron errores de formato y se incorporaron RTO ≤4 h, RPO ≤24 h, 30 copias y aclaración de ventanas de respuesta. |
| B7 - Propuesta ajustada v1.1 | Se corrigieron versión/fecha, se redujo a 12 secciones, se incluyeron cambios B5 y se exportó a PDF de 7 páginas. |
| README y auditoría B2 | Se actualizaron estados, trazabilidad, pendientes y cálculos. |

## 4. Decisiones técnicas armonizadas

| Parámetro | Valor vigente en la propuesta |
|---|---|
| Arquitectura | Monolito modular de cuatro capas |
| Servidor de aplicación | 1 instancia cloud, 4 vCPU, 8 GiB RAM, 160 GiB SSD |
| Servidor de base de datos | 1 instancia cloud separada, 4 vCPU, 8 GiB RAM, 160 GiB SSD |
| Usuarios / concurrencia | 120 / 30, supuesto Variante B |
| Sedes | 2, supuesto Variante B |
| Disponibilidad | 99,5 % mensual, objetivo |
| Respaldos | Automáticos diarios, 30 copias consecutivas en ubicación externa |
| Capacidad conservadora de respaldo | 3.000 GB (30 × 100 GB); consumo real a medir si se usan incrementales/deduplicación |
| RPO | Máximo 24 horas |
| RTO | Máximo 4 horas |
| Prueba de restauración | Trimestral propuesta; pendiente de ejecución |

DigitalOcean Basic queda como candidato de menor costo para los dos nodos, pero usa CPU compartida. La suficiencia para producción debe demostrarse mediante pruebas de carga. AWS Lightsail y Vultr quedan como alternativas comparadas; ningún proveedor está contratado.

## 5. Conciliación económica verificada

Todos los valores se expresan en COP. La TRM de COP 4.000/USD y el IVA del 19 % son supuestos del ejercicio, sujetos a validación.

| Concepto | G3-P1 A6 / G3-P2 B2 base | Escenario ajustado B5 v1.1 |
|---|---:|---:|
| Costo base 36 meses | 55.464.000 | 56.664.000 |
| Reserva de riesgos (7 riesgos) | 1.900.000 | 1.900.000 |
| Subtotal antes de IVA | 57.364.000 | 58.564.000 |
| IVA estimado (19 %) | 10.899.160 | 11.127.160 |
| **Costo total 36 meses** | **68.263.160** | **69.691.160** |
| Margen estimado sobre precio de venta (15 %) | 12.046.440 | 12.298.440 |
| **Precio comercial** | **80.309.600** | **81.989.600** |

El escenario B5 incorpora COP 1.200.000 de costos adicionales antes de IVA: reportes operativos por COP 700.000 y fortalecimiento del procedimiento de respaldo por COP 500.000. El IVA incremental estimado es COP 228.000, para un costo adicional total de COP 1.428.000. El incremento del precio comercial es COP 1.680.000 para conservar el margen del 15 % sobre el precio de venta.

Costo de los primeros 12 meses:
- Línea base A6/B2: COP 31.354.120 (reserva e IVA incluidos).
- Escenario B5 v1.1: COP 32.782.120 (incluye COP 1.200.000 de costos adicionales antes de IVA y COP 228.000 de IVA incremental).

El costo del primer año se compara con el tope anual de COP 70.000.000 de la Variante B. El TCO de 36 meses no se compara con un tope de un año.

## 6. Control de extensión y estructura

- B3 v1.0: 12 secciones; PDF exportado de 6 páginas.
- B7 v1.1: 12 secciones; PDF exportado de 7 páginas.
- B4: 10 diapositivas.
- B6 ANS: 7 métricas documentadas.
- A4: 6 componentes y 6 dependencias inventariadas.

## 7. Pendientes que requieren intervención o evidencia externa

1. **Variante B:** confirmar oficialmente con el instructor. Mientras no exista confirmación, los 120 usuarios, 30 concurrentes, dos sedes y tope de COP 70 millones son supuestos de planificación.
2. **B5:** conseguir validación y confirmación escrita de una contraparte real distinta del autor. La simulación académica actual no satisface por sí sola este requisito.
3. **Cotizaciones:** obtener cotizaciones formales de infraestructura y almacenamiento; validar región, transferencia, impuestos, SLA y soporte.
4. **Licencia SIGMAVITAL:** ratificar por escrito la propuesta propietaria con todos los autores y verificar titularidad antes de publicar LICENSE o conceder derechos.
5. **Pruebas técnicas:** ejecutar prueba de carga con 30 usuarios concurrentes, medición p95, prueba de seguridad y restauración cronometrada que demuestre RPO/RTO.
6. **ANS:** aprobar formalmente disponibilidad, tiempos de respuesta, RTO, RPO, exclusiones y compensaciones.
7. **Git:** el ZIP no incluye la carpeta `.git`; por tanto, no se pudo auditar el historial completo ni verificar tres commits por producto distribuidos en dos días. Debe comprobarse en el repositorio local.

## 8. Advertencias

- Los costos y precios son estimaciones de referencia, no cotizaciones ni contratos.
- La fórmula de IVA al 19 % se usa como supuesto académico; su aplicabilidad debe validarse por rubro.
- Los objetivos de disponibilidad, rendimiento, RTO y RPO no están demostrados hasta ejecutar pruebas.
- La licencia de software propio está propuesta, no ratificada.
- La aprobación del instructor y la calificación final no se pueden inferir de esta auditoría.

**Conclusión:** se corrigieron los principales conflictos documentales y matemáticos entre G3-P1 y G3-P2. La entrega está más consistente, pero no debe marcarse como completamente validada hasta resolver los pendientes externos indicados.
