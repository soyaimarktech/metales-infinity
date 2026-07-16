# -*- coding: utf-8 -*-
"""Genera el entregable de diagnóstico para Metales Infinity en formato Word (.docx)."""
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ---------- Paleta de marca AImarktech ----------
AZUL       = RGBColor(0x1B, 0x2A, 0x4A)   # azul profundo (titulos)
AZUL_MED   = RGBColor(0x2E, 0x5B, 0xAA)   # azul medio (subtitulos)
DORADO     = RGBColor(0xC8, 0x9B, 0x3C)   # acento dorado
GRIS       = RGBColor(0x44, 0x44, 0x44)   # texto
GRIS_CLARO = RGBColor(0x77, 0x77, 0x77)
BLANCO     = RGBColor(0xFF, 0xFF, 0xFF)
ROJO       = RGBColor(0xB0, 0x2A, 0x2A)

AZUL_HEX   = "1B2A4A"
AZULM_HEX  = "2E5BAA"
DORADO_HEX = "C89B3C"
GRISF_HEX  = "F2F4F8"   # fondo suave de tablas
ROJO_HEX   = "F7E9E9"

doc = Document()

# Margenes
for s in doc.sections:
    s.top_margin = Inches(0.8)
    s.bottom_margin = Inches(0.8)
    s.left_margin = Inches(0.9)
    s.right_margin = Inches(0.9)

# Fuente base
normal = doc.styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(11)
normal.font.color.rgb = GRIS


def set_cell_bg(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


def set_cell_text(cell, text, bold=False, color=GRIS, size=10.5, align="left", white=False):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = {"left": WD_ALIGN_PARAGRAPH.LEFT,
                   "center": WD_ALIGN_PARAGRAPH.CENTER,
                   "right": WD_ALIGN_PARAGRAPH.RIGHT}[align]
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    run.font.name = "Calibri"
    run.font.color.rgb = BLANCO if white else color
    return p


def add_space(pts=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.space_before = Pt(0)
    p.add_run().font.size = Pt(pts)


def heading(text, color=AZUL, size=16, space_before=14, rule=True):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.name = "Calibri"
    if rule:
        # linea inferior
        pPr = p._p.get_or_add_pPr()
        pbdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        bottom.set(qn("w:val"), "single")
        bottom.set(qn("w:sz"), "6")
        bottom.set(qn("w:space"), "4")
        bottom.set(qn("w:color"), DORADO_HEX)
        pbdr.append(bottom)
        pPr.append(pbdr)
    return p


def subheading(text, color=AZUL_MED, size=12.5):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(size)
    run.font.color.rgb = color
    return p


def body(text, size=11, space_after=6, italic=False, color=GRIS):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.italic = italic
    run.font.color.rgb = color
    return p


def bullet(text, bold_prefix=None):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    if bold_prefix:
        r = p.add_run(bold_prefix)
        r.bold = True
        r.font.color.rgb = AZUL
        r.font.size = Pt(11)
    r2 = p.add_run(text)
    r2.font.size = Pt(11)
    r2.font.color.rgb = GRIS
    return p


def styled_table(headers, rows, header_bg=AZUL_HEX, zebra=GRISF_HEX, widths=None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        set_cell_bg(hdr[i], header_bg)
        set_cell_text(hdr[i], h, bold=True, white=True, size=10.5,
                      align="left" if i == 0 else "center")
    for r_idx, row in enumerate(rows):
        cells = table.add_row().cells
        for i, val in enumerate(row):
            if zebra and r_idx % 2 == 1:
                set_cell_bg(cells[i], zebra)
            set_cell_text(cells[i], val, bold=(i == 0), size=10.5,
                          align="left" if i == 0 else "center",
                          color=AZUL if i == 0 else GRIS)
    if widths:
        for row in table.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Inches(w)
    return table


def callout(text, bg_hex=GRISF_HEX, border_hex=DORADO_HEX, text_color=AZUL, bold=True, size=11.5):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.rows[0].cells[0]
    set_cell_bg(cell, bg_hex)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    run.font.color.rgb = text_color
    # borde izquierdo grueso
    tcPr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), "24")
    left.set(qn("w:space"), "0")
    left.set(qn("w:color"), border_hex)
    borders.append(left)
    tcPr.append(borders)
    # padding
    for m in ("top", "bottom", "left", "right"):
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), "120")
        node.set(qn("w:type"), "dxa")
        tcMar = tcPr.find(qn("w:tcMar"))
        if tcMar is None:
            tcMar = OxmlElement("w:tcMar")
            tcPr.append(tcMar)
        tcMar.append(node)
    add_space(4)
    return table


# ============================================================
# PORTADA
# ============================================================
add_space(60)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("AIMARKTECH")
r.bold = True
r.font.size = Pt(20)
r.font.color.rgb = AZUL
p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = p2.add_run("IA  ·  Marketing  ·  Mentalidad Empresarial")
r2.font.size = Pt(11)
r2.font.color.rgb = DORADO
r2.bold = True

add_space(50)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("DIAGNÓSTICO ESTRATÉGICO")
r.bold = True
r.font.size = Pt(30)
r.font.color.rgb = AZUL

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("de tu negocio")
r.font.size = Pt(16)
r.font.color.rgb = GRIS_CLARO

add_space(30)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("METALES INFINITY")
r.bold = True
r.font.size = Pt(22)
r.font.color.rgb = AZUL_MED

add_space(60)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Preparado para:  Gael")
r.font.size = Pt(12)
r.font.color.rgb = GRIS
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Preparado por:  AImarktech")
r.font.size = Pt(12)
r.font.color.rgb = GRIS
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Fecha: __________________   ·   Documento confidencial")
r.font.size = Pt(10)
r.font.color.rgb = GRIS_CLARO

doc.add_page_break()

# ============================================================
# 1. UNA CONVERSACIÓN HONESTA (INTRO)
# ============================================================
heading("Antes de empezar")
body("Gael, este documento no es una propuesta de \u201cposts bonitos\u201d ni una lista de servicios. "
     "Es el resultado de analizar tu negocio por dentro, con tus propias palabras y tus propios números. "
     "La meta es que veas con claridad qué está funcionando, qué te está frenando y hacia dónde puede crecer "
     "Metales Infinity.")
callout("Tu negocio NO está mal. Tienes lo más difícil: un buen producto, clientes que regresan solos "
        "y calidad que gana a la competencia. El problema es otro… y tiene solución.")

# ============================================================
# 2. RADIOGRAFÍA
# ============================================================
heading("1. Radiografía de tu negocio")
body("Esto es lo que dicen los números que compartiste:")
styled_table(
    ["Indicador", "Situación actual", "Qué significa"],
    [
        ["Capacidad usada", "40 de 120 piezas/día (33%)", "Puedes triplicar sin comprar maquinaria"],
        ["Tiempo en ventas", "~6 h/día en mensajes", "El negocio depende de ti"],
        ["Pedidos por mes", "Mes bajo ~8 · Mes alto 60", "Mucha volatilidad; vives de rachas"],
        ["Ticket común", "$3,000 por juego de 20", "Márgenes sanos, espacio para volumen"],
        ["Recompra", "Pines c/15 días · Sellos c/30-45", "Clientes recurrentes sin seguimiento"],
        ["Mercado", "80% nacional / 20% EE.UU.", "El extranjero te compra casi solo"],
    ],
    widths=[1.6, 2.3, 2.7],
)

add_space(6)
subheading("La foto real")
body("Metales Infinity es un negocio rentable atrapado en su dueño. Estás operando a un tercio de tu "
     "capacidad porque el único motor de ventas, atención y logística eres tú.")
callout("Tu negocio está frenado porque todo depende de ti.",
        bg_hex=AZUL_HEX, border_hex=DORADO_HEX, text_color=BLANCO, size=13.5)

# ============================================================
# 3. HALLAZGOS POR PILAR
# ============================================================
heading("2. Qué encontramos (por áreas)")

subheading("🧠 Mentalidad y visión")
bullet("Hoy operas más como artesano-empleado que como dueño: si faltas un día, se detienen las ventas y los envíos.",
       )
bullet("Tu visión (marca nacional e internacional, automatizar) es correcta, pero choca con una realidad sin sistemas.")
bullet("El miedo a delegar no es el problema: el problema es que aún no hay un sistema que se pueda delegar.")

subheading("🤖 Tecnología y procesos")
bullet("Se te van ~6 horas al día contestando mensajes en WhatsApp y Messenger, de forma manual.")
bullet("Los pedidos se llevan en libreta: no hay forma de saber cuántos cotizaron y no compraron.")
bullet("No hay pago automático ni anticipo: produces con riesgo.")
bullet("Tienes 5 catálogos, pero ninguno digital que el cliente pueda ver y elegir con precios.")

subheading("📈 Marketing y crecimiento")
bullet("La publicidad pagada ya te funcionó (+10% en ventas)… y hoy está apagada, con capacidad de sobra.")
bullet("Tienes nichos clarísimos sin trabajar por separado: ganaderos, talabarterías, calzado y piel, "
       "panaderías y restaurantes.")
bullet("Tus diferenciadores (calidad de corte, soldadura, variedad) son reales, pero invisibles: solo existe "
       "un Facebook, sin marca ni narrativa.")

# ============================================================
# 4. TECHO DE CRISTAL
# ============================================================
heading("3. El freno que hay que hablar con honestidad")
body("Para vender en Estados Unidos hoy envías todo como \u201cregalo\u201d, porque el negocio no está dado de "
     "alta en Hacienda y no puedes comprobar facturas. Por eso la aduana detiene paquetes.")
callout("No existe una marca internacional sin una base fiscal. Es el freno #1 de tu visión a 3 años, "
        "y forma parte del camino que te proponemos (con apoyo de un contador aliado).",
        bg_hex=ROJO_HEX, border_hex="B02A2A", text_color=ROJO)

# ============================================================
# 5. PRIORIDADES
# ============================================================
heading("4. Por dónde empezar (prioridades)")
styled_table(
    ["#", "Prioridad", "Impacto"],
    [
        ["1", "Liberarte del chat: asistente con IA + catálogo digital + pago automático", "Alto / inmediato"],
        ["2", "Sistema de pedidos y seguimiento (CRM) que reemplace la libreta", "Alto"],
        ["3", "Reactivar publicidad segmentada por nicho para llenar tu capacidad", "Alto"],
        ["4", "Máquina de recompra (pines cada 15 días, sellos cada mes)", "Medio"],
        ["5", "Marca e identidad: contar tu diferenciador", "Medio"],
        ["6", "Ruta de formalización fiscal para abrir EE.UU.", "Estratégico"],
    ],
    widths=[0.5, 4.4, 1.7],
)

# ============================================================
# 6. QUÉ GANAS
# ============================================================
heading("5. Qué gana Metales Infinity")
bullet("Recuperas 3 a 4 horas al día hoy perdidas en el celular.", bold_prefix="⏱  ")
bullet("Más pedidos y menos meses flojos, aprovechando la capacidad que ya tienes.", bold_prefix="📈  ")
bullet("Clientes que regresan solos, ahora con seguimiento automático.", bold_prefix="🔁  ")
bullet("Tiempo para crear piezas nuevas y dirigir tu negocio.", bold_prefix="🧠  ")
bullet("Un camino real hacia la marca nacional e internacional que quieres.", bold_prefix="🌎  ")

# ============================================================
# 7. SIGUIENTE PASO
# ============================================================
heading("6. El siguiente paso")
body("Tu negocio ya te mostró hasta dónde puede llegar solo. El siguiente paso es construir el sistema "
     "que venda, atienda y dé seguimiento por ti, para que vuelvas a lo que te gusta: crear.")
callout("Agendemos una reunión de 20 minutos para mostrarte el plan completo por fases.",
        bg_hex=AZUL_HEX, border_hex=DORADO_HEX, text_color=BLANCO, size=12.5)

add_space(10)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("AImarktech  ·  soyaimarktech.netlify.app  ·  WhatsApp: ______________")
r.font.size = Pt(10)
r.font.color.rgb = GRIS_CLARO
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("\u201cPrimero trabajamos en el empresario, después en el negocio.\u201d")
r.italic = True
r.font.size = Pt(10.5)
r.font.color.rgb = DORADO

import os
out_dir = "/projects/sandbox/metales-infinity/entregables"
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "Diagnostico-Metales-Infinity.docx")
doc.save(out_path)
print("Documento generado:", out_path)
print("Tamaño:", os.path.getsize(out_path), "bytes")
