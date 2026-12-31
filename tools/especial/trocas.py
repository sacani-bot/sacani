#!/usr/bin/env python3
"""Aplica correções nas partes do roteiro sem reescrever o arquivo: cada trecho velho tem de existir uma vez só.

Uso: trocas.py PASTA_DAS_PARTES correcoes.txt [outro.txt …] [--seco]

Formato do arquivo de correções (--seco só confere, não grava):
  @@ p17.md
  <<<
  trecho como está hoje
  ===
  trecho novo (vazio apaga)
  >>>
Rodar de novo não estraga nada: troca que já entrou é reconhecida e pulada. Sai com código 1 se alguma falhar.
"""
import re, sys
from pathlib import Path

args = [a for a in sys.argv[1:] if not a.startswith("--")]; seco = "--seco" in sys.argv
if len(args) < 2: sys.exit(__doc__)
P = Path(args[0]); docs, feitas, ja, falhas = {}, 0, 0, []
for arq in args[1:]:
    atual = None
    for m in re.finditer(r"^@@ (\S+)[ \t]*$|^<<<\n(.*?)\n===\n(.*?)\n?>>>[ \t]*$", Path(arq).read_text(encoding="utf-8"), re.S | re.M):
        if m[1]: atual = m[1] if m[1].endswith(".md") else m[1] + ".md"; continue
        if not atual or not (P / atual).exists(): falhas.append(f"{atual}: arquivo não existe"); continue
        t = docs.setdefault(atual, (P / atual).read_text(encoding="utf-8")); velho, novo = m[2], m[3]
        if t.count(velho) == 1 and not (novo and velho in novo and t.count(novo) == 1): docs[atual] = t.replace(velho, novo); feitas += 1
        elif novo and t.count(novo): ja += 1
        else: falhas.append(f"{atual}: achei {t.count(velho)} vezes: {velho[:110]!r}")
if not seco:
    for k, t in docs.items(): (P / k).write_text(re.sub(r"\n{3,}", "\n\n", t), encoding="utf-8")
print(f"{feitas} trocas {'conferidas (nada gravado)' if seco else 'gravadas'}, {ja} já estavam feitas, {len(falhas)} falhas"); [print("FALHOU", f) for f in falhas]
sys.exit(bool(falhas))
