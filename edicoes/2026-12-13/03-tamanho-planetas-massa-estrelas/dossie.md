# Dossiê — O TESS e a escala entre o tamanho dos planetas e a massa das estrelas

Fonte primária: Dana Clarice Yaptangco, Gijs D. Mulders e Harshitha M. Parashivamurthy, "TESS Reveals the Scaling Between Planet Size and Stellar Mass at the Extremes of the Main Sequence", arXiv:2612.13843v1 [astro-ph.EP], enviado em 8 de dezembro de 2026; aceito para publicação na Monthly Notices of the Royal Astronomical Society (MNRAS), ainda sem volume, página nem DOI da revista. O PDF traz "MNRAS 000, 000–000 (2026)" e "Preprint 10 December 2026". 12 páginas, 14 figuras, 3 tabelas, 5 equações, 5 apêndices (A a E). Licença da versão do arXiv: CC BY 4.0. DOI do arXiv: 10.48550/arXiv.2612.13843.

Pauta: post do Astrobiology.com de 13 de dezembro de 2026 (publicado às 17h20 UTC), assinado por Keith Cowing, que reproduz o resumo do arXiv, a lista de autores, o campo Comments ("12 pages, 14 figures, accepted for publication in MNRAS") e, como imagem de destaque, um recorte da Figura 1 do artigo, com a legenda original dessa figura. Etiquetas do post: astro-ph.EP, atmosphere, exoplanet, imaging, M dwarf, photoevaporation, Spectroscopy, Stellar Cartography, TESS. O post não acrescenta informação além do resumo.

Estágio de publicação: aceito, não publicado. Na matéria: "aceito para publicação na Monthly Notices of the Royal Astronomical Society"; nunca "publicado". Três autores: "escrevem os autores".

---

## 1. Fato central em uma frase

Usando 673 candidatos a mini-Netuno (planetas de 1,8 a 4 raios terrestres) descobertos pelo satélite TESS, da NASA, e corrigindo os vieses de detecção com testes de injeção e recuperação em 664 estrelas, três astrônomos do Imperial College London, da Pontificia Universidad Católica de Chile e da Universidad de Chile mostram, num artigo aceito pela MNRAS e posto no arXiv em 8 de dezembro de 2026, que o tamanho mediano desses planetas acompanha a massa da estrela apenas nos extremos da sequência principal — com queda robusta nas anãs M frias (3.000 a 4.000 kelvin) e subida ainda tentativa nas estrelas F quentes (6.500 a 7.000 kelvin) —, enquanto entre 4.000 e 6.500 kelvin o raio fica praticamente plano; isso importa porque reconcilia resultados conflitantes da era Kepler sobre como o tamanho dos planetas pequenos depende da estrela, e uma das explicações propostas para o platô (hipótese, não conclusão) é a fotoevaporação das atmosferas.

---

## 2. Inventário de dados (na ordem das seções da fonte)

### Cabeçalho e metadados (p. 1)

- Título: "TESS Reveals the Scaling Between Planet Size and Stellar Mass at the Extremes of the Main Sequence". Título corrente das páginas ímpares: "TESS Scaling of Mini-Neptune Radius". (p. 1, 3, 5…)
- Autores e afiliações (p. 1):
  - Dana Clarice Yaptangco (1, 2; autora correspondente, marcada com estrela): 1 = Department of Physics, Imperial College London, UK; 2 = Instituto de Astrofísica, Pontificia Universidad Católica de Chile, Santiago, Chile.
  - Gijs D. Mulders (2): Instituto de Astrofísica, Pontificia Universidad Católica de Chile, Santiago, Chile.
  - Harshitha M. Parashivamurthy (3): Departamento de Astronomía, Universidad de Chile, Santiago, Chile.
- Cabeçalho: "MNRAS 000, 000–000 (2026)"; "Preprint 10 December 2026"; "Compiled using MNRAS LATEX style file v3.2". Rodapé: "© 2026 The Authors". (p. 1)
- Marca lateral do arXiv: "arXiv:2612.13843v1 [astro-ph.EP] 8 Dec 2026". (p. 1)
- Palavras-chave: "astronomy — exoplanets — planets and satellites: formation". (p. 1)
- Página do arXiv (abs.html): enviado em 8 de dezembro de 2026, 19:00:15 UTC, versão v1 (11.769 KB), por Dana Clarice Yaptangco; Comments: "12 pages, 14 figures, accepted for publication in MNRAS"; assunto Earth and Planetary Astrophysics (astro-ph.EP); licença CC BY 4.0 (http://creativecommons.org/licenses/by/4.0/); DOI 10.48550/arXiv.2612.13843.

### Resumo (p. 1)

- A relação entre o tamanho dos planetas e a massa das estrelas que eles orbitam fornece "key constraints" (vínculos-chave) para a formação e a evolução planetária.
- Expectativa: planetas em estrelas de maior massa devem ter maior massa, porque se formam em discos de maior massa; isso de fato se observa para planetas gigantes, mais frequentes em estrelas de maior massa.
- Para planetas menores que Netuno, a tendência é "less clear or even contradictory": há mais sub-Netunos em estrelas de menor massa, e o tamanho dos sub-Netunos no levantamento Kepler não mostrou aumento claro na faixa espectral de K a F tardio.
- Com os TESS Objects of Interest (TOIs), os autores identificam uma tendência entre o tamanho mediano dos mini-Netunos (1,8 a 4 raios terrestres) e a temperatura efetiva da estrela, mas só nas anãs M pequenas (Teff 3.000–4.000 K) e nas estrelas F grandes (Teff 6.500–7.000 K); na região intermediária (4.000–6.500 K) o raio é "consistent with being flat".
- Validação: testes de injeção e recuperação em 664 estrelas do TESS entre 3.000 e 7.000 K, com as correções de completude correspondentes.
- Comparação de modelos: queda detectada de forma robusta nas anãs M; aumento detectado de forma tentativa nas estrelas F.
- A tendência cumpre a expectativa de que o tamanho do planeta escale com a massa estelar.
- "One explanation" para o achatamento na região intermediária: a tendência massa estelar–raio planetário é modulada por efeitos de fotoevaporação.
- Observação de terminologia: o resumo usa "sub-Neptunes" ao falar de trabalhos anteriores e "mini-Neptunes" para a amostra deste trabalho; o artigo usa "mini-Neptune" no resto do texto.

### 1. Introdução (p. 1–2)

- Grandes levantamentos — as missões Kepler (Borucki et al. 2010; Howell et al. 2014) e o TESS (Ricker et al. 2015) — aceleraram estudos de tendências populacionais, em vez de planetas individuais; permitem derivar taxas de ocorrência em estrelas FGKM (Mulders et al. 2015a; Kunimoto & Matthews 2020; Petigura et al. 2022; Hardegree-Ullman et al. 2025). (p. 1)
- Observação: na introdução o artigo escreve "Transiting Exoplanet Satellite Survey" (nome invertido); o resumo usa o nome correto, "Transiting Exoplanet Survey Satellite". (p. 1)
- Gaia (Gaia Collaboration et al. 2016) e Kepler definiram raios estelares com mais precisão, o que restringe melhor o tamanho dos planetas (Berger et al. 2023). (p. 1)
- Feições na distribuição de planetas: o "radius valley" (vale de raio; Fulton et al. 2017) e o "radius cliff" (penhasco de raio; Kite et al. 2019). O vale está bem caracterizado e seu comportamento com o tipo espectral foi estudado (Wu 2019; Parashivamurthy & Mulders 2025; Gillis et al. 2026). O penhasco, "less well understood", fica "loosely" entre 2 e 4 raios terrestres, onde há queda abrupta na ocorrência de planetas antes de ela voltar a subir para planetas do tamanho de Júpiter (Kite et al. 2019; Lee & Owen 2025). (p. 1)
- Entre o vale e o penhasco está a população estudada: os mini-Netunos. Escolhidos porque dão a maior amostra disponível; super-Terras têm eficiência de detecção menor, o que impede sondar com a mesma precisão a ponta menor da ocorrência. (p. 1)
- Observações anteriores por tipo espectral: California Planet Survey — mais planetas gigantes se formam em estrelas grandes F–A (Johnson et al. 2010); telescópio TRAPPIST — muitos planetas pequenos, do tamanho da Terra, podem se formar em sistemas de anãs M tardias (Gillon et al. 2017); levantamento CARMENES — anãs M têm menos gigantes e mais planetas do tamanho da Terra e de super-Terras (Sabotta et al. 2021); levantamento Kepler — menos mini-Netunos em anãs M (Dressing & Charbonneau 2013; Hsu et al. 2020; Kunimoto & Matthews 2020). (p. 1)
- Tendência esperada: planetas grandes em estrelas grandes e pequenos em estrelas pequenas, porque discos protoplanetários de maior massa contêm mais material, "creating larger stars and larger planets"; apoiado por Lopez & Fortney (2014) e Lozovsky et al. (2021), que acham planetas maiores em estrelas de maior massa por causa de envelopes de H/He maiores. (p. 1–2)
- Com o Kepler, milhares de exoplanetas foram observados em estrelas da sequência principal, de anãs M "early type" a estrelas G; a correlação positiva entre tamanho do planeta e massa estelar era esperada, "but there was no discernible trend" (Mulders et al. 2015b). Houve indícios de falta de mini-Netunos em anãs M no Kepler (Dressing & Charbonneau 2013) e de que os planetas continuam a diminuir em anãs M de menor massa (Morton & Swift 2014), mas com amostras de cerca de 50 anãs M (∼50). (p. 2)
- O California Kepler Survey detectou a tendência positiva esperada para mini-Netunos, com três faixas de M a F, e inclinação rasa α = d log Rp / d log M★ = 0,23 ± 0,04 (Petigura et al. 2022). (p. 2) — ver inconsistência abaixo (na seção 5.1 o mesmo trabalho aparece com 0,25 ± 0,03).
- Objetivo: analisar esses resultados concorrentes com o conjunto de dados maior do TESS, que também sonda anãs M menores (Teff 3.000–4.000 K) e estrelas F maiores (Teff 6.000–7.000 K, assim escrito na introdução) em números maiores que o Kepler. (p. 2)
- Dados: TOIs do NASA Exoplanet Archive. Correção de completude por injeção e recuperação de sinais de trânsito em curvas de luz da TESS Candidate Target List (CTL), selecionadas para ser amostra representativa em relação à lista de TOIs. Metodologia semelhante a Ment & Charbonneau 2023; Giacalone & Dressing 2025; Yaptangco et al. 2025. (p. 2)
- Organização: seção 2 (amostra e injeção/recuperação), 3 (correções), 4 (tendência), 5 (implicações para formação), 6 (conclusões). (p. 2)

### Figura 1 (p. 2)

- Distribuições de candidatos a planeta por temperatura efetiva estelar, Kepler (legenda do gráfico: "Kepler (K2 + KOI)") versus TESS ("TESS TOI"). Faixas destacadas e ampliadas: 3.000–4.000 K e 6.000–7.000 K. O TESS tem mais candidatos nas anãs M pequenas (3.000–4.000 K) e nas estrelas F grandes (6.000–7.000 K) que o Kepler+K2. Eixo y: "# of Planets" (até ~700 no painel principal). Picos de ambos perto de 5.600–5.800 K (leitura do gráfico).

### 2. Injeção e recuperação (p. 2–4)

- Testes de injeção e recuperação numa amostra de controle sem planetas, com propriedades semelhantes às das 673 estrelas hospedeiras de mini-Netunos TOI, para corrigir vieses de detectabilidade ligados a raios e luminosidades estelares. (p. 2)

#### 2.1 Amostra de planetas (p. 2–3)

- Lista de TOIs do NASA Exoplanet Archive baixada em abril de 2025. (p. 2)
- Mini-Netuno definido neste trabalho como 1,8–4 raios terrestres: amostra inicial de 1.098 planetas. (p. 2)
- Limite inferior de 1,8: posição do vale de raio de estrelas FGK; conservador para o vale de anãs M (Fulton et al. 2017; Parashivamurthy & Mulders 2025). (p. 2)
- Com limite inferior empírico dependente da massa estelar (Ho & Van Eylen 2023), as mudanças no raio mediano da Figura 6 ficam dentro de 3%. Resultados válidos para limites inferiores de 1,5 a 2 raios terrestres. (p. 2–3)
- Super-Terras excluídas de propósito: detectáveis a raios muito menores em anãs M, poderiam enviesar a distribuição de raios. (p. 3)
- Períodos orbitais de 0,6 a 25 dias (escrito ".6 to 25 days"): restam 906 planetas. Limite de 0,6 dia: menor período buscado por padrão pelo TransitLeastSquares. Limite de 25 dias: ao menos um trânsito dentro de um setor do TESS; originalmente 28 (duração exata do setor), reduzido após mudança no método de agrupamento (binning). (p. 3)
- Remoção de planetas não detectáveis pelo algoritmo de recuperação (seção 2.2): restam 713. (p. 3)
- Remoção de falsos positivos (FP), falsos alarmes (FA) e ambíguos (APC): restam 687 TOIs de tamanho de mini-Netuno entre 3.000 e 7.000 K. (p. 3)
- Remoção de hospedeiras com magnitude TESS maior que 13: restam 673 planetas. (p. 3)
- Cadeia completa: 1.098 → 906 → 713 → 687 → 673.

#### 2.2 Validação do pipeline (p. 3)

- Estágio de recuperação construído com transitleastsquares (Hippke & Heller 2019), software que procura feições em forma de trânsito em curvas de luz; aplicado diretamente às curvas de luz das estrelas com TOIs, sem injeções. (p. 3)
- Curvas de luz TESS-SPOC de cadência longa; recuperados todos os sinais com Signal Detection Efficiency (SDE) ≥ 7, igual ao feito para as estrelas de injeção. (p. 3)
- SDE de 7 corresponde a 1% de probabilidade de falso alarme numa curva de luz de ruído branco — "optimistic" para o ruído parcialmente correlacionado de uma curva real. (p. 3)
- Planeta "successfully" detectado se o período verdadeiro aparece com SDE ≥ 7. Recuperam ∼80% dos mini-Netunos TOI; toda a análise usa só esses ∼80%. (p. 3)

#### 2.3 Amostra estelar (p. 3–4)

- Amostra representativa de estrelas sem planetas, derivada da Candidate Target List (CTL), com a mesma distribuição de magnitudes TESS e raios estelares da lista de TOIs (Figura 2). Faixas de magnitude TESS de largura 1 e de raio estelar de largura 0,09 em log (raios solares). A amostra também é representativa em temperatura efetiva. (p. 3)
- Mais TOIs estão na Continuous Viewing Zone (CVZ) do TESS, então o número de setores difere; com o pacote Python lightkurve, obtiveram o número de setores TESS-SPOC de cadência longa de cada estrela e reduziram o controle para ter a mesma distribuição de setores. (p. 3–4)
- Resultado: 664 estrelas sem planetas conhecidos para injeção e recuperação, contra 673 planetas TOI. (p. 4)
- Tabela 1 (p. 4), valores-p do teste KS (probabilidade de TOIs e controle virem da mesma população): magnitude TESS 0,923; raio estelar 0,687; duração em setores 0,502; temperatura efetiva 0,202 (esta "Not directly matched by our procedure").

#### 2.4 Injeção (p. 4)

- Grade em espaço logarítmico de períodos de 0,6–25 dias e de raios de 1,8–4 raios terrestres. (p. 4)
- Sinal de trânsito gerado com o pacote Python batman, posto aleatoriamente dentro da célula período/raio, com parâmetro de impacto aleatório entre 0 e 0,9; só excentricidade 0. (p. 4)
- Planeta falso injetado nos dados TESS-SPOC de cadência longa, com t0 aleatório entre 0 e o período. (p. 4)
- ∼30 vezes por estrela; originalmente uma injeção por célula período/raio, "less due to re-binning" na análise final. Visualização: Figura 3. (p. 4)

#### 2.5 Recuperação (p. 4)

- Recuperação "cega"; sem sistema completo de verificação (vetting), porque o objetivo não é descobrir planetas, só verificar se sinais reais/sintéticos seriam detectáveis. Busca com transitleastsquares por sinais com SDE ≥ 7; todos esses períodos são marcados como possível detecção. (p. 4)
- Verificação básica: transitleastsquares rodado em todas as estrelas de controle sem injeções para identificar sinais inerentes à estrela ou planetas não detectados; removidas as possíveis detecções com período a ±0,1% dos sinais identificados como falsos positivos. (p. 4)
- Detecção: período de SDE ≥ 7 a ±0,1% do período verdadeiro do planeta injetado. O método deixa "many 'false positive' detections of SDE ≥ 7", que os autores supõem seriam removidas por um código completo de verificação. Mapas de completude médios: Figura 4. (p. 4)
- Figura 3: exemplo de planetas injetados numa curva de luz do TESS, TIC 319431116 (título do gráfico: "Recovery Map for TIC 319431116 (6762K)"); verdes detectados, vermelhos não detectados. (p. 4)

### 3. Correções de completude (p. 4–5)

- Cada TOI recebe a célula período/raio/temperatura do mapa de completude; peso = inverso da porcentagem de detecção da célula. (p. 4)
- Equação 1: w_i = 1 / [C(R_i, P_i, Teff,i) · P_tr,i], com C a completude da célula raio-período do mapa da temperatura correspondente e P_tr a probabilidade geométrica de trânsito. (p. 4)
- Equação 2: P_tr = (R★ − Rp) / a. Trânsitos rasantes não considerados. (p. 4)
- Equação 3: taxa de ocorrência relativa de cada célula = soma de 1/[C · P_transit] dos TOIs da célula. (p. 4)
- Mediana ponderada por faixa de temperatura: ordenam os TOIs e acham o primeiro índice em que se atinge metade do peso acumulado. Incerteza: 1.000 iterações de bootstrap (reamostragem) da amostra ponderada. (p. 4)
- Figura 4 (p. 5): mapas de completude em três faixas (Teff 3.000–3.500 K, 5.000–5.500 K, 6.500–7.000 K), com contornos de 50% e 80% de recuperação; os contornos se deslocam para raios maiores e períodos mais curtos nas estrelas mais quentes. Faixas de período no gráfico: 0,7; 1,2; 2,1; 3,6; 6,3; 11,0; 19,0 dias. Faixas de raio: 1,9; 2,2; 2,5; 2,9; 3,3; 3,7 raios terrestres. Barra de cor: taxa de detecção de 0 a 100%.
- Figura 5 (p. 5): histogramas observados versus corrigidos. Teff 3.000–3.500 K (N=31): mediana observada 2,17, corrigida 2,10. Teff 5.000–5.500 K (N=121): observada 2,68, corrigida 2,45. Teff 6.500–7.000 K (N=18): observada 2,89, corrigida 2,80 (em raios terrestres). Todas as correções deslocam a mediana para baixo; deslocamentos "typically small" e "fairly consistent across spectral types" (legenda).
- Apêndices: A (raios estelares imprecisos; efeito "negligible" após teste com raios homogêneos), B (binárias não resolvidas; efeito consistente entre tipos espectrais), C (probabilidade de falso positivo), D (multiplicidade). (p. 5)

### 4. Resultados (p. 5–8)

- Uso da mediana porque é robusta à escala logarítmica ou linear. (p. 5)
- Dados observados (sem correção): mediana do raio sobe de 2,2 para 2,7 de 3.250 K para 4.250 K, compatível com massa estelar de 0,26 para 0,68 nessas faixas; sobe de 2,7 para 2,9 de 6.250 K para 6.750 K, compatível com massa de 1,20 para 1,44; entre 4.250 e 6.250 K cai de 2,70 para 2,67, incompatível com a massa crescente de 0,68 para 1,20 nessa faixa. (p. 5) — unidades implícitas: raios terrestres e massas solares (o texto não as escreve nesse trecho).
- Frase-chave: a dependência esperada existe, mas "only becomes apparent at the extreme ends of the main sequence, for M and F stars, and not for the intermediate sized stars (G and K stars)". Possíveis regimes separados e achatamento da inclinação entre 4.000 e 6.500 K. (p. 5)
- Inclinações por temperatura: 3.000–4.000 K: 4,9e-4 R⊕/K; 4.000–6.500 K: −0,16e-4 R⊕/K; últimas duas faixas, 6.000–7.000 K: 4,4e-4 R⊕/K. (p. 5) — por 1.000 K, isso dá +0,49, −0,016 e +0,44 raio terrestre (conta da redação).
- Massa estelar versus temperatura efetiva de Pecaut & Mamajek (2013), mostrada na Figura 6, pela escala esperada massa estelar → massa do disco (Pascucci et al. 2016; Andrews et al. 2013) → material para formar planetas → massa e raio do planeta (Raymond et al. 2004; Burn et al. 2024). (p. 5)
- Figura 7: visualização KDE (estimativa de densidade por núcleo) com médias da distribuição corrigida. (p. 5)
- Tabela 2 (p. 6), mediana corrigida do raio (R⊕), erros por bootstrap: 3.000–4.000 K: 2,2169 ± 0,0589; 4.000–6.500 K: 2,5007 ± 0,0396; 6.500–7.000 K: 2,7978 ± 0,1100.
- A correção de completude diminui o raio dos mini-Netunos em estrelas mais quentes que 4.500 K, em média 6,2%, e "barely affects the cooler stars"; após a correção a inclinação da tendência não muda significativamente. (p. 5)
- Na Figura 6, trecho mais plano entre inclinações, com pontos de quebra ("breakpoints") perto de 4.250 K e 6.250 K. (p. 5)
- Teste de hipótese nula para descartar que a distribuição seja uma reta (horizontal ou inclinada), seguindo Vaughan (2010). (p. 5–6)
- 1.000 levantamentos simulados para cada um de quatro modelos: reta plana (flat plateau), reta inclinada, platô com uma inclinação na ponta fria, platô com inclinações nas duas pontas (Figura 8). Os dois primeiros ("unstructured") verificam se a amostra observada é improvável sob distribuição simples; os dois últimos ("structured") verificam se a amostra pode ser reproduzida por formas estruturadas. (p. 6)
- Geração das amostras (p. 6–7), modificando os raios dos 673 TOIs observados: (1) ajustar o modelo aos dados (parâmetros livres: intercepto, inclinação e pontos de quebra, quando houver); (2) coletar o espalhamento em torno da mediana ajustada; (3) colocar todos os planetas sobre a mediana ajustada, mantendo as temperaturas; (4) devolver o espalhamento, sorteado probabilisticamente conforme os mapas de completude no raio onde o planeta termina, multiplicando pelo peso do planeta original; (5) repesar pelos mapas de completude. Só os raios mudam; temperaturas e períodos ficam fixos. Visualização do processo: Figura E2; exemplos: Figura E1. (p. 6–7)
- O teste é feito nos pontos individuais, não nos dados agrupados; com dados agrupados, "there was not consistent statistical significance" na preferência entre hipóteses nulas e modelos estruturados. (p. 7)
- Equação 4 (estatística de razão de verossimilhança, "D statistic", convenção de Protassov et al. 2002, equação 5): D = 2N ln [ Σ w_i |R_i − f_S(T_i)| / Σ w_i |R_i − f_U(T_i)| ], com N = 673, w_i peso de completude, R_i raio, f_S e f_U o raio do melhor modelo estruturado e não estruturado na temperatura da estrela. D negativo: modelo estruturado se ajusta melhor. (p. 7)
- D observado: −28. Dos 1.000 conjuntos simulados com verdade plana ou reta inclinada, só 7 e 2, respectivamente, cruzam −28 (p = 0,007 e 0,002). Para os modelos estruturados com uma e duas inclinações, 44 e 108 em 1.000 cruzam o valor observado (texto e Tabela 3). (p. 7–8)
- Modelos com mais parâmetros sempre se ajustam melhor (todas as comparações dão D ≤ 0), mas o D observado é "highly unlikely to be reproduced by model complexity alone". (p. 7–8)
- Tabela 3 (p. 8): modelo / D mediano / levantamentos que atingem D_obs / fração: platô plano −3,87, 7/1000, 0,007; reta −1,98, 2/1000, 0,002; platô + uma inclinação −9,29, 44/1000, 0,044; platô + duas inclinações −11,18, 108/1000, 0,108.
- Figura 9 (p. 8): até cerca de D = −19, melhores modelos estruturado e não estruturado são estatisticamente indistinguíveis; além de D = −28 é estatisticamente improvável (p ≤ 0,007) que um modelo não estruturado produza preferência tão grande. Título do gráfico: "Simulated D against the observed value: p = 0.007 and 0.002".
- Conclusão estatística: a queda de tamanho nas anãs M é detectada de forma robusta (modelos não estruturados rejeitados com p ≤ 0,007); o aumento nas estrelas F "remains tentative and requires confirmation with additional data", porque, entre modelos estruturados (uma ou duas inclinações), não é possível diferenciá-los com a amostra atual. "It is possible that even more structure in the data exists". (p. 8)
- Figura 8 (p. 7): pontos de quebra dos modelos verdadeiros: uma inclinação, quebra em 4.314 K; duas inclinações, quebras em 4.227 K e 6.108 K. Caixas do gráfico: "7/1000 surveys reach D = -28", "2/1000…", "43/1000…", "108/1000…" (ver inconsistência 43 versus 44).

### 5. Implicações para a formação planetária (p. 8–9)

#### 5.1 Comparação com trabalhos existentes (p. 8)

- Expectativa básica: massa do planeta escala positivamente com a massa estelar; como as relações massa-raio de mini-Netunos também são positivas, espera-se que o raio escale com a massa estelar. (p. 8)
- Indícios de que o raio de planetas do tamanho de Netuno pode variar independentemente da massa quando há gigantes externos no sistema (Bashi 2025; Chen et al. 2026). (p. 8)
- "It is currently unknown" se massa estelar e massa planetária escalam linearmente ou como lei de potência; a análise foca no caso linear. (p. 8)
- Relações massa-raio comparadas: Müller et al. (2024), R ∝ M^0,27; Wolfgang et al. (2016), R ∝ M^0,77; Chen & Kipping (2017), R ∝ M^0,59. (p. 8)
- Inclinações raio planetário–massa estelar (Figura 10): 3.000–4.000 K: 1,43 R⊕/M☉; 4.000–6.500 K: −0,229 R⊕/M☉; últimas duas faixas, 6.000–7.000 K: 2,36 R⊕/M☉. (p. 8)
- Nos extremos, a inclinação mais íngreme R ∝ M^0,77 (Wolfgang et al. 2016) se ajusta; não se ajusta à região intermediária de 4.000–6.500 K. Mesmo a relação mais rasa publicada, R ∝ M^0,27 (Müller et al. 2024), não reproduz o platô entre 4.000 e 6.500 K. (p. 8)
- Equação 5, ajuste global: Rp = (2,542 ± 0,034) R⊕ (M★/M☉)^(0,156 ± 0,027). Consistente com a inclinação do vale de raio com a massa estelar em Parashivamurthy & Mulders (2025), Rp ∝ M★^(0,12 ± 0,06), que também usa o TESS — mas esse trabalho traça outra parte da distribuição (o vale, não o pico dos mini-Netunos). Menor que a de Petigura et al. (2022), Rp ∝ M★^(0,25 ± 0,03), para o tamanho médio dos mini-Netunos no California-Kepler Survey. (p. 8)
- Quebra/achatamento entre 4.000 e 6.500 K corresponde a 0,6–1,1 M☉ (escrito ".6-1.1"). Com o Kepler sem relação nessa região (Mulders et al. 2015b) e nenhuma relação massa-raio recriando o platô, os autores "propose that there may be a suppression of the slope in this region". Mais dados para reduzir as barras de erro e mais modelagem para definir os pontos de quebra. (p. 8)

#### 5.2 Mecanismos possíveis (p. 8–9)

- Perda de massa atmosférica: um planeta de massa e período semelhantes em torno de estrela de maior massa recebe mais fluxo XUV (raios X e ultravioleta extremo) que em torno de estrela de menor massa, gerando correlação negativa entre tamanho do planeta e massa estelar. Possível que, entre 4.000 e 6.500 K, os planetas se formem seguindo a relação esperada, mas as estrelas de maior massa arranquem as atmosferas com mais eficiência, deixando planetas mais massivos com atmosferas de hidrogênio mais leves e, portanto, menores do que o esperado para sua massa. (p. 8–9)
- Acima de 6.500 K, os planetas podem "inflate again" por causa da queda do XUV ao longo da vida das estrelas F (Johnstone et al. 2021). Análise desse efeito: "will be explored in an upcoming paper". Para saber se a fotoevaporação explica a relação é preciso modelagem combinada de formação planetária e evolução atmosférica. (p. 9)
- Relação não linear entre massa do planeta e da estrela: massas de discos são restritas numa faixa larga (0,1–2 massas solares), mas numa faixa estreita (0,6–1 massa solar) poderiam ser independentes da massa estelar; são necessários estudos mais precisos de distribuição de massas de discos. Modelos de formação tendem a mostrar tendência entre massa inicial do disco/massa estelar e massa planetária (Andrews et al. 2013; Pascucci et al. 2016), mas pode ser possível modelar sistemas em que não seja assim. (p. 9)
- Mais mundos aquáticos (water-worlds) em anãs M (Chakrabarty et al. 2026), com raios maiores que planetas puramente de rocha e hidrogênio; ou migração planetária levando a raios semelhantes na faixa de 4.000–6.500 K. Ambas exigem mais modelagem. (p. 9)
- Metalicidade: em torno de estrelas mais ricas em metais, as massas dos planetas são em média maiores; estrelas de tipo mais precoce são em média mais ricas em metais, então a relação observada poderia vir de uma relação metalicidade-massa. Há evidência de que a metalicidade não afeta a massa (Wu 2019) e de que afeta (Owen & Murray-Clay 2018). "There is not yet enough metallicity data on TESS stars to do this check". Como as estrelas do TESS estão na vizinhança solar, idades e, portanto, metalicidades devem ser "relatively similar". (p. 9)

### 6. Conclusão (p. 9)

- Investigaram como o raio mediano dos mini-Netunos do TESS (1,8–4 raios terrestres) muda com a massa estelar, considerando a eficiência de detecção.
- "Previously using Kepler, terrestrial planets (1-4 Earth radii) around stars with an effective temperature from 4000-6000K (M-F stars) appeared to stay around the same size (Mulders et al. 2015b)." (ver inconsistências: "terrestrial" para 1–4 R⊕ e "M-F" para 4.000–6.000 K).
- O TESS cobre faixa mais ampla de temperatura efetiva (3.000–7.000 K) que o Kepler.
- Conclusões: (i) o raio mediano escala com a massa estelar nos extremos: 3.000–4.000 K detectado de forma robusta e 6.500–7.000 K de forma tentativa, consistente com relação massa-raio linear; (ii) há platô ou região de inclinação mais rasa ou negativa entre 4.000 e 6.500 K, inconsistente com relação linear; (iii) os resultados não são efeito de viés observacional, validados pela correção de completude; (iv) ajuste global Rp ∝ M★^(0,156 ± 0,027), que não traça a possível estrutura.
- Explicações oferecidas para o platô: perda fotoevaporativa, escalas não lineares massa estelar/massa planetária e migração planetária. Mais análise é necessária para restringir a relação massa-raio observacionalmente em função do tipo espectral.

### Agradecimentos e dados (p. 10)

- Agradecem a James Owen, Daniel Mortlock e Yvonne Unruh por discussões.
- D.Y.: apoio do U.S. Student Fulbright Program e de bolsa de doutorado do STFC. G.D.M.: FONDECYT projeto 1252141 e ANID BASAL projeto FB210003. H.M.P.: ANID (Beca de doctorado nacional), folio de postulación 21241689.
- Cluster Geryon, do Centro de Astro-Ingeniería UC, usado extensivamente nos cálculos; financiamento de melhorias: ANID BASAL projeto FB21000 (assim escrito; acima aparece FB210003), BASAL CATA PFB-06, Anillo ACT-86, FONDEQUIP AIC-57 e QUIMAL 130008.
- Disponibilidade de dados: "will be shared on reasonable request to the corresponding author" (não são públicos).
- E-mail de contato aparece no rodapé da p. 1 (não reproduzir na matéria).

### Apêndices (p. 10–12)

- A — Precisão dos raios estelares: raios do NASA Exoplanet Archive e do TESS Input Catalog não são derivados de forma homogênea. A Figura A1 refaz a Figura 6 com raios e temperaturas homogêneos do catálogo Bioverse (Hardegree-Ullman et al. 2023), sem correção de completude; as correções são relativamente semelhantes entre tipos espectrais nessa região do espaço de parâmetros. Contagens por faixa na Figura A1 (de 3.250 a 6.750 K): N=44, 77, 56, 63, 64, 73, 27, 3 (soma 407; o texto não explica por que é menor que 673). (p. 10)
- B — Binárias: a abertura larga do TESS faz as curvas de luz incluírem contaminação de outras estrelas. A fração de binárias aumenta com a temperatura efetiva (Kouwenhoven et al. 2009), o que suprimiria mais os trânsitos em estrelas quentes. Falta de vale distinto entre super-Terras e sub-Netunos em populações binárias (Sullivan et al. 2026). Viés por binárias "would steepen the trend we see rather than flatten it". Análise do RUWE por tipo espectral (Figura B1) relativamente constante. (p. 10)
- Figura B1 (leitura do gráfico, p. 11): fração com RUWE ≤ 1,4 nas faixas 3.250–6.750 K — TOIs: 80,5%, 81,2%, 89,3%, 92,9%, 82,0%, 88,1%, 90,9%, 83,3%; controle: 75,0%, 77,5%, 74,3%, 72,8%, 78,2%, 75,1%, 80,3%, 84,4%. RUWE > 1,4 nos TOIs: 17,1%, 15,0%, 9,3%, 3,5%, 5,7%, 3,6%, 1,0%, 11,1%; no controle: 23,5%, 18,0%, 21,6%, 15,5%, 14,4%, 16,1%, 11,2%, 9,7%. Sem dado de RUWE nos TOIs: 2,4%, 3,8%, 1,3%, 3,5%, 12,3%, 8,3%, 8,1%, 5,6%; no controle: 1,6%, 4,6%, 4,1%, 11,7%, 7,5%, 8,8%, 8,5%, 5,8%. O título do painel (b) também diz "Fraction of mini-Neptune TOIs by RUWE", embora a sublegenda diga que é a amostra de controle.
- C — Probabilidades de falso positivo: TOIs são candidatos, não planetas confirmados. Com triceratops (Giacalone et al. 2021), os 673 candidatos foram verificados e a análise refeita; derivado de análise geral da probabilidade de falso positivo do TESS (Parashivamurthy, em preparação). Removendo prováveis falsos positivos, a tendência "remains unaffected". O texto não informa quantos candidatos foram removidos. (p. 11)
- D — Multiplicidade: supõe-se que a massa planetária escale com a do disco e da estrela, mas a massa pode se dividir em vários planetas. ∼25% dos planetas da amostra estão em sistemas multiplanetários confirmados; removê-los não altera a tendência. (p. 11)
- E — Geração de amostras para comparação de modelos: figuras suplementares E1 e E2. Figura E1: um levantamento simulado por modelo com todos os 673 planetas. Figura E2: passo a passo com o modelo de platô e duas inclinações; painéis: "1. Fit the model to the real planets", "2. Collect each planet's offset from it", "3. Move every planet onto the curve", "4. Which offset gets drawn (slot at 4998 K)", "4. Add the chosen offsets back on", "5. Re-read each weight at its new radius". No painel "4. Which offset gets drawn", quatro opções: "Uniform draw: detection as in the observed pool", "Donor weight only: detection removed", "New detectability only: detection counted twice", "Used here: detection re-applied for this slot". (p. 11–12)

### Inconsistências internas da fonte (registradas, não resolvidas)

1. Faixa das estrelas F: o resumo e as conclusões dizem 6.500–7.000 K; a introdução e a legenda da Figura 1 dizem 6.000–7.000 K; as inclinações da seção 4 e da seção 5.1 falam em "the last two temperature bins, 6000K-7000K". A Tabela 2 usa 6.500–7.000 K. Na matéria, seguir o resumo (6.500–7.000 K) para o resultado e, se citar a Figura 1, a faixa dela.
2. Petigura et al. (2022): α = 0,23 ± 0,04 na introdução (p. 2) e Rp ∝ M★^(0,25 ± 0,03) na seção 5.1 (p. 8).
3. Modelo com uma inclinação: 44/1000 (texto e Tabela 3) versus "43/1000 surveys reach D = -28" no painel da Figura 8.
4. Pontos de quebra: "around 4250K and 6250K" no texto (p. 5) versus 4.314 K (uma inclinação) e 4.227 K / 6.108 K (duas inclinações) nas Figuras 8 e E1 — não necessariamente contraditórios (aproximação versus ajuste), mas diferentes.
5. Efeito da correção: o texto diz que ela reduz o raio em média 6,2% acima de 4.500 K e "barely affects the cooler stars"; a legenda da Figura 5 diz que os deslocamentos são "fairly consistent across spectral types". Na própria Figura 5: 2,17→2,10 (≈3%), 2,68→2,45 (≈9%), 2,89→2,80 (≈3%) (contas da redação).
6. Conclusão: chama de "terrestrial planets" os de 1–4 raios terrestres e chama de "M-F stars" a faixa 4.000–6.000 K (que, pela própria classificação do artigo, é K a G).
7. Tensão aparente: o resumo diz que há "more sub-Neptunes around lower mass stars"; a introdução diz que o Kepler achou "fewer mini-Neptunes around M dwarfs". Os dois trechos citam trabalhos diferentes e podem se referir a recortes de tamanho diferentes, mas o artigo não reconcilia.
8. Nome do satélite invertido na introdução ("Transiting Exoplanet Satellite Survey").
9. Financiamento: "ANID BASAL project FB210003" e "ANID BASAL project FB21000".
10. Figura E2: dois painéis numerados "4." (e nenhum painel 4 duplicado é explicado); a legenda fala em "Panel 4".
11. Figura 10, painel esquerdo: a legenda do gráfico lista três retas como "R ∝ M^.77" (duas azuis e uma vermelha), diferindo só na normalização, sem explicação.
12. Contagem da amostra: 673 planetas, mas a Figura A1 (catálogo Bioverse) soma 407 planetas; o texto não explica a diferença (provavelmente cobertura do catálogo, não confirmado).

---

## 3. Citações possíveis (original em inglês, com página)

1. "The relation between the sizes of planets and the masses of the stars they orbit provide key constraints on planet formation and evolution." (p. 1, resumo)
2. "For planets smaller than Neptune however, the trend is less clear or even contradictory" (p. 1, resumo)
3. "Based on model comparison, we robustly detect a decrease for M dwarfs and tentatively detect an increase for F stars." (p. 1, resumo)
4. "This trend fulfils the expectation that planet size scales with stellar mass." (p. 1, resumo)
5. "Studying the distribution of mini-Neptunes can help us fill a gap in knowledge about the scaling of planet size with spectral type across the entire main sequence." (p. 1)
6. "The positive correlation between planet size and stellar mass was expected to be observed, but there was no discernible trend" (p. 2, sobre o Kepler)
7. "We observe that the expected stellar mass-planet radius dependence exists, but that this only becomes apparent at the extreme ends of the main sequence, for M and F stars, and not for the intermediate sized stars (G and K stars)." (p. 5)
8. "It is possible that there are separate regimes, and that there is a flattening of the slope between 4000-6500K." (p. 5)
9. "the increase in planet size for F stars remains tentative and requires confirmation with additional data." (p. 8)
10. "we cannot claim that the models are differentiable with the current sample." (p. 8)
11. "It may just fit the noise better." (p. 8, legenda da Figura 9, sobre modelos estruturados)
12. "More data is needed to reduce the error bars, and more modelling work is needed in order to determine exactly where the breakpoints in the models should be" (p. 8)
13. "the more massive stars strip away the atmospheres more efficiently, leading to more massive planets having lighter hydrogen atmospheres, and thus smaller sizes expected for their mass" (p. 9)
14. "Above 6500K, it is possible that planets inflate again due to the lifetime XUV drop-off for F stars" (p. 9)
15. "In order to determine if photoevaporation could explain the observed relationship, a combined modeling approach of planet formation and atmospheric evolution is necessary." (p. 9)
16. "there is not yet enough metallicity data on TESS stars to do this check." (p. 9)
17. "we are able to get a new view of an apparent relationship." (p. 9)
18. "Any biases that result from the inclusion of binaries would steepen the trend we see rather than flatten it" (p. 10)
19. "Removing likely false positives from our sample, the trend that we observe remains unaffected." (p. 11)

Atribuição: três autores → "escrevem os autores". Não há declarações a jornalistas nem comunicado de imprensa; todas as falas vêm do artigo.

---

## 4. Ressalvas e limitações declaradas pela fonte

- O aumento nas estrelas F é tentativo e precisa de confirmação com mais dados; só a queda nas anãs M é robusta (p. 1, 8, 9).
- Os modelos estruturados (uma versus duas inclinações) não são distinguíveis com a amostra atual; pode haver ainda mais estrutura nos dados (p. 8).
- Modelos estruturados podem simplesmente "fit the noise better"; até D ≈ −19 estruturado e não estruturado são indistinguíveis (p. 8, Figura 9).
- Com dados agrupados em faixas, a comparação de modelos não deu significância consistente; o teste vale nos pontos individuais (p. 7).
- A fotoevaporação é "one explanation" / "one possible mechanism"; verificar exige modelagem combinada de formação e evolução atmosférica, prometida para trabalho futuro (p. 1, 8–9).
- Não se sabe se a massa planetária escala linearmente ou como lei de potência com a massa estelar; a análise supõe caso linear (p. 8).
- O raio de planetas do tamanho de Netuno pode não acompanhar a massa quando há gigantes externos (p. 8).
- Metalicidade não verificada por falta de dados do TESS; possível viés (p. 9).
- Raios estelares do arquivo da NASA e do TIC não são homogêneos; teste com Bioverse sem correção de completude (p. 10).
- Contaminação e binárias pela abertura larga do TESS; os autores argumentam que o viés aumentaria a inclinação, não a achataria (p. 10).
- Uso de candidatos (TOIs), não planetas confirmados; teste com triceratops baseado em trabalho ainda em preparação (p. 11).
- Recuperação sem verificação completa; muitos "falsos positivos" com SDE ≥ 7 supostamente removíveis (p. 4). SDE 7 = 1% de falso alarme só em ruído branco; "optimistic" para ruído real (p. 3).
- Só ∼80% dos TOIs são recuperados pelo método e só eles entram na análise (p. 3).
- Simplificações das injeções: excentricidade zero, parâmetro de impacto até 0,9, trânsitos rasantes ignorados, ∼30 injeções por estrela (p. 4).
- Corte de período em 25 dias; super-Terras excluídas; limite inferior de 1,8 R⊕ (testado de 1,5 a 2) (p. 2–3).
- Amostras pequenas nas pontas: 31 planetas na faixa de 3.000–3.500 K e 18 na de 6.500–7.000 K na Figura 5; 3 planetas na última faixa da Figura A1.
- Dados disponíveis só por pedido aos autores (p. 10).

---

## 5. Mapa de contexto

### Antecedentes citados pela fonte (autor e ano conforme a lista de referências)

- Missões: Kepler (Borucki et al. 2010, Science 327, 977), K2 (Howell et al. 2014, PASP 126, 398), TESS (Ricker et al. 2015, Journal of Astronomical Telescopes, Instruments, and Systems 1, 014003), Gaia (Gaia Collaboration et al. 2016, A&A 595, A1).
- Raios estelares: Berger, Schlieder & Huber 2023 (arXiv:2301.11338).
- Vale de raio: Fulton et al. 2017 (AJ 154, 109); dependência com tipo espectral: Wu 2019 (ApJ 874, 91); Parashivamurthy & Mulders 2025 (A&A 703, A8); Gillis, Cloutier & Pass 2026 (arXiv:2602.23364); limite empírico: Ho & Van Eylen 2023 (MNRAS 519, 4056).
- Penhasco de raio: Kite et al. 2019 (ApJ 887, L33); Lee & Owen 2025 (ApJ 980, L40).
- Taxas de ocorrência: Mulders, Pascucci & Apai 2015a (ApJ 798, 112) e 2015b (ApJ 814, 130); Kunimoto & Matthews 2020 (AJ 159, 248); Petigura et al. 2022 (AJ 163, 179); Hardegree-Ullman et al. 2025 (AJ 170, 183); Dressing & Charbonneau 2013 (ApJ 767, 95); Hsu, Ford & Terrien 2020 (MNRAS 498, 2249); Morton & Swift 2014 (ApJ 791, 10).
- Por tipo espectral: Johnson et al. 2010 (PASP 122, 905; gigantes em estrelas F–A); Gillon et al. 2017 (Nature 542, 456; TRAPPIST); Sabotta et al. 2021 (A&A 653, A114; CARMENES).
- Envelopes de H/He maiores em estrelas de maior massa: Lopez & Fortney 2014 (ApJ 792, 1); Lozovsky et al. 2021 (A&A 652, A110).
- Discos: Andrews et al. 2013 (ApJ 771, 129); Pascucci et al. 2016 (ApJ 831, 125). Formação: Raymond, Quinn & Lunine 2004 (Icarus 168, 1); Burn et al. 2024 (arXiv:2411.16879).
- Massa estelar versus temperatura: Pecaut & Mamajek 2013 (ApJS 208, 9).
- Métodos: Hippke & Heller 2019 (A&A 623, A39; transitleastsquares); Ment & Charbonneau 2023 (AJ 165, 265); Giacalone & Dressing 2025 (AJ 169, 45); Yaptangco et al. 2025 (AJ 169, 153); Vaughan 2010 (MNRAS 402, 307); Protassov et al. 2002 (ApJ 571, 545); Giacalone et al. 2021 (AJ 161, 24; triceratops); Hardegree-Ullman et al. 2023 (AJ 165, 267; Bioverse).
- Relações massa-raio: Wolfgang, Rogers & Ford 2016 (ApJ 825, 19); Chen & Kipping 2017 (ApJ 834, 17); Müller et al. 2024 (A&A 686, A296).
- Gigantes externos e raio: Bashi 2025 (MNRAS 544, L51); Chen et al. 2026 (ApJ 1002, L42).
- XUV de estrelas F: Johnstone, Bartel & Güdel 2021 (A&A 649, A96).
- Mundos aquáticos em anãs M: Chakrabarty et al. 2026 (ApJ 999, 188).
- Metalicidade: Owen & Murray-Clay 2018 (MNRAS 480, 2206); Wu 2019.
- Binárias: Kouwenhoven et al. 2009 (A&A 493, 979); Sullivan, Dattilo & Batalha 2026 (AJ 171, 53).
- Bibliotecas citadas no texto sem referência formal: batman, lightkurve.

### Estado da área (segundo a fonte)

- Gigantes: tendência clara com a massa estelar (mais comuns em estrelas de maior massa).
- Planetas menores que Netuno: quadro confuso — mais sub-Netunos em estrelas de menor massa; menos mini-Netunos em anãs M; sem tendência clara de tamanho de K a F tardio no Kepler (Mulders et al. 2015b); tendência rasa (0,23–0,25) no California-Kepler Survey (Petigura et al. 2022). Amostras de anãs M da era Kepler eram de ∼50 estrelas.

### Implicações e próximos passos apontados pela fonte

- Formação: a tendência nos extremos é compatível com a ideia de que estrelas de maior massa têm discos de maior massa e fazem planetas maiores.
- O platô intermediário pede explicação: fotoevaporação (mais XUV em estrelas de maior massa), relação não linear disco/estrela, mundos aquáticos em anãs M, migração, metalicidade.
- Próximos passos: mais dados para reduzir as barras de erro (sobretudo nas estrelas F), mais modelagem para fixar pontos de quebra, modelagem combinada de formação e evolução atmosférica, artigo futuro sobre a queda do XUV em estrelas F, estudos mais precisos de massas de discos, dados de metalicidade para estrelas do TESS.

---

## 6. Lacunas para o leitor leigo

Legenda: FONTE = está no artigo; CONTEXTO = conhecimento científico consolidado, fora do artigo.

- Sequência principal. CONTEXTO: é a longa fase da vida de uma estrela em que ela funde hidrogênio em hélio no núcleo; a maior parte das estrelas visíveis, incluindo o Sol, está nela. Nessa fase, a massa determina quase tudo: estrelas de maior massa são maiores, mais quentes e mais luminosas. "Extremos da sequência principal", no título, são as pontas fria (anãs M) e quente (estrelas F) da faixa estudada — não os extremos absolutos (que vão de anãs M tardias a estrelas O). FONTE: o artigo estuda 3.000–7.000 K.
- Temperatura efetiva como medida de massa. CONTEXTO: temperatura efetiva é a temperatura de um corpo negro que irradiaria a mesma energia por unidade de área que a estrela; mede-se pelo espectro e pelas cores. Na sequência principal, temperatura e massa andam juntas, de modo que uma serve de régua para a outra. FONTE: o artigo usa a tabela de Pecaut & Mamajek (2013) para converter; nas faixas citadas, 3.250 K ≈ 0,26 massa solar, 4.250 K ≈ 0,68, 6.250 K ≈ 1,20 e 6.750 K ≈ 1,44; 4.000–6.500 K ≈ 0,6–1,1 M☉.
- Classes espectrais M, K, G, F. CONTEXTO: a sequência O, B, A, F, G, K, M ordena as estrelas da mais quente para a mais fria. O Sol é uma G2 com temperatura efetiva de cerca de 5.770 K. Faixas aproximadas (os limites variam entre autores): M abaixo de ~3.900 K; K de ~3.900 a ~5.300 K; G de ~5.300 a ~6.000 K; F de ~6.000 a ~7.300 K. Anãs M têm de ~0,08 a ~0,6 massa solar e são as estrelas mais comuns da galáxia (cerca de três quartos das estrelas próximas — proporção aproximada). FONTE: a Figura 6 marca M, K, G e F sob o eixo de temperatura.
- Raio terrestre. CONTEXTO: cerca de 6.371 km (raio médio da Terra). Netuno tem cerca de 3,9 raios terrestres (raio médio de ~24.600 km). Um mini-Netuno de 2,5 raios terrestres teria uns 16.000 km de raio — conta da redação.
- Mini-Netuno, ou sub-Netuno. FONTE: no artigo, planetas de 1,8 a 4 raios terrestres, entre o vale de raio e o penhasco de raio. CONTEXTO: não há planeta assim no Sistema Solar, mas é o tipo mais comum entre os achados pelo Kepler em órbitas curtas. Composição ainda debatida: núcleo de rocha e metal com envelope de hidrogênio e hélio de alguns por cento da massa, ou mundos ricos em água. Usar os dois nomes na matéria: "mini-Netuno, ou sub-Netuno".
- Super-Terra. CONTEXTO: planetas um pouco maiores que a Terra, tipicamente rochosos, abaixo do vale de raio (~1–1,7 raio terrestre). FONTE: excluídos da amostra porque são detectáveis a raios menores em anãs M.
- Vale de raio (radius valley, também "lacuna de Fulton"). FONTE: Fulton et al. 2017; o artigo põe seu centro em 1,8 R⊕ para estrelas FGK. CONTEXTO: escassez de planetas entre cerca de 1,5 e 2 raios terrestres, identificada no California-Kepler Survey, que separa super-Terras rochosas de sub-Netunos com atmosfera; explicações principais: fotoevaporação e perda de massa movida pelo calor do núcleo.
- Penhasco de raio (radius cliff). FONTE: Kite et al. 2019; queda abrupta na ocorrência de planetas entre 2 e 4 R⊕ (localização "loose"), antes de voltar a subir para tamanhos de Júpiter; "less well understood". CONTEXTO: Kite et al. (2019) propuseram que o hidrogênio se dissolve no oceano de magma dos planetas sob alta pressão ("crise de fugacidade"), limitando o crescimento dos envelopes. Não importar números da edição de 12/12 sobre fugacidade.
- TESS. FONTE: Transiting Exoplanet Survey Satellite; setores de cerca de 28 dias (o artigo diz que o corte original de 28 dias refletia a duração do setor); zona de visão contínua (CVZ) com mais TOIs; curvas de luz TESS-SPOC de cadência longa. CONTEXTO: satélite da NASA lançado em 18 de abril de 2018 num Falcon 9, missão liderada pelo MIT; quatro câmeras que juntas cobrem uma faixa de 24 por 96 graus do céu; observa cada setor por cerca de 27 dias (duas órbitas de ~13,7 dias) e varre quase o céu inteiro, preferindo estrelas próximas e brilhantes; as zonas de visão contínua, perto dos polos da eclíptica, são observadas por cerca de um ano.
- Kepler e K2. FONTE: levantamento de trânsitos; a Figura 1 compara "Kepler (K2 + KOI)" com o TESS. CONTEXTO: o telescópio espacial Kepler, da NASA, foi lançado em março de 2009 e observou por cerca de quatro anos um único campo nas constelações de Cisne e Lira, com ~150 mil estrelas; após a falha de uma segunda roda de reação, em 2013, operou como missão K2 (2014–2018), apontando para campos ao longo da eclíptica; foi aposentado em outubro de 2018. Mirava sobretudo estrelas parecidas com o Sol, distantes e fracas.
- TOI e KOI. FONTE: TESS Objects of Interest, lista do NASA Exoplanet Archive baixada em abril de 2025; classes FP, FA e APC removidas. CONTEXTO: TOI é um sinal do TESS que passou pela triagem inicial e virou candidato a planeta, mas ainda não confirmado; KOI (Kepler Object of Interest) é o equivalente do Kepler. FP = falso positivo (sinal real que não é planeta, como binária eclipsante); FA = falso alarme (ruído ou artefato instrumental); APC = candidato ambíguo. O NASA Exoplanet Archive é operado pelo NExScI/IPAC, no Caltech.
- Método do trânsito. CONTEXTO: o planeta passa na frente da estrela e bloqueia uma fração da luz proporcional ao quadrado da razão entre os raios. Contas da redação: um planeta de 2,5 raios terrestres diante de uma estrela como o Sol apaga cerca de 0,05% da luz; diante de uma anã M com 0,3 raio solar, cerca de 0,6% — por isso o mesmo planeta é muito mais fácil de achar em estrela pequena. FONTE: a probabilidade geométrica de trânsito usada é (R★ − Rp)/a.
- Completude. FONTE: fração de planetas reais que o método consegue achar numa dada célula de período, raio e temperatura; cada TOI recebe peso inverso dessa fração (e da probabilidade de trânsito). CONTEXTO: sem essa correção, uma amostra superestima planetas fáceis de ver (grandes, órbitas curtas, estrelas pequenas e calmas).
- Injeção e recuperação. FONTE: planetas falsos (sinais de trânsito sintéticos, gerados com batman) inseridos em curvas de luz reais de 664 estrelas sem planetas conhecidos, ∼30 por estrela, depois procurados "às cegas" com transitleastsquares; a fração reencontrada mede a completude. CONTEXTO: é o equivalente a esconder ovos num jardim e contar quantos o caçador acha, para saber quantos ele deixa de achar quando os ovos são de verdade.
- SDE (Signal Detection Efficiency). FONTE: limiar 7, equivalente a 1% de falso alarme em ruído branco. CONTEXTO: medida de quanto o pico do sinal se destaca do espectro de buscas do algoritmo TLS; quanto maior, mais confiável.
- Candidate Target List (CTL). FONTE: lista de onde saiu a amostra de controle. CONTEXTO: subconjunto do TESS Input Catalog (TIC) priorizado para observação em cadência curta, com estrelas anãs brilhantes adequadas à busca de planetas pequenos.
- Mediana e mediana ponderada. CONTEXTO: a mediana é o valor do meio de uma lista ordenada; ao contrário da média, não é arrastada por valores extremos. Na ponderada, cada planeta conta com seu peso, e a mediana fica onde se acumula metade do peso total. FONTE: escolhida por ser robusta à escala logarítmica ou linear.
- Bootstrap. FONTE: 1.000 reamostragens para as barras de erro. CONTEXTO: técnica que sorteia, com reposição, novas amostras a partir da própria amostra para estimar a incerteza de uma estatística.
- Teste KS (Kolmogorov–Smirnov). FONTE: valores-p de 0,202 a 0,923 na Tabela 1. CONTEXTO: compara duas distribuições; valor-p alto indica que não há evidência de que as amostras venham de populações diferentes.
- Hipótese nula e valor-p. FONTE: p = 0,007 e 0,002 para os modelos sem estrutura. CONTEXTO: o valor-p é a probabilidade de obter um resultado tão extremo quanto o observado se a hipótese nula (aqui, "não há estrutura") fosse verdadeira; 0,007 equivale a 7 em mil.
- Estatística D (razão de verossimilhança). FONTE: Equação 4, D observado −28.
- KDE. FONTE: Figura 7, largura de banda "silverman". CONTEXTO: estimativa de densidade por núcleo, um histograma suavizado.
- Relação massa-raio. FONTE: R ∝ M^0,27 (Müller et al. 2024), M^0,59 (Chen & Kipping 2017), M^0,77 (Wolfgang et al. 2016). CONTEXTO: diz quanto o raio cresce quando a massa cresce; para planetas com envelope de gás o raio cresce mais rápido com a massa do que para planetas rochosos. Expoente 0,77: dobrar a massa aumenta o raio em ~70% (conta da redação: 2^0,77 ≈ 1,71); expoente 0,27: ~21% (2^0,27 ≈ 1,21).
- Fotoevaporação. FONTE: "One explanation" para o platô; mais fluxo XUV em estrelas de maior massa para mesma massa e período do planeta; possível reinflação acima de 6.500 K pela queda do XUV das estrelas F (Johnstone et al. 2021). CONTEXTO: a radiação de alta energia da estrela (raios X e ultravioleta extremo, juntos chamados XUV) aquece as camadas altas da atmosfera de hidrogênio e hélio do planeta até que o gás escape para o espaço; o efeito é mais intenso nas primeiras centenas de milhões de anos da estrela. É uma das explicações clássicas do vale de raio. Coerência: as edições de 11/12 e 12/12 também falam de fotoevaporação; não contradizer e não importar números.
- Perda de massa movida pelo núcleo (core-powered mass loss). FONTE: o artigo NÃO cita esse mecanismo. CONTEXTO: hipótese alternativa para o vale de raio em que o calor residual da formação, irradiado pelo núcleo rochoso, ajuda a expulsar o envelope (Ginzburg, Schlichting & Sari 2018; Gupta & Schlichting 2019). Se mencionado, deixar claro que não está no artigo.
- RUWE. FONTE: Figura B1, limiar 1,4. CONTEXTO: Renormalised Unit Weight Error, indicador do satélite Gaia, da ESA (lançado em dezembro de 2013), de quão bem o movimento da estrela no céu se ajusta ao modelo de estrela única; valores acima de ~1,4 sugerem companheira não resolvida ou outro problema astrométrico.
- Disco protoplanetário. FONTE: discos de maior massa contêm mais material e formam planetas maiores; massas de discos restritas na faixa de 0,1–2 massas solares de estrela. CONTEXTO: disco de gás e poeira que envolve uma estrela recém-nascida e de onde se formam os planetas; observações em ondas milimétricas (ALMA, por exemplo) indicam que a massa de poeira do disco cresce com a massa da estrela.
- Metalicidade. FONTE: estrelas mais ricas em metais têm planetas de maior massa em média; dados do TESS insuficientes. CONTEXTO: em astronomia, "metal" é todo elemento mais pesado que hidrogênio e hélio; a metalicidade mede a proporção deles e é medida por espectroscopia.
- Migração planetária. FONTE: citada como possível explicação. CONTEXTO: planetas podem mudar de órbita depois de formados, sobretudo por interação gravitacional com o disco de gás; muitos mini-Netunos de órbita curta provavelmente se formaram mais longe.

Não confirmado (não usar como fato sem checar): títulos exatos de Mulders et al. 2015a/2015b; número atual de TOIs e de exoplanetas confirmados na data da matéria; detalhes da relação de Müller et al. (2024) além do expoente 0,27 citado no artigo.

---

## 7. Ideias de analogias e de cenas de abertura

### Analogias

1. Herança de estatura: era de esperar que "pais" maiores (estrelas de maior massa, com discos maiores) tivessem "filhos" maiores, como numa família em que a altura passa de geração em geração. O que o TESS vê é que isso vale para as famílias muito baixas e muito altas, mas, no meio da população, filhos de pais de 0,6 e de 1,1 massa solar saem praticamente do mesmo tamanho — como se algo "aparasse" os planetas das estrelas médias. (Física fiel: a expectativa é disco de maior massa → planeta de maior massa → raio maior.)
2. Ovos de Páscoa escondidos (injeção e recuperação): para saber quantos ovos as crianças deixam passar no jardim, o organizador esconde ovos marcados em lugares conhecidos e conta quantos voltam. Os autores esconderam ~30 planetas falsos em cada uma de 664 estrelas reais; onde voltam poucos, cada planeta real achado "vale" por vários.
3. Moeda diante de um farol versus diante de uma lanterna (trânsito): o mesmo planeta de 2,5 raios terrestres apaga cerca de 0,05% da luz de uma estrela como o Sol e cerca de 0,6% da de uma anã M com 0,3 raio solar (contas da redação) — por isso o recenseamento é desigual e precisa de correção.
4. Secador de cabelo (fotoevaporação): estrelas de maior massa sopram mais radiação XUV sobre um planeta na mesma órbita, como um secador mais potente que tira mais água de um cabelo; a atmosfera "inchada" de hidrogênio encolhe, e o planeta parece menor do que sua massa sugeriria. Deixar claro que é hipótese.
5. Régua de temperatura (classes espectrais): as cores de um fogão a gás ou de um ferro em brasa — vermelho mais frio, branco-amarelado mais quente — servem de termômetro; na sequência principal, esse termômetro também é balança, porque temperatura e massa andam juntas.
6. Moeda viciada (teste estatístico): para saber se uma moeda é viciada, joga-se uma moeda honesta mil vezes no computador e vê-se com que frequência aparece um resultado tão extremo; os autores simularam mil "universos" sem estrutura e só 7 (ou 2) reproduziram o padrão observado.

### Cenas de abertura

1. O céu sobre os Andes, em Santiago, numa noite clara: os três autores têm vínculo com instituições de Santiago (Pontificia Universidad Católica de Chile e Universidad de Chile; a primeira autora também com o Imperial College London), num país de céus muito escuros — mas a descoberta vem de um satélite que nunca olhou do chão. Abrir com o contraste entre os observatórios do deserto do Atacama e um telescópio que mede pequenas sombras de longe. (Cuidado: o artigo não diz que algum telescópio chileno foi usado; a cena é apenas de ambientação.)
2. Uma régua imaginária encostada em mais de seiscentas estrelas, da anã vermelha de 3.000 graus à estrela branco-amarelada de 7.000: os planetas ao lado das menores medem cerca de 2,2 vezes a Terra; ao lado das maiores, quase 2,8 (Tabela 2); no meio, uma estranha planície em 2,5. Abrir com essa imagem de "escada com patamar".
3. A sombra de um planeta que não existe: os autores inseriram trânsitos falsos em curvas de luz reais — por exemplo, na estrela TIC 319431116, de 6.762 kelvin — e viram quais seu próprio programa reencontrava. Abrir com o ato de "plantar" planetas fantasmas para medir a própria cegueira.
4. (Reserva) A pergunta de criança: estrelas grandes têm planetas grandes? Para os gigantes, a resposta é sim; para os mundos menores que Netuno — os mais comuns da galáxia, que o Sistema Solar não tem —, a era Kepler deu respostas contraditórias.

---

## 8. Inventário visual (14 figuras; todas extraídas)

Crédito de todas: Yaptangco, Mulders e Parashivamurthy (2026), Monthly Notices of the Royal Astronomical Society (aceito), arXiv:2612.13843 · CC BY 4.0. A imagem de destaque do post (TESS-Reveals.png) é recorte da Figura 1 e não é usada; a figura entra direto do PDF.

1. fig01 — Figure 1, p. 2. "Figure 1. Distributions of Planet Candidates across stellar effective temperature, comparing between Kepler and TESS. Note that the TESS planet candidates are more abundant for small M dwarfs (between 3000-4000K) and for large F stars (between 6000-7000K) compared to Kepler+K2 planet candidates, which enables this study."
2. fig02 — Figure 2, p. 3. "Figure 2. Histograms comparing the distributions of TOIs that host mini-Neptunes versus our stellar sample for injection and recovery. In grey, corresponding to the righthand y-axis, is the unfiltered CTL sample that we drew our control stellar sample from. Our stellar sample contains no known planets. The distributions of TESS Magnitude, Stellar Radius, Effective Temperature, and Number of TESS Sectors Observed are similarly distributed between the TOI mini-Neptunes host stellar sample and our control stellar sample."
3. fig03 — Figure 3, p. 4. "Figure 3. Example of simulated injected planets into one TESS lightcurve (TIC 319431116). Dots in green are detected and dots in red are not detected by our recovery pipeline as detailed in subsection 2.5."
4. fig04 — Figure 4, p. 5. "Figure 4. Sample of our completeness maps across spectral type, with contour lines that follow the 50% and 80% recovery lines, respectively. The detection contours shift towards larger radii and shorter periods for hotter stars."
5. fig05 — Figure 5, p. 5. "Figure 5. Sample of planet radius histograms across spectral type, showing observed versus completeness corrected versions. All of the corrections shift the median planet size per effective temperature bin to be smaller. However, the shifts are typically small for mini-Neptunes, and fairly consistent across spectral types."
6. fig06 — Figure 6, p. 6. "Figure 6. Comparison of stellar effective temperature versus stellar mass and versus the median mini Neptune. The grey dots in the background are the individual planets in the TOI sample across radius/stellar effective temperature space. Error bars are derived from bootstrapping."
7. fig07 — Figure 7, p. 6. "Figure 7. We show the means of the completeness-corrected mini-Neptune distribution, as well as KDEs for the sample at different stellar effective temperature bins, using the bandwidth factor “silverman.”"
8. fig08 — Figure 8, p. 7. "Figure 8. Visualization of the weighted medians of each of the 1000 samples generated for each of four underlying models: flat plateau, straight sloped line, plateau with one sloping section, and plateau with two sloping sections. In blue are discrete examples of binned medians for visualisation purposes (the null hypothesis tests are not conducted on the binned points. They are conducted directly on the data points. The bins are included for visualisation only.) This plot shows the variability among different samples. An example of an individual sample for each underlying model is shown in Figure E1."
9. fig09 — Figure 9, p. 8. "Figure 9. The D statistic as described in Equation 4, as calculated for each of the four underlying models. In most cases, the best structured model outperforms the best unstructured model (negative D), but this is not necessarily an indicator that the structured case is truly better. It may just fit the noise better. Up until roughly D = −19, the best unstructured and structured models are statistically indistinguishable. However, past D = −28, where our true observed sample lies, it is statistically unlikely p ≤ 0.007 that an unstructured underlying model would reproduce such a large preference for a structured model."
10. fig10 — Figure 10, p. 9. "Figure 10. Mini-Neptune median relationship and stellar mass, for a comparison of two different planet mass-planet radius relationships. (Left) Comparison to Wolfgang et al. (2016), R ∝ M^0.77, showing that it fits well at the extremes of the main sequence but performs poorly in the middle. (Right) Comparison to Müller et al. (2024), R ∝ M^0.27, showing that even a shallow mass-radius relationship does not reproduce the plateau. Error bars are derived from bootstrapping."
11. fig11 — Figure A1, p. 10. "Figure A1. Stellar Temperature versus median mini-Neptune radius using the homogeneously derived stellar parameters from the Bioverse catalogue (Hardegree-Ullman et al. 2023)."
12. fig12 — Figure B1, p. 11. "(a) RUWE fraction for the TOI sample. (b) RUWE fraction for the control sample. Figure B1. Comparison of RUWE score across spectral type for our planetary sample and control sample used for injection and recovery. We note that the RUWE fraction is relatively consistent across spectral type." (As sublegendas (a) e (b) ficam abaixo de cada painel no PDF e não entraram no recorte; o painel da esquerda é a amostra de TOIs e o da direita, a de controle.)
13. fig13 — Figure E1, p. 12. "Figure E1. Individual samples (one out of 1000), generated based on four different underlying models: flat plateau, straight line, plateau with one slope, and plateau with two slopes. These datapoints represent one sample of 1000 as shown by Figure 8."
14. fig14 — Figure E2, p. 12. "Figure E2. This is a step-by-step guide of the process we use to generate new samples that resemble our 673 TOI planets, with shifted medians based on different underlying models. Panel 4 shows different ways of re-drawing the distribution using weights, versus the one used for this analysis: accounting for the detectability of the donor planet and for the detectability of the new planet."

Tabelas (não entram como imagem): Tabela 1 (p. 4, valores-p KS), Tabela 2 (p. 6, medianas corrigidas), Tabela 3 (p. 8, estatísticas D).

Sugestão de uso na matéria: a figura de temperatura × raio mediano × massa estelar (fig06) é o resultado central; a comparação Kepler × TESS (fig01) explica por que o estudo só é possível agora; as relações massa-raio (fig10) mostram o platô; o mapa de recuperação (fig03) e os mapas de completude (fig04) ilustram a injeção e recuperação; a distribuição de D (fig09) ilustra o teste estatístico.
