# Vídeo especial: voz da casa e formato dos arquivos

1. A pasta de trabalho e o `especial.json` · 2. A voz da casa · 3. As partes do roteiro · 4. O plano · 5. Regras da versão curta · 6. Tabelas do dossiê · 7. Correções

`$S` é a pasta de trabalho, na área de rascunho da sessão, fora do repositório. `$R` é a raiz do repositório.

## 1. A pasta de trabalho e o `especial.json`

`python3 -I $R/tools/especial/novo.py $S --nome … --titulo … --tema …` cria tudo:

| Caminho em `$S` | O que é |
|---|---|
| `especial.json` | configuração que as ferramentas leem |
| `fontes/` | fontes baixadas e `LEIA.md` (índice, juiz dos números, relógio, regras da pesquisa) |
| `dossie/NN-chave.md` | um dossiê por pesquisador |
| `roteiro/plano.md`, `roteiro/partes/pNN.md` | o plano e os capítulos |
| `roteiro/1-hora/` | a versão curta, sempre gerada: não se edita à mão |
| `regras/1-hora.txt` | os cortes da versão curta |
| `revisao/v1/`, `revisao/*.md` | a versão congelada para os revisores e os relatórios deles |
| `apoio/` | as seções do dossiê de apoio e as tabelas `audios.tsv`, `falas.tsv` e `imagens.tsv` |
| `prova/` | listas de frases novas e anotações da prova final |
| `entrega/` | os Word e PDF |

```json
{
  "nome": "apollo-11",
  "titulo": "Título do vídeo",
  "tema": "a missão Apollo 11, da NASA, de julho de 1969",
  "ppm": 150,
  "espaco": 1.36,
  "relogio": { "zero": "1969-07-16T10:32:00", "rotulo": "Hora de Brasília" },
  "enlaces": { "\\ba11_[0-9A-Za-z_-]+\\.mp3": "https://exemplo.org/audio/{0}" },
  "versoes": [{ "id": "1-hora", "regras": "regras/1-hora.txt", "espaco": 1.40, "apresentacao": "Versão de 1 hora do roteiro do vídeo especial do Space Today. Texto original.", "devolve": { "p08": "o que ajustar quando este capítulo volta" } }],
  "dossie": { "titulo": "Apollo 11: dossiê de apoio" }
}
```

- `nome` vira o começo do nome dos arquivos entregues. `ppm` é o ritmo de fala, em palavras por minuto.
- `relogio.zero` é a hora de Brasília, na época, do instante zero do tempo de missão; com ele, `000:10:00` vira "16/7, 10h42" nas tabelas. Sem tempo de missão, `null`.
- `enlaces`: expressão regular de um código usado nas deixas e o endereço dele (`{0}` é o código inteiro, `{1}` o primeiro grupo). Endereço escrito por extenso, DOI, arXiv e os códigos comuns da biblioteca da NASA já viram link sem isso. `sem_enlace` lista códigos que não devem virar link.
- `espaco` é o entrelinhas do Word: mexa nele, entre 1.30 e 1.42, quando sobrar uma linha sozinha na última página.
- `versoes` só entra no passo g. `devolve` descreve os capítulos que voltam para fazer uma versão intermediária.

## 2. A voz da casa

O Sérgio fala este texto sozinho, em voz alta. Escreva para o ouvido: quem ouve não vê aspas, não vê parágrafo e não volta a página.

- **Conversa.** "A gente", "você", "vocês". Frase curta, em média de dez palavras. Parágrafo de duas a quatro frases; uma frase boa pode ficar sozinha. Voz ativa, português falado e correto ("ter que", "pra" só dentro de fala).
- **Cena antes de explicação.** Lugar, hora, quem está ali, o que está em jogo. A explicação entra quando a pessoa já quer saber, com uma comparação do dia a dia que não distorça (refaça a conta da escala).
- **Número para ouvir.** Por extenso, arredondado, com a unidade dita, no máximo uns dois por frase. O valor exato fica no dossiê.
- **Hora de Brasília**, sempre avisada. Nunca dois fusos na mesma frase.
- **Fala entre aspas só a que existe**, traduzida para o português que alguém falaria. Dá para saber de ouvido quem fala: o nome vem logo antes ou logo depois.
- **Nada inventado:** nem gesto, nem pensamento, nem clima, nem sentimento. O que não tem fonte não entra.
- **O tamanho da certeza aparece na fala.** Lembrança de décadas depois: "contou trinta anos depois". Lenda: "contam que". Conta nossa: "pelas nossas contas". Estimativa: "a estimativa da época". Plano é plano, preprint é preprint.
- **Superlativo só com fonte**, com o recorte exato ("a primeira vez que alguém…", e não "a maior da história").
- **Gente.** Quem aparece ganha função em poucas palavras; quem volta depois de muito tempo ganha um lembrete. Nome que só passa vira função ("o diretor do voo"), e o crédito fica na linha de fonte.
- **Os dois lados.** O adversário também é gente; o herói também tem passado; os mortos são de todos os lados; as mulheres e o pessoal do chão têm nome. Morte, doença, vício, prisão e guerra com respeito, sem exploração.
- **Aberturas e fechos variados.** No máximo um terço dos capítulos abre com hora ou data. Nem todo capítulo termina em frase de efeito: alguns terminam numa fala, numa imagem, numa informação seca.
- **Leia em voz alta.** Duplo sentido, cacofonia e trava-língua só o ouvido pega.

Ficam de fora: travessão; a fórmula "não é X, é Y"; fileira de perguntas; lista de três adjetivos; moral da história; saudação, pedido de inscrição e "no vídeo de hoje"; e as palavras que `monta.py` acusa (além disso, no entanto, vale ressaltar, em suma, por fim, fascinante, incrível, surpreendente, revolucionário, impressionante, intrigante, inovador, dessa forma, sendo assim, diante disso, dito isso, mergulhar em, desvendar, fronteira final, nos dias de hoje, um marco, divisor de águas, sem precedentes, épico, literalmente, absolutamente, completamente, totalmente, por outro lado).

| Assim não | Assim |
|---|---|
| "No dia 7 de janeiro de 1610, Galileu Galilei fez uma descoberta revolucionária, que mudaria para sempre a nossa visão do cosmos." | "Janeiro de mil seiscentos e dez, em Pádua. Galileu aponta a luneta para Júpiter e vê três estrelinhas em fila. Na noite seguinte, elas tinham mudado de lugar." |
| "A temperatura atingiu incríveis 5.500 °C, sem precedentes." | "Lá dentro fazia cinco mil e quinhentos graus. É a temperatura da superfície do Sol." |

## 3. As partes do roteiro

Um arquivo por capítulo, `p00.md`, `p01.md`… O capítulo que o editor vê como 1 é o `p00`. A primeira linha é `## Título`; depois, um parágrafo de fala por bloco, separados por linha em branco. `*palavra*` sai em itálico.

```
## Título do capítulo

Parágrafo de fala.

"Fala traduzida", disse Fulana, no rádio.

[IMAGEM: o que mostrar, CÓDIGO, crédito; de quem é, se tem dono]
[ÁUDIO: "original em inglês", arquivo.mp3, 12min40; o público não ouviu na hora]
[VÍDEO: o que mostrar, arquivo.mp4, de 3min10 a 3min50]
[FONTE: documento, página ou horário, endereço]
[NOTA: aviso ao editor: resultado de busca, tradução nossa, cuidado com a cena]
```

As linhas entre colchetes ficam logo depois do trecho a que se referem, uma por linha, e só saem na versão de edição. Todo capítulo tem pelo menos uma `[FONTE: …]`. O que só foi visto em resultado de busca leva `[NOTA: resultado de busca, confirmar antes de gravar]`: essas notas viram a lista de confirmações da mensagem final.

## 4. O plano (`roteiro/plano.md`)

No alto: a promessa do vídeo em duas frases, o ângulo que os outros não contam, o que há de Brasil na história e os fios (de cinco a oito), cada um com onde é plantado, lembrado e pago. Depois, a tabela:

| Parte | Título | Pergunta que fica no ar | O que acontece | Dossiês | Fios | Como termina | Palavras |
|---|---|---|---|---|---|---|---|

## 5. Regras da versão curta (`regras/1-hora.txt`)

A curta é o texto completo menos os cortes; corrigiu o completo, ela sai corrigida junto. Uma regra por linha:

```
// comentário
FORA p02 p07 p11
@@ p04
CORTA Primeiras palavras do trecho ... últimas palavras.
TROCA trecho exato => texto novo
TROCA2 Primeiras palavras ... últimas palavras. => texto novo // e aqui começa outro parágrafo
```

`CORTA` e `TROCA2` vão do início ao fim, incluídos os dois. Cada início (e cada trecho de `TROCA`) aparece uma vez só na parte. `TROCA ## Título => ## Outro título` muda o título. Se uma correção no texto completo mexer num trecho citado aqui, `monta.py` acusa a regra que não casou.

## 6. Tabelas do dossiê

Texto separado por tabulação, com o cabeçalho na primeira linha, em `$S/apoio/`. A coluna `parte` leva o arquivo (`p13`; mais de uma, `p13 p20`); no documento sai o número que o editor vê.

- `audios.tsv`: `parte`, `tempo` (HHH:MM:SS de missão, ou data e hora), `quem` ("Fulano, rádio"), `original` (entre aspas), `legenda` (a tradução, igual à do roteiro), `arquivo`, `endereco`, `minuto` (medido no som: "14min03").
- `falas.tsv`: `parte`, `fala` (como está no roteiro, sem as aspas), `quem` ("069:34:12 Fulano, gravador de bordo" ou "Fulana, entrevista de 1999"; um hífen se as aspas não são fala de ninguém), `original` (vazio se só foi lida em tradução), `fonte` (arquivo e linha, uso interno). `monta.py` casa cada fala do roteiro atual com esta tabela e lista as que ficaram sem par.
- `imagens.tsv`: `parte`, `momento`, `mostra`, `codigo`, `endereco`, `credito`, `dono` ("livre" ou o nome do dono), `fazer` (para as que têm dono: pedir licença, trocar por qual), `conferida` (sim ou não). As livres e as de terceiros saem em tabelas separadas.

Marcas que `monta.py` preenche nas seções `apoio/NN-*.md`: `{{AUDIOS}}`, `{{IMAGENS}}`, `{{TERCEIROS}}`, `{{FALAS}}`, `{{VERSAO 1-hora}}` (mapa da curta e o que saiu), `{{DEVOLVE 1-hora}}` (como chegar à intermediária), `{{PALAVRAS}}`, `{{DURACAO}}`, `{{CAPITULOS}}` e as três últimas com o nome da versão (`{{DURACAO 1-hora}}`). Número de palavras e duração nunca são digitados à mão: envelhecem na primeira correção.

## 7. Correções (`trocas.py`)

```
@@ p17.md
<<<
trecho como está hoje, exato
===
trecho novo (vazio apaga)
>>>
```

`python3 -I $R/tools/especial/trocas.py $S/roteiro/partes $S/revisao/correcoes-1.txt`. Troca que não casa é listada e as outras entram; rodar de novo não repete as já feitas.
