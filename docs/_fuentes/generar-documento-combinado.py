#!/usr/bin/env python3
# Documento UNICO: guia (sin tecnicismos) + diagramas + anexo de pseudocodigo.
import re, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

DOCS = "/home/user/SIGUEM_V10/docs"
DIAG = DOCS + "/diagramas"
GUIA = DOCS + "/guia-no-tecnica.md"
PSEUDO = DOCS + "/pseudocodigo.md"
OUT_DOCX = DOCS + "/documentacion-completa.docx"
OUT_MD = DOCS + "/documentacion-completa.md"
GRIS = RGBColor(0x55, 0x55, 0x55); AZUL = RGBColor(0x17, 0x3A, 0x5E)

# Diagramas a insertar tras ciertos titulos de la guia
IMG = {
    "1. La idea general": ("01_concepto.png", "Al registrar un evento, el programa actualiza tres cosas por ti."),
    "4. Cuando un equipo falla: el camino de una reparación": ("02_correctivo.png", "Las tres etapas de un caso de reparación."),
    "6. Cómo se decide el estado del equipo": ("03_estados.png", "Los estados del equipo y qué los hace cambiar."),
    "7. Borrador, oficial, corregir y anular": ("04_registro.png", "La vida de un registro: borrador, oficial, corregir o anular."),
    "8. Qué pasa cuando anulas un evento": ("05_anular.png", "Al anular, el programa revierte automáticamente los efectos."),
}

doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21); sec.page_height = Cm(29.7)
sec.top_margin = sec.bottom_margin = Cm(2); sec.left_margin = sec.right_margin = Cm(2)
doc.styles["Normal"].font.name = "Calibri"; doc.styles["Normal"].font.size = Pt(11)

def clean(s): return s.replace("**", "").replace("`", "")

def shade_cell(cell, hexc):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexc)
    tcPr.append(shd)

def shade_para(p, hexc):
    pPr = p._p.get_or_add_pPr(); shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexc)
    pPr.append(shd)
    pBdr = OxmlElement("w:pBdr")
    for edge in ("top", "bottom", "left", "right"):
        e = OxmlElement(f"w:{edge}"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4")
        e.set(qn("w:space"), "4"); e.set(qn("w:color"), "D9D9D9"); pBdr.append(e)
    pPr.append(pBdr)

def set_cell(cell, text, bold=False, white=False):
    cell.text = ""; r = cell.paragraphs[0].add_run(clean(text))
    r.bold = bold; r.font.size = Pt(10)
    if white: r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

def prose(text, italic=False):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(6)
    for seg in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", text):
        if not seg: continue
        if seg.startswith("**") and seg.endswith("**"): r = p.add_run(seg[2:-2]); r.bold = True
        elif seg.startswith("`") and seg.endswith("`"): r = p.add_run(seg[1:-1])
        else: r = p.add_run(seg)
        if italic: r.italic = True

def bullet(text):
    p = doc.add_paragraph(style="List Bullet")
    for seg in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", text):
        if not seg: continue
        if seg.startswith("**"): r = p.add_run(seg[2:-2]); r.bold = True
        elif seg.startswith("`"): p.add_run(seg[1:-1])
        else: p.add_run(seg)

def code_block(lines):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(8); p.paragraph_format.left_indent = Cm(0.2)
    shade_para(p, "F4F5F7")
    for i, ln in enumerate(lines):
        r = p.add_run(ln if ln else " "); r.font.name = "Consolas"
        r._element.rPr.rFonts.set(qn("w:cs"), "Consolas"); r.font.size = Pt(8.6)
        r.font.color.rgb = RGBColor(0x1A, 0x1A, 0x1A)
        if i < len(lines) - 1: r.add_break()

def table(rows):
    header = [c.strip() for c in rows[0].strip("|").split("|")]
    body = [[c.strip() for c in r.strip("|").split("|")] for r in rows[2:]]
    t = doc.add_table(rows=1, cols=len(header)); t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for j, h in enumerate(header):
        set_cell(t.rows[0].cells[j], h, bold=True, white=True); shade_cell(t.rows[0].cells[j], "2E6DA4")
    for i, row in enumerate(body):
        cells = t.add_row().cells
        for j, val in enumerate(row): set_cell(cells[j], val, bold=(j == 0))
        if i % 2 == 1:
            for c in cells: shade_cell(c, "EFF4F9")
    doc.add_paragraph()

def figura(path, caption):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path, width=Cm(15.5))
    c = doc.add_paragraph(); c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = c.add_run(caption); r.italic = True; r.font.size = Pt(9); r.font.color.rgb = GRIS
    c.paragraph_format.space_after = Pt(10)

def render_md(path, base_offset=1, skip_title=True, images=None):
    images = images or {}
    lines = open(path, encoding="utf-8").read().split("\n")
    i = 0; code = None
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```"):
            if code is None: code = []
            else: code_block(code); code = None
            i += 1; continue
        if code is not None: code.append(ln); i += 1; continue
        if ln.startswith("|"):
            blk = []
            while i < len(lines) and lines[i].startswith("|"): blk.append(lines[i]); i += 1
            table(blk); continue
        m = re.match(r"^(#{1,4})\s+(.*)$", ln)
        if m:
            h = len(m.group(1)); txt = m.group(2).strip()
            if h == 1 and skip_title: i += 1; continue
            doc.add_heading(txt, level=min(h - 1 + base_offset, 9))
            if txt in images:
                fn, cap = images[txt]; figura(DIAG + "/" + fn, cap)
            i += 1; continue
        if ln.startswith("> "): prose(ln[2:].strip(), italic=True)
        elif ln.startswith("- "): bullet(ln[2:].strip())
        elif ln.strip() in ("", "---"): pass
        else: prose(ln.strip())
        i += 1

# -------- Portada --------
doc.add_heading("SIGEM · Documentación completa", level=0)
s = doc.add_paragraph(); r = s.add_run("Gestión de Equipos Críticos HHHA"); r.font.size = Pt(13); r.italic = True; r.font.color.rgb = AZUL
d = doc.add_paragraph(); r = d.add_run("Junio de 2026"); r.font.size = Pt(10); r.font.color.rgb = GRIS
doc.add_paragraph()
prose("Este documento reúne, en un solo lugar: **(1)** la guía de uso en lenguaje sencillo, **(2)** los diagramas del funcionamiento y **(3)** el anexo técnico con el pseudocódigo del núcleo.")
doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

# -------- Parte 1: Guia + diagramas --------
doc.add_heading("Parte 1 — Guía de funcionamiento (sin tecnicismos)", level=1)
render_md(GUIA, base_offset=1, skip_title=True, images=IMG)

# -------- Vista de conjunto (diagrama unificado) --------
doc.add_heading("Vista de conjunto", level=2)
prose("El siguiente diagrama conecta los tres mundos en una sola vista: cómo un evento alimenta el estado del equipo, los casos de reparación y los pendientes.")
figura(DIAG + "/06_flujo_unificado.png", "Flujo unificado: un evento alimenta el estado, los casos y los pendientes.")

# -------- Parte 2: Anexo tecnico --------
doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
doc.add_heading("Parte 2 — Anexo técnico: pseudocódigo del núcleo", level=1)
prose("Para perfil técnico. Describe la lógica de negocio (motor `hhha-core.js`) en pseudocódigo neutro.", italic=True)
render_md(PSEUDO, base_offset=1, skip_title=True)

doc.save(OUT_DOCX)

# -------- Version Markdown combinada --------
def md_guide_with_images():
    out = []
    for ln in open(GUIA, encoding="utf-8").read().split("\n"):
        out.append(ln)
        m = re.match(r"^##\s+(.*)$", ln)
        if m and m.group(1).strip() in IMG:
            fn, cap = IMG[m.group(1).strip()]
            out.append(""); out.append(f"![{cap}](diagramas/{fn})"); out.append(f"*{cap}*")
    return "\n".join(out)

pseudo_body = "\n".join(open(PSEUDO, encoding="utf-8").read().split("\n")[1:])  # sin su titulo #
combined = []
combined.append("# SIGEM · Documentación completa")
combined.append("")
combined.append("> Gestión de Equipos Críticos HHHA · Junio de 2026. Reúne la guía sencilla, los diagramas y el anexo de pseudocódigo.")
combined.append("")
combined.append("# Parte 1 — Guía de funcionamiento (sin tecnicismos)")
combined.append("")
combined.append(md_guide_with_images())
combined.append("")
combined.append("## Vista de conjunto")
combined.append("")
combined.append("![Flujo unificado](diagramas/06_flujo_unificado.png)")
combined.append("*Flujo unificado: un evento alimenta el estado, los casos y los pendientes.*")
combined.append("")
combined.append("---")
combined.append("")
combined.append("# Parte 2 — Anexo técnico: pseudocódigo del núcleo")
combined.append("")
combined.append(pseudo_body)
open(OUT_MD, "w", encoding="utf-8").write("\n".join(combined))

print("OK ->", OUT_DOCX, "|", OUT_MD)
