#!/usr/bin/env python3
"""Monta o vídeo especial: confere o estilo, corta as versões curtas, junta o dossiê e gera os Word e PDF.

Uso: monta.py PASTA [--so-confere] [--tiques] [--saida DIR]
     monta.py PASTA --partes PASTA/revisao/v1 --tiques      conta e confere outra cópia das partes, sem gravar nada

Lê    PASTA/especial.json, PASTA/roteiro/partes/pNN.md e PASTA/apoio/*.md (com audios.tsv, falas.tsv e imagens.tsv, se existirem).
Grava PASTA/roteiro/<versão>/pNN.md e PASTA/apoio/dossie-montado.txt e, em PASTA/entrega (ou --saida), em .docx e .pdf:
      NOME-roteiro-leitura, NOME-roteiro-edicao, NOME-roteiro-<versão> (uma por versão curta) e NOME-dossie-de-apoio;
      e NOME-arquivos-de-trabalho.zip, com que novo.py --de refaz esta pasta em outra sessão (sem as fontes baixadas).
--so-confere  confere e regrava só as versões curtas e o dossie-montado.txt, sem gerar Word nem PDF (segundos)      --tiques  mostra abertura e fecho de cada parte e conta os cacoetes
Sai com código 1 se houver ERRO; aviso é para olhar e decidir.
"""
import argparse, os, re, subprocess, sys, time, zipfile
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import (carrega, confere_estilo, fala, hm, imagens, le_partes, mil, mm, parte_n, tabela_audios, tabela_confirmar, tabela_devolve, tabela_falas, tabela_imagens, tabela_versao, tiques, total)
from versao import corta


def dossie(cfg, partes, curtas):
    """Junta apoio/*.md na ordem do nome e preenche as marcas {{…}}. Devolve (texto, erros, avisos)."""
    fs = sorted((cfg["S"] / "apoio").glob("*.md")); erros, avisos, sem = [], [], []
    if not fs: return "", erros, avisos
    versoes = {v["id"]: v for v in cfg["versoes"]}
    for d, x in (("dossie", "imagens.tsv"), ("revisao", "falas.tsv")):
        de, para = cfg["S"] / d / x, cfg["S"] / "apoio" / x
        if de.exists() and not para.exists(): avisos.append(f"{d}/{x} está pronta para virar apoio/{x}: copie quando o agente que a escreve tiver devolvido")
        elif de.exists() and de.stat().st_mtime > para.stat().st_mtime + 60: avisos.append(f"{d}/{x} é mais nova que apoio/{x}: junte as linhas que faltam, porque só a de apoio/ entra no dossiê")
    def marca(m):
        k, _, arg = m[1].strip().partition(" "); ps = partes
        if arg:
            if arg not in curtas: (erros if curtas else sem).append(f"marca {m[0]}: não há versão {arg} em \"versoes\", no especial.json"); return m[0]
            ps = curtas[arg]
        if k == "PALAVRAS": return mil(round(total(ps), -2) if total(ps) >= 1000 else total(ps))
        if k == "DURACAO": return hm(total(ps), cfg["ppm"])
        if k == "CAPITULOS": return str(len(ps))
        if k == "VERSAO" and arg: return tabela_versao(cfg, partes, versoes[arg], ps)
        if k == "DEVOLVE" and arg:
            try: return tabela_devolve(cfg, partes, versoes[arg], ps)
            except ValueError as x: erros.append(str(x)); return ""
        if k == "CONFIRMAR": return tabela_confirmar(partes)
        if k == "AUDIOS": t, a = tabela_audios(cfg, partes); avisos.extend(a); return t
        if k in ("IMAGENS", "TERCEIROS"): t, a = tabela_imagens(cfg, partes, k == "TERCEIROS"); avisos.extend(a); return t
        if k == "FALAS":
            t, falta, n, duvida = tabela_falas(cfg, partes); print(f"falas entre aspas: {n}, sem par: {len(falta)}")
            avisos.extend(f"fala diferente da linha de falas.tsv com que casou [{p}]: \"{x[:90]}\" com \"{y[:90]}\": confira o original" for p, x, y in duvida)
            if n and not (cfg["S"] / "apoio/falas.tsv").exists(): avisos.append(f"apoio/falas.tsv não existe: a seção das {n} falas vai sair vazia no dossiê")
            avisos.extend(f"fala sem original em falas.tsv [{p}]: \"{x[:90]}\"" for p, x in falta if (cfg["S"] / "apoio/falas.tsv").exists())     # antes da revisão a tabela ainda não existe
            return t
        erros.append(f"marca desconhecida no dossiê: {m[0]}"); return m[0]
    t = "\n\n".join(re.sub(r"<!--.*?-->\n*", "", f.read_text(encoding="utf-8"), flags=re.S).strip() for f in fs)     # os comentários do molde são recado para quem escreve
    cods = "p\\d\\d"; t = re.sub(r"(?m)^[ \t]*\|.*$", lambda m: re.sub(rf"(?<=\|)\s*({cods}(?:(?:\s*[,;]\s*|\s+e\s+|\s+){cods})*)\s*(?=\|)", lambda c: f" {parte_n(c[1])} ", m[0]), t)     # p13 numa célula sai 14, o número que o editor vê
    crus = sorted({x for x in re.findall(rf"(?<![\w/.-]){cods}(?![\w/-])", t)} & {p["id"] for p in partes})
    if crus: avisos.append("dossiê: no texto corrido vai o número que o editor vê: " + ", ".join(f"{x} é a parte {parte_n(x)}" for x in crus))
    vazias = [x.strip() for x in re.findall(r"^#{2,3} ([^\n]+)\n+(?:\|[^\n]*\|\n\|[-| ]+\|\s*)?(?=#|\Z)", t, re.M) if not re.search(r"^## " + re.escape(x) + r"\n+### ", t, re.M)]
    if vazias: avisos.append("dossiê: seções ainda vazias (preencha ou apague): " + "; ".join(vazias))
    t = re.sub(r"\{\{([^}\n]+)\}\}", marca, t) + "\n"; ordem = iter(range(1, 100)); t = re.sub(r"(?m)^## \d+\. ", lambda _: f"## {next(ordem)}. ", t)     # seção apagada não deixa buraco na numeração
    t = re.sub(r"(?m)^[ \t]+(?=\|)", "", t); cab = None
    for l in t.split("\n"):
        if not l.startswith("|"): cab = None; continue
        n = l.strip().strip("|").count("|"); cab = n if cab is None else cab
        if n != cab: erros.append(f"dossiê: linha de tabela com número de colunas diferente do cabeçalho: {l[:100]}")
    avisos += [f"dossiê: tabela sem nenhuma linha em \"{x.strip()}\"" for x in re.findall(r"(?m)^#{2,3} ([^\n]+)\n(?:(?!#)[^\n|]*\n)*\|[^\n]*\|\n\|[-| ]+\|\n(?!\|)", t) if x.strip() not in vazias]
    cat = [l["codigo"] for l in imagens(cfg, partes) if l["codigo"]]; fora = [(p["id"], i) for p in partes for i in p["itens"] if cat and i.startswith(("[IMAGEM", "[VÍDEO")) and not any(c in i for c in cat)]
    if fora: avisos.append(f"{len(fora)} linhas [IMAGEM] ou [VÍDEO] não citam nenhum código de apoio/imagens.tsv e ficam fora do guia de imagens: {' '.join(sorted({p for p, _ in fora}))}")
    avisos += [f"imagem com dono fora do guia de imagens [{p}] (precisa de linha em apoio/imagens.tsv): {i[:110]}" for p, i in fora if re.search(r"\bdon[oa]\b|\bdireitos\b|\bsó com licença|\bpedir\b|\bterceiros?\b|©", i, re.I)]
    if sem: avisos.append("dossiê: a versão curta ainda não está em \"versoes\", no especial.json, e o texto de apoio fala dela")
    return t, erros, avisos


def confere_word(arq, falas, paginas):
    """Relê o Word e o PDF prontos: toda a fala está lá? sobrou caminho, marca ou fonte sem embutir? a última página ficou quase vazia?"""
    from docx import Document
    limpo = lambda t: re.sub(r"\s+", " ", t.replace("*", "")).strip(); d = Document(arq); nome = os.path.basename(arq); erros, avisos = [], []
    ps = [limpo(p.text) for p in d.paragraphs]; tem = set(ps); tudo = "\n".join(ps + [c.text for t in d.tables for r in t.rows for c in r.cells])
    falta = [f for f in falas if limpo(f) not in tem]
    if falta: erros.append(f"{nome}: {len(falta)} parágrafos de fala não estão no Word, o primeiro: {falta[0][:70]}")
    m = re.search(r"(?<![\w.~-])/(?:tmp|home|root)/|file://|\{\{|<!--|(?m:^#{1,6} |^> )", tudo)
    if m: erros.append(f"{nome}: sobrou '{m[0]}' no texto: …{tudo[max(0, m.start() - 40):m.end() + 40]!r}…")
    pdf = arq[:-5] + ".pdf"; fontes = subprocess.run(["pdffonts", pdf], capture_output=True, text=True).stdout.splitlines()[2:]
    if any(not re.search(r"\byes\b\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", l) for l in fontes): erros.append(f"{nome}: o PDF tem fonte sem embutir")
    fim = [l for l in subprocess.run(["pdftotext", "-f", str(paginas), "-l", str(paginas), "-layout", pdf, "-"], capture_output=True, text=True).stdout.splitlines() if l.strip() and "Space Today  |" not in l and "Space Today |" not in l]
    if len(fim) <= 3 and not nome.endswith(("-edicao.docx", "-dossie-de-apoio.docx")): avisos.append(f"{nome}: a última página tem só {len(fim)} linha(s); mude um pouco o \"espaco\" (entre 1.30 e 1.42) no especial.json, geral ou da versão")
    return erros, avisos


def pacote(S, destino):
    """Junta num zip o que é nosso (texto, regras, tabelas, dossiês, decisões), com os caminhos da máquina trocados por $S e $R."""
    fs = [S / "especial.json", S / "fontes/LEIA.md"] + [f for d in ("roteiro", "roteiro/partes", "regras", "apoio", "dossie", "revisao") for f in sorted((S / d).glob("*.*")) if f.suffix in (".md", ".tsv", ".txt") and f.name != "dossie-montado.txt"]
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for f in fs:
            if f.is_file(): z.writestr(str(f.relative_to(S)), f.read_text(encoding="utf-8", errors="replace").replace(str(S), "$S").replace(str(Path(__file__).resolve().parents[2]), "$R"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pasta"); ap.add_argument("--so-confere", action="store_true"); ap.add_argument("--tiques", action="store_true"); ap.add_argument("--saida"); ap.add_argument("--partes")
    a = ap.parse_args(); cfg = carrega(a.pasta); S = cfg["S"]; ppm = cfg["ppm"]
    partes = le_partes(a.partes or S / "roteiro/partes"); erros, avisos = confere_estilo(partes); n = total(partes); ac = 0
    fora = sorted(f.name for f in Path(a.partes or S / "roteiro/partes").iterdir() if not re.fullmatch(r"p\d\d\.md", f.name))
    if fora: erros.append("arquivo ignorado entre as partes, porque o nome não é pNN.md: " + ", ".join(fora))
    if [p["id"] for p in partes] != [f"p{k:02d}" for k in range(len(partes))]: (avisos if a.so_confere else erros).append("as partes têm de ir de p00 em diante, sem buraco: no roteiro o número sai da ordem, no dossiê sai do nome do arquivo")
    erros += [f"[{p['id']}] parte sem nenhuma fala" for p in partes if not p["n"]]
    print(f"{cfg['titulo']}\n{mil(n)} palavras de fala, cerca de {round(n / ppm)} minutos a {ppm} palavras por minuto, {len(partes)} partes")
    if (S / "inicio").exists(): print(f"{hm((time.time() - int((S / 'inicio').read_text())) / 60 * ppm, ppm)} desde o começo do trabalho")
    for k, p in enumerate(partes, 1): print(f"  {k:2d}. {p['id']} {p['nome'][:54]:54s} {p['n']:5d} pal {mm(p['n'], ppm):>8s}  começa em {mm(ac, ppm)}"); ac += p["n"]
    if cfg["acontecimento"]:
        x = cfg["acontecimento"]; ids = [p["id"] for p in partes]; antes = sum(p["n"] for p in partes[:ids.index(x)]) if x in ids else 0
        if x in ids: print(f"o acontecimento ({x}, {partes[ids.index(x)]['nome']}) começa aos {mm(antes, ppm)}: {round(100 * antes / n)}% do que está escrito")
        else: (avisos if a.so_confere or a.partes else erros).append(f"\"acontecimento\", no especial.json: a parte {x} ainda não existe (escreva como \"p09\")")
        if antes * 4 > n: avisos.append(f"o acontecimento ({x}) começa depois de um quarto do vídeo: corte, encurte ou mude de lugar o que vem antes")
    if a.tiques: print(tiques(partes))
    if a.partes: print(f"{len(erros)} erros, {len(avisos)} avisos"); [print("  -", x) for x in erros + avisos]; return bool(erros)
    if (S / "revisao/v1").exists() and list((S / "revisao/v1").glob("p[0-9][0-9].md")):
        antes = total(le_partes(S / "revisao/v1")); print(f"desde a revisão (revisao/v1): {n - antes:+d} palavras, {100 * (n - antes) / antes:+.1f}%")
        if n > antes * 1.05: avisos.append("o texto cresceu mais de 5% desde a revisão: confira se cada inclusão paga o lugar que ocupa")
    curtas = {}
    for v in cfg["versoes"]:
        e = corta(S / "roteiro/partes", S / v["regras"], S / "roteiro" / v["id"]); erros += [f"versão {v['id']}: {x}" for x in e]
        curtas[v["id"]] = c = le_partes(S / "roteiro" / v["id"]); e2, a2 = confere_estilo(c); avisos += [f"versão {v['id']} {x}" for x in a2 if "[FONTE" not in x and x not in avisos]; erros += [f"versão {v['id']} {x}" for x in e2 if x not in erros]
        erros += [f"versão {v['id']} [{p['id']}] ficou sem fala: ponha em FORA" for p in c if not p["n"]] + [f"versão {v['id']} [{p['id']}] sobra do corte: {i[:60]}" for p in c for i in fala(p) if re.match(r"[.,;:!?…)]|//", i) or " //" in i]
        print(f"versão {v['id']}: {len(c)} partes, {mil(total(c))} palavras, cerca de {round(total(c) / ppm)} minutos, {len(e)} erros")
    texto, e, w = dossie(cfg, partes, curtas); erros += e; avisos += w
    if texto: (S / "apoio/dossie-montado.txt").write_text(texto, encoding="utf-8")
    if not a.so_confere:
        from documentos import doc_dossie, doc_roteiro, pdfs
        D = Path(a.saida or S / "entrega"); D.mkdir(parents=True, exist_ok=True); arq = lambda x: str(D / f"{cfg['nome']}-{x}.docx"); lista = [(arq("roteiro-leitura"), partes), (arq("roteiro-edicao"), partes)]
        doc_roteiro(cfg, partes, lista[0][0]); doc_roteiro(cfg, partes, lista[1][0], edicao=True)
        for v in cfg["versoes"]: x = arq("roteiro-" + v["id"]); doc_roteiro(cfg, curtas[v["id"]], x, apresentacao=v.get("apresentacao"), espaco=v.get("espaco")); lista.append((x, curtas[v["id"]]))
        if texto: x = arq("dossie-de-apoio"); dc = cfg.get("dossie") or {}; doc_dossie(texto, x, dc.get("titulo", cfg["titulo"] + ": dossiê de apoio"), [dc.get("apresentacao", "Material de apoio ao roteiro do vídeo especial.")]); lista.append((x, []))
        pg = pdfs([x for x, _ in lista])
        for x, ps in lista: e, w = confere_word(x, [f for p in ps for f in fala(p)], pg[x]); erros += e; avisos += w; print(f"{os.path.basename(x)[:-5]}: {pg[x]} páginas")
        velhos = sorted(f.name for f in D.iterdir() if f.suffix in (".docx", ".pdf") and str(f.with_suffix(".docx")) not in pg)
        if velhos: avisos.append("na pasta de entrega há documento de outra montagem (apague antes de enviar): " + ", ".join(velhos))
        pacote(S, D / f"{cfg['nome']}-arquivos-de-trabalho.zip"); print("gravado em", D)
    print(f"{len(erros)} erros, {len(avisos)} avisos"); [print("ERRO:", x) for x in erros]; [print("  aviso:", x) for x in avisos]
    return bool(erros)


if __name__ == "__main__": sys.exit(main())
