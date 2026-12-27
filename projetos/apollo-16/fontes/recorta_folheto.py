"""Recorta e endireita as fotos impressas do folheto MR-11. Rode de qualquer pasta: python3 recorta_folheto.py"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

R = Path(__file__).resolve().parent.parent
S = R / "imagens" / "folheto"
S.mkdir(parents=True, exist_ok=True)
# cantos medidos no escaneamento: sup. esq., sup. dir., inf. dir., inf. esq.
F = {
    "p1_young_rocha": ("a_p1.jpg", [(127, 545), (1400, 552), (1400, 1774), (127, 1774)]),
    "p2_duke_plum_metade_esquerda": ("b_p2.jpg", [(142, 97), (1514, 103), (1514, 1821), (141, 1822)]),
    "p3_duke_plum_metade_direita": ("c_p3.jpg", [(-2, 119), (671, 119), (675, 1835), (-2, 1833)]),
    "p4_duke_amostras": ("d_p4.jpg", [(133, 95), (1371, 90), (1369, 1798), (141, 1797)]),
    "p6_orion_lrv": ("f_p6.jpg", [(143, 99), (1392, 106), (1389, 1236), (140, 1231)]),
    "p7_decolagem_orion": ("g_p7.jpg", [(129, 117), (1373, 115), (1376, 1242), (129, 1244)]),
}
M = 3  # margem para dentro, em pixels


def coef(dst, src):
    A, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        b += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(b, float))


for nome, (arq, c) in F.items():
    q = [(c[0][0] + M, c[0][1] + M), (c[1][0] - M, c[1][1] + M), (c[2][0] - M, c[2][1] - M), (c[3][0] + M, c[3][1] - M)]
    w = round((q[1][0] - q[0][0] + q[2][0] - q[3][0]) / 2)
    h = round((q[3][1] - q[0][1] + q[2][1] - q[1][1]) / 2)
    im = Image.open(R / "originais" / arq).convert("RGB")
    out = im.transform((w, h), Image.PERSPECTIVE, coef([(0, 0), (w, 0), (w, h), (0, h)], q), Image.BICUBIC)
    out.save(S / f"{nome}.jpg", quality=95, subsampling=0)
    print(nome, out.size)

# logotipo: tons de cinza, papel limpo para branco, riscos soltos fora do desenho apagados
im = Image.open(R / "originais" / "a_p1.jpg").convert("L").crop((180, 112, 966, 490))
im = im.point(lambda v: 0 if v < 45 else 255 if v > 215 else round((v - 45) * 255 / 170))
d = ImageDraw.Draw(im)
d.rectangle((0, 180, 100, 378), fill=255)
im.save(S / "p1_mission_report.png", dpi=(180, 180))
print("p1_mission_report", im.size)

# Foto dupla das páginas 2 e 3. As cruzes de referência da câmera formam uma grade quadrada e servem de gabarito:
# cada metade é ajustada à grade e o trecho que nenhum dos dois escaneamentos registrou (na dobra) fica como faixa lisa.
PASSO = 427.0
CRUZES = {
    "b_p2.jpg": {(0, 0): (333, 295), (1, 0): (760, 297), (2, 0): (1188, 299), (0, 1): (331, 723), (1, 1): (759, 724), (2, 1): (1187, 726),
                 (0, 2): (331, 1153), (1, 2): (758, 1153), (2, 2): (1187, 1154), (0, 3): (331, 1580), (1, 3): (758, 1580), (2, 3): (1187, 1581)},
    "c_p3.jpg": {(3, 0): (57, 319), (4, 0): (479, 319), (3, 1): (57, 744), (4, 1): (482, 743), (3, 2): (57, 1170), (4, 2): (482, 1170),
                 (3, 3): (57, 1597), (4, 3): (484, 1597)},
}
X0, Y0 = -186, -193  # canto superior esquerdo da foto, medido a partir da primeira cruz


def refina(g, x, y, r=5, b=30):
    """Centro da cruz: linha e coluna mais escuras perto da medida manual (só onde o contraste basta)."""
    a = g[y - b:y + b + 1, max(0, x - b):x + b + 1]
    px, py = a.mean(0), a.mean(1)
    cx = x - max(0, x - b)
    i, j = cx - r + np.argmin(px[cx - r:cx + r + 1]), b - r + np.argmin(py[b - r:b + r + 1])
    if np.median(px) - px[i] < 12 or np.median(py) - py[j] < 12:
        return x, y
    return max(0, x - b) + i, y - b + j


H = 1707
metades = {}
for arq, cruzes in CRUZES.items():
    im = Image.open(R / "originais" / arq).convert("L")
    g = np.array(im, float)
    pts = {k: refina(g, *v) for k, v in cruzes.items()}
    A = np.array([[c * PASSO, l * PASSO, 1] for c, l in pts])
    B = np.array(list(pts.values()), float)
    M2, *_ = np.linalg.lstsq(A, B, rcond=None)
    erro = np.abs(A @ M2 - B).max()
    a, b, c = M2[:, 0]
    d_, e, f = M2[:, 1]
    # largura útil: até a borda física do papel escaneado
    lado = [((u - c) / a) for u in (0, im.width - 1)]
    x0, x1 = (X0, int(lado[1])) if arq == "b_p2.jpg" else (int(np.ceil(lado[0])) + 1, int((667 - c) / a))
    m = im.transform((x1 - x0, H), Image.AFFINE, (a, b, c + a * x0 + b * Y0, d_, e, f + d_ * x0 + e * Y0), Image.BICUBIC)
    metades[arq] = (x0, x1, m)
    print(arq, "erro máximo do ajuste (px):", round(erro, 1), "faixa x:", x0, x1)
(e0, e1, me), (d0, d1, md) = metades.values()
vao = d0 - e1
uni = Image.new("L", (d1 - e0, H), 236)
uni.paste(me, (0, 0))
uni.paste(md, (d0 - e0, 0))
uni.save(S / "p2_p3_duke_plum_unida.jpg", quality=95, subsampling=0)
print("p2_p3_duke_plum_unida", uni.size, "vão da dobra (px):", vao, "em x =", e1 - e0)
