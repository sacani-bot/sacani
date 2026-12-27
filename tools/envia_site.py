#!/usr/bin/env python3
"""envia_site — envia a exportação pública da newsletter para a seção do site WordPress (plugin Space
Today Newsletter, seção newsletter-astrobiologia), mandando só o que falta ou mudou.

Uso:
  python3 tools/envia_site.py --pasta SAIDA --site https://spacetoday.com.br [--parte-kb 1024]
                              [--simular] [--remover-sobras [--remover-sobras-max N]] [--sem-conferir]
                              [--forcar] [--auth-arquivo ARQ]

O que faz:
  1. Lê SAIDA/manifesto.json ({"arquivos": {caminho: {"tamanho": n, "sha256": hex}}}) e confere cada
     arquivo listado no disco (tamanho e sha256); sem manifesto, percorre SAIDA e recalcula tudo. Recusa a
     exportação que tenha arquivo interno (kit.html, edicao-completa*.html, .md, .json), caminho fora da
     regra da seção, recurso cujo nome não é o começo do sha256 do conteúdo ou que não tenha index.html.
  2. Pede GET <site>/wp-json/space-today-newsletter/v1/estado, confere que a exportação foi feita para a
     seção deste servidor (o link canônico da capa tem de ser a URL da seção que o plugin informa; senão
     recusa, porque os canônicos e as etiquetas de compartilhamento apontariam para outro endereço; capa
     sem canônico só passa em localhost) e compara com o manifesto local: só vai o arquivo novo ou mudado
     (tamanho ou sha256 diferente). Mostra o espaço que a seção ocupa no servidor antes e depois do envio
     e recusa o envio que passaria do teto do plugin (limite_total), se houver.
  3. Envia cada arquivo em partes sequenciais (POST .../arquivo, bytes crus), por fases, nesta ordem:
     recursos (imagens e fontes), páginas das matérias, capas das edições, outras páginas e, por último, a
     capa da seção (index.html). Dentro de cada fase, os arquivos novos vão antes dos mudados (a capa nova
     de uma edição antes das capas antigas que passam a apontar para ela). O grupo seguinte só começa se o
     anterior terminou sem falha, para o leitor nunca ver página apontando para recurso, matéria ou capa
     que ainda não chegou.
  4. Com --remover-sobras, apaga no servidor o que não existe mais na exportação (páginas antes dos
     recursos), só depois de todos os envios darem certo. Sem a opção, nada é apagado: só avisa as sobras.
     Trava de remoção em massa: com mais sobras que max(50, 10% dos arquivos do servidor), recusa antes de
     enviar qualquer coisa, salvo --remover-sobras-max N explícito; e nunca remove com uma exportação cuja
     capa não tem link canônico.
  5. Confere o estado final pela API e, salvo --sem-conferir, baixa pela URL pública todas as páginas e
     uma amostra dos recursos (todas as fontes e até 25 imagens, a começar pelas enviadas agora),
     comparando o sha256 com o local. Se divergir, baixa de novo com um parâmetro que fura o cache, para
     dizer se é cache antigo da CDN ou conteúdo alterado no caminho (reconhece as alterações do Cloudflare:
     /cdn-cgi/, Web Analytics, http trocado por https). No cache antigo, espera a validade da cópia vencer
     (pelos cabeçalhos Age e max-age, no máximo 5 minutos) e confere de novo antes de contar falha.
     Confere também o 301 da pasta sem barra final (a seção e a primeira edição).
  6. Imprime o resumo (enviados, já iguais, removidos, MB, tempo, falhas) e sai com código 0 só se tudo
     deu certo.

Retomada:
  Não há estado local. Rodar de novo depois de uma interrupção pula os arquivos que o servidor já tem
  iguais; no arquivo que ficou pela metade, a primeira parte é reenviada e o servidor responde quais
  partes já tem (partes_recebidas), e o envio continua da primeira que falta. Se as partes guardadas no
  servidor forem de um envio dividido de outro jeito (outro --parte-kb), o servidor as descarta, ou acusa
  tamanho ou sha256 divergente na montagem, e o arquivo vai de novo inteiro, com todas as partes.
  O primeiro envio ao site real (cerca de 1.750 arquivos e 2.000 pedidos em sequência, pelo proxy e pelo
  Cloudflare) passa de 10 minutos: na sessão, rode-o em segundo plano. Se ele for interrompido, não é
  falha: rode de novo, e ele segue de onde parou.

Rede:
  Todo pedido HTTP passa pelo curl (subprocess), que atravessa o proxy da sessão e confia no certificado
  dele. No site real o proxy injeta a autenticação (senha de aplicativo do WordPress), por isso o programa
  não manda credencial nenhuma por padrão. Falha de rede, HTTP 5xx e 429 ganham até 4 novas tentativas,
  com espera crescente (1, 2, 4 e 8 s). Param na hora, com mensagem: 401/403 (sem permissão), página
  HTML de desafio ou bloqueio do Cloudflare, 413 (parte grande demais para algum servidor do caminho),
  507 (sem espaço no servidor) e os erros de gravação do próprio plugin (5xx com código stn_…, como a
  montagem que falhou por cota esgotada), com a mensagem do servidor, host recusado pelo proxy da sessão
  e API ausente (404) ou que não responde JSON.

Opções:
  --pasta SAIDA        pasta da exportação pública (index.html, edicoes/, recursos/, manifesto.json)
  --site URL           endereço do WordPress (obrigatório, sem padrão: https://spacetoday.com.br para
                       o site real); http só para localhost
  --parte-kb N         tamanho de cada parte em KiB (padrão 1024, por causa do post_max_size do PHP);
                       se passar do limite_parte do servidor, é reduzido a ele
  --simular            só mostra o plano (o que iria, o que já está igual, as sobras); faz o GET do
                       estado, mas nenhum POST
  --remover-sobras     apaga no servidor os arquivos que não existem mais na exportação
  --remover-sobras-max N
                       aceita remover até N arquivos (padrão: max(50, 10% dos arquivos do servidor));
                       acima disso o envio é recusado antes de começar
  --sem-conferir       pula a conferência pelas URLs públicas (o estado final pela API é sempre
                       conferido)
  --forcar             reenvia todos os arquivos, mesmo os que o servidor diz ter iguais; o plugin
                       confere o sha256 do arquivo no disco e regrava o que estiver diferente (conserta
                       arquivo alterado no servidor; não adianta contra alteração feita pela CDN)
  --auth-arquivo ARQ   só para testes locais (--site em localhost): arquivo com uma linha
                       usuario:senha. É lido sem ecoar, nunca é impresso e chega ao curl por um pipe,
                       fora da linha de comando

Códigos de saída:
  0    tudo certo
  1    falha em algum arquivo, no estado final ou na conferência pública (o resumo lista)
  2    erro de uso ou exportação local recusada, inclusive a feita com outra --base, sem canônico para um
       site que não é localhost, com remoção em massa ou acima do teto de espaço (nada foi enviado)
  3    sem permissão: HTTP 401/403 da API (a mensagem diz se a credencial não chegou ao PHP, se a senha
       foi recusada, se falta permissão ao usuário ou se foi um firewall)
  4    o Cloudflare respondeu com desafio ou bloqueio em vez do site
  5    HTTP 413: parte grande demais para algum servidor do caminho (use --parte-kb menor)
  6    API indisponível ou incompatível: rede ou 5xx depois das novas tentativas, host recusado pelo
       proxy, plugin ausente, resposta que não é JSON, seção diferente; e, sem nova tentativa, servidor
       sem espaço (HTTP 507) ou erro de gravação do plugin (5xx com código stn_…)
  130  interrompido (rode de novo para retomar)
"""
import argparse
import base64
import hashlib
import html
import json
import math
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import urllib.parse

SECAO = "newsletter-astrobiologia"
NAMESPACE = "space-today-newsletter/v1"
AGENTE = "envia-site-space-today/1.0"
SEGMENTO_RE = re.compile(r"[a-z0-9][a-z0-9._-]*")
EXTENSOES = ("html", "css", "png", "jpg", "jpeg", "webp", "gif", "woff2")
RECURSO_RE = re.compile(r"recursos/([0-9a-f]{20})\.(jpg|png|webp|gif|woff2)")
SHA_RE = re.compile(r"[0-9a-f]{64}")
CANONICO_RE = re.compile(r"""<link\b[^>]*\brel\s*=\s*["']canonical["'][^>]*\bhref\s*=\s*["']([^"']*)["']""", re.I)
MAX_SEGMENTOS = 6
ESPERAS = (1, 2, 4, 8)          # segundos antes de cada nova tentativa (no máximo 4)
ESPERA_MAX_429 = 60
AMOSTRA_IMAGENS = 25
LOTE_REMOCAO = 100
REMOCAO_MINIMA = 50             # trava de remoção em massa: max(50, 10% dos arquivos do servidor)
ESPERA_MAX_CACHE = 300          # espera máxima para uma cópia antiga da CDN vencer
HOSTS_LOCAIS = ("localhost", "127.0.0.1", "::1")
# códigos de saída do curl que não adianta repetir (URL malformada, certificado, opção, arquivo local…)
CURL_DEFINITIVOS = {1, 2, 3, 26, 27, 43, 48, 58, 59, 60, 77, 83, 90, 91}
CONNECT_RE = re.compile(r"CONNECT tunnel failed, response (\d+)")
MARCAS_DESAFIO = ("challenge-platform", "_cf_chl_opt", "cf-chl-", "<title>Just a moment...</title>")
MARCAS_BLOQUEIO = ("Attention Required! | Cloudflare", "Sorry, you have been blocked", "cf-error-details",
                   "Cloudflare Ray ID")
PROGRESSO = {"enviados": 0, "bytes": 0}   # para o aviso de parada no meio do envio
# respostas que mandam o arquivo de novo inteiro (segunda rodada, todas as partes, sem pular)
MOTIVOS_REENVIO = {
    "stn_tamanho_divergente": "o servidor acusou tamanho divergente",
    "partes_descartadas": "o servidor descartou partes que já tinha (de um envio dividido de outro jeito)",
}
FASES = {
    0: "recursos",
    1: "páginas das matérias",
    2: "capas das edições",
    3: "outras páginas",
    4: "capa da seção",
}


# ---------------------------------------------------------------- erros
class Parada(Exception):
    """Erro que encerra o programa com um código de saída e uma mensagem."""

    def __init__(self, codigo, mensagem):
        super().__init__(mensagem)
        self.codigo = codigo
        self.mensagem = mensagem


class FalhaArquivo(Exception):
    """Recusa de um arquivo só (HTTP 400 ou resposta incoerente); o envio dos outros da fase continua."""

    def __init__(self, mensagem, codigo_api=""):
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.codigo_api = codigo_api


def _interrompido(signum, frame):
    raise KeyboardInterrupt


# ---------------------------------------------------------------- utilidades
def mb(n):
    if n < 1000:
        return f"{n} bytes"
    if n < 1_000_000:
        return f"{n / 1000:.0f} KB"
    return f"{n / 1_000_000:.1f}".replace(".", ",") + " MB"


def segundos(s):
    return f"{s:.1f}".replace(".", ",") + " s"


def limpo(texto, n=200):
    """Texto vindo do servidor, pronto para o terminal: sem caracteres de controle e curto."""
    if isinstance(texto, bytes):
        texto = texto.decode("utf-8", "replace")
    texto = re.sub(r"[\x00-\x1f\x7f-\x9f]+", " ", str(texto))
    texto = re.sub(r"\s+", " ", texto).strip()
    return texto if len(texto) <= n else texto[: n - 1] + "…"


def sha256_arquivo(caminho):
    h = hashlib.sha256()
    n = 0
    with open(caminho, "rb") as fh:
        while True:
            bloco = fh.read(1 << 20)
            if not bloco:
                break
            h.update(bloco)
            n += len(bloco)
    return n, h.hexdigest()


def motivo_recusa(caminho):
    """None se o caminho pode ir para a seção; senão, o motivo da recusa."""
    nome = caminho.rsplit("/", 1)[-1]
    if nome == "kit.html":
        return "arquivo interno (kit de divulgação)"
    if nome.startswith("edicao-completa"):
        return "arquivo interno (página única do artefato)"
    if nome.rsplit(".", 1)[-1] in ("md", "json"):
        return "arquivo interno (.md/.json de trabalho)"
    segmentos = caminho.split("/")
    if (not caminho or caminho.startswith("/") or ".." in caminho or len(segmentos) > MAX_SEGMENTOS
            or not all(SEGMENTO_RE.fullmatch(s) for s in segmentos)):
        return "caminho fora da regra da seção (minúsculas, [a-z0-9._-], até 6 segmentos, sem ..)"
    partes_nome = nome.rsplit(".", 1)
    if len(partes_nome) != 2 or partes_nome[1] not in EXTENSOES:
        return "extensão não aceita pela seção (" + "|".join(EXTENSOES) + ")"
    return None


def fase_de(caminho):
    if not caminho.endswith(".html"):
        return 0
    if caminho == "index.html":
        return 4
    n = caminho.count("/") + 1
    if n >= 4:
        return 1
    if n == 3 and caminho.startswith("edicoes/") and caminho.endswith("/index.html"):
        return 2
    return 3


def url_publica(url_secao, caminho):
    if caminho == "index.html":
        return url_secao
    if caminho.endswith("/index.html"):
        return url_secao + caminho[: -len("index.html")]
    return url_secao + caminho


def _normalizar_arquivos(arqs, origem):
    """{caminho: {"tamanho", "sha256"}} validado; o PHP manda [] para mapa vazio."""
    if arqs in (None, []):
        return {}, []
    if not isinstance(arqs, dict):
        raise Parada(6, f"{origem}: o campo arquivos não é um mapa")
    bons, ruins = {}, []
    for c, info in arqs.items():
        try:
            tam = int(info["tamanho"])
            sha = str(info["sha256"]).lower()
        except (TypeError, KeyError, ValueError):
            ruins.append(c)
            continue
        if not SHA_RE.fullmatch(sha) or tam < 0:
            ruins.append(c)
            continue
        bons[c] = {"tamanho": tam, "sha256": sha}
    return bons, ruins


# ---------------------------------------------------------------- exportação local
def _listar_disco(pasta):
    achados = set()
    links = []
    for raiz, dirs, arquivos in os.walk(pasta):
        for d in list(dirs):
            if os.path.islink(os.path.join(raiz, d)):
                links.append(os.path.relpath(os.path.join(raiz, d), pasta).replace(os.sep, "/"))
                dirs.remove(d)
        for a in arquivos:
            completo = os.path.join(raiz, a)
            rel = os.path.relpath(completo, pasta).replace(os.sep, "/")
            if os.path.islink(completo):
                links.append(rel)
                continue
            achados.add(rel)
    achados.discard("manifesto.json")
    return achados, links


def carregar_exportacao(pasta):
    """Lê e confere a exportação; devolve {caminho: {"tamanho", "sha256"}}."""
    if not os.path.isdir(pasta):
        raise Parada(2, f"a pasta da exportação não existe: {pasta}")
    no_disco, links = _listar_disco(pasta)
    if links:
        raise Parada(2, f"a exportação tem {len(links)} link(s) simbólico(s), que não são enviados: "
                        + ", ".join(sorted(links)[:5]))
    man = os.path.join(pasta, "manifesto.json")
    problemas = []
    local = {}
    if os.path.exists(man):
        try:
            with open(man, encoding="utf-8") as fh:
                dados = json.load(fh)
        except (OSError, ValueError) as e:
            raise Parada(2, f"manifesto.json ilegível: {e}")
        arqs = dados.get("arquivos") if isinstance(dados, dict) else None
        if not isinstance(arqs, dict):
            raise Parada(2, 'manifesto.json sem o mapa "arquivos"')
        declarados, ruins = _normalizar_arquivos(arqs, "manifesto.json")
        for c in ruins:
            problemas.append(f"{c}: entrada do manifesto sem tamanho ou sha256 válidos")
        for c, info in sorted(declarados.items()):
            motivo = motivo_recusa(c)
            if motivo:
                problemas.append(f"{c}: {motivo}")
                continue
            if c not in no_disco:
                problemas.append(f"{c}: está no manifesto, mas não na pasta")
                continue
            tam, sha = sha256_arquivo(os.path.join(pasta, *c.split("/")))
            if (tam, sha) != (info["tamanho"], info["sha256"]):
                problemas.append(f"{c}: o arquivo mudou depois do manifesto (tamanho ou sha256 diferente)")
                continue
            local[c] = info
        fora = sorted(no_disco - set(declarados))
        if fora:
            print(f"aviso: {len(fora)} arquivo(s) na pasta fora do manifesto, ignorado(s): "
                  + ", ".join(fora[:5]) + (" …" if len(fora) > 5 else ""))
    else:
        print("aviso: manifesto.json não encontrado; recalculando tamanho e sha256 de cada arquivo")
        for c in sorted(no_disco):
            motivo = motivo_recusa(c)
            if motivo:
                problemas.append(f"{c}: {motivo}")
                continue
            tam, sha = sha256_arquivo(os.path.join(pasta, *c.split("/")))
            local[c] = {"tamanho": tam, "sha256": sha}
    for c, info in local.items():
        m = RECURSO_RE.fullmatch(c)
        if m and not info["sha256"].startswith(m.group(1)):
            problemas.append(f"{c}: o nome do recurso não bate com o sha256 do conteúdo")
    if "index.html" not in local and not problemas:
        problemas.append("index.html: a exportação não tem a capa da seção")
    if problemas:
        linhas = "\n".join("  " + p for p in problemas[:30])
        mais = f"\n  … e mais {len(problemas) - 30}" if len(problemas) > 30 else ""
        raise Parada(2, f"a exportação foi recusada ({len(problemas)} problema(s)); refaça a exportação:\n"
                        f"{linhas}{mais}")
    return local


def base_da_exportacao(pasta):
    """URL da seção para a qual a exportação foi feita (o link canônico da capa), ou None se não houver."""
    try:
        with open(os.path.join(pasta, "index.html"), encoding="utf-8") as fh:
            texto = fh.read(300_000)
    except (OSError, UnicodeDecodeError):
        return None
    m = CANONICO_RE.search(texto)
    return html.unescape(m.group(1)).strip() if m else None


# ---------------------------------------------------------------- HTTP pelo curl
class Resposta:
    def __init__(self, status, cabecalhos, corpo, curl_codigo=0, curl_erro=""):
        self.status = status
        self.cab = cabecalhos
        self.corpo = corpo
        self.curl_codigo = curl_codigo
        self.curl_erro = curl_erro

    def json(self):
        # o PHP às vezes escreve avisos antes do JSON; tenta também a partir do primeiro objeto
        for inicio in (0, self.corpo.find(b'{"')):
            if inicio < 0:
                continue
            try:
                return json.loads(self.corpo[inicio:].decode("utf-8-sig"))
            except (UnicodeDecodeError, ValueError):
                continue
        return None

    def erro_api(self):
        """(code, message) de uma resposta de erro do WordPress, se for JSON."""
        dados = self.json()
        if isinstance(dados, dict):
            return limpo(dados.get("code", ""), 80), limpo(dados.get("message", ""))
        return "", ""


def _ler_cabecalhos(arquivo):
    try:
        with open(arquivo, "rb") as fh:
            bruto = fh.read().decode("iso-8859-1")
    except OSError:
        return {}
    blocos = [b for b in re.split(r"\r?\n\r?\n", bruto) if b.strip().startswith("HTTP/")]
    if not blocos:
        return {}
    cab = {}
    for linha in blocos[-1].splitlines()[1:]:
        if ":" in linha:
            k, v = linha.split(":", 1)
            cab[k.strip().lower()] = v.strip()
    return cab


def cloudflare(r):
    """'desafio' ou 'bloqueio' se a resposta é uma página do Cloudflare no lugar do site; senão None."""
    if r.curl_codigo:
        return None
    if r.cab.get("cf-mitigated", "").lower() == "challenge":
        return "desafio"
    tipo = r.cab.get("content-type", "").lower()
    if "html" not in tipo and not r.corpo.lstrip()[:1] == b"<":
        return None
    if r.status < 400:
        return None
    texto = r.corpo[:200_000].decode("utf-8", "replace")
    if any(m in texto for m in MARCAS_DESAFIO):
        return "desafio"
    if r.status < 500 and any(m in texto for m in MARCAS_BLOQUEIO):
        return "bloqueio"
    return None


class Cliente:
    def __init__(self, site, auth_cabecalho, tmp):
        self.site = site
        self.host = urllib.parse.urlsplit(site).hostname or ""
        self.api_base = site + "/wp-json/" + NAMESPACE + "/"
        self.auth = auth_cabecalho
        self.tmp = tmp
        self.pedidos = 0
        self.parte_kb = 0
        self.api_ok = False     # a API já respondeu bem neste envio (um 403 em HTML depois disso é firewall)

    # -- um pedido, sem novas tentativas
    def _curl(self, metodo, url, corpo=None, tipo=None, auth=False, tempo_max=120, descomprimir=False):
        self.pedidos += 1
        arq_corpo = os.path.join(self.tmp, "corpo")
        arq_cab = os.path.join(self.tmp, "cabecalhos")
        for a in (arq_corpo, arq_cab):
            if os.path.exists(a):
                os.remove(a)
        args = ["curl", "-sS", "--suppress-connect-headers", "--connect-timeout", "20",
                "--max-time", str(tempo_max), "-A", AGENTE, "-H", "Expect:",
                "-o", arq_corpo, "-D", arq_cab, "-w", "%{http_code}"]
        if corpo is not None:
            args += ["--data-binary", "@-", "-H", "Content-Type: " + (tipo or "application/octet-stream")]
        elif metodo != "GET":
            args += ["-X", metodo]
        if metodo == "GET" and not descomprimir:
            args += ["-H", "Cache-Control: no-cache"]
        if descomprimir:
            args.append("--compressed")
        fds = ()
        leitura = None
        if auth and self.auth:
            # a credencial vai ao curl por um pipe (-K), fora da linha de comando e do disco
            leitura, escrita = os.pipe()
            os.write(escrita, ('header = "%s"\n' % self.auth).encode("ascii"))
            os.close(escrita)
            args += ["-K", f"/dev/fd/{leitura}"]
            fds = (leitura,)
        args += ["--url", url]
        try:
            proc = subprocess.run(args, input=corpo if corpo is not None else b"", capture_output=True,
                                  pass_fds=fds)
        finally:
            if leitura is not None:
                os.close(leitura)
        try:
            status = int(proc.stdout.decode("ascii", "replace").strip() or "0")
        except ValueError:
            status = 0
        try:
            with open(arq_corpo, "rb") as fh:
                dados = fh.read()
        except OSError:
            dados = b""
        erro = re.sub(r"^curl: \(\d+\)\s*", "", limpo(proc.stderr, 300)) if proc.returncode else ""
        return Resposta(status, _ler_cabecalhos(arq_cab), dados, proc.returncode, erro)

    # -- novas tentativas para falha de rede, 5xx e 429
    def _motivo_transitorio(self, r):
        if r.curl_codigo:
            m = CONNECT_RE.search(r.curl_erro)
            if m and m.group(1) not in ("408", "429", "503"):
                return None
            if r.curl_codigo in CURL_DEFINITIVOS:
                return None
            return f"falha de rede (curl {r.curl_codigo}: {r.curl_erro})"
        if cloudflare(r):
            return None
        if r.status == 507 or (r.status >= 500 and r.erro_api()[0].startswith("stn_")):
            return None   # sem espaço ou erro de gravação do próprio plugin: repetir não resolve
        if r.status >= 500 or r.status == 429:
            return f"HTTP {r.status}"
        return None

    def pedir(self, descricao, metodo, url, **kw):
        for tentativa in range(len(ESPERAS) + 1):
            r = self._curl(metodo, url, **kw)
            motivo = self._motivo_transitorio(r)
            if motivo is None:
                return r
            if tentativa == len(ESPERAS):
                if r.curl_codigo:
                    raise Parada(6, f"{descricao}: {motivo}; desisti depois de {len(ESPERAS)} novas tentativas")
                code, msg = r.erro_api()
                extra = f" ({code}: {msg})" if code else ""
                raise Parada(6, f"{descricao}: o servidor respondeu {motivo}{extra} em {len(ESPERAS) + 1} "
                                "tentativas seguidas; tente mais tarde")
            espera = ESPERAS[tentativa]
            if r.status == 429 and r.cab.get("retry-after", "").isdigit():
                espera = min(max(espera, int(r.cab["retry-after"])), ESPERA_MAX_429)
            print(f"    aviso: {descricao}: {motivo}; nova tentativa em {espera} s")
            time.sleep(espera)
        raise AssertionError("inalcançável")

    # -- paradas comuns a todo pedido
    def _parar_se_fatal(self, r, descricao, url):
        if r.curl_codigo:
            m = CONNECT_RE.search(r.curl_erro)
            if m:
                host = urllib.parse.urlsplit(url).hostname or self.host
                raise Parada(6, f"{descricao}: o proxy da sessão recusou a conexão com {host} "
                                f"(CONNECT {m.group(1)}): esse host precisa ser liberado no ambiente da sessão")
            raise Parada(6, f"{descricao}: falha de rede sem nova tentativa (curl {r.curl_codigo}: {r.curl_erro})")
        if r.status == 413:
            sugestao = f"--parte-kb {max(1, self.parte_kb // 2)} (hoje {self.parte_kb})" if self.parte_kb else \
                "--parte-kb menor"
            raise Parada(5, f"{descricao}: o servidor recusou a parte por tamanho (HTTP 413). Rode de novo com "
                            f"{sugestao}; o limite pode ser o client_max_body_size do nginx, o post_max_size do "
                            "PHP ou o do Cloudflare. O que já chegou não é reenviado")
        cf = cloudflare(r)
        if cf == "desafio":
            raise Parada(4, f"{descricao}: o Cloudflare respondeu com uma página de desafio (HTTP {r.status}, "
                            f"\"Just a moment...\") em vez do site {self.host}. Um programa não passa no desafio. "
                            "No plano Free, o Bot Fight Mode não aceita exceção por regra: desligue-o em Security > "
                            "Bots (pelo menos durante o envio). Nos planos pagos, crie uma regra de skip do Super "
                            "Bot Fight Mode. Desafio do WAF, das regras gerenciadas ou do Under Attack: regra de "
                            "skip para /wp-json/space-today-newsletter/ e /newsletter-astrobiologia/. Ou peça isso "
                            "a quem cuida do site")
        if cf == "bloqueio":
            raise Parada(4, f"{descricao}: o Cloudflare bloqueou o pedido (HTTP {r.status}, página \"Attention "
                            f"Required\" / \"Sorry, you have been blocked\") em vez de entregá-lo a {self.host}. "
                            "Libere este cliente nas regras de segurança (WAF) do Cloudflare para "
                            "/wp-json/space-today-newsletter/ e /newsletter-astrobiologia/")
        if r.status in (401, 403):
            raise Parada(3, self._diagnostico_permissao(r, descricao))
        if 300 <= r.status < 400:
            destino = limpo(r.cab.get("location", "?"))
            raise Parada(6, f"{descricao}: a API redirecionou (HTTP {r.status}) para {destino}; rode com --site "
                            "apontando para o endereço final do WordPress")

    def _diagnostico_permissao(self, r, descricao):
        """Mensagem para HTTP 401/403, pela resposta: credencial ausente, senha recusada, permissão, firewall."""
        code, msg = r.erro_api()
        inicio = f"{descricao}: HTTP {r.status}" + (f" ({code}: {msg})" if code else " (resposta em HTML, não da API)")
        if code in ("incorrect_password", "invalid_username", "invalid_email"):
            return (f"{inicio}. A senha de aplicativo chegou ao WordPress, mas foi recusada: confira a senha "
                    f"guardada na sessão para {self.host} (crie outra em Usuários > Perfil > Senhas de aplicativo)")
        if code in ("application_passwords_disabled", "application_passwords_disabled_for_user"):
            return (f"{inicio}. As senhas de aplicativo estão desligadas no site ou para esse usuário (o "
                    "All-In-One Security tem essa opção): elas têm de ficar ligadas para o envio")
        if code == "rest_forbidden" and r.status == 403:
            return (f"{inicio}. A senha funcionou, mas o usuário dela não pode enviar: precisa ser administrador, "
                    "com manage_options e unfiltered_html (um site com DISALLOW_UNFILTERED_HTML recusa o envio)")
        if code == "rest_forbidden" or (r.status == 401 and code):
            return (f"{inicio}. O WordPress recebeu o pedido sem credencial válida: a senha de aplicativo não foi "
                    f"injetada pelo proxy da sessão para {self.host}, ou o servidor tirou o cabeçalho Authorization "
                    "no caminho (com PHP-FPM atrás do Apache, falta no .htaccess a linha do HTTP_AUTHORIZATION: "
                    "salvar Configurações > Links permanentes a regrava; ou use CGIPassAuth On), ou as senhas de "
                    "aplicativo estão desligadas no site (opção do All-In-One Security)")
        if r.status == 403 and self.api_ok:
            return (f"{inicio}, depois de a API já ter respondido neste envio: não é a senha, é um firewall "
                    "barrando este pedido (ModSecurity do Plesk, firewall do All-In-One Security ou WAF do "
                    "Cloudflare, que costumam implicar com corpo binário ou HTML no POST). Libere "
                    "/wp-json/space-today-newsletter/ nessas regras")
        return (f"{inicio}: o pedido foi barrado antes do WordPress (servidor, ModSecurity do Plesk, plugin de "
                "segurança como o All-In-One Security, ou WAF do Cloudflare), ou a credencial não chegou. Confira "
                f"se a senha de aplicativo está configurada para {self.host} nesta sessão")

    # -- API
    def api(self, descricao, metodo, rota, consulta=None, corpo=None, tipo=None, por_arquivo=False):
        url = self.api_base + rota
        if consulta:
            url += "?" + urllib.parse.urlencode(consulta)
        r = self.pedir(descricao, metodo, url, corpo=corpo, tipo=tipo, auth=True)
        self._parar_se_fatal(r, descricao, url)
        dados = r.json()
        if r.status == 404:
            code, msg = r.erro_api()
            raise Parada(6, f"{descricao}: a API do plugin não respondeu em {url} (HTTP 404"
                            + (f", {code}" if code else "") + "). O plugin Space Today Newsletter está instalado "
                            "e ativo no WordPress?")
        if 400 <= r.status < 500:
            code, msg = r.erro_api()
            texto = f"HTTP {r.status}" + (f" ({code}: {msg})" if code else f" ({limpo(r.corpo, 120)})")
            if por_arquivo:
                raise FalhaArquivo(texto, code)
            raise Parada(6, f"{descricao}: a API recusou o pedido: {texto}")
        if r.status == 507:
            code, msg = r.erro_api()
            raise Parada(6, f"{descricao}: o servidor está sem espaço (HTTP 507" + (f", {code}: {msg}" if code else "")
                            + "). Libere espaço na hospedagem (cota da assinatura no Plesk, backups antigos) ou aumente "
                            "o teto SPACE_TODAY_NEWSLETTER_LIMITE_TOTAL, se for ele; depois rode de novo para retomar")
        if not 200 <= r.status < 300:
            code, msg = r.erro_api()
            raise Parada(6, f"{descricao}: resposta inesperada da API (HTTP {r.status}"
                            + (f", {code}: {msg}" if code else "") + ")")
        if not isinstance(dados, dict):
            raise Parada(6, f"{descricao}: a API respondeu HTTP {r.status} sem JSON (começo da resposta: "
                            f"{limpo(r.corpo, 120)!r}). O endereço {url} chega mesmo ao WordPress?")
        self.api_ok = True
        return dados

    def estado(self):
        dados = self.api("estado do servidor", "GET", "estado")
        secao = dados.get("secao")
        if secao != SECAO:
            raise Parada(6, f"o plugin responde pela seção {limpo(secao, 60)!r}, não por {SECAO!r}")
        arqs, ruins = _normalizar_arquivos(dados.get("arquivos"), "estado do servidor")
        if ruins:
            print(f"aviso: o servidor lista {len(ruins)} entrada(s) sem tamanho ou sha256 válidos; "
                  "elas serão tratadas como ausentes")
        dados["arquivos"] = arqs
        return dados

    def enviar_arquivo(self, pasta, caminho, info, parte_bytes):
        """Envia um arquivo em partes sequenciais; devolve (partes enviadas, bytes enviados)."""
        tamanho, sha = info["tamanho"], info["sha256"]
        partes = max(1, math.ceil(tamanho / parte_bytes))
        local = os.path.join(pasta, *caminho.split("/"))
        enviadas = 0
        bytes_enviados = 0
        for rodada in (1, 2):
            # na segunda rodada (o servidor acusou sha256 ou tamanho divergente, ou descartou partes que já
            # tinha) manda todas as partes, sem pular
            i = 0
            try:
                with open(local, "rb") as fh:
                    while True:
                        fh.seek(i * parte_bytes)
                        dados = fh.read(parte_bytes)
                        consulta = {"caminho": caminho, "sha256": sha, "tamanho": tamanho, "parte": i,
                                    "partes": partes}
                        resp = self.api(f"{caminho} (parte {i + 1}/{partes})", "POST", "arquivo", consulta,
                                        corpo=dados, tipo="application/octet-stream", por_arquivo=True)
                        enviadas += 1
                        bytes_enviados += len(dados)
                        if resp.get("caminho") != caminho:
                            raise FalhaArquivo(f"a resposta fala de outro caminho ({limpo(resp.get('caminho'), 80)})")
                        if resp.get("completo") is True:
                            return enviadas, bytes_enviados
                        recebidas = set()
                        for p in resp.get("partes_recebidas") or []:
                            if isinstance(p, int) and 0 <= p < partes:
                                recebidas.add(p)
                        if i not in recebidas:
                            raise FalhaArquivo(f"o servidor não registrou a parte {i + 1}/{partes}")
                        faltam = [p for p in range(partes) if p not in recebidas]
                        if not faltam:
                            raise FalhaArquivo("o servidor recebeu todas as partes, mas não confirmou o arquivo")
                        proxima = faltam[0] if rodada == 1 else i + 1
                        if rodada == 1 and proxima <= i:
                            raise FalhaArquivo("o servidor descartou partes que já tinha", "partes_descartadas")
                        if proxima > i + 1:
                            print(f"    retomando {caminho}: o servidor já tinha {len(recebidas)} de {partes} "
                                  f"partes; segue da parte {proxima + 1}")
                        if proxima <= i or proxima >= partes:
                            raise FalhaArquivo("o servidor respondeu partes_recebidas incoerentes")
                        i = proxima
            except FalhaArquivo as e:
                motivo = MOTIVOS_REENVIO.get(e.codigo_api)
                if not motivo and ("sha256" in (e.codigo_api or "").lower() or "sha256" in e.mensagem.lower()):
                    motivo = "o servidor acusou sha256 divergente"
                if rodada == 1 and motivo:
                    print(f"    aviso: {caminho}: {motivo}; reenviando todas as partes")
                    continue
                raise
        raise FalhaArquivo("o servidor recusou o arquivo duas vezes")

    def remover(self, caminhos):
        removidos = []
        for k in range(0, len(caminhos), LOTE_REMOCAO):
            lote = caminhos[k:k + LOTE_REMOCAO]
            resp = self.api("remoção de sobras", "POST", "remover",
                            corpo=json.dumps({"caminhos": lote}).encode("utf-8"), tipo="application/json")
            for c in resp.get("removidos") or []:
                if isinstance(c, str):
                    removidos.append(c)
        return removidos


# ---------------------------------------------------------------- conferência pública
def resta_no_cache(r):
    """Segundos até a cópia que a CDN entregou vencer (max-age - Age), entre 0 e ESPERA_MAX_CACHE."""
    m = re.search(r"(?:^|,)\s*(?:s-maxage|max-age)\s*=\s*(\d+)", r.cab.get("cache-control", ""))
    validade = int(m.group(1)) if m else ESPERA_MAX_CACHE
    idade = int(r.cab["age"]) if r.cab.get("age", "").isdigit() else 0
    return max(0, min(ESPERA_MAX_CACHE, validade - idade))


def causa_divergencia(original, r):
    """Explica uma página pública diferente da enviada, quando dá para reconhecer quem a alterou."""
    corpo = r.corpo
    sem_transformar = "no-transform" in r.cab.get("cache-control", "").lower()
    dica = ("" if sem_transformar else " A resposta pública não traz Cache-Control: no-transform: confira se o "
            "plugin no site é a versão atual.") + \
        " Desligue o recurso para /newsletter-astrobiologia/* (Configuration Rule do Cloudflare); --forcar não " \
        "resolve, porque a alteração acontece depois do servidor."
    if (b"cloudflareinsights.com" in corpo or b"data-cf-beacon" in corpo) and b"cloudflareinsights.com" not in original:
        return "; o Cloudflare injetou o script do Web Analytics (static.cloudflareinsights.com)." + dica
    if b"/cdn-cgi/" in corpo and b"/cdn-cgi/" not in original:
        return ("; a página pública tem /cdn-cgi/: o Cloudflare alterou o HTML (Email Address Obfuscation, "
                "Rocket Loader ou parecido)." + dica)
    if corpo != original and corpo.replace(b"http://", b"https://") == original.replace(b"http://", b"https://"):
        return ("; a única diferença é http:// trocado por https:// nos links: é o Automatic HTTPS Rewrites do "
                "Cloudflare." + dica)
    if sem_transformar:
        return "; se o arquivo foi alterado no próprio servidor, rode com --forcar (o plugin confere e regrava)"
    return "." + dica.replace(" Desligue o recurso", " Se for a CDN, desligue o recurso")


def conferir_publico(cliente, url_secao, pasta, local, enviados_agora):
    """Baixa pela URL pública as páginas e uma amostra dos recursos; devolve (falhas, avisos, contagem)."""
    paginas = sorted(c for c in local if c.endswith(".html"))
    outros = sorted(c for c in local if not c.endswith(".html"))
    imagens = [c for c in outros if not c.endswith((".woff2", ".css"))]
    fontes = [c for c in outros if c.endswith((".woff2", ".css"))]
    escolhidas = [c for c in imagens if c in enviados_agora][:AMOSTRA_IMAGENS]
    resto = [c for c in imagens if c not in escolhidas]
    vagas = AMOSTRA_IMAGENS - len(escolhidas)
    if vagas > 0 and resto:
        passo = max(1, len(resto) // vagas)
        escolhidas += resto[::passo][:vagas]
    alvo = paginas + fontes + sorted(escolhidas)
    falhas, avisos = [], []
    antigos = []      # (caminho, url, segundos até a cópia da CDN vencer)
    for c in alvo:
        url = url_publica(url_secao, c)
        r = cliente.pedir(f"leitura pública de {c}", "GET", url, descomprimir=True)
        if r.curl_codigo or cloudflare(r):
            cliente._parar_se_fatal(r, f"leitura pública de {c}", url)
        if r.status != 200:
            falhas.append(f"{c}: a URL pública {url} respondeu HTTP {r.status}")
            continue
        tipo = r.cab.get("content-type", "").lower()
        if c.endswith(".html") and not tipo.startswith("text/html"):
            falhas.append(f"{c}: a URL pública veio com Content-Type {limpo(tipo, 60)!r}, não text/html")
        elif c.endswith((".jpg", ".jpeg", ".png", ".webp", ".gif")) and not tipo.startswith("image/"):
            avisos.append(f"{c}: Content-Type {limpo(tipo, 60)!r} para imagem")
        if hashlib.sha256(r.corpo).hexdigest() == local[c]["sha256"]:
            continue
        sep = "&" if "?" in url else "?"
        r2 = cliente.pedir(f"leitura pública de {c} sem cache", "GET",
                           f"{url}{sep}conferencia={int(time.time())}", descomprimir=True)
        if r2.status == 200 and hashlib.sha256(r2.corpo).hexdigest() == local[c]["sha256"]:
            antigos.append((c, url, resta_no_cache(r)))
            continue
        with open(os.path.join(pasta, *c.split("/")), "rb") as fh:
            original = fh.read()
        falhas.append(f"{c}: conteúdo divergente na URL pública (local {len(original)} bytes, público "
                      f"{len(r.corpo)} bytes){causa_divergencia(original, r)}")
    if antigos:
        espera = min(ESPERA_MAX_CACHE, max(s for _, _, s in antigos)) + 5
        print(f"  {len(antigos)} arquivo(s) ainda em cópia antiga da CDN (a origem já tem a versão nova); "
              f"esperando {espera} s para a cópia vencer e conferir de novo")
        time.sleep(espera)
        for c, url, _ in antigos:
            r = cliente.pedir(f"leitura pública de {c} (de novo)", "GET", url, descomprimir=True)
            if r.status == 200 and hashlib.sha256(r.corpo).hexdigest() == local[c]["sha256"]:
                avisos.append(f"{c}: a URL pública só entregou a versão nova depois de {espera} s (cache da CDN)")
                continue
            cache = limpo(r.cab.get("cf-cache-status", ""), 30)
            falhas.append(f"{c}: a origem já tem a versão nova, mas a URL pública ainda entrega a antiga depois de "
                          f"{espera} s (cache{', cf-cache-status ' + cache if cache else ''}): limpe o cache dessa "
                          "página no Cloudflare (Caching > Configuration > Purge Cache, por URL) e confira se a "
                          "regra de cache da seção respeita o Cache-Control da origem")
    # pasta sem barra final: 301 para a versão com barra
    pastas = [url_secao.rstrip("/")]
    edicoes = [c for c in paginas if fase_de(c) == 2]
    if edicoes:
        pastas.append(url_secao + edicoes[0][: -len("/index.html")])
    for url in pastas:
        r = cliente.pedir(f"redirecionamento de {url}", "GET", url)
        if r.curl_codigo or cloudflare(r):
            cliente._parar_se_fatal(r, f"leitura pública de {url}", url)
        destino = r.cab.get("location", "")
        caminho_destino = urllib.parse.urlsplit(urllib.parse.urljoin(url, destino)).path
        if r.status not in (301, 308) or caminho_destino != urllib.parse.urlsplit(url).path + "/":
            falhas.append(f"{url}: esperava 301 para a versão com barra final, veio HTTP {r.status}"
                          + (f" para {limpo(destino, 120)}" if destino else ""))
    return falhas, avisos, (len(paginas), len(fontes) + len(escolhidas))


# ---------------------------------------------------------------- programa
def validar_site(site, com_auth):
    partes = urllib.parse.urlsplit(site)
    if partes.scheme not in ("http", "https") or not partes.hostname or partes.query or partes.fragment:
        raise Parada(2, f"--site inválido: {site!r} (use algo como https://spacetoday.com.br)")
    local = partes.hostname in HOSTS_LOCAIS
    if partes.scheme == "http" and not local:
        raise Parada(2, "--site com http só é aceito para localhost; o site real usa https")
    if com_auth and not local:
        raise Parada(2, "--auth-arquivo é só para testes locais (--site em localhost); no site real o proxy "
                        "da sessão injeta a autenticação")
    return site.rstrip("/")


def ler_auth(arquivo):
    try:
        with open(arquivo, encoding="utf-8") as fh:
            texto = fh.read()
    except (OSError, UnicodeDecodeError):
        raise Parada(2, "não consegui ler o arquivo de --auth-arquivo")
    linhas = texto.strip().splitlines()
    linha = linhas[0].strip() if linhas else ""
    usuario, _, senha = linha.partition(":")
    if not usuario or not senha:
        raise Parada(2, "o arquivo de --auth-arquivo tem de ter uma linha usuario:senha")
    return "Authorization: Basic " + base64.b64encode(linha.encode("utf-8")).decode("ascii")


def imprimir_plano(plano, iguais, sobras, remover_sobras, detalhar):
    print(f"Plano: {len(plano)} arquivo(s) a enviar ({mb(sum(i['tamanho'] for _, i, _ in plano))}), "
          f"{iguais} já igual(is) no servidor")
    if detalhar:
        fase_atual = None
        for c, info, motivo in plano:
            f = fase_de(c)
            if f != fase_atual:
                print(f"  fase {FASES[f]}:")
                fase_atual = f
            print(f"    {motivo:<6} {c} ({mb(info['tamanho'])})")
    if sobras:
        if remover_sobras:
            print(f"Sobras no servidor a remover: {len(sobras)}")
        else:
            print(f"Sobras no servidor: {len(sobras)} (ficam; use --remover-sobras para apagá-las)")
        if detalhar or remover_sobras:
            for c in sobras[:200]:
                print(f"    remover {c}" if remover_sobras else f"    sobra   {c}")
            if len(sobras) > 200:
                print(f"    … e mais {len(sobras) - 200}")


def principal(args):
    inicio = time.monotonic()
    auth = ler_auth(args.auth_arquivo) if args.auth_arquivo else None
    site = validar_site(args.site, bool(auth))
    if args.parte_kb < 1:
        raise Parada(2, "--parte-kb tem de ser pelo menos 1")
    if args.remover_sobras_max is not None and (args.remover_sobras_max < 0 or not args.remover_sobras):
        raise Parada(2, "--remover-sobras-max só vale com --remover-sobras, e com N >= 0")
    parte_bytes = args.parte_kb * 1024

    local = carregar_exportacao(args.pasta)
    total_local = sum(i["tamanho"] for i in local.values())
    print(f"Exportação: {len(local)} arquivos ({mb(total_local)}), "
          f"{sum(1 for c in local if c.endswith('.html'))} páginas")

    tmp = tempfile.mkdtemp(prefix="envia-site-")
    try:
        cli = Cliente(site, auth, tmp)
        estado = cli.estado()
        remoto = estado["arquivos"]
        url_secao = str(estado.get("url") or "")
        if not re.match(r"https?://", url_secao):
            url_secao = site + "/" + SECAO + "/"
        if not url_secao.endswith("/"):
            url_secao += "/"
        print(f"Servidor: {url_secao} (plugin {limpo(estado.get('versao_plugin', '?'), 20)}), "
              f"{len(remoto)} arquivos ({mb(sum(i['tamanho'] for i in remoto.values()))})")
        base_exp = base_da_exportacao(args.pasta)
        if base_exp is None:
            if urllib.parse.urlsplit(site).hostname not in HOSTS_LOCAIS:
                raise Parada(2, "a capa da exportação não tem link canônico, então não dá para saber se ela foi "
                                f"feita para {url_secao}: só exportação completa do tools/exporta_site.py vai para "
                                "um site que não é localhost (nada foi enviado)")
            if args.remover_sobras:
                raise Parada(2, "--remover-sobras recusado: a capa da exportação não tem link canônico (exportação "
                                "parcial ou de teste?); nada foi enviado nem removido")
            print("aviso: a capa da exportação não tem link canônico; não deu para conferir se ela foi feita "
                  "para esta seção (aceito só porque o site é localhost)")
        elif base_exp != url_secao:
            raise Parada(2, f"a exportação foi feita para {limpo(base_exp, 120)} (link canônico da capa), mas a "
                            f"seção deste servidor é {url_secao}: os links canônicos e as etiquetas de "
                            "compartilhamento das páginas apontariam para o endereço errado. Refaça a exportação "
                            f"com --base {url_secao} (nada foi enviado)")
        try:
            limite_parte = int(estado.get("limite_parte") or 0)
            limite_arquivo = int(estado.get("limite_arquivo") or 0)
        except (TypeError, ValueError):
            limite_parte = limite_arquivo = 0
        if limite_parte and parte_bytes > limite_parte:
            print(f"aviso: --parte-kb {args.parte_kb} passa do limite do servidor; usando "
                  f"{limite_parte // 1024} KiB por parte")
            parte_bytes = limite_parte
        cli.parte_kb = parte_bytes // 1024
        if limite_arquivo:
            grandes = [c for c, i in local.items() if i["tamanho"] > limite_arquivo]
            if grandes:
                raise Parada(2, f"{len(grandes)} arquivo(s) passam do limite do servidor ({mb(limite_arquivo)}): "
                                + ", ".join(sorted(grandes)[:5]))

        plano = []
        # dentro de cada fase, os novos antes dos mudados: a capa nova antes das antigas que apontam para ela
        for c in sorted(local, key=lambda x: (fase_de(x), x in remoto, -x.count("/"), x)):
            if c not in remoto:
                plano.append((c, local[c], "novo"))
            elif remoto[c] != local[c]:
                plano.append((c, local[c], "mudou"))
            elif args.forcar:
                plano.append((c, local[c], "forçar"))
        iguais = len(local) - len(plano)
        sobras = sorted((c for c in remoto if c not in local and not motivo_recusa(c)),
                        key=lambda x: (x.endswith(".html") is False, -x.count("/"), x))
        estranhos = [c for c in remoto if c not in local and motivo_recusa(c)]
        if estranhos:
            print(f"aviso: o servidor tem {len(estranhos)} arquivo(s) com caminho fora da regra; não são tocados")
        imprimir_plano(plano, iguais, sobras, args.remover_sobras, args.simular)
        if args.remover_sobras and sobras:
            teto = args.remover_sobras_max if args.remover_sobras_max is not None else \
                max(REMOCAO_MINIMA, len(remoto) // 10)
            if len(sobras) > teto:
                raise Parada(2, f"--remover-sobras recusado: apagaria {len(sobras)} de {len(remoto)} arquivos do "
                                f"servidor, acima da trava de {teto}. A exportação está completa? Se a remoção é "
                                f"mesmo essa, rode com --remover-sobras-max {len(sobras)} (nada foi enviado)")
        try:
            teto_total = int(estado.get("limite_total") or 0)
        except (TypeError, ValueError):
            teto_total = 0
        depois = sum(i["tamanho"] for i in local.values()) + sum(
            i["tamanho"] for c, i in remoto.items() if c not in local and not (args.remover_sobras and c in sobras))
        print(f"Espaço da seção no servidor depois do envio: {mb(depois)}"
              + (f" (teto do plugin: {mb(teto_total)})" if teto_total else ""))
        if teto_total and depois > teto_total:
            raise Parada(2, f"a seção passaria do teto de espaço do plugin ({mb(depois)} de {mb(teto_total)}, "
                            "SPACE_TODAY_NEWSLETTER_LIMITE_TOTAL no wp-config.php): aumente o teto ou remova "
                            "edições antes (nada foi enviado)")
        if args.simular:
            print("Simulação: nada foi enviado nem removido.")
            return 0

        falhas = []
        enviados, partes_total, bytes_total = [], 0, 0
        parou_na_fase = None
        fase_atual = grupo_atual = None
        for n, (c, info, motivo) in enumerate(plano, 1):
            f = fase_de(c)
            grupo = (f, motivo != "novo")
            if grupo != grupo_atual:
                if falhas:
                    parou_na_fase = FASES[f] + (" (arquivos mudados)" if grupo[1] else "")
                    break
                grupo_atual = grupo
            if f != fase_atual:
                print(f"Fase {FASES[f]}:")
                fase_atual = f
            try:
                p, b = cli.enviar_arquivo(args.pasta, c, info, parte_bytes)
            except FalhaArquivo as e:
                falhas.append(f"{c}: {e.mensagem}")
                print(f"  [{n}/{len(plano)}] FALHOU  {c}: {e.mensagem}")
                continue
            enviados.append(c)
            partes_total += p
            bytes_total += b
            PROGRESSO["enviados"] += 1
            PROGRESSO["bytes"] += b
            print(f"  [{n}/{len(plano)}] enviado {c} ({mb(info['tamanho'])}"
                  + (f", {p} partes)" if p > 1 else ")"))
        if parou_na_fase:
            nao = len(plano) - len(enviados) - len(falhas)
            print(f"Parei antes da fase {parou_na_fase}: o grupo anterior teve falha(s); {nao} arquivo(s) não "
                  "foram enviados. Corrija e rode de novo (o que já chegou não é reenviado).")

        removidos = []
        if args.remover_sobras and sobras:
            if falhas:
                print("Remoção de sobras pulada: houve falha no envio.")
            else:
                removidos = cli.remover(sobras)
                nao_removidos = sorted(set(sobras) - set(removidos))
                print(f"Removidos no servidor: {len(removidos)}")
                for c in nao_removidos:
                    falhas.append(f"{c}: o servidor não confirmou a remoção")

        # estado final pela API
        if not falhas:
            final = cli.estado()["arquivos"]
            for c in sorted(local):
                if final.get(c) != local[c]:
                    falhas.append(f"{c}: o estado final do servidor não bate com o local")
            if args.remover_sobras:
                for c in sorted(set(final) - set(local)):
                    if not motivo_recusa(c):
                        falhas.append(f"{c}: sobra que continua no servidor")

        conferencia = "pulada (--sem-conferir)" if args.sem_conferir else "pulada (houve falha antes)"
        avisos = []
        if not args.sem_conferir and not falhas:
            print("Conferência pelas URLs públicas…")
            f_pub, avisos, (n_pag, n_rec) = conferir_publico(cli, url_secao, args.pasta, local, set(enviados))
            falhas += f_pub
            conferencia = (f"{n_pag} páginas e {n_rec} recursos pela URL pública, mais o 301 das pastas: "
                           + ("tudo igual" if not f_pub else f"{len(f_pub)} problema(s)"))

        sobras_restantes = len(sobras) - len(removidos)
        print()
        print("Resumo")
        print(f"  enviados:    {len(enviados)} arquivo(s) ({mb(bytes_total)} em {partes_total} parte(s))")
        print(f"  já iguais:   {iguais} arquivo(s)")
        print(f"  removidos:   {len(removidos)}"
              + (f" (sobras que ficaram no servidor: {sobras_restantes}; use --remover-sobras)"
                 if sobras_restantes and not args.remover_sobras else ""))
        print(f"  conferência: {conferencia}")
        print(f"  tempo:       {segundos(time.monotonic() - inicio)} ({cli.pedidos} pedidos HTTP)")
        for a in avisos:
            print(f"  aviso:       {a}")
        if falhas:
            print(f"  falhas:      {len(falhas)}")
            for x in falhas[:50]:
                print(f"    - {x}")
            if len(falhas) > 50:
                print(f"    … e mais {len(falhas) - 50}")
        else:
            print("  falhas:      nenhuma")
        print(f"Seção: {url_secao}")
        return 1 if falhas else 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(
        description="Envia a exportação pública da newsletter para a seção do WordPress (só o que falta ou mudou).")
    ap.add_argument("--pasta", required=True, help="pasta da exportação pública")
    ap.add_argument("--site", required=True,
                    help="endereço do WordPress (obrigatório; https://spacetoday.com.br para o site real)")
    ap.add_argument("--parte-kb", type=int, default=1024, help="tamanho de cada parte em KiB (padrão 1024)")
    ap.add_argument("--simular", action="store_true", help="só mostra o plano, sem POST")
    ap.add_argument("--remover-sobras", action="store_true",
                    help="apaga no servidor o que não existe mais na exportação")
    ap.add_argument("--remover-sobras-max", type=int, metavar="N",
                    help="aceita remover até N arquivos (padrão: max(50, 10%% dos arquivos do servidor))")
    ap.add_argument("--sem-conferir", action="store_true", help="pula a conferência pelas URLs públicas")
    ap.add_argument("--forcar", action="store_true", help="reenvia todos os arquivos, mesmo os iguais")
    ap.add_argument("--auth-arquivo", help="só para testes locais: arquivo com usuario:senha")
    args = ap.parse_args()
    signal.signal(signal.SIGTERM, _interrompido)
    try:
        return principal(args)
    except Parada as e:
        print(f"erro: {e.mensagem}", file=sys.stderr)
        if PROGRESSO["enviados"]:
            print(f"Até a parada: {PROGRESSO['enviados']} arquivo(s) enviado(s) ({mb(PROGRESSO['bytes'])}); "
                  "a capa da seção só vai quando tudo antes dela chegar. Rode de novo para retomar (o que já "
                  "chegou não é reenviado).", file=sys.stderr)
        return e.codigo
    except KeyboardInterrupt:
        print("\ninterrompido: rode de novo para retomar (o que já chegou não é reenviado)", file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main())
