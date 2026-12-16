# VERIFICAÇÃO — matéria 08 (candidatas a esfera de Dyson do Projeto Hephaistos e galáxias de fundo) · edição de 15 de dezembro de 2026

Checagem feita em 16 de dezembro de 2026 contra o PDF integral da versão 7 do arXiv (arXiv:2607.03619v7, de 30 de novembro de 2026; cabeçalho "Preprint 2 December 2026"), a página de registro do arXiv, o post do Astrobiology.com de 15 de dezembro de 2026 e a ficha de apuração da coordenação; "p. N" é a página do PDF, que coincide com a numeração impressa. Os parágrafos citados seguem a numeração final da matéria (49 parágrafos, sem contar os marcadores de figura).

## 1. Quanto foi conferido

- materia.md: cerca de 340 afirmações (419 ocorrências numéricas, 16 trechos entre aspas, nomes, instituições, instrumentos, datas, relações de causa e efeito).
- figuras.json: 16 legendas, cerca de 100 afirmações, cada uma comparada com a legenda original e com a imagem.
- editorial.json: cerca de 15 afirmações (título, linha fina, chamada, fontes).
- fonte.json: cerca de 25 campos (autoria, afiliações, identificadores, datas, licença); nenhum erro encontrado.
- Total aproximado: 480 afirmações.
- Saldo: 12 erros e imprecisões corrigidos (10 na matéria, 2 nas legendas), 4 suavizações, 17 acréscimos de completude, 2 trechos de contexto externo acrescentados, 3 correções de metadados.
- As 16 citações diretas foram conferidas frase a frase: todas são traduções fiéis de texto escrito do artigo e estão atribuídas como texto ("escrevem os autores", "afirma o artigo", "resume o artigo"), nunca como fala.
- Validadores ao fim da checagem: materia APROVADO (6.138 palavras, 49 parágrafos, 16 figuras no texto, 0 erro, 0 aviso); editorial APROVADO (estimativa_palavras regravada para 6.138); figuras APROVADO (16 figuras).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 11. Estava: "Em 2025, os mesmos três pesquisadores observaram a fonte de rádio J2335−0004 com o e-MERLIN". Ficou: "Num estudo publicado em 2025, os mesmos três pesquisadores examinaram a fonte de rádio J2335−0004 com o e-MERLIN", e a posição da estrela passou a ser descrita como "a posição que a estrela ocupava em meados de 2024 (época 2024,4)". Motivo: 2025 é o ano da publicação (MNRAS 538, L56); o artigo propaga a posição do Gaia para a época 2024,4, e o trabalho foi enviado ao arXiv em 9 de janeiro de 2025 (arXiv:2501.05152), portanto as observações são anteriores a 2025. Fonte: p. 1 e referências, p. 20.
2. Parágrafo 18. Estava: "passa de 10 milijanskys abaixo de 300 megahertz". Ficou: "passa de 10 milijanskys nos canais do GLEAM-X entre 87,5 e 185 megahertz [...], cai para cerca de 2 a 3 milijanskys nas frequências do RACS". Motivo: a frase do texto do artigo não vale para o canal de 215,5 MHz, que a Tabela 3 dá com 6,79 mJy; a nova redação segue a tabela. Fonte: p. 4 e Tabela 3, p. 5.
3. Parágrafo 18. Estava: "típico da emissão síncrotron, produzida por elétrons muito rápidos que espiralam em campos magnéticos de núcleos ativos". Ficou: "que os autores consideram típico de núcleo ativo, a marca da emissão síncrotron, produzida por elétrons muito rápidos que espiralam em campos magnéticos". Motivo: a redação anterior sugeria que a emissão síncrotron só existe em núcleos ativos; a associação com núcleo ativo é dos autores. Fonte: p. 4 e p. 15.
4. Parágrafo 15. Estava: "corrige as épocas dadas para os candidatos A a F nas seis anteriores, a mais antiga de 3 de julho". Ficou: "corrige as épocas dadas para os candidatos A a F nas versões anteriores (houve seis antes dela, a primeira de 3 de julho)". Motivo: o comentário do arXiv diz "earlier arXiv versions", sem afirmar que todas as seis tinham o erro. Fonte: página de registro do arXiv.
5. Parágrafo 16. Estava: "mediu à mão a razão sinal-ruído de cada imagem". Ficou: "mediu ela mesma a razão sinal-ruído de cada imagem, em vez de adotar os valores do catálogo". Motivo: a medida foi feita por fotometria de abertura com o SEP, não "à mão"; "manually" no artigo quer dizer que não se usou o valor do catálogo. Fonte: p. 2–3.
6. Parágrafo 37. Estava: "A chance de uma das 19 estrelas de controle de B mostrar desvio igual ou maior é de 0,006". Ficou: "Pela curva ajustada às 19 estrelas de controle de B, a chance de uma anã M comum mostrar desvio igual ou maior é de 0,006". Motivo: p_R é a probabilidade de sobrevivência da distribuição de Rayleigh ajustada, para uma estrela; a redação antiga podia ser lida como a chance de alguma das 19 estrelas. Fonte: p. 10 e Tabela 10, p. 12.
7. Parágrafo 37. Estava: "A outra medida a chegar a 2σ, em W2 de I, tem incerteza maior que o próprio valor". Ficou: "A outra medida a chegar a 2σ, em W2 de I, só o faz na escala da mediana (2,18 ± 3,56σ, contra 1,71 ± 3,30σ na de Rayleigh); tem incerteza maior que o próprio valor". Motivo: pela escala de Rayleigh ela não chega a 2σ. Fonte: p. 10.
8. Parágrafo 42. Estava: "O centroide de H em W3 tem o terceiro maior desvio da amostra, depois de B e C". Ficou: "O centroide de H em W3 tem o terceiro maior desvio dessa banda entre as candidatas, depois de C e B". Motivo: é o terceiro maior desvio em W3, não da amostra inteira (em W4, J, C, B e I têm desvios maiores). Fonte: p. 16; Tabelas 4 a 6.
9. Parágrafo 49. Estava: "será uma galáxia até agora desconhecida". Ficou: "será uma galáxia desse tipo ainda ausente da literatura especializada". Motivo: a fonte VMC J045603.25-741010.66 já está catalogada no VMC; o artigo diz que ela seria uma hot DOG "previously unknown to the literature". Fonte: p. 12 e p. 16.
10. Parágrafo 6. Estava: "Anãs M são as menores e mais frias estrelas que fundem hidrogênio". Ficou: "Anãs M estão entre as menores e mais frias estrelas que fundem hidrogênio". Motivo: contexto externo; as estrelas de menor massa, no limite da fusão de hidrogênio, chegam aos primeiros tipos L.
11. Legenda fig02. Estava: "Em B, o fluxo cai regularmente com a frequência". Ficou: "Em B, apesar da dispersão dos pontos do GLEAM-X, o conjunto cai com a frequência". Motivo: os pontos do GLEAM-X sobem de 87,5 a 154,5 MHz (11,43 → 12,27 mJy) antes de cair; a queda é a do ajuste do conjunto. Fonte: Tabela 3, p. 5; Figura 2, p. 6.
12. Legenda fig06. Estava: "medida por interferometria de rádio de longa base" e "A galáxia de fundo, fraca, aparece nos três levantamentos". Ficou: "medida pela rede europeia EVN com interferometria de base muito longa (VLBI)" e "aparece marcada nos três levantamentos". Motivo: VLBI é interferometria de base muito longa; na imagem, a galáxia é sobretudo um marcador de catálogo nos painéis do UHS. Fonte: p. 11 e Figura 6, p. 13.

### Suavização

1. Parágrafo 1. Estava: "São galáxias distantes, envoltas em poeira". Ficou: "Ao que tudo indica, são galáxias distantes, envoltas em poeira". Motivo: o artigo diz que o excesso "likely arises" dessas galáxias e que os contaminantes de B e C "still require confirmation of their extragalactic nature". Fonte: p. 1 e p. 19.
2. Parágrafo 12. Estava: "As imagens do WISE fecharam o caso [...] cuja distribuição de energia indicava uma hot DOG". Ficou: "As imagens do WISE completaram o quadro [...] cuja distribuição de energia apontava, muito provavelmente, para uma hot DOG". Motivo: a fonte diz "most likely a hot DOG"; a confirmação do núcleo ativo veio do rádio. Fonte: p. 1–2.
3. Parágrafo 26. Estava: "Em A, as imagens confirmam a mistura". Ficou: "Em A, as imagens reforçam o quadro de mistura". Motivo: verbo forte demais; o artigo registra coincidência espacial e trata A como caso sugestivo que depende de alta resolução para confirmação. Fonte: p. 11 e p. 16.
4. Parágrafo 44 (texto acrescentado nesta checagem). A paráfrase da explicação dos autores para D usa "fortemente misturado à luz da estrela", tradução de "highly blended", e não "totalmente". Fonte: p. 18.

### Completude

1. Parágrafo 13: nenhuma das nove tem contraparte em raios X (consultas ao VizieR e ao HEASARC). Fonte: p. 2.
2. Parágrafo 14: o Hephaistos já usava desvios W1–W3 e mapas IRIS a 100 µm para mitigar contaminação, e o caso de G mostrou contaminação residual. Fonte: p. 2.
3. Parágrafo 17: GLEAM-X com vinte bandas e resolução de minutos de arco. Fonte: p. 4.
4. Parágrafo 18: fluxo de B de cerca de 2 a 3 mJy no RACS (2,90; 2,22; 2,01 mJy). Fonte: Tabela 3, p. 5.
5. Parágrafo 20: média ponderada rádio–estrela de B, 2,64 ± 0,36 segundos de arco. Fonte: p. 6; Tabela 3, p. 5.
6. Parágrafo 22: desvios de I em W3 e W4 (2,10 e 3,23 segundos de arco) e separação de mais de 7 segundos de arco entre W3 e W4 de J. Fonte: Tabela 6, p. 9; p. 8.
7. Parágrafo 23: E só tem imagens do Legacy em g, r e z. Fonte: nota da Tabela 1, p. 3.
8. Parágrafo 29: financiamento (Agência Espacial Nacional Sueca para Brandeker; China Scholarship Council para Ren). Fonte: p. 20.
9. Parágrafo 33: magnitude AB da companheira de J na banda H, 21,05 ± 0,28. Fonte: Tabela 11, p. 15.
10. Parágrafo 34: critérios da amostra-mãe (RUWE < 1,4; magnitude absoluta G > 7,7; BP − RP ≥ 1,84) e atribuição do estudo de 2017 a Theissen e West. Fonte: p. 8, p. 10; Tabela 8, p. 11.
11. Parágrafo 37: valores de W2 de I nas duas escalas. Fonte: p. 10.
12. Parágrafo 38 (desmembrado do 37 para respeitar o limite de 160 palavras): significância de C em W3 pela mediana (0,76 ± 0,50σ) e probabilidade de sobrevivência 0,347. Fonte: p. 10; Tabela 10, p. 12.
13. Parágrafo 40: C não aparece no RACS nem no GLEAM. Fonte: p. 16.
14. Parágrafo 42: desvios de H em W1 e W2 de só cerca de 0,5 segundo de arco. Fonte: p. 16.
15. Parágrafo 43 (desmembrado do 42): em J, o centroide de W4 se afasta da estrela e da galáxia catalogada, e a companheira fica como única candidata visível a contribuir para W4; falta indício direto da natureza dela, ao contrário de A e B. Fonte: p. 17.
16. Parágrafo 44: explicação plausível dos autores para D, um núcleo ativo muito próximo e misturado, como em A, mas sem rádio. Fonte: p. 18.
17. Parágrafo 45 (desmembrado do 44): E e F com indícios ainda mais fracos e seus desvios em W3 e W4 (1,15 e 0,81; 0,70 e 1,69 segundos de arco); valor marginal de I mal determinado; I no nível mais baixo, com D, E e F. Fonte: p. 18; Tabela 5, p. 7.

### Contexto externo acrescentado

1. Parágrafo 11: "meados de 2024 (época 2024,4)". A época vem da fonte (p. 1); a leitura "meados de 2024" é da redação (0,4 de ano ≈ fim de maio), sustentada pela data de envio ao arXiv do estudo de 2025 (9 de janeiro de 2025, arXiv:2501.05152, página de registro consultada nesta checagem).
2. Parágrafo 14: "reprocessamento do antigo satélite IRAS". O nome IRIS (Improved Reprocessing of the IRAS Survey) está na fonte (p. 2); "antigo satélite" é contexto (o IRAS voou em 1983).

### Metadados

1. editorial.json, fontes[0].titulo. Estava: "aceito pela Monthly Notices of the Royal Astronomical Society". Ficou: "publicado na Monthly Notices of the Royal Astronomical Society". Motivo: a ficha de apuração manda tratar o artigo como publicado (DOI 10.1093/mnras/stag1558), como já fazem a matéria e o fonte.json.
2. editorial.json, estimativa_palavras. Estava: 5655. Ficou: 6138 (número do validador).
3. figuras.json, legenda fig15. Acrescentado: "Seis delas, sem emissão significativa em W4, ficaram fora da medida nessa banda." Fonte: legenda da Figura A1, p. 22, e a própria imagem (seis painéis W4 sem Δ).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado, conferido por conhecimento de referência; os itens marcados com busca foram confirmados também por resumo de busca na web):

- Freeman Dyson, do Instituto de Estudos Avançados de Princeton, publicou em 1960 na Science uma nota de uma página, "Search for Artificial Stellar Sources of Infrared Radiation", e atribuía a inspiração a Star Maker (1937), de Olaf Stapledon (busca: Wikipedia, blog da Scientific American, Physics World). O artigo de Dyson está nas referências da fonte (Science 131, 1667), sem o título.
- Lei de Wien (pico em comprimento de onda = 2.898 µm·K dividido pela temperatura) e conversões kelvin–Celsius.
- Hefesto, deus grego do fogo e da forja; Hephaistos é a grafia grega.
- Gaia, sonda da ESA; 2MASS, levantamento de solo no infravermelho próximo; WISE, telescópio espacial da NASA lançado em dezembro de 2009, com espelho de 40 centímetros.
- Hot DOGs como classe descoberta com o próprio WISE, em geral a bilhões de anos-luz.
- Definição de temperatura de brilho e de núcleo galáctico ativo; emissão síncrotron.
- e-MERLIN, rede britânica; EVN, rede europeia de vários países; princípio da interferometria.
- ASKAP, 36 antenas na Austrália Ocidental; Murchison Widefield Array, australiano; LOFAR, radiotelescópio europeu.
- VISTA, 4,1 metros, do ESO, no Chile; UKIRT, 3,8 metros, no Havaí; Legacy Surveys feitos para o DESI.
- Telescópio Espacial James Webb com espelho de 6,5 metros; MIRI cobre cerca de 5 a 28 µm.
- Estrela KIC 8462852 (Kepler, 2015): especulação sobre megaestruturas e explicação posterior por poeira.
- Temperatura efetiva do Sol, 5.772 K; um parsec, 3,26 anos-luz; um segundo de arco, 1/3.600 de grau; escala de magnitudes (5 magnitudes = fator 100).
- Moeda de um real com 27 milímetros de diâmetro.
- IAUS é sigla de simpósio da União Astronômica Internacional.
- Projeto Hephaistos sediado na Universidade de Uppsala (a fonte dá o endereço do projeto no servidor de Uppsala na nota 1 da p. 1, a tese de Suazo em Uppsala nas referências e a afiliação de Zackrisson e Korn; a palavra "sediado" é da redação).
- Distribuição de Rayleigh como distribuição do módulo de um erro bidimensional com componentes gaussianas aleatórias.

Confiança média (consolidado, mas com números ou formulações que variam entre fontes de referência):

- Anãs M com 8% a 60% da massa do Sol e cerca de três quartos das estrelas da Via Láctea (as fontes de referência dão de 70% a 75% e limites de massa de 0,075 a 0,6).
- "A imagem popular de uma casca rígida e contínua veio depois": o próprio Dyson esclareceu que imaginava um enxame de objetos em órbitas independentes; a popularização da casca rígida é posterior.
- C "perto das Nuvens de Magalhães": inferência a partir das coordenadas (a estrela fica a cerca de 4,9 graus do centro da Grande Nuvem) e da cobertura pelo levantamento VMC, dedicado às Nuvens.

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: título, extensão e inspiração do artigo de Dyson de 1960. Um dos resultados grafa o título com "Infra-Red"; a matéria usa "Infrared", como no registro atual da Science. Vale conferir a grafia na página da revista.
2. Estágio de publicação: a página da revista (academic.oup.com) não foi aberta (verificação antirrobô; não tentado, por instrução). Volume 554, número 1, vem do endereço citado pelo post; a data de publicação na revista não foi conferida.
3. Versão conferida: arXiv v7 (30 de novembro de 2026). A v7 corrige as épocas de A a F das versões anteriores e muda as classificações de E e F; a versão publicada na revista pode ter diferenças de redação não conferidas. Coberturas anteriores (o endereço do post termina em "-2") podem ter usado a classificação antiga; nada disso foi afirmado.
4. Licença e direitos das figuras: a versão do arXiv tem licença não exclusiva padrão (sem Creative Commons); as 16 figuras entram como "reprodução para fins jornalísticos". A MNRAS é de acesso aberto e costuma usar CC BY 4.0, mas a licença da versão publicada não foi conferida.
5. Inconsistências da fonte (registradas, não resolvidas; a matéria segue o texto do artigo, salvo onde indicado):
   a) p. 4 diz que a fonte de B passa de 10 mJy abaixo de 300 MHz, mas a Tabela 3 dá 6,79 mJy a 215,5 MHz (a matéria segue a tabela);
   b) canal do GLEAM-X de 185,5 MHz na legenda da Figura 2 e 185,0 MHz na Tabela 3;
   c) época do RACS-high de A: "J2022.518" no texto (p. 3) e "J2022.0518" na Tabela 3; a conta de 1,07 segundo de arco fecha com o valor do texto;
   d) J grafado "J0832−1442" na Tabela 9 e "J0832+1442" nas demais (a declinação é positiva);
   e) direção da companheira de J: nordeste no texto (p. 13) e noroeste na legenda da Figura 13; a imagem, com o leste à esquerda, mostra nordeste;
   f) legenda da Figura 14 diz que o resíduo coincide com o centroide de W4; o texto dá 3,94 segundos de arco entre eles;
   g) "nove candidatos" em todo o artigo e "ten Dyson Sphere candidates analysed in this work" na seção 5.2 (inclui G);
   h) seção 3.4 diz que os desvios W1/W2 ficam abaixo de 0,5 segundo de arco, mas a Tabela 7 dá 0,63 para B;
   i) p. 18 cita imagens do UHS para I, que é coberto pelo UKIDSS;
   j) RACS-low a 850 MHz na Tabela 13 e 887,5 MHz nas Tabelas 2 e 3;
   k) banda z da companheira de J: "< 3σ" e nota "∼3.6σ residual peak" na Tabela 11;
   l) legenda da Figura 6 descreve os símbolos de forma diferente da legenda interna da imagem (triângulos para REX e EXP; quadrados vermelhos, não verdes, para galáxias);
   m) mediana de movimento próprio de 34,9 mas/ano inclui G, embora o texto fale das nove;
   n) legenda interna da Figura 2 chama os quadrados de "RACS/VLA", e o texto só menciona o RACS;
   o) significância de W3 de H: cerca de 2σ na p. 7 e cerca de 3σ (W3 e W4) na p. 17 (a matéria usa 2σ, da seção de resultados);
   p) programa GO 7199 do Webb chamado de "upcoming" (p. 16) e "ongoing" (p. 19); a matéria diz que ele "prevê" imagens de A, D e E;
   q) na Tabela 13, o valor do GLEAM a 200 MHz aparece como "86 ± 0.50" mJy, incerteza atípica (não usado na matéria).
6. Valores lidos em gráficos: nenhum número da matéria ou das legendas vem de leitura de gráfico. As direções citadas nas legendas (leste em B, norte em C, nordeste em H e J) foram conferidas com o texto e as tabelas.
7. Inferências da redação: "meados de 2024" para a época 2024,4 (parágrafo 11); "perto das Nuvens de Magalhães" (parágrafo 28); "A desconfiança surgiu logo depois do anúncio" (parágrafo 10, pelas datas de 2024); "Das dez candidatas examinadas nos trabalhos do grupo" (parágrafo 46, forma de conciliar o item 5g); "mais de dez vezes" para a nitidez do Webb (parágrafo 47, conta na seção 5).
8. Endereços que não abriram ou não foram tentados: academic.oup.com (antirrobô). A página de registro do arXiv e a do arXiv:2501.05152 exibem "and 42 other authors" e "and 22 other authors", defeito de leitura das afiliações pelo site; o PDF lista 7 e 3 autores, respectivamente (o segundo, pela citação Ren, Garrett e Siemion 2025).

## 5. Contas refeitas

- 100 K − 273,15 = −173,15 °C ≈ −173 °C; 300 K − 273,15 = 26,85 °C ≈ 27 °C. Confere.
- Lei de Wien: 2.897,8 ÷ 300 = 9,66 µm (perto de 10); 2.897,8 ÷ 100 = 28,98 µm (perto de 29); 2.897,8 ÷ 3.500 = 0,83 µm (em torno de 0,8). Confere.
- 300 parsecs × 3,2616 = 978,5 anos-luz (cerca de 980; menos de mil). Confere.
- 2026 − 1960 = 66 anos. Confere.
- Um segundo de arco = 4,848 × 10⁻⁶ radiano; 0,027 m ÷ 4,848 × 10⁻⁶ = 5.569 m (5,6 km); para 6 segundos de arco, 0,027 ÷ (6 × 4,848 × 10⁻⁶) = 928 m (930 m). Confere.
- Paralaxes: 1.000 ÷ 6,93 = 144,3 pc × 3,2616 = 470,6 anos-luz (uns 470); 1.000 ÷ 3,42 = 292,4 pc × 3,2616 = 953,7 anos-luz (uns 950). Confere.
- Candidata C: 1.000 ÷ 4,54 = 220,3 pc (uns 220) × 3,2616 = 718,4 anos-luz (cerca de 720). Confere.
- Movimento de A: 88,944 mas/ano × (2022,518 − 2010,5) anos = 1,069 segundo de arco (1,07 no artigo). Com a época da Tabela 3 (2022,0518 − 2010,52 = 11,53 anos), daria 1,03; ver pendência 5c.
- Mediana do movimento próprio: 34,9 mas/ano × 10 anos = 0,349 segundo de arco (0,35 por década). Confere.
- Intervalo de frequência de B: 1.655,5 ÷ 87,5 = 18,92 (quase 19 vezes). Confere.
- Incerteza do centroide (Eq. 1): 6,1 ÷ (2,355 × SNR); o valor de 0,08 segundo de arco para A em W1 (Tabela 4) corresponde a SNR medida de cerca de 32 (com a SNR do catálogo, 45,8, daria 0,057); a matéria só cita o valor da tabela.
- Magnitude: 24 − 6 = 18 magnitudes; 10^(0,4 × 18) = 10^7,2 = 15,8 milhões (cerca de 16 milhões). Confere (comparação aproximada entre magnitude AB na banda g e magnitude visual).
- B em W2: 1 ÷ 0,006 = 166,7 (cerca de uma em 170). Checagem independente: exp[−0,91² ÷ (2 × 0,28²)] = 0,0051, compatível com 0,006 dado o arredondamento de σ_R.
- C em W3: exp[−3,77² ÷ (2 × 2,59²)] = 0,347 (igual à Tabela 10); 1 ÷ 0,347 = 2,88 (cerca de uma vez em três). Confere.
- Rádio dos hot DOGs: 12 ÷ 144 = 8,33% (menos de 10%). Confere.
- Desvios W1/W3 da Tabela 7 (este trabalho): B √(2,43² + 0,15²) = 2,43; C √(0,77² + 3,56²) = 3,64; A √(0,33² + 0,65²) = 0,73; D √(1,05² + 0,52²) = 1,17; E √(0,52² + 0,73²) = 0,90; F √(0,08² + 1,18²) = 1,18 (A, D, E e F entre 0,7 e 1,2). Confere.
- Amostra de controle: N_sel 25 + 58 + 28 + 29 + 94 + 95 + 23 + 26 + 28 = 406; N_fit 15 + 20 + 16 + 13 + 25 + 37 + 9 + 9 + 11 = 155. Confere. 2.016.459 ÷ 6.346.475 = 31,8%, compatível com 85% × 61% × 61% = 31,6% (Tabela 8).
- Fluxos de B: GLEAM-X 11,43, 11,81, 12,27 e 10,74 mJy entre 87,5 e 185 MHz (acima de 10) e 6,79 mJy a 215,5 MHz; RACS 2,90, 2,22 e 2,01 mJy (cerca de 2 a 3). Confere.
- Webb contra WISE: 6,5 m ÷ 0,40 m = 16,25. Limite de difração do Webb (1,22 λ/D): 0,46 segundo de arco a 12 µm e 0,85 a 22 µm, contra 6,5 e 12,0 do WISE em W3 e W4: cerca de 14 vezes mais fino nas duas bandas ("mais de dez vezes"). Confere.
- Distância angular de C ao centro da Grande Nuvem de Magalhães (RA 80,89°, Dec −69,76°): 4,9 graus.
- Países das instituições: Reino Unido, Países Baixos, Suécia, Estados Unidos e Malta = cinco. Confere.

## 6. Figuras

Todas as 16 imagens foram abertas e comparadas com a legenda original e com a legenda em português; o crédito segue o formato da ficha ("Crédito: Ren et al. (2026), Monthly Notices of the Royal Astronomical Society, arXiv:2607.03619 · reprodução para fins jornalísticos"). Nenhuma legenda cita outra figura pelo número do artigo. Todos os marcadores [[FIGURA:id]] estão junto do parágrafo que trata do assunto da figura; nenhum foi movido.

- fig01 (Figura 1, p. 5): seis mapas RACS de A e B em 887,5, 1.367,5 e 1.655,5 MHz, campos de 65 × 65 segundos de arco, barra de cor em mJy/feixe. Legenda correta. Marcador após o parágrafo 17 (apresentação do RACS e do GLEAM-X).
- fig02 (Figura 2, p. 6): espectros de rádio de A e B. Corrigida a frase sobre a queda "regular" do fluxo de B (item 11 da seção 2). Marcador após o parágrafo 18 (índice espectral).
- fig03 (Figura 3, p. 7): A à esquerda, B à direita, quatro bandas do WISE em 30 × 30 segundos de arco. Legenda correta. Marcador após o parágrafo 20 (centroides de B e rádio).
- fig04 (Figura 4, p. 8): C, D, E e F nas quatro bandas; a imagem mostra o centroide de C em W3 e W4 ao norte da estrela, como diz a legenda (e a Tabela 7). Legenda correta. Marcador após o parágrafo 21.
- fig05 (Figura 5, p. 9): H, I e J, campos de 36 × 36 segundos de arco; faixa alongada de I em W3 visível. Legenda correta. Marcador após o parágrafo 22.
- fig06 (Figura 6, p. 13): teste com G (Legacy g e r, VHS J e Ks, UHS H e K). Corrigidos o nome da técnica (VLBI) e a forma como a galáxia aparece (item 12 da seção 2); a imagem mostra símbolos diferentes dos descritos na legenda original (pendência 5l), e a legenda em português não depende deles. Marcador após o parágrafo 24.
- fig07 (Figura 7, p. 13): A e B em VHS Ks e Legacy g; em B, rádio e centroides a leste da estrela, junto da estrutura tênue. Legenda correta. Marcador após o parágrafo 26.
- fig08 (Figura 8, p. 14): E, F e H em VHS Ks e Legacy g, com setas e rótulos das vizinhas; fonte de H a nordeste. Legenda correta. Marcador após o parágrafo 27.
- fig09 (Figura 9, p. 14): C em VMC Y, J, Ks e Legacy i, r, z; fonte VMC J045603.25-741010.66 ao norte, junto do centroide de W3. Legenda correta. Marcador após o parágrafo 28.
- fig10 (Figura 10, p. 15): resíduo de C em Ks com os dois círculos centrais e o círculo deslocado. Legenda correta. Marcador após o parágrafo 29.
- fig11 (Figura 11, p. 15): D (r e z) e I (g e r), campos de cerca de 20 × 20 segundos de arco; companheira REX de D a sudeste. Legenda correta. Marcador após o parágrafo 30.
- fig12 (Figura 12, p. 16): D e I nas bandas Y, J, H e K do UKIDSS, 18 × 18 segundos de arco, anos 2009 e 2007–2008 marcados. Legenda correta. Marcador após o parágrafo 31.
- fig13 (Figura 13, p. 17): J no Legacy e resíduos; companheira visível a nordeste na imagem (a legenda original diz noroeste, pendência 5e; a legenda em português não dá a direção); faixa escura de saturação na banda i. Legenda correta. Marcador após o parágrafo 32.
- fig14 (Figura 14, p. 18): J no UHS (J, H, K) e resíduos com eixos em pixels; anos 2013, 2022 e 2019. Legenda correta. Marcador após o parágrafo 33.
- fig15 (Figura A1, p. 22): 15 estrelas de controle de A, com Δ em cada painel; desvios de até cerca de 6 segundos de arco em W3 e 7,8 em W4. Acrescentada a exclusão de seis estrelas em W4 (metadados, item 3). Marcador após o parágrafo 35 (seleção do controle).
- fig16 (Figura A2, p. 23): grade de 9 × 4 histogramas com curva de Rayleigh, σ_R, σ_med e faixa do candidato; B em W2 destoa. Legenda correta. Marcador após o parágrafo 38 (resultado estatístico), que antes era o fim do parágrafo 37; o desmembramento não alterou a posição relativa do marcador.
