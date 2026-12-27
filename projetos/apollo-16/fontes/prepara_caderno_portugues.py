"""Prepara as imagens do caderno em português, sobretudo a foto dupla das páginas 2 e 3.

Parte da foto impressa do folheto (imagens/folheto/p2_p3_duke_plum_unida.jpg). Só o que o escaneamento perdeu
(a faixa da dobra e os remendos lisos junto dela) é completado com a mesma foto no arquivo da NASA, AS16-114-18423,
alinhada pelas cruzes de referência. Uso: python3 prepara_caderno_portugues.py <pasta de saída>
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

R = Path(__file__).resolve().parent.parent
out = Path(sys.argv[1])
u = Image.open(R / "imagens/folheto/p2_p3_duke_plum_unida.jpg").convert("L")
n = Image.open(R / "imagens/nasa/duke_plum_as16-114-18423.jpg").convert("L")
W, H = u.size
X0, Y0, P = -186, -193, 427.0
k = 3000 / 1932
e = 375 * k / P                                  # pixels da NASA por pixel do folheto
ox, oy = 221 * k, 216.3 * k                      # primeira cruz na foto da NASA
n = n.filter(ImageFilter.GaussianBlur(0.8)).transform((W, H), Image.AFFINE, (e, 0, ox + e * X0, 0, e, oy + e * Y0), Image.BICUBIC)

U, N = np.array(u, float), np.array(n, float)
VE, VD = 1354, 1422                              # faixa perdida na dobra
mask = Image.new("L", (W, H), 0)
d = ImageDraw.Draw(mask)
d.rectangle((VE, 0, VD, H), fill=255)
for r in [(1316, 1208, VE, 1424), (1316, 1624, VE, 1658), (VD, 1340, 1464, 1396), (VD, 1700, 1464, H)]:
    d.rectangle(r, fill=255)
m = np.array(mask, float) / 255
# tom: iguala as médias e o contraste locais da foto da NASA aos do impresso, por blocos de altura
def borr(a, s):
    """Média em janela quadrada de lado 2s+1, com bordas repetidas."""
    for eixo in (0, 1):
        c = np.cumsum(np.pad(a, [(s + 1, s) if i == eixo else (0, 0) for i in (0, 1)], mode="edge"), axis=eixo)
        L = 2 * s + 1
        a = (np.take(c, range(L, c.shape[eixo]), eixo) - np.take(c, range(c.shape[eixo] - L), eixo)) / L
    return a


ok = (m == 0).astype(float)
s = 45
w = borr(ok, s) + 1e-6
mu, mn = borr(U * ok, s) / w, borr(N * ok, s) / w
su = np.sqrt(np.maximum(borr(U**2 * ok, s) / w - mu**2, 1))
sn = np.sqrt(np.maximum(borr(N**2 * ok, s) / w - mn**2, 1))
g = np.clip(su / sn, .6, 1.6)
T = np.clip(mu + (N - mn) * g, 0, 255)
# retícula: grão tirado de um pedaço liso do céu impresso, mais forte nos tons médios, para não ficar uma faixa lisa
G = (U - borr(U, 3))[240:400, 1200:1345]
G = np.vstack([G, G[::-1]])
grao = np.tile(G, (H // G.shape[0] + 1, W // G.shape[1] + 1))[:H, :W]
T = np.clip(T + grao * 4 * (T / 255) * (1 - T / 255), 0, 255)
esc = np.clip((60 - borr(N, 2)) / 25, 0, 1)   # sombra funda: tom único do preto impresso
T = T * (1 - esc) + (14 + .15 * grao) * esc
mm = np.array(mask.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2.5)), float) / 255
f = Image.fromarray(np.clip(U * (1 - mm) + T * mm, 0, 255).astype("u1"))
C = (1363 + 1416) // 2
f.crop((0, 0, C, H)).save(out / "p2.jpg", quality=93)
f.crop((C, 0, W, H)).save(out / "p3.jpg", quality=93)
f.save(out / "dupla.png")
# as demais fotos do folheto, em tons de cinza como no impresso, e o emblema da NASA tirado do cabeçalho original
for a in ("p1_young_rocha", "p4_duke_amostras", "p6_orion_lrv", "p7_decolagem_orion"):
    Image.open(R / f"imagens/folheto/{a}.jpg").convert("L").save(out / f"{a}.jpg", quality=93)
z = Image.open(R / "originais/a_p1.jpg").convert("L").crop((190, 178, 304, 282)).resize((464, 416), Image.LANCZOS)
z.point(lambda v: 0 if v < 45 else 255 if v > 205 else round((v - 45) * 255 / 160)).save(out / "nasa.png")
print(C, W - C, H)
