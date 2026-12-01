# B1. Análisis comparativo de proveedores - SIGMAVITAL

## 1. Identificación

- Proyecto: SIGMAVITAL - Sistema Gestor de Ambulancias.
- Producto: G3-P2 - Propuesta técnica y validación.
- Evidencia: B1 - Análisis comparativo de proveedores.
- Estado: Documento de análisis en construcción.
- Fecha de consulta de precios: Pendiente de verificación individual.
- Moneda de presentación: COP.
- Moneda original de proveedores internacionales: USD.
- Horizonte de evaluación del costo total: 36 meses.
- IVA: Se evaluará su aplicación en el presupuesto B2, de acuerdo con las condiciones tributarias aplicables.

## 2. Objetivo

Comparar alternativas reales de proveedores para los componentes de infraestructura cloud y almacenamiento externo de respaldos de SIGMAVITAL, considerando las necesidades técnicas, económicas, operativas, de seguridad y escalabilidad definidas en G3-P1.

La comparación pretende seleccionar alternativas técnicamente adecuadas y económicamente razonables, documentando las ventajas, limitaciones, costos estimados y fuentes consultadas.

## 3. Alcance

Se analizarán dos categorías:

1. Infraestructura cloud para alojar los componentes de aplicación de SIGMAVITAL.
2. Almacenamiento externo de respaldos para proteger la información del sistema.

Las alternativas se evaluarán con especificaciones equivalentes, cantidades normalizadas y horizonte de 36 meses.

Los valores comerciales deberán identificarse como precio publicado, cotización o estimación. No se presentarán cotizaciones ficticias como ofertas reales.

## 4. Referencia técnica para la comparación

| Parámetro | Referencia inicial |
|---|---|
| Aplicación | SIGMAVITAL |
| Arquitectura | Monolito modular |
| Backend | PHP 8.3 / Laravel 11 |
| Frontend | React 18 / Vite |
| Base de datos | MySQL 8.0 o alternativa compatible |
| Contenedores | Docker / Docker Compose |
| Servidor web | Nginx |
| CPU | 4 vCPU como referencia inicial |
| RAM | 8 GB como referencia inicial |
| Almacenamiento | SSD |
| Seguridad | HTTPS, control de acceso y protección de datos |
| Respaldos | Copias periódicas y almacenamiento separado |
| Horizonte de evaluación | 36 meses |

Estos parámetros corresponden a una referencia técnica preliminar. La variante del escenario deberá confirmarse antes de formalizar la oferta.

## 5. Categoría 1 - Infraestructura cloud

### 5.1 Alternativas

| Código | Proveedor | Servicio | Fuente | Fecha de consulta | Estado |
|---|---|---|---|---|---|
| I1 | DigitalOcean | Droplet / infraestructura cloud | Pendiente de registrar | Pendiente | Por verificar |
| I2 | Amazon Web Services (AWS) | Lightsail / infraestructura cloud | Pendiente de registrar | Pendiente | Por verificar |
| I3 | Vultr | Cloud Compute | Pendiente de registrar | Pendiente | Por verificar |

### 5.2 Normalización técnica

Cada alternativa deberá compararse procurando mantener:

- CPU equivalente.
- Memoria RAM equivalente.
- Capacidad de almacenamiento SSD equivalente.
- Región geográfica comparable, cuando sea posible.
- Transferencia de datos y límites de tráfico.
- Precio mensual y condiciones de facturación.
- Costos adicionales por copias, snapshots, tráfico, IP y servicios.
- Disponibilidad de controles de seguridad y monitoreo.

Cuando no exista una configuración idéntica, se documentará la diferencia y se evitará presentar la comparación como totalmente equivalente.

### 5.3 Matriz ponderada

| Criterio | Peso | Justificación |
|---|---:|---|
| Costo total de propiedad | 25% | Evalúa el costo durante 36 meses y permite comparar alternativas económicas. |
| Adecuación técnica | 20% | Evalúa CPU, RAM, almacenamiento y recursos requeridos. |
| Escalabilidad | 15% | Evalúa la posibilidad de ampliar recursos ante el crecimiento. |
| Seguridad y controles | 15% | Evalúa controles de acceso, red, protección y opciones de seguridad. |
| Disponibilidad y continuidad | 15% | Evalúa opciones de disponibilidad, recuperación y continuidad del servicio. |
| Soporte y operación | 10% | Evalúa soporte, documentación y facilidad de administración. |
| **Total** | **100%** | |

### 5.4 Evaluación de alternativas

| Criterio | Peso | I1 DigitalOcean | I2 AWS Lightsail | I3 Vultr |
|---|---:|---:|---:|---:|
| Costo total de propiedad | 25% | Pendiente | Pendiente | Pendiente |
| Adecuación técnica | 20% | Pendiente | Pendiente | Pendiente |
| Escalabilidad | 15% | Pendiente | Pendiente | Pendiente |
| Seguridad y controles | 15% | Pendiente | Pendiente | Pendiente |
| Disponibilidad y continuidad | 15% | Pendiente | Pendiente | Pendiente |
| Soporte y operación | 10% | Pendiente | Pendiente | Pendiente |
| **Resultado ponderado** | **100%** | **Pendiente** | **Pendiente** | **Pendiente** |

Escala de evaluación propuesta: 1 a 5.

- 1: Muy deficiente.
- 2: Deficiente.
- 3: Adecuado.
- 4: Bueno.
- 5: Muy bueno.

El resultado se calculará utilizando la fórmula:

Puntuación ponderada = suma de (puntuación del criterio × peso del criterio).

La puntuación se normalizará a una escala de 100 puntos.

La puntuación deberá sustentarse en evidencia verificable.

### 5.5 Evidencia comercial

| Proveedor | Configuración evaluada | Precio original | Periodicidad | Enlace | Fecha | Observaciones |
|---|---|---:|---|---|---|---|
| DigitalOcean | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente |
| AWS Lightsail | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente |
| Vultr | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente |

### 5.6 TCO a 36 meses

El cálculo deberá contemplar, según corresponda:

- Infraestructura base.
- Almacenamiento.
- Tráfico adicional.
- IP y servicios adicionales.
- Copias de seguridad.
- Monitoreo.
- Soporte.
- Costos de migración o implementación.
- Otros cargos aplicables.

| Concepto | Alternativa recomendada | Mejor alternativa descartada |
|---|---:|---:|
| Identificación del proveedor | Pendiente | Pendiente |
| Costo mensual base | Pendiente | Pendiente |
| Servicios adicionales mensuales | Pendiente | Pendiente |
| Costos iniciales | Pendiente | Pendiente |
| Costo mensual estimado total | Pendiente | Pendiente |
| Costo inicial total | Pendiente | Pendiente |
| TCO 36 meses | Pendiente | Pendiente |
| Fuente y fecha | Pendiente | Pendiente |

Fórmula de referencia:

TCO 36 meses = costos iniciales + (costos recurrentes mensuales × 36) + costos adicionales del periodo.

Los valores y componentes deberán ajustarse a la facturación real de cada proveedor.

### 5.7 Recomendación de infraestructura cloud

Pendiente de completar después de consultar las fuentes comerciales y calcular las puntuaciones.

La recomendación deberá explicar:

- Alternativa seleccionada.
- Justificación técnica.
- Justificación económica.
- Resultado de la matriz ponderada.
- TCO a 36 meses.
- Ventajas.
- Limitaciones.
- Razones por las cuales se descarta la mejor alternativa restante.

## 6. Categoría 2 - Almacenamiento externo para respaldos

### 6.1 Alternativas

| Código | Proveedor | Servicio | Fuente | Fecha de consulta | Estado |
|---|---|---|---|---|---|
| A1 | Backblaze | B2 Cloud Storage | Pendiente de registrar | Pendiente | Por verificar |
| A2 | Wasabi | Object Storage | Pendiente de registrar | Pendiente | Por verificar |
| A3 | Cloudflare | R2 Object Storage | Pendiente de registrar | Pendiente | Por verificar |

### 6.2 Necesidad de almacenamiento

El servicio deberá permitir mantener respaldos separados del servidor principal de SIGMAVITAL.

La estimación de almacenamiento deberá considerar:

- Tamaño inicial de la base de datos.
- Tamaño inicial de archivos y documentos.
- Frecuencia de respaldo.
- Incremento de información.
- Retención.
- Cantidad de copias.
- Recuperación y restauración.
- Costos de almacenamiento.
- Costos de operaciones.
- Costos de transferencia o salida de datos, cuando existan.

La capacidad requerida se calculará y justificará antes de la evaluación económica definitiva.

### 6.3 Matriz ponderada

| Criterio | Peso | Justificación |
|---|---:|---|
| Costo total de propiedad | 25% | Evalúa el costo durante 36 meses. |
| Adecuación técnica | 20% | Evalúa capacidad, compatibilidad y características de almacenamiento. |
| Escalabilidad | 15% | Evalúa crecimiento y ampliación de capacidad. |
| Seguridad y controles | 15% | Evalúa protección, controles de acceso y seguridad de los datos. |
| Disponibilidad y continuidad | 15% | Evalúa recuperación, disponibilidad y continuidad del servicio. |
| Soporte y operación | 10% | Evalúa soporte, documentación y facilidad de administración. |
| **Total** | **100%** | |

### 6.4 Evaluación de alternativas

| Criterio | Peso | A1 Backblaze B2 | A2 Wasabi | A3 Cloudflare R2 |
|---|---:|---:|---:|---:|
| Costo total de propiedad | 25% | Pendiente | Pendiente | Pendiente |
| Adecuación técnica | 20% | Pendiente | Pendiente | Pendiente |
| Escalabilidad | 15% | Pendiente | Pendiente | Pendiente |
| Seguridad y controles | 15% | Pendiente | Pendiente | Pendiente |
| Disponibilidad y continuidad | 15% | Pendiente | Pendiente | Pendiente |
| Soporte y operación | 10% | Pendiente | Pendiente | Pendiente |
| **Resultado ponderado** | **100%** | **Pendiente** | **Pendiente** | **Pendiente** |

### 6.5 Evidencia comercial

| Proveedor | Capacidad evaluada | Precio original | Periodicidad | Enlace | Fecha | Observaciones |
|---|---|---:|---|---|---|---|
| Backblaze B2 | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente |
| Wasabi | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente |
| Cloudflare R2 | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente | Pendiente |

### 6.6 TCO a 36 meses

| Concepto | Alternativa recomendada | Mejor alternativa descartada |
|---|---:|---:|
| Identificación del proveedor | Pendiente | Pendiente |
| Capacidad de almacenamiento | Pendiente | Pendiente |
| Costo mensual de almacenamiento | Pendiente | Pendiente |
| Operaciones | Pendiente | Pendiente |
| Transferencia / recuperación | Pendiente | Pendiente |
| Costos iniciales | Pendiente | Pendiente |
| TCO 36 meses | Pendiente | Pendiente |
| Fuente y fecha | Pendiente | Pendiente |

### 6.7 Recomendación de almacenamiento

Pendiente de completar después de consultar las fuentes comerciales y calcular las puntuaciones.

La recomendación deberá explicar:

- Alternativa seleccionada.
- Justificación técnica.
- Justificación económica.
- Resultado de la matriz ponderada.
- TCO a 36 meses.
- Ventajas.
- Limitaciones.
- Razones por las cuales se descarta la mejor alternativa restante.

## 7. Conversión de moneda

Los precios publicados en USD se convertirán a COP utilizando la TRM que se documente en el análisis económico B2.

Se registrará:

- TRM utilizada.
- Fecha de referencia.
- Fuente de la TRM.
- Precio original en USD.
- Precio convertido en COP.

No se utilizará una conversión sin registrar el supuesto.

## 8. Metodología de evaluación

1. Identificar alternativas reales.
2. Consultar fuentes oficiales.
3. Registrar precios y condiciones.
4. Registrar fecha de consulta.
5. Normalizar las especificaciones.
6. Aplicar los criterios ponderados.
7. Justificar cada puntuación.
8. Calcular TCO a 36 meses.
9. Seleccionar la alternativa recomendada.
10. Explicar la alternativa descartada.
11. Vincular las decisiones con el presupuesto B2.
12. Vincular las decisiones con la propuesta técnica B3.

## 9. Conclusiones

### 9.1 Infraestructura cloud

La evaluación ponderada posiciona a AWS Lightsail con 90/100, DigitalOcean con 82/100 y Vultr con 70/100. AWS Lightsail presenta la mejor puntuación económica y ponderada en las configuraciones consultadas; sin embargo, el paquete evaluado dispone de 2 vCPU, mientras que la referencia técnica de SIGMAVITAL contempla 4 vCPU y 8 GiB de RAM.

Por correspondencia con la referencia técnica, DigitalOcean se considera la alternativa preliminar recomendada para continuar la planificación, dado que la configuración consultada contempla 4 vCPU, 8 GiB de RAM y 160 GiB SSD. Esta recomendación no significa que sea la alternativa de menor precio ni que se haya contratado o validado en producción.

AWS Lightsail permanece como alternativa competitiva y deberá reevaluarse con una configuración que satisfaga la capacidad de procesamiento de referencia. Vultr se conserva como alternativa comparativa, aunque su configuración consultada ofrece 75 GB SSD, inferior a la capacidad de almacenamiento de referencia.

### 9.2 Almacenamiento externo de respaldos

Cloudflare R2 obtuvo 89/100, Backblaze B2 83/100 y Wasabi 70/100. La matriz ponderada favorece preliminarmente a Cloudflare R2 por su combinación de costo modelado, escalabilidad, seguridad y condiciones de transferencia.

Backblaze B2 se conserva como alternativa con ventaja de costo en el modelo ilustrativo de 100 GB. Wasabi presenta un costo modelado mayor debido al mínimo facturable de 1 TB y a sus condiciones de permanencia del almacenamiento.

La elección definitiva deberá verificarse mediante pruebas de respaldo, recuperación, compatibilidad, consumo real, operaciones y políticas de retención.

### 9.3 Decisión preliminar

Se recomienda continuar el análisis de SIGMAVITAL tomando DigitalOcean como infraestructura cloud de referencia y Cloudflare R2 como alternativa de almacenamiento externo para respaldos. Las dos decisiones son preliminares y deberán consolidarse en el presupuesto, la propuesta técnica y la evaluación de riesgos.

Los precios consultados son referencias públicas, no cotizaciones comerciales formales. Los costos definitivos dependerán de la región, impuestos, consumo, almacenamiento real, operaciones, transferencia, configuración y servicios adicionales.

La selección final queda condicionada a la validación de requisitos, presupuesto, continuidad, seguridad y pruebas técnicas.

## 10. Fuentes

Las fuentes comerciales, técnicas y de precios deberán registrarse individualmente con enlace directo y fecha de consulta.

## 11. Control de cambios

| Versión | Fecha | Descripción | Responsable |
|---|---|---|---|
| 0.1 | 2026-12-01 | Creación de estructura y metodología del comparativo | Equipo SIGMAVITAL |

---

**Nota de integridad:** Este documento no constituye una cotización formal ni garantiza la disponibilidad, precio, capacidad o prestación de los servicios. Los datos comerciales deberán verificarse directamente con los proveedores antes de formalizar el presupuesto y la propuesta.

## 12. Evidencia comercial preliminar - Consulta del 1 de diciembre de 2026

### 12.1 Infraestructura cloud

La consulta de las páginas comerciales oficiales permitió identificar las siguientes configuraciones y precios publicados. Los valores corresponden a referencias comerciales consultadas el 1 de diciembre de 2026 y no a cotizaciones formales.

| Código | Proveedor | Configuración publicada | Precio USD/mes | Evidencia oficial | Fecha |
|---|---|---|---:|---|---|
| I1 | DigitalOcean | Basic Droplet: 4 vCPU, 8 GiB RAM, 160 GiB SSD, 5.000 GiB transferencia | 48 | https://www.digitalocean.com/pricing/droplets | 2026-12-01 |
| I2 | AWS Lightsail | Linux: 2 vCPU, 8 GB RAM, 160 GB SSD, 5 TB transferencia | 44 | https://aws.amazon.com/es/lightsail/pricing/ | 2026-12-01 |
| I3 | Vultr | Cloud Compute: 4 vCPU, 8 GB RAM, 75 GB SSD, 6 TB transferencia | 80 | https://www.vultr.com/pricing/ | 2026-12-01 |

#### Observaciones de normalización

- DigitalOcean ofrece una referencia de 4 vCPU y 8 GiB de RAM con 160 GiB SSD por USD 48 mensuales.
- AWS Lightsail ofrece una referencia de 8 GB RAM por USD 44 mensuales, pero la configuración consultada dispone de 2 vCPU, por lo que no es equivalente en CPU a la referencia de 4 vCPU.
- Vultr presenta una configuración de 4 vCPU y 8 GB RAM por USD 80 mensuales, pero con 75 GB de SSD en la configuración consultada.
- La comparación se considera preliminar porque las configuraciones no son idénticas.
- Deben revisarse posibles costos adicionales de respaldos, IP, snapshots, servicios complementarios y tráfico.
- No se declara que los valores sean cotizaciones contractuales ni que incluyan impuestos.

### 12.2 Almacenamiento externo

| Código | Proveedor | Servicio | Precio publicado | Condiciones relevantes | Evidencia oficial | Fecha |
|---|---|---|---|---|---|---|
| A1 | Backblaze | B2 Cloud Storage | USD 6.95/TB/mes | Egreso gratuito hasta 3 veces el almacenamiento promedio mensual, sujeto a condiciones | https://www.backblaze.com/cloud-storage/pricing | 2026-12-01 |
| A2 | Wasabi | Hot Cloud Storage Pay-Go | USD 7.99/TB/mes | Mínimo facturable de 1 TB y política de duración mínima de almacenamiento | https://wasabi.com/pricing/faq | 2026-12-01 |
| A3 | Cloudflare | R2 Standard Storage | USD 0.015/GB-mes | Egreso gratuito; operaciones sujetas a tarifas y franquicias | https://developers.cloudflare.com/r2/pricing/ | 2026-12-01 |

#### Observaciones de normalización

- Backblaze B2 publica una tarifa de USD 6.95 por TB al mes y condiciones de egreso gratuito hasta 3 veces el almacenamiento promedio mensual.
- Wasabi Pay-Go publica USD 7.99 por TB al mes. La facturación contempla un mínimo de almacenamiento activo de 1 TB y una política de duración mínima de 90 días.
- Cloudflare R2 Standard publica USD 0.015 por GB-mes, con egreso gratuito. Cuenta con franquicias mensuales para almacenamiento y operaciones.
- Los costos definitivos deberán considerar capacidad, operaciones, restauraciones, retención y crecimiento.

### 12.3 Modelo preliminar de almacenamiento para normalización

Para facilitar la comparación económica inicial se propone un modelo ilustrativo de 100 GB de almacenamiento promedio mensual.

Este valor es un supuesto de comparación, no un dimensionamiento definitivo ni una medición de SIGMAVITAL.

| Parámetro | Supuesto |
|---|---|
| Capacidad promedio almacenada | 100 GB |
| Horizonte | 36 meses |
| Crecimiento | No incorporado en esta primera comparación |
| Operaciones | Pendientes de estimación |
| Recuperaciones | Pendientes de estimación |
| Moneda | USD |
| Impuestos | No incluidos |

Los TCO deberán calcularse usando los precios publicados y las condiciones particulares de cada servicio, documentando las franquicias, mínimos facturables y cargos adicionales.

### 12.4 Limitaciones de la evidencia

1. Los precios publicados pueden cambiar.
2. No se realizaron compras ni contrataciones.
3. No se obtuvieron cotizaciones personalizadas.
4. La comparación cloud presenta diferencias de configuración.
5. La selección de región debe verificarse en cada proveedor.
6. El dimensionamiento definitivo depende de la variante del escenario asignada.
7. La evaluación económica final debe incorporar la TRM documentada.
8. Los precios no deben interpretarse como garantía de disponibilidad o SLA contractual.

### 12.5 Registro de fuentes consultadas

| Fuente | Tipo de evidencia | Fecha |
|---|---|---|
| DigitalOcean - Droplet Pricing | Precio publicado y configuración | 2026-12-01 |
| AWS - Lightsail Pricing | Precio publicado y configuración | 2026-12-01 |
| Vultr - Pricing | Precio publicado y configuración | 2026-12-01 |
| Backblaze - B2 Pricing | Precio publicado y condiciones de almacenamiento | 2026-12-01 |
| Wasabi - Pricing FAQ | Precio publicado, mínimo y condiciones | 2026-12-01 |
| Cloudflare - R2 Pricing | Precio publicado, operaciones y egreso | 2026-12-01 |


## 13. Comparación económica preliminar - TCO a 36 meses

### 13.1 Infraestructura cloud

Se utiliza el costo mensual publicado como referencia y se multiplica por 36 meses. Este cálculo no incluye servicios adicionales ni impuestos.

| Proveedor | Costo mensual USD | Fórmula | TCO 36 meses USD |
|---|---:|---|---:|
| DigitalOcean | 48.00 | 48 × 36 | 1,728.00 |
| AWS Lightsail | 44.00 | 44 × 36 | 1,584.00 |
| Vultr | 80.00 | 80 × 36 | 2,880.00 |

#### Resultado económico preliminar

AWS Lightsail presenta el menor costo publicado para las tres referencias consultadas, con USD 1,584 durante 36 meses.

Sin embargo, su configuración de 2 vCPU no alcanza la referencia de 4 vCPU planteada inicialmente para SIGMAVITAL. Por lo tanto, su ventaja económica no implica equivalencia técnica.

DigitalOcean presenta una configuración de 4 vCPU, 8 GiB RAM y 160 GiB SSD por USD 48 mensuales, lo cual coincide con la referencia inicial de recursos y representa USD 1,728 durante 36 meses.

Vultr presenta una configuración de 4 vCPU y 8 GB RAM, pero con 75 GB SSD, por USD 80 mensuales, equivalente a USD 2,880 en 36 meses.

### 13.2 Almacenamiento de respaldos

Modelo ilustrativo de 100 GB promedio almacenados durante 36 meses.

| Proveedor | Precio de referencia | Modelo aplicado | USD/mes estimado | TCO 36 meses USD |
|---|---|---|---:|---:|
| Backblaze B2 | USD 6.95/TB | 100 GB × 6.95/1,000 | 0.695 | 25.02 |
| Wasabi | USD 7.99/TB | Mínimo facturable de 1 TB | 7.99 | 287.64 |
| Cloudflare R2 | USD 0.015/GB | 100 GB × 0.015 | 1.50 | 54.00 |

#### Supuestos y limitaciones del modelo

- Se utiliza 1 TB = 1,000 GB para el cálculo ilustrativo de Backblaze B2.
- Backblaze B2: el cálculo no descontó la franquicia gratuita de almacenamiento que pudiera aplicar; por ello se presenta como una estimación conservadora basada en la tarifa proporcional.
- Wasabi: se aplica el mínimo de 1 TB facturable durante el periodo.
- Cloudflare R2: el cálculo usa 100 GB × USD 0.015/GB. No se descuentan las franquicias gratuitas de almacenamiento ni se incluyen operaciones.
- No se incluyen costos de crecimiento, operaciones extraordinarias, recuperación masiva, impuestos ni otros cargos.
- Los resultados no constituyen cotización formal.

### 13.3 Comparación de TCO de las alternativas

#### Infraestructura cloud

| Alternativa | TCO 36 meses USD | TCO 36 meses COP | Observación |
|---|---:|---:|---|
| DigitalOcean | 1,728.00 | Pendiente de TRM | Configuración de referencia 4 vCPU, 8 GiB RAM y 160 GiB SSD |
| AWS Lightsail | 1,584.00 | Pendiente de TRM | Menor precio, pero 2 vCPU |
| Vultr | 2,880.00 | Pendiente de TRM | 4 vCPU, 8 GB RAM, 75 GB SSD |

#### Almacenamiento

| Alternativa | TCO 36 meses USD | TCO 36 meses COP | Observación |
|---|---:|---:|---|
| Backblaze B2 | 25.02 | Pendiente de TRM | Modelo proporcional de 100 GB |
| Wasabi | 287.64 | Pendiente de TRM | Mínimo facturable de 1 TB |
| Cloudflare R2 | 54.00 | Pendiente de TRM | Modelo de 100 GB, operaciones excluidas |

### 13.4 Recomendación económica preliminar

**Infraestructura cloud:** DigitalOcean se identifica como la alternativa preliminar más equilibrada entre costo y adecuación a la referencia técnica de 4 vCPU, 8 GiB RAM y 160 GiB SSD. AWS Lightsail tiene menor precio, pero su paquete consultado dispone de 2 vCPU. Vultr presenta un precio superior y menor capacidad de SSD en la configuración comparada.

Esta recomendación es provisional y deberá confirmarse mediante la matriz ponderada y la validación de región, disponibilidad, seguridad, soporte y costos adicionales.

**Almacenamiento:** Backblaze B2 presenta el menor costo estimado para el modelo ilustrativo de 100 GB. Cloudflare R2 se ubica en segundo lugar en este cálculo, mientras que Wasabi resulta más costoso por el mínimo facturable de 1 TB.

La recomendación definitiva deberá considerar la estrategia de recuperación, el volumen real, la retención, la frecuencia de restauración, las operaciones y las condiciones de los proveedores.


## 14. Matriz de evaluación ponderada

### 14.1 Metodología

Se asigna una puntuación de 1 a 5 a cada proveedor, considerando la evidencia consultada, las características publicadas y los requerimientos preliminares de SIGMAVITAL.

| Puntaje | Interpretación |
|---|---|
| 1 | Muy deficiente o evidencia insuficiente |
| 2 | Deficiente o con limitaciones importantes |
| 3 | Aceptable |
| 4 | Bueno |
| 5 | Muy bueno |

La puntuación ponderada se calcula mediante:

**Puntuación ponderada = (calificación / 5) × peso**

La suma de los pesos de cada matriz es 100%.

Las puntuaciones son una evaluación preliminar del equipo y no equivalen a certificaciones, pruebas técnicas ejecutadas ni acuerdos contractuales con los proveedores.

### 14.2 Matriz de infraestructura cloud

| Criterio | Peso | DigitalOcean | AWS Lightsail | Vultr |
|---|---:|---:|---:|---:|
| Costo total de referencia | 25% | 4 | 5 | 2 |
| Adecuación técnica | 20% | 5 | 3 | 4 |
| Escalabilidad | 15% | 4 | 5 | 4 |
| Seguridad y servicios disponibles | 15% | 4 | 5 | 4 |
| Continuidad y disponibilidad de servicios | 15% | 4 | 5 | 4 |
| Soporte y facilidad operativa | 10% | 3 | 4 | 3 |
| **Total de pesos** | **100%** | | | |

#### Justificación de puntuaciones

**DigitalOcean**

- Costo: 4. Se considera competitivo por la configuración consultada de 4 vCPU, 8 GiB y 160 GiB SSD a USD 48.
- Adecuación técnica: 5. La configuración consultada coincide con la referencia preliminar de 4 vCPU, 8 GiB de RAM y 160 GiB SSD.
- Escalabilidad: 4. Cuenta con alternativas de infraestructura que permiten ampliar recursos, sujeto a validación de la configuración.
- Seguridad: 4. Dispone de servicios y controles de infraestructura, pero la configuración específica de SIGMAVITAL debe implementarse y verificarse.
- Continuidad: 4. La continuidad depende de la arquitectura, redundancia, backups y configuración que se contraten e implementen.
- Soporte: 3. La modalidad de soporte contratada debe verificarse antes de la selección definitiva.

**AWS Lightsail**

- Costo: 5. La configuración de 8 GB consultada presenta USD 44 mensuales, el menor valor entre las tres alternativas.
- Adecuación técnica: 3. Aunque dispone de 8 GB y 160 GB SSD, presenta 2 vCPU, por lo que no coincide con la referencia de 4 vCPU.
- Escalabilidad: 5. Cuenta con diferentes paquetes y opciones de crecimiento.
- Seguridad: 5. Dispone de controles y servicios de seguridad propios del ecosistema AWS, cuya configuración debe verificarse.
- Continuidad: 5. Ofrece servicios de infraestructura y opciones que pueden apoyar continuidad, sujetos a arquitectura y contratación.
- Soporte: 4. Las opciones de soporte dependen del plan y servicios contratados.

**Vultr**

- Costo: 2. La configuración consultada de 4 vCPU y 8 GB RAM presenta USD 80 mensuales.
- Adecuación técnica: 4. Coincide en CPU y memoria con la referencia, pero la configuración consultada dispone de 75 GB SSD.
- Escalabilidad: 4. Cuenta con alternativas de ampliación de recursos.
- Seguridad: 4. La seguridad dependerá de la configuración, servicios y controles implementados.
- Continuidad: 4. Depende de la arquitectura, respaldo y configuración de los servicios.
- Soporte: 3. Se requiere verificar la modalidad y alcance del soporte.

#### Resultado ponderado de infraestructura

| Proveedor | Resultado sobre 5 | Resultado sobre 100 |
|---|---:|---:|
| DigitalOcean | 4.10 | 82 |
| AWS Lightsail | 4.50 | 90 |
| Vultr | 3.50 | 70 |

**Interpretación:** AWS Lightsail obtiene el mayor resultado ponderado en la matriz preliminar. No obstante, la configuración de USD 44 presenta 2 vCPU y no cumple la referencia de 4 vCPU planteada para SIGMAVITAL.

Por lo tanto, el resultado ponderado no debe interpretarse como una selección automática. DigitalOcean se mantiene como candidato de mayor correspondencia con la configuración de referencia inicial, mientras que AWS Lightsail debe evaluarse con una configuración que permita alcanzar los recursos requeridos.

### 14.3 Matriz de almacenamiento externo

| Criterio | Peso | Backblaze B2 | Wasabi | Cloudflare R2 |
|---|---:|---:|---:|---:|
| Costo total de referencia | 25% | 5 | 2 | 4 |
| Adecuación técnica | 20% | 4 | 4 | 4 |
| Escalabilidad | 15% | 4 | 4 | 5 |
| Seguridad y controles disponibles | 15% | 4 | 4 | 5 |
| Continuidad y recuperación | 15% | 4 | 4 | 5 |
| Soporte y facilidad operativa | 10% | 3 | 4 | 4 |
| **Total de pesos** | **100%** | | | |

#### Justificación de puntuaciones

**Backblaze B2**

- Costo: 5. El modelo proporcional de 100 GB presenta un costo preliminar bajo.
- Adecuación técnica: 4. Se considera candidato para almacenamiento externo de respaldos, sujeto a pruebas de restauración.
- Escalabilidad: 4. Permite ampliar el almacenamiento sujeto a condiciones del servicio.
- Seguridad: 4. Deben configurarse controles de acceso, credenciales y protección de respaldos.
- Continuidad: 4. La recuperación debe verificarse mediante pruebas reales.
- Soporte: 3. El alcance de soporte debe verificarse según el plan.

**Wasabi**

- Costo: 2. El modelo de comparación se ve afectado por el mínimo facturable de 1 TB.
- Adecuación técnica: 4. Se considera una alternativa para almacenamiento externo, sujeto a validación de integración.
- Escalabilidad: 4. Permite ampliar el almacenamiento.
- Seguridad: 4. Deben verificarse los controles aplicables y la configuración.
- Continuidad: 4. Requiere pruebas de recuperación y verificación de condiciones del servicio.
- Soporte: 4. Su alcance debe confirmarse según el servicio contratado.

**Cloudflare R2**

- Costo: 4. El cálculo ilustrativo de 100 GB presenta USD 1.50 mensuales antes de operaciones y condiciones adicionales.
- Adecuación técnica: 4. Se considera candidato para almacenamiento externo, sujeto a validación de integración.
- Escalabilidad: 5. Cuenta con opciones de almacenamiento escalable.
- Seguridad: 5. Deben configurarse controles de acceso, credenciales y políticas.
- Continuidad: 5. Su utilización para respaldos requiere validar la estrategia de recuperación y pruebas.
- Soporte: 4. El soporte depende del servicio y modalidad contratada.

#### Resultado ponderado de almacenamiento

| Proveedor | Resultado sobre 5 | Resultado sobre 100 |
|---|---:|---:|
| Backblaze B2 | 4.15 | 83 |
| Wasabi | 3.50 | 70 |
| Cloudflare R2 | 4.45 | 89 |

**Interpretación:** Cloudflare R2 obtiene el mayor resultado ponderado preliminar. Backblaze B2 presenta la ventaja económica en el modelo de 100 GB. La decisión definitiva deberá considerar compatibilidad, operación, recuperación, retención y pruebas.

### 14.4 Decisión preliminar de proveedores

| Categoría | Candidato preliminar | Alternativa | Motivo |
|---|---|---|---|
| Infraestructura cloud | DigitalOcean | AWS Lightsail | DigitalOcean coincide con la referencia de 4 vCPU, 8 GiB RAM y 160 GiB SSD. AWS ofrece menor precio en el paquete consultado, pero 2 vCPU. |
| Almacenamiento externo | Cloudflare R2 | Backblaze B2 | R2 obtuvo el mayor puntaje ponderado preliminar; B2 presenta la ventaja de costo en el modelo ilustrativo. |

La decisión permanece condicionada a la validación del escenario, la TRM, costos adicionales, región, condiciones comerciales, arquitectura, seguridad y pruebas de recuperación.




