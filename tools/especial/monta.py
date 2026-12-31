#!/usr/bin/env python3
"""Monta o vídeo especial: confere o estilo, corta as versões curtas, junta o dossiê e gera os Word e PDF.

Uso: monta.py PASTA [--so-confere] [--tiques] [--saida DIR]

Lê    PASTA/especial.json, PASTA/roteiro/partes/pNN.md e PASTA/apoio/*.md (com audios.tsv, falas.tsv e imagens.tsv, se existirem).
Grava PASTA/roteiro/<versão>/pNN.md e PASTA/apoio/dossie-montado.txt e, em PASTA/entrega (ou --saida), em .docx e .pdf:
      NOME-roteiro-leitura, NOME-roteiro-edicao, NOME-roteiro-<versão> (uma por versão curta) e NOME-dossie-de-apoio.
--so-confere  só lê e confere, sem gerar documento (segundos)      --tiques  mostra abertura e fecho de cada parte e conta os cacoetes
Sai com código 1 se houver ERRO; aviso é para olhar e decidir.
"""
import argparse, os, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import (carrega, confere_estilo, fala, hm, le_partes, mil, mm, tabela_audios, tabela_devolve, tabela_falas, tabela_imagens, tabela_versao, tiques, total)
from versao import corta


def dossie(cfg, partes, curtas):
    """Junta apoio/*.md na ordem do nome e preenche as marcas {{…}}. Devolve (texto, erros, avisos)."""
    fs = sorted((cfg["S"] / "apoio").glob("*.md")); erros, avisos, sem = [], [], []
    if not fs: return "", erros, avisos
    versoes = {v["id"]: v for v in cfg["versoes"]}
    def marca(m):
        k, _, arg = m[1].strip().partition(" "); ps = partes
        if arg:
            if arg not in curtas: (erros if curtas else sem).append(f"marca {m[0]}: não há versão {arg} em \"versoes\", no especial.json"); return m[0]
            ps = curtas[arg]
        if k == "PALAVRAS": return mil(round(total(ps), -2) if total(ps) >= 1000 else total(ps))
        if k == "DURACAO": return hm(total(ps), cfg["ppm"])
        if k == "CAPITULOS": return str(len(ps))
        if k == "VERSAO" and arg: return tabela_versao(cfg, partes, versoes[arg], ps)
        if k == "DEVOLVE" and arg: return tabela_devolve(cfg, partes, versoes[arg], ps)
        if k == "AUDIOS": t, a = tabela_audios(cfg); avisos.extend(a); return t
        if k == "IMAGENS": return tabela_imagens(cfg, False)
        if k == "TERCEIROS": return tabela_imagens(cfg, True)
        if k == "FALAS":
            t, falta, n = tabela_falas(cfg, partes); avisos.extend(f"fala sem original em falas.tsv [{p}]: \"{x[:90]}\"" for p, x in falta); print(f"falas entre aspas: {n}, sem par: {len(falta)}"); return t
        erros.append(f"marca desconhecida no dossiê: {m[0]}"); return m[0]
    t = "\n\n".join(re.sub(r"<!--.*?-->\n*", "", f.read_text(encoding="utf-8"), flags=re.S).strip() for f in fs)     # os comentários do molde são recado para quem escreve
    vazias = [x.strip() for x in re.findall(r"^#{2,3} ([^\n]+)\n+(?:\|[^\n]*\|\n\|[-| ]+\|\s*)?(?=#|\Z)", t, re.M) if not re.search(r"^## " + re.escape(x) + r"\n+### ", t, re.M)]
    if vazias: avisos.append("dossiê: seções ainda vazias (preencha ou apague): " + "; ".join(vazias))
    t = re.sub(r"\{\{([^}\n]+)\}\}", marca, t) + "\n"
    if sem: avisos.append("dossiê: a versão curta ainda não está em \"versoes\", no especial.json, e o texto de apoio fala dela")
    return t, erros, avisos


def confere_word(arq, falas, paginas):
    """Relê o Word e o PDF prontos: toda a fala está lá? sobrou caminho, marca ou fonte sem embutir? a última página ficou quase vazia?"""
    from docx import Document
    limpo = lambda t: re.sub(r"\s+", " ", t.replace("*", "")).strip(); d = Document(arq); nome = os.path.basename(arq); erros, avisos = [], []
    ps = [limpo(p.text) for p in d.paragraphs]; tem = set(ps); tudo = "\n".join(ps + [c.text for t in d.tables for r in t.rows for c in r.cells])
    falta = [f for f in falas if limpo(f) not in tem]
    if falta: erros.append(f"{nome}: {len(falta)} parágrafos de fala não estão no Word, o primeiro: {falta[0][:70]}")
    m = re.search(r"/tmp/|/home/|/root/|file://|\{\{", tudo)
    if m: erros.append(f"{nome}: sobrou '{m[0]}' no texto: …{tudo[max(0, m.start() - 40):m.end() + 40]!r}…")
    pdf = arq[:-5] + ".pdf"; fontes = subprocess.run(["pdffonts", pdf], capture_output=True, text=True).stdout.splitlines()[2:]
    if any(not re.search(r"\byes\b\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", l) for l in fontes): erros.append(f"{nome}: o PDF tem fonte sem embutir")
    fim = [l for l in subprocess.run(["pdftotext", "-f", str(paginas), "-l", str(paginas), "-layout", pdf, "-"], capture_output=True, text=True).stdout.splitlines() if l.strip() and "Space Today  |" not in l and "Space Today |" not in l]
    if len(fim) <= 3: avisos.append(f"{nome}: a última página tem só {len(fim)} linha(s); mude um pouco o \"espaco\" (entre 1.30 e 1.42) no especial.json, geral ou da versão")
    return erros, avisos


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pasta"); ap.add_argument("--so-confere", action="store_true"); ap.add_argument("--tiques", action="store_true"); ap.add_argument("--saida")
    a = ap.parse_args(); cfg = carrega(a.pasta); S = cfg["S"]; ppm = cfg["ppm"]
    partes = le_partes(S / "roteiro/partes"); erros, avisos = confere_estilo(partes); n = total(partes); ac = 0
    print(f"{cfg['titulo']}\n{mil(n)} palavras de fala, cerca de {round(n / ppm)} minutos a {ppm} palavras por minuto, {len(partes)} partes")
    for k, p in enumerate(partes, 1): print(f"  {k:2d}. {p['id']} {p['nome'][:54]:54s} {p['n']:5d} pal {mm(p['n'], ppm):>8s}  começa em {mm(ac, ppm)}"); ac += p["n"]
    if a.tiques: print(tiques(partes))
    curtas = {}
    for v in cfg["versoes"]:
        e = corta(S / "roteiro/partes", S / v["regras"], S / "roteiro" / v["id"]); erros += [f"versão {v['id']}: {x}" for x in e]
        curtas[v["id"]] = c = le_partes(S / "roteiro" / v["id"]); e2, a2 = confere_estilo(c); avisos += [f"versão {v['id']} {x}" for x in a2 if "[FONTE" not in x and x not in avisos]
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
        print("gravado em", D)
    print(f"{len(erros)} erros, {len(avisos)} avisos"); [print("ERRO:", x) for x in erros]; [print("  aviso:", x) for x in avisos]
    return bool(erros)


if __name__ == "__main__": sys.exit(main())
