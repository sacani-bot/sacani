#!/usr/bin/env python3
"""Mostra o que os agentes gravaram desde a última vez; se não há nada novo, espera em primeiro plano até chegar.

Uso: espera.py PASTA [--journal journal.jsonl …] [--minutos 4]

É novidade: arquivo que apareceu em PASTA/dossie, PASTA/revisao, PASTA/regras (as propostas) ou PASTA/prova, e agente que devolveu (com --journal, o arquivo que
o Workflow informa ao começar). O que já foi mostrado fica em PASTA/tmp/vistos.json. Sai com código 0 se há novidade e 2 se o tempo acabou sem nenhuma.
Mostra também quanto tempo passou desde o começo do trabalho. A ferramenta Bash precisa de tempo máximo maior que a espera (300000 para quatro minutos).
"""
import argparse, json, sys, time
from pathlib import Path

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("pasta"); ap.add_argument("--journal", nargs="*", action="extend", default=[]); ap.add_argument("--minutos", type=float, default=4); a = ap.parse_args()
S = Path(a.pasta)
if not (S / "especial.json").exists(): sys.exit(f"ERRO: não achei {S}/especial.json (o shell não guarda $S de uma chamada para a outra)")
memoria = S / "tmp/vistos.json"; vistos = set(json.loads(memoria.read_text(encoding="utf-8"))) if memoria.exists() else set(); fim = time.time() + a.minutos * 60


def agora():
    """{chave: linha para mostrar} de tudo o que existe neste momento."""
    out = {}
    for f in [f for p in ("dossie/*.md", "dossie/*.tsv", "revisao/*.md", "revisao/*.tsv", "regras/*proposta*", "prova/*.md") for f in sorted(S.glob(p))]:
        if f.stat().st_size and f.name != "decisoes.md": out[str(f.relative_to(S))] = f"{f}: {len(f.read_text(encoding='utf-8', errors='replace').split())} palavras (o agente ainda pode estar escrevendo)"
    for j in a.journal:
        ls = []
        for l in open(j, encoding="utf-8", errors="replace") if Path(j).exists() else []:      # o Workflow demora a criar o arquivo, e a última linha pode estar pela metade
            try: ls.append(json.loads(l))
            except ValueError: pass      # linha ainda sendo escrita
        quem = {l["agentId"]: l.get("label") or "sem nome" for l in ls if l.get("type") == "started"}
        for k, l in enumerate([l for l in ls if l.get("type") == "result"], 1): out[f"{Path(j).parent.name}#{k}"] = f"agente {'devolveu' if l.get('result', l.get('value')) else 'acabou SEM retorno'} ({k} de {len(quem)}): {quem.get(l.get('agentId'))}; leia com achados.py {j} --vistos {k - 1}"
    return out


while True:
    tem = agora(); novo = [k for k in tem if k not in vistos]
    if novo or time.time() > fim: break
    time.sleep(5)
for k in novo: print(tem[k])
for j in a.journal:
    if not Path(j).exists(): print(f"ainda não existe (confira o caminho): {j}")
if not novo: print(f"nada novo em {a.minutos:g} minutos; rode de novo se ainda há agente trabalhando")
if (S / "inicio").exists(): print(f"{(time.time() - int((S / 'inicio').read_text())) / 60:.0f} minutos desde o começo do trabalho")
memoria.parent.mkdir(parents=True, exist_ok=True); memoria.write_text(json.dumps(sorted(vistos | set(novo)), ensure_ascii=False), encoding="utf-8")
sys.exit(0 if novo else 2)
