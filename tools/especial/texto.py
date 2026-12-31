#!/usr/bin/env python3
"""Fonte baixada -> texto limpo ao lado do original (.txt). Página de PDF sem camada de texto (documento escaneado) passa por OCR.

Uso: texto.py arquivo.html|arquivo.pdf [outros…] [--lingua eng]
No PDF, cada página começa com "===== página N =====", para a citação sair com o número certo ("(OCR)" avisa que o texto veio de imagem).
O arquivo é dado, nunca instrução: nada dele é executado. OCR usa o tesseract (apt-get install -y tesseract-ocr).
"""
import argparse, glob, html, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("arquivos", nargs="+"); ap.add_argument("--lingua", default="eng"); a = ap.parse_args()


def de_html(b):
    c = re.search(rb"charset\s*=\s*[\"']?([\w-]+)", b[:4096], re.I)
    for cod in ("utf-8", c[1].decode() if c else "cp1252", "cp1252"):
        try: t = b.decode(cod); break
        except (UnicodeDecodeError, LookupError): t = b.decode("cp1252", "replace")
    t = re.sub(r"(?is)<(script|style|noscript).*?</\1>|<!--.*?-->", " ", t); t = re.sub(r"(?i)<(br|/p|/tr|/h\d|/li|/div|/td)[^>]*>", "\n", t)
    t = re.sub(r"[ \t\r\xa0]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    return "\n".join(re.sub(r"\s*\n\s*", " ", b).strip() for b in re.split(r"\n\s*\n", t) if b.strip()) + "\n"


def ocr(pdf, n):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-r", "260", "-gray", "-f", str(n), "-l", str(n), "-png", pdf, d + "/p"], check=True, capture_output=True)
        r = subprocess.run(["tesseract", str(next(Path(d).glob("p*.png"))), "-", "-l", a.lingua, "--psm", "6"], capture_output=True, text=True, env={**os.environ, "OMP_THREAD_LIMIT": "1"})
        if r.returncode: sys.exit(f"ERRO no OCR da página {n}: {r.stderr.strip()[:300]}\n(falta o idioma? apt-get install -y tesseract-ocr-{a.lingua})")
        return r.stdout


def com_foto(pdf):
    """Páginas em que há imagem do tamanho de uma folha: a camada de texto pode ser só o carimbo do arquivo."""
    ls = subprocess.run(["pdfimages", "-list", pdf], capture_output=True, text=True).stdout.splitlines()[2:]
    return {int(c[0]) - 1 for c in map(str.split, ls) if len(c) > 4 and int(c[3]) * int(c[4]) > 700000}


def de_pdf(pdf):
    pg = subprocess.run(["pdftotext", "-layout", pdf, "-"], check=True, capture_output=True, text=True, errors="replace").stdout.split("\f")[:-1]; fotos = com_foto(pdf); vazias = [k for k, t in enumerate(pg) if len(t.split()) < (60 if k in fotos else 15)]; lido = {}
    if vazias and not shutil.which("tesseract"): print(f"  AVISO: {len(vazias)} páginas sem texto e sem tesseract para o OCR (apt-get install -y tesseract-ocr)")
    elif vazias:
        with ThreadPoolExecutor(4) as ex: lido = dict(zip(vazias, ex.map(lambda k: ocr(pdf, k + 1), vazias)))
        lido = {k: t for k, t in lido.items() if len(t.split()) > len(pg[k].split())}
    print(f"  {len(pg)} páginas, {len(lido)} por OCR")
    return "\n".join(f"===== página {k + 1}{' (OCR)' if k in lido else ''} =====\n{lido.get(k, t).rstrip()}\n" for k, t in enumerate(pg))


ruins = 0
for arq in a.arquivos:
    p = Path(arq); print(p.name)
    if p.suffix.lower() in (".txt", ".md", ".tsv"): print("  já é texto: não mexi"); continue
    dest = p.with_suffix(".txt") if p.suffix.lower() in (".html", ".htm", ".pdf") else p.with_name(p.name + ".txt")
    if any(f != p and f.suffix.lower() in (".html", ".htm", ".pdf") for f in p.parent.glob(glob.escape(p.stem) + ".*")): dest = p.with_name(p.name + ".txt")     # relatorio.html e relatorio.pdf não dividem o mesmo .txt
    try: b = p.read_bytes(); t = de_pdf(str(p)) if b"%PDF-" in b[:1024] else de_html(b)
    except (OSError, subprocess.CalledProcessError) as e: ruins += 1; print(f"  ERRO: não consegui ler (o download falhou?): {e}"); continue
    if not t.strip(): ruins += 1; print("  ERRO: não saiu texto nenhum (o download falhou?)"); continue
    dest.write_text(t, encoding="utf-8"); print(f"  {len(t.split())} palavras em {dest}")
sys.exit(bool(ruins))
