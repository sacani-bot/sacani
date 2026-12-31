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
P.joinpath("p00.md").write_text('## A primeira parte\n\nIsto é só um teste. A nave saiu de manhã.\n\n"Que vista!", disse a comandante.\n\n[IMAGEM: a nave na torre, PIA12345, NASA]\n[FONTE: relatório de teste, p. 3, https://www.nasa.gov/]\n[NOTA: resultado de busca, confirmar antes de gravar]\n[NOTA: tradução nossa]\n', encoding="utf-8")
P.joinpath("p01.md").write_text('## A segunda parte\n\nO motor falhou. Ninguém sabia por quê.\n\n"Não era para fazer isso", disse o engenheiro. "De jeito nenhum."\n\n[ÁUDIO: a fala do engenheiro, teste_001.mp3, 0min12]\n[FONTE: gravação de teste]\n', encoding="utf-8")
P.joinpath("p02.md").write_text("## A terceira parte\n\nA nave voltou. O motor funcionou na segunda tentativa.\n\nE a comandante foi dormir.\n\n[FONTE: relatório de teste, p. 9, https://www.nasa.gov/home/nave_(teste).html, DOI 10.1016/0019-1035(79)90180-7; o ano, lido só em busca]\n", encoding="utf-8")
A = S / "apoio"; (A / "11-fontes.md").write_text("## 11. Fontes\n\n- (*) Fulano, *O livro dele*, 1999: https://a.org/x_(y)\n- Beltrano, 1998: https://b.org/1 (*); segunda edição: https://b.org/2 (*)\n", encoding="utf-8")
A.joinpath("audios.tsv").write_text("parte\ttempo\tquem\toriginal\tlegenda\tarquivo\tendereco\tminuto\np01\t001:04:00\tengenheiro, rádio\t\"It wasn't supposed to do that.\"\tNão era para fazer isso.\tteste_001.mp3\thttps://www.nasa.gov/teste_001.mp3\t0min12\n", encoding="utf-8")
A.joinpath("falas.tsv").write_text("parte\tfala\tquem\toriginal\tfonte\np00\tQue vista!\tComandante, 000:10:00\tWhat a view!\trelatorio.txt:12\np01\tNão era para fazer isso. De jeito nenhum.\tEngenheiro, 001:04:00\tIt wasn't supposed to do that. No way.\tgravacao.txt:3\n", encoding="utf-8")
A.joinpath("imagens.tsv").write_text("parte\tmostra\tcodigo\tendereco\tcredito\tdono\tfazer\n\tA nave na torre\tPIA12345\thttps://images.nasa.gov/details/PIA12345\tNASA/JPL-Caltech\tlivre\to motor não aparece\np01\tO motor na bancada\tFile:Motor_(teste).jpg\thttps://www.nasa.gov/a_(b).jpg\tNASA\tlivre\t\n\tUm acervo\tNASA/JPL\t\tNASA\tlivre\t\np02\tA comandante em casa\tfoto de agência\t\t\tAgência Teste\tPedir licença ou trocar\n", encoding="utf-8")
A.joinpath("05-quem-e-quem.md").write_text("## 5. Quem é quem\n\nA comandante volta na p02.\n\n| Nome | Quem é | Partes |\n|---|---|---|\n| Fulana | comandante | p00, p02 |\n| Beltrano | engenheiro | p01 |\n", encoding="utf-8")
(S / "regras/1-hora.txt").write_text("// a curta conta só a ida e a volta\nFORA p01\n@@ p02\nTROCA O motor funcionou na segunda tentativa. => O motor, que tinha falhado, funcionou na segunda tentativa. // Foi por pouco.\nCORTA E a comandante ... dormir.\n", encoding="utf-8")
t = roda("monta.py", S, "--so-confere"); confere("sem versão curta registrada, é aviso e não erro", "a versão curta ainda não está" in t and "\n0 erros" in t)
c = json.loads((S / "especial.json").read_text(encoding="utf-8")); c["versoes"] = [{"id": "1-hora", "regras": "regras/1-hora.txt", "devolve": {"p01": "Tira \"que tinha falhado\" da terceira parte."}}]
c["titulo"] = "Título definitivo"; c["enlaces"] = {r"\bteste_\d+\.mp3": "https://www.nasa.gov/{0}"}; (S / "especial.json").write_text(json.dumps(c), encoding="utf-8")
t = roda("monta.py", S, "--tiques"); d = (A / "dossie-montado.txt").read_text(encoding="utf-8"); curta = (S / "roteiro/1-hora/p02.md").read_text(encoding="utf-8"); E = S / "entrega"
confere("oito documentos e o zip na entrega", sorted(f.name for f in E.iterdir()) == sorted([f"teste-{x}.{y}" for x in ("roteiro-leitura", "roteiro-edicao", "roteiro-1-hora", "dossie-de-apoio") for y in ("docx", "pdf")] + ["teste-arquivos-de-trabalho.zip"]))
S2 = S.parent / "refeita"; roda("novo.py", S2, "--de", E / "teste-arquivos-de-trabalho.zip"); t2 = roda("monta.py", S2, "--so-confere")
confere("o zip refaz a pasta, com o mesmo texto", all((S2 / "roteiro/partes" / f.name).read_text(encoding="utf-8") == f.read_text(encoding="utf-8") for f in P.glob("*.md")) and "\n0 erros" in t2 and "sem par: 0" in t2 and str(S) not in (S2 / "fontes/LEIA.md").read_text(encoding="utf-8"))
confere("nenhum erro, e aviso nas seções vazias do dossiê", " 0 erros" in "\n " + t and re.search(r"seções ainda vazias.*2\. Números para pôr na tela", t))
confere("versão curta: troca, parágrafo novo e corte", curta == "## A terceira parte\n\nA nave voltou. O motor, que tinha falhado, funcionou na segunda tentativa.\n\nFoi por pouco.\n")
confere("hora de Brasília na tabela de áudios", "| 2 | 5/9, 11h00 | engenheiro, rádio |" in d and "[teste_001.mp3](https://www.nasa.gov/teste_001.mp3), 0min12" in d)
confere("falas casadas com o original", "falas entre aspas: 3, sem par: 0" in t and "| Não era para fazer isso … De jeito nenhum. |" in d)
confere("imagem livre e imagem com dono em tabelas separadas", "| 1 | A nave na torre (o motor não aparece) | [PIA12345]" in d and "a_%28b%29.jpg)" in d and "| — | Um acervo | NASA/JPL |" in d and "| 3 | A comandante em casa | Agência Teste | Pedir licença ou trocar |" in d)
confere("tabela escrita à mão mostra o número que o editor vê", "| Fulana | comandante | 1, 3 |" in d and "| Beltrano | engenheiro | 2 |" in d and "p02 é a parte 3" in t)
confere("mapa da versão curta e devolução", "**O que ficou de fora, inteiro:** 2, A segunda parte." in d and "Devolva à versão 1-hora este capítulo" in d)
confere("fonte só vista em busca também entra na lista", "| 3 | E a comandante foi dormir. | o ano, lido só em busca |" in d and "home/nave" not in d)
confere("lista do que confirmar antes de gravar", '| 1 | "Que vista!", disse a comandante. | resultado de busca, confirmar antes de gravar |' in d and "tradução nossa" not in d)
confere("cacoetes contados", "ninguém 1" in t)
from docx import Document
ed = Document(E / "teste-roteiro-edicao.docx"); lt = Document(E / "teste-roteiro-leitura.docx"); links = {r.target_ref for r in ed.part.rels.values() if r.is_external}
confere("deixas só na versão de edição, com os códigos clicáveis", links == {"https://images.nasa.gov/details/PIA12345", "https://www.nasa.gov/", "https://www.nasa.gov/teste_001.mp3", "https://www.nasa.gov/home/nave_(teste).html", "https://doi.org/10.1016/0019-1035(79)90180-7"} and not any("FONTE" in p.text for p in lt.paragraphs))
ds = Document(E / "teste-dossie-de-apoio.docx"); td = [p.text for p in ds.paragraphs]
confere("o sinal (*) e o endereço com parênteses chegam ao dossiê", "(*) Fulano, O livro dele, 1999: https://a.org/x_(y)" in td and "Beltrano, 1998: https://b.org/1 (*); segunda edição: https://b.org/2 (*)" in td and {"https://a.org/x_(y)", "https://b.org/2"} <= {r.target_ref for r in ds.part.rels.values() if r.is_external})
confere("o dossiê acompanha o título do vídeo, e o Word sai em português", td[0] == "Título definitivo: dossiê de apoio" and 'w:lang w:val="pt-BR"' in lt.styles.element.xml)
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
# quebras que leitores de fora provocaram: nenhuma pode passar calada
sys.path.insert(0, str(F)); import comum
x = {"parte": "p01", "legenda": "Não era para acontecer isso. / De jeito nenhum."}; ps = comum.le_partes(antes); confere("legenda de áudio que ficou para trás da fala é avisada", len(comum.legendas_velhas([x], ps)) == 1 and not comum.legendas_velhas([{**x, "legenda": "Não era para fazer isso. De jeito nenhum."}, {**x, "legenda": "Outra coisa que o roteiro não cita."}], ps))
P.joinpath("p02.md").write_text(P.joinpath("p02.md").read_text(encoding="utf-8") + "\n[IMAGEM: a placa da nave, foto do Museu Tal, tem dono]\n", encoding="utf-8"); confere("imagem com dono que não está na tabela é avisada", "imagem com dono fora do guia de imagens [p02]" in roda("monta.py", S, "--so-confere", ok=False))
roda("novo.py", S.parent / "fuso", "--nome", "x", "--titulo", "T", "--tema", "t", "--zero", "1986-01-28T11:38:00", "--fuso", "America/New_York"); confere("novo.py acha a hora de Brasília da época, com horário de verão", json.loads((S.parent / "fuso/especial.json").read_text(encoding="utf-8"))["relogio"]["zero"] == "1986-01-28T14:38:00")
Q = S.parent / "q"; Q.mkdir(); w = lambda nome, t, cod="utf-8": ((Q / nome).parent.mkdir(parents=True, exist_ok=True), (Q / nome).write_bytes(t.encode(cod)))[1]; le = lambda nome: (Q / nome).read_text(encoding="utf-8")
confere("pedaço curto de fala vai para a linha que o contém", comum.casa_em_ordem(["toma", "bom", "acho que perdemos"], ["toma", "bom acho que perdemos"]) == {0: 0, 1: 1, 2: 1} and comum.casa_em_ordem(["jesus", "quatro minutos", "os quatro minutos mais longos"], ["jesus quatro minutos", "os quatro minutos mais longos"]) == {0: 0, 1: 0, 2: 1})
w("a/p00.md", "## X\n\n“Vamos”, disse ela. Cada um marcou o seu.\n\nVamos mergulhar em outro mundo.\n\nA cápsula ia mergulhar no Pacífico.\n\nA nave subiu. [IMAGEM: deixa colada]\n\n[IMAGEM: a torre] [FONTE: relatório]\n[NOTA: conferido na transcrição]\n"); ps = comum.le_partes(Q / "a"); er, av = comum.confere_estilo(ps)
confere("aspas curvas viram retas; deixa colada e duas deixas na linha são erro; expressão proibida só inteira", ps[0]["itens"][0].startswith('"Vamos"') and len(er) == 2 and [x for x in av if "mergulhar em" in x] and not [x for x in av if "Pacífico" in x] and not [x for x in av if "um marco" in x] and "Nenhuma nota" in comum.tabela_confirmar(ps))
w("imagens.tsv", "parte\tmostra\tcódigo\n\tx\ty\n")
try: comum.tsv(Q / "imagens.tsv"); confere("cabeçalho errado na tabela é erro", False)
except SystemExit as x: confere("cabeçalho errado na tabela é erro", "faltam no cabeçalho" in str(x))
w("t/p00.md", "## X\n\nEm 1968, a nave saiu. Em 1968, voltou. Outra foi em 1969. Fim da história.\n"); w("t1.txt", "@@ p00\n<<<\n1968\n===\n1969\n>>>\n"); w("t2.txt", "@@ p00\n<<<\n Fim da história.\n===\n\n>>>\n"); w("t3.txt", "@@ p00\n<<<\nOutra foi\n===\nA outra foi\n<<<\nEm 1968, voltou\n===\nVoltou\n>>>\n"); w("t4.txt", "  @@ p00\n  <<<\n  x\n  ===\n  y\n  >>>\n")
confere("trocas.py: trecho repetido não passa por feito", "achei 2 vezes" in roda("trocas.py", Q / "t", Q / "t1.txt", ok=False))
w("i/p00.md", "## X\n\nA nave caiu. Ninguém viu.\n\n[ÁUDIO: \"we lost it\", a.mp3, 0min10]\n[NOTA: resultado de busca, confirmar]\n\nVeio a noite.\n\n[FONTE: relatório, p. 2]\n"); inc = "@@ p00\n<<<\nA nave caiu.\n===\nA nave caiu.\n\nO aviso só saiu em julho, seis meses depois da queda.\n\n[FONTE: jornal]\n>>>\n@@ p00\n<<<\nVeio a noite.\n===\nVeio a noite.\n\n[NOTA: resultado de busca, confirmar]\n>>>\n"; w("i1.txt", inc)
roda("trocas.py", Q / "i", Q / "i1.txt"); x = le("i/p00.md").split("\n\n"); confere("trocas.py: parágrafo incluído entra depois das linhas entre colchetes do anterior", x[1] == "A nave caiu. Ninguém viu." and x[2].startswith("[ÁUDIO") and x[3].startswith("O aviso só") and x[4] == "[FONTE: jornal]" and x[5] == "Veio a noite." and le("i/p00.md").count("[NOTA") == 2)
t = roda("trocas.py", Q / "i", Q / "i1.txt"); w("i/p00.md", le("i/p00.md").replace("O aviso só saiu", "O recado só chegou")); confere("trocas.py: inclusão repetida é pulada, e a que foi retocada depois não entra em dobro", "0 trocas gravadas, 2 já" in t and "parágrafo parecido" in roda("trocas.py", Q / "i", Q / "i1.txt", ok=False) and le("i/p00.md").count("em julho") == 1)
roda("trocas.py", Q / "t", Q / "t2.txt"); confere("trocas.py: repetir uma correção que apaga não é falha", "CONFIRA" in roda("trocas.py", Q / "t", Q / "t2.txt"))
confere("trocas.py: bloco sem fecho ou recuado é falha", "sem fecho" in roda("trocas.py", Q / "t", Q / "t3.txt", ok=False) and "blocos <<<" in roda("trocas.py", Q / "t", Q / "t4.txt", ok=False) and "<<<" not in le("t/p00.md"))
confere("versao.py não grava por cima do roteiro", "própria pasta" in roda("versao.py", Q / "t", Q / "t2.txt", Q / "t", ok=False) and (Q / "t/p00.md").exists())
w("f/base.txt", "0:01 com 3 < 5 e 7 > 2\n0:05 fim\n"); w("f/r.html", "<p>um</p>"); w("f/r.htm", "<p>dois</p>"); w("f/ru.html", '<meta charset="windows-1251"><p>Поехали</p>', "cp1251")
t = roda("texto.py", *[Q / "f" / x for x in ("base.txt", "falta.html", "r.html", "r.htm", "ru.html")], ok=False)
confere("texto.py não reescreve texto, não mistura nomes, segue depois de um erro e lê outros alfabetos", le("f/base.txt").count("\n") == 2 and le("f/r.html.txt").strip() == "um" and le("f/r.htm.txt").strip() == "dois" and "Поехали" in le("f/ru.txt") and "não consegui ler" in t)
w("j/journal.jsonl", '{"type":"started","agentId":"1","label":"voz"}\n{"type":"started","agentId":"2","label":"ritmo"}\n{"type":"result","agentId":"1","result":{"resumo":"pronto","achados":null}}\n{"type":"resu'); j = Q / "j/journal.jsonl"
confere("achados.py diz quem voltou e quem falta", all(x in roda("achados.py", j) for x in ("1 de 2 agentes", "sem retorno: ritmo", "===== 1. voz")))
t = roda("espera.py", S, "--journal", j, "--minutos", "0"); confere("espera.py mostra o que chegou, uma vez só", "agente devolveu (1 de 2): voz" in t and "nada novo" in roda("espera.py", S, "--journal", j, "--minutos", "0", ok=False))
j.write_bytes(j.read_bytes()[:-13] + '{"type":"result","agentId":"2","result":"revisã'.encode()[:-1]); t = roda("espera.py", S, "--journal", Q / "j/ainda-nao.jsonl", "--journal", j, "--minutos", "0", ok=False)
confere("espera.py e achados.py: journal que ainda não existe, dois --journal e acento cortado ao meio", "ainda não existe" in t and "Traceback" not in t + roda("achados.py", j) and "não achei" in roda("espera.py", Q / "nada", "--minutos", "0", ok=False))
w("v/p00.md", '## X\n\n"Sim", disse Ana. "Sim, a pressão caiu", disse Bia. "Que vista!", disse Caio.\n\nLinha quebrada no\n\nmeio da frase. Foi embora. Chegou. Foi embora.\n\n[NOTA: minuto não conferido no som]\n'); w("apoio/falas.tsv", "parte\tfala\tquem\toriginal\tfonte\np00\tSim, a pressão caiu\tBia\tYes, it dropped\ta:1\np00\tQue vista!\tCaio\tWhat a view!\ta:2\n"); ps = comum.le_partes(Q / "v"); x = comum.tabela_falas({"S": Q}, ps)
confere("fala que casou com linha diferente é avisada; frase sem ponto no fim e minuto não conferido também", not x[1] and [d[1] for d in x[3]] == ["Sim … Sim, a pressão caiu"] and sum("sem ponto no fim" in a for a in comum.confere_estilo(ps)[1]) == 1 and "não conferido" in comum.tabela_confirmar(ps))
w("apoio/falas.tsv", "parte\tfala\tquem\toriginal\tfonte\np00\tQue vista!\tCaio\tlivro.txt:12\n")
try: comum.tsv(Q / "apoio/falas.tsv"); confere("coluna vazia que se perdeu na tabela é erro", False)
except SystemExit as e: confere("coluna vazia que se perdeu na tabela é erro", "a menos" in str(e))
w("r.txt", "@@ p00\nCORTA Linha quebrada ... embora.\n"); confere("versao.py: fim de corte repetido é erro", "achei o fim 2 vezes" in roda("versao.py", Q / "v", Q / "r.txt", Q / "v-curta", ok=False))
v1 = S / "revisao/v1"; shutil.copytree(antes, v1); (A / "12-x.md").unlink(); (S / "regras/1-hora.txt").write_text("FORA p01\n", encoding="utf-8"); c["acontecimento"] = "p02"; (S / "especial.json").write_text(json.dumps(c), encoding="utf-8"); P.joinpath("p02.md").write_text(P.joinpath("p02.md").read_text(encoding="utf-8").replace("\n\nE a", "\n\nVeio gente de toda parte para ver a nave de perto.\n\nE a"), encoding="utf-8")
t = roda("monta.py", S, "--so-confere"); confere("monta.py avisa do acontecimento tardio e do texto que cresceu na revisão", "começa depois de um quarto do vídeo" in t and "cresceu mais de 5%" in t)
hora = {f: f.stat().st_mtime_ns for f in S.rglob("*") if f.is_file()}; t = roda("monta.py", S, "--partes", v1, "--tiques"); confere("monta.py --partes confere outra cópia sem gravar nada", "0 erros" in t and "ninguém 1" in t and hora == {f: f.stat().st_mtime_ns for f in S.rglob("*") if f.is_file()})
(P / "p05.md").write_text("## Fora da fila\n\nFala.\n", encoding="utf-8"); (P / "p3b.md").write_text("## Perdida\n\nFala.\n", encoding="utf-8"); t = roda("monta.py", S, "--so-confere", ok=False); confere("parte com nome errado é erro, e buraco na numeração aparece", "p3b.md" in t and "sem buraco" in t)
if guarda: shutil.copytree(S, guarda, dirs_exist_ok=True)
shutil.rmtree(S.parent); print(f"\n{len(falhas)} falhas"); [print(f) for f in falhas]; sys.exit(bool(falhas))
