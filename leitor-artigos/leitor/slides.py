"""Monta a apresentação. Uma só geometria (elementos em polegadas, 13,333 x 7,5) alimenta a tela, o PowerPoint e o PDF."""
import re
from pathlib import Path

import pymupdf
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

from . import navegador
from .pdf import recorte_grifado
from .projeto import grava_json, le_json

LG, AL = 13.333, 7.5
PAPEL, TINTA, CINZA, BRANCO = "#F6F3EC", "#1B2130", "#666C78", "#FFFFFF"
_F = {("corpo", False): pymupdf.Font("helv"), ("corpo", True): pymupdf.Font("hebo"), ("titulo", False): pymupdf.Font("tiro"), ("titulo", True): pymupdf.Font("tibo")}
_K = {("corpo", False): 1.02, ("corpo", True): 1.02, ("titulo", False): 1.14, ("titulo", True): 1.25}    # Georgia é mais larga que a Times usada na medida
ENTRE = {"corpo": 1.28, "titulo": 1.14}


def _larg(t, tam, fonte, neg): return _F[fonte, neg].text_length(t, tam) * _K[fonte, neg] / 72


def _linhas(t, tam, w, fonte, neg):
    n = 0
    for par in t.split("\n"):
        atual = 0
        esp = _larg(" ", tam, fonte, neg)
        n += 1
        for p in par.split():
            lp = _larg(p, tam, fonte, neg)
            if atual and atual + esp + lp > w:
                n, atual = n + 1, lp
            else:
                atual += (esp if atual else 0) + lp
            if lp > w:
                return 999
    return n


def altura(t, tam, w, fonte="corpo", neg=False): return _linhas(t, tam, w * .97, fonte, neg) * tam * ENTRE[fonte] / 72


def ajusta(t, w, h, maxi, mini, fonte="corpo", neg=False):
    tam = maxi
    while tam > mini and altura(t, tam, w, fonte, neg) > h:
        tam -= .5
    return tam


# --- cores -----------------------------------------------------------------
def _rgb(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
def _hex(c): return "#%02X%02X%02X" % tuple(max(0, min(255, round(v))) for v in c)
def _mix(a, b, p): return _hex([x + (y - x) * p for x, y in zip(_rgb(a), _rgb(b))])


def _lum(c):
    v = [(x / 255 / 12.92) if x / 255 <= .03928 else ((x / 255 + .055) / 1.055) ** 2.4 for x in _rgb(c)]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]


def contraste(a, b):
    x, y = sorted((_lum(a), _lum(b)), reverse=True)
    return (x + .05) / (y + .05)


def _paleta(p):
    ok = lambda c, r: c if re.fullmatch(r"#[0-9A-Fa-f]{6}", c or "") else r
    f, d, a = ok(p.get("fundo"), "#0D1420"), ok(p.get("destaque"), "#F2B84B"), ok(p.get("apoio"), "#6CB8E0")
    while _lum(f) > .025:
        f = _mix(f, "#000000", .2)
    while contraste(d, f) < 6:
        d = _mix(d, "#FFFFFF", .15)
    while contraste(a, f) < 6:
        a = _mix(a, "#FFFFFF", .15)
    dp = d
    while contraste(dp, PAPEL) < 4.5:
        dp = _mix(dp, "#000000", .12)
    return {"fundo": f, "destaque": d, "apoio": a, "destaque_papel": dp, "suave": _mix(f, "#FFFFFF", .78)}


# --- imagens de fundo ------------------------------------------------------
def _gradiente(w, h, tipo, forca):
    """Máscara de escurecimento, para o texto ler bem sobre qualquer fotografia."""
    if tipo == "nenhum":
        return Image.new("L", (w, h), 0)
    n = 256
    g = Image.new("L", (n, 1) if tipo in ("esq", "dir") else (1, n))
    for i in range(n):
        x = i / (n - 1)
        x = {"esq": 1 - x, "dir": x, "baixo": x}[tipo]
        g.putpixel((i, 0) if tipo in ("esq", "dir") else (0, i), int(255 * forca * min(1, max(0, (x - .12) / .62)) ** .9))
    return g.resize((w, h), Image.BICUBIC)


def _fundo(orig, saida, w_pol, h_pol, tema, tipo, forca=.93, semente=0):
    px = 144
    w, h = round(w_pol * px), round(h_pol * px)
    if orig and Path(orig).exists():
        im = ImageOps.fit(Image.open(orig).convert("RGB"), (w, h), Image.LANCZOS)
        base = 26
    else:                                   # sem imagem: luz difusa nas cores do tema
        im = Image.new("RGB", (w // 8, h // 8), _rgb(tema["fundo"]))
        dz = ImageDraw.Draw(im)
        pos = [(.78, .3), (.7, .75), (.9, .55), (.6, .2)][semente % 4]
        r = min(w, h) / 8 * .5
        for k, cor, amp in ((0, tema["destaque"], .55), (1, tema["apoio"], .45)):
            x, y = pos[0] * w / 8 + k * r * .9, pos[1] * h / 8 + k * r * .5
            dz.ellipse((x - r, y - r, x + r, y + r), fill=_rgb(_mix(tema["fundo"], cor, amp)))
        im = im.filter(ImageFilter.GaussianBlur(min(w, h) / 32)).resize((w, h), Image.BICUBIC)
        base = 0
    preto = Image.new("RGB", (w, h), _rgb(tema["fundo"]))
    im = Image.composite(preto, im, _gradiente(w, h, tipo, forca).point(lambda v: max(v, base if tipo != "nenhum" else 0)))
    im.save(saida, quality=88)


# --- composição ------------------------------------------------------------
class Quadro:
    def __init__(self, cor):
        self.cor, self.el = cor, []

    def ret(self, x, y, w, h, cor): self.el.append({"t": "ret", "x": x, "y": y, "w": w, "h": h, "cor": cor})
    def img(self, x, y, w, h, src): self.el.append({"t": "img", "x": x, "y": y, "w": w, "h": h, "src": src})

    def txt(self, t, x, y, w, h, maxi, mini, cor, fonte="corpo", neg=False, ancora="topo", alinha="esq"):
        """Escreve o texto no maior corpo que cabe; devolve a altura ocupada."""
        t = (t or "").strip()
        if not t:
            return 0
        tam = ajusta(t, w, h, maxi, mini, fonte, neg)
        self.el.append({"t": "txt", "x": x, "y": y, "w": w, "h": h, "texto": t, "tam": tam, "cor": cor, "fonte": fonte, "neg": neg, "ancora": ancora, "alinha": alinha, "entre": round(tam * ENTRE[fonte], 2)})
        return altura(t, tam, w, fonte, neg)

    def encaixa(self, src, tam_px, x, y, w, h):
        e = min(w / tam_px[0], h / tam_px[1])
        a, b = tam_px[0] * e, tam_px[1] * e
        self.img(x + (w - a) / 2, y + (h - b) / 2, a, b, src)
        return a, b


def _slide(s, i, pasta, tema, figs, gs, fonte):
    L, T = s["layout"], tema
    orig = pasta / "slides" / f"ia-{s['id']}.jpg"
    tem = orig.exists()
    fundo = f"fundo-{s['id']}.jpg"
    par = i % 2 == 0
    M = .75
    claro = L in ("figura", "galeria", "citacao")
    q = Quadro(PAPEL if claro else T["fundo"])

    def cheia(tipo, forca=.93):
        _fundo(orig, pasta / "slides" / fundo, LG, AL, T, tipo, forca, i)
        q.img(0, 0, LG, AL, fundo)

    if L == "capa":
        cheia("esq", .95)
        q.ret(M, 1.15, .9, .09, T["destaque"])
        h = q.txt(s["titulo"], M, 1.5, 8.2, 3.5, 54, 26, BRANCO, "titulo", True)
        q.txt(s["texto"], M, 1.5 + h + .3, 7.4, 1.2, 22, 14, T["suave"])
        q.txt(fonte, M, 6.55, 7.6, .35, 13, 10, T["destaque"], neg=True)
    elif L == "secao":
        cheia("dir" if par else "esq", .9)
        x = 6.4 if par else M
        h = q.txt(s["titulo"], x, 2.1, 6.15, 2.7, 48, 26, BRANCO, "titulo", True)
        q.ret(x, 2.1 + h + .22, 1.4, .06, T["destaque"])
        q.txt(s["texto"], x, 2.1 + h + .5, 5.8, 1.4, 20, 14, T["suave"])
    elif L == "impacto":
        cheia("baixo", .96)
        q.txt(s["titulo"], M, 3.4, 11.4, 3.1, 60, 30, BRANCO, "titulo", True, "base")
    elif L == "encerramento":
        cheia("esq", .95)
        q.txt(s["titulo"], M, 1.3, 8.0, 3.6, 46, 26, BRANCO, "titulo", True, "base")
        q.ret(M, 5.2, 1.4, .06, T["destaque"])
        q.txt(s["texto"] or fonte, M, 5.45, 7.4, 1.1, 14, 10, T["suave"])
    elif L == "imagem_texto":
        wi = 6.0
        xi, xt = (0, wi + .75) if par else (LG - wi, M)
        _fundo(orig, pasta / "slides" / fundo, wi, AL, T, "nenhum", semente=i)
        q.img(xi, 0, wi, AL, fundo)
        w = LG - wi - 1.5
        ini = .7 if s["itens"] else .95
        h = q.txt(s["titulo"], xt, ini, w, 1.6 if s["itens"] else 2.2, 30 if s["itens"] else 36, 20, BRANCO, "titulo", True)
        y = ini + h + .35
        if s["itens"]:
            itens = s["itens"][:3]
            passo = (6.6 - y) / len(itens)
            tt = min(ajusta(it["titulo"], w - .28, .34, 18, 13, neg=True) for it in itens)
            tx = min(ajusta(it["texto"], w - .28, passo - .62, 17, 11) for it in itens)
            for it in itens:
                q.ret(xt, y + .05, .06, passo - .26, T["destaque"])
                a = q.txt(it["titulo"], xt + .28, y, w - .28, .7, tt, tt, T["destaque"], neg=True)
                q.txt(it["texto"], xt + .28, y + a + .05, w - .28, passo - a - .15, tx, tx, T["suave"])
                y += passo
        else:
            q.txt(s["texto"], xt, y, w, 6.6 - y, 22, 13, T["suave"])
    elif L == "numero":
        wt = 11.8
        if tem:
            _fundo(orig, pasta / "slides" / fundo, 5.6, AL, T, "esq", .85, i)
            q.img(LG - 5.6, 0, 5.6, AL, fundo)
            wt = 6.7
        num = s["numero"] or "·"
        q.txt(num, M, .75, wt, 2.7, 190, 60, T["destaque"], "titulo", True, "base")
        h = q.txt(s["titulo"], M, 3.75, wt * .92, 1.4, 30, 18, BRANCO, neg=True)
        q.txt(s["texto"], M, 3.75 + h + .2, min(wt * .92, 9), 6.6 - 3.95 - h, 20, 13, T["suave"])
    elif L == "figura":
        f = figs[s["figuras"][0]]
        q.ret(0, 0, .18, AL, T["destaque_papel"])
        px, src = (f["largura"], f["altura"]), "../figuras/" + f["arquivo"]
        leg = f"{f['rotulo']} do artigo, p. {f['pag']}"
        if px[0] / px[1] > 1.95:
            h = q.txt(s["titulo"], M, .5, 11.8, 1.1, 32, 20, TINTA, "titulo", True)
            y = .5 + h + .25
            _, b = q.encaixa(src, px, M, y, 11.8, 6.6 - y - 1.15)
            q.txt(s["texto"], M, 5.55, 11.8, 1.1, 18, 12, TINTA)
            q.txt(leg, M, 6.78, 6, .3, 11, 10, CINZA)
        else:
            q.encaixa(src, px, M, .55, 7.5, 6.05)
            q.txt(leg, M, 6.78, 6, .3, 11, 10, CINZA)
            h = q.txt(s["titulo"], 8.65, .75, 4.0, 2.9, 30, 18, TINTA, "titulo", True)
            q.ret(8.65, .75 + h + .2, .9, .06, T["destaque_papel"])
            q.txt(s["texto"], 8.65, .75 + h + .5, 4.0, 5.0 - h, 18, 11, TINTA)
    elif L == "galeria":
        q.ret(0, 0, .18, AL, T["destaque_papel"])
        fs = [figs[x] for x in s["figuras"]]
        h = q.txt(s["titulo"], M, .45, 11.8, .95, 30, 18, TINTA, "titulo", True)
        h += q.txt(s["texto"], M, .45 + h + .08, 11.8, .6, 15, 11, CINZA) + .08
        y0, n = .45 + h + .25, len(fs)
        cols, lins = (2, 2) if n == 4 else (n, 1)
        cw, ch = (11.8 - .35 * (cols - 1)) / cols, (6.95 - y0 - .2 * (lins - 1)) / lins
        for k, f in enumerate(fs):
            x, y = M + (k % cols) * (cw + .35), y0 + (k // cols) * (ch + .2)
            q.encaixa("../figuras/" + f["arquivo"], (f["largura"], f["altura"]), x, y, cw, ch - .4)
            q.txt(f"{f['rotulo']}, p. {f['pag']}", x, y + ch - .34, cw, .28, 11, 9, CINZA, alinha="centro")
    elif L == "comparacao":
        a, b = s["itens"][:2]
        q.txt(s["titulo"], M, .6, 11.8, 1.3, 34, 20, BRANCO, "titulo", True)
        for x, it, cor, f in ((M, a, T["apoio"], .1), (6.84, b, T["destaque"], .1)):
            q.ret(x, 2.2, 5.74, 4.35, _mix(T["fundo"], cor, f + .04))
            q.ret(x, 2.2, 5.74, .09, cor)
            h = q.txt(it["titulo"], x + .4, 2.6, 4.94, 1.1, 28, 17, cor, neg=True)
            q.txt(it["texto"], x + .4, 2.6 + h + .22, 4.94, 3.5 - h, 21, 12, BRANCO)
    elif L == "processo":
        its = s["itens"][:5]
        n = len(its)
        q.txt(s["titulo"], M, .6, 11.8, 1.3, 34, 20, BRANCO, "titulo", True)
        w = 11.8 / n
        q.ret(M, 3.02, 11.8, .04, _mix(T["fundo"], T["apoio"], .5))
        tt = min(ajusta(it["titulo"], w - .4, .95, 22, 13, neg=True) for it in its)
        tx = min(ajusta(it["texto"], w - .4, 2.0, 18, 11) for it in its)
        for k, it in enumerate(its):
            x = M + k * w
            q.ret(x, 2.94, .2, .2, T["destaque"])
            q.txt(str(k + 1), x, 2.1, 1.2, .75, 40, 40, T["destaque"], "titulo", True, "base")
            q.txt(it["titulo"], x, 3.4, w - .4, .95, tt, tt, BRANCO, neg=True)
            q.txt(it["texto"], x, 4.4, w - .4, 2.1, tx, tx, T["suave"])
    elif L == "citacao":
        g = gs[s["grifo"]]
        q.ret(0, 0, .18, AL, T["destaque_papel"])
        arq = pasta / "slides" / f"grifo-{s['id']}.png"
        recorte_grifado(pasta / "paginas" / f"{g['pag']}.jpg", g, arq)
        with Image.open(arq) as im:
            px = im.size
        w = 11.8
        e = min(w / px[0], 2.3 / px[1], 1 / 75)
        a, b = px[0] * e, px[1] * e
        q.ret(M - .03, .72, a + .06, b + .06, "#DAD5C8")
        q.img(M, .75, a, b, arq.name)
        y = .75 + b + .45
        h = q.txt("“" + s["titulo"].strip("“”\" ") + "”", M, y, 11.4, min(3.2, 5.7 - y), 34, 17, TINTA, "titulo")
        q.txt(s["texto"], M, y + h + .25, 10.4, 6.65 - y - h - .25, 18, 11, T["destaque_papel"], neg=True)
        s = {**s, "pag": g["pag"]}

    cor = CINZA if claro else _mix(T["fundo"], "#FFFFFF", .62)
    if L not in ("capa", "encerramento", "secao", "impacto"):
        if s["pag"] and L not in ("figura", "galeria"):
            q.txt(f"{fonte}, p. {s['pag']}", M, 6.9, 5.0 if L == "imagem_texto" and not par else 8, .28, 10, 8, cor) if not (L == "imagem_texto" and par) else q.txt(f"{fonte}, p. {s['pag']}", 6.75, 6.9, 5.0, .28, 10, 8, cor)
    if tem and s.get("origem") != "usuario" and L not in ("figura", "galeria", "citacao", "comparacao", "processo"):
        q.txt("Imagem gerada por IA", LG - 2.6, 7.12, 2.4, .24, 9, 9, "#E4E7EC", alinha="dir")
    return {"id": s["id"], "cor": q.cor, "el": q.el}


def montar(pasta, so=None):
    d = pasta / "slides"
    ap = le_json(d / "apresentacao.json")
    figs = {f["id"]: f for f in le_json(pasta / "figuras" / "figuras.json")}
    gs = {g["id"]: g for g in le_json(pasta / "grifos" / "grifos.json")}
    tema = _paleta(ap["paleta"])
    antes = {x["id"]: x for x in le_json(d / "elementos.json")["slides"]} if so else {}
    out = []
    for i, s in enumerate(ap["slides"]):
        out.append(_slide(s, i, pasta, tema, figs, gs, ap["fonte"]) if not so or so == s["id"] or s["id"] not in antes else antes[s["id"]])
    grava_json(d / "elementos.json", {"titulo": ap["titulo"], "slides": out})


def pptx(pasta):
    d = pasta / "slides"
    ap, els = le_json(d / "apresentacao.json"), le_json(d / "elementos.json")["slides"]
    P = Presentation()
    P.slide_width, P.slide_height = Emu(12192000), Emu(6858000)
    vazio = P.slide_layouts[6]
    for s, e in zip(ap["slides"], els):
        sl = P.slides.add_slide(vazio)
        sl.background.fill.solid()
        sl.background.fill.fore_color.rgb = RGBColor(*_rgb(e["cor"]))
        for x in e["el"]:
            cx = [Inches(x[k]) for k in "xywh"]
            if x["t"] == "ret":
                r = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, *cx)
                r.fill.solid()
                r.fill.fore_color.rgb = RGBColor(*_rgb(x["cor"]))
                r.line.fill.background()
                r.shadow.inherit = False
            elif x["t"] == "img":
                f = sl.shapes.add_picture(str((d / x["src"]).resolve()), *cx)
                f._element.nvPicPr.cNvPr.set("descr", (s["imagem"] or s["titulo"])[:250])
            else:
                tb = sl.shapes.add_textbox(*cx)
                tf = tb.text_frame
                tf.word_wrap = True
                tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
                tf.vertical_anchor = MSO_ANCHOR.BOTTOM if x["ancora"] == "base" else MSO_ANCHOR.TOP
                for k, par in enumerate(x["texto"].split("\n")):
                    p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
                    p.alignment = {"esq": PP_ALIGN.LEFT, "centro": PP_ALIGN.CENTER, "dir": PP_ALIGN.RIGHT}[x["alinha"]]
                    p.line_spacing = Pt(x["entre"])
                    r = p.add_run()
                    r.text = par
                    r.font.size, r.font.bold = Pt(x["tam"]), x["neg"]
                    r.font.name = "Georgia" if x["fonte"] == "titulo" else "Arial"
                    r.font.color.rgb = RGBColor(*_rgb(x["cor"]))
        sl.notes_slide.notes_text_frame.text = s["notas"]
    P.core_properties.title = ap["titulo"]
    P.save(d / "apresentacao.pptx")


def pdf(pasta, cancelado=None):
    d = pasta / "slides"
    ss = le_json(d / "elementos.json")["slides"]
    nomes = {x["src"] for s in ss for x in s["el"] if x["t"] == "img"}
    navegador.rodar({"tipo": "slides", "slides": ss, "imagens": {n: str((d / n).resolve()) for n in nomes}, "saida": str(d / "apresentacao.pdf")}, 180, cancelado)
