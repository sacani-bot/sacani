"""Transcrição direto das legendas do YouTube, sem baixar o vídeo.

O YouTube gera legendas automáticas para praticamente todo vídeo falado, e elas
são servidas por um endereço diferente do que entrega a mídia. Isso importa por
dois motivos: é instantâneo, e escapa das recusas que atingem os arquivos de
mídia. Sem legenda alguma, o programa cai no caminho antigo: baixa só o áudio e
transcreve localmente.
"""

from __future__ import annotations

import html
import json
import re
import time
from typing import Iterable, Sequence

from .legendas import normalizar_segmentos

IDIOMAS_PREFERIDOS = ("pt-BR", "pt-PT", "pt", "en-US", "en-GB", "en", "es")
# A família decide antes da variante: todo português antes de todo inglês.
FAMILIAS_PREFERIDAS = ("pt", "en", "es")
FORMATOS = ("json3", "srv3", "srv1", "vtt")


class SemLegendas(RuntimeError):
    """O vídeo não oferece nenhuma legenda utilizável."""


def _ordenar_idiomas(disponiveis: Iterable[str]) -> list[str]:
    """Ordenar por código exato primeiro faria um "en" cru passar na frente de
    um "pt-BR-x-auto", que é o que se quer evitar."""
    disponiveis = list(disponiveis)
    ordenados: list[str] = []

    def posicao(codigo: str) -> tuple:
        exata = (IDIOMAS_PREFERIDOS.index(codigo) if codigo in IDIOMAS_PREFERIDOS
                 else len(IDIOMAS_PREFERIDOS))
        return (exata, len(codigo), codigo)

    for familia in FAMILIAS_PREFERIDAS:
        for codigo in sorted((c for c in disponiveis
                              if c.lower().split("-")[0] == familia), key=posicao):
            if codigo not in ordenados:
                ordenados.append(codigo)
    for codigo in disponiveis:
        if codigo not in ordenados:
            ordenados.append(codigo)
    return ordenados


def escolher_faixa(info: dict, idioma_pedido: str = "auto") -> tuple[str, str, bool] | None:
    """`(idioma, url, e_automatica)` da melhor legenda disponível.

    Legendas escritas por gente vêm antes das automáticas: pontuação melhor e
    tempos mais limpos.
    """
    for faixas, e_automatica in ((info.get("subtitles") or {}, False),
                                 (info.get("automatic_captions") or {}, True)):
        if not faixas:
            continue
        codigos = list(faixas.keys())
        if idioma_pedido and idioma_pedido != "auto":
            especificos = [c for c in codigos
                           if c.lower().startswith(idioma_pedido.lower())]
            codigos = especificos or codigos

        for codigo in _ordenar_idiomas(codigos):
            formatos = {f.get("ext"): f.get("url")
                        for f in faixas.get(codigo, []) if f.get("url")}
            for formato in FORMATOS:
                if formatos.get(formato):
                    return codigo, formatos[formato], e_automatica
    return None


# ------------------------------------------------------ leitura de formato ---


def _ler_json3(bruto: str) -> list[dict]:
    """Formato preferido: início e duração em milissegundos por evento."""
    segmentos = []
    for evento in json.loads(bruto).get("events") or []:
        texto = "".join(p.get("utf8", "") for p in (evento.get("segs") or []))
        texto = texto.replace("\n", " ").strip()
        if not texto:
            continue
        inicio = float(evento.get("tStartMs", 0)) / 1000.0
        segmentos.append({"inicio": inicio,
                          "fim": inicio + float(evento.get("dDurationMs", 0)) / 1000.0,
                          "texto": texto})
    return segmentos


# Os atributos do <text> vêm em ordem variável, então são lidos à parte:
# capturar todos numa expressão só faz o `dur` escapar em silêncio.
_RE_SRV = re.compile(r"<text\b([^>]*)>(.*?)</text>", re.DOTALL)
_RE_ATRIBUTO = re.compile(r'\b(start|dur|t|d)="([\d.]+)"')
_RE_TAG = re.compile(r"<[^>]+>")


def _desescapar(texto: str) -> str:
    """O YouTube escapa duas vezes no srv1, e as marcações só podem ser
    removidas DEPOIS de desfazer o escape, senão `&lt;i&gt;` vira `<i>`."""
    return _RE_TAG.sub("", html.unescape(html.unescape(texto or ""))
                       ).replace("\n", " ").strip()


def _ler_srv(bruto: str) -> list[dict]:
    segmentos = []
    for atributos, corpo in _RE_SRV.findall(bruto):
        texto = _desescapar(corpo)
        if not texto:
            continue
        valores = dict(_RE_ATRIBUTO.findall(atributos))
        if "start" in valores:                      # srv1: segundos
            inicio = float(valores["start"])
            duracao = float(valores.get("dur", 0.0))
        else:                                       # srv3: milissegundos
            inicio = float(valores.get("t", 0.0)) / 1000.0
            duracao = float(valores.get("d", 0.0)) / 1000.0
        segmentos.append({"inicio": inicio,
                          "fim": inicio + (duracao if duracao > 0 else 2.0),
                          "texto": texto})
    return segmentos


_RE_TEMPO_VTT = re.compile(
    r"(\d{1,3}):(\d{2}):(\d{2})[.,](\d{1,3})\s*-->\s*(\d{1,3}):(\d{2}):(\d{2})[.,](\d{1,3})")


def _ler_vtt(bruto: str) -> list[dict]:
    """VTT automático, que repete a linha anterior a cada bloco."""
    blocos, atual = [], None
    for linha in bruto.replace("\r", "").split("\n"):
        marca = _RE_TEMPO_VTT.search(linha)
        if marca:
            h1, m1, s1, ms1, h2, m2, s2, ms2 = (int(v) for v in marca.groups())
            atual = {"inicio": h1 * 3600 + m1 * 60 + s1 + ms1 / (1000 if ms1 > 99 else 100),
                     "fim": h2 * 3600 + m2 * 60 + s2 + ms2 / (1000 if ms2 > 99 else 100),
                     "textos": []}
            blocos.append(atual)
            continue
        if atual is None:
            continue
        texto = _RE_TAG.sub("", linha).strip()
        if texto and not texto.startswith(("WEBVTT", "Kind:", "Language:")):
            atual["textos"].append(texto)

    saida, vistos = [], set()
    for bloco in blocos:
        texto = " ".join(bloco["textos"]).strip()
        if not texto or texto in vistos:
            continue
        vistos.add(texto)
        saida.append({"inicio": bloco["inicio"], "fim": bloco["fim"], "texto": texto})
    return saida


def interpretar(bruto: str, formato: str) -> list[dict]:
    bruto = (bruto or "").strip()
    if not bruto:
        return []
    if formato == "json3" or bruto.startswith("{"):
        try:
            return _ler_json3(bruto)
        except (json.JSONDecodeError, TypeError, ValueError):
            pass
    if bruto.startswith("<") or "<text" in bruto[:400]:
        return _ler_srv(bruto)
    return _ler_vtt(bruto)


def agrupar(segmentos: Sequence[dict], janela: float = 6.0) -> list[dict]:
    """Junta os pedacinhos das legendas automáticas em falas de alguns segundos.

    Elas chegam em fatias de uma ou duas palavras; sem juntar, a análise de
    momentos recebe centenas de fragmentos sem sentido.
    """
    if not segmentos:
        return []

    agrupados, atual = [], None
    for seg in segmentos:
        if atual is None:
            atual = {"inicio": seg["inicio"], "fim": seg["fim"], "textos": [seg["texto"]]}
            continue
        cabe = (seg["fim"] - atual["inicio"]) <= janela
        fechou = atual["textos"] and atual["textos"][-1].rstrip().endswith((".", "!", "?"))
        if cabe and not fechou:
            atual["fim"] = max(atual["fim"], seg["fim"])
            atual["textos"].append(seg["texto"])
        else:
            agrupados.append(atual)
            atual = {"inicio": seg["inicio"], "fim": seg["fim"], "textos": [seg["texto"]]}
    if atual:
        agrupados.append(atual)

    return normalizar_segmentos(
        {"inicio": b["inicio"], "fim": max(b["fim"], b["inicio"] + 0.4),
         "texto": " ".join(b["textos"]).strip()} for b in agrupados)


def _buscar(endereco: str, tentativas: int = 5) -> str:
    """Baixa a legenda, repetindo quando o YouTube responde 429 (excesso)."""
    import yt_dlp

    espera, ultimo = 3.0, None
    for tentativa in range(tentativas):
        try:
            with yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True}) as ydl:
                return ydl.urlopen(endereco).read().decode("utf-8", errors="replace")
        except Exception as erro:
            ultimo = erro
            texto = str(erro).lower()
            if "429" not in texto and "too many requests" not in texto:
                raise
            if tentativa >= tentativas - 1:
                break
            # o próprio YouTube às vezes diz quanto esperar; quando diz, manda ele
            pedido = getattr(getattr(erro, "response", None), "headers", {})
            try:
                espera = max(espera, min(60.0, float(pedido.get("Retry-After", 0))))
            except (TypeError, ValueError):
                pass
            time.sleep(espera)
            espera = min(espera * 2, 30.0)      # 3, 6, 12, 24 s
    raise SemLegendas(f"O YouTube pediu para esperar ({ultimo}).")


def obter_transcricao(url: str, idioma: str = "auto", info: dict | None = None) -> dict:
    """Transcrição pronta a partir das legendas do YouTube, sem baixar mídia."""
    from . import baixador

    if info is None:
        info = baixador.obter_info_bruta(url)

    faixa = escolher_faixa(info, idioma)
    if not faixa:
        raise SemLegendas("Este vídeo não tem legendas disponíveis no YouTube.")

    codigo, endereco, e_automatica = faixa
    formato = next((f for f in FORMATOS if f"fmt={f}" in endereco), "")

    bruto = _buscar(endereco)

    segmentos = agrupar(interpretar(bruto, formato))
    if not segmentos:
        raise SemLegendas("A legenda veio vazia.")

    return {
        "idioma": codigo,
        "confianca_idioma": 0.85 if e_automatica else 1.0,
        "duracao": round(segmentos[-1]["fim"], 2),
        "modelo": ("legendas automáticas do YouTube" if e_automatica
                   else "legendas do próprio vídeo"),
        "origem": "youtube", "automatica": e_automatica, "segmentos": segmentos,
    }
