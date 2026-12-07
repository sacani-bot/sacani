#!/usr/bin/env python3
"""confere_edicao — conferências de fechamento que o validador (tools/validar.py) não faz.

Uso:
  python3 tools/qa/confere_edicao.py edicoes/AAAA-MM-DD [--publicada [--sem-doc]]

Só lê; não altera nada. Para cada matéria pronta da edição (a que tem as seis entregas), confere:
  - a postagem curta contando tudo o que o editor cola no blog (corpo, intertítulo, linha da revista e
    "Saiba mais"): no máximo 850 palavras;
  - contagens gravadas iguais às reais: estimativa_palavras (editorial.json) e seo.contagem_palavras e
    seo.contagem_paragrafos (kit.json);
  - tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas;
  - nenhuma aspa reta dupla na postagem curta (aspas angulares e apóstrofo reto: aviso);
  - endereço do "Saiba mais" coerente com fonte.json;
  - briefing de imagens: "antes do parágrafo N" igual à posição real de [IMAGEM n] na postagem;
  - palavra-chave principal e ao menos duas secundárias presentes no texto da postagem;
  - crédito de cada figura com ano e licença; legenda que cita outra figura pelo número;
  - nenhum caminho de máquina nem endereço local em arquivo publicável (.md e .json da matéria);
  - a última linha "Estado final:" de verificacao.md com as contagens atuais (aviso se não tiver).
E, da edição: edicao.json com a data da pasta e a pauta (e titulo_capa e olho_capa: aviso se faltarem); com --publicada, também artefato_url,
artefato_slug e doc_url preenchidos (com --sem-doc, doc_url pode faltar: sessão sem ferramenta de
documentos, postagens entregues no chat).

Saída: uma linha por matéria e, abaixo dela, "ERRO :" e "AVISO:" quando houver.
Código de saída: 0 sem erros (avisos não reprovam); 1 com erro; 2 se os argumentos são inválidos.
"""
import json
import pathlib
import re
import sys

ENTREGAS = ["materia.md", "editorial.json", "fonte.json", "figuras.json", "kit.json", "post-blog.md"]
IMAGEM = re.compile(r"\[IMAGEM ([123])\]")
MAQUINA = re.compile(r"(?<![\w.])/(?:tmp|home|root|Users|var/folders|mnt|workspace)/[\w.-]|file://|scratchpad", re.I)


def blocos(texto):
    return [b.strip() for b in re.split(r"\n\s*\n", texto) if b.strip()]


def especial(b):
    return bool(b.startswith("## ") or IMAGEM.fullmatch(b) or re.match(r"O estudo (foi|está|será) ", b) or b.startswith("Saiba mais:"))


def confere_materia(d):
    erros, avisos = [], []
    ler = lambda nome: (d / nome).read_text(encoding="utf-8")
    try:
        ed, kit, fonte, figuras = (json.loads(ler(n)) for n in ("editorial.json", "kit.json", "fonte.json", "figuras.json"))
    except (ValueError, OSError) as e:
        return ["JSON ilegível: %s" % e], [], ""
    post = ler("post-blog.md")
    pb = blocos(post)
    corpo = [b for b in pb if not especial(b)]
    tudo = sum(len(re.sub(r"^## ", "", b).split()) for b in pb if not IMAGEM.fullmatch(b))
    n_corpo = sum(len(b.split()) for b in corpo)
    materia = [b for b in blocos(ler("materia.md")) if not re.fullmatch(r"\[\[FIGURA:[a-z0-9_-]+\]\]", b)]
    n_mat = sum(len(b.split()) for b in materia)
    seo = kit.get("seo") or {}

    if tudo > 850:
        erros.append("postagem contando tudo tem %d palavras (o teto é 850)" % tudo)
    if ed.get("estimativa_palavras") != n_mat:
        erros.append("estimativa_palavras gravada (%s) difere da contagem real da reportagem (%d)" % (ed.get("estimativa_palavras"), n_mat))
    if seo.get("contagem_palavras") != n_corpo or seo.get("contagem_paragrafos") != len(corpo):
        erros.append("seo.contagem_palavras/contagem_paragrafos gravados (%s/%s) diferem do corpo da postagem (%d/%d)"
                     % (seo.get("contagem_palavras"), seo.get("contagem_paragrafos"), n_corpo, len(corpo)))
    if ed.get("tags_blog") != kit.get("tags_maiusculas"):
        erros.append("tags_blog (editorial.json) e tags_maiusculas (kit.json) não são a mesma lista")
    if post.count('"'):
        erros.append("%d aspa(s) reta(s) na postagem curta (use aspas curvas)" % post.count('"'))
    outras = sum(post.count(c) for c in "«»'")
    if outras:
        avisos.append("%d aspa(s) angular(es) ou apóstrofo(s) reto(s) na postagem curta (use “ ”, ‘ ’ e ’)" % outras)

    saiba = [b for b in pb if b.startswith("Saiba mais:")]
    url = re.search(r"https?://\S+", saiba[-1]).group(0).rstrip(".") if saiba and re.search(r"https?://\S+", saiba[-1]) else ""
    aceitos = {fonte.get("url_principal", "")}
    for doi in (fonte.get("doi"), fonte.get("doi_arxiv")):
        if doi:
            aceitos.add("https://doi.org/" + doi)
    if fonte.get("arxiv"):
        aceitos |= {"https://arxiv.org/abs/" + fonte["arxiv"], "https://doi.org/10.48550/arXiv." + fonte["arxiv"]}
    if url and url.rstrip("/") not in {a.rstrip("/") for a in aceitos if a}:
        avisos.append('"Saiba mais" aponta para %s, que não é o DOI, o arXiv nem a url_principal de fonte.json' % url)

    # posição real de cada [IMAGEM n]: número do próximo parágrafo do corpo
    pos, n = {}, 0
    for b in pb:
        m = IMAGEM.fullmatch(b)
        if m:
            pos[int(m.group(1))] = n + 1
        elif not especial(b):
            n += 1
    for item in kit.get("briefing_imagens") or []:
        m = re.search(r"par[áa]grafo (\d+)", str(item.get("paragrafo", "")))
        real = pos.get(item.get("n"))
        if m and real and int(m.group(1)) != real:
            erros.append("briefing da imagem %s diz \"%s\", mas [IMAGEM %s] está antes do parágrafo %d" % (item.get("n"), item.get("paragrafo"), item.get("n"), real))

    texto_post = " ".join(corpo).lower()
    chave = str(seo.get("palavra_chave", "")).lower()
    if chave and chave not in texto_post:
        avisos.append('palavra-chave principal "%s" não aparece literalmente na postagem' % seo.get("palavra_chave"))
    presentes = [s for s in seo.get("secundarias") or [] if str(s).lower() in texto_post]
    if len(presentes) < 2:
        avisos.append("só %d palavra(s)-chave secundária(s) aparece(m) literalmente na postagem" % len(presentes))

    for f in figuras if isinstance(figuras, list) else []:
        cred = str(f.get("credito", ""))
        if not re.search(r"\b(19|20)\d\d\b", cred) or " · " not in cred:
            avisos.append('%s: crédito fora do formato "Crédito: Autores (ano), veículo, identificador · licença"' % f.get("id"))
        if re.search(r"\b(Figura|Fig\.|Figure)\s*[A-Z]?\.?\d", str(f.get("legenda_pt", ""))):
            avisos.append("%s: a legenda cita outra figura pelo número (a página renumera as figuras)" % f.get("id"))

    for arq in sorted(p for p in d.iterdir() if p.suffix in (".md", ".json")):
        achado = MAQUINA.search(arq.read_text(encoding="utf-8", errors="replace"))
        if achado:
            erros.append("%s traz caminho de máquina ou endereço local (\"%s…\")" % (arq.name, achado.group(0)))

    estado = re.findall(r"Estado final:(.*)", ler("verificacao.md")) if (d / "verificacao.md").is_file() else []
    if estado:
        nums = {int(x.replace(".", "")) for x in re.findall(r"\d{1,3}(?:\.\d{3})+|\d+", estado[-1])}
        if n_mat not in nums or n_corpo not in nums:
            avisos.append("a última linha \"Estado final:\" de verificacao.md não traz as contagens atuais "
                          "(reportagem %d, corpo da postagem %d); regrave-a" % (n_mat, n_corpo))

    resumo = "reportagem %d palavras em %d parágrafos, %d figura(s); postagem %d em %d (%d contando tudo)" % (
        n_mat, len(materia), len(figuras) if isinstance(figuras, list) else 0, n_corpo, len(corpo), tudo)
    return erros, avisos, resumo


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opcoes = {a for a in sys.argv[1:] if a.startswith("--")}
    if len(args) != 1 or opcoes - {"--publicada", "--sem-doc"}:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    ed_dir = pathlib.Path(args[0])
    if not ed_dir.is_dir() or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", ed_dir.resolve().name):
        print("pasta de edição não encontrada ou fora do padrão AAAA-MM-DD: %s" % ed_dir, file=sys.stderr)
        return 2
    data = ed_dir.resolve().name
    total_erros = 0

    print("== edição %s" % data)
    try:
        cfg = json.loads((ed_dir / "edicao.json").read_text(encoding="utf-8"))
    except (ValueError, OSError):
        cfg = None
        print("   ERRO : edicao.json ausente ou ilegível")
        total_erros += 1
    if cfg is not None:
        if cfg.get("data") != data:
            print('   ERRO : edicao.json traz data "%s", diferente do nome da pasta' % cfg.get("data"))
            total_erros += 1
        if not str(cfg.get("pauta_url", "")).startswith("http"):
            print("   ERRO : edicao.json sem pauta_url")
            total_erros += 1
        sem_capa = [k for k in ("titulo_capa", "olho_capa") if not str(cfg.get(k, "")).strip()]
        if sem_capa and data != "2026-12-05":  # a de 5/12 é anterior aos campos; o texto dela está no montador
            print("   AVISO: edicao.json sem %s (a capa sai com texto genérico)" % ", ".join(sem_capa))
        faltam = [k for k in ("artefato_url", "artefato_slug", "doc_url") if not cfg.get(k)
                  and not (k == "doc_url" and "--sem-doc" in opcoes)]
        if faltam and "--publicada" in opcoes:
            print("   ERRO : edicao.json sem %s" % ", ".join(faltam))
            total_erros += 1
        elif faltam:
            print("   info : ainda sem %s (preenchidos depois de publicar)" % ", ".join(faltam))

    subs = sorted(p for p in ed_dir.iterdir() if p.is_dir() and re.match(r"\d{2}-", p.name))
    prontas = [p for p in subs if all((p / a).is_file() for a in ENTREGAS)]
    numeros = [p.name[:2] for p in subs]
    if len(set(numeros)) != len(numeros):
        print("   ERRO : duas pastas de matéria com o mesmo número")
        total_erros += 1
    for p in subs:
        if p not in prontas:
            print("== %s\n   info : ainda não tem todas as entregas; ficou fora da conferência" % p.name)
            continue
        erros, avisos, resumo = confere_materia(p)
        print("== %s\n   info : %s" % (p.name, resumo))
        for a in avisos:
            print("   AVISO: " + a)
        for e in erros:
            print("   ERRO : " + e)
        total_erros += len(erros)
    print("-> %d matéria(s) conferida(s), %d erro(s)" % (len(prontas), total_erros))
    return 1 if total_erros else 0


if __name__ == "__main__":
    sys.exit(main())
