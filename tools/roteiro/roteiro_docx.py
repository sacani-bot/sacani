#!/usr/bin/env python3
"""Converte o roteiro em markdown num DOCX (e PDF) e confere partes, palavras e páginas.

Uso: roteiro_docx.py roteiro.md saida.docx "Título" "Subtítulo" [--min 1200 --max 1400 --paginas 4]
Linhas "[VISUAL: ...]" e "[SOM: ...]" viram marcação e não entram na contagem de palavras.
"""
import argparse, os, re, subprocess, sys
from docx import Document
from docx.shared import Cm, Pt, RGBColor

PARTES = ["Abertura", "Introdução ao tema", "Metodologia e dados", "Resultados", "Discussão dos resultados", "Análise", "Conclusão", "Encerramento"]
ap = argparse.ArgumentParser()
for x in ("md", "saida", "titulo", "sub"): ap.add_argument(x)
ap.add_argument("--min", type=int, default=1200); ap.add_argument("--max", type=int, default=1400); ap.add_argument("--paginas", type=int, default=4)
a = ap.parse_args()
linhas = [l.strip() for l in open(a.md, encoding="utf-8") if l.strip()]
fala = [l for l in linhas if not re.match(r"#|\[(VISUAL|SOM)", l)]
palavras = sum(len(re.findall(r"\w[\w\-,.]*", l)) for l in fala); erros = []
titulos = [l[3:].strip() for l in linhas if l.startswith("## ")]
if titulos != PARTES: erros.append(f"partes fora da estrutura: {titulos}")
if not a.min <= palavras <= a.max: erros.append(f"{palavras} palavras, fora de {a.min} a {a.max}")
if not fala or not fala[0].startswith("No programa de hoje"): erros.append('a abertura não começa com "No programa de hoje"')


def monta(corpo):
    d = Document(); s = d.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7); s.left_margin = s.right_margin = Cm(2.2); s.top_margin = s.bottom_margin = Cm(1.8)
    st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(corpo); st.paragraph_format.space_after = Pt(6); st.paragraph_format.line_spacing = 1.12
    def par(t, tam=None, cor=None, neg=False, ital=False, antes=0, junto=False):
        p = d.add_paragraph(); r = p.add_run(t); r.bold = neg; r.italic = ital
        if tam: r.font.size = Pt(tam)
        if cor: r.font.color.rgb = RGBColor.from_string(cor)
        p.paragraph_format.space_before = Pt(antes); p.paragraph_format.keep_with_next = junto
    par(a.titulo, 18, "14304F", True, junto=True); par(a.sub, 9.5, "555555", junto=True)
    for l in linhas:
        if l.startswith("## "): par(l[3:].upper(), corpo + 1, "B4551D", True, antes=6, junto=True)
        elif l.startswith("["): par(l, corpo - 1.5, "1F6F8B", ital=True, junto=True)
        elif not l.startswith("#"): par(l.replace("**", ""))
    d.save(a.saida)
    subprocess.run(["soffice", f"-env:UserInstallation=file:///tmp/lo-{os.getpid()}", "--headless", "--convert-to", "pdf", "--outdir", os.path.dirname(os.path.abspath(a.saida)), a.saida], check=True, capture_output=True)
    return int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", a.saida[:-5] + ".pdf"], capture_output=True, text=True).stdout)[1])


for corpo in (14, 13.5, 13, 12.5, 12, 11.5, 11, 10.5, 10):
    n = monta(corpo)
    if n <= a.paginas: break
if n > a.paginas: erros.append(f"{n} páginas, máximo {a.paginas}")
print(f"{palavras} palavras, {n} páginas, corpo {corpo} pt"); [print("ERRO:", e) for e in erros]; sys.exit(bool(erros))
