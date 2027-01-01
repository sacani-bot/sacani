# Dossiê: ThousandWorlds, banco de testes para emular climas de exoplanetas

Fonte lida: arXiv:2606.18338v4 [cs.LG], de 21 de dezembro de 2026, 47 páginas (9 de texto principal, referências e apêndices até a 40, lista de verificação da NeurIPS da 41 à 47). "p." indica a página do PDF. Contas da redação estão marcadas como CONTA.

## 1. Fato central

Edward T. Stevenson e seis colegas de universidades do Reino Unido e dos Estados Unidos reuniram 1.689 simulações climáticas feitas com cinco modelos globais num banco aberto e padronizado, o ThousandWorlds, para treinar e comparar programas de aprendizado de máquina que imitam o clima 3D de planetas oceânicos com rotação travada; nos testes com dez métodos, os de processos gaussianos superaram o aprendizado profundo padrão, e os melhores erraram, em média, menos do que os próprios modelos climáticos divergem entre si.

Importa porque interpretar uma possível bioassinatura exige conhecer o clima do planeta, e cada simulação completa custa tipicamente de 10⁴ a 10⁶ horas de núcleo de processador.

**Natureza do trabalho:** conjunto de dados e avaliação comparativa (benchmark). Não há observação nova, planeta descoberto nem evidência de habitabilidade. Os "mundos" são simulações; o "gabarito" (ground truth) é a saída de um modelo climático, não um planeta medido.

**Estágio:** aceito na NeurIPS 2026, trilha Evaluations & Datasets (campo Comments do arXiv e rodapé da p. 1). O registro não traz Journal-ref nem DOI de anais. Versões: v1 em 16/6/2026, v2 em 3/9/2026, v3 em 25/9/2026, v4 em 21/12/2026. Licença CC BY 4.0.

## 2. Inventário de dados

### Autoria e recursos
- Edward T. Stevenson e Miles Cranmer (University of Cambridge), Mei Ting Mak (University of Oxford), Eric Wolf (University of Colorado Boulder), Denis E. Sergeev (University of Bristol), Tobi Hammond (Purdue University), N. J. (Nathan) Mayne (University of Exeter) (p. 1, 10). São afiliações, não formação.
- Dados: https://doi.org/10.57967/hf/8695, versão 2.0.0, CC BY 4.0, no Hugging Face. Código: https://github.com/astroautomata/ThousandWorlds, licença MIT (p. 10).
- Hamza Ali Shahjahan contribuiu com a implementação do PCA-GBT (p. 10).
- Financiamento e infraestrutura (p. 10): STFC, Isaac Newton Trust, programa AI2050 da Schmidt Sciences, Croucher Foundation, NASA, UKRI, Leverhulme Trust; sistema Monsoon3 (Met Office e NERC) e serviço Dawn AI, em Cambridge. Os autores declaram não ter conflito de interesses.

### Introdução (p. 1-2)
- Planetas rochosos em zona habitável são comuns na galáxia (Dressing e Charbonneau, 2015); o JWST "has just begun observing" as atmosferas dos candidatos mais próximos.
- Ambiguidade: O2 pode indicar vida ou apenas fotodissociação da água (Wordsworth e Pierrehumbert, 2014).
- Uma simulação de GCM custa tipicamente 10⁴–10⁶ horas de núcleo, mais tempo substancial de especialistas. O resumo diz "up to millions of core-hours".
- Consequência: estudos limitados a pequenos conjuntos de configurações escolhidas a dedo.
- Emulador quase instantâneo permitiria varreduras grandes de parâmetros, quantificação de incerteza e integração com a análise de observações.
- Barreira: as simulações existiam, mas dispersas, em formatos incompatíveis, grades verticais e variáveis diferentes.
- Climas do banco: de mundos "bola de neve", totalmente cobertos de gelo, a estufas úmidas e vaporosas (moist greenhouses).

### Trabalhos relacionados (p. 2-3)
- Benchmarks gerais: PDEBench, The Well, RealPDEBench, CFDBench, FlowBench.
- Clima da Terra: WeatherBench (2020) e WeatherBench2 (2024), ClimSim, ClimART, ClimateBench (2022), ClimateSet (36 modelos CMIP6), ClimateSuite (33.000 anos de simulação em dez modelos).
- Cosmologia: CAMELS (2023), milhares de simulações.
- Exoplanetas: o único trabalho anterior de emulação 3D de exoclima, segundo os autores, é Plaschzug et al. (2025), com 60 simulações de Júpiteres quentes de um só GCM. Roth et al. (2024): 345 simulações de Júpiteres quentes.
- Alegação de novidade: "the first large ML-ready dataset for emulating potentially habitable exoplanet climates" (p. 3). Atribuir aos autores.

### O banco (p. 3-5)
- Alvo: mundos oceânicos com rotação travada (tidally locked waterworlds). Razões: a maioria dos planetas detectáveis em zona habitável orbita perto de estrelas mais fracas que o Sol, onde a maré sincroniza rotação e órbita; muitos devem ser cobertos de oceano, e o oceano global evita escolhas arbitrárias sobre continentes.
- Domínio central, Tabela 1 (p. 3):
  - raio: 0,7 a 1,75 raio da Terra
  - gravidade na superfície: 6,0 a 17,0 m s⁻²
  - período de rotação: 1 a 200 dias
  - pressão na superfície: 0,5 a 5,0 bar
  - CO2: 0 a 100% do volume
  - CH4: 0 a 5% do volume
  - fluxo estelar incidente: 500 a 1500 W m⁻²
  - temperatura da estrela: 2500 a 5800 K
- Composição, Tabela 2 (p. 4), núcleo + domínio estendido:
  - UM: 252 + 33 (total 285, Figura 2)
  - ExoCAM: 94 + 15 (109)
  - ExoCAM-pre-2022: 109 + 50 (159)
  - LFRic: 14 + 5 (19)
  - ExoPlaSim: 439 + 678 (1.117)
  - total: 1.689; 346 simulações-alvo (252 + 94) podem ser usadas em teste; 1.343 só em treino (48 de modelos-alvo fora do núcleo e 1.295 auxiliares).
- CONTA: o ExoPlaSim responde por cerca de 66% do banco (1.117/1.689).
- Modelos-alvo: UM e ExoCAM, de alta fidelidade. Auxiliares, só para treino: ExoPlaSim (menor fidelidade), LFRic e ExoCAM-pre-2022.
- 424 simulações feitas sob medida para preencher lacunas; as demais vêm sobretudo da literatura, que costuma variar poucos parâmetros em torno de planetas favoritos "such as" TRAPPIST-1e e Proxima Centauri b (exemplos).
- Saídas: 53 campos em grade de 32 × 64 (latitude × longitude). Variáveis 3D em 10 níveis de pressão: temperatura, umidade específica, vento leste-oeste, vento norte-sul, fração de nuvens. Variáveis 2D: temperatura da superfície, radiação de onda longa emitida (OLR), radiação de onda curta absorvida (ASR). Cerca de 10⁵ dimensões de saída (p. 3). CONTA: 32 × 64 × 53 = 108.544 valores.
- O alvo é a média temporal depois que a atmosfera chega a estado estatisticamente estacionário.
- Desafios: lacunas estruturadas; divergência entre GCMs com os mesmos parâmetros; variação dentro do mesmo GCM por configurações diferentes (convecção, tamanho de partículas de nuvem, janela de média, condições iniciais).
- Os campos foram simetrizados em relação ao equador (p. 5).

### Estrutura dos testes (p. 5-6, Tabela 3)
- Single-complete: só UM, 48 campos, sem lacunas; treino 203, teste 74.
- Multi-complete: 5 GCMs, 48 campos, sem lacunas; treino 1443, teste 121; planetas compartilhados 62.
- Multi-partial (banco completo): 5 GCMs, 53 campos, com lacunas; treino 1527, teste 128; planetas compartilhados 64 simulações.
- Planetas simulados por mais de um GCM nunca ficam divididos entre treino e teste.
- Protocolo padrão: erro quadrático médio (RMSE) ponderado por área, para ordenar métodos.
- Protocolo de planetas compartilhados: erro do emulador dividido pela diferença entre UM e ExoCAM no mesmo planeta. Abaixo de 1, o emulador erra menos do que os modelos divergem.

### Dez métodos (p. 6-7, 23-25)
- Simples: Train-mean (média do treino), kNN (vizinhos mais próximos; k = 3 no banco completo).
- Árvores: PCA-GBT.
- Aprendizado profundo: Coord-MLP, Coord-DeepONet, PCA-MLP, ConvDec, SFNO.
- Processos gaussianos: PPCA-ICM e GPLFR (Gaussian process latent factor regression; Stevenson et al., 2026, arXiv:2606.06576). Os dois dão previsões com incerteza.
- Observação de independência: o método vencedor foi proposto por parte dos autores deste artigo (Stevenson, Wolf, Mak, Mayne e Cranmer assinam o artigo do GPLFR; referência na p. 15).

### Resultados, protocolo padrão (p. 7-8, Tabelas 4 e 13)
- Média geométrica do RMSE no banco completo, relativa ao Train-mean (1,00): GPLFR 0,462; PPCA-ICM 0,492; PCA-MLP 0,546; ConvDec 0,547; PCA-GBT 0,550; SFNO 0,551; Coord-DeepONet 0,560; kNN 0,685; Coord-MLP 0,754.
- Multi-complete: GPLFR 0,458; PPCA-ICM 0,513. Single-complete: GPLFR 0,518; PPCA-ICM 0,538; SFNO 0,560.
- GPLFR no banco completo, média ± desvio entre cinco sementes de treino (p. 31):
  - temperatura da superfície 9,89 ± 0,07 K
  - temperatura do ar 8,26 ± 0,09 K
  - umidade 0,432 ± 0,004 dex
  - fração de nuvens 0,0778 ± 0,0003
  - vento L-O 9,50 ± 0,06 m s⁻¹
  - vento N-S 4,12 ± 0,01 m s⁻¹
  - ASR 22,8 ± 0,2 W m⁻²
  - OLR 16,1 ± 0,1 W m⁻²
- Comparação na temperatura da superfície: Train-mean 24,52 K; kNN 18,79 K; PCA-MLP e SFNO 12,24 K; PPCA-ICM 10,06 K.
- GPLFR tem o menor RMSE em sete de oito variáveis nos dois subconjuntos Multi- (o vento N-S fica com o ConvDec, 4,08 e 4,00 m s⁻¹) e em três de oito no Single-complete.
- Trocar a rede do PCA-MLP por regressão linear ridge aumenta o erro em 25% em média (p. 8, 28-29).
- Incerteza dominante: a composição do conjunto de teste. Reamostragem (1.000 sorteios): GPLFR à frente do PPCA-ICM em 99,5%; PPCA-ICM à frente do ConvDec em 100%; do ConvDec ao Coord-DeepONet a ordem se inverte em 22–42% (p. 32, Tabela 16). Temperatura da superfície do GPLFR, semente 0: 9,83 K, intervalo de 95% +1,59/−1,50 (p. 31, Tabela 15).

### Resultados, planetas compartilhados (p. 8-9, Tabelas 5 e 14)
- RMSE relativo do GPLFR no banco completo:
  - temperatura da superfície 0,739; temperatura do ar 0,664; umidade 0,670; nuvens 0,562
  - vento L-O 0,765; vento N-S 0,749; ASR 0,594; OLR 0,640; média geométrica 0,669
- Médias geométricas dos outros: PPCA-ICM 0,776; ConvDec 0,814; SFNO 0,816; PCA-MLP 0,819; PCA-GBT 0,836; Coord-DeepONet 0,854; kNN 0,988; Coord-MLP 1,097; Train-mean 1,360.
- Na temperatura da superfície, ficam acima de 1: Train-mean 1,680; Coord-MLP 1,380; kNN 1,283; PCA-MLP 1,057; PCA-GBT 1,039; ConvDec 1,007; Coord-DeepONet 1,005. Abaixo de 1, só SFNO 0,975; PPCA-ICM 0,927; GPLFR 0,739.
- Nuvens: até o Train-mean fica abaixo de 1 (0,867), sinal de que, nesses planetas, a fração de nuvens depende mais do GCM escolhido que do planeta.
- Pontuação de energia relativa: GPLFR 0,534, 20% menor que o RMSE relativo; PPCA-ICM 0,610 (p. 35).
- Mesmo assim, o erro de 9,9 K na temperatura da superfície "is large enough to affect habitability assessments", e muitas previsões individuais saem da faixa de divergência (p. 9).

### Apêndices
- A.1 (p. 19): desenho de cobertura ponderada com sequência de Sobol; combinações implausíveis (raio pequeno e gravidade alta) fazem o GCM travar. Alguns pontos foram descartados por efeito estufa descontrolado ou colapso atmosférico de CO2. ExoPlaSim restrito a pressão parcial de CO2 ≤ 0,1 bar e CH4 = 0.
- A.2 (p. 20-21):
  - ExoCAM: derivado do CESM 1.2.1 (NCAR); resolução 4° × 5°; 40 ou 51 camadas.
  - UM: Met Office; 2,5° de longitude × 2° de latitude; 38 camadas; topo a 39,25 km; pelo menos 20 anos terrestres de simulação, média dos últimos 10; flutuação abaixo de 1%.
  - LFRic: sucessor do UM, para computação em exaescala; malha C24 (24 × 24 × 6 colunas).
  - ExoPlaSim: complexidade intermediária; grade T42 nas rodadas novas; sujeito a oscilações de Gibbs.
- A.3 (p. 21): níveis de pressão relativos, topo em 10 mbar.
- A.4 (p. 22): 826 das 1.117 simulações do ExoPlaSim não têm o nível do topo; 5,8% dos pares simulação-campo estão ausentes; 21 simulações do ExoCAM (Hammond et al., 2025) não trazem nuvens, ASR nem OLR.
- A.6 (p. 22): dos 128 testes, 86 são simulações sob medida e 42 da literatura. Os da literatura são mais fáceis: GPLFR 0,32 contra 0,53 nas sob medida.
- B.4 (p. 27): treino em uma GPU NVIDIA H100; GPLFR 1,2 min; PPCA-ICM 1,3; PCA-MLP 0,2; SFNO 2,4; PCA-GBT 2,7 min em 32 núcleos de CPU. Não inclui a busca de hiperparâmetros. O artigo não informa o tempo de cada previsão nem um fator de aceleração sobre o GCM.
- C.1 (p. 27-28): tirar os dados auxiliares melhora SFNO (erro −13,2%), Coord-DeepONet (−12,8%), Coord-MLP (−11,7%) e ConvDec (−10,7%); o GPLFR quase não muda (+0,1%). Tirar as 48 simulações fora do núcleo piora o GPLFR em 7,7%.
- D.1 (p. 29): ventos seguem moldes de circulação, e planetas próximos em parâmetros compartilham regime; por isso o kNN vai bem neles.
- F.3 (p. 32-33): a correlação espacial da ASR é muito alta em todos os métodos, pela geometria fixa da iluminação.
- F.5 (p. 33-35): GPLFR é mais bem calibrado que PPCA-ICM, que é excessivamente confiante.
- F.7 (p. 35): medianas do GPLFR de 0,54 (ASR) a 0,68 (vento N-S), segundo o texto; dois casos de temperatura da superfície acima de 2 (2,1 e 5,0). Piores casos gerais: simulações 28 e 1581 (1,55 e 1,51), ambas do ExoCAM, que tem menos dados de treino que o UM.
- Lista da NeurIPS: "No humans, animals, or planets were harmed in the making of this dataset" (p. 44); efeitos negativos: "we could not identify any – exoplanets are too far away" (p. 45).

### Inconsistências internas (registradas, não resolvidas)
- Medianas da Figura 3: o texto diz 0,54 para ASR, a menor; no gráfico, a mediana da ASR parece próxima de 0,60 e a da OLR, de 0,57 (leitura aproximada). Evitar citar o 0,54.
- Médias geométricas diferem na terceira casa entre tabelas: Coord-MLP 0,754 (Tabela 4) e 0,752 (Tabela 13); 1,097 (Tabela 5) e 1,094 (Tabela 14).
- "Approximately 1,700" no resumo; 1.689 na tabela.
- Simulações 28 e 1581: "the two worst" nas legendas; "two of the worst" no texto da p. 36.
- CONTA: 1.527 + 128 = 1.655, 34 a menos que 1.689; a diferença corresponde às auxiliares excluídas por repetirem planetas do teste (regra da Tabela 3).

## 3. Citações possíveis

1. "We may be the first generation able to answer whether life exists beyond Earth." (p. 1)
2. "the same molecule may signal life on one planet and abiotic chemistry on another" (p. 1)
3. "But these signatures are ambiguous – does an O2 detection mean life, or just photodissociation of water?" (p. 1; a referência entre colchetes foi omitida)
4. "An emulator that produces near-instant climate predictions would remove this bottleneck" (p. 2)
5. "the raw simulations exist, produced by different groups running different GCMs for different scientific questions, but they are scattered across studies in incompatible formats" (p. 2)
6. "rather than varying forcings on a single planet, the planet itself varies" (p. 3)
7. "these emulators already reach accuracies within the spread of frontier GCMs on these planets" (p. 8)
8. "significant headroom remains" (p. 9)
9. "our best method's surface temperature RMSE (9.9 K) is large enough to affect habitability assessments" (p. 9)
10. "an invitation to the ML community to contribute their ideas and techniques to accelerating a field that aims to answer one of humanity's oldest questions" (p. 9)
11. "No humans, animals, or planets were harmed in the making of this dataset." (p. 44)

São frases do artigo, assinado por sete autores: atribuir à equipe, não a uma pessoa.

## 4. Ressalvas e limitações declaradas

- Só planetas oceânicos com rotação travada; ficam fora planetas secos, órbitas excêntricas e rotação não sincronizada (p. 30).
- Os auxiliares são sobretudo ExoPlaSim (1.117 de 1.295), de complexidade intermediária (p. 30).
- Os modelos têm parentesco: UM com LFRic, ExoCAM com sua versão anterior. A divergência entre UM e ExoCAM é só uma estimativa da incerteza verdadeira (p. 30).
- Parte dessa divergência vem de escolhas de quem configurou os modelos (p. 5).
- Testes pequenos, até 128 simulações: comparações finas pedem cautela (p. 30).
- Muitos casos individuais ficam fora da faixa de divergência (p. 9, 35).
- Utilidade "likely already" para tarefas em que a precisão importa mais que consistência física ou interpretabilidade, como escolher alvos ou mapear tendências (p. 9).
- Ressalva de leitura: errar menos que a divergência entre modelos não significa acertar o clima real; se os modelos errarem juntos, o emulador erra com eles.

## 5. Mapa de contexto

- FONTE: emulação do clima da Terra avançou com bancos compartilhados (WeatherBench, ClimateBench, ClimSim). O ThousandWorlds leva a lógica a planetas que variam.
- FONTE: TRAPPIST-1 Habitable Atmosphere Intercomparison (THAI; Fauchez et al., 2020; Sergeev et al., 2022) comparou GCMs no mesmo planeta.
- FONTE: Yang et al. (2013), realimentação de nuvens em planetas travados amplia a zona habitável; Kopparapu et al. (2016, 2017), borda interna da zona habitável; Wolf (2017), sistema TRAPPIST-1; Boutle et al. (2017), Proxima b com o UM.
- FONTE: nuvens também são citadas como a maior fonte de incerteza nas projeções da Terra (Sherwood et al., 2020; nota da p. 9).
- Implicações: varreduras de parâmetros, incerteza quantificada, ligação com análise de espectros, escolha de alvos.
- Próximos passos: outras classes de planetas; melhor transferência entre simuladores; métodos novos de aprendizado profundo; mais dados nos casos difíceis.

## 6. Lacunas para o leitor leigo

- **Modelo climático global (GCM).** FONTE: código que simula a dinâmica 3D da atmosfera com nuvens e radiação. CONTEXTO: divide o planeta em células e resolve, passo a passo, equações de movimento, energia e umidade; é parente dos modelos de previsão do tempo.
- **Emulador.** FONTE: produz previsões quase instantâneas. CONTEXTO: programa estatístico que aprende a relação entre entradas e saídas de um simulador caro; não resolve a física, reproduz seus resultados.
- **Hora de núcleo.** CONTEXTO: um núcleo de processador trabalhando por uma hora. CONTA: 1 milhão de horas de núcleo equivale a cerca de 114 anos de um único núcleo, ou a cerca de 42 dias em mil núcleos.
- **Rotação travada.** FONTE: um hemisfério sempre voltado para a estrela, como a Lua em relação à Terra. CONTEXTO: o planeta gira, mas uma volta em si leva o mesmo tempo que uma órbita.
- **Zona habitável.** CONTEXTO: faixa de distâncias em que um planeta com atmosfera adequada pode ter água líquida na superfície. Estar nela não significa ser habitado nem habitável.
- **Bioassinatura.** FONTE: impressão digital molecular da vida, vista como linhas de absorção. CONTEXTO: só vale como indício depois de descartadas as origens não biológicas.
- **RMSE.** CONTEXTO: raiz da média dos quadrados das diferenças entre previsto e esperado; dá peso maior aos erros grandes e sai na unidade da grandeza.
- **Processo gaussiano.** CONTEXTO: método estatístico que supõe que entradas parecidas dão saídas parecidas e fornece previsão com margem de incerteza; costuma funcionar bem com poucos dados.
- **Aprendizado profundo.** CONTEXTO: redes neurais de várias camadas, em geral ávidas por dados; aqui o treino tem no máximo 1.527 exemplos.
- **Vizinhos mais próximos (kNN).** FONTE: faz a média dos exemplos de treino mais parecidos.
- **Incerteza epistêmica.** CONTEXTO: a que vem da falta de conhecimento, não do acaso; aqui, estimada pela divergência entre modelos.
- **Dex.** CONTEXTO: diferença em potências de dez. CONTA: 0,432 dex equivale a um fator de cerca de 2,7.
- **Kelvin.** CONTEXTO: diferença de 9,9 K é igual a 9,9 °C.

## 7. Analogias e cenas de abertura

Analogias:
1. O emulador como um cozinheiro que provou mil pratos e estima o sabor de uma receita nova pelos ingredientes, sem cozinhá-la; quando a receita foge do que provou, erra mais.
2. Dois institutos de meteorologia que dão previsões diferentes para a mesma cidade: o emulador que imita um deles erra menos do que um difere do outro, mas isso não garante que vai chover.
3. Coleção de mapas desenhados por cinco cartógrafos, em escalas e papéis distintos, redesenhados na mesma folha quadriculada.

Cenas:
1. Um planeta coberto de oceano em que o sol nunca se põe de um lado e nunca nasce do outro. Ele só existe num computador.
2. Um telescópio registra oxigênio na luz filtrada por uma atmosfera distante; a pergunta seguinte é sobre o clima de lá.
3. Um supercomputador que gasta até um milhão de horas de núcleo para produzir o clima de um único planeta, enquanto a lista de planetas possíveis cresce.

## 8. Inventário visual

O artigo tem sete figuras numeradas, todas extraídas. A Tabela 4 (p. 7) traz ao lado da legenda um pequeno gráfico de barras sem numeração, com as médias geométricas; é parte da tabela e não entra como figura. Os planetas da Figura 1 são ilustrativos.

- **Figure 1**, p. 3 (fig01.png): Figure 1: Dataset overview. Output fields are defined on a 32 × 64 latitude–longitude grid. There are 53 fields in total and ∼10⁵ output dimensions.
- **Figure 2**, p. 22 (fig02.png): Figure 2: Observation patterns in the full dataset (Multi-partial). Each row is a distinct observation pattern occurring within one GCM, and the right-hand column counts the simulations sharing it. Columns are the 53 fields: three single-level variables, then five 3D variables on the common 10-level pressure grid ordered surface to top. Unobserved fields come in three kinds (Section 3.3): uppermost pressure levels (blue), lowermost pressure levels (orange), and entire variables (purple). Missingness is blockwise: a simulation either provides a field on the full spatial grid or not at all, and patterns are shared across simulator and study blocks rather than varying per example. The 48-field complete-observation subsets (Section 3.5) drop the top level of each 3D variable and exclude the simulations still missing any remaining field.
- **Figure 3**, p. 36 (fig03.png): Figure 3: Per-example relative RMSE distribution for GPLFR on Multi-partial, grouped by variable. Each point is one example ((planet, GCM) combination). The dashed line at 1 marks the GCM-disagreement threshold. Boxes show the interquartile range; whiskers extend to 1.5× IQR. Scores are from training seed 0.
- **Figure 4**, p. 37 (fig04.png): Figure 4: Spatial maps of temperature with superimposed wind vectors at relative isobar σ3 ≈ 0.72 (this would be around the mid-troposphere on Earth) for four test examples. Simulations 28 and 1581 are the two worst predicted by our strongest baseline (GPLFR), while simulations 16 and 1629 give more typical predictions.
- **Figure 5**, p. 38 (fig05.png): Figure 5: Absorbed shortwave radiation (ASR) maps for four test examples. Simulations 28 and 1581 are the two worst predicted by our strongest baseline (GPLFR), while simulations 16 and 1629 give more typical predictions.
- **Figure 6**, p. 39 (fig06.png): Figure 6: Dayside and nightside vertical profiles of area-weighted mean temperature and specific humidity for four test examples. Simulations 28 and 1581 are the two worst predicted by our strongest baseline (GPLFR), while simulations 16 and 1629 give more typical predictions.
- **Figure 7**, p. 40 (fig07.png): Figure 7: Predicted (y-axis) versus true (x-axis) values for six climate diagnostics across the Multi-partial test set. Each point is one test example; the line marks perfect prediction. Points are coloured by the source GCM. Mean surface T: area-weighted global-mean surface temperature. Day–night ∆T: area-weighted mean dayside minus nightside surface temperature. Water vapour path: total mass of water vapour in an atmospheric column, integrated over pressure levels and area-weighted over the globe. Near-surface dayside cloud: cloud fraction at the lowest pressure level, averaged over dayside grid cells. Peak jet speed: maximum of the longitudinally averaged E–W wind over latitudes and pressure levels. Ice fraction: fraction of surface area with Tsurf < 273 K.
