#!/usr/bin/env python3
# Convierte el .md (con tablas) de la guia no tecnica a .docx.
import re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = "/tmp/sigem_doc/SIGEM-guia-no-tecnica-completa.md"
OUT = "/tmp/sigem_doc/SIGEM-guia-no-tecnica-completa.docx"
GRIS = RGBColor(0x55, 0x55, 0x55)

doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21); sec.page_height = Cm(29.7)
sec.top_margin = sec.bottom_margin = Cm(2)
sec.left_margin = sec.right_margin = Cm(2)
doc.styles["Normal"].font.name = "Calibri"
doc.styles["Normal"].font.size = Pt(11)

def clean(s):  # quita marcadores markdown simples
    return s.replace("**", "").replace("`", "")

def shade(cell, hexc):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexc)
    tcPr.append(shd)

def set_cell(cell, text, bold=False, white=False):
    cell.text = ""
    p = cell.paragraphs[0]
    r = p.add_run(clean(text)); r.bold = bold; r.font.size = Pt(10)
    if white: r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

def add_prose(text, italic=False):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(6)
    for seg in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", text):
        if not seg: continue
        if seg.startswith("**") and seg.endswith("**"):
            r = p.add_run(seg[2:-2]); r.bold = True
        elif seg.startswith("`") and seg.endswith("`"):
            r = p.add_run(seg[1:-1])
        else:
            r = p.add_run(seg)
        if italic: r.italic = True

def add_table(rows):
    header = [c.strip() for c in rows[0].strip("|").split("|")]
    body = [[c.strip() for c in r.strip("|").split("|")] for r in rows[2:]]
    t = doc.add_table(rows=1, cols=len(header)); t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for j, h in enumerate(header):
        set_cell(t.rows[0].cells[j], h, bold=True, white=True); shade(t.rows[0].cells[j], "2E6DA4")
    for i, row in enumerate(body):
        cells = t.add_row().cells
        for j, val in enumerate(row):
            set_cell(cells[j], val, bold=(j == 0))
        if i % 2 == 1:
            for c in cells: shade(c, "EFF4F9")
    doc.add_paragraph()

lines = open(SRC, encoding="utf-8").read().split("\n")
i = 0
while i < len(lines):
    ln = lines[i]
    if ln.startswith("|"):                       # tabla: juntar lineas contiguas
        block = []
        while i < len(lines) and lines[i].startswith("|"):
            block.append(lines[i]); i += 1
        add_table(block); continue
    if ln.startswith("# "):    doc.add_heading(ln[2:].strip(), level=0)
    elif ln.startswith("## "): doc.add_heading(ln[3:].strip(), level=1)
    elif ln.startswith("### "):doc.add_heading(ln[4:].strip(), level=2)
    elif ln.startswith("> "):  add_prose(ln[2:].strip(), italic=True)
    elif ln.startswith("- "):
        p = doc.add_paragraph(style="List Bullet")
        for seg in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", ln[2:].strip()):
            if not seg: continue
            if seg.startswith("**"): r = p.add_run(seg[2:-2]); r.bold = True
            elif seg.startswith("`"): p.add_run(seg[1:-1])
            else: p.add_run(seg)
    elif ln.strip() == "":     pass
    else:                      add_prose(ln.strip())
    i += 1

doc.save(OUT)
print("OK ->", OUT)
