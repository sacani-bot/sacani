#!/usr/bin/env python3
"""publica_blog — publica no WordPress do spacetoday.com.br a postagem pronta de uma matéria (blog/postagem.html).

Uso:  python3 tools/publica_blog.py edicoes/<pasta>/<NN-slug> [--status publish|draft] [--categoria 6955] [--simular]
                                       [--so-inedito "termo 1; termo 2"]

Pega o trecho entre <!-- INÍCIO DO POST --> e <!-- FIM DO POST --> de blog/postagem.html (montado por
tools/monta_postagem.py e aprovado por tools/qa/confere_blog.js), tira o <h1> (vira o título do post), sobe cada imagem
embutida para a biblioteca de mídia (com o texto alternativo e a legenda da própria figura), troca o base64 pelo
endereço da mídia, usa a primeira imagem como imagem destacada e cria o post com título, slug e resumo do bloco de SEO
de kit.json. Categoria padrão: 6955 (Astronomia), a mesma dos posts das outras rotinas.

Com --so-inedito (regra da edição Universe Today), procura antes no blog o DOI, o arXiv e o endereço da fonte da matéria
(fonte.json) e os termos dados, próprios do assunto (nome do objeto, da missão, do autor). Achou, não publica (código 5).
Só depois de ler os posts listados, e se eles forem de outro assunto, repita com --conferidos "slug; slug". As newsletters do blog, que só resumem o dia, não contam.

Não duplica: se blog/publicado.json já existe, ou se já há post com o mesmo slug no site, não publica de novo.
Grava blog/publicado.json com o id, o endereço e as mídias. A autenticação (senha de aplicativo) é posta pelo proxy da
sessão nas requisições ao site; este script não lê nem guarda credencial.
"""
import argparse
import base64
import html
import json
import os
import re
import subprocess
import sys
import tempfile
from urllib.parse import quote

SITE = "https://spacetoday.com.br"


def curl(metodo, rota, corpo=None, tipo="application/json", extra=()):
    with tempfile.TemporaryDirectory() as t:
        cmd = ["curl", "-sS", "-m", "180", "-X", metodo, "-o", os.path.join(t, "r"), "-w", "%{http_code}",
               "-A", "space-today-publica-blog/1.0", SITE + rota]
        if corpo is not None:
            arq = os.path.join(t, "b")
            with open(arq, "wb") as fh:
                fh.write(corpo if isinstance(corpo, bytes) else json.dumps(corpo, ensure_ascii=False).encode())
            cmd += ["-H", f"Content-Type: {tipo}", "--data-binary", "@" + arq]
        for h in extra:
            cmd += ["-H", h]
        st = subprocess.run(cmd, capture_output=True, text=True)
        codigo = st.stdout.strip()
        texto = open(os.path.join(t, "r"), encoding="utf-8", errors="replace").read() if os.path.exists(os.path.join(t, "r")) else ""
    try:
        dados = json.loads(texto)
    except ValueError:
        dados = None
    if not codigo.startswith("2"):
        sys.exit(f"ERRO: {metodo} {rota} respondeu {codigo or st.stderr.strip()}: {texto[:300]}")
    return dados


def iguais(d, termos):
    """({slug: post} com a mesma fonte, {slug: post} com algum dos termos) entre os posts do blog."""
    f = json.load(open(os.path.join(d, "fonte.json"), encoding="utf-8"))
    ids = [re.sub(r"^arxiv:|v\d+$", "", str(f[k]), flags=re.I) for k in ("doi", "arxiv") if f.get(k)]
    ids += [str(f[k]).split("://")[-1].rstrip("/") for k in ("url_principal", "url_universetoday") if f.get(k)]

    def busca(t):
        r = curl("GET", f"/wp-json/wp/v2/posts?search={quote(t, safe='')}&per_page=50&_fields=slug,link,date,title")
        if not isinstance(r, list):
            sys.exit(f"ERRO: a busca por {t} não respondeu uma lista (nada foi publicado)")
        return {p["slug"]: p for p in r if not p["slug"].startswith("newsletter-astronomia")}

    fonte, assunto = {}, {}
    for t in ids:
        fonte.update(busca(t))
    for t in termos:
        assunto.update(busca(t))
    return fonte, {s: p for s, p in assunto.items() if s not in fonte}


def main():
    ap = argparse.ArgumentParser(description="Publica blog/postagem.html no WordPress do spacetoday.com.br.")
    ap.add_argument("materia")
    ap.add_argument("--status", default="publish", choices=["publish", "draft"])
    ap.add_argument("--categoria", type=int, default=6955)
    ap.add_argument("--simular", action="store_true")
    ap.add_argument("--so-inedito", metavar="TERMOS", help="só publica se o blog não tiver a fonte nem o assunto")
    ap.add_argument("--conferidos", default="", metavar="SLUGS", help="posts achados na busca, já lidos, de outro assunto")
    a = ap.parse_args()
    d = os.path.abspath(a.materia)
    reg = os.path.join(d, "blog", "publicado.json")
    if os.path.exists(reg):
        print("já publicado:", json.load(open(reg, encoding="utf-8")).get("link"))
        return
    seo = json.load(open(os.path.join(d, "kit.json"), encoding="utf-8"))["seo"]
    pag = open(os.path.join(d, "blog", "postagem.html"), encoding="utf-8").read()
    m = re.search(r"<!-- INÍCIO DO POST -->(.*?)<!-- FIM DO POST -->", pag, flags=re.S)
    if not m:
        sys.exit("ERRO: postagem.html sem as marcas de início e fim do post")
    corpo = re.sub(r"\s*<h1>.*?</h1>\s*", "\n", m.group(1), count=1, flags=re.S).strip()
    figs = list(re.finditer(r'<figure class="wp-block-image"><img src="data:image/jpeg;base64,([^"]+)" alt="([^"]*)" '
                            r'width="(\d+)" height="(\d+)"><figcaption>(.*?)</figcaption></figure>', corpo, flags=re.S))
    if not figs:
        sys.exit("ERRO: nenhuma figura embutida no post")
    existe = curl("GET", f"/wp-json/wp/v2/posts?slug={seo['slug']}&_fields=id,link")
    if existe:
        sys.exit(f"ERRO: já existe post com o slug {seo['slug']}: {existe[0]['link']} (nada foi publicado)")
    if a.so_inedito is not None:
        lista = lambda t: [x.strip() for x in t.split(";") if x.strip()]
        if not lista(a.so_inedito):
            sys.exit("ERRO: --so-inedito pede ao menos um termo próprio do assunto")
        fonte, assunto = iguais(d, lista(a.so_inedito))
        fonte, assunto = ({s: p for s, p in x.items() if s not in lista(a.conferidos)} for x in (fonte, assunto))
        for rot, ps in (("MESMA FONTE", fonte), ("MESMO TERMO, confira", assunto)):
            for p in ps.values():
                print(f"{rot}: {p['date'][:10]} {html.unescape(p['title']['rendered'])} {p['link']}")
        if fonte or assunto:
            print("não publicado: o blog já tem a fonte ou o assunto")
            sys.exit(5)
    if a.simular:
        print(f"simulação: {seo['titulo']} | slug {seo['slug']} | {len(figs)} imagens | {len(corpo) // 1024} KB de corpo")
        return
    midias, novo, pos = [], [], 0
    for i, f in enumerate(figs, 1):
        alt = html.unescape(f.group(2))
        legenda = re.sub(r"<[^>]+>", "", html.unescape(f.group(5))).strip()
        nome = f"{seo['slug']}-{i}.jpg"
        r = curl("POST", "/wp-json/wp/v2/media", base64.b64decode(f.group(1)), "image/jpeg",
                 [f'Content-Disposition: attachment; filename="{nome}"'])
        curl("POST", f"/wp-json/wp/v2/media/{r['id']}", {"alt_text": alt, "caption": legenda, "title": f"{seo['titulo']} ({i})"})
        midias.append({"id": r["id"], "url": r["source_url"]})
        novo.append(corpo[pos:f.start()])
        novo.append(f'<figure class="wp-block-image size-large"><img src="{r["source_url"]}" alt="{f.group(2)}" '
                    f'width="{f.group(3)}" height="{f.group(4)}" class="wp-image-{r["id"]}"/>'
                    f'<figcaption class="wp-element-caption">{f.group(5)}</figcaption></figure>')
        pos = f.end()
        print(f"  mídia {i}: {r['source_url']}")
    novo.append(corpo[pos:])
    post = curl("POST", "/wp-json/wp/v2/posts", {
        "title": seo["titulo"], "slug": seo["slug"], "status": a.status, "content": "".join(novo),
        "excerpt": seo.get("meta_descricao") or seo.get("linha_fina", ""), "categories": [a.categoria],
        "featured_media": midias[0]["id"], "comment_status": "open"})
    dados = {"post_id": post["id"], "link": post["link"], "status": post["status"], "data": post["date"],
             "categoria": a.categoria, "midias": midias}
    with open(reg, "w", encoding="utf-8") as fh:
        json.dump(dados, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print(f"{post['status']}: {post['link']} (post {post['id']}, {len(midias)} imagens)")


if __name__ == "__main__":
    main()
