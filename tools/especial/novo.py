#!/usr/bin/env python3
"""Cria a pasta de trabalho de um vídeo especial, fora do repositório, com a configuração, o índice de fontes e as seções do dossiê em branco.

Uso: novo.py PASTA --nome apollo-11 --titulo "Título provisório" --tema "a missão Apollo 11, de julho de 1969" [--zero 1969-07-16T10:32:00]
     novo.py PASTA --de apollo-11-arquivos-de-trabalho.zip     refaz a pasta de um especial já entregue, para corrigir ou alongar
--nome  vira o começo do nome dos arquivos entregues (minúsculas, números e hífen)
--zero  hora de Brasília do instante zero, quando as fontes usam tempo de missão (HHH:MM:SS)
"""
import argparse, importlib.util, json, re, shutil, sys, time, zipfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent; ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("pasta"); [ap.add_argument("--" + x) for x in ("nome", "titulo", "tema", "zero", "de")]; a = ap.parse_args()


def programas():
    """Diz o que falta instalar e para que ferramenta."""
    PRECISA = [("docx", "python3 -m pip install -q python-docx", "monta.py"), ("PIL", "python3 -m pip install -q pillow", "folha.py"), ("pocketsphinx", "python3 -m pip install -q pocketsphinx", "ouve.py, se houver áudio original em inglês"),
               ("soffice", "apt-get install -y libreoffice-writer", "monta.py"), ("pdftotext", "apt-get install -y poppler-utils", "monta.py e texto.py"), ("ffmpeg", "apt-get install -y ffmpeg", "ouve.py"), ("tesseract", "apt-get install -y tesseract-ocr", "texto.py, só para PDF escaneado")]
    falta = [f"  falta {n} ({u}): {c}" for n, c, u in PRECISA if not (importlib.util.find_spec(n) if "pip" in c else shutil.which(n))]
    print("\n".join(falta) or "  programas: tudo instalado")


S = Path(a.pasta).resolve()
if not a.de and not (a.nome and a.titulo and a.tema): sys.exit("ERRO: faltam --nome, --titulo e --tema (ou --de com o zip de um especial anterior)")
if not a.de and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.nome): sys.exit("ERRO: --nome só com minúsculas, números e hífen")
if a.zero and not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d", a.zero): sys.exit("ERRO: --zero no formato AAAA-MM-DDTHH:MM:SS")
if AQUI.parents[1] in (S, *S.parents): sys.exit("ERRO: a pasta de trabalho fica fora do repositório")
if (S / "especial.json").exists(): sys.exit(f"ERRO: {S} já tem um especial.json; continue nela ou escolha outra pasta")
for d in ("fontes/web", "fontes/editor", "dossie", "roteiro/partes", "regras", "revisao", "prova", "apoio", "entrega", "tmp"): (S / d).mkdir(parents=True, exist_ok=True)
(S / "inicio").write_text(str(int(time.time())))     # monta.py diz quanto tempo passou
if a.de:
    with zipfile.ZipFile(a.de) as z:
        for n in z.namelist():     # só texto, só dentro da pasta
            if re.fullmatch(r"(?:especial\.json|(?:[\w-]+/){1,2}[\w-]+\.(?:md|tsv|txt))", n): (S / n).parent.mkdir(parents=True, exist_ok=True); (S / n).write_bytes(z.read(n))
            else: print("  ignorado:", n)
    if not (S / "especial.json").exists(): sys.exit("ERRO: o zip não tem especial.json")
    l = S / "fontes/LEIA.md"
    if l.exists(): l.write_text(l.read_text(encoding="utf-8").replace("Pasta de trabalho: `$S`", f"Pasta de trabalho: `{S}`").replace("$R/", f"{AQUI.parents[1]}/"), encoding="utf-8")     # os agentes não têm $S nem $R
    print(f"pasta refeita em {S}: {len(list((S / 'roteiro/partes').glob('*.md')))} partes, {len(list((S / 'dossie').glob('*.md')))} dossiês. As fontes baixadas não vêm no zip: baixe de novo a que for conferir."); programas(); sys.exit()
cfg = {"nome": a.nome, "titulo": a.titulo, "tema": a.tema, "ppm": 150, "espaco": 1.36, "relogio": {"zero": a.zero, "rotulo": "Hora de Brasília"} if a.zero else None, "acontecimento": None, "enlaces": {}, "versoes": []}
(S / "apoio/audios.tsv").write_text("parte\ttempo\tquem\toriginal\tlegenda\tarquivo\tendereco\tminuto\n", encoding="utf-8")     # as outras duas tabelas quem faz são os agentes
(S / "especial.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
troca = {"{{TITULO}}": a.titulo, "{{TEMA}}": a.tema, "{{S}}": str(S), "{{FERRAMENTAS}}": str(AQUI)}
for orig, dest in [(AQUI / "moldes/LEIA.md", S / "fontes/LEIA.md")] + [(f, S / "apoio" / f.name) for f in sorted((AQUI / "moldes/apoio").glob("*.md"))]:
    t = orig.read_text(encoding="utf-8")
    if dest.name == "LEIA.md":
        for k, v in troca.items(): t = t.replace(k, v)
    dest.write_text(t, encoding="utf-8")
print(f"pasta pronta em {S}\n  preencha fontes/LEIA.md antes de chamar os pesquisadores; os capítulos vão em roteiro/partes/p00.md, p01.md…")
programas()
