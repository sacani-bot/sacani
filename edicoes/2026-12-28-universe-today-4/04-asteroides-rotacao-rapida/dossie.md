# Dossiê: a maioria dos pequenos asteroides próximos da Terra gira depressa demais

Fonte principal: Alarcon, Licandro & Serra-Ricart (2026), Astronomy & Astrophysics, lida na versão aceita (arXiv:2602.18562v1, 20/2/2026). As páginas citadas (p.) são dessa versão. "Paper II" é a continuação (arXiv:2611.31871v1, 24/11/2026), preprint submetido em 7/9/2026, ainda sem indicação de aceite.

## 1. Fato central

Três astrônomos ligados ao Instituto de Astrofísica de Canarias observaram 249 asteroides próximos da Terra, pequenos, com os telescópios TTT do Observatório do Teide (Tenerife), mediram o período de 161 e viram que 156 completam uma volta em menos de 2,2 horas; a proporção de giros rápidos cresce quanto menor o corpo, o que implica que a maioria precisa de alguma coesão além da própria gravidade. O artigo é do começo do ano: aceito em 5/2/2026, publicado em março.

## 2. Inventário de dados

### Registro
- Recebido em 11/12/2025; aceito em 5/2/2026 (p. 1). arXiv: "Accepted for publication in Astronomy & Astrophysics. 14 pages, 6 figures". DOI da revista: 10.1051/0004-6361/202558528.
- Afiliações (p. 1): Alarcon e Serra-Ricart: IAC, Universidad de La Laguna e Light Bridges; Licandro: IAC e Universidad de La Laguna. A Light Bridges opera os telescópios (p. 8, agradecimentos): vínculo a informar com naturalidade.
- Financiamento: Agencia Estatal de Investigación, referência PID2020-120464GB-100, como impressa (p. 8).

### Resumo (p. 1)
- 249 NEAs; 156 novos rotadores rápidos (P < 2,2 h), 87 deles com volta em menos de 10 min.
- Prevalência: 60,6–80,3% (22 < H < 24); 77,3–89,4% (24 < H < 26); 94,1–96,1% (H > 26).
- 98 alvos exigem coesão acima da de um monte de entulho fraco; 22 "são compatíveis apenas com interiores compactos e de alta resistência" (ver alerta 1 da seção 10).

### Introdução (p. 1–2)
- Limite de rotação sem coesão: cerca de 2,2 h para densidades típicas. Acima dele: perda de massa, mudança de forma ou ruptura.
- Quase não há asteroides maiores que algumas centenas de metros girando mais rápido que isso, com poucas exceções (Chang et al. 2017, 2019, 2022; Strauss et al. 2024).
- NEAs menores que ~200 m com frequência passam do limite.
- Forças de van der Waals entre grãos finos dão resistência à tração de dezenas a centenas de pascals, suficiente para estabilizar um corpo de 100 m com período de poucos minutos (Holsapple 2007; Scheeres et al. 2010; Sánchez & Scheeres 2014).
- Hergenrother & Whiteley (2011): 53 NEAs pequenos; no mínimo dois terços dos de H > 20 são rápidos, e no mínimo 79% dos de H ≥ 24.
- MANOS (Thirouin et al. 2016, 2018) e Sanchez et al. (2024): dados valiosos, mas sem o objetivo de medir a prevalência.
- Tomo-e Gozen (Beniyama et al. 2022): vídeo; população de rápidos minúsculos que escapava dos levantamentos anteriores.
- Devogèle et al. (2024): fotometria de rastros; 2024 BX1, 2,5888 ± 0,0002 s, "the fastest ever recorded".

### Instrumentos (p. 2)
- TTT: Observatório do Teide, 28° 18′ 04″ N, 16° 30′ 38″ W, 2.362 m de altitude. Dois telescópios de 2,0 m f/6 (TTT3/4) e dois de 0,80 m f/6,85 (TTT1/2), Ritchey-Chrétien, montagem altazimutal, focos Nasmyth.
- Levantamento desde o fim de 2023. Os de 0,80 m operam desde 2023 (códigos Y65, Y66); o primeiro de 2 m (TTT3, Y68) está em comissionamento desde o começo de 2025. O TTT4 não aparece na tabela deste artigo.
- Câmera FERVOR (Fast Embedded-sCMOS Robotic Visible Observatory for Rapid transients), sensores Sony IMX455 e IMX411. Versão grande (TTT1/2): campo 33,3′ × 25,0′, 0,14″/pixel. Média (TTT3): 10,2′ × 6,8′, 0,19″/pixel com binning 3 × 3. Corrente de escuro desprezível, praticamente sem tempo morto de leitura, exposição mínima de 1 s, ruído de leitura 1,8 e− (grande) e 4,7 e− (média).
- Filtro UV-IR Cut, transmissão plana de 400 a 700 nm, equivalente a g′ + r′.
- Alguns alvos com o TST (Y64), 1,0 m f/1,3, mesmo observatório, em comissionamento: campo 2,3° × 1,7°, 0,598″/pixel.

### Estratégia e análise (p. 2–3)
- Lista diária pelo JPL Horizons. Critério: sinal/ruído acima de 20 por pelo menos 30 min. H > 22: telescópios de 0,80 m, sessões de 2 h. H > 24 fora do alcance deles: 2 m, sessões de 40 min. Exposição: a máxima permitida pelo movimento do alvo e pela turbulência.
- Seleção automática diária; a programação final é feita pela equipe de operação.
- Fotometria em tempo real, com GPU; calibração por Pan-STARRS DR1; inspeção visual; só medidas com incerteza abaixo de 0,1 mag.
- Período: periodograma de Lomb-Scargle de quarta ordem, refinado por minimização da dispersão de fase; curva ajustada por série de Fourier de terceira ordem.
- Amplitude corrigida do borrão da exposição pelo fator sinc (eq. 5). Alongamento mínimo: a/b ≥ 10^(0,4A) (eq. 6).
- Diâmetro (km): D = 1336/√pV × 10^(−0,2H), com albedo pV = 0,15 (eq. 7).

### Resultados (p. 3–5)
- 249 observados, 161 com período confiável: 156 abaixo de 2,2 h e só 5 mais lentos.
- Comparação: 520 rápidos já listados em LCDB + SsODNet (U ≥ 2); aumento de 30% (156/520).
- 98 acima da curva de entulho fraco (C ~ 10 Pa); 22 além da curva "monolítica", segundo o texto.
- Curvas: densidade 3 g/cm³, ângulo de atrito 30°; solo tipo lunar C ~ 1 kPa; monolito fraturado C ∝ D^−0,5 (Housen & Holsapple 1999). São limites superiores: corpos reais podem romper em giros mais lentos (Zhang & Michel 2021).
- 2024 QS1: H = 22, ~140 m, 4,803 ± 0,034 min; o maior do grupo dos 22. Observado em 2/9/2024 com o TTT2 (0,80 m).
- 2025 WR7: H = 29,8, 5,44 ± 0,22 s; o mais rápido do levantamento. Noite de 27/11/2025, TTT3, exposição de 4,0 s, 0,0038 au da Terra, amplitude corrigida de 1,19 mag, a/b > 3,01. O artigo não dá o diâmetro.
- Pelo menos 35 dos 156 com sinais de cambaleio (tumbling), contra 12 entre 505 rápidos na LCDB.

### Tabela 1 (p. 5)
| H | Total | Confirmados (+ prováveis) | Prevalência | Catálogos |
|---|---|---|---|---|
| 22–24 | 66 | 32 (+8) | 60,6–80,3% | 51,7% |
| 24–26 | 132 | 84 (+18) | 77,3–89,4% | 86,0% |
| > 26 | 51 | 40 (+8) | 94,1–96,1% | 96,6% |

- Contas conferidas: 66 + 132 + 51 = 249; 32 + 84 + 40 = 156; 40/66, 102/132 e 48/51 dão os pisos. Prováveis: 34.
- Piso = confirmados + prováveis; teto = piso + desconhecidos. NÃO é margem de erro estatística.
- Por coluna de H, de 22 a 30: 34, 32, 78, 54, 37, 10, 1 e 3 objetos (figura da p. 6).

### Exemplos sem período confirmado (p. 5)
- 2025 DE (H = 23,9): compatível com ~150 min. 2025 HL5 (H = 23,7): ~12 min. 2023 LS (H = 29,9): amplitude ~0,45 mag, sem período único. 2025 DG2 (H = 24,9): ~0,16 mag, desconhecido.

### Discussão (p. 5–8)
- Períodos distribuídos de forma contínua, sem giro preferido. Interpretação: YORP, marés e impactos levam cada corpo a vagar entre estados de rotação.
- Albedos: complexo S ~40–70% dos NEAs pequenos; com pV ~ 0,05 os tamanhos seriam 1,7 vez maiores; com 0,3–0,4, menores.
- Coesões compatíveis: dezenas a poucas centenas de pascals.
- Lentos são raros entre os menores; a equipe vê nisso uma propriedade física, não só efeito de seleção.
- Cores: simulação com 3 asteroides e 5.000 sorteios, 5 s entre imagens, cores verdadeiras supostas (g−r) = 0,45, (r−i) = 0,18, (i−z) = 0,12. Observação em filtros não simultâneos, caso do LSST (Observatório Vera Rubin), pode distorcer a classificação. Com exposição comparável ao período, o erro diminui.

### Tabela A.1 e figura do apêndice (p. 9–14)
- 126 objetos de rotação simples (contagem da redação); os outros 35 com período são os candidatos a cambaleio, fora da tabela.
- Dos 126 (contagem da redação): 72 abaixo de 10 min, 16 abaixo de 1 min, 5 abaixo de 30 s; 83 observados com o TTT3 (2 m), 40 com os de 0,80 m, 3 com o TST. Noites de 9/7/2023 a 10/12/2025. Distâncias de 0,0038 a 0,1624 au.
- Os mais rápidos: 2025 WR7 (5,44 s), 2025 KS1 (8,012 ± 0,019 s), 2025 MP1 (13,370 ± 0,019 s), 2025 UF3 (26,772 ± 0,046 s), 2025 UK6 (28,245 ± 0,059 s), 2025 HC (30,729 ± 0,088 s).
- Os cinco lentos: 2025 PX2 (132,77 min), 2025 QP3 (133,14), 2016 QF84 (137,5), 2023 RF1 (148,71), 2020 UQ3 (197,8 ± 7,5).
- Mais alongado pela curva: 2011 YU74, a/b > 7,5 (amplitude 2,19 mag, poucos pontos; não destacar sem ressalva).
- 2025 OW: 1,6169 ± 0,0058 min (97 s), H = 23,5, 24/7/2025, TTT1.
- Dados serão disponibilizados pela LCDB (p. 8).

### Paper II, cambaleantes (preprint)
- Autores: Alarcon, D. J. Scheeres, Licandro, C. J. Benson e Serra-Ricart; Scheeres e Benson são da University of Colorado Boulder.
- 42 candidatos (os 35 do primeiro artigo e 7 novos): 32 confirmados, 10 reclassificados como rotação simples (p. 4). 14 têm os dois períodos bem resolvidos.
- Fração entre os rápidos: 16,0%, isto é, 25 de 156 (só os observados até 12/12/2025) (p. 7). 13,8% para H < 26 e 22,5% para H ≥ 26; diferença sem significância estatística (Fisher, p = 0,22).
- 2025 FB8: P1 = 71 s, ~7 m; o mais rápido e menor caracterizado com os dois períodos resolvidos. 23 dos 32 acima do limite sem coesão; nenhum acima do limite do solo lunar.
- Três caminhos propostos: ruptura catastrófica de um corpo maior, desagregação por YORP, dinâmica de rotação por YORP.

### Imagem do post: radar de Goldstone (página da NASA, PIA26587)
- Asteroide 2025 OW, 41 imagens de 28/7/2025, 11:28:06–11:40:40 UT, resolução de 3,75 m. Passou a ~640 mil km (1,6 vez a distância Terra-Lua). Descoberto em 4/7/2025 pelo Pan-STARRS2. Cerca de 60 m, irregular, uma volta a cada 1,5 a 3 min. A NASA diz que "may be a solid object".
- Está na Tabela A.1 (acima): a redação cruzou os dois. O artigo não comenta o radar.

## 3. Citações possíveis

1. "fast rotation is the norm for objects smaller than tens of metres" (p. 1)
2. "gravitational binding alone cannot provide sufficient stability at these spin rates" (p. 4)
3. "Perhaps one of the most striking aspects of the sample is what is not observed." (p. 7)
4. "small NEAs do not simply sample a scaled-down version of the spin distribution of kilometre-sized bodies" (p. 7)
5. "genuinely slow rotators are intrinsically rare in the metre to decametre regime" (p. 7; a frase começa por "This suggests that", que não pode sumir)
6. "There is no indication of a preferred spin rate at which objects accumulate." (p. 6)
7. "our adopted albedo of 0.15 should be regarded as a statistical compromise rather than a precise value for individual objects" (p. 6)
8. "individual NEAs wander through spin space under the combined action of YORP, tidal interactions, and impacts" (p. 6; abre com "In such a scenario")
9. "Colour-based taxonomies of small NEAs are therefore intrinsically entangled with their spin properties" (p. 8)
10. "fast and even excited rotation appear to be common outcomes rather than rare exceptions" (p. 8)

Não há falas dos autores ao Universe Today no post.

## 4. Ressalvas da própria fonte

- Tamanho depende do albedo suposto; vale para o conjunto, não para cada objeto (p. 6).
- H < 24: sessões de 40–120 min perdem os lentos; o valor real deve ficar perto do piso (p. 6).
- H > 26: escapam corpos quase esféricos (pouca variação) e giros borrados pela exposição; a correção tenderia a aumentar a fração (p. 6).
- Amostra limitada ao que é observável, perto do limite de detecção (p. 5–6). Alta refletividade favorece a descoberta dos pequenos (p. 6).
- Curvas de resistência são teóricas, para esferas e tensões médias (p. 4).
- a/b é limite inferior, supondo elipsoide visto pelo equador (p. 11).
- O experimento de cores é simulado e ilustrativo (p. 7).

## 5. Mapa de contexto

- Barreira de rotação: Pravec & Harris (2000). Grandes asteroides como montes de entulho é a leitura dominante.
- Rápidos pequenos: Whiteley et al. (2002), Hergenrother & Whiteley (2011), Statler et al. (2013), MANOS, Tomo-e Gozen, Devogèle et al. (2024).
- Novidade declarada: primeiro levantamento sistemático voltado a isso e a maior amostra homogênea de uma só campanha ("to our knowledge", p. 8). A tendência já era conhecida: os valores concordam com os catálogos (p. 5).
- Próximos passos: estudo dos cambaleantes (já em preprint); cores simultâneas ou espectros (p. 8).
- Defesa planetária: aparece no post do Universe Today, não no artigo. Tratar como contexto, sem alarme: nenhum risco de impacto é apontado.

## 6. Lacunas para o leitor leigo

- **Magnitude absoluta H.** CONTEXTO: brilho que o asteroide teria a 1 au do Sol e da Terra, em fase cheia. Quanto maior o H, menor o corpo. FONTE: com albedo 0,15, H 22, 24, 26 e 29,8 dão, pela eq. 7 (contas da redação), ~137, ~55, ~22 e ~3,8 m. O eixo da figura arredonda para 140 e 60.
- **Albedo.** CONTEXTO: fração de luz refletida. Um corpo escuro grande e um claro pequeno podem ter o mesmo brilho; daí a incerteza.
- **Curva de luz.** CONTEXTO: corpo irregular mostra área maior e menor ao girar; um corpo alongado costuma dar dois máximos e dois mínimos por volta.
- **Barreira de 2,2 h e "força centrífuga".** CONTEXTO: no referencial que gira com o asteroide, a pedra do equador sente um efeito centrífugo para fora; visto de fora, a gravidade não basta para curvar a trajetória dela, e a pedra sai pela tangente. Para esfera sem coesão, o período crítico é √(3π/Gρ): depende da densidade, não do tamanho. FONTE: ~2,2 h para densidades típicas.
- **Por que tamanho importa quando há coesão.** FONTE: na eq. 8, a coesão domina quando o raio cai. CONTEXTO: a tensão causada pelo giro cresce com o quadrado do diâmetro, para o mesmo período, enquanto a coesão é propriedade do material.
- **Monte de entulho.** CONTEXTO: agregado de fragmentos mantido por gravidade; Itokawa, Bennu e Ryugu são exemplos visitados.
- **Van der Waals.** CONTEXTO: atração fraca de curto alcance entre moléculas de superfícies próximas; em gravidade ínfima, rivaliza com o peso dos grãos. Não é "cola" química.
- **Pascal.** CONTEXTO: 1 Pa = 1 newton por metro quadrado; a pressão atmosférica ao nível do mar é ~101.325 Pa.
- **YORP.** CONTEXTO: luz solar absorvida e reemitida de modo desigual por um corpo irregular produz torque minúsculo, que acelera ou freia o giro ao longo do tempo.
- **Tumbling.** CONTEXTO: rotação fora do eixo principal; o corpo gira e cambaleia ao mesmo tempo, com dois períodos. Atrito interno tende a amortecer.
- **sCMOS e CCD.** FONTE: sCMOS sem tempo morto apreciável. CONTEXTO: CCD astronômico costuma levar segundos ou mais para descarregar a imagem.
- **2024 BX1.** CONTEXTO (Spurný et al. 2024, arXiv:2403.00634): entrou na atmosfera em 21/1/2024, 0h32 UT, a oeste de Berlim; meteoritos Ribbeck, aubritos; provavelmente menor que 0,5 m, por ser muito claro. Descoberto horas antes.
- **LSST.** CONTEXTO: levantamento do Observatório Vera C. Rubin, no Chile, em vários filtros, um de cada vez.

Conta da redação, a marcar como tal: supondo 3,8 m e 5,44 s, a borda equatorial do 2025 WR7 anda a ~2,2 m/s (~8 km/h) e pede aceleração centrípeta de ~2,5 m/s² (um quarto da gravidade terrestre), mais de um milhão de vezes a gravidade própria do corpo com densidade de 3 g/cm³.

## 7. Analogias e aberturas

Analogias:
1. Farinha: grãos finos grudam entre si, areia grossa escorre (o post usa farinha; variar).
2. Carrossel que acelera: quem não se segura sai em linha reta, pela tangente.
3. Foto de ventilador: exposição longa borra as pás, e o giro some.

Aberturas:
1. Contar cinco segundos: nesse tempo, um corpo do tamanho de um carro grande quase completa uma volta.
2. Noite de 27 de novembro de 2025, Teide, 2.362 m: a câmera faz exposições de 4 s de um ponto a 570 mil km (0,0038 au).
3. Uma pedra solta no equador de um asteroide que gira depressa demais: não cai, vai embora.

## 8. Inventário visual

Legendas originais integrais em figuras.json.
- fig01 = Figure 1, p. 3: "Distributions of observational parameters for the targets in our survey…" (seis histogramas).
- fig02 = Figure 2, p. 4: "Rotation period as a function of diameter for the objects in this work…" (a figura central).
- fig03 = Figure 3, p. 5: "Representative examples of light curves without confirmed rotation periods…"
- fig04 = Figure 4, p. 6: "Histogram showing how the objects in our survey distribute by rotational classification as a function of absolute magnitude H…"
- fig05 = Figure 5, p. 7: "Synthetic light curve models in the g, r, i, and z bands…"
- fig06 = Figure B.1, p. 12–14: "Phase-folded light curves of the confirmed principal axis rotators." (três páginas empilhadas, 45 + 45 + 36 quadros).
- fig07 = imagem do post: radar de Goldstone, 2025 OW (PIA26587).

## 10. Dúvidas de apuração e alertas para a redação

1. **Os 22 "monolíticos": o texto e a figura não batem.** O texto (p. 4 e 8) diz que 22 objetos passam da curva monolítica. Na figura da p. 4, nenhum triângulo azul passa dela; os que sobram estão acima da curva do solo lunar (~1 kPa). Refazendo a eq. 8 com os parâmetros do artigo, a redação achou 23 dos 126 objetos da tabela além do limite do solo lunar, 2024 QS1 entre eles. Tudo indica que os 22 são os que superam a curva do solo lunar. Redação segura: "22 giram depressa demais até para um material com a coesão do solo lunar e, segundo os autores, só são compatíveis com interiores compactos e resistentes". Não escrever que passam do limite da rocha monolítica.
2. **2024 QS1 "bem acima" da curva do solo lunar (p. 4).** Pela eq. 8 o limite para 137 m é ~5,2 min, contra 4,803 medidos: ele fica pouco além da curva. Evitar "bem acima"; a conclusão é sensível ao albedo.
3. **87 ou 91 abaixo de 10 minutos.** Resumo e p. 3–4: 87; conclusões (p. 8): 91. Usar 87 e registrar.
4. **"Dezenas de segundos" ou "poucos segundos".** P. 6 e 8 dizem que os períodos vão até dezenas de segundos; p. 3 diz poucos segundos, e a tabela tem 5,44 e 8,012 s.
5. **505 e 520 rápidos conhecidos.** Não é contradição: 505 é só LCDB; 520 é LCDB + SsODNet.
6. **35 cambaleantes foi revisto.** O Paper II confirma 25 dentro da amostra original e 32 com os novos. Não usar "35" sem dizer que eram candidatos. O "quase triplicou" vem dos 35.
7. **"Maioria" se refere aos observados.** 156/249 = 62,7% confirmados; com os 34 prováveis, 190/249 = 76,3% (contas da redação). 156/161 = 97% vale só para quem teve período medido e superestima a população.
8. **Tamanhos do post.** Ele usa 60–140, 25–60 e < 25 m; o artigo define as faixas por H, e a eq. 7 dá ~55–137, ~22–55 e < 22 m. Dizer "cerca de".
9. **O post atribui os 98 a van der Waals.** O artigo diz "at least regolith-level cohesion or fractured monolithic structure": a coesão pode vir de rocha fraturada.
10. **O telescópio não é só o de 2 m**, apesar do nome: ver a divisão por instrumento na seção 2.
11. **2025 WR7: exposição de 4 s para período de 5,44 s.** A amplitude de 1,19 mag inclui correção grande (fator ~3,1, conta da redação).
12. A versão publicada na revista não foi comparada com a do arXiv: o site da revista não abriu. O texto do 2024 BX1 (Devogèle et al.) foi conferido só pelo resumo.

## 9. Imagens acrescentadas

- fig07 (post do Universe Today; já gravada na leitura): radar de Goldstone, 2025 OW. Rende mais ao lado do trecho sobre o período de 97 segundos medido para o mesmo asteroide em Tenerife.
- fig08 (acervo): mosaico do asteroide Bennu, sonda OSIRIS-REx, 2/12/2018. Origem: https://science.nasa.gov/resource/bennu-mosaic/. Crédito NASA/Goddard/University of Arizona; política de imagens da NASA. Rende mais ao lado da explicação de monte de entulho e da barreira de 2,2 horas. Bennu não está no levantamento.
- fig09 (acervo): ilustração da Hayabusa2 no asteroide 1998 KY26, eso2515a, 18/9/2025. Origem: https://www.eso.org/public/images/eso2515a/. CC BY 4.0, com o crédito completo obrigatório. Rende mais ao lado do trecho sobre corpos de poucos metros a dezenas de metros que giram em minutos. É ilustração e o asteroide não é do levantamento. A legenda do ESO dá 11 m e uma volta a cada 5 min.
- Fora: fotos do TTT na página do IAC, porque o aviso legal do instituto reserva os direitos e só libera uso pessoal; foto de fragmento do meteorito Ribbeck, do 2024 BX1 (Andreas Möller, CC BY-SA 4.0, https://commons.wikimedia.org/wiki/File:Ribbeck_Meteorit.jpg), porque o servidor do Wikimedia recusou o download por excesso de requisições (429).
