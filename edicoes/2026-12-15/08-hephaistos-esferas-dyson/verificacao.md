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
9. Acréscimos da revisão de texto, conferidos só na auditoria final (seção 7), sem passar pela checagem: contexto externo de confiança alta (corpo negro como emissor ideal cujo espectro depende só da temperatura, §6; nomes por extenso de PSF, SETI e AGN, §7, §10 e §12; VLBI como versão de base muito longa da interferometria, §11; Gaia DR3 como terceira grande divulgação de dados da missão, §15; escala de magnitudes e sistema AB, §25; cor BP − RP, §36; núcleo ativo de espectro plano, §42; GLEAM como levantamento do Murchison Widefield Array, §41; Kepler como caçador de planetas, §49; tradução do título *Star Maker*, §3) e três inferências da redação: o segundo pico de emissão de uma estrutura morna em volta da estrela (§4); a explicação de que uma época errada pode criar ou apagar um desvio, ligada à correção da sétima versão (§16), que o comentário do arXiv não detalha; e a frase "Contra C pesa outro indício", que junta a galáxia do VMC ao resultado estatístico (§39). Os números de parágrafo deste item são os da versão final (50 parágrafos).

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

## 7. Rodadas finais

Auditoria final feita em 16 de dezembro de 2026, com a reportagem, a postagem curta, o kit, os metadados e o PDF da sétima versão do arXiv lado a lado.

- Numeração e contagens. Os números de parágrafo e as contagens das seções 1 a 6 (6.138 palavras, 49 parágrafos) são os da versão conferida na checagem. A revisão de texto veio depois: a reportagem final tem 6.491 palavras e 50 parágrafos. Do §1 ao §15 a numeração coincide; o antigo §15 ("Comparar posições") foi dividido em dois, e daí em diante o parágrafo N da checagem é o N+1 da versão final (o §37 da checagem, por exemplo, é o §38 final). Os marcadores de figura seguem junto dos mesmos assuntos.
- O que a revisão de texto mudou. Reescreveu frases na maior parte dos parágrafos (cerca de 150 das 264 frases da versão final diferem da versão conferida; a comparação foi feita parágrafo a parágrafo) e acrescentou 352 palavras. Mudanças de estrutura: a definição de temperatura de brilho passou do §11 para o começo do §12; o antigo §15 virou §15 e §16, com uma frase nova sobre por que uma época errada muda a classificação; a frase dos mapas de rádio antigos (NVSS, FIRST, VLSSr e SUMSS) subiu para o fim do §24; o limite entre os antigos §34 e §35 mudou (critérios da amostra-mãe no §36), e a comparação com o exame de sangue abriu o §37. Os acréscimos são, na maior parte, explicações para o leitor leigo (corpo negro, PSF, SETI e AGN por extenso, VLBI, densidade superficial, milissegundo de arco, Gaia DR3, movimento próprio, época, razão sinal-ruído, feixe mais fino como melhor resolução, magnitude e sistema AB, cor BP − RP, espectro plano, GLEAM, Kepler, título de *Star Maker* traduzido), mais o desvio de 0,9 segundo de arco de B em W2 (§38; Tabela 4, p. 6: 0,91 ± 0,32) e a frase "Contra C pesa outro indício" (§39; p. 16: posição "nearly identical to the W3 centroid"). Vários "cerca de" viraram "uns", "perto de", "em torno de" ou "em números redondos"; o índice de A (0,40) e o de B (0,63) perderam o "cerca de" no §40 e no §42, sem mudar os valores.
- Conferência das frases reescritas contra a fonte. Cada trecho alterado com número, unidade, nome, data, citação, causa ou grau de certeza foi conferido no PDF: 5 milhões de estrelas e o Gaia, o 2MASS e o WISE (p. 1); modelos de 2022 de Suazo e colegas (p. 1); Blain e a densidade superficial (p. 2); núcleo acima de 10⁸ K a mais de 5 segundos de arco e nenhum sinal acima de 3σ na estrela, sem indício de vazamento de rádio (p. 1); mapas IRIS e contaminação residual (p. 2); desvios de rádio de A de 1,18 e 1,59 segundo de arco, "1,2 e 1,6 em números redondos" (Tabela 3, p. 5); fluxos de B entre 2,01 e 2,90 mJy no RACS (Tabela 3); distâncias da companheira de J aos centroides, 3,35 e 3,94 segundos de arco, "entre 3 e 4" (p. 17); significâncias de 3,9σ, 2,6σ e 0,3σ e magnitude H de 21,05 ± 0,28 (Tabela 11, p. 15); nitidez de 0,75 a 1 segundo de arco do VISTA e do UKIRT (Tabela 2, p. 4); critérios RUWE < 1,4, M_G > 7,7, BP − RP ≥ 1,84 e T < 4.000 K (p. 9 e 10); probabilidade de 0,347, "pouco mais de uma vez em três" (Tabela 10); classificação e citações das p. 15 a 19. As citações diretas não mudaram de texto; mudou só a atribuição, que continua de texto escrito ("Ren e colegas as descrevem", "escrevem Ren e colegas", "O estudo registra"). Sete trechos tinham mudado de sentido ou de grau de certeza e foram corrigidos:
  1. §23. Estava: "e emissão difusa em W4". Ficou: "e emissão alongada em W4". Motivo: o artigo diz que, em W4, a fonte de H "appears elongated" (p. 7 e p. 17); "difusa" é outra coisa.
  2. §19. Estava: "Para os autores, esse espectro íngreme é típico de núcleo ativo e traz a marca da emissão síncrotron". Ficou: "Para os autores, esse espectro íngreme é típico de núcleo ativo. É a marca da emissão síncrotron". Motivo: o artigo não fala em síncrotron (p. 4 e p. 15); a explicação é contexto da redação (seção 3) e não pode ficar atribuída aos autores.
  3. §41. Estava: "suas características no WISE apontam para uma *hot DOG* ainda desconhecida na literatura". Ficou: "sugerem uma possível *hot DOG* ainda desconhecida na literatura". Motivo: a fonte diz "suggest that it is a potential hot DOG previously unknown to the literature" (p. 16); "apontam para" endurecia o grau de certeza.
  4. §35. Estava: "Uma régua tão frouxa pouco diz sobre estrelas com o brilho e o ruído destas, e o grupo decidiu construir a sua". Ficou: "Uma régua tão frouxa não basta para separar o desvio normal do suspeito, e o grupo decidiu construir a sua". Motivo: a razão dada pelo artigo é a degenerescência causada pela faixa larga de Theissen e West, que a precisão do Gaia não resolve (p. 8); a escolha de estrelas com brilho e sinal parecidos é o remédio, não a razão.
  5. §14. Estava: "usava mapas a 100 µm do IRIS [...] para descartar contaminação". Ficou: "para atenuar a contaminação". Motivo: a fonte diz "to mitigate potential contamination" (p. 2); "descartar" sugeria eliminação.
  6. §6. Estava: "Corpo negro, na física, é um emissor ideal cujo brilho depende só da temperatura". Ficou: "cujo espectro depende só da temperatura". Motivo: contexto externo acrescentado na revisão; o brilho total depende também do tamanho do emissor.
  7. §50. Estava: "A caçada a engenheiros alienígenas acabou ajudando a catalogar uma classe rara de galáxias". Ficou: "acabou ajudando a localizar prováveis exemplares de uma classe rara de galáxias". Motivo: os contaminantes de B e C "ainda precisam de confirmação de sua natureza extragaláctica" (p. 16 e p. 19); B é "likely a hot DOG" e C, "a potential hot DOG".
  O resto da revisão manteve o sentido, inclusive "Ao que tudo indica, o calor extra vem de galáxias distantes" (§1), "encontrou sinais fortes" (§2), "na avaliação do grupo" (§41) e a datação "a primeira de 3 de julho de 2026" (§16).
- Auditoria da postagem curta e do kit. Conferidos contra a reportagem e o PDF todos os números, nomes, datas e citações de post-blog.md (nove candidatas e sete de 2024, de A a G; 5 milhões de estrelas; 300 parsecs e uns 980 anos-luz; 12 e 22 micrômetros; 100 a 300 K e −173 °C a 27 °C; sete autores; G derrubada em 2025, ano da publicação; manchas de 6 a 12 segundos de arco e a moeda a 930 e 460 metros; 0,1 segundo de arco do Gaia; 155 anãs de controle; fonte de rádio a uns 3 segundos de arco de B e α = 0,63 ± 0,11; 3,50 segundos de arco, 90% e 0,4 segundo de arco em C; 2,5 segundos de arco e α = 0,40 ± 0,35 em A; 144 *hot DOGs* de 2015 e 12 com rádio; sétima versão e mudança de E e F; GO 7199 com A, D e E e o MIRI) e de kit.json (título SEO, dois alternativos, linha fina, meta-descrição, chamada, manchete, três parágrafos do meta-texto e briefing). As duas citações da postagem são curtas e fiéis à p. 16 e à p. 19 e vêm com "escreveram os autores no artigo"; as aspas são curvas em todos os arquivos; a palavra-chave "esfera de Dyson" e as quatro secundárias estão na postagem; o estágio (publicado na MNRAS) está certo na linha da revista, e o "Saiba mais" leva ao DOI de fonte.json (https://doi.org/10.1093/mnras/stag1558); os marcadores [IMAGEM 1] a [IMAGEM 3] ficam antes dos parágrafos 1, 11 e 17, como no briefing. Nenhum título promete confirmação de esfera de Dyson; os termos técnicos da postagem (tecnoassinatura, anã M, excesso infravermelho, micrômetro, *hot DOG*, núcleo galáctico ativo, centroide, índice espectral, MIRI) são explicados na primeira vez. Uma correção no kit: no terceiro parágrafo do meta-texto, "o Webb vai observar A, D e E" passou a "o Webb deve observar A, D e E", porque o programa GO 7199 é descrito como "upcoming" (p. 16) e "ongoing" (p. 19), sem data de observação, e a reportagem diz que ele "prevê" essas imagens (pendência 5p). Nada mudou na postagem.
- Metadados. tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas, sem repetição; estimativa_palavras regravada de 6490 (número da revisão) para 6491, o do validador depois das correções desta auditoria; seo.contagem_palavras (826) e seo.contagem_paragrafos (18) iguais aos do validador; veiculo_curto ("MNRAS (publicado) · arXiv v7") e licenca_curta ("licença não exclusiva do arXiv; reprodução para fins jornalísticos") presentes em fonte.json; os 16 créditos trazem autores, ano, revista, identificador do arXiv e a condição de uso; nenhuma legenda cita figura pelo número do artigo (as mudanças da revisão nas legendas de fig01 a fig05 e fig11 são de forma e foram conferidas com as imagens); as 16 imagens não trazem metadados de texto. No editorial.json, o papel da fonte da revista dizia "a página da revista não foi aberta nesta etapa", anotação de trabalho; ficou "não foi aberta pela reportagem". Nenhum caminho de máquina, endereço de e-mail ou outra anotação de trabalho nos arquivos da pasta da matéria.
- Alterado por último. As sete correções da reportagem, a do meta-texto do kit e as duas do editorial.json, feitas nesta auditoria e conferidas contra o PDF, sem nova checagem independente. Depois delas, só esta seção 7 e o item 9 da seção 4.

Estado final: reportagem com 6.491 palavras, 50 parágrafos e 16 figuras; postagem curta com 826 palavras e 18 parágrafos no corpo, 845 contando intertítulo, linha da revista e "Saiba mais"; validar.py tudo: fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso.

Revisão final da edição: sete achados confirmados, reconferidos contra o PDF da sétima versão e a página do registro do arXiv; dois tratavam do "nenhum intruso" (linha fina e chamada) e dois da fonte de J (legenda de fig13 e §44), e cada troca entrou uma vez. (1) editorial.json, linha_fina: "em quatro, nenhum intruso apareceu" → "em quatro, nenhum intruso óbvio apareceu" (146 caracteres); chamada_redes: "Em outras quatro, nenhum intruso apareceu até agora." → "Em outras quatro, nenhum intruso óbvio apareceu até agora." (338 caracteres, três linhas). Motivo: D, E, F e I "still lack obvious signs of contamination" (resumo, p. 1), D tem uma galáxia de perfil REX na borda do perfil da estrela (seção 4.4, p. 13; seção 5.1.4, p. 18) e os autores suspeitam de AGNs silenciosos em rádio nas quatro (conclusões, p. 19); fica como na postagem e no §2. (2) post-blog.md, parágrafo 16: "A sétima versão do artigo corrigiu datas de observação, o que mudou as classificações de E e F" → "A sétima versão no repositório arXiv corrigiu datas de observação, mudando as classificações de E e F". Motivo: a correção é da v7 em relação às "earlier arXiv versions" (campo Comments do registro), e a postagem fecha com a revista sem citar o arXiv; o parágrafo passa de 48 para 47 palavras. (3) kit.json, seo.alternativos[1]: ‘fotobomba’ com aspas simples curvas → 'fotobomba' com aspas simples retas, como manda formatos.md, §9, para a analogia dos títulos SEO (decisão da coordenação); o registro acima de que "as aspas são curvas em todos os arquivos" vale agora para os textos, não para os títulos SEO. (4) figuras.json, fig13, legenda_pt: "uma seta vermelha aponta uma galáxia catalogada" → "uma seta vermelha aponta uma fonte catalogada, tipo galáxia" (98 palavras). Motivo: a legenda da Figure 13 diz "A nearby catalogued source" (p. 17), a seção 4.4 diz "an EXP profile source" (p. 15) e a seção 5.1.3, "galaxy-like source" (p. 17); o artigo trata J como caso ambíguo. (5) materia.md, §44: "Estrela, companheira e galáxia de perfil EXP" → "Estrela, companheira e fonte de perfil EXP, tipo galáxia"; "quanto da galáxia catalogada" → "quanto dessa fonte catalogada". Motivo: "the catalogued galaxy-like source" (seção 5.1.3, p. 17), a mesma forma do §34; o parágrafo passa de 127 para 129 palavras. (6) figuras.json, fig08, alt: "cada um com [...] cruzes verdes, marcadores vermelhos e setas vermelhas com números de catálogo" → "cada um com [...] cruzes verdes e marcadores vermelhos e, em quatro deles, setas vermelhas com nomes de catálogo". Motivo: na imagem só os quadros Ks de E, Ks e g de F e g de H têm seta, como lista a legenda da Figure 8 (p. 14), e dois dos rótulos são designações do VHS, não números. (7) Contagens do validador: editorial.json, estimativa_palavras de 6491 para 6493; kit.json, seo.contagem_palavras de 826 para 825 (seo.contagem_paragrafos segue 18). editorial.json e kit.json regravados com recuo de 2 espaços. Achados confirmados não aplicados: nenhum. As páginas geradas (index.html, kit.html e edicao-completa.html) ficam para a remontagem do site.

Estado final: reportagem com 6.493 palavras, 50 parágrafos e 16 figuras; postagem curta com 825 palavras e 18 parágrafos no corpo, 844 contando intertítulo, linha da revista e "Saiba mais"; validar.py tudo: fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso.
