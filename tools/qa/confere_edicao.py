#!/usr/bin/env python3
"""confere_edicao — conferências de fechamento que o validador (tools/validar.py) não faz.

Uso:
  python3 tools/qa/confere_edicao.py edicoes/PASTA [--publicada [--sem-doc]]
  (PASTA é AAAA-MM-DD na edição diária e AAAA-MM-DD-nome na matéria avulsa e na edição especial)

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
E, da edição: edicao.json com a data do nome da pasta (os 10 primeiros caracteres) e o que o tipo dela
pede (campo "tipo" de edicao.json; ausente quer dizer diária; outro valor é erro):
  - diária (pasta AAAA-MM-DD): pauta_url, o link do resumo do @astrobiology no X (ou o arquivo do dia
    do Astrobiology.com, quando o editor manda os links soltos); titulo_capa e
    olho_capa (aviso se faltarem);
  - matéria avulsa (pasta AAAA-MM-DD-nome, fonte primária enviada pelo editor): fonte_editor preenchido;
    fonte_editor_url, se houver, com endereço http(s); aviso se houver mais de uma pasta de matéria ou se
    o fonte.json da matéria não trouxer "origem_pauta": "editor"; titulo_capa e olho_capa são opcionais
    (a capa usa o título e a linha fina da matéria);
  - edição especial (pasta AAAA-MM-DD-nome, matérias copiadas por tools/juntar.py): lista origem não
    vazia, com cada origem[].pasta existente; origem.json legível em toda pasta de matéria; titulo_capa
    e olho_capa (aviso se faltarem).
Com --publicada, também artefato_url, artefato_slug e doc_url preenchidos (com --sem-doc, doc_url pode
faltar: sessão sem ferramenta de documentos, postagens entregues no chat). Edição dividida em partes (campo
"partes" de edicao.json, conferido com as regras do montador: um inteiro de 2 até o número de matérias prontas
ou a lista do número de matérias de cada parte, somando esse número; valor inválido é erro): com --publicada,
também artefatos_partes com uma entrada por parte, cada uma com url e slug, e artefato_url e artefato_slug
iguais aos da parte 1.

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
        if "gerada por inteligência artificial" in cred:  # ilustração da casa (edição Astronomy Daily): sem ano nem identificador
            continue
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


PASTA_EDICAO = re.compile(r"^\d{4}-\d{2}-\d{2}(-[a-z0-9]+(-[a-z0-9]+)*)?$")
TIPOS = {"diaria": "edição diária", "avulsa": "matéria avulsa", "especial": "edição especial", "universe-today": "edição Universe Today",
         "astronomy-daily": "edição Astronomy Daily"}
CAMPOS_ORIGEM = ("edicao", "materia", "tipo", "data")


def confere_universe_today(p, campos=("url_universetoday", "titulo_universetoday", "autor_universetoday")):
    """Erros próprios da edição Universe Today: crédito do post (CC BY exige), no mínimo quatro figuras na newsletter e
    a postagem do blog já ilustrada, em blog/postagem.html (as imagens dela são conferidas por confere_blog.js --min 4)."""
    erros = []
    try:
        f = json.loads((p / "fonte.json").read_text(encoding="utf-8"))
        n = len(json.loads((p / "figuras.json").read_text(encoding="utf-8")))
    except (ValueError, OSError, TypeError):
        return ["fonte.json ou figuras.json ilegível"]
    for k in campos:
        if not str(f.get(k) or "").strip():
            erros.append("fonte.json sem %s (o crédito da pauta é obrigatório)" % k)
    if n < 4:
        erros.append("a newsletter tem %d figura(s); o mínimo desta edição é 4" % n)
    if not (p / "blog" / "postagem.html").is_file():
        erros.append("falta blog/postagem.html (a postagem curta já ilustrada)")
    return erros


def confere_origem(p):
    """Erros do origem.json de uma matéria copiada para uma edição especial (lista vazia: certo)."""
    try:
        o = json.loads((p / "origem.json").read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return ["origem.json ausente ou ilegível (toda matéria de edição especial diz de onde veio; tools/juntar.py o grava)"]
    if not isinstance(o, dict):
        return ["origem.json não é um objeto JSON"]
    erros = []
    faltam = [k for k in CAMPOS_ORIGEM if not str(o.get(k, "")).strip()]
    if faltam:
        erros.append("origem.json sem %s" % ", ".join(faltam))
    if o.get("tipo") and o.get("tipo") not in TIPOS:
        erros.append('origem.json traz tipo "%s" (use diaria, avulsa, especial ou universe-today)' % o.get("tipo"))
    if o.get("data") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(o.get("data"))):
        erros.append('origem.json traz data "%s" fora do formato AAAA-MM-DD' % o.get("data"))
    return erros


def numero_de_partes(cfg, k):
    """(número de partes, erro) pelo campo "partes" de edicao.json, numa edição de k matérias prontas, com as regras
    do montador: (None, None) sem o campo ou com 1 (uma página só)."""
    p = cfg.get("partes")
    if p is None or (type(p) is int and p == 1):
        return None, None
    if k < 2:
        return None, 'edicao.json traz "partes", mas a edição tem %s e não há o que dividir; apague o campo' % (
            "só uma matéria pronta" if k == 1 else "nenhuma matéria pronta")
    if type(p) is int and 2 <= p <= k:
        return p, None
    if isinstance(p, list) and len(p) >= 2 and all(type(x) is int and x >= 1 for x in p) and sum(p) == k:
        return len(p), None
    return None, ('edicao.json traz "partes" inválido (%s): a edição tem %d matérias prontas; use um inteiro de 2 a %d ou a lista '
                  'do número de matérias de cada parte, na ordem, somando %d' % (json.dumps(p, ensure_ascii=False), k, k, k))


def confere_partes(cfg, n):
    """Erros de artefatos_partes numa edição publicada em n partes (lista vazia: certo)."""
    ap = cfg.get("artefatos_partes")
    if not isinstance(ap, list) or len(ap) != n:
        return ["edicao.json sem artefatos_partes com uma entrada por parte (%d), cada uma com url e slug do artefato da parte" % n]
    erros = []
    for i, x in enumerate(ap, 1):
        x = x if isinstance(x, dict) else {}
        if not str(x.get("url") or "").startswith("http") or not str(x.get("slug") or "").strip():
            erros.append("artefatos_partes: a parte %d está sem url (http) ou sem slug" % i)
    p1 = ap[0] if isinstance(ap[0], dict) else {}
    if cfg.get("artefato_url") != p1.get("url") or cfg.get("artefato_slug") != p1.get("slug"):
        erros.append("artefato_url e artefato_slug têm de ser os da parte 1 (a primeira entrada de artefatos_partes)")
    return erros


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opcoes = {a for a in sys.argv[1:] if a.startswith("--")}
    if len(args) != 1 or opcoes - {"--publicada", "--sem-doc"}:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    ed_dir = pathlib.Path(args[0])
    if not ed_dir.is_dir() or not PASTA_EDICAO.fullmatch(ed_dir.resolve().name):
        print("pasta de edição não encontrada ou fora do padrão AAAA-MM-DD ou AAAA-MM-DD-nome: %s" % ed_dir, file=sys.stderr)
        return 2
    pasta = ed_dir.resolve().name
    data = pasta[:10]
    total_erros = 0

    subs = sorted(p for p in ed_dir.iterdir() if p.is_dir() and re.match(r"\d{2}-", p.name))
    prontas = [p for p in subs if all((p / a).is_file() for a in ENTREGAS)]
    try:
        cfg = json.loads((ed_dir / "edicao.json").read_text(encoding="utf-8"))
        if not isinstance(cfg, dict):
            raise ValueError("edicao.json não é um objeto")
    except (ValueError, OSError):
        cfg = None
    tipo = cfg.get("tipo", "diaria") if cfg is not None else "diaria"

    print("== edição %s" % pasta + ("" if tipo == "diaria" or tipo not in TIPOS else " (%s)" % TIPOS[tipo]))
    if cfg is None:
        print("   ERRO : edicao.json ausente ou ilegível")
        total_erros += 1
    else:
        if cfg.get("data") != data:
            if pasta == data:
                print('   ERRO : edicao.json traz data "%s", diferente do nome da pasta' % cfg.get("data"))
            else:
                print('   ERRO : edicao.json traz data "%s", diferente da data do nome da pasta (%s)' % (cfg.get("data"), data))
            total_erros += 1
        if tipo not in TIPOS:
            print('   ERRO : edicao.json traz tipo desconhecido "%s" (use diaria, avulsa, especial ou universe-today; ausente quer dizer diária)' % tipo)
            total_erros += 1
        elif tipo == "diaria" and pasta != data:
            print("   ERRO : a pasta de uma edição diária se chama só AAAA-MM-DD (com nome, ela é matéria avulsa ou edição especial e precisa do campo tipo)")
            total_erros += 1
        elif tipo != "diaria" and pasta == data:
            print("   ERRO : a pasta de uma %s se chama AAAA-MM-DD-nome (AAAA-MM-DD sozinha é da edição diária)" % TIPOS[tipo])
            total_erros += 1
        if tipo == "diaria":
            if not str(cfg.get("pauta_url", "")).startswith("http"):
                print("   ERRO : edicao.json sem pauta_url")
                total_erros += 1
        elif tipo == "avulsa":
            if not str(cfg.get("fonte_editor", "")).strip():
                print("   ERRO : edicao.json sem fonte_editor (a frase que diz o que o editor enviou)")
                total_erros += 1
            url = str(cfg.get("fonte_editor_url") or "").strip()
            if url and not url.startswith("http"):
                print('   ERRO : fonte_editor_url "%s" não é um endereço http(s) (sem link, deixe "")' % url)
                total_erros += 1
            if len(subs) > 1:
                print("   AVISO: a matéria avulsa tem %d pastas de matéria (o normal é uma só, 01-<assunto>)" % len(subs))
        elif tipo == "especial":
            origem = cfg.get("origem")
            if not isinstance(origem, list) or not origem:
                print("   ERRO : edicao.json sem a lista origem (de onde veio cada matéria; tools/juntar.py a grava)")
                total_erros += 1
            else:
                nomes = {p.name for p in subs}
                for item in origem:
                    nome = item.get("pasta") if isinstance(item, dict) else None
                    if not nome or nome not in nomes:
                        print('   ERRO : origem cita a pasta "%s", que não existe nesta edição' % nome)
                        total_erros += 1
                    elif not str(item.get("de", "")).strip():
                        print('   AVISO: origem da pasta "%s" sem o campo de' % nome)
                listadas = {item.get("pasta") for item in origem if isinstance(item, dict)}
                for p in subs:
                    if p.name not in listadas:
                        print("   AVISO: a pasta %s não está na lista origem de edicao.json" % p.name)
        if tipo in ("diaria", "especial", "universe-today", "astronomy-daily"):
            sem_capa = [k for k in ("titulo_capa", "olho_capa") if not str(cfg.get(k, "")).strip()]
            if sem_capa and pasta != "2026-12-05":  # a de 5/12 é anterior aos campos; o texto dela está no montador
                print("   AVISO: edicao.json sem %s (a capa sai com texto genérico)" % ", ".join(sem_capa))
        faltam = [k for k in ("artefato_url", "artefato_slug", "doc_url") if not cfg.get(k)
                  and not (k == "doc_url" and "--sem-doc" in opcoes)]
        n_partes, erro_partes = numero_de_partes(cfg, len(prontas))
        if erro_partes:
            print("   ERRO : " + erro_partes)
            total_erros += 1
        elif n_partes and not isinstance(cfg.get("artefatos_partes"), list):
            faltam.append("artefatos_partes")
        if faltam and "--publicada" in opcoes:
            print("   ERRO : edicao.json sem %s" % ", ".join(faltam))
            total_erros += 1
        elif faltam:
            print("   info : ainda sem %s (preenchidos depois de publicar)" % ", ".join(faltam))
        if n_partes and "--publicada" in opcoes and isinstance(cfg.get("artefatos_partes"), list):
            for e in confere_partes(cfg, n_partes):
                print("   ERRO : " + e)
                total_erros += 1

    numeros = [p.name[:2] for p in subs]
    if len(set(numeros)) != len(numeros):
        print("   ERRO : duas pastas de matéria com o mesmo número")
        total_erros += 1
    for p in subs:
        extra = confere_origem(p) if tipo == "especial" else []
        if p not in prontas:
            print("== %s\n   info : ainda não tem todas as entregas; ficou fora da conferência" % p.name)
            for e in extra:
                print("   ERRO : " + e)
            total_erros += len(extra)
            continue
        erros, avisos, resumo = confere_materia(p)
        if tipo == "avulsa":
            try:
                origem_pauta = json.loads((p / "fonte.json").read_text(encoding="utf-8")).get("origem_pauta")
            except (ValueError, OSError, AttributeError):
                origem_pauta = None
            if origem_pauta != "editor":
                avisos.append('fonte.json sem "origem_pauta": "editor" (a pauta da matéria avulsa é a fonte enviada pelo editor)')
        if tipo == "universe-today":
            extra = extra + confere_universe_today(p)
        if tipo == "astronomy-daily":
            extra = extra + confere_universe_today(p, ("url_episodio", "titulo_episodio"))
        erros = erros + extra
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
