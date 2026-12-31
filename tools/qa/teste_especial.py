#!/usr/bin/env python3
"""Teste das ferramentas do vídeo especial (tools/especial) com um vídeo de mentira de três partes, numa pasta temporária.

Uso: python3 tools/qa/teste_especial.py [--guarda PASTA]     (cerca de dez segundos; --guarda deixa os documentos para olhar)
Rode depois de mexer em tools/especial. Sai com código 1 se algo não bater.
"""
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

R = Path(__file__).resolve().parents[2]; F = R / "tools/especial"; falhas = []
guarda = Path(sys.argv[sys.argv.index("--guarda") + 1]) if "--guarda" in sys.argv else None
S = Path(tempfile.mkdtemp(prefix="especial-")) / "video"


def roda(*a, ok=True):
    r = subprocess.run([sys.executable, "-I", str(F / a[0]), *map(str, a[1:])], capture_output=True, text=True); t = r.stdout + r.stderr
    if (r.returncode == 0) != ok: falhas.append(f"{' '.join(map(str, a))}: código {r.returncode}\n{t[-1500:]}")
    return t


def confere(nome, cond):
    print(("ok    " if cond else "FALHA ") + nome)
    if not cond: falhas.append(nome)


roda("novo.py", S, "--nome", "teste", "--titulo", "Vídeo de teste", "--tema", "um teste", "--zero", "1977-09-05T09:56:00")
confere("novo.py recusa pasta que já existe", "já tem um especial.json" in roda("novo.py", S, "--nome", "teste", "--titulo", "x", "--tema", "x", ok=False))
P = S / "roteiro/partes"
P.joinpath("p00.md").write_text('## A primeira parte\n\nIsto é só um teste. A nave saiu de manhã.\n\n"Que vista!", disse a comandante.\n\n[IMAGEM: a nave na torre, PIA12345, NASA]\n[FONTE: relatório de teste, p. 3, https://www.nasa.gov/]\n', encoding="utf-8")
P.joinpath("p01.md").write_text('## A segunda parte\n\nO motor falhou. Ninguém sabia por quê.\n\n"Não era para fazer isso", disse o engenheiro. "De jeito nenhum."\n\n[ÁUDIO: a fala do engenheiro, teste_001.mp3, 0min12]\n[FONTE: gravação de teste]\n', encoding="utf-8")
P.joinpath("p02.md").write_text("## A terceira parte\n\nA nave voltou. O motor funcionou na segunda tentativa.\n\nE a comandante foi dormir.\n\n[FONTE: relatório de teste, p. 9]\n", encoding="utf-8")
A = S / "apoio"
A.joinpath("audios.tsv").write_text("parte\ttempo\tquem\toriginal\tlegenda\tarquivo\tendereco\tminuto\np01\t001:04:00\tengenheiro, rádio\t\"It wasn't supposed to do that.\"\tNão era para fazer isso.\tteste_001.mp3\thttps://www.nasa.gov/teste_001.mp3\t0min12\n", encoding="utf-8")
A.joinpath("falas.tsv").write_text("parte\tfala\tquem\toriginal\tfonte\np00\tQue vista!\tComandante, 000:10:00\tWhat a view!\trelatorio.txt:12\np01\tNão era para fazer isso. De jeito nenhum.\tEngenheiro, 001:04:00\tIt wasn't supposed to do that. No way.\tgravacao.txt:3\n", encoding="utf-8")
A.joinpath("imagens.tsv").write_text("parte\tmostra\tcodigo\tendereco\tcredito\tdono\tfazer\np00\tA nave na torre\tPIA12345\thttps://images.nasa.gov/details/PIA12345\tNASA/JPL-Caltech\tlivre\t\np02\tA comandante em casa\tfoto de agência\t\t\tAgência Teste\tPedir licença ou trocar\n", encoding="utf-8")
(S / "regras/1-hora.txt").write_text("// a curta conta só a ida e a volta\nFORA p01\n@@ p02\nTROCA O motor funcionou na segunda tentativa. => O motor, que tinha falhado, funcionou na segunda tentativa. // Foi por pouco.\nCORTA E a comandante ... dormir.\n", encoding="utf-8")
t = roda("monta.py", S, "--so-confere"); confere("sem versão curta registrada, é aviso e não erro", "a versão curta ainda não está" in t and "\n0 erros" in t)
c = json.loads((S / "especial.json").read_text(encoding="utf-8")); c["versoes"] = [{"id": "1-hora", "regras": "regras/1-hora.txt", "devolve": {"p01": "Tira \"que tinha falhado\" da terceira parte."}}]
c["enlaces"] = {r"\bteste_\d+\.mp3": "https://www.nasa.gov/{0}"}; (S / "especial.json").write_text(json.dumps(c), encoding="utf-8")
t = roda("monta.py", S, "--tiques"); d = (A / "dossie-montado.txt").read_text(encoding="utf-8"); curta = (S / "roteiro/1-hora/p02.md").read_text(encoding="utf-8"); E = S / "entrega"
confere("oito arquivos na entrega", sorted(f.name for f in E.iterdir()) == sorted(f"teste-{x}.{y}" for x in ("roteiro-leitura", "roteiro-edicao", "roteiro-1-hora", "dossie-de-apoio") for y in ("docx", "pdf")))
confere("nenhum erro, e aviso nas seções vazias do dossiê", " 0 erros" in "\n " + t and re.search(r"seções ainda vazias.*2\. Números para pôr na tela", t))
confere("versão curta: troca, parágrafo novo e corte", curta == "## A terceira parte\n\nA nave voltou. O motor, que tinha falhado, funcionou na segunda tentativa.\n\nFoi por pouco.\n")
confere("hora de Brasília na tabela de áudios", "| 2 | 5/9, 11h00 | engenheiro, rádio |" in d and "[teste_001.mp3](https://www.nasa.gov/teste_001.mp3), 0min12" in d)
confere("falas casadas com o original", "falas entre aspas: 3, sem par: 0" in t and "| Não era para fazer isso … De jeito nenhum. |" in d)
confere("imagem livre e imagem com dono em tabelas separadas", "| 1 | A nave na torre | [PIA12345]" in d and "| 3 | A comandante em casa | Agência Teste | Pedir licença ou trocar |" in d)
confere("mapa da versão curta e devolução", "**O que ficou de fora, inteiro:** 2, A segunda parte." in d and "Devolva à versão 1-hora este capítulo" in d)
confere("cacoetes contados", "ninguém 1" in t)
from docx import Document
ed = Document(E / "teste-roteiro-edicao.docx"); lt = Document(E / "teste-roteiro-leitura.docx"); links = {r.target_ref for r in ed.part.rels.values() if r.is_external}
confere("deixas só na versão de edição, com os códigos clicáveis", links == {"https://images.nasa.gov/details/PIA12345", "https://www.nasa.gov/", "https://www.nasa.gov/teste_001.mp3"} and not any("FONTE" in p.text for p in lt.paragraphs))
# erros que as ferramentas têm de pegar
antes = S / "tmp/antes"; shutil.copytree(P, antes); fix = S / "tmp/fix.txt"
fix.write_text("@@ p02\n<<<\nA nave voltou.\n===\nA nave voltou, além disso, inteira.\n>>>\n@@ p00.md\n<<<\nfrase que não existe\n===\nx\n>>>\n", encoding="utf-8")
t = roda("trocas.py", P, fix, ok=False); confere("trocas.py grava a que casa e aponta a que não casa", "1 trocas gravadas, 0 já estavam feitas, 1 falhas" in t)
confere("trocas.py reconhece troca já feita", "0 trocas gravadas, 1 já estavam feitas, 1 falhas" in roda("trocas.py", P, fix, ok=False))
confere("novas.py acha a frase que mudou", "1 frases novas" in roda("novas.py", antes, P, S / "prova/novas"))
P.joinpath("p01.md").write_text(P.joinpath("p01.md").read_text(encoding="utf-8").replace("De jeito nenhum", "Isso aqui vai explodir"), encoding="utf-8")
(S / "regras/1-hora.txt").write_text("FORA p09\n@@ p02\nCORTA trecho inexistente\n", encoding="utf-8"); (A / "12-x.md").write_text("## 12. X\n\n{{MARCA}}\n", encoding="utf-8")
t = roda("monta.py", S, "--so-confere", ok=False)
confere("monta.py acusa palavra proibida, regra quebrada, marca desconhecida e fala sem original", all(x in t for x in ("[p02] 'além disso'", "achei 0 vezes: trecho inexistente", "parte que não existe no roteiro completo: p09", "marca desconhecida no dossiê: {{MARCA}}", "sem par: 1")))
if guarda: shutil.copytree(S, guarda, dirs_exist_ok=True)
shutil.rmtree(S.parent); print(f"\n{len(falhas)} falhas"); [print(f) for f in falhas]; sys.exit(bool(falhas))
