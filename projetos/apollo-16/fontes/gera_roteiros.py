"""Gera roteiros/podcast e roteiros/video em .docx e .pdf a partir dos .md.
Uso: python3 fontes/gera_roteiros.py"""
import re
from pathlib import Path
from xml.sax.saxutils import escape
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate

ROT = Path(__file__).resolve().parent.parent / "roteiros"
FONTES = Path("/usr/share/fonts")


def curvas(t):
    """Aspas retas viram curvas."""
    return re.sub(r'"([^"]*)"', "\u201c\\1\u201d", t)


def le(nome):
    blocos = [b.strip() for b in (ROT / f"{nome}.md").read_text().split("\n\n") if b.strip()]
    assert blocos[0].startswith("# ")
    return curvas(blocos[0][2:]), [curvas(" ".join(b.split())) for b in blocos[1:]]


def campo_pagina(par):
    r = par.add_run()
    for tipo, txt in (("begin", None), (None, "PAGE"), ("end", None)):
        if tipo:
            e = OxmlElement("w:fldChar")
            e.set(qn("w:fldCharType"), tipo)
        else:
            e = OxmlElement("w:instrText")
            e.text = txt
        r._r.append(e)
    r.font.size = Pt(10)


def docx(nome, titulo, pars):
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2.5)
    n = d.styles["Normal"]
    n.font.name, n.font.size = "Liberation Serif", Pt(12)
    n.element.rPr.rFonts.set(qn("w:eastAsia"), "Liberation Serif")
    lang = OxmlElement("w:lang")
    lang.set(qn("w:val"), "pt-BR")
    n.element.rPr.append(lang)
    n.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    n.paragraph_format.space_after = Pt(8)
    h = d.styles["Heading 1"]
    h.font.name, h.font.size, h.font.bold = "Liberation Serif", Pt(18), True
    rf = h.element.rPr.rFonts
    for a in list(rf.attrib):
        if "Theme" in a:
            del rf.attrib[a]
    rf.set(qn("w:hAnsi"), "Liberation Serif")
    h.font.color.rgb = RGBColor(0, 0, 0)
    h.paragraph_format.space_before, h.paragraph_format.space_after = Pt(0), Pt(18)
    d.add_heading(titulo, 1)
    for p in pars:
        d.add_paragraph(p)
    f = s.footer.paragraphs[0]
    f.alignment = WD_ALIGN_PARAGRAPH.CENTER
    campo_pagina(f)
    d.core_properties.title, d.core_properties.author = titulo, "Space Today"
    d.core_properties.comments = ""
    d.core_properties.language = "pt-BR"
    d.save(ROT / f"{nome}.docx")


def pdf(nome, titulo, pars):
    for apelido, arq in (("Serif", "LiberationSerif-Regular.ttf"), ("SerifB", "LiberationSerif-Bold.ttf")):
        pdfmetrics.registerFont(TTFont(apelido, str(next(FONTES.rglob(arq)))))
    corpo = ParagraphStyle("c", fontName="Serif", fontSize=12, leading=18, spaceAfter=8, alignment=TA_LEFT,
                           allowWidows=0, allowOrphans=0)
    tit = ParagraphStyle("t", fontName="SerifB", fontSize=18, leading=23, spaceAfter=18)

    def rodape(c, doc):
        c.setFont("Serif", 10)
        c.drawCentredString(A4[0] / 2, 1.4 * cm, str(doc.page))

    m = 2.5 * cm
    doc = SimpleDocTemplate(str(ROT / f"{nome}.pdf"), pagesize=A4, leftMargin=m, rightMargin=m, topMargin=m,
                            bottomMargin=m, title=titulo, author="Space Today", lang="pt-BR")
    doc.build([Paragraph(escape(titulo), tit)] + [Paragraph(escape(p), corpo) for p in pars],
              onFirstPage=rodape, onLaterPages=rodape)


for nome in ("podcast", "video"):
    t, ps = le(nome)
    docx(nome, t, ps)
    pdf(nome, t, ps)
    print(nome, len(ps), "parágrafos")
