# Dossiê — o que o telescópio indiano proposto de 13,7 metros poderia ver em atmosferas de exoplanetas

Fonte: Dash, Dubey e Majumdar (2026), arXiv:2612.37523v1, 22 de dezembro de 2026, 33 páginas, 16 figuras. Submetido à PASP em 22/12/2026; **preprint sem revisão por pares**. Páginas citadas: as do PDF.

## 1. Fato central

Três pesquisadores de instituições da França, da Alemanha e da Índia calcularam, com um simulador otimista e de código aberto (nlotsim), quais dos 6.451 exoplanetas confirmados teriam a atmosfera detectável por um espectrógrafo infravermelho hipotético no NLOT, telescópio de 13,7 m **proposto** para Hanle, na Índia: no melhor caso, 131 em um único trânsito e 268 em uma única observação de 4 h do lado diurno. Simulações mais realistas de três planetas recuperaram os sinais injetados, mas dois deles exigiram mais noites do que a previsão otimista.

**Natureza do trabalho:** previsão teórica e simulação. Nenhum planeta foi observado; nenhuma molécula foi descoberta. O telescópio não existe, sua construção não está aprovada (p. 21: "if and when the construction of the telescope is approved") e o espectrógrafo não tem projeto.

## 2. Inventário de dados

### Resumo (p. 1)
- NLOT: 13,7 m, Hanle, Índia; "would be the largest optical-infrared telescope in the Eastern Hemisphere" (afirmação dos autores: atribuir).
- Espectrógrafo échelle no infravermelho próximo: R = 60.000, 5% de eficiência (throughput).
- 6451 planetas confirmados; 5308 observáveis com massa de ar abaixo de 2; 3600 com ao menos um trânsito observável; 1847 com janela do lado diurno por ano.
- Com ruído só de fótons e 1000 linhas resolvidas na banda K: 131 com SNR > 5 em um trânsito; 268 em uma observação de 4 h do lado diurno; domínio de jupiterianos quentes e ultraquentes.
- Todos os eventos de um ano: limites superiores de 519 (trânsito) e 502 (emissão), com 117 subnetunos em transmissão.
- WASP-76 b: um trânsito parcial, H2O e CO. WASP-77 A b: dois trânsitos, H2O. HAT-P-11 b: quatro trânsitos, CH4 e NH3.

### 1. Introdução (p. 1-2)
- Planetas próximos da estrela mudam de velocidade radial em vários a dezenas de km/s numa noite; linhas da Terra e da estrela quase não se movem.
- Técnica: espectroscopia de alta resolução com correlação cruzada (HRCCS; R ≳ 25.000). Citam Snellen et al. 2010 em primeiro lugar.
- Primeiras detecções com CRIRES, no VLT de 8,2 m (p. 2).
- Futuros: ELT (ANDES e METIS), GMT (G-CLEF), TMT (MODHIS).
- Lacuna geográfica no Hemisfério Oriental, sobretudo no infravermelho próximo.
- A Índia é parceira do TMT; a maioria das instalações ópticas e infravermelhas do país é da classe de 1-4 m (Anupama et al. 2022).
- NLOT concebido como telescópio da classe de 10 m (Anupama et al. 2022; Puravankara et al. 2025); conceito ampliado depois para 13,7 m. Espelho primário segmentado (Padikal et al. 2024). Outro instrumento estudado: MO-IFS, 0,3-1 µm, R ∼ 2700 (Singh et al. 2026).
- Cobertura simultânea proposta: 0,3-2,5 µm; o CRIRES+ observa uma banda por vez.
- Os autores não propõem projeto de instrumento; é a primeira avaliação quantitativa do tipo para o NLOT, segundo eles.
- Os três alvos são observáveis por mais de 3 h em mais de 100 noites por ano.

### 2.1 Amostra e classes (p. 4)
- NASA Exoplanet Archive, tabela PSCompPars (versão de 26/10/2026, p. 32).
- Classes por raio: rochosos 0,5-1 R⊕; superterras 1-1,75; subnetunos 1,75-3,5; subjovianos 3,5-6,0; jupiterianos ≥ 6; jupiterianos ultraquentes, com temperatura de equilíbrio ≥ 2000 K.

### 2.2 Simulador nlotsim (p. 4-9)
- Ano calculado: a partir de **1º de janeiro de 2027**; amostragem a cada 10 min. Código e versão interativa públicos: github.com/dashspandan/nlotsim e nlotsim.streamlit.app.
- Hanle: 32,78° N, 78,97° E. Altura mínima 30° (massa de ar 2). Limite de declinação −27,2° (Fig. 1, p. 3).
- Noite astronômica: Sol abaixo de −18°. A Lua não entra no cálculo (p. 5).
- Hanle tem 30 janelas de observação a mais por ano que Mauna Kea na declinação do campo do Kepler (p. 4, legenda).
- Trânsito: cobrir ao menos 50% dele, mais 30 min fora. Emissão: blocos de ≥ 2 h; fases 0,3-0,45 e 0,55-0,70; velocidade calculada em bloco de 4 h (p. 5-6).
- Emissão exige variação de velocidade > 3 × c/R, isto é, 15 km/s (p. 6-7).
- Área coletora 121 m²; eficiência 0,05 (GIANO: cerca de 0,01-0,03; próxima da do SPIRou em H e K); exposição máxima 500 s; leitura 60 s; 140000 e− de capacidade; banda K em 2,159 µm (p. 6-7).
- Peso molecular médio suposto: 18 (vapor d'água) para rochosos e superterras; 2,3 (H2-He) para subnetunos e maiores (p. 7).
- 1000 linhas para todos os planetas, valor ad hoc (p. 6).
- Anual = valor de um evento × √N; "strict upper limit" (p. 9).

### 2.3-2.5 Simulações realistas (p. 9-13)
- Atmosferas: petitCODE (temperatura), VULCAN (química), petitRADTRANS (espectros).
- Noites sintéticas: Ratri. Configuração copiada do GIANO: bandas Y, J, H, K (0,95-2,45 µm), 50 ordens, 2048 pixels; R = 60.000 em vez de 50.000; ruído de leitura 5 e−; corrente de escuro 0,05 e−/s. Eficiência de pico cerca de 1,4 vez menor que a do cálculo otimista.
- Céu: ESO SkyCalc, calibrado para Paranal. Vapor d'água 2,5-3,5 mm; a média de Hanle é 1,5-2,2 mm (Anupama et al. 2022): noites simuladas um pouco piores que as reais.
- Análise: Upamana, com decomposição em valores singulares (SVD); k = 4 (WASP-76 b) e k = 5 (os outros); 14 das 50 ordens descartadas, restam 36.
- Recuperação: MultiNest, 1000 pontos vivos, tolerância 0,1; sem nuvens.
- "Detecção" aqui: o resto da grade é desfavorecido a mais de 4-5σ (p. 12). Os mapas não medem a significância da molécula, e sim a da solução orbital.

### 3.1 Censo (p. 13-14; Tabela 3, p. 27)

| Classe | Catálogo | Visíveis | Janela trâns. | Trâns. SNR>5 | Trâns. ano | Janela emis. | Emis. SNR>5 | Emis. ano |
|---|---|---|---|---|---|---|---|---|
| Jup. ultraquentes | 93 | 64 | 46 | 13 | 34 | 49 | 45 | 49 |
| Jupiterianos | 2113 | 1429 | 551 | 97 | 304 | 475 | 222 | 394 |
| Subjovianos | 515 | 426 | 253 | 14 | 58 | 105 | 0 | 20 |
| Subnetunos | 2277 | 2030 | 1548 | 7 | 117 | 447 | 1 | 23 |
| Superterras | 1215 | 1140 | 1013 | 0 | 3 | 634 | 0 | 16 |
| Rochosos | 231 | 212 | 189 | 0 | 3 | 137 | 0 | 0 |
| Sem classe | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Todos** | **6451** | **5308** | **3600** | **131** | **519** | **1847** | **268** | **502** |

- Somas conferidas na redação: todas fecham.
- Trânsito: 276 planetas em até três eventos; 549 em até dez, dos quais 400 têm tantos trânsitos em um ano. Fração agendável: 97% (um), 92% (três), 87% (cinco), 73% (dez).
- Emissão: 421 em até dez eventos, 415 com eventos suficientes no ano.
- 72% das noites de Hanle são utilizáveis (Anupama et al. 2022).

### 3.2 WASP-76 b, Júpiter ultraquente (p. 14-16)
- 11/12/2027, 13:10 a 18:40 UTC; 5,5 h; fases −0,007 a 0,119; 55 exposições de 300 s, 22 no trânsito; massa de ar 1,35→1,15→1,9.
- H2O e CO detectados; H2O mais forte. OH não detectado.
- log da razão de mistura em massa: H2O −3,680 (+0,171/−0,152); CO −2,463 (+0,216/−0,199); OH −6,053 (+0,520/−2,010), limite superior.
- C/O recuperado 0,913 (+0,021/−0,027); injetado 0,825.
- Teq recuperada 2358 (+148/−168) K; injetada 2160 K. Perfil com inversão térmica.
- H2O recuperada abaixo da injetada por > 2σ. KP: 200,25 (+1,29/−1,32) contra 198,56 km/s; vsys: −1,532 (+0,186/−0,188) contra −1,110 km/s.

### 3.3 WASP-77 A b, Júpiter quente (p. 16)
- 15/12/2028, 13:10-18:30 UTC, e 09/12/2029, 13:20-18:40 UTC; 5,33 h cada; 53 exposições cada, 21 e 20 no trânsito.
- H2O −3,340 (+1,204/−0,636); CO −3,652 (+1,333/−2,757), limite superior: C/O não pode ser estimada com precisão.
- Teq 2206 (+360/−362) K contra 1715 K. KP 189,59 (+3,98/−4,51) contra 186,75 km/s.

### 3.4 HAT-P-11 b, Netuno morno (p. 16-18)
- 14/10/2027 (13:40-18:20 UTC), 30/09/2028 (14:00-18:30), 25/09/2028 (14:20-18:40) e 12/09/2029 (14:20-18:40): 4,67, 4,5, 4,33 e 4,33 h; 46, 45, 43 e 43 exposições, com 23, 22, 22 e 23 no trânsito.
- Cada noite: detecção fraca, com estruturas espúrias. As quatro somadas: detecção forte; CH4 e NH3 detectados.
- NH3 −3,001 (+0,947/−0,945); CH4 −2,174 (+0,946/−0,990), ambos mais de 1σ acima do injetado e muito correlacionados. H2O −7,093 (+2,057/−1,877) e H2S −6,769 (+2,166/−2,087): limites superiores.
- Teq 1251 (+233/−184) K contra 850 K: cerca de 400 K mais quente (p. 24).

### 4.1 Otimista contra realista (p. 18-21; Tabela 2, p. 20)

| Alvo / modelo | Noites | SNR previsto | Δχ² por noite | Δχ² total | σ (teto) | √Δχ² por trânsito |
|---|---|---|---|---|---|---|
| WASP-76 b, completo | 1 | 19,7 | 812,9 | 812,9 | 28,4 | 28,5 |
| H2O / CO / OH | | | | 621,5 / 176,0 / 13,7 | 24,8 / 13,1 / 3,3 | |
| WASP-77 A b, completo | 2 | 6,2 | 24,8; 24,9 | 47,3 | 6,6 | 4,9 |
| H2O / CO | | | | 43,3 / 7,9 | 6,3 / 2,3 | |
| HAT-P-11 b, completo | 4 | 7,0 | 48,5; −13,7; 57,5; −4,5 | 83,2 | 8,9 | 4,6 |
| NH3 / CH4 | | | | 56,8 / 21,0 | 7,2 / 4,2 | |

- A previsão otimista era de **uma** noite para cada um dos três.
- Em HAT-P-11 b, duas das quatro noites ficam abaixo do valor "sem sinal" só pelo acaso do ruído: sinal vale Δχ² ≈ 23 por noite; o ruído espalha ≈ 30.
- A limpeza dos dados remove 27 a 43% do sinal injetado desse planeta.
- A literatura da área costuma aceitar sinal-ruído > 4 como detecção; os autores adotaram 5 no censo.
- OH (3,3σ) e CO em WASP-77 A b (2,3σ) **não** são detecções, dizem os autores.

### Agradecimentos (p. 25)
- Apoio: Université Paris Cité (Dash); Departamento de Energia Atômica da Índia, projeto NISER RNI 4011 (Majumdar). Ideia nascida em programa do ICTS sobre exoplanetas.
- Os autores declaram uso do modelo de linguagem Claude Opus 5 para buscar literatura, auxiliar no código, nas tabelas e nos scripts de figuras e revisar trechos do texto; dizem ter verificado todos os resultados.
- Papéis: Dash construiu o nlotsim, fez as análises e escreveu a primeira versão; Dubey gerou os modelos de química e temperatura e rodou as recuperações livres.

## 3. Citações possíveis

1. "filling a geographical gap in high-resolution cross-correlation spectroscopy (HRCCS) of exoplanet atmospheres" (p. 1)
2. "no quantitative assessment of exoplanet atmospheric detectability has yet been made for NLOT" (p. 2)
3. "the community has historically had limited access to data from large-aperture telescopes" (p. 2)
4. "the best-possible SNRplanet over a year is a strict upper limit" (p. 9)
5. "WASP-76 b is the easiest to observe even across a single observing block in transmission" (p. 14)
6. "Having two nights of data thus allows us to combine these datasets to attempt a tighter detection" (p. 16)
7. "The realistic analysis is less generous." (p. 19)
8. "the two analyses agree on the ordering of the three targets but not on the observational effort each requires" (p. 21)
9. "A prediction that sits only marginally above SNRplanet = 5 should therefore be read as indicating that several transits will be required in practice, rather than one" (p. 21)
10. "this manuscript stands strictly as an exploratory analysis" (p. 21)
11. "Values at this level should therefore not be interpreted as detections." (p. 21)
12. "long surveys can extend this limit to smaller and cooler sub-Neptunes and rocky exoplanets as well" (p. 24)

São frases do artigo, assinadas pelos três autores; não atribuir a um deles.

## 4. Ressalvas declaradas pela fonte (p. 20-23)

- Instrumento suposto a partir de espectrógrafos de telescópios de 3,5 m; R = 60.000 não vem de simulação instrumental. Falta estudar feixe, fibras, óptica adaptativa e detectores.
- Limpeza perfeita da atmosfera terrestre e ruído só de fótons no cálculo otimista; Lua ignorada; posições sem correção de precessão.
- 1000 linhas para todos é improvável nos planetas pequenos; muitos rochosos e superterras podem nem ter atmosfera. Os 117 subnetunos são limite superior.
- Emissão calculada com temperatura de equilíbrio e um só comprimento de onda: ordem de grandeza.
- Planetas sem inclinação conhecida (1259) tratados como i = 90°; 17 dos 268 e 28 dos 502 estão nesse grupo.
- Os σ da Tabela 2 são tetos. SNR previsto e Δχ² não são intercambiáveis.
- As recuperações preferem atmosferas mais quentes que as injetadas nos três casos: possível viés do método (p. 24-25).
- Recuperações sem nuvens (p. 12).

## 5. Mapa de contexto

- FONTE: HRCCS desde Snellen et al. 2010 (Nature 465, 1049) e Brogi et al. 2012 (Nature 486, 502); método de verossimilhança de Brogi & Line 2019; revisão de Snellen 2025; HAT-P-11 b real estudado por Basilicata et al. 2024; deslocamentos de velocidade já vistos em dados reais de WASP-18 b (Brogi et al. 2023), que as simulações sugerem poder vir, em parte, do próprio processamento.
- FONTE, próximos passos: projeto do espectrógrafo, precessão, estudo dos desvios de velocidade e testes das premissas de recuperação.
- FONTE, implicações: experiência própria da comunidade indiana, apoio à participação no TMT, complemento aos telescópios extremamente grandes.
- CONTEXTO (alta confiança): ELT, 39 m, em construção no Cerro Armazones, Chile; TMT, projeto de 30 m; GMT, cerca de 25 m. O Gran Telescopio Canarias, 10,4 m, fica em La Palma, no Hemisfério Ocidental, assim como Havaí e Chile. O SALT, da classe de 10 m, fica na África do Sul, no Hemisfério Oriental.
- CONTEXTO (alta confiança): Hanle, no Ladakh, Himalaia, a cerca de 4.500 m, já abriga o Himalayan Chandra Telescope, de 2 m.
- CONTEXTO (alta confiança): Snellen et al. 2010 detectaram CO em HD 209458 b com o CRIRES.
- Custo, cronograma e situação de financiamento do NLOT: não estão na fonte; não confirmado.

## 6. Lacunas para o leitor leigo

- **Trânsito e transmissão.** CONTEXTO: o planeta passa diante da estrela e parte da luz atravessa sua atmosfera; cada molécula absorve cores próprias.
- **Emissão do lado diurno.** CONTEXTO: o planeta quente brilha no infravermelho. Mede-se essa luz somada à da estrela perto da fase "cheia", sem trânsito.
- **Alta resolução e efeito Doppler.** FONTE: R = 60.000 separa velocidades de cerca de 5 km/s. CONTEXTO: o planeta se move e suas linhas deslizam no espectro, enquanto as da Terra ficam paradas.
- **Correlação cruzada.** CONTEXTO: compara-se o espectro com um modelo de milhares de linhas; cada uma é invisível no ruído, mas a soma aparece.
- **Relação sinal-ruído.** CONTEXTO: quanto o sinal supera a flutuação aleatória; cresce com a raiz quadrada do número de observações. Quatro noites dobram o valor, não quadruplicam.
- **Massa de ar.** CONTEXTO: quantidade de atmosfera terrestre atravessada; 1 no zênite, cerca de 2 a 30° de altura.
- **Injeção e recuperação.** FONTE: os autores colocam um planeta conhecido em dados sintéticos e verificam se a análise o devolve. É teste do método, não observação.
- **Escala de altura.** CONTEXTO: espessura característica da atmosfera; maior em gás quente e leve. Por isso Júpiteres quentes são mais fáceis.
- **Razão C/O.** CONTEXTO: proporção entre carbono e oxigênio, pista de onde e como o planeta se formou.
- **Jupiteriano, subjoviano, subnetuno, superterra.** FONTE: faixas de raio da seção 2.1. Superterra indica tamanho, não habitabilidade.

## 7. Analogias e aberturas

Analogias:
1. Reconhecer uma melodia num estádio barulhento: nenhuma nota se ouve, mas mil notas na ordem certa denunciam a música (correlação cruzada).
2. Carro que passa diante de outdoors parados: o que se move é o planeta; o que fica parado é a atmosfera da Terra.
3. Previsão de viagem sem trânsito nem chuva: o nlotsim dá o tempo mínimo; a simulação realista põe o congestionamento.

Aberturas:
1. Mapa-múndi dos espectrógrafos: Havaí, Estados Unidos, Canárias, Espanha, Chile, e um vazio até o Himalaia.
2. 11 de dezembro de 2027, 13h10 UTC: uma noite que só existe no computador, com WASP-76 b já diante de sua estrela (deixar claro que é simulação).
3. O calendário do cálculo começa em 1º de janeiro de 2027, um dia depois da publicação da notícia, para um telescópio que ainda não existe.

## 8. Inventário visual

- **Figure 1** (p. 3; `fig01`): Figure 1. (Top) Location of the most commonly used spectrographs for HRCCS analysis. The list is based on Table 1 in I. A. Snellen (2025) (all references therein), except for the IGRINS-1 instrument which has since been shifted from its original location in 2024. (Bottom) The visibility window in declination of exoplanet targets from the location of NLOT for the list of confirmed exoplanets. We choose an airmass upper limit of 2.0 corresponding to a minimum altitude of 30° above the horizon at Hanle. Please see Figure 11 to see the same plot with for each planet class defined in Section 2.1.
- **Figure 2** (p. 4; `fig02`): Figure 2. The comparison of visibilities for all confirmed exoplanets throughout the year from Hanle with the visibilities computed at Mauna Kea and Cerro Paranal - the locations of most HRCCS spectrographs in the Northern and Southern hemispheres respectively. We choose to plot only those targets that are visible continuously above the 30° horizon for at least 3 hours. Both Hanle and Mauna Kea capture the densely populated Kepler field as seen in the bottom panel in Figure 1, with Hanle having 30 more observing windows per year in that declination range. The spread in number of nights for the same declination for each location represents a seasonal effect (with the number of hours before and after astronomical twilight being higher in the winter), which is modulated by the right ascension (RA) of exoplanetary systems.
- **Figure 3** (p. 5; `fig03`): Figure 3. Number of observing opportunities per year from Hanle for observing exoplanets in (Left) transmission and (Right) emission. For transiting exoplanets, a contiguous observing block at night needs to cover at least 50% of the transit of the planet with an additional 30 minute out-of-transit baseline. For exoplanets that can be observed in emission, we consider a coverage between orbital phases of 0.3-0.45 and 0.55-0.70, which are between the two quadrature points but without considering the duration of an occultation. The threshold for exoplanets in emission needs to happen in ≥2 hour observing blocks with the maximum velocity separation found from a 4 hour observing block. Both methods of observation showcase a larger number of observing opportunities for short-period exoplanets, as expected.
- **Figure 4** (p. 7; `fig04`): Figure 4. SNR⋆ versus best-case |∆vpl| for the host stars of all confirmed exoplanets using observability criteria for (left) transmission and (right) emission blocks. The best systems fulfilling the requirements of high photon counts as well as a high-velocity difference for the planet during an observation are systems with hot Jovians.
- **Figure 5** (p. 8; `fig05`): Figure 5. Best possible SNRplanet values versus |∆vpl| for exoplanets observed in transmission (left panels) and emission (right panel) for (top) single observing blocks and (bottom) by scaling the SNRplanet by the square root of the number of transmission or emission opportunities available across a year of observation starting 1 January 2027.
- **Figure 6** (p. 12; `fig06`): Figure 6. The variation of airmass in the synthetic nights considered in this study:(Top) one night for WASP-76 b covering a partial transit with exposures taken after egress, (Middle) two nights of full transits for WASP-77 A b with out-of-transit exposures before and after ingress and egress respectively, and (Bottom) four nights for HAT-P-11 b with two of them covering full transits with exposures taken before and after ingress and two nights covering partial transits with exposures taken either before ingress or after egress.
- **Figure 7** (p. 15; `fig07`): Figure 7. Retrieved vrest − KP maps from cross-correlation with the injected template spectrum for the case of WASP-76 b. All represents the cross-correlation directly with the spectrum injected in the synthetic night of observation and showcases very tight contours for both retrieved parameters, while the molecule-wise maps represent cross-correlation with spectral templates constructed by assuming the presence of just that species alone (along-side H2 and He). Both H2O and CO being highly abundant contribute the most to the detectability of this exoplanet, while OH is not detectable (but still has an upper limit for abundance estimation from Figure 14).
- **Figure 8** (p. 17; `fig08`): Figure 8. Retrieved vrest − KP maps from cross-correlation with the injected template spectrum for the case of WASP-77A b. All represents the cross-correlation directly with the spectrum injected in the two synthetic nights of observation. While the injected signal is detectable for both synthetic nights (top row), the shape of the contours differs for each night. Combining both nights provides a much tighter detection (bottom row left panel). The combined H2O detection (bottom row right panel) is also tight and very similar to the combined total detection, showcasing that almost all the signal is coming from cross-correlation with H2O lines.
- **Figure 9** (p. 19; `fig09`): Figure 9. Retrieved vrest − KP maps from cross-correlation with the injected template spectrum for the case of HAT-P-11 b. All represents the cross-correlation directly with the spectrum injected in the four synthetic nights of observation. While the injected signal is only marginally constrained for all synthetic nights (top row), the shape of the contours varies per night. Combining all four nights provides a much tighter constraint on the retrieved parameters (bottom row left-most panel). The combined CH4 and NH3 maps (bottom row middle and right-most panels) also showcase detections for each molecular template separately, but each with much looser contours compared to the case with all molecules included.
- **Figure 10** (p. 28; `fig10`): Figure 10. Cumulative number of confirmed exoplanets reaching SNRplanet = 5 as a function of the number of co-added events, for transmission (left) and emission (right). Solid lines give the number reaching the threshold within a given number of events, separated by planet class with the total for all classes in black. The dashed black line additionally requires that this many events are available within a year from Hanle, after applying a 72% usable-night fraction reported in G. Anupama et al. (2022). Dotted vertical lines mark 3, 5 and 10 events.
- **Figure 11** (p. 28; `fig11`): Figure 11. The visibility window in declination of exoplanet targets from the location of NLOT for the list of confirmed exoplanets, now grouped (and coloured) by the exoplanet classes as defined in Section 2.1.
- **Figure 12** (p. 29; `fig12`): Figure 12. The signal contrast between the exoplanet and its host star in (left) transmission and (right) emission. For transmission, we have assumed that rocky exoplanets and super-Earths have water rich atmospheres, while more massive exoplanets have H2-He dominated atmospheres. The flux ratio in emission comes from assuming blackbodies at the effective and equilibrium temperatures for the star and exoplanet respectively, with these values and their radii obtained from the downloaded archive data. Hot and ultra-hot Jovians always have the best signal contrasts whereas rocky exoplanets and super-Earths have the worst. The contrast also increases with decreasing orbital period which means that the ultra-hot rocky and super-Earth population also have better contrasts in emission due to their high equilibrium temperatures. We note that for flux ratios in emission we have simply calculated the contrast at a particular wavelength of 2.159 µm, but a more robust scaling will need an integration of the black body spectrum over the wavelength before division.
- **Figure 13** (p. 29; `fig13`): Figure 13. A 3-parameter retrieval corner plot for WASP-76 b showcasing a retrieved value of log(S) very close to zero, indicating a preferred scale factor of ∼1 as expected from reprocessing our model templates before cross-correlation with detrended datasets.
- **Figure 14** (p. 30; `fig14`): Figure 14. A free-retrieval corner plot and the retrieved median P-T profile with 1-σ contours for the case of one partial simulated transit with WASP-76 b.
- **Figure 15** (p. 30; `fig15`): Figure 15. A free-retrieval corner plot and the retrieved median P-T profile with 1-σ contours for the case of two simulated transits with WASP-77A b.
- **Figure 16** (p. 30; `fig16`): Figure 16. A free-retrieval corner plot and the retrieved median P-T profile with 1-σ contours for the case of four simulated transits with HAT-P-11 b.

Tabelas (não extraídas): 1 (p. 11), 2 (p. 20) e 3 (p. 27).

## 9. Dúvidas de apuração e alertas

- **Tempo verbal:** sempre condicional. O NLOT é proposta; as datas de observação são simuladas.
- **131, 268, 519 e 502** são tetos otimistas, não previsão do que será medido. As contagens de trânsito e emissão não devem ser somadas: um planeta pode estar nas duas.
- **Resumo contra corpo:** o resumo diz que as abundâncias são "tightly constrain[ed]" nos três planetas; o corpo chama as de HAT-P-11 b de "broad but well constrained" (p. 18), com margem de quase uma ordem de grandeza para cada lado, e a de água em WASP-77 A b também é larga.
- **HAT-P-11 b em emissão:** o texto (p. 14) diz que seria "barely detectable" em um ano; na figura da p. 8 o ponto está em torno de 3 (leitura de gráfico), abaixo do limiar 5. Evitar a afirmação.
- **Região sondada em WASP-76 b:** 0,06 a 0,003 bar no texto (p. 15); 3,4×10⁻⁴ a 5,9×10⁻² bar na figura da p. 30. Não citar sem ressalva.
- **Teste de três parâmetros:** o apêndice E (p. 26) diz que o sinal volta "exactly" aos parâmetros injetados; a p. 14 e a própria figura mostram deslocamento.
- **Fases de emissão:** "0.45-0.7" na p. 6 contra 0,55-0,70 na p. 5; a segunda é coerente com a exclusão de 0,45-0,55.
- **C/O injetado:** 0,825 (p. 15) e 0,82 (p. 24); a nota 14 registra 1,2 no artigo de origem do modelo.
- **Planetas sem inclinação:** "1259 or 1636 in total" (p. 23), sem explicação da diferença.
- **Soma das classes visíveis** na conclusão (p. 23) omite os 7 sem classe.
- **Licença:** do arXiv, não exclusiva. Reprodução das 16 figuras para fins jornalísticos, com crédito; caso para as pendências do editor.
