#!/usr/bin/env python3
"""Lê os totais do Space Today Coletor e prepara os documentos do painel.

    python3 sincroniza.py --site https://spacetoday.com.br [--saida DIR] [--versoes ARQ] [--intervalo 60]

Só biblioteca padrão. A chave é posta no cabeçalho pelo proxy da nuvem: este script não a
conhece. SPACETODAY_TOKEN_TESTE existe só para teste e nunca é impressa nem gravada.
"""

import argparse
import datetime
import hashlib
import http.client
import json
import math
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

PERIODOS = ("hoje", "7d", "28d", "90d", "12m")
DOCUMENTOS = ("estado",) + PERIODOS
TIPOS = ("assinatura", "afiliado", "patrocinador", "newsletter")
MODOS = ("clique", "pagina", "atributo")
CANAIS = ("direto", "busca", "youtube", "redes", "ia", "newsletter", "indicacao", "campanha", "retomada")
DESCARTES = ("robo", "limite", "assinatura", "origem", "admin", "teto", "invalido")

MAX_RESPOSTA = 256 * 1024
MAX_DOCUMENTO = 64 * 1024
MAX_TOTAL = 200 * 1024
TEMPO_LIMITE = 60
ESPERA = 5

CODIGOS = {
    "chave_recusada": (3, "O site recusou a chave de leitura."),
    "barrado": (4, "A proteção do site recusou a leitura."),
    "plugin_ausente": (5, "O plugin de coleta não respondeu: confira se está ativo."),
    "rede": (6, "Não foi possível falar com o site."),
    "resposta_invalida": (7, "O site respondeu num formato inesperado."),
    "redirecionado": (8, "O site redirecionou a leitura para outro endereço."),
    "grande_demais": (9, "Os números vieram grandes demais para gravar."),
    "host_nao_liberado": (10, "A rede do Claude ainda não libera o endereço do site."),
}


class Falha(Exception):
    """Falha prevista. O detalhe é sempre texto nosso, nunca conteúdo recebido."""

    def __init__(self, codigo, detalhe=""):
        super().__init__(codigo)
        self.codigo = codigo
        self.saida, base = CODIGOS[codigo]
        self.mensagem = f"{base} {detalhe}".strip()


# ---------- Leitura ----------


class SemRedirecionar(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *_args, **_kw):
        return None


def abridor(site):
    partes = [SemRedirecionar(), urllib.request.HTTPSHandler(context=ssl.create_default_context())]
    if site.startswith("http://"):
        partes.append(urllib.request.ProxyHandler({}))
    return urllib.request.build_opener(*partes)


def ler_corpo(resposta):
    """Lê aos pedaços, com teto de tamanho e de tempo total."""
    fim = time.monotonic() + TEMPO_LIMITE
    corpo = b""
    while len(corpo) <= MAX_RESPOSTA:
        pedaco = resposta.read1(65536)
        if not pedaco:
            return corpo
        corpo += pedaco
        if time.monotonic() > fim:
            raise TimeoutError
    raise Falha("grande_demais")


def pedir(abre, url, chave):
    cabecalhos = {"User-Agent": "SpaceTodaySincroniza/1.0", "Accept": "application/json"}
    if chave:
        cabecalhos["X-Spacetoday-Token"] = chave
    try:
        with abre.open(urllib.request.Request(url, headers=cabecalhos), timeout=TEMPO_LIMITE) as r:
            return r.status, r.headers, ler_corpo(r)
    except urllib.error.HTTPError as e:
        with e:
            return e.code, e.headers, ler_corpo(e)


def buscar(abre, url, chave):
    """Um GET, com uma única nova tentativa em falha passageira."""
    for ultima in (False, True):
        try:
            resposta = pedir(abre, url, chave)
            if resposta[0] not in (429, 502, 503, 504) or ultima:
                return interpretar(*resposta)
        except (OSError, http.client.HTTPException) as e:
            if "Tunnel connection failed: 4" in str(e):
                raise Falha("host_nao_liberado") from None
            if ultima:
                raise Falha("rede") from None
        time.sleep(ESPERA)
    raise AssertionError


def interpretar(status, cab, corpo):
    do_plugin = cab.get("X-Spacetoday-Coletor") == "1"
    inicio = corpo[:512].lstrip().lower()
    html = inicio.startswith(b"<") or "text/html" in cab.get("Content-Type", "").lower()

    if 300 <= status < 400:
        try:
            host = urllib.parse.urlsplit(cab.get("Location", "")).hostname or ""
        except ValueError:
            host = ""
        host = host if re.fullmatch(r"[a-z0-9.\-]{1,253}", host) else ""
        raise Falha("redirecionado", f"Destino: {host}. Corrija o --site." if host else "Confira o --site.")
    if do_plugin and status != 200:
        if status == 401:
            raise Falha("chave_recusada")
        if status == 403:
            raise Falha("resposta_invalida", "O plugin não reconheceu a conexão como HTTPS.")
        raise Falha("rede" if status >= 500 else "resposta_invalida", f"Resposta {status} do plugin.")
    if not do_plugin and status == 403 and b"no rule allows host" in corpo[:2048]:
        raise Falha("host_nao_liberado")
    if cab.get("cf-mitigated") or status in (401, 403, 406, 429, 503):
        raise Falha("barrado")
    if status >= 500:
        raise Falha("rede", f"Resposta {status}.")
    if status == 404 and b'"rest_no_route"' in corpo:
        raise Falha("plugin_ausente")
    if html:
        raise Falha("barrado", "Veio uma página no lugar dos dados.")
    if status != 200:
        raise Falha("resposta_invalida", f"Resposta {status}.")

    def recusar(_):
        raise ValueError

    try:
        dado = json.loads(corpo.decode("utf-8-sig"), parse_constant=recusar)
    except (ValueError, RecursionError):
        raise Falha("resposta_invalida", "O JSON não pôde ser lido.") from None
    return dado


# ---------- Validação: lista fechada. Cada função devolve o valor limpo ou recusa ----------


class Recusa(Exception):
    pass


EMAIL = re.compile(r"[\w.%+\-]@[\w\-]+(\.[\w\-]+)*\.[^\W\d_]{2,}")
CONTROLES = re.compile("[\x00-\x1f\x7f-\x9f\u200b\u202a-\u202e\u2066-\u2069\ufeff\ud800-\udfff]+")


def texto(maximo=200):
    def f(v):
        if not isinstance(v, str):
            raise Recusa
        v = CONTROLES.sub(" ", v[:4096]).strip()
        if EMAIL.search(v) or EMAIL.search(urllib.parse.unquote(v)):
            return "(oculto)"
        return v[:maximo]
    return f


def numero(v):
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or not 0 <= v <= 1e15:
        raise Recusa
    return v


def inteiro(v):
    if numero(v) != int(v):
        raise Recusa
    return int(v)


def fracao(v):
    if numero(v) > 1:
        raise Recusa
    return v


def logico(v):
    if not isinstance(v, bool):
        raise Recusa
    return v


def um_de(*opcoes):
    def f(v):
        if not isinstance(v, str) or v not in opcoes:
            raise Recusa
        return v
    return f


def data(v):
    if not isinstance(v, str) or not re.fullmatch(r"\d{4}-\d\d-\d\d", v, re.A):
        raise Recusa
    try:
        datetime.date.fromisoformat(v)
    except ValueError:
        raise Recusa from None
    return v


def instante(v):
    if not isinstance(v, str) or not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[+\-]\d\d:\d\d", v, re.A):
        raise Recusa
    try:
        datetime.datetime.fromisoformat(v)
    except ValueError:
        raise Recusa from None
    return v


def hora(v):
    if not isinstance(v, str) or not re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", v, re.A):
        raise Recusa
    return v


def nulo(regra):
    return lambda v: None if v is None else regra(v)


def lista(regra, maximo):
    def f(v):
        if not isinstance(v, list):
            raise Recusa
        return [regra(x) for x in v[:maximo]]
    return f


def objeto(**campos):
    """Campo desconhecido some; campo ausente ou de tipo errado recusa."""
    def f(v):
        if not isinstance(v, dict):
            raise Recusa
        limpo = {}
        for nome, regra in campos.items():
            if nome not in v:
                raise Recusa(nome)
            try:
                limpo[nome] = regra(v[nome])
            except Recusa as e:
                raise Recusa(".".join([nome] + [str(a) for a in e.args])) from None
        return limpo
    return f


def serie(v):
    v = objeto(
        unidade=um_de("hora", "dia", "semana"), rotulos=lista(texto(10), 100), vistas=lista(nulo(inteiro), 100),
        visitantes=lista(nulo(numero), 100), sessoes=lista(nulo(inteiro), 100),
        conversoes=nulo(lista(nulo(inteiro), 100)), vistas_ant=nulo(lista(nulo(inteiro), 100)),
    )(v)
    if len({len(x) for x in v.values() if isinstance(x, list)}) != 1:
        raise Recusa("tamanhos")
    return v


def calor(v):
    v = lista(lista(nulo(numero), 25), 8)(v)
    if len(v) != 7 or any(len(x) != 24 for x in v):
        raise Recusa
    return v


CONVERSOES = objeto(**{t: inteiro for t in TIPOS})
CAMINHO, TITULO, NOME = texto(160), nulo(texto(120)), texto()

TOTAIS = objeto(
    vistas=inteiro, visitantes_media=nulo(numero), visitantes_soma=inteiro, sessoes=inteiro,
    vistas_por_sessao=nulo(numero), rejeicao=nulo(fracao), rejeicao_base=inteiro, tempo_s=nulo(numero),
    tempo_cobertura=nulo(fracao), rolagem=nulo(fracao), leu_fim=nulo(fracao), conversoes=CONVERSOES,
    sessoes_conv=inteiro, taxa_sessao=nulo(fracao),
)
NOMEADO = objeto(nome=NOME, vistas=inteiro, vistas_ant=nulo(inteiro), tempo_s=nulo(numero))
REGRA = {"id": inteiro, "nome": NOME, "tipo": um_de(*TIPOS), "modo": um_de(*MODOS)}

RESUMO = objeto(
    esquema=inteiro, periodo=um_de(*PERIODOS), inicio=data, fim=data,
    anterior=nulo(objeto(inicio=data, fim=data, ate=nulo(hora))),
    gerado_em=instante, dados_ate=nulo(instante), dias=inteiro, dias_com_dado=inteiro, totais=nulo(TOTAIS), totais_ant=nulo(TOTAIS),
    serie=serie, calor=nulo(calor),
    paginas=lista(objeto(
        caminho=CAMINHO, titulo=TITULO, publicado=nulo(data), vistas=inteiro, vistas_ant=nulo(inteiro),
        entradas=inteiro, rejeicao=nulo(fracao), tempo_s=nulo(numero), rolagem=nulo(fracao),
        leu_fim=nulo(fracao), conversoes=CONVERSOES), 40),
    categorias=lista(NOMEADO, 20), autores=lista(NOMEADO, 10),
    canais=lista(objeto(
        canal=um_de(*CANAIS), vistas=inteiro, vistas_ant=nulo(inteiro), sessoes=inteiro, rejeicao=nulo(fracao),
        tempo_s=nulo(numero), sessoes_conv=inteiro, conversoes=CONVERSOES), 9),
    origens=lista(objeto(
        nome=NOME, canal=nulo(um_de(*CANAIS)), vistas=inteiro, vistas_ant=nulo(inteiro), sessoes=inteiro,
        conversoes=CONVERSOES), 30),
    utm=lista(objeto(
        fonte=NOME, meio=NOME, campanha=NOME, vistas=inteiro, vistas_ant=nulo(inteiro), sessoes=inteiro,
        conversoes=CONVERSOES), 20),
    dispositivos=lista(objeto(
        nome=NOME, vistas=inteiro, sessoes=inteiro, rejeicao=nulo(fracao), tempo_s=nulo(numero)), 3),
    navegadores=lista(objeto(nome=NOME, vistas=inteiro, sessoes=inteiro), 8),
    paises=lista(objeto(codigo=texto(6), vistas=inteiro, sessoes=inteiro), 20),
    buscas=lista(objeto(termo=NOME, n=inteiro, sem_resultado=inteiro), 20),
    nao_encontradas=lista(objeto(caminho=CAMINHO, n=inteiro), 20),
    saidas=lista(objeto(destino=NOME, n=inteiro), 20),
    regras=lista(objeto(**REGRA, n=inteiro, sessoes=inteiro), 24),
    oportunidades=objeto(
        sem_conversao=lista(objeto(caminho=CAMINHO, titulo=TITULO, vistas=inteiro, conversoes_total=inteiro), 15),
        acervo_em_alta=lista(objeto(
            caminho=CAMINHO, titulo=TITULO, publicado=nulo(data), vistas=inteiro, vistas_ant=nulo(inteiro)), 15)),
)

ESTADO = objeto(
    esquema=inteiro,
    site=objeto(nome=NOME, url=NOME, fuso=texto(64)),
    coletor=objeto(
        versao=texto(20), inicio_coleta=nulo(data), ultima_coleta=nulo(instante), ultima_agregacao=nulo(instante),
        fechado_ate=nulo(data), dias_pendentes=inteiro, cobertura_tempo=nulo(fracao),
        descartes_7d=objeto(**{d: inteiro for d in DESCARTES}),
        cdn=um_de("cloudflare", "outra", "nenhuma"), ip_real=logico, pais=logico,
        cron=um_de("ok", "atrasado", "desligado")),
    regras=lista(objeto(**REGRA), 24),
)


def validar(nome, dado, site):
    try:
        limpo = (ESTADO if nome == "estado" else RESUMO)(dado)
        if limpo["esquema"] != 1:
            raise Recusa("esquema")
        if nome != "estado" and limpo["periodo"] != nome:
            raise Recusa("periodo")
        if nome == "estado" and not mesmo_site(limpo["site"]["url"], site):
            raise Recusa("site.url")
    except Recusa as e:
        # Só nomes de campo do contrato entram na mensagem, nunca o valor recebido.
        raise Falha("resposta_invalida", f"Problema em {nome}: {'.'.join(map(str, e.args)) or 'formato'}.") from None
    return limpo


def mesmo_site(url, site):
    def chave(u):
        return re.sub(r"^www\.", "", urllib.parse.urlsplit(u).hostname or "")
    try:
        return url.startswith(("https://", site.split("//")[0] + "//")) and chave(url) == chave(site)
    except ValueError:
        return False


# ---------- Gravação ----------


def compacto(documento):
    return json.dumps(documento, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")


def cabe(documentos):
    tamanhos = [len(compacto(d)) for d in documentos.values()]
    return max(tamanhos) <= MAX_DOCUMENTO and sum(tamanhos) <= MAX_TOTAL


# Do que menos falta ao que mais falta. Períodos longos cedem primeiro.
CORTES = (
    [(campo, 10) for campo in ("saidas", "nao_encontradas", "utm", "origens")] + [("paginas", 25)]
    + [("oportunidades", 8), ("buscas", 10), ("categorias", 10), ("paginas", 15)]
    + [(campo, 5) for campo in ("saidas", "nao_encontradas", "utm", "buscas", "oportunidades", "origens")]
    + [("paginas", 10), ("autores", 5), ("categorias", 5), ("paises", 10)]
)


def encaixar(documentos):
    """Se passar do tamanho, encurta as listas aos poucos, até caber. Só falha se nem o mínimo couber."""
    for campo, maximo in CORTES:
        for nome in reversed(PERIODOS):
            if cabe(documentos):
                return
            documento = documentos[nome]
            if campo == "oportunidades":
                documento[campo] = {k: v[:maximo] for k, v in documento[campo].items()}
            else:
                documento[campo] = documento[campo][:maximo]
    if not cabe(documentos):
        raise Falha("grande_demais")


def ler_versoes(conteudo):
    """Acha objetos com id e version em JSON único ou em linhas soltas, com texto estranho no meio."""
    versoes = {}

    def visitar(v):
        if isinstance(v, list):
            for x in v:
                visitar(x)
        elif isinstance(v, dict):
            nome, versao = v.get("id"), v.get("version")
            if isinstance(nome, str) and isinstance(versao, int) and not isinstance(versao, bool):
                nome = nome[7:] if nome.startswith("painel/") else nome
                if nome in DOCUMENTOS and versao >= 1:
                    versoes[nome] = versao
                return
            for x in v.values():
                visitar(x)

    leitor, i = json.JSONDecoder(), 0
    while True:
        achado = re.compile(r"[{\[]").search(conteudo, i)
        if not achado:
            return versoes
        try:
            dado, i = leitor.raw_decode(conteudo, achado.start())
            visitar(dado)
        except (ValueError, RecursionError):
            i = achado.start() + 1


def caminho_de(pasta, nome):
    return os.path.join(pasta, f"painel__{nome}.json")


def esvaziar(pasta):
    """Apaga só o que este script gera. O manifesto primeiro: um velho não pode sobrar."""
    os.makedirs(pasta, exist_ok=True)
    for arquivo in [os.path.join(pasta, "manifesto.json")] + [caminho_de(pasta, n) for n in DOCUMENTOS]:
        for alvo in (arquivo, arquivo + ".tmp"):
            if os.path.lexists(alvo):
                os.remove(alvo)


def gravar(arquivo, conteudo):
    with open(arquivo + ".tmp", "wb") as f:
        f.write(conteudo)
    os.replace(arquivo + ".tmp", arquivo)


def entregar(pasta, documentos, operacao, versoes, momento):
    itens = []
    for nome, documento in documentos.items():
        conteudo = compacto(documento)
        arquivo = caminho_de(pasta, nome)
        gravar(arquivo, conteudo)
        itens.append({
            "caminho": f"painel/{nome}", "arquivo": arquivo, "op": operacao, "ifVersion": versoes.get(nome),
            "bytes": len(conteudo), "sha256": hashlib.sha256(conteudo).hexdigest(),
        })
    total = sum(i["bytes"] for i in itens)
    manifesto = {"esquema": 1, "ok": operacao == "set", "gerado_em": momento, "total_bytes": total, "documentos": itens}
    gravar(os.path.join(pasta, "manifesto.json"), json.dumps(manifesto, ensure_ascii=False, indent=2).encode("utf-8"))
    return total


# ---------- Rodada ----------


def momento_local(fuso="America/Sao_Paulo"):
    agora = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
    try:
        import zoneinfo
        return agora.astimezone(zoneinfo.ZoneInfo(fuso)).isoformat()
    except (ImportError, KeyError, ValueError, OSError):
        return agora.isoformat()


def rodada(site, chave, intervalo):
    abre = abridor(site)
    base = site + "/wp-json/spacetoday/v1/"
    documentos = {}
    for nome in DOCUMENTOS:
        url = base + ("estado" if nome == "estado" else "resumo?periodo=" + nome)
        documentos[nome] = validar(nome, buscar(abre, url, chave), site)
    lido = documentos["estado"]
    momento = momento_local(lido["site"]["fuso"])
    documentos["estado"] = {
        "esquema": 1, "ok": True, "sincronizado_em": momento, "tentativa_em": momento,
        "intervalo_min": intervalo, "erro": None,
        "site": lido["site"], "coletor": lido["coletor"], "regras": lido["regras"],
    }
    encaixar(documentos)
    return documentos


def endereco(valor):
    try:
        u = urllib.parse.urlsplit(valor.strip())
        host, _ = u.hostname, u.port
    except ValueError:
        raise argparse.ArgumentTypeError("endereço inválido") from None
    local = host in ("127.0.0.1", "localhost")
    if not host or u.scheme not in ("https", "http") or (u.scheme == "http" and not local):
        raise argparse.ArgumentTypeError("use https://endereço-do-site")
    if "@" in u.netloc or u.query or u.fragment or not re.fullmatch(r"[A-Za-z0-9.\-]+(:\d+)?", u.netloc) \
            or not re.fullmatch(r"[A-Za-z0-9._~/\-]*", u.path):
        raise argparse.ArgumentTypeError("use só o endereço do site, sem usuário nem parâmetros")
    return f"{u.scheme}://{u.netloc}{u.path}".rstrip("/")


def minutos(valor):
    if not re.fullmatch(r"\d{1,5}", valor, re.A) or not 1 <= int(valor) <= 10080:
        raise argparse.ArgumentTypeError("use minutos, de 1 a 10080")
    return int(valor)


def main(argumentos=None):
    p = argparse.ArgumentParser(description="Prepara os documentos do painel do Space Today.")
    p.add_argument("--site", required=True, type=endereco, help="https://spacetoday.com.br")
    p.add_argument("--saida", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "saida"))
    p.add_argument("--versoes", help="arquivo salvo pela listagem da coleção painel")
    p.add_argument("--intervalo", type=minutos, default=60, help="minutos entre as rodadas")
    a = p.parse_args(argumentos)

    chave = os.environ.get("SPACETODAY_TOKEN_TESTE", "")
    if chave and not re.fullmatch(r"[\x21-\x7e]{1,200}", chave):
        p.error("SPACETODAY_TOKEN_TESTE tem caracteres inválidos")
    pasta = os.path.abspath(a.saida)
    versoes = {}
    try:
        if a.versoes:
            with open(a.versoes, encoding="utf-8", errors="replace") as f:
                versoes = ler_versoes(f.read())
        esvaziar(pasta)
    except OSError as e:
        p.error(f"não consegui usar os arquivos indicados ({type(e).__name__})")

    try:
        documentos = rodada(a.site, chave, a.intervalo)
    except Falha as e:
        momento = momento_local()
        estado = {
            "esquema": 1, "ok": False, "tentativa_em": momento, "intervalo_min": a.intervalo,
            "erro": {"codigo": e.codigo, "mensagem": e.mensagem},
        }
        entregar(pasta, {"estado": estado}, "merge", versoes, momento)
        print(f"falha {e.codigo}: {e.mensagem}")
        return e.saida
    total = entregar(pasta, documentos, "set", versoes, documentos["estado"]["tentativa_em"])
    print(f"ok {len(documentos)} documentos {round(total / 1000)} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
