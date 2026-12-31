#!/usr/bin/env python3
"""Mostra o que os agentes (pesquisa, revisão ou prova) já devolveram, sem esperar o fim do Workflow.

Uso: achados.py JOURNAL [--vistos N] [--gravidade erro,imprecisao] [--parte p17] [--curto]
JOURNAL é o journal.jsonl da pasta de transcrição que a ferramenta Workflow informa ao começar. --vistos pula os N primeiros retornos já lidos.
"""
import argparse, json, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("journal"); ap.add_argument("--vistos", type=int, default=0); ap.add_argument("--gravidade", default=""); ap.add_argument("--parte", default=""); ap.add_argument("--curto", action="store_true")
a = ap.parse_args(); n = 0; peso = {"erro": 0, "imprecisao": 1, "costura": 1, "duvida": 2, "lingua": 3, "melhoria": 4}; linhas = []
for l in open(a.journal, encoding="utf-8", errors="replace"):
    try: linhas.append(json.loads(l))
    except ValueError: pass      # linha ainda sendo escrita
quem = {l["agentId"]: l.get("label", "") for l in linhas if l.get("type") == "started"}; voltou = {l.get("agentId") for l in linhas if l.get("type") == "result" and l.get("result", l.get("value"))}
print(f"{len(voltou)} de {len(quem)} agentes já devolveram" + "".join(f"\n  sem retorno: {r}" for i, r in quem.items() if i not in voltou))
for l in linhas:
    if l.get("type") != "result": continue
    n += 1; r = l.get("result", l.get("value"))
    if isinstance(r, str):
        try: r = json.loads(r)
        except ValueError: r = {"resumo": r}
    if n <= a.vistos or not isinstance(r, dict): continue
    print(f"\n===== {n}. {quem.get(l.get('agentId')) or r.get('arquivo') or ''}\n{r.get('resumo', '')}")
    if a.curto: continue
    for k, x in enumerate(sorted(r.get("achados") or [], key=lambda x: peso.get(x.get("gravidade"), 9)), 1):
        onde = x.get("parte") or x.get("arquivo") or ""
        if (a.gravidade and x.get("gravidade") not in a.gravidade.split(",")) or (a.parte and a.parte not in onde): continue
        print(f"\n{k}. [{x.get('gravidade')}] {onde}\n   trecho:   {x.get('trecho')}\n   problema: {x.get('problema')}\n   correção: {x.get('correcao')}" + (f"\n   fonte:    {x['fonte']}" if x.get("fonte") else ""))
    for x in r.get("destaques") or []: print(f"  [{x.get('confianca')}] {x.get('fato')}  ({x.get('fonte')})")
    for c in ("surpresas", "observacoes", "contradicoes", "nao_confirmado", "hosts_bloqueados"):
        if r.get(c): print(f"\n{c}: {r[c] if isinstance(r[c], str) else '; '.join(map(str, r[c]))}")
