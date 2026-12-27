"""Fac-símile pesquisável do folheto MR-11: python3 gera_caderno_original.py [pasta para conferência]

Lê originais/ (sem alterar) e fontes/texto_en.json; escreve pdf/apollo16_caderno_original.pdf.
"""
import io
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from pypdf import PdfReader, PdfWriter
from pypdf.generic import BooleanObject, DecodedStreamObject, DictionaryObject, NameObject, TextStringObject
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

R = Path(__file__).resolve().parent.parent
SAIDA = R / "pdf" / "apollo16_caderno_original.pdf"
CONF = Path(sys.argv[1]) if len(sys.argv) > 1 else None
E = 1.32                      # 2000 px do escaneamento -> 2640 px (carta a 240 dpi)
LP, AP = 2040, 2640           # página em pixels
PT = 72 / 240
FONTE = "Texto"
pdfmetrics.registerFont(TTFont(FONTE, "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"))
larg = lambda s: pdfmetrics.stringWidth(s, FONTE, 1)

# Cantos das fotos no escaneamento (sup. esq., sup. dir., inf. dir., inf. esq.)
FOTO = {
    "a": [(127, 545), (1400, 552), (1400, 1774), (127, 1774)],
    "b": [(142, 97), (1514, 103), (1514, 1821), (141, 1822)],
    "c": [(-2, 119), (671, 119), (675, 1838), (-2, 1838)],
    "d": [(133, 95), (1371, 90), (1369, 1798), (141, 1797)],
    "f": [(143, 99), (1392, 106), (1389, 1236), (140, 1231)],
    "g": [(129, 117), (1373, 115), (1376, 1242), (129, 1244)],
}
# Cruzes de referência da câmera: põem as páginas 2 e 3 na mesma grade, para a foto dupla casar na dobra
PASSO = 427.0
CRUZES = {
    "b": {(0, 0): (333, 295), (1, 0): (760, 297), (2, 0): (1188, 299), (0, 1): (331, 723), (1, 1): (759, 724), (2, 1): (1187, 726),
          (0, 2): (331, 1153), (1, 2): (758, 1153), (2, 2): (1187, 1154), (0, 3): (331, 1580), (1, 3): (758, 1580), (2, 3): (1187, 1581)},
    "c": {(3, 0): (57, 319), (4, 0): (479, 319), (3, 1): (57, 744), (4, 1): (482, 743), (3, 2): (57, 1170), (4, 2): (482, 1170),
          (3, 3): (57, 1597), (4, 3): (484, 1597)},
}
Y_GRADE = 307.0               # altura comum da primeira fileira de cruzes nas páginas 2 e 3
MARCADORES = ["Página 1: capa, Young diante do grande bloco de rocha", "Página 2: foto dupla de Duke na cratera Plum (metade esquerda)",
              "Página 3: foto dupla (metade direita) e resultados da missão", "Página 4: Duke coleta amostras lunares (foto)",
              "Página 5: objetivos, problema do TVC e retorno", "Página 6: Orion e jipe lunar, cabo do fluxo de calor",
              "Página 7: decolagem do Orion, morteiros e sísmica", "Página 8: câmera ultravioleta, potássio e tabela de eventos"]

# Onde está cada texto: (blocos em sequência, [caixas x0, y0, x1, y1 no escaneamento, na ordem de leitura])
FLUXOS = {
    "a": [("p1_b05", [(115, 1822, 745, 1918), (780, 1822, 1410, 1888)]), ("p1_b04", [(115, 490, 870, 535)]),
          ("p1_b01", [(1300, 80, 1405, 120)]), ("p1_b06", [(1370, 1890, 1410, 1928)])],
    "b": [("p2_b01", [(130, 1875, 170, 1912)])],
    "c": [("p3_b01-p3_b06", [(760, 105, 1395, 1712)]), ("p3_b07", [(760, 1775, 1395, 1845)]), ("p3_b08", [(1355, 1885, 1395, 1925)])],
    "d": [("p4_b01", [(120, 1858, 160, 1895)])],
    "e": [("p5_b01", [(105, 100, 735, 246)]), ("p5_b02", [(160, 285, 680, 462)]), ("p5_b03-p5_b07", [(105, 502, 740, 1755)]),
          ("p5_b08", [(105, 1800, 490, 1840)]), ("p5_b09-p5_b15", [(748, 98, 1390, 1842)]), ("p5_b16", [(1350, 1880, 1392, 1918)])],
    "f": [("p6_b01-p6_b03+p6_b05-p6_b06", [(125, 1272, 755, 1828), (775, 1438, 1402, 1828)]), ("p6_b04", [(772, 1300, 1402, 1398)]),
          ("p6_b07", [(120, 1870, 165, 1908)])],
    "g": [("p7_b01", [(112, 1285, 745, 1485)]), ("p7_b02", [(760, 1310, 1390, 1380)]), ("p7_b03", [(760, 1392, 1390, 1482)]),
          ("p7_b04", [(230, 1520, 735, 1798), (780, 1520, 1285, 1772)]), ("p7_b05", [(1350, 1885, 1392, 1922)])],
    "h": [("p8_b01-p8_b06", [(125, 102, 755, 922), (772, 102, 1402, 900)]), ("p8_b07", [(480, 978, 1020, 1018)]),
          ("p8_b08", None), ("p8_b09", [(160, 1370, 760, 1405)]), ("p8_b10", [(120, 1885, 160, 1922)]), ("p8_b11", [(815, 1888, 1350, 1922)])],
}
# caixas do cabeçalho e do corpo de cada coluna da tabela
TABELA = [[(165, 1032, 600, 1061), (165, 1061, 950, 1362)], [(930, 1032, 1110, 1061), (985, 1061, 1080, 1362)],
          [(1225, 1032, 1355, 1061), (1215, 1061, 1355, 1362)]]
LOGO = [("NATIONAL", (370, 140, 461, 164)), ("AERONAUTICS AND SPACE ADMINISTRATION", (516, 140, 921, 164)), ("NASA", (200, 215, 290, 245)),
        ("mission", (305, 165, 905, 303)), ("report", (450, 303, 950, 446))]


def ang_texto(im, cx):
    """Inclinação das linhas de texto, em graus, pela nitidez da projeção horizontal."""
    t = im.convert("L").crop(cx).point(lambda v: 255 - v)
    def nota(a):
        p = np.asarray(t.rotate(a, Image.BICUBIC), float)[:, 20:-20].sum(1)
        return (np.diff(p) ** 2).sum()
    return max(np.arange(-1, 1.01, 0.05), key=nota)


def matriz(l, im):
    """Matriz 2x3: escaneamento -> página em px."""
    if l in CRUZES:
        k = CRUZES[l]
        A = np.array([[x, y, 1] for x, y in k.values()], float)
        B = np.array([[c * PASSO, r * PASSO] for c, r in k], float)
        M = np.linalg.lstsq(A, B, rcond=None)[0].T
        ang = 0
        meio = 950
        if l == "b":          # borda direita na dobra
            M[0, 2] += LP / E - (M[0] @ [im.width - 3, meio, 1])
        else:                 # borda esquerda na dobra
            M[0, 2] -= M[0] @ [3, meio, 1]
        M[1, 2] += Y_GRADE
    else:
        caixa = {"a": (115, 1822, 745, 1918), "e": (748, 98, 1390, 1842), "f": (125, 1272, 755, 1828), "g": (230, 1520, 735, 1798), "h": (125, 102, 755, 922)}.get(l)
        ang = ang_texto(im, caixa) if caixa else 0
        t = np.deg2rad(-ang)
        c, s = np.cos(t), np.sin(t)
        rot = np.array([[c, -s], [s, c]])
        o = np.array([im.width / 2, im.height / 2])
        M = np.c_[rot, o - rot @ o]
        if l in "dfh":        # páginas pares: dobra à direita; a folga de papel vai para a margem externa
            M[0, 2] += LP / E - im.width
    print(l, "rotação aplicada (graus):", round(float(ang), 2) if l not in CRUZES else "grade", "| matriz", M.round(4).tolist())
    return M * E


def limpa(l, im):
    """Clareia e neutraliza o papel; nas fotos só reduz o amarelado."""
    a = np.asarray(im, np.float32)
    lum = a @ np.array([.299, .587, .114], np.float32)
    cor = a - lum[..., None]
    y = np.where(lum < 170, lum, 170 + (lum - 170) * 85 / 62).clip(0, 255)     # 232 -> branco; tinta intacta
    papel = y[..., None] + cor * np.clip((250 - y) / 80, 0, 1)[..., None] * .5
    foto = lum[..., None] + cor * .25
    m = Image.new("L", im.size, 0)
    if l in FOTO:
        ImageDraw.Draw(m).polygon(FOTO[l], fill=255)
    m = np.asarray(m, np.float32)[..., None] / 255
    # sombra do fundo do scanner: só a beirada de 12 px, fora das fotos
    borda = np.zeros(lum.shape, np.float32)
    n = 12
    borda[:n] = borda[-30:] = 1   # o pé, até 30 px: nada impresso ali
    borda[:, :n] = borda[:, -n:] = 1
    papel = papel * (1 - borda[..., None]) + 255 * borda[..., None]
    return Image.fromarray((foto * m + papel * (1 - m)).clip(0, 255).astype(np.uint8))


def endireita(im, M):
    I = np.linalg.inv(np.vstack([M, [0, 0, 1]]))[:2]
    return im.transform((LP, AP), Image.AFFINE, tuple(I.ravel()), Image.BICUBIC, fillcolor=(255, 255, 255))


def trechos(v, folga):
    """Intervalos [i, j) verdadeiros, unindo buracos menores que folga."""
    r = []
    for i in np.flatnonzero(v):
        if r and i - r[-1][1] < folga:
            r[-1][1] = i + 1
        else:
            r.append([i, i + 1])
    return r


def linhas(tinta, cx, M):
    p = [M @ [x, y, 1] for x, y in ((cx[0], cx[1]), (cx[2], cx[3]))]
    x0, y0, x1, y1 = [int(round(v)) for v in (*p[0], *p[1])]
    t = tinta[y0:y1, x0:x1]
    r = []
    faixa = [f for f in trechos(t.sum(1) > (3 if t.shape[1] > 200 else 0), 2) if f[1] - f[0] >= 9]
    # descendentes e ascendentes podem encostar: separa faixas altas pelo passo das linhas
    out = []
    for a, b in faixa:
        n = max(1, round((b - a) / 35.5)) if b - a > 48 else 1
        pr = t.sum(1).astype(float)
        cortes = [a]
        for k in range(1, n):
            c = int(a + (b - a) * k / n)
            cortes.append(c - 7 + int(np.argmin(pr[c - 7:c + 8])))
        cortes.append(b)
        out += list(zip(cortes, cortes[1:]))
    for a, b in out:
        xs = np.flatnonzero(t[a:b].any(0))
        pal = [(x0 + i, x0 + j) for i, j in trechos(t[a:b].any(0), 7)]
        # hífen no fim da linha: o último traço é baixo e fica no meio da altura
        fy = np.flatnonzero(t[a:b, xs[-1] - 7:xs[-1] + 1].any(1))
        hif = b - a > 15 and fy[-1] - fy[0] < 7 and fy[0] > 7 and fy[-1] < b - a - 5
        u = trechos(t[a:b].any(0), 1)[-1]
        hif = hif and u[1] - u[0] >= 7 and u[1] - u[0] > fy[-1] - fy[0] + 1       # mais largo que alto: não é ponto
        r.append((x0 + xs[0], y0 + a, x0 + xs[-1] + 1, y0 + b, pal, bool(hif)))
    return r


def quebra(paras, ls):
    """Reparte os parágrafos nas linhas detectadas: programação dinâmica sobre largura e número de palavras."""
    pal = [(w, k) for k, p in enumerate(paras) for w in p.split()]
    N, L = len(pal), len(ls)
    ult = [i == N - 1 or pal[i + 1][1] != pal[i][1] for i in range(N)]
    esc = np.median([l[2] - l[0] for l in ls if True]) / (sum(larg(w) for w, _ in pal) + .3 * N) * L * .97 if L > 3 else None
    esc = min(esc, 36) if esc else None
    INF = 1e18
    best = {(0, 0): (0, None)}        # estado: (palavra, corte dentro dela)
    hist = []
    for x0, y0, x1, y1, wb, hv in ls:
        W, novo = x1 - x0, {}
        for (i, c), (cst, _) in best.items():
            w, q, k, lv = 0.0, 0, i, []
            while k < N and k < i + 22:
                s = pal[k][0][c:] if k == i else pal[k][0]
                cand = []
                if not ult[k] and k > i or (not ult[k] and c == 0 and k == i):
                    for h in range(2, len(s) - 1):
                        if s[:h].isalpha() and s[h:h + 2].isalpha():
                            cand.append((k, (c if k == i else 0) + h, w + larg(s[:h] + "-"), q + 1, .35))
                        elif s[h - 1] in "-—/":
                            cand.append((k, (c if k == i else 0) + h, w + larg(s[:h]), q + 1, .1))
                cand.append((k + 1, 0, w + larg(s), q + 1, 0))
                for ni, nc, ww, nq, pen in cand:
                    e = esc or W / ww
                    fim = nc == 0 and ult[ni - 1]
                    nat = (ww + .28 * (nq - 1)) * e
                    ratio = (W - nat) / W
                    cc = cst + (ratio * 8) ** 2 + .6 * abs(nq - len(wb)) + pen
                    if (pen == .35 or (pen == .1 and pal[k][0][nc - 1] == "-")) != hv:
                        cc += 3
                    if nq == len(wb):   # largura de cada palavra contra a tinta medida
                        ns = lv + [ww - w]
                        z = sum(v1 - v0 for v0, v1 in wb) / sum(ns)
                        cc += sum(abs(v1 - v0 - z * u) for (v0, v1), u in zip(wb, ns)) / 40
                    if (ni, nc) not in novo or cc < novo[(ni, nc)][0]:
                        novo[(ni, nc)] = (cc, (i, c))
                w += larg(s)
                lv.append(larg(s))
                q += 1
                if ult[k] or (w * (esc or 1) > W * 1.4 and esc):
                    break
                k += 1
        hist.append(novo)
        best = novo
    if (N, 0) not in best:
        raise SystemExit(f"texto não coube nas linhas: {paras[0][:50]} L={L}")
    st, cortes = (N, 0), []
    for h in reversed(hist):
        cortes.append(st)
        st = h[st][1]
    cortes = [(0, 0)] + cortes[::-1]
    r = []
    for (a, ca), (b, cb), l in zip(cortes, cortes[1:], ls):
        itens = []                    # (texto a gravar, trecho visível)
        for k in range(a, b + (cb > 0)):
            w = pal[k][0]
            i, j = (ca if k == a else 0), (cb if k == b else len(w))
            vis = w[i:j]
            hif = j < len(w) and vis[-1].isalpha()
            # palavra hifenizada: vai inteira na primeira linha, para a busca achar; o resto não se repete
            txt = "" if i else w
            itens.append((txt, vis + ("-" if hif else "")))
        r.append((l, itens))
    return r, best[(N, 0)][0]


doc = json.loads((R / "fontes" / "texto_en.json").read_text(encoding="utf-8"))
buf = io.BytesIO()
c = canvas.Canvas(buf, pagesize=(612, 792), pageCompression=1)
c.setTitle("Mission Report MR-11: Apollo 16 -- Expedition to Descartes (fac-símile)")
c.setAuthor("NASA (National Aeronautics and Space Administration)")
c.setSubject("Folheto de 8 páginas da NASA, 1972. Domínio público. Fac-símile pesquisável em inglês, preparado para o Space Today.")
c.setKeywords("Apollo 16, Descartes, Cayley, John Young, Charles Duke, Ken Mattingly, Orion, Casper, NASA, 1972, MR-11")
c.setCreator("Space Today")
c.setViewerPreference("DisplayDocTitle", "true")


def escreve(c, txt, x0, x1, base, corpo):
    """Texto invisível ajustado à largura x0..x1 (px)."""
    if not txt:
        return
    t = c.beginText()
    t.setTextRenderMode(3)
    t.setFont(FONTE, corpo * PT)
    t.setHorizScale(100 * (x1 - x0) / (larg(txt) * corpo))
    t.setTextOrigin(x0 * PT, 792 - base * PT)
    t.textOut(txt)
    c.drawText(t)


for n, p in enumerate(doc["paginas"]):
    l = p["letra"]
    bl = {b["id"]: b for b in p["blocos"]}
    im = Image.open(R / p["arquivo"]).convert("RGB")
    M = matriz(l, im)
    pg = endireita(limpa(l, im), M)
    j = io.BytesIO()
    pg.save(j, "JPEG", quality=84, subsampling=2, optimize=True, dpi=(240, 240))
    j.seek(0)
    from reportlab.lib.utils import ImageReader
    c.drawImage(ImageReader(j), 0, 0, 612, 792)
    chave = f"pag{n + 1}"
    c.bookmarkPage(chave, fit="Fit")
    c.addOutlineEntry(MARCADORES[n], chave, 0)

    tinta = np.asarray(pg.convert("L")) < 140
    vis = pg.copy()
    d = ImageDraw.Draw(vis)
    ordem = []                        # (id do bloco, linha, itens)
    for ids, caixas in FLUXOS[l]:
        if caixas is None:
            b = bl[ids]
            cel = list(zip(b["cabecalho"], *b["linhas"]))
            cols = [quebra(list(t), [q for cx in cxs for q in linhas(tinta, cx, M)])[0] for t, cxs in zip(cel, TABELA)]
            ordem += [(ids, lin) for fila in zip(*cols) for lin in fila]
            continue
        nomes = []
        for parte in ids.split("+"):
            a, _, z = parte.partition("-")
            nomes += [k for k in bl if a <= k <= (z or a)]
        ls = [q for cx in caixas for q in linhas(tinta, cx, M)]
        r, custo = quebra([bl[k]["texto"] for k in nomes], ls)
        for li in ls:
            if li[3] - li[1] < 20 or li[3] - li[1] > 40:
                print("   altura incomum:", li[:4])
        print(f"  {ids}: {len(ls)} linhas, custo médio {custo / len(ls):.2f}")
        ordem += [(nomes[0], x) for x in r]
        if CONF:
            with open(CONF / "quebras.txt", "a" if ordem[0][1] is not r[0] or n else "w") as fh:
                fh.write(f"--- {ids}\n" + "\n".join(" ".join(v for _, v in it) for _, it in r) + "\n")
    if l == "a":
        for t, cx in LOGO:
            a, b = M @ [cx[0], cx[1], 1], M @ [cx[2], cx[3], 1]
            escreve(c, t, a[0], b[0], b[1] - .2 * (b[1] - a[1]), (b[1] - a[1]) * .95)
    ordem.sort(key=lambda o: o[0])    # leitura na ordem dos blocos (estável)
    for _, ((x0, y0, x1, y1, wb, _), itens) in ordem:
        corpo = 29
        base = y0 + 22 if y1 - y0 > 24 else y1
        nat = sum(larg(v) for _, v in itens)
        if len(wb) == len(itens):
            pos = wb
        else:                         # contagem não bate: reparte pela largura natural
            e = (x1 - x0) / (nat + .4 * (len(itens) - 1))
            pos, x = [], x0
            for _, v in itens:
                pos.append((x, x + larg(v) * e))
                x += (larg(v) + .4) * e
        for i, ((txt, v), (a, b)) in enumerate(zip(itens, pos)):
            escreve(c, txt, a, b, base, corpo)
            if txt:                   # espaço real entre as palavras, para a cópia de texto
                escreve(c, " ", b, pos[i + 1][0] if i + 1 < len(pos) else b + 8, base, corpo)
            d.rectangle((a, y0, b, y1), outline=(255, 0, 0) if len(wb) == len(itens) else (0, 90, 255), width=2)
    if CONF:
        pg.save(CONF / f"limpa_{l}.png")
        vis.save(CONF / f"caixas_{l}.png")
    c.showPage()
c.save()

w = PdfWriter(clone_from=PdfReader(buf))
raiz = w.root_object
raiz[NameObject("/PageLayout")] = NameObject("/TwoPageRight")    # páginas duplas, capa sozinha à direita
raiz[NameObject("/PageMode")] = NameObject("/UseNone")
raiz[NameObject("/Lang")] = TextStringObject("en-US")
raiz[NameObject("/ViewerPreferences")] = DictionaryObject({NameObject("/DisplayDocTitle"): BooleanObject(True)})
w.write(SAIDA)
print(SAIDA.name, round(SAIDA.stat().st_size / 1e6, 2), "MB")
