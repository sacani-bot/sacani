"""Escrita dos entregáveis em DOCX e PDF, a partir do mesmo texto."""

from __future__ import annotations

import re
from pathlib import Path

_RE_TITULO = re.compile(r"^(#{1,4})\s+(.*)$")
_RE_LISTA = re.compile(r"^\s*[-*+]\s+(.*)$")
_RE_NUMERADA = re.compile(r"^\s*\d+[.)]\s+(.*)$")
_RE_NEGRITO = re.compile(r"\*\*(.+?)\*\*")


def _limpar(texto: str) -> str:
    return _RE_NEGRITO.sub(r"\1", texto or "").replace("*", "").strip()


def analisar(texto: str) -> list[tuple[str, str]]:
    """Converte o texto em pares `(tipo, conteúdo)`."""
    blocos = []
    for linha in (texto or "").replace("\r", "").split("\n"):
        crua = linha.strip()
        if not crua:
            continue
        if (t := _RE_TITULO.match(crua)):
            blocos.append((f"h{len(t.group(1))}", _limpar(t.group(2))))
        elif (t := _RE_LISTA.match(crua)):
            blocos.append(("lista", _limpar(t.group(1))))
        elif (t := _RE_NUMERADA.match(crua)):
            blocos.append(("numerada", _limpar(t.group(1))))
        else:
            blocos.append(("paragrafo", _limpar(crua)))
    return [(t, c) for t, c in blocos if c]


def contar_palavras(texto: str) -> int:
    limpo = " ".join(c for _, c in analisar(texto))
    return len([p for p in limpo.split() if any(ch.isalnum() for ch in p)])


def escrever_docx(titulo: str, texto: str, destino: Path) -> Path:
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Pt

    documento = Document()
    normal = documento.styles["Normal"]
    normal.font.name, normal.font.size = "Calibri", Pt(11.5)
    normal.paragraph_format.space_after = Pt(10)
    normal.paragraph_format.line_spacing = 1.25

    documento.add_heading(titulo, level=0)
    for tipo, conteudo in analisar(texto):
        if tipo.startswith("h"):
            documento.add_heading(conteudo, level=min(int(tipo[1:]), 4))
        elif tipo == "lista":
            documento.add_paragraph(conteudo, style="List Bullet")
        elif tipo == "numerada":
            documento.add_paragraph(conteudo, style="List Number")
        else:
            documento.add_paragraph(conteudo).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    destino.parent.mkdir(parents=True, exist_ok=True)
    documento.save(str(destino))
    return destino


def escrever_pdf(titulo: str, texto: str, destino: Path) -> Path:
    from reportlab.lib.enums import TA_JUSTIFY
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import cm
    from reportlab.platypus import (ListFlowable, ListItem, Paragraph,
                                    SimpleDocTemplate, Spacer)

    base = getSampleStyleSheet()
    corpo = ParagraphStyle("corpo", parent=base["BodyText"], fontName="Helvetica",
                           fontSize=11, leading=16, alignment=TA_JUSTIFY, spaceAfter=8)
    titulos = {f"h{n}": ParagraphStyle(f"t{n}", parent=base["Heading1"],
                                       fontName="Helvetica-Bold", fontSize=tam,
                                       leading=tam + 4, spaceBefore=16, spaceAfter=8)
               for n, tam in ((1, 17), (2, 15), (3, 13), (4, 12))}
    capa = ParagraphStyle("capa", parent=base["Title"], fontName="Helvetica-Bold",
                          fontSize=21, leading=26, spaceAfter=18)

    destino.parent.mkdir(parents=True, exist_ok=True)
    documento = SimpleDocTemplate(str(destino), pagesize=A4, leftMargin=2.4 * cm,
                                  rightMargin=2.4 * cm, topMargin=2.2 * cm,
                                  bottomMargin=2.2 * cm, title=titulo,
                                  author="Estúdio de Cortes")

    def seguro(c: str) -> str:
        # `&`, `<` e `>` são marcação para o reportlab e quebrariam a geração
        return c.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    partes = [Paragraph(seguro(titulo), capa), Spacer(1, 6)]
    itens, tipo_lista = [], "bullet"

    def despejar():
        nonlocal itens
        if itens:
            partes.append(ListFlowable(itens, bulletType=tipo_lista, leftIndent=16,
                                       bulletFontSize=9))
            partes.append(Spacer(1, 6))
            itens = []

    for tipo, conteudo in analisar(texto):
        if tipo in ("lista", "numerada"):
            marcador = "bullet" if tipo == "lista" else "1"
            if itens and marcador != tipo_lista:
                despejar()
            tipo_lista = marcador
            itens.append(ListItem(Paragraph(seguro(conteudo), corpo)))
            continue
        despejar()
        partes.append(Paragraph(seguro(conteudo),
                                titulos[tipo] if tipo.startswith("h") else corpo))
    despejar()
    documento.build(partes)
    return destino


def escrever(titulo: str, texto: str, destino_sem_extensao: Path) -> list[Path]:
    return [escrever_docx(titulo, texto, destino_sem_extensao.with_suffix(".docx")),
            escrever_pdf(titulo, texto, destino_sem_extensao.with_suffix(".pdf"))]
