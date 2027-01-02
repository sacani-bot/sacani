"""Formatação de transcrições: texto puro, SRT, VTT e com marcação de tempo."""

from __future__ import annotations

from typing import Iterable, Mapping, Sequence


def formatar_timestamp(segundos: float, *, separador_ms: str = ",") -> str:
    """`HH:MM:SS,mmm` (SRT) ou `HH:MM:SS.mmm` (VTT)."""
    if segundos is None or segundos < 0:
        segundos = 0.0
    total_ms = int(round(float(segundos) * 1000))
    ms, total_s = total_ms % 1000, total_ms // 1000
    return (f"{total_s // 3600:02d}:{(total_s // 60) % 60:02d}:"
            f"{total_s % 60:02d}{separador_ms}{ms:03d}")


def formatar_relogio(segundos: float) -> str:
    """Formato curto para a tela: `MM:SS` ou `H:MM:SS`."""
    if segundos is None or segundos < 0:
        segundos = 0.0
    total = int(round(float(segundos)))
    s, m, h = total % 60, (total // 60) % 60, total // 3600
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def rotulo_arquivo(segundos: float) -> str:
    """Trecho de nome de arquivo legível: `01m32s`."""
    total = int(round(max(0.0, float(segundos or 0.0))))
    return f"{total // 60:02d}m{total % 60:02d}s"


def _texto(seg: Mapping) -> str:
    return str(seg.get("texto") or seg.get("text") or "").strip()


def _inicio(seg: Mapping) -> float:
    return float(seg.get("inicio", seg.get("start", 0.0)) or 0.0)


def _fim(seg: Mapping) -> float:
    return float(seg.get("fim", seg.get("end", 0.0)) or 0.0)


def para_srt(segmentos: Sequence[Mapping]) -> str:
    linhas, indice = [], 0
    for seg in segmentos:
        texto = _texto(seg)
        if not texto:
            continue
        indice += 1
        linhas += [str(indice),
                   f"{formatar_timestamp(_inicio(seg))} --> {formatar_timestamp(_fim(seg))}",
                   texto, ""]
    return "\n".join(linhas)


def para_vtt(segmentos: Sequence[Mapping]) -> str:
    linhas = ["WEBVTT", ""]
    for seg in segmentos:
        texto = _texto(seg)
        if not texto:
            continue
        linhas += [f"{formatar_timestamp(_inicio(seg), separador_ms='.')} --> "
                   f"{formatar_timestamp(_fim(seg), separador_ms='.')}", texto, ""]
    return "\n".join(linhas)


def para_texto(segmentos: Sequence[Mapping], *, largura_paragrafo: int = 700) -> str:
    """Texto corrido, quebrado em parágrafos para leitura confortável."""
    paragrafos, atual, tamanho = [], [], 0
    for seg in segmentos:
        texto = _texto(seg)
        if not texto:
            continue
        atual.append(texto)
        tamanho += len(texto) + 1
        if tamanho >= largura_paragrafo and texto.endswith((".", "!", "?")):
            paragrafos.append(" ".join(atual))
            atual, tamanho = [], 0
    if atual:
        paragrafos.append(" ".join(atual))
    return "\n\n".join(paragrafos)


def para_texto_com_tempo(segmentos: Sequence[Mapping]) -> str:
    return "\n".join(f"[{formatar_relogio(_inicio(s))}] {_texto(s)}"
                     for s in segmentos if _texto(s))


def normalizar_segmentos(segmentos: Iterable[Mapping]) -> list[dict]:
    """Uniformiza chaves (`inicio`/`fim`/`texto`) e descarta falas vazias."""
    saida = []
    for seg in segmentos:
        texto = _texto(seg)
        if not texto:
            continue
        inicio = _inicio(seg)
        saida.append({"inicio": round(inicio, 3),
                      "fim": round(max(_fim(seg), inicio), 3),
                      "texto": texto})
    saida.sort(key=lambda s: s["inicio"])
    return saida
