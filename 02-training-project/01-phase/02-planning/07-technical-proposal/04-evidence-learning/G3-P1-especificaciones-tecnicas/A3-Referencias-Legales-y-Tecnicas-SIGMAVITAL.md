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
https://www.comunidadandina.org/StaticFiles/DocOf/DEC351.pdf

## 7. ISO/IEC 25010:2023 - Modelo de calidad del producto de software

### Descripción

La norma ISO/IEC 25010:2023, segunda edición, define un modelo de calidad del producto de software compuesto por nueve características. Este modelo permite organizar la evaluación de calidad y orientar la definición de requisitos, mediciones y criterios de aceptación.

### Relevancia para SIGMAVITAL

SIGMAVITAL es un sistema propuesto para gestionar información y procesos relacionados con ambulancias. Por ello, resulta pertinente utilizar un modelo reconocido de calidad de producto de software para orientar la evaluación de sus características funcionales, técnicas y operativas.

La adopción de este modelo como referencia no significa que SIGMAVITAL esté certificado ni que haya demostrado cumplir todas sus características.

### Aplicabilidad propuesta

Las nueve características del modelo se relacionan con SIGMAVITAL de la siguiente manera:

| Característica | Aplicación propuesta en SIGMAVITAL | Verificación propuesta |
|---|---|---|
| Adecuación funcional | Comprobar que las funciones implementadas respondan a los requisitos del sistema | Pruebas funcionales y matriz de trazabilidad |
| Eficiencia de desempeño | Evaluar tiempos de respuesta y comportamiento bajo carga | Pruebas de rendimiento y medición de tiempos |
| Compatibilidad | Revisar la coexistencia e intercambio de información con otros sistemas cuando corresponda | Pruebas de integración e interoperabilidad |
| Capacidad de interacción | Evaluar que los usuarios puedan operar el sistema de manera comprensible y accesible | Pruebas de usabilidad y evaluación con usuarios |
| Fiabilidad | Evaluar estabilidad, disponibilidad y recuperación ante fallos | Pruebas de recuperación, disponibilidad y registro de errores |
| Seguridad | Proteger información y controlar el acceso a las funcionalidades | Pruebas de autenticación, autorización y seguridad |
| Mantenibilidad | Facilitar el análisis, modificación y prueba del software | Revisión de código, estructura y pruebas automatizadas |
| Flexibilidad | Evaluar la capacidad de adaptación a cambios de entorno, configuración o crecimiento | Pruebas de configuración, despliegue y escalabilidad |
| Seguridad operacional | Evaluar los riesgos asociados al comportamiento del producto en su contexto de operación | Análisis de riesgos y pruebas de escenarios operativos |

### Mecanismos de verificación

- Elaborar una matriz que relacione características de calidad con requisitos del proyecto.
- Definir métricas y criterios de aceptación medibles.
- Ejecutar pruebas funcionales, de rendimiento, compatibilidad y seguridad.
- Documentar resultados, defectos y acciones correctivas.
- Conservar evidencias de las pruebas realizadas.
- Revisar periódicamente la correspondencia entre requisitos y características de calidad.

### Fuente

International Organization for Standardization & International Electrotechnical Commission. (2023). *ISO/IEC 25010:2023 Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model* (2nd ed.).

https://www.iso.org/standard/78176.html

### Referencia académica complementaria

El artículo *Assessing the impact of software quality models in healthcare software systems* se conserva como fuente académica complementaria para contextualizar la evaluación de calidad en sistemas relacionados con el ámbito de la salud.

Ronchieri, E., & Canaparo, M. (2023). Assessing the impact of software quality models in healthcare software systems. *Health Systems, 12*(1), 85–97. https://doi.org/10.1080/20476965.2022.2162445
## 8. Matriz de aplicabilidad y verificación

| Referencia | Aspecto | Aplicación en SIGMAVITAL | Verificación propuesta |
|---|---|---|---|
| Ley 1581 de 2012 | Datos personales | Tratamiento de datos, acceso, privacidad y gestión de información | Inventario, permisos, políticas y pruebas |
| Decreto 1074 de 2015 | Reglamentación del tratamiento | Procedimientos, responsabilidades y documentación | Revisión documental y de procedimientos |
| Ley 23 de 1982 | Derechos de autor | Código, documentación y recursos utilizados | Revisión de autoría, referencias y licencias |
| Decisión 351 de 1993 | Propiedad intelectual | Protección de software y materiales del proyecto | Revisión del repositorio y componentes |
| ISO/IEC 25010:2023 | Calidad del producto de software | Aplicación de las nueve características de calidad al sistema | Matriz de calidad, métricas y resultados de pruebas |
| Artículo académico sobre modelos de calidad en sistemas de salud | Referencia académica complementaria | Contextualización de modelos de calidad en sistemas de salud | Revisión académica y matriz de calidad |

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

### 11.1. Registro de fuentes y consulta

| Referencia | Fuente oficial / institucional | Fecha de consulta documental | Estado |
|---|---|---|---|
| Ley 1581 de 2012 | https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=49981 | 2026-12-02 | Texto de referencia localizado; revisar modificaciones y aplicabilidad antes de producción |
| Decreto 1074 de 2015 | https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=76608 | 2026-12-02 | Decreto compilatorio; revisar disposiciones aplicables y modificaciones |
| Ley 23 de 1982 | https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=3431 | 2026-12-02 | Norma de derechos de autor; registra modificaciones, entre ellas Ley 1915 de 2018; revisar texto consolidado |
| Decisión Andina 351 de 1993 | https://www.comunidadandina.org/StaticFiles/DocOf/DEC351.pdf | 2026-12-02 | Referencia comunitaria; revisar aplicación específica |
| ISO/IEC 25010:2023 | https://www.iso.org/standard/78176.html | 2026-12-02 | Norma publicada, edición 2 (2023-11), modelo de calidad del producto |

La Ley 23 de 1982 registra modificaciones, entre ellas la Ley 1915 de 2018 (https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=87419). La Ley 1581 de 2012 tiene reglamentación parcial y disposiciones compiladas en el Decreto 1074 de 2015, además de normas relacionadas. La consulta de fuentes no equivale a un concepto jurídico ni a una certificación de cumplimiento. Para el uso real de SIGMAVITAL deberá revisarse el texto consolidado y la aplicabilidad de cada disposición al responsable, encargado, tipo de dato y operación efectivamente realizada.


- Evidencia: G3-P1 A3.
- Estado: Documento revisado y ajustado; análisis documental preliminar.
- Supuesto de diseño: Variante B, seleccionada por el equipo para orientar
  la planificación técnica de SIGMAVITAL; no corresponde a una asignación
  oficial del instructor.
- Próxima actividad: Verificar las referencias oficiales, revisar la
  correspondencia con los requisitos del proyecto y documentar evidencias
  de los mecanismos de verificación.
