"""Download do YouTube via yt-dlp, nos quatro modos oferecidos."""

from __future__ import annotations

import re
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from .config import config
from .midia import nome_seguro

MODOS = ("transcricao", "audio", "video", "ambos")

_RE_URL_YOUTUBE = re.compile(
    r"^https?://(?:www\.|m\.|music\.)?"
    r"(?:youtube\.com/(?:watch\?|shorts/|live/|embed/|v/)|youtu\.be/)",
    re.IGNORECASE,
)


class PrecisaLogin(RuntimeError):
    """O YouTube exigiu uma sessão autenticada para este vídeo."""


class ErroDownload(RuntimeError):
    pass


class DownloadCancelado(RuntimeError):
    pass


@dataclass
class ResultadoDownload:
    caminho: Path
    titulo: str
    duracao: float
    canal: str
    id_video: str
    url_thumb: str
    tem_video: bool
    tem_audio: bool
    extensao: str


def url_valida(url: str) -> bool:
    return bool(_RE_URL_YOUTUBE.match((url or "").strip()))


def _importar_ytdlp():
    try:
        import yt_dlp
    except ImportError as exc:  # pragma: no cover - dependência declarada
        raise ErroDownload("yt-dlp não instalado.") from exc
    return yt_dlp


# ---------------------------------------------------------------------------
# Contornos
# ---------------------------------------------------------------------------

# O YouTube recusa pedidos que considera automatizados, com HTTP 403 na mídia
# ou com "Sign in to confirm you're not a bot". O que resolve é pedir o vídeo
# por outro cliente de player, ou apresentar os cookies do navegador de quem
# está assistindo.
#
# A ordem abaixo vem de medição, não de palpite: em janeiro de 2027, o cliente
# padrão do yt-dlp e o `android_vr` passavam, enquanto `tv_simply`,
# `tv_downgraded`, `mweb`, `ios`, `android` e `web_embedded` eram barrados,
# `tv` batia em DRM e `web_safari` não oferecia formato. Clientes barrados à
# frente dos que funcionam só gastam tempo e aumentam a chance de bloqueio.

NAVEGADORES = ("chrome", "safari", "edge", "firefox", "brave", "chromium", "opera")

# Onde cada navegador guarda o perfil, por sistema. Serve só para não tentar
# cookies de navegador que não está instalado.
_PERFIS = {
    "darwin": {"chrome": "Library/Application Support/Google/Chrome",
               "safari": "Library/Safari", "edge": "Library/Application Support/Microsoft Edge",
               "firefox": "Library/Application Support/Firefox",
               "brave": "Library/Application Support/BraveSoftware/Brave-Browser",
               "chromium": "Library/Application Support/Chromium",
               "opera": "Library/Application Support/com.operasoftware.Opera"},
    "win32": {"chrome": "AppData/Local/Google/Chrome/User Data",
              "edge": "AppData/Local/Microsoft/Edge/User Data",
              "firefox": "AppData/Roaming/Mozilla/Firefox",
              "brave": "AppData/Local/BraveSoftware/Brave-Browser/User Data",
              "chromium": "AppData/Local/Chromium/User Data",
              "opera": "AppData/Roaming/Opera Software/Opera Stable"},
    "linux": {"chrome": ".config/google-chrome", "firefox": ".mozilla/firefox",
              "brave": ".config/BraveSoftware/Brave-Browser",
              "chromium": ".config/chromium", "opera": ".config/opera"},
}


def _navegador_instalado(navegador: str) -> bool:
    chave = sys.platform if sys.platform in _PERFIS else "linux"
    caminho = _PERFIS[chave].get(navegador)
    return bool(caminho) and (Path.home() / caminho).exists()


def arquivo_de_cookies() -> Path | None:
    """Cookies que o usuário colou na própria tela do aplicativo."""
    from . import cookies

    return cookies.usavel()


def _estrategias(usar_cookies: bool = True):
    """(rótulo, opções extras) para cada tentativa, em ordem de preferência."""
    yield "", {}
    yield "cliente de realidade virtual", {
        "extractor_args": {"youtube": {"player_client": ["android_vr"]}}}
    if usar_cookies and (arquivo := arquivo_de_cookies()):
        # antes dos cookies do navegador: este não depende de banco destravado
        yield "arquivo de cookies", {"cookiefile": str(arquivo)}
    if usar_cookies:
        for navegador in NAVEGADORES:
            if not _navegador_instalado(navegador):
                continue
            yield f"cookies do {navegador.capitalize()}", {
                "cookiesfrombrowser": (navegador,)}
    # último recurso: clientes que já funcionaram no passado e podem voltar
    yield "outros clientes", {
        "extractor_args": {"youtube": {"player_client": ["tv_simply", "mweb", "ios"]}}}


_RE_ANSI = re.compile(r"\x1b\[[0-9;]*m")
_RE_ERRO_REPETIDO = re.compile(r"^(?:ERROR:\s*)+", re.IGNORECASE)


def limpar_mensagem(erro: object) -> str:
    """Tira as cores do terminal e os "ERROR: ERROR:" que o yt-dlp empilha."""
    texto = _RE_ANSI.sub("", str(erro)).strip()
    return _RE_ERRO_REPETIDO.sub("", texto).strip()


def _falha_do_plano_b(erro: Exception) -> bool:
    """A tentativa falhou por causa da própria tentativa, não do vídeo.

    Ler os cookies do navegador é um plano B. Quando ele falha — e falha quase
    sempre, porque o banco do Chrome fica travado enquanto o Chrome está
    aberto, e o navegador está aberto justamente para usar este aplicativo —
    isso não diz nada sobre o vídeo. Antes dizia: o erro passava por recusa
    definitiva, abortava a busca e ainda aparecia como a explicação final.
    """
    texto = limpar_mensagem(erro).lower()
    return any(marca in texto for marca in (
        "cookie", "keyring", "unsupported browser", "browser",
        "could not copy", "could not find", "no such file or directory",
        "permission denied", "operation not permitted", "locked",
    ))


def _erro_mais_util(erros: list[tuple[str, Exception]]) -> Exception | None:
    """A recusa do YouTube vale mais que a falha de um caminho alternativo.

    A escolha é pela origem do erro, não pelo texto dele: antes era por texto,
    e bastou o yt-dlp dizer "cookie database" em vez de "cookies database"
    para a mensagem errada voltar a ganhar.
    """
    for rotulo, erro in erros:
        if "cookies" not in rotulo and not _falha_do_plano_b(erro):
            return erro
    for _, erro in erros:
        if not _falha_do_plano_b(erro):
            return erro
    return erros[0][1] if erros else None


def _esperar_se_excesso(erro: Exception) -> bool:
    """429 é excesso de pedidos, não recusa: espera e deixa tentar de novo."""
    if "429" in str(erro) or "too many requests" in str(erro).lower():
        time.sleep(4.0)
        return True
    return False


def e_recusa_por_login(erro: object) -> bool:
    texto = limpar_mensagem(erro).lower()
    return ("sign in to confirm" in texto or "not a bot" in texto
            or "confirm you" in texto and "bot" in texto
            or "login required" in texto or "age-restricted" in texto
            or "private video" in texto and "sign in" in texto)


MENSAGEM_LOGIN = (
    "O YouTube está pedindo login para liberar este vídeo — acontece de vez em "
    "quando, e não é defeito do aplicativo nem do seu computador. A solução é "
    "dar a ele os cookies de uma sessão sua já conectada. Abra 'Opções "
    "avançadas' aqui na tela, em 'Cookies do YouTube', que o passo a passo "
    "está lá: são dois minutos, e vale para todos os vídeos seguintes."
)


def _vale_tentar_de_novo(erro: Exception) -> bool:
    """Só insiste quando o erro tem cara de recusa do YouTube."""
    texto = str(erro).lower()
    return any(marca in texto for marca in (
        "403", "forbidden", "unable to download video data",
        "sign in to confirm", "not a bot", "player response", "nsig",
        "unable to extract", "precondition check failed", "failed to extract",
        "429", "too many requests",
    ))


def _opcoes_base() -> dict:
    return {
        "quiet": True, "no_warnings": True, "noplaylist": True,
        "retries": 5, "fragment_retries": 5, "extractor_retries": 3,
    }


# ---------------------------------------------------------------------------
# Metadados
# ---------------------------------------------------------------------------


def obter_info_bruta(url: str) -> dict:
    """Resposta completa do yt-dlp, incluindo as faixas de legenda."""
    if not url_valida(url):
        raise ErroDownload("URL inválida: informe um link do YouTube.")
    yt_dlp = _importar_ytdlp()
    opcoes = {**_opcoes_base(), "skip_download": True}

    erros: list[tuple[str, Exception]] = []
    info = None
    for rotulo, extras in _estrategias():
        try:
            with yt_dlp.YoutubeDL({**opcoes, **extras}) as ydl:
                info = ydl.extract_info(url, download=False)
            break
        except Exception as exc:
            erros.append((rotulo, exc))
            _esperar_se_excesso(exc)
            # falhou o plano B, não o vídeo: segue para o caminho seguinte
            if _falha_do_plano_b(exc):
                continue
            if e_recusa_por_login(exc):
                raise PrecisaLogin(MENSAGEM_LOGIN) from exc
            if not _vale_tentar_de_novo(exc):
                raise ErroDownload(
                    f"Não consegui ler o vídeo: {limpar_mensagem(exc)}") from exc
    if info is None:
        melhor = _erro_mais_util(erros)
        if e_recusa_por_login(melhor):
            raise PrecisaLogin(MENSAGEM_LOGIN) from melhor
        raise ErroDownload(
            "Não consegui ler o vídeo, mesmo tentando outros caminhos: "
            f"{limpar_mensagem(melhor)}") from melhor

    if info.get("_type") == "playlist":
        entradas = info.get("entries") or []
        if not entradas:
            raise ErroDownload("Playlist vazia.")
        info = entradas[0]
    return info


def obter_info(url: str) -> dict:
    """Metadados enxutos — alimenta a pré-visualização da interface."""
    info = obter_info_bruta(url)
    legendas = sorted(set(info.get("subtitles") or {})
                      | set(info.get("automatic_captions") or {}))
    return {
        "tem_legendas": bool(legendas),
        "idiomas_legenda": legendas[:8],
        "id": info.get("id") or "",
        "titulo": info.get("title") or "Vídeo sem título",
        "canal": info.get("uploader") or info.get("channel") or "",
        "duracao": float(info.get("duration") or 0.0),
        "thumb": info.get("thumbnail") or "",
        "visualizacoes": info.get("view_count"),
        "resolucoes": sorted({f["height"] for f in (info.get("formats") or [])
                              if f.get("height") and f.get("vcodec") not in (None, "none")},
                             reverse=True),
    }


# ---------------------------------------------------------------------------
# Download
# ---------------------------------------------------------------------------


def _seletor_formato(modo: str, altura_max: int | None, tem_ffmpeg: bool = True) -> str:
    """Seletor de formato do yt-dlp para cada modo.

    Sem ffmpeg não há como juntar trilhas separadas, e o yt-dlp aborta em vez
    de escolher outra coisa — por isso pedimos só formatos que já vêm prontos
    num arquivo só, o que limita a qualidade mas funciona.
    """
    limite = f"[height<={altura_max}]" if altura_max else ""
    if modo == "audio":
        return "bestaudio[ext=m4a]/bestaudio/best"
    if modo == "video":
        return f"bestvideo{limite}/best{limite}/best"
    if not tem_ffmpeg:
        return f"best[ext=mp4]{limite}/best{limite}/best"
    return f"bestvideo{limite}+bestaudio/best{limite}/best"


def baixar(url: str, destino: Path, *, modo: str = "ambos",
           altura_max: int | None = None,
           ao_progredir: Callable[[float, str], None] | None = None,
           cancelado: Callable[[], bool] | None = None) -> ResultadoDownload:
    """Baixa o vídeo em `destino` e devolve o arquivo final produzido."""
    if modo not in MODOS or modo == "transcricao":
        raise ErroDownload(f"Modo inválido para download: {modo!r}.")
    if not url_valida(url):
        raise ErroDownload("URL inválida: informe um link do YouTube.")

    yt_dlp = _importar_ytdlp()
    destino.mkdir(parents=True, exist_ok=True)
    produzidos: list[Path] = []

    def hook(evento: dict) -> None:
        if cancelado and cancelado():
            raise DownloadCancelado("Download cancelado pelo usuário.")
        if evento.get("status") == "downloading" and ao_progredir:
            baixado = evento.get("downloaded_bytes") or 0
            total = evento.get("total_bytes") or evento.get("total_bytes_estimate") or 0
            pct = (baixado / total * 100.0) if total else 0.0
            velocidade = evento.get("speed") or 0
            detalhe = f"{pct:.0f}%"
            if velocidade:
                detalhe += f" · {velocidade / 1_048_576:.1f} MB/s"
            ao_progredir(min(pct, 99.0), detalhe)
        elif evento.get("status") == "finished":
            if evento.get("filename"):
                produzidos.append(Path(evento["filename"]))
            if ao_progredir:
                ao_progredir(100.0, "download concluído, finalizando arquivo…")

    def hook_pos(evento: dict) -> None:
        if cancelado and cancelado():
            raise DownloadCancelado("Download cancelado pelo usuário.")
        if evento.get("status") == "finished":
            caminho = (evento.get("info_dict") or {}).get("filepath")
            if caminho:
                produzidos.append(Path(caminho))

    opcoes: dict = {
        **_opcoes_base(),
        "outtmpl": str(destino / "%(title).80B [%(id)s].%(ext)s"),
        "format": _seletor_formato(modo, altura_max, config.tem_ffmpeg),
        "progress_hooks": [hook], "postprocessor_hooks": [hook_pos],
        "restrictfilenames": True, "windowsfilenames": True,
        "continuedl": True, "overwrites": True,
    }
    if modo == "audio" and config.tem_ffmpeg:
        opcoes["postprocessors"] = [{"key": "FFmpegExtractAudio",
                                     "preferredcodec": "m4a", "preferredquality": "0"}]
    elif modo == "ambos" and config.tem_ffmpeg:
        opcoes["merge_output_format"] = "mp4"

    info, erros, tentados = None, [], []
    for rotulo, extras in _estrategias():
        tentados.append(rotulo or "caminho normal")
        if rotulo and ao_progredir:
            ao_progredir(0.0, f"o YouTube recusou; tentando com {rotulo}…")
        try:
            produzidos.clear()
            with yt_dlp.YoutubeDL({**opcoes, **extras}) as ydl:
                info = ydl.extract_info(url, download=True)
            break
        except DownloadCancelado:
            raise
        except Exception as exc:
            erros.append((rotulo, exc))
            _esperar_se_excesso(exc)
            # falhou o plano B, não o vídeo: segue para o caminho seguinte
            if _falha_do_plano_b(exc):
                continue
            if e_recusa_por_login(exc):
                raise PrecisaLogin(MENSAGEM_LOGIN) from exc
            if not _vale_tentar_de_novo(exc):
                raise ErroDownload(
                    f"Falha ao baixar: {limpar_mensagem(exc)}") from exc

    if info is None:
        if e_recusa_por_login(_erro_mais_util(erros)):
            raise PrecisaLogin(MENSAGEM_LOGIN) from _erro_mais_util(erros)
        raise ErroDownload(
            f"O YouTube recusou este vídeo nas {len(tentados)} tentativas que fiz. "
            f"Duas saídas: abrir o vídeo no navegador, entrar na sua conta, assistir "
            f"alguns segundos e tentar de novo aqui; ou, se insistir, instalar no "
            f"navegador uma extensão de exportar cookies, salvar o arquivo como "
            f"cookies.txt em {config.dir_dados.parent} e tentar outra vez. "
            f"O modo 'Só a transcrição' costuma funcionar mesmo quando o download "
            f"falha. Último erro: {limpar_mensagem(_erro_mais_util(erros))}"
        ) from _erro_mais_util(erros)

    if info.get("_type") == "playlist":
        info = (info.get("entries") or [{}])[0]

    arquivo = _escolher_arquivo_final(info, produzidos, destino)
    if arquivo is None:
        raise ErroDownload("O download terminou mas nenhum arquivo foi encontrado.")

    from .midia import sondar

    sonda = sondar(arquivo)
    return ResultadoDownload(
        caminho=arquivo,
        titulo=info.get("title") or arquivo.stem,
        duracao=float(info.get("duration") or sonda["duracao"] or 0.0),
        canal=info.get("uploader") or info.get("channel") or "",
        id_video=info.get("id") or "",
        url_thumb=info.get("thumbnail") or "",
        tem_video=sonda["tem_video"] or (modo != "audio"
                                         and arquivo.suffix.lower() != ".m4a"),
        tem_audio=sonda["tem_audio"] or modo == "audio",
        extensao=arquivo.suffix.lstrip("."),
    )


def _escolher_arquivo_final(info: dict, produzidos: list[Path],
                            destino: Path) -> Path | None:
    """O arquivo que interessa é o pós-processado, não os fragmentos."""
    candidatos: list[Path] = []
    for item in info.get("requested_downloads") or []:
        if item.get("filepath"):
            candidatos.append(Path(item["filepath"]))
    if info.get("filepath"):
        candidatos.append(Path(info["filepath"]))
    # hooks de pós-processamento vêm depois dos de download: mais confiáveis
    candidatos += list(reversed(produzidos))
    candidatos += sorted((p for p in destino.glob("*")
                          if p.is_file() and not p.name.endswith(".part")),
                         key=lambda p: p.stat().st_mtime, reverse=True)

    vistos: set[Path] = set()
    for caminho in candidatos:
        if caminho in vistos:
            continue
        vistos.add(caminho)
        if caminho.exists() and caminho.stat().st_size > 0:
            return caminho
    return None


def renomear_para_titulo(arquivo: Path, titulo: str, prefixo: str = "") -> Path:
    """Renomeia o arquivo final para um nome legível baseado no título."""
    base = nome_seguro(titulo) or arquivo.stem
    novo = arquivo.with_name(f"{prefixo}{base}{arquivo.suffix}")
    contador = 2
    while novo.exists() and novo != arquivo:
        novo = arquivo.with_name(f"{prefixo}{base}-{contador}{arquivo.suffix}")
        contador += 1
    if novo == arquivo:
        return arquivo
    try:
        arquivo.rename(novo)
    except OSError:
        return arquivo
    return novo
