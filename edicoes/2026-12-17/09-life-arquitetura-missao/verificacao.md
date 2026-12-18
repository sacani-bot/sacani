# VERIFICAÇÃO — matéria 09 (arquiteturas da missão LIFE) · edição de 17 de dezembro de 2026

Checagem adversarial feita em 18 de dezembro de 2026 contra o texto integral do artigo na versão dos autores no arXiv (arXiv:2612.25120v1, PDF de 16 páginas com o cabeçalho "Draft version December 16, 2026"), suas nove figuras abertas como imagem, as Tabelas 1 a 3, a página do arXiv e a cópia local do post do Astrobiology.com; "p. N" indica a página N desse PDF, e "§N", o N-ésimo parágrafo de texto da matéria (sem contar os marcadores de figura).

## 1. Quanto foi conferido

- materia.md: cerca de 300 afirmações conferidas (números, unidades, datas, nomes, afiliações, atribuições, relações de causa e efeito e 23 citações diretas traduzidas). Todas as citações entre aspas correspondem a frases existentes no artigo, sem supressão de condição.
- figuras.json: 9 legendas, 9 textos alternativos e 9 créditos (cerca de 60 afirmações), comparados com as legendas originais e com as imagens.
- editorial.json e fonte.json: cerca de 35 afirmações (título, linha fina, chamada, fontes, autoria, veículo, DOI, licença).
- Total aproximado: 395 afirmações.
- Saldo: 8 erros ou imprecisões corrigidos no texto e nas legendas, 7 suavizações, 11 acréscimos de completude, 1 acréscimo de contexto externo e 2 ajustes de metadados. Nenhum número do resumo (66, 73, 57; 50, 54, 37) estava errado.
- O texto passou de 46 para 48 parágrafos (dois desdobramentos para acomodar dados) e de 5.725 para 6.054 palavras (contagem do validador, regravada em editorial.json).
- Validadores, ao final: materia APROVADO (0 erro, 0 aviso); editorial APROVADO; figuras APROVADO; fonte APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §1. Estava: "Apontaram seus espelhos para 1.051 estrelas parecidas com o Sol". Ficou: "Tinham como alvos possíveis 1.051 estrelas parecidas com o Sol [...], e um programa decidia quanto tempo de observação cada estrela receberia." Motivo: as 1.051 estrelas são o catálogo de entrada; o escalonador do LIFEsim distribui o tempo entre os alvos (p. 7–8), e o artigo não diz quantas foram de fato observadas. Só as manobras de 10 horas entre alvos somariam cerca de 1,2 ano para visitar todas, o que torna implausível que cada frota "apontasse" para todas em missões de três meses.
2. §19. Estava: "a ordem se inverte em parte". Ficou: "a ordem se inverte por completo". Motivo: na Figura 2 (p. 5), o sinal segue DBW-X > K5-Pentagon > K4-Kite, e o menor raio detectável segue K4-Kite (cerca de 0,61) < K5-Pentagon (cerca de 0,78) < DBW-X (cerca de 0,85); é uma inversão completa.
3. §15. Estava: "Esse anel indica onde cada arquitetura enxerga melhor". Ficou: "onde cada arquitetura recolhe mais sinal". Motivo: o artigo frisa que a resposta efetiva mede só sinal, sem ruído, e "may thus maximize signal, but not necessarily signal-to-noise" (p. 4); a própria Figura 2 mostra que o máximo de sinal não coincide com a melhor sensibilidade (p. 7).
4. §13. Estava: "um procedimento para construir, a partir das saídas de um combinador, combinações chamadas kernels". Ficou: "um procedimento para descrever matematicamente combinadores de feixe de cujas saídas se constroem combinações chamadas kernels". Motivo: tradução fiel de "a procedure to derive mathematical representations of beam combiners from whose outputs so-called kernels can be built" (p. 2).
5. §40. Estava: "Sem perturbações, o K5-Pentagon tem a anulação mais larga". Ficou: "No nível mais baixo de perturbação, o K5-Pentagon tem a anulação mais larga". Motivo: o texto diz "at zero perturbations" (p. 11), mas a Figura 8 e sua legenda começam em P = 1; a nova redação vale nas duas leituras (ver pendência 2).
6. §21. Estava: "P, que vai de 0, instrumento perfeito, a 10". Ficou: "P, que vai de 0, sem nenhuma perturbação instrumental, a 10". Motivo: P = 0 zera só as perturbações de amplitude, pistão e polarização (p. 5, p. 8); o instrumento continua com vazão de 15%, ruído de fótons, poeira exozodiacal e campo de visão limitado.
7. §29. Estava: "O escalonador do LIFEsim, que no esquema tradicional usa em geral uma relação sinal-ruído de 7 como limiar". Ficou: "O LIFEsim, que no esquema tradicional usa em geral uma relação sinal-ruído de 7 como limiar de detecção, distribui então, com seu escalonador, [...]". Motivo: o limiar de S/N = 7 é dos cálculos do LIFEsim, não do escalonador, que só reparte os tempos de integração (p. 8).
8. Legenda da fig03. Estava: "o vertical, o comprimento de onda, de 4,8 a 14,3 micrômetros por kernel". Ficou: "o vertical, o comprimento de onda em cada kernel, em faixas que não têm espaçamento linear (as marcas vão de 4,8 a 14,3 micrômetros)". Motivo: 4,8 e 14,3 são só as marcas do eixo; a faixa simulada vai de 4 a 18,5 micrômetros (Tabela 2, p. 5), e a legenda original avisa que as faixas não são espaçadas linearmente (p. 6). Também passou a dizer "cerca de ±4.000" e "cerca de ±200", leitura das barras de cor.

### Suavização

9. §6. Estava: "Um estudo de 2021 liderado por Quanz calculou que 30 planetas terrestres temperados permitem rejeitar [...]". Ficou: "argumentou que são necessários 30 planetas terrestres temperados para rejeitar [...]". Motivo: o artigo escreve "They argue that a total of 30 or 50 temperate terrestrial planets are required" (p. 1).
10. §22. Estava: "a tese de Dannert na ETH Zurich, How Quiet Is LIFE?". Ficou: "um trabalho de Dannert publicado pela ETH Zurich, How Quiet Is LIFE?". Motivo: a referência (p. 15) dá só "Dannert, F. A. 2025, How Quiet Is LIFE? ETH Zurich" e um DOI do repositório da ETH; o artigo não diz que é tese, e a apuração não conseguiu confirmar (ver pendência 5).
11. §29. Estava: "[o Habitable Worlds Observatory, para analisar a luz refletida por planetas parecidos com a Terra,] em complemento à LIFE". Ficou: "enquanto a LIFE captaria o calor que eles emitem". Motivo: a complementaridade é leitura da comunidade da LIFE, não posição oficial da NASA; a nova redação só contrasta os dois métodos, fato consolidado.
12. §30. Estava: "As bordas usadas são o Vênus recente e o Marte antigo". Ficou: "Nessa versão empírica, definida a partir de um trabalho de 1993 de James Kasting e colegas citado pelo artigo, as bordas são o Vênus recente e o Marte antigo". Motivo: o artigo só diz "empirical HZ (J. F. Kasting et al. 1993; L. Kaltenegger 2017)" (p. 7); as bordas e os valores de 0,75 e 1,77 unidade astronômica são da definição empírica, não descritos no artigo.
13. §43. Estava: "a proporção escolhida decidiria o resultado". Ficou: "a proporção escolhida poderia, em princípio, pesar no resultado". Motivo: o artigo escreve "their comparative performance could in principle depend on the particular scaling" (p. 14).
14. §45. Estava: "métodos mais realistas devem produzir estimativas menos precisas, com correlações residuais e um teste menos poderoso". Ficou: "métodos mais realistas provavelmente produzirão estimativas menos precisas, o que pode deixar correlações residuais e um teste menos poderoso". Motivo: o artigo usa "likely less precise" e "This may result in more residual correlations" (p. 12).
15. §36. Estava: "os números nas células são contagens". Ficou: "os números nas células, com uma casa decimal, dão a quantidade de planetas detectados em cada faixa". Motivo: os valores têm decimais (0,3; 7,2...), o que indica médias, mas o artigo não explica como foram obtidos (p. 10); "contagens" sugeria números inteiros.

### Completude

16. §17 (parágrafo novo, desdobrado do antigo §16). Acrescentados os valores do termo de correção γ para linha de base de 10 metros: −1,49 × 10⁻⁶, −0,37 × 10⁻⁶ e −1,21 × 10⁻⁶ radiano-metro (Tabela 1, p. 4), e a explicação de que o afunilamento desloca o máximo da resposta efetiva nas linhas de base curtas, com efeito que some nas longas, e de que a conversão simples só valeria para campo de visão infinito (p. 4).
17. §32. Acrescentado o termo constante do ajuste polinomial: 10,10, 11,00 e 10,27 (Tabela 3, p. 8).
18. §33. Acrescentado o termo quadrático da perturbação: −0,05, −0,03 e 0,01 (Tabela 3, p. 8).
19. §14. Acrescentado que Hansen e Ireland propuseram em 2022 três nulificadores de kernel, de três, quatro e cinco coletores, dos quais dois entram na comparação (p. 2).
20. §22. Acrescentado que o estudo de Rutten e colegas comparou arranjos em voo em formação e arranjos conectados, ambos baseados no nulificador de Bracewell duplo (p. 2).
21. §41. Acrescentado que o trabalho de 2023 de Hansen e colegas comparou a profundidade e a estabilidade da anulação sob certas perturbações (p. 2), e que o eixo horizontal da Figura 8 cobre só alguns milissegundos de arco para cada lado (p. 11).
22. §46 e §47 (o antigo parágrafo final de conclusão foi desdobrado em dois). Acrescentados os dois achados da Seção 5 (o K4-Kite detecta mais em toda a faixa de raios e temperaturas; DBW-X e K4-Kite têm robustez parecida às perturbações, e o K5-Pentagon perde mais planetas), a lista de fatores de que eles dependem (amostra de estrelas, população de planetas, otimização da linha de base e proporção entre as perturbações de amplitude, fase e polarização) e a capacidade da ferramenta de expor a faixa preferida de parâmetros de planeta de cada arquitetura em função das perturbações (p. 12–13).
23. §20. Acrescentado que os níveis de referência são valores quadráticos médios (rms) das oscilações (δArms, δprms, δθrms; p. 5).
24. Legenda da fig02. Acrescentadas as condições do painel de baixo: poeira exozodiacal de 3 zodis e perturbações no nível de referência (legenda original, p. 5).
25. Legenda da fig05. Acrescentado que os valores foram interpolados para a ilustração (legenda original, p. 9).

### Contexto externo acrescentado

26. §30. Nome de James Kasting, primeiro autor do trabalho de 1993 sobre a zona habitável citado pelo artigo (Kasting, Whitmire & Reynolds 1993, Icarus 101; p. 15). Fato consolidado (James F. Kasting).

### Metadados

27. editorial.json, linha_fina. Estava: "Arranjo em pipa detectaria cerca de 73 mundos temperados em dois anos, mas a ordem entre os desenhos muda com o catálogo de estrelas". Ficou: "Arranjo em pipa detectaria cerca de 73 planetas temperados em dois anos no melhor cenário, mas a ordem dos desenhos muda com o catálogo de estrelas". Motivo: 73 é o valor do cenário de menor perturbação; com perturbação alta, cai para 54 (p. 1, p. 8).
28. editorial.json, estimativa_palavras: de 5725 para 6054, número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado ou conta verificável; conferido por conhecimento de referência, por aritmética refeita na seção 5 ou pela ficha da coordenação):

- LIFE como sigla de Large Interferometer For Exoplanets (o artigo só usa "LIFE"); conceito em estudo, sem aprovação de agência (ficha da coordenação; nome confirmado também em resultados de busca).
- Conceito de 2022 com quatro naves coletoras e uma nave combinadora, sem ligação física (§11): confirmado em resultados de busca que resumem Quanz et al. (2022) e o desenho de referência de Glauser et al.
- Parsec, segundo de arco (1/3.600 de grau), 10 parsecs = 32,6 anos-luz, 30 parsecs ≈ 98 anos-luz, unidade astronômica.
- Contraste Sol-Terra de cerca de 10¹⁰ no visível e 10⁷ no infravermelho médio; definição do infravermelho médio; bandas do CO₂ (≈15 µm), O₃ (≈9,6 µm), CH₄ (≈7,7 µm) e H₂O (≈6,3 µm).
- Telescópio Espacial James Webb: espelho de 6,5 metros, parceria da NASA com a ESA e a agência canadense; Hubble com 2,4 metros.
- Ronald Bracewell, radioastrônomo, propôs em 1978 o interferômetro de anulação giratório; TPF-I e Darwin nunca foram construídos.
- Prenomes de pessoas citadas só por iniciais no artigo: Jill Tarter (astrônoma), Roger Angel, Neville Woolf, Olivier Guyon, Frantz Martinache, Michael Ireland, Jerzy Neyman, Egon Pearson, James Kasting.
- Kernels cancelam erros de fase de primeira ordem (Martinache e Ireland, 2018); a variante ZCA do branqueamento é a que deixa os dados mais parecidos com os originais; lema de Neyman-Pearson.
- 5 sigma como padrão de descoberta da física; equivalência de 2,87 × 10⁻⁷ a uma chance em cerca de 3,5 milhões.
- Habitable Worlds Observatory recomendado pelo levantamento decenal Astro2020 para luz refletida de planetas parecidos com a Terra.
- Sol de tipo G com cerca de 5.770 kelvins; zona habitável empírica (Vênus recente e Marte antigo, cerca de 0,75 a 1,77 unidade astronômica para o Sol).
- PlanetS como programa suíço de ciência planetária; descrição do ruído rosa, da poeira exozodiacal e dos fotoelétrons.
- Comparações do cotidiano (fio de cabelo, moeda a 41 km, fones com cancelamento de ruído, balança, farol, pescador, carro): analogias da reportagem, contas na seção 5.

Confiança média:

- "Proposta de missão espacial liderada por grupos europeus" (§1) e "colaboração LIFE, coordenada a partir da ETH Zurich" (§4): coerente com a sede do autor correspondente e do líder da iniciativa (Quanz, ETH) e com edições anteriores do Space Today; o artigo não descreve a governança da colaboração.

## 4. Pendências para o editor humano

1. Cenário "sem perturbações" (§2, §31): o resumo fala em perturbações "low (high)" e a Seção 3.1 em "lowest (highest)" num intervalo de P = 0 a P = 10 (p. 1, p. 8). A matéria lê "mais baixo" como P = 0, sem perturbações instrumentais. O ajuste da Tabela 3 dá 66,7 / 73,1 / 57,2 em P = 0 e 65,4 / 71,5 / 55,1 em P = 1, o que não decide sozinho; a leitura é da redação, apoiada no texto da Seção 3.1.
2. Inconsistência da fonte: o texto da p. 11 diz "at zero perturbations" para a largura das anulações, mas a Figura 8 vai de P = 1 a P = 10. A matéria usa "no nível mais baixo de perturbação".
3. Valores lidos em gráficos, não escritos no artigo, e apresentados como leitura da reportagem: Figura 2 (picos de cerca de 1.750, 1.650 e 1.250; raios de cerca de 0,6, 0,8 e 0,85 raio terrestre); Figura 3 (escalas de cerca de ±200 e ±4.000 fotoelétrons); Figura 5 (cores de pouco mais de 10 a mais de 80 planetas, na legenda); Figura 7 (cerca de 38, 41 e 33 com o catálogo atual; 44, 48 e 70 com o de 2022; e o "com folga" de §3); Figura 9 (faixas de 0,70 a 0,87, 0,39 a 0,53 e 0,53 a 0,65 raio terrestre).
4. Somas da Figura 6 (§36) são conta da redação: 104,3 → 81,9 (DBW-X), 110,3 → 88,3 (K4-Kite), 87,6 → 60,6 (K5-Pentagon). O artigo não informa os limites das células nem se os valores são médias dos 100 sorteios, e o eixo de raio vai até 2,5 raios terrestres.
5. Natureza do trabalho de Dannert (2025), "How Quiet Is LIFE?": o DOI resolve para o repositório institucional da ETH Zurich, que não abriu nesta sessão (endereço bloqueado pela rede), e uma busca não encontrou o registro. Se for tese de doutorado, a redação original ("a tese de Dannert") pode voltar.
6. Inconsistências da fonte registradas, sem efeito no texto: Rutten et al. 2026 ("submitted") é citado na p. 2 mas não está na lista de referências; "Anders Karlsson, ESA" é citado sem referência; a conclusão (p. 12) chama o K4-Kite de "four-kernel nuller" e o K5-Pentagon de "five-kernel nuller", quando eles têm três e dois kernels (a matéria usa "entradas", como o resumo e a p. 3).
7. Estágio de publicação: a referência à revista (PASP, volume 138, artigo 114502, 2026; DOI 10.1088/1538-3873/aeb4ea) vem do campo "Journal reference" da página do arXiv; a versão diagramada da revista não foi lida nem aberta. O DOI do arXiv (10.48550/arXiv.2612.25120) constava como "pending registration".
8. Licença e direitos das figuras: CC BY 4.0 confirmada na página do arXiv para a versão dos autores, de onde vêm as nove figuras. A licença da versão da revista não foi verificada.
9. Inferências da redação mantidas: retângulo de 15 por 90 metros (§14, a partir da Eq. A1); área coletora de cerca de 38,5 metros quadrados (§14, o artigo só diz que a área é conservada); percentuais de perda e de vantagem (§31); comparação com o patamar de 50 planetas no fecho (§48); a ideia de que erros correlacionados tratados como independentes "poderiam imitar o padrão de um planeta" (§24), coerente com o artigo, mas não escrita nele.
10. Os limites de raio da Figura 9 (por exemplo, cerca de 0,40 raio terrestre para o K4-Kite em P = 1) são menores que os da Figura 2 (cerca de 0,61); o artigo não informa o tempo de integração da Figura 9. A matéria não compara as duas figuras.
11. Endereços que não abriram ou não foram abertos: o repositório institucional da ETH Zurich (bloqueado pela rede); o site Astrobiology.com não foi aberto por orientação da coordenação, e o post foi lido em cópia já baixada; a página do DOI da revista não foi aberta.
12. Versão conferida: arXiv:2612.25120v1, enviada em 15 de dezembro de 2026, PDF com cabeçalho "Draft version December 16, 2026". Se houver versão nova no arXiv ou diferenças na versão da revista, os números devem ser reconferidos.
13. Postagem no limite: 849 palavras contando corpo, intertítulo, linha da revista e “Saiba mais” (o teto é 850). Qualquer acréscimo na hora de colar exige corte equivalente.
14. A abertura da postagem chama a LIFE de “missão europeia proposta” e o terceiro parágrafo diz que ela é “coordenada a partir da ETH Zurich”: são as mesmas afirmações de confiança média da seção 3 (§1 e §4 da matéria). O artigo não descreve a governança da colaboração, e a LIFE não é missão da ESA.

## 5. Contas refeitas

- 30 parsecs em anos-luz: 30 × 3,2616 = 97,8, "menos de 98 anos-luz". 10 parsecs: 10 × 3,2616 = 32,6 anos-luz.
- Separação Terra-Sol vista de 10 parsecs: 1 unidade astronômica a 10 parsecs = 1/10 segundo de arco = 0,1″ = 100 milissegundos de arco (definição do parsec).
- Moeda de 2 cm: 0,1″ = 0,1 ÷ 206.265 = 4,85 × 10⁻⁷ radiano; 0,02 m ÷ 4,85 × 10⁻⁷ = 41.250 m, cerca de 41 km.
- Resolução do Webb a 10 µm: 1,22 × 10 × 10⁻⁶ m ÷ 6,5 m = 1,88 × 10⁻⁶ radiano = 0,39″, "perto de 0,4 segundo de arco" (critério de Rayleigh; sem o fator 1,22, 0,32″).
- 254 K em Celsius: 254 − 273,15 = −19,15 °C, "cerca de −19 °C".
- Lei de Wien: 2.897,8 µm·K ÷ 254 K = 11,41 µm, "perto de 11,4 micrômetros".
- Contraste: 10¹⁰ ÷ 10⁷ = 10³, "mil vezes menos desfavorável".
- Retângulo do DBW-X: razão 1:6 com linha de base de anulação de 15 m, 6 × 15 = 90 m; coletores em (±3b, ±b/2), lados de 15 m e 90 m.
- Espelho de 3,5 m contra o Hubble (2,4 m): 3,5 ÷ 2,4 = 1,46, "quase uma vez e meia".
- Área coletora: 4 × π × (3,5/2)² = 4 × 9,621 = 38,48 m²; 5 × π × (3,13/2)² = 5 × 7,694 = 38,47 m², "cerca de 38,5 metros quadrados" nos dois casos.
- Pistão de 1 nm e fio de cabelo: 1 nm × 100.000 = 100 µm, espessura típica de um fio grosso (50 a 100 µm), "cerca de cem mil vezes".
- 1 miliradiano em graus: 0,001 × 180/π = 0,0573°, "menos de seis centésimos de grau".
- Resolução espectral R = 20 a 10 µm: Δλ = λ/R = 10 ÷ 20 = 0,5 µm, "cerca de meio micrômetro".
- Falso alarme: 1 ÷ 2,87 × 10⁻⁷ = 3,48 milhões, "uma chance em cerca de 3,5 milhões"; cauda unilateral da normal em 5 sigma = 2,87 × 10⁻⁷, coerente com o artigo.
- Sinal e raio: x ∝ r², metade do raio → (1/2)² = 1/4 do sinal.
- Tempo e raio: r_lim ∝ t^(−1/4) (Eq. 11, p. 8); para r_lim/2, t × 2⁴ = 16 vezes mais tempo.
- Zona habitável empírica do Sol: fluxos de 1,776 e 0,320 vez o terrestre → 1/√1,776 = 0,750 UA e 1/√0,320 = 1,768 UA, "0,75 a 1,77".
- Perdas entre perturbação baixa e alta em dois anos: (66 − 50)/66 = 24,2%; (73 − 54)/73 = 26,0%; (57 − 37)/57 = 35,1%, "cerca de 24%, 26% e 35%".
- Vantagens no melhor cenário: 73/66 = 1,106, K4-Kite cerca de 11% acima; 57/66 = 0,864, K5-Pentagon cerca de 14% abaixo.
- Ajuste polinomial (Eq. 12 e Tabela 3) em dois anos: DBW-X 10,10 + 36,51×2 − 4,11×4 = 66,7 (P = 0), 65,4 (P = 1), 49,8 (P = 10); K4-Kite 73,1, 71,5, 55,0; K5-Pentagon 57,2, 55,1, 37,6. Coerente com 66 (50), 73 (54) e 57 (37).
- Somas da Figura 6 (25 células cada): DBW-X 104,3 → 81,9, queda de 21,5%; K4-Kite 110,3 → 88,3, queda de 19,9% ("cerca de um quinto"); K5-Pentagon 87,6 → 60,6, queda de 30,8% ("31%").
- Escalas da Figura 3: 4.000 ÷ 200 = 20, "vinte vezes mais".
- Manobras para visitar todo o catálogo (argumento da correção 1): 1.051 × 10 h = 10.510 h ≈ 1,2 ano.
- Fecho: em P = 10, K5-Pentagon 37 < 50 < 54 do K4-Kite; o DBW-X fica em 50.

## 6. Figuras

Todas as nove figuras do PDF (Figures 1 a 9) estão em figuras.json, na ordem do artigo, com o crédito "Crédito: Huber et al. (2026), Publications of the Astronomical Society of the Pacific, arXiv:2612.25120 · CC BY 4.0", como pede a ficha. As legendas não citam outras figuras pelo número do artigo.

- fig01 (Figure 1, p. 3): legenda conferida com a imagem (pontos pretos, cruz cinza, linhas violeta de 15 m, mapas a 8,3 µm em rosa negativo e azul positivo, círculo tracejado). Sem correção. Marcador depois de §14, que descreve as três arquiteturas; §15 comenta a figura. Posição correta.
- fig02 (Figure 2, p. 5): legenda correta; acrescentadas as condições (3 zodis, perturbações de referência). Marcador depois de §18, que apresenta a observação de quatro horas; §19 comenta. Posição correta.
- fig03 (Figure 3, p. 6): corrigida a descrição do eixo de comprimento de onda e marcadas como aproximadas as escalas. Marcador depois de §23 (modelo de dados e simulação de 20 horas). Posição correta.
- fig04 (Figure 4, p. 7): legenda conferida (azul positivo, rosa negativo, escala logarítmica simétrica, blocos fora da diagonal). Sem correção. Marcador depois de §25 (branqueamento). Posição correta.
- fig05 (Figure 5, p. 9): legenda conferida com a imagem (eixos de 0,25 a 2,5 anos e de 0 a 10; contornos de 20 a 80; ajuste tracejado); acrescentada a interpolação. Os contornos confirmam as contagens em dois anos (por exemplo, K4-Kite entre as curvas de 70 e 80 em P = 0). Marcador depois de §31 (resultados em dois anos). Posição correta.
- fig06 (Figure 6, p. 10): legenda conferida (P = 1 à esquerda, P = 10 à direita; 150 a 350 K; 0,5 a 2,5 raios terrestres; mediana tracejada e percentis 16 a 84). Os 150 valores de célula do dossiê conferem com a imagem. Sem correção. Marcador depois de §35 (segunda análise). Posição correta.
- fig07 (Figure 7, p. 11): legenda conferida (barras lisas para o catálogo deste estudo, hachuradas para o de 2022; 20 parsecs, estrelas FGK, um ano, sem perturbações). Sem correção. Marcador depois de §38 (teste com o catálogo de 2022). Posição correta.
- fig08 (Figure 8, p. 11): conferido que, na escala de cores, o claro corresponde aos valores baixos (10⁻⁵) e o escuro aos altos (10⁻¹), de modo que "quanto mais claro, mais forte a supressão da estrela" está certo; P de 1 a 10. Sem correção. Marcador depois de §40 (forma das anulações). Posição correta.
- fig09 (Figure 9, p. 15): legenda conferida (DBW-X, K4-Kite e K5-Pentagon de cima para baixo; cada coluna fixa um termo; mais escuro = limite pior; cruz no ponto de referência P = 1, em tom laranja-avermelhado na imagem). Sem correção. Marcador depois de §43 (apêndice sobre a proporção entre as perturbações). Posição correta.

## 7. Rodadas finais

Auditoria de fechamento feita em 18 de dezembro de 2026, depois da revisão de texto, contra a mesma versão do artigo (arXiv:2612.25120v1).

### Numeração e contagens

Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem, com 6.054 palavras e 48 parágrafos. A revisão de texto manteve os 48 parágrafos na mesma ordem e os nove marcadores de figura nos mesmos pontos, de modo que os §N continuam apontando para os mesmos parágrafos; a contagem do validador passou para 6.480 palavras.

### O que a revisão de texto mudou e o resultado da conferência

A revisão reescreveu frases nos 48 parágrafos, sem acrescentar número novo. O diff por parágrafo entre a versão checada e a revisada foi lido inteiro, e cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi conferido contra o artigo. Resultado: nenhuma frase mudou de sentido, e a matéria não precisou de correção. Os pontos principais:

- Mudanças de lugar: a definição de planeta terrestre temperado e de zona habitável passou de §30 para §2; a quantidade de kernels de cada arquitetura (um, três e dois), de §14 para §15 (legenda original da Figura 1, p. 3); em §27, a probabilidade de detecção (0,9) passou para antes da de falso alarme (2,87 × 10⁻⁷, p. 7), e “cerca de 3,5 milhões” virou “quase 3,5 milhões” (a conta dá 3,48 milhões; seção 5). Os valores não mudaram.
- Explicações acrescentadas para o leitor leigo, todas de conhecimento consolidado: análise bayesiana (§6), erros de primeira e de segunda ordem (§13), fibra monomodo e afunilamento gaussiano (§17), corpo negro (§18), fotoelétrons e Monte Carlo (§20; o artigo chama o PHRINGE de simulador baseado em Monte Carlo, p. 5), vazão e resolução espectral (§21), canal da matriz de covariância (§23), ruído de fótons (§25), razão de verossimilhança (§27), relação sinal-ruído e tempo de integração (§28), sequência principal (§29), semieixo maior (§30), mediana (§35), anãs do tipo M (§37) e divisores de feixe (§41).
- Frases novas com conteúdo, conferidas: em §38, “com fibras monomodo, um espelho menor enxerga um campo mais largo”: o artigo diz que o campo de visão depende do diâmetro do espelho e que os espelhos menores do K5-Pentagon lhe dariam ganho relativo (p. 10); a relação inversa entre diâmetro e campo é física consolidada. Em §40, “os arranjos em pipa e em pentágono recolhem menos sinal que o X e, mesmo assim, alcançam planetas menores”: o artigo diz “despite having a smaller effective response amplitude […] than the DBW-X” (p. 11), e a Figura 2 confirma. Em §41, o fundo da anulação que sobe e “deixa passar mais luz da estrela”: o artigo diz “increase of the null floor” (p. 11). Em §48, “estrelas reais de um catálogo, cercadas de planetas sorteados”: o HPIC é um catálogo de estrelas reais e os planetas vêm do P-pop (p. 7–8).
- Graus de certeza e atribuições: em §35, o “porque” que ligava a queda da temperatura mediana ao favorecimento de planetas mais afastados virou duas frases, e a causa ficou implícita, o que não pesa mais que o artigo (“This shift is generally expected, as increased instrumental perturbations will favor farther out planets”, p. 9). Em §6, “Angerhausen e colegas concluíram” corresponde a “use a Bayesian framework to show” (p. 1). Em §4, a nova ordem das afiliações confere com o cabeçalho (Laugier só na KU Leuven; os outros cinco na ETH Zurich e no PlanetS; Quanz também no Departamento de Ciências da Terra), e o “parecerista anônimo” confere com os agradecimentos. Em §7, “momento único” e “a tecnologia chega a uma maturidade” traduzem “a unique point in our history where technology is reaching a level of maturity” (p. 1). Em §22, a frase reorganizada sobre o estudo de Rutten e colegas confere com a p. 2 (uso do PHRINGE, ruído espectralmente correlacionado). Em §33, os coeficientes conferem com a Tabela 3 (p. 8).
- As 23 citações diretas continuam fiéis ao artigo, inclusive as que mudaram de lugar na frase (§18, §33, §40, §46).

### Auditoria da postagem e do kit

A postagem e o kit não tinham passado pela checagem das seções 1 a 6. Cada número, nome, data e citação foi conferido contra a matéria e o artigo. Correções:

1. post-blog.md, 2º parágrafo. Estava: “o desenho da frota […] define quantos mundos poderão ser examinados”. Ficou: “afeta quantos mundos”. Motivo: o rendimento depende também do catálogo, da população de planetas e do ruído (p. 1).
2. post-blog.md, 4º parágrafo. Retirada a frase “O desafio é enorme.”, para abrir espaço para a correção 5 sem passar do teto de 850 palavras.
3. post-blog.md, 7º parágrafo. Estava: “Eles criaram a primeira ferramenta integrada para estimar o desempenho da missão”. Ficou: “Eles dizem ter criado a primeira ferramenta integrada […]”. Motivo: o pioneirismo é afirmação dos autores (“we provide the first integrated framework for performance evaluations on a mission-level”, p. 3) e precisa ser atribuído.
4. post-blog.md, 8º parágrafo. Estava: “A frota virtual vasculha 1.051 estrelas”. Ficou: “A frota virtual escolhe alvos entre 1.051 estrelas”. Motivo: as 1.051 estrelas são o catálogo de entrada, e o escalonador reparte o tempo entre elas; o artigo não diz que todas foram observadas (mesma correção 1 da seção 2, que a postagem tinha desfeito).
5. post-blog.md, 10º parágrafo. Estava: “Os nulificadores de kernel, que cancelam parte dos erros”. Ficou: “que combinam saídas para cancelar parte dos erros”. Motivo: “kernel” aparecia sem explicação; kernels são combinações das saídas do combinador (p. 2).
6. post-blog.md, 12º parágrafo. Estava: “Quanz calculou que 30 desses planetas bastam para descartar”. Ficou: “Quanz argumentou que 30 desses planetas são necessários para descartar”. Motivo: o artigo diz “They argue that a total of 30 or 50 temperate terrestrial planets are required” (p. 1); “bastam” invertia a lógica de requisito mínimo (mesma correção 9 da seção 2).
7. post-blog.md, 12º parágrafo. Estava: “No pior cenário, só o pentágono fica abaixo de 50”. Ficou: “No pior cenário, o pentágono fica bem abaixo de 50”. Motivo: o DBW-X fica em cerca de 50 (o ajuste da Tabela 3 dá 49,8 em P = 10), e “só o pentágono” dava como certo que o X não fica abaixo.
8. post-blog.md, 15º parágrafo. Estava: “sem apontá-lo como o desenho preferido para a LIFE em qualquer cenário”. Ficou: “em geral”. Motivo: a frase podia ser lida como “em nenhum cenário”; o artigo diz “rather than establishing it as the generally preferred architecture for LIFE” (p. 12).
9. post-blog.md, 17º parágrafo. Retirada a palavra “própria” (“a própria ferramenta”), para deixar folga no teto de palavras.
10. kit.json, seo.linha_fina. Estava: “a ordem entre eles muda com o ruído do instrumento e o catálogo de estrelas”. Ficou: “o pentágono sofre mais com o ruído do instrumento, e outro catálogo de estrelas muda a ordem entre eles”. Motivo: na comparação principal, a ordem K4-Kite, DBW-X, K5-Pentagon se mantém em todos os níveis de perturbação (73, 66 e 57; 54, 50 e 37; Tabela 3); só o catálogo de 2022 inverte a ordem (p. 10–11).
11. kit.json, seo.contagem_palavras: de 821 para 823, número do validador depois das correções (parágrafos continuam 18).
12. figuras.json, legenda da fig06. Estava: “os números são as contagens em cada célula”. Ficou: “os números dão a quantidade de planetas detectados em cada célula”. Motivo: os valores têm uma casa decimal, e a matéria (§36) já tinha deixado de chamá-los de contagens (suavização 15 da seção 2).

Conferidos sem correção: os demais números da postagem (73, 66 e 57; 54, 50 e 37; 35%; 32,6 anos-luz; 0,1 segundo de arco; moeda de 2 cm a 41 km; 10 bilhões e 10 milhões para 1; 1978; 1.051 estrelas a menos de 98 anos-luz; 100 sorteios; 0,5 a 1,5 raio terrestre; 1 nanômetro; 3,5 metros; 5 sigma; 30% e 50%; cerca de 70, 48 e 44 com o catálogo de 2022, leitura da Figura 7 já listada na pendência 3); as duas citações (“algumas dezenas de exoplanetas terrestres temperados próximos”, p. 1; “a arquitetura de melhor desempenho dentro das premissas examinadas aqui”, p. 12), ambas atribuídas como “escreveram os autores no artigo” e com aspas curvas; a linha da revista e o “Saiba mais”, iguais ao que pede a ficha e ao url_principal de fonte.json; o estágio de publicação (publicado na PASP, disponível no arXiv); a palavra-chave “missão LIFE” e as quatro secundárias, presentes no texto da postagem; o título SEO, os alternativos e a meta-descrição, todos no condicional ou atribuídos a estudo ou simulação; a manchete, a chamada e os três parágrafos do meta-texto; o briefing (imagem 2 antes do parágrafo 11 e imagem 3 antes do parágrafo 14, posições que conferem com os marcadores). Nenhuma aspa reta nem símbolo ⊕ na postagem ou no kit.

### Metadados

tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, com 30 itens em maiúsculas. estimativa_palavras (6.480) e seo.contagem_palavras/contagem_paragrafos (823 e 18) iguais aos números do validador. veiculo_curto (“Publications of the Astronomical Society of the Pacific”) e licenca_curta (“CC BY 4.0 (versão do arXiv)”) presentes e publicáveis. As nove figuras têm o crédito com autor, ano, veículo, identificador do arXiv e licença; nenhuma legenda cita figura pelo número do artigo. Nenhum arquivo da pasta da matéria traz caminho de máquina ou anotação de trabalho.

### Alterações sem nova conferência

Depois desta auditoria, nada mais foi alterado. As 12 correções acima foram feitas e conferidas contra o artigo pelo próprio auditor; não passaram por uma segunda leitura independente.

Estado final: reportagem com 6.480 palavras, 48 parágrafos e 9 figuras; corpo da postagem com 823 palavras e 18 parágrafos; 849 palavras contando corpo, intertítulo, linha da revista e “Saiba mais”; os seis validadores (fonte, figuras, materia, editorial, kit e post) APROVADOS, com 0 erro e 0 aviso.

Revisão final da edição, em 18 de dezembro de 2026, com os achados confirmados pelos verificadores, conferidos de novo contra o artigo e as imagens das figuras. (1) post-blog.md, 11º parágrafo: “a pipa cairia para uns 54 planetas e o X, para 50, enquanto o pentágono perderia 35% dos seus, ficando com 37” → “a pipa cairia para uns 54, o X, para 50, e o pentágono, para 37, queda de 35% pelas contas da reportagem”. Motivo: o artigo dá só 57 (37) (p. 1 e p. 8), e os 35% são conta da redação (seção 5; pendência 9), que vai em terceira pessoa. (2) post-blog.md, 14º parágrafo: “o pentágono passou à frente, com perto de 70 planetas em um ano, contra uns 48 da pipa e 44 do X” → “o pentágono liderou, com uns 70 planetas num ano, contra 48 da pipa e 44 do X, lidos num gráfico pela reportagem”. Motivo: o texto diz só “best performance for the K5-Pentagon” (p. 11), e os números são leitura das barras da Figura 7 (pendência 3), antes sem atribuição na postagem. (3) kit.json, seo.titulo: ‘pipa’ entre aspas simples curvas → 'pipa' entre aspas simples retas, como pede formatos.md para o título SEO; o título segue com 71 caracteres. Com isso, a frase “Nenhuma aspa reta nem símbolo ⊕ na postagem ou no kit”, da auditoria acima, passa a valer para a postagem e o resto do kit, não para o título SEO. (4) figuras.json, legenda da fig04: “as grandes áreas azuis revelam correlações fortes […] também entre kernels diferentes, nos blocos fora da diagonal” → áreas azuis nos blocos da diagonal e, fora dela, blocos em rosa e azul-claro com correlações também entre kernels. Motivo: é o que a imagem mostra, e o artigo não chama de fortes as correlações entre kernels (p. 6–7, legenda da Figure 4). (5) figuras.json, legenda da fig03: “A escala do ruído vai a cerca de ±4.000, contra cerca de ±200 na do sinal” → “As marcas numeradas da barra de cor do ruído chegam a ±4.000, contra ±200 na do sinal”. (6) materia.md, §24: “as barras de cor vão de −200 a +200 fotoelétrons” → “as marcas das barras de cor vão de −200 a +200 fotoelétrons”. Motivo de 5 e 6: ±200 e ±4.000 são as últimas marcas com número (p. 6, Figure 3), e as barras, medidas na imagem, chegam a cerca de ±250 e ±5.200. A razão de 20 vezes continua valendo, e a pendência 3, na Figura 3, passa a se referir a essas marcas. (7) editorial.json: estimativa_palavras de 6.480 para 6.482, número do validador, com o arquivo regravado em recuo de 2 espaços; figuras.json ganhou a quebra de linha final. Os achados repetidos por mais de uma lente entraram uma vez só. Nos 35%, ficou a atribuição, e não a troca por “desceria de 57 para 37”, que deixava a perda do pentágono parecida, em números absolutos, com a da pipa (20 contra 19). Na Figura 7, ficou “lidos num gráfico pela reportagem”, e não “liderou: na leitura da reportagem”, que não dizia que os valores vêm de um gráfico e usava dois-pontos.

Estado final: reportagem com 6.482 palavras, 48 parágrafos e 9 figuras; corpo da postagem com 823 palavras e 18 parágrafos; 849 palavras contando corpo, intertítulo, linha da revista e “Saiba mais”; os seis validadores (fonte, figuras, materia, editorial, kit e post) APROVADOS, com 0 erro e 0 aviso.

Revisão final da edição (coordenação, 18 de dezembro de 2026): figuras.json, legenda_pt da fig02, a primeira frase (56 palavras) foi partida em duas ("… (linha cinza tracejada). Esse máximo corresponde à distância aparente entre a Terra e o Sol vistos de 10 parsecs."), sem mudar o conteúdo, para respeitar o teto de 50 palavras por frase. As contagens não mudam.

Estado final: reportagem com 6.482 palavras, 48 parágrafos e 9 figuras; corpo da postagem com 823 palavras e 18 parágrafos; 849 palavras contando corpo, intertítulo, linha da revista e “Saiba mais”; os seis validadores (fonte, figuras, materia, editorial, kit e post) APROVADOS, com 0 erro e 0 aviso.
