from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE = Path(__file__).resolve().parent
OUT = BASE

# ---------- PALETA ----------
NAVY = RGBColor(17, 35, 64)
BLUE = RGBColor(35, 100, 180)
CYAN = RGBColor(0, 180, 210)
WHITE = RGBColor(255, 255, 255)
LIGHT = RGBColor(239, 244, 249)
DARK = RGBColor(40, 50, 65)
GRAY = RGBColor(110, 125, 140)
GREEN = RGBColor(40, 155, 115)
ORANGE = RGBColor(240, 155, 60)

# ---------- PRESENTACION ----------
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

def add_bg(slide, color=NAVY):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()

def add_text(slide, text, x, y, w, h, size=20, color=WHITE,
             bold=False, align=None, font="Aptos"):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0.05)
    tf.margin_bottom = Inches(0.05
    )
    p = tf.paragraphs[0]
    if align is not None:
        p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    return box

def add_header(slide, title, subtitle=None):
    add_text(slide, title, 0.65, 0.35, 12, 0.65, 28, WHITE, True)
    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.65), Inches(1.15),
        Inches(1.15), Inches(0.07)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = CYAN
    bar.line.fill.background()
    if subtitle:
        add_text(slide, subtitle, 0.65, 1.35, 12, 0.5, 14, RGBColor(190, 210, 230))

def add_card(slide, x, y, w, h, title, body, accent=CYAN):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y),
        Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(29, 52, 82)
    shape.line.color.rgb = RGBColor(55, 80, 110)

    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
        Inches(0.08), Inches(h)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent
    bar.line.fill.background()

    add_text(slide, title, x + 0.25, y + 0.2, w - 0.45, 0.5, 19, WHITE, True)
    add_text(slide, body, x + 0.25, y + 0.8, w - 0.45, h - 0.95, 15,
             RGBColor(220, 230, 240))

def add_bullets(slide, items, x, y, w, h, size=19, color=WHITE):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.1)
    tf.margin_right = Inches(0.1)
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.level = 0
        p.space_after = Pt(14)
        for r in p.runs:
            r.font.name = "Aptos"
            r.font.size = Pt(size)
            r.font.color.rgb = color
    return box

def new_slide():
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    return slide

# 1. PORTADA
s = new_slide()
add_text(s, "SIGMAVITAL", 0.9, 1.35, 11.5, 1.0, 42, CYAN, True)
add_text(s, "PROPUESTA TÉCNICA Y COMERCIAL", 0.9, 2.35, 11.5, 0.8, 30, WHITE, True)
add_text(s, "Presentación y negociación de la solución", 0.9, 3.25, 11.5, 0.7, 22, WHITE)
add_text(s, "Gestión de operaciones y administración de ambulancias",
         0.9, 4.15, 11.5, 0.8, 20, RGBColor(190, 210, 230))
add_text(s, "G3 – P2 | B4 – Presentación de la propuesta",
         0.9, 5.5, 11.5, 0.5, 16, CYAN)
add_text(s, "Equipo SIGMAVITAL", 0.9, 6.2, 11.5, 0.5, 17, WHITE)

# 2. NECESIDAD
s = new_slide()
add_header(s, "01 | La necesidad del cliente", "El reto: centralizar, controlar y mejorar la gestión")
add_card(s, 0.7, 2.0, 3.8, 3.8, "Información dispersa",
         "La operación requiere una gestión centralizada de información, procesos y recursos.")
add_card(s, 4.75, 2.0, 3.8, 3.8, "Seguimiento",
         "Se necesita trazabilidad, control de actividades y acceso organizado a los datos.")
add_card(s, 8.8, 2.0, 3.8, 3.8, "Gestión",
         "La organización necesita apoyar decisiones administrativas y operativas mediante información.")
add_text(s, "Objetivo: ofrecer una plataforma que facilite la gestión y el seguimiento de la operación.",
         0.9, 6.1, 11.5, 0.6, 18, CYAN, True)

# 3. SOLUCION
s = new_slide()
add_header(s, "02 | Nuestra solución", "SIGMAVITAL: una plataforma web centralizada")
add_bullets(s, [
    "Centralización de información operativa y administrativa.",
    "Administración de recursos y registros.",
    "Acceso mediante roles y permisos.",
    "Trazabilidad y consulta de información.",
    "Reportes operativos con filtros por fecha y estado del servicio.",
    "Pantallas principales adaptables (responsive).",
    "Documentos y notificaciones.",
    "Arquitectura modular para facilitar mantenimiento y evolución."
], 1.0, 2.0, 11.0, 4.5, 21)
add_text(s, "Una solución orientada a organización, control y crecimiento.",
         1.0, 6.3, 11.0, 0.5, 18, CYAN, True)

# 4. ALCANCE
s = new_slide()
add_header(s, "03 | Alcance de la propuesta", "Componentes incluidos en la implementación")
add_card(s, 0.7, 1.8, 3.8, 2.0, "Aplicación",
         "Frontend web, API, autenticación y gestión de roles.")
add_card(s, 4.75, 1.8, 3.8, 2.0, "Datos y lógica",
         "Base de datos, reglas de negocio y gestión de información.")
add_card(s, 8.8, 1.8, 3.8, 2.0, "Operación",
         "Despliegue, procedimiento de respaldo fortalecido, monitoreo básico y documentación.")
add_card(s, 0.7, 4.1, 3.8, 2.0, "Validación",
         "Pruebas funcionales, técnicas y de seguridad.")
add_card(s, 4.75, 4.1, 3.8, 2.0, "Transferencia",
         "Documentación, capacitación básica y entrega.")
add_card(s, 8.8, 4.1, 3.8, 2.0, "Soporte",
         "Garantía y soporte según condiciones propuestas.")
add_text(s, "Exclusiones: hardware, aplicaciones móviles nativas, integraciones no identificadas, servicios adicionales y plataforma avanzada de monitoreo. Se conserva monitoreo básico.",
         0.8, 6.55, 12, 0.45, 12, RGBColor(200, 215, 230))

# 5. ARQUITECTURA
s = new_slide()
add_header(s, "04 | Arquitectura y tecnologías", "Propuesta de arquitectura modular")
add_card(s, 0.7, 2.0, 3.8, 3.4, "Frontend",
         "React\n\nInterfaz web para los usuarios y módulos funcionales.", BLUE)
add_card(s, 4.75, 2.0, 3.8, 3.4, "Backend",
         "PHP 8.3 + Laravel 11\n\nAPI y lógica de negocio.", CYAN)
add_card(s, 8.8, 2.0, 3.8, 3.4, "Persistencia",
         "MySQL 8\n\nGestión y almacenamiento de datos.", GREEN)
add_text(s, "Infraestructura propuesta: dos instancias cloud separadas (aplicación y base de datos), Docker, respaldos externos y monitoreo.",
         0.9, 6.0, 11.5, 0.65, 18, CYAN, True)

# 6. CRONOGRAMA
s = new_slide()
add_header(s, "05 | Plan de implementación", "Estimación ajustada: 38 días hábiles")
stages = [
    ("1", "Validación y planificación", "5 días"),
    ("2", "Diseño y arquitectura", "7 días"),
    ("3", "Desarrollo y reportes operativos (T16)", "14 días"),
    ("4", "Integración y pruebas", "8 días"),
    ("5", "Despliegue, respaldos y entrega (T17)", "4 días"),
]
for i, (num, title, dur) in enumerate(stages):
    y = 1.8 + i * 0.9
    add_card(s, 1.0, y, 11.2, 0.75, f"{num} | {title}", dur, CYAN if i % 2 == 0 else BLUE)
add_text(s, "Los 38 días incorporan T16 (reportes) y T17 (fortalecimiento de respaldos); sujetos a validaciones y aprobaciones.",
         0.9, 6.5, 11.5, 0.5, 15, RGBColor(200, 215, 230))

# 7. EQUIPO
s = new_slide()
add_header(s, "06 | Equipo y responsabilidades", "Trabajo coordinado por roles")
add_card(s, 0.7, 2.0, 3.8, 3.5, "Análisis y coordinación",
         "Validación de requerimientos, seguimiento, planificación y comunicación.")
add_card(s, 4.75, 2.0, 3.8, 3.5, "Desarrollo",
         "Construcción de frontend, backend, lógica, datos e integración.")
add_card(s, 8.8, 2.0, 3.8, 3.5, "Calidad y entrega",
         "Pruebas, documentación, revisión, despliegue y transferencia.")
add_text(s, "Los roles y responsabilidades se distribuirán según el plan de trabajo del equipo.",
         1.0, 6.0, 11.0, 0.5, 17, CYAN, True)

# 8. ECONOMIA
s = new_slide()
add_header(s, "07 | Propuesta económica", "Estimación comercial en pesos colombianos")
add_text(s, "$81.989.600 COP", 0.8, 1.8, 11.7, 1.0, 38, CYAN, True)
add_text(s, "Precio ajustado v1.1: base $80.309.600 + costos B5, IVA y margen recalculados", 0.8, 2.75, 11.7, 0.6, 22, WHITE)
add_card(s, 0.7, 3.5, 3.8, 2.3, "Costos base",
         "$55.464.000 COP\nCostos estimados del proyecto y servicios.")
add_card(s, 4.75, 3.5, 3.8, 2.3, "Contingencia + IVA",
         "$12.799.160 COP\nReserva estimada e IVA calculado.")
add_card(s, 8.8, 3.5, 3.8, 2.3, "Margen ajustado v1.1",
         "$12.298.440 COP\nMargen comercial contemplado.")
add_text(s, "Costos B5 propuestos: reportes $700.000 y respaldos $500.000 antes de IVA. Se agrega IVA incremental estimado de $228.000 y se recalcula el margen del 15 % sobre precio de venta; precio ajustado sujeto a confirmación real.",
         0.8, 6.3, 11.5, 0.5, 16, RGBColor(200, 215, 230))

# 9. RIESGOS Y SOPORTE
s = new_slide()
add_header(s, "08 | Riesgos, garantía y soporte", "Mitigación y continuidad del servicio")
add_card(s, 0.7, 1.8, 3.8, 3.8, "Riesgos",
         "Disponibilidad\nSeguridad\nPérdida de datos\nRetrasos\nCambios de alcance\nIntegraciones\nCostos de proveedores")
add_card(s, 4.75, 1.8, 3.8, 3.8, "Mitigación",
         "Monitoreo\nRespaldos\nPruebas de seguridad\nControl de cambios\nSeguimiento del cronograma")
add_card(s, 8.8, 1.8, 3.8, 3.8, "Soporte propuesto",
         "Garantía propuesta: 90 días\n\nDisponibilidad objetivo: 99,5% mensual*\n\nRespuesta inicial: crítica 4 h calendario; alta 8 h hábiles; media 1 día hábil; baja 2 días hábiles\n\nRTO: 4 h | RPO: 24 h")
add_text(s, "*Disponibilidad, tiempos y objetivos sujetos a validación, aprobación y formalización; no constituyen garantía de solución en esos plazos.",
         0.8, 6.2, 11.5, 0.5, 15, RGBColor(200, 215, 230))

# 10. NEGOCIACION Y CIERRE
s = new_slide()
add_header(s, "09 | Negociación y próximos pasos", "Una propuesta abierta a validación")
add_card(s, 0.7, 1.8, 3.8, 3.7, "Esquema de pagos",
         "P1: 20% - planificación\nP2: 20% - arquitectura\nP3: 30% - desarrollo e integración\nP4: 20% - pruebas\nP5: 10% - entrega final")
add_card(s, 4.75, 1.8, 3.8, 3.7, "Puntos por acordar",
         "Formalizar alcance y cronograma\nConfirmar precio y pagos\nB5: reportes, respaldos y responsive\nMonitoreo avanzado: rechazado\nGarantía, soporte y aceptación")
add_card(s, 8.8, 1.8, 3.8, 3.7, "Siguiente paso",
         "Revisar observaciones\n\nNegociar ajustes\n\nRegistrar acuerdos\n\nFormalizar aceptación")
add_text(s, "SIGMAVITAL | Gracias", 1.0, 6.3, 11.0, 0.6, 26, CYAN, True)

# ---------- GUARDAR PPTX ----------
pptx_path = OUT / "B4-Presentacion-SIGMAVITAL.pptx"
prs.save(pptx_path)

# ---------- GUION ----------
guion = """# Guion de exposición – B4 SIGMAVITAL

## Diapositiva 1 – Presentación
Presentamos SIGMAVITAL, una propuesta técnica y comercial orientada a mejorar la gestión operativa y administrativa mediante una plataforma web centralizada.

## Diapositiva 2 – Necesidad
La propuesta busca centralizar información, facilitar el seguimiento y organizar recursos. La versión ajustada incorpora reportes con filtros por fecha y estado, además de pantallas principales adaptables.

## Diapositiva 3 – Solución
SIGMAVITAL plantea una plataforma web que reúne información, registros, recursos, roles y trazabilidad. Se incorporan reportes operativos filtrados por fecha y estado del servicio, y pantallas responsive.

## Diapositiva 4 – Alcance
Se contempla la aplicación, API, base de datos, lógica de negocio, despliegue, pruebas, documentación, capacitación y soporte propuesto. Se fortalece el procedimiento de respaldos. Se excluye la plataforma avanzada de monitoreo y se conserva el monitoreo básico.

## Diapositiva 5 – Arquitectura
La solución se plantea con React en frontend, PHP 8.3 y Laravel 11 en backend, MySQL 8 como base de datos y Docker para facilitar la configuración y despliegue.

## Diapositiva 6 – Cronograma
La versión ajustada estima 38 días hábiles. Se agregan dos días para reportes operativos mediante T16 y un día para fortalecer respaldos mediante T17. El cronograma depende de validaciones y disponibilidad de las partes.

## Diapositiva 7 – Equipo
El equipo se organizará en responsabilidades de análisis y coordinación, desarrollo, calidad, documentación y entrega, con trabajo colaborativo y seguimiento.

## Diapositiva 8 – Propuesta económica
El precio comercial ajustado v1.1 es de $81.989.600 COP. Los ajustes B5 incorporan COP $1.200.000 de costos adicionales antes de IVA: $700.000 para reportes y $500.000 para respaldos. Se añade IVA incremental estimado de $228.000 y se recalcula el precio con margen del 15 % sobre precio de venta; no se suma directamente el costo al precio. Está pendiente de confirmación real.

## Diapositiva 9 – Riesgos y soporte
Se identifican riesgos de disponibilidad, datos, seguridad, retrasos, alcance, integración y proveedores. Se propone garantía de 90 días, disponibilidad objetivo de 99,5% mensual, RTO máximo de 4 horas y RPO máximo de 24 horas. La respuesta inicial propuesta es crítica 4 horas calendario, alta 8 horas hábiles, media 1 día hábil y baja 2 días hábiles. Todo queda sujeto a validación y formalización.

## Diapositiva 10 – Negociación
Se propone el esquema de pagos P1 a P5: 20%, 20%, 30%, 20% y 10%. En la simulación académica B5 se aceptaron reportes operativos, fortalecimiento de respaldos y adaptación responsive sin costo adicional; se rechazó la plataforma avanzada de monitoreo. Estos ajustes están pendientes de confirmación por una contraparte real.

## Cierre
SIGMAVITAL busca ofrecer una solución organizada, modular y escalable. El siguiente paso es revisar las observaciones del cliente, negociar los ajustes y documentar los acuerdos.
"""
(OUT / "Guion-Exposicion-B4.md").write_text(guion, encoding="utf-8")

# ---------- ESTRATEGIA DE NEGOCIACION ----------
negociacion = """# Estrategia de negociación – B4 SIGMAVITAL

## 1. Objetivo de negociación
Lograr la validación de la propuesta técnica y comercial SIGMAVITAL, acordando alcance, entregables, cronograma, valor, forma de pago, soporte y condiciones de aceptación.

## 2. Posición ideal
- Precio comercial base v1.0: $80.309.600 COP (costo total 36 meses y margen del 15 %).
- Costos adicionales propuestos B5: $1.200.000 COP antes de IVA; el precio de venta se recalcula con IVA y margen.
- Precio ajustado v1.1: $81.989.600 COP, pendiente de confirmación por contraparte real.
- Cronograma estimado v1.1: 38 días hábiles.
- Alcance: el descrito en B7 v1.1, sujeto a formalización.
- Pagos: 20%, 20%, 30%, 20%, 10% por hitos.
- Garantía propuesta: 90 días calendario.
- Soporte y objetivos: según los niveles y condiciones propuestos en B7 v1.1, sujetos a validación y formalización.
- Cambios de alcance: evaluación técnica, económica y temporal previa.
- Ajustes académicos B5: reportes operativos (+$700.000), fortalecimiento de respaldos (+$500.000) y responsive sin costo adicional.
- Monitoreo avanzado: rechazado; se mantiene monitoreo básico.
- Los ajustes académicos están pendientes de confirmación por contraparte real.

## 3. Posición mínima de negociación (propuesta interna, no aprobada)
No aceptar reducciones de precio sin una contraprestación o ajuste equivalente.
Como límite interno preliminar de discusión, cualquier reducción de hasta 7% del valor comercial debe evaluarse únicamente si se ajusta de manera proporcional el alcance, los servicios recurrentes, el plazo de soporte, los entregables o las condiciones de pago.
Este límite no constituye un precio aprobado ni una oferta formal.

## 4. BATNA / alternativa
Si no se logra acuerdo sobre el alcance, valor y condiciones:
- No formalizar la propuesta en los términos no aceptados.
- Presentar una versión modular o por fases.
- Separar servicios recurrentes de la implementación inicial.
- Reprogramar o reducir funcionalidades mediante control formal de cambios.
- Solicitar revisión de costos antes de presentar otra oferta.

## 5. Concesiones posibles (si se recibe contraprestación)
- Reorganizar hitos de pago sin cambiar el total, sujeto a flujo y aprobación.
- Priorizar módulos y dividir la entrega por fases.
- Ajustar cronograma si el cliente facilita validaciones oportunas.
- Ajustar alcance de servicios recurrentes, sin comprometer seguridad ni calidad.
- Negociar capacitación adicional o sesiones de transferencia dentro de un alcance acordado.

## 6. Concesiones que no deben hacerse unilateralmente
- Reducir el precio manteniendo alcance completo y servicios.
- Prometer fechas sin validar dependencias.
- Garantizar objetivos RTO/RPO no probados o no formalizados.
- Aceptar integraciones, hardware o licencias no contempladas.
- Transferir derechos o comprometer propiedad intelectual sin acuerdo escrito.
- Ejecutar cambios de alcance sin evaluar impacto.

## 7. Objeciones previstas y respuestas

### Objeción 1: El precio es demasiado alto.
Respuesta: El valor contempla desarrollo, infraestructura, respaldos, monitoreo, soporte, capacitación, contingencia, impuestos y margen estimado. Podemos revisar una alternativa por fases o ajustar alcance, manteniendo transparencia sobre los costos.

### Objeción 2: Necesitamos que se entregue antes.
Respuesta: El cronograma ajustado se estima en 38 días hábiles e incorpora T16 (reportes) y T17 (respaldos). Podemos analizar priorización y entregas parciales, evaluando dependencias y riesgos.

### Objeción 3: Queremos más funcionalidades.
Respuesta: Registraremos la solicitud, evaluaremos impacto técnico, económico y temporal, y presentaremos una alternativa para aprobación antes de incorporarla.

### Objeción 4: Queremos soporte por más tiempo.
Respuesta: Podemos evaluar una ampliación de soporte o un esquema de servicio recurrente, identificando duración, cobertura, niveles y costos adicionales.

### Objeción 5: Queremos pagar únicamente al final.
Respuesta: El esquema propuesto vincula pagos a hitos verificables, distribuyendo el riesgo y permitiendo validar avances. Podemos discutir ajustes que mantengan equilibrio financiero y control de entregables.

## 8. Proceso para cerrar la negociación
1. Recibir y registrar observaciones.
2. Clasificar como aceptadas, negociables o rechazadas, con justificación.
3. Evaluar impactos en alcance, costo, cronograma y riesgos.
4. Presentar ajustes.
5. Confirmar acuerdos por escrito.
6. Actualizar documentos y propuesta si corresponde.

## 9. Datos de referencia
- Precio comercial ajustado v1.1: $81.989.600 COP.
- Implementación v1.1: 38 días hábiles.
- Garantía propuesta: 90 días calendario.
- Esquema de pagos: 20%, 20%, 30%, 20%, 10%.
- Cambios: requieren evaluación y aprobación.
"""
(OUT / "Estrategia-Negociacion-B4.md").write_text(negociacion, encoding="utf-8")

print("B4 generado correctamente:")
print(pptx_path)
print(OUT / "Guion-Exposicion-B4.md")
print(OUT / "Estrategia-Negociacion-B4.md")
