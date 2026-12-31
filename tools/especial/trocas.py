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
Para incluir um parágrafo, repita o trecho de hoje e ponha o novo embaixo: ele entra depois do parágrafo do trecho e das linhas entre colchetes que pertencem a ele.
Rodar de novo não estraga nada: troca que já entrou é reconhecida e pulada. Sai com código 1 se alguma falhar.
"""
import difflib, re, sys
from pathlib import Path

args = [a for a in sys.argv[1:] if not a.startswith("--")]; seco = "--seco" in sys.argv
if len(args) < 2: sys.exit(__doc__)


def inclui(t, velho, extra):
    """Devolve (texto com o que é novo, ou None se já estava; aviso, se há parágrafo parecido demais)."""
    a = t.index(velho) + len(velho); a = t.find("\n", a) if "\n" in t[a:] else len(t); b = a     # a: fim do parágrafo da âncora; b: fim das linhas entre colchetes dele
    while m := re.match(r"\n\s*\[[^\n]*", t[b:]): b += m.end()
    falas = [l for l in extra.split("\n") if l.strip() and l[0] not in "[#"]
    if extra in (t if falas else t[a:b]): return None, ""
    for l in t.split("\n"):
        if falas and len(l.split()) > 4 and l[0] not in "[#" and difflib.SequenceMatcher(None, l.split(), falas[0].split()).ratio() > 0.6: return None, l
    return t[:b] + "\n\n" + extra + t[b:], ""


P = Path(args[0]); docs, feitas, ja, falhas, sumiu = {}, 0, 0, [], []
for arq in args[1:]:
    atual = None; txt = re.sub(r"(?m)[ \t]+$", "", Path(arq).read_text(encoding="utf-8-sig")); lidos = 0
    for m in re.finditer(r"^@@ (\S+)$|^<<<\n(.*?)\n===\n(.*?)\n?>>>$", txt, re.S | re.M):
        if m[1]: atual = m[1] if m[1].endswith(".md") else m[1] + ".md"; continue
        lidos += 1
        if re.search(r"(?m)^(<<<|===|>>>|@@ )", m[2] + "\n" + m[3]): falhas.append(f"{atual}: bloco sem fecho >>> antes do seguinte: {m[2][:80]!r}"); continue
        if not atual or not (P / atual).exists(): falhas.append(f"{atual}: arquivo não existe"); continue
        t = docs.setdefault(atual, (P / atual).read_text(encoding="utf-8")); velho, novo = m[2], m[3]
        n = t.count(velho)
        if n == 1 and novo.startswith(velho + "\n") and (extra := novo[len(velho):].strip("\n")):
            t2, igual = inclui(t, velho, extra)
            if igual: falhas.append(f"{atual}: já há um parágrafo parecido com o que ia entrar (incluído antes e retocado depois? se é outro mesmo, ponha à mão): {igual[:110]!r}")
            elif t2 is None: ja += 1
            else: docs[atual] = t2; feitas += 1
            continue
        if novo in t and n == (velho in novo) and (novo or not n): ja += 1; sumiu += [] if len(novo.split()) > 4 else [f"{atual}: {velho[:110]!r}"]
        elif n == 1: docs[atual] = t.replace(velho, novo); feitas += 1
        else: falhas.append(f"{atual}: achei {t.count(velho)} vezes: {velho[:110]!r}")
    if (abre := len(re.findall(r"(?m)^[ \t]*<<<", txt))) != lidos: falhas.append(f"{arq}: {abre} blocos <<< e só {lidos} lidos (recuo, ou falta === ou >>> em linha própria)")
    if not abre: falhas.append(f"{arq}: nenhum bloco <<<")
if not seco:
    for k, t in docs.items(): (P / k).write_text(re.sub(r"\n{3,}", "\n\n", t), encoding="utf-8")
print(f"{feitas} trocas {'conferidas (nada gravado)' if seco else 'gravadas'}, {ja} já estavam feitas, {len(falhas)} falhas"); [print("FALHOU", f) for f in falhas]; [print("CONFIRA (já feito, ou trecho velho copiado errado)", f) for f in sumiu]
sys.exit(bool(falhas))
