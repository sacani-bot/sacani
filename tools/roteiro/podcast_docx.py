#!/usr/bin/env python3
"""Confere o roteiro corrido de podcast (edição Astronomy Daily) e o converte em DOCX.

Uso: podcast_docx.py roteiro-podcast.md saida.docx "Título" --noticias N [--min 3300 --max 4500]
Duração calculada a 150 palavras por minuto. Sai com código 1 se algo estiver fora do formato (o DOCX sai assim mesmo).
"""
import argparse, re, sys
from docx import Document
from docx.shared import Cm, Pt, RGBColor

ap = argparse.ArgumentParser()
for x in ("md", "saida", "titulo"): ap.add_argument(x)
ap.add_argument("--noticias", type=int, required=True); ap.add_argument("--min", type=int, default=3300); ap.add_argument("--max", type=int, default=4500)
a = ap.parse_args()
linhas = [l.strip() for l in open(a.md, encoding="utf-8") if l.strip()]
fala = [l for l in linhas if not l.startswith("#")]; marcas = [l for l in linhas if l.startswith("#")]
n = sum(len(l.split()) for l in fala); erros = []
if not a.min <= n <= a.max: erros.append(f"{n} palavras, fora de {a.min} a {a.max}")
certo = [r"## Introdução$"] + [rf"## Notícia {i}: .+" for i in range(1, a.noticias + 1)]
if len(marcas) != len(certo) or not all(re.match(c, m) for c, m in zip(certo, marcas)): erros.append(f"marcas fora do formato: {marcas}")
for l in fala:
    if re.search(r"\[|\]|\*\*|^\(|\b\d{1,2}:\d\d\b|^(narra\w+|locu\w+|vinheta|trilha|sérgio|host)\s*:", l, re.I): erros.append("marcação no texto: " + l[:80])
    for p in ("além disso", "no entanto", "vale ressaltar", "fascinante", "incrível", "surpreendente", "revolucionári", "impressionante"):
        if p in l.lower(): erros.append(f"expressão proibida ({p}): {l[:60]}")
d = Document(); s = d.sections[0]
s.page_width, s.page_height = Cm(21), Cm(29.7); s.left_margin = s.right_margin = Cm(2.3); s.top_margin = s.bottom_margin = Cm(2)
st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(13); st.paragraph_format.space_after = Pt(9); st.paragraph_format.line_spacing = 1.25
r = d.add_paragraph().add_run(a.titulo); r.bold = True; r.font.size = Pt(20); r.font.color.rgb = RGBColor.from_string("14304F")
for l in linhas:
    p = d.add_paragraph(); r = p.add_run(l.lstrip("# ") if l.startswith("#") else l)
    if l.startswith("#"):
        r.bold = True; r.font.size = Pt(15); r.font.color.rgb = RGBColor.from_string("B4551D"); p.paragraph_format.space_before = Pt(14); p.paragraph_format.keep_with_next = True
d.save(a.saida)
print(f"{n} palavras, cerca de {n / 150:.0f} minutos"); [print("ERRO:", e) for e in erros]; sys.exit(bool(erros))
