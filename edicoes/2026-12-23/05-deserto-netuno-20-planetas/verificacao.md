# VERIFICAÇÃO — matéria 05 (20 planetas validados no deserto netuniano) · edição de 23 de dezembro de 2026

Checagem adversarial feita em 24 de dezembro de 2026 contra o PDF completo de Gomez Barrientos et al., "How is the Neptune Desert Populated? Insights from 20 Newly Validated Planets" (arXiv:2612.31483v1, 38 páginas, aceito para publicação na revista The Astronomical Journal segundo o registro do arXiv), conferindo tabelas, eixos e equações diretamente nas páginas; "p. N" indica a página do PDF do arXiv.

## 1. Quanto foi conferido

- materia.md: cerca de 340 afirmações (números, unidades, incertezas, datas, nomes, instrumentos, instituições, atribuições, relações de causa e efeito e 21 citações diretas traduzidas). Todas as citações entre aspas correspondem a frases existentes no artigo, sem condição suprimida.
- figuras.json: cerca de 70 afirmações nas 8 legendas e textos alternativos, comparadas com as legendas originais e com as imagens.
- editorial.json: cerca de 15 afirmações (título, linha fina, chamada, fontes).
- fonte.json: cerca de 70 itens (58 autores na ordem do PDF, afiliações, identificadores, licença, datas), sem erro encontrado.
- Total aproximado: 495 afirmações.
- Saldo: 15 erros ou imprecisões corrigidos (11 no texto, 4 nas legendas), 12 suavizações, 7 acréscimos de completude e 1 correção de metadado. Nenhum erro grave de número na fonte foi encontrado: os valores das Tabelas 3 e 5, as probabilidades de falso positivo, os valores p, as dispersões de velocidade e as velocidades de rotação estavam corretos.
- Validadores, depois das correções: materia APROVADO (5.789 palavras, 46 parágrafos, 8 figuras no texto); editorial APROVADO; figuras APROVADO. A estimativa_palavras de editorial.json foi regravada com 5.789.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 12. Estava: "Com esse critério [...] saíram TOI-323, TOI-4331, TOI-5657, TOI-6597 e TOI-7143." Ficou: "[...] saíram TOI-323, TOI-4331, TOI-5657, TOI-6597 e TOI-7143, cujas curvas de solo mostraram trânsitos cromáticos na própria estrela ou quedas vindas de outra estrela do campo." Motivo: o artigo exclui os cinco porque as curvas eram compatíveis com trânsito cromático no alvo ou com evento fora do alvo; o texto atribuía todos à cromaticidade (p. 4).
2. Parágrafo 18. Estava: "Nas 18 estrelas observadas do solo, as profundidades [...] concordaram com a do TESS". Ficou: "Em 17 das 18 estrelas observadas do solo [...]". Motivo: as curvas de solo de TOI-5638 não detectaram o trânsito de 457 ppm, de modo que não houve comparação de profundidade para essa estrela (p. 22).
3. Parágrafo 18. Estava: "TOI-3356 b e TOI-6823 b foram validados apenas com o TESS e as imagens do SOAR, porque, em cada caso, só duas outras estrelas [...] caem na abertura do satélite." Ficou: "[...] foram validados apenas com o TESS e as imagens do SOAR; a chance de o sinal vir de uma vizinha ficou baixa porque, em cada caso, só duas outras estrelas [...]". Motivo: no artigo, as duas estrelas fracas explicam a NFPP baixa, não a ausência de curvas de solo (pp. 15–16 e 23).
4. Parágrafo 21. Estava: espectros e distâncias "deram temperaturas, raios e massas" (como se fosse para todas). Ficou: "[...] para 12 estrelas; para as demais, os valores vêm do Gaia ou do catálogo de estrelas do TESS." Motivo: notas da Tabela 3 (p. 13): 12 estrelas com parâmetros de TRES, HIRES ou NEID; 2 com parâmetros do Gaia GSP-Spec; 6 com valores do TIC.
5. Parágrafo 21. Estava: "Todas as 14 com metalicidade determinada no estudo". Ficou: "Todas as 14 com metalicidade listada na tabela do estudo". Motivo: TOI-3356 e TOI-6349 têm metalicidade do Gaia GSP-Spec, não de espectros do estudo (Tabela 3, p. 13).
6. Parágrafo 24. Estava: a Ariel "vai estudar a atmosfera de centenas de exoplanetas". Ficou: "de cerca de mil exoplanetas". Motivo: contexto externo; a ficha técnica da ESA dá cerca de 1.000 exoplanetas.
7. Parágrafo 25. Estava: "16 dos 20 novos planetas têm períodos entre 1,9 e 2,9 dias". Ficou: "entre 2,0 e 2,9 dias". Motivo: os 16 períodos vão de 1,979 a 2,912 dias, que arredondam para 2,0 e 2,9 (Tabela 5, p. 25).
8. Parágrafo 30. Estava: "Há cerca de duas décadas se sabe [...]". Ficou: "Há mais de duas décadas se sabe [...]". Motivo: contexto externo; a correlação entre metalicidade e gigantes gasosos vem de trabalhos de 1997 a 2005 (Gonzalez; Santos e colegas; Fischer e Valenti).
9. Parágrafo 31. Estava: "Quanto menor ele é, mais improvável que as duas populações sejam iguais". Ficou: "Quanto menor ele é, mais difícil atribuir ao acaso a diferença entre as amostras". Motivo: interpretação incorreta do valor p; o artigo usa o teste para avaliar se as amostras são compatíveis com uma mesma distribuição (p. 25).
10. Parágrafo 33. Estava: "10 mil grupos simulados de estrelas comuns do Gaia". Ficou: "10 mil grupos de estrelas comuns do Gaia, sorteados por Monte Carlo e pareados [...]". Motivo: são conjuntos sorteados de estrelas reais de campo, não estrelas simuladas (p. 26).
11. Parágrafo 43. Estava: "na astrometria do futuro Gaia DR4, a próxima grande liberação de dados do satélite". Ficou: "na astrometria do Gaia DR4, a quarta grande liberação de dados do satélite europeu". Motivo: o artigo diz "upcoming", mas a página da ESA marca a DR4 para 2 de dezembro de 2026, antes desta edição; o texto ficou correto nos dois casos (ver pendência 4) (p. 32).
12. Legenda fig01. Estava: "No detalhe colorido está a imagem reconstruída." Ficou: "No detalhe colorido está a imagem do campo (nos quadros do SOAR, a função de autocorrelação da imagem speckle)." Motivo: o artigo diz que os quadros do SOAR mostram funções de autocorrelação (p. 9).
13. Legenda fig02. Estava: "As quedas vão de cerca de 0,05% a 0,6% do brilho." Ficou: "Pela leitura dos gráficos, as quedas vão de cerca de 0,05% (TOI-5638 b) a 0,6% (TOI-3694 b) do brilho." Motivo: o valor é leitura de gráfico e não está no texto da fonte. Pelo quadrado da razão de raios dá 0,53%; a queda observada é mais funda por causa do escurecimento de borda. O parágrafo 16 passou a dizer que a sua conta usa o quadrado da razão de raios.
14. Legenda fig03. Estava: "a cor dos pontos indica o filtro, do violeta ao amarelo". Ficou: "(do violeta ao amarelo nas faixas g′, r′, i′ e z; outras cores nos demais filtros)". Motivo: a figura tem também pontos verdes (R), azul-esverdeados (V), rosados (I+z) e azuis (J) (pp. 18–20).
15. Legenda fig03. Estava: "A profundidade da queda é compatível em todas as cores [...]". Ficou: "Onde o trânsito aparece, a profundidade é compatível em todas as cores [...]; em TOI-5638 b, raso demais para o solo, a queda não se distingue do ruído." Motivo: no painel de TOI-5638 b não aparece trânsito nas curvas de solo (pp. 19 e 22).

### Suavização

1. Parágrafo 5. Estava: "A escassez [...] nasce de dois processos físicos distintos." Ficou: "nasceria da combinação de dois processos físicos distintos." Motivo: "is instead thought to arise from a combination of" (p. 2).
2. Parágrafo 6. Estava: "envelopes enormes". Ficou: "envelopes substanciais". Motivo: "substantial envelopes" (p. 2).
3. Parágrafo 9. Estava: "Os impostores mais comuns são binárias eclipsantes". Ficou: "Entre os impostores mais comuns estão as binárias eclipsantes". Motivo: o artigo não as aponta como os mais comuns; ele trata a cromaticidade como assinatura típica delas (pp. 4 e 31).
4. Parágrafo 10. Estava: "e pertencem à população das superterras e mininetunos". Ficou: "e provavelmente pertencem". Motivo: "are most likely drawn from" (p. 3).
5. Parágrafo 22. Estava: "o que os autores atribuem provavelmente ao corte inicial na NFPP". Ficou: "o que, segundo os autores, provavelmente reflete um viés do corte inicial na NFPP". Motivo: fidelidade a "This likely reflects a bias introduced by" (p. 31).
6. Parágrafo 27. Estava: dados "abertos no repositório Zenodo". Ficou: "disponíveis". Motivo: o artigo diz "available"; o Zenodo não foi aberto (p. 24).
7. Parágrafo 29. Estava: "essas passagens arrancam o envelope gasoso, camada por camada". Ficou: "essas passagens podem arrancar o envelope gasoso externo". Motivo: "these passages can strip the outer gaseous envelope"; "camada por camada" não está na fonte (p. 29).
8. Parágrafo 32. Estava: "como o levantamento California-Kepler". Ficou: "semelhante à do levantamento California-Kepler". Motivo: "analogous to the California Kepler Survey" (p. 25).
9. Parágrafo 34. Estava: diferença atribuída "à definição de deserto adotada por aqueles autores". Ficou: "à diferença entre as definições de deserto adotadas nos dois estudos". Motivo: "This gap stems from the different desert definitions used in each study" (p. 26).
10. Parágrafo 41. Estava: raios inflados "impedem estimar a composição". Ficou: "impedem estimar com segurança a composição". Motivo: "interior models cannot reliably account for this inflation" (p. 30).
11. Parágrafo 42. Estava: os dez candidatos "têm trânsitos em forma de U [...] para que uma vizinha seja a fonte". Ficou: "em geral têm trânsitos em forma de U [...] para que uma vizinha possa ser a fonte". Motivo: "generally exhibit", "could host" (p. 31).
12. Parágrafo 43. Estava: medir a obliquidade "separaria os dois canais". Ficou: "ajudaria a distinguir os dois canais". Motivo: "offer another direct observational test to further distinguish" (p. 32).

### Completude

1. Parágrafo 10: acrescentado que as fronteiras de Castro-González et al. chegam a cerca de 10 raios terrestres em períodos curtos (p. 3).
2. Parágrafo 12: os quatro excluídos por falta de curvas de solo ainda tinham probabilidades preliminares acima dos limites finais (FPP > 0,015 e NFPP > 10⁻³) (p. 4).
3. Parágrafo 15: os ajustes supuseram órbitas circulares, depois que testes com a excentricidade livre deram valores compatíveis com zero em todos os planetas (p. 13).
4. Parágrafo 30: tamanhos das amostras de origem (26 das 52 estrelas da crista, 75 das 136 da savana, 313 das 484 com Júpiteres quentes) (p. 25).
5. Parágrafo 34: dispersão das hospedeiras de Júpiteres quentes, cerca de 36 km/s (Hamer & Schlaufman 2019) (p. 26).
6. Parágrafo 37 (o antigo parágrafo foi dividido, e o 38 é a segunda metade): ressalva de Hallatt et al. (2026) sobre a supressão da aceleração em órbitas fortemente retrógradas, que o artigo considera raras porque a maioria dos Júpiteres quentes em estrelas G tem órbita alinhada (p. 29).
7. Parágrafo 39: entre as tendências explicadas pela migração de alta excentricidade está a presença de estrelas velhas, quase ausentes entre as hospedeiras de Júpiteres quentes (p. 32).

### Contexto externo acrescentado

Nenhum contexto externo novo. Houve uma correção de contexto já presente: o número de exoplanetas da Ariel (item 6 dos erros), conferido na ficha técnica da missão no site da ESA.

### Metadados

1. editorial.json: estimativa_palavras passou de 5.589 para 5.789 (contagem do validador).
2. fonte.json: conferido e sem alterações. Os 58 autores estão na ordem do PDF, as afiliações batem com a numeração das pp. 1–2, o DOI do arXiv e a licença não exclusiva do arXiv estão certos, e a data de envio é 18 de dezembro de 2026.

## 3. Contexto externo mantido (não está na fonte)

Grau alto (fato consolidado, conferido por conhecimento de referência; as contas estão na seção 5):
- Kepler e TESS são observatórios da NASA. O artigo diz que o TESS cobre a maior parte do céu desde 2018.
- Temperatura efetiva do Sol, cerca de 5.770 K. Rotação equatorial do Sol, cerca de 2 km/s.
- Pixels do TESS de 21 segundos de arco.
- Óptica adaptativa com espelho deformável. Interferometria speckle com exposições curtas; o artigo dá 0,06 s e 40 ms.
- Nomenclatura: o candidato TOI-XXXX.01 vira TOI-XXXX b quando o planeta é validado ou confirmado (o artigo usa as duas formas).
- TOI-849 b como o planeta do artigo de Armstrong et al. (2020, Nature), que o artigo cita sem dar o nome do planeta.
- Keck I, de 10 metros, no Havaí. Gaia é satélite da ESA. A AJ é revista da Sociedade Astronômica Americana.
- Observatório do Cáucaso, na Rússia; o artigo dá o nome e a afiliação moscovita. WIYN, em Kitt Peak, no Arizona; o artigo dá Kitt Peak.
- Raios e massas de referência: Terra 6.371 km e 5,51 g/cm³; Netuno 24.622 km, 3,88 raios terrestres e 17,15 massas terrestres; Júpiter cerca de 70 mil km; semieixo de Mercúrio 57,9 milhões de km; lado diurno de Mercúrio cerca de 700 K.
- 51 Pegasi b, anunciado em 1995 por Michel Mayor e Didier Queloz.
- Correlação entre metalicidade da estrela e gigantes gasosos, conhecida há mais de duas décadas.
- Freio magnético pelo vento estelar. A equação de Skumanich (expoente −1/2) está na p. 27; o prenome de Skumanich, Andrew, é contexto.
- v sin i medido pelo alargamento das linhas espectrais. Velocidade radial como "bamboleio" da estrela.
- Efeito Rossiter-McLaughlin.
- Núcleo diluído de Júpiter sugerido pelos dados de gravidade da Juno.
- Magnitude limite a olho nu, cerca de 6, usada na comparação do parágrafo 16.

Grau médio:
- Ariel vai observar cerca de 1.000 exoplanetas: a ficha técnica da ESA confirma o número, mas as páginas da ESA divergem na data de lançamento (2029 ou 2031), que o texto não usa.
- Universidade de Warwick como instituição de Lockley e colegas: vem da reportagem do Space Today de 11 de dezembro de 2026, conferida naquela edição, e não deste PDF.

Itens que pareciam externos mas estão no artigo: o ExoFOP é operado pelo Caltech para a NASA, e Brasil é parceiro do SOAR e do Gemini (agradecimentos, pp. 33–34); a pesquisa teve apoio do programa USCAPS, ligado à Ariel (p. 33).

## 4. Pendências para o editor humano

1. Estágio de publicação: "Accepted for publication in The Astronomical Journal" vem do campo Comments do arXiv. Não há volume, página nem DOI da revista. A versão conferida é a v1 do arXiv (enviada em 18 de dezembro de 2026; o cabeçalho "Draft version December 22, 2026" é a data de composição do arquivo). Números e redação podem mudar na versão final.
2. Licença e direitos: as figuras vêm da versão do arXiv, sob a licença não exclusiva de distribuição do arXiv, que não é licença aberta. A reprodução é para fins jornalísticos, com crédito. A Figura 3 foi montada com os três trechos das pp. 18–20, e as Figuras 1 e 2 com os dois trechos de cada uma, sem alterar o conteúdo. Convém confirmar o uso com os autores ou a revista.
3. Valores lidos em gráficos (não estão no texto da fonte): dois planetas do deserto com cerca de 10 g/cm³ (parágrafo 26, Figura 4 do artigo); quedas de 0,05% a 0,6% (legenda fig02); posições das linhas no histograma de cinemática (legenda fig06); metalicidades acima de cerca de 0,1 dex no histograma (legenda fig08); proximidade dos 16 planetas com a borda externa do deserto (parágrafo 25; os períodos vêm da tabela, mas "perto da borda" é leitura da figura).
4. Gaia DR4: o artigo a chama de "upcoming", e a página da ESA dá 2 de dezembro de 2026 como data de lançamento, ainda com verbos no futuro. Não foi possível confirmar se os dados já saíram. O texto ficou neutro ("a quarta grande liberação de dados").
5. Inconsistências internas da fonte, registradas e não resolvidas: (a) "about ∼25" planetas conhecidos (p. 2) contra 28 publicados na análise de população (p. 24); a matéria registra os dois números; (b) "five of our targets" com só quatro alvos listados para o Gemini (pp. 7 e 9); a Tabela 1 tem quatro, e a matéria cita os quatro; (c) na seção de TOI-5646 aparece "TIC 351599985", que é o número de TOI-7148 (pp. 13 e 22); (d) datas do CMO e do ULMT diferentes entre texto e Tabela 2 (pp. 7–8); (e) 46,76 e 41,69 ± 3,76 km/s (p. 26) contra 46,8 e 41,7 ± 3,8 km/s (p. 29), por arredondamento; (f) "107 Gaia DR3 stars" na amostra de campo (p. 26), provavelmente 10⁷ com o expoente perdido (não usado na matéria).
6. Inferências e contas da redação, identificadas no texto: 13 países nas afiliações; "só TOI-4478 b reuniu quatro observatórios, em quatro filtros" (contagem da Tabela 2); distâncias em anos-luz; brilho da companheira de TOI-1701 em vezes; razões de tamanho, massa e densidade; 1 em 1.250 estrelas; 3σ recalculado; os 16 planetas entre 2,0 e 2,9 dias.
7. O número "∼40% da amostra com FPP > 70%", atribuído a este trabalho na reportagem de 11 de dezembro, não aparece neste PDF e não foi usado.
8. Endereços: astrobiology.com não foi aberto, por instrução da produção (o post estava nos arquivos). Zenodo (doi:10.5281/zenodo.21142202) e ExoFOP não foram abertos porque não estão liberados, e os dados do Zenodo não foram conferidos. A ficha técnica da Ariel no site da ESA e a página da Gaia DR4 abriram.
9. A amostra de 18 estrelas usada na rotação e a de 45 na cinemática são pequenas; a matéria mantém as ressalvas dos autores.
10. Contas da redação que surgiram depois da checagem (ver seção 7): na reportagem, os 29 graus do disco da estrela vistos de TOI-5638 b como "um sexto do arco que vai de um horizonte ao outro" (29 / 180 = 0,16; parágrafo 1); na postagem, "umas oito vezes a distância Terra-Lua" para TOI-5638 b (3,06 milhões de km / 384.400 km = 7,96; parágrafo 10). A segunda usa a distância média Terra-Lua, valor de referência que não está na fonte.

## 5. Contas refeitas

- Período de TOI-5638 b: 1,003447 − 1 = 0,003447 dia; 0,003447 × 1.440 min = 4,96 min, ou seja, "cinco minutos a mais que 24 horas".
- Distância de TOI-5638 b ao centro da estrela: a/R⋆ = 4,00 e R⋆ = 1,10 R☉, então a = 4,40 × 695.700 km = 3,06 milhões de km. Pela terceira lei de Kepler, com M⋆ = 1,12 M☉: a = (1,12 × (1,003447/365,25)²)^(1/3) = 0,0204 UA = 3,05 milhões de km. "Pouco mais de 3 milhões de km": confere.
- Comparação com Mercúrio: 57,9 / 3,06 = 18,9, "quase 19 vezes".
- Tamanho aparente da estrela vista de TOI-5638 b: 2 × arcsen(1/4,00) = 2 × 14,48° = 28,96°, "uns 29 graus".
- Raio de TOI-5638 b: 2,56 / 3,88 = 0,66, "dois terços do raio de Netuno".
- 2.042 K − 273,15 = 1.768,85 °C, "perto de 1.770 °C".
- TOI-4478 b: 7,83 / 3,88 = 2,02 ("cerca do dobro" de Netuno); 7,83 × 6.371 km = 49.885 km ("quase 50 mil km"); 49.885 / 24.622 = 2,03; 49.885 / 69.911 = 0,71 ("uns 70%" de Júpiter).
- TOI-7008 b: 0,840693 dia × 24 = 20,18 h, "20,2 horas".
- Alvos do Gemini a 188 e 315 pc: 188 × 3,2616 = 613 anos-luz; 315 × 3,2616 = 1.027 anos-luz, "610 a 1.030 anos-luz".
- Companheira de TOI-1701: 10^(6,7/2,5) = 479 e 10^(6,82/2,5) = 535, "cerca de 500 vezes" mais fraca. Margem: 2.200 − 1.948 = 252 ppm e 2.200 − 1.901 = 299 ppm, "mais de 250".
- Profundidade de TOI-1701 b: 0,0471² = 0,00222, ou 0,22% (2.220 ppm), contra 2.200 ppm do TESS.
- Faixa de profundidades: 0,0214² = 0,046% (TOI-5638 b) e 0,0731² = 0,534% (TOI-3694 b), "cerca de 0,05% a pouco mais de 0,5%", ou "meio a cinco milésimos".
- Brilho das estrelas, com magnitude limite 6,0 a olho nu: 10^((11,4 − 6)/2,5) = 145 e 10^((14,4 − 6)/2,5) = 2.291, "140 a 2.300 vezes" menos.
- Metalicidade de TOI-2688: 10^0,47 = 2,95, "quase três vezes" a solar. Escala: 10^0,3 = 2,0, "0,3 é cerca do dobro".
- Massa de TOI-5646 b: 45,93 / 17,15 = 2,68, "quase 2,7 vezes a de Netuno".
- Densidade de cerca de 10 g/cm³ (leitura de gráfico): 10 / 5,51 = 1,8, "quase o dobro" da Terra.
- Terceira lei de Kepler: dobrar a distância multiplica o período por 2^(3/2) = 2,83.
- Funil: 34 − 5 − 5 − 4 = 20. Amostra: 28 + 20 = 48; metalicidade: 16 + 11 = 27. O histograma da Figura 8 soma 4 + 3 + 5 + 2 + 4 + 2 + 4 + 2 + 1 = 27.
- Rotação: |3,24 − 2,06| / √(0,18² + 0,35²) = 1,18 / 0,394 = 3,0σ em relação aos Júpiteres quentes; |2,06 − 1,88| / √(0,07² + 0,35²) = 0,18 / 0,357 = 0,5σ em relação ao controle, "dentro de uma vez a incerteza".
- Cinemática: 46,76 − 37,5 = 9,3 km/s ("uns 9 km/s"); 46,76 − 36 = 10,8 km/s ("cerca de 10 km/s", como diz o artigo).
- Taxa de ocorrência: 1 / 0,0008 = 1.250, "uma em cada 1.250".
- Períodos: só quatro planetas têm período abaixo de 1,9 dia (TOI-7008 b, 0,84; TOI-5638 b, 1,00; TOI-1701 b, 1,33; TOI-7148 b, 1,34); os outros 16 vão de 1,979 a 2,912 dias, "entre 2,0 e 2,9 dias".
- Tipos espectrais (seção 5): G = 12 (2688, 3356, 4030, 4128, 4478, 5494, 5638, 5872, 6823, 6968, 7028 e 7148); K = 5 (1701, 2405, 3694, 4408 e 6865); F = 2 (5646 e 6349); transição K/G = 1 (7008). Total: 20.
- Países das afiliações: EUA, Japão, Itália, Espanha, Bélgica, Chile, Rússia, Marrocos, Suíça, Reino Unido, Croácia, Austrália e África do Sul, 13 países.
- Probabilidades: FPP mínima de 1,6 × 10⁻⁷ (TOI-4478 b) e máxima de 7,8 × 10⁻³ (TOI-6349 b) entre os 20 valores das seções 5.1 a 5.20; NFPP diferente de zero só em TOI-3356 b (2,7 × 10⁻⁴) e TOI-6823 b (4,5 × 10⁻¹⁸), portanto zero em 18 dos 20.

## 6. Figuras

- fig01 (Figure 1, pp. 10–11): 20 quadros com o nome do alvo e do instrumento; a curva de contraste e o detalhe colorido conferem. O pontinho da companheira de TOI-1701 aparece no canto superior direito do detalhe, a 2,25″ e 6,7 magnitudes mais fraca em Brackett-γ. Legenda corrigida (autocorrelação nos quadros do SOAR). Marcador depois do parágrafo 13 (imagens de alta resolução) e antes do 14 (companheira de TOI-1701): posição correta.
- fig02 (Figure 2, pp. 16–17): 20 curvas do TESS dobradas em fase, com pontos de 2 e 10 minutos e o modelo azul. Profundidades lidas de cerca de 0,045% (TOI-5638 b) a 0,6% (TOI-3694 b). Legenda marcada como leitura de gráfico. Marcador depois do parágrafo 15 (curvas do TESS): correto.
- fig03 (Figure 3, pp. 18–20): 18 painéis; TOI-3356 b e TOI-6823 b não aparecem, como diz a legenda. Cores e etiquetas conferem; o painel de TOI-5638 b não mostra trânsito do solo. Legenda corrigida. Marcador depois do parágrafo 18 (resultados de solo): correto.
- fig04 (Figure 4, p. 21): eixos, fronteira em bico, linha vertical da crista, estrelas vermelhas para os 20 planetas, painel de densidade com a diagonal de 2^(3/2) P_Roche e faixas de fundo: tudo confere com a legenda. Marcador depois do parágrafo 25 (mapa raio–período) e antes do 26 (painel da direita): correto.
- fig05 (Figure 5, p. 26): três painéis de distribuição acumulada, N = 27, 313, 26 e 75, valores p impressos; a legenda confere. Marcador depois do parágrafo 31 (teste de Anderson-Darling): correto.
- fig06 (Figure 6, p. 27): histograma azul, linha azul perto de 41,7 km/s, linha vermelha em 46,8 km/s, linhas cinza de 68% (cerca de 38 a 46 km/s) e de 95% (cerca de 35 a 50 km/s). O vermelho fica fora da primeira faixa e dentro da segunda, como diz a legenda. Corrigido "simulados" para "sorteados por Monte Carlo". Marcador depois do parágrafo 33 (método) e antes do 34 (resultado): correto.
- fig07 (Figure 7, p. 28): à esquerda, v sin i contra idade, com N = 126, 18 e 363 e as três curvas tracejadas; à direita, as distribuições de v₀, com a do deserto sobreposta à do controle e separada da dos Júpiteres quentes. A legenda confere. Marcador depois do parágrafo 36 (modelo e valores de v₀): correto.
- fig08 (Figure 8, p. 30): no alto, histograma de 27 estrelas, todas acima de cerca de 0,13 dex; embaixo, cerca de 30 Júpiteres mornos, com a linha de Zp = 0,4. Os pontos acima dela estão todos em estrelas com [M/H] > 0,2. A legenda confere. Marcador depois do parágrafo 40 (teste com Júpiteres mornos): correto.
- Créditos: as 8 legendas trazem "Crédito: Gomez Barrientos et al. (2026), The Astronomical Journal (aceito), arXiv:2612.31483 · licença não exclusiva do arXiv; reprodução para fins jornalísticos", como manda a ficha. Nenhuma legenda cita figura pelo número do artigo.

## 7. Rodadas finais

Auditoria final feita em 24 de dezembro de 2026, depois da revisão de texto, com o mesmo PDF (arXiv:2612.31483v1) ao lado.

### Numeração e contagens

- Os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.789 palavras, 46 parágrafos). A revisão de texto mexeu na paragrafação em um ponto: o antigo parágrafo 43 virou dois, o 43 (obliquidade e efeito Rossiter-McLaughlin) e o 44 (vizinhos próximos, companheiros externos e Gaia DR4); os antigos 44 a 46 são hoje os parágrafos 45 a 47. Os parágrafos 1 a 42 mantêm a numeração, e a frase "Completam a lista TOI-1701 b…" passou do fim do parágrafo 22 para o começo do 23. O item 11 da seção 2 e a pendência 4 (Gaia DR4) correspondem hoje ao parágrafo 44.

### O que a revisão de texto mudou e o que esta rodada conferiu

- Na reportagem, a revisão reescreveu frases em quase todos os parágrafos (ordem, verbos, conectivos) e acrescentou explicações para o leigo: mininetunos como tamanho intermediário entre a Terra e Netuno; o arXiv; a migração de alta excentricidade já no parágrafo 4; a velocidade radial como bamboleio da estrela; falso positivo; o segundo de arco (um grau tem 3.600); a sigla NFPP; os limites de 50% e 10%; a escala de magnitudes (5 magnitudes valem um fator de 100); o eclipse secundário; a abertura do TESS; 1,6 chance em 10 milhões e 0,78%; a escala logarítmica do dex; a sigla ESM; órbitas retrógradas; momento angular; a v sin i e a inclinação do eixo da estrela; a metalicidade global; o efeito Rossiter-McLaughlin; a astrometria do Gaia. Acrescentou uma conta da redação (os 29 graus como um sexto do arco de horizonte a horizonte; pendência 10) e um novo fecho.
- Em figuras.json, a revisão reescreveu as legendas de fig02, fig03, fig04, fig06 e fig07 e o texto alternativo de fig07; em editorial.json, o título ("Vinte planetas validados no deserto netuniano reforçam a hipótese de origem em gigantes de órbitas alongadas"), a linha fina e a chamada para redes.
- Cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi comparado com o PDF. Conferem: "acredita-se" ("is instead thought", p. 2); a borda superior pela ruptura no ponto de máxima aproximação (p. 2); o resultado de Vissapragada e Behmard (p. 3); os limites do Gemini, sem companheiras mais brilhantes que 4 a 8 magnitudes abaixo da estrela até 1,2″ (p. 9); a variabilidade residual de origem ambígua (p. 5); TOI-5638 b, em que um cenário de mistura exigiria trânsito mais fundo numa das seis vizinhas (p. 22); as duas estrelas fracas na abertura de TOI-3356 e TOI-6823 (p. 23); FPP de 1,6 × 10⁻⁷ e 7,8 × 10⁻³; a falta de vizinhas próximas em 19 das 20 estrelas como provável viés do corte em NFPP ("largely isolated […] aside from one system", p. 31); Lafarga e colegas e Mancini e colegas (pp. 22–23); ESM de 32 (TOI-4478 b) e 31 (TOI-1701 b) na Tabela 5 (p. 25); crista de 3 a 6 dias e savana acima de 6 dias (p. 24); metalicidades GSP-Spec tiradas dos espectros do próprio Gaia (p. 24); 10⁴ conjuntos de Monte Carlo (p. 26); 46,46 km/s das 25 estrelas publicadas e a concordância "quantitativa" com a migração e só qualitativa com a queda por maré (pp. 26 e 29); a restrição a estrelas G e seu motivo (p. 27); a obliquidade que pode pesar em v₀ (p. 28); órbitas retrógradas raras e Júpiteres quentes alinhados em estrelas G (p. 29); "somewhat disfavor" (p. 29); a mistura convectiva e os gradientes primordiais (p. 32). As legendas reescritas e os novos título, linha fina e chamada também conferem (fig04: a órbita final mais curta é o dobro do limite de Roche, p. 21; fig06: 10⁴ conjuntos, p. 26).
- Três trechos tinham mudado de sentido ou ficado imprecisos e foram corrigidos:
  1. Parágrafo 12. Estava: "Contava como cromático o trânsito cuja profundidade variasse entre filtros mais de duas vezes a incerteza." Ficou: "Contava como cromático o trânsito cuja razão entre os raios do planeta e da estrela, que fixa a profundidade, variasse entre filtros mais de duas vezes a incerteza." Motivo: o critério do artigo é a razão de raios ("planet-to-star radius ratios differed by more than 2σ across filters", p. 4).
  2. Parágrafo 43. Estava: "revela o ângulo entre sua órbita e o eixo do astro". Ficou: "revela o ângulo, projetado no céu, entre sua órbita e o eixo do astro". Motivo: explicação acrescentada na revisão (contexto externo); o efeito Rossiter-McLaughlin mede a obliquidade projetada no plano do céu, não o ângulo verdadeiro.
  3. Parágrafo 47. Estava: "pode deixar à vista o que Júpiter esconde sob seu envelope de gás". Ficou: "pode deixar à vista o que gigantes como Júpiter escondem sob o envelope de gás". Motivo: o artigo fala de uma janela para os núcleos de planetas gigantes fora do Sistema Solar (p. 32), não para o interior do próprio Júpiter, e ainda ressalva que o arrancamento pode apagar os gradientes primordiais.
- O restante da revisão não mudou o sentido: as suavizações e acréscimos da checagem (seção 2) continuam no texto.

### Auditoria da postagem e do kit

- post-blog.md, kit.json (título SEO, alternativos, linha fina, meta-descrição, chamada, manchete, os três parágrafos do meta-texto, hashtags e briefing) e editorial.json foram escritos depois da checagem e só passaram por esta conferência, contra a reportagem e o PDF. Números, nomes e datas conferem. As duas citações da postagem são traduções fiéis do resumo (p. 1) e das conclusões (p. 32), curtas, com aspas curvas e sem condição suprimida (a segunda vem precedida de "Se forem núcleos de gigantes"). Nenhum "prova" ou "confirma": manchete com "podem ser", título SEO com "seriam", linha fina com "favorecem". O lide ("a análise favorece sua origem em gigantes gasosos") foi mantido, porque o artigo conclui que o mecanismo favorecido é a migração de alta excentricidade de progenitores de massa joviana (p. 1). A linha da revista e o "Saiba mais" são os da ficha e batem com url_principal de fonte.json. A palavra-chave "deserto netuniano" e as quatro secundárias estão no texto. As posições do briefing batem com os marcadores, e as cenas são compatíveis com a fonte (2,6 e 7,8 raios terrestres; Netuno com 3,88).
- Três correções na postagem e nenhuma no kit:
  1. Parágrafo 12 da postagem. Estava: "Cada passagem rente à estrela arranca parte do gás". Ficou: "Passagens rentes à estrela podem arrancar parte do gás". Motivo: "these passages can strip the outer gaseous envelope", condicionado ao periastro perto do limite de Roche (p. 29); é a mesma suavização da reportagem.
  2. Parágrafo 13 da postagem. Estava: "com valor p de 0,011, o que torna o acaso improvável". Ficou: "com valor p de 0,011, diferença difícil de atribuir ao acaso". Motivo: o valor p não é a probabilidade de o resultado ser acaso (mesma correção do erro 9 da seção 2).
  3. Parágrafo 18 da postagem (fecho). Estava: "medir massas e a inclinação dessas órbitas e procurar os companheiros distantes que teriam lançado esses planetas rumo às estrelas". Ficou: "medir massas, verificar se as órbitas se alinham ao giro das estrelas e procurar os companheiros distantes que teriam disparado a migração". Motivo: o teste proposto é a obliquidade, o ângulo entre a órbita e o eixo de rotação da estrela (p. 32), não a inclinação da órbita, que o trânsito já fixa perto de 90 graus; e os companheiros teriam lançado os gigantes progenitores, não os planetas de hoje.
- Metadados: estimativa_palavras de editorial.json passou de 6.157 para 6.174 e seo.contagem_palavras de kit.json de 823 para 825 (contagem_paragrafos segue 18). tags_blog e tags_maiusculas idênticas, 30 itens em maiúsculas. fonte.json traz veiculo_curto e licenca_curta publicáveis. Os créditos das 8 figuras têm autor, ano, veículo e estágio e licença; nenhuma legenda cita figura pelo número do artigo; nenhum arquivo da pasta tem caminho de máquina nem anotação de trabalho.

### Alterado por último, sem nova conferência independente

- As três correções da reportagem, as três da postagem e as duas contagens foram feitas nesta rodada. Cada frase foi lida contra o PDF por quem a corrigiu, mas não passou por outra checagem; nenhuma traz número novo.

Estado final: reportagem com 6.174 palavras, 47 parágrafos e 8 figuras; corpo da postagem com 825 palavras em 18 parágrafos; total da postagem contando tudo o que o editor cola (corpo 825, intertítulo 4, linha da revista 16 e "Saiba mais" 3), 848 palavras; validadores: fonte.json, figuras.json, materia.md, editorial.json, kit.json e post-blog.md APROVADOS, com 0 erro e 0 aviso cada.

Revisão final da edição: post-blog.md, parágrafo 10, "circula a pouco mais de 3 milhões de quilômetros da estrela, umas oito vezes a distância Terra-Lua" → "pelas contas da reportagem, circula a uns 3 milhões de quilômetros da estrela, oito vezes a distância Terra-Lua", porque o artigo só dá a/R⋆ = 4,00 (Tabela 5, p. 25) e R⋆ = 1,10 R☉ (Tabela 3, p. 13), e os 3,06 milhões de km e o fator 7,96 são contas da redação (seção 5; pendência 10). Parágrafo 9, "45,93 vezes a da Terra, ou 2,7 Netunos," → "45,93 vezes a da Terra,", porque a comparação com Netuno é conta da redação (seção 5), o artigo só dá a massa de Mancini e colegas (seção 5.12, p. 22) e marcá-la levaria a postagem acima de 850 palavras; a reportagem mantém a forma marcada (§23). materia.md, §2, §7 e §10, "mininetunos" → "subnetunos", o mesmo nome usado na matéria 03 da edição e o "sub-Neptunes" do artigo (pp. 2–3). editorial.json, fontes: acrescentada a ficha técnica da Ariel no site da ESA (22 de julho de 2022), consultada na checagem para o "aproximadamente mil exoplanetas" do §24 (seção 2, item 6; seção 3). fonte.json, fim de citacao_completa, "DOI do arXiv: 10.48550/arXiv.2612.31483" → "https://doi.org/10.48550/arXiv.2612.31483", para o DOI sair uma vez só, como link, na seção "Fonte" da página, como nas matérias 04 e 07; o DOI é o mesmo de url_principal (abs.html). figuras.json, fig03: "Em cada quadro, as curvas estão deslocadas na vertical […] A linha preta é o modelo conjunto e a tracejada azul, o do TESS." → "Nos quadros, as curvas, empilhadas, têm a cor do filtro […] a linha preta é o modelo conjunto, e a tracejada azul, o do TESS.", com a ressalva das outras cores mantida, e a legenda cai de 118 para 100 palavras, o teto de formatos.md (§4). fig08: "todas acima de 0,1 dex" → "pela leitura do gráfico, todas acima de cerca de 0,1 dex", porque o limite é lido no histograma (p. 30, barra mais baixa perto de 0,13 dex) e nem a legenda nem a seção 7.3 dão o número (pendência 3). figuras.json e fonte.json regravados com recuo de dois espaços e quebra de linha no fim (formatos.md §1), sem mudança nos dados. kit.json, seo.contagem_palavras 825 → 823 (contagem_paragrafos segue 18). Todos os achados confirmados foram aplicados; os dois sobre o DOI de fonte.json tratavam do mesmo trecho e entraram uma vez. O achado sobre os "13 países" da postagem foi recusado pelos verificadores e não foi aplicado.

Estado final: reportagem com 6.174 palavras, 47 parágrafos e 8 figuras; corpo da postagem com 823 palavras em 18 parágrafos; total da postagem contando tudo o que o editor cola (corpo 823, intertítulo 4, linha da revista 16 e "Saiba mais" 3), 846 palavras; validadores: fonte.json, figuras.json, materia.md, editorial.json, kit.json e post-blog.md APROVADOS, com 0 erro e 0 aviso cada.

Revisão final da edição: na coordenação, em 25 de dezembro de 2026, a legenda da fig01 (figuras.json) passou de 101 para 100 palavras: "poderia ser e ainda assim aparecer" → "poderia ser e ainda aparecer", para caber no teto de 100 palavras de legenda. O sentido não muda.

Estado final: reportagem com 6.174 palavras, 47 parágrafos e 8 figuras; corpo da postagem com 823 palavras em 18 parágrafos; 846 contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso.
