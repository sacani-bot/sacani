"""Pacote completo de conteúdo a partir da transcrição.

Cada entregável é uma chamada separada ao modelo: mais confiável do que pedir
tudo de uma vez, dá progresso real e deixa o cancelamento acontecer entre as
etapas. O roteiro de podcast é escrito em blocos guiados por um plano feito
antes, porque dez mil palavras num único fôlego perdem o fio.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Callable, Sequence

from pydantic import BaseModel, Field

from . import documentos
from .config import config
from .ia import linha_do_tempo
from .midia import nome_seguro

MODELO = config.modelo_anthropic
PALAVRAS_ARTIGO = 4000
PALAVRAS_PODCAST = 10000
BLOCOS_PODCAST = 6
MINUTOS_VIDEO = (15, 20)

SISTEMA = (
    "Você é redator e roteirista de divulgação científica em português do "
    "Brasil. Escreve com precisão: usa os números e nomes que estão na fonte, "
    "não inventa dado nenhum, e não enche linguiça para alcançar tamanho. "
    "Quando a fonte não diz algo, você não afirma. O texto é seu, original — "
    "você parte do conteúdo da transcrição, não copia as frases dela."
)


class PacoteCancelado(RuntimeError):
    pass


class SemChave(RuntimeError):
    pass


class _Briefing(BaseModel):
    titulo: str = Field(description="Título otimizado, específico, sem sensacionalismo.")
    subtitulo: str = Field(description="Uma linha que complementa o título.")
    tema: str = Field(description="O assunto central, em uma frase.")
    resumo: str = Field(description="Resumo do conteúdo em até 150 palavras.")
    fatos: list[str] = Field(description="Fatos, números e dados concretos da fonte.")
    angulos: list[str] = Field(description="Ângulos que merecem desenvolvimento próprio.")
    secoes_artigo: list[str] = Field(description="Assuntos do artigo, 8 a 14 itens.")
    secoes_podcast: list[str] = Field(
        description=f"Blocos do podcast, exatamente {BLOCOS_PODCAST} itens.")
    tags: list[str] = Field(description="Exatamente 30 tags em MAIÚSCULAS.")
    meta_social: str = Field(description="Texto para redes sociais, 2 a 4 linhas.")
    assuntos_distintos: list[str] = Field(
        description="Se houver mais de uma notícia independente, liste cada uma.")


def _cliente():
    from . import segredos

    if not segredos.aplicar_ao_ambiente():
        raise SemChave("Para gerar o pacote é preciso cadastrar uma chave da "
                       "API da Anthropic na tela do aplicativo.")
    import anthropic

    return anthropic.Anthropic()


def _texto_longo(cliente, prompt: str, max_tokens: int = 32000) -> str:
    """Pedido de texto longo, em streaming.

    O streaming é obrigatório para respostas grandes: sem ele a requisição
    estoura o tempo limite de HTTP antes de o modelo terminar.
    """
    with cliente.messages.stream(model=MODELO, max_tokens=max_tokens, system=SISTEMA,
                                 messages=[{"role": "user", "content": prompt}]) as fluxo:
        resposta = fluxo.get_final_message()
    return "\n".join(b.text for b in resposta.content
                     if getattr(b, "type", "") == "text").strip()


def _conferir(cancelado: Callable[[], bool] | None) -> None:
    if cancelado and cancelado():
        raise PacoteCancelado("Geração do pacote cancelada.")


def gerar_pacote(transcricao: dict, *, titulo_video: str = "", destino: Path,
                 ao_progredir: Callable[[float, str], None] | None = None,
                 cancelado: Callable[[], bool] | None = None) -> dict:
    """Produz todas as peças e grava DOCX + PDF de cada uma."""
    segmentos: Sequence[dict] = transcricao.get("segmentos") or []
    if not segmentos:
        raise ValueError("A transcrição está vazia — não há do que partir.")

    cliente = _cliente()
    fonte = linha_do_tempo(segmentos, janela=20.0)
    destino.mkdir(parents=True, exist_ok=True)

    def passo(pct, msg):
        if ao_progredir:
            ao_progredir(pct, msg)

    _conferir(cancelado)
    passo(4.0, "lendo a transcrição e montando o plano")
    briefing = cliente.messages.parse(
        model=MODELO, max_tokens=16000, system=SISTEMA,
        messages=[{"role": "user", "content": (
            f"Leia a transcrição e prepare o plano de produção.\n\n"
            f"Título do vídeo: {titulo_video or '(sem título)'}\n\n"
            f"O artigo terá no mínimo {PALAVRAS_ARTIGO} palavras e o podcast cerca "
            f"de {PALAVRAS_PODCAST}, então as seções precisam ter fôlego para isso.\n\n"
            f"TRANSCRIÇÃO:\n{fonte}")}],
        output_format=_Briefing).parsed_output

    fatos = "\n".join(f"- {f}" for f in briefing.fatos)

    _conferir(cancelado)
    passo(16.0, f"escrevendo o artigo (mínimo de {PALAVRAS_ARTIGO} palavras)")
    artigo = _texto_longo(cliente, (
        f"Escreva o artigo de portal sobre: {briefing.tema}\n\n"
        f"Título: {briefing.titulo}\n\n"
        f"REGRAS DE FORMA:\n- No mínimo {PALAVRAS_ARTIGO} palavras.\n"
        f"- TEXTO CORRIDO, SEM SUBTÍTULOS. Nenhum '#': a passagem de um assunto "
        f"para outro acontece pela própria escrita.\n"
        f"- Parágrafos de tamanho variado, encadeados por argumento. Sem listas.\n\n"
        f"ASSUNTOS, nesta ordem:\n"
        + "\n".join(f"- {s}" for s in briefing.secoes_artigo)
        + f"\n\nFATOS QUE PRECISAM APARECER:\n{fatos}\n\nTRANSCRIÇÃO:\n{fonte}"), 32000)

    _conferir(cancelado)
    passo(46.0, "escrevendo o roteiro do vídeo")
    roteiro_video = _texto_longo(cliente, (
        f"Escreva o roteiro de um vídeo de YouTube de {MINUTOS_VIDEO[0]} a "
        f"{MINUTOS_VIDEO[1]} minutos sobre: {briefing.tema}\n\n"
        f"ESTRUTURA:\n- Gancho de até 20 segundos que entrega a questão central.\n"
        f"- Desenvolvimento em blocos, cada um com subtítulo e tempo aproximado.\n"
        f"- Fechamento com a conclusão e uma pergunta para os comentários.\n\n"
        f"FORMA:\n- Texto para ser FALADO: frases curtas, oralidade natural.\n"
        f"- Deixas visuais entre colchetes: [imagem], [gráfico], [corte].\n"
        f"- De 2.200 a 3.000 palavras de narração.\n\n"
        f"FATOS:\n{fatos}\n\nTRANSCRIÇÃO:\n{fonte}"), 24000)

    blocos = briefing.secoes_podcast[:BLOCOS_PODCAST] or briefing.secoes_artigo[:BLOCOS_PODCAST]
    alvo = max(900, PALAVRAS_PODCAST // max(1, len(blocos)))
    plano = "\n".join(f"{i}. {s}" for i, s in enumerate(blocos, 1))
    partes: list[str] = []
    for indice, secao in enumerate(blocos, 1):
        _conferir(cancelado)
        passo(60.0 + 32.0 * (indice - 1) / len(blocos),
              f"roteiro de podcast: bloco {indice} de {len(blocos)}")
        anterior = partes[-1][-1500:] if partes else "(este é o primeiro bloco)"
        partes.append(_texto_longo(cliente, (
            f"Roteiro de podcast sobre: {briefing.tema}\n\n"
            f"PLANO DO EPISÓDIO:\n{plano}\n\n"
            f"Escreva AGORA apenas o bloco {indice}: {secao}\n"
            f"Cerca de {alvo} palavras.\n\n"
            f"REGRAS:\n- Texto falado, em fluxo contínuo.\n"
            f"- Comece com o subtítulo '## {secao}'.\n"
            f"- Emende no que veio antes, sem repetir. Abertura só no primeiro "
            f"bloco, despedida só no último.\n\n"
            f"FINAL DO BLOCO ANTERIOR:\n{anterior}\n\nFATOS:\n{fatos}\n\n"
            f"TRANSCRIÇÃO:\n{fonte}"), 20000))
    podcast = "\n\n".join(partes)

    _conferir(cancelado)
    passo(94.0, "gravando os arquivos DOCX e PDF")

    base = nome_seguro(briefing.titulo, limite=48) or "pacote"
    tags = [t.strip().upper() for t in briefing.tags if t.strip()]
    pecas = {
        "artigo": ("Artigo", artigo),
        "roteiro-youtube": ("Roteiro de YouTube", roteiro_video),
        "roteiro-podcast": ("Roteiro de Podcast", podcast),
        "divulgacao": ("Divulgação", (
            f"# Título\n\n{briefing.titulo}\n\n# Subtítulo\n\n{briefing.subtitulo}\n\n"
            f"# Resumo\n\n{briefing.resumo}\n\n# Texto para redes sociais\n\n"
            f"{briefing.meta_social}\n\n# Tags\n\n{', '.join(tags)}\n")),
    }

    arquivos, contagens = [], {}
    for nome, (rotulo, conteudo) in pecas.items():
        caminhos = documentos.escrever(f"{briefing.titulo} — {rotulo}", conteudo,
                                       destino / f"{base}-{nome}")
        arquivos += [c.name for c in caminhos]
        contagens[nome] = documentos.contar_palavras(conteudo)

    relatorio = _montar_relatorio(briefing, contagens)
    arquivos += [c.name for c in documentos.escrever(
        f"{briefing.titulo} — Relatório", relatorio, destino / f"{base}-relatorio")]

    resultado = {
        "titulo": briefing.titulo, "subtitulo": briefing.subtitulo,
        "tema": briefing.tema, "resumo": briefing.resumo, "tags": tags,
        "meta_social": briefing.meta_social,
        "assuntos_distintos": briefing.assuntos_distintos,
        "contagens": contagens, "arquivos": sorted(arquivos), "modelo": MODELO,
    }
    (destino / "pacote.json").write_text(
        json.dumps(resultado, ensure_ascii=False, indent=2), encoding="utf-8")
    passo(100.0, "pacote pronto")
    return resultado


def _montar_relatorio(briefing: _Briefing, contagens: dict[str, int]) -> str:
    metas = {"artigo": PALAVRAS_ARTIGO, "roteiro-youtube": 2200,
             "roteiro-podcast": PALAVRAS_PODCAST}
    linhas = ["# Relatório de produção", "", f"Tema: {briefing.tema}", "",
              "# Contagem de palavras", ""]
    for nome, total in contagens.items():
        meta = metas.get(nome)
        if meta:
            situacao = "atingiu a meta" if total >= meta * 0.95 else "abaixo da meta"
            linhas.append(f"- {nome}: {total} palavras (meta {meta} — {situacao})")
        else:
            linhas.append(f"- {nome}: {total} palavras")
    linhas += ["", "# Total", "", f"- {sum(contagens.values())} palavras no pacote"]
    if briefing.assuntos_distintos:
        linhas += ["", "# Assuntos independentes na fonte", ""]
        linhas += [f"- {a}" for a in briefing.assuntos_distintos]
        linhas += ["", "Vale gerar um pacote separado para cada um."]
    return "\n".join(linhas)
