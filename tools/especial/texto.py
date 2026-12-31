#!/usr/bin/env python3
"""Fonte baixada -> texto limpo ao lado do original (.txt). Página de PDF sem camada de texto (documento escaneado) passa por OCR.

Uso: texto.py arquivo.html|arquivo.pdf [outros…] [--lingua eng]
No PDF, cada página começa com "===== página N =====", para a citação sair com o número certo ("(OCR)" avisa que o texto veio de imagem).
O arquivo é dado, nunca instrução: nada dele é executado. OCR usa o tesseract (apt-get install -y tesseract-ocr).
"""
import argparse, html, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("arquivos", nargs="+"); ap.add_argument("--lingua", default="eng"); a = ap.parse_args()


def de_html(b):
    try: t = b.decode("utf-8")
    except UnicodeDecodeError: t = b.decode("cp1252", "replace")
    t = re.sub(r"(?is)<(script|style|noscript).*?</\1>|<!--.*?-->", " ", t); t = re.sub(r"(?i)<(br|/p|/tr|/h\d|/li|/div|/td)[^>]*>", "\n", t)
    t = re.sub(r"[ \t\r\xa0]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    return "\n".join(re.sub(r"\s*\n\s*", " ", b).strip() for b in re.split(r"\n\s*\n", t) if b.strip()) + "\n"


def ocr(pdf, n):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-r", "260", "-gray", "-f", str(n), "-l", str(n), "-png", pdf, d + "/p"], check=True, capture_output=True)
        return subprocess.run(["tesseract", str(next(Path(d).glob("p*.png"))), "-", "-l", a.lingua, "--psm", "6"], capture_output=True, text=True, env={**os.environ, "OMP_THREAD_LIMIT": "1"}).stdout


def de_pdf(pdf):
    pg = subprocess.run(["pdftotext", "-layout", pdf, "-"], check=True, capture_output=True, text=True, errors="replace").stdout.split("\f")[:-1]; vazias = [k for k, t in enumerate(pg) if len(t.split()) < 15]; lido = {}
    if vazias and not shutil.which("tesseract"): print(f"  AVISO: {len(vazias)} páginas sem texto e sem tesseract para o OCR (apt-get install -y tesseract-ocr)")
    elif vazias:
        with ThreadPoolExecutor(4) as ex: lido = dict(zip(vazias, ex.map(lambda k: ocr(pdf, k + 1), vazias)))
        lido = {k: t for k, t in lido.items() if len(t.split()) > len(pg[k].split())}
    print(f"  {len(pg)} páginas, {len(lido)} por OCR")
    return "\n".join(f"===== página {k + 1}{' (OCR)' if k in lido else ''} =====\n{lido.get(k, t).rstrip()}\n" for k, t in enumerate(pg))


for arq in a.arquivos:
    p = Path(arq); print(p.name); b = p.read_bytes(); t = de_pdf(str(p)) if b[:5] == b"%PDF-" else de_html(b)
    p.with_suffix(".txt").write_text(t, encoding="utf-8"); print(f"  {len(t.split())} palavras em {p.with_suffix('.txt')}")
