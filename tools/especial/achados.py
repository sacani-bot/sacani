#!/usr/bin/env python3
"""Mostra o que os revisores e leitores já devolveram, sem esperar o fim do Workflow.

Uso: achados.py JOURNAL [--vistos N] [--gravidade erro,imprecisao] [--parte p17] [--curto]
JOURNAL é o journal.jsonl da pasta de transcrição que a ferramenta Workflow informa ao começar. --vistos pula os N primeiros retornos já lidos.
"""
import argparse, json, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("journal"); ap.add_argument("--vistos", type=int, default=0); ap.add_argument("--gravidade", default=""); ap.add_argument("--parte", default=""); ap.add_argument("--curto", action="store_true")
a = ap.parse_args(); n = 0; peso = {"erro": 0, "imprecisao": 1, "costura": 1, "duvida": 2, "lingua": 3, "melhoria": 4}; linhas = [json.loads(l) for l in open(a.journal, encoding="utf-8") if l.strip()]
print(f"{sum(l.get('type') == 'result' for l in linhas)} de {sum(l.get('type') == 'started' for l in linhas)} agentes já devolveram")
for l in linhas:
    if l.get("type") != "result": continue
    n += 1; r = l.get("result", l.get("value"))
    if isinstance(r, str):
        try: r = json.loads(r)
        except ValueError: r = {"resumo": r}
    if n <= a.vistos or not isinstance(r, dict): continue
    print(f"\n===== {n}. {r.get('id') or r.get('arquivo') or ''}\n{r.get('resumo', '')}")
    if a.curto: continue
    for k, x in enumerate(sorted(r.get("achados", []), key=lambda x: peso.get(x.get("gravidade"), 9)), 1):
        onde = x.get("parte") or x.get("arquivo") or ""
        if (a.gravidade and x.get("gravidade") not in a.gravidade.split(",")) or (a.parte and a.parte not in onde): continue
        print(f"\n{k}. [{x.get('gravidade')}] {onde}\n   trecho:   {x.get('trecho')}\n   problema: {x.get('problema')}\n   correção: {x.get('correcao')}\n   fonte:    {x.get('fonte')}")
    for c in ("observacoes", "contradicoes", "nao_confirmado", "hosts_bloqueados"):
        if r.get(c): print(f"\n{c}: {r[c] if isinstance(r[c], str) else '; '.join(map(str, r[c]))}")
