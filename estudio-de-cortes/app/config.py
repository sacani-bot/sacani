"""Configuração, lida de variáveis de ambiente com padrões sensatos."""

from __future__ import annotations

import importlib.util
import os
import shutil
from dataclasses import dataclass, field
from pathlib import Path

_NAO_PROCURADO = object()
_CACHE_FFMPEG = _NAO_PROCURADO


def _env_int(nome: str, padrao: int) -> int:
    try:
        return int(os.environ.get(nome, "").strip() or padrao)
    except ValueError:
        return padrao


def _env_float(nome: str, padrao: float) -> float:
    try:
        return float(os.environ.get(nome, "").strip() or padrao)
    except ValueError:
        return padrao


def _env_bool(nome: str, padrao: bool) -> bool:
    bruto = os.environ.get(nome, "").strip().lower()
    return padrao if not bruto else bruto in {"1", "true", "sim", "yes", "on"}


@dataclass
class Config:
    dir_dados: Path = field(
        default_factory=lambda: Path(
            os.environ.get("YTC_DIR_DADOS", "").strip() or (Path.cwd() / "data")
        ).expanduser().resolve()
    )

    modelo_whisper: str = os.environ.get("YTC_MODELO_WHISPER", "small").strip() or "small"
    device_whisper: str = os.environ.get("YTC_DEVICE_WHISPER", "auto").strip() or "auto"
    compute_type_whisper: str = (
        os.environ.get("YTC_COMPUTE_TYPE_WHISPER", "").strip() or "default"
    )

    # O pedido original: cortes "de 1 minuto a 30 segundos".
    duracao_min_corte: float = _env_float("YTC_CORTE_MIN", 30.0)
    duracao_max_corte: float = _env_float("YTC_CORTE_MAX", 60.0)
    qtd_cortes_padrao: int = _env_int("YTC_QTD_CORTES", 8)

    modelo_anthropic: str = (
        os.environ.get("YTC_MODELO_ANTHROPIC", "").strip() or "claude-opus-5"
    )
    workers: int = _env_int("YTC_WORKERS", 2)
    recodificar_cortes: bool = _env_bool("YTC_RECODIFICAR_CORTES", True)

    def __post_init__(self) -> None:
        self.dir_dados.mkdir(parents=True, exist_ok=True)
        if self.duracao_min_corte > self.duracao_max_corte:
            self.duracao_min_corte, self.duracao_max_corte = (
                self.duracao_max_corte, self.duracao_min_corte)

    # -- capacidades -------------------------------------------------------

    @property
    def ffmpeg(self) -> str | None:
        """ffmpeg do sistema; na falta dele, o que veio por pip."""
        do_sistema = shutil.which(os.environ.get("YTC_FFMPEG", "").strip() or "ffmpeg")
        return do_sistema or self._ffmpeg_empacotado()

    @staticmethod
    def _ffmpeg_empacotado() -> str | None:
        global _CACHE_FFMPEG
        if _CACHE_FFMPEG is not _NAO_PROCURADO:
            return _CACHE_FFMPEG
        if importlib.util.find_spec("imageio_ffmpeg") is None:
            _CACHE_FFMPEG = None
            return None
        try:
            import imageio_ffmpeg

            caminho = imageio_ffmpeg.get_ffmpeg_exe()
            _CACHE_FFMPEG = caminho if caminho and Path(caminho).exists() else None
        except Exception:
            _CACHE_FFMPEG = None
        return _CACHE_FFMPEG

    @property
    def ffprobe(self) -> str | None:
        """Opcional: sem ele, a sondagem é feita com o próprio ffmpeg."""
        return shutil.which(os.environ.get("YTC_FFPROBE", "").strip() or "ffprobe")

    @property
    def tem_ffmpeg(self) -> bool:
        return self.ffmpeg is not None

    @property
    def tem_whisper(self) -> bool:
        """Sem carregar o motor: importar faster_whisper custa mais de 10 s."""
        return importlib.util.find_spec("faster_whisper") is not None

    @property
    def tem_ia(self) -> bool:
        from . import segredos

        return bool(segredos.obter_chave()) and importlib.util.find_spec("anthropic") is not None

    def dir_job(self, id_job: str) -> Path:
        return self.dir_dados / id_job


config = Config()
