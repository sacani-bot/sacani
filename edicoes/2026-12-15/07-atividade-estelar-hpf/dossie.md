# Dossiê — Até onde vai a precisão dos indicadores de atividade estelar medidos com o HPF

Fonte primária: Arendtsz, R., Terrien, R. C., Rogers, C. J., Mahadevan, S., Ninan, J. P., Robertson, P., Cochran, W. D., Diddams, S. A., Halverson, S., Roy, A., Schwab, C. & Stefansson, G. (2026). "Exploring the precision limits of activity tracer measurements in spectra from the Habitable Zone Planet Finder". Preprint no arXiv, arXiv:2612.17626v1 [astro-ph.IM] (classificação cruzada em astro-ph.SR), enviado em 10 de dezembro de 2026. Campo Comments do arXiv: "27 pages, 19 figures, Submitted to AAS journals". Ainda não aceito; sem revisão por pares. DOI do arXiv: 10.48550/arXiv.2612.17626 (a página do arXiv indica "pending registration" para o DOI). Licença da versão do arXiv: licença não exclusiva de distribuição do arXiv 1.0 (não é Creative Commons). O PDF lido tem 28 páginas; cabeçalho "Draft version December 14, 2026", "Typeset using LATEX twocolumn style in AASTeX631".

Pauta: post do Astrobiology.com de 15 de dezembro de 2026 (autor do post: Keith Cowing), que reproduz o resumo do arXiv, com as etiquetas astronomy, biosignature, exoplanet, GJ 1093, GJ 699, Habitable Zone, Habitable-zone Planet Finder, imaging, Ross 128, Spectroscopy, Teegarden's Star. O post não acrescenta informação além do resumo.

Não há comunicado de imprensa nem entrevista: toda fala citada sai do texto do artigo e deve ser atribuída "aos autores, no artigo".

---

## 1. Fato central em uma frase

Uma equipe de doze pesquisadores liderada por Roan Arendtsz e Ryan C. Terrien, do Carleton College (EUA), mostrou num preprint enviado ao arXiv em 10 de dezembro de 2026 que as medidas da intensidade de linhas espectrais usadas para vigiar a atividade magnética de anãs vermelhas, feitas com o espectrógrafo infravermelho Habitable-zone Planet Finder (HPF) no telescópio Hobby-Eberly, no Texas, carregam derivas instrumentais de 1% a 2%, em parte ligadas ao detector e não eliminadas pela calibração usual com lâmpadas; propuseram uma correção simples por razão entre espectros da própria estrela, que aproxima a dispersão do limite do ruído de fótons e permitiu medir a rotação lenta de quatro estrelas vizinhas (GJ 699, a estrela de Barnard; a estrela de Teegarden; Ross 128, pela primeira vez por espectroscopia; e GJ 1093, desfazendo uma ambiguidade da literatura) — o que importa porque separar a atividade da estrela do sinal de um planeta é o principal obstáculo para achar mundos rochosos na zona habitável de anãs M.

---

## 2. Inventário de dados (na ordem das seções do artigo)

### Resumo (p. 1)
- Contexto: espectrógrafos de velocidade radial "estabilizados" e de alta resolução; mudanças descontroladas da transmissão do sistema (throughput) dependente do comprimento de onda podem introduzir variações sistemáticas nas medidas de intensidade de linhas usadas como indicadores de atividade estelar (p. 1).
- Achado: variação sistemática "at the 1-2% level" em medidas de largura equivalente (EW) de espectros no infravermelho próximo obtidos com o HPF (p. 1).
- Interpretação dos autores: a variação é instrumental, tem "clear detector-dominated component at some times" e não é totalmente corrigida pela correção de flat típica (p. 1).
- Método: correção baseada em razão espectral, usando os próprios dados da estrela como referência (p. 1).
- Resultado de precisão: 18 linhas de absorção fortes com baixa contaminação telúrica; dispersão de curto prazo (< 1 hora) reduzida de até 3,2× o nível de ruído de fótons para no máximo 1,5×, e a maioria das linhas para 1,1–1,2× (p. 1). Observação: no corpo do artigo, a referência é a "incerteza estimada pelo pipeline", que inclui ruído de fótons e de detector (p. 3); o resumo chama esse nível de "photon noise level".
- Resultado astrofísico: períodos de rotação das estrelas de rotação lenta GJ 699, estrela de Teegarden, Ross 128 e GJ 1093 (p. 1).
- Ross 128: "first obtained with spectroscopic data"; GJ 1093: ajuda a resolver uma degenerescência de período na literatura (p. 1).

### 1. Introdução (p. 1–2)
- Espectrógrafos Doppler echelle já detectam e caracterizam exoplanetas no nível abaixo de 1 m/s, o que corresponde a precisão Doppler fracionária de algumas partes por bilhão: 1 m s⁻¹/c ∼ 3 × 10⁻⁹ (p. 1).
- Atingir essa precisão exige tratamento cuidadoso de sistemáticas instrumentais (Cretignier et al. 2021) (p. 1).
- Para descartar atividade magnética e rotação como origem de sinais, usam-se índices de atividade (Lovis et al. 2011; Giguere et al. 2016; Wise et al. 2018; Ning et al. 2019), larguras equivalentes (Thompson et al. 2017; Schöfer et al. 2019), forma da função de correlação cruzada (Lafarga et al. 2021) e outros parâmetros espectrais (Zechmeister et al. 2018), medidos nos mesmos espectros de velocidade radial (p. 1–2).
- Medidas de linhas individuais são ordens de grandeza menos precisas que a velocidade radial baseada em centenas de linhas: partes por cem ou por mil, contra partes por bilhão (p. 2).
- A transmissão dependente do comprimento de onda de um echelle é normalmente medida e corrigida com uma fonte de calibração de banda larga (Zechmeister et al. 2014; Bechter et al. 2019); parte essencial é remover a função de blaze, que domina a forma de cada ordem; algoritmos de normalização do contínuo (Cretignier et al. 2020) suprimem a estrutura restante (p. 2).
- Em estrelas de baixa massa, a densidade de linhas esconde o contínuo (Allard & Hauschildt 1995); a normalização do contínuo fica ruidosa e subjetiva; ainda assim, mudanças de intensidade de linha podem ser recuperadas com precisão razoável se as variações de transmissão do espectrógrafo forem corrigidas (p. 2).
- Os autores isolam e corrigem mudanças de baixo nível (∼1% ou menos) da transmissão do espectrógrafo (p. 2).

### 2.1. O Habitable-zone Planet Finder (p. 2)
- HPF (Mahadevan et al. 2012, 2014): espectrógrafo Doppler no infravermelho próximo, alimentado por fibra, estabilizado (Stefànsson et al. 2016), em operação no telescópio Hobby-Eberly (HET; Ramsey et al. 1998; Hill et al. 2021) desde 2018 (p. 2).
- Poder de resolução R ≈ 55.000; faixa de 810 a 1280 nm; otimizado para observações Doppler de anãs M intermediárias a tardias (p. 2).
- Registra três canais simultâneos: ciência e céu (fibras do plano focal do telescópio) e um canal de calibração para calibração simultânea de comprimento de onda (fibra vinda de uma bancada de calibração) (p. 2).
- "Vanguarda" dos espectrógrafos Doppler de alta precisão no infravermelho; banco de testes para entender e melhorar limites sistemáticos (Ninan et al. 2019; Terrien et al. 2021; Kanodia et al. 2021) e plataforma de descobertas (Stefànsson et al. 2020; Tran et al. 2021; Lubin et al. 2021; Kanodia et al. 2022) (p. 2).
- Facility Calibration Unit (FCU), no plano focal do HET, imita o feixe do telescópio com luz de várias fontes (p. 2).
- Duas fontes de luz branca de quartzo-tungstênio-halogênio: uma lâmpada dentro da FCU ("FCU flats") e uma fonte acoplada a fibra, de marca "Alpha Bright", instalada na bancada de calibração do HPF ("Alpha Bright flats"). Ambas dão espectro relativamente plano e de banda larga; a Alpha Bright chega mais fraca ao espectrógrafo por perdas antes da injeção na fibra de ciência (p. 2).
- Espectros FCU do canal de ciência: cadência aproximadamente diária. Alpha Bright: não obtidos rotineiramente para o canal de ciência por terem fluxo mais baixo e exigirem exposições longas (p. 2).
- Agradecimentos/Facility: "10 m HET (HPF)" (p. 21).

### 2.2. Conjunto de dados e processamento (p. 3–4)
- 7 anãs M, observadas com tempo do HPF Engineering Program e do programa HPF Guaranteed Time Observation (GTO) (p. 3).
- Tabela 1 (p. 3) — estrela; Teff (K); tipo espectral; Prot (d); observações; exposições; S/N mediana; referências:
  - GJ 411: 3719 K; M2; 56,15 ± 0,27 d; 95 observações; 2687 exposições; S/N 437; refs. Hurt et al. 2022, Keenan & McNeil 1989, Díaz et al. 2019.
  - GJ 699: 3195 K; M3,5–4; 145 ± 15 d; 153; 1456; 474; refs. González Hernández et al. 2024, Toledo-Padrón et al. 2019.
  - GJ 725 A: 3433 K; M3; 103,1 ± 6,1 d; 27; 328; 417; refs. Díaz et al. 2019, Donati et al. 2023.
  - GJ 1093: 3146 K; M5; 110 (+16/−13) d; 87; 177; 164; refs. Davison et al. 2015, Fuhrmeister et al. 2023, Kaminski et al. 2025.
  - Ross 128: 3192 K; M4; "112.83, 163 ± 3" d; 64; 229; 401; refs. Mann et al. 2015, Shan et al. 2024, Díez Alonso et al. 2019.
  - AD Leonis: 3414 K; M3; 2,2399 ± 0,0006 d; 51; 451; 418; refs. Houdebine et al. 2016, Morin et al. 2008.
  - Estrela de Teegarden: 3034 K; M6; 99,6 ± 1,4 d; 63; 130; 241; refs. Dreizler et al. 2024, Terrien et al. 2022.
  - Nota da tabela: S/N medida por pixel no índice de ordem 18, de cerca de 10635 a 10770 Å.
  - Somas calculadas pela redação (não estão no artigo): 540 observações (noites) e 5458 exposições no total.
- Exposições com S/N < 100 foram rejeitadas (S/N por pixel na ordem de índice 18, ordem física 57, ∼10635–10770 Å); seguem apenas observações com pelo menos duas exposições (p. 3).
- Vantagens das séries: linhas de base longas e consistentes, alta S/N, mistura de alvos ativos e inativos, alguns com período de rotação bem conhecido (p. 3).
- Pacote HxRGproc (Ninan et al. 2018): correções de não linearidade e de flutuação de bias antes de criar a imagem de fluxo a partir dos dados "up-the-ramp" do detector (p. 3).
- Extração ótima (Horne 1986; Marsh 1989; Piskunov & Valenti 2002) ou extração ótima relativa ao flat (Zechmeister et al. 2014). Espectros anteriores a ∼junho de 2022 usam extração ótima; posteriores, extração relativa ao flat (p. 3).
- O pipeline fornece espectros unidimensionais com variância por pixel (ruído de fótons e de detector), para cada uma das 28 ordens echelle do HPF (p. 3).
- Pacote hpfspec (Jones et al. 2024): de-blazing (divisão por um espectro de luz branca), subtração do céu, correção baricêntrica via barycorrpy (Kanodia & Wright 2018) e normalização pela mediana do fluxo de cada ordem (p. 3).
- Extração ótima: correção padrão de flat e blaze dividindo por um espectro médio da lâmpada Alpha Bright de setembro de 2018; também foram testados flats FCU de quartzo do mesmo dia da observação (p. 3).
- Extração relativa ao flat: um espectro FCU de quartzo de 2022 serviu de flat relativo; a distribuição espectral de energia da fonte FCU, multiplicada nos espectros por compatibilidade, foi removida pelos autores (p. 3).
- Opção padrão para o de-blazing: espectro universal de luz branca Alpha Bright de 2018 (p. 4).
- Correções telúricas deixam resíduos de 1% ou mais (Ulmer-Moll et al. 2019); por isso os autores não corrigiram telúricas e usaram linhas com contaminação mínima (< 2,5% de profundidade) (p. 4).
- Referências citadas para correção telúrica confiável: Smette et al. 2015; Artigau et al. 2014; Bedell et al. 2019; Cook et al. 2022 (p. 4).

### 2.3. Largura equivalente (p. 4)
- Equação 1: EW = Σ (1 − Fλ/Fc) dλ, entre λ1 e λ2; Fλ é o fluxo estelar; Fc, o fluxo do (pseudo)contínuo (p. 4).
- Janela universal de 1 Å centrada em cada linha; resultados semelhantes com janelas maiores e menores (p. 4).
- Pseudocontínuo definido como 1 nos espectros normalizados (p. 4).
- Os autores tratam apenas da precisão (repetibilidade) da EW, não de valores absolutos (p. 4).
- Incerteza: Monte Carlo com 10.000 iterações injetando ruído proporcional à variância do pipeline; mediana como valor; percentis 84 e 16 como limites de 1σ (p. 4).

### 2.4. Seleção de linhas (p. 4–5)
- Modelo telúrico do TAPAS (Bertaux et al. 2014) (p. 4).
- 18 das linhas mais fortes nas ordens menos contaminadas (Figura 2), compiladas do VALD (Ryabchikova et al. 2015) (p. 4).
- Tabela 2 (p. 7) — íon, comprimento de onda (Å, no vácuo), fator g de Landé:
  - Ti I 8428,82 (1,00); Fe I 8470,73 (2,49); Fe I 8516,41 (1,83); Fe I 8677,13 (1,50); Ti I 8677,76 (1,19); Ti I 8685,37 (0,99); Fe I 8691,01 (1,66); Ti I 8694,72 (0,50); Fe I 8807,04 (1,02); Mg I 8809,18 (1,00); Fe I 8826,64 (1,49); Fe I 8840,86 (1,50); Ca I 10346,65 (1,00); Ti I 10399,65 (1,13); Ti I 10498,99 (1,05); Ti I 10664,54 (0,87); Ti I 10735,80 (1,09); K I 12435,67 (1,33).
  - Composição: 8 de Ti I, 7 de Fe I, 1 de Mg I, 1 de Ca I, 1 de K I.
  - Fator g do K I 12435,67 tirado de Reiners et al. 2022.
  - Linhas usadas por estrela (contagem da redação a partir da tabela): GJ 699, 13; GJ 411, 10; GJ 725 A, 18 (todas); AD Leo, 8; Teegarden, 8; GJ 1093, 13; Ross 128, 12.
- Contaminação telúrica avaliada linha a linha e estrela a estrela: faixa de 3σ das EW observadas comparada com a variação da EW do modelo telúrico deslocado para o referencial da estrela (velocidades baricêntrica e estelar em cada época) (p. 4–5).
- Critério: só seguem as linhas cuja faixa observada (3σ) é mais de 10 vezes a variação induzida pelas telúricas (Figura 3). Isso equivale a profundidade telúrica máxima de 2,5%; a maioria das linhas não tem linha telúrica associada mais forte que 1% (p. 5).
- Também removidas linhas com contaminação visível ou potência em um ano nos periodogramas da EW. Chamadas de "telluric-free" por simplicidade, mas ainda com alguma contaminação de base (p. 5).
- A linha K I 12435,67 Å tem variação telúrica de alguns por cento (Figura 3) e já se mostrou eficaz para traçar rotação, com manifestação na EW em nível semelhante (Terrien et al. 2022) (p. 5).

### 2.5. Correção por razão (p. 5–7)
- A precisão da EW é limitada em parte pela qualidade do pseudocontínuo; mudanças de transmissão dependentes do comprimento de onda deslocam o pseudocontínuo aparente e injetam ruído (p. 5).
- Separação entre componente de "alta frequência" (as linhas espectrais) e de "baixa frequência" (variação sistemática), supondo que esta seja dominada pela transmissão instrumental (p. 5).
- Equações 2 e 3: A(λ) = Ah(λ)·Al(λ); B(λ) = Bh(λ)·Bl(λ) (referência A, alvo B) (p. 6).
- Nota de rodapé 4: a separação não é estrita — imperfeições do detector podem aparecer na escala de pixel ("alta frequência") e a distribuição espectral de energia da estrela é um observável astrofísico de "baixa frequência" (p. 6).
- Reamostragem com conservação de fluxo pelo SpectRes (Carnall 2017) numa grade comum de cada ordem; razão A/B; pixels além de 3 desvios-padrão substituídos por 1; suavização com gaussian_filter1d do scipy.ndimage, sigma de 50 pixels ("several times wider than a typical atomic absorption line") (p. 6).
- Equações 4–6: fs(A/B) ≈ fs(Ah/Bh)·fs(Al/Bl) ≈ Al/Bl (p. 6).
- Equações 7–10: Bcor = B·fs(A/B) ≈ B·Al/Bl = Bh·Al (p. 7).
- Referência de cada estrela: o espectro mais antigo disponível (salvo indicação contrária); os resultados não dependem da escolha, e testes confirmaram isso (p. 7).

### 2.6. Precisão medida (p. 7–8)
- Variação da EW em intervalos curtos (∼1 hora), supondo que as variações reais nessa escala são desprezíveis (p. 7).
- Flares: EWs comparadas com as do tripleto do cálcio no infravermelho próximo (traçador de atividade cromosférica); espectros de flares fortes removidos, sem efeito apreciável notado na precisão das linhas selecionadas (p. 7–8).
- Análise detalhada de curto prazo para GJ 411, GJ 699, AD Leo e GJ 725 A, estrelas com muitas noites de pelo menos 10 exposições (p. 8).
- Métricas: desvio-padrão sEW antes e depois da correção; incerteza média do pipeline σEW na sessão (p. 8).
- Vapor de água precipitável (PWV) no Observatório McDonald na escala de ∼1 hora: efeito desprezível segundo simulações do TAPAS; nenhum termo telúrico incluído na incerteza (p. 8).

### 2.7. Análise de periodicidade (p. 8–10)
- Regiões ativas (manchas e fáculas/plages) entram e saem de vista com a rotação, modulando a EW (p. 8–9).
- Periodograma Lomb-Scargle generalizado (GLS), pacote GLS (Zechmeister & Kürster 2009); análise de linhas individuais e da soma das EWs de todas as linhas livres de telúricas (p. 9).
- Quando o período de rotação é parecido com a duração de uma temporada de observação, como em anãs M lentas, há aliasing; aliases de amostragem de 1 ano podem gerar falsos positivos de exoplanetas (Ribas et al. 2018; Lubin et al. 2021) (p. 9).
- Equação 11: P_alias = (1/Prot ± m/365)⁻¹, com m inteiro (p. 9).
- Busca em períodos de 2 a 500 dias; probabilidade de falso alarme (FAP) estimada com o GLS (p. 9).
- Processo gaussiano (GP; Rasmussen & Williams 2006), usado para modelar regiões ativas (Haywood et al. 2014; Rajpaul et al. 2015; Aigrain & Foreman-Mackey 2023) (p. 9).
- Núcleo quase periódico (Equação 12): η1 = amplitude; η2 = escala de tempo de correlação (ligada ao tempo de vida das regiões ativas); η3 = período característico (interpretado como período de rotação; Camacho et al. 2023; Yu et al. 2024); η4 = quanto a oscilação se afasta de uma senoide; termo de "jitter" σ ajustado (p. 9).
- Equação 13: verossimilhança marginal (p. 9).
- Comparação por BIC com uma reta (só γ e σ); ln(BF) ∼ ΔBIC/2 (Kass & Raftery 1995); ln(BF) > 5 é significativo (p. 9).
- Implementação no RadVel (Fulton et al. 2018); ajuste MAP pelo método de Powell (Powell 1964); η1, η2, η4 amostrados em escala logarítmica; MCMC com emcee (Foreman-Mackey et al. 2013): 3 conjuntos de 75 "walkers", 45.000 passos cada ou até convergência (p. 9–10).

### 2.8. Evolução da razão de fluxo (p. 10)
- GJ 411 e GJ 699 (as duas estrelas com mais espectros) em temporadas parcialmente sobrepostas (p. 10).
- Evolução comum às duas estrelas indicaria deriva instrumental; estrutura comum em ordens vizinhas no detector indicaria efeito do detector (p. 10).
- Tabela 3 (p. 11): GJ 411 — 1163 espectros em extração ótima ao longo de 1151 dias; 184 em extração relativa ao flat ao longo de 441 dias. GJ 699 — 449 espectros ao longo de 1147 dias; 85 ao longo de 412 dias.
- Médias de espectros com S/N > 100 em dias de interesse; também médias por temporada; uso tanto do Alpha Bright único quanto dos flats FCU diários; razão dos próprios flats FCU ao longo do tempo (p. 10).

### 3.1.1. Precisão de curto prazo (p. 10)
- Séries curtas sem correção muitas vezes variam acima de 1%, bem acima da incerteza do pipeline (em geral ∼0,1%) (p. 10).
- Correção com espectros de-blazed com Alpha Bright: ganhos de um fator 1,2 a 3 na precisão de curto prazo das linhas livres de telúricas de GJ 411, GJ 699, GJ 725 A e AD Leo (Figura 6); a maioria das linhas fica entre 1,1 e 1,2 vez a incerteza do pipeline (p. 10).
- Média por estrela: melhora de pelo menos 25% (Figura 7); precisão comparável entre as eras de extração ótima e relativa ao flat (p. 10).
- Padrão de "relaxação": os primeiros espectros de algumas séries de ∼1 hora diferem dos seguintes; não ubíquo; qualitativamente parecido com persistência estruturada por armadilhas de carga em detectores HxRG (Tulloch 2018); não examinado sistematicamente (p. 10).
- Figura 5 (p. 11): exemplos de ∼45 minutos na EW do K I 12435,67 Å de GJ 411, em 7 de junho de 2019 e 31 de maio de 2020. Leitura visual da redação: EW sem correção oscila entre cerca de 0,163 e 0,171 Å; corrigida, entre cerca de 0,166 e 0,168 Å.

### 3.1.2. Precisão de longo prazo (p. 10)
- A redução da dispersão revela estrutura de longo prazo (dias a anos) ligada à atividade; modulação de rotação clara em GJ 699, com dispersão diária e entre dias "drastically reduced" (Figura 8) (p. 10).
- Saltos entre temporadas atribuíveis ao instrumento desaparecem com a correção; flats FCU do dia não melhoram esses saltos de forma consistente ao nível da correção (p. 10).
- A correção parece preservar variabilidade astrofísica de longo prazo, como em Ross 128 (Figura 8); possível ciclo de ∼4–5 anos, compatível com o ciclo de ∼5 anos de Bustos et al. (2019) (p. 10).
- Leitura visual da Figura 8 (redação): EW somada de GJ 699 em torno de 2,8 Å; nos dados brutos, a primeira temporada fica cerca de 0,15 Å abaixo das demais; após a correção, alinha-se. Ross 128 em torno de 2,50–2,62 Å.

### 3.2. Medidas de período de rotação (p. 10–18)
- Quatro alvos com picos fortes: GJ 699, Teegarden, Ross 128, GJ 1093 (p. 10).
- Teste com injeção de ruído: os quatro mantêm picos significativos e isolados até S/N ∼100; GJ 699 e Ross 128 (maiores amplitudes de EW) dão informação útil até S/N ∼25; periodograma corrigido sempre com picos mais fortes (p. 13).
- Priors totalmente não informativos geram correlações complexas; adotou-se prior gaussiano "suave" de 15 dias em η3, centrado no pico do GLS (p. 13–14).
- Posteriores do período "moderately to significantly better constrained" com dados corrigidos (p. 14).
- Tabela 4 (p. 19) — priors e posteriores (sem correção → com correção):
  - GJ 699: log10 η1 −1,35 (+0,10/−0,07) → −1,81 (+0,07/−0,06); log10 η2 1,9 (+0,5/−0,2) → 1,8 (+0,6/−0,3); η3 (prior N[145, 15]) 150 (+13/−17) d → 152 (+9/−17) d; log10 η4 0,1 (+1,6/−0,2) → −0,1 (+1,9/−0,2); σ 0,0074 (+0,0006/−0,0005) Å → 0,003 ± 0,0003 Å; γ 2,81 ± 0,01 Å → 2,672 ± 0,004 Å; ΔBIC −429,5 → −323,6.
  - Teegarden: log10 η1 −3 ± 1 → −1,7 (+0,9/−0,6); log10 η2 2 ± 2 → 4,1 (+0,6/−0,9); η3 (N[98, 15]) 97 (+16/−14) d → 99 ± 2 d; log10 η4 0 ± 2 → −0,4 (+0,9/−0,7) [ver inconsistência na seção 4]; σ 0,008 (+0,001/−0,002) Å → 0,004 ± 0,001 Å; γ 1,465 ± 0,002 Å → 1,45 ± 0,03 Å; ΔBIC 12,6 → 1,6.
  - Ross 128: log10 η1 −1,51 (+0,11/−0,08) → −1,51 (+0,10/−0,08); log10 η2 2,0 ± 0,3 → 2,2 (+0,1/−0,4); η3 (N[128, 15]) 129 ± 13 d → 130 (+10/−11) d; log10 η4 0,3 (+1,4/−0,2) → 0,0 (+0,2/−0,1); σ 0,0060 (+0,0012/−0,0009) Å → 0,0016 ± 0,0007 Å; γ 2,56 ± 0,01 Å → 2,55 ± 0,01 Å; ΔBIC −104,9 → −162,4.
  - GJ 1093: log10 η1 −1,7 (+0,3/−1,1) → −1,7 (+0,9/−0,2); log10 η2 2,5 (+0,9/−1,1) → 3,1 (+1,2/−0,5); η3 (N[98, 15]) 95 ± 15 d → 99 (+3/−1) d; log10 η4 0,6 (+1,6/−1,2) → 0,0 (+0,9/−0,4); σ 0,040 ± 0,005 Å → 0,013 ± 0,002 Å; γ 2,51 ± 0,01 Å → 2,50 (+0,03/−0,02) Å; ΔBIC 16,4 → −9,3.
  - Notas: priors uniformes U[−5, 1] (η1), U[0, 5] (η2), U[−3, 3] (η4), U[0, 1] (σ), U[EW−1, EW+1] (γ); ΔBIC negativo favorece o GP sobre a reta; η1 em Å, η2 em dias, η4 adimensional.

#### 3.2.1. GJ 699, a estrela de Barnard (p. 14)
- Rotação medida muitas vezes (Benedict et al. 1998; Toledo-Padrón et al. 2019; Fouqué et al. 2023; Donati et al. 2023; González Hernández et al. 2024) (p. 14).
- Análise anterior de dados do HPF até 2021 com a linha K I 12435,6 Å (citada como Terrien et al. 2021) concordou com 145 ± 15 d de Toledo-Padrón et al. 2019 (p. 14).
- Sem correção: picos fortes bem abaixo de 0,1% de FAP no período de rotação (145 d) e num alias de 1 ano (240 d), com o alias mais forte que o período real; picos perto de 1 ano e de meio ano abaixo de 0,1%; atividade de prazo mais longo (p. 14).
- Com correção: o pico de ∼145 d é "amplified two-fold" e passa a dominar o alias; potência também no outro alias (∼104 d) abaixo de 0,1% de FAP; nenhum pico forte nos períodos anuais (p. 14).
- GP: 150 (+13/−17) d → 152 (+9/−17) d; medianas acima do pico de 145 d, mas dentro da incerteza; os dois GP são significativamente preferidos à reta, com preferência maior para os dados sem correção — provavelmente porque a correção remove um salto entre temporadas (p. 14).

#### 3.2.2. Estrela de Teegarden (p. 14)
- 99,6 ± 1,4 d no estudo anterior do HPF com a linha K I (citado como Terrien et al. 2021); 96,20 d (Lafarga et al. 2021) e 98,05 ± 1,30 d (Kemmer et al. 2025), com dados do CARMENES (p. 14).
- Sem correção: nenhuma potência no período da literatura e nenhum sinal acima de 10% de FAP (Figura 10) (p. 14).
- Com correção: sinal forte e isolado com FAP menor que 1% em 98 d (p. 14).
- GP: 97 (+16/−14) d → 99 ± 2 d; modelo mais bem comportado (Figura A1); ajuste sem correção compatível com uma reta (p. 14).
- Ambos os GP desfavorecidos em relação à reta: sem correção, significativamente (BF ∼ 6,3); com correção, não significativamente (BF ∼ 0,8). Linha de base de só duas temporadas, por amostragem irregular, e poucas observações; η2 não restrito; pode ser mais apropriado usar só o GLS (p. 14).

#### 3.2.3. Ross 128 (p. 14–16)
- Rotação medida por fotometria várias vezes; dois grupos: rápidos de 105,0, 112,83 e 121 d (Shan et al. 2024; Stelzer et al. 2016; Bonfils et al. 2018) e lentos de 163 ± 3 e 165 ± 0,8 d (Díez Alonso et al. 2019; Mascareño et al. 2016); os grupos podem ser aliases de 1 ano um do outro (p. 14–16).
- Nenhuma medida espectroscópica até então, apesar de tentativas (Fouqué et al. 2023; Kemmer et al. 2025) (p. 16).
- Sem correção: grupo de picos entre ∼250 e 600 d e pico de 1157 d (Figura 11) (p. 16).
- Com correção: pico em 128 d no nível de ∼1% de FAP; período sideral da Lua (27,3 d); períodos longos de 480 e 1655 d (p. 16).
- GP: 129 ± 13 → 130 (+10/−11); ambos preferidos à reta, mais o corrigido (p. 16).
- Autores: medidas não caem claramente em nenhum grupo, mas podem ser vistas como compatíveis com o grupo curto, dadas as diferenças entre fotometria e espectroscopia, o decaimento quase periódico das manchas e a rotação diferencial (Robertson et al. 2026) (p. 16).
- Periodicidade de 1655 d (∼4,5 anos), visível na série corrigida, "somewhat consistent" com sinal de 1956 d (∼5,2 anos) em dados "SK" de Ross 128, interpretado como possível ciclo de atividade (Bustos et al. 2019); a maior parte dos dados de Bustos é ≳5 anos anterior; ciclos magnéticos evoluem em escala de anos (Oláh et al. 2009) (p. 16).

#### 3.2.4. GJ 1093 (p. 16)
- Kaminski et al. 2025: GP em fotometria, informado por algoritmo de agrupamento sobre indicadores de atividade do CARMENES → distribuição bimodal com candidatos de 101,9 ± 5,0 d e 119,0 ± 7,2 d; o mais curto levemente favorecido, de forma marginal; período reportado como 110 (+16/−13) d para abarcar ambos; foi a primeira medida de rotação de GJ 1093 (p. 16).
- Sem correção: nada significativo perto do período; maior pico em 4,34 d, com FAP pouco abaixo de 10% (Figura 12) (p. 16).
- Com correção: pico forte em 98 d abaixo de 0,1% de FAP; o alias de 1 ano é o segundo pico, pouco acima do nível de 10% de FAP; nenhuma potência perto dos 119 d (p. 16).
- GP: 95 ± 15 d → 99 (+3/−1) d; sem correção, amplitude baixa; com correção, amplitude compatível com a oscilação; posteriores mais bem comportadas (Figura A2). GP sem correção significativamente desfavorecido em relação à reta (BF ∼ 8,2); corrigido favorecido "at about the significant level" (BF ∼ −4,6) (p. 16).
- Conclusão da seção: preferência pelo candidato curto, 101,9 ± 5,0 d, com detecção significativamente melhor nos dados corrigidos (p. 16).

#### 3.2.5. Outros alvos (p. 16–18)
- GJ 725 A: pico GLS em 112 d nos dois periodogramas (Figura B1), "somewhat consistent" com 103,1 ± 6,1 e 103,5 (+4,6/−5,1) d medidos com o SPIRou (Donati et al. 2023; Fouqué et al. 2023); pico não definitivo; com só 27 observações, sem GP (p. 16).
- GJ 411: nenhuma potência forte perto de 56,15 ± 0,27 d (Díaz et al. 2019) (Figura B2); periodicidade abaixo de 0,1% de FAP em 470 ± 10 d, de acordo com 471 (+41/−40) d de Fouqué et al. 2023; também ∼310 d e sinal de 1525 d com dados corrigidos. Período tão longo não é compatível com mecanismos conhecidos de perda de momento angular; pode refletir ciclo magnético (p. 16).
- AD Leo: nenhum pico associável à rotação conhecida (Figura B3); rotação rápida de 2,2399 ± 0,0006 (Morin et al. 2008; unidade omitida no texto: dias); combinação de rotação curta e v sin i baixo levou estudos anteriores a concluir que a estrela é vista quase de um dos polos (Morin et al. 2008; Hunt-Walker et al. 2012), o que deixaria as regiões ativas menos visíveis; pico em ∼124 d entre 1% e 10% de FAP; picos entre 400 e 500 d e na duração da série (∼2000 d); picos lunares nos dados sem correção (p. 16–18).

### 3.3. Razão ao longo do tempo em GJ 699 e GJ 411 (p. 18)
- Longo prazo: variação significativa nas razões de fluxo entre 2019 e 2022 (era da extração ótima), com Alpha Bright; variações cromáticas de até ∼1% nas ordens livres de telúricas (Figura 13a) (p. 18).
- Estrutura cromática igual nas duas estrelas e coincidente com a razão das lâmpadas FCU do mesmo período: origem instrumental (p. 18).
- Variações dominadas por faixas verticais correlacionadas entre ordens vizinhas: efeitos sistemáticos do detector observados nessa era — derivas entre os quatro canais de leitura do detector (Terrien et al. 2020; padrão de faixas verticais) e deslocamentos nas bordas de uma bolha de epóxi no detector (Parts et al., em preparação) (p. 18).
- Com flats FCU do dia, a estrutura cromática cai para ∼0,3% (Figura 13b), mas persiste estrutura espacial correlacionada em nível menor; flats do dia não eliminam a variação (provavelmente dominada pelo detector) (p. 18).
- Dados de 2023 em diante (era da extração relativa ao flat): sem estrutura semelhante, coerente com a ausência de saltos sazonais; sugere que uma atualização do sistema de leitura em 2022 suprimiu as variações (p. 18).
- Não se descartam sistemáticas da óptica: o HET tem pupila muito variável (Kanodia et al. 2021); mudanças termomecânicas na óptica das lâmpadas ou nas fibras (mudanças de entrada, curvatura) podem contribuir; o conjunto de dados tem pouco poder diagnóstico; atribuição detalhada fora do escopo (p. 18).
- Curto prazo (∼1 hora): evolução varia de dia para dia e de estrela para estrela; exemplos na Figura 14 (primeira e última exposição de uma série de ∼1 hora) mostram estrutura espacialmente correlacionada que pode vir do detector (p. 18).

### 4. Conclusão (p. 18)
- Método de pós-processamento que identifica e remove variações instrumentais de baixa frequência no nível de partes por mil (p. 18).
- Melhora significativa da precisão de intensidade de linhas, aproximando-se das incertezas do pipeline (p. 18).
- Recupera os períodos da literatura de GJ 699 e Teegarden; primeira medida espectroscópica de Ross 128, em concordância geral com a fotometria; resolve degenerescência de GJ 1093 (p. 18).
- Origem física das derivas segue incerta; consistências espaciais compatíveis com o detector; outras fontes (ambiente, iluminação, óptica do telescópio ou do espectrógrafo) difíceis de testar com o conjunto limitado (p. 18).
- Abordagem computacionalmente simples e eficaz para métricas de atividade de alta precisão no monitoramento com o HPF (p. 18).

### Agradecimentos, financiamento e software (p. 21)
- HET: projeto conjunto da Universidade do Texas em Austin, Universidade Estadual da Pensilvânia, Ludwig-Maximilians-Universität München e Georg-August-Universität Göttingen; nome em homenagem a William P. Hobby e Robert E. Eberly; apoio do Texas Advanced Computing Center.
- Apoios: NSF AST-2108569 (RA e RCT); NASA, programa Exoplanet Research (XRP), 80NSSC24K0155 (SM e PR); equipe CHAMPs da NASA, 80NSSC23K1399, programa Interdisciplinary Consortia for Astrobiology Research (ICAR) (SM e PR); trabalho feito em parte para o JPL/Caltech sob contrato 80NM0018D0004 com a NASA; Kolenkow-Reitz Fellowship; Center for Exoplanets and Habitable Worlds (Penn State e Eberly College of Science).
- Banco VALD (Universidade de Uppsala, Instituto de Astronomia da RAS em Moscou, Universidade de Viena).
- Reconhecimento de que o HET foi construído em terra indígena (povos Carrizo & Comecrudo, Coahuiltecan, Caddo, Tonkawa, Comanche, Lipan Apache, Alabama-Coushatta, Kickapoo, Tigua Pueblo).
- Software: astropy, numpy, matplotlib, scipy, pandas, HxRGproc, barycorrpy, hpfspec, SpectRes, GLS, RadVel, emcee.

### Autores e afiliações (p. 1)
- Roan Arendtsz (1); Ryan C. Terrien (1, autor correspondente); Claire J. Rogers (2); Suvrath Mahadevan (3, 4); Joe P. Ninan (5); Paul Robertson (2); William D. Cochran (6, 7); Scott A. Diddams (8, 9); Samuel Halverson (10); Arpita Roy (11); Christian Schwab (12); Gudmundur Stefansson (11, 13).
- (1) Carleton College, Northfield, Minnesota, EUA; (2) Departamento de Física e Astronomia, Universidade da Califórnia em Irvine; (3) Departamento de Astronomia e Astrofísica, Penn State; (4) Center for Exoplanets and Habitable Worlds, Penn State; (5) Departamento de Astronomia e Astrofísica, Tata Institute of Fundamental Research, Mumbai, Índia; (6) Observatório McDonald e Departamento de Astronomia, Universidade do Texas em Austin; (7) Center for Planetary Systems Habitability, Universidade do Texas em Austin; (8) Engenharia Elétrica, de Computação e de Energia, Universidade do Colorado em Boulder; (9) Departamento de Física, Universidade do Colorado em Boulder; (10) Jet Propulsion Laboratory, Caltech, Pasadena; (11) Astrophysics & Space Institute, Schmidt Sciences, Nova York; (12) Escola de Ciências Matemáticas e Físicas, Universidade Macquarie, Sydney, Austrália; (13) Instituto Anton Pannekoek de Astronomia, Universidade de Amsterdã, Países Baixos.
- A lista do PDF e a do arXiv têm 12 autores ("Roan Arendtsz and 11 other authors"); não há outros.

---

## 3. Citações possíveis (originais em inglês; atribuir "aos autores, no artigo")

1. "A rigorous understanding of instrumental limitations is necessary to accurately interpret low-level astrophysical signals" (p. 1).
2. "We find evidence of such systematic variation at the 1-2% level in equivalent width measurements" (p. 1).
3. "We argue that this variation is instrumental, and has a clear detector-dominated component at some times, but is not fully corrected with typical flat correction." (p. 1)
4. "The measurement for Ross 128 is the first obtained with spectroscopic data" (p. 1).
5. "Measuring precise line strengths in low-mass stars is notably more difficult, owing to the density of features in their spectra that obscures the continuum" (p. 2).
6. "The performance of many data reduction pipelines in this context is often not fully understood." (p. 2)
7. "As part of the vanguard of high-precision Doppler spectrographs operating in the near-infrared, HPF has provided a valuable testing ground" (p. 2).
8. "1-year sampling aliases are often prominent due to the yearly repetition of observation patterns and can lead to false positive exoplanet detections" (p. 9).
9. "this is qualitatively similar to what one might expect from spatially structured persistence from charge traps" (p. 10).
10. "Offsets between observing seasons attributable to instrumental behavior vanish upon application of the ratio correction." (p. 10)
11. "our correction also appears to leave long-term astrophysical variability intact" (p. 10).
12. "This suggests that a readout system upgrade in 2022 has suppressed the (likely detector-driven) long-term ratio variations" (p. 18).
13. "Although this particular manifestation of throughput drifts for HPF can be mitigated, the specific physical origin of the drifts remains unclear." (p. 18)
14. "These determinations are made either possible or substantially more significant by the introduction of our method." (p. 18)
15. "Our findings emphasize the importance of careful treatment of the 'continuum' even in spectra obtained with highly stabilized Doppler spectrometer systems." (p. 18)
16. "Our computationally simple approach is effective for extracting high-precision activity metrics in Doppler spectroscopic monitoring with HPF." (p. 18)

---

## 4. Ressalvas, limitações e inconsistências

### Ressalvas declaradas pelos autores
- O trabalho trata só da precisão (repetibilidade) da EW, não de valores absolutos; o pseudocontínuo das anãs M é ruidoso e sujeito a sistemáticas (p. 4).
- Sem correção telúrica: as linhas "telluric-free" ainda têm alguma contaminação de base; a K I 12435,67 Å tem variação telúrica de alguns por cento (p. 4–5).
- A separação entre alta e baixa frequência não é estrita (nota 4, p. 6).
- A precisão de curto prazo supõe variação astrofísica e telúrica desprezível em ∼1 hora (p. 7).
- O padrão de "relaxação" não foi examinado sistematicamente (p. 10).
- Teegarden: só duas temporadas, poucas observações; GP inconclusivo; talvez seja melhor usar só o GLS (p. 14).
- Ross 128: resultado não cai claramente em nenhum dos grupos da literatura (p. 16).
- GJ 725 A: pico não definitivo, só 27 observações (p. 16).
- GJ 411 e AD Leo: rotação não recuperada (p. 16–18).
- Origem física das derivas incerta; o conjunto de dados tem pouco poder diagnóstico; contribuição da óptica do telescópio (pupila variável do HET), das lâmpadas e das fibras não descartada (p. 18).
- A correção funciona com a premissa de que a componente de baixa frequência é dominada pelo instrumento; a própria nota 4 lembra que a distribuição espectral de energia da estrela também é de baixa frequência (p. 6).

### Estágio de publicação
- Preprint enviado a revistas da AAS, sem revisão por pares; DOI do arXiv com registro pendente segundo a página do arXiv.

### Inconsistências internas registradas (não resolvidas)
- Número de páginas: o campo Comments do arXiv diz 27 páginas; o PDF tem 28 (a última traz só a Figura B3).
- Data: o cabeçalho do PDF diz "Draft version December 14, 2026", posterior à data de envio da v1 ao arXiv (10 de dezembro de 2026).
- Citação do estudo anterior com a linha K I: as seções 3.2.1 e 3.2.2 (p. 14) atribuem o estudo anterior do HPF com a linha K I a "Terrien et al. 2021", mas a seção 2.4 (p. 5) e a Tabela 1 (p. 3, Teegarden) usam "Terrien et al. 2022" para esse trabalho; a lista de referências tem as duas obras (Terrien et al. 2021, AJ 161, 252; Terrien et al. 2022, ApJ 927, L11). Na matéria, dizer "um estudo anterior do mesmo grupo com o HPF", sem ano.
- Ross 128, atribuições: o texto (p. 14) liga 105,0, 112,83 e 121 d a Shan et al. 2024, Stelzer et al. 2016 e Bonfils et al. 2018, nessa ordem; a Tabela 1 lista "112.83, 163 ± 3" com as referências Mann et al. 2015, Shan et al. 2024 e Díez Alonso et al. 2019, sem Stelzer et al. 2016.
- Teegarden, parâmetro η4 do GP com correção: a Tabela 4 (p. 19) dá log10 η4 = −0,4 (+0,9/−0,7); a Figura A1 (p. 25) mostra log10 η4 = 0,39 (+0,90/−0,69). Sinal oposto (conferido em ampliação do PDF). Parâmetro secundário; não usar na matéria.
- Faixa de busca do periodograma: a seção 2.7.1 (p. 9) diz que foram buscados períodos de 2 a 500 dias, mas os resultados citam picos de 1157, 1525, 1655 e ∼2000 dias, e os periodogramas das figuras vão até cerca de 2000 dias.
- Figura 7: os rótulos dos eixos e a legenda falam em "corrected σEW/sEW" e "corrected σEW / uncorrected σEW", mas σEW é a incerteza do pipeline (que a correção não deveria mudar) e o texto (p. 10) usa a figura para mostrar que a dispersão observada caiu "at least 25%"; os valores do eixo horizontal (0,6–0,75) e do vertical (1,0–1,15) só fazem sentido como dispersão corrigida/dispersão sem correção e dispersão/incerteza. Provável troca de notação nos rótulos.
- Figura 8: a legenda diz que os valores sem correção estão em verde e os corrigidos em roxo, mas a imagem mostra pontos rosados (brutos) e amarelo-esverdeados (corrigidos). Não citar as cores da legenda original.
- Figura 5: a legenda fala em "∼45 minutes", mas a escala de cores e o eixo de tempo da série de 7 de junho de 2019 vão até cerca de 55–57 minutos (a de 31 de maio de 2020, até cerca de 46).
- Figura 14: título com erro de digitação "Novemeber" no original.
- Era da extração: a seção 2.2 (p. 3) diz que a extração relativa ao flat começou em ∼junho de 2022; a seção 3.3.1 (p. 18) chama de "era relativa ao flat" os dados de 2023 em diante.
- Resumo × corpo: o resumo fala em "photon noise level"; o corpo usa a incerteza do pipeline, que inclui ruído de fótons e de detector.
- GJ 1093: a frase de síntese (p. 16) diz preferir "the shorter rotation period candidate of 101.9 ± 5.0 days" (valor de Kaminski et al. 2025), enquanto as medidas próprias do artigo são 98 d (GLS) e 99 (+3/−1) d (GP).
- Os eixos das figuras do apêndice B usam JD − 2459000; os do corpo usam JD − 2459500.
- Erros de digitação do original: "must quicker" (p. 16), "Guassian" (p. 14), "an complementary" (p. 9, 13), "uniformed priors" (p. 13), "barycorpy" (p. 21).
- "Ross 128 SK data" (p. 16): a abreviação "SK" não é definida no artigo.

---

## 5. Mapa de contexto

### Antecedentes citados pela fonte
- Velocidade radial abaixo de 1 m/s e necessidade de controlar sistemáticas: Cretignier et al. 2021.
- Indicadores de atividade: Lovis et al. 2011; Giguere et al. 2016; Wise et al. 2018; Ning et al. 2019; larguras equivalentes (Thompson et al. 2017; Schöfer et al. 2019); função de correlação cruzada (Lafarga et al. 2021); outros (Zechmeister et al. 2018).
- Correção de transmissão com fontes de banda larga: Zechmeister et al. 2014; Bechter et al. 2019; normalização de contínuo: Cretignier et al. 2020; contínuo de anãs M: Allard & Hauschildt 1995.
- HPF: Mahadevan et al. 2012, 2014; estabilização: Stefànsson et al. 2016; HET: Ramsey et al. 1998; Hill et al. 2021; estudos de sistemáticas: Ninan et al. 2019; Terrien et al. 2021; Kanodia et al. 2021; descobertas: Stefànsson et al. 2020; Tran et al. 2021; Lubin et al. 2021; Kanodia et al. 2022.
- Falsos positivos por alias anual: Ribas et al. 2018 (Nature 563, 365); Lubin et al. 2021.
- Linha K I como traçador de rotação: Terrien et al. 2022 (com a confusão de ano registrada acima).
- Detector: canais de leitura e faixas verticais (Terrien et al. 2020); bolha de epóxi (Parts et al., em preparação); persistência em HxRG (Tulloch 2018).
- Processos gaussianos: Rasmussen & Williams 2006; Haywood et al. 2014; Rajpaul et al. 2015; Aigrain & Foreman-Mackey 2023; interpretação de η3: Camacho et al. 2023; Yu et al. 2024.
- Rotação das estrelas: Toledo-Padrón et al. 2019; González Hernández et al. 2024; Benedict et al. 1998; Fouqué et al. 2023; Donati et al. 2023; Lafarga et al. 2021; Kemmer et al. 2025; Dreizler et al. 2024; Shan et al. 2024; Stelzer et al. 2016; Bonfils et al. 2018; Díez Alonso et al. 2019; Mascareño et al. 2016; Kaminski et al. 2025; Díaz et al. 2019; Morin et al. 2008; Hunt-Walker et al. 2012; Robertson et al. 2026 (rotação diferencial e decaimento de manchas); ciclo de Ross 128: Bustos et al. 2019; evolução de ciclos: Oláh et al. 2009.

### Implicações e próximos passos apontados pela fonte
- Correção simples e aplicável a monitoramentos Doppler com o HPF para extrair métricas de atividade de alta precisão (p. 18).
- Correção telúrica confiável daria acesso a muito mais linhas (p. 4).
- Atribuição física detalhada das derivas (detector, pupila do HET, lâmpadas, fibras) fica para trabalhos futuros (p. 18).
- A atualização do sistema de leitura de 2022 parece ter suprimido as variações de longo prazo (p. 18).

### Contexto externo (CONTEXTO; só fatos de que a redação tem certeza)
- O método da velocidade radial mede o vaivém de uma estrela puxada por um planeta, pelo deslocamento Doppler das linhas espectrais; foi com ele que Michel Mayor e Didier Queloz anunciaram em 1995 o primeiro planeta em torno de uma estrela parecida com o Sol, 51 Pegasi b (Nobel de Física de 2019).
- A Terra induz no Sol um vaivém de cerca de 9 cm/s; planetas rochosos na zona habitável de anãs M, muito mais próximos de estrelas menos massivas, produzem sinais da ordem de 1 m/s ou mais, o que torna essas estrelas alvos preferenciais.
- Anãs M (anãs vermelhas) são as estrelas mais comuns da Galáxia, cerca de três quartos das estrelas da vizinhança solar; são frias e emitem a maior parte da luz no infravermelho próximo, daí os espectrógrafos infravermelhos como HPF, CARMENES e SPIRou.
- A zona habitável de uma anã M fica muito perto da estrela, com órbitas de dias a poucas semanas.
- Atividade estelar: manchas escuras e fáculas brilhantes giram com a estrela e distorcem as linhas espectrais, criando sinais periódicos que imitam planetas no período de rotação, nos seus harmônicos e nos aliases.
- O caso de Barnard: Ribas et al. (2018) anunciaram uma superterra de 233 dias em torno da estrela de Barnard; Lubin et al. (2021), com dados que incluíam o HPF, concluíram que o sinal era atividade estelar num alias anual do período de rotação. (O artigo cita os dois trabalhos no contexto de falsos positivos por alias anual, p. 9.)
- Estrela de Barnard (GJ 699): a estrela isolada mais próxima do Sol, a cerca de 6 anos-luz, e a de maior movimento próprio no céu. Em 2024, González Hernández et al. anunciaram um planeta menos massivo que a Terra com órbita de cerca de 3,15 dias; em 2025, Basant et al. (MAROON-X e ESPRESSO, aceito na ApJL) confirmaram esse planeta e mais três, de massas mínimas de 0,19 a 0,34 massa terrestre (conferido no resumo de arXiv:2503.08095 na revisão final).
- Estrela de Teegarden: anã M a cerca de 12,5 anos-luz, com dois planetas de massa terrestre descobertos pelo CARMENES em 2019, b logo fora da borda quente da zona habitável conservadora (mas dentro da otimista) e c dentro dela (Zechmeister et al. 2019); Dreizler et al. 2024 (citado pela fonte) fala em dois planetas na zona habitável e anuncia um terceiro, d, de 26,13 dias (conferido no resumo de arXiv:2402.00923 na revisão final). Outras fontes a classificam como M7; o artigo usa M6.
- Ross 128: anã M a cerca de 11 anos-luz, na constelação de Virgem; tem o planeta Ross 128 b, de massa próxima à da Terra e órbita de cerca de 9,9 dias, anunciado em 2017 por Bonfils et al. com o HARPS (publicado em 2018, citado pela fonte).
- GJ 411 é Lalande 21185, a cerca de 8,3 anos-luz, em Ursa Maior; tem pelo menos um planeta conhecido (Díaz et al. 2019, citado na Tabela 1).
- GJ 725 A é a componente A do par Struve 2398, a cerca de 11,5 anos-luz, no Dragão.
- AD Leonis: anã M ativa e famosa por suas erupções (flares), a cerca de 16 anos-luz, em Leão.
- GJ 1093: distância e planetas — não confirmado.
- O telescópio Hobby-Eberly fica no Observatório McDonald, nos montes Davis, no oeste do Texas; tem espelho primário segmentado e opera em elevação fixa, com um rastreador que se move no topo para acompanhar os objetos — o que explica a pupila variável citada pelos autores.
- O HPF usa um detector infravermelho de telureto de mercúrio-cádmio da família HxRG (o artigo fala em "HxRG arrays" e mostra eixo de 0 a ~2048 pixels); o HPF também tem um pente de frequências a laser para calibração de comprimento de onda (fato conhecido; o artigo menciona só "a calibration channel").
- Rotação lenta: anãs M velhas perdem rotação por frenagem magnética e podem girar em 100 dias ou mais; o Sol gira em cerca de 25 dias no equador.
- O ciclo de atividade do Sol dura cerca de 11 anos; ciclos de anos em anãs M são o análogo.
- O Sol e a Lua: o período sideral da Lua é de 27,3 dias; aparece nos periodogramas porque a luz da Lua e o calendário de observação modulam os dados.

---

## 6. Lacunas para o leitor leigo

- Espectro e linhas de absorção. FONTE: as medidas são de linhas de absorção de átomos (Ti I, Fe I, Mg I, Ca I, K I) em anãs M (p. 7). CONTEXTO: decompor a luz de uma estrela em cores revela faixas escuras onde átomos da atmosfera estelar absorvem comprimentos de onda específicos; a profundidade e a forma dessas linhas dependem de temperatura, pressão e campo magnético.
- Largura equivalente. FONTE: Equação 1; janela de 1 Å (p. 4). CONTEXTO: é a largura de um retângulo totalmente escuro com a mesma "área de luz roubada" que a linha; quanto mais forte a absorção, maior a largura equivalente, medida em angstroms (1 Å = 0,1 nanômetro).
- Contínuo e pseudocontínuo. FONTE: nas anãs M, a densidade de linhas esconde o contínuo; os autores usam o nível 1 do espectro normalizado (p. 2, 4). CONTEXTO: o contínuo é o "piso" de luz da estrela sem absorções; se o piso inclina ou ondula, a régua usada para medir as linhas entorta.
- Velocidade radial e efeito Doppler. FONTE: 1 m/s corresponde a 3 × 10⁻⁹ da velocidade da luz (p. 1). CONTEXTO: quando a estrela se aproxima, as linhas vão para o azul; quando se afasta, para o vermelho; o planeta revela-se por esse balanço periódico.
- Espectrógrafo echelle, ordens e função de blaze. FONTE: 28 ordens no HPF; blaze domina a forma de cada ordem (p. 2–3). CONTEXTO: uma rede de difração de alta ordem espalha o espectro em muitas faixas empilhadas ("ordens") no detector; cada faixa é mais brilhante no centro e mais fraca nas bordas — essa curva é o blaze.
- Flat field e lâmpadas de calibração. FONTE: lâmpadas de quartzo-tungstênio-halogênio FCU e Alpha Bright (p. 2). CONTEXTO: o flat é uma exposição de luz uniforme e conhecida que serve para medir e dividir as irregularidades de sensibilidade do instrumento.
- Transmissão (throughput) dependente do comprimento de onda. FONTE: mudanças descontroladas causam variações de 1–2% nas EW (p. 1). CONTEXTO: é a fração da luz que atravessa telescópio, fibras, óptica e detector em cada cor; se ela muda com o tempo, a forma do espectro muda sem que a estrela mude.
- Correção por razão espectral. FONTE: Equações 2–10; suavização de 50 pixels (p. 6–7). CONTEXTO (analogia): dividir o espectro de hoje pelo de referência apaga as linhas (iguais nos dois) e deixa só a ondulação lenta do instrumento, que então é removida.
- Ruído de fótons. FONTE: limite fundamental; o pipeline estima variância por pixel (p. 3). CONTEXTO: a luz chega em partículas contadas uma a uma; a contagem flutua ao acaso, como a raiz quadrada do número de fótons — é o piso de ruído que nenhum instrumento perfeito consegue evitar.
- Linhas telúricas. FONTE: modelo TAPAS; critério de 10× e 2,5% de profundidade (p. 4–5). CONTEXTO: a atmosfera da Terra, sobretudo o vapor de água, absorve partes do infravermelho próximo e deixa suas próprias linhas no espectro; como a Terra se move em torno do Sol, essas linhas escorregam em relação às da estrela ao longo do ano.
- Correção baricêntrica. FONTE: barycorrpy (p. 3). CONTEXTO: a velocidade da Terra na órbita (cerca de 30 km/s) e na rotação desloca as linhas; o cálculo transfere a medida para o centro de massa do Sistema Solar.
- Detector HxRG e canais de leitura. FONTE: derivas entre os quatro canais de leitura; bolha de epóxi; persistência por armadilhas de carga (p. 10, 18). CONTEXTO: é um chip infravermelho de milhões de pixels lido por vários canais em paralelo; se um canal deriva, aparecem faixas; cargas presas em defeitos são liberadas aos poucos e deixam "fantasmas" de exposições anteriores (persistência).
- Período de rotação estelar e manchas. FONTE: regiões ativas modulam a EW no período de rotação (p. 8–9). CONTEXTO: como no Sol, as anãs M têm manchas e fáculas; ao girar, a estrela mostra ora o lado mais manchado, ora o mais limpo.
- Fator g de Landé. FONTE: listado na Tabela 2 (p. 7). CONTEXTO: mede a sensibilidade de uma linha ao campo magnético (efeito Zeeman); linhas com g maior se alargam ou se dividem mais em campos fortes.
- Tripleto do cálcio ionizado no infravermelho. FONTE: usado só para identificar flares (p. 7). CONTEXTO: três linhas do Ca II perto de 850–866 nm, sensíveis ao aquecimento da cromosfera. Atenção: o hélio em 10830 Å, citado na ficha como exemplo, não é usado nem mencionado no artigo; o tripleto do cálcio não está entre as 18 linhas medidas.
- Periodograma de Lomb-Scargle e probabilidade de falso alarme. FONTE: GLS; níveis de 10%, 1% e 0,1% (p. 9). CONTEXTO: o periodograma testa senoides de muitos períodos e mostra qual se ajusta melhor a dados espaçados de forma irregular; o FAP é a chance de um pico daquele tamanho surgir só do ruído.
- Alias. FONTE: Equação 11; aliases de 1 ano (p. 9). CONTEXTO: observar a estrela só em certas épocas do ano cria "ecos" do período verdadeiro, como a roda de carroça que parece girar ao contrário no cinema.
- Processo gaussiano quase periódico. FONTE: η1–η4 (p. 9). CONTEXTO: modelo estatístico que descreve sinais "quase repetitivos", como manchas que nascem e morrem enquanto a estrela gira, sem impor uma senoide perfeita.
- BIC e fator de Bayes. FONTE: ln(BF) ∼ ΔBIC/2; > 5 é significativo (p. 9). CONTEXTO: critérios que comparam modelos premiando o ajuste e punindo a complexidade.
- Ciclo de atividade. FONTE: ∼4,5 anos em Ross 128, ∼5,2 anos em Bustos et al. (p. 16). CONTEXTO: o Sol alterna máximos e mínimos de manchas a cada cerca de 11 anos; outras estrelas têm ciclos próprios.
- Zona habitável. FONTE: dá nome ao instrumento (p. 2). CONTEXTO: faixa de distâncias em que um planeta rochoso poderia manter água líquida na superfície, com atmosfera adequada.

---

## 7. Analogias e cenas de abertura

### Analogias
1. Medir uma linha espectral com a transmissão variando é como medir a profundidade de um buraco na areia da praia enquanto a maré sobe e desce: se o nível da água (o contínuo) muda, o buraco parece mais raso ou mais fundo sem que ninguém tenha cavado. A correção dos autores mede a maré comparando com uma foto anterior da mesma praia.
2. A razão espectral é como sobrepor duas fotos do mesmo rosto feitas sob luzes diferentes: os traços (as linhas) se cancelam e sobra só a diferença de iluminação, suave, que pode então ser descontada.
3. O alias anual é como a roda de carroça nos filmes de faroeste: a câmera amostra em intervalos fixos e a roda parece girar devagar ou ao contrário; observar uma estrela sempre na mesma estação produz "rodas falsas" nos períodos.
(Extra) 4. Uma variação de 1% numa largura equivalente de 0,17 Å é como errar em um milímetro a medida de uma régua de 10 centímetros — pouco, mas o suficiente para apagar o sinal de rotação procurado.

### Cenas de abertura
1. A estrela de Barnard, a cerca de 6 anos-luz, e o caso da superterra anunciada em 2018 e depois atribuída à atividade da própria estrela: um planeta que "existiu" por alguns anos por causa de um eco anual — e a lição de que é preciso conhecer a estrela antes de procurar o planeta.
2. A cúpula do Hobby-Eberly nos montes Davis, no oeste do Texas, numa noite de observação: o espelho gigante parado em elevação fixa, o rastreador deslizando no topo, a fibra levando a luz de uma anã vermelha até um espectrógrafo resfriado e estabilizado, que registra cada exposição de poucos minutos — e, mesmo assim, entre a primeira e a última exposição de uma hora, o instrumento "respira" um por cento.
3. Um gráfico de uma hora: dezenas de medidas da linha do potássio da estrela Lalande 21185 (GJ 411), que subem 5% em 45 minutos sem que a estrela tenha mudado — e que ficam planas quando os autores aplicam a correção.

---

## 8. Inventário visual (19 figuras; todas extraídas)

1. Figure 1 (p. 4) — "Figure 1. (a) Number of observations (blue) and spectra (orange) analyzed for each star. (b) Observation patterns for each star. Points indicate days on which spectra were taken."
2. Figure 2 (p. 5) — "Figure 2. Our selection of features for a GJ 699 spectrum taken on 2019 March 19. EW bounds are shown in green; overlapping features are shown in a wide box, with darker green indicating regions of overlap in the EW computation. All EW bounds are 1 Å centered at the feature."
3. Figure 3 (p. 6) — "Figure 3. Ratio of observed EW variation with estimated telluric EW variation for all features and stars considered. Observed EW variation was quantified through its 3σ range, while telluric EW variation was quantified by its range. For a given star, we do not proceed with further analysis on those lines for which observed EW variation is <10x telluric EW variation, indicated by the red region."
4. Figure 4 (p. 8) — "Figure 4. (a) Example of ratio correction within echelle order index 4 for a 2022 February 28 GJ 699 spectrum, using a 2019 March 19 GJ 699 spectrum as reference. The second panel shows their spectral ratio in blue with the smoothed version in darker blue. The thickness of the smoothed ratio corresponds to its MC-generated uncertainty derived from pipeline-reported 1-dimensional pixel variances. The inverse of the smoothed ratio is applied to correct out the low-frequency spectral changes in the third panel. A ratio between the corrected spectrum and the reference spectrum is formed in the last panel. (b) Same as (a), but zoomed in on a 10 Å range within the center of the echelle order (indicated in red)."
5. Figure 5 (p. 11) — "Figure 5. Several examples of variation over ∼45 minutes in 12435.67 Å KI EW for GJ 411. The left side corresponds to spectra taken on 2019 June 7 while the right side corresponds to 2020 May 31. The top plots show the respective EW time series, both before (green) and after (purple) application of the ratio correction. The bottom plots show smoothed flux ratios with respect to the first spectrum taken in each example. The color of each spectrum indicates when it was taken relative to the first spectrum, specified by the color bars below. The location of the KI line in the spectrograph rest frame is indicated with a dashed line."
6. Figure 6 (p. 12) — "Figure 6. A comparison between observed EW variation sEW and pipeline-generated EW uncertainty σEW at short time-scales both before (red) and after (blue) application of the ratio correction. For each telluric-free spectral line, the ratio sEW/σEW is formed on all observation days with ≥10 exposures, and the median value is reported. Five features in the 8670 − 8700 Å range are visually combined due to their physical proximity and similar values. The dotted green line denotes the threshold at which observed variation in corrected equivalent width values matches pipeline-expected uncertainty."
7. Figure 7 (p. 12) — "Figure 7. A summary of the effects of the ratio correction on precision. We compute observed EW variation sEW and pipeline-generated EW uncertainty σEW for telluric-free lines at short time-scales both before and after applying the ratio correction, and form the corrected σEW/sEW and corrected σEW / uncorrected σEW ratios. We compute the median of these ratios across all days of ≥10 exposures, and finally report the mean and 1-sigma spread across all telluric-free features for a given star. Datasets are separated into the optimal (purple) and flat-relative optimal (blue) eras. The dotted green line denotes the threshold at which observed variation in corrected equivalent width values matches pipeline-expected uncertainty."
8. Figure 8 (p. 13) — "Figure 8. EW time series for both GJ 699 (top) and Ross 128 (bottom). For each star, the left side uses the standard Alpha Bright flat in the de-blazing process, while the right side uses daily FCU flats. Within each flat method, uncorrected EW values are shown on top (green) while the ratio corrected time series is shown on bottom (purple). EW values are summed across all telluric-free features. Daily-binned daily points are plotted in black with unbinned colored circles behind."
9. Figure 9 (p. 15) — "Figure 9. Periodicity analysis for GJ 699. Summed EWs are fitted with the median hyper-parameters values in the GP posterior distribution on the left. The GLS periodogram is shown on the right. Uncorrected EWs are used on the top, and corrected EWs are used on the bottom. The 10%, 1%, and 0.1% FAP levels are plotted in orange. Plotted in green is the literature stellar rotation period, in lavender are the 1-year sampling aliases, and in gray are systematic yearly and lunar periods."
10. Figure 10 (p. 15) — "Figure 10. Same as in Figure 9, but for Teegarden's star. The green line denotes a period of 98 days, in agreement with the literature values of the stellar rotation period."
11. Figure 11 (p. 17) — "Figure 11. Same as in Figure 9, but for Ross 128. Plotted in green and blue are two literature clusters of rotation periods, and in gray are systematic yearly and lunar periods."
12. Figure 12 (p. 17) — "Figure 12. Same as in Figure 9, but for GJ 1093. Plotted in green and blue are the two stellar rotation period candidates identified by Kaminski et al. 2025. The lavender line denotes the 1-year sampling alias of the shorter signal, and the grey lines denote systematic yearly and lunar periods."
13. Figure 13 (p. 20) — "Figure 13. (a) Smoothed flux ratios between 2019 and 2022. Spectra are de-blazed with the 2018 September 18 Alpha Bright flat and averaged across the observing season common to GJ 411 and GJ 699 (our stars with the highest cadence of observation) in each respective year before the ratio and smoothing process. Also shown is the intensity ratio of FCU flats performed in the same manner. Echelle order indices (comprising physical orders 75-48) with strong telluric contamination are grayed out. Color corresponds to a flux ratio value derived from the color bar. (b) Smoothed flux ratios between 2019 and 2022 de-blazed with FCU flats matched to the date of observation."
14. Figure 14 (p. 21) — "Figure 14. Examples of spectral ratios formed across a single series of exposures for both GJ 411 (left) and GJ 699 (right), our stars with the highest cadence. For each example, the ratio is taken between the first and last exposure, which are taken ∼1 hour apart. Echelle order indices (comprising physical orders 75-48) with strong telluric contamination are grayed out."
15. Figure A1 (p. 25) — "Figure A1. Corner plots for GJ 699 (left) and Teegarden's Star (right). Uncorrected data is used on top, and corrected data is used on bottom."
16. Figure A2 (p. 26) — "Figure A2. Corner plots for Ross 128 (left) and GJ 1093 (right). Uncorrected data is used on top, and corrected data is used on bottom."
17. Figure B1 (p. 27) — "Figure B1. Summed equivalent width time series (left) and GLS periodogram (right) for GJ 725 A. The literature rotation period is indicated in green, and systematic yearly and lunar periods are indicated in gray."
18. Figure B2 (p. 27) — "Figure B2. Same as in Figure B1, but for GJ 411. The blue line indicates another literature rotation period for GJ 411."
19. Figure B3 (p. 28) — "Figure B3. Same as in Figure B1 but for AD Leo."

Tabelas (não entram como figuras): Tabela 1 (p. 3), Tabela 2 (p. 7), Tabela 3 (p. 11), Tabela 4 (p. 19).
Não há resumo gráfico. A imagem de destaque do post do Astrobiology.com não foi usada.
