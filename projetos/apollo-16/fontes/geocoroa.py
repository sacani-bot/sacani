"""Desenha a geocoroa da Terra (concepção, fora de escala) sem gerador de imagens."""
import sys
import numpy as np
from PIL import Image
W, H = 2752, 1536
S = 2
y, x = np.mgrid[0:H*S, 0:W*S].astype(np.float32) / S
cx, cy, R = 1500., 768., 84.
dx, dy = x-cx, y-cy
r = np.hypot(dx, dy)
# Sol à esquerda: brilho maior no lado diurno, cauda alongada à direita
alonga = np.where(dx > 0, dx/1.32, dx)
re = np.hypot(alonga, dy)
i = 0.60*np.exp(-(re-R)/95.) + 0.36*np.exp(-(re-R)/330.)
i *= 1 - 0.22*np.clip(dx/np.maximum(r, 1), -1, 1)
# sombra da Terra, suave, logo atrás do disco
i *= 1 - 0.45*np.clip(dx/R, 0, 1)**2*np.exp(-(dy/(R*.75))**2)*np.exp(-np.clip(dx-R, 0, None)/330.)
borda = np.minimum.reduce([x, y, W-x, H-y])
i = np.clip(i, 0, 1)*np.clip(borda/420., 0, 1)**0.8
fundo = np.array([5, 7, 11], np.float32)
azul = np.array([111, 168, 220], np.float32)
claro = np.array([214, 232, 248], np.float32)
i = i[..., None]
img = fundo + (azul-fundo)*np.clip(i*1.05, 0, 1) + (claro-azul)*np.clip(i-.62, 0, 1)*1.4
# disco da Terra: luz difusa vinda da esquerda
z = np.sqrt(np.clip(1-(r/R)**2, 0, 1))
luz = np.clip((-dx/R)*.94 + z*.34, 0, 1)[..., None]
disco = np.array([9, 14, 24]) + (np.array([150, 194, 232])-np.array([9, 14, 24]))*luz**.75
a = np.clip((R-r)*S/2+.5, 0, 1)[..., None]
img = img*(1-a) + disco*a
rng = np.random.default_rng(16)
im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)
f = np.asarray(im).astype(np.float32) + rng.normal(0, 1.1, (H, W, 1))
for _ in range(70):
    sx, sy, b = rng.integers(20, W-20), rng.integers(20, H-20), rng.uniform(40, 150)
    if np.hypot(sx-cx, sy-cy) > 330:
        f[sy-1:sy+1, sx-1:sx+1] += b
Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).save(sys.argv[1], quality=94)
