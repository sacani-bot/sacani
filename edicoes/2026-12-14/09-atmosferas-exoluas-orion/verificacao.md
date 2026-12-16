# VERIFICAÇÃO — matéria 09 (sobrevivência das atmosferas das possíveis luas de STORM 58 sob θ¹ Orionis C) · edição de 14 de dezembro de 2026

Checagem adversarial feita em 16 de dezembro de 2026. A matéria foi conferida contra o PDF de 18 páginas do artigo de Rogers, Limbach, Vanderburg et al. (arXiv:2612.13871v1, Figuras 1 a 8, equações 1 a 23 e Apêndice A), contra a página do registro no arXiv (campo "Comments", licença e histórico de envio), contra a republicação do Astrobiology.com de 14 de dezembro, contra o dossiê, contra a ficha de apuração da edição e contra as matérias do Space Today de 10 de dezembro (matéria 02) e 12 de dezembro (matéria 04). "p. N" é a página N do PDF do arXiv v1, e "§N" é o N-ésimo parágrafo de texto da matéria já corrigida, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 340 afirmações conferidas. Entram aí números, unidades, ordens de grandeza, datas, nomes, afiliações, instrumentos, atribuições, relações de causa e efeito, as contas e comparações da reportagem e os 12 trechos entre aspas.
- figuras.json: 8 legendas comparadas com a legenda original e com a imagem, 8 textos alternativos e 8 marcadores conferidos. São cerca de 110 afirmações, contando créditos, páginas e rótulos originais.
- editorial.json e fonte.json: cerca de 60 afirmações. Entram título, linha fina, chamada para redes, tags, fontes, 16 autores, 9 instituições, identificador e DOI do arXiv, licença, estágio de publicação, número de páginas (18, conferido no PDF) e de figuras (8; o artigo não tem tabelas).
- Total aproximado: 510 afirmações.
- Saldo:
  - 14 erros ou imprecisões corrigidos: 10 no texto e 4 em legendas e textos alternativos;
  - 8 suavizações (7 no texto e 1 na chamada para redes);
  - 5 acréscimos de completude;
  - 1 contexto externo acrescentado;
  - 1 correção de metadados (estimativa de palavras).
- Nenhum parágrafo passou de 160 palavras com os acréscimos (o maior é o §23, com 159), e o texto segue com 41 parágrafos. Para caber, o §14 teve uma oração encurtada ("descrito por Rogers em 2025" virou "de Rogers, de 2025"), sem mudança de sentido.
- Todas as citações diretas conferem com frases do artigo, sem condição suprimida. Uma tradução foi ajustada (item 7).
- Validadores, depois das correções:
  - `validar.py materia`: APROVADO (5.528 palavras, 41 parágrafos, 8 figuras no texto, nenhum erro ou aviso).
  - `validar.py editorial`: APROVADO.
  - `validar.py figuras`: APROVADO (8 figuras).
  - `validar.py fonte`: APROVADO.
- A estimativa de palavras de editorial.json foi regravada com o número do validador (5.528).

## 2. Correções (como estava → como ficou)

Erros e imprecisões

1. §4.
   - Estava: "o levantamento do programa GO 8155, que vigiou cerca de 40 corpos jovens com menos de 13 massas de Júpiter".
   - Ficou: "o levantamento do programa GO 8155, que identificou cerca de 40 corpos jovens com menos de 13 massas de Júpiter".
   - Motivo: o artigo diz que o levantamento "has yielded ∼ 40 objects with masses ≲ 13Mjup" (p. 2). O programa monitorou muito mais fontes; os 40 são o que ele rendeu nessa faixa de massa, como registrou a matéria de 10 de dezembro.
2. §12.
   - Estava: "dose comparável, segundo o artigo, à de um exoplaneta jovem típico colado a uma estrela ainda em formação".
   - Ficou: "dose comparável, segundo o artigo, à de um exoplaneta jovem típico colado a uma estrela recém-nascida".
   - Motivo: o artigo fala em "pre-main sequence host star" (p. 4), estrela já formada que ainda se contrai antes da sequência principal, e não estrela em formação.
3. §13.
   - Estava: "Se ela fica acima do ponto em que o vento do planeta já passou da velocidade do som".
   - Ficou: "Se ela fica acima do ponto em que o vento aquecido pelo planeta já passou da velocidade do som".
   - Motivo: o vento em questão sai da lua, aquecido pela luz de STORM 58 (vento bolométrico, p. 3–5). "Vento do planeta" sugeria um vento do próprio STORM 58.
4. §22.
   - Estava: "essa luz somaria uma temperatura de equilíbrio adicional de uns 580 kelvins."
   - Ficou: "essa luz, sozinha, daria uma temperatura de equilíbrio de uns 580 kelvins, que se combina com a do planeta pela soma das quartas potências, e não por simples adição."
   - Motivo: o artigo soma as temperaturas na quarta potência, T⁴tot = T⁴eq + T⁴eq,SN (p. 6). Lido como soma simples, 400 + 580 K dariam quase 1.000 K, em contradição com os 400 → 600 K dos §25 e §32 (p. 9, p. 12). A conta está na seção 5.
5. §23.
   - Estava: "é 1% da velocidade da luz, o bastante para cruzar o Brasil de norte a sul em pouco mais de um segundo."
   - Ficou: "a velocidade de transição é 1% da velocidade da luz, o bastante para cruzar o Brasil de norte a sul, uns 4.400 quilômetros, em menos de um segundo e meio."
   - Motivo: com 4.394 km entre o Monte Caburaí e o Arroio Chuí, a 3.100 km/s, a travessia leva 1,4 s, o que "pouco mais de um segundo" subestimava. A frase também passou a dizer qual velocidade é 1% da da luz, porque o parágrafo agora cita duas (item 23).
6. §24.
   - Estava: "STORM 58 está dentro da bolha rarefeita soprada pelo vento da própria estrela".
   - Ficou: "STORM 58 está dentro da bolha rarefeita soprada pelo vento da própria C1".
   - Motivo: a bolha é a do vento da progenitora, θ¹ Ori C1 (p. 7). "Da própria estrela" podia ser lido como a estrela de STORM 58, que o artigo supõe não existir.
7. §25 (citação).
   - Estava: "“Concluímos que o arrasto por pressão dinâmica é o mecanismo de perda de massa dominante induzido pela supernova”".
   - Ficou: "“Verificamos que o arrasto por pressão dinâmica é o mecanismo de perda de massa dominante induzido pela supernova”".
   - Motivo: o original é "We find the ram stripping to be the dominant mass loss mechanism induced by the supernova" (p. 9). "Concluímos" dava peso de conclusão geral a um resultado do modelo.
8. §27.
   - Estava: "o EUV não chega abaixo da superfície sônica do vento do planeta."
   - Ficou: "o EUV não chega abaixo da superfície sônica do vento aquecido pelo planeta."
   - Motivo: o mesmo do item 3 ("bolometric sonic surface", p. 10).
9. §28 (duas frases).
   - Estava: "Mais luas perdem o gás quando começam com menos atmosfera ou com raio maior, porque a área exposta à radiação cresce." e "Começar mais tarde, com o planeta mais frio e menos tempo de C1 pela frente, reduz o fluxo total e desloca as fronteiras".
   - Ficou: "Mais luas perdem o gás quando começam com menos atmosfera ou com raio maior, que amplia a área exposta à radiação." e "Começar mais tarde, com menos tempo de C1 pela frente, reduz o fluxo total recebido pelas luas e desloca as fronteiras".
   - Motivo: a área maior explica só o efeito do raio, não o da fração de atmosfera (p. 10). E "com o planeta mais frio" não tem respaldo: a curva do Sonora Bobcat é normalizada à luminosidade observada no instante inicial, qualquer que seja ele (p. 8), e a Figura 7 mostra todas as idades iniciais partindo dos mesmos 480 K (p. 12). O artigo diz só que começar mais tarde "reduces the integrated flux received by the moons" (p. 10).
10. §29.
    - Estava: "Um estudo de 2025, de Schulik e colegas, mostrou que as taxas de escape movidas pelo calor do planeta são exponencialmente sensíveis a ela".
    - Ficou: "Um estudo de 2025, de Schulik e colegas, mostrou que as taxas de escape movidas por aquecimento bolométrico são exponencialmente sensíveis a ela".
    - Motivo: o artigo atribui a Schulik et al. (2025) a sensibilidade das "bolometric escape rates" (p. 11). O estudo de 2025 não trata do calor de STORM 58; quem aplica a ideia às luas é o artigo novo, que a confirma na Figura 6.
11. Legenda de fig01 e texto alternativo.
    - Estava: legenda com "possíveis luas em órbitas tracejadas"; texto alternativo com "três órbitas tracejadas e pequenas luas azuis, e duas estrelas amarelas à direita, ligadas por linha tracejada e setas azul e vermelha."
    - Ficou: legenda com "órbitas pontilhadas"; texto alternativo com "três órbitas pontilhadas e pequenas luas azuis; à direita, duas estrelas amarelas, ligadas ao planeta por uma linha tracejada e uma seta azul; uma seta vermelha vai do planeta a uma das luas."
    - Motivo: no esquema, as órbitas são pontilhadas, e a seta vermelha ("Bolometric flux") vai de STORM 58 a uma lua, sem ligar as estrelas a nada (Figura 1, p. 3).
12. Legenda de fig02.
    - Estava: "as duas luas mais leves ficam sem atmosfera, e as outras conservam parte dela."
    - Ficou: "as duas luas mais leves ficam sem atmosfera, a de 1,2 guarda só uns 3% do gás, e as duas mais pesadas, de um quinto a quase metade."
    - Motivo: a lua de 1,2 massa terrestre perde mais de 90% do gás e conta como despida pelo critério do artigo (p. 10), como diz o §17. "Conservam parte dela" a punha junto das sobreviventes. Valores lidos no gráfico (Figura 2, p. 8).
13. Legenda de fig03.
    - Estava: "Anos depois chegam os detritos da explosão, que arrancam gás pela pressão do choque e produzem o pico mais alto, perto de 10¹³ gramas por segundo".
    - Ficou: "Depois chegam os detritos da explosão, que arrancam gás por pressão dinâmica e produzem, uns seis anos após a explosão, o pico mais alto, perto de 10¹³ gramas por segundo".
    - Motivo: o mecanismo é o arrasto por pressão dinâmica ("ram stripping"), e o artigo supõe que os detritos chegam sem choque ("we assume the ejecta are unshocked", p. 7). No gráfico, a subida começa antes de 1 ano e o pico fica perto de 6 anos (Figura 3, p. 9).
14. Legenda de fig08.
    - Estava: "a 2.000, resiste até pouco depois da supernova".
    - Ficou: "a 2.000, resiste até uns 9 milhões de anos, já depois da supernova".
    - Motivo: a curva de 2.000 UA só termina perto de 9 milhões de anos, uns 3 milhões de anos depois da supernova. A escala logarítmica do tempo fazia o intervalo parecer curto (Figura 8, p. 13; leitura do gráfico).

Suavização

15. §2.
    - Estava: "e uma futura supernova dessa estrela quase não mexeria na quantidade de ar."
    - Ficou: "e uma eventual supernova de uma das duas estrelas quase não mexeria na quantidade de ar."
    - Motivo: o resumo trata a explosão como condição ("if θ1 Ori C1 ends its life in a successful supernova", p. 1), e quem explodiria é C1, uma das estrelas do par, não "a estrela" θ¹ Ori C.
16. §13.
    - Estava: "ordem de grandeza que as simulações reproduzem."
    - Ficou: "ordem de grandeza que o gráfico das simulações também mostra depois da fase inicial."
    - Motivo: a comparação vem da leitura do painel direito da Figura 2 (p. 8), não de frase do artigo, e as simulações não "reproduzem" a conta da reportagem, feita com raio fixo de 3 raios terrestres.
17. §18 (três trechos).
    - Estava: "um estudo de 2026 viu o escoamento ser sufocado abaixo das taxas teóricas", "o que reduziria a perda em relação à conta esférica" e "Uma órbita um pouco excêntrica, ao contrário, aqueceria a lua por maré e aumentaria a perda".
    - Ficou: "um estudo de 2026 mostrou que o escoamento pode ser sufocado abaixo das duas taxas teóricas", "o que poderia reduzir a perda em relação à conta esférica" e "Uma órbita um pouco excêntrica, ao contrário, poderia aquecer a lua por maré e aumentar a perda".
    - Motivo: o artigo usa "can be quenched below both analytic rates" (p. 5), "escape rates may reduce" e "a modest orbital eccentricity may induce tidal heating" (p. 6).
18. §32.
    - Estava: "Antes da supernova, elas atravessam a faixa de 373 a 450 kelvins".
    - Ficou: "Antes da supernova, elas entram na faixa de 373 a 450 kelvins".
    - Motivo: o artigo diz que a temperatura "falls into the regime" em que a água pode condensar (p. 13). Na Figura 7, as curvas de início mais tardio ainda estão dentro da faixa quando a supernova acontece.
19. §32.
    - Estava: "Quando C1 explode, a temperatura de equilíbrio salta de cerca de 400 para 600 kelvins".
    - Ficou: "Se C1 explodir, a temperatura de equilíbrio salta de cerca de 400 para 600 kelvins".
    - Motivo: "If we assume θ1 Ori C1 undergoes a core-collapse Type IIP supernova at 5.5 Myr" (p. 12). A explosão e o tipo dela são hipóteses do modelo.
20. editorial.json, chamada para redes.
    - Estava: "O estudo teórico calculou ainda que uma futura supernova mudaria o clima dessas luas quase sem levar gás."
    - Ficou: "O estudo teórico calculou ainda que uma eventual supernova poderia mudar o clima dessas luas quase sem levar gás."
    - Motivo: o efeito no clima é especulação declarada ("We speculate", p. 1 e p. 14), e a supernova é condicional.

Completude

21. §14.
    - Acrescentado: "O espectro ionizante foi aproximado pelo de um corpo negro, que pode errar por um fator de alguns, mas a normalização limita o erro à forma da curva."
    - Motivo: limitação declarada do modelo, ausente do texto (p. 8).
22. §22.
    - Estava: "um centésimo de milionésimo do envoltório".
    - Ficou: "um centésimo de milionésimo de um envoltório com 0,1% da massa da lua".
    - Motivo: a fração vale para "a 0.1% atmospheric mass" (p. 6). A condição tinha sido suprimida.
23. §23.
    - Acrescentado: "enquanto a ponta mais rápida chega a 30 mil".
    - Motivo: a velocidade máxima dos detritos no modelo, vmax = 3 × 10⁴ km/s, faltava (Apêndice A, p. 18).
24. §26.
    - Acrescentado: "As que resistem ganham cores conforme a fração perdida, e um canto cinza, de luas leves em órbitas curtíssimas, reúne casos em que a atmosfera inicial nem estaria presa à lua."
    - Motivo: a escala de cor e a região cinza da Figura 4 só apareciam na legenda (p. 10).
25. §33.
    - Acrescentado: "O clarão inicial do choque, bem mais intenso, dura só uns mil segundos e seria absorvido no alto da atmosfera, com pouco efeito sobre a água; o que conta é o platô."
    - Motivo: o artigo avalia também o clarão de saída do choque no cenário do oceano e conclui que ele teria pouco efeito sobre a água (p. 13).

Contexto externo acrescentado

26. §5.
    - Acrescentado: "gigantes na massa, mas não no sentido técnico, que os astrônomos reservam a estrelas já inchadas depois dessa fase."
    - Motivo: a matéria chama o par de "estrelas gigantes" (§1, §39, §41, título e chamada), mas C1 é O6Vp e C2 é B0V (p. 4), e o "V" indica a sequência principal. Na classificação dos astrônomos, "gigante" é a classe de luminosidade das estrelas que já saíram dela. A frase desfaz o equívoco sem trocar o vocabulário do texto.

Metadados

27. editorial.json.
    - Estava: "estimativa_palavras": 5366.
    - Ficou: "estimativa_palavras": 5528.
    - Motivo: número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Alto grau de confiança, fatos consolidados de referência ou conferidos nas matérias anteriores do Space Today:

1. §1: θ¹ Orionis C ilumina o centro da Nebulosa de Órion, da qual é a principal fonte ionizante.
2. §2 e §5: os tipos O e B são as classes mais quentes e de maior massa; o "V" das classificações O6Vp e B0V indica a sequência principal.
3. §3: o arXiv é um repositório público de artigos científicos.
4. §4, §5 e §35: cobertura anterior do Space Today, conferida nas matérias de 10 de dezembro (cerca de 40 corpos com menos de 13 massas de Júpiter) e de 12 de dezembro (três candidatas, STORM 58 i, ii e iii; estrela de 0,15 massa solar a umas 1.100 UA em projeção; 0,5 a 3 massas terrestres para i e ii; idade das luas sorteada de uma distribuição com pico em 100 mil anos). Os números batem com o que foi publicado.
5. §5: a unidade astronômica tem quase 150 milhões de km, e a luz leva uns 22 dias para cobrir 3.860 UA (conta na seção 5).
6. §6: a Nebulosa de Órion é visível a olho nu perto das Três Marias; os 390 parsecs (cerca de 1.270 anos-luz) são a distância adotada pela equipe do levantamento, como registrou a matéria de 10 de dezembro; o parsec vale 3,26 anos-luz.
7. §7: o Hubble fotografou os proplyds de Órion no início dos anos 1990. Bate com O'Dell, Wen e Hu (1993), citado pelo artigo (p. 2, p. 16).
8. §9: definição de atmosfera primordial; a Terra e os planetas rochosos perderam a sua. Titã tem atmosfera de nitrogênio com cerca de 1,5 bar na superfície, valor confirmado por busca (registros técnicos da NASA, dados da Voyager e da Huygens).
9. §10: o Sol brilha umas 1.400 vezes mais que STORM 58 (conta na seção 5). Ganimedes orbita Júpiter a cerca de 1,07 milhão de km. O kelvin conta a partir do zero absoluto.
10. §11: Eugene Parker, físico americano, previu o vento solar em 1958 (Parker 1958 está nas referências, p. 16).
11. §12: definição do elétron-volt.
12. §14: a sequência principal é a fase de queima de hidrogênio no núcleo.
13. §19: o Sol vive uns 10 bilhões de anos.
14. §20 e §33: 1 erg vale 10⁻⁷ joule; a luz do Sol no topo da atmosfera terrestre é de cerca de 1.361 W/m², e a média sobre todo o globo, um quarto disso, de uns 340 W/m² (base da comparação do §35 da versão final, acrescentada na revisão final da edição).
15. §23: o Brasil tem uns 4.400 km de norte a sul. Confirmado por busca: 4.394 km entre o Monte Caburaí e o Arroio Chuí, valor mais difundido; o IBGE dá 4.378 km entre a nascente do Ailã e o Arroio Chuí. A pressão ao nível do mar é de 101.325 Pa.
16. §24: definição da instabilidade de Kelvin-Helmholtz.
17. §32: a relação de Clausius-Clapeyron e o ponto de ebulição da água, 373 K sob 1 bar e uns 450 K sob 10 bar. Confirmado por busca: 453 K, ou 180 °C, em tabelas de vapor e no JANAF do NIST.
18. §36: o Aglomerado do Trapézio é o núcleo compacto de estrelas jovens no centro da nebulosa.
19. §38: a Lua mostra sempre a mesma face à Terra (rotação sincronizada).
20. §40: o movimento próprio é o deslocamento lento de um astro no céu.
21. §41: *storm* quer dizer tempestade em inglês. Segundo a matéria de 10 de dezembro, STORM é nome do levantamento e não sigla, e os três artigos da série citados nas edições de 10, 12 e 14 de dezembro abrem com "Storms are Brewing in Orion".

Grau médio de confiança, formulações com ressalva no próprio texto:

22. §34: no efeito estufa descontrolado, a radiação emitida para de crescer com a temperatura, "como se pensa que ocorreu em Vênus". É hipótese corrente, não fato demonstrado, e o texto a apresenta assim.
23. §9: "o ar que respiramos se formou depois". É consenso, mas simplifica a história da atmosfera terrestre, que passou por fases secundárias e pela oxigenação biológica.

## 4. Pendências para o editor humano

1. Valores lidos em gráficos, apresentados como leitura da reportagem:
   - §13: taxas da ordem de 10⁹ g/s na fase de C1 (Figura 2, painel direito).
   - §16: raio aparente final entre 1,2 e 1,45 raio terrestre; a curva mais leve termina perto de 1,17.
   - §17: as luas de 1,0 e 1,1 massa terrestre perdem a atmosfera em cerca de 0,65 e 2,4 milhões de anos; a de 1,2 termina com uns 3%, a de 1,3 com perto de 19% e a de 1,4 com uns 44%; na fase de C2, cerca de 5 a 8 × 10⁷ g/s, arredondados para "perto de 10⁸".
   - §25: o "menos de 1%" depende da fração de atmosfera da lua de 1,4 massa terrestre aos 5,5 milhões de anos, cerca de 4,6 × 10⁻⁴.
   - §27: uma órbita de 1 dia exige uns 3,4 massas terrestres, e uma de 20 dias, menos de 0,8 (Figura 4).
   - §30: com γκ = 3, a atmosfera se esgota por volta de 4,3 milhões de anos (Figura 6).
   - §31 e §32: as luas partem de 480 K e terminam entre 300 e 360 K (Figura 7).
   - §37: a 500 e 1.000 UA, a atmosfera some em cerca de 0,7 e 1,5 milhão de anos; a 2.000 UA, em uns 9 milhões; a 4.000 e 8.000 UA restam 19% e 25% (Figura 8).
   - Legendas: fig02 a fig08.
2. Inconsistência da fonte na Figura 6: o texto da seção 4.1 fala em "1.3M⊕ moon on a 3 day orbital period" (p. 11), e a legenda em "5 day orbital period" (p. 12). A curva γκ = 1 coincide com a de 1,3 massa terrestre da Figura 2, de órbita de 5 dias, o que favorece a legenda. A matéria não cita o período no texto (§30), e a legenda da página segue a legenda original.
3. Inconsistência da fonte sobre o destino de C1: a legenda da Figura 2 diz "collapses forming a black hole" (p. 8), e o texto diz "neutron star or black hole" (p. 6 e p. 9). A matéria segue o texto (§17).
4. Inconsistência da fonte sobre a temperatura no platô: 580 K para a supernova sozinha (p. 6), 400 → 600 K no total (p. 9 e p. 12), "≳ 600 K" na legenda da Figura 7 e um pico de uns 640 K desenhado nela. A matéria usa 580 K para a contribuição da supernova e 400 → 600 K para o total, e a correção do item 4 deixa as duas coisas compatíveis.
5. Fluxo do clarão de saída do choque: 2 × 10¹⁰ erg cm⁻² s⁻¹ na p. 6 e 2,4 × 10¹⁰ na p. 13. A conta Q/4πd² da reportagem dá 2,4 × 10¹⁰. O §20 usa 2 × 10¹⁰, e com ele o "quase 15 mil vezes" a luz do Sol na Terra; com 2,4 × 10¹⁰ seriam umas 17.600 vezes.
6. Chegada dos detritos: o artigo dá tpeak ≈ 6,3 anos (p. 7) e "∼ 6 years" (p. 9), e a conta d/vt dá 5,9 anos. A matéria usa "uns seis anos".
7. Fluxo ionizante a 3.860 UA: o artigo dá Φ ≈ 2 × 10¹⁴ fótons cm⁻² s⁻¹ (p. 4), e Q/4πd² dá 2,4 × 10¹⁴. A matéria segue o artigo.
8. O calor específico adotado pelos autores na conta do oceano, cp = 2 × 10⁷ erg g⁻¹ K⁻¹ (p. 13), é cerca de metade do da água líquida, uns 4,18 × 10⁷. A matéria não apresenta esse número como propriedade da água e reproduz os 15 a 30 metros como estimativa dos autores. Refeita com os números deles, a conta dá 22 a 24 metros (seção 5), dentro da faixa.
9. Inferências da redação, todas marcadas no texto: o envoltório ocupa mais de 90% do volume (§9); 5 bilhões de gramas por segundo para uma frente de 3 raios terrestres (§13); menos de 1% do envoltório mesmo com um século de pico (§25); a conciliação entre este artigo e o estudo das luas de 12 de dezembro (§35); STORM 58 passaria de 10²⁸ fótons por cm² em menos de 2 milhões de anos (§37); a imagem final, "O ar ficaria" (§41), condicionada a "se existirem e tiverem massa".
10. Estágio de publicação: aceito pela The Astrophysical Journal Letters, segundo o campo "Comments" do arXiv ("Accepted for publication in ApJL ... paper 4 in the 4 paper subseries on the STORM 58 system"), ainda sem DOI da revista. Versão conferida: arXiv:2612.13871v1, enviada em 8 de dezembro de 2026, com o cabeçalho "Draft version December 10, 2026". Quando sair a versão da revista, atualizar `doi` e `volume_paginas` em fonte.json e conferir se algum número mudou.
11. Licença e direitos: a versão do arXiv está sob CC BY 4.0 (conferido na página do registro), e as oito figuras vêm dela, com o crédito da ficha. A versão da revista pode ter outro regime de direitos; não trocar as figuras pelas da revista sem conferir.
12. Dados de trabalhos-irmãos ainda "in prep" no artigo: luminosidade de 7 × 10⁻⁴ L☉, raios de 3 a 9 raios terrestres e períodos de 1 a 5 dias (Ashtari et al.; Vanderburg et al.). O de Vanderburg et al. já está no arXiv (2612.13875) e dá, nas Tabelas 1 e 2 (p. 19 e 20), Lbol = 1,30 (+0,48/−0,53) × 10⁻³ L☉, o “1,3 milésimo” da matéria de 12 de dezembro, quase o dobro dos ~7 × 10⁻⁴ adotados por este artigo, que não comenta a diferença; o §10 da versão final passou a registrá-la (revisão final da edição). Se esses valores mudarem, mudam as contas do §10 e os limiares do §35.
13. O artigo supõe que STORM 58 não orbita estrela alguma (p. 4). O §5 mantém a ressalva da cobertura de 12 de dezembro sobre a estrela de 0,15 massa solar vista em projeção.
14. O artigo atribui a Schulik et al. (2025) a sensibilidade das taxas de escape "of low-mass moons" (p. 11), mas o estudo de 2025 não foi lido pela redação. O §29 ficou na formulação genérica, "taxas de escape movidas por aquecimento bolométrico".
15. Título e chamada usam "estrelas gigantes". Ficaram como estão, porque o §5 explica o sentido. Se o editor preferir rigor também no título, a alternativa é "estrelas de grande massa".
16. Contexto confirmado só por resumo de busca: extensão norte-sul do Brasil (4.394 km, ou 4.378 km pelo IBGE), ponto de ebulição da água a 10 bar (453 K) e pressão na superfície de Titã (1,5 bar). As páginas não foram abertas.
17. Endereços: nenhum endereço novo foi tentado. A checagem usou o PDF, a página do registro no arXiv e a página do Astrobiology.com já baixados pela apuração, e a página do Astrobiology.com não foi reaberta.
18. Numeração dos parágrafos: os §N das seções 1 a 6 são os da versão de 41 parágrafos conferida na checagem. A revisão de texto dividiu quatro parágrafos, e o texto final tem 45; a correspondência está na seção 7.
19. A revisão de texto acrescentou glosas de termos técnicos e duas analogias que não estão na fonte (lista na seção 7). A auditoria as conferiu com conhecimento de referência, sem busca; nenhuma traz número novo.
20. A postagem soma 849 palavras contando tudo o que vai ao blog (corpo, intertítulo, linha da revista e “Saiba mais”), a 1 do teto de 850 (eram 846 antes da revisão final da edição). Qualquer acréscimo do editor pede corte equivalente.

## 5. Contas refeitas

1. 3.860 UA em anos-luz: 3.860 ÷ 63.241 = 0,061 ano-luz (Figura 1: "0.06 light yrs"). Em parsecs: 3.860 ÷ 206.265 = 0,0187 pc (p. 2: "0.019 pc").
2. Tempo-luz: 3.860 × 499,0 s = 1,926 × 10⁶ s = 22,3 dias ("uns 22 dias").
3. 390 pc × 3,2616 = 1.272 anos-luz ("cerca de 1.270").
4. Proplyds: a massa da Terra é 3,0 × 10⁻⁶ massa solar. Com 10⁻⁶ massa solar por ano, 3,0 × 10⁻⁶ ÷ 10⁻⁶ = 3 anos por Terra; com 10⁻⁷, 30 anos ("uma Terra a cada 3 a 30 anos").
5. Volume do envoltório: um núcleo terrestre de 1,0 a 1,4 massa terrestre tem uns 1,0 a 1,09 raio terrestre. (1,09 ÷ 3)³ = 0,048 e (1 ÷ 3)³ = 0,037, então o envoltório ocupa 95% a 96% do volume ("mais de 90%").
6. Brilho relativo: 1 ÷ (7 × 10⁻⁴) = 1.429 ("umas 1.400 vezes").
7. Distância da lua: 0,008 × 149,6 milhões de km = 1,197 milhão de km ("perto de 1,2 milhão"). Ganimedes fica a 1,070 milhão de km de Júpiter ("pouco além").
8. Temperatura de equilíbrio (eq. 1):
   - L = 7 × 10⁻⁴ × 3,828 × 10³³ = 2,68 × 10³⁰ erg/s;
   - a = 1,197 × 10¹¹ cm;
   - 16πσa² = 16 × 3,1416 × 5,670 × 10⁻⁵ × 1,432 × 10²² = 4,08 × 10¹⁹;
   - L ÷ 4,08 × 10¹⁹ = 6,57 × 10¹⁰, cuja raiz quarta é 506 K ("uns 500 K", como o artigo, p. 2).
   - 500 − 273,15 = 226,85 ("227 graus Celsius").
9. Período da órbita de 0,008 UA: M = 8,5 × 9,55 × 10⁻⁴ = 8,11 × 10⁻³ massa solar. P = √(a³/M) = √(5,12 × 10⁻⁷ ÷ 8,11 × 10⁻³) = 7,95 × 10⁻³ ano = 2,9 dias ("uns 3 dias").
10. Fluxo ionizante: d = 3.860 × 1,496 × 10¹³ = 5,775 × 10¹⁶ cm; 4πd² = 4,19 × 10³⁴ cm²; 10⁴⁹ ÷ 4,19 × 10³⁴ = 2,4 × 10¹⁴ fótons cm⁻² s⁻¹ (artigo: ≈ 2 × 10¹⁴).
11. Perda limitada por fótons, Ṁ ≈ πR²Φµm_H:
    - R = 3 × 6,371 × 10⁸ = 1,911 × 10⁹ cm, e πR² = 1,148 × 10¹⁹ cm²;
    - × 2 × 10¹⁴ = 2,30 × 10³³;
    - × 1,33 × 1,6726 × 10⁻²⁴ g = 5,1 × 10⁹ g/s ("uns 5 bilhões de gramas por segundo").
12. 10¹⁴ g/s = 10⁸ t/s ("100 milhões de toneladas a cada segundo"); 10¹³ g/s = 10⁷ t/s ("10 milhões de toneladas por segundo").
13. Um século de pico contra o envoltório (§25):
    - perda: 10¹³ g/s × 3,156 × 10⁹ s = 3,16 × 10²² g;
    - envoltório da lua de 1,4 massa terrestre aos 5,5 milhões de anos: 4,6 × 10⁻⁴ × 1,4 × 5,972 × 10²⁷ g = 3,85 × 10²⁴ g;
    - razão: 0,82% ("menos de 1%").
14. Clarão de saída do choque:
    - 1.000 s = 16,7 min ("perto de 17 minutos");
    - fluxo: 10⁴⁵ ÷ 4,19 × 10³⁴ = 2,4 × 10¹⁰ erg cm⁻² s⁻¹;
    - com 2 × 10¹⁰ erg cm⁻² s⁻¹ = 2 × 10⁷ W/m², 2 × 10⁷ ÷ 1.361 = 14.700 ("quase 15 mil vezes");
    - temperatura: (2 × 10¹⁰ ÷ (4 × 5,670 × 10⁻⁵))^¼ = (8,82 × 10¹³)^¼ = 3.064 K (artigo: ≈ 3.100 K).
15. Tempo de travessia do som: 5 × 10⁴ s ÷ 3.600 = 13,9 h ("perto de 14 horas").
16. Casca ablada:
    - 10¹⁸ g = 10¹² t ("um trilhão de toneladas");
    - atmosfera de uma lua de 1 massa terrestre com 0,1% de gás: 10⁻³ × 5,972 × 10²⁷ = 5,97 × 10²⁴ g;
    - 10¹⁸ ÷ 5,97 × 10²⁴ = 1,7 × 10⁻⁷ ("um décimo de milionésimo").
17. Platô: 10⁴² ÷ 3,828 × 10³³ = 2,6 × 10⁸ sóis ("mais de 250 milhões").
18. Temperatura da supernova:
    - fluxo: 10⁴² ÷ 4,19 × 10³⁴ = 2,39 × 10⁷ erg cm⁻² s⁻¹;
    - sozinha: (2,39 × 10⁷ ÷ 2,268 × 10⁻⁴)^¼ = 570 K (artigo: ~580 K);
    - combinada na quarta potência: (400⁴ + 580⁴)^¼ = (2,56 × 10¹⁰ + 1,13 × 10¹¹)^¼ = 610 K, compatível com os 400 → 600 K das p. 9 e 12;
    - em soma simples daria 980 K, motivo da correção do item 4.
19. Perda no platô: 10¹⁷ ÷ 5,97 × 10²⁴ = 1,7 × 10⁻⁸ ("um centésimo de milionésimo").
20. Velocidade de transição (eq. 17):
    - 2E ÷ M = 2 × 10⁵¹ ÷ (15 × 1,989 × 10³³) = 6,70 × 10¹⁶;
    - √(6,70 × 10¹⁶) = 2,59 × 10⁸ cm/s;
    - × 1,20 = 3,11 × 10⁸ cm/s = 3.107 km/s (artigo: ≃ 3,1 × 10³ km/s).
21. 3.100 ÷ 299.792 = 1,03% da velocidade da luz. Brasil: 4.394 km ÷ 3.100 km/s = 1,42 s ("menos de um segundo e meio").
22. Chegada dos detritos: 5,775 × 10¹¹ km ÷ 3.100 km/s = 1,863 × 10⁸ s = 5,9 anos (artigo: 6,3 anos; matéria: "uns seis anos").
23. Pressão dinâmica: 1,5 erg/cm³ = 0,15 Pa; 0,15 ÷ 101.325 = 1,48 × 10⁻⁶ ("cerca de 1,5 milionésimo").
24. Temperaturas em Celsius: 600 − 273 = 327 °C; 373 K = 100 °C.
25. Fluxo médio do platô: σ × 600⁴ = 5,670 × 10⁻⁵ × 1,296 × 10¹¹ = 7,35 × 10⁶ erg cm⁻² s⁻¹ (artigo: ≈ 7,3 × 10⁶).
    - 7,3 × 10⁶ erg cm⁻² s⁻¹ = 7.300 W/m², fluxo médio sobre a esfera (σTeq⁴ = F/4, pela eq. 1, p. 2, e por Teq = (Fbo/4σ)^¼, p. 6); a média do Sol no topo da atmosfera terrestre é 1.361 ÷ 4 = 340 W/m², e 7.300 ÷ 340 = 21,5; de frente, 10⁴² ÷ 4πd² = 2,39 × 10⁷ erg cm⁻² s⁻¹ (item 18) = 23.900 W/m², e 23.900 ÷ 1.361 = 17,5 ("umas 20 vezes"). Corrigido na revisão final da edição: a conta anterior, 7.300 ÷ 1.361 = 5,4 ("umas cinco vezes"), comparava a média com o fluxo de frente;
    - (600 ÷ 400)⁴ = 5,1 (artigo: "∼ 5 − 10").
26. Limite da estufa descontrolada: 7,3 × 10⁶ ÷ 3 × 10⁵ = 24 ("umas 20 vezes"). 3 × 10⁵ erg cm⁻² s⁻¹ = 300 W/m².
27. Energia absorvida em 100 dias: 7 × 10⁶ × 100 × 86.400 s = 6,05 × 10¹³ erg/cm² (artigo: ~6 × 10¹³).
28. Oceano evaporado, com os números dos autores:
    - mistura de 20 m: 2.000 cm × 2 × 10⁹ erg/g = 4 × 10¹² erg/cm²; restam 5,6 × 10¹³, e 5,6 × 10¹³ ÷ 2,3 × 10¹⁰ = 2.430 cm, ou 24 m;
    - mistura de 50 m: 1 × 10¹³ erg/cm²; restam 5 × 10¹³, e 5 × 10¹³ ÷ 2,3 × 10¹⁰ = 2.170 cm, ou 22 m;
    - os dois casos caem dentro dos "15 a 30 metros" dos autores.
29. Trapézio: 0,05 pc × 206.265 = 10.313 UA ("perto de 10⁴").
30. Travessia da separação: 5,775 × 10¹¹ km ÷ 2 km/s = 2,89 × 10¹¹ s = 9.150 anos ("uns 10⁴ anos").
31. Dose integrada de 10²⁸ fótons/cm²: 10²⁸ ÷ 2 × 10¹⁴ = 5 × 10¹³ s = 1,6 milhão de anos; com 2,4 × 10¹⁴, 1,3 milhão ("menos de 2 milhões de anos").
32. γκ efetivo, com T_skin ∝ (1 + γκ/2)^¼ e o caso de referência γκ = 1:
    - 1,3⁴ = 2,86, então 1 + γκ/2 = 4,28 e γκ = 6,6;
    - 1,6⁴ = 6,55, então 1 + γκ/2 = 9,83 e γκ = 17,7 (artigo: "≈ 7 – 17").
33. Razão de opacidades na Figura 6: γκ = 3 dividido por γκ = 0,3 é um fator 10. Depois da fase inicial, a atmosfera fica em ~6 × 10⁻⁵ contra ~5 × 10⁻⁴, umas 8 vezes menos ("umas 10 vezes mais leve", leitura do gráfico).

## 6. Figuras

- fig01 (Figure 1, p. 3), esquema. A legenda confere: 8,5 massas de Júpiter, 33 e 11 massas solares, 3.860 UA e 0,06 ano-luz, seta vermelha do fluxo bolométrico e seta azul do EUV. Duas correções: as órbitas são pontilhadas, e o texto alternativo descrevia mal as setas (item 11). Marcador depois do §5, que apresenta o cenário e os dois protagonistas.
- fig02 (Figure 2, p. 8), três painéis da evolução de luas de 1,0 a 1,4 massa terrestre. Conferem 3 raios terrestres, 10⁻³, órbita de 5 dias, faixas "Bolometric wind" e "Supernova" e o fim aos 19,5 milhões de anos, arredondados para "até 20 milhões". O desfecho por lua foi corrigido (item 12). Marcador depois do §15, que descreve o gráfico; os §16 e §17 o comentam em seguida.
- fig03 (Figure 3, p. 9), taxa de perda na supernova. Conferem 1,4 massa terrestre, órbita de 5 dias, platô de ~100 dias perto de 2 × 10¹⁰ g/s e pico de ~7 × 10¹² g/s perto de 6 anos, que some em ~120 anos. O mecanismo e o tempo foram corrigidos (item 13). Marcador depois do §25, que trata do modelo numérico da supernova e do pico do arrasto.
- fig04 (Figure 4, p. 10), mapa de estabilidade. Conferem os eixos (massa do núcleo de ~0,4 a ~5,5 massas terrestres; período de 1 a 20 dias), as hachuras vermelha e laranja, a escala de cor de 0 a ~88% e o canto cinza. Sem correção. Marcador depois do §26, que apresenta o mapa; o §27 o lê.
- fig05 (Figure 5, p. 11), nove painéis. Conferem as colunas de 3, 6 e 9 raios terrestres, as linhas 10⁻¹, 10⁻² e 10⁻³ de cima para baixo e os pontos da condição inicial acima do raio de escape. Sem correção. Marcador depois do §28, que descreve a versão ampliada.
- fig06 (Figure 6, p. 12), razão de opacidades. Conferem γκ = 0,3, 1 e 3 e o fim da curva γκ = 3 antes da supernova, perto de 4,3 milhões de anos. A legenda segue a legenda original (órbita de 5 dias); ver a pendência 2. Sem correção. Marcador depois do §29, sobre a razão de opacidades; o §30 comenta o gráfico logo em seguida.
- fig07 (Figure 7, p. 12), temperatura de equilíbrio. Conferem as seis idades iniciais de 0,5 a 3 milhões de anos, o início em ~480 K, o fim entre ~297 e ~360 K, o pico de ~640 K na faixa "Supernova" e a faixa "Liquid H2O (1.0–10 bar)". Sem correção. Marcador depois do §31, que apresenta o gráfico; o §32 o lê.
- fig08 (Figure 8, p. 13), distâncias a θ¹ Ori C. Conferem as distâncias de 500 a 8.000 UA, o fim das curvas de 500 e 1.000 UA antes de 2 milhões de anos e as frações finais de 4.000 e 8.000 UA. A curva de 2.000 UA foi corrigida (item 14). Marcador depois do §36, que anuncia o teste das cinco distâncias; o §37 o lê.
- Créditos: as oito legendas trazem "Crédito: Rogers et al. (2026), The Astrophysical Journal Letters (aceito), arXiv:2612.13871 · CC BY 4.0", formato da ficha. As páginas e os rótulos originais conferem com o PDF.
- Nenhuma legenda cita outra figura pelo número do artigo. A da fig05 fala em "mapa anterior" e a da fig06 não remete a outras.

## 7. Rodadas finais

Auditoria final feita em 16 de dezembro de 2026, depois da revisão de texto, contra o mesmo PDF do arXiv v1 e contra a ficha de apuração. Nesta seção, "§N" é o parágrafo da versão final, de 45 parágrafos.

Numeração e contagens

- Os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem: 41 parágrafos e 5.528 palavras.
- Correspondência entre as versões (checagem → final):
  - §1 a §13 → §1 a §13;
  - §14 → §14 e §15;
  - §15 a §21 → §16 a §22;
  - §22 → §23 e §24;
  - §23 a §33 → §25 a §35, menos a citação “O vapor que evapora…”, que fechava o §33 e passou a abrir o §36;
  - §34 → §36 e §37;
  - §35 a §37 → §38 a §40;
  - §38 → §41 e §42;
  - §39 a §41 → §43 a §45.

O que a revisão de texto mudou

- Cerca de 290 trechos alterados, em todos os parágrafos. O texto passou de 5.528 para 5.882 palavras e de 41 para 45 parágrafos.
- Quatro parágrafos foram divididos, como na correspondência acima. Duas frases mudaram de lugar: a distância da Nebulosa de Órion passou a abrir o §6, e a temperatura das luas aos 20 milhões de anos (300 a 360 kelvins) foi para o fim do §34, depois da supernova.
- Glosas novas de termos técnicos, fora da fonte: programa de observação geral (§4), coroa (§8), trilhas evolutivas e corpo negro (§15), raio de Hill, pontos de Lagrange e limite energético (§19), estrelas Wolf-Rayet e supernovas do tipo Ib ou Ic (§20), núcleos atômicos pesados (§21), recombinação do hidrogênio (§23), escala de altura (§26), 1 bar (§34), camada de mistura (§37), raio de meia massa e dispersão de velocidades (§39) e transferência radiativa (§44). Todas conferem com o conhecimento de referência (pendência 19).
- Analogias novas: a cera derretida que o pavio puxa (§13) e a foto ampliada que não muda de forma (§25), para a expansão homóloga dos detritos.
- O resto é troca de vocabulário e de ordem, sem dado novo: "sopra" virou "arranca", "sufocado" virou "estrangulado", "um pouco excêntrica" virou "levemente alongada", "cerca de" virou "uns" ou "aproximadamente".

Conferência das frases reescritas contra a fonte

- Foram relidos contra o PDF todos os trechos alterados que têm número, unidade, nome, data, citação, relação de causa ou grau de certeza. Conferem, entre outros:
  - §2: simulação até 19,5 milhões de anos ("quase 20 milhões") e "nenhuma atmosfera dessas luas foi observada";
  - §5: 33 e 11 massas solares (Figura 1, p. 3, e p. 4), estrela de 0,15 massa solar a umas 1.100 UA em projeção (matéria de 12 de dezembro);
  - §10: ~500 K para órbita circular e albedo nulo (p. 2); o período de uns 3 dias segue como conta da reportagem;
  - §14: o modelo é de "Rogers (2025)", autor único (p. 7);
  - §19: "quenched below both analytic rates" (p. 5), traduzido por "estrangulado", e o teto de ~40% do limite energético nos corpos de ~5 massas terrestres (p. 5);
  - §20: "Quando a explosão acontece" equivale ao cenário bem-sucedido do original, com raio ~10% maior e perda de ~10¹³ g/s (p. 9);
  - §22: o "Por isso" tem respaldo: "We therefore treat the flash as a negligible heating source" vem logo depois da massa ablada (p. 6);
  - §32: G0 ≈ 5 × 10⁶ (p. 12);
  - §40: 8.000 UA para essa lua, 10⁴ UA e 10²⁸ fótons por cm² em geral (p. 14);
  - §42: excentricidade de ~0,6 e periastro de 2 UA ou menos (p. 14).
- As 12 citações seguem com o texto conferido na checagem. Mudou só o verbo de atribuição de “Por cerca de 100 dias…” (§24), agora "escreve o grupo", que confere com a p. 6.
- Três trechos foram corrigidos:
  1. §10.
     - Estava: "fica na casa dos 500 kelvins, ou 227 graus Celsius".
     - Ficou: "fica em uns 500 kelvins, ou 227 graus Celsius".
     - Motivo: o artigo dá ~500 K (p. 2). "Na casa dos 500" (500 a 599) não combinava com a conversão exata para 227 °C.
  2. §13.
     - Estava: "ordem de grandeza que as simulações também mostram depois da fase inicial".
     - Ficou: "ordem de grandeza que o gráfico das simulações também mostra depois da fase inicial".
     - Motivo: volta a redação do item 16 da seção 2. A comparação vem da leitura do painel direito da Figura 2 (pendência 1), não de frase do artigo.
  3. §26.
     - Estava: "uma escala de altura abaixo da camada exposta, a descida em que a pressão do gás cai a pouco mais de um terço".
     - Ficou: "uma escala de altura abaixo da camada exposta, a descida ao longo da qual a densidade do gás quase triplica".
     - Motivo: a glosa invertia o sentido. Descendo, a pressão e a densidade sobem, e é por isso que o arrasto perde força ("since ρatm rises exponentially", Apêndice A, p. 18). Numa escala de altura, a densidade muda por um fator e, de 2,72.

Auditoria da postagem e do kit

- Conferidos contra a matéria e a fonte todos os números, nomes, datas e citações de post-blog.md, do kit e da chamada de editorial.json:
  - 8,5 massas de Júpiter, umas 2.700 Terras (8,5 × 317,8 = 2.701);
  - 1,2 milhão de km, três vezes a distância Terra-Lua (1.197.000 ÷ 384.400 = 3,1);
  - 3.860 UA, 22 dias-luz, 500 K e 227 °C;
  - até 10¹⁴ g/s e fronteira perto de 2 massas terrestres na órbita de 2 dias, no caso de referência (p. 11: "∼2.0M⊕");
  - 5 milhões de anos de C1, clarão de 17 minutos, mais de 250 milhões de sóis, 3.100 km/s, 1% da velocidade da luz, uns seis anos e 1,5 milionésimo da pressão ao nível do mar;
  - perda de no máximo 10⁻⁴, de 400 para 600 K, umas cinco vezes a luz do Sol na Terra (conta errada, corrigida para umas 20 vezes na revisão final da edição), 15 a 30 metros de oceano (5 a 10 andares, a 3 metros por andar), núcleos de pelo menos 2 a 3 massas terrestres e fase de fervura de uns 100 mil anos.
- As duas citações da postagem ("escreveram os autores no artigo") conferem com a p. 6 e a p. 13. A linha da revista e o "Saiba mais" seguem a ficha, e o link é o DOI do arXiv de fonte.json. A postagem não tem aspas retas. A palavra-chave "exoluas" e as quatro secundárias aparecem no corpo.
- Corrigido:
  1. post-blog.md, §10.
     - Estava: "até 10¹⁴ gramas por segundo, ou 100 milhões de toneladas."
     - Ficou: "até 10¹⁴ gramas, ou 100 milhões de toneladas, por segundo."
     - Motivo: a conversão trocava uma taxa por uma massa.
  2. kit.json, seo.titulo.
     - Estava: "Exoluas de STORM 58 podem perder o ar entre 'duas fogueiras', diz estudo".
     - Ficou: "Possíveis exoluas de STORM 58 perderiam o ar entre 'duas fogueiras'".
     - Motivo: o título tratava como existentes luas que são candidatas, e o "diz estudo" pendurava no artigo uma metáfora da redação. As aspas simples retas da analogia ficaram, porque são a convenção do título SEO aceita pelo blog. Tem 67 caracteres, com a palavra-chave no começo.
  3. kit.json, terceiro parágrafo do meta-texto.
     - Estava: "por que elas precisariam de 2 a 3 massas terrestres".
     - Ficou: "por que elas precisariam de ao menos 2 a 3 massas terrestres".
     - Motivo: o artigo diz "≳ 2 − 3M⊕" (p. 13), um piso.
  4. editorial.json, chamada para redes, segunda linha.
     - Estava: "Uma eventual supernova mexeria no tempo e na química do ar dessas luas quase sem levar gás, calcula o estudo teórico."
     - Ficou: "Uma eventual supernova quase não levaria gás dessas luas, calcula o estudo teórico, mas poderia mexer no tempo e na química do ar delas, especulam os autores."
     - Motivo: a revisão desfez a suavização do item 20 da seção 2. O efeito no tempo e na química é especulação declarada ("We speculate", p. 1); só a perda de massa é calculada. A chamada tem 376 caracteres.
  5. editorial.json, estimativa_palavras: 5882 → 5880, número do validador depois das correções do texto.
- Metadados conferidos sem correção: tags_blog e tags_maiusculas idênticas, com 30 itens em maiúsculas e sem repetição; seo.contagem_palavras (822) e seo.contagem_paragrafos (18) iguais aos do validador; os marcadores de imagem do briefing nas posições declaradas (antes dos parágrafos 1, 11 e 16); veiculo_curto e licenca_curta presentes em fonte.json. As oito figuras levam no crédito autor, ano, veículo, estágio e licença, nenhuma legenda cita figura pelo número do artigo, e nenhum arquivo da pasta traz caminho de máquina ou anotação de trabalho.

Alterado por último sem nova conferência

- As oito alterações desta auditoria foram conferidas contra a fonte no momento em que foram feitas. Não houve rodada independente depois delas, e nada mais mudou.

Estado final: reportagem com 5.880 palavras, 45 parágrafos e 8 figuras; corpo da postagem com 822 palavras e 18 parágrafos, 846 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post aprovados, sem erro nem aviso.

Revisão final da edição: (1) materia.md, §35, e post-blog.md, 15º parágrafo do corpo, a comparação com o Sol estava errada por um fator de 4. Na reportagem, "Isso equivale a umas cinco vezes a luz do Sol no topo da atmosfera terrestre e a 5 a 10 vezes a irradiação que a lua recebia antes." → "Isso equivale, ainda pelas contas da reportagem, a umas 20 vezes a média, de uns 340 watts por metro quadrado, que a Terra recebe do Sol no topo da atmosfera. Segundo os autores, a lua passaria a receber de 5 a 10 vezes a irradiação de antes." Na postagem, "umas cinco vezes a que o Sol entrega à Terra" → "umas 20 vezes a que o Sol entrega à Terra pelas contas da reportagem", e, para caber no teto de 850, "a altura de um prédio de 5 a 10 andares" → "a altura de 5 a 10 andares". Motivo: os 7,3 × 10⁶ erg cm⁻² s⁻¹ são o fluxo médio σTeq⁴ = F/4 (eq. 1, p. 2; Teq = (Fbo/4σ)^¼, p. 6; "an average flux", p. 13) e tinham sido divididos pela constante solar, que é fluxo de frente; média com média dá 7.300 ÷ 340 = 21,5, e de frente, 23.900 ÷ 1.361 = 17,5. Os "5 a 10 vezes" ficaram atribuídos aos autores ("by a factor of ∼ 5 − 10", p. 13). A seção 5 (item 25), a seção 3 (item 14) e a lista da auditoria acima foram anotadas, e o verbete "Unidades CGS" de dossie.md ganhou a mesma ressalva. (2) materia.md, §10: "da solar. O Sol brilha umas 1.400 vezes mais," → "da solar. A cobertura de 12 de dezembro registrou 1,3 milésimo no estudo das luas, diferença que este artigo não comenta. Pelo valor adotado, o Sol brilha umas 1.400 vezes mais,". Motivo: a matéria de 12 de dezembro publicou 1,3 milésimo (Vanderburg et al., arXiv:2612.13875, Tabelas 1 e 2: 1,30 × 10⁻³ L☉), e este artigo adota ~7 × 10⁻⁴ L☉ (p. 2) sem comentar a diferença; a pendência 12 foi completada. (3) materia.md, §19: "A fotoevaporação nunca passa" → "A fotoevaporação, perda de gás aquecido pelo ultravioleta das estrelas, nunca passa". Motivo: era a primeira menção do termo, sem explicação; no artigo, o EUV de θ¹ Ori C ioniza e aquece o gás a ~10⁴ K (p. 4 e 5). (4) figuras.json, fig07, legenda_pt: "a água poderia condensar sob pressões de 1 a 10 bar" → "a água poderia condensar numa atmosfera fina e de peso molecular alto, sob pressões de 1 a 10 bar". Motivo: a legenda cortava a condição da original ("out of a thin, high mean molecular weight atmosphere", p. 12; também p. 13). (5) post-blog.md, 4º parágrafo: "pelo Telescópio Espacial James Webb [...] luas de fora do Sistema Solar. Teriam de 3 a 9 raios terrestres e voltas de 1 a 5 dias." → "pelo telescópio James Webb [...] luas fora do Sistema Solar. Pelo novo artigo, teriam 3 a 9 raios terrestres e voltas de 1 a 5 dias." Motivo: logo depois da cobertura de 12 de dezembro, os números pareciam daquele estudo, que deu períodos de 0,82 dia a uns cinco dias; são deste artigo e incertos ("∼ 1 − 5 days", "remain uncertain", p. 2), como já diz o §4 da reportagem. Não foi aplicado o achado que trocava, no mesmo trecho, "1 a 5 dias" por "0,8 a 5 dias": com a atribuição, a frase fica fiel à fonte e igual à reportagem, e a contradição com a edição de 12 de dezembro deixa de existir. (6) post-blog.md, 8º parágrafo: "num vento que passa da velocidade do som, como vapor de panela no fogo. [...] dá a volta em uns 3 dias e chega" → "num vento mais rápido que o som, como vapor de panela fervendo. [...] gira em uns 3 dias, pelas contas da reportagem, e chega". Motivo: o período é conta da redação (terceira lei de Kepler, seção 5, item 9); o artigo dá só a = 8 × 10⁻³ UA e ~500 K (p. 2). (7) post-blog.md, 14º parágrafo: "um décimo de milésimo do ar de uma lua com a massa da Terra" → "0,01% do ar de uma lua de massa terrestre com 0,1% de gás". Motivo: o 10⁻⁴ da eq. 18 vale para "a 1M⊕ moon with a 0.1% mass atmosphere" (p. 7). (8) post-blog.md, 16º parágrafo: "Se existirem, as luas “precisam" → "Se existirem, sugere a análise, as luas “precisam". Motivo: o corte da citação tirava o "Our analysis suggests" (p. 13). (9) kit.json, seo.titulo: "Possíveis exoluas de STORM 58 perderiam o ar entre 'duas fogueiras'" → "Possíveis exoluas leves de STORM 58 perderiam o ar entre 'duas fogueiras'" (73 caracteres). Motivo: só as luas de massa baixa e intermediária perdem o ar, e as de massa alta o guardam (resumo, p. 1; Figura 4, p. 10; p. 13). (10) kit.json, seo.linha_fina e 3º parágrafo do meta-texto: "mexer no clima" → "mexer no tempo meteorológico". Motivo: o artigo fala em "weather" (p. 1, p. 6 e p. 13), como já dizem a reportagem, a postagem e a chamada. (11) editorial.json, chamada_redes, segunda linha: "Uma eventual supernova quase não levaria gás dessas luas, calcula o estudo teórico, mas poderia mexer no tempo e na química do ar delas, especulam os autores." → "Uma supernova levaria pouco gás, calcula o estudo, mas poderia mexer no tempo e na química do ar, especulam os autores." Motivo: a chamada tinha 376 caracteres, acima do teto de 340 de formatos.md; ficou com 337, mantendo a separação entre o cálculo e a especulação ("We speculate", p. 1). O item 4 da auditoria acima fica como registro da versão anterior. (12) Contagens regravadas com os números do validador: editorial.json, estimativa_palavras 5880 → 5929; kit.json, seo.contagem_palavras 822 → 825 (contagem_paragrafos segue 18); a pendência 20 foi atualizada.

Estado final: reportagem com 5.929 palavras, 45 parágrafos e 8 figuras; corpo da postagem com 825 palavras e 18 parágrafos, 849 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post aprovados, sem erro nem aviso.
