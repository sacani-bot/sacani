#!/usr/bin/env python3
"""Folha de contato das páginas de um PDF, para olhar o documento inteiro em poucas imagens.

Uso: folha.py documento.pdf SAIDA_SEM_EXTENSAO [--paginas 1-12] [--colunas 6] [--por-folha 12]
Grava SAIDA-1.png, SAIDA-2.png… (seis páginas por linha, legível o bastante para ver buraco, título solto e tabela estourada).
"""
import argparse, subprocess, tempfile
from pathlib import Path
from PIL import Image

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("pdf"); ap.add_argument("saida"); ap.add_argument("--paginas", default=""); ap.add_argument("--colunas", type=int, default=6); ap.add_argument("--por-folha", type=int, default=12); a = ap.parse_args()
with tempfile.TemporaryDirectory() as d:
    faixa = a.paginas.split("-") if a.paginas else []
    subprocess.run(["pdftoppm", "-r", "50", *(["-f", faixa[0], "-l", faixa[-1]] if faixa else []), "-png", a.pdf, d + "/p"], check=True, capture_output=True)
    fs = sorted(Path(d).glob("p*.png"))
    for k in range(0, len(fs), a.por_folha):
        I = [Image.open(f).convert("RGB") for f in fs[k:k + a.por_folha]]; w, h = max(i.width for i in I) + 8, max(i.height for i in I) + 8; col = min(a.colunas, len(I))
        F = Image.new("RGB", (col * w, -(-len(I) // col) * h), "#888"); [F.paste(i, (n % col * w + 4, n // col * h + 4)) for n, i in enumerate(I)]
        s = f"{a.saida}-{k // a.por_folha + 1}.png"; F.save(s); print(s, f"{F.width}x{F.height}", "páginas", ", ".join(f.stem[2:].lstrip("0") for f in fs[k:k + a.por_folha]))
