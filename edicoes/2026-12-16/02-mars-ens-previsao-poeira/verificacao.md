# VERIFICAÇÃO — matéria 02 (Mars-ENS, previsão do tempo e da poeira em Marte) · edição de 16 de dezembro de 2026

Checagem feita em 18 de dezembro de 2026 contra o texto integral do preprint arXiv:2612.20405v1 (PDF de 22 páginas, 11 figuras e 1 tabela, licença CC BY 4.0), a página de resumo do arXiv, a cópia salva do post do Astrobiology.com e as 11 imagens extraídas; "p. N" é a página do PDF da versão v1, que coincide com a numeração impressa; "§N" é o N-ésimo parágrafo de texto da matéria, sem contar os marcadores de figura, na versão final.

## 1. Quanto foi conferido

- materia.md: cerca de 430 afirmações (cerca de 490 números, 17 citações diretas, nomes de pessoas, instituições, sondas, instrumentos e modelos, datas, relações de causa e efeito e atribuições).
- figuras.json: 11 legendas (cerca de 70 afirmações, com créditos, cores, painéis e posições dos marcadores), comparadas com a legenda original e com cada imagem.
- editorial.json e fonte.json: cerca de 30 afirmações (título, linha fina, chamada, estágio de publicação, identificadores, licença, contagem de páginas e figuras).
- Saldo: 15 erros ou imprecisões corrigidos (11 no texto, 4 nas legendas), 3 suavizações, 11 acréscimos de completude, 1 contexto externo acrescentado (com confirmação por busca) e 2 ajustes de metadados. Três parágrafos foram reorganizados por causa dos acréscimos (§17 dividido em §17 e §18; o antigo parágrafo dos erros com poeira prescrita dividido em §33 e §34; uma frase passou de §42 para §41). A matéria foi de 43 para 45 parágrafos e de 5.575 para 5.902 palavras.
- Validadores: `validar.py materia` APROVADO (5.902 palavras, 45 parágrafos, 11 figuras, 0 erro, 0 aviso); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO (11 figuras); `validar.py fonte` APROVADO. `estimativa_palavras` regravado com 5902.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §8. Estava: "segundo ele nenhum conjunto probabilístico como os usados hoje na Terra havia sido relatado para o planeta." Ficou: "...havia sido relatado para a previsão de Marte baseada em reanálise." Motivo: a fonte restringe a afirmação ("no such ensemble has been reported for the reanalysis-based forecasting of Mars"); sem a condição, a prioridade ficava exagerada, já que o próprio artigo cita o MarsNet, que relata incertezas quase calibradas. p. 2.
2. §8. Estava: "O registro contém só três tempestades globais". Ficou: "O registro da reanálise contém só três tempestades globais". Motivo: a fonte fala do registro da reanálise ("the reanalysis record contains three of them"); sondas viram outras tempestades globais (1971, 1977), e o §45 da própria matéria cita a de 1971. p. 2 e 15.
3. §9. Estava: "O ECMWF adotou o método em 1992, e seu conjunto tem hoje 51 membros." Ficou: "O ECMWF adotou o método em 1992, com 33 membros, e seu conjunto de médio prazo tem 51 desde 1996." Motivo: o conjunto operacional começou com 33 membros e passou a 51 em dezembro de 1996; o conjunto de prazo estendido do ECMWF tem hoje 101 membros, por isso "de médio prazo". Contexto externo, confirmado por busca (páginas do ECMWF).
4. §9. Estava: "Na Terra, os conjuntos viraram referência para a previsão de médio prazo, gerados por modelos como o GenCast... ou o AIFS-CRPS...". Ficou: "Na Terra, segundo o artigo, os conjuntos produzidos por redes neurais, como o GenCast... ou o AIFS-CRPS..., viraram referência para a previsão de médio prazo." Motivo: a frase da fonte trata dos conjuntos gerados por modelos generativos ou treinados com CRPS ("have become the reference"); é avaliação do autor e agora está atribuída. p. 2.
5. §5. Estava: "kelvins, unidade cujo grau equivale ao Celsius". Ficou: "kelvins, unidade em que a variação de 1 kelvin equivale à de 1 grau Celsius". Motivo: o kelvin não tem "grau"; o que se equivale é o tamanho do intervalo.
6. §11. Estava: "os *tokens*, de uns 600 quilômetros de lado". Ficou: "...de uns 600 quilômetros de lado no equador". Motivo: blocos de 2 por 2 pontos (10° por 10°) só medem cerca de 600 km no equador; encolhem em longitude rumo aos polos. p. 16.
7. §17. Estava: "a média do conjunto errou menos em 95,1% das combinações". Ficou: "...errou menos que a melhor referência em 95,1% das combinações" (frase agora em §18). Motivo: faltava o termo de comparação. p. 4.
8. §21. Estava: "Por isso, no painel da poeira da figura anterior, que inclui a temporada da tempestade, as curvas aparecem quase coladas." Ficou: "Isso ajuda a entender por que, no painel da poeira da figura anterior, que inclui a temporada da tempestade, as curvas aparecem quase coladas, exceto a da climatologia, bem mais alta, numa leitura do gráfico feita pela reportagem." Motivo: no painel c da Figura 2 a climatologia fica muito acima das demais (cerca de 0,57); a relação de causa é inferência da reportagem, não frase do artigo. p. 5.
9. §39. Estava: "sinal de que elas servem também à previsão comum." Ficou: "sinal, segundo o artigo, de que elas servem também à previsão da poeira fora das tempestades globais." Motivo: a fonte fala da poeira fora das tempestades ("serve the forecast of dust outside global storms"). p. 12–13.
10. §42. Estava: "aumenta o crescimento previsto em 30% e 63%". Ficou: "...em 30% no ano 25 e em 63% no 28". Motivo: faltava a qual tempestade cada número corresponde. p. 13.
11. §44. Estava: "distinção que pesa para as missões robóticas atuais e, segundo o artigo, para a futura exploração humana." Ficou: "distinção que pesa porque, segundo o artigo, uma previsão de vários sóis com medida de incerteza tem valor prático para as missões robóticas atuais e para a futura exploração humana." Motivo: o artigo não diz que a "distinção" pesa para a exploração humana; diz que a previsão com incerteza tem valor prático para as missões atuais e futuras. p. 1.
12. Legenda fig02. Estava: "o erro quadrático médio" e "na poeira... as curvas ficam quase coladas." Ficou: "a raiz do erro quadrático médio" e "...as curvas ficam quase coladas, exceto a da climatologia, bem mais alta." Motivo: a métrica é o RMSE; o painel c mostra a climatologia isolada no alto. p. 5.
13. Legenda fig06. Estava: "a razão entre dispersão e erro, perto de 0,8." Ficou: "...perto de 0,8 a partir das etapas de rodadas." Motivo: a fonte diz que a razão fica perto de 0,8 "from the first rollout stage on"; na etapa só com CRPS ela passa de 0,9 no início. p. 8.
14. Legenda fig08. Estava: "o erro médio de 23 previsões". Ficou: "o erro das 23 previsões iniciadas na fase de crescimento". Motivo: a métrica é o RMSE das 23 previsões de 183° a 200° de Ls, não um "erro médio". p. 10.
15. Legenda fig09. Estava: "a soma das mudanças previstas passo a passo (azul) chega a descer abaixo de zero." Ficou: "a soma das mudanças previstas passo a passo a partir da própria reanálise (azul) desce e chega a valores abaixo de zero, sem sentido físico por ser uma soma de variações." Motivo: a linha azul usa a reanálise como ponto de partida a cada passo (legenda original e p. 18); o valor negativo de profundidade óptica não é um estado físico. p. 11 e 18.

### Suavização

1. §7. Estava: "esses emuladores aprendem com milhões de exemplos como a atmosfera muda". Ficou: "esses emuladores aprendem, com um vasto arquivo de exemplos do passado, como a atmosfera muda". Motivo: "milhões" não se sustenta; décadas de reanálise a cada 6 horas dão dezenas de milhares de instantes (o próprio Mars-ENS tem 63.544 amostras de treino, p. 15).
2. §26. Estava: "diferença que mistura imperfeições da reconstrução e o fato de uma célula de quase 300 quilômetros não ser um ponto." Ficou: "diferença que o artigo não decompõe e que, na leitura da reportagem, deve somar imperfeições da reconstrução e o fato de...". Motivo: a explicação não está na fonte. p. 6.
3. §41. Estava: "o bastante para inverter o sinal da mudança prevista." Ficou: "o bastante, segundo o artigo, para inverter o sinal da mudança prevista." Motivo: os dois números citados (+0,047 e −0,036) não bastam sozinhos para inverter o sinal; a afirmação é do autor (ver pendência 3). p. 13.

### Completude

1. §6. Acrescentado o que a OpenMARS assimila: "perfis de temperatura e medidas da poeira na coluna obtidos pelo espectrômetro TES... e do radiômetro Mars Climate Sounder". p. 15.
2. §13. Acrescentados os pesos do treino: "a partir da segunda etapa delas, a nota pesa dez vezes mais a temperatura e a pressão da superfície e seis vezes mais a poeira." p. 17.
3. §14. Acrescentada a lacuna dos dados: "com uma lacuna nos dados entre meados do ano 27 e o início do 28" (de 86° de Ls do ano 27 a 13° do ano 28). p. 15.
4. §18 (novo, da divisão de §17). Acrescentadas as linhas da Tabela 1 que faltavam: vento zonal no nível alto, 13,4 e 19,2 m/s a 1 e 10 sóis, contra 17,4 e 21,7; temperatura no nível alto, 4,36 e 6,29 K, contra 5,60 e 7,79; temperatura do ar no nível mais baixo, 1,48 e 2,28 K, contra 2,29 e 2,83. p. 4.
5. §25. Acrescentado: "e esteve abaixo dos dois modelos pontuais em todas as antecedências, nas duas variáveis." p. 6.
6. §28. Acrescentado o erro do primeiro passo: "de 0,88 a 0,94 kelvin na temperatura da superfície". p. 8.
7. §32. Acrescentada a correlação de padrão da temperatura a meia altura: 0,68 com a poeira dada contra 0,33 na previsão livre (valores impressos na Figura 8). p. 10.
8. §33. Acrescentados os valores da melhor referência a 10 sóis: 5,59 e 14,4 K e 11,9 e 37,5 m/s. p. 10.
9. §36. Acrescentados o tamanho do conjunto e os inícios das oito previsões: "de 16 membros, iniciadas em 182°, 185°, 188° e 191° de Ls do ano 25 e em 260°, 263°, 266° e 269° do ano 28". p. 18.
10. §39. Acrescentados os controles da versão de Kolmogorov–Arnold: "contra −1% a 5% das sorteadas e −9% a 8% das equivalentes". p. 12.
11. §42. Acrescentado o conteúdo do critério fixado de antemão: "remover ao menos metade do crescimento desligando no máximo dez características sem mudar em mais de 1% o erro do ano de validação". p. 18.

### Contexto externo acrescentado

1. §9. "com 33 membros" e "tem 51 desde 1996" (ver Erros, item 3). Confirmado por busca na web: páginas do ECMWF sobre os 20, 25 e 30 anos da previsão por conjunto (início com 33 membros em 1992; 51 membros desde 11 de dezembro de 1996).
2. §18. "a uns 50 quilômetros de altitude numa estimativa da reportagem", para o nível σ = 0,009 (conta na seção 5).

### Metadados

1. §2. "preprint" passou a itálico na primeira ocorrência (*preprint*), como pedem as regras para termos em inglês; a explicação já estava na frase ("ainda sem revisão por pares").
2. editorial.json: `estimativa_palavras` de 5575 para 5902, número do validador. Título, linha fina, chamada, tags, fonte.json (identificador, DOI, data de envio, licença, 22 páginas, 11 figuras) conferidos e mantidos.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta:
- Opportunity no vale Perseverança, na borda oeste da cratera Endeavour; movida a energia solar; último contato em 10 de junho de 2018; missão declarada encerrada em fevereiro de 2019 (13/2/2019); mais de 14 anos de operação de um jipe planejado para 90 sóis (§1, §45). Confirmado por busca (NASA, JPL, Planetary Society).
- Curiosity alimentado por gerador de radioisótopos (§1). Fato consolidado.
- Mariner 9 em órbita de Marte em novembro de 1971 (14/11, em tempo universal), primeira sonda a orbitar outro planeta, com só os cumes dos vulcões de Tharsis acima da poeira (§5). Confirmado por busca (NASA).
- InSight pousou em 26 de novembro de 2018 em Elysium Planitia e encerrou as operações em dezembro de 2022 pela poeira nos painéis (§25). Confirmado por busca (DLR, Astronomy, agências).
- Atenuação exponencial da luz direta com a profundidade óptica (§5); realimentação poeira–aquecimento–vento (§6); poeira barra a luz, esfria o solo de dia e aquece a média atmosfera ao absorver radiação (§4, §32). Física consolidada.
- TES a bordo da Mars Global Surveyor; MCS a bordo da Mars Reconnaissance Orbiter (§6).
- Pangu-Weather (Huawei) e GraphCast (Google DeepMind), ambos de 2023, identificados pelos títulos das referências [16] e [17] do artigo; GenCast (Google DeepMind), identificado pela referência [27] (Price et al., Nature, 2025); AIFS-CRPS do ECMWF, no título da referência [28] (§7, §9).
- Lorenz e o caos atmosférico em 1963 (§9); transformer apresentado em 2017 (§10); dropout normalmente usado só no treino (§13); U-Net criada para imagens biomédicas, como diz o título da referência [32] (§19).
- Ano marciano de cerca de 687 dias terrestres e sol de 24 h 39 min (§11, §14, §44); longitude solar (Ls), temporada de grandes tempestades entre 180° e 360°, com o periélio nessa faixa (§20); pressão média na superfície de cerca de 600 Pa (§16).
- Tempestades globais de 1971, 2001, 2007 e 2018 (§45; lista não exaustiva, introduzida por "como em").
- Hellas com cerca de 2.300 km de diâmetro (§24).

Confiança média:
- ECMWF: conjunto de médio prazo com 51 membros em 2026 (50 perturbados e um de controle). Busca indicou página do ECMWF atualizada em junho de 2026 com 50 membros perturbados no médio prazo; não houve leitura direta da página.
- "Centenas de bilhões" de parâmetros nos maiores sistemas de IA (§10): ordem de grandeza consolidada, mas várias empresas não divulgam o número.
- Hellas como "a maior bacia de impacto bem preservada de Marte" (§24): descrição usual; Utopia é maior, porém soterrada.
- Datas dos anos marcianos pela convenção de Clancy et al. (2000): anos 34 e 35 de maio de 2017 a fevereiro de 2021; anos 24 a 32 do fim da década de 1990 a 2015 (§14). Tiradas do dossiê, sem nova busca.
- Altitudes dos níveis σ (uns 6 km e uns 50 km; §17 e §18): estimativas de ordem de grandeza da reportagem.

## 4. Pendências para o editor humano

1. Inconsistência da fonte, tempestade de 2018 com início em 185° de Ls: a p. 11 diz que a reanálise sobe "de 0,39 para 1,4" em 10 sóis; a p. 13 dá 1,51 para o mesmo início, e a curva da Figura 9f termina perto de 1,5. A matéria (§35) usa "perto de 1,5"; vale conferir numa eventual v2.
2. Inconsistência da fonte, faixa de 18% a 33% (p. 10): as quatro reduções listadas dão 26,0%, 33,4%, 27,1% e 22,5%; o limite de 18% não sai delas e deve vir de variáveis não listadas. A matéria (§33) mantém "segundo o artigo".
3. Inconsistência aparente da fonte (p. 13): as dez características de crescimento somam +0,047 por passo em 2018 e a amortecedora −0,036; o artigo diz que a amortecedora "inverte o sinal da mudança prevista", mas a soma desses dois números ainda é positiva (+0,011). Faltam as contribuições das demais características. A matéria (§41) atribui a frase ao artigo.
4. "As dez primeiras removem tudo" (p. 12): no gráfico da Figura 11a a curva passa de 100% com dez características (cerca de 117%, leitura aproximada da reportagem). A matéria segue o texto.
5. Dez características, sete descritas (p. 13): o artigo diz que as dez "se dividem em dois grupos" e descreve quatro mais três. A matéria (§40) reproduz a divisão sem explicar as três restantes.
6. Valores e descrições lidos em gráficos, não escritos no texto da fonte: curvas da poeira "quase coladas, exceto a da climatologia" (Figura 2c; §21 e legenda fig02); previsões de 2018 que "mantêm a poeira perto do valor inicial, ou a deixam cair" (Figura 9f–h; §35 e legenda fig09; coerente com os números da p. 13); linha azul abaixo de zero (Figura 9); "estável ou em queda" (legenda fig10); temperatura do solo oscilando de cerca de 195 a 285 K na Figura 1b (coerente com "mais de 80 K" da p. 3).
7. Estimativas e inferências da reportagem: 296 km por célula e 600 km por bloco no equador; uns 6 km (σ = 0,56) e uns 50 km (σ = 0,009); 1,4% da pressão média; 0,03% da luz direta com profundidade óptica 8 (conta para incidência vertical; a fonte não informa o comprimento de onda de referência da profundidade óptica); interpretação da diferença entre reanálise e InSight (§26); "desligar o freio sozinho não conserta o modelo" (§42); a relação entre a temporada da tempestade e as curvas coladas (§21).
8. Estágio de publicação: preprint v1 enviado em 13 de dezembro de 2026, sem revisão por pares e sem revista indicada (campo de comentários: "22 pages, 11 figures, 1 table"). Números podem mudar numa versão revisada; código e pesos só "upon publication" (p. 19).
9. Licença e direitos das figuras: CC BY 4.0 confirmada no link de licença da página de resumo do arXiv. As 11 figuras são do próprio artigo; crédito usado: "Crédito: Cheon (2026), arXiv:2612.20405 (preprint) · CC BY 4.0".
10. Contexto confirmado só por resumo de busca, sem abrir as páginas: datas da Opportunity, da InSight e da Mariner 9; 33 membros em 1992 e 51 desde 1996 no ECMWF; 51 membros no médio prazo em 2026.
11. Referências de 2026 citadas pelo artigo (Sonny, Sonny-ENS, MarsNet, Aircast-Mars, Mars 2.0, MarsCast e outras) não foram conferidas de forma independente; a matéria as menciona só como trabalhos citados pelo artigo.
12. Base de dados: a referência da OpenMARS se intitula "from 1999 to 2015", mas o estudo usa os anos marcianos 24 a 35 por meio de uma versão pronta para análise hospedada no Hugging Face (p. 19); o artigo não explica a extensão. A matéria não entra nesse ponto.
13. Endereços que não abriram: nenhum. Por instrução, o site Astrobiology.com não foi aberto nesta etapa; usou-se a cópia salva do post. A página do arXiv também não foi reaberta; usou-se a cópia baixada da página de resumo.
14. Forma: §34 ficou com 60 palavras depois da divisão exigida pelo limite de 160 palavras; está dentro da faixa do validador (55 a 185), mas o editor pode preferir outra divisão.
15. Versão conferida: arXiv:2612.20405v1 (13 de dezembro de 2026), PDF de 22 páginas.

## 5. Contas refeitas

- Luz direta com profundidade óptica τ: fração = e^(−τ). τ = 1: e^(−1) = 0,368, cerca de 37%. τ = 8: e^(−8) = 0,000335, cerca de 0,03%. (§5)
- Célula de 5° no equador: 2 × π × 3.389,5 km ÷ 72 = 21.297 km ÷ 72 = 295,8 km, cerca de 296 km. Bloco de 2 × 2 células: 10° ≈ 592 km, "uns 600 km". (§11)
- Blocos: grade de 36 × 72 pontos dividida em blocos de 2 × 2 = 18 × 36 = 648. (§11)
- Canais: 3 variáveis × 35 níveis = 105, mais pressão, temperatura da superfície, gelo de CO2 e poeira = 109. (§11)
- 40 passos × 1/4 de sol = 10 sóis. 10 sóis × 24 h 39 min 35 s = 246 h 35 min 50 s = 10 dias, 6 h e 36 min, "pouco mais de 10 dias e 6 horas". (§11)
- Treino: 3,2 + 0,9 + 0,6 + 1,2 + 1,8 = 7,7 horas, "menos de oito horas". (§10)
- Previsões de teste: 910 fora da temporada + 152 dentro = 1.062. (§21)
- Pressão: 600 Pa ÷ 101.325 Pa = 0,59%, "menos de 1%". 8,5 Pa ÷ 600 Pa = 1,42%, "cerca de 1,4%". (§16)
- Altitude do nível σ = 0,56: z ≈ −H × ln(0,56) = 0,58 × H; com altura de escala H de 10,8 a 11,1 km, z ≈ 6,3 a 6,4 km, "uns 6 km". Nível σ = 0,009: −ln(0,009) = 4,71; z ≈ 51 a 52 km, "uns 50 km"; 0,009 = 0,9% da pressão do solo, "menos de 1%". (§17, §18)
- Reduções com a poeira prescrita (p. 10): (5,38 − 3,98) ÷ 5,38 = 26,0%; (14,9 − 9,92) ÷ 14,9 = 33,4%; (10,8 − 7,87) ÷ 10,8 = 27,1%; (36,9 − 28,6) ÷ 36,9 = 22,5%. O máximo bate com "33%"; o mínimo de 18% não sai destes números. (§33)
- Ganho de habilidade: habilidade = 1 − CRPS ÷ CRPS de referência; 60% significa CRPS = 0,40 × referência, "nota 60% menor". (§23)
- Tokens do autoencoder: 7.943 estados × 648 blocos = 5.147.064, "5,1 milhões". (§38)
- Contribuições na tempestade de 2018: +0,047 − 0,036 = +0,011 por passo (ver pendência 3). (§41)
- Ano marciano: 687 ÷ 365,25 = 1,88 ano terrestre, "quase dois". (§44)
- Opportunity: de 25 de janeiro de 2004 a 10 de junho de 2018 = 14,4 anos, "mais de 14 anos". De 2018 a 2026 = 8 anos, "oito anos depois". (§1, §2)
- Anos de teste: o ano marciano 34 começa em 5 de maio de 2017 e o 36 em 7 de fevereiro de 2021 (convenção de Clancy et al.), logo os anos 34 e 35 vão "de maio de 2017 a fevereiro de 2021". (§14)

## 6. Figuras

- fig01 (Figure 1, p. 3): legenda fiel; painel b embaixo à esquerda e painel c embaixo à direita conferidos na imagem; linha "vermilion" descrita como laranja. Marcador depois de §11 (arquitetura e dados), antes de §12, que descreve o diagrama. Posição correta.
- fig02 (Figure 2, p. 5): corrigidas a métrica (raiz do erro quadrático médio) e a exceção da climatologia no painel da poeira; cores conferidas (laranja grossa, média do conjunto; azul escura, previsão única). Marcador depois de §16 (RMSE da pressão), antes de §17 ("Nos painéis"). Posição correta.
- fig03 (Figure 3, p. 6): legenda fiel; conjunto climatológico tracejado conferido. Marcador depois de §22 (CRPS). Posição correta.
- fig04 (Figure 4, p. 7): legenda fiel; correlações sob os mapas (0,54, 0,72, 0,47 contra 0,37, 0,51, 0,32) e escala vermelho/azul conferidas. Marcador depois de §24 (exemplo a 18,8° de Ls). Posição correta.
- fig05 (Figure 5, p. 7): legenda fiel; no painel c o Mars-ENS acompanha a linha preta da reanálise perto de 17 Pa. Marcador depois de §26 (comparação com a InSight). Posição correta.
- fig06 (Figure 6, p. 8): ajustada a frase sobre a razão dispersão/erro; cores do painel de cima (laranja, verde, azul, cinza) conferidas. Marcador depois de §28 (estágios de treino). Posição correta.
- fig07 (Figure 7, p. 9): legenda fiel; áreas de 0,74 a 0,85 conferidas nos painéis d–f. Marcador depois de §30 (áreas sob a curva ROC). Posição correta.
- fig08 (Figure 8, p. 10): ajustada a descrição do erro das 23 previsões; linha cheia (poeira dada) e tracejada (previsão livre) conferidas. Marcador depois de §32 (início em 188° de Ls). Posição correta.
- fig09 (Figure 9, p. 11): acrescentado que a linha azul parte da reanálise e que valores negativos não têm sentido físico. Marcador depois de §35 (tempestades dentro e fora do treino). Posição correta.
- fig10 (Figure 10, p. 12): legenda fiel; laranja com o ano da tempestade no treino, azul sem ele, linhas finas para os membros. Marcador depois de §37 (deixar uma tempestade de fora). Posição correta.
- fig11 (Figure 11, p. 14): legenda fiel; painel f no canto inferior direito, como diz §41. Marcador depois de §40 e antes de §41, que cita o painel. Posição correta.
- Nenhuma legenda cita outra figura pelo número do artigo. Créditos das 11: "Crédito: Cheon (2026), arXiv:2612.20405 (preprint) · CC BY 4.0", com autor, ano, veículo e estágio, e licença. Os recortes estão completos, sem eixo, painel ou rótulo cortado.
