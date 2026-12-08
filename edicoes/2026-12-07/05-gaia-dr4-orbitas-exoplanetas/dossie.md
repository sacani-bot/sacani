# Dossiê — Gaia DR4: determinação de órbitas astrométricas para a descoberta de exoplanetas

Fonte lida integralmente: Sahlmann et al. (2026), "Gaia Data Release 4: Astrometric orbit determination for exoplanet discovery", arXiv:2612.02820v1 [astro-ph.EP], 20 páginas, 19 figuras, 2 tabelas no texto e 3 tabelas de apêndice. Também lidos: a página do arXiv e o post do Astrobiology.com de 7 de dezembro de 2026, que reproduz o resumo e não traz informação nova.

Estágio de publicação: o arXiv registra "Accepted for publication by A&A as part of the Gaia DR4 special issue". O PDF traz "Received 24 September 2026; accepted 7 November 2026" e o cabeçalho "A&A proofs: manuscript no. aa63254-26". O artigo foi aceito pela revista Astronomy & Astrophysics, mas ainda não tem volume nem página; o DOI de revista 10.1051/0004-6361/202663254, que pela numeração da revista corresponde ao manuscrito aa63254-26, já está registrado em doi.org, embora o arXiv ainda não o traga. Não escrever "publicado na A&A". Licença da versão do arXiv: CC BY 4.0.

Nomes: o PDF dá só as iniciais dos autores. O primeiro autor, "J. Sahlmann", aparece no registro de envio do arXiv como "Johannes Sahlmann" (campo "From"), e o PDF o indica como autor correspondente (ESA). Usar "Johannes Sahlmann" só com essa origem; os demais autores ficam com as iniciais ou só o sobrenome.

---

## 1. Fato central

Uma equipe de 24 pesquisadores do consórcio de processamento de dados do Gaia (DPAC), liderada por J. Sahlmann (ESA, Centro Europeu de Astronomia Espacial, perto de Madri), descreve o programa que processou os primeiros 66 meses de observações do satélite Gaia, da ESA, para o quarto catálogo de dados da missão (Gaia DR4). Esse processamento produziu 150.830 soluções de órbitas astrométricas, isto é, medidas do "bamboleio" de estrelas provocado por companheiros invisíveis. Cerca de 1% dessas soluções tem função de massa pequena o bastante para um companheiro de massa planetária. Entre elas estão órbitas de estrelas que já se sabia terem planetas gigantes e descobertas novas, que são a base do catálogo de candidatos a exoplanetas do DR4. É a primeira aplicação em grande escala da astrometria à descoberta de exoplanetas, e os autores dizem que ela abre caminho para o primeiro censo completo dos planetas gigantes temperados.

---

## 2. Inventário de dados (na ordem das seções da fonte)

### Página 1: cabeçalho, autoria, resumo

- Cabeçalho: "Astronomy & Astrophysics manuscript no. aa63254-26", "©ESO 2026", data "December 3, 2026" (p. 1). Carimbo do arXiv na margem: "arXiv:2612.02820v1 [astro-ph.EP] 1 Dec 2026" (p. 1).
- São 24 autores, na ordem: J. Sahlmann, J.-B. Delisle, B. Holl, D. Ségransan, A. Sozzetti, M. Pinamonti, D. Barbato, A. Barbieri, C. Cantero, M. Chritin, P. Giacobbe, M. G. Lattanzi, E. Licata, F. Arenou, A. Barbier, P. Gavras, G. Gracia-Abril, N. Leclerc, D. Mohamed, A. Polidoro, J. Portell, W. Roux, G. Sadowski e D. Teyssier (p. 1).
- São 17 afiliações (p. 1):
  1. ESA, European Space Astronomy Centre (ESAC), Villanueva de la Cañada, Madri (Sahlmann, Teyssier);
  2. Departamento de Astronomia da Universidade de Genebra, Chemin Pegasi 51, Versoix (Delisle, Holl, Ségransan, Barbieri, Cantero, Chritin);
  3. Departamento de Astronomia da Universidade de Genebra, Ch. d'Ecogia 16, Versoix (Holl);
  4. INAF – Osservatorio Astrofisico di Torino, Pino Torinese (Sozzetti, Pinamonti, Giacobbe, Lattanzi, Licata);
  5. INAF – Osservatorio Astronomico di Padova (Barbato, Barbieri);
  6. Departamento de Física e Astronomia G. Galilei, Universidade de Pádua (Barbieri);
  7. GEPI, Observatoire de Paris, Université PSL, CNRS, Meudon (Arenou, Leclerc);
  8. CNES Centre Spatial de Toulouse (Barbier, Roux);
  9. Starion for ESA, ESAC, Madri (Gavras);
  10. Institut d'Astronomie et d'Astrophysique, Université Libre de Bruxelles (Sadowski);
  11. Gaia DPAC Project Office, ESAC, Madri (Gracia-Abril);
  12. Astronomisches Rechen-Institut, Zentrum für Astronomie der Universität Heidelberg (Gracia-Abril);
  13. Thales Services Numériques for CNES, Toulouse (Polidoro);
  14. SII for CNES, Toulouse (Mohamed);
  15. Institut de Ciències del Cosmos (ICCUB), Universitat de Barcelona (Portell);
  16. Institut d'Estudis Espacials de Catalunya (IEEC), Castelldefels (Portell);
  17. Departament de Física Quàntica i Astrofísica (FQA), Universitat de Barcelona (Portell).

  Atribuição de afiliações conferida pelos números sobrescritos da p. 1; Portell tem as afiliações 15, 16 e 17.
- O artigo foi recebido em 24 de setembro de 2026 e aceito em 7 de novembro de 2026 (p. 1).
- Resumo (p. 1):
  - as primeiras órbitas astrométricas do Gaia de estrelas com exoplanetas saíram no Gaia DR3, a partir de 34 meses de dados;
  - o processamento do DR4 trabalhou com os primeiros 66 meses;
  - ele produziu 150 830 soluções orbitais, publicadas em quatro tabelas do arquivo do DR4;
  - a maioria é de órbitas keplerianas simples, mas as tabelas trazem também as únicas soluções astrométricas do DR4 que identificam sistemas triplos não resolvidos (uma órbita kepleriana somada a acelerações, ou a uma segunda órbita kepleriana);
  - "Roughly 1 %" tem funções de massa pequenas, compatíveis com companheiros exoplanetários;
  - o DR4 publica as séries temporais astrométricas de todas as fontes.
- Palavras-chave: astrometria; planetas e satélites (detecção); anãs marrons; binárias; catálogos (p. 1).

### Seção 1: introdução (p. 1–2)

- O potencial do Gaia para descobrir planetas gigantes foi reconhecido desde o início do projeto (Lindegren et al. 1994; Perryman et al. 2001). "Três décadas e milhares de descobertas de exoplanetas depois", continua de pé a promessa de que o Gaia fará o primeiro censo completo dos gigantes temperados (p. 1).
- O Gaia DR3 (Gaia Collaboration et al. 2016, 2023b) entregou dezenas de órbitas astrométricas de sistemas com exoplanetas conhecidos (Gaia Collaboration et al. 2023a) e as primeiras descobertas de exoplanetas por astrometria do Gaia (Stefánsson et al. 2025; Pinamonti et al. 2026) (p. 1).
- O Gaia DR4 (Gaia Collaboration et al. 2026a) é "the mission's first principal data release". É também o primeiro que pode ser medido contra as expectativas anteriores ao lançamento no que toca a exoplanetas (p. 1–2).
- O artigo descreve o "exoplanet pipeline", o programa de processamento do DR4 dedicado a determinar órbitas astrométricas (p. 2). A verificação científica para exoplanetas está em outros artigos do DR4 (Gaia Collaboration et al. 2026b, c), assim como o uso das tabelas do arquivo (de Bruijne et al. 2026) (p. 2).
- O programa do DR3 está descrito em Holl et al. (2023b). No DR3 havia só mais um programa para binárias astrométricas (Halbwachs et al. 2023); no DR4 há vários (p. 2):
  - "unresolved binary pipeline" (Arenou et al. 2026): evolução do método de Halbwachs, otimizado para velocidade. Usa busca em grade para achar periodicidades, testa um conjunto menor de modelos (aceleração e uma órbita kepleriana) e foi aplicado a "∼118 million stars out to 500 pc or G < 16.5 mag";
  - "resolved binary pipeline" (Dsilva et al. 2026): trata pares de fontes espacialmente resolvidos;
  - "constrained exoplanet pipeline" (Pinamonti et al. 2026): processou "several hundred" sistemas com exoplanetas conhecidos, usando velocidades radiais da literatura como restrição.
- O objetivo do programa de exoplanetas é permitir um levantamento homogêneo de descobertas de órbitas de exoplanetas com as séries temporais astrométricas do DR4 (p. 2).

### Seção 2: entradas do programa (p. 2–3)

- A seleção das fontes teve três critérios: considerações astrofísicas, garantir que grupos específicos fossem processados e o tempo de computação. Processar as 2,8 bilhões de fontes do Gaia não era viável e "would have made little sense", porque a maioria está longe demais para que se detectem órbitas de exoplanetas (p. 2).
- 2.1. A maior parte da amostra é limitada em volume: fontes a até ∼200 pc, um compromisso entre a sensibilidade a planetas gigantes e o tempo de computação. O critério foi ϖ + σϖ > 5 mas na paralaxe da solução astrométrica central do DR4 (Hernandez et al. 2026) (p. 2).
- A amostra foi complementada com as ∼20 000 fontes processadas no DR3 (Holl et al. 2023b, Sect. 5.2.1), que incluem estrelas com exoplanetas conhecidos a qualquer distância (p. 2).
- Uma lista de estrelas possivelmente jovens, alvos de levantamentos de imageamento direto (Desidera et al. 2021; Janson et al. 2021), foi considerada, mas já estava dentro da amostra por volume (p. 2).
- Total de fontes únicas: 5 798 902 (p. 2).
- 2.2. A entrada são as séries temporais astrométricas: o produto "epoch_astrometry" publicado no DR4, gerado pelo processamento astrométrico central (Hernandez et al. 2026). São medidas individuais em projeção no plano tangente, relativas a uma posição de referência, dadas CCD por CCD. São unidimensionais: a astrometria por época só é determinada na direção de varredura ("along-scan") do Gaia (p. 2).
- 2.2.1. Cada passagem pelo campo de visão (FoV) tem dez medidas: uma do CCD SkyMapper (SM) e nove dos CCDs do Campo Astrométrico (AF1 a AF9). Cada passagem recebe um identificador "transit_id". Os dados do SM têm resolução menor e calibração pior, por isso foram descartados (p. 2).
- Filtros principais (p. 2):
  - só medidas along-scan;
  - descartar o SkyMapper;
  - descartar dados anteriores a 29 de novembro de 2014, cerca de 127 dias depois de 25 de julho de 2014. O corte removeu ∼6% do intervalo total e foi motivado por um leve aumento de ruído notado nos testes. O texto diz: "However, it should have been removed during operations. We recommend that users disregard this filter and consider using the full available data timespan";
  - aceitar só os valores 0 e 8192 do campo "ccd_proc_flags", o que elimina centroides afetados por saturação e outros efeitos.
- Rejeição de valores discrepantes: se um transit_id tem pelo menos cinco centroides válidos, calculam-se a mediana e o desvio absoluto mediano σMAD, e descarta-se toda medida a mais de 3σMAD da mediana. Um transit_id com menos de cinco medidas depois da filtragem é descartado (p. 2–3).
- As medidas de cada passagem são combinadas numa só por média ponderada, com a incerteza correspondente. Isso reduz o volume de dados em cerca de uma ordem de grandeza (uma média por passagem em vez de nove medidas AF) e melhora as propriedades estatísticas. O cálculo analítico da probabilidade de falso alarme supõe amostragem quase regular; a epoch_astrometry é "clumpy" (agrupada), mas a série combinada é menos agrupada (p. 3).
- Detalhes no material online. O campo booleano "al_ccd_used", no produto "nss_epoch_flags" acessível por DataLink, permite reconstruir quais medidas foram usadas (p. 3).
- 2.2.2. As fontes com ϖ > 5 mas e com velocidade radial disponível tiveram a epoch_astrometry corrigida da "aceleração de perspectiva", antes da combinação, como no DR3 (p. 3).
- 2.2.3. Por erro nos filtros fixos da rodada original, quase todas as observações de estrelas mais brilhantes que G < 5,7 foram descartadas, e essas "∼3400 stars" ficaram sem órbita (p. 3).
  - Os valores 9024 e 9040 (AF1) e 832 (AF2–AF9) de ccd_proc_flags, previstos para o "gate 4" (a menor exposição possível, usada nas estrelas mais brilhantes), foram aplicados por engano ao "gate 0".
  - Efeito: todas as observações de G < 5,7 foram descartadas, e algumas observações de estrelas de G ≃ 11–12 escaparam do filtro.
  - Para recuperar as estrelas muito brilhantes, fez-se uma "rodada suplementar" com a configuração pretendida.
  - Daí as quatro tabelas: "nss_two_body_orbit" e "nss_multiple_orbits" (rodada original), "nss_two_body_orbit_supp" e "nss_multiple_orbits_supp" (rodada suplementar).

### Seção 3: arquitetura do programa (p. 3–6)

- O algoritmo mudou muito em relação ao DR3. Agora usa métodos analíticos para testar um conjunto predefinido de modelos de complexidade crescente; o "melhor" é escolhido pelo critério de informação bayesiano (BIC), e as soluções publicadas vêm de um estimador de máxima verossimilhança (p. 3).
- 3.1. Modelagem semelhante à de Holl et al. (2023b), ampliada com termos de aceleração, termos ligados ao ângulo de varredura e modelos com duas órbitas keplerianas. A entrada é a abscissa along-scan w (campo "centroid_pos_al"). Num sistema binário, sem ruído, os dados são a soma de um modelo de fonte isolada, wss, e de um modelo kepleriano, wK1, que descreve o movimento do fotocentro em torno do baricentro (p. 3).
- 3.1.1. A Eq. 1 é o modelo de fonte isolada: wss = (Δα⋆ + μα⋆ t) sin ψ + (Δδ + μδ t) cos ψ + ϖ fϖ (p. 3).
  - Δα⋆ e Δδ são deslocamentos em relação ao ponto de referência; μ são os movimentos próprios;
  - t é contado desde a época de referência do DR4, J2017.5;
  - ϖ é a paralaxe e fϖ o fator de paralaxe;
  - ψ é o ângulo de varredura: ψ = 0 com o campo de visão indo para o norte local e ψ = 90° indo para o leste local.
- 3.1.2. Companheiros de período longo podem produzir desvios quadráticos ou cúbicos, modelados com termos de aceleração e de "jerk" (a derivada da aceleração), Eqs. 2 e 3. Os parâmetros são T_ep = 2017,5, T_A = 1,5 ano juliano e T_B = 2,0 anos julianos, constantes escolhidas para minimizar correlações (Hernandez et al. 2026, Sect. 6.2) (p. 3–4).
- 3.1.3. Uma órbita kepleriana tem sete parâmetros (p. 4):
  - o período P;
  - a época de passagem pelo periastro T0;
  - a excentricidade e;
  - a inclinação i;
  - o nodo ascendente Ω;
  - o argumento do periastro ω;
  - o semieixo maior do fotocentro a0.

  Os coeficientes de Thiele-Innes A, B, F e G (Eqs. 4–7) linearizam parte das equações. A equação de Kepler e as coordenadas elípticas estão nas Eqs. 8–10, e o modelo de uma órbita na Eq. 11. Os parâmetros não lineares do ajuste são a frequência ν = 1/P (ciclos por dia), a excentricidade e a anomalia média na época de referência (Eq. 12), escolhidos por tornar o ajuste mais robusto para companheiros de período longo.
- 3.1.4. Sinais ligados ao ângulo de varredura (Holl et al. 2023a) podem ser confundidos com movimento orbital, por exemplo em binárias marginalmente resolvidas. Como as assinaturas são previsíveis, são modeladas com harmônicos ímpares do ângulo de varredura, k = 3 até m (Eq. 13; Audard et al. 2026) (p. 4).
- 3.2. Foram avaliados 21 modelos (Tabela 1) (p. 4–5):
  - todos têm um termo de "jitter" (ruído extra) não linear;
  - cada órbita kepleriana tem três parâmetros não lineares, e os demais termos são lineares;
  - o número de parâmetros livres vai de 6 (estrela isolada, K0A0H0) a 24 (duas órbitas com harmônicos 3 e 5, K2A0H5);
  - o modelo de uma órbita, K1A0H0, tem 13 parâmetros livres e quatro não lineares (Eq. 14);
  - só quatro modelos podem ser exportados para o arquivo (Tabela A.1): OrbitalAlternative (13 parâmetros), OrbitalAlternativeAcceleration (15), OrbitalAlternativeJerk (17) e OrbitalAlternativeMultiple (20).
- 3.3. O algoritmo principal é a adaptação para Java dos métodos de Delisle & Ségransan (2022), implementados no pacote Python "kepmodel" (Universidade de Genebra) (p. 4). Os passos:
  - ajusta-se o modelo de fonte isolada e calcula-se um periodograma linear, com órbitas supostas circulares;
  - os períodos testados vão de 1 a 50 000 dias, em 50 000 passos equidistantes em frequência;
  - a potência vem da diferença normalizada de χ² entre os modelos de fonte isolada e de órbita circular;
  - a probabilidade de falso alarme (FAP) é a chance de um pico pelo menos tão alto surgir de ruído branco. É calculada analiticamente com uma adaptação do algoritmo de Baluev (2008), que vale também com dados agrupados;
  - o jitter é ajustado antes do periodograma;
  - sistemáticas correlacionadas ao longo de várias passagens vêm sobretudo do ângulo de varredura: a FAP fica "rightfully low", porque há um sinal periódico, mas ele não é orbital. Esses casos são tratados por comparação de modelos e por filtros (Sect. 4.2);
  - identificado um período significativo, estimam-se analiticamente todos os elementos orbitais por decomposição de Fourier (frequência fundamental e primeiro harmônico) e faz-se um ajuste local de máxima verossimilhança com derivadas parciais analíticas;
  - o uso de equações linearizadas e fórmulas analíticas torna o algoritmo "very efficient and fast" (p. 4–5).
- 3.3.1. O jitter σjit é somado em quadratura às incertezas (Eq. 15). O programa não usa o TUWE (Arenou et al. 2026). Durante o periodograma, para economizar tempo, o jitter fica fixo no valor do ajuste anterior (p. 5).
- 3.4. As métricas de ajuste são o χ² (Eq. 16), o χ² com jitter (Eq. 17), a log-verossimilhança (Eqs. 18–19) e o BIC = −2 ln L + k ln n (Eq. 20; Schwarz 1978), com k parâmetros livres e n medidas. Sobre o uso do BIC no Gaia, ver Ranalli et al. (2018) (p. 5).
- 3.5. Avaliação condicional, para ganhar eficiência (p. 5–6):
  - primeiro o modelo de fonte isolada e o periodograma;
  - aceleração, jerk e uma órbita só são avaliados se a FAP do maior pico for menor que 0,5;
  - para ajustar um modelo, o número de "visibility periods" da fonte tem de ser pelo menos o número de parâmetros mais dois. Um visibility period é um grupo de observações separado dos outros por pelo menos quatro dias (nota 5);
  - há vários caminhos até o modelo de duas órbitas (Fig. A.1).

### Seção 4: implementação e execução (p. 6–7)

- O programa está em Java, como todos os programas operacionais do DPAC (Gracia-Abril et al. 2026). A rodada final foi feita num dos centros de processamento do DPAC, no Centro Espacial de Toulouse da agência espacial francesa (CNES), o "DPCC" (Barbier & Guerrier 2025) (p. 6).
- "The main operational run completed on 19 November 2025 after an elapsed time of almost 32 hours." Ela produziu 5 798 902 conjuntos de soluções, um por fonte (p. 6).
- A rodada suplementar terminou em 4 de abril de 2026 (p. 6).
- 4.1. Seleção de modelos, feita no DPCC pelo "combination pipeline" (Arenou et al. 2026) (p. 6):
  - os modelos são ordenados pelo BIC, e BIC menor indica ajuste melhor;
  - os modelos de duas órbitas são separados dos demais, e o melhor deles só é aceito se seu BIC for melhor "by at least 20", uma penalidade extra contra falsas detecções;
  - se o melhor modelo não for kepleriano (estrela isolada, aceleração ou jerk), a solução é suprimida;
  - resultado: "1 959 283 Keplerian solutions" do tipo "OrbitalAlternative*".
- 4.2. Filtros aplicados fora do processamento principal, em sequência, à solução de uma órbita (p. 6):
  1. ϖ/σϖ > 2, paralaxe significativa;
  2. a0,1/σa0,1 > 0,5, semieixo maior significativo;
  3. Δν1,best = |1/P1 − 1/P(K1A∗H3,best)| < 0,0015 dia⁻¹: o período tem de ser robusto quando se incluem os termos de ângulo de varredura. Esses sinais costumam aparecer em períodos ≲ 100 d (Holl et al. 2023a), por isso o critério foi feito para órbitas curtas (P ≲ 600 d). O limiar corresponde a cerca de três ciclos de deriva de frequência ao longo do período do DR4;
  4. f_m,1 < 0,5 M⊙, função de massa astrométrica pequena (Halbwachs et al. 2023, Eq. 13), com f_m = 365,25² · a0³ / (P² · ϖ³) (Eq. 21; P em dias, a0 e ϖ em mas);
  5. ΔBIC_K0 = BIC_K0A∗H∗ − BIC1 > 0: o modelo kepleriano tem de vencer a melhor família não kepleriana.
- Os filtros reduzem o número de soluções em uma ordem de grandeza. Eliminam soluções espúrias de período curto e grande amplitude e as "faixas verticais" causadas pelo ângulo de varredura. O que sobra cobre toda a faixa de períodos, com concentração em torno de 1000–2000 d (p. 6).
- Números da Fig. 1 (rodada original, uma órbita): todas as candidatas, 1 385 553; depois do filtro 1, 869 099; do 2, 574 853; do 3, 242 119; do 4, 136 569; do 5, 132 616 (= publicadas) (p. 7).
- A Fig. A.2 mostra a FAP do periodograma em função do período. A população principal, de período longo, tem FAP muito pequena; uma pequena população de órbitas curtas tem FAP mais alta (p. 6).
- Para duas órbitas há restrições extras sobre a segunda: a0,2/σa0,2 > 0,5; Δν2,best < 0,0015 dia⁻¹; f_m,2 < 0,5 M⊙; ΔBIC_K1 > 0 (p. 7).
- 4.3. Efeito colateral do filtro Δν (p. 7):
  - o filtro exigia que o modelo K1A3H3 tivesse sido avaliado, o que exige no mínimo 21 visibility periods;
  - fontes com menos foram descartadas, "although there was no indication of them being spurious";
  - 300 soluções da rodada original passaram por todos os outros filtros e caíram só neste; seus identificadores estão na Tabela A.3;
  - exemplos: as estrelas muito brilhantes HD 59380, HD 169830 e HD 9770, que têm planetas gigantes ou binárias conhecidos, mas cujas órbitas não foram publicadas;
  - por isso, "the published compilation of astrometric orbits from the exoplanet pipeline is incomplete".
- 4.4. Tabelas do arquivo (p. 7):
  - as soluções finais foram carregadas na Gaia Main DataBase (MDB) e mapeadas para o modelo de dados pela unidade "catalogue access";
  - ficam em gaiadr4.nss_two_body_orbit e gaiadr4.nss_multiple_orbits (rodada original) e nas versões "_supp" (rodada suplementar);
  - uma solução suplementar só foi publicada se a tabela original não tivesse solução do mesmo tipo para a mesma fonte;
  - as tabelas nss_two_body_orbit trazem também soluções de outros programas (binárias espectroscópicas, por exemplo); as nss_multiple_orbits só trazem resultados deste programa;
  - o algoritmo trabalha com os parâmetros de Thiele-Innes, mas o arquivo traz também os elementos de Campbell (a0, i, ω, Ω) e suas correlações;
  - variâncias infinitas foram substituídas por valores fixos muito grandes, sinalizados no campo "flags".

### Tabela 2 (p. 8): número de soluções por tipo

| Tabela | Tipo | N |
|---|---|---|
| nss_two_body_orbit | OrbitalAlternative | 132 616 |
| nss_multiple_orbits | OrbitalAlternativeAcceleration | 8 680 |
| nss_multiple_orbits | OrbitalAlternativeJerk | 4 073 |
| nss_multiple_orbits | OrbitalAlternativeMultiple | 1 065 |
| nss_two_body_orbit_supp | OrbitalAlternative | 3 243 |
| nss_multiple_orbits_supp | OrbitalAlternativeAcceleration | 732 |
| nss_multiple_orbits_supp | OrbitalAlternativeJerk | 384 |
| nss_multiple_orbits_supp | OrbitalAlternativeMultiple | 37 |

Somas conferidas:
- total: 150 830;
- uma órbita (original + suplementar): 135 859, número que aparece nas Figs. 4 e 5;
- aceleração: 9 412; jerk: 4 457; duas órbitas: 1 102, números que aparecem na Fig. A.3.

### Seção 5: resultados (p. 8–11)

- A Fig. 2 mostra a distribuição de magnitudes. A rodada suplementar acrescentou as estrelas muito brilhantes e, pela mudança de configuração, também algumas soluções para fontes mais fracas (G ≃ 10–13). Como 771 fontes têm duas soluções independentes de tipos diferentes, as quatro tabelas somam 150 830 soluções para 150 059 fontes únicas (p. 8).
- A Fig. 3 é o diagrama cor-magnitude: o programa determinou órbitas para "a large variety of stellar types" (p. 8).
- 5.1.1. Distribuição das inclinações (p. 8):
  - supondo órbitas orientadas ao acaso no espaço, o cosseno da inclinação deveria ser uniforme com um instrumento perfeito;
  - a natureza unidimensional da astrometria do Gaia reduz a sensibilidade a órbitas vistas de perfil (cos i ∼ 0);
  - o modelo matemático suprime órbitas vistas de frente (cos i ∼ ±1) quando a razão sinal-ruído é baixa (Gaia Collaboration et al. 2023a);
  - a distribuição de períodos é bimodal. Separando em P = 10 d, as órbitas curtas não se distribuem como esperado, e a contaminação por órbitas espúrias é "much larger" nesse grupo, consequência de critérios de qualidade que não dependem do período;
  - para P > 10 d a distribuição é a esperada;
  - para P > 100 d e significância > 10, há "excellent match" com o modelo empírico de sensibilidade, exceto na região de órbitas vistas de frente afetada pelo "noise bias";
  - "Overall this validates the orbit solutions generated by the exoplanet pipeline" (p. 8).
- Nas soluções com mais de um companheiro (Fig. A.3), aceleração e jerk estão contaminados por soluções espúrias vistas de perfil, o que pode ser mitigado com um corte de significância do semieixo maior. As soluções de duas órbitas ficam perto da distribuição uniforme graças à penalidade de BIC mais rigorosa (p. 8).
- 5.1.2. Cerca de 84 000 fontes com solução OrbitalAlternative têm também solução "Orbital" ou "OrbitalPoorlyConstrained" do programa de binárias não resolvidas na mesma tabela, e ∼360 na tabela suplementar. A comparação cruzada está em Arenou et al. (2026) (p. 9).
- 5.1.3. 12 405 fontes têm solução OrbitalAlternative e solução de binária espectroscópica SB1. No subconjunto de 10 531 soluções com significância > 10, a concordância é "generally excellent" (Fig. A.4). O pequeno grupo com período SB1 muito menor que o astrométrico pode corresponder a sistemas triplos. A maioria é de estrelas binárias, mas a comparação valida de forma independente os períodos (p. 9).
- 5.1.4. Há 1 065 soluções OrbitalAlternativeMultiple (Fig. A.6). Em 60 delas, o programa espectroscópico achou solução dupla SB1 ("SB1SB1"), e os períodos das duas órbitas "agree remarkably well" (Fig. A.5). As inclinações mútuas estão em Gaia Collaboration et al. (2026b) (p. 9).
- 5.1.5. Exoplanetas conhecidos (p. 9):
  - cruzamento com o NASA Exoplanet Archive (Christiansen et al. 2025), consultado em 19 de setembro de 2025;
  - exigindo concordância do período dentro de σP, resultam 36 sistemas únicos, "which demonstrates that the Gaia pipeline indeed detects the astrometric orbits for a significant sample of known giant exoplanets";
  - um sistema conhecido pode ficar de fora desse teste simples, por exemplo se recebeu solução em nss_multiple_orbits ou se está além de 200 pc;
  - Gaia Collaboration et al. (2026c) discute ∼100 sistemas conhecidos.
- 5.2. Sistemas com função de massa pequena (p. 9–10):
  - as soluções OrbitalAlternative cobrem G ≃ 2,2–20,8 e semieixo maior de 0,025 a 600 mas; 8 287 órbitas têm semieixo menor que 0,1 mas;
  - a borda inferior da distribuição segue a incerteza mediana das séries (curva cinza);
  - para G < 3 essa métrica despenca porque o modelo de calibração da solução central não está disponível, e o termo correspondente é zerado;
  - a dispersão dos resíduos (curva azul) acompanha a precisão de G = 6 a 20; nas fontes mais brilhantes, para as quais o Gaia "was not initially designed", sistemáticas não modeladas elevam os resíduos.
- Como o corte f_m,1 < 0,5 M⊙ é generoso, a maioria dos sistemas é de estrelas binárias. Os autores tratam como candidatos a sistemas com exoplanetas os que têm f_m,1 < 10⁻⁶ M⊙, sem levar em conta a massa da estrela. O limiar corresponde a companheiros escuros de 16,7, 10,5 e 6,7 massas de Júpiter em torno de estrelas de 2, 1 e 0,5 M⊙ (p. 9). A caracterização física e a identificação de binárias gêmeas com funções de massa muito pequenas ficam para Gaia Collaboration et al. (2026b, c) (p. 10).
- São 1 293 soluções OrbitalAlternative com f_m,1 < 10⁻⁶ M⊙ (Fig. 6). Têm predominantemente semieixos pequenos (a0,1 < 2 mas). As inclinações têm a forma esperada (Fig. A.7) e as posições se distribuem uniformemente no céu (Fig. A.8) (p. 10).
- 5.3. Comparação com limiares de detecção (p. 10):
  - Perryman et al. (2014) e Lammers & Winn (2026) estimaram quantos planetas gigantes o Gaia descobriria, com hipóteses sobre a frequência de planetas, o desempenho do Gaia e os limiares;
  - os autores usam os 1 293 sistemas, sem considerar a contaminação por binárias gêmeas;
  - métricas de Perryman: Δχ² = χ²(isolada) − χ²(binária) e S/N = a0/σ̄l;
  - "essentially all" as soluções têm S/N > 1 e Δχ² > 30; a relação de Perryman et al. (2014, Fig. 8) vale aproximadamente, com Δχ² um pouco maior em média;
  - Perryman definiu os limiares 30 ("marginal"), 50 ("reliable") e 100 ("well-determined"); cerca de metade do rendimento que ele previu para o DR4 tinha Δχ² = 30–50;
  - aqui, só 5% dos sistemas caem nessa faixa, e 74% têm Δχ² > 100;
  - Lammers & Winn (2026) usaram Δχ² > 50 e notaram que 30 é fraco demais. Nas simulações deles, Δχ² = 50 equivale a ΔBIC ≃ 19 e S/N ≃ 1,5, os limiares da Fig. 8;
  - como a seleção usou ΔBIC > 0, cerca de 17% ficam abaixo de 19; fora isso, a maior parte concorda com os limiares de Lammers & Winn;
  - ∼74% com Δχ² > 100 é um limiar que não foi imposto, mas resultou da combinação dos filtros. Como ele está muito acima dos limiares das previsões, espera-se que o número de detecções na mesma amostra fique abaixo das simulações (p. 10).
- Frações da Fig. 7, por caixa:
  - S/N entre 0,5 e 2: 0,01 (Δχ² > 100), 0,08 (50–100), 0,04 (30–50);
  - S/N 2–3: 0,14, 0,10, 0,01;
  - S/N > 3: 0,59 (Δχ² > 100), 0,03 (50–100).

  Relação teórica: Δχ² = 14(S/N)² (p. 10).
- Frações da Fig. 8: 0,01 (S/N < 1,5 e ΔBIC > 19), 0,82 (S/N > 1,5 e ΔBIC > 19), 0,03 (S/N < 1,5 e ΔBIC < 19), 0,14 (S/N > 1,5 e ΔBIC < 19) (p. 11).
- 5.4. Fontes com soluções espúrias no DR3 (p. 11):
  - depois do DR3, quatro soluções falsas-positivas (três candidatas a exoplaneta e uma candidata a binária) foram identificadas e publicadas como "known issues";
  - a causa foi um erro de conversão no software de processamento do DR3 (Sahlmann 2025);
  - nenhuma dessas quatro fontes tem solução significativa no DR4, e a epoch_astrometry do DR4 "shows no significant periodicity whatsoever", o que confirma que eram falsos positivos;
  - os dados de HIP 66074 não mostram excesso de sinal: a assinatura astrométrica do exoplaneta descoberto por velocidade radial por Sozzetti et al. (2023) não aparece no DR4;
  - a órbita do DR3 dessa estrela foi validada por engano porque as velocidades radiais mostravam variação com período e fase que coincidiam por acaso com a órbita espúria;
  - Sozzetti et al. (2023) já tinham discutido a dificuldade de conciliar a órbita do DR3 com as velocidades radiais de alta precisão; "the issue has now been settled with Gaia DR4", confirmando a análise de Sahlmann (2025).

### Seção 6: discussão (p. 11–12)

- O programa usa a astrometria por época de estrelas próximas, ajusta por máxima verossimilhança um conjunto predefinido de modelos, escolhe o "melhor" e elimina soluções espúrias com filtros empíricos. As soluções com função de massa pequena permitem estudar a distribuição de massas dos planetas gigantes e sistemas com várias órbitas (Gaia Collaboration et al. 2026b) e compilar o catálogo de candidatos do DR4 (Gaia Collaboration et al. 2026c). Há representações de órbitas nas Figs. A.9–A.11 (p. 11).
- O DPAC fez escolhas por restrições práticas, mas buscou cobrir um espaço de parâmetros o mais amplo possível, com o mínimo de ajuste fino. A epoch_astrometry agora é pública, e qualquer pessoa pode refazer a tarefa de forma independente (p. 11).
- O artigo orienta a comunidade a desenvolver programas alternativos (p. 11):
  - há oportunidades em abordagens sob medida para os extremos (estrelas muito brilhantes, vermelhas ou fracas);
  - as diferenças entre as rodadas original e suplementar mostram que mudanças sutis na seleção dos dados de entrada têm efeitos significativos;
  - o tratamento das soluções espúrias pode ser melhorado, o que daria mais detecções robustas;
  - existe uma tabela relacionada, gaiadr4.spurious_signal (nota 9).
- 6.1. Função de seleção e completeza (p. 11):
  - os filtros "also eliminated genuine orbital signals to an extent that has not been fully characterised";
  - a função de seleção deu amostras razoáveis para P > 10 d e contaminação significativa para P < 10 d;
  - quem quiser estudar populações tem de considerar essas limitações;
  - com a epoch_astrometry, os usuários podem criar seus próprios programas e caracterizar suas funções de seleção (Cantat-Gaudin et al. 2023; El-Badry et al. 2024);
  - os sinais de binárias parcialmente resolvidas terão de ser levados em conta;
  - para medir taxas de ocorrência de exoplanetas, anãs marrons e binárias, recomendam estudos de injeção e recuperação de sinais;
  - "not a single approach can address all science cases equally well".
- 6.2. Espaço de parâmetros não coberto (p. 11–12):
  - ir além do limite de 200 pc abrirá um novo espaço de descoberta de gigantes e "a very large reservoir" de anãs marrons companheiras, detectáveis a distâncias maiores (Holl et al. 2022);
  - o programa de binárias não resolvidas foi além de 200 pc, com um algoritmo diferente e mais simples;
  - as duas restrições do DPAC foram o tempo de computação (daí o horizonte de 200 pc) e a rigidez do código sob controle de configuração; nenhuma das duas vale para a comunidade;
  - Nougaret et al. (2025) mostraram como calcular periodogramas astrométricos para 1,8 bilhão de séries do Gaia em menos de 2 semanas, com Python e quatro nós de computação comuns (dados não publicados nem usados no DR4; nota 10);
  - melhorias possíveis: incluir os dados anteriores a 29 de novembro de 2014, "erroneously discarded"; procurar períodos menores que 1 dia (pouco relevantes para exoplanetas, úteis para outros casos); recuperar as soluções descartadas sem necessidade (Sect. 4.3).
- 6.3. Quantos exoplanetas astrométricos o DR4 pode revelar (p. 12):
  - "Expectations concerning the number of giant exoplanets to be discovered in Gaia DR4 are very high";
  - com Δχ² > 50, Lammers & Winn (2026) previram 7 500 ± 2 100 exoplanetas gigantes com menos de 13 massas de Júpiter em torno de estrelas da sequência principal, nos dados do DR4; a principal fonte de incerteza é a taxa de ocorrência de gigantes;
  - três conjuntos devem ser distinguidos:
    - (a) candidatos identificados pelo consórcio e publicados com o DR4;
    - (b) candidatos que a comunidade pode identificar nos dados do DR4;
    - (c) exoplanetas do DR4 que serão confirmados por análises da comunidade e por acompanhamento de (a) e (b);
  - (a) está em Gaia Collaboration et al. (2026c). Usa as soluções deste artigo, as de Arenou et al. (2026) e resultados de Gaia Collaboration et al. (2026b), e contém uma fração de falsos positivos. Gaia Collaboration et al. (2026b) eliminam órbitas espúrias e binárias gêmeas para chegar a uma primeira amostra robusta;
  - (a) é menor que (b);
  - (b) será compilado pela comunidade nos anos seguintes ao DR4, com o compromisso usual entre completeza e pureza;
  - "Ensemble (c) will likely take a decade to be completed", porque muitos candidatos de baixa S/N e período longo podem ser refinados com o Gaia DR5;
  - as previsões de Lammers & Winn devem ser comparadas com (c), não com (a) nem (b);
  - ainda assim, a contribuição deste programa para (a) é "much smaller than 7500", sobretudo porque o limiar efetivo está perto de Δχ² > 100 e porque ∼20% dos planetas simulados por Lammers & Winn estão além de 200 pc;
  - o outro contribuinte de (a) é o programa de binárias não resolvidas, com outro limiar e outro limite de distância;
  - a filtragem contra soluções espúrias também elimina soluções válidas, efeito não considerado nas simulações de Lammers & Winn.
- 6.4. Estrelas muito brilhantes (p. 12):
  - o Gaia não foi projetado para observar estrelas mais brilhantes que G ≲ 5,7. Mas o reconhecimento de sua importância para exoplanetas (Sahlmann 2013), somado à oportunidade técnica de eliminar o limite de brilho (Martín-Fleitas et al. 2014), levou a várias abordagens para um censo completo dessas estrelas (Sahlmann et al. 2016; Delgado et al. 2026);
  - resultado: soluções publicadas para ∼700 fontes com G < 5,7, das quais ∼9 têm funções de massa compatíveis com planetas;
  - exemplo de destaque: β Pictoris, estrela de G ≃ 3,8 que abriga β Pic b, um dos primeiros exoplanetas fotografados diretamente (Lagrange et al. 2010);
  - a órbita OrbitalAlternative do DR4 corresponde ao segundo gigante do sistema, β Pic c (Nowak et al. 2020): P1 = 1313 ± 54 d e a0,1 = 0,77 ± 0,14 mas, órbita "almost edge-on" (quase de perfil);
  - valores da literatura: P = 1202 (+26/−11) d e a0 = 0,63 ± 0,06 mas (Sutlieff et al. 2026), "in general agreement";
  - "The successful Gaia detection of exoplanet orbits around very bright stars is a further validation of the efforts made to enable Gaia very bright star observations."

### Seção 7: conclusões (p. 12–13)

- O programa produziu 150 830 soluções de órbitas keplerianas em quatro tabelas. É o único programa que modelou sistemas não resolvidos com mais de um companheiro, ou seja, sistemas triplos (acelerações e duas órbitas). As soluções de duas órbitas são relevantes para exoplanetas circumbinários (Sahlmann et al. 2015; Baycroft et al. 2026) (p. 12).
- O programa descobre órbitas de estrelas com companheiras binárias, anãs marrons e exoplanetas gigantes. Isso inclui muitos sistemas conhecidos (Gaia Collaboration et al. 2026c; Pinamonti et al. 2026) e descobertas novas (Gaia Collaboration et al. 2026b). As soluções são "a first basis for the discovery of giant exoplanets with Gaia DR4" (p. 13).
- Frases finais: "With this data release, Gaia begins to fulfil the long-awaited promise of astrometry for cool-giant exoplanets." E: "Because this is the first large-scale application of a new observational technique in the field of exoplanet science, we must expect the unexpected" (p. 13).
- Agradecimentos (p. 13):
  - missão Gaia da ESA; DPAC financiado por instituições nacionais do Gaia Multilateral Agreement (MLA);
  - NASA Exoplanet Archive (operado pelo Caltech sob contrato com a NASA); base SIMBAD (CDS, Estrasburgo);
  - softwares: astropy, scipy, numpy, ipython, pandas, matplotlib, astroquery e pystrometry (Sahlmann 2019);
  - agradecimento ao parecerista.

### Apêndice A (p. 14–20)

- A página 14 traz só o título "Appendix A: Tables and figures".
- Fig. A.1 (p. 15): fluxograma da seleção de modelos. "filter1" é FAP_Pg1 < 0,5; "filter2" é FAP_Pg2 < 0,01 e (P_Pg1 − P_Pg2)/max(P_Pg1, P_Pg2) ≥ 0,2, para evitar duas órbitas de período próximo demais, provavelmente espúrias.
- Tabela A.1 (p. 15): os quatro modelos exportáveis (13, 15, 17 e 20 parâmetros).
- Fig. A.2 (p. 15): FAP do periodograma × período para as 132 616 soluções publicadas da rodada original; a escala vertical desce até 10⁻¹⁶⁰.
- Fig. A.3 (p. 15): inclinações; N = 9 412 (aceleração), 4 457 (jerk), 1 102 (duas órbitas).
- Fig. A.4 a A.8 (p. 16): comparações SB1, SB1SB1, P2 × P1 (1 065 soluções), inclinações dos 1 293 candidatos e mapa do céu.
- Fig. A.9 (p. 17), Gaia-4:
  - identificador Gaia DR4 1457486023639239296;
  - tipo OrbitalAlternative, período de 581 d;
  - o sinal corresponde ao exoplaneta Gaia-4 b, conhecido desde o DR3;
  - eixo de tempo dos painéis: "MJD − 57936.4", cobrindo de cerca de −900 a +900 dias.
- Fig. A.10 (p. 17), β Pic: Gaia DR4 4792774797545800832, período de 1313 d; o sinal dominante corresponde ao planeta "c".
- Fig. A.11 (p. 18), PDS 70: Gaia DR4 6110141563309613056, G ≃ 11,7, período de 852 d. Alerta: o artigo não diz a que corpo corresponde esse sinal. Não escrever que é um planeta novo nem que é PDS 70 b ou c.
- Tabela A.2 (p. 19): campos das tabelas para OrbitalAlternative.
  - Campos e unidades: período (d), t_periastron (d, referência J2017.5), excentricidade, inclinação, argumento do periastro e nodo (graus), semieixo maior (mas), Thiele-Innes A, B, F, G (mas), astrometric_jitter (mas), rv_used e rv_used_in_astrometry (km/s).
  - Notas: bit_index = 262143 para OrbitalAlternative; o valor 1099511627776 de flags corresponde ao bit 40 (variância infinita substituída); rv_used indica correção de aceleração de perspectiva (valores 0, 1 e 3).
- Tabela A.3 (p. 20): os 300 identificadores de fontes descartadas pelo filtro Δν1,best (60 linhas × 5 colunas).

---

## 3. Citações possíveis (originais em inglês; atribuir "aos autores" ou "ao artigo", não a uma pessoa)

1. "the promise stands that Gaia will deliver the first comprehensive census of temperate giant exoplanets on the basis of the mission's unrivalled all-sky astrometry." (p. 1)
2. "Gaia DR4 (Gaia Collaboration et al. 2026a) is the mission's first principal data release and the first that can be measured against the pre-launch expectations in terms of exoplanet science." (p. 1–2)
3. "The purpose of the exoplanet pipeline is to enable a homogeneous exoplanet-orbit discovery survey based on the Gaia DR4 astrometric time series." (p. 2)
4. "The effect of the ∆ν1,best filter is therefore that the published compilation of astrometric orbits from the exoplanet pipeline is incomplete." (p. 7)
5. "Overall this validates the orbit solutions generated by the exoplanet pipeline." (p. 8)
6. "which demonstrates that the Gaia pipeline indeed detects the astrometric orbits for a significant sample of known giant exoplanets." (p. 9)
7. "the issue has now been settled with Gaia DR4" (p. 11, sobre HIP 66074)
8. "One cardinal change of Gaia DR4 is that the epoch_astrometry data are now publicly available which means that anyone can approach the same task independently." (p. 11)
9. "This paper offers guidance to the scientific community for developing alternative pipelines." (p. 11)
10. "Inevitably, these filters also eliminated genuine orbital signals to an extent that has not been fully characterised." (p. 11)
11. "it can be expected that not a single approach can address all science cases equally well" (p. 11)
12. "Expectations concerning the number of giant exoplanets to be discovered in Gaia DR4 are very high." (p. 12)
13. "Ensemble (c) will likely take a decade to be completed" (p. 12)
14. "The successful Gaia detection of exoplanet orbits around very bright stars is a further validation of the efforts made to enable Gaia very bright star observations." (p. 12)
15. "With this data release, Gaia begins to fulfil the long-awaited promise of astrometry for cool-giant exoplanets." (p. 13)
16. "Because this is the first large-scale application of a new observational technique in the field of exoplanet science, we must expect the unexpected, and we are looking forward to the surprising discoveries that Gaia astrometry will enable." (p. 13)

---

## 4. Ressalvas e limitações declaradas pela fonte

- Candidato não é planeta confirmado. O corte f_m,1 < 10⁻⁶ M⊙ separa candidatos sem levar em conta a massa da estrela (p. 9). Binárias gêmeas podem imitar funções de massa pequenas (falsos positivos astrofísicos), e sua identificação "goes beyond the scope of this paper" (p. 9–10). O conjunto (a), dos candidatos publicados pelo consórcio, "contains a fraction of false positives" (p. 12).
- O corte f_m,1 < 0,5 M⊙ é "generous": a maioria das 150 830 soluções é de estrelas binárias, não de planetas (p. 9).
- O corte dos dados anteriores a 29 de novembro de 2014 (∼6% do intervalo) foi um erro reconhecido; os autores recomendam que os usuários não o repitam (p. 2, 12).
- Erro de configuração nos filtros da rodada original: estrelas com G < 5,7 ficaram sem solução (∼3400 estrelas) até a rodada suplementar, e algumas observações de G ≃ 11–12 não foram filtradas como deveriam (p. 3).
- O filtro Δν exigiu pelo menos 21 visibility periods. 300 soluções potencialmente válidas foram descartadas, incluindo HD 59380, HD 169830 e HD 9770, e a compilação publicada é incompleta (p. 7).
- Órbitas de período abaixo de 10 dias têm contaminação "much larger" por soluções espúrias (p. 8, 11).
- As soluções com aceleração e com jerk estão contaminadas por soluções espúrias vistas de perfil (p. 8).
- Os filtros eliminaram também sinais genuínos, numa medida não caracterizada. A completeza do programa não foi avaliada ("beyond the scope of this paper", p. 9). Estudos de população precisam de função de seleção própria (p. 11).
- O cruzamento com exoplanetas conhecidos é "a preliminary check" e "simple validation" (p. 9).
- O limite de 200 pc veio do tempo de computação. Fontes mais distantes, inclusive ∼20% dos planetas simulados por Lammers & Winn, ficaram fora (p. 12).
- O limiar efetivo (∼74% com Δχ² > 100) foi muito mais alto que o das previsões, por isso o número de detecções deve ficar abaixo das simulações; a contribuição do programa para o conjunto (a) é "much smaller than 7500" (p. 10, 12).
- Para G < 3 não há modelo de calibração da solução astrométrica central. Para estrelas mais brilhantes que G ≈ 6, sistemáticas não modeladas elevam os resíduos (p. 9).
- Não foram procurados períodos menores que 1 dia (p. 12).
- Na Fig. A.9, os pontos normais da visualização não correspondem necessariamente aos dados combinados por passagem usados no ajuste (p. 17).
- A fonte não dá a data de divulgação pública do Gaia DR4.

### Inconsistências e pontos estranhos da própria fonte (registrados, não resolvidos)

- Datas: o cabeçalho do manuscrito diz "December 3, 2026", mas o carimbo e o registro do arXiv dão o envio em 1 de dezembro de 2026. É provavelmente a data de compilação da prova, mas a fonte não explica.
- Método de combinação: a Sect. 2.2.1 fala em combinar as medidas de cada passagem por "weighted mean operation" (p. 3); a Sect. 3.3.1 fala em "median-average combination" (p. 5).
- Mapa de fundo: a legenda da Fig. A.8 chama o fundo de "Gaia DR3 all-sky map", mas o endereço indicado é o da imagem do "Early Data Release 3" (EDR3) da ESA.
- Contagens que parecem divergir mas medem coisas diferentes: a Fig. 1 parte de 1 385 553 candidatas (só uma órbita, rodada original); a Sect. 4.1 fala em 1 959 283 soluções keplerianas "OrbitalAlternative*" (todos os tipos keplerianos). Não é contradição, mas não confundir.
- O "Roughly 1 %" do resumo refere-se às 150 830 soluções, mas o texto só dá a contagem para o tipo de uma órbita: 1 293 de 135 859 (0,95%). Para os outros tipos, o número de sistemas com função de massa pequena não aparece.
- Frase ambígua na Sect. 2.2.1 sobre o corte de 2014: "However, it should have been removed during operations." Pelo contexto e pela Sect. 6.2 ("erroneously discarded"), o filtro deveria ter sido retirado antes da rodada operacional.
- Erros tipográficos sem efeito no conteúdo: "significanceo f" (p. 8), "confirming the the analysis" (p. 11), ponto final ausente na legenda da Fig. A.1 (">= 0.2 If a filter").

---

## 5. Mapa de contexto

### Antecedentes citados pela fonte (autor e ano conforme a lista de referências)

- Origem: Lindegren et al. (1994), conferência SPIE sobre interferometria; Perryman et al. (2001, A&A 369, 339), o caso científico da missão. O potencial para exoplanetas é reconhecido desde então.
- Previsões de rendimento: Perryman et al. (2014, ApJ 797, 14) e Lammers & Winn (2026, AJ 171, 18), que prevê 7 500 ± 2 100 gigantes no DR4.
- Missão e catálogos: Gaia Collaboration, Prusti et al. (2016, A&A 595, A1), descrição da missão; Gaia Collaboration, Vallenari et al. (2023b, A&A 674, A1), resumo do DR3; Gaia Collaboration, Arenou et al. (2023a, A&A 674, A34), multiplicidade estelar no DR3, com órbitas de exoplanetas conhecidos e modelo de sensibilidade das inclinações.
- Programas do DR3: Holl et al. (2023b, A&A 674, A10), programa de exoplanetas; Halbwachs et al. (2023, A&A 674, A9), binárias astrométricas; Holl et al. (2023a, A&A 674, A25), sinais espúrios ligados ao ângulo de varredura.
- Primeiras descobertas astrométricas do Gaia: Stefánsson et al. (2025, AJ 169, 107) e Pinamonti et al. (2026, A&A 707, A67).
- Métodos: Delisle & Ségransan (2022, A&A 667, A172), algoritmo e pacote kepmodel; Baluev (2008, MNRAS 385, 1279), probabilidade de falso alarme; Schwarz (1978), BIC; Ranalli et al. (2018, A&A 614, A30), BIC no Gaia; Lindegren et al. (2012, A&A 538, A78), estimador robusto de dispersão.
- β Pictoris: Lagrange et al. (2010, Science 329, 57), β Pic b; Nowak et al. (2020, A&A 642, L2), β Pic c; Sutlieff et al. (2026, ApJ 1006, L10), valores de referência para β Pic c.
- HIP 66074: Sozzetti et al. (2023, A&A 677, L15); Sahlmann (2025, nota técnica GAIA-C3-TN-ESAC-JSA-018).
- Estrelas muito brilhantes: Sahlmann (2013, nota técnica); Martín-Fleitas et al. (2014, SPIE 9143); Sahlmann et al. (2016, SPIE 9904); Delgado et al. (2026, submetido).
- Planetas circumbinários: Sahlmann et al. (2015, MNRAS 447, 287); Baycroft et al. (2026, MNRAS 547).
- Funções de seleção: Cantat-Gaudin et al. (2023, A&A 669, A55); El-Badry et al. (2024, The Open Journal of Astrophysics 7, 100). Anãs marrons a grandes distâncias: Holl et al. (2022, A&A 661, A151).
- Escala de computação: Nougaret et al. (2025, nota técnica GAIA-C3-TN-ESAC-JSA-022).
- NASA Exoplanet Archive: Christiansen et al. (2025, PSJ 6, 186).
- Artigos irmãos do DR4 (submetidos ou em preparação): Gaia Collaboration et al. 2026a (visão geral do DR4), 2026b (Ségransan, Delisle et al.; verificação e sistemas com várias órbitas) e 2026c (Sozzetti, Pinamonti et al.; catálogo de candidatos a exoplanetas); Hernandez et al. (2026), solução astrométrica; Arenou et al. (2026), binárias não resolvidas; Dsilva et al. (2026), binárias resolvidas; de Bruijne et al. (2026), tabelas do arquivo.

### Implicações e próximos passos apontados pela fonte

- A comunidade vai montar o conjunto (b) nos anos seguintes ao DR4, com a epoch_astrometry pública e seus próprios programas.
- O conjunto (c), dos planetas confirmados, "will likely take a decade". O Gaia DR5 vai refinar candidatos de período longo e baixa razão sinal-ruído.
- Há espaço novo além de 200 pc, para gigantes e sobretudo para anãs marrons.
- Planetas circumbinários podem aparecer nas soluções de duas órbitas.
- O objetivo final é o primeiro censo completo e o estudo de população dos gigantes temperados.

---

## 6. Lacunas para o leitor leigo: conceitos e explicações

Legenda: FONTE indica dado do artigo; CONTEXTO indica conhecimento externo consolidado. Onde há dúvida, está escrito "não confirmado".

- **Astrometria.** CONTEXTO: é a medição da posição e do movimento das estrelas no céu, o ramo mais antigo da astronomia. A precisão hoje se mede em milissegundos de arco (mas). Um grau tem 3.600 segundos de arco, e um segundo de arco tem mil mas: 1 mas é 1/3.600.000 de grau, o ângulo da espessura de um fio de cabelo (cerca de 0,1 mm) vista a uns 20 km. FONTE: as órbitas do DR4 vão de 0,025 a 600 mas, e 8.287 têm menos de 0,1 mas.
- **O "bamboleio" da estrela.** CONTEXTO: estrela e planeta giram em torno do centro de massa comum (baricentro). A estrela, muito mais pesada, descreve uma órbita pequena, na proporção inversa das massas. O Sol, por causa de Júpiter (cerca de 1/1.047 da massa solar, a 5,2 unidades astronômicas), descreve um círculo de raio de cerca de 0,005 UA, pouco maior que o próprio raio solar, a cada 11,9 anos. Visto a 10 parsecs, esse movimento teria cerca de 0,5 mas. A amplitude cresce com a massa do planeta e com a distância entre planeta e estrela, e diminui com a distância da estrela até nós. Por isso a astrometria favorece planetas gigantes em órbitas largas, de período longo, o contrário dos métodos de trânsito e de velocidade radial.
- **Fotocentro.** FONTE: o Gaia mede o movimento do fotocentro, o "centro de luz" do sistema, em torno do baricentro (p. 3). CONTEXTO: num sistema com companheiro escuro, como um planeta, o fotocentro coincide com a estrela. Se o companheiro também brilha, como numa binária, o fotocentro fica entre as duas estrelas e a órbita aparente encolhe. É por isso que binárias gêmeas, de brilho quase igual, podem mostrar órbita aparente minúscula e se passar por planeta.
- **Paralaxe e movimento próprio.** CONTEXTO: a paralaxe é o pequeno vaivém anual aparente de uma estrela próxima, causado pelo movimento da Terra em torno do Sol, e revela a distância: em mas, d (parsecs) = 1000/ϖ. Uma paralaxe de 5 mas corresponde a 200 parsecs, cerca de 650 anos-luz (1 parsec ≈ 3,26 anos-luz). O movimento próprio é o deslocamento da estrela no céu ao longo dos anos, pelo seu movimento real na galáxia. FONTE: o modelo de fonte isolada (Eq. 1) soma posição, movimento próprio e paralaxe; a órbita é o que sobra.
- **Órbita kepleriana.** CONTEXTO: é a órbita elíptica prevista pelas leis de Kepler para dois corpos que se atraem pela gravidade. FONTE: tem sete parâmetros (período, época do periastro, excentricidade, inclinação, nodo ascendente, argumento do periastro e semieixo maior), e os coeficientes de Thiele-Innes tornam parte do ajuste linear (p. 4).
- **Inclinação.** CONTEXTO: é o ângulo entre o plano da órbita e o plano do céu. Uma órbita vista de frente (i ≈ 0°) aparece como elipse cheia; vista de perfil (i ≈ 90°), aparece como um segmento de reta. FONTE: com órbitas orientadas ao acaso, o cosseno da inclinação se distribui de modo uniforme, e isso é usado como teste de qualidade (p. 8). CONTEXTO: diferentemente da velocidade radial, que dá só uma massa mínima (m sen i), a astrometria mede a inclinação e, portanto, permite estimar a massa verdadeira do companheiro.
- **Função de massa astrométrica.** FONTE: f_m = 365,25² · a0³ / (P² · ϖ³), em massas solares (Eq. 21), calculada só com grandezas medidas (tamanho angular da órbita, período e paralaxe). CONTEXTO: para companheiro escuro, f_m = M2³/(M1 + M2)², e para M2 muito menor que M1, f_m ≈ M2³/M1². Com M1 = 1 massa solar e f_m = 10⁻⁶, M2 ≈ 0,01 massa solar ≈ 10,5 massas de Júpiter, o que confere com o artigo (p. 9). Funciona como uma régua que dispensa saber a massa da estrela.
- **Planeta, anã marrom e estrela.** CONTEXTO: o limite convencional entre planeta gigante e anã marrom fica em cerca de 13 massas de Júpiter (início da fusão de deutério); o limite entre anã marrom e estrela, em cerca de 75 a 80 massas de Júpiter (fusão de hidrogênio). FONTE: o limiar dos candidatos corresponde a 16,7, 10,5 ou 6,7 massas de Júpiter conforme a estrela tenha 2, 1 ou 0,5 massa solar, por isso pode incluir anãs marrons em torno de estrelas maiores (p. 9). Lammers & Winn contam planetas de menos de 13 massas de Júpiter (p. 12).
- **"Gigantes temperados" ou "gigantes frios".** CONTEXTO: são planetas do porte de Júpiter em órbitas de cerca de 1 a vários anos, longe o bastante da estrela para não serem "Júpiteres quentes". São os mais difíceis de achar por trânsito, porque a chance geométrica de alinhamento é pequena e o período é longo, e os mais fáceis para a astrometria. FONTE: o censo desses planetas é a promessa citada no resumo e na introdução.
- **Sistema triplo não resolvido.** FONTE: são soluções com uma órbita kepleriana mais uma aceleração ou uma segunda órbita (resumo, p. 1; conclusões, p. 12). CONTEXTO: "não resolvido" quer dizer que o telescópio não separa os componentes em imagens distintas: vê um só ponto de luz que se move de modo complicado. Uma aceleração indica um terceiro corpo com período longo demais para completar uma volta durante os 66 meses de dados, e aparece como uma curvatura lenta no movimento.
- **Varredura unidimensional.** FONTE: a astrometria por época do Gaia é medida só na direção de varredura (p. 2). O ângulo de varredura ψ muda de uma passagem para outra (p. 3). Sinais ligados ao ângulo de varredura podem imitar órbitas (p. 4, 6). CONTEXTO: o Gaia gira continuamente sobre si mesmo (uma volta a cada 6 horas) e varre o céu com dois telescópios, cujas linhas de visada são separadas por 106,5°. A reconstrução da órbita no plano do céu, a partir de muitas medidas em uma dimensão com orientações diferentes, lembra a tomografia médica, que monta uma imagem a partir de muitas projeções.
- **CCD, SkyMapper e Campo Astrométrico.** CONTEXTO: o plano focal do Gaia tem 106 detectores CCD, cerca de 938 milhões de pixels. FONTE: em cada passagem, a estrela cruza um CCD SkyMapper (detecção) e nove CCDs do Campo Astrométrico (AF1–AF9) (p. 2).
- **Periodograma e probabilidade de falso alarme.** CONTEXTO: o periodograma testa muitos períodos possíveis e mede quanto cada um melhora o ajuste dos dados; um pico indica uma periodicidade. A probabilidade de falso alarme é a chance de um pico tão alto aparecer só com ruído. FONTE: foram testados períodos de 1 a 50.000 dias em 50.000 passos (p. 4); filter1 exige FAP < 0,5 (p. 15).
- **Critério de informação bayesiano (BIC).** CONTEXTO: é uma nota que recompensa o bom ajuste e pune o excesso de parâmetros. Modelos mais complicados sempre se ajustam melhor, e o BIC evita que se aceite complexidade sem necessidade. Menor BIC é melhor. FONTE: BIC = −2 ln L + k ln n (Eq. 20); para aceitar duas órbitas, o BIC tem de ser melhor por pelo menos 20 (p. 6).
- **Δχ² e razão sinal-ruído astrométrica.** FONTE: o Δχ² mede quanto o modelo com órbita melhora o ajuste em relação à estrela isolada; a S/N é o tamanho da órbita dividido pela incerteza típica de uma medida (p. 10). Limiares de Perryman: 30 (marginal), 50 (confiável), 100 (bem determinado).
- **Jitter.** FONTE: é um termo de ruído extra, somado em quadratura às incertezas, que absorve efeitos não modelados (p. 5).
- **Magnitude G.** CONTEXTO: é a escala de brilho na banda larga do Gaia. Números menores indicam estrelas mais brilhantes, e 5 magnitudes equivalem a um fator 100 em brilho. Estrelas de magnitude ≈ 6 estão no limite da visão a olho nu em céu escuro. FONTE: o Gaia não foi projetado para estrelas mais brilhantes que G ≈ 5,7 (p. 12); β Pic tem G ≃ 3,8 e PDS 70 tem G ≃ 11,7.
- **Binária espectroscópica (SB1).** CONTEXTO: é uma estrela cuja companheira é revelada pelo vaivém periódico das linhas do espectro (efeito Doppler). "SB1" significa que só as linhas de uma das estrelas são vistas. FONTE: 12.405 fontes têm órbita astrométrica e espectroscópica, e os períodos concordam (p. 9).
- **Gaia, a missão.** CONTEXTO (alta confiança):
  - satélite da ESA lançado em 19 de dezembro de 2013 de Kourou, na Guiana Francesa, num foguete Soyuz;
  - operou em torno do ponto de Lagrange L2 do sistema Sol-Terra, a cerca de 1,5 milhão de km da Terra;
  - a coleta de dados científicos começou em julho de 2014. FONTE: a data de referência é 25 de julho de 2014 (p. 2);
  - CONTEXTO: encerrou as observações científicas em janeiro de 2025 e foi desligado em março de 2025;
  - sucessor do satélite Hipparcos (ESA, 1989–1993), cujo catálogo de 1997 tinha cerca de 118 mil estrelas, com precisão da ordem de 1 mas.
- **Os catálogos do Gaia.** CONTEXTO:
  - DR1 em 2016, DR2 em 2018, EDR3 em dezembro de 2020 e DR3 em 13 de junho de 2022;
  - FONTE: o DR3 usou 34 meses de dados, e o DR4 usa 66 meses (p. 1); as fontes do Gaia são 2,8 bilhões (p. 2);
  - CONTEXTO: a data de divulgação pública do DR4 não está na fonte. Previsões de dezembro de 2026: não confirmado, não usar sem conferir;
  - o DR5 cobrirá toda a missão, cerca de 10,5 anos de dados; data prevista não confirmada.
- **NASA Exoplanet Archive.** CONTEXTO: é o catálogo de referência de exoplanetas confirmados, mantido pelo Caltech para a NASA, e passou de 6 mil planetas confirmados em 2025. Número exato não confirmado; usar "mais de 6 mil".
- **β Pictoris.** CONTEXTO: estrela jovem (cerca de 20 milhões de anos; idade não confirmada com precisão) a cerca de 63 anos-luz (≈ 19,4 pc), na constelação do Pintor, visível a olho nu no céu do hemisfério Sul. Cercada de um disco de detritos. β Pic b foi fotografado diretamente pelo VLT, com o anúncio em 2008/2009 e a confirmação em Lagrange et al. (2010). β Pic c foi detectado por velocidade radial (Lagrange et al. 2019, Nature Astronomy) e observado diretamente com o instrumento GRAVITY (Nowak et al. 2020). Tem cerca de 8 a 9 massas de Júpiter e orbita a cerca de 2,7 UA; valores não confirmados com precisão, conferir antes de usar. FONTE: período de 1313 ± 54 d no DR4 contra 1202 d na literatura (p. 12).
- **PDS 70.** CONTEXTO: estrela muito jovem (cerca de 5 milhões de anos) a cerca de 370 anos-luz, na constelação do Centauro, famosa pelos protoplanetas PDS 70 b e c, fotografados ainda em formação dentro de um disco (2018 e 2019). Esses planetas orbitam a dezenas de UA, com períodos de mais de um século, por isso o sinal de 852 dias da Fig. A.11 não é nenhum deles. FONTE: o artigo não interpreta o sinal (p. 18). Não especular na matéria além de dizer que a fonte não o atribui a nenhum corpo.
- **Gaia-4 b.** FONTE: "known Gaia DR3 exoplanet Gaia-4 b", período de 581 d no DR4 (p. 17); as primeiras descobertas astrométricas do Gaia estão em Stefánsson et al. (2025). CONTEXTO (não confirmado nos detalhes): Gaia-4 b foi confirmado em 2025 com velocidades radiais. Planeta de cerca de 12 massas de Júpiter em torno de uma estrela de baixa massa, com período de cerca de 570 dias. Conferir os números antes de usar ou omiti-los.
- **HIP 66074.** FONTE: a órbita do DR3 era espúria, causada por um erro de conversão no software do DR3; o planeta descoberto por velocidade radial (Sozzetti et al. 2023) não aparece na astrometria do DR4 (p. 11). CONTEXTO: a massa do planeta de velocidade radial não está na fonte (não confirmado). Não escrever que o planeta "não existe": a fonte diz só que a assinatura astrométrica não é vista e que a órbita do DR3 era falsa.
- **DPAC.** CONTEXTO: o Gaia Data Processing and Analysis Consortium reúne centenas de cientistas e engenheiros europeus e processa os dados do Gaia. Número exato de membros não confirmado. FONTE: as rodadas foram feitas no centro de processamento do CNES em Toulouse (p. 6).

---

## 7. Analogias e cenas de abertura

### Analogias (fiéis à física)

1. **O casal de patinadores.** Um patinador pesado segura pelas mãos uma parceira leve e os dois giram. Ela descreve um círculo largo; ele, um círculo pequeno em torno do mesmo ponto, o centro de massa. Quem olha de longe e só vê o patinador grande ainda percebe o pequeno círculo e deduz que há alguém girando com ele. A estrela é o patinador pesado, e o planeta escuro é a parceira que não se vê.
2. **O refletor no raio da bicicleta.** Um refletor preso ao raio de uma roda, visto de lado com a bicicleta andando, desenha laçadas enquanto avança. O caminho de uma estrela próxima no céu é parecido: a estrela avança em linha reta pelo movimento próprio e faz uma laçada por ano pela paralaxe, como aparece no alto à esquerda das figuras de Gaia-4, β Pic e PDS 70. Por cima disso vem um tremor ainda menor, a órbita causada pelo planeta. O processamento do Gaia desconta a roda e o avanço para isolar o tremor.
3. **Tomografia com sombras.** O Gaia mede a posição de cada estrela só numa direção por vez, como quem vê apenas a sombra de um objeto projetada na parede por uma lâmpada que muda de lugar a cada visita. Com muitas sombras, de ângulos diferentes, dá para reconstruir a forma do objeto, como na tomografia computadorizada. A elipse da órbita é reconstruída da mesma maneira.
4. **A peneira do garimpo.** Das 1.385.553 candidatas a órbitas simples da rodada original, cinco filtros sucessivos deixaram 132.616. Como numa batea de garimpo, cada sacudida tira areia (ruído e efeitos do instrumento), mas também leva algum ouro junto. Os próprios autores admitem que sinais genuínos foram descartados.
5. **Escala do ângulo.** 1 mas é a espessura de um fio de cabelo vista a cerca de 20 km, ou uma moeda de 1 real (27 mm) vista a cerca de 5.600 km. As órbitas típicas dos candidatos (0,03 a 2 mas) vão de um centésimo de cabelo a alguns cabelos vistos dessa distância. Contas a partir de 1 mas = 4,85 × 10⁻⁹ rad.

### Cenas de abertura (sem inventar detalhes não documentados)

1. **β Pictoris no céu do Brasil.** Uma estrela visível a olho nu no céu do hemisfério Sul, na pequena constelação do Pintor, balança no espaço num ciclo de 1.313 dias, segundo o Gaia. O vaivém é de 0,77 milésimo de segundo de arco, e quem o provoca é um planeta gigante que ninguém vê nas fotos comuns. Daqui, a estrela parece imóvel; para o Gaia, ela dança.
2. **Toulouse, 19 de novembro de 2025.** Num centro de processamento da agência espacial francesa, um programa escrito em Java termina, depois de quase 32 horas, de analisar os movimentos de 5.798.902 estrelas próximas do Sol. Em cada uma, procura um tremor que denuncie companheiros invisíveis. Não descrever o ambiente: a fonte só dá a data, o local institucional e a duração.
3. **O planeta que sumiu do catálogo.** Em 2022 o Gaia DR3 apontou a órbita astrométrica de um planeta em torno de HIP 66074, e as velocidades radiais medidas da Terra pareciam confirmar o sinal. Era um erro de conversão no software, e a coincidência com as velocidades radiais foi casual. Com 66 meses de dados, o DR4 encerrou a questão: a estrela não mostra o bamboleio. A história serve de lição sobre a cautela com que o catálogo novo precisa ser lido.
4. **O Sol visto de longe.** Um astrônomo a 30 anos-luz com um instrumento como o Gaia veria o Sol traçar, a cada 11,9 anos, um círculo de cerca de meio milissegundo de arco, por causa de Júpiter. Valor calculado em CONTEXTO, ≈ 0,5 mas a 10 pc; a 30 anos-luz (≈ 9,2 pc), ≈ 0,54 mas. É esse tipo de assinatura que o Gaia procura em milhões de estrelas.

---

## 8. Inventário visual (19 figuras; todas extraídas)

Imagens recortadas do PDF da versão do arXiv. Licença: CC BY 4.0. Crédito: "Sahlmann et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.02820 · CC BY 4.0".

| Arquivo | Rótulo | Página | Legenda original (integral) |
|---|---|---|---|
| fig01 | Figure 1 | 7 | Fig. 1. Illustration of solution filtering for single-Keplerian solutions of the original run. The left column shows density histograms of the semi-major axis as a function of orbital period. The right column shows the normalised histogram of cos i, where the horizontal dashed line indicates the expected distribution of isotropic orbit orientations observed with a perfect instrument; see Sect. 5.1.1. The top row shows the candidate solutions as described in Sect. 4.1 and the second to sixth rows correspond to applying the filters 1. to 5. as described in Sect. 4.2. The number in the bottom right of the left panels indicates the number of solutions. The bottom row corresponds to the published solutions; see Table 2. |
| fig02 | Figure 2 | 8 | Fig. 2. Magnitude distribution of sources with solutions from the original (black) and supplementary (blue) runs. |
| fig03 | Figure 3 | 8 | Fig. 3. Density histogram of absolute magnitude as a function of colour for sources with published solutions from the exoplanet pipeline and that have magnitude and colour information in the gaia_source table. The colour bar indicates the number of sources per bin. A few sources with extremely red, and hence possibly spurious, colours are not displayed. |
| fig04 | Figure 4 | 9 | Fig. 4. Normalised distributions of cos i for ‘OrbitalAlternative’ solutions and different selection cuts that are indicated at the bottom of each panel together with the number of selected solutions. Horizontal dashed grey lines indicate a uniform distribution. The dashed black line in the bottom panel indicates the empirical model for Gaia’s sensitivity as derived in Gaia Collaboration et al. (2023a). |
| fig05 | Figure 5 | 10 | Fig. 5. Density histogram of semi-major axis a0,1 as a function of magnitude for the 135 859 ‘OrbitalAlternative‘ solutions. The dashed blue curve shows the median robust scatter estimate (RSE, Lindegren et al. 2012) of the fit residuals for the individual sources shown here, smoothed with a rolling window across magnitudes. The grey curve shows the median astrometric measurement uncertainty for individual sources, smoothed in the same way. |
| fig06 | Figure 6 | 10 | Fig. 6. Semi-major axis a0,1 as a function of magnitude for the 1293 ‘OrbitalAlternative‘ solutions with fm,1 < 10⁻⁶ M⊙. The dashed blue and grey curves are the same as in Fig. 5. |
| fig07 | Figure 7 | 10 | Fig. 7. Δχ² as a function of astrometric S/N for small mass-function systems fm,1 < 10⁻⁶ M⊙ with ‘OrbitalAlternative‘ solutions. Horizontal dashed lines show threshold values of 30, 50, and 100, whereas vertical dashed lines show threshold values of 0.5, 2, and 3. Grey numbers indicate the fractions of systems contained in each of the delineated boxes. The dashed black line shows the theoretical relationship Δχ² = 14(S/N)². |
| fig08 | Figure 8 | 11 | Fig. 8. ΔBIC as a function of astrometric S/N for small-mass function systems fm,1 < 10⁻⁶ M⊙ with ‘OrbitalAlternative‘ solutions. |
| fig09 | Figure A.1 | 15 | Fig. A.1. Illustration of solution selection, where black arrows indicate a model-parameter dependency and blue arrows indicate a model-execution dependency. Every rectangle corresponds to a model evaluation and "Pg1Circ" corresponds to the periodogram computation to identify the first orbital component. "Pg2Circ" corresponds to the periodogram to identify a potential second orbital component, in which the non-linear parameters of the first orbital component (K1) are fixed and any acceleration terms are always ignored (hence always A0). Round-edged boxes indicate the applied filters. "filter1" corresponds to FAP_Pg1 < 0.5 and "filter2" corresponds to FAP_Pg2 < 0.01 & (P_Pg1 − P_Pg2)/max(P_Pg1, P_Pg2) >= 0.2 If a filter is not passed, all arrows extending from it are interrupted. Grey-filled boxes correspond to non-competing internal models that cannot be exported. Though all thick-edged models can compete in the model comparison, only the best OrbitalAlternative[*] models indicated with yellow boxes, are eligible to be exported, see Table A.1. The periodogram best-period comparison in filter2 is intended to avoid two-Keplerian models with components that would be too close in period and thus likely be spurious. |
| fig10 | Figure A.2 | 15 | Fig. A.2. Density histogram of periodogram FAP as a function of orbital period for the 132616 published single-Keplerian solutions. A few solutions have FAP values below the display limit. |
| fig11 | Figure A.3 | 15 | Fig. A.3. Normalised distributions of cos i for ‘OrbitalAlternativeAcceleration’ (top), ‘OrbitalAlternativeJerk’ (middle), and ‘OrbitalAlternativeMultiple’ (bottom) solutions. In the top two panels, the dashed line indicates a further selection of significance > 10 solutions. Horizontal grey dashed lines indicate a uniform distribution. The dashed line in the bottom panel shows the distribution of the ‘inclination2‘ field that corresponds to the second Keplerian. |
| fig12 | Figure A.4 | 16 | Fig. A.4. Density histogram of ‘SB1‘ spectroscopic period as a function of the astrometric period for ‘OrbitalAlternative‘ sources that have both independent solutions published in nss_two_body_orbit. |
| fig13 | Figure A.5 | 16 | Fig. A.5. Spectroscopic periods as a function of astrometric periods for 60 systems with double-Keplerian solutions in both astrometry and spectroscopy. The blue solid symbols indicate the shorter period and the open black symbols indicate the longer period. |
| fig14 | Figure A.6 | 16 | Fig. A.6. Period P2 for the second Keplerian as a function of the period P1 of the first Keplerian for 1065 ‘OrbitalAlternativeMultiple’ solutions. The symbols are coloured by the difference in orbit semi-major axes size. |
| fig15 | Figure A.7 | 16 | Fig. A.7. Normalised distributions of cos i for ‘OrbitalAlternative‘ solutions with fm,1 < 10⁻⁶ M⊙. |
| fig16 | Figure A.8 | 16 | Fig. A.8. On-sky location of the sources with mass function fm,1 < 10⁻⁶ M⊙. The background is the Gaia DR3 all-sky map. The map is available from https://www.esa.int/ESA_Multimedia/Images/2020/12/The_colour_of_the_sky_from_Gaia_s_Early_Data_Release_3. Figure created with https://github.com/henrysky/milkyway_plot and https://github.com/valentinreichel/milkyway_plot/tree/Valentin_add-gaia-faceon-map. |
| fig17 | Figure A.9 | 17 | Fig. A.9. Gaia DR4 astrometric orbit of Gaia-4 i.e. Gaia DR4 1457486023639239296 (left bottom panel). The orbit nss_solution_type is ‘OrbitalAlternative‘ and the period is 581 d. The single-Keplerian signal corresponds to the known Gaia DR3 exoplanet Gaia-4 b. North is up and East is left. The sky-projected orbit model about the system barycentre marked with an "x" is shown in grey and astrometric normal-points after subtraction of parallax and proper motion are shown in black. Only one-dimensional ("along-scan") astrometry was used, therefore the shown offsets are projected along Gaia’s instantaneous scan angle, whose orientation is also indicated by the error-bars. The star’s modelled parallax and proper motion are shown in the top-left panel by the solid curve, where open circles indicate the times when the star crossed the Gaia field-of-view. The arrow indicates the direction of motion. The top-right panel shows the normal points after subtraction of the parallax and proper motion as a function of time. The middle-right and bottom-right panel show the post-fit residual normal-points and individual CCD-transit data, respectively. This figure was generated on the basis of the orbital solution and epoch_astrometry from the Gaia DR4 archive. For this visualisation, normal-points are computed at every FoV transit of the star from the ∼9 individual CCD transits but do not necessarily correspond to the FoV-combined data (Sect. 2.2.1). |
| fig18 | Figure A.10 | 17 | Fig. A.10. Gaia DR4 astrometric orbit of the very bright star β Pic i.e. Gaia DR4 4792774797545800832 (left bottom panel). The orbit nss_solution_type is ‘OrbitalAlternative‘ and the period is 1313 d. The dominating single-Keplerian signal corresponds to planet ‘c‘ in this system. The panels show the same as Fig. A.9. |
| fig19 | Figure A.11 | 18 | Fig. A.11. Gaia DR4 astrometric orbit of PDS 70 i.e. Gaia DR4 6110141563309613056 (G ≃ 11.7 mag, left bottom panel). The orbit nss_solution_type is ‘OrbitalAlternative‘ and the period is 852 d. The panels show the same as Fig. A.9. |

### Observações sobre as figuras

- A imagem de destaque do post do Astrobiology.com (o mapa do céu com pontos brancos) é a Fig. A.8 do artigo, com margem preta acrescentada. Na reportagem, usar a versão extraída do PDF (fig16).
- O fundo da Fig. A.8 é um mapa do céu da ESA ("The colour of the sky from Gaia's Early Data Release 3"). Os créditos e a licença desse fundo na página da ESA não puderam ser conferidos: o endereço da ESA não abriu nesta sessão. Por isso a linha de crédito da fig16 acrescenta "mapa de fundo: ESA/Gaia/DPAC (Gaia EDR3)". A licença do fundo (provavelmente a CC BY-SA 3.0 IGO das imagens da ESA, não confirmado) fica como pendência.
- Os painéis das três figuras de órbitas individuais (Gaia-4, β Pic e PDS 70) estão em milissegundos de arco. O tempo, no eixo horizontal, é dado em "MJD − 57936.4" (data juliana modificada menos 57936,4, aproximadamente a época de referência J2017.5), de cerca de −1.000 a +1.000 dias.
- Nas legendas em português, as figuras não são citadas pelo número do artigo.
