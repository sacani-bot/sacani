#!/usr/bin/env python3
"""monta_postagem — monta blog/postagem.html (etapas 2 e 3 do prompt 03) com imagens que a matéria já tem.

Uso:  python3 tools/monta_postagem.py edicoes/<pasta>/<NN-slug> [--zip ARQUIVO.zip]

Lê post-blog.md, kit.json (seo) e blog/imagens.json, uma lista de 3 a 4 objetos, na ordem do texto:
  {"arquivo": "imagens/fig01.png", "legenda": "…", "credito": "Crédito: …", "alt": "…", "antes_do_paragrafo": 1}
antes_do_paragrafo conta só os parágrafos do corpo (o intertítulo e os marcadores [IMAGEM n] não contam); 1 é a
abertura, logo depois da linha fina. Os marcadores [IMAGEM n] saem do texto. As imagens viram JPEG de até 1400 px de
largura (nunca são ampliadas), embutidas em base64. --zip grava os mesmos JPEG num ZIP, fora do repositório.
Confira depois com: node tools/qa/confere_blog.js <matéria>/blog/postagem.html --min 4
"""
import argparse
import base64
import html
import io
import json
import os
import re
import sys
import zipfile

from PIL import Image

CSS = ("body{max-width:760px;margin:2rem auto;padding:0 1rem;font:18px/1.6 Georgia,serif;color:#1b1b1b;background:#fff}"
       "img{max-width:100%;height:auto}figure{margin:1.5rem 0}figcaption{font-size:.85rem;color:#555}h1{line-height:1.2}")


def rico(t):
    t = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", html.escape(t, quote=False))
    return re.sub(r"(https?://[^\s<]+[^\s<.,;)])", r'<a href="\1">\1</a>', t)


def main():
    ap = argparse.ArgumentParser(description="Monta blog/postagem.html com as imagens da matéria.")
    ap.add_argument("materia")
    ap.add_argument("--zip")
    a = ap.parse_args()
    d = os.path.abspath(a.materia)
    le = lambda n: open(os.path.join(d, n), encoding="utf-8").read()
    seo, imagens = json.loads(le("kit.json"))["seo"], json.loads(le("blog/imagens.json"))
    blocos = [b.strip() for b in le("post-blog.md").split("\n") if b.strip() and not re.fullmatch(r"\[IMAGEM \d\]", b.strip())]
    n_par = sum(1 for b in blocos if not b.startswith("## "))
    erros = [] if 1 <= len(imagens) <= 4 else [f"imagens.json tem {len(imagens)} imagens (de 1 a 4)"]
    por, jpegs = {}, []
    for i, im in enumerate(imagens, 1):
        faltam = [k for k in ("arquivo", "legenda", "credito", "alt", "antes_do_paragrafo") if not im.get(k)]
        arq = os.path.normpath(os.path.join(d, str(im.get("arquivo"))))
        if faltam or not arq.startswith(d + os.sep) or not os.path.isfile(arq):
            erros.append(f"imagem {i}: " + (f"sem {', '.join(faltam)}" if faltam else f"arquivo inexistente na matéria: {im['arquivo']}"))
            continue
        p = int(im["antes_do_paragrafo"])
        if not 1 <= p <= n_par or p in por:
            erros.append(f"imagem {i}: antes_do_paragrafo {p} repetido ou fora de 1 a {n_par}")
            continue
        pic = Image.open(arq)
        if pic.mode in ("RGBA", "LA", "P"):
            pic = pic.convert("RGBA")
            fundo = Image.new("RGB", pic.size, "white")
            fundo.paste(pic, mask=pic.split()[-1])
            pic = fundo
        pic = pic.convert("RGB")
        if pic.width > 1400:
            pic = pic.resize((1400, round(pic.height * 1400 / pic.width)), Image.LANCZOS)
        buf = io.BytesIO()
        pic.save(buf, "JPEG", quality=88, optimize=True)
        jpegs.append((f"{seo['slug']}-{i}.jpg", buf.getvalue()))
        por[p] = (f'<figure class="wp-block-image"><img src="data:image/jpeg;base64,{base64.b64encode(buf.getvalue()).decode()}" '
                  f'alt="{html.escape(im["alt"])}" width="{pic.width}" height="{pic.height}"><figcaption>{rico(im["legenda"])} '
                  f'({rico(im["credito"])})</figcaption></figure>')
    if erros:
        sys.exit("ERRO: " + "; ".join(erros))
    corpo, n = [], 0
    for b in blocos:
        if b.startswith("## "):
            corpo.append(f"<h2>{rico(b[3:])}</h2>")
            continue
        n += 1
        if n in por:
            corpo.append(por[n])
        corpo.append(f"<p>{rico(b)}</p>")
    com = lambda t: str(t).replace("--", "—")
    saida = (f"<!doctype html>\n<!-- Título: {com(seo['titulo'])} -->\n<!-- Slug: {com(seo['slug'])} -->\n"
             f"<!-- Meta-descrição: {com(seo['meta_descricao'])} -->\n<html lang=\"pt-BR\"><head><meta charset=\"utf-8\">"
             f"<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>{html.escape(seo['titulo'])}</title>"
             f"<meta name=\"description\" content=\"{html.escape(seo['meta_descricao'])}\"><style>{CSS}</style></head><body>\n"
             f"<!-- INÍCIO DO POST -->\n<h1>{html.escape(seo['titulo'], quote=False)}</h1>\n<p><em>{rico(seo['linha_fina'])}</em></p>\n"
             + "\n".join(corpo) + "\n<!-- FIM DO POST -->\n</body></html>\n")
    with open(os.path.join(d, "blog", "postagem.html"), "w", encoding="utf-8") as fh:
        fh.write(saida)
    if a.zip:
        with zipfile.ZipFile(a.zip, "w") as z:
            for nome, dados in jpegs:
                z.writestr(nome, dados)
    print(f"blog/postagem.html: {n} parágrafos (com as linhas finais), {len(jpegs)} imagens, {len(saida) // 1024} KB")


if __name__ == "__main__":
    main()
