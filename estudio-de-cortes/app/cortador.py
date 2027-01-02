"""Ajuste dos momentos às falas reais e geração dos clipes com ffmpeg."""

from __future__ import annotations

import bisect
from pathlib import Path
from typing import Callable, Sequence

from .config import config
from .legendas import rotulo_arquivo
from .midia import cortar, nome_seguro, sondar
from .momentos import Momento


class CorteCancelado(RuntimeError):
    pass


def _mais_proximo(valores: Sequence[float], alvo: float) -> float:
    if not valores:
        return alvo
    i = bisect.bisect_left(valores, alvo)
    if i == 0:
        return valores[0]
    if i >= len(valores):
        return valores[-1]
    antes, depois = valores[i - 1], valores[i]
    return antes if (alvo - antes) <= (depois - alvo) else depois


def ajustar_para_falas(momentos: Sequence[Momento], segmentos: Sequence[dict], *,
                       dur_min: float = 30.0, dur_max: float = 60.0,
                       duracao_video: float | None = None) -> list[Momento]:
    """Encaixa cada momento no início/fim de uma fala e respeita a duração.

    Vale sobretudo para os momentos vindos da IA, que devolve tempos
    aproximados: sem isso o corte abre no meio de uma palavra.
    """
    if not momentos:
        return []
    if not segmentos:
        return list(momentos)

    inicios = sorted(float(s["inicio"]) for s in segmentos)
    fins = sorted(float(s["fim"]) for s in segmentos)
    limite = duracao_video or fins[-1]

    ajustados: list[Momento] = []
    for momento in momentos:
        inicio = max(0.0, _mais_proximo(inicios, momento.inicio))
        fim = _mais_proximo(fins, momento.fim)

        if fim - inicio < dur_min:           # curto: estende até a próxima fronteira
            candidatos = [f for f in fins if f >= inicio + dur_min]
            fim = candidatos[0] if candidatos else min(limite, inicio + dur_min)
        if fim - inicio > dur_max:           # longo: recua até a última que cabe
            candidatos = [f for f in fins if inicio + dur_min <= f <= inicio + dur_max]
            fim = candidatos[-1] if candidatos else inicio + dur_max

        fim = min(fim, limite)
        # se esbarrou no fim do vídeo, recua o início em vez de entregar um
        # corte abaixo da duração mínima
        if fim - inicio < dur_min:
            candidatos = [i for i in inicios if i <= fim - dur_min]
            inicio = max(0.0, candidatos[-1] if candidatos else fim - dur_min)

        inicio = max(0.0, min(inicio, max(0.0, fim - 0.5)))
        if fim - inicio < 1.0:
            continue

        ajustados.append(Momento(
            momento.ordem, round(inicio, 3), round(fim, 3), momento.pontuacao,
            momento.titulo, momento.motivos,
            momento.texto or _texto_do_intervalo(segmentos, inicio, fim),
            momento.origem))

    return renumerar(remover_sobreposicoes(ajustados))


def remover_sobreposicoes(momentos: Sequence[Momento]) -> list[Momento]:
    """Mantém o de maior pontuação sempre que dois cortes se cruzam."""
    mantidos: list[Momento] = []
    for momento in sorted(momentos, key=lambda m: (-m.pontuacao, m.inicio)):
        if any(min(momento.fim, o.fim) - max(momento.inicio, o.inicio) > 0.5
               for o in mantidos):
            continue
        mantidos.append(momento)
    return sorted(mantidos, key=lambda m: m.inicio)


def renumerar(momentos: Sequence[Momento]) -> list[Momento]:
    ordenados = sorted(momentos, key=lambda m: m.inicio)
    for ordem, momento in enumerate(ordenados, start=1):
        momento.ordem = ordem
    return ordenados


def _texto_do_intervalo(segmentos: Sequence[dict], inicio: float, fim: float) -> str:
    return " ".join(str(s["texto"]) for s in segmentos
                    if float(s["fim"]) > inicio and float(s["inicio"]) < fim).strip()


def gerar_cortes(origem: Path, momentos: Sequence[Momento], destino: Path, *,
                 prefixo_titulo: str = "", recodificar: bool | None = None,
                 ao_progredir: Callable[[float, str], None] | None = None,
                 cancelado: Callable[[], bool] | None = None) -> list[dict]:
    """Grava um arquivo por momento e devolve o manifesto dos cortes."""
    if not momentos:
        return []

    destino.mkdir(parents=True, exist_ok=True)
    sonda = sondar(origem)
    tem_video, tem_audio = sonda["tem_video"], sonda["tem_audio"]
    extensao = ".mp4" if tem_video else ".m4a"
    base_titulo = nome_seguro(prefixo_titulo, limite=32) if prefixo_titulo else ""

    manifesto, total = [], len(momentos)
    for indice, momento in enumerate(momentos, start=1):
        if cancelado and cancelado():
            raise CorteCancelado("Geração de cortes cancelada pelo usuário.")

        partes = [f"corte-{indice:02d}", rotulo_arquivo(momento.inicio)]
        if base_titulo:
            partes.append(base_titulo)
        partes.append(nome_seguro(momento.titulo, limite=40) or f"momento-{indice}")
        arquivo = destino / (nome_seguro("-".join(partes), limite=110) + extensao)

        if ao_progredir:
            ao_progredir((indice - 1) / total * 100.0,
                         f"cortando {indice} de {total}: {momento.titulo[:48]}")

        cortar(origem, arquivo, momento.inicio, momento.fim,
               recodificar=config.recodificar_cortes if recodificar is None else recodificar,
               tem_video=tem_video, tem_audio=tem_audio)

        manifesto.append({**momento.para_dict(), "arquivo": arquivo.name,
                          "tamanho": arquivo.stat().st_size if arquivo.exists() else 0,
                          "tem_video": tem_video})

    if ao_progredir:
        ao_progredir(100.0, f"{len(manifesto)} cortes prontos")
    return manifesto
