#!/usr/bin/env python3
"""Lista as frases de fala que entraram ou mudaram entre duas versões das partes, para os leitores da prova final.

Uso: novas.py PASTA_ANTES PASTA_DEPOIS SAIDA_SEM_EXTENSAO [--blocos 3]
Grava SAIDA-A.txt, SAIDA-B.txt… com tamanho parecido e mostra a faixa de partes de cada um.
"""
import argparse, os, sys
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import fala, frases, le_partes, norm, pal

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
for x in ("antes", "depois", "saida"): ap.add_argument(x)
ap.add_argument("--blocos", type=int, default=3); a = ap.parse_args()
velhas = {norm(f) for p in le_partes(a.antes) for i in fala(p) for f in frases(i)}; grupos = []
for p in le_partes(a.depois):
    fs = [f for i in fala(p) for f in frases(i) if norm(f) and norm(f) not in velhas]
    if fs: grupos.append((p, fs, sum(map(pal, fs))))
tot = sum(n for *_, n in grupos); print(f"{sum(len(f) for _, f, _ in grupos)} frases novas, {tot} palavras, em {len(grupos)} partes")
if not grupos: sys.exit(0)
blocos = [[] for _ in range(max(1, min(a.blocos, len(grupos))))]; ac = 0
for g in grupos: blocos[min(len(blocos) - 1, int((ac + g[2] / 2) / tot * len(blocos)))].append(g); ac += g[2]
for letra, b in zip("ABCDEFGHIJ", [b for b in blocos if b]):
    arq = Path(f"{a.saida}-{letra}.txt"); arq.parent.mkdir(parents=True, exist_ok=True)
    arq.write_text("\n".join(f"@@ {p['id']} {p['nome']}\n" + "\n".join("- " + f for f in fs) + "\n" for p, fs, _ in b), encoding="utf-8")
    print(f"{arq}: {b[0][0]['id']} a {b[-1][0]['id']}, {sum(len(f) for _, f, _ in b)} frases")
