# VERIFICAÇÃO — matéria 04 (vento solar, Marte, MAVEN) · edição de 5 de dezembro de 2026

Checagem feita em 6 de dezembro de 2026 contra o PDF do preprint (arXiv:2612.03616v1, 22 páginas), a página do arXiv salva (abs.html), o post do Astrobiology.com e as seis figuras extraídas. "p. N" é a página do PDF.

## 1. Quanto foi conferido

Cerca de 420 afirmações, pela minha contagem parágrafo a parágrafo: 356 na matéria (números, unidades, datas, nomes, instrumentos, afiliações, relações de causa e 22 trechos entre aspas), 36 nas seis legendas e textos alternativos de figuras.json e 26 em editorial.json e fonte.json. O total é aproximado: contei item por item em cada parágrafo, sem planilha. Todas as contas e conversões foram refeitas (lista na seção 5). As 22 citações entre aspas foram comparadas com a frase original em inglês: todas são tradução fiel de frase existente na fonte e nenhuma precisou de ajuste.

Resultado: 10 correções de erro ou imprecisão, 1 suavização, 4 acréscimos de completude e 2 acréscimos de contexto externo na matéria; 2 ajustes em editorial.json e 1 em fonte.json; nenhuma alteração em figuras.json. A matéria passou de 43 para 44 parágrafos (um parágrafo foi dividido para receber um dado que faltava).

Validação final: `validar.py materia`, `editorial`, `figuras` e `fonte` — todos APROVADO, 0 erro, 0 aviso. Contagem: 5.624 palavras pelo `wc -w` (5.676 pelo validador).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Ineditismo exagerado (parágrafo 2). Estava: "Segundo os autores, ela nunca havia sido caracterizada na faixa de distâncias que Marte percorre". Ficou: "ela ainda não havia sido caracterizada no vento solar diante de Marte, cuja órbita percorre a faixa entre 1,38 e 1,67 unidade astronômica". Motivo: os autores reivindicam o ineditismo para o ambiente marciano ("upstream of Mars", p. 1; "in the Martian plasma environment", p. 4), não para a faixa de distâncias; o próprio artigo cita a Ulysses e a Voyager 1 entre 1 e 10 au (p. 18), que inclui esse trecho.
2. Data (parágrafo 2). Estava: "Um estudo divulgado em 2 de dezembro de 2026 no repositório arXiv". Ficou: "enviado em 2 de dezembro de 2026 ao repositório arXiv". Motivo: 2 de dezembro é a data de envio ("Submitted on 2 Dec 2026", abs.html; carimbo lateral da p. 1); a data em que o arXiv o tornou público não consta do material.
3. Cabeçalho do PDF (parágrafo 4). Estava: "traz no cabeçalho apenas a indicação de versão preliminar de 3 de dezembro de 2026". Ficou: acrescentado "e a de que foi composto no AASTeX, o modelo tipográfico das revistas da Sociedade Astronômica Americana, detalhe que por si só não significa submissão a nenhuma delas". Motivo: o cabeçalho tem duas linhas, "Draft version December 3, 2026" e "Typeset using LATEX preprint style in AASTeX7.0.1" (p. 1); o "apenas" estava incompleto.
4. Localização da citação (parágrafo 5). Estava: "na primeira frase do artigo". Ficou: "na primeira frase da introdução". Motivo: a frase da fumaça da chaminé abre a seção 1 (p. 1); a primeira frase do artigo é a do resumo, citada mais adiante.
5. Voyager (parágrafo 9). Estava: "na velocidade medida pelas Voyager". Ficou: "em dados de velocidade da missão Voyager". Motivo: a fonte diz "using Voyager observations" (p. 3), sem afirmar que foram as duas sondas.
6. Logaritmo (parágrafo 31). Estava: "o logaritmo do número de pontos menos um". Ficou: "o logaritmo decimal". Motivo: qmax ∼ log(N) − 1 ≈ 4 para N = 172800 (p. 12) só fecha na base 10 (log10 = 5,24); com logaritmo natural daria 11.
7. Leitura de gráfico (parágrafo 35). Estava: curvas de κ "entre cerca de 5,9 e 6,6 na menor escala". Ficou: "5,9 e 6,7". Motivo: ampliando a Figura 6(a) (p. 16), a curva mais clara começa em ≈ 6,7; as demais ficam entre ≈ 5,9 e 6,4. O texto do artigo não dá esses valores.
8. Hipótese de Wawrzaszek (parágrafo 37). Estava: "enfraquece porque seus motores ficam para trás". Ficou: "porque seus motores perdem força com a distância". Motivo: "the weakening of solar drivers with distance" (p. 18).
9. ESCAPADE (parágrafo 43). Estava: "Suas medidas em dois pontos oferecem". Ficou: "Suas medidas multiponto, complementares às da MAVEN, oferecem". Motivo: "the multipoint measurements [...] complementary to those of MAVEN" (p. 19); "dois pontos" era dedução nossa.
10. Verbo forte demais (parágrafo 44, fechamento). Estava: "O que suas medidas mostram, por ora, é um empate". Ficou: "sugerem". Motivo: o equilíbrio entre os dois regimes é interpretação dos autores ("these results suggest", p. 18), como a própria matéria diz no parágrafo 38.

### Suavização

11. Formação dos autores (parágrafos 2 e 38, e linha fina). Estava: "três físicos" (duas vezes) e "Preprint de físicos da Argentina e dos Estados Unidos". Ficou: "três pesquisadores", "os três autores" e "Preprint de pesquisadores de instituições da Argentina e dos Estados Unidos". Motivo: a fonte dá afiliações (p. 1), não formação; Romanelli assina por um departamento de astronomia. Um resumo de busca só confirmou o vínculo de Nahuel Andrés com o Departamento de Física da UBA; nada encontrei sobre os outros dois.

### Completude (dado da fonte que faltava)

12. Parágrafo 16: nome do modelo do choque de proa, "o de Gruesbeck e colegas, de 2018" (legenda da Figura 1, p. 6).
13. Parágrafo 29: os sinais sintéticos preservam também "a anisotropia de variância" e destroem a coerência "de fase" (p. 9).
14. Parágrafo 34: o momento de quarta ordem "nesta amostra está na fronteira da confiabilidade estatística" (p. 17, "at the boundary of statistical reliability").
15. Parágrafos 37 e 38 (antigo 37, dividido em dois): acrescentada a comparação que os autores fazem com a literatura — na heliosfera interna, Sioulas e colegas viram aumento geral da curtose com o tempo de advecção, concentrado nas escalas de transição; além de 1 au, Cuesta e colegas viram a curtose cair com a distância (p. 18). A citação "estão aproximadamente equilibrados..." passou a ser atribuída a "esses resultados sugerem, segundo o artigo", como no original ("Taken together, these results suggest").

### Contexto externo acrescentado

16. Fim da MAVEN (parágrafos 41 e 43). A matéria citava entre os próximos passos "incorporar observações adicionais da MAVEN" sem dizer que a sonda não opera mais. Acrescentei, no parágrafo 41: "a NASA perdeu contato com a MAVEN em dezembro de 2025 e declarou a missão encerrada em junho de 2026, de modo que o acervo da sonda já não cresce"; e, no 43, que as observações adicionais "a esta altura só podem sair do arquivo da missão". Ver a ressalva sobre a base dessa informação na seção 4, item 1.
17. ESCAPADE (parágrafo 43). Estava: "missão de duas sondas gêmeas da NASA destinada a Marte". Ficou: "lançada em novembro de 2025 e ainda a caminho de Marte". Mesma ressalva (seção 4, item 1).

### Metadados

18. editorial.json: linha fina (item 11) e `estimativa_palavras` de 5438 para 5624.
19. fonte.json, campo `veiculo`: passa a registrar as duas linhas do cabeçalho do PDF e a ausência dos campos "Comments" e "Journal reference" na página do arXiv.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, por conhecimento consolidado e conta refeita, sem pesquisa adicional:
- Campo magnético na superfície da Terra entre 25 mil e 65 mil nT, logo "mais de dez mil vezes" os 2 nT do evento.
- Unidade astronômica ≈ 150 milhões de km; nanotesla = bilionésima parte do tesla; "fluxgate" = porta de fluxo.
- Vento solar previsto por Eugene Parker em 1958 (a fonte cita Parker 1958) e confirmado pela Mariner 2 em 1962.
- Kolmogorov, matemático soviético, 1941, expoente 5/3 (a fonte dá o ano e o valor).
- Prenomes que a fonte só traz como iniciais: Leonard Burlaga, Jasper Halekas, Roberto Benzi, Alexander Obukhov, Geoffrey Ingram Taylor (físico britânico), Andrei Kolmogorov.
- Cluster e MMS são quartetos de satélites; Tianwen-1 é chinesa; MAVEN é missão da NASA dedicada à alta atmosfera de Marte.
- Só Mercúrio tem órbita mais excêntrica que a de Marte entre os planetas; ano marciano de 687 dias.
- CONICET e CNRS descritos corretamente; JPL é da NASA; o método de Welch tira a média de espectros de segmentos sobrepostos.
- AASTeX é o modelo LaTeX das revistas da American Astronomical Society.

Confiança alta, confirmado diretamente:
- Astrobiology.com, 5 de dezembro de 2026, autor Keith Cowing, reproduz o resumo (página aberta; metadados `datePublished` 2026-12-05 e `author` Keith Cowing).
- O DOI 10.48550/arXiv.2612.03616 resolve (redireciona para arxiv.org/abs/2612.03616).
- Três periélios e três afélios no período (seis linhas tracejadas na Figura 2, p. 11).

Confiança média a alta:
- Choque de proa a "cerca de 1,6 raio de Marte" do centro, "uns 2 mil quilômetros acima da superfície". Coerente com a curva da Figura 1(c), que cruza o eixo em x ≈ 1,57 RM, e com um resumo de busca que dá ≈ 1,58 RM como média de modelos e raio de 3.390 km; (1,6 − 1) × 3.390 ≈ 2.030 km. O artigo não dá esse número.

## 4. Pendências para o editor humano

1. MAVEN e ESCAPADE: confirmar antes de publicar. As duas informações que acrescentei (itens 16 e 17) vêm só de resumos de resultados de busca. Não consegui abrir nenhuma das páginas: nasa.gov, pbs.org e os demais estão fora da rede liberada nesta sessão. Os resumos convergem: último contato com a MAVEN em 6 de dezembro de 2025, fim da missão declarado pela NASA em 3 de junho de 2026 (resultados de NASA, PBS, CBS, Smithsonian, Space.com, Astronomy.com, AIAA); ESCAPADE lançada em 13 de novembro de 2025, sobrevoos da Terra em novembro de 2026, chegada a Marte prevista para setembro de 2027 (resultados de NASA e UC Berkeley). Usei só mês e ano no texto. Se a conferência em science.nasa.gov/maven e science.nasa.gov/mission/escapade não confirmar, remover a última frase do parágrafo 41 e os dois trechos do parágrafo 43 ("que a esta altura só podem sair do arquivo da missão" e "lançada em novembro de 2025 e ainda a caminho de Marte").
2. Valores lidos em gráficos. Não estão no texto do artigo e são aproximados: campo de 10 a quase 30 nT e patamar de 4 a 5 nT (Figura 1b; o pico que leio é ≈ 27,5 nT); tempo de advecção de 90 a 260 h (Figura 2c); curtose 4,2–4,5 e 2,1 e expoente 1,28 (Figura 4); 5–6,5, 7,5–8,6 e 3,2–3,9 (Figura 5a); 105–207 h, seis curvas e 5,9–6,7 (Figura 6). Reli todos com as figuras ampliadas; a matéria já os apresenta como leitura nossa.
3. Contas da redação apresentadas como "pelas nossas contas" (94.050 minutos, 65 dias, 180,6 milhões de medidas, escalas em quilômetros e segundos): conferem, mas não são dados do artigo.
4. Horário de 15h59min36s (parágrafo 15): o artigo associa o horário ao intervalo (p. 5) sem dizer que é o instante t1; na figura a linha t1 cai nesse ponto. A matéria já usa a formulação cautelosa.
5. "Físicos": se o Sérgio souber a formação dos três, pode restaurar a palavra (item 11).
6. Status de publicação: é preprint, sem periódico indicado. Vale olhar a página do arXiv no dia da publicação para ver se surgiu nova versão ou referência de revista.
7. Direitos das figuras: licença não exclusiva do arXiv, direitos dos autores, não é Creative Commons. A reprodução se apoia no uso jornalístico com crédito; a decisão de embutir é editorial.
8. Dossiê: não alterei dossie.md, que continua dizendo "três físicos", "dados das Voyager", κ ≈ 5.9–6.6 na Figura 6 e MAVEN/ESCAPADE como "não confirmado". As etapas seguintes devem partir da matéria corrigida, não do dossiê, nesses pontos.
9. Não abri os trabalhos citados (Sioulas 2022, Cuesta 2022, Wawrzaszek 2019, Greco 2012 etc.): o que a matéria diz deles é o que o preprint diz deles.

## 5. Contas refeitas

- 90 min × 60 s × 32 Hz = 172.800 medidas; 1.045 × 172.800 = 180.576.000; 1.045 × 90 = 94.050 min = 65,3 dias.
- 182 h = 7,58 dias; 90 a 260 h = 3,75 a 10,8 dias.
- 1,38 au = 206,4 milhões de km; 1,67 au = 249,8 milhões; diferença 43,4 milhões = 113 distâncias Terra–Lua; 0,03 au = 4,49 milhões de km.
- di = 228/√3 = 131,6 km; 20, 100 e 1.000 di = 2.600, 13.000 e 130.000 km; a 326 km/s, 8,0 s, 39,9 s e 6,65 min; 130.000 km = 10,2 diâmetros da Terra.
- log10(172.800) − 1 = 4,24.
- 2026 − 1941 = 85 anos; 2026 − 1991 = 35 anos; dia 351 de 2014 = 17 de dezembro; na Figura 1, t1 cai em ≈ 16h00 e t2 em ≈ 18h12, intervalo de ≈ 2h12.
- 182 h × 326 km/s = 213,6 milhões de km = 1,43 au, coerente com a posição de Marte em janeiro de 2017 na Figura 2.

## 6. Figuras

As seis legendas em português foram comparadas com a legenda original e com a imagem: sem erros, nenhuma alteração. Os seis marcadores [[FIGURA:id]] estão junto do parágrafo que trata do assunto de cada figura (fig01 depois da passagem de 17 de dezembro de 2014; fig02 depois da distribuição temporal; fig03 depois do estudo de caso; fig04 depois dos dois testes aplicados ao caso; fig05 depois da curtose por distância; fig06 depois da análise por tempo de advecção): nenhum foi movido.

## 7. Rodadas finais (6 de dezembro de 2026)

Os números de parágrafo e as contagens de palavras das seções anteriores são os da versão conferida na checagem. Depois dela o material passou pelas etapas abaixo; o estado final está no último item.

- Revisão de estilo da reportagem: 55 trechos reescritos para cumprir as regras de redação (conectivos proibidos, tamanho dos parágrafos, termos explicados no primeiro uso). Uma nova conferência dessas frases contra a fonte foi iniciada e interrompida a pedido do editor; se algum dado causar estranheza, vale o que está no artigo.
- Auditoria da postagem curta e do kit: todas as afirmações da postagem, do bloco de SEO, do meta-texto e do briefing de imagens foram conferidas contra a reportagem e contra a fonte, e as correções foram aplicadas.
- Revisão final de formato (texto, figuras, metadados e navegação do site), com os seguintes ajustes nesta matéria:
  - reportagem: a primeira pessoa do plural deu lugar a «pelas contas da reportagem» e «lidos no gráfico pela reportagem»; a MAVEN passou a ser apresentada no segundo parágrafo;
  - postagem curta: fecho mais leve (saíram a data de lançamento e a descrição «sondas gêmeas» da ESCAPADE), linha final sobre o arXiv encurtada e cortes para o limite de 850 palavras;
  - linha fina reduzida a uma linha, chamada para redes encurtada e tags unificadas com as do kit.
- Os cortes e ajustes da postagem curta feitos nessa última revisão não passaram por nova conferência contra a fonte.
- Estado final: reportagem com 5.953 palavras em 46 parágrafos e 6 figuras; postagem curta com 828 palavras em 18 parágrafos (850 com o intertítulo, a linha da revista e o «Saiba mais»). Os seis validadores (`materia`, `figuras`, `fonte`, `editorial`, `kit` e `post`) terminam em APROVADO, sem erros.
