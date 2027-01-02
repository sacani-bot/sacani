"""Download do YouTube via yt-dlp, nos quatro modos oferecidos."""

from __future__ import annotations

import re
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


def _estrategias(usar_cookies: bool = True):
    """(rótulo, opções extras) para cada tentativa, em ordem de preferência."""
    yield "", {}
    yield "cliente de realidade virtual", {
        "extractor_args": {"youtube": {"player_client": ["android_vr"]}}}
    if usar_cookies:
        for navegador in NAVEGADORES:
            yield f"cookies do {navegador.capitalize()}", {
                "cookiesfrombrowser": (navegador,)}
    # último recurso: clientes que já funcionaram no passado e podem voltar
    yield "outros clientes", {
        "extractor_args": {"youtube": {"player_client": ["tv_simply", "mweb", "ios"]}}}


def _vale_tentar_de_novo(erro: Exception) -> bool:
    """Só insiste quando o erro tem cara de recusa do YouTube."""
    texto = str(erro).lower()
    return any(marca in texto for marca in (
        "403", "forbidden", "unable to download video data",
        "sign in to confirm", "not a bot", "player response", "nsig",
        "unable to extract", "precondition check failed", "failed to extract",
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

    ultimo_erro: Exception | None = None
    info = None
    for _, extras in _estrategias():
        try:
            with yt_dlp.YoutubeDL({**opcoes, **extras}) as ydl:
                info = ydl.extract_info(url, download=False)
            break
        except Exception as exc:
            ultimo_erro = exc
            if not _vale_tentar_de_novo(exc):
                raise ErroDownload(f"Não consegui ler o vídeo: {exc}") from exc
    if info is None:
        raise ErroDownload(
            f"Não consegui ler o vídeo, mesmo tentando outros caminhos: {ultimo_erro}"
        ) from ultimo_erro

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

    info, ultimo_erro, tentados = None, None, []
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
            ultimo_erro = exc
            if not _vale_tentar_de_novo(exc):
                raise ErroDownload(f"Falha ao baixar: {exc}") from exc

    if info is None:
        raise ErroDownload(
            f"O YouTube recusou este vídeo nas {len(tentados)} tentativas que fiz "
            f"({', '.join(tentados)}). Costuma resolver abrir o vídeo no Chrome ou "
            f"no Safari, entrar na sua conta, assistir alguns segundos e tentar de "
            f"novo aqui. Último erro: {ultimo_erro}"
        ) from ultimo_erro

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
