#!/usr/bin/env python3
"""exporta_site — prepara a versão pública do site da newsletter para a seção do spacetoday.com.br.

Uso:
  python3 tools/exporta_site.py --saida DIR [--raiz DIR] [--base URL]

  --saida DIR   pasta onde a exportação é gravada (fora do repositório). Tem de estar vazia, não existir
                ou conter uma exportação anterior: um manifesto.json no formato da exportação e só arquivos
                com o layout dela (index.html, edicoes/.../index.html, recursos/<hex>.<ext>). Nesse caso os
                arquivos que não fazem mais parte da exportação são apagados dela; qualquer outro arquivo
                na pasta faz a exportação parar sem apagar nada.
  --raiz DIR    raiz do repositório (padrão: a pasta acima de tools/); serve para testes
  --base URL    endereço público da seção, com barra final
                (padrão: https://spacetoday.com.br/newsletter-astrobiologia/)

Lê as páginas JÁ MONTADAS pelo tools/build_site.py (não monta nada e não grava no repositório):
  index.html                        capa do site (a da última edição)
  edicoes/<pasta>/index.html        capa de cada edição (pasta AAAA-MM-DD ou AAAA-MM-DD-nome, com edicao.json)
  edicoes/<pasta>/<slug>/index.html cada matéria
e grava na saída o mesmo layout, mais:
  recursos/<sha256[:20]>.<ext>      cada imagem ou fonte que estava embutida na página (data:...;base64),
                                    uma cópia por conteúdo (jpg, png, webp, gif, woff2)
  manifesto.json                    {"arquivos": {"<caminho>": {"tamanho": n, "sha256": "<hex>"}}}, só para o
                                    envio (não é publicado)
Ficam de fora o kit de divulgação (kit.html), a página única (edicao-completa*.html) e os arquivos de
trabalho (.md, .json).

Em cada página, nesta ordem:
  a) tira os botões e links relativos para o kit.html (o elemento <a> inteiro); link externo que termine
     em kit.html (press-kit.html, toolkit.html) fica, e a exportação falha se o número de links externos
     da página diminuir;
  b) troca cada data:...;base64 de src="..." e de url(...) no CSS pelo arquivo em recursos/, com o
     caminho relativo certo para a profundidade da página;
  c) links internos no formato de pasta: "X/index.html" vira "X/" e "../index.html" vira "../";
  d) acrescenta ao <head> o link canônico e as etiquetas Open Graph e do X (twitter:card), com
     endereços absolutos a partir de --base;
  e) acrescenta no topo do <body> uma faixa discreta com o link "← spacetoday.com.br", que some no
     modo embutido (quando o script da página põe a classe "embed" no <html>).

A saída é determinística: rodar duas vezes com as mesmas páginas e a mesma --base dá os mesmos bytes.
No fim, confere o que gravou e falha se algum href/src/url relativo não levar a um arquivo exportado
(ou a uma pasta com index.html), se sobrar data:...;base64 em src ou url(), link relativo para o
kit.html, "claude.ai" ou
caminho de máquina, se algum caminho não seguir a regra da seção ou se o manifesto não bater com os
arquivos. Imprime um resumo (páginas, recursos, MB, maior arquivo).

Códigos de saída: 0 certo; 1 a exportação ou a conferência falhou; 2 argumentos inválidos.

Só usa a biblioteca padrão do Python.
"""
import argparse
import base64
import binascii
import hashlib
import html
import json
import os
import posixpath
import re
import sys
import urllib.parse

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE_PADRAO = "https://spacetoday.com.br/newsletter-astrobiologia/"
FAIXA_URL = "https://spacetoday.com.br/"
# pasta de edição: AAAA-MM-DD (diária) ou AAAA-MM-DD-nome (avulsa ou especial), a mesma regra do montador
PASTA_RE = re.compile(r"^\d{4}-\d{2}-\d{2}(-[a-z0-9]+(-[a-z0-9]+)*)?$")
# caminho válido na seção (a mesma regra do plugin)
SEGMENTO_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
EXTENSOES = ("html", "css", "png", "jpg", "jpeg", "webp", "gif", "woff2")
MAX_SEGMENTOS = 6
LIMITE_ARQUIVO = 64 * 1024 * 1024
# tipo do conteúdo embutido -> extensão do arquivo em recursos/ e assinatura esperada no começo do arquivo
TIPOS = {
    "image/jpeg": ("jpg", (b"\xff\xd8\xff",)),
    "image/jpg": ("jpg", (b"\xff\xd8\xff",)),
    "image/png": ("png", (b"\x89PNG\r\n\x1a\n",)),
    "image/gif": ("gif", (b"GIF87a", b"GIF89a")),
    "image/webp": ("webp", (b"RIFF",)),
    "font/woff2": ("woff2", (b"wOF2",)),
    "application/font-woff2": ("woff2", (b"wOF2",)),
    "application/x-font-woff2": ("woff2", (b"wOF2",)),
}
IMAGENS = ("jpg", "png", "webp", "gif")

# só o link relativo do próprio kit ("kit.html", "<slug>/kit.html", "edicoes/<pasta>/<slug>/kit.html"):
# sem esquema e sem barra inicial; link externo como https://.../press-kit.html não casa
KIT_RE = re.compile(r"""<a\b[^>]*\bhref\s*=\s*(["'])(?:\.\./|[a-z0-9][a-z0-9._-]*/)*kit\.html(?:[?#][^"']*)?\1[^>]*>.*?</a\s*>""", re.S | re.I)
# qualquer href/src relativo cujo último segmento seja kit.html (o que não pode sobrar na exportação)
KIT_SOBRA_RE = re.compile(r"""\b(?:href|src)\s*=\s*(["'])(?![a-zA-Z][a-zA-Z0-9+.-]*:|/)(?:[^"'?#]*/)?kit\.html(?:[?#][^"']*)?\1""", re.I)
EXTERNO_RE = re.compile(r"""<a\b[^>]*\bhref\s*=\s*["']\s*https?://""", re.I)
# layout de uma exportação (o que limpar_sobras pode apagar numa pasta de saída reaproveitada)
LAYOUT_RE = re.compile(r"(?:index\.html|edicoes/[a-z0-9][a-z0-9._-]*/(?:[a-z0-9][a-z0-9._-]*/)?index\.html"
                       r"|recursos/[0-9a-f]{20}\.(?:jpg|png|webp|gif|woff2))(?:\.tmp-exporta)?")
SRC_DATA_RE = re.compile(r"""(\bsrc\s*=\s*)(["'])\s*data:([a-zA-Z0-9.+/-]+)((?:;[a-zA-Z0-9=._-]+)*);base64,([A-Za-z0-9+/=\s]*)\2""")
URL_DATA_RE = re.compile(r"""url\(\s*(["']?)\s*data:([a-zA-Z0-9.+/-]+)((?:;[a-zA-Z0-9=._-]+)*);base64,([A-Za-z0-9+/=\s]*)\1\s*\)""")
HREF_RE = re.compile(r"""(\bhref\s*=\s*)(["'])([^"']*)\2""")
REF_RE = re.compile(r"""\b(href|src)\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)
CSS_URL_RE = re.compile(r"""url\(\s*(?:"([^"]*)"|'([^']*)'|([^)"'\s]*))\s*\)""", re.I)
SCRIPT_RE = re.compile(r"<script\b[^>]*>.*?</script\s*>", re.S | re.I)
ESQUEMA_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
SOBRA_DATA_RE = re.compile(r"""(?:\bsrc\s*=\s*["']?\s*data:|url\(\s*["']?\s*data:|;base64,)""", re.I)
# a mesma regra do tools/qa/confere_edicao.py (fora de um endereço da web), mais caminhos do Windows
CAMINHO_MAQUINA_RE = re.compile(
    r"(?<![\w.])/(?:tmp|home|root|Users|var/folders|private/var|mnt|workspace)/[\w.-]|file://|scratchpad|\b[A-Za-z]:\\(?:Users|Documents)\\",
    re.I)
FAIXA_ID = "faixa-spacetoday"


class ErroExportacao(Exception):
    pass


# ---------------------------------------------------------------- utilidades
def ler_texto(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def sha256(dados):
    return hashlib.sha256(dados).hexdigest()


def caminho_valido(cam):
    """Diz se o caminho (relativo à seção) segue a regra do plugin."""
    if not cam or cam.startswith("/") or cam.endswith("/"):
        return False
    partes = cam.split("/")
    if len(partes) > MAX_SEGMENTOS or any(p in ("", ".", "..") or not SEGMENTO_RE.match(p) for p in partes):
        return False
    return "." in partes[-1] and partes[-1].rsplit(".", 1)[1] in EXTENSOES


def gravar(path, dados):
    """Grava só se mudou, de forma atômica (arquivo temporário e troca)."""
    if os.path.isfile(path) and os.path.getsize(path) == len(dados):
        with open(path, "rb") as fh:
            if fh.read() == dados:
                return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp-exporta"
    with open(tmp, "wb") as fh:
        fh.write(dados)
    os.replace(tmp, path)


def mb(n):
    return f"{n / 1e6:.1f} MB"


# ---------------------------------------------------------------- páginas de origem
def listar_paginas(raiz):
    """Devolve [(caminho na saída, arquivo de origem, tipo)] na ordem: capa, capas das edições, matérias."""
    paginas = []
    capa = os.path.join(raiz, "index.html")
    if not os.path.isfile(capa):
        raise ErroExportacao(f"a capa do site não foi montada: falta index.html na raiz ({raiz})")
    paginas.append(("index.html", capa, "capa"))
    base = os.path.join(raiz, "edicoes")
    if not os.path.isdir(base):
        raise ErroExportacao(f"pasta das edições não encontrada: {base}")
    materias = []
    for pasta in sorted(os.listdir(base)):
        dir_ed = os.path.join(base, pasta)
        if not (PASTA_RE.match(pasta) and os.path.isdir(dir_ed)):
            continue
        if not (os.path.isfile(os.path.join(dir_ed, "edicao.json")) and os.path.isfile(os.path.join(dir_ed, "index.html"))):
            print(f"aviso: edição {pasta} fora da exportação (falta edicao.json ou index.html)")
            continue
        paginas.append((f"edicoes/{pasta}/index.html", os.path.join(dir_ed, "index.html"), "edicao"))
        for slug in sorted(os.listdir(dir_ed)):
            arq = os.path.join(dir_ed, slug, "index.html")
            if os.path.isdir(os.path.join(dir_ed, slug)) and os.path.isfile(arq):
                if not SEGMENTO_RE.match(slug):
                    raise ErroExportacao(f"pasta de matéria com nome fora da regra da seção: edicoes/{pasta}/{slug}")
                materias.append((f"edicoes/{pasta}/{slug}/index.html", arq, "materia"))
    return paginas + materias


# ---------------------------------------------------------------- transformações
class Exportacao:
    def __init__(self, saida, base):
        self.saida = saida
        self.base = base
        self.arquivos = {}       # caminho -> (tamanho, sha256)
        self.recursos = {}       # caminho em recursos/ -> número de referências
        self.bytes_embutidos = 0  # bytes decodificados das referências embutidas (antes de juntar as cópias)

    def recurso(self, tipo, b64, origem):
        tipo = tipo.lower()
        if tipo not in TIPOS:
            raise ErroExportacao(f"{origem}: conteúdo embutido de tipo não previsto ({tipo})")
        ext, assinaturas = TIPOS[tipo]
        try:
            dados = base64.b64decode(re.sub(r"\s+", "", b64), validate=True)
        except (binascii.Error, ValueError) as e:
            raise ErroExportacao(f"{origem}: base64 inválido num conteúdo {tipo} ({e})")
        if not dados.startswith(assinaturas) or (ext == "webp" and dados[8:12] != b"WEBP"):
            raise ErroExportacao(f"{origem}: o conteúdo embutido declarado como {tipo} não tem a assinatura de {ext}")
        self.bytes_embutidos += len(dados)
        cam = f"recursos/{sha256(dados)[:20]}.{ext}"
        if cam not in self.recursos:
            self.recursos[cam] = 0
            self.gravar(cam, dados)
        self.recursos[cam] += 1
        return cam

    def gravar(self, cam, dados):
        if not caminho_valido(cam):
            raise ErroExportacao(f"caminho fora da regra da seção: {cam}")
        if len(dados) > LIMITE_ARQUIVO:
            raise ErroExportacao(f"{cam} tem {mb(len(dados))}, acima do limite de {mb(LIMITE_ARQUIVO)} por arquivo")
        gravar(os.path.join(self.saida, *cam.split("/")), dados)
        self.arquivos[cam] = (len(dados), sha256(dados))

    def pagina(self, cam, origem, tipo):
        s = ler_texto(origem)
        prof = cam.count("/")
        prefixo = "../" * prof
        dir_pag = posixpath.dirname(cam)

        externos_origem = len(EXTERNO_RE.findall(s))

        # a) botões e links para o kit de divulgação (só os relativos)
        s = KIT_RE.sub("", s)
        mk = KIT_SOBRA_RE.search(s)
        if mk:
            raise ErroExportacao(f"{cam}: sobrou link para o kit depois de tirar os links do kit ({mk.group(0)[:80]!r})")

        # b) conteúdo embutido -> recursos/
        s = SRC_DATA_RE.sub(lambda m: f'{m.group(1)}{m.group(2)}{prefixo}{self.recurso(m.group(3), m.group(5), cam)}{m.group(2)}', s)
        s = URL_DATA_RE.sub(lambda m: f"url({prefixo}{self.recurso(m.group(2), m.group(4), cam)})", s)

        # c) links internos no formato de pasta
        def bonito(m):
            v = m.group(3)
            if not v or ESQUEMA_RE.match(v) or v.startswith(("#", "?", "/")):
                return m.group(0)
            corte = len(v)
            for c in "?#":
                i = v.find(c)
                if i >= 0:
                    corte = min(corte, i)
            cam_link, resto = v[:corte], v[corte:]
            if cam_link == "index.html":
                cam_link = "./"
            elif cam_link.endswith("/index.html"):
                cam_link = cam_link[: -len("index.html")]
            else:
                return m.group(0)
            return f"{m.group(1)}{m.group(2)}{cam_link}{resto}{m.group(2)}"
        s = HREF_RE.sub(bonito, s)

        # d) canônico, Open Graph e cartão do X
        fim_head = s.find("</head>")
        if fim_head < 0 or s.count("</head>") != 1:
            raise ErroExportacao(f"{cam}: não achei um único </head>")
        head, corpo = s[:fim_head], s[fim_head:]
        head = re.sub(r"""<link\b[^>]*\brel\s*=\s*["']canonical["'][^>]*>\s*""", "", head, flags=re.I)
        head = re.sub(r"""<meta\b[^>]*\b(?:property\s*=\s*["']og:|name\s*=\s*["']twitter:)[^>]*>\s*""", "", head, flags=re.I)
        mt = re.search(r"<title>(.*?)</title>", head, re.S | re.I)
        if not mt:
            raise ErroExportacao(f"{cam}: página sem <title>")
        titulo = " ".join(html.unescape(mt.group(1)).split())
        md = re.search(r"""<meta\b[^>]*\bname\s*=\s*["']description["'][^>]*>""", head, re.I)
        descricao = ""
        if md:
            mc = re.search(r"""\bcontent\s*=\s*(?:"([^"]*)"|'([^']*)')""", md.group(0))
            if mc:
                descricao = " ".join(html.unescape(mc.group(1) if mc.group(1) is not None else mc.group(2)).split())
        url = self.base + (cam[: -len("index.html")])
        imagem = ""
        im = re.search(r"<main\b", corpo, re.I)
        if im:
            fim_main = corpo.find("</main>", im.start())
            trecho = corpo[im.start(): fim_main if fim_main > 0 else len(corpo)]
            for mi in re.finditer(r"""<img\b[^>]*?\bsrc\s*=\s*(["'])([^"']+)\1""", trecho, re.I):
                alvo = posixpath.normpath(posixpath.join(dir_pag, mi.group(2)))
                if alvo.startswith("recursos/") and alvo.rsplit(".", 1)[-1] in IMAGENS:
                    imagem = self.base + alvo
                    break
        e = lambda x: html.escape(x, quote=True)
        etiquetas = [
            f'<link rel="canonical" href="{e(url)}">',
            '<meta property="og:site_name" content="Space Today">',
            f'<meta property="og:type" content="{"article" if tipo == "materia" else "website"}">',
            f'<meta property="og:title" content="{e(titulo)}">',
        ]
        if descricao:
            etiquetas.append(f'<meta property="og:description" content="{e(descricao)}">')
        etiquetas.append(f'<meta property="og:url" content="{e(url)}">')
        if imagem:
            etiquetas.append(f'<meta property="og:image" content="{e(imagem)}">')
        etiquetas.append('<meta name="twitter:card" content="summary_large_image">')
        bloco = "\n".join(etiquetas) + "\n"
        # logo depois da descrição (ou do título), para ficar no começo do <head>
        ponto = md.end() if md else mt.end()
        resto = head[ponto:]
        if resto.startswith("\n"):
            ponto += 1
            resto = resto[1:]
        else:
            bloco = "\n" + bloco
        estilo = (f"<style>html.embed #{FAIXA_ID}{{display:none!important}}"
                  f"#{FAIXA_ID} a:hover,#{FAIXA_ID} a:focus-visible{{color:var(--ambar,#e2b25c)!important}}</style>\n")
        head = head[:ponto] + bloco + resto
        head = head + ("" if head.endswith("\n") else "\n") + estilo
        s = head + corpo

        # e) faixa para o spacetoday.com.br no topo do <body>
        bodies = list(re.finditer(r"<body\b[^>]*>", s, re.I))
        if len(bodies) != 1:
            raise ErroExportacao(f"{cam}: não achei um único <body>")
        faixa = (f'\n<div id="{FAIXA_ID}" style="margin:0;padding:7px clamp(16px,4vw,40px);'
                 'background:var(--fundo-2,#10151f);border-bottom:1px solid var(--fio,#242c3c);'
                 'font-family:var(--sans,system-ui,sans-serif);font-size:.74rem;line-height:1.5;letter-spacing:.06em">'
                 f'<a href="{FAIXA_URL}" style="color:var(--tinta-2,#adb1bc);text-decoration:none">'
                 '\u2190 spacetoday.com.br</a></div>')
        fim_body = bodies[0].end()
        s = s[:fim_body] + faixa + s[fim_body:]

        # nenhum link externo do texto pode sumir (a faixa acrescenta um)
        externos_saida = len(EXTERNO_RE.findall(s))
        if externos_saida != externos_origem + 1:
            raise ErroExportacao(f"{cam}: a página tinha {externos_origem} link(s) externo(s) e ficou com "
                                 f"{externos_saida - 1} (sem contar a faixa); algum link do texto foi cortado")

        self.gravar(cam, s.encode("utf-8"))


# ---------------------------------------------------------------- conferência
def conferir(saida, arquivos, base):
    """Confere a exportação gravada no disco. Devolve a lista de problemas (vazia se tudo certo)."""
    problemas = []

    def falha(msg):
        problemas.append(msg)

    # arquivos no disco x manifesto
    no_disco = set()
    for d, _, nomes in os.walk(saida):
        for n in nomes:
            rel = os.path.relpath(os.path.join(d, n), saida).replace(os.sep, "/")
            if rel != "manifesto.json":
                no_disco.add(rel)
    for rel in sorted(no_disco - set(arquivos)):
        falha(f"arquivo na saída que não está no manifesto: {rel}")
    for rel in sorted(set(arquivos) - no_disco):
        falha(f"arquivo do manifesto que não está na saída: {rel}")
    pastas_com_indice = set()
    for rel in arquivos:
        if rel == "index.html":
            pastas_com_indice.add("")
        elif rel.endswith("/index.html"):
            pastas_com_indice.add(rel[: -len("/index.html")])

    referenciados = set()
    for rel in sorted(arquivos):
        tamanho, hexa = arquivos[rel]
        if not caminho_valido(rel):
            falha(f"caminho fora da regra da seção: {rel}")
        nome = rel.rsplit("/", 1)[-1]
        if nome == "kit.html" or nome.startswith("edicao-completa"):
            falha(f"arquivo interno na exportação: {rel}")
        path = os.path.join(saida, *rel.split("/"))
        if not os.path.isfile(path):
            continue
        with open(path, "rb") as fh:
            dados = fh.read()
        if len(dados) != tamanho or sha256(dados) != hexa:
            falha(f"{rel}: tamanho ou sha256 diferente do manifesto")
        if len(dados) > LIMITE_ARQUIVO:
            falha(f"{rel}: {mb(len(dados))}, acima do limite por arquivo")
        if not rel.endswith((".html", ".css")):
            continue
        texto = dados.decode("utf-8")
        if KIT_SOBRA_RE.search(texto):
            falha(f"{rel}: sobrou link para o kit.html")
        if "claude.ai" in texto:
            falha(f"{rel}: aparece \"claude.ai\"")
        mm = CAMINHO_MAQUINA_RE.search(texto)
        if mm:
            falha(f"{rel}: caminho de máquina ({texto[mm.start():mm.start() + 40]!r})")
        md = SOBRA_DATA_RE.search(texto)
        if md:
            falha(f"{rel}: sobrou conteúdo embutido ({texto[md.start():md.start() + 40]!r})")
        if rel.endswith(".html"):
            url = base + rel[: -len("index.html")]
            if f'<link rel="canonical" href="{html.escape(url, quote=True)}">' not in texto:
                falha(f"{rel}: falta o link canônico {url}")
            for etiqueta in ("og:site_name", "og:type", "og:title", "og:url", "twitter:card"):
                if f'"{etiqueta}"' not in texto:
                    falha(f"{rel}: falta a etiqueta {etiqueta}")
            if texto.count(f'id="{FAIXA_ID}"') != 1 or f'href="{FAIXA_URL}"' not in texto:
                falha(f"{rel}: falta a faixa para o spacetoday.com.br")
        # referências relativas (atributos fora dos scripts e url() do CSS)
        sem_script = SCRIPT_RE.sub("", texto)
        refs = [m.group(2) if m.group(2) is not None else m.group(3) for m in REF_RE.finditer(sem_script)]
        refs += [next(g for g in m.groups() if g is not None) for m in CSS_URL_RE.finditer(sem_script)]
        dir_pag = posixpath.dirname(rel)
        for v in refs:
            v = v.strip()
            if not v or v.startswith("#") or v.startswith("//") or ESQUEMA_RE.match(v):
                continue
            if v.startswith("/"):
                falha(f"{rel}: link absoluto no servidor ({v}); a seção só usa caminhos relativos")
                continue
            cam = urllib.parse.unquote(re.split(r"[?#]", v, maxsplit=1)[0])
            alvo = posixpath.normpath(posixpath.join(dir_pag, cam)) if cam else dir_pag
            if alvo == ".":
                alvo = ""
            if alvo == ".." or alvo.startswith("../"):
                falha(f"{rel}: o link {v} sai da seção")
                continue
            if cam.endswith("/") or cam in ("", ".", "./") or alvo in pastas_com_indice:
                if alvo not in pastas_com_indice:
                    falha(f"{rel}: o link {v} leva a uma pasta sem index.html")
                else:
                    referenciados.add((alvo + "/index.html") if alvo else "index.html")
            elif alvo in arquivos:
                referenciados.add(alvo)
            else:
                falha(f"{rel}: o link {v} não leva a nenhum arquivo exportado")
    soltos = sorted(r for r in arquivos if r != "index.html" and r not in referenciados)
    return problemas, soltos


# ---------------------------------------------------------------- principal
def preparar_saida(saida, raiz):
    real_saida, real_raiz = os.path.realpath(saida), os.path.realpath(raiz)
    if real_saida == real_raiz or real_saida.startswith(real_raiz + os.sep) or real_raiz.startswith(real_saida + os.sep):
        raise ErroExportacao("a pasta de saída não pode ficar dentro do repositório (nem conter o repositório)")
    if os.path.exists(saida):
        if not os.path.isdir(saida):
            raise ErroExportacao(f"a saída existe e não é uma pasta: {saida}")
        if os.listdir(saida):
            anteriores = manifesto_anterior(saida)
            estranhos = []
            for d, _, nomes in os.walk(saida):
                for n in nomes:
                    rel = os.path.relpath(os.path.join(d, n), saida).replace(os.sep, "/")
                    if rel != "manifesto.json" and rel not in anteriores and not LAYOUT_RE.fullmatch(rel):
                        estranhos.append(rel)
            if estranhos:
                raise ErroExportacao(
                    f"a pasta de saída tem {len(estranhos)} arquivo(s) que não são de uma exportação (nada foi "
                    f"apagado; use uma pasta vazia ou nova): " + ", ".join(sorted(estranhos)[:5])
                    + (" …" if len(estranhos) > 5 else "") + f" em {saida}")
    os.makedirs(saida, exist_ok=True)


def manifesto_anterior(saida):
    """Caminhos do manifesto.json de uma exportação anterior; recusa a pasta se ele não tiver o formato exato."""
    recusa = ErroExportacao(f"a pasta de saída não está vazia e não é uma exportação anterior (falta um manifesto.json "
                            f"no formato da exportação): {saida}")
    try:
        with open(os.path.join(saida, "manifesto.json"), encoding="utf-8") as fh:
            dados = json.load(fh)
    except (OSError, ValueError):
        raise recusa
    if not isinstance(dados, dict) or set(dados) != {"arquivos"} or not isinstance(dados["arquivos"], dict):
        raise recusa
    for c, info in dados["arquivos"].items():
        if not caminho_valido(c) or not isinstance(info, dict) or set(info) != {"tamanho", "sha256"}:
            raise recusa
    return set(dados["arquivos"])


def limpar_sobras(saida, arquivos):
    """Apaga da saída o que não faz mais parte da exportação (de uma exportação anterior)."""
    apagados = 0
    for d, subs, nomes in os.walk(saida, topdown=False):
        for n in nomes:
            rel = os.path.relpath(os.path.join(d, n), saida).replace(os.sep, "/")
            if rel != "manifesto.json" and rel not in arquivos:
                os.remove(os.path.join(d, n))
                apagados += 1
        if d != saida and not os.listdir(d):
            os.rmdir(d)
    return apagados


def main():
    ap = argparse.ArgumentParser(description="Exporta a versão pública do site da newsletter (seção do spacetoday.com.br).")
    ap.add_argument("--raiz", default=os.path.dirname(AQUI), metavar="DIR")
    ap.add_argument("--saida", required=True, metavar="DIR")
    ap.add_argument("--base", default=BASE_PADRAO, metavar="URL")
    args = ap.parse_args()

    raiz = os.path.abspath(args.raiz)
    saida = os.path.abspath(args.saida)
    if not os.path.isdir(raiz):
        ap.error(f"--raiz não é uma pasta: {args.raiz}")
    base = args.base.strip()
    if not base.endswith("/"):
        base += "/"
    pb = urllib.parse.urlsplit(base)
    if pb.scheme not in ("http", "https") or not pb.netloc or pb.query or pb.fragment or re.search(r"""[\s"'<>\\]""", base):
        ap.error(f"--base tem de ser um endereço http(s) absoluto da seção, com barra final (recebido: {args.base!r})")

    try:
        preparar_saida(saida, raiz)
        paginas = listar_paginas(raiz)
        exp = Exportacao(saida, base)
        bytes_origem = 0
        for cam, origem, tipo in paginas:
            bytes_origem += os.path.getsize(origem)
            exp.pagina(cam, origem, tipo)
        apagados = limpar_sobras(saida, exp.arquivos)
        manifesto = {"arquivos": {c: {"tamanho": t, "sha256": h} for c, (t, h) in sorted(exp.arquivos.items())}}
        gravar(os.path.join(saida, "manifesto.json"),
               (json.dumps(manifesto, ensure_ascii=False, indent=1, sort_keys=True) + "\n").encode("utf-8"))
    except (ErroExportacao, OSError, UnicodeDecodeError) as e:
        print(f"ERRO: {e}", file=sys.stderr)
        return 1

    problemas, soltos = conferir(saida, exp.arquivos, base)

    n_cap = sum(1 for _, _, t in paginas if t != "materia")
    n_mat = len(paginas) - n_cap
    rec = [c for c in exp.arquivos if c.startswith("recursos/")]
    n_img = sum(1 for c in rec if c.rsplit(".", 1)[1] in IMAGENS)
    total = sum(t for t, _ in exp.arquivos.values())
    tot_html = sum(t for c, (t, _) in exp.arquivos.items() if c.endswith(".html"))
    tot_rec = total - tot_html
    maior = max(exp.arquivos.items(), key=lambda kv: (kv[1][0], kv[0]))
    maior_html = max(((c, t) for c, (t, _) in exp.arquivos.items() if c.endswith(".html")), key=lambda kv: (kv[1], kv[0]))
    refs = sum(exp.recursos.values())
    print(f"páginas: {len(paginas)} ({n_cap} capas, {n_mat} matérias), {mb(tot_html)} de HTML")
    print(f"recursos: {len(rec)} arquivos ({n_img} imagens, {len(rec) - n_img} fontes), {mb(tot_rec)}; "
          f"{refs} referências embutidas ({mb(exp.bytes_embutidos)} decodificados) viraram {len(rec)} arquivos")
    print(f"total: {len(exp.arquivos)} arquivos, {mb(total)} (páginas de origem: {mb(bytes_origem)}, "
          f"{100 * (1 - total / bytes_origem):.1f}% a menos)")
    print(f"maior arquivo: {maior[0]} ({mb(maior[1][0])}); maior página: {maior_html[0]} ({mb(maior_html[1])})")
    if apagados:
        print(f"{apagados} arquivo(s) de uma exportação anterior apagado(s) da saída")
    for r in soltos:
        print(f"aviso: {r} não é citado por nenhuma outra página exportada")
    print(f"base: {base}")
    print(f"saída: {saida} (manifesto.json com {len(exp.arquivos)} arquivos)")
    if problemas:
        for p in problemas[:60]:
            print(f"XX  {p}")
        if len(problemas) > 60:
            print(f"... e mais {len(problemas) - 60} problema(s)")
        print(f"conferência: {len(problemas)} problema(s)")
        return 1
    print("conferência: tudo certo")
    return 0


if __name__ == "__main__":
    sys.exit(main())
