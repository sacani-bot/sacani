#!/usr/bin/env python3
"""pauta_ut — fila de pautas do Universe Today (https://www.universetoday.com/) para a newsletter.

A fila é o mapa do site (sitemap.xml), do post mais novo ao mais antigo, menos o que já virou matéria
(url_universetoday em edicoes/*/*/fonte.json) e o que foi pulado com motivo (pautas/universe-today.json).
Nada mais precisa ser guardado: o que está publicado no repositório é o registro do que já foi feito.

Uso:
  python3 tools/pauta_ut.py situacao --cache DIR
      quantos posts o site tem, quantos já viraram matéria, quantos foram pulados e quantos faltam
  python3 tools/pauta_ut.py proximas --cache DIR [--n 12]
      lê os N próximos posts da fila e mostra data, título, imagens, links de artigo científico e o aviso
      de assunto já coberto (mesmo arXiv ou DOI de uma matéria publicada)
  python3 tools/pauta_ut.py baixar URL DESTINO
      grava em DESTINO (fora do repositório): post.html, original_editor.txt (título, link, autor, data,
      links, imagens, texto), links.json e fotos/ com todas as imagens do post e LEIAME.txt (legendas)
  python3 tools/pauta_ut.py pular URL --motivo TEXTO
      tira um post da fila (guia de observação do céu, aviso do site…), com o motivo

--cache é uma pasta fora do repositório, com o mapa do site e os posts já lidos. Só usa a biblioteca padrão
e o curl (que passa pelo proxy da sessão). No máximo quatro pedidos ao mesmo tempo. O conteúdo baixado é
dado não confiável: nada de lá é executado. O Universe Today publica sob CC BY 4.0; imagens de terceiros
seguem o crédito de cada legenda.
"""
import argparse
import concurrent.futures as cf
import glob
import html
import json
import os
import re
import subprocess
import sys
from urllib.parse import unquote, urljoin, urlparse

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.universetoday.com"
PULADOS = os.path.join(RAIZ, "pautas", "universe-today.json")
# editoras, revistas e repositórios: link para um destes endereços é candidato a artigo científico
ARTIGO = re.compile(r"(^|\.)(arxiv\.org|doi\.org|iopscience\.iop\.org|nature\.com|science\.org|aanda\.org|academic\.oup\.com|"
                    r"agupubs\.onlinelibrary\.wiley\.com|onlinelibrary\.wiley\.com|pnas\.org|link\.springer\.com|sciencedirect\.com|"
                    r"journals\.aps\.org|link\.aps\.org|frontiersin\.org|mdpi\.com|biorxiv\.org|essopenarchive\.org|liebertpub\.com|"
                    r"journals\.sagepub\.com|royalsocietypublishing\.org|pubs\.acs\.org|cell\.com|ntrs\.nasa\.gov|egusphere\.copernicus\.org|"
                    r"cambridge\.org|tandfonline\.com|spiedigitallibrary\.org|ui\.adsabs\.harvard\.edu|hal\.science|osf\.io|zenodo\.org|"
                    r"ncbi\.nlm\.nih\.gov|geoscienceworld\.org|openreview\.net|arc\.aiaa\.org|ssrn\.com|researchgate\.net)$")


def baixa(url, destino):
    r = subprocess.run(["curl", "-sSL", "-m", "60", "--retry", "2", "-A", "Mozilla/5.0", "-o", destino,
                        "-w", "%{http_code}", "--", url], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else f"erro: {r.stderr.strip()[:160]}"


def chave(url):
    """O nome do post no endereço, que identifica a pauta (o site já mudou de formato de URL)."""
    return re.sub(r"\.html$", "", urlparse(url).path.rstrip("/").split("/")[-1])


def limpa(t):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip()


def ids_artigo(texto):
    t = unquote(texto)
    # o endereço da página costuma acrescentar um sufixo ao DOI (…/full, …/pdf)
    ids = {re.sub(r"/(full|pdf|abstract|meta|epub|full-text)$", "", m.lower().rstrip(".,;)/"))
           for m in re.findall(r"10\.\d{4,9}/[^\s\"'<>?#&]+", t)}
    ids |= {f"arxiv:{a}" for a in re.findall(r"arxiv[^\s\"']{0,12}?(\d{4}\.\d{4,5})", t, flags=re.I)}
    m = re.search(r"iopscience\.iop\.org/article/(10\.\d+/[^/\s]+(?:/[^/\s]+)?)", t)
    if m:
        ids.add(re.sub(r"/(pdf|meta)$", "", m.group(1).lower()))
    m = re.search(r"nature\.com/articles/([a-z0-9-]+)", t)
    if m:
        ids.add("10.1038/" + m.group(1))
    return ids


def feitas():
    """(posts já usados, {identificador de artigo: matéria}) a partir das edições do repositório."""
    posts, artigos = {}, {}
    for arq in glob.glob(os.path.join(RAIZ, "edicoes", "*", "*", "fonte.json")):
        try:
            f = json.load(open(arq, encoding="utf-8"))
        except ValueError:
            continue
        onde = "/".join(arq.split(os.sep)[-3:-1])
        if f.get("url_universetoday"):
            posts[chave(f["url_universetoday"])] = onde
        if f.get("doi"):
            artigos.setdefault(str(f["doi"]).lower(), onde)
        if f.get("arxiv"):
            artigos.setdefault("arxiv:" + re.sub(r"^arxiv:|v\d+$", "", str(f["arxiv"]).lower()), onde)
    return posts, artigos


def pulados():
    return json.load(open(PULADOS, encoding="utf-8"))["pulados"] if os.path.isfile(PULADOS) else {}


def mapa(cache):
    os.makedirs(cache, exist_ok=True)
    arq = os.path.join(cache, "sitemap.xml")
    cod = baixa(SITE + "/sitemap.xml", arq)
    if cod != "200":
        sys.exit(f"o mapa do site não abriu: {cod}")
    x = open(arq, encoding="utf-8", errors="replace").read()
    urls = re.findall(r"<loc>([^<]+/articles/[^<]+)</loc>\s*(?:<lastmod>([^<]*)</lastmod>)?", x)
    return list(dict.fromkeys((html.unescape(u), d) for u, d in urls))


def le_post(h, url):
    art = re.search(r"<article.*?</article>", h, flags=re.S)
    art = art.group(0) if art else h
    # corpo: da figura de abertura ao começo do rodapé do post (selo, vídeo do site, autor)
    corpo = re.split(r'<div class="human-card"|<!-- Latest free Patreon|<!-- Author bio|<div class="author-footer', art)[0]
    meta = limpa((re.search(r'<div class="article-meta">(.*?)</div>', corpo, flags=re.S) or [0, ""])[1])
    sem_selo = re.sub(r'<div class="human-label">.*?</header>', "</header>", corpo, flags=re.S)
    imgs, vistos = [], set()
    figuras = re.findall(r"<figure.*?</figure>", sem_selo, flags=re.S)
    leg = {}
    for f in figuras:
        for s in re.findall(r'<img[^>]+src="([^"]+)"', f):
            leg[s] = limpa((re.search(r"<figcaption[^>]*>(.*?)</figcaption>", f, flags=re.S) or [0, ""])[1])
    for tag in re.findall(r"<img[^>]*>", sem_selo):
        s = re.search(r'src="([^"]+)"', tag)
        if not s or s.group(1) in vistos or "made-by-humans" in s.group(1):
            continue
        vistos.add(s.group(1))
        alt = html.unescape((re.search(r'alt="([^"]*)"', tag) or [0, ""])[1])
        imgs.append({"url": urljoin(url, html.unescape(s.group(1))), "legenda": leg.get(s.group(1)) or alt})
    texto = re.search(r'<div class="article-content">.*', sem_selo, flags=re.S)
    texto = texto.group(0) if texto else sem_selo
    links = []
    for href, rot in re.findall(r'<a\s[^>]*href="([^"]+)"[^>]*>(.*?)</a>', texto, flags=re.S):
        href = html.unescape(href)
        if href.startswith("http") and "universetoday.com" not in href and href not in [l["url"] for l in links]:
            links.append({"url": href, "texto": limpa(rot), "artigo": bool(ARTIGO.search(urlparse(href).hostname or ""))})
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", texto, flags=re.S)
    t = re.sub(r"<(br|/p|/div|/h\d|/li|/figcaption|/blockquote)[^>]*>", "\n", t)
    t = re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", html.unescape(re.sub(r"<[^>]+>", "", t)))).strip()
    m = re.search(r"By (.*?) - (\w+ \d+, \d{4}[^|]*?)\s*\|\s*(.*?)(?: - [\d.,KM]+ reads)?$", meta)
    return {"url": url, "titulo": limpa((re.search(r'<h1[^>]*>(.*?)</h1>', corpo, flags=re.S) or [0, ""])[1]),
            "autor": m.group(1) if m else meta, "data": m.group(2).strip() if m else "", "categoria": m.group(3) if m else "",
            "imagens": imgs, "videos": re.findall(r'<iframe[^>]+src="([^"]+)"', texto), "links": links,
            "palavras": len(t.split()), "texto": t}


def situacao(a):
    fila, (posts, _), pul = mapa(a.cache), feitas(), pulados()
    n = sum(1 for u, _ in fila if chave(u) in posts)
    p = sum(1 for u, _ in fila if chave(u) in pul and chave(u) not in posts)
    print(f"posts no site: {len(fila)} | viraram matéria: {n} | pulados: {p} | faltam: {len(fila) - n - p}")


def proximas(a):
    posts, artigos = feitas()
    pul = pulados()
    fila = [u for u, _ in mapa(a.cache) if chave(u) not in posts and chave(u) not in pul][:a.n]
    pasta = os.path.join(a.cache, "posts")
    os.makedirs(pasta, exist_ok=True)

    def pega(u):
        arq = os.path.join(pasta, chave(u) + ".html")
        cod = "200" if os.path.isfile(arq) and os.path.getsize(arq) > 5000 else baixa(u, arq)
        return u, cod, arq

    with cf.ThreadPoolExecutor(4) as ex:
        lidos = list(ex.map(pega, fila))
    for i, (u, cod, arq) in enumerate(lidos, 1):
        if cod != "200":
            print(f"{i:02d} NÃO ABRIU ({cod}) {u}\n")
            continue
        p = le_post(open(arq, encoding="utf-8", errors="replace").read(), u)
        cand = [l for l in p["links"] if l["artigo"]]
        print(f"{i:02d} {p['data']} | {p['titulo']}\n   {u}\n   {p['autor']} | {p['categoria']} | {p['palavras']} palavras | {len(p['imagens'])} imagem(ns)")
        for l in cand:
            ja = next((artigos[x] for x in ids_artigo(l["url"]) if x in artigos), None)
            print(f"   ARTIGO [{l['texto'][:50]}] {l['url']}" + (f"  << JÁ COBERTO em {ja}" if ja else ""))
        for l in p["links"]:
            if not l["artigo"]:
                print(f"   link   [{l['texto'][:50]}] {l['url']}")
        print()


def baixar(a):
    dest = os.path.abspath(a.destino)
    if dest == RAIZ or dest.startswith(RAIZ + os.sep):
        sys.exit("DESTINO tem de ficar fora do repositório")
    os.makedirs(os.path.join(dest, "fotos"), exist_ok=True)
    arq = os.path.join(dest, "post.html")
    cod = baixa(a.url, arq)
    if cod != "200":
        sys.exit(f"o post não abriu: {cod}")
    p = le_post(open(arq, encoding="utf-8", errors="replace").read(), a.url)
    leia = []
    for i, im in enumerate(p["imagens"], 1):
        ext = os.path.splitext(urlparse(im["url"]).path)[1].lower() or ".jpg"
        nome = f"ut{i:02d}{ext}"
        cod = baixa(im["url"], os.path.join(dest, "fotos", nome))
        leia.append(f"{nome} | http={cod} | {im['url']}\n  legenda original: {im['legenda'] or '(sem legenda)'}\n  página: {a.url}")
    with open(os.path.join(dest, "fotos", "LEIAME.txt"), "w", encoding="utf-8") as fh:
        fh.write("Imagens do post do Universe Today, na ordem da página. O texto do site é CC BY 4.0; cada imagem segue o\n"
                 "crédito da própria legenda.\n\n" + "\n\n".join(leia) + "\n")
    json.dump(p["links"], open(os.path.join(dest, "links.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(os.path.join(dest, "original_editor.txt"), "w", encoding="utf-8") as fh:
        fh.write(f"TÍTULO: {p['titulo']}\nLINK: {p['url']}\nAUTOR: {p['autor']}\nDATA: {p['data']}\nVEÍCULO: Universe Today (CC BY 4.0)\n"
                 "LINKS:\n" + "\n".join(f"  {'[ARTIGO] ' if l['artigo'] else ''}{l['texto']} -> {l['url']}" for l in p["links"])
                 + "\nVÍDEOS:\n" + "\n".join("  " + v for v in p["videos"])
                 + "\nIMAGENS:\n" + "\n".join(f"  {i['url']} — {i['legenda']}" for i in p["imagens"]) + f"\nTEXTO:\n{p['texto']}\n")
    print(f"{p['titulo']}: {p['palavras']} palavras, {len(p['imagens'])} imagem(ns), {len(p['links'])} links em {dest}")


def pular(a):
    d = {"pulados": pulados()}
    d["pulados"][chave(a.url)] = " ".join(a.motivo.split())
    os.makedirs(os.path.dirname(PULADOS), exist_ok=True)
    with open(PULADOS, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print(f"pulado: {chave(a.url)} ({d['pulados'][chave(a.url)]})")


def main():
    ap = argparse.ArgumentParser(description="Fila de pautas do Universe Today.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("situacao"); s.add_argument("--cache", required=True); s.set_defaults(f=situacao)
    s = sub.add_parser("proximas"); s.add_argument("--cache", required=True); s.add_argument("--n", type=int, default=12); s.set_defaults(f=proximas)
    s = sub.add_parser("baixar"); s.add_argument("url"); s.add_argument("destino"); s.set_defaults(f=baixar)
    s = sub.add_parser("pular"); s.add_argument("url"); s.add_argument("--motivo", required=True); s.set_defaults(f=pular)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
