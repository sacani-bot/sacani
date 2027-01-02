"""Transcrição de áudio com faster-whisper — local, sem chave de API."""

from __future__ import annotations

import threading
from pathlib import Path
from typing import Callable

from .config import config
from .legendas import normalizar_segmentos

# Modelos custam centenas de MB para carregar: reaproveita entre jobs.
_cache_modelos: dict[tuple[str, str, str], object] = {}
_trava_modelo = threading.Lock()

TAMANHOS = ("tiny", "base", "small", "medium", "large-v3")


class ErroTranscricao(RuntimeError):
    pass


class TranscricaoCancelada(RuntimeError):
    pass


def disponivel() -> bool:
    return config.tem_whisper


def _melhor_device(compute_type: str) -> tuple[str, str]:
    """GPU quando houver; senão CPU com int8, o melhor custo/benefício."""
    try:
        import ctranslate2

        if ctranslate2.get_cuda_device_count() > 0:
            return "cuda", (compute_type if compute_type != "default" else "float16")
    except Exception:
        pass
    return "cpu", (compute_type if compute_type != "default" else "int8")


def _carregar_modelo(tamanho: str, device: str, compute_type: str):
    try:
        from faster_whisper import WhisperModel
    except ImportError as exc:
        raise ErroTranscricao(
            "O motor de transcrição ainda não terminou de ser preparado."
        ) from exc

    chave = (tamanho, device, compute_type)
    with _trava_modelo:
        if chave not in _cache_modelos:
            try:
                _cache_modelos[chave] = WhisperModel(tamanho, device=device,
                                                     compute_type=compute_type)
            except Exception as exc:
                raise ErroTranscricao(
                    f"Não consegui carregar o modelo {tamanho!r}: {exc}") from exc
    return _cache_modelos[chave]


def transcrever(audio: Path, *, tamanho: str | None = None, idioma: str | None = None,
                duracao_total: float | None = None,
                ao_progredir: Callable[[float, str], None] | None = None,
                cancelado: Callable[[], bool] | None = None) -> dict:
    """Transcreve `audio` e devolve idioma detectado e segmentos com tempo."""
    if not audio.exists():
        raise ErroTranscricao(f"Arquivo de áudio não encontrado: {audio}")

    tamanho = tamanho or config.modelo_whisper
    device, compute_type = (config.device_whisper, config.compute_type_whisper)
    if device == "auto":
        device, compute_type = _melhor_device(compute_type)

    if ao_progredir:
        ao_progredir(0.0, f"carregando o modelo {tamanho} ({device})…")
    modelo = _carregar_modelo(tamanho, device, compute_type)

    idioma_forcado = None if not idioma or idioma == "auto" else idioma
    try:
        segmentos_iter, info = modelo.transcribe(
            str(audio), language=idioma_forcado, beam_size=5,
            vad_filter=True,                      # descarta silêncio: tempos melhores
            vad_parameters={"min_silence_duration_ms": 500},
            condition_on_previous_text=False,     # evita loops de repetição
        )
    except TypeError as exc:
        # PyAV velho: o faster-whisper chama av.open() com argumentos que a
        # versão antiga não conhece. Sem esta tradução o usuário lê
        # "open() got an unexpected keyword argument" e não tem o que fazer.
        if "metadata_errors" in str(exc) or "unexpected keyword" in str(exc):
            raise ErroTranscricao(
                "O componente de áudio da transcrição está desatualizado nesta "
                "máquina. Feche o aplicativo e abra de novo: ele se atualiza "
                "sozinho. Enquanto isso, o modo 'Só a transcrição' usa as "
                "legendas do YouTube e não depende deste componente.") from exc
        raise ErroTranscricao(f"Falha ao transcrever: {exc}") from exc
    except Exception as exc:
        raise ErroTranscricao(f"Falha ao transcrever: {exc}") from exc

    total = duracao_total or float(getattr(info, "duration", 0.0) or 0.0)
    segmentos: list[dict] = []
    for seg in segmentos_iter:
        if cancelado and cancelado():
            raise TranscricaoCancelada("Transcrição cancelada pelo usuário.")
        texto = (seg.text or "").strip()
        if texto:
            segmentos.append({"inicio": float(seg.start), "fim": float(seg.end),
                              "texto": texto})
        if ao_progredir and total > 0:
            ao_progredir(min(float(seg.end) / total * 100.0, 99.0),
                         f"{len(segmentos)} falas transcritas")

    if ao_progredir:
        ao_progredir(100.0, f"{len(segmentos)} falas transcritas")

    return {
        "idioma": getattr(info, "language", idioma_forcado or "") or "",
        "confianca_idioma": round(float(getattr(info, "language_probability", 0.0) or 0.0), 3),
        "duracao": round(total, 2), "modelo": f"Whisper {tamanho} (local)",
        "origem": "whisper", "segmentos": normalizar_segmentos(segmentos),
    }
