#!/usr/bin/env python3
"""Testa todo endereço clicável de um ou mais Word, até oito sites ao mesmo tempo e um pedido de cada vez em cada um, para não levar bloqueio.

Uso: enlaces.py documento.docx [outro.docx …]
Mostra só o que não abriu, separado em: não existe (consertar), a rede da sessão não alcança (marcar com (*) na lista de fontes) e o site pediu calma ou recusa programa (abrir à mão; sem isso, também leva (*)).
"""
import re, subprocess, sys, time, zipfile, html
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit

if len(sys.argv) < 2: sys.exit(__doc__)
urls = sorted({html.unescape(u) for f in sys.argv[1:] for u in re.findall(r'Target="(https?:[^"]+)"', zipfile.ZipFile(f).read("word/_rels/document.xml.rels").decode("utf-8"))})
por_site = defaultdict(list); [por_site[urlsplit(u).netloc].append(u) for u in urls]; ruins = []


def testa(u):
    """Devolve (código da resposta, código do proxy). Foto da biblioteca da NASA é conferida na API, porque a página abre mesmo sem a foto."""
    m = re.match(r"https://images\.nasa\.gov/details/([^?#]+)", u); alvo = f"https://images-api.nasa.gov/asset/{m[1]}" if m else u; c = p = "000"
    for jeito in (["-I"], ["-r", "0-2000"]):
        r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-L", "-w", "%{http_code} %{http_connect}", "--max-time", "25", *jeito, "--", alvo], capture_output=True, text=True).stdout.split()
        c, p = (r + ["000", "000"])[:2]
        if c in ("200", "206"): return "200", p
        if p not in ("000", "200"): break
    return c, p


def site(us):
    for k, u in enumerate(us):
        if k: time.sleep(0.4)
        c, p = testa(u)
        if c == "429": time.sleep(20); c, p = testa(u)
        if c != "200": ruins.append(("rede" if p not in ("000", "200") or c == "000" else "calma" if c in ("401", "403", "405", "429", "503") else "erro", c if c != "000" else "sem resposta", u))


with ThreadPoolExecutor(8) as ex: list(ex.map(site, por_site.values()))
print(f"{len(urls)} endereços em {len(por_site)} sites: {len(urls) - len(ruins)} abriram")
for k, t in (("erro", "NÃO EXISTE OU DEU ERRO (consertar)"), ("rede", "A REDE DA SESSÃO NÃO ALCANÇA (marcar com (*) nas fontes)"), ("calma", "O SITE RECUSA PROGRAMA OU PEDIU CALMA (abrir à mão; sem isso, também leva (*))")):
    l = sorted(x for x in ruins if x[0] == k)
    if l: print(f"\n{t}: {len(l)}"); [print(f"  {c}  {u}") for _, c, u in l]
sys.exit(any(x[0] == "erro" for x in ruins))
