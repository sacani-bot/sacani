# VERIFICAÇÃO — matéria 05 (balão EXCITE pronto na Antártida) · edição de 14 de dezembro de 2026

Checagem feita em 16 de dezembro de 2026 contra o texto da NASA "NASA's EXCITE Balloon Mission Ready for Antarctic Flight" (9 de dezembro de 2026, versão atualizada em 11 de dezembro), a republicação do Astrobiology.com (14 de dezembro), o artigo técnico da equipe no arXiv (2602.04840, versão 3, de 24 de junho de 2026) e as páginas oficiais de apuração (blog de balões da NASA de 9/12/2026 e índice do blog, SVS de 15/9/2026, textos da NASA de 22/8/2024 e 27/11/2023, SVS de 25/11/2024, página da missão); "p. 1" indica a página única de cada texto da web (sem outra indicação, o texto da NASA de 9/12/2026), e no artigo do arXiv a referência é a seção.

## 1. Quanto foi conferido

- materia.md: cerca de 245 afirmações (cerca de 200 números, datas e unidades, 11 citações diretas, nomes, cargos, instituições, atribuições e relações de causa).
- figuras.json: cerca de 32 afirmações (legendas, créditos, anos, textos alternativos, comparados com as quatro imagens).
- editorial.json e fonte.json: cerca de 30 afirmações (título, linha fina, chamada, autoria, datas, endereços e papéis das fontes).
- Total aproximado: 307 afirmações.
- Saldo: 10 erros e imprecisões corrigidos, 1 suavização, 2 acréscimos de completude, 2 correções de metadados. Nenhuma citação direta precisou de correção: as 11 são traduções fiéis de frases do texto de 2026.
- Validadores (materia, editorial, figuras): APROVADO nos três, sem erros nem avisos; 5.626 palavras, 43 parágrafos (estimativa_palavras regravada em editorial.json).

## 2. Correções (como estava → como ficou)

Erros e imprecisões

1. Parágrafo 69. Estava: "As primeiras descrições do conceito saíram em 2019, no Journal of Astronomical Instrumentation, e em 2022, nos anais da SPIE". Ficou: "Entre as descrições do conceito citadas no artigo, a mais antiga saiu em 2018, nos anais da SPIE [...], e outras vieram em 2019, no Journal of Astronomical Instrumentation, e em 2022, de novo na SPIE." Motivo: o artigo cita, entre as referências da introdução, Tucker et al. (2018), SPIE vol. 10702, anterior a 2019; não há como afirmar que 2019 foi a primeira (artigo, seção I e lista de referências [44], [45], [51], [65]).
2. Parágrafo 47. Estava: "mais de quatro vezes a altitude de cruzeiro dos aviões comerciais, que voam a uns 10 a 12 quilômetros." Ficou: "mais de quatro vezes a altitude típica de cruzeiro dos aviões comerciais, conta que supõe jatos a uns 10 quilômetros de altura." Motivo: contradição interna; 40 km é só 3,3 vezes 12 km. A comparação do infográfico só fecha para cruzeiro de até uns 10 km (infográfico, p. 1; conta no item 5.16).
3. Parágrafo 77. Estava: "a equipe incluiu três sensores solares". Ficou: "a equipe preparou três sensores solares [...] e que, segundo o artigo, seriam integrados à carga antes do voo científico." Motivo: o artigo diz que os sensores foram testados no nível de componente e "will be integrated with the payload before the science flight" (artigo, seção V.4).
4. Parágrafo 77. Estava: "O artigo termina com uma frase de calendário, segundo a qual a equipe se preparava...". Ficou: "Na conclusão, o artigo registra que a equipe se preparava...". Motivo: a frase sobre o voo de 2026–2027 abre o último parágrafo; o artigo termina com outras duas frases (artigo, seção VI).
5. Parágrafo 33. Estava: "O Hubble, com a câmera WFC3, cobre só a faixa de 1,1 a 1,7 micrômetro". Ficou: "Nas curvas de fase do Hubble, feitas com a câmera WFC3, a cobertura se limita à faixa de 1,1 a 1,7 micrômetro [...], segundo o artigo." Motivo: o limite de 1,1–1,7 µm vale para os dados de curva de fase (espectroscopia no infravermelho) citados pelo artigo, não para a câmera inteira, que também opera no ultravioleta e no visível (artigo, seção II).
6. Parágrafo 31. Estava: "quase quatro dias de calendário". Ficou: "quase quatro dias de ocupação do telescópio". Motivo: as 60 órbitas do Hubble somam cerca de 95 horas de uso do telescópio, divididas em visitas; não foram quatro dias corridos (artigo, seção II; conta no item 5.12).
7. Parágrafo 53. Estava: "distingue diferenças de 1% a 2% no comprimento de onda". Ficou: "distingue diferenças de pouco mais de 1% a 2% no comprimento de onda". Motivo: o artigo dá R = 80 a 1 µm (1,25%) e R ≥ 50 no resto (até 2%) (artigo, seção III.4; conta no item 5.19).
8. Parágrafo 41. Estava: "presos a um longo cabo com um paraquedas de recuperação no meio". Ficou: "com um paraquedas de recuperação no trecho de baixo". Motivo: no infográfico, o paraquedas aparece perto da ponta inferior do cabo, logo acima da carga, não no meio (infográfico, p. 1).
9. Parágrafo 71. Estava: "por volta das 10h30 e ficou cerca de cinco horas". Ficou: "por volta das 10h30 no horário local e ficou". Motivo: a frase anterior dá horário local e de Brasília; 10h30 é horário local (MDT) (artigo, seção V.3).
10. Parágrafo 5. Estava: "numa versão sem os trechos sobre os planetas que a missão quer estudar e sobre a vantagem de observar perto do polo". Ficou: "numa versão sem cinco parágrafos do original, os que tratam dos planetas que a missão quer estudar, da técnica de observação, da falta de tempo nos telescópios espaciais e da vantagem de observar perto do polo, trechos que esta reportagem recupera." Motivo: o Astrobiology.com omitiu os parágrafos 4 a 8 do original, não só dois assuntos (comparação do texto da NASA, p. 1, com a republicação, p. 1).

Suavização

11. Parágrafo 73. Estava: "Sem ela, não dava para mirar os alvos escolhidos de antemão". Ficou: "Sem ela, ficou difícil mirar os alvos escolhidos de antemão". Motivo: o artigo diz que a perda da bússola "hindered our ability to track on pre-assigned sky targets", isto é, dificultou (artigo, seção V.3.1).

Completude

12. Parágrafo 87. Acrescentado o papel da Peraton: "opera a CSBF e cuida do planejamento das missões, dos serviços de engenharia e das operações de campo do programa". Motivo: dado do texto de origem que faltava (texto da NASA, p. 1, último parágrafo).
13. Parágrafo 15. Acrescentado o estágio de publicação do artigo técnico: "Revisado em junho, ele foi aceito pela revista Review of Scientific Instruments, e o DOI já leva à revista." Motivo: o registro do arXiv dá o artigo como aceito na Review of Scientific Instruments (DOI 10.1063/5.0326026, v3 de 24 de junho de 2026), e o DOI redireciona para a página da revista (volume 97, número 7, artigo 074504) (arXiv, p. 1; doi.org, consultado em 16/12/2026).

Contexto externo acrescentado

Nenhum contexto externo novo foi acrescentado nesta etapa.

Metadados

14. figuras.json, fig03, legenda_pt. Estava: legenda sem data da foto. Ficou: acrescentado "em foto de arquivo feita em 2024 e já publicada pela NASA antes do voo de teste daquele ano". Motivo: o arquivo da NASA de 2026 (EXCITE_Detector-15, série do SVS de 2024) é a mesma imagem do texto de 22 de agosto de 2024 (excite-detector-15.jpg), e os metadados do arquivo indicam 17 de julho de 2024; sem a data, a legenda sugeriria foto recente (texto da NASA de 2026, p. 1; texto da NASA de 2024, p. 1).
15. editorial.json. Estava: "estimativa_palavras": 5529. Ficou: 5626, número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados, conferidos por conhecimento de referência; não foi usada busca na web)
- 51 Pegasi b anunciado em 1995 por Michel Mayor e Didier Queloz, Nobel de Física de 2019, órbita de cerca de 4,2 dias.
- 0,1 UA ≈ 15 milhões de km; Mercúrio a cerca de 0,39 UA; acoplamento de maré da Lua com a Terra.
- Hubble: NASA e ESA, lançado em 1990, espelho de 2,4 m, configuração Ritchey-Chrétien, órbita de cerca de 95 minutos; Webb: lançado em 25 de dezembro de 2021 pela NASA com a ESA e a agência canadense, espelho de 6,5 m; Spitzer desligado em janeiro de 2020.
- NIRSpec: um dos quatro instrumentos científicos do Webb, construído pela ESA, com detectores fornecidos pelo Goddard.
- Nitrogênio líquido ferve a −196 °C; escala kelvin a partir do zero absoluto; escala de magnitudes invertida; µm = milésima parte do milímetro; mícron = micrômetro.
- McMurdo: maior base americana na Antártida, no extremo sul da Ilha de Ross, a uns 78° S; Sol que não se põe em dezembro nessa latitude; estrelas circumpolares (cálculo no item 5.15).
- Moeda de 25 centavos de dólar com 24,3 mm; moeda de 1 real com 27 mm; campo de futebol com as medidas recomendadas pela Fifa, 105 m.
- Vapor d'água e gás carbônico da baixa atmosfera absorvem faixas do infravermelho; a 40 km o céu é muito mais escuro que visto do solo.
- Grande Carro como asterismo da Ursa Maior.

Confiança média (generalizações ou convenções da redação)
- Circulação da estratosfera em torno do continente no verão austral, que faz o balão circular sobre a Antártida (coerente com o infográfico da NASA, "circular winds confine its drift").
- Piscina olímpica de 2.500 m³ (50 × 25 × 2 m, profundidade mínima) para a comparação de volume.
- Altitude de cruzeiro de uns 10 km para a comparação do infográfico.
- "Prédio de 80 andares" para os 261 m do balão no lançamento (cerca de 3,3 m por andar).
- Instrumentos de balão costumam ser recuperados depois do voo; técnicas aplicadas a júpiteres quentes são parentes das usadas em planetas menores.

## 4. Pendências para o editor humano

1. Exemplo de WASP-43b. O texto da NASA (já em 2024) fala em 60 horas de Hubble, 46 de Spitzer e "dia de 22 horas"; o artigo da equipe dá 19,5 horas de período, cerca de 60 órbitas do Hubble para três órbitas do planeta, e atribui 46 h de Hubble + 30 h de Spitzer a WASP-103b e 22,5 h a WASP-18b. A matéria mostra as duas versões e diz "ao que parece" que a NASA misturou dados; é inferência da redação.
2. Voo de 2024. A NASA e Nagler o chamam de bem-sucedido; o artigo diz que os problemas de controle de atitude impediram medir o espectro de uma estrela. A matéria registra os dois lados.
3. Temperatura do detector: −210 °C (cerca de 63 K) no texto da NASA × cerca de 50 K de projeto, abaixo de 57,5 K no voo e 55 K no resumo do artigo. A matéria explica a diferença.
4. Faixa espectral: 1 a 4 µm (legenda da NASA) × 0,8 a 3,5 µm (artigo). A matéria dá as duas.
5. Detector da foto (fig03): a imagem é de julho de 2024 (metadados do arquivo); no voo de teste de 2024 a equipe usou uma unidade de engenharia, e no voo científico usará um H2RG candidato a voo. Não se sabe qual peça aparece na foto; a matéria diz isso.
6. Estágio de publicação do artigo técnico: arXiv v3 aceito na Review of Scientific Instruments; o DOI redireciona para a página da revista (vol. 97, n. 7, artigo 074504), que não foi aberta, e a consulta ao Crossref foi recusada pela rede. Conferir data de publicação e se a versão publicada mudou algum número.
7. Situação do lançamento: até a consulta de 16 de dezembro, o blog de balões da NASA não registrava o lançamento; o site da CSBF não foi aberto. Se o balão decolar antes da publicação, a matéria precisa de atualização (abertura, parágrafos 3, 5, 9 e 93).
8. Inconsistência interna do artigo: o rastreamento de estrelas no voo de 2024 durou "only a few minutes" (seção V.3.1) e "~30 minute durations" (seção VI). A matéria diz "por pouco tempo".
9. Local do pouso em 2024: "south of Holbrook, Arizona" (SVS 2024) × "Fort Apache Reservation near Show Low, Arizona" (artigo). A matéria diz só "numa encosta íngreme no Arizona".
10. Recorde de duração (não usado na matéria): 58 dias no artigo × 57 dias, 7 horas e 38 minutos do GUSTO (NASA, 2023/2024).
11. Licença e créditos: imagens da NASA, em domínio público, de uso livre com crédito. Créditos conferidos com as legendas originais: fig01 NASA/Kyle Helson, fig02 NASA/Scott Wiessinger, fig03 NASA/Sophia Roberts, fig04 NASA/Scott Wiessinger. O ano do crédito da fig03 é 2024 (data da foto), e não 2026 como no modelo da ficha; decidir se o padrão da casa é o ano da foto ou o da divulgação.
12. Inferências da redação a conferir: a carga no gelo é a mesma recuperada em 2024 (apoiada nas reformas descritas no artigo, que incluem limpeza dos espelhos usados no voo); "daí a diferença de vocabulário" entre "perto de McMurdo" e "ao redor do Polo Sul"; jatos a uns 10 km na comparação do infográfico.
13. Contexto confirmado só por conhecimento de referência: a sessão não usou ferramenta de busca na web; os itens da seção 3 são fatos consolidados.
14. Endereços que não abriram ou não foram abertos: site da CSBF (csbf.nasa.gov), não aberto; páginas de etiqueta e de busca do Astrobiology.com (erro 403 do servidor, segundo o dossiê); API do Crossref (recusada pela rede); página da revista na AIP (não tentada).
15. Versões conferidas: texto da NASA atualizado em 11 de dezembro de 2026; republicação do Astrobiology.com de 14 de dezembro de 2026; arXiv 2602.04840v3 (24 de junho de 2026); página da missão atualizada em 15 de dezembro de 2026; índice do blog de balões consultado em 16 de dezembro de 2026.
16. Nenhum valor da matéria foi lido em gráfico: os números do infográfico (261 m, 140 m, 1.500 kg, 105 km, 132 mil pés) estão escritos na própria imagem.

## 5. Contas refeitas

1. 132.000 pés × 0,3048 = 40.234 m ≈ 40 km (texto: "cerca de 40 quilômetros"). Confere.
2. 130.000 pés × 0,3048 = 39.624 m ≈ 39,6 km, coerente com a média de 39,75 km do artigo.
3. 856 pés × 0,3048 = 260,9 m ≈ 261 m; 555 pés × 0,3048 = 169,2 m; 261 ÷ 169 = 1,54, "cerca de uma vez e meia". Confere.
4. 460 pés × 0,3048 = 140,2 m; maior que os 105 m de um campo da Fifa. Confere.
5. 3.300 libras × 0,4536 = 1.497 kg ≈ 1.500 kg. Confere.
6. −350 °F: (−350 − 32) × 5/9 = −212,2 °C; a NASA arredonda para −210 °C; −210 °C + 273,15 = 63 K.
7. 50 K − 273,15 = −223,15 °C ≈ −223 °C; nitrogênio líquido, 77 K = −196 °C. Confere.
8. 1.000 K − 273,15 = 726,85 °C ≈ 730 °C; 4.000 K − 273,15 = 3.726,85 °C ≈ 3.730 °C. Confere.
9. 0,1 UA × 149,6 milhões de km = 14,96 milhões de km ≈ 15 milhões; 0,387 ÷ 0,1 = 3,87, "quase quatro vezes". Confere.
10. Razão estrela/planeta no eclipse: 1.000.000 ÷ 3.000 = 333 (≈ 330) e 1.000.000 ÷ 200 = 5.000. Confere.
11. Ruído de 40 ppm: 40 × 10⁻⁶ × 1.000 m = 0,04 m = 4 cm numa torre de 1 km. Confere.
12. 60 órbitas do Hubble × 95 min = 5.700 min = 95 h = 3,96 dias, "quase quatro dias de ocupação do telescópio"; WASP-43b, 19,5 h, ano menor que um dia. Confere.
13. 50 milissegundos de arco: 1 grau = 3.600" = 3.600.000 mas; 50 ÷ 3.600.000 = 1/72.000 de grau. Confere.
14. Moeda de 25 centavos (24,26 mm) a 104 km: 0,02426 ÷ 104.000 = 2,333 × 10⁻⁷ rad × 206.265 = 0,0481" ≈ 48 mas. Moeda de 1 real (27 mm) com 50 mas: 0,027 ÷ (0,05 ÷ 206.265) = 111,4 km, "uns 110 km". 65 milhas × 1,6093 = 104,6 km (texto: 104; infográfico: 105). Confere.
15. Estrelas circumpolares em McMurdo (77,85° S): declinação mais ao sul que −(90 − 77,85) = −12,15°; fração do hemisfério sul celeste = 1 − sen(12,15°) = 0,79, "a maior parte". Confere.
16. Altitude de cruzeiro: 132.000 ÷ 4 = 33.000 pés = 10,06 km; 40 ÷ 12 = 3,3 e 40 ÷ 10,7 = 3,7. A frase "mais de quatro vezes" só vale para cruzeiro de até uns 10 km (correção 2).
17. Volume do balão de 2024: 39.000.000 pés³ × 0,028317 = 1.104.357 m³ ≈ 1,1 milhão de m³; ÷ 2.500 m³ (piscina olímpica de 50 × 25 × 2 m) = 442, "umas 440". Confere.
18. Volume de dados: 350 MB/h × 24 h × 60 dias = 504.000 MB ≈ 504 GB, "pouco mais de 500 GB". Confere.
19. Resolução espectral: R = 80 → 1/80 = 1,25%; R ≥ 50 → no máximo 1/50 = 2% (correção 7).
20. Lançamento de 2024: 7h22 MDT (UTC−6) = 13h22 UTC = 10h22 em Brasília (UTC−3, sem horário de verão desde 2019). Confere.
21. Dias da semana: 1º/12/2026, terça-feira; 4/12/2026, sexta-feira; 31/8/2024, sábado (como na nota da NASA). Confere.
22. Balão no lançamento e prédio: 261 m ÷ 80 andares = 3,26 m por andar; com andares de cerca de 3 m, 80 andares somam uns 240 m, menos que 261 m. Confere.
23. Espelhos: 2,4 ÷ 0,5 = 4,8 (Hubble) e 6,5 ÷ 0,5 = 13 (Webb). Coerente com "modesto para os padrões espaciais".
24. Autores do artigo: Timothy D. Rehm e mais 28 = 29. Confere.
25. Horas do voo de 2024: das 7h22min00 às 17h35min31 MDT = 10 h 13 min 31 s. Confere.

## 6. Figuras

- fig01 (foto do hangar, NASA/Kyle Helson). A imagem mostra, sob céu azul e Sol forte, a carga envolta em material prateado, com painéis solares abertos, pendurada no guindaste diante do hangar mais próximo, e outra carga suspensa diante do hangar mais distante. A legenda em português traduz fielmente a original (data de 1º de dezembro de 2026, terça-feira; testes de comunicação; ADAPT na temporada 2026–2027). Crédito confere. Marcador depois do parágrafo 9 e logo antes do parágrafo 13, que descreve a foto: posição correta.
- fig02 (infográfico, NASA/Scott Wiessinger). Conferidos na imagem: 856 pés (261 m), 460 pés (140 m), 132.000 pés (40 km), "over four times the typical cruising altitude", "above 99.5 percent", 65 milhas (105 km), 3.300 libras (1.500 kg), Monumento a Washington de 555 pés (169 m), paraquedas de recuperação, mapa com McMurdo e ventos circulares. A legenda diz "ilustração" e não cita outra figura por número. Marcador depois do parágrafo 37 (ventos circulares do infográfico) e antes do parágrafo 41 (escalas do infográfico): posição correta.
- fig03 (detector, NASA/Sophia Roberts). A imagem mostra o sensor roxo-azulado num suporte de alumínio sobre base de cobre, ao lado de mão com luva azul. Legenda corrigida para informar que é foto de arquivo de 2024 (correção 14); o resto confere com a legenda original. Marcador depois do parágrafo 57 (detector) e antes do parágrafo 61, que trata da foto: posição correta.
- fig04 (carga em Goddard, NASA/Scott Wiessinger). A imagem mostra a carga branca com cobertura triangular e dois conjuntos de painéis solares abertos, pendurada no galpão de integração; no canto inferior direito, homem de colete amarelo e capacete branco sentado à mesa diante de um computador, identificado pela NASA como Peter Nagler. A legenda confere com a original (11 de junho de 2026; envio à CSBF, em Palestine, Texas). Marcador depois do parágrafo 79, que trata dessa foto: posição correta.
