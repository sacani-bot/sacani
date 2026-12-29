"""Tudo o que mexe no PDF: texto, páginas em imagem, grifos e recorte de figuras."""
import base64, difflib, io, re

import pymupdf
from PIL import Image, ImageChops, ImageOps

from . import figtool

CATEGORIAS = {"contexto": ("Contexto", (1, .92, .35)), "metodo": ("Método", (.55, .82, 1)), "resultado": ("Resultado", (.6, .93, .6)),
              "discussao": ("Discussão", (1, .75, .45)), "limite": ("Limite", (1, .62, .68))}
CAP = re.compile(r"^\s*((Extended Data|Supplementary|Supplemental)\s+)?(Fig(ure|\.)?|Table|Tab\.|Scheme|Chart|Plate|Box|Figura|Tabela|Quadro|Gráfico)\s*[A-Z]?\.?\s?\d+", re.I)
DPI_VISAO = 130
norm = lambda s: re.sub(r"[\W_]+", "", s.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff").replace("ﬃ", "ffi")).lower()


def abrir(caminho):
    return pymupdf.open(caminho)


def texto_paginas(doc):
    return [p.get_text("text", sort=False).strip() for p in doc]


def artigo_marcado(paginas, ini=1, fim=None):
    return "\n\n".join(f"[PÁGINA {i}]\n{t}" for i, t in enumerate(paginas, 1) if ini <= i <= (fim or len(paginas)))


def imagem_pagina(pag, dpi):
    px = pag.get_pixmap(dpi=dpi, alpha=False)
    return Image.frombytes("RGB", (px.width, px.height), px.samples)


def bloco_imagem(im, lado=1700):
    """Bloco de imagem para o Claude. Fica abaixo do limite em que ele redimensiona, então os pixels valem como estão."""
    if not isinstance(im, Image.Image):
        im = Image.open(im)
    im = im.convert("RGB")
    im.thumbnail((lado, lado))
    b = io.BytesIO()
    im.save(b, "JPEG", quality=88)
    return {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": base64.b64encode(b.getvalue()).decode()}}, im.size


# --- grifos ----------------------------------------------------------------
def _palavras(pag):
    ws = [w for w in pag.get_text("words", sort=False) if norm(w[4])]
    texto, dono = "", []
    for i, w in enumerate(ws):
        n = norm(w[4])
        texto += n
        dono += [i] * len(n)
    return ws, texto, dono


def _linhas(ws, a, b):
    linhas = {}
    for w in ws[a:b + 1]:
        r, k = pymupdf.Rect(w[:4]), (w[5], w[6])
        linhas[k] = linhas[k] | r if k in linhas else r
    return list(linhas.values())


def achar_trecho(doc, trecho, pag, _cache=None):
    """Acha o trecho literal; devolve (página, retângulos). Tolera hífen de quebra, pontuação e pequenos desvios."""
    cache = _cache if _cache is not None else {}
    alvo = norm(trecho)
    if len(alvo) < 8:
        return None
    ordem = [pag] + [i for i in range(1, len(doc) + 1) if i != pag]
    ordem = [n for n in ordem if 1 <= n <= len(doc)]
    for n in ordem:
        if n not in cache:
            cache[n] = _palavras(doc[n - 1])
        ws, texto, dono = cache[n]
        p = texto.find(alvo)
        if p >= 0:
            return n, _linhas(ws, dono[p], dono[p + len(alvo) - 1])
    if 1 <= pag <= len(doc):           # cópia quase literal (símbolo ou equação no meio)
        ws, texto, dono = cache[pag]
        m = difflib.SequenceMatcher(None, texto, alvo, autojunk=False).find_longest_match()
        if m.size >= max(30, .6 * len(alvo)):
            return pag, _linhas(ws, dono[m.a], dono[m.a + m.size - 1])
    return None


def localizar(doc, grifos):
    """Preenche pag e caixas (fração da página) de cada grifo. Devolve (achados, perdidos)."""
    cache, ok, falta = {}, [], []
    for g in grifos:
        r = achar_trecho(doc, g["trecho"], g["pag"], cache)
        if not r:
            falta.append(g)
            continue
        n, rs = r
        P = doc[n - 1].rect
        ok.append({**g, "pag": n, "caixas": [[round(v, 4) for v in (q.x0 / P.width, q.y0 / P.height, q.x1 / P.width, q.y1 / P.height)] for q in rs]})
    return ok, falta


def grifar(doc, grifos, saida):
    for g in grifos:
        pag = doc[g["pag"] - 1]          # a anotação só vale enquanto a página estiver referenciada
        P = pag.rect
        a = pag.add_highlight_annot([pymupdf.Rect(c[0] * P.width, c[1] * P.height, c[2] * P.width, c[3] * P.height) for c in g["caixas"]])
        nome, cor = CATEGORIAS[g["cat"]]
        a.set_colors(stroke=cor)
        a.set_info(title=f"{g['id']} · {nome}", content=f"{g['nota']}\n\nTradução: {g['traducao']}")
        a.update()
    p0, x = doc[0], 40
    for nome, cor in CATEGORIAS.values():
        p0.draw_rect(pymupdf.Rect(x, 8, x + 11, 17), color=None, fill=cor)
        p0.insert_text((x + 15, 16), nome, fontsize=7.5)
        x += 72
    doc.save(saida, garbage=3, deflate=True)


def recorte_grifado(img_pagina, g, saida, margem=.022):
    """Recorte da página em volta do grifo, com o marca-texto pintado."""
    im = Image.open(img_pagina).convert("RGB")
    W, H = im.size
    cor = tuple(int(255 * c) for c in CATEGORIAS[g["cat"]][1])
    tinta = Image.new("RGB", im.size, "white")
    for c in g["caixas"]:
        tinta.paste(cor, (int(c[0] * W) - 3, int(c[1] * H), int(c[2] * W) + 3, int(c[3] * H)))
    im = ImageChops.multiply(im, tinta)
    xs, ys = [c[0] for c in g["caixas"]] + [c[2] for c in g["caixas"]], [c[1] for c in g["caixas"]] + [c[3] for c in g["caixas"]]
    # só as linhas do grifo, sem pedaço das vizinhas, com uma margem branca
    faixa = im.crop((max(0, int((min(xs) - margem) * W)), int(min(ys) * H), min(W, int((max(xs) + margem) * W)), int(max(ys) * H)))
    ImageOps.expand(faixa, (0, 16), "white").save(saida)


# --- figuras ---------------------------------------------------------------
def paginas_com_figura(doc):
    """Páginas que merecem o olhar do agente: têm legenda ou desenho grande."""
    r = []
    for i, p in enumerate(doc, 1):
        legenda = any(CAP.match(b["first"]) for b in figtool.text_blocks(p))
        area = sum((pymupdf.Rect(x["bbox"]) & p.rect).get_area() for x in p.get_image_info())
        if legenda or area > .04 * p.rect.get_area():
            r.append(i)
    return r


def candidatas(pag):
    """Recortes sugeridos pela geometria da página (rótulo, retângulo em pontos, legenda)."""
    caps = figtool.find_captions(pag)
    if not caps:
        return []
    blocos, graf = figtool.text_blocks(pag), figtool.graphics_rects(pag)
    out = []
    for c in caps:
        reg, _ = figtool.auto_region(pag, c, caps, blocos, graf)
        if reg.width > 30 and reg.height > 30:
            out.append({"rotulo": f"Figure {c['label']}", "caixa": reg, "legenda": c["text"]})
    return out


def ajustar_caixa(pag, r):
    """Estende o recorte para não cortar desenho nem palavra que está quase toda dentro dele."""
    base = pymupdf.Rect(r) & pag.rect
    lim = pymupdf.Rect(base.x0 - 30, base.y0 - 30, base.x1 + 30, base.y1 + 30) & pag.rect
    final = pymupdf.Rect(base)
    for g in figtool.graphics_rects(pag):
        if g.get_area() > 0 and (g & base).get_area() > .6 * g.get_area():
            final |= g & lim
    for w in pag.get_text("words"):
        q = pymupdf.Rect(w[:4])
        if base.contains(pymupdf.Point((q.x0 + q.x1) / 2, (q.y0 + q.y1) / 2)):
            final |= q & lim
    return pymupdf.Rect(final.x0 - 3, final.y0 - 3, final.x1 + 3, final.y1 + 3) & pag.rect


def recortar(pag, r, saida, dpi=300):
    im = figtool.render_clip(pag, r, min(dpi, 72 * 4200 / max(r.width, r.height)))
    im.save(saida, optimize=True)
    return im.size


def sem_acento(s):
    import unicodedata
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
