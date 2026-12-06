# VERIFICAÇÃO — matéria 03 (orçamento de erros da espectroscopia do HWO) · edição de 6 de dezembro de 2026

Checagem adversarial feita em 6 de dezembro de 2026 contra o texto integral do preprint arXiv:2612.02525v1 (PDF de 30 páginas), a página do arXiv e o post do Astrobiology.com. "p. N" é a página N do PDF, que coincide com o número impresso no alto de cada página; a p. 1 não traz número impresso. A numeração de parágrafos é a da versão final da matéria (46 parágrafos, sem contar os marcadores de figura).

## 1. Quanto foi conferido

- materia.md: cerca de 320 afirmações conferidas, entre elas cerca de 230 números, unidades e incertezas, 22 citações diretas, cerca de 40 nomes próprios, instituições, datas e atribuições e cerca de 30 relações de causa e efeito e ressalvas.
- figuras.json: 2 legendas, 2 textos alternativos e 2 créditos, cerca de 20 afirmações.
- editorial.json: título, linha fina, chamada para redes, nível técnico e fontes, cerca de 15 afirmações.
- fonte.json: cerca de 12 metadados (autoria, afiliação, identificadores, datas, estágio, licença).
- Saldo: nenhum número da matéria diverge da fonte. Foram corrigidos 10 erros e imprecisões de redação (formulação conceitual, arredondamento, absolutos implícitos e uma contradição interna), feitas 5 suavizações, 5 acréscimos de completude, 3 acréscimos de contexto externo e 5 correções de metadados (figuras.json e editorial.json).
- Conferência independente: a partir das Eqs. (87)–(92) (p. 20), a checagem refez numericamente o experimento analítico do oxigênio e reproduziu v1 = 0,13613 e v2 = 0,15337, a matriz da Eq. (93), a profundidade máxima de 0,545, os erros-padrão 0,487, 0,613, 0,785, 0,480, 0,783, 0,224, 0,486 e 0,369, as frações 69,5%, 30,3%, 0,25% e 91,1% e as recuperações da Eq. (94), 39,09% e 65,28%. Os valores das simulações de Monte Carlo (medidos) foram conferidos contra o texto e as tabelas, não refeitos.
- Validadores, depois das correções: materia APROVADO (6.121 palavras, 46 parágrafos, 2 figuras, 0 erro, 0 aviso); editorial APROVADO (estimativa_palavras regravada para 6121); figuras APROVADO; fonte APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 1. Estava: "recebem, do planeta que acompanha a estrela, cerca de 141 elétrons cada uma." Ficou: "recebem, do planeta que acompanha a estrela, cerca de 141 elétrons cada uma, ou menos nas fatias em que o oxigênio, se existir, absorve parte da luz." Motivo: K = 141,08 é o número de elétrons por unidade de razão de fluxo F0; o espectro do planeta é fi(a) = 1 + 0,06xi − a·di, e no canal mais fundo da banda injetada sobra cerca de 46% desse valor (profundidade 0,545). p. 20.
2. Parágrafo 12. Estava: "à lista dos produtos numéricos que as ferramentas de planejamento da missão devem receber." Ficou: "à lista dos produtos numéricos que as ferramentas de tempo de exposição, de rendimento científico e de inferência atmosférica devem receber." Motivo: o quinto objetivo cita "exposure-time, yield, and retrieval tools"; as ferramentas de inferência atmosférica não são de planejamento. p. 2.
3. Parágrafo 15. Estava: "sobre o gabarito, nome dado na área à forma espectral esperada do sinal que se procura." Ficou: "sobre o gabarito, o *template* dos especialistas, isto é, a forma espectral esperada do sinal que se procura." Motivo: "gabarito" é tradução da reportagem para "template", não termo consagrado da área; a regra editorial pede o termo em inglês em itálico, explicado, na primeira ocorrência. p. 10.
4. Parágrafo 16. Estava: "Para cada visita importam a média e a variância de cada perturbação, obtidas de seu espectro de potência, que descreve quanto ela flutua em cada escala de tempo." Ficou: "Para cada visita importam a média e a variância de cada perturbação. O espectro de potência, que descreve quanto ela flutua em cada escala de tempo, fixa como as médias de uma visita e de outra se relacionam; para os termos que envolvem as variâncias, o artigo precisa também de um modelo estatístico e, no exemplo, adota a curva de sino." Motivo: "A power spectrum fixes second-order statistics. To predict covariances involving visit variances we also need a probability model or measured higher moments" (p. 12); o resumo fala em espectro de potência e "Gaussian finite-visit moments" (p. 1). A Eq. (49) dá Cov(ΔM) a partir do espectro; as Eqs. (50)–(52) usam momentos gaussianos.
5. Parágrafo 17. Estava: "têm período que, numa cavidade simples, varia por um fator de 1,49". Ficou: "têm período que, numa cavidade não dispersiva, em que o índice de refração não muda com a cor, varia por um fator de 1,49". Motivo: "In a nondispersive cavity the local wavelength period scales as λ²/d. Across a band from 0.9λc to 1.1λc it changes by a factor 1.49." p. 15.
6. Parágrafo 18. Estava: "A estrela varia, com manchas que alteram a profundidade de suas linhas." Ficou: "A estrela também varia: suas linhas mudam de profundidade, e manchas escuras e fáculas brilhantes deixam resíduos próprios." Motivo: a fonte lista separadamente "line-depth variability" e "low-rank residuals from spots/faculae"; não atribui a variação das linhas às manchas. p. 11.
7. Parágrafo 28. Estava: "com pesos de 0,13613 e 0,15337 fixados pela duração das visitas e pela correlação temporal da perturbação." Ficou: "com pesos de 0,13613 e 0,15337 fixados pela duração das visitas, pelo intervalo entre elas e pela correlação temporal da perturbação." Motivo: v1 = wᵀRw e v2 = 2wᵀ(R∘R)w dependem dos instantes amostrados, inclusive do intervalo de 12 horas ("retains the actual inter-visit correlation"). p. 20.
8. Parágrafo 32. Estava: "Mesmo no melhor caso, a banda seria identificada em menos de quatro de cada dez tentativas." Ficou: "Mesmo com a análise completa, a banda seria identificada em menos de quatro de cada dez tentativas." Motivo: os 38,39% valem para a configuração de base; a própria matéria mostra no parágrafo 34 que, com a perturbação reduzida à metade, a recuperação chega a 65,48%. "Melhor caso" contradizia o texto. p. 21.
9. Parágrafo 35. Estava: "as detecções passam de menos de quatro para quase sete em cada dez tentativas". Ficou: "as detecções passam de menos de quatro para mais de seis em cada dez tentativas". Motivo: 65,48% (65,5% no resumo) equivalem a 6,5 em cada dez; "quase sete" arredondava para cima. p. 1 e p. 21.
10. Parágrafo 41. Estava: "sejam avaliadas sem refazer a contabilidade." Ficou: "sejam avaliadas sem reinterpretar a contabilidade." Motivo: "without reinterpreting the bookkeeping itself". p. 24.

### Suavização

11. Parágrafo 3. Estava: "um conjunto de equações que liga cada tremor do observatório e cada imperfeição de calibração ao erro final". Ficou: "um conjunto de equações que liga os tremores do observatório e as imperfeições de calibração ao erro final". Motivo: afirmação absoluta; o resumo diz "connects observatory disturbances and instrument calibration to the covariance and mean bias", e o artigo registra efeitos que ficam fora do modelo (assimetria e intermitência das perturbações, p. 12). p. 1.
12. Parágrafo 13. Estava: "A observação de referência é a mais simples possível." Ficou: "A observação de referência é deliberadamente enxuta." Motivo: a fonte fala em "a reduced two-roll angular differential imaging (ADI) sequence"; o superlativo não tem respaldo. p. 2.
13. Parágrafo 18. Estava: "Um planeta com nuvens e em rotação muda seu brilho". Ficou: "Um planeta com nuvens e em rotação pode mudar seu brilho". Motivo: "can change its continuum and band depths". p. 11.
14. Parágrafo 19. Estava: "o que remove ruído largo e, com ele, informação sobre o raio do planeta, as nuvens e o albedo". Ficou: "o que remove ruído largo, mas pode levar junto informação sobre o raio do planeta, as nuvens e o albedo". Motivo: "Filtering can discard information on broad molecular bands, albedo and the continuum." p. 16.
15. Parágrafo 19. Estava: "Filtrar ajuda, admite o texto, quando os pesos são imprecisos". Ficou: "Filtrar pode ajudar, admite o texto, quando os pesos são imprecisos". Motivo: "Filtering can improve performance under an inaccurate weighting or a contaminating mean." p. 17.

### Completude

16. Parágrafos 21 e 22 (antes um parágrafo só, dividido porque passaria de 160 palavras). Estava: "Com isso, as cores acima de 969,6 nanômetros ficam inacessíveis. O canal de descoberta em 500 nanômetros…". Ficou: "Com isso, as cores acima de 969,6 nanômetros ficam inacessíveis. As contas supõem uma estrela de 5.772 kelvins, a temperatura efetiva do Sol, duas visitas de 48 horas e, em cada abertura, um vazamento estelar fixo de 2,35 vezes e um fundo de céu de uma vez o brilho do planeta. A escolha dos canais, lembra o texto, conversa com um estudo de Stark e colaboradores, de 2024, segundo o qual a descoberta perto de 500 nanômetros e a caracterização da água perto de 1 micrômetro eram favoráveis nas premissas de desempenho do LUVOIR-B […]", com o parágrafo 22 aberto por "Os números mostram o custo da geometria. O canal de descoberta em 500 nanômetros…". Motivo: premissas da Tabela IV e justificativa da escolha dos canais (Stark et al. 2024, ref. [18]). p. 19.
17. Parágrafo 36. Acrescentado: "depois de centrados, 17 espectros deixam no máximo 16 modos independentes para 29 canais." Motivo: dado concreto da fonte que explica por que a matriz não pode ser invertida. p. 22.
18. Parágrafo 39. Estava: "um giro de 10 graus desloca o planeta 0,523 elemento de resolução, menos que um elemento inteiro, e a referência pode subtrair parte do planeta." Ficou: "um giro de 10 graus desloca o planeta 0,523 elemento de resolução. Na imagem diferencial espectral, técnica alternativa que reescala as imagens de cada cor para alinhar os speckles, uma banda de 10% para cada lado do centro o desloca 0,606 elemento. Nos dois casos o deslocamento fica abaixo de um elemento inteiro, e a referência pode subtrair parte do planeta." Motivo: o dado de 0,606 estava no mesmo trecho da fonte e faltava. p. 26.
19. Parágrafo 42. Acrescentado: "Uma sequência prática de cinco passos começa por passar conjuntos de perturbações por simuladores do coronógrafo e do espectrógrafo, comparando o resultado com as fórmulas, e inclui confrontar inferências atmosféricas feitas com o contínuo preservado e com filtro passa-altas, sob as mesmas hipóteses de covariância." Motivo: roteiro de validação da fonte. p. 24.
20. Parágrafo 43 (separado do 42, que passaria de 185 palavras). Acrescentado: "Um contador ideal de fótons, que registra apenas se cada pixel recebeu ou não um evento em cada quadro, tem variância prevista de 3,733 em quarenta quadros, e a simulação dá 3,728. Para pesos de extração incertos, o traço da covariância previsto é 5,381, e o medido, 5,373. No teste de polarização, o coeficiente de fase calculado pela integração completa é 0,00408250 radiano, contra 0,00408248 da fórmula aproximada." Motivo: demais conferências numéricas da Seção XII.B. p. 25.

### Contexto externo acrescentado

21. Parágrafo 21: "5.772 kelvins, a temperatura efetiva do Sol". O número está na fonte (p. 19); a identificação como temperatura efetiva nominal do Sol é contexto (valor nominal adotado pela União Astronômica Internacional em 2015). Confiança alta.
22. Parágrafo 21: "LUVOIR-B, conceito de telescópio espacial de 8 metros avaliado para o levantamento decenal". A fonte só cita "LUVOIR-B performance assumptions" (p. 19); o diâmetro de 8 metros e o papel no decenal são contexto. Confiança alta.
23. Parágrafo 18: "manchas escuras e fáculas brilhantes" (a fonte diz "spots/faculae", p. 11; os adjetivos são explicação da reportagem). Confiança alta.

### Metadados

24. figuras.json, fig01, legenda_pt. Estava: "círculos com barras de erro mostram o espectro extraído de uma observação em dois giros". Ficou: "círculos com barras de erro mostram o espectro extraído de uma única observação simulada em dois giros, com a banda presente". Motivo: "Extracted flux ratios from one injected two-roll observation." p. 22.
25. figuras.json, fig01, legenda_pt. Estava: "a linha pontilhada marca o limiar de 1% de falsos alarmes." Ficou: "a linha pontilhada, em 2,35, marca o limiar de 1% de falsos alarmes." Motivo: "The dotted line marks the 99th percentile fitted to an independent null ensemble (za = 2.35)." p. 22.
26. editorial.json, fontes, papel do DOI. Estava: "DOI usado para conferir identificação, data de envio, licença e estágio de publicação". Ficou: "identificador permanente atribuído pelo arXiv ao preprint; conferido em 6 de dezembro de 2026, quando já levava à página do arXiv (a cópia da página consultada pela apuração ainda indicava registro pendente no DataCite)". Motivo: a página do arXiv salva na apuração dizia "pending registration"; a checagem confirmou que o DOI já redireciona para arxiv.org/abs/2612.02525. Data, licença e estágio vêm da página do arXiv, não do DOI.
27. editorial.json, fontes, papel do PDF. Estava: "fonte de todos os dados e citações". Ficou: "fonte de todos os dados do estudo e das citações". Motivo: a matéria também traz contexto externo (seção 3).
28. editorial.json, estimativa_palavras. Estava: 5774. Ficou: 6121 (contagem do validador após as correções).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados; conferidos por conhecimento de referência e, quando indicado, por busca):

1. Parágrafo 2: o JPL é administrado pelo Caltech para a NASA. Respaldado também pela afiliação (p. 1) e pelos agradecimentos ("under a contract with the National Aeronautics and Space Administration", p. 28).
2. Parágrafo 2: Turyshev é conhecido pelos estudos da anomalia das sondas Pioneer e pela proposta de usar o Sol como lente gravitacional. Confirmado por busca (artigos com V. Toth de 2009 e 2012 sobre a origem térmica da anomalia; estudos de conceito de missão à lente gravitacional solar de 2017 a 2022).
3. Parágrafo 3: Astro2020 publicado em 2021 pelas Academias Nacionais; recomendação de telescópio de cerca de 6 metros, sensível ao infravermelho, ao visível e ao ultravioleta. O ano de 2021 consta da ref. [1] do artigo (p. 29); a recomendação foi confirmada por busca.
4. Parágrafo 4: planetas como a Terra não emitem luz visível própria; a luz refletida atravessa a atmosfera duas vezes; 760 nm fica na fronteira vermelha da visão humana.
5. Parágrafo 5: Bernard Lyot inventou o coronógrafo no início da década de 1930 para observar a coroa solar fora dos eclipses.
6. Parágrafos 1 e 6: 10 parsecs equivalem a 32,6 anos-luz; a moeda de 1 real tem 27 milímetros de diâmetro.
7. Parágrafo 7: speckles, frente de onda, picômetro como trilionésimo de metro e átomo com diâmetro da ordem de 100 picômetros. Que as deformações relevantes "se medem em picômetros" tem respaldo parcial na Tabela I, que lista o erro de frente de onda em "pm or nm" (p. 3).
8. Parágrafos 9 e 10: orçamento de erros como prática de engenharia de sistemas; definições de variância, covariância e viés.
9. Parágrafo 11: o Nancy Grace Roman é telescópio espacial da NASA.
10. Parágrafo 18: EPOXI é missão da NASA (a ref. [24] do artigo cita observações da Terra pela EPOXI, p. 30); luz zodiacal e exozodiacal.
11. Parágrafo 23: Fraunhofer catalogou as linhas escuras do espectro solar no início do século XIX e deu a letra A à do vermelho mais profundo; a banda se forma no O₂ da atmosfera terrestre; o O₂ da Terra é mantido pela fotossíntese e pode, em certas condições, ter origem não biológica.
12. Parágrafo 21: 5.772 K como temperatura efetiva do Sol; LUVOIR-B com 8 metros (itens 21 e 22 da seção 2).

Confiança média (confirmados apenas por resumo de busca; ver pendências):

13. Parágrafo 3: "A NASA lhe deu o nome atual em 2023." A busca mostrou o nome em uso em sessões da reunião de janeiro de 2023 da Sociedade Astronômica Americana, mas não um registro formal da data do batismo.
14. Parágrafo 3: "A construção ainda não foi aprovada, e o lançamento é almejado para a década de 2040." A busca indicou o projeto em fase de maturação tecnológica (programa GOMaP da NASA, escritório de projeto criado em 2024), sem aprovação formal de construção, e fontes de divulgação citam lançamento na primeira metade ou em meados da década de 2040.
15. Parágrafo 3: meta de cerca de 25 planetas potencialmente habitáveis. Confirmada por resumo de busca (apresentação do programa de exoplanetas da NASA que fala em "~25 atmospheric spectra").

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: nome do HWO em 2023, situação do projeto (não aprovado para construção) e lançamento na década de 2040, e a meta de cerca de 25 planetas (parágrafo 3). Convém conferir no relatório Astro2020 e na página oficial do HWO na NASA antes de publicar.
2. Leituras de gráfico (Figura 1, p. 22), não escritas no texto da fonte: no parágrafo 29, "barras de erro maiores perto de 760 nanômetros", "a ligação se intensifica numa cruz centrada no vale do oxigênio" e "se sobrepõem em boa parte"; na legenda da fig01, "a mancha escura perto de 760 nanômetros". Na imagem, a cruz de correlação mais forte fica centrada perto de 762 nm, onde o artigo pôs o pico da resposta cromática (Eq. 89). São leituras aproximadas da reportagem.
3. Inconsistências da própria fonte, nenhuma afetando a matéria: (a) a página do arXiv diz "7 tables", o PDF traz oito (Tabelas I a VIII); (b) há quatro pares de taxas de recuperação, de procedimentos diferentes (38,39% e 67,66%; 39,09% e 65,28%; 38,83% e 65,48%; 38,8% e 65,5% no resumo), e a matéria usa a conferência de 160.000 simulações, citando as demais com a origem; (c) a recuperação do modo ajustado aparece como 27,6% (contagens, Tabela V) e 27,8% (modelo gaussiano, Tabela VI); (d) o limiar é 2,348 na Tabela V e "za = 2.35" na figura; (e) movimento orbital de "about 7.7 mas" em 108 h (p. 20) e de 7,17 mas em 100 h (p. 26), valores coerentes entre si; (f) "about 70%" (p. 27) para os 69,5% da p. 21.
4. Estágio de publicação: preprint arXiv:2612.02525v1, sem revisão por pares, sem periódico, submissão ou aceite indicados. Em 6 de dezembro de 2026 não havia v2 (o endereço da v2 respondeu "não encontrado"). Os números podem mudar numa nova versão. O PDF é datado de 20 de novembro de 2026; o envio ao arXiv é de 1 de dezembro de 2026 (05:47:52 UTC).
5. Licença e direitos da fig01: licença não exclusiva de distribuição do arXiv 1.0, que não é Creative Commons. O PDF registra "© 2026. California Institute of Technology. Government sponsorship acknowledged." (p. 28). O crédito segue a ficha ("direitos reservados ao autor"); cabe ao editor decidir se a titularidade deve aparecer como do Caltech e se a reprodução para fins jornalísticos está coberta.
6. Direitos da fig02: o crédito "STScI e NASA GSFC (simulação), via NASA Science · uso livre com crédito" segue a ficha e a nota que acompanha o arquivo; a página de origem no site NASA Science não pôde ser aberta nesta checagem, então crédito e termos de uso não foram conferidos na origem.
7. Inferências da redação, sem frase correspondente na fonte: "É um caso desfavorável montado para o teste" (parágrafo 27); "Pareceria que a óptica pesa pouco" (parágrafo 33); "nenhum deles se refere a um instrumento escolhido" (parágrafo 44, leitura do resumo, que diz que os valores descrevem o substituto de atmosfera, a resposta óptica e a sequência prescritos); "Se a tese resistir à revisão e aos dados, escolhas como a resolução do espectrógrafo e a estabilidade exigida da óptica poderão passar por contas desse tipo" (parágrafo 45); as analogias dos termômetros (parágrafo 10) e da mancha na lente (parágrafo 13); e os valores marcados como "pelas contas da reportagem" (parágrafos 1, 6, 26, 28 e 30), refeitos na seção 5.
8. Código e dados: o artigo cita simulation.py, a semente 270954 e "accompanying data/code" (p. 20, 22 e 23), mas não informa endereço; a página do arXiv não lista arquivos auxiliares. A matéria já diz que o local não é informado; não afirmar que o código é público.
9. Endereços que não abriram: a página do Habitable Worlds Observatory no site NASA Science (bloqueada pela rede desta sessão). O DOI 10.48550/arXiv.2612.02525 abriu e redireciona para a página do arXiv.
10. Versão conferida: arXiv:2612.02525v1, PDF de 30 páginas (texto nas p. 1–28, Apêndice A nas p. 28–29, referências nas p. 29–30), com uma figura (p. 22) e oito tabelas.

## 5. Contas refeitas

1. Distância: 10 parsecs × 3,2616 anos-luz por parsec = 32,6 anos-luz.
2. Taxa de elétrons: 1,10 × 10⁶ fótons/(m²·s·nm) × π × (3 m)² = 28,274 m² × 0,70 × 0,15 × 2,5 nm = 8,1642 × 10⁶ elétrons por segundo, por canal e por unidade de razão de fluxo (confere com a p. 20).
3. Elétrons por visita: 8,1642 × 10⁶ × 10⁻¹⁰ × 48 h × 3.600 s/h = 8,1642 × 10⁻⁴ × 172.800 = 141,08.
4. Um elétron a cada vinte minutos: 48 h = 2.880 minutos; 2.880 ÷ 141,08 = 20,4 minutos.
5. Duração da sequência: 48 h + 12 h + 48 h = 108 h = 4,5 dias.
6. Contraste: 10⁻¹⁰ = um para dez bilhões; 10¹⁰ s ÷ 31.557.600 s por ano = 316,9 anos, "cerca de 317 anos".
7. Ângulo: 100 milissegundos de arco = 0,1 segundo de arco; 1 grau = 3.600 segundos de arco, logo 3.600 ÷ 0,1 = 36.000 vezes menor que um grau.
8. Moeda de 1 real: 0,1 segundo de arco = 0,1 ÷ 206.265 = 4,848 × 10⁻⁷ radiano; 0,027 m ÷ 4,848 × 10⁻⁷ = 55.700 m, cerca de 56 quilômetros.
9. Limite de difração: λ/D = 760 × 10⁻⁹ m ÷ 6 m = 1,267 × 10⁻⁷ rad = 26,13 milissegundos de arco; 100 ÷ 26,13 = 3,83 (confere com a p. 19).
10. Corte do coronógrafo: λ = θD/3 = 4,848 × 10⁻⁷ × 6 ÷ 3 = 9,696 × 10⁻⁷ m = 969,6 nm.
11. Fração da banda larga de 1.000 nm: banda de 900 a 1.100 nm; (969,6 − 900) ÷ 200 = 0,348 = 34,8%.
12. Ruído de fótons no canal do oxigênio: 10¹² × 10⁻¹⁰ × √{[1 + 2 × (2,35 + 1)] ÷ (2 × 141,08)} = 100 × √(7,7 ÷ 282,16) = 16,52 partes por trilhão; a Terra vale 10⁻¹⁰ = 100 × 10⁻¹².
13. Poder de resolução: 760 ÷ 2,5 = 304.
14. Landman et al.: 1.200 K − 273,15 = 926,85 °C, "cerca de 930 graus Celsius".
15. Franjas: (1,1 ÷ 0,9)² = 1,494, "fator de 1,49".
16. Inclinação do contínuo: xi = (λi − 760)/35 vale −1 em 725 nm e +1 em 795 nm; 1 ± 0,06 = 0,94 e 1,06, "6% abaixo… e 6% acima".
17. Profundidade da banda: soma das três gaussianas convolvida com a função de espalhamento de largura a meia altura de 2,5 nm e média sobre canais de 2,5 nm dá máximo de 0,5448, "0,545".
18. Movimento orbital: circunferência aparente 2π × 100 = 628,3 milissegundos de arco por ano; 108 h ÷ 8.766 h × 628,3 = 7,74 ("cerca de 7,7"); 100 h dá 7,17 (p. 26).
19. Elétrons da estrela: vazamento sem perturbação 0,35 + (√2)² = 2,35; na abertura do planeta, 2,35 ÷ (1 + 2,35 + 1) = 54%, "mais da metade" (e mais ainda com a perturbação, que soma |J|² ao vazamento médio).
20. Pesos ópticos: com w = ±1/96 nas horas 0–47 (visita A) e 60–107 (visita B) e R = exp(−|Δt|/8 h), wᵀRw = 0,13613 e 2wᵀ(R∘R)w = 0,15337.
21. Incertezas da Eq. (93): √(14,35 × 10⁻²²) = 3,79 × 10⁻¹¹ = 0,38 F0; √(23,09 × 10⁻²²) = 0,48 F0; √(26,16 × 10⁻²²) = 0,51 F0. Correlações: 15,35 ÷ (3,788 × 4,805) = 0,84; 21,80 ÷ (4,805 × 5,115) = 0,89.
22. Ganho com a covariância completa: 1 − 0,487 ÷ 0,785 = 0,380, "38%".
23. Subestimativa com pesos diagonais: 0,613 ÷ 0,785 = 0,781, ou seja, a incerteza declarada fica 21,9% abaixo da real, "22%".
24. Falsos alarmes com pesos diagonais: 3,35% ÷ 1% = 3,35 vezes, "mais que o triplo".
25. Significância formal: 1 ÷ 0,487 = 2,05.
26. Redução à metade do RMS: 1 − 0,369 ÷ 0,487 = 0,242, "24%"; parcelas linear e quadrática caem por 2² = 4 e 2⁴ = 16.
27. Recuperação de 65,48%: 6,5 em cada dez, "mais de seis em cada dez" (correção 9); 38,83%: 3,9 em cada dez, "menos de quatro".
28. Limiar de 1%: 1.600 ÷ 160.000 = 1%.
29. Ganho conservado com 17 referências: (0,785 − 0,729) ÷ (0,785 − 0,487) = 0,056 ÷ 0,298 = 18,8%, "19%"; (0,785 − 0,574) ÷ 0,298 = 70,8%, "71%".
30. Falsos alarmes com 12 referências: 114 ÷ 120.000 = 0,095%, "perto de uma em mil".
31. Posições no anel: ⌊2π × 3⌋ = ⌊18,85⌋ = 18; menos o alvo, 17.
32. Cauda de cinco sigmas unilateral: P(Z > 5) = 2,87 × 10⁻⁷.
33. Deslocamentos: giro de 10 graus a 3 λ/D, 2 × 3 × sen(5°) = 0,523; banda de ±10%, 3 × |1/0,9 − 1/1,1| = 0,606.
34. Soma de contagens em n giros: n × [3 + (1 + 1/(n − 1)) × (6 + 4 + 0,5)]; n = 2 dá 2 × 24 = 48,00; n = 3 dá 3 × 18,75 = 56,25; n = 5 dá 5 × 16,125 = 80,625.
35. Exemplo de dois canais: com m = u + 0,6v e C = 100uuᵀ + vvᵀ, a ponderação ótima dá 1/100 + 0,36 = 0,370; a projeção em v dá 0,6² = 0,360; a ponderação diagonal dá (mᵀm)² ÷ (mᵀCm) = 1,36² ÷ 100,36 = 0,0184.
36. Fraunhofer: catálogo de 1814–1815 até 2026, cerca de 212 anos, "dois séculos".

## 6. Figuras

- fig01 (FIG. 1 do artigo, p. 22). A imagem foi comparada com a página 22 do PDF: recorte completo dos três painéis, eixos, barra de tons e legenda de símbolos legíveis, nada cortado. A legenda em português foi conferida contra a legenda original e a imagem: painel (a) com uma única observação injetada, barras de erro e curvas sem banda (tracejada) e com banda (cheia), correto; painel (b) com as correlações entre os 29 canais em escala de 0 a 1, fundo de correlação moderada e cruz mais escura no vale do oxigênio, correto (ver pendência 2 sobre o centro em cerca de 762 nm); painel (c) com histogramas sem banda (tracejado) e com banda (cheio) e limiar pontilhado no percentil 99, em 2,35, correto. Duas correções de precisão (itens 24 e 25). A legenda não cita outra figura pelo número. Crédito no formato da ficha. Texto alternativo confere com a imagem. O marcador [[FIGURA:fig01]] fica entre o parágrafo 28 (fórmula da covariância e correlações de 0,84 e 0,89) e o parágrafo 29 (que descreve os três painéis): posição correta, mantida.
- fig02 (imagem de apoio do site NASA Science, 630 × 334 pixels, sem ampliação). A imagem mostra centro escurecido com halo colorido, órbitas em elipses finas, pontos de planetas e uma seta com o rótulo "Earth 2.0", como descrevem a legenda e o texto alternativo. A legenda deixa claro que é uma simulação, situa o sistema a 30 anos-luz, como a legenda original, e diz que a imagem não faz parte do artigo de Turyshev. Crédito no formato da ficha (ver pendência 6). Nenhuma correção. O marcador [[FIGURA:fig02]] fica depois do parágrafo 5, que explica o coronógrafo e descreve essa simulação, dentro do trecho que apresenta o que o HWO pretende fazer (parágrafos 3 a 5), 23 parágrafos antes da figura do artigo: posição correta, mantida.
