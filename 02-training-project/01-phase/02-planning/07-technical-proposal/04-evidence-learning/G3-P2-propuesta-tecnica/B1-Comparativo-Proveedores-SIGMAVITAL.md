# B1. Análisis comparativo de proveedores - SIGMAVITAL

## 1. Identificación

- Proyecto: SIGMAVITAL - Sistema Gestor de Ambulancias.
- Producto: G3-P2 - Propuesta técnica y validación.
- Evidencia: B1 - Análisis comparativo de proveedores.
- Estado: Comparativo preliminar actualizado; precios publicados consultados el 2 de diciembre de 2026.
- Fecha de consulta de precios: 2 de diciembre de 2026; los precios publicados deben revalidarse antes de contratar.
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

| Código | Proveedor | Servicio / configuración comparada | Fuente oficial | Fecha de consulta |
|---|---|---|---|---|
| I1 | DigitalOcean | Basic Droplet, 4 vCPU, 8 GiB RAM, 160 GiB SSD | https://www.digitalocean.com/pricing/droplets | 2026-12-02 |
| I2 | AWS Lightsail | Compute Optimized, 4 vCPU, 8 GB RAM, 320 GB SSD | https://aws.amazon.com/es/lightsail/pricing/ | 2026-12-02 |
| I3 | Vultr | Optimized Cloud Compute, 4 vCPU, 8 GB RAM, 150 GB SSD | https://www.vultr.com/pricing/ | 2026-12-02 |

Se requieren dos instancias independientes por arquitectura: una para aplicación y otra para base de datos. Los precios son referencias publicadas y no cotizaciones formales. La clase de CPU no es idéntica: DigitalOcean Basic usa CPU compartida; AWS Compute Optimized y Vultr CPU Optimized usan perfiles dedicados. Se debe validar con pruebas de carga antes de contratar.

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
| Costo total de propiedad | 35% | Evalúa el costo durante 36 meses y permite comparar alternativas económicas. |
| Adecuación técnica | 20% | Evalúa CPU, RAM, almacenamiento y recursos requeridos. |
| Escalabilidad | 10% | Evalúa la posibilidad de ampliar recursos ante el crecimiento. |
| Seguridad y controles | 10% | Evalúa controles de acceso, red, protección y opciones de seguridad. |
| Disponibilidad y continuidad | 15% | Evalúa opciones de disponibilidad, recuperación y continuidad del servicio. |
| Soporte y operación | 10% | Evalúa soporte, documentación y facilidad de administración. |
| **Total** | **100%** | |

### 5.4 Evaluación de alternativas

| Criterio | Peso | I1 DigitalOcean | I2 AWS Lightsail | I3 Vultr |
|---|---:|---:|---:|---:|
| Costo total de propiedad | 35% | 5 | 3 | 3 |
| Adecuación técnica | 20% | 4 | 5 | 5 |
| Escalabilidad | 10% | 4 | 5 | 4 |
| Seguridad y controles | 10% | 4 | 5 | 4 |
| Disponibilidad y continuidad | 15% | 4 | 4 | 4 |
| Soporte y operación | 10% | 3 | 4 | 3 |
| **Resultado ponderado** | **100%** | **85/100** | **81/100** | **75/100** |

Escala 1 a 5. Fórmula: suma de (puntuación × peso) y normalización a 100. La puntuación es una evaluación preliminar del equipo, no una prueba de desempeño ni un SLA. DigitalOcean Basic utiliza CPU compartida; AWS Compute Optimized y Vultr CPU Optimized tienen perfiles de CPU dedicados. La prueba de carga debe validar que la opción de menor costo cumple el rendimiento requerido. DigitalOcean obtiene el mayor resultado por la combinación de costo y adecuación de la configuración de 4 vCPU, 8 GiB y 160 GiB.

### 5.5 Evidencia comercial

| Proveedor | Configuración por instancia | Precio USD/mes | Cantidad | Total USD/mes | Fuente | Fecha |
|---|---|---:|---:|---:|---|---|
| DigitalOcean | 4 vCPU / 8 GiB / 160 GiB | 48 | 2 | 96 | https://www.digitalocean.com/pricing/droplets | 2026-12-02 |
| AWS Lightsail | 4 vCPU / 8 GB / 320 GB | 84 | 2 | 168 | https://aws.amazon.com/es/lightsail/pricing/ | 2026-12-02 |
| Vultr | 4 vCPU / 8 GB / 150 GB | 90 | 2 | 180 | https://www.vultr.com/pricing/ | 2026-12-02 |

Precios publicados consultados en páginas oficiales. No incluyen impuestos ni servicios adicionales no descritos.

### 5.6 TCO a 36 meses

Fórmula: costo mensual por instancia × 2 instancias × 36 meses. Conversión a COP: TRM de referencia de la guía, COP 4.000/USD.

| Concepto | DigitalOcean recomendado | AWS Lightsail | Vultr |
|---|---:|---:|---:|
| Precio por instancia/mes | USD 48 | USD 84 | USD 90 |
| Cantidad de instancias | 2 | 2 | 2 |
| Costo mensual total | USD 96 | USD 168 | USD 180 |
| Costo mensual total COP | $384.000 | $672.000 | $720.000 |
| TCO 36 meses USD | USD 3.456 | USD 6.048 | USD 6.480 |
| **TCO 36 meses COP** | **$13.824.000** | **$24.192.000** | **$25.920.000** |
| Costos iniciales | $0 supuesto | $0 supuesto | $0 supuesto |

La comparación no incluye migración, impuestos, servicios administrados ni costos de tráfico excedente. La configuración y región deberán confirmarse al cotizar.

### 5.7 Recomendación de infraestructura cloud

Se recomienda mantener DigitalOcean como candidato de referencia para los dos nodos porque la configuración publicada de 4 vCPU, 8 GiB RAM y 160 GiB SSD coincide con los requisitos de A2. AWS Lightsail y Vultr permanecen como alternativas comparables, pero sus configuraciones tienen mayor costo en el dimensionamiento utilizado.

La selección final requiere verificar región, disponibilidad, soporte, transferencia, seguridad, precio y cotización formal. No se ha contratado ni desplegado infraestructura.

## 6. Categoría 2 - Almacenamiento externo para respaldos

### 6.1 Alternativas

| Código | Proveedor | Servicio | Fuente oficial | Fecha de consulta |
|---|---|---|---|---|
| A1 | Backblaze | B2 Cloud Storage | https://www.backblaze.com/cloud-storage/pricing | 2026-12-02 |
| A2 | Wasabi | Hot Cloud Storage Pay-Go | https://wasabi.com/es/pricing y https://wasabi.com/es/pricing/faq | 2026-12-02 |
| A3 | Cloudflare | R2 Object Storage Standard | https://developers.cloudflare.com/r2/pricing/ | 2026-12-02 |

Para el dimensionamiento comparativo se utilizan 3.000 GB de capacidad conservadora (30 copias completas × 100 GB). La política final puede utilizar copias incrementales/deduplicadas y deberá medirse.

### 6.2 Necesidad de almacenamiento

El servicio deberá permitir mantener respaldos separados de los dos servidores principales de SIGMAVITAL. Para normalizar el costo se utiliza una capacidad conservadora de 3.000 GB, equivalente a 30 copias completas de una base de datos de referencia de 100 GB. Si se implementan copias incrementales o deduplicación, el consumo real podrá ser menor y deberá medirse.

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
| Costo total de propiedad | 25% | 5 | 4 | 3 |
| Adecuación técnica | 20% | 4 | 4 | 4 |
| Escalabilidad | 15% | 4 | 4 | 5 |
| Seguridad y controles | 15% | 4 | 4 | 5 |
| Disponibilidad y continuidad | 15% | 4 | 4 | 5 |
| Soporte y operación | 10% | 3 | 4 | 3 |
| **Resultado ponderado** | **100%** | **83/100** | **80/100** | **82/100** |

La matriz se recalcula con la misma escala y pesos. Las puntuaciones son una valoración documental del equipo; deben confirmarse mediante pruebas de integración, restauración, región y soporte.

### 6.5 Evidencia comercial

| Proveedor | Precio publicado | Capacidad comparada | Fuente | Fecha |
|---|---:|---:|---|---|
| Backblaze B2 | USD 6,95/TB-mes | 3 TB | https://www.backblaze.com/cloud-storage/pricing | 2026-12-02 |
| Wasabi Pay as You Go | USD 7,99/TB-mes | 3 TB; mínimo 1 TB | https://wasabi.com/es/pricing | 2026-12-02 |
| Cloudflare R2 Standard | USD 0,015/GB-mes | 3.000 GB | https://developers.cloudflare.com/r2/pricing/ | 2026-12-02 |

Se agregan USD 17,50/mes como provisión uniforme de operaciones, verificación y recuperación (supuesto interno, no tarifa publicada).

### 6.6 TCO a 36 meses

Fórmula: (precio de almacenamiento mensual para 3 TB + USD 17,50 de provisión operativa) × 36. Conversión a COP con TRM 4.000/USD.

| Concepto | Backblaze B2 | Wasabi | Cloudflare R2 |
|---|---:|---:|---:|
| Almacenamiento 3 TB USD/mes | 20,85 | 23,97 | 45,00 |
| Provisión operativa USD/mes | 17,50 | 17,50 | 17,50 |
| Total mensual USD | 38,35 | 41,47 | 62,50 |
| TCO 36 meses USD | 1.380,60 | 1.492,92 | 2.250,00 |
| **TCO 36 meses COP** | **$5.522.400** | **$5.971.680** | **$9.000.000** |

La provisión operativa de COP 70.000/mes no es precio publicado. Cloudflare R2 es el candidato presupuestado en A6/B2; Backblaze B2 ofrece la alternativa de menor costo y deberá considerarse si el criterio principal es ahorro.

### 6.7 Recomendación de almacenamiento

Cloudflare R2 se mantiene como candidato presupuestado en A6/B2 por la compatibilidad de API y la estructura de costos de salida publicada; no es la alternativa de menor TCO en el modelo. Backblaze B2 presenta el menor costo modelado y queda como alternativa preferente si la prueba de integración, recuperación y operación resulta satisfactoria. Wasabi queda como alternativa adicional con mínimo de facturación de 1 TB y política de duración mínima de almacenamiento.

La selección definitiva debe basarse en pruebas de respaldo y restauración, compatibilidad, costos de operaciones, región, seguridad y cotización formal.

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

La comparación actualizada requiere dos instancias separadas. DigitalOcean obtiene 85/100, AWS Lightsail 81/100 y Vultr 75/100. DigitalOcean se recomienda como candidato por su configuración de 4 vCPU, 8 GiB RAM y 160 GiB SSD por instancia, con TCO de COP 13.824.000 para dos nodos durante 36 meses. La selección es preliminar y no constituye contratación.

### 9.2 Almacenamiento externo de respaldos

La matriz actualizada pondera Backblaze B2 con 83/100, Wasabi con 80/100 y Cloudflare R2 con 82/100. Backblaze presenta el menor TCO estimado para 3 TB y 36 meses (COP 5.522.400, incluyendo la provisión operativa uniforme). Cloudflare R2 es el candidato actualmente presupuestado en A6/B2 (COP 9.000.000 a 36 meses) por la decisión de integración propuesta, pero debe compararse con Backblaze antes de contratar.

### 9.3 Decisión preliminar

Se mantiene DigitalOcean como candidato de infraestructura y Cloudflare R2 como candidato presupuestado para respaldos, con Backblaze B2 como alternativa de menor costo. Las dos selecciones están sujetas a pruebas, revisión de costos y cotización formal. Los valores de la Variante B continúan siendo un supuesto de planificación pendiente de confirmación del instructor.

## 10. Fuentes

Las fuentes comerciales, técnicas y de precios deberán registrarse individualmente con enlace directo y fecha de consulta.

## 11. Control de cambios

| Versión | Fecha | Descripción | Responsable |
|---|---|---|---|
| 0.1 | 2026-12-02 | Creación de estructura y metodología del comparativo | Equipo SIGMAVITAL |

---

**Nota de integridad:** Este documento no constituye una cotización formal ni garantiza la disponibilidad, precio, capacidad o prestación de los servicios. Los datos comerciales deberán verificarse directamente con los proveedores antes de formalizar el presupuesto y la propuesta.

## 12. Evidencia comercial preliminar - Consulta del 2 de diciembre de 2026

### 12.1 Infraestructura cloud

| Código | Proveedor | Configuración por instancia | Precio USD/mes | Cantidad | Evidencia oficial | Fecha |
|---|---|---|---:|---:|---|---|
| I1 | DigitalOcean | 4 vCPU, 8 GiB RAM, 160 GiB SSD | 48 | 2 | https://www.digitalocean.com/pricing/droplets | 2026-12-02 |
| I2 | AWS Lightsail | 4 vCPU, 8 GB RAM, 320 GB SSD | 84 | 2 | https://aws.amazon.com/es/lightsail/pricing/ | 2026-12-02 |
| I3 | Vultr | 4 vCPU, 8 GB RAM, 150 GB SSD | 90 | 2 | https://www.vultr.com/pricing/ | 2026-12-02 |

Los valores se usan para dos instancias independientes (aplicación y base de datos). Los precios son públicos, no cotizaciones formales.

### 12.2 Almacenamiento externo

| Código | Proveedor | Servicio | Precio publicado | Fuente oficial | Fecha |
|---|---|---|---:|---|---|
| A1 | Backblaze | B2 Cloud Storage | USD 6,95/TB-mes | https://www.backblaze.com/cloud-storage/pricing | 2026-12-02 |
| A2 | Wasabi | Pay as You Go | USD 7,99/TB-mes | https://wasabi.com/es/pricing | 2026-12-02 |
| A3 | Cloudflare | R2 Standard | USD 0,015/GB-mes | https://developers.cloudflare.com/r2/pricing/ | 2026-12-02 |

Wasabi aplica mínimo de 1 TB y duración mínima de 90 días en el modelo Pay as You Go. Backblaze y Cloudflare publican condiciones de egreso que deben revisarse al modelar recuperaciones.

### 12.3 Modelo preliminar de almacenamiento para normalización

Se utiliza un modelo conservador de 3.000 GB de almacenamiento externo: 30 copias consecutivas completas de una base de datos de referencia de 100 GB cada una. Si la solución implementa respaldos incrementales o deduplicación, el consumo real podrá ser inferior y deberá medirse.

| Parámetro | Supuesto |
|---|---|
| Tamaño de base de datos de referencia | 100 GB |
| Copias consecutivas | 30 |
| Capacidad conservadora | 3.000 GB |
| Horizonte | 36 meses |
| Operaciones y recuperación | Provisión interna de COP 70.000/mes |
| Crecimiento | No incorporado; revisar durante operación |
| Moneda | USD y conversión a COP con TRM 4.000 |
| Impuestos | No incluidos en comparación comercial |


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
| DigitalOcean - Droplet Pricing | Precio publicado y configuración | 2026-12-02 |
| AWS - Lightsail Pricing | Precio publicado y configuración | 2026-12-02 |
| Vultr - Pricing | Precio publicado y configuración | 2026-12-02 |
| Backblaze - B2 Pricing | Precio publicado y condiciones de almacenamiento | 2026-12-02 |
| Wasabi - Pricing FAQ | Precio publicado, mínimo y condiciones | 2026-12-02 |
| Cloudflare - R2 Pricing | Precio publicado, operaciones y egreso | 2026-12-02 |


## 13. Comparación económica preliminar - TCO a 36 meses

### 13.1 Infraestructura cloud

Se requieren dos instancias, una para aplicación y otra para base de datos. Se normaliza cada nodo a 4 vCPU y 8 GB RAM; se utiliza la configuración publicada disponible más cercana o superior en almacenamiento.

| Proveedor | Precio por instancia/mes USD | Cantidad | Costo mensual USD | TCO 36 meses USD | TCO 36 meses COP |
|---|---:|---:|---:|---:|---:|
| DigitalOcean | 48 | 2 | 96 | 3.456 | 13.824.000 |
| AWS Lightsail | 84 | 2 | 168 | 6.048 | 24.192.000 |
| Vultr | 90 | 2 | 180 | 6.480 | 25.920.000 |

TRM de referencia: COP 4.000/USD. No incluye impuestos ni servicios adicionales. Fuentes oficiales y fechas: DigitalOcean https://www.digitalocean.com/pricing/droplets; AWS https://aws.amazon.com/es/lightsail/pricing/; Vultr https://www.vultr.com/pricing/ (consulta 2026-12-02).

### 13.2 Almacenamiento de respaldos

Modelo conservador de 3 TB (30 copias completas × 100 GB). Se agrega una provisión uniforme de USD 17,50/mes (COP 70.000) para operaciones, verificación y recuperación.

| Proveedor | Tarifa USD/TB-mes | Almacenamiento 3 TB USD/mes | Provisión operativa USD/mes | Total mensual USD |
|---|---:|---:|---:|---:|
| Backblaze B2 | 6,95 | 20,85 | 17,50 | 38,35 |
| Wasabi | 7,99 | 23,97 | 17,50 | 41,47 |
| Cloudflare R2 | 15,00/TB equivalente | 45,00 | 17,50 | 62,50 |

La tarifa de Cloudflare R2 es USD 0,015/GB-mes. Wasabi aplica mínimo de 1 TB y duración mínima de almacenamiento de 90 días en Pay as You Go. Backblaze ofrece egreso gratuito hasta 3× el almacenamiento promedio, sujeto a condiciones. Fuentes: https://www.backblaze.com/cloud-storage/pricing; https://wasabi.com/es/pricing/faq; https://developers.cloudflare.com/r2/pricing/ (consulta 2026-12-02).

### 13.3 Comparación de TCO de las alternativas

| Categoría | Alternativa | TCO 36 meses USD | TCO 36 meses COP |
|---|---|---:|---:|
| Infraestructura (2 nodos) | DigitalOcean | 3.456,00 | 13.824.000 |
| Infraestructura (2 nodos) | AWS Lightsail | 6.048,00 | 24.192.000 |
| Infraestructura (2 nodos) | Vultr | 6.480,00 | 25.920.000 |
| Respaldos (3 TB + provisión operativa) | Backblaze B2 | 1.380,60 | 5.522.400 |
| Respaldos (3 TB + provisión operativa) | Wasabi | 1.492,92 | 5.971.680 |
| Respaldos (3 TB + provisión operativa) | Cloudflare R2 | 2.250,00 | 9.000.000 |



### 13.4 Recomendación económica preliminar

DigitalOcean se mantiene como candidato cloud de menor costo entre las configuraciones comparadas que cumplen la referencia de dos nodos de 4 vCPU/8 GB. Backblaze B2 tiene el menor TCO para respaldos. Cloudflare R2 permanece en el presupuesto B2 como candidato por la integración propuesta y las condiciones de egreso, pero su costo modelado es superior. La decisión debe validarse con pruebas de recuperación y cotización formal.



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
| Costo total de propiedad | 35% | 5 | 3 | 3 |
| Adecuación técnica | 20% | 4 | 5 | 5 |
| Escalabilidad | 10% | 4 | 5 | 4 |
| Seguridad y controles | 10% | 4 | 5 | 4 |
| Continuidad y disponibilidad | 15% | 4 | 4 | 4 |
| Soporte y operación | 10% | 3 | 4 | 3 |
| **Resultado ponderado** | **100%** | **85/100** | **81/100** | **75/100** |

DigitalOcean obtiene 85/100 por su configuración de 4 vCPU, 8 GiB y 160 GiB SSD a USD 48 por instancia. AWS Lightsail y Vultr se comparan con configuraciones de 4 vCPU/8 GB, con precio mensual superior. Los puntajes son valoración documental, no pruebas técnicas ni SLA.

### 14.3 Matriz de almacenamiento externo

| Criterio | Peso | Backblaze B2 | Wasabi | Cloudflare R2 |
|---|---:|---:|---:|---:|
| Costo total de propiedad | 25% | 5 | 4 | 3 |
| Adecuación técnica | 20% | 4 | 4 | 4 |
| Escalabilidad | 15% | 4 | 4 | 5 |
| Seguridad y controles | 15% | 4 | 4 | 5 |
| Continuidad y recuperación | 15% | 4 | 4 | 5 |
| Soporte y operación | 10% | 3 | 4 | 3 |
| **Resultado ponderado** | **100%** | **83/100** | **80/100** | **82/100** |

Backblaze presenta la mejor relación de costo en el modelo de 3 TB. Cloudflare R2 tiene puntuación mayor en escalabilidad, seguridad y continuidad según valoración del equipo, pero su selección debe justificarse por requisitos de integración/egreso y no por ser el proveedor más económico. Wasabi queda como alternativa intermedia.

### 14.4 Decisión preliminar de proveedores

La decisión de planificación es DigitalOcean para infraestructura y Cloudflare R2 para almacenamiento externo, manteniendo Backblaze B2 como alternativa de menor costo. La selección no se considera definitiva hasta verificar región, soporte, operaciones, egreso, seguridad y pruebas de restauración.



## 15. Actualización de normalización y trazabilidad económica (2026-12-02)

Esta sección prevalece sobre cualquier tabla o texto anterior que todavía describa una sola instancia, 100 GB de almacenamiento de respaldo o TCO sin conversión a COP.

### 15.1 Infraestructura normalizada

La arquitectura de G2 y A2 requiere **dos instancias separadas**: una para aplicación y otra para base de datos. Para cada nodo se utiliza como referencia 4 vCPU, 8 GiB RAM y al menos 150 GB SSD provisionados.

| Proveedor | Precio por instancia/mes USD | Instancias | Costo mensual USD | TCO 36 meses USD | TCO 36 meses COP (TRM 4.000) |
|---|---:|---:|---:|---:|---:|
| DigitalOcean Basic Droplet | 48 | 2 | 96 | 3.456 | 13.824.000 |
| AWS Lightsail Compute Optimized | 84 | 2 | 168 | 6.048 | 24.192.000 |
| Vultr Optimized Cloud Compute | 90 | 2 | 180 | 6.480 | 25.920.000 |

Fuentes oficiales consultadas el 2026-12-02:
- DigitalOcean: https://www.digitalocean.com/pricing/droplets (4 vCPU, 8 GiB, 160 GiB SSD, USD 48/mes).
- AWS Lightsail: https://aws.amazon.com/es/lightsail/pricing/ (4 vCPU, 8 GB, 320 GB SSD, USD 84/mes).
- Vultr: https://www.vultr.com/pricing/ (4 vCPU, 8 GB, 150 GB SSD, USD 90/mes).

### 15.2 Respaldos normalizados

Se dimensionan 30 copias consecutivas, tomando 100 GB como tamaño de referencia por copia. La capacidad conservadora es 3.000 GB. Se agrega una provisión operativa de COP 70.000/mes para operaciones, verificación y recuperación.

| Proveedor | Almacenamiento 3 TB USD/mes | Provisión operativa USD/mes | TCO 36 meses USD | TCO 36 meses COP |
|---|---:|---:|---:|---:|
| Backblaze B2 | 20,85 | 17,50 | 1.380,60 | 5.522.400 |
| Wasabi Pay as You Go | 23,97 | 17,50 | 1.492,92 | 5.971.680 |
| Cloudflare R2 Standard | 45,00 | 17,50 | 2.250,00 | 9.000.000 |

Fuentes oficiales consultadas el 2026-12-02:
- Backblaze B2: https://www.backblaze.com/cloud-storage/pricing (USD 6,95/TB-mes; egreso gratuito sujeto a condiciones).
- Wasabi: https://wasabi.com/es/pricing y https://wasabi.com/es/pricing/faq (USD 7,99/TB-mes; mínimo de 1 TB y duración mínima de 90 días en Pay as You Go).
- Cloudflare R2: https://developers.cloudflare.com/r2/pricing/ (USD 0,015/GB-mes; operaciones sujetas a tarifas/franquicias).

La provisión operativa de USD 17,50/mes es un supuesto interno uniforme para comparar el presupuesto, no un precio publicado por los proveedores. El costo B2 de respaldo se fija en COP 250.000/mes para R2 (COP 180.000 de almacenamiento de 3 TB + COP 70.000 de operación/recuperación).

### 15.3 Decisión preliminar

Se conserva DigitalOcean como candidato de infraestructura por correspondencia de recursos y menor TCO de las configuraciones comparadas. Se conserva Cloudflare R2 como candidato de respaldo por la decisión de integración propuesta en B2; Backblaze B2 presenta menor costo modelado y deberá mantenerse como alternativa de ahorro. La decisión final requiere pruebas de restauración, revisión de región, soporte, transferencia, operaciones y cotización formal.

**Advertencia:** las configuraciones y precios son referencias públicas consultadas el 2026-12-02, no cotizaciones formales ni contratos. La TRM de COP 4.000/USD es la tasa de referencia del ejercicio indicada en la guía G3.
