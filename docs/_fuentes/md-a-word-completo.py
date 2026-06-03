#!/usr/bin/env python3
# Conversor md -> docx con soporte de encabezados, prosa, listas, TABLAS y bloques de codigo.
import re, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC, OUT = sys.argv[1], sys.argv[2]
doc = Document()
s = doc.sections[0]
s.page_width = Cm(21); s.page_height = Cm(29.7)
s.top_margin = s.bottom_margin = Cm(1.9); s.left_margin = s.right_margin = Cm(1.9)
doc.styles["Normal"].font.name = "Calibri"; doc.styles["Normal"].font.size = Pt(10.5)

def clean(s): return s.replace("**", "").replace("`", "")
def shade_cell(c, h):
    tcPr=c._tc.get_or_add_tcPr(); e=OxmlElement("w:shd")
    e.set(qn("w:val"),"clear"); e.set(qn("w:color"),"auto"); e.set(qn("w:fill"),h); tcPr.append(e)
def shade_para(p,h):
    pPr=p._p.get_or_add_pPr(); e=OxmlElement("w:shd")
    e.set(qn("w:val"),"clear"); e.set(qn("w:color"),"auto"); e.set(qn("w:fill"),h); pPr.append(e)
    b=OxmlElement("w:pBdr")
    for ed in("top","bottom","left","right"):
        x=OxmlElement(f"w:{ed}"); x.set(qn("w:val"),"single"); x.set(qn("w:sz"),"4")
        x.set(qn("w:space"),"4"); x.set(qn("w:color"),"D9D9D9"); b.append(x)
    pPr.append(b)
def cell(c,t,bold=False,white=False):
    c.text=""; r=c.paragraphs[0].add_run(clean(t)); r.bold=bold; r.font.size=Pt(9.5)
    if white: r.font.color.rgb=RGBColor(0xFF,0xFF,0xFF)
def prose(t,italic=False):
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(5)
    for seg in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)",t):
        if not seg: continue
        if seg.startswith("**") and seg.endswith("**"): r=p.add_run(seg[2:-2]); r.bold=True
        elif seg.startswith("`") and seg.endswith("`"):
            r=p.add_run(seg[1:-1]); r.font.name="Consolas"; r._element.rPr.rFonts.set(qn("w:cs"),"Consolas"); r.font.size=Pt(9.5)
        else: r=p.add_run(seg)
        if italic: r.italic=True
def bullet(t):
    p=doc.add_paragraph(style="List Bullet")
    for seg in re.split(r"(\*\*[^*]+\*\*|`[^`]+`)",t):
        if not seg: continue
        if seg.startswith("**"): r=p.add_run(seg[2:-2]); r.bold=True
        elif seg.startswith("`"): r=p.add_run(seg[1:-1]); r.font.name="Consolas"; r._element.rPr.rFonts.set(qn("w:cs"),"Consolas"); r.font.size=Pt(9.5)
        else: p.add_run(seg)
def code(lines):
    p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(4); p.paragraph_format.space_after=Pt(8)
    p.paragraph_format.left_indent=Cm(0.2); shade_para(p,"F4F5F7")
    for i,ln in enumerate(lines):
        r=p.add_run(ln if ln else " "); r.font.name="Consolas"; r._element.rPr.rFonts.set(qn("w:cs"),"Consolas")
        r.font.size=Pt(8.4); r.font.color.rgb=RGBColor(0x1A,0x1A,0x1A)
        if i<len(lines)-1: r.add_break()
def table(rows):
    hdr=[c.strip() for c in rows[0].strip("|").split("|")]
    body=[[c.strip() for c in r.strip("|").split("|")] for r in rows[2:]]
    t=doc.add_table(rows=1,cols=len(hdr)); t.style="Table Grid"; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for j,h in enumerate(hdr): cell(t.rows[0].cells[j],h,bold=True,white=True); shade_cell(t.rows[0].cells[j],"2E6DA4")
    for i,row in enumerate(body):
        cs=t.add_row().cells
        for j,v in enumerate(row):
            if j<len(cs): cell(cs[j],v,bold=(j==0))
        if i%2==1:
            for c in cs: shade_cell(c,"EFF4F9")
    doc.add_paragraph()

lines=open(SRC,encoding="utf-8").read().split("\n")
i=0; cb=None
while i<len(lines):
    ln=lines[i]
    if ln.startswith("```"):
        if cb is None: cb=[]
        else: code(cb); cb=None
        i+=1; continue
    if cb is not None: cb.append(ln); i+=1; continue
    if ln.startswith("|"):
        blk=[]
        while i<len(lines) and lines[i].startswith("|"): blk.append(lines[i]); i+=1
        if len(blk)>=2: table(blk)
        continue
    m=re.match(r"^(#{1,4})\s+(.*)$",ln)
    if m:
        h=len(m.group(1)); doc.add_heading(m.group(2).strip(), level=min(h-1,9)); i+=1; continue
    if ln.startswith("> "): prose(ln[2:].strip(),italic=True)
    elif ln.startswith("- "): bullet(ln[2:].strip())
    elif ln.strip() in("","---"): pass
    else: prose(ln.strip())
    i+=1
doc.save(OUT)
print("OK ->",OUT)
