#!/usr/bin/env python3
# Convierte el .md de pseudocódigo a .docx (bloques de código monoespaciados y sombreados).
import re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = "/tmp/sigem_doc/SIGEM-pseudocodigo-completo.md"
OUT = "/tmp/sigem_doc/SIGEM-pseudocodigo-completo.docx"

doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21); sec.page_height = Cm(29.7)
sec.top_margin = sec.bottom_margin = Cm(1.8)
sec.left_margin = sec.right_margin = Cm(1.8)
doc.styles["Normal"].font.name = "Calibri"
doc.styles["Normal"].font.size = Pt(10.5)

def shade_para(p, hexc):
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexc)
    pPr.append(shd)
    # borde sutil
    pBdr = OxmlElement("w:pBdr")
    for edge in ("top", "bottom", "left", "right"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4")
        e.set(qn("w:space"), "4"); e.set(qn("w:color"), "D9D9D9")
        pBdr.append(e)
    pPr.append(pBdr)

def add_code_block(lines):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.left_indent = Cm(0.2)
    shade_para(p, "F4F5F7")
    for i, ln in enumerate(lines):
        r = p.add_run(ln if ln else " ")
        r.font.name = "Consolas"
        r._element.rPr.rFonts.set(qn("w:cs"), "Consolas")
        r.font.size = Pt(8.6)
        r.font.color.rgb = RGBColor(0x1A, 0x1A, 0x1A)
        if i < len(lines) - 1:
            r.add_break()

def add_prose(text):
    # parsea **negrita** e `inline`
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    for seg in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", text):
        if not seg:
            continue
        if seg.startswith("**") and seg.endswith("**"):
            r = p.add_run(seg[2:-2]); r.bold = True
        elif seg.startswith("`") and seg.endswith("`"):
            r = p.add_run(seg[1:-1]); r.font.name = "Consolas"
            r._element.rPr.rFonts.set(qn("w:cs"), "Consolas"); r.font.size = Pt(9.5)
        else:
            p.add_run(seg)

lines = open(SRC, encoding="utf-8").read().split("\n")
i = 0
code = None
while i < len(lines):
    ln = lines[i]
    if ln.startswith("```"):
        if code is None:
            code = []
        else:
            add_code_block(code); code = None
        i += 1; continue
    if code is not None:
        code.append(ln); i += 1; continue
    if ln.startswith("# "):
        doc.add_heading(ln[2:].strip(), level=0)
    elif ln.startswith("## "):
        doc.add_heading(ln[3:].strip(), level=1)
    elif ln.startswith("### "):
        doc.add_heading(ln[4:].strip(), level=2)
    elif ln.startswith("> "):
        add_prose("_" + ln[2:].strip() + "_")
    elif ln.startswith("- "):
        p = doc.add_paragraph(style="List Bullet")
        for seg in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)", ln[2:].strip()):
            if not seg: continue
            if seg.startswith("**"): r = p.add_run(seg[2:-2]); r.bold = True
            elif seg.startswith("`"):
                r = p.add_run(seg[1:-1]); r.font.name = "Consolas"
                r._element.rPr.rFonts.set(qn("w:cs"), "Consolas"); r.font.size = Pt(9.5)
            else: p.add_run(seg)
    elif ln.strip() == "---":
        pass
    elif ln.strip() == "":
        pass
    else:
        add_prose(ln.strip())
    i += 1

doc.save(OUT)
print("OK ->", OUT)
