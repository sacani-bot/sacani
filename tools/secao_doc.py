#!/usr/bin/env python3
"""secao_doc — gera o markdown do doc editável das postagens curtas de uma edição.

Uso:
  python3 tools/secao_doc.py edicoes/AAAA-MM-DD[-nome] [--saida PASTA] [--hoje AAAA-MM-DD]

A pasta da edição é AAAA-MM-DD na edição diária e AAAA-MM-DD-nome na matéria avulsa e na edição
especial (o tipo vem do campo "tipo" de edicao.json; ausente quer dizer diária).

Lê, de cada matéria da edição (subpastas NN-slug que tenham post-blog.md e kit.json), a postagem
curta e o bloco de SEO, e grava em PASTA:

  secaoNN.md      a seção da matéria NN: título SEO, linha fina, texto da postagem (o intertítulo
                  vira título de nível 3 e o "Saiba mais" vira link), tabela "Bloco de SEO" e
                  tabela "Briefing de imagens (16:9)"
  como-usar.md    a seção de abertura do doc ("Como usar")
  documento.md    o doc inteiro, na ordem: título, "Como usar" e as seções das matérias
  esqueleto.json  os argumentos para criar o doc com as ferramentas de docs: o campo "container"
                  (nome do doc e um bloco provisório por seção) e o campo "secoes", que diz qual
                  arquivo preenche cada bloco provisório

O título do doc e o "Como usar" seguem o tipo da edição:
  diária     "Postagens curtas para o blog — edição de D de mês de AAAA"
  avulsa     "Postagem curta para o blog — matéria avulsa de D de mês de AAAA: RÓTULO" (rotulo de
             edicao.json ou, sem ele, o título SEO da matéria), com o "Como usar" no singular
  especial   "Postagens curtas para o blog — edição especial de D de mês de AAAA: RÓTULO" (rotulo ou
             titulo_capa de edicao.json)

O "Como usar" aponta para o site da edição (artefato_url de edicao.json); na edição dividida em partes
(campo "partes", com uma entrada de artefatos_partes por parte, cada uma com url http(s)), cita cada parte,
com o link de cada uma e, quando "partes" é a lista do número de matérias de cada parte, as postagens que
estão nela (com a numeração das seções deste doc).

O doc é sempre uma cópia fiel do que está no repositório: nada é escrito à mão. Rode este programa
só depois de encerradas as conferências de post-blog.md e kit.json.

Opções:
  --saida PASTA       onde gravar; se faltar, é criada uma pasta temporária do sistema (o programa
                      nunca grava dentro da pasta da edição)
  --hoje AAAA-MM-DD   data que aparece na linha de data do doc (padrão: a data de hoje)

Códigos de saída: 0 certo; 2 argumentos inválidos (inclusive tipo desconhecido em edicao.json); 1 nenhuma
matéria com post-blog.md e kit.json.

Só usa a biblioteca padrão do Python.
"""
import argparse
import datetime
import json
import os
import re
import sys
import tempfile

PASTA_EDICAO = re.compile(r"^\d{4}-\d{2}-\d{2}(-[a-z0-9]+(-[a-z0-9]+)*)?$")
TIPOS = ("diaria", "avulsa", "especial", "universe-today", "astronomy-daily")
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto",
         "setembro", "outubro", "novembro", "dezembro"]


def extenso(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}"


def simples(texto):
    """Texto sem a marcação leve (*itálico*), para o título do doc."""
    return re.sub(r"\*([^*\n]+)\*", r"\1", str(texto or "")).strip()


def cel(texto):
    """Texto de uma célula de tabela: sem quebra de linha e sem barra vertical (que quebraria a tabela)."""
    return re.sub(r"\s*\n\s*", " ", str(texto)).replace("|", "/")


def blocos(texto):
    return [b.strip() for b in re.split(r"\n\s*\n", texto.strip()) if b.strip()]


def secao(pasta):
    """Markdown da seção de uma matéria e alguns dados dela (número, título SEO, se há artigo científico)."""
    num = os.path.basename(pasta.rstrip("/"))[:2]
    with open(os.path.join(pasta, "kit.json"), encoding="utf-8") as fh:
        kit = json.load(fh)
    seo = kit["seo"]
    with open(os.path.join(pasta, "post-blog.md"), encoding="utf-8") as fh:
        post = fh.read()
    out = [f"## {num} · {seo['titulo']}", "", f"*{seo['linha_fina']}*", ""]
    tem_linha_da_revista = False
    for b in blocos(post):
        if re.match(r"O estudo (?:foi|está|será) ", b):
            tem_linha_da_revista = True
        if b.startswith("## "):
            b = "### " + b[3:]
        m = re.match(r"^Saiba mais:\s*(\S+)$", b)
        if m:
            b = f"Saiba mais: [{m.group(1)}]({m.group(1)})"
        out += [b, ""]
    out += ["**Bloco de SEO**", "", "| Campo | Texto |", "| --- | --- |",
            f"| Título SEO | {cel(seo['titulo'])} ({len(seo['titulo'])} caracteres) |"]
    for i, alt in enumerate(seo.get("alternativos", []), 1):
        out.append(f"| Título alternativo {i} | {cel(alt)} |")
    out += [f"| Meta-descrição | {cel(seo['meta_descricao'])} ({len(seo['meta_descricao'])} caracteres) |",
            f"| Slug | {cel(seo['slug'])} |",
            f"| Palavra-chave principal | {cel(seo['palavra_chave'])} |",
            f"| Palavras-chave secundárias | {cel(', '.join(seo['secundarias']))} |",
            f"| Contagem | {seo.get('contagem_palavras')} palavras em {seo.get('contagem_paragrafos')} parágrafos |",
            "", "**Briefing de imagens (16:9)**", "", "| Imagem | Onde entra | Cena |", "| --- | --- | --- |"]
    for b in kit["briefing_imagens"]:
        out.append(f"| {b['n']} · {cel(b['posicao'])} | {cel(b['paragrafo'])} | {cel(b['cena'])} |")
    return {"num": num, "titulo": seo["titulo"], "com_artigo": tem_linha_da_revista, "markdown": "\n".join(out)}


def lista_pt(itens):
    if len(itens) <= 1:
        return "".join(itens)
    return ", ".join(itens[:-1]) + " e " + itens[-1]


PARTES = {2: "duas", 3: "três", 4: "quatro", 5: "cinco", 6: "seis"}


def quais_postagens(nums):
    """'a postagem 07', 'as postagens 09 e 10', 'as postagens 02 a 06' ou, com buraco na numeração, 'as postagens 02, 03 e 05'."""
    if len(nums) == 1:
        return f"a postagem {nums[0]}"
    if len(nums) > 2 and all(int(b) == int(a) + 1 for a, b in zip(nums, nums[1:])):
        return f"as postagens {nums[0]} a {nums[-1]}"
    return "as postagens " + lista_pt(nums)


def como_usar(secoes, artefato_url, tipo="diaria", artefatos_partes=None, partes=None):
    site = f"[site da edição]({artefato_url})" if artefato_url else "site da edição"
    # edição dividida em partes (artefatos_partes de edicao.json, um artefato por parte): o site cita cada parte e,
    # quando partes é a lista dos tamanhos (a divisão explícita), as postagens que estão em cada uma
    urls = [str(x.get("url") or "").strip() if isinstance(x, dict) else "" for x in artefatos_partes or []]
    # como no montador, quem diz se a edição está dividida é "partes"; artefatos_partes sem ele ou com outro número
    # de entradas (sobra de uma divisão anterior) é ignorado, e o "Como usar" cita só artefato_url
    n = partes if type(partes) is int and partes >= 2 else len(partes) if (
        isinstance(partes, list) and len(partes) >= 2 and all(type(x) is int and x >= 1 for x in partes)) else 0
    if n and len(urls) == n and all(u.startswith(("https://", "http://")) for u in urls):
        itens = [f"[parte {i}]({u})" for i, u in enumerate(urls, 1)]
        if (isinstance(partes, list) and len(partes) == len(urls) and all(type(x) is int and x >= 1 for x in partes)
                and sum(partes) == len(secoes)):
            inicio = [sum(partes[:i]) for i in range(len(partes))]
            itens = [f"{x}, com {quais_postagens([s['num'] for s in secoes[a:a + t]])}" for x, a, t in zip(itens, inicio, partes)]
            lista = (", e " if len(itens) == 2 else "; e ").join(["; ".join(itens[:-1]), itens[-1]])
        else:
            lista = lista_pt(itens)
        site = f"site da edição, publicado em {PARTES.get(len(urls), str(len(urls)))} partes ({lista})"
    if tipo == "avulsa":
        # matéria avulsa: uma postagem só, tudo no singular
        fim = f"O texto integral da matéria, com as figuras originais, está na newsletter do {site}."
        if any(not s["com_artigo"] for s in secoes):
            fim += (" A postagem parte de um texto sem artigo científico (comunicado, notícia institucional ou relato de campo): "
                    "por isso não traz “segundo um novo estudo” nem a linha da revista, e as citações vêm do próprio texto de origem.")
        return "\n".join([
            "## Como usar", "",
            "Esta seção traz a postagem de notícia de 700 a 850 palavras, escrita a partir da newsletter e conferida contra a fonte original. "
            "Ela segue o formato Universe Today / Space.com: lide de uma frase, um único intertítulo, citações tiradas da própria fonte e fecho com a revista e o link.",
            "",
            "- O intertítulo aparece aqui como título de nível 3; no blog, ele é o único H2 da postagem.",
            "- As marcas [IMAGEM 1], [IMAGEM 2] e [IMAGEM 3] indicam onde entram as três imagens do briefing.",
            "- Abaixo do texto ficam o bloco de SEO e o briefing das três imagens em 16:9.",
            "- As etapas 2 e 3 (distribuir as imagens e gerar o HTML do blog) ficam para quando as imagens chegarem.",
            "", fim])
    origem = "newsletter correspondente" if tipo in ("especial", "universe-today", "astronomy-daily") else "newsletter do dia"
    fim = f"O texto integral de cada matéria, com as figuras originais, está na newsletter correspondente do {site}."
    sem = [s["num"] for s in secoes if not s["com_artigo"]]
    if len(sem) == 1:
        fim += (f" A postagem {sem[0]} parte de um texto sem artigo científico (comunicado, notícia institucional ou relato de campo): "
                "por isso não traz “segundo um novo estudo” nem a linha da revista, e as citações vêm do próprio texto de origem.")
    elif sem:
        fim += (f" As postagens {lista_pt(sem)} partem de textos sem artigo científico (comunicado, notícia institucional ou relato de campo): "
                "por isso não trazem “segundo um novo estudo” nem a linha da revista, e as citações vêm do próprio texto de origem.")
    return "\n".join([
        "## Como usar", "",
        f"Cada seção traz uma postagem de notícia de 700 a 850 palavras, escrita a partir da {origem} e conferida contra a fonte original. "
        "Todas seguem o formato Universe Today / Space.com: lide de uma frase, um único intertítulo, citações tiradas da própria fonte e fecho com a revista e o link.",
        "",
        "- O intertítulo aparece aqui como título de nível 3; no blog, ele é o único H2 da postagem.",
        "- As marcas [IMAGEM 1], [IMAGEM 2] e [IMAGEM 3] indicam onde entram as três imagens do briefing.",
        "- Abaixo de cada texto ficam o bloco de SEO e o briefing das três imagens em 16:9.",
        ("- As etapas 2 e 3 já estão feitas: a postagem ilustrada de cada matéria, com imagens da própria reportagem, está em blog/postagem.html, na pasta da matéria no repositório."
         if tipo in ("universe-today", "astronomy-daily") else
         "- As etapas 2 e 3 (distribuir as imagens e gerar o HTML do blog) ficam para quando as imagens chegarem."),
        "", fim])


def main():
    ap = argparse.ArgumentParser(description="Gera o markdown do doc das postagens curtas de uma edição.")
    ap.add_argument("edicao", metavar="edicoes/AAAA-MM-DD[-nome]", help="pasta da edição")
    ap.add_argument("--saida", metavar="PASTA", default="")
    ap.add_argument("--hoje", metavar="AAAA-MM-DD", default="")
    args = ap.parse_args()

    pasta_ed = os.path.abspath(args.edicao)
    nome_pasta = os.path.basename(pasta_ed.rstrip("/"))
    data = nome_pasta[:10]
    if not os.path.isdir(pasta_ed):
        ap.error(f"pasta da edição não encontrada: {args.edicao}")
    if not PASTA_EDICAO.fullmatch(nome_pasta):
        ap.error("a pasta da edição deve se chamar AAAA-MM-DD (diária) ou AAAA-MM-DD-nome (matéria avulsa ou edição especial)")
    try:
        data_ext = extenso(data)
        hoje = datetime.date.fromisoformat(args.hoje).isoformat() if args.hoje else datetime.date.today().isoformat()
    except ValueError as e:
        ap.error(f"data inválida: {e}")

    secoes = []
    for nome in sorted(os.listdir(pasta_ed)):
        sub = os.path.join(pasta_ed, nome)
        if not (os.path.isdir(sub) and re.match(r"\d{2}-", nome)):
            continue
        faltam = [a for a in ("post-blog.md", "kit.json") if not os.path.isfile(os.path.join(sub, a))]
        if faltam:
            print(f"AVISO: {nome} ficou fora do doc (falta {' e '.join(faltam)})", file=sys.stderr)
            continue
        secoes.append(secao(sub))
    if not secoes:
        print(f"nenhuma matéria com post-blog.md e kit.json em {args.edicao}", file=sys.stderr)
        return 1

    cfg = {}
    arq_cfg = os.path.join(pasta_ed, "edicao.json")
    if os.path.isfile(arq_cfg):
        with open(arq_cfg, encoding="utf-8") as fh:
            cfg = json.load(fh)
    tipo = cfg.get("tipo", "diaria")
    if tipo not in TIPOS:
        ap.error(f"edicao.json traz tipo desconhecido: {tipo!r} (use diaria, avulsa, especial ou universe-today)")
    if tipo == "avulsa" and len(secoes) > 1:
        print(f"AVISO: a matéria avulsa tem {len(secoes)} matérias com postagem; o título e o \"Como usar\" do doc estão no singular",
              file=sys.stderr)

    if args.saida:
        saida = os.path.abspath(args.saida)
        if saida == pasta_ed or saida.startswith(pasta_ed + os.sep):
            ap.error("--saida não pode ficar dentro da pasta da edição (o repositório só guarda as entregas)")
        os.makedirs(saida, exist_ok=True)
    else:
        saida = tempfile.mkdtemp(prefix=f"space-today-doc-{nome_pasta}-")

    def grava(nome, texto):
        with open(os.path.join(saida, nome), "w", encoding="utf-8") as fh:
            fh.write(texto)

    if tipo == "avulsa":
        rotulo = simples(cfg.get("rotulo")) or simples(secoes[0]["titulo"])
        titulo = f"Postagem curta para o blog — matéria avulsa de {data_ext}: {rotulo}"
        descricao = f"da postagem curta da matéria avulsa de {data_ext}"
    elif tipo == "especial":
        rotulo = simples(cfg.get("rotulo")) or simples(cfg.get("titulo_capa"))
        titulo = f"Postagens curtas para o blog — edição especial de {data_ext}" + (f": {rotulo}" if rotulo else "")
        descricao = f"das postagens curtas da edição especial de {data_ext}"
    elif tipo in ("universe-today", "astronomy-daily"):
        rotulo, nome_ed = simples(cfg.get("rotulo")), {"universe-today": "Universe Today", "astronomy-daily": "Astronomy Daily"}[tipo]
        titulo = f"Postagens curtas para o blog — edição {nome_ed} de {data_ext}" + (f": {rotulo}" if rotulo else "")
        descricao = f"das postagens curtas da edição {nome_ed} de {data_ext}"
    else:
        titulo = f"Postagens curtas para o blog — edição de {data_ext}"
        descricao = f"das postagens curtas da edição de {data_ext}"
    uso = como_usar(secoes, cfg.get("artefato_url", ""), tipo, cfg.get("artefatos_partes"), cfg.get("partes"))
    grava("como-usar.md", uso)
    for s in secoes:
        grava(f"secao{s['num']}.md", s["markdown"])
    grava("documento.md", "\n\n".join([f"# {titulo}", uso] + [s["markdown"] for s in secoes]) + "\n")

    # esqueleto para criar o doc: um bloco provisório por seção, preenchido depois com o arquivo indicado
    blocos_doc = {
        "asof": {"type": "date", "value": hoje},
        "me": {"type": "mention", "user": "me"},
        "s0": {"type": "pending", "intent": f"Como usar: o que há {'na postagem' if tipo == 'avulsa' else 'em cada postagem'} "
                                            "(texto de 700 a 850 palavras, bloco de SEO, briefing de três imagens) "
                                            "e o que falta (etapas 2 e 3, quando as imagens chegarem)"},
    }
    arquivos = {"s0": "como-usar.md"}
    for i, s in enumerate(secoes, 1):
        blocos_doc[f"s{i}"] = {"type": "pending", "intent": f"Postagem {s['num']} — {s['titulo']}"}
        arquivos[f"s{i}"] = f"secao{s['num']}.md"
    corpo = [f"# {titulo}", "<?claude block asof?> · <?claude block me?>"] + [f"<?claude block {k}?>" for k in arquivos]
    esqueleto = {
        "nome": titulo,
        "container": {"kind": "project", "create": {"name": titulo, "doc": {"blocks": blocos_doc, "markdown": "\n\n".join(corpo)}}},
        "batch": [],
        "secoes": arquivos,
    }
    grava("esqueleto.json", json.dumps(esqueleto, ensure_ascii=False, indent=2) + "\n")

    print(f"doc {descricao}: {len(secoes)} {'seção' if len(secoes) == 1 else 'seções'}")
    print(f"título do doc: {titulo}")
    print(f"pasta de saída: {saida}")
    for nome in ["esqueleto.json", "como-usar.md"] + [f"secao{s['num']}.md" for s in secoes] + ["documento.md"]:
        print(f"  {nome}  ({os.path.getsize(os.path.join(saida, nome))} bytes)")
    sem = [s["num"] for s in secoes if not s["com_artigo"]]
    if sem:
        print(f"matérias sem artigo científico (sem linha da revista): {', '.join(sem)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
