#!/usr/bin/env python3
"""Grifa no PDF os trechos escolhidos pelos leitores, com cor por categoria e nota em português.

Uso: grifar.py artigo.pdf saida.pdf grifos-1.json [grifos-2.json ...]
Cada JSON: lista de {"pag": 1, "trecho": "frase literal", "cat": "...", "nota": "..."}.
Requer pymupdf (pip install pymupdf). Sai com código 1 se algum trecho não for achado.
"""
import json, re, sys
import pymupdf

CORES = {"contexto": (1, .92, .35), "metodo": (.55, .82, 1), "resultado": (.6, .93, .6),
         "discussao": (1, .75, .45), "limite": (1, .62, .68)}
NOMES = {"contexto": "contexto", "metodo": "método", "resultado": "resultado", "discussao": "discussão", "limite": "limite"}
norm = lambda s: re.sub(r"[\W_]+", "", s.replace("ﬁ", "fi").replace("ﬂ", "fl")).lower()


def acha(pag, trecho):
    """Retângulos das palavras do trecho, uma por linha, ignorando espaços, hifens e pontuação."""
    ws = [w for w in pag.get_text("words", sort=False) if norm(w[4])]
    texto, dono = "", []
    for i, w in enumerate(ws):
        n = norm(w[4]); texto += n; dono += [i] * len(n)
    alvo = norm(trecho); p = texto.find(alvo)
    if not alvo or p < 0:
        return []
    linhas = {}
    for i in range(dono[p], dono[p + len(alvo) - 1] + 1):
        w = ws[i]; r = pymupdf.Rect(w[:4]); k = (w[5], w[6]); linhas[k] = linhas[k] | r if k in linhas else r
    return list(linhas.values())


doc = pymupdf.open(sys.argv[1]); faltou = feitos = 0
for arq in sys.argv[3:]:
    for g in json.load(open(arq, encoding="utf-8")):
        for n in [g["pag"]] + [i for i in range(1, len(doc) + 1) if i != g["pag"]]:
            pagina = doc[n - 1]  # a anotação só vale enquanto a página estiver referenciada
            rs = acha(pagina, g["trecho"])
            if rs:
                break
        if not rs:
            faltou += 1; print("NÃO ACHADO:", arq, g["pag"], g["trecho"][:80]); continue
        a = pagina.add_highlight_annot(rs); a.set_colors(stroke=CORES.get(g["cat"], CORES["contexto"]))
        a.set_info(title=NOMES.get(g["cat"], "nota"), content=g["nota"]); a.update(); feitos += 1
pg = doc[0]; x = 40
for c, cor in CORES.items():
    pg.draw_rect(pymupdf.Rect(x, 12, x + 12, 22), color=None, fill=cor); pg.insert_text((x + 16, 21), NOMES[c], fontsize=8); x += 75
doc.save(sys.argv[2], garbage=3, deflate=True); print(f"{feitos} grifos, {faltou} não achados"); sys.exit(1 if faltou else 0)
