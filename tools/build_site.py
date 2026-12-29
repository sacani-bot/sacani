#!/usr/bin/env python3
"""build_site — monta o site da newsletter Space Today a partir das matérias de uma edição.

Uso:
  build_site.py [--raiz DIR_DO_REPO] [--edicoes edicoes] [--edicao PASTA]

Para cada matéria em <edicoes>/<pasta>/<slug>/ (materia.md, fonte.json, figuras.json,
editorial.json e, se houver, kit.json e post-blog.md) gera:
  <slug>/index.html   newsletter em arquivo único e autossuficiente (imagens e fontes embutidas)
  <slug>/kit.html     pacote de divulgação: metadados, 30 tags, meta-texto, postagem curta, SEO, imagens
e, para cada edição, <edicoes>/<pasta>/index.html e edicao-completa.html; a capa do site
(index.html na raiz) é a da última pasta na ordem e lista as demais.

A página única (edicao-completa.html) tem de caber no teto de 16 MiB de um artefato; acima dele a montagem
recusa e mostra quanto daria cada parte. Com o campo "partes" em edicao.json (o editor decide), a página
única sai dividida em edicao-completa-parte1.html, edicao-completa-parte2.html…, uma por parte:
  "partes": 2         duas partes de matérias consecutivas, com os cortes que deixam a maior parte menor
  "partes": [5, 4]    o número de matérias de cada parte, na ordem
Cada parte é uma página única completa, com a capa, as newsletters e os kits só das matérias dela, e uma
faixa na capa que cita as outras partes (com link quando há "artefatos_partes", gravado depois de publicar;
com ele, a última matéria da parte termina com o botão "Continua na parte N", menos na última parte).

A pasta da edição é AAAA-MM-DD (edição diária, a data das notícias) ou AAAA-MM-DD-nome (matéria
avulsa ou edição especial; o tipo vem de "tipo" em edicao.json, e sem ele a edição é diária).
A data exibida são sempre os dez primeiros caracteres da pasta.
"""
import argparse
import base64
import html
import io
import json
import os
import re
import sys

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
DIAS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]
FIG_RE = re.compile(r"^\[\[FIGURA:([a-z0-9_-]+)\]\]$")
# pasta de edição: AAAA-MM-DD (diária) ou AAAA-MM-DD-nome (avulsa ou especial)
PASTA_RE = re.compile(r"^\d{4}-\d{2}-\d{2}(-[a-z0-9]+(-[a-z0-9]+)*)?$")
TIPOS = ("diaria", "avulsa", "especial", "universe-today", "astronomy-daily")

SUB = {"₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4", "₅": "5", "₆": "6", "₇": "7", "₈": "8", "₉": "9", "₊": "+", "₋": "−",
       "ₐ": "a", "ₑ": "e", "ₒ": "o", "ₓ": "x", "ₕ": "h", "ₖ": "k", "ₗ": "l", "ₘ": "m", "ₙ": "n", "ₚ": "p", "ₛ": "s", "ₜ": "t", "ᵢ": "i", "ⱼ": "j"}
SUP = {"⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "⁺": "+", "⁻": "−", "ⁿ": "n", "ⁱ": "i", "ᵅ": "α"}
SUB_RE = re.compile("[" + "".join(SUB) + "]+")
SUP_RE = re.compile("[" + "".join(SUP) + "]+")


# ---------------------------------------------------------------- utilidades
def esc(s):
    return html.escape(str(s), quote=True)


def ler(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def ler_json(path, padrao=None):
    if not os.path.exists(path):
        return padrao
    return json.loads(ler(path))


def data_extenso(iso, com_dia=False):
    import datetime
    a, m, d = (int(x) for x in iso.split("-"))
    txt = f"{d} de {MESES[m - 1]} de {a}"
    if com_dia:
        txt = f"{DIAS[datetime.date(a, m, d).weekday()]}, {txt}"
    return txt


def milhar(n):
    return f"{int(n):,}".replace(",", ".")


def aspas(t):
    """Aspas retas duplas -> aspas tipográficas, alternando abertura e fechamento."""
    out, abre = [], True
    for ch in t:
        if ch == '"':
            out.append("“" if abre else "”")
            abre = not abre
        else:
            out.append(ch)
    return "".join(out)


def rico(t):
    """Texto da matéria -> HTML seguro: itálico com *asteriscos*, sub/sobrescritos e aspas."""
    t = esc(aspas(t.strip())).replace("&quot;", '"')
    t = re.sub(r"\*([^*\n]+)\*", r"<em>\1</em>", t)
    t = SUB_RE.sub(lambda m: "<sub>" + "".join(SUB[c] for c in m.group(0)) + "</sub>", t)
    t = SUP_RE.sub(lambda m: "<sup>" + "".join(SUP[c] for c in m.group(0)) + "</sup>", t)
    # "1,64 ± 0,08" e "8 × 10⁻⁹" não quebram de linha no meio
    t = re.sub(r"(?<=[\w)>]) ([±×]) (?=[\w(<])", "\u00a0\\1\u00a0", t)
    return t


def simples(t):
    """Remove a marcação leve (para atributos e textos de cópia)."""
    return re.sub(r"\*([^*\n]+)\*", r"\1", str(t)).strip()


def fonte_txt(x):
    """Uma fonte de editorial.json (texto ou dicionário com titulo/url/doi) -> uma linha de texto."""
    if isinstance(x, dict):
        t = str(x.get("titulo") or x.get("referencia") or x.get("texto") or "").strip()
        url = str(x.get("url") or "").strip()
        if not url and x.get("doi"):
            url = "https://doi.org/" + str(x["doi"]).strip()
        if url and url not in t:
            t = (t.rstrip(" .;") + " — " + url) if t else url
        return t
    return str(x).strip()


URL_RE = re.compile(r"https?://[^\s<>\"“”]+[^\s<>\"“”.,;:)\]]")


def host_de(url):
    """Endereço -> só o domínio, sem "www." (texto curto de link)."""
    return re.sub(r"^https?://(www\.)?", "", url).split("/")[0]


def com_links(html):
    """Transforma endereços http(s) de um trecho já escapado em links."""
    def troca(m):
        u = m.group(0)
        return f'<a href="{u}">{u}</a>'
    return URL_RE.sub(troca, html)


def liga_ident(h):
    """Em um trecho já escapado, liga endereços http(s), 'DOI: 10.x/y' e 'arXiv:NNNN.NNNNN'."""
    h = com_links(h)
    h = re.sub(r"\bDOI: (10\.\d{4,9}/[^\s<;]+[^\s<;.,])",
               lambda m: f'DOI: <a href="https://doi.org/{m.group(1)}">{m.group(1)}</a>', h)
    h = re.sub(r"(?<![/\w])arXiv:(\d{4}\.\d{4,5})(v\d+)?",
               lambda m: f'<a href="https://arxiv.org/abs/{m.group(1)}">arXiv:{m.group(1)}{m.group(2) or ""}</a>', h)
    return h


def blocos(path):
    return [b.strip() for b in re.split(r"\n\s*\n", ler(path).replace("\r\n", "\n")) if b.strip()]


def fundo_branco(im):
    """True se a borda da imagem é majoritariamente branca (gráfico de artigo, não foto)."""
    rgb = im.convert("RGB")
    w, h = rgb.size
    px = rgb.load()
    pts = [(x, y) for x in range(0, w, max(1, w // 60)) for y in (1, h - 2)] + [(x, y) for y in range(0, h, max(1, h // 60)) for x in (1, w - 2)]
    brancos = sum(1 for x, y in pts if min(px[x, y]) > 238)
    return brancos / max(1, len(pts)) > 0.6


def jpeg_b64(im, largura_max, qualidade):
    rgb = im.convert("RGBA")
    base = Image.new("RGB", rgb.size, (255, 255, 255))
    base.paste(rgb, mask=rgb.split()[3])
    if base.width > largura_max:
        base = base.resize((largura_max, round(base.height * largura_max / base.width)), Image.LANCZOS)
    buf = io.BytesIO()
    base.save(buf, "JPEG", quality=qualidade, optimize=True, progressive=True)
    return base64.b64encode(buf.getvalue()).decode("ascii"), base.size


def webp_b64(im, largura_max, qualidade):
    rgb = im.convert("RGBA")
    base = Image.new("RGB", rgb.size, (255, 255, 255))
    base.paste(rgb, mask=rgb.split()[3])
    if base.width > largura_max:
        base = base.resize((largura_max, round(base.height * largura_max / base.width)), Image.LANCZOS)
    buf = io.BytesIO()
    base.save(buf, "WEBP", quality=qualidade, method=6)
    return base64.b64encode(buf.getvalue()).decode("ascii"), base.size


def fontes_css():
    def b64(nome):
        with open(os.path.join(AQUI, "fonts", nome), "rb") as fh:
            return base64.b64encode(fh.read()).decode("ascii")
    faces = [
        ("Fraunces", "normal", "100 900", "fraunces-latin-opsz-normal.woff2"),
        ("Source Serif 4", "normal", "200 900", "source-serif-4-latin-wght-normal.woff2"),
        ("Source Serif 4", "italic", "200 900", "source-serif-4-latin-wght-italic.woff2"),
        ("IBM Plex Sans", "normal", "400", "ibm-plex-sans-latin-400-normal.woff2"),
        ("IBM Plex Sans", "normal", "600", "ibm-plex-sans-latin-600-normal.woff2"),
    ]
    return "\n".join(
        f"@font-face{{font-family:'{fam}';font-style:{est};font-weight:{peso};font-display:swap;"
        f"src:url(data:font/woff2;base64,{b64(arq)}) format('woff2');}}"
        for fam, est, peso, arq in faces
    )


# ---------------------------------------------------------------- estilos
CSS_BASE = """
:root{
  /* Céu noturno: fundo azul-negro, texto cor de papel, um único acento âmbar (luz de sódio) e azul-gelo para links.
     Layout: coluna de leitura estreita; figuras em cartões mais largos que o texto, com o gráfico sobre passe-partout branco. */
  --fundo:#0a0d14; --fundo-2:#10151f; --fundo-3:#161d2a; --fio:#242c3c;
  --tinta:#e9e5dc; --tinta-2:#adb1bc; --tinta-3:#8d94a4;
  --ambar:#e2b25c; --gelo:#8fc1e3;
  --display:'Fraunces','Iowan Old Style','Palatino Linotype',Georgia,serif;
  --serif:'Source Serif 4','Iowan Old Style','Palatino Linotype',Georgia,serif;
  --sans:'IBM Plex Sans',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;
  color-scheme:dark;
}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--fundo);color:var(--tinta);font-family:var(--serif);font-size:19px;line-height:1.72;
  -webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
a{color:var(--gelo);text-decoration-thickness:1px;text-underline-offset:3px}
a:hover{color:#b9dcf3}
a:focus-visible,button:focus-visible{outline:2px solid var(--ambar);outline-offset:3px;border-radius:3px}
img{max-width:100%;height:auto;display:block}
sub,sup{font-size:.72em;line-height:0}
.barra{display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;justify-content:space-between;
  padding:14px clamp(16px,4vw,40px);border-bottom:1px solid var(--fio);font-family:var(--sans);font-size:.72rem;
  letter-spacing:.14em;text-transform:uppercase;color:var(--tinta-3)}
.barra a{color:var(--tinta-2);text-decoration:none}
.barra a:hover{color:var(--ambar)}
.barra .marca{color:var(--tinta);font-weight:600;letter-spacing:.22em}
.barra .marca span{color:var(--ambar)}
.rodape-site{border-top:1px solid var(--fio);margin-top:72px;padding:28px clamp(16px,4vw,40px) 48px;font-family:var(--sans);
  font-size:.78rem;color:var(--tinta-3);line-height:1.6}
.rodape-site p{max-width:680px;margin:0 auto 6px}
/* dentro do leitor da capa, a barra de fora já traz título e botão de volta */
html.embed .barra{justify-content:flex-end;padding-top:10px;padding-bottom:10px}
html.embed .barra>.marca,html.embed .barra>span{display:none}
@media (max-width:560px){body{font-size:17.5px}}
"""

CSS_NEWS = """
#progresso{position:fixed;inset:0 auto auto 0;height:2px;width:0;background:var(--ambar);z-index:5}
.cabeca{max-width:860px;margin:0 auto;padding:clamp(40px,8vw,84px) clamp(16px,4vw,40px) 0}
.cartola{font-family:var(--sans);font-weight:600;font-size:.76rem;letter-spacing:.2em;text-transform:uppercase;color:var(--ambar);margin:0 0 20px}
h1{font-family:var(--display);font-weight:540;font-variation-settings:'opsz' 120;font-size:clamp(2.05rem,5.4vw,3.6rem);
  line-height:1.07;letter-spacing:-.012em;margin:0 0 22px;text-wrap:balance}
.linha-fina{font-style:italic;font-size:clamp(1.12rem,2.2vw,1.36rem);line-height:1.5;color:var(--tinta-2);margin:0 0 30px;max-width:42em;text-wrap:pretty}
.assina{display:flex;flex-wrap:wrap;gap:6px 18px;font-family:var(--sans);font-size:.82rem;color:var(--tinta-2);margin:0 0 30px}
.assina strong{color:var(--tinta);font-weight:600}
.assina .sep{color:var(--tinta-3)}
@media (max-width:560px){.assina{flex-direction:column;gap:2px}.assina .sep{display:none}}
.ficha{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:0;border-top:1px solid var(--fio);border-bottom:1px solid var(--fio);margin:0}
.ficha div{padding:14px 18px 14px 0;min-width:0}
.ficha dt{font-family:var(--sans);font-size:.64rem;letter-spacing:.18em;text-transform:uppercase;color:var(--tinta-3);margin:0 0 4px}
.ficha dd{font-family:var(--sans);font-size:.84rem;line-height:1.4;color:var(--tinta);margin:0;overflow-wrap:anywhere}
.ficha dd a{color:var(--tinta);text-decoration-color:var(--tinta-3)}
.corpo{padding:clamp(34px,6vw,60px) clamp(16px,4vw,40px) 0}
.corpo>p{max-width:680px;margin:0 auto 1.35em;hyphens:manual;overflow-wrap:break-word}
.corpo>p.abre::first-letter{font-family:var(--display);font-weight:600;font-variation-settings:'opsz' 144;color:var(--ambar);
  float:left;font-size:5.05em;line-height:.8;padding:.06em .09em 0 0;margin-left:-.03em}
.corpo em{font-style:italic}
figure.fig{max-width:900px;margin:2.6em auto;background:var(--fundo-2);border:1px solid var(--fio);border-radius:6px;padding:14px 14px 0}
figure.fig.alta{max-width:640px}
figure.fig .passe{background:#fff;border-radius:3px;padding:12px}
figure.fig.foto .passe{background:none;padding:0}
figure.fig img{margin:0 auto;border-radius:2px}
figure.fig figcaption{font-family:var(--sans);font-size:.86rem;line-height:1.55;color:var(--tinta-2);padding:14px 4px 16px}
figure.fig .rot{display:block;font-size:.66rem;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--ambar);margin-bottom:5px}
figure.fig .cred{display:block;margin-top:8px;font-size:.72rem;color:var(--tinta-3)}
figure.fig .passe{cursor:zoom-in}
figure.fig .topo-leg{display:flex;align-items:baseline;justify-content:space-between;gap:12px;margin-bottom:5px}
figure.fig .topo-leg .rot{margin-bottom:0}
.amplia{font-family:var(--sans);font-size:.68rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--tinta-2);background:none;
  border:1px solid var(--fio);border-radius:4px;padding:4px 10px;cursor:zoom-in;white-space:nowrap}
.amplia:hover{border-color:var(--ambar);color:var(--ambar)}
#zoom{position:fixed;inset:0;z-index:30;background:rgba(5,7,12,.97);display:none;flex-direction:column}
#zoom.aberto{display:flex}
#zoom .zoom-topo{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px clamp(12px,3vw,24px);border-bottom:1px solid var(--fio);
  font-family:var(--sans);font-size:.78rem;color:var(--tinta-2)}
#zoom .zoom-topo span{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#zoom .zoom-acoes{display:flex;gap:8px;flex:none}
#zoom .rolo{flex:1;overflow:auto;display:flex;padding:12px;-webkit-overflow-scrolling:touch}
#zoom .rolo img{margin:auto;max-width:100%;max-height:100%;width:auto;height:auto;object-fit:contain;background:#fff;border-radius:3px;cursor:zoom-in}
#zoom.real .rolo img{max-width:none;max-height:none;cursor:zoom-out}
.fonte{max-width:680px;margin:64px auto 0;padding:26px 0 0;border-top:1px solid var(--fio);font-family:var(--sans);font-size:.86rem;line-height:1.6;color:var(--tinta-2)}
.fonte h2{font-family:var(--sans);font-size:.68rem;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--ambar);margin:0 0 10px}
.fonte p{margin:0 0 12px;overflow-wrap:anywhere}
.fonte .cit{font-family:var(--serif);font-size:1rem;color:var(--tinta)}
.fonte .acoes{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.botao{display:inline-block;font-family:var(--sans);font-size:.8rem;font-weight:600;letter-spacing:.04em;color:var(--fundo);background:var(--ambar);
  border:1px solid var(--ambar);border-radius:4px;padding:9px 16px;text-decoration:none;cursor:pointer}
.botao:hover{background:#efc577;color:var(--fundo)}
.botao.vazado{background:none;color:var(--tinta);border-color:var(--fio)}
.botao.vazado:hover{border-color:var(--ambar);color:var(--ambar)}
"""

CSS_KIT = """
.kit{max-width:860px;margin:0 auto;padding:clamp(32px,6vw,64px) clamp(16px,4vw,40px) 0}
.kit .cartola{font-family:var(--sans);font-weight:600;font-size:.76rem;letter-spacing:.2em;text-transform:uppercase;color:var(--ambar);margin:0 0 14px}
.kit h1{font-family:var(--display);font-weight:540;font-variation-settings:'opsz' 96;font-size:clamp(1.7rem,4vw,2.5rem);line-height:1.12;margin:0 0 12px;text-wrap:balance}
.kit .sub{font-family:var(--sans);font-size:.9rem;color:var(--tinta-2);margin:0 0 34px}
.painel{background:var(--fundo-2);border:1px solid var(--fio);border-radius:6px;margin:0 0 22px}
.painel>header{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;justify-content:space-between;padding:14px 18px;border-bottom:1px solid var(--fio)}
.painel h2{font-family:var(--sans);font-size:.7rem;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--ambar);margin:0}
.painel .miolo{padding:18px;font-size:.98rem;line-height:1.65;overflow-wrap:anywhere}
.painel .miolo p{margin:0 0 .9em}
.painel .miolo p:last-child{margin-bottom:0}
.painel dl{display:grid;grid-template-columns:minmax(120px,190px) 1fr;gap:10px 18px;margin:0;font-family:var(--sans);font-size:.88rem}
.painel dt{color:var(--tinta-3);font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;padding-top:3px}
.painel dd{margin:0;color:var(--tinta);overflow-wrap:anywhere}
.tags{font-family:var(--sans);font-size:.84rem;line-height:1.9;letter-spacing:.03em;color:var(--tinta)}
.manchete{font-family:var(--display);font-weight:600;font-size:1.3rem;line-height:1.25;margin:.2em 0 .7em}
.copiar{font-family:var(--sans);font-size:.72rem;font-weight:600;letter-spacing:.06em;color:var(--tinta);background:none;border:1px solid var(--fio);
  border-radius:4px;padding:6px 12px;cursor:pointer}
.copiar:hover{border-color:var(--ambar);color:var(--ambar)}
.copiar.ok{border-color:#7fc8a0;color:#7fc8a0}
.integra{font-size:.95rem;line-height:1.65;max-height:420px;overflow:auto;padding-right:8px}
.integra p{margin:0 0 1em}
.relatorio{font-family:var(--sans);font-size:.86rem;line-height:1.6;color:var(--tinta-2)}
.relatorio h3{font-family:var(--sans);font-size:.8rem;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--tinta);margin:1.4em 0 .5em}
.relatorio h3:first-child{margin-top:0}
.relatorio ul{margin:0 0 1em;padding-left:1.2em}
.relatorio ol{margin:0 0 1em;padding-left:2.2em}
.relatorio li{margin:0 0 .45em}
.relatorio p{margin:0 0 .8em}
.relatorio pre{white-space:pre-wrap;overflow-x:auto;font-size:.78rem;background:var(--fundo-3);padding:10px;border-radius:4px}
.relatorio code{font-size:.9em;background:var(--fundo-3);padding:1px 4px;border-radius:3px}
details.painel>summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 18px}
details.painel>summary::-webkit-details-marker{display:none}
details.painel>summary h2{margin:0}
details.painel>summary::after{content:'abrir';font-family:var(--sans);font-size:.7rem;letter-spacing:.08em;color:var(--tinta-3)}
details.painel[open]>summary{border-bottom:1px solid var(--fio)}
details.painel[open]>summary::after{content:'fechar'}
.post h3{font-family:var(--display);font-weight:560;font-size:1.3rem;line-height:1.25;margin:1.5em 0 .7em}
.post .img{border:1px dashed var(--tinta-3);border-radius:4px;padding:12px 14px;margin:0 0 1em;font-family:var(--sans);font-size:.82rem;color:var(--tinta-2)}
.post .img b{color:var(--ambar);font-weight:600;letter-spacing:.12em;font-size:.68rem;text-transform:uppercase;display:block;margin-bottom:3px}
.galeria{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}
.galeria a{display:block;background:#fff;border-radius:4px;padding:6px;text-decoration:none}
.galeria a.foto{background:var(--fundo-3)}
.galeria img{width:100%;height:110px;object-fit:contain}
.galeria span{display:block;font-family:var(--sans);font-size:.68rem;color:#444;text-align:center;padding-top:4px}
.galeria a.foto span{color:var(--tinta-2)}
.creditos{font-family:var(--sans);font-size:.76rem;line-height:1.5;color:var(--tinta-3);margin:14px 0 0}
.creditos+.creditos{margin-top:4px}
@media (max-width:560px){.painel dl{grid-template-columns:1fr;gap:2px 0}.painel dd{margin-bottom:10px}}
"""

CSS_CAPA = """
.capa{max-width:1080px;margin:0 auto;padding:clamp(40px,8vw,90px) clamp(16px,4vw,40px) 0}
.capa .cartola{font-family:var(--sans);font-weight:600;font-size:.76rem;letter-spacing:.2em;text-transform:uppercase;color:var(--ambar);margin:0 0 18px}
.capa h1{font-family:var(--display);font-weight:520;font-variation-settings:'opsz' 144;font-size:clamp(2.4rem,7vw,4.6rem);line-height:1.02;letter-spacing:-.018em;margin:0 0 22px;text-wrap:balance}
.capa .olho{font-style:italic;font-size:clamp(1.1rem,2.2vw,1.35rem);line-height:1.5;color:var(--tinta-2);max-width:40em;margin:0 0 26px;text-wrap:pretty}
.capa .numeros{display:flex;flex-wrap:wrap;gap:8px 26px;font-family:var(--sans);font-size:.84rem;color:var(--tinta-2);padding:16px 0;border-top:1px solid var(--fio);border-bottom:1px solid var(--fio);margin:0}
.capa .numeros b{color:var(--tinta);font-weight:600;font-variant-numeric:tabular-nums}
.sumario{list-style:none;margin:0;padding:0}
.sumario li{display:grid;grid-template-columns:minmax(64px,120px) minmax(0,1fr) minmax(0,230px);gap:8px clamp(16px,3vw,40px);align-items:start;
  padding:clamp(28px,4vw,44px) 0;border-bottom:1px solid var(--fio)}
.sumario .num{font-family:var(--display);font-weight:300;font-variation-settings:'opsz' 144;font-size:clamp(3rem,7vw,5.4rem);line-height:.86;
  color:transparent;-webkit-text-stroke:1px var(--ambar);font-variant-numeric:tabular-nums;letter-spacing:-.03em;user-select:none}
.sumario .cartola{margin:2px 0 10px;font-size:.7rem}
.sumario h2{font-family:var(--display);font-weight:540;font-variation-settings:'opsz' 72;font-size:clamp(1.35rem,2.6vw,1.95rem);line-height:1.14;margin:0 0 10px;text-wrap:balance}
.sumario h2 a{color:var(--tinta);text-decoration:none}
.sumario h2 a:hover{color:var(--ambar)}
.sumario .fina{font-size:1rem;line-height:1.55;color:var(--tinta-2);margin:0 0 14px;text-wrap:pretty}
.sumario .meta{font-family:var(--sans);font-size:.76rem;color:var(--tinta-3);margin:0 0 14px}
.sumario .acoes{display:flex;flex-wrap:wrap;gap:8px}
.sumario .mini{background:#fff;border-radius:4px;padding:8px;align-self:center}
.sumario .mini.foto{background:none;padding:0}
.sumario .mini img{width:100%;max-height:190px;object-fit:contain;border-radius:2px}
.sumario .mini.foto img{object-fit:cover;height:170px}
.botao{display:inline-block;font-family:var(--sans);font-size:.78rem;font-weight:600;letter-spacing:.04em;color:var(--fundo);background:var(--ambar);
  border:1px solid var(--ambar);border-radius:4px;padding:8px 14px;text-decoration:none;cursor:pointer}
.botao:hover{background:#efc577;color:var(--fundo)}
.botao.vazado{background:none;color:var(--tinta);border-color:var(--fio)}
.botao.vazado:hover{border-color:var(--ambar);color:var(--ambar)}
.pauta{max-width:1080px;margin:36px auto 0;padding:0 clamp(16px,4vw,40px);font-family:var(--sans);font-size:.84rem;line-height:1.6;color:var(--tinta-2)}
.pauta p{max-width:760px;margin:0 0 8px}
.outras{max-width:1080px;margin:28px auto 0;padding:0 clamp(16px,4vw,40px);font-family:var(--sans);font-size:.84rem;color:var(--tinta-2)}
#leitor{position:fixed;inset:0;background:var(--fundo);z-index:20;display:none;flex-direction:column}
#leitor.aberto{display:flex}
#leitor .topo{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px clamp(12px,3vw,24px);border-bottom:1px solid var(--fio);font-family:var(--sans);font-size:.78rem}
#leitor-titulo{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:var(--tinta-2)}
#leitor-fechar{flex:none;white-space:nowrap}
#leitor iframe{flex:1;width:100%;border:0;background:var(--fundo)}
@media (max-width:760px){.sumario li{grid-template-columns:56px minmax(0,1fr)}.sumario .mini{grid-column:2;max-width:320px;justify-self:start}}
"""

JS_ZOOM = """  var zoom=document.getElementById('zoom'),zrolo=zoom.querySelector('.rolo'),zimg=document.createElement('img'),zrot=document.getElementById('zoom-rotulo'),
      zfecha=document.getElementById('zoom-fechar'),zreal=document.getElementById('zoom-real'),origem=null;
  function abreZoom(fig,quem){
    var im=fig.querySelector('img');zimg.src=im.currentSrc||im.src;zimg.alt=im.alt;zrolo.appendChild(zimg);
    zrot.textContent=fig.querySelector('.rot').textContent;zoom.classList.remove('real');zreal.textContent='Tamanho real';
    zoom.classList.add('aberto');document.documentElement.style.overflow='hidden';origem=quem||null;zfecha.focus();
  }
  function fechaZoom(){zoom.classList.remove('aberto');document.documentElement.style.overflow='';if(zimg.parentNode)zrolo.removeChild(zimg);if(origem){try{origem.focus({preventScroll:true});}catch(_){}}origem=null;}
  function alterna(){var r=zoom.classList.toggle('real');zreal.textContent=r?'Ajustar à tela':'Tamanho real';}
  document.addEventListener('click',function(e){
    var alvo=e.target.closest?e.target.closest('figure.fig button.amplia, figure.fig .passe'):null;
    if(!alvo)return;
    var fig=alvo.closest('figure.fig');abreZoom(fig,fig.querySelector('button.amplia'));
  });
  zfecha.addEventListener('click',fechaZoom);
  zreal.addEventListener('click',alterna);
  zimg.addEventListener('click',alterna);
  zoom.addEventListener('click',function(e){if(e.target===zoom||e.target.classList.contains('rolo'))fechaZoom();});
  // com a ampliação aberta, o Tab alterna só entre os dois botões dela
  addEventListener('keydown',function(e){
    if(e.key!=='Tab'||!zoom.classList.contains('aberto'))return;
    e.preventDefault();(document.activeElement===zfecha?zreal:zfecha).focus();
  });
"""

JS_NEWS = """
(function(){
  var bar=document.getElementById('progresso');
  function prog(){var h=document.documentElement;var m=h.scrollHeight-h.clientHeight;bar.style.width=(m>0?(h.scrollTop||document.body.scrollTop)/m*100:0)+'%';}
  addEventListener('scroll',prog,{passive:true});prog();
  var embutido=location.hash==='#embed';
  if(embutido){
    document.documentElement.classList.add('embed');
    document.querySelectorAll('a[data-volta]').forEach(function(a){
      a.addEventListener('click',function(e){e.preventDefault();try{parent.postMessage({spacetoday:'fechar'},'*');}catch(_){}});
    });
    document.querySelectorAll('a[data-interno]').forEach(function(a){a.setAttribute('href',a.getAttribute('href')+'#embed');});
  }
""" + JS_ZOOM + """  addEventListener('keydown',function(e){
    if(e.key!=='Escape')return;
    if(zoom.classList.contains('aberto')){e.preventDefault();fechaZoom();}
    else if(embutido){try{parent.postMessage({spacetoday:'fechar'},'*');}catch(_){}}
  });
})();
"""

JS_COPIAR = """  // plano B (Clipboard API recusada ou ausente): copia o mesmo texto preparado por um campo temporário
  function copiaPorCampo(txt){
    var ta=document.createElement('textarea'),deu=false;
    ta.value=txt;ta.setAttribute('readonly','');ta.setAttribute('aria-hidden','true');
    ta.style.cssText='position:fixed;top:0;left:0;width:2em;height:2em;padding:0;border:0;opacity:0;font-size:16px';
    document.body.appendChild(ta);
    try{ta.focus({preventScroll:true});ta.select();ta.setSelectionRange(0,txt.length);deu=document.execCommand('copy');}catch(_){}
    document.body.removeChild(ta);return deu;
  }
  document.addEventListener('click',function(e){
    var b=e.target.closest?e.target.closest('button.copiar'):null;
    if(!b)return;
    var alvo=document.getElementById(b.getAttribute('data-alvo'));
    var txt=alvo.getAttribute('data-texto')||alvo.innerText;
    var rot=b.getAttribute('data-rotulo')||b.textContent;b.setAttribute('data-rotulo',rot);
    function diz(m,cls){b.textContent=m;if(cls)b.classList.add(cls);setTimeout(function(){b.textContent=rot;b.classList.remove('ok');},1800);}
    function plano(){
      var deu=copiaPorCampo(txt);try{b.focus({preventScroll:true});}catch(_){}
      if(deu){diz('Copiado','ok');return;}
      // nem o plano B copiou: deixa o painel selecionado para a cópia manual e diz a verdade
      try{var r=document.createRange();r.selectNodeContents(alvo);var sel=getSelection();sel.removeAllRanges();sel.addRange(r);diz('Selecionado: copie com Ctrl+C');}
      catch(_){diz('Não deu para copiar');}
    }
    try{navigator.clipboard.writeText(txt).then(function(){diz('Copiado','ok');},plano);}catch(_){plano();}
  });
"""

JS_KIT = """
(function(){
""" + JS_COPIAR + """  if(location.hash==='#embed'){
    document.documentElement.classList.add('embed');
    document.querySelectorAll('a[data-interno]').forEach(function(a){a.setAttribute('href',a.getAttribute('href')+'#embed');});
    document.querySelectorAll('a[data-volta]').forEach(function(a){
      a.addEventListener('click',function(e){e.preventDefault();try{parent.postMessage({spacetoday:'fechar'},'*');}catch(_){}});
    });
    addEventListener('keydown',function(e){if(e.key==='Escape'){try{parent.postMessage({spacetoday:'fechar'},'*');}catch(_){}}});
  }
})();
"""

JS_CAPA = """
(function(){
  var leitor=document.getElementById('leitor'),quadro=leitor.querySelector('iframe'),rot=document.getElementById('leitor-titulo');
  var emQuadro=false;try{emQuadro=window.self!==window.top;}catch(_){emQuadro=true;}
  function abrir(href,titulo,ancora){quadro.src=href+'#embed';rot.textContent=titulo;leitor.classList.add('aberto');document.body.style.overflow='hidden';
    if(ancora){try{history.replaceState(null,'','#'+ancora);}catch(_){location.hash=ancora;}}}
  function fechar(){leitor.classList.remove('aberto');quadro.src='about:blank';document.body.style.overflow='';try{history.replaceState(null,'','#sumario');}catch(_){}}
  document.getElementById('leitor-fechar').addEventListener('click',fechar);
  addEventListener('message',function(e){if(e.data&&e.data.spacetoday==='fechar')fechar();});
  addEventListener('keydown',function(e){if(e.key==='Escape'&&leitor.classList.contains('aberto'))fechar();});
  // quando o leitor navega da newsletter para o kit (ou de volta), o título e a âncora acompanham
  quadro.addEventListener('load',function(){
    if(!leitor.classList.contains('aberto'))return;
    try{
      var cam=quadro.contentWindow.location.pathname;
      document.querySelectorAll('a[data-leitor]').forEach(function(a){
        if(new URL(a.getAttribute('href'),location.href).pathname===cam){
          rot.textContent=a.getAttribute('data-titulo');
          try{history.replaceState(null,'','#'+a.getAttribute('data-leitor'));}catch(_){}
        }
      });
    }catch(_){}
  });
  var h=location.hash.replace('#','');
  if(emQuadro){
    document.querySelectorAll('a[data-leitor]').forEach(function(a){
      a.addEventListener('click',function(e){e.preventDefault();abrir(a.getAttribute('href'),a.getAttribute('data-titulo'),a.getAttribute('data-leitor'));});
    });
    if(h){var a=document.querySelector('a[data-leitor="'+h+'"]');if(a)abrir(a.getAttribute('href'),a.getAttribute('data-titulo'),h);}
  }else if(h){
    // fora de um quadro os links abrem a página da matéria; a âncora leva ao item correspondente do sumário
    var mm=h.match(/^(?:materia|kit)-([0-9]+)$/);
    var li=mm&&document.getElementById('materia-'+mm[1]+'-item');
    if(li)li.scrollIntoView();
  }
})();
"""


CSS_UNICO = """
/* edição em arquivo único: capa, matérias e kits são vistas da mesma página, trocadas pela âncora (#materia-N, #kit-N) */
html{scroll-behavior:auto}  /* a troca de vista tem de parar no ponto certo de imediato, sem rolagem animada */
.vista:focus,.sumario li:focus{outline:none}
.vista:not(#v-capa)>.barra{position:sticky;top:0;z-index:4;background:rgba(10,13,20,.95);padding-top:10px;padding-bottom:10px;flex-wrap:nowrap;white-space:nowrap}
.vista:not(#v-capa)>.barra>span{min-width:0;overflow:hidden;text-overflow:ellipsis}
@media (max-width:640px){.vista:not(#v-capa)>.barra{letter-spacing:.06em;gap:8px 12px}.vista:not(#v-capa)>.barra>span{display:none}
  .vista:not(#v-capa)>.barra>a:last-child{min-width:0;overflow:hidden;text-overflow:ellipsis}}
@media (max-width:21em){.vista:not(#v-capa)>.barra .pos{display:none}}
.kit h1{letter-spacing:normal}
#carregando{position:fixed;left:50%;top:14px;transform:translateX(-50%);z-index:25;background:var(--fundo-3);border:1px solid var(--ambar);color:var(--tinta);
  font-family:var(--sans);font-size:.82rem;padding:8px 16px;border-radius:999px;box-shadow:0 6px 24px rgba(0,0,0,.5);white-space:nowrap}
.galeria button{display:block;width:100%;background:#fff;border:0;border-radius:4px;padding:6px;cursor:zoom-in;font:inherit;text-align:center}
.galeria button.foto{background:var(--fundo-3)}
.galeria button.foto span{color:var(--tinta-2)}
"""

JS_UNICO = """
(function(){
  // Este script vem ANTES das vistas: a página é grande e os botões têm de responder enquanto ela ainda chega.
  var doc=document.documentElement,bar=document.getElementById('progresso'),aviso=document.getElementById('carregando'),
      tituloCapa=document.title,atual=null,completo=document.readyState!=='loading',relogio=null;
  function pula(y){scrollTo(0,y);}
  function prog(){var m=doc.scrollHeight-doc.clientHeight,lendo=atual&&atual.id.indexOf('v-materia-')===0;
    bar.style.width=(lendo&&m>0?(doc.scrollTop||document.body.scrollTop)/m*100:0)+'%';}
  addEventListener('scroll',prog,{passive:true});
  // posição de leitura de cada vista, para o Voltar/Avançar do navegador reabrir a matéria onde o leitor estava
  var pos={},destino=null,transito=false;
  addEventListener('scroll',function(){if(atual&&!transito)pos[atual.id]=window.pageYOffset||doc.scrollTop;},{passive:true});
  addEventListener('popstate',function(){transito=true;});
  document.addEventListener('click',function(e){var a=e.target&&e.target.closest&&e.target.closest('a[href^="#"]');if(a)destino=a.getAttribute('href');},true);
""" + JS_ZOOM + """
  // miniaturas do kit: usam a mesma imagem da newsletter, sem repetir os dados na página
  function galeria(v){
    var ims=v.querySelectorAll('img[data-de]');
    for(var i=0;i<ims.length;i++){
      if(ims[i].getAttribute('src'))continue;
      var f=document.getElementById(ims[i].getAttribute('data-de')),o=f&&f.querySelector('img');
      if(o)ims[i].src=o.src;
    }
  }
  document.addEventListener('click',function(e){
    var b=e.target.closest?e.target.closest('button[data-fig]'):null;
    if(!b)return;
    var f=document.getElementById(b.getAttribute('data-fig'));if(f)abreZoom(f,b);
  });
""" + JS_COPIAR + """
  // troca de vista: a âncora diz qual matéria ou kit aparece; sem âncora (ou #sumario), a capa
  function nome(){var h=location.hash.replace('#','');return /^(materia|kit)-[0-9]+$/.test(h)?h:'capa';}
  function mostra(){
    var n=nome(),v=document.getElementById('v-'+n),capa=document.getElementById('v-capa'),porLink=destino===location.hash;
    if(!v){
      // a vista pedida ainda não chegou: avisa e espera; se a página já terminou e ela não existe, fica a capa
      if(!completo){if(n!=='capa')aviso.hidden=false;return;}
      n='capa';v=capa;
    }
    aviso.hidden=true;destino=null;transito=false;
    var antes=atual||capa;
    if(!v||v===antes){atual=v||atual;return;}
    if(zoom.classList.contains('aberto'))fechaZoom();
    var vistas=document.querySelectorAll('.vista');
    for(var i=0;i<vistas.length;i++)vistas[i].hidden=vistas[i]!==v;
    atual=v;document.title=v.getAttribute('data-titulo')||tituloCapa;
    if(n==='capa'){
      // de volta à edição: a página para no item da matéria que estava aberta
      var mm=antes&&antes.id.match(/-([0-9]+)$/),li=mm&&document.getElementById('materia-'+mm[1]+'-item');
      pula(li?li.getBoundingClientRect().top+(window.pageYOffset||doc.scrollTop)-8:0);
      // o foco acompanha: o próximo Tab segue do item, em vez de recomeçar na primeira matéria
      if(li){try{li.setAttribute('tabindex','-1');li.focus({preventScroll:true});}catch(_){}}
    }else{
      galeria(v);pula(porLink?0:pos[v.id]||0);
      try{v.setAttribute('tabindex','-1');v.focus({preventScroll:true});}catch(_){}
    }
    prog();
  }
  function fim(){completo=true;if(relogio)clearInterval(relogio);mostra();if(atual)galeria(atual);}
  addEventListener('hashchange',mostra);
  if(completo)fim();
  else{
    document.addEventListener('DOMContentLoaded',fim);
    relogio=setInterval(function(){if(document.getElementById('v-'+nome()))mostra();},150);
    mostra();
  }
  addEventListener('keydown',function(e){
    if(e.key!=='Escape')return;
    if(zoom.classList.contains('aberto')){e.preventDefault();fechaZoom();}
    else if(atual&&atual.id!=='v-capa'){location.hash='#sumario';}
  });
})();
"""

ZOOM_HTML = """<div id="zoom" role="dialog" aria-modal="true" aria-labelledby="zoom-rotulo">
  <div class="zoom-topo"><span id="zoom-rotulo"></span><span class="zoom-acoes"><button class="botao vazado" id="zoom-real" type="button">Tamanho real</button><button class="botao vazado" id="zoom-fechar" type="button">Fechar</button></span></div>
  <div class="rolo"></div>
</div>"""


def pagina(titulo, css, corpo, js="", descricao="", busca=""):
    # busca: o texto de <meta name="claude:search">, que o serviço de artefatos pede logo depois do <title>; só a
    # página única (e cada parte), que é o que se publica como artefato, o recebe: as demais páginas saem como antes
    return (
        "<!DOCTYPE html>\n<html lang=\"pt-BR\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        f"<title>{esc(titulo)}</title>\n"
        + (f"<meta name=\"claude:search\" content=\"{esc(busca)}\">\n" if busca else "")
        + (f"<meta name=\"description\" content=\"{esc(descricao)}\">\n" if descricao else "")
        + f"<style>\n{FONTES}\n{CSS_BASE}\n{css}\n</style>\n</head>\n<body>\n{corpo}\n"
        + (f"<script>\n{js}\n</script>\n" if js else "")
        + "</body>\n</html>\n"
    )


# ---------------------------------------------------------------- carga das matérias
class Materia:
    def __init__(self, pasta, ordem, total, edicao):
        # edicao é o nome da pasta da edição; data, os dez primeiros caracteres dele (a data exibida)
        self.pasta, self.ordem, self.total, self.edicao, self.data = pasta, ordem, total, edicao, edicao[:10]
        self.slug = os.path.basename(pasta)
        # origem.json só existe em matéria copiada para uma edição especial: diz onde ela saiu primeiro
        self.origem = ler_json(os.path.join(pasta, "origem.json"))
        self.fonte = ler_json(os.path.join(pasta, "fonte.json"), {})
        self.figuras = ler_json(os.path.join(pasta, "figuras.json"), [])
        self.editorial = ler_json(os.path.join(pasta, "editorial.json"), {})
        self.kit = ler_json(os.path.join(pasta, "kit.json"))
        self.blocos = blocos(os.path.join(pasta, "materia.md"))
        self.paras = [b for b in self.blocos if not FIG_RE.match(b)]
        self.palavras = sum(len(p.split()) for p in self.paras)
        self.minutos = max(1, round(self.palavras / 200))
        self.post = blocos(os.path.join(pasta, "post-blog.md")) if os.path.exists(os.path.join(pasta, "post-blog.md")) else None
        self._img = {}

    @property
    def titulo(self):
        return self.editorial.get("titulo") or self.fonte.get("titulo_original", self.slug)

    def imagem(self, fig):
        fid = fig["id"]
        if fid not in self._img:
            with Image.open(os.path.join(self.pasta, fig["arquivo"])) as im:
                im.load()
                branco = fundo_branco(im)
                b64, (w, h) = jpeg_b64(im, 1400, 88)
                mini, _ = jpeg_b64(im, 520, 80)
            self._img[fid] = {"b64": b64, "w": w, "h": h, "branco": branco, "mini": mini}
        return self._img[fid]

    def imagem_unica(self, fig):
        """Figura em WebP para a edição em arquivo único (a página inteira tem de caber em 16 MiB)."""
        chave = "u:" + fig["id"]
        if chave not in self._img:
            with Image.open(os.path.join(self.pasta, fig["arquivo"])) as im:
                im.load()
                branco = fundo_branco(im)
                b64, (w, h) = webp_b64(im, 1400, 82)
            self._img[chave] = {"b64": b64, "w": w, "h": h, "branco": branco}
        return self._img[chave]


def veiculo_curto(f):
    """Nome curto do veículo para a capa (sem parênteses nem complementos)."""
    if f.get("veiculo_curto"):
        return str(f["veiculo_curto"])
    v = str(f.get("veiculo", ""))
    return re.split(r"\s*[(;]", v)[0].strip() or v


def ficha_tecnica(m):
    f = m.fonte
    itens = [("Fonte", esc(f.get("veiculo_curto") or f.get("veiculo", "")))]
    ident = []
    doi = f.get("doi") or f.get("doi_arxiv")
    if doi:
        ident.append(f'<a href="https://doi.org/{esc(doi)}">DOI {esc(doi).replace("/", "/<wbr>")}</a>')
    if f.get("arxiv"):
        ident.append(f'<a href="https://arxiv.org/abs/{esc(f["arxiv"])}">arXiv:{esc(f["arxiv"])}</a>')
    if not ident and f.get("url_principal"):
        ident.append(f'<a href="{esc(f["url_principal"])}">{esc(host_de(f["url_principal"]))}</a>')
    itens.append(("Identificador", "<br>".join(ident)))
    aut = f.get("autores") or []
    if aut:
        nomes = aut[0] if len(aut) == 1 else (" e ".join(aut) if len(aut) == 2 else f"{aut[0]} e mais {len(aut) - 1}")
        if f.get("autores_nota"):  # lista resumida (colaboração enorme): a nota diz quantos assinam
            nomes = f"{aut[0]} {f['autores_nota']}"
        itens.append(("Autoria", esc(nomes)))
    itens.append(("Figuras", f'{len(m.figuras)} · {esc(f.get("licenca_curta") or f.get("licenca", ""))}'))
    return "<dl class=\"ficha\">" + "".join(f"<div><dt>{r}</dt><dd>{v}</dd></div>" for r, v in itens if v) + "</dl>"


def render_newsletter(m, unico=False, ultima=None, seguinte=None):
    """Newsletter da matéria m. ultima é o número da última matéria da mesma página (numa parte da edição dividida,
    a última da parte); sem ele, a última da edição. "Próxima matéria" só aparece antes dela. seguinte, só numa parte
    da edição dividida que não é a última e cuja parte seguinte já tem artefato: (número, endereço) da parte seguinte,
    para o botão "Continua na parte N" no fim da última matéria da parte."""
    e, f = m.editorial, m.fonte
    pre = f"m{m.ordem}-" if unico else ""
    figs = {x["id"]: x for x in m.figuras}
    partes, primeiro, n_fig = [], True, 0
    for b in m.blocos:
        mm = FIG_RE.match(b)
        if mm:
            fig = figs.get(mm.group(1))
            if not fig:
                continue
            n_fig += 1
            im = m.imagem_unica(fig) if unico else m.imagem(fig)
            classes = "fig" + ("" if im["branco"] else " foto") + (" alta" if im["h"] / im["w"] > 1.15 else "")
            partes.append(
                f'<figure class="{classes}" id="{pre}{esc(fig["id"])}"><div class="passe">'
                f'<img src="data:image/{"webp" if unico else "jpeg"};base64,{im["b64"]}" width="{im["w"]}" height="{im["h"]}" alt="{esc(simples(fig.get("alt", "")))}" loading="lazy" decoding="async"></div>'
                f'<figcaption><span class="topo-leg"><span class="rot">Figura {n_fig}</span>'
                f'<button class="amplia" type="button" aria-label="Ampliar a figura {n_fig}">Ampliar</button></span>{rico(fig.get("legenda_pt", ""))}'
                f'<span class="cred">{rico(fig.get("credito", ""))}</span></figcaption></figure>'
            )
        else:
            cls = ' class="abre"' if primeiro else ""
            partes.append(f"<p{cls}>{rico(b)}</p>")
            primeiro = False
    cit = liga_ident(rico(f.get("citacao_completa", "")))
    links = []
    if f.get("url_principal") and f'href="{esc(f["url_principal"])}"' not in cit:
        links.append(f'<a href="{esc(f["url_principal"])}">{esc(f["url_principal"])}</a>')
    links_html = f'<p>{" · ".join(links)}</p>' if links else ""
    # matéria copiada para uma edição especial: a pauta e a primeira publicação têm a data da edição de origem
    o = m.origem or {}
    data_pauta = str(o.get("data") or str(o.get("edicao") or "")[:10] or m.data)
    # sem origem.json, a linha "Pauta" leva a data do post (do endereço /AAAA/MM/DD/ no Astrobiology.com): o editor
    # pode pôr na edição de um dia um post publicado no dia anterior
    dia_post = re.search(r"astrobiology\.com/(\d{4})/(\d{2})/(\d{2})/", str(f.get("url_astrobiology") or ""))
    data_linha = data_pauta if m.origem or not dia_post else "-".join(dia_post.groups())
    tit_pauta = str(f.get("titulo_astrobiology") or f.get("titulo_original", "")).strip()
    fim_pauta = "" if tit_pauta.endswith(("?", "!", ".")) else "."   # título com interrogação não ganha ponto a mais
    pauta = f'<p>Pauta: <a href="{esc(f.get("url_astrobiology", "#"))}">Astrobiology.com</a>, edição de {data_extenso(data_linha)} — <em>{esc(tit_pauta)}</em>{fim_pauta}</p>' if f.get("url_astrobiology") else ""
    if f.get("url_universetoday"):
        # edição feita da fila do Universe Today (CC BY 4.0): o crédito ao post e a quem o assina é obrigatório
        tit_ut = str(f.get("titulo_universetoday") or f.get("titulo_original", "")).strip()
        autor_ut = str(f.get("autor_universetoday") or "").strip()
        pauta += (f'<p>Pauta: <a href="{esc(f["url_universetoday"])}">Universe Today</a>{", texto de " + esc(autor_ut) if autor_ut else ""} — '
                  f'<em>{esc(tit_ut)}</em>{"" if tit_ut.endswith(("?", "!", ".")) else "."} Conteúdo do site sob '
                  '<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>')
    if f.get("url_episodio"):
        # edição feita de um episódio do podcast Astronomy Daily: o crédito ao episódio é obrigatório
        tit_ep = str(f.get("titulo_episodio") or "").strip()
        pauta += (f'<p>Pauta: podcast <a href="{esc(f["url_episodio"])}">Astronomy Daily</a>, episódio '
                  f'<em>{esc(tit_ep)}</em>{"" if tit_ep.endswith(("?", "!", ".")) else "."}</p>')
    if m.origem:
        onde = {"avulsa": "como matéria avulsa em ", "especial": "na edição especial de ", "universe-today": "na edição Universe Today de ", "astronomy-daily": "na edição Astronomy Daily de "}.get(o.get("tipo"), "na edição de ")
        pauta += f"<p>Publicada antes {onde}{data_extenso(data_pauta)}.</p>"
    lic_txt = str(f.get("licenca_curta") or f.get("licenca") or "").rstrip(". ")
    if lic_txt and f.get("licenca_url"):
        lic = f'<p>Licença das figuras: <a href="{esc(f["licenca_url"])}">{esc(lic_txt)}</a>.</p>'
    else:
        lic = f"<p>Licença das figuras: {esc(lic_txt)}.</p>" if lic_txt else ""
    volta = "#sumario" if unico else "../index.html"
    kit_href = f"#kit-{m.ordem}" if unico else "kit.html"
    proxima = f'<a class="botao vazado" href="#materia-{m.ordem + 1}">Próxima matéria</a>' if unico and m.ordem < (ultima or m.total) else ""
    if unico and seguinte and m.ordem == ultima:
        proxima = f'<a class="botao vazado" href="{esc(seguinte[1])}">Continua na parte {seguinte[0]}</a>'
    tag = "div" if unico else "main"
    # em tela muito estreita a página única esconde "Matéria N de M" e deixa só "ver edição"; com uma matéria só
    # (matéria avulsa) não há posição a mostrar, e os links levam à capa
    pos = "" if m.total == 1 else (f'<span class="pos">Matéria {m.ordem} de {m.total} · </span>' if unico else f"Matéria {m.ordem} de {m.total} · ")
    ver = "ver capa" if m.total == 1 else "ver edição"
    todas = "Voltar à capa" if m.total == 1 else "Todas as matérias da edição"
    miolo = f"""<nav class="barra" aria-label="Navegação da newsletter">
  <a class="marca" href="{volta}" data-volta>Space<span>·</span>Today</a>
  <span>Newsletter · {data_extenso(m.data)}</span>
  <a href="{volta}" data-volta>{pos}{ver}</a>
</nav>
<header class="cabeca">
  <p class="cartola">{esc(e.get("cartola", ""))}</p>
  <h1>{rico(m.titulo)}</h1>
  <p class="linha-fina">{rico(e.get("linha_fina", ""))}</p>
  <p class="assina"><span>Por <strong>Sérgio Sacani</strong> · Space Today</span><span class="sep">/</span><span>{data_extenso(m.data)}</span><span class="sep">/</span><span>{milhar(m.palavras)} palavras · {m.minutos} min de leitura</span></p>
  {ficha_tecnica(m)}
</header>
<{tag} class="corpo">
{chr(10).join(partes)}
<section class="fonte" aria-label="Fonte">
  <h2>Fonte</h2>
  <p class="cit">{cit}</p>
  {links_html}
  {pauta}
  {lic}
  <div class="acoes"><a class="botao" href="{kit_href}" data-interno>Kit de divulgação desta matéria</a><a class="botao vazado" href="{volta}" data-volta>{todas}</a>{proxima}</div>
</section>
</{tag}>"""
    rodape = '<footer class="rodape-site"><p>Space Today · newsletter de astronomia e exploração espacial de Sérgio Sacani. Texto original em português a partir da fonte indicada acima; figuras reproduzidas com crédito aos autores.</p></footer>'
    if unico:
        return f'<article class="vista" id="v-materia-{m.ordem}" data-titulo="{esc(simples(aspas(m.titulo)))}" hidden>\n{miolo}\n{rodape}\n</article>'
    corpo = '<div id="progresso"></div>\n' + miolo + "\n" + ZOOM_HTML + "\n" + rodape
    return pagina(simples(aspas(m.titulo)), CSS_NEWS, corpo, JS_NEWS, simples(e.get("linha_fina", "")))


def md_leve(txt):
    """Markdown simples (títulos, listas, tabelas como texto, parágrafos) -> HTML para relatórios internos."""
    out, lista, tabela = [], [], []

    def inline(t):
        t = esc(t)
        t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
        t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
        t = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", t)
        return t

    def fecha():
        if lista:
            if all(n is not None for n, _ in lista):
                out.append("<ol>" + "".join(f'<li value="{n}">{x}</li>' for n, x in lista) + "</ol>")
            else:
                out.append("<ul>" + "".join(f"<li>{x}</li>" for _, x in lista) + "</ul>")
            lista.clear()
        if tabela:
            out.append("<pre>" + esc("\n".join(tabela)) + "</pre>")
            tabela.clear()

    for ln in txt.replace("\r\n", "\n").split("\n"):
        s_ = ln.strip()
        if not s_:
            fecha()
        elif s_.startswith("#"):
            fecha()
            out.append(f"<h3>{inline(s_.lstrip('#').strip())}</h3>")
        elif s_.startswith("|"):
            if lista:
                fecha()
            tabela.append(s_)
        elif re.match(r"^(?:[-*•]|\d+[.)])\s+", s_):
            num = re.match(r"^(\d+)[.)]\s+", s_)
            num = int(num.group(1)) if num else None
            if tabela or (lista and (lista[-1][0] is None) != (num is None)):
                fecha()
            lista.append([num, inline(re.sub(r"^(?:[-*•]|\d+[.)])\s+", "", s_))])
        elif lista and ln.startswith((" ", "\t")):
            lista[-1][1] += " " + inline(s_)
        else:
            fecha()
            out.append(f"<p>{inline(s_)}</p>")
    fecha()
    return "".join(out)


def painel_recolhido(pid, titulo, miolo_html, texto_copia=None):
    attr = f' data-texto="{esc(texto_copia)}"' if texto_copia is not None else ""
    bot = f'<p style="margin:0 0 14px"><button class="copiar" type="button" data-alvo="{pid}">Copiar</button></p>' if texto_copia is not None else ""
    return (f'<details class="painel"><summary><h2>{esc(titulo)}</h2></summary>'
            f'<div class="miolo">{bot}<div id="{pid}"{attr}>{miolo_html}</div></div></details>')


def painel(pid, titulo, miolo_html, texto_copia=None, copiar=True):
    attr = f' data-texto="{esc(texto_copia)}"' if texto_copia is not None else ""
    bot = f'<button class="copiar" type="button" data-alvo="{pid}">Copiar</button>' if copiar else ""
    return f'<section class="painel"><header><h2>{esc(titulo)}</h2>{bot}</header><div class="miolo" id="{pid}"{attr}>{miolo_html}</div></section>'


def render_kit(m, unico=False):
    e, f, k = m.editorial, m.fonte, m.kit or {}
    pre = f"k{m.ordem}-" if unico else ""
    blocos_html = []
    # metadados editoriais (FASE 5 da skill)
    tags_blog = ", ".join(e.get("tags_blog", []))
    fontes = "".join(f"<div>{com_links(rico(fonte_txt(x)))}</div>" for x in e.get("fontes", []))
    chamada = esc(e.get("chamada_redes", "")).replace("\n", "<br>")
    meta_txt = "\n".join([
        "METADADOS EDITORIAIS", "",
        f"Título sugerido: {simples(e.get('titulo', ''))}",
        f"Linha fina sugerida: {simples(e.get('linha_fina', ''))}",
        f"Chamada para redes sociais: {e.get('chamada_redes', '')}",
        f"Tags para blog: {tags_blog}",
        f"Estimativa de palavras: {m.palavras}",
        f"Nível técnico do texto: {e.get('nivel_tecnico', '')}",
        "Fontes utilizadas: " + "; ".join(simples(fonte_txt(x)) for x in e.get("fontes", [])),
    ])
    blocos_html.append(painel(pre + "meta", "Metadados editoriais", (
        f"<dl><dt>Título sugerido</dt><dd>{rico(e.get('titulo', ''))}</dd>"
        f"<dt>Linha fina sugerida</dt><dd>{rico(e.get('linha_fina', ''))}</dd>"
        f"<dt>Chamada para redes</dt><dd>{chamada}</dd>"
        f"<dt>Tags para blog</dt><dd>{esc(tags_blog)}</dd>"
        f"<dt>Palavras</dt><dd>{milhar(m.palavras)} (contagem real do texto)</dd>"
        f"<dt>Nível técnico</dt><dd>{esc(e.get('nivel_tecnico', ''))}</dd>"
        f"<dt>Fontes utilizadas</dt><dd>{fontes}</dd></dl>"), meta_txt))
    if k.get("tags_maiusculas"):
        t = ", ".join(k["tags_maiusculas"])
        blocos_html.append(painel(pre + "tags", "30 tags para blog", f'<p class="tags">{esc(t)}</p>', t))
    mt = k.get("meta_texto")
    if mt:
        txt = "\n\n".join([mt.get("chamada", ""), mt.get("manchete", "")] + list(mt.get("paragrafos", [])) + [" ".join(mt.get("hashtags", []))])
        miolo = (f"<p>{esc(mt.get('chamada', ''))}</p><p class=\"manchete\">{esc(mt.get('manchete', ''))}</p>"
                 + "".join(f"<p>{esc(p)}</p>" for p in mt.get("paragrafos", []))
                 + f"<p>{esc(' '.join(mt.get('hashtags', [])))}</p>")
        blocos_html.append(painel(pre + "metatexto", "Meta-texto para redes sociais", miolo, txt))
    seo = k.get("seo")
    if seo:
        alts = "".join(f"<div>{esc(a)}</div>" for a in seo.get("alternativos", []))
        seo_txt = "\n".join([
            f"Título SEO: {seo.get('titulo', '')}",
            *[f"Título alternativo {i}: {a}" for i, a in enumerate(seo.get('alternativos', []), 1)],
            f"Linha fina: {seo.get('linha_fina', '')}",
            f"Meta-descrição: {seo.get('meta_descricao', '')}",
            f"Slug: {seo.get('slug', '')}",
            f"Palavra-chave principal: {seo.get('palavra_chave', '')}",
            f"Palavras-chave secundárias: {', '.join(seo.get('secundarias', []))}",
        ])
        blocos_html.append(painel(pre + "seo", "Postagem curta · bloco SEO", (
            f"<dl><dt>Título SEO</dt><dd>{esc(seo.get('titulo', ''))} <span style=\"color:var(--tinta-3)\">({len(seo.get('titulo', ''))} caracteres)</span></dd>"
            f"<dt>Alternativos</dt><dd>{alts}</dd>"
            f"<dt>Linha fina</dt><dd>{esc(seo.get('linha_fina', ''))}</dd>"
            f"<dt>Meta-descrição</dt><dd>{esc(seo.get('meta_descricao', ''))} <span style=\"color:var(--tinta-3)\">({len(seo.get('meta_descricao', ''))} caracteres)</span></dd>"
            f"<dt>Slug</dt><dd>{esc(seo.get('slug', ''))}</dd>"
            f"<dt>Palavra-chave</dt><dd>{esc(seo.get('palavra_chave', ''))}</dd>"
            f"<dt>Secundárias</dt><dd>{esc(', '.join(seo.get('secundarias', [])))}</dd></dl>"), seo_txt))
    if m.post:
        brief = {int(b.get("n", 0)): b for b in (k.get("briefing_imagens") or [])}
        partes, n_p, n_w = [], 0, 0
        for b in m.post:
            im = re.fullmatch(r"\[IMAGEM (\d)\]", b)
            if im:
                br = brief.get(int(im.group(1)), {})
                partes.append(f'<div class="img"><b>Imagem {im.group(1)} · 16:9 · {esc(br.get("posicao", ""))}</b>{esc(br.get("cena", "A definir"))}</div>')
            elif b.startswith("## "):
                partes.append(f"<h3>{rico(b[3:])}</h3>")
            else:
                if not re.match(r"(O estudo (foi|está|será) |Saiba mais:)", b):
                    n_p += 1
                    n_w += len(b.split())
                bb = rico(b)
                bb = re.sub(r"(https?://[^\s<]+)", r'<a href="\1">\1</a>', bb)
                partes.append(f"<p>{bb}</p>")
        titulo_post = (seo or {}).get("titulo", m.titulo)
        linha_post = (seo or {}).get("linha_fina", "")
        texto_post = "\n\n".join([titulo_post, linha_post] + [b[3:] if b.startswith("## ") else b for b in m.post])
        blocos_html.append(painel(pre + "post", f"Postagem no estilo Universe Today / Space.com · {n_w} palavras · {n_p} parágrafos",
                                  f'<div class="post"><p class="manchete">{esc(titulo_post)}</p><p><em>{esc(linha_post)}</em></p>{"".join(partes)}</div>', texto_post))
        if brief:
            bl = "".join(f"<dt>Imagem {n} · {esc(b.get('posicao', ''))}</dt><dd>{esc(b.get('cena', ''))}<br><span style=\"color:var(--tinta-3)\">Entra: {esc(b.get('paragrafo', ''))}</span></dd>" for n, b in sorted(brief.items()))
            bt = "\n".join(f"Imagem {n} ({b.get('posicao', '')}), 16:9: {b.get('cena', '')} — entra {b.get('paragrafo', '')}" for n, b in sorted(brief.items()))
            blocos_html.append(painel(pre + "briefing", "Briefing de imagens (16:9)", f"<dl>{bl}</dl>", bt))
    integra_txt = "\n\n".join(simples(aspas(p)) for p in m.paras)
    blocos_html.append(painel_recolhido(pre + "integra", f"Texto integral da reportagem para o portal · {milhar(m.palavras)} palavras",
                                        '<div class="integra">' + "".join(f"<p>{rico(p)}</p>" for p in m.paras) + "</div>", integra_txt))
    ver = os.path.join(m.pasta, "verificacao.md")
    if os.path.exists(ver):
        blocos_html.append(painel_recolhido(pre + "checagem", "Relatório de checagem de fatos (uso interno)", f'<div class="relatorio">{md_leve(ler(ver))}</div>'))
    if m.figuras:
        # mesma ordem e numeração da newsletter (ordem de entrada no texto)
        por_id = {x["id"]: x for x in m.figuras}
        ordem = [mm.group(1) for mm in (FIG_RE.match(b) for b in m.blocos) if mm and mm.group(1) in por_id]
        ordem += [x["id"] for x in m.figuras if x["id"] not in ordem]
        num = {fid: i for i, fid in enumerate(ordem, 1)}
        if unico:
            # na página única a miniatura reaproveita a imagem da newsletter e abre a ampliação
            gal = "".join(
                f'<button type="button" class="{"" if m.imagem_unica(x)["branco"] else "foto"}" data-fig="m{m.ordem}-{esc(x["id"])}" '
                f'title="{esc(simples(x.get("legenda_pt", "")))}" aria-label="Ampliar a figura {num[x["id"]]}">'
                f'<img data-de="m{m.ordem}-{esc(x["id"])}" alt="{esc(simples(x.get("alt", "")))}">'
                f'<span>Figura {num[x["id"]]} · {esc(os.path.basename(x["arquivo"]))}</span></button>'
                for x in (por_id[fid] for fid in ordem))
        else:
            gal = "".join(
                f'<a class="{"" if m.imagem(x)["branco"] else "foto"}" href="{esc(x["arquivo"])}" title="{esc(simples(x.get("legenda_pt", "")))}">'
                f'<img src="data:image/jpeg;base64,{m.imagem(x)["mini"]}" alt="{esc(simples(x.get("alt", "")))}" loading="lazy">'
                f'<span>Figura {num[x["id"]]} · {esc(os.path.basename(x["arquivo"]))}</span></a>'
                for x in (por_id[fid] for fid in ordem))
        grupos = {}
        for fid in ordem:
            grupos.setdefault(str(por_id[fid].get("credito", "")).strip(), []).append(num[fid])
        if len(grupos) == 1:
            creditos = f'<p class="creditos">{rico(next(iter(grupos)))}</p>' if next(iter(grupos)) else ""
        else:
            creditos = "".join(
                f'<p class="creditos">{"Figura" if len(ns) == 1 else "Figuras"} {", ".join(str(n) for n in ns)} — {rico(c)}</p>'
                for c, ns in grupos.items() if c)
        if unico:
            creditos += (f'<p class="creditos">Toque em uma figura para ampliar. Os arquivos PNG originais ficam na pasta '
                         f'<code>edicoes/{esc(m.edicao)}/{esc(m.slug)}/imagens/</code> do repositório.</p>')
        blocos_html.append(painel(pre + "imagens", ("Imagem extraída da fonte · 1 arquivo PNG" if len(m.figuras) == 1 else f"Imagens extraídas da fonte · {len(m.figuras)} arquivos PNG"),
                                  f'<div class="galeria">{gal}</div>{creditos}', copiar=False))
    volta = "#sumario" if unico else "../index.html"
    news_href = f"#materia-{m.ordem}" if unico else "index.html"
    tag = "div" if unico else "main"
    corpo = f"""<nav class="barra" aria-label="Navegação">
  <a class="marca" href="{volta}" data-volta>Space<span>·</span>Today</a>
  <span>Kit de divulgação · {data_extenso(m.data)}</span>
  <a href="{news_href}" data-interno>Voltar à newsletter</a>
</nav>
<{tag} class="kit">
  <p class="cartola">{esc(e.get("cartola", ""))}{"" if m.total == 1 else f" · matéria {m.ordem} de {m.total}"}</p>
  <h1>{rico(m.titulo)}</h1>
  <p class="sub">Tudo o que acompanha a newsletter: metadados editoriais, tags, meta-texto para as redes, a postagem curta para o blog e as imagens originais.</p>
  {chr(10).join(blocos_html)}
</{tag}>
<footer class="rodape-site"><p>Space Today · {data_extenso(m.data)}</p></footer>"""
    if unico:
        return f'<section class="vista" id="v-kit-{m.ordem}" data-titulo="Kit — {esc(simples(aspas(m.titulo)))}" hidden>\n{corpo}\n</section>'
    return pagina("Kit — " + simples(aspas(m.titulo)), CSS_KIT, corpo, JS_KIT)


def tipo_edicao(cfg):
    """Tipo da edição (campo "tipo" de edicao.json): diaria quando o campo falta."""
    return str(cfg.get("tipo") or "diaria")


def plural(n, um, varios):
    return f"{n} {um if n == 1 else varios}"


def titulo_pagina(ed, cfg, materias, parte=None):
    """(título, descrição) da página da capa e da página única, conforme o tipo da edição. Numa parte da edição
    dividida (parte, de Parte), título e descrição ganham "(parte I de N)" e o número é o das matérias da parte."""
    data, tipo = data_extenso(ed[:10]), tipo_edicao(cfg)
    suf = f" (parte {parte.i} de {parte.n})" if parte else ""
    if tipo == "avulsa":
        t = simples(materias[0].titulo)
        return f"Space Today — {t}", f"Newsletter Space Today: {t}" + ("" if t.endswith((".", "?", "!")) else ".")
    n = plural(len(materias), "matéria", "matérias")
    if tipo == "especial":
        return (f"Space Today — edição especial de {data}{suf}",
                f"Newsletter Space Today, edição especial de {data}{suf}: {n} de astronomia e astrobiologia.")
    if tipo == "universe-today":
        return (f"Space Today — edição Universe Today de {data}{suf}",
                f"Newsletter Space Today, edição Universe Today de {data}{suf}: {n} de astronomia e exploração espacial.")
    if tipo == "astronomy-daily":
        return (f"Space Today — edição Astronomy Daily de {data}{suf}",
                f"Newsletter Space Today, edição Astronomy Daily de {data}{suf}: {n} de astronomia e exploração espacial.")
    return f"Space Today — edição de {data}{suf}", f"Newsletter Space Today de {data}{suf}: {n} de astronomia e astrobiologia."


def busca_artefato(ed, cfg, materias, parte=None):
    """Texto de <meta name="claude:search"> da página única: de duas a quatro frases, abaixo de 600 caracteres, sobre o
    que a página é e como se usa, sem nome de pessoa nem nada que a própria página não mostre."""
    data, tipo = data_extenso(ed[:10]), tipo_edicao(cfg)
    suf = f" (parte {parte.i} de {parte.n})" if parte else ""
    if tipo == "avulsa":
        o_que = f"Newsletter Space Today em português, matéria avulsa de {data}: reportagem de astronomia ou astrobiologia em texto integral, com as figuras originais da fonte, legendas, créditos e o kit de divulgação."
    else:
        n = plural(len(materias), "matéria", "matérias")
        nome = {"especial": "edição especial", "universe-today": "edição Universe Today", "astronomy-daily": "edição Astronomy Daily"}.get(tipo, "edição")
        figs = "ilustrações explicativas" if tipo == "astronomy-daily" else "as figuras originais da fonte"
        o_que = f"Newsletter Space Today em português, {nome} de {data}{suf}: {n} de astronomia e astrobiologia em texto integral, cada uma com {figs}, legendas, créditos e o kit de divulgação."
    t = (o_que + " O leitor escolhe a matéria no sumário da capa, lê a reportagem, abre as figuras em tamanho real e copia os textos do kit."
         " Página de leitura longa, como a edição digital de uma revista de divulgação científica.")
    return t if len(t) < 600 else o_que


def rotulo_edicao(ed, cfg, materias):
    """Rótulo da edição nas listas "Outras edições" e "Edições anteriores": a data e, fora das diárias, o nome."""
    data, tipo = data_extenso(ed[:10]), tipo_edicao(cfg)
    if tipo == "avulsa":
        return f"{data}: {simples(cfg.get('rotulo') or '') or simples(materias[0].titulo)}"
    if tipo == "especial":
        return f"{data}: {simples(cfg.get('rotulo') or '') or simples(cfg.get('titulo_capa') or '') or 'edição especial'}"
    if tipo == "universe-today":
        return f"{data}: {simples(cfg.get('rotulo') or '') or 'edição Universe Today'}"
    if tipo == "astronomy-daily":
        return f"{data}: {simples(cfg.get('rotulo') or '') or 'edição Astronomy Daily'}"
    return data


def nota_resumo(materias):
    """Frase da pauta para a edição com reportagem curta (tipo resumo: "extensao": "curta" em fonte.json), escrita a partir
    do resumo do artigo e do comunicado porque o texto completo não pôde ser lido; vazia nas demais edições."""
    n = sum(1 for m in materias if str(m.fonte.get("extensao") or "").strip() == "curta")
    if not n:
        return ""
    if n == 1:
        return (" Uma das newsletters é mais curta: o texto completo do artigo não pôde ser consultado, e ela parte do resumo "
                "publicado pela revista e do comunicado da instituição, como informa no próprio texto.")
    return (f" {NUMEROS.get(n, str(n)).capitalize()} newsletters são mais curtas: o texto completo dos artigos não pôde ser consultado, "
            "e elas partem do resumo publicado pela revista e do comunicado da instituição, como informam no próprio texto.")


def pauta_capa(ed, cfg, n, materias=()):
    """Parágrafo da seção "pauta" da capa: de onde vieram as matérias da edição. Sem resumo no X, a frase cita também,
    com a quantidade, os posts de outros dias que o editor pôs na edição (data do endereço /AAAA/MM/DD/ em url_astrobiology)."""
    tipo = tipo_edicao(cfg)
    if tipo == "avulsa":
        fonte = str(cfg.get("fonte_editor") or "").strip().rstrip(".")
        url = str(cfg.get("fonte_editor_url") or "").strip()
        link = f' (<a href="{esc(url)}">{esc(host_de(url))}</a>)' if url else ""
        return (f'<p>Pauta: fonte primária enviada pelo editor do Space Today{" — " + rico(fonte) if fonte else ""}{link}. '
                'A matéria foi escrita a partir dessa fonte, citada ao pé da newsletter, com DOI ou identificador do arXiv quando há artigo.</p>')
    if tipo == "especial":
        if n == 1:
            return ('<p>Esta edição especial reúne uma matéria publicada antes pelo Space Today, como matéria avulsa ou em edição diária. '
                    'Ela mantém o texto, as figuras e o kit de divulgação da publicação original; a origem está indicada ao pé da newsletter.</p>')
        return (f'<p>Esta edição especial reúne {NUMEROS.get(n, str(n))} matérias publicadas antes pelo Space Today, como matérias avulsas ou em edições diárias. '
                'Cada uma mantém o texto, as figuras e o kit de divulgação da publicação original; a origem está indicada ao pé de cada newsletter.</p>')
    if tipo == "universe-today":
        return ('<p>Pauta: posts do <a href="https://www.universetoday.com/">Universe Today</a>, site de notícias de espaço e astronomia que publica sob '
                'licença <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Cada matéria foi escrita a partir da fonte original a que o post leva '
                '(artigo científico, comunicado ou entrevista), citada ao pé da respectiva newsletter junto com o post e quem o assina.</p>')
    if tipo == "astronomy-daily":
        return (f'<p>Pauta: as notícias de um episódio do podcast <a href="{esc(cfg.get("pauta_url", ""))}">Astronomy Daily</a>, sem as de observação do céu '
                'e as de lançamento de foguetes. Cada matéria foi apurada e escrita a partir das fontes originais (artigo científico, comunicado ou notícia), citadas ao pé '
                'da respectiva newsletter. As imagens são concepções artísticas do Space Today geradas por inteligência artificial, e não fotografias.</p>')
    pauta_url = cfg.get("pauta_url", "")
    if pauta_url and host_de(pauta_url) not in ("x.com", "twitter.com"):
        # sem resumo único no X: pauta_url é o arquivo do dia do site; os links vieram do editor ou, quando pauta_descricao começa com "Arquivo do dia", do próprio arquivo
        dias = [re.search(r"astrobiology\.com/(\d{4})/(\d{2})/(\d{2})/", str(m.fonte.get("url_astrobiology") or "")) for m in materias]
        outros = ["-".join(x.groups()) for x in dias if x and "-".join(x.groups()) != ed[:10]]
        extra = "".join(f" e {NUMEROS.get(outros.count(d), str(outros.count(d)))} de {data_extenso(d)}" for d in sorted(set(outros)))
        return (f'<p>Pauta do dia: as matérias publicadas pelo <a href="{esc(pauta_url)}">Astrobiology.com</a> em {data_extenso(ed[:10])}{extra}, '
                f'{"reunidas a partir do arquivo do dia do site" if str(cfg.get("pauta_descricao") or "").startswith("Arquivo do dia") else "com os links enviados pelo editor do Space Today"}. Cada matéria foi escrita a partir da fonte original (artigo científico, '
                f'comunicado, notícia institucional ou relato de campo), citada ao pé da respectiva newsletter, com DOI ou identificador do arXiv quando há artigo.{nota_resumo(materias)}</p>')
    return (f'<p>Pauta do dia: o resumo publicado pelo <a href="{esc(pauta_url)}">@astrobiology no X</a> em {data_extenso(ed[:10])}, '
            'com os links do <a href="https://astrobiology.com/">Astrobiology.com</a>. Cada matéria foi escrita a partir da fonte original (artigo científico, '
            f'comunicado, notícia institucional ou relato de campo), citada ao pé da respectiva newsletter, com DOI ou identificador do arXiv quando há artigo.{nota_resumo(materias)}</p>') if pauta_url else ""


# rótulo da barra e cartola da capa, por tipo de edição ({d} é a data por extenso)
BARRA_CAPA = {"diaria": "Newsletter diária", "avulsa": "Matéria avulsa", "especial": "Edição especial", "universe-today": "Edição Universe Today", "astronomy-daily": "Edição Astronomy Daily"}
CARTOLA_CAPA = {"diaria": "Edição de {d}", "avulsa": "Matéria avulsa · {d}", "especial": "Edição especial · {d}", "universe-today": "Edição Universe Today · {d}", "astronomy-daily": "Edição Astronomy Daily · {d}"}


def item_sumario(m, prefixo, unico=False):
    """Item da matéria m no sumário da capa."""
    e = m.editorial
    href = f"#materia-{m.ordem}" if unico else f"{prefixo}{m.slug}/index.html"
    href_kit = f"#kit-{m.ordem}" if unico else f"{prefixo}{m.slug}/kit.html"
    dl = "" if unico else f' data-leitor="materia-{m.ordem}" data-titulo="{esc(simples(aspas(m.titulo)))}"'
    dl_kit = "" if unico else f' data-leitor="kit-{m.ordem}" data-titulo="Kit — {esc(simples(aspas(m.titulo)))}"'
    mini = ""
    if m.figuras:
        im = m.imagem(m.figuras[0])
        mini = (f'<a class="mini{"" if im["branco"] else " foto"}" href="{href}"{dl} tabindex="-1" aria-hidden="true">'
                f'<img src="data:image/jpeg;base64,{im["mini"]}" alt="" loading="lazy"></a>')
    return f"""<li id="materia-{m.ordem}-item">
  <div class="num" aria-hidden="true">{m.ordem:02d}</div>
  <div>
    <p class="cartola">{esc(e.get("cartola", ""))}</p>
    <h2><a href="{href}"{dl}>{rico(m.titulo)}</a></h2>
    <p class="fina">{rico(e.get("linha_fina", ""))}</p>
    <p class="meta">{milhar(m.palavras)} palavras · {m.minutos} min de leitura · {len(m.figuras)} {"figura" if len(m.figuras) == 1 else "figuras"} · {esc(veiculo_curto(m.fonte))}</p>
    <div class="acoes"><a class="botao" href="{href}"{dl}>Ler a newsletter</a><a class="botao vazado" href="{href_kit}"{dl_kit}>Kit de divulgação</a></div>
  </div>
  {mini}
</li>"""


class Parte:
    """Uma das páginas de uma edição dividida (campo "partes" de edicao.json): a parte i de n. grupos traz as matérias
    de cada parte, na ordem da edição; urls, o endereço do artefato de cada parte ("" enquanto não há)."""
    def __init__(self, i, grupos, urls):
        self.i, self.n, self.grupos, self.urls = i, len(grupos), grupos, urls
        self.total = sum(len(g) for g in grupos)


def e_lista(itens):
    return itens[0] if len(itens) == 1 else ", ".join(itens[:-1]) + " e " + itens[-1]


def quais_materias(g):
    """'a matéria 06', 'as matérias 08 e 09' ou 'as matérias 01 a 05', com a numeração da edição."""
    if len(g) == 1:
        return f"a matéria {g[0].ordem:02d}"
    return f"as matérias {g[0].ordem:02d} {'e' if len(g) == 2 else 'a'} {g[-1].ordem:02d}"


def faixa_partes(parte, tipo):
    """Faixa da capa de uma parte: qual parte é, o que ela traz e o título de cada matéria das outras partes, com o
    link do artefato da outra parte quando ele já existe (artefatos_partes de edicao.json)."""
    outras, blocos_ = [j for j in range(1, parte.n + 1) if j != parte.i], []
    for j in outras:
        g, url = parte.grupos[j - 1], parte.urls[j - 1]
        rot = f'<a href="{esc(url)}">Parte {j}</a>' if url else f"Parte {j}"
        itens = "".join(
            f'<li data-materia="{m.ordem}"><span class="n">{m.ordem:02d}</span><span class="t">'
            + (f'<a href="{esc(url)}">{rico(m.titulo)}</a>' if url else rico(m.titulo)) + "</span></li>"
            for m in g)
        blocos_.append(f'<div class="partes-outra" data-parte="{j}"><p class="partes-tit">{rot} · {quais_materias(g)}'
                       f'{"" if url else " · publicada em outra página"}</p><ol>{itens}</ol></div>')
    edicao = "Esta edição especial" if tipo == "especial" else "Esta edição"
    return (f'<section class="partes" data-parte="{parte.i}" data-partes="{parte.n}" aria-labelledby="partes-rot">\n'
            f'  <p class="partes-rot" id="partes-rot">Parte {parte.i} de {parte.n}</p>\n'
            f'  <p>{edicao} tem {NUMEROS.get(parte.total, str(parte.total))} matérias e saiu em {NUMEROS.get(parte.n, str(parte.n))} páginas, '
            f'porque com todas as figuras ela não cabe numa só. Esta é a parte {parte.i}, com '
            f'{quais_materias(parte.grupos[parte.i - 1])}, no sumário abaixo. As outras estão '
            f'{"na parte" if len(outras) == 1 else "nas partes"} {e_lista([str(j) for j in outras])}:</p>\n  '
            + "\n  ".join(blocos_) + "\n</section>")


def render_capa(ed, materias, prefixo, edicoes, cfg, unico=False, anteriores=(), capa=("", ""), parte=None):
    """Capa da edição da pasta ed. edicoes e anteriores são listas de (pasta, endereço, rótulo). parte (de Parte), só
    na página única de uma edição dividida: a capa traz só as matérias da parte e a faixa que cita as outras."""
    data, tipo = ed[:10], tipo_edicao(cfg)
    itens = [item_sumario(m, prefixo, unico) for m in materias]
    n = len(materias)
    total_pal = sum(m.palavras for m in materias)
    total_fig = sum(len(m.figuras) for m in materias)
    # com uma matéria só (matéria avulsa), a linha de números vai para o singular e perde o "no total"
    numeros = (f'<span><b>{n}</b> {"matéria" if n == 1 else "matérias"}</span><span><b>{milhar(total_pal)}</b> palavras</span>'
               f'<span><b>{total_fig}</b> {"ilustrações" if tipo_edicao(cfg) == "astronomy-daily" else "figura original" if total_fig == 1 else "figuras originais"}</span>'
               f'<span><b>{sum(m.minutos for m in materias)}</b> min de leitura{" no total" if n > 1 else ""}</span>')
    if parte:
        # numa parte, os totais são os da parte, e a linha diz isso
        numeros = (f'<span>Nesta parte: <b>{n}</b> das {parte.total} matérias</span><span><b>{milhar(total_pal)}</b> palavras</span>'
                   f'<span><b>{total_fig}</b> {"ilustrações" if tipo_edicao(cfg) == "astronomy-daily" else "figura original" if total_fig == 1 else "figuras originais"}</span>'
                   f'<span><b>{sum(m.minutos for m in materias)}</b> min de leitura</span>')
    outras = ""
    if unico and anteriores:
        outras = '<p class="outras">Edições anteriores: ' + " · ".join(f'<a href="{esc(u)}">{esc(r)}</a>' for d, u, r in anteriores) + "</p>"
    if len(edicoes) > 1 and not unico:
        outras = '<p class="outras">Outras edições: ' + " · ".join(f'<a href="{u}">{esc(r)}</a>' for d, u, r in edicoes if d != ed) + "</p>"
    pauta = pauta_capa(ed, cfg, parte.total if parte else n, [x for g in parte.grupos for x in g] if parte else materias)
    tag = "div" if unico else "main"
    leitor = "" if unico else f"""<div id="leitor" role="dialog" aria-modal="true" aria-labelledby="leitor-titulo">
  <div class="topo"><span id="leitor-titulo"></span><button class="botao vazado" id="leitor-fechar" type="button">{"Voltar à capa" if len(materias) == 1 else "Voltar à edição"}</button></div>
  <iframe title="Matéria da newsletter" src="about:blank"></iframe>
</div>"""
    corpo = f"""<nav class="barra" aria-label="Space Today">
  <span class="marca">Space<span>·</span>Today</span>
  <span>{BARRA_CAPA[tipo]}</span>
  <span>{data_extenso(data, com_dia=True)}</span>
</nav>
<header class="capa">
  <p class="cartola">{CARTOLA_CAPA[tipo].format(d=data_extenso(data))}{f" · parte {parte.i} de {parte.n}" if parte else ""}</p>
  <h1>{esc(capa[0])}</h1>
  <p class="olho">{rico(capa[1])}</p>
  <p class="numeros">{numeros}</p>{chr(10) + faixa_partes(parte, tipo) if parte else ""}
</header>
<{tag} class="capa" id="sumario" style="padding-top:0">
  <ol class="sumario">
{chr(10).join(itens)}
  </ol>
</{tag}>
<section class="pauta">{pauta}</section>
{outras}
{leitor}
<footer class="rodape-site"><p>Space Today · newsletter de astronomia e exploração espacial de Sérgio Sacani.</p></footer>"""
    if unico:
        return f'<div class="vista" id="v-capa">\n{corpo}\n</div>'
    titulo, descricao = titulo_pagina(ed, cfg, materias)
    return pagina(titulo, CSS_CAPA, corpo, JS_CAPA, descricao)


LIMITE_PAGINA = 16 * 1024 * 1024  # teto de uma página publicada como artefato


CSS_PARTES = """
/* edição dividida em partes: a faixa da capa diz qual parte é e cita as matérias das outras */
.capa .partes{margin:26px 0 0;padding:16px 20px;background:var(--fundo-2);border:1px solid var(--ambar);border-left-width:4px;border-radius:6px;
  font-family:var(--sans);font-size:.86rem;line-height:1.55;color:var(--tinta-2)}
.capa .partes p{max-width:760px;margin:0 0 10px}
.capa .partes .partes-rot{font-weight:600;font-size:.76rem;letter-spacing:.2em;text-transform:uppercase;color:var(--ambar)}
.capa .partes .partes-tit{font-weight:600;color:var(--tinta);margin:14px 0 6px}
.capa .partes ol{list-style:none;margin:0;padding:0}
.capa .partes li{display:flex;gap:10px;padding:3px 0}
.capa .partes li .n{flex:none;color:var(--ambar);font-variant-numeric:tabular-nums}
.capa .partes li .t{min-width:0;overflow-wrap:anywhere}
"""


def render_unico(ed, materias, cfg, anteriores=(), capa=("", ""), parte=None):
    """Edição inteira em um só arquivo: a capa, cada newsletter e cada kit são vistas trocadas pela âncora.
    Serve para publicar onde só a página principal é entregue (visualizadores que não carregam os demais arquivos).
    Com parte (de Parte), materias são só as da parte, e a página é uma das partes da edição dividida."""
    ultima = materias[-1].ordem if parte else None
    # fim da última matéria da parte: botão para a parte seguinte, quando ela já tem endereço
    seguinte = (parte.i + 1, parte.urls[parte.i]) if parte and parte.i < parte.n and parte.urls[parte.i] else None
    vistas = [render_capa(ed, materias, "", [], cfg, unico=True, anteriores=anteriores, capa=capa, parte=parte)]
    for m in materias:
        vistas.append(render_newsletter(m, unico=True, ultima=ultima, seguinte=seguinte))
        vistas.append(render_kit(m, unico=True))
    corpo = ('<div id="progresso"></div>\n' + ZOOM_HTML + '\n<div id="carregando" role="status" hidden>Carregando a matéria…</div>\n'
             + f"<script>\n{JS_UNICO}\n</script>\n" + '<main id="conteudo">\n' + "\n".join(vistas) + "\n</main>")
    titulo, descricao = titulo_pagina(ed, cfg, materias, parte)
    return pagina(titulo, CSS_NEWS + CSS_KIT + CSS_CAPA + CSS_UNICO + (CSS_PARTES if parte else ""), corpo, "", descricao,
                  busca_artefato(ed, cfg, materias, parte))


def peso_unico(m):
    """Bytes que a matéria m ocupa na página única: item do sumário, newsletter e kit (a medida da divisão em partes)."""
    return sum(len(x.encode("utf-8")) + 1 for x in (item_sumario(m, "", True), render_newsletter(m, unico=True), render_kit(m, unico=True)))


def melhor_divisao(pesos, n):
    """Tamanhos de n grupos consecutivos que minimizam o maior grupo (soma dos pesos); no empate, a primeira divisão."""
    import itertools
    k, melhor = len(pesos), None
    for cortes in itertools.combinations(range(1, k), n - 1):
        lim = (0,) + cortes + (k,)
        maior = max(sum(pesos[a:b]) for a, b in zip(lim, lim[1:]))
        if melhor is None or maior < melhor[0]:
            melhor = (maior, [b - a for a, b in zip(lim, lim[1:])])
    return melhor[1]


def agrupa(materias, tamanhos):
    """Lista de matérias -> grupos consecutivos com os tamanhos dados."""
    grupos, i = [], 0
    for t in tamanhos:
        grupos.append(materias[i:i + t])
        i += t
    return grupos


def pastas_de(g):
    """'pasta 07', 'pastas 09 e 10' ou 'pastas 02 a 06': as pastas das matérias de um grupo, para as mensagens ao editor."""
    if len(g) == 1:
        return f"pasta {g[0].slug[:2]}"
    return f"pastas {g[0].slug[:2]} {'e' if len(g) == 2 else 'a'} {g[-1].slug[:2]}"


def pedido_partes(ed, cfg, k):
    """Campo "partes" de edicao.json, conferido para uma edição de k matérias prontas: None (campo ausente ou 1, uma
    página só), um inteiro N >= 2 (N páginas; os cortes saem do tamanho de cada matéria) ou a lista dos tamanhos
    das partes, na ordem. Valor inválido encerra a montagem."""
    p = cfg.get("partes")
    if p is None or (type(p) is int and p == 1):
        return None
    if k < 2:
        sys.exit(f'edição {ed}: "partes" em edicao.json, mas a edição tem uma matéria só e não há o que dividir; apague o campo')
    if type(p) is int and 2 <= p <= k:
        return p
    if isinstance(p, list) and len(p) >= 2 and all(type(x) is int and x >= 1 for x in p) and sum(p) == k:
        return p
    sys.exit(f'edição {ed}: "partes" inválido em edicao.json ({json.dumps(p, ensure_ascii=False)}). A edição tem {k} matérias prontas: '
             f'use um inteiro de 2 a {k} (o número de páginas; o montador escolhe os cortes pelo tamanho) ou uma lista com o número '
             f'de matérias de cada parte, na ordem, somando {k} (por exemplo [{k - k // 2}, {k // 2}]); para uma página só, apague o campo')


def links_partes(ed, cfg, n):
    """Endereço do artefato de cada uma das n partes (campo artefatos_partes de edicao.json, gravado depois de
    publicar); "" onde ainda não há. Lista com outro número de entradas (divisão mudada depois) é ignorada, com aviso."""
    ap = cfg.get("artefatos_partes")
    if ap is None:
        return [""] * n
    if not isinstance(ap, list) or len(ap) != n:
        print(f"AVISO: edição {ed}: artefatos_partes em edicao.json não tem uma entrada por parte ({n}); as partes saem sem link entre si")
        return [""] * n
    urls = [str(x.get("url") or "").strip() if isinstance(x, dict) else "" for x in ap]
    return [u if u.startswith(("https://", "http://")) else "" for u in urls]


def recusa_teto(ed, materias, tam, pesos):
    """Mensagem da página única acima do teto, sem "partes": tamanho, figuras e a estimativa de cada parte com
    "partes": 2 (e 3, se 2 não couber). A divisão é decisão do editor; o montador não divide sozinho."""
    figs = sum(len(m.figuras) for m in materias)
    linhas = [f"edição {ed}: a página única tem {tam / 1048576:.1f} MiB ({plural(len(materias), 'matéria', 'matérias')}, "
              f"{plural(figs, 'figura', 'figuras')}) e passa do teto de 16 MiB de um artefato"]
    if len(materias) < 2:
        return linhas[0] + "; com uma matéria só, dividir em partes não resolve"
    linhas.append('O editor decide como dividir. Com a resposta, grave o campo "partes" em edicao.json e monte de novo. Estimativas:')
    base = tam - sum(pesos)
    for n in (2, 3):
        if n > len(materias):
            break
        tamanhos = melhor_divisao(pesos, n)
        grupos, cabe = [], True
        for i, g in enumerate(agrupa(list(zip(materias, pesos)), tamanhos), 1):
            est = base + sum(p for _, p in g)
            cabe = cabe and est <= LIMITE_PAGINA
            grupos.append(f"parte {i}, {pastas_de([m for m, _ in g])}, cerca de {est / 1048576:.1f} MiB")
        linhas.append(f'  "partes": {n} -> ' + "; ".join(grupos) + ("" if cabe else " (não cabe)"))
        if cabe:
            break
    # o exemplo de lista é a divisão que cabe; se nenhuma das estimadas cabe, a mensagem diz isso em vez de sugerir uma
    if cabe:
        linhas.append(f'  ou a lista com o número de matérias de cada parte, na ordem: "partes": {json.dumps(tamanhos)}')
    elif len(tamanhos) < len(materias):
        linhas.append(f'  nenhuma dessas divisões cabe: é preciso dividir em mais partes ("partes": {len(tamanhos) + 1} ou mais, ou uma lista com partes menores)')
    else:
        linhas.append("  nem com uma matéria por parte a edição cabe: dividir em partes não resolve")
    return "\n".join(linhas)


NUMEROS = {1: "uma", 2: "duas", 3: "três", 4: "quatro", 5: "cinco", 6: "seis", 7: "sete", 8: "oito", 9: "nove", 10: "dez"}

# Título e olho da capa vêm de edicao.json (titulo_capa e olho_capa), escritos a cada edição sobre as matérias do dia.
# A edição de 5 de dezembro de 2026 foi publicada antes de esses campos existirem; como uma edição anterior não é
# alterada (nem o edicao.json dela), o texto da capa dela fica guardado aqui. {n} é o número de matérias por extenso.
CAPAS_ANTIGAS = {
    "2026-12-05": ("{n} histórias do céu, do gelo e do laboratório",
                   "Da água sob o gelo de um lago antártico aos discos onde nascem planetas gigantes, passando pela química das "
                   "nuvens interestelares e pelo vento solar que varre Marte: as newsletters do dia, cada uma com o texto integral, "
                   "as figuras originais da fonte e o kit de divulgação."),
}
OLHO_PADRAO = "As newsletters do dia, cada uma com o texto integral, as figuras originais da fonte e o kit de divulgação."
OLHO_ESPECIAL = "As newsletters reunidas nesta edição especial, cada uma com o texto integral, as figuras originais da fonte e o kit de divulgação."
OLHO_ESPECIAL_UM = "A newsletter reunida nesta edição especial, com o texto integral, as figuras originais da fonte e o kit de divulgação."


def textos_capa(ed, cfg, materias):
    """(título, olho) da capa da edição: os de edicao.json; sem eles, o texto guardado da edição antiga, o título e a
    linha fina da matéria (matéria avulsa, sem aviso) ou um genérico."""
    if tipo_edicao(cfg) == "avulsa":
        m = materias[0]
        return ((cfg.get("titulo_capa") or "").strip() or simples(aspas(m.titulo)),
                (cfg.get("olho_capa") or "").strip() or simples(m.editorial.get("linha_fina", "")))
    n = len(materias)
    num = NUMEROS.get(n, str(n)).capitalize()
    antigo = CAPAS_ANTIGAS.get(ed)
    titulo = (cfg.get("titulo_capa") or "").strip() or (antigo[0].format(n=num) if antigo else f"{num} {'newsletter' if n == 1 else 'newsletters'} de astronomia e astrobiologia")
    olho = (cfg.get("olho_capa") or "").strip() or (antigo[1] if antigo else ((OLHO_ESPECIAL_UM if n == 1 else OLHO_ESPECIAL) if tipo_edicao(cfg) == "especial" else OLHO_PADRAO))
    if not antigo and not ((cfg.get("titulo_capa") or "").strip() and (cfg.get("olho_capa") or "").strip()):
        print(f"AVISO: edição {ed} sem titulo_capa ou olho_capa em edicao.json; a capa usa um texto genérico")
    return titulo, olho
FONTES = ""


# arquivos que uma matéria precisa ter para entrar na montagem
ENTREGAS = ("materia.md", "editorial.json", "fonte.json", "figuras.json", "kit.json", "post-blog.md")


def main():
    global FONTES
    ap = argparse.ArgumentParser()
    ap.add_argument("--raiz", default=os.path.dirname(AQUI))
    ap.add_argument("--edicoes", default="edicoes")
    ap.add_argument("--edicao", metavar="PASTA", help="pasta da edição (AAAA-MM-DD ou AAAA-MM-DD-nome): refaz só as páginas "
                    "desta edição; das demais, apenas as capas (que listam as outras edições)")
    args = ap.parse_args()
    FONTES = fontes_css()
    base = os.path.join(args.raiz, args.edicoes)
    # uma matéria só entra na montagem quando todas as suas entregas existem; edição sem nenhuma matéria pronta
    # (em produção) fica de fora das capas, para não aparecer vazia nem tomar o lugar da última edição completa
    prontas = {}
    for d in sorted(x for x in os.listdir(base) if PASTA_RE.fullmatch(x)):
        pasta_ed = os.path.join(base, d)
        if len(d) > 10 and tipo_edicao(ler_json(os.path.join(pasta_ed, "edicao.json"), {})) == "diaria":
            # pasta com nome além da data é avulsa ou especial; sem o tipo (ou sem edicao.json, como a que um juntar
            # interrompido deixa) não é montada, para não virar capa como se fosse uma edição diária
            print(f"AVISO: edição {d}: pasta com nome além da data sem tipo avulsa, especial ou universe-today em edicao.json; ficou fora da montagem")
            continue
        subs = sorted(x for x in os.listdir(pasta_ed) if os.path.isdir(os.path.join(pasta_ed, x)) and re.match(r"\d{2}-", x))
        ok = [x for x in subs if all(os.path.isfile(os.path.join(pasta_ed, x, a)) for a in ENTREGAS)]
        for x in subs:
            if x not in ok:
                print(f"AVISO: {d}/{x} ainda não tem todas as entregas ({', '.join(ENTREGAS)}) e ficou fora da montagem")
        if ok:
            prontas[d] = [os.path.join(pasta_ed, x) for x in ok]
        else:
            print(f"AVISO: edição {d} sem matéria pronta; ficou fora da montagem")
    # nomes de pasta, na ordem do nome (2026-12-07 < 2026-12-07-x < 2026-12-08); a última é a capa da raiz
    nomes = sorted(prontas)
    if not nomes:
        sys.exit("nenhuma edição encontrada")
    if args.edicao and args.edicao not in nomes:
        sys.exit(f"edição {args.edicao} não encontrada em {base}")
    cfgs = {d: ler_json(os.path.join(base, d, "edicao.json"), {}) for d in nomes}
    for d in nomes:
        if tipo_edicao(cfgs[d]) not in TIPOS:
            sys.exit(f"edição {d}: tipo {cfgs[d].get('tipo')!r} desconhecido em edicao.json (use {', '.join(TIPOS)} ou deixe sem tipo)")
    mats = {d: [Materia(p, i, len(prontas[d]), d) for i, p in enumerate(prontas[d], 1)] for d in nomes}
    # divisão da página única (campo "partes"), conferida antes de gravar qualquer coisa, só nas edições montadas inteiras
    pedidos = {d: pedido_partes(d, cfgs[d], len(mats[d])) for d in nomes if not args.edicao or args.edicao == d}
    rotulos = {d: rotulo_edicao(d, cfgs[d], mats[d]) for d in nomes}
    edicoes_raiz = [(d, f"{args.edicoes}/{d}/index.html", rotulos[d]) for d in reversed(nomes)]
    for ed in nomes:
        pasta_ed = os.path.join(base, ed)
        cfg = cfgs[ed]
        completa = not args.edicao or args.edicao == ed
        materias = mats[ed]
        for m in materias:
            usadas = {FIG_RE.match(b).group(1) for b in m.blocos if FIG_RE.match(b)}
            soltas = [x["id"] for x in m.figuras if x["id"] not in usadas]
            if soltas:
                sys.exit(f"{ed}/{m.slug}: figura(s) de figuras.json sem marcador no texto: {', '.join(soltas)} — rode tools/validar.py e corrija antes de montar")
        for m in materias if completa else []:
            with open(os.path.join(m.pasta, "index.html"), "w", encoding="utf-8") as fh:
                fh.write(render_newsletter(m))
            with open(os.path.join(m.pasta, "kit.html"), "w", encoding="utf-8") as fh:
                fh.write(render_kit(m))
            tam = os.path.getsize(os.path.join(m.pasta, "index.html")) / 1e6
            print(f"{ed}/{m.slug}: {m.palavras} palavras, {len(m.figuras)} figuras, newsletter de {tam:.1f} MB")
        edicoes_local = [(d, f"../{d}/index.html", rotulos[d]) for d in reversed(nomes)]
        capa = textos_capa(ed, cfg, materias)
        with open(os.path.join(pasta_ed, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(render_capa(ed, materias, "", edicoes_local, cfg, capa=capa))
        if completa:
            # a capa da página única aponta para os artefatos já publicados das outras edições da mesma data ou de
            # datas anteriores, qualquer que seja a ordem do nome da pasta
            anteriores = [(d, cfgs[d]["artefato_url"], rotulos[d]) for d in reversed(nomes) if d != ed and d[:10] <= ed[:10] and cfgs[d].get("artefato_url")]
            pedido = pedidos[ed]
            if pedido is None:
                unico = render_unico(ed, materias, cfg, anteriores, capa).encode("utf-8")
                if len(unico) > LIMITE_PAGINA:
                    sys.exit(recusa_teto(ed, materias, len(unico), [peso_unico(m) for m in materias]))
                gravados = ["edicao-completa.html"]
                with open(os.path.join(pasta_ed, gravados[0]), "wb") as fh:
                    fh.write(unico)
                print(f"edição {ed}: página única de {len(unico) / 1e6:.1f} MB (edicao-completa.html)")
            else:
                # edição dividida: uma página única por parte, cada uma com a capa, as newsletters e os kits só das
                # matérias dela; nada é gravado se alguma parte passar do teto
                tamanhos = melhor_divisao([peso_unico(m) for m in materias], pedido) if type(pedido) is int else pedido
                grupos = agrupa(materias, tamanhos)
                urls = links_partes(ed, cfg, len(grupos))
                paginas = [render_unico(ed, g, cfg, anteriores, capa, Parte(i, grupos, urls)).encode("utf-8") for i, g in enumerate(grupos, 1)]
                for i, (g, pg) in enumerate(zip(grupos, paginas), 1):
                    if len(pg) > LIMITE_PAGINA and len(g) == 1:
                        # uma matéria sozinha acima do teto: mais partes não resolvem
                        sys.exit(f'edição {ed}: a parte {i} de {len(grupos)} ({pastas_de(g)}) tem {len(pg) / 1048576:.1f} MiB só com essa matéria e '
                                 f'passa do teto de 16 MiB; dividir em mais partes não resolve (o editor decide)')
                    if len(pg) > LIMITE_PAGINA:
                        sys.exit(f'edição {ed}: a parte {i} de {len(grupos)} ({pastas_de(g)}) tem {len(pg) / 1048576:.1f} MiB e passa do teto de 16 MiB; '
                                 f'divida em mais partes ("partes": {min(len(grupos) + 1, len(materias))} em edicao.json) ou mude os tamanhos da lista')
                gravados = [f"edicao-completa-parte{i}.html" for i in range(1, len(grupos) + 1)]
                for i, (nome, g, pg) in enumerate(zip(gravados, grupos, paginas), 1):
                    with open(os.path.join(pasta_ed, nome), "wb") as fh:
                        fh.write(pg)
                    print(f"edição {ed}: parte {i} de {len(grupos)}, {plural(len(g), 'matéria', 'matérias')} ({pastas_de(g)}), "
                          f"página de {len(pg) / 1e6:.1f} MB, {len(pg) / 1048576:.1f} MiB ({nome})")
            # página única de uma montagem anterior com outra divisão: fica onde está (nada é apagado), com aviso
            sobras = sorted(x for x in os.listdir(pasta_ed) if re.fullmatch(r"edicao-completa(-parte\d+)?\.html", x) and x not in gravados)
            if sobras:
                um = len(sobras) == 1
                print(f"AVISO: edição {ed}: {', '.join(sobras)} {'é' if um else 'são'} de uma montagem anterior, com outra divisão, e não "
                      f"{'foi apagado' if um else 'foram apagados'}; o que vale agora é {', '.join(gravados)}")
        if ed == nomes[-1]:
            with open(os.path.join(args.raiz, "index.html"), "w", encoding="utf-8") as fh:
                fh.write(render_capa(ed, materias, f"{args.edicoes}/{ed}/", edicoes_raiz, cfg, capa=capa))
        print(f"edição {ed}: {plural(len(materias), 'matéria', 'matérias')}")


if __name__ == "__main__":
    main()
