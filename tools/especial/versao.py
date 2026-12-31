"""Versão curta do roteiro, cortada do texto completo por um arquivo de regras: corrigiu o completo, a curta sai corrigida junto.

Regras (uma por linha; // no começo é comentário):
  FORA p02 p07                      partes que saem inteiras
  @@ p04                            as regras seguintes são desta parte
  CORTA início ... fim              tira do início ao fim, incluídos os dois (ou só a frase, sem " ... ")
  TROCA velho => novo               troca o trecho
  TROCA2 início ... fim => novo     troca do início ao fim por um texto novo (" // " no texto novo abre parágrafo)
Cada início e cada trecho de TROCA tem de aparecer uma vez só na parte; cada fim, uma vez só depois do início.
"""
import re, sys
from pathlib import Path


def corta(inteiro, regras, destino):
    """inteiro: pasta das partes completas. Grava as partes cortadas em destino e devolve a lista de erros."""
    fora, ops, at, erros = set(), {}, None, []
    for n, l in enumerate(Path(regras).read_text(encoding="utf-8").splitlines(), 1):
        l = l.strip()
        if not l or l.startswith("//"): continue
        if l.startswith("FORA "): fora |= set(l[5:].split()); continue
        m = re.fullmatch(r"@@ (p\d\d)", l)
        if m: at = m[1]; ops.setdefault(at, []); continue
        k, _, r = l.partition(" ")
        if at is None or k not in ("CORTA", "TROCA", "TROCA2") or not r: erros.append(f"regra {n} não entendida: {l[:70]}"); continue
        ops[at].append((n, k, r))
    D = Path(destino)
    if D.resolve() == Path(inteiro).resolve(): sys.exit("ERRO: o destino da versão curta é a própria pasta das partes")
    D.mkdir(parents=True, exist_ok=True); [f.unlink() for f in D.glob("p[0-9][0-9].md")]
    fs = sorted(Path(inteiro).glob("p[0-9][0-9].md")); existe = {f.stem for f in fs}
    erros += [f"parte que não existe no roteiro completo: {x}" for x in sorted((fora | set(ops)) - existe)]
    erros += [f"regras para {x}, que está em FORA" for x in sorted(fora & set(ops))]
    for f in fs:
        if f.stem in fora: continue
        t = re.sub(r"(?m)^\[(IMAGEM|VÍDEO|ÁUDIO|FONTE|NOTA)[^\n]*\n?", "", f.read_text(encoding="utf-8"))
        for n, k, r in ops.get(f.stem, []):
            novo = ""
            if k != "CORTA":
                if r.count(" => ") != 1: erros.append(f"regra {n} ({f.stem}): falta ou sobra ' => '"); continue
                r, novo = r.split(" => ")
            x, sep, y = r.partition(" ... ") if k != "TROCA" else (r, "", "")
            if t.count(x) != 1: erros.append(f"regra {n} ({f.stem}): achei {t.count(x)} vezes: {x[:70]}"); continue
            i = t.index(x); j = i + len(x); vezes = t.count(y, j) if sep else 1
            if vezes != 1: erros.append(f"regra {n} ({f.stem}): achei o fim {vezes} vezes depois do início (tem de ser uma): {y[:70]}"); continue
            if sep: j = t.index(y, j) + len(y)
            t = t[:i] + re.sub(r"(?:^|\s+)//(?:\s+|$)", "\n\n", novo) + t[j:]
            t = re.sub(r"\n{3,}", "\n\n", re.sub(r"(?m)^ +| +$", "", re.sub(r" {2,}", " ", t)))
        (D / f.name).write_text(t.strip() + "\n", encoding="utf-8")
    return erros


if __name__ == "__main__":     # para ensaiar um arquivo de regras; no dia a dia, monta.py faz isso com as "versoes" do especial.json
    if len(sys.argv) != 4: sys.exit(__doc__ + "\nUso para ensaiar: versao.py PASTA_DAS_PARTES regras.txt PASTA_DESTINO")
    sys.path.insert(0, str(Path(__file__).resolve().parent)); from comum import le_partes, mil, total
    e = corta(*sys.argv[1:]); ps = le_partes(sys.argv[3]); [print(f"{p['id']} {p['nome'][:50]:50s} {p['n']:5d}") for p in ps]
    print(f"{len(ps)} partes, {mil(total(ps))} palavras, cerca de {round(total(ps) / 150)} minutos, {len(e)} erros"); [print("ERRO:", x) for x in e]; sys.exit(bool(e))
