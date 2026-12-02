# A3. Referencias legales y técnicas de SIGMAVITAL

## 1. Identificación

- Proyecto: SIGMAVITAL
- Producto: Sistema Gestor de Ambulancias
- Evidencia: G3-P1 - A3 Referencias legales y técnicas
- Tipo de documento: Análisis de aplicabilidad normativa y técnica
- Contexto: Proyecto académico de desarrollo de software
- Estado: Análisis documental preliminar; cumplimiento no certificado

## 2. Objetivo

Identificar las referencias legales y técnicas relevantes para el desarrollo,
documentación, tratamiento de datos, propiedad intelectual y evaluación de
calidad del software SIGMAVITAL, indicando su relación con las características
propuestas para el sistema, su aplicabilidad y mecanismos de verificación.

Este documento constituye un análisis académico y técnico. No representa
certificación jurídica, auditoría formal ni evidencia de cumplimiento efectivo
en un ambiente de producción.

## 3. Ley 1581 de 2012 - Protección de datos personales

### Descripción

La Ley 1581 de 2012 establece disposiciones generales para la protección de
datos personales en Colombia. Es una referencia para el tratamiento de
información personal por parte de organizaciones y responsables o encargados
del tratamiento.

### Relevancia para SIGMAVITAL

SIGMAVITAL contempla información asociada a usuarios, personal, operaciones,
gestión administrativa y registros relacionados con la operación de
ambulancias. En un escenario real, estos datos podrían incluir información
personal y datos sensibles, por lo que su tratamiento requeriría controles
apropiados.

### Aplicabilidad propuesta

- Identificar las categorías de datos personales que el sistema trataría.
- Definir finalidades del tratamiento.
- Restringir el acceso según roles y responsabilidades.
- Evitar exposición innecesaria de información personal.
- Definir mecanismos de autorización cuando correspondan.
- Establecer procedimientos de atención de consultas y solicitudes.
- Aplicar controles de seguridad y gestión de incidentes.
- Definir políticas de conservación y eliminación de información.

### Mecanismos de verificación

- Revisión del inventario de datos.
- Inspección de roles y permisos.
- Revisión de formularios y mecanismos de autorización.
- Pruebas de acceso no autorizado.
- Verificación de registros de auditoría.
- Revisión de políticas de tratamiento y privacidad.

### Fuente

Ley 1581 de 2012. Gestor Normativo de Función Pública:
https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=49981

## 4. Decreto 1074 de 2015 - Reglamentación relacionada con protección de datos

### Descripción

El Decreto 1074 de 2015 compila disposiciones reglamentarias del sector
comercio, industria y turismo, incluyendo disposiciones reglamentarias
relacionadas con protección de datos personales.

### Relevancia para SIGMAVITAL

La referencia permite orientar la definición de procedimientos y
responsabilidades asociados al tratamiento de datos personales, así como la
documentación de las medidas organizativas y técnicas que se proyecten para
el sistema.

### Aplicabilidad propuesta

- Documentar responsabilidades relacionadas con el tratamiento de datos.
- Definir procedimientos para el tratamiento de información.
- Documentar las medidas de seguridad previstas.
- Gestionar solicitudes de titulares cuando corresponda.
- Revisar las obligaciones aplicables según el contexto del responsable
  y encargado del tratamiento.
- Mantener documentación sobre políticas y procedimientos.

### Mecanismos de verificación

- Revisión documental de políticas.
- Revisión de procedimientos para consultas y reclamos.
- Verificación de controles de acceso.
- Revisión de responsabilidades definidas.
- Inspección de evidencias documentales de gestión.

### Fuente

Decreto 1074 de 2015. Gestor Normativo de Función Pública:
https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=76608

## 5. Ley 23 de 1982 - Derechos de autor

### Descripción

La Ley 23 de 1982 establece disposiciones sobre protección de derechos de
autor en Colombia.

### Relevancia para SIGMAVITAL

El proyecto contempla software, documentación técnica, diseños, diagramas,
material de apoyo y otros elementos susceptibles de protección por derechos
de autor.

### Aplicabilidad propuesta

- Identificar autores y participantes en la creación de los materiales.
- Documentar la procedencia de bibliotecas, frameworks y componentes.
- Respetar las condiciones de las licencias de software utilizadas.
- Evitar reproducir material protegido sin autorización o fundamento legal.
- Documentar las decisiones sobre distribución del software.
- Diferenciar componentes propios y componentes de terceros.

### Mecanismos de verificación

- Inspección del repositorio.
- Revisión de atribuciones y referencias.
- Revisión de licencias de dependencias.
- Revisión de documentación y materiales incluidos.
- Registro de la decisión de licencia del software propio.

### Fuente

Ley 23 de 1982, sobre derechos de autor.
https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=3431

## 6. Decisión Andina 351 de 1993 - Régimen común sobre derechos de autor

### Descripción

La Decisión Andina 351 de 1993 establece el régimen común sobre derechos
de autor y derechos conexos en los países miembros de la Comunidad Andina.

### Relevancia para SIGMAVITAL

La Decisión reconoce la protección de obras intelectuales, incluyendo
programas de ordenador. Por lo tanto, es relevante para el código fuente,
documentación, diagramas y otros productos intelectuales desarrollados
en SIGMAVITAL.

### Aplicabilidad propuesta

- Reconocer la autoría de los elementos originales del proyecto.
- Documentar la procedencia de código y recursos de terceros.
- Respetar derechos morales y patrimoniales aplicables.
- Documentar permisos de modificación y distribución.
- Mantener control sobre los componentes incluidos en el producto.

### Mecanismos de verificación

- Inspección del repositorio.
- Revisión de los archivos de licencia.
- Revisión de atribuciones.
- Identificación de componentes de terceros.
- Verificación de documentación sobre titularidad y distribución.

### Fuente

Decisión Andina 351 de 1993.
https://www.derechodeautor.gov.co/es/decision-andina

## 7. Modelo de calidad del software en sistemas de salud

### Descripción

El artículo académico *Assessing the impact of software quality models in healthcare software systems* analiza la relevancia y aplicación de modelos de calidad de software en sistemas relacionados con el ámbito de la salud, considerando diferentes características y enfoques utilizados para evaluar la calidad de los productos de software.

### Relevancia para SIGMAVITAL

La publicación constituye una referencia académica para orientar el análisis de calidad de SIGMAVITAL, debido a que permite fundamentar la consideración de características de calidad del software en sistemas vinculados con servicios de salud.

### Aplicabilidad propuesta

Se utilizará como referencia académica complementaria para orientar criterios medibles relacionados con:

- Adecuación funcional.
- Eficiencia de desempeño.
- Usabilidad.
- Fiabilidad.
- Seguridad.
- Mantenibilidad.

Estos criterios deberán traducirse en requisitos, métricas, pruebas y criterios de aceptación específicos para SIGMAVITAL.

### Mecanismos de verificación

- Matriz de calidad y requisitos.
- Pruebas funcionales.
- Pruebas de desempeño.
- Pruebas de seguridad.
- Revisión de mantenibilidad y estructura.
- Registro de resultados y criterios de aceptación.

### Fuente

Ronchieri, E., & Canaparo, M. (2023). Assessing the impact of software quality models in healthcare software systems. *Health Systems, 12*(1), 85–97. https://doi.org/10.1080/20476965.2022.2162445
## 8. Matriz de aplicabilidad y verificación

| Referencia | Aspecto | Aplicación en SIGMAVITAL | Verificación propuesta |
|---|---|---|---|
| Ley 1581 de 2012 | Datos personales | Tratamiento de datos, acceso, privacidad y gestión de información | Inventario, permisos, políticas y pruebas |
| Decreto 1074 de 2015 | Reglamentación del tratamiento | Procedimientos, responsabilidades y documentación | Revisión documental y de procedimientos |
| Ley 23 de 1982 | Derechos de autor | Código, documentación y recursos utilizados | Revisión de autoría, referencias y licencias |
| Decisión 351 de 1993 | Propiedad intelectual | Protección de software y materiales del proyecto | Revisión del repositorio y componentes |
| Artículo académico sobre modelos de calidad en sistemas de salud | Calidad del software | Criterios de calidad, métricas, evaluación y pruebas | Matriz de calidad y resultados de pruebas |

## 9. Limitaciones y supuestos

- SIGMAVITAL es un proyecto académico en etapa de diseño y propuesta.
- Las referencias no constituyen una certificación de cumplimiento.
- La aplicabilidad jurídica definitiva depende del contexto real de operación,
  los datos tratados, las responsabilidades y la organización involucrada.
- No se declara que el sistema haya sido sometido a auditoría jurídica.
- No se declara certificación ISO.
- Las pruebas descritas son mecanismos propuestos y deberán ejecutarse
  y documentarse para constituir evidencia.
- Los textos normativos y sus modificaciones deberán verificarse en fuentes
  oficiales antes de una implementación real.
- La licencia del software propio deberá definirse y documentarse.

## 10. Conclusión

Las referencias identificadas permiten establecer un marco preliminar para
orientar el desarrollo responsable de SIGMAVITAL, especialmente en materia
de tratamiento de datos personales, propiedad intelectual y calidad del
producto de software.

Su aplicación deberá traducirse en requisitos, controles, procedimientos,
pruebas y evidencias verificables. La identificación de estas referencias
no implica que SIGMAVITAL cumpla actualmente con ellas.

## 11. Registro de revisión

- Evidencia: G3-P1 A3.
- Estado: Documento revisado y ajustado; análisis documental preliminar.
- Supuesto de diseño: Variante B, seleccionada por el equipo para orientar
  la planificación técnica de SIGMAVITAL; no corresponde a una asignación
  oficial del instructor.
- Próxima actividad: Verificar las referencias oficiales, revisar la
  correspondencia con los requisitos del proyecto y documentar evidencias
  de los mecanismos de verificación.


