"""Detecção dos momentos cruciais de um vídeo a partir da transcrição.

A estratégia é local e não depende de serviço nenhum:

1. cada fala recebe uma nota, combinando relevância léxica (TF-IDF), expressões
   de ênfase, números, perguntas, superlativos e ritmo de fala;
2. toda janela contígua entre `dur_min` e `dur_max` vira candidata, sempre
   alinhada ao início e ao fim de uma fala — nunca no meio de uma palavra;
3. as janelas são pontuadas por densidade de informação, com bônus para quem
   abre e fecha em frase completa e penalidade para vinheta e encerramento;
4. supressão de não-máximos remove sobrepostas, e um piso de relevância corta o
   rabo fraco: melhor devolver menos cortes do que completar com enrolação.
"""

from __future__ import annotations

import math
import re
import unicodedata
from dataclasses import asdict, dataclass, field
from typing import Iterable, Mapping, Sequence

_STOPWORDS_BRUTAS = {
    # português
    "a", "à", "às", "ao", "aos", "agora", "ai", "ainda", "algo", "alguma", "algumas",
    "alguns", "ali", "ano", "anos", "antes", "aqui", "aquela", "aquele", "as",
    "assim", "até", "bem", "cada", "coisa", "coisas", "com", "como", "da", "das", "de",
    "dela", "dele", "deles", "demais", "depois", "desde", "dessa", "desse",
    "desta", "deste", "deu", "dia", "dias", "disso", "do", "dos", "e", "ela", "elas",
    "ele", "eles", "em", "então", "entre", "era", "essa", "essas", "esse", "esses",
    "esta", "estamos", "estar", "estas", "este", "estes", "estou", "está", "estão",
    "eu", "fazer", "fica", "foi", "for", "foram", "fosse", "gente", "há", "isso",
    "isto", "já", "lá", "lhe", "mais", "mas", "me", "menos", "mesmo", "meu", "minha",
    "muita", "muitas", "muito", "muitos", "na", "nas", "nem", "nesse", "neste", "no",
    "nos", "nossa", "nosso", "num", "numa", "não", "nós", "o", "os", "ou", "outra",
    "outro", "outros", "para", "pela", "pelas", "pelo", "pelos", "por", "porque",
    "pra", "pro", "próprio", "qual", "quando", "quanto", "que", "quem", "ser", "seu",
    "seus", "se", "sem", "sempre", "sendo", "sido", "só", "sob", "sobre", "sua",
    "suas", "são", "também", "tem", "temos", "tenho", "ter", "teu", "tinha", "tipo",
    "tive", "toda", "todas", "todo", "todos", "tudo", "tá", "têm", "um", "uma", "umas",
    "uns", "vai", "vamos", "vem", "ver", "vez", "vezes", "vou", "você", "vocês",
    # inglês
    "about", "after", "all", "also", "an", "and", "any", "are", "as", "at", "back", "be",
    "because", "been", "before", "being", "but", "by", "can", "could", "did", "do",
    "does", "doing", "down", "each", "even", "for", "from", "get", "go",
    "going", "got", "had", "has", "have", "he", "her", "here", "him", "his", "how",
    "i", "if", "in", "into", "is", "it", "its", "just", "know", "like", "make",
    "more", "most", "much", "my", "no", "not", "now", "of", "off", "on", "one", "only",
    "or", "other", "our", "out", "over", "really", "right", "said", "say", "see",
    "she", "should", "so", "some", "something", "than", "that", "the", "their",
    "them", "then", "there", "these", "they", "thing", "things", "think", "this",
    "those", "through", "time", "to", "too", "up", "us", "very", "want", "was", "way",
    "we", "well", "were", "what", "when", "where", "which", "who", "why", "will",
    "with", "would", "you", "your",
    # ruído de transcrição e bordão de canal
    "aa", "ah", "eh", "hm", "hmm", "né", "uh", "yeah", "ok", "okay",
    "beleza", "galera", "pessoal", "valeu", "cara", "mano", "olha", "acho",
    "falar", "falando", "falo", "fala", "conversando", "seguindo", "pouquinho",
    "gostou", "inscreve", "inscrever", "canal", "sininho", "curtir", "curte",
    "comenta", "comentario", "video", "videos", "hoje", "guys", "hey", "channel",
    "subscribe", "welcome", "today", "sabe", "assim",
}

# Expressões que sinalizam "aqui vem o miolo". Peso maior = sinal mais forte.
EXPRESSOES_CHAVE: dict[str, float] = {
    "o mais importante": 3.0, "o ponto principal": 3.0, "a parte mais importante": 3.0,
    "o segredo": 2.8, "o pulo do gato": 2.8, "a grande sacada": 2.8,
    "isso muda tudo": 2.8, "o que ninguem te conta": 2.8,
    "presta atencao": 2.6, "preste atencao": 2.6, "olha so isso": 2.4,
    "a verdade e que": 2.4, "o erro que": 2.4, "nunca faca": 2.4, "a chave e": 2.4,
    "descobri que": 2.2, "a conclusao": 2.2, "em resumo": 2.2, "resumindo": 2.2,
    "no final das contas": 2.0, "na pratica": 1.8, "o problema e": 1.8,
    "a solucao": 1.8, "pela primeira vez": 1.8, "o resultado foi": 1.8,
    "por exemplo": 1.2, "ou seja": 1.0, "a dica e": 1.6, "vale lembrar": 1.2,
    "atencao": 1.4, "importante": 1.4, "cuidado": 1.4, "incrivel": 1.2,
    "impressionante": 1.2, "surpreendente": 1.4, "fundamental": 1.6,
    "essencial": 1.6, "decisivo": 1.6, "crucial": 1.8,
    "the most important": 3.0, "the key is": 2.4, "the secret": 2.8,
    "this changes everything": 2.8, "pay attention": 2.6, "here is the thing": 2.4,
    "the truth is": 2.4, "the bottom line": 2.4, "to sum up": 2.2,
    "in summary": 2.2, "the biggest mistake": 2.4, "never do": 2.2,
    "for the first time": 1.8, "the problem is": 1.8, "the solution": 1.8,
    "for example": 1.2, "keep in mind": 1.2, "turns out": 1.8,
    "critical": 1.6, "surprising": 1.4,
}

SUPERLATIVOS = {
    "melhor", "pior", "maior", "menor", "unico", "unica", "primeiro", "primeira",
    "ultimo", "ultima", "principal", "nunca", "sempre", "jamais", "nenhum",
    "best", "worst", "biggest", "smallest", "only", "first", "last", "never",
    "always", "main",
}

_RE_NUMERO = re.compile(r"\b\d[\d.,]*\s?(?:%|por\s?cento|percent|mil|milh(?:o|õ)es|k|x)?\b")
_RE_PALAVRA = re.compile(r"[a-z0-9]+")
_RE_FIM_FRASE = re.compile(r"[.!?…]['\"”)\]]*\s*$")
_RE_FRASE = re.compile(r"(?<=[.!?])\s+")
_RE_ESPACOS = re.compile(r"\s+")


def normalizar(texto: str) -> str:
    """Minúsculas, sem acentos, espaços colapsados — para casar expressões."""
    texto = unicodedata.normalize("NFKD", texto or "")
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return _RE_ESPACOS.sub(" ", texto.lower()).strip()


# O texto é sempre comparado normalizado; a lista precisa passar pelo mesmo
# processo, senão "então", "não" e "você" nunca casam e viram palavra-chave.
STOPWORDS: frozenset[str] = frozenset(normalizar(p) for p in _STOPWORDS_BRUTAS)


def palavras_conteudo(texto_normalizado: str) -> list[str]:
    return [p for p in _RE_PALAVRA.findall(texto_normalizado)
            if len(p) > 2 and p not in STOPWORDS]


@dataclass
class Fala:
    indice: int
    inicio: float
    fim: float
    texto: str
    nota: float = 0.0
    marcadores: list[str] = field(default_factory=list)

    @property
    def duracao(self) -> float:
        return max(0.0, self.fim - self.inicio)


@dataclass
class Momento:
    ordem: int
    inicio: float
    fim: float
    pontuacao: float
    titulo: str
    motivos: list[str]
    texto: str
    origem: str = "heuristica"

    @property
    def duracao(self) -> float:
        return max(0.0, self.fim - self.inicio)

    def para_dict(self) -> dict:
        d = asdict(self)
        d.update(duracao=round(self.duracao, 2), inicio=round(self.inicio, 2),
                 fim=round(self.fim, 2), pontuacao=round(self.pontuacao, 4))
        return d


def _idf(falas: Sequence[Fala]) -> dict[str, float]:
    total = max(1, len(falas))
    frequencia: dict[str, int] = {}
    for fala in falas:
        for palavra in set(palavras_conteudo(normalizar(fala.texto))):
            frequencia[palavra] = frequencia.get(palavra, 0) + 1
    return {p: math.log(1.0 + total / f) for p, f in frequencia.items()}


def _expressoes_presentes(texto_normalizado: str) -> list[tuple[str, float]]:
    achados = sorted(((e, p) for e, p in EXPRESSOES_CHAVE.items() if e in texto_normalizado),
                     key=lambda item: len(item[0]), reverse=True)
    selecionados: list[tuple[str, float]] = []
    for expr, peso in achados:
        # se "o mais importante" casou, não contar também "importante"
        if not any(expr in visto for visto, _ in selecionados):
            selecionados.append((expr, peso))
    return selecionados


def pontuar_falas(falas: list[Fala]) -> list[Fala]:
    """Atribui `nota` (normalizada) e `marcadores` a cada fala."""
    if not falas:
        return falas

    idf = _idf(falas)
    brutas: list[float] = []

    for fala in falas:
        normalizado = normalizar(fala.texto)
        palavras = palavras_conteudo(normalizado)
        marcadores: list[str] = []

        contagem: dict[str, int] = {}
        for palavra in palavras:
            contagem[palavra] = contagem.get(palavra, 0) + 1
        relevancia = sum(f * idf.get(p, 0.0) for p, f in contagem.items())
        relevancia /= math.sqrt(len(palavras) + 3)

        expressoes = _expressoes_presentes(normalizado)
        marcadores += [f'expressão "{e}"' for e, _ in expressoes[:3]]

        numeros = _RE_NUMERO.findall(normalizado)
        if numeros:
            marcadores.append("dados numéricos")

        nota_pergunta = 0.6 if "?" in fala.texto else 0.0
        if nota_pergunta:
            marcadores.append("pergunta/gancho")

        superlativos = {p for p in palavras if p in SUPERLATIVOS}
        if superlativos:
            marcadores.append("superlativo/afirmação absoluta")

        # ritmo: trechos densos em palavras por segundo carregam mais informação
        nota_ritmo = min(len(palavras) / max(fala.duracao, 0.5) / 3.0, 1.0) * 0.5

        fala.marcadores = marcadores
        brutas.append(relevancia
                      + sum(p for _, p in expressoes) * 1.15
                      + min(len(numeros), 3) * 0.55
                      + nota_pergunta
                      + min(len(superlativos), 3) * 0.35
                      + nota_ritmo)

    # normaliza usando um percentil alto como teto: robusto a um pico isolado
    ordenadas = sorted(brutas)
    teto = max(ordenadas[int(len(ordenadas) * 0.95)] if ordenadas else 1.0, 1e-6)
    for fala, bruta in zip(falas, brutas):
        fala.nota = min(bruta / teto, 1.4)
    return falas


def _aparar(texto: str, limite: int = 80) -> str:
    texto = _RE_ESPACOS.sub(" ", texto).strip(" -–—\"'")
    if len(texto) > limite:
        texto = texto[:limite].rsplit(" ", 1)[0].rstrip(",;:.") + "…"
    return texto[:1].upper() + texto[1:] if texto else ""


def _tem_conteudo(falas: Sequence[Fala]) -> bool:
    """A janela diz alguma coisa, ou é só muleta de linguagem?

    Sem esta conferência, um vídeo inteiro de "é… né… então…" devolvia a lista
    cheia de momentos: todas as janelas empatavam, e o piso relativo, por ser
    uma fração do melhor, não tinha como separar nada.
    """
    densas = {normalizar(p).strip(".,;:!?") for fala in falas
              for p in fala.texto.split()}
    densas = {p for p in densas if len(p) > 3 and p not in STOPWORDS}
    return len(densas) >= 3


def _titulo_da_janela(falas: Sequence[Fala]) -> str:
    """Título vindo de uma frase inteira da janela.

    As falas de uma legenda são fatias de tempo, não frases: começam e terminam
    onde o relógio manda. Usar a fala mais forte como título produzia coisas
    como "Light years wide, making it bigger than" — verdadeiro, porém ilegível.
    Aqui a janela é remontada como texto e o título sai de uma frase de verdade;
    só quando não há pontuação nenhuma é que a fala mais forte volta a valer.
    """
    if not falas:
        return "Momento"

    inteiro = _RE_ESPACOS.sub(" ", " ".join(f.texto for f in falas)).strip()
    frases = [f.strip() for f in _RE_FRASE.split(inteiro) if f.strip()]

    # Frases curtas demais são interjeição ("Ding!"); longas demais, parágrafo.
    uteis = [f for f in frases if 25 <= len(f) <= 220]
    if uteis:
        def informatividade(frase: str) -> tuple[int, int, int]:
            palavras = [normalizar(p) for p in frase.split()]
            densas = sum(1 for p in palavras if p and p not in STOPWORDS and len(p) > 2)
            # Uma frase que começa em maiúscula começa no começo; as outras são
            # rabo de frase anterior, que vira título truncado e feio.
            return (int(frase[:1].isupper()), densas, -abs(len(frase) - 90))
        return _aparar(max(uteis, key=informatividade)) or "Momento"

    melhor = max(falas, key=lambda f: (f.nota, len(f.texto)))
    return _aparar(melhor.texto) or "Momento"


def gerar_candidatas(falas: Sequence[Fala], dur_min: float,
                     dur_max: float) -> list[tuple[int, int, float, float]]:
    """Janelas contíguas `(i, j, inicio, fim)` dentro do intervalo de duração.

    Uma fala isolada mais longa que `dur_max` vira janela truncada, para nunca
    ficar de fora.
    """
    candidatas = []
    for i in range(len(falas)):
        inicio = falas[i].inicio
        for j in range(i, len(falas)):
            duracao = falas[j].fim - inicio
            if duracao > dur_max:
                if j == i:
                    candidatas.append((i, i, inicio, inicio + dur_max))
                break
            if duracao >= dur_min:
                candidatas.append((i, j, inicio, falas[j].fim))
    return candidatas


def pontuar_janela(falas: Sequence[Fala], i: int, j: int, inicio: float, fim: float,
                   duracao_video: float, dur_max: float) -> tuple[float, list[str]]:
    janela = falas[i:j + 1]
    duracao = max(fim - inicio, 0.5)

    soma = sum(f.nota * max(f.duracao, 0.3) for f in janela)
    pontuacao = (soma / duracao) * (0.85 + 0.15 * min(1.0, duracao / dur_max))

    motivos, vistos = [], set()
    for fala in janela:
        for marcador in fala.marcadores:
            if marcador not in vistos:
                vistos.add(marcador)
                motivos.append(marcador)

    # um corte que abre no começo de uma frase e fecha no fim de outra se
    # sustenta sozinho como clipe
    anterior = falas[i - 1] if i > 0 else None
    if anterior is None or _RE_FIM_FRASE.search(anterior.texto):
        pontuacao += 0.10
        motivos.append("começa em frase completa")
    if _RE_FIM_FRASE.search(falas[j].texto):
        pontuacao += 0.10
        motivos.append("termina em frase completa")
    if falas[i].marcadores:
        pontuacao += 0.08
        motivos.append("abre com gancho")

    # vinheta de abertura e pedido de inscrição no fim raramente são o miolo
    if duracao_video > 120:
        if inicio < duracao_video * 0.03:
            pontuacao -= 0.12
        if fim > duracao_video * 0.97:
            pontuacao -= 0.12

    return pontuacao, motivos[:6]


def encontrar_momentos(segmentos: Iterable[Mapping], *, quantidade: int = 8,
                       dur_min: float = 30.0, dur_max: float = 60.0,
                       sobreposicao_max: float = 0.0, limiar_relativo: float = 0.55,
                       minimo_garantido: int = 3,
                       duracao_video: float | None = None) -> list[Momento]:
    """Os melhores trechos de `dur_min`..`dur_max` segundos.

    `sobreposicao_max` 0.0 devolve cortes disjuntos. `limiar_relativo` descarta
    candidatas abaixo dessa fração da melhor nota: é melhor entregar 4 momentos
    fortes do que 8 com enrolação no meio.
    """
    falas = [Fala(k, float(s.get("inicio", s.get("start", 0.0)) or 0.0),
                  float(s.get("fim", s.get("end", 0.0)) or 0.0),
                  str(s.get("texto", s.get("text", "")) or "").strip())
             for k, s in enumerate(segmentos)]
    falas = [f for f in falas if f.texto]
    for f in falas:
        f.fim = max(f.fim, f.inicio)
    falas.sort(key=lambda f: f.inicio)
    for k, f in enumerate(falas):
        f.indice = k
    if not falas:
        return []

    if dur_min > dur_max:
        dur_min, dur_max = dur_max, dur_min
    duracao_video = duracao_video or falas[-1].fim

    pontuar_falas(falas)
    candidatas = gerar_candidatas(falas, dur_min, dur_max)

    if not candidatas:  # vídeo mais curto que a janela mínima
        inicio, fim = falas[0].inicio, falas[-1].fim
        pontuacao, motivos = pontuar_janela(falas, 0, len(falas) - 1, inicio, fim,
                                            duracao_video, dur_max)
        return [Momento(1, inicio, fim, pontuacao, _titulo_da_janela(falas),
                        motivos or ["vídeo mais curto que a duração mínima"],
                        " ".join(f.texto for f in falas))]

    avaliadas = []
    for i, j, inicio, fim in candidatas:
        pontuacao, motivos = pontuar_janela(falas, i, j, inicio, fim, duracao_video, dur_max)
        avaliadas.append((pontuacao, i, j, inicio, fim, motivos))
    avaliadas.sort(key=lambda t: (-t[0], t[3]))

    # supressão de não-máximos: nada de dois cortes contando a mesma coisa
    escolhidas: list[tuple] = []
    for cand in avaliadas:
        _, _, _, inicio, fim, _ = cand
        duracao = fim - inicio
        conflita = any(
            max(0.0, min(fim, e[4]) - max(inicio, e[3]))
            > sobreposicao_max * min(duracao, e[4] - e[3]) for e in escolhidas)
        if not conflita:
            escolhidas.append(cand)
        if len(escolhidas) >= quantidade:
            break

    # Piso absoluto antes do relativo: o relativo é uma fração do melhor, então
    # num vídeo fraco o melhor também passa. Janela sem conteúdo sai fora aqui.
    escolhidas = [c for c in escolhidas if _tem_conteudo(falas[c[1]:c[2] + 1])]

    if escolhidas:
        piso = escolhidas[0][0] * limiar_relativo
        fortes = [c for c in escolhidas if c[0] >= piso]
        escolhidas = (fortes if len(fortes) >= min(minimo_garantido, len(escolhidas))
                      else escolhidas[:min(minimo_garantido, len(escolhidas))])

    escolhidas.sort(key=lambda t: t[3])
    return [Momento(ordem, inicio, fim, pontuacao, _titulo_da_janela(falas[i:j + 1]),
                    motivos, " ".join(f.texto for f in falas[i:j + 1]))
            for ordem, (pontuacao, i, j, inicio, fim, motivos)
            in enumerate(escolhidas, start=1)]


def palavras_chave(segmentos: Iterable[Mapping], quantidade: int = 15) -> list[str]:
    """Termos mais característicos do vídeo.

    A contribuição de cada fala é ponderada pelo quadrado da sua nota: um
    bordão repetido em vinte falas irrelevantes não pode valer mais do que
    aparecer duas vezes no miolo.
    """
    falas = [Fala(k, float(s.get("inicio", s.get("start", 0.0)) or 0.0),
                  float(s.get("fim", s.get("end", 0.0)) or 0.0),
                  str(s.get("texto", s.get("text", "")) or "").strip())
             for k, s in enumerate(segmentos)]
    falas = [f for f in falas if f.texto]
    if not falas:
        return []

    pontuar_falas(falas)
    idf = _idf(falas)
    total: dict[str, float] = {}
    for fala in falas:
        peso = fala.nota ** 2
        for palavra in palavras_conteudo(normalizar(fala.texto)):
            total[palavra] = total.get(palavra, 0.0) + idf.get(palavra, 0.0) * peso

    if not any(total.values()):  # vídeo homogêneo: cai para TF-IDF puro
        for fala in falas:
            for palavra in palavras_conteudo(normalizar(fala.texto)):
                total[palavra] = total.get(palavra, 0.0) + idf.get(palavra, 0.0)

    return [p for p, _ in sorted(total.items(), key=lambda i: (-i[1], i[0]))[:quantidade]]
