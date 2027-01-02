"""Camada fina sobre ffmpeg/ffprobe: sondagem, extração de áudio e cortes."""

from __future__ import annotations

import json
import re
import subprocess
import unicodedata
from pathlib import Path

from .config import config

EXTENSOES_VIDEO = {".mp4", ".mkv", ".webm", ".mov", ".avi", ".m4v", ".flv", ".ts"}
EXTENSOES_AUDIO = {".m4a", ".mp3", ".opus", ".ogg", ".wav", ".aac", ".flac", ".webm"}


class ErroFFmpeg(RuntimeError):
    """ffmpeg ausente ou saiu com código de erro."""


def exigir_ffmpeg() -> str:
    caminho = config.ffmpeg
    if not caminho:
        raise ErroFFmpeg(
            "ffmpeg não encontrado. Ele vem junto com o aplicativo; se esta "
            "mensagem aparecer, a preparação ainda não terminou."
        )
    return caminho


def executar(cmd: list[str], *, timeout: float | None = None) -> subprocess.CompletedProcess:
    processo = subprocess.run(cmd, capture_output=True, text=True,
                              encoding="utf-8", errors="replace",
                              timeout=timeout, check=False)
    if processo.returncode != 0:
        cauda = (processo.stderr or "").strip().splitlines()[-6:]
        raise ErroFFmpeg(f"{Path(cmd[0]).name} falhou "
                         f"(código {processo.returncode}): " + " | ".join(cauda))
    return processo


# --------------------------------------------------------------- sondagem ---

_RE_DURACAO = re.compile(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)")
_RE_STREAM_VIDEO = re.compile(r"Stream #\d+:\d+.*?: Video:")
_RE_STREAM_AUDIO = re.compile(r"Stream #\d+:\d+.*?: Audio:")
_RE_RESOLUCAO = re.compile(r"Video:.*?(\d{2,5})x(\d{2,5})")
_RE_CAPA = re.compile(r"Video:.*attached pic")


def _sondar_com_ffmpeg(caminho: Path, info: dict) -> dict:
    """Sondagem sem ffprobe: o próprio ffmpeg descreve o arquivo no stderr.

    Vale quando o ffmpeg veio empacotado por pip, que não inclui o ffprobe.
    """
    ffmpeg = config.ffmpeg
    if not ffmpeg:
        return info
    try:
        processo = subprocess.run([ffmpeg, "-hide_banner", "-i", str(caminho)],
                                  capture_output=True, text=True,
                                  encoding="utf-8", errors="replace", timeout=120)
    except (OSError, subprocess.TimeoutExpired):
        return info

    # descrever um arquivo sem gerar saída faz o ffmpeg sair com erro: normal
    texto = processo.stderr or ""

    duracao = _RE_DURACAO.search(texto)
    if duracao:
        h, m, seg = duracao.groups()
        info["duracao"] = int(h) * 3600 + int(m) * 60 + float(seg)

    for linha in texto.splitlines():
        if _RE_STREAM_VIDEO.search(linha) and not _RE_CAPA.search(linha):
            info["tem_video"] = True
            medidas = _RE_RESOLUCAO.search(linha)
            if medidas:
                info["largura"], info["altura"] = (int(v) for v in medidas.groups())
        elif _RE_STREAM_AUDIO.search(linha):
            info["tem_audio"] = True
    return info


def sondar(caminho: Path) -> dict:
    """Duração, trilhas presentes e resolução do arquivo."""
    info: dict = {"duracao": 0.0, "tem_video": False, "tem_audio": False,
                  "largura": None, "altura": None,
                  "tamanho": caminho.stat().st_size if caminho.exists() else 0}
    if not caminho.exists():
        return info
    if not config.ffprobe:
        return _sondar_com_ffmpeg(caminho, info)

    try:
        dados = json.loads(executar([
            config.ffprobe, "-v", "error", "-print_format", "json",
            "-show_format", "-show_streams", str(caminho)], timeout=60).stdout or "{}")
    except (ErroFFmpeg, json.JSONDecodeError, subprocess.TimeoutExpired):
        return _sondar_com_ffmpeg(caminho, info)

    try:
        info["duracao"] = float(dados.get("format", {}).get("duration") or 0.0)
    except (TypeError, ValueError):
        pass
    for stream in dados.get("streams", []):
        if (stream.get("codec_type") == "video"
                and stream.get("disposition", {}).get("attached_pic", 0) != 1):
            info["tem_video"] = True
            info["largura"], info["altura"] = stream.get("width"), stream.get("height")
        elif stream.get("codec_type") == "audio":
            info["tem_audio"] = True
    return info


def extrair_audio_para_transcricao(origem: Path, destino: Path) -> Path:
    """WAV 16 kHz mono — o formato que o Whisper consome nativamente."""
    ffmpeg = exigir_ffmpeg()
    destino.parent.mkdir(parents=True, exist_ok=True)
    executar([ffmpeg, "-y", "-loglevel", "error", "-i", str(origem),
              "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(destino)])
    return destino


# ----------------------------------------------------------------- cortes ---


def montar_comando_corte(ffmpeg: str, origem: Path, destino: Path,
                         inicio: float, fim: float, *, recodificar: bool = True,
                         tem_video: bool = True, tem_audio: bool = True) -> list[str]:
    """Comando de corte, separado da execução para poder ser testado.

    `-ss` antes de `-i` faz a busca rápida por keyframe; ao recodificar, um
    segundo `-ss` depois da entrada acerta o tempo exato pedido.
    """
    duracao = max(0.05, float(fim) - float(inicio))
    cmd = [ffmpeg, "-y", "-loglevel", "error"]

    if recodificar:
        busca_bruta = max(0.0, float(inicio) - 5.0)
        ajuste = float(inicio) - busca_bruta
        cmd += ["-ss", f"{busca_bruta:.3f}", "-i", str(origem)]
        if ajuste > 0.001:
            cmd += ["-ss", f"{ajuste:.3f}"]
        cmd += ["-t", f"{duracao:.3f}"]
        cmd += (["-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                 "-pix_fmt", "yuv420p", "-force_key_frames", "expr:gte(t,0)"]
                if tem_video else ["-vn"])
        cmd += ["-c:a", "aac", "-b:a", "192k"] if tem_audio else ["-an"]
    else:
        cmd += ["-ss", f"{float(inicio):.3f}", "-i", str(origem),
                "-t", f"{duracao:.3f}", "-c", "copy", "-avoid_negative_ts", "make_zero"]

    return cmd + ["-movflags", "+faststart", str(destino)]


def cortar(origem: Path, destino: Path, inicio: float, fim: float, *,
           recodificar: bool | None = None, tem_video: bool | None = None,
           tem_audio: bool | None = None) -> Path:
    ffmpeg = exigir_ffmpeg()
    destino.parent.mkdir(parents=True, exist_ok=True)
    if tem_video is None or tem_audio is None:
        info = sondar(origem)
        tem_video = info["tem_video"] if tem_video is None else tem_video
        tem_audio = info["tem_audio"] if tem_audio is None else tem_audio
    executar(montar_comando_corte(
        ffmpeg, origem, destino, inicio, fim,
        recodificar=config.recodificar_cortes if recodificar is None else recodificar,
        tem_video=bool(tem_video), tem_audio=bool(tem_audio)), timeout=1800)
    return destino


# Mantém só o que é seguro em qualquer sistema de arquivos; o resto vira hífen.
_RE_INSEGURO = re.compile(r"[^A-Za-z0-9.()\[\]-]+")
_RESERVADOS_WINDOWS = {"CON", "PRN", "AUX", "NUL",
                       *(f"COM{i}" for i in range(1, 10)),
                       *(f"LPT{i}" for i in range(1, 10))}


def nome_seguro(texto: str, *, limite: int = 60) -> str:
    """Nome de arquivo previsível e portátil, Windows inclusive."""
    texto = unicodedata.normalize("NFKD", texto or "")
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    texto = re.sub(r"-{2,}", "-", _RE_INSEGURO.sub("-", texto)).strip("-. ")
    if len(texto) > limite:
        texto = texto[:limite].rsplit("-", 1)[0] or texto[:limite]
    if texto.upper().split(".")[0] in _RESERVADOS_WINDOWS:
        texto = f"_{texto}"
    return texto or "arquivo"
