"""Refino opcional dos momentos-chave usando o Claude.

Só entra em ação com chave cadastrada e a opção marcada. Qualquer falha cai
silenciosamente de volta no resultado heurístico local, que é o padrão.
"""

from __future__ import annotations

from typing import Sequence

from pydantic import BaseModel, Field

from .config import config
from .legendas import formatar_relogio
from .momentos import Momento

MAX_BLOCOS = 900  # linha do tempo compactada; ~4 h de vídeo cabem folgado


class _MomentoIA(BaseModel):
    inicio_segundos: float = Field(description="Início do trecho, em segundos.")
    fim_segundos: float = Field(description="Fim do trecho, em segundos.")
    titulo: str = Field(description="Título curto e específico, em português.")
    motivo: str = Field(description="Por que este trecho é crucial, em uma frase.")
    forca: int = Field(description="Relevância de 1 (fraco) a 10 (imperdível).")


class _RespostaIA(BaseModel):
    momentos: list[_MomentoIA]


def disponivel() -> bool:
    return config.tem_ia


def linha_do_tempo(segmentos: Sequence[dict], janela: float = 15.0) -> str:
    """Agrupa as falas em blocos para caber confortavelmente no prompt."""
    blocos, inicio, acumulado = [], None, []
    for seg in segmentos:
        comeco = float(seg.get("inicio", 0.0))
        if inicio is None:
            inicio = comeco
        acumulado.append(str(seg.get("texto", "")).strip())
        if float(seg.get("fim", comeco)) - inicio >= janela:
            blocos.append((inicio, acumulado))
            inicio, acumulado = None, []
    if acumulado and inicio is not None:
        blocos.append((inicio, acumulado))

    if len(blocos) > MAX_BLOCOS:  # vídeo muito longo: agrupa mais grosso
        fator = len(blocos) // MAX_BLOCOS + 1
        blocos = [(f[0][0], [t for _, ts in f for t in ts])
                  for f in (blocos[i:i + fator] for i in range(0, len(blocos), fator))]

    return "\n".join(f"[{formatar_relogio(i)} = {i:.0f}s] {' '.join(t)}"
                     for i, t in blocos)


def refinar_momentos(segmentos: Sequence[dict], *, titulo: str = "",
                     duracao: float = 0.0, quantidade: int = 8,
                     dur_min: float = 30.0, dur_max: float = 60.0) -> list[Momento]:
    """Momentos escolhidos pelo Claude. Levanta exceção se algo der errado."""
    if not segmentos:
        return []
    from . import segredos

    if not segredos.aplicar_ao_ambiente():
        raise RuntimeError("Nenhuma chave da Anthropic cadastrada.")

    import anthropic

    cliente = anthropic.Anthropic()
    duracao = duracao or float(segmentos[-1].get("fim", 0.0) or 0.0)

    resposta = cliente.messages.parse(
        model=config.modelo_anthropic, max_tokens=16000,
        system=("Você é editor de vídeo especialista em cortes para redes sociais. "
                "Encontra o miolo de um vídeo longo e recorta os trechos que se "
                "sustentam sozinhos. Responde sempre em português do Brasil."),
        messages=[{"role": "user", "content": (
            f"Abaixo está a transcrição com marcação de tempo de um vídeo.\n\n"
            f"Título: {titulo or '(desconhecido)'}\n"
            f"Duração: {formatar_relogio(duracao)} ({duracao:.0f} segundos)\n\n"
            f"Escolha os {quantidade} trechos MAIS CRUCIAIS para virarem cortes.\n\n"
            f"Regras:\n"
            f"- Cada trecho dura entre {dur_min:.0f} e {dur_max:.0f} segundos.\n"
            f"- Os trechos não podem se sobrepor.\n"
            f"- Tempos em segundos absolutos, dentro de 0..{duracao:.0f}.\n"
            f"- Prefira trechos que se sustentam sozinhos: começam numa ideia e a "
            f"concluem.\n"
            f"- Priorize revelações, dados concretos, conclusões e viradas de "
            f"argumento. Ignore vinheta, pedido de inscrição e despedida.\n"
            f"- Se houver menos trechos bons, devolva menos. Não complete a lista.\n\n"
            f"Transcrição:\n{linha_do_tempo(segmentos)}")}],
        output_format=_RespostaIA,
    )

    momentos = []
    for ordem, item in enumerate(sorted(resposta.parsed_output.momentos,
                                        key=lambda m: m.inicio_segundos)[:quantidade * 2],
                                 start=1):
        inicio = max(0.0, float(item.inicio_segundos))
        fim = min(duracao or float(item.fim_segundos), float(item.fim_segundos))
        if fim <= inicio:
            continue
        momentos.append(Momento(
            ordem, inicio, fim, max(0.0, min(10.0, float(item.forca))) / 10.0,
            (item.titulo or "Momento").strip()[:120],
            [m for m in [(item.motivo or "").strip()] if m], "", "ia"))
    return momentos
