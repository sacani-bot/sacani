# Dossiê — Classificação em três tipos das nuvens moleculares da Via Láctea (MWISP DR1)

Fonte lida: PDF do arXiv (arXiv:2612.07214v1 [astro-ph.GA], 26 páginas), do título às referências e aos apêndices A, B e C. Páginas citadas pela numeração do PDF, que coincide com a impressa no cabeçalho. Conferidos também o registro do arXiv (abs.html), o post do Astrobiology.com e os arquivos de apuração da coordenação (registro do arXiv e metadados da Crossref do artigo de dados do MWISP DR1; DOIs conferidos em doi.org). Valores marcados "lido no gráfico" são aproximados; contas marcadas "pelas contas do dossiê" foram refeitas aqui e não estão na fonte.

## 1. Fato central

Sete pesquisadores do Observatório da Montanha Púrpura, da Academia Chinesa de Ciências (Nanjing, China), liderados por Qing-Zeng Yan, separaram as 103.517 nuvens moleculares do catálogo da primeira liberação de dados (DR1) do levantamento MWISP, feito com o radiotelescópio PMO-13.7m, em três tipos segundo as versões do monóxido de carbono detectadas — Tipo 1, só 12CO (92.727 nuvens, 89,6%); Tipo 2, 12CO e 13CO (10.486, 10,1%); Tipo 3, 12CO, 13CO e C18O (304, 0,3%) — e mostraram que área, temperatura de excitação, dispersão de velocidade e fluxo crescem sistematicamente do Tipo 1 ao Tipo 3, que o predomínio de nuvens pequenas do Tipo 1 é um teste obrigatório para qualquer teoria de formação e evolução de nuvens, que há indícios de que grumos e núcleos densos se "desacoplam" do gás ao redor nas nuvens maiores e que as massas derivadas do CO carregam incerteza de pelo menos ~26%; o artigo foi aceito para publicação no The Astrophysical Journal (segundo o registro do arXiv) e enviado ao arXiv em 4 de dezembro de 2026.

Natureza do trabalho: estudo observacional e estatístico de um catálogo já publicado (reanálise dos dados do próprio grupo, que coordena o MWISP). Não há descoberta de objeto novo, não há simulação numérica (só um teste de Monte Carlo para propagar incertezas) e não há observação nova feita para este artigo. A classificação é empírica e depende da sensibilidade do levantamento (ver seção 4).

## 2. Inventário de dados (ordem das seções da fonte)

### Registro, cabeçalho e estágio de publicação (p. 1; abs.html)

- Título: "Three-type Classification and Characterization of Galactic Molecular Clouds" (p. 1).
- Autores, na ordem: Qing-Zeng Yan, Ji Yang, Chen Wang, Yang Su, Shaobo Zhang, Xin Zhou e Yan Sun (sete). Autor de correspondência: Qing-Zeng Yan (p. 1, rodapé).
- Afiliações (p. 1): (1) Purple Mountain Observatory, Chinese Academy of Sciences, 10 Yuanhua Road, Nanjing 210033, China — todos; (2) State Key Laboratory of Radio Astronomy and Technology, Purple Mountain Observatory, Chinese Academy of Sciences, mesmo endereço — todos menos Chen Wang (que tem só a afiliação 1).
- Identificador: arXiv:2612.07214v1 [astro-ph.GA]; carimbo lateral "4 Dec 2026" (p. 1). Registro do arXiv: "[v1] Fri, 4 Dec 2026 10:16:34 UTC (5,403 KB)"; única versão; enviado por Qing-Zeng Yan. DOI do arXiv: 10.48550/arXiv.2612.07214 (resolve para https://arxiv.org/abs/2612.07214; o registro diz "pending registration", mas o handle já resolve, conferido pela coordenação).
- Estágio: campo Comments do registro do arXiv: "Accepted for publication in ApJ". Sem Journal-ref nem DOI de revista. Busca na Crossref pelo título (27/12/2026) não achou a versão do ApJ.
- Folha de rosto do PDF (p. 1): "Draft version December 7, 2026", "Typeset using LATEX default style in AASTeX7.0.2", "(Dated: December 7, 2026)", "Submitted to ApJ". INCONSISTÊNCIA: data posterior ao envio ao arXiv (4/12) e "Submitted" contra "Accepted" do registro. Vale o registro do arXiv.
- Licença da versão do arXiv: licença não exclusiva de distribuição do arXiv 1.0 (http://arxiv.org/licenses/nonexclusive-distrib/1.0/) — não é licença aberta.
- Categoria: Astrophysics of Galaxies (astro-ph.GA).
- Palavras-chave (p. 1): Molecular clouds (1072); Astronomy data analysis (1858); Classification (1907); Astrostatistics (1882); Interstellar line emission (844).

### Resumo (p. 1)

- Base: "a catalog of 103,517 clouds from the Milky Way Imaging Scroll Painting (MWISP) survey".
- Classificação: Tipo 1 (só 12CO; 89,6%), Tipo 2 (12CO e 13CO; 10,1%), Tipo 3 (12CO, 13CO e C18O; 0,3%).
- Área angular, temperatura de excitação (Tex), dispersão de velocidade e fluxo mostram "a monotonic increase from Type 1 to Type 3 clouds".
- τ(13CO) é "comparable between Type 2 and Type 3 clouds, exhibiting weaker correlations with other cloud properties".
- O predomínio do Tipo 1 e o tamanho pequeno dessas nuvens "place important constraints on theories of cloud formation and evolution".
- Usando área e densidade volumétrica "as proxies for evolutionary trends", os autores "find evidence for the progressive decoupling of clumps (or cores) from their lower-density environments", refletida nas distribuições de largura de linha equivalente, separação de centroides e semelhança de perfis de linha. (Observação: o artigo não calcula densidade volumétrica nuvem a nuvem; o "proxy" de densidade é a sequência de traçadores 12CO → 13CO → C18O, de densidade crítica crescente, p. 11.)
- Incertezas relativas típicas: Tex ~11%, τ(13CO) ~38%, N(13CO) ~25%, τ(C18O) ~33%, N(C18O) ~25%.
- Massas derivadas do CO, incluindo distância e abundância: incerteza de "∼26% level, potentially limiting the accuracy of virial analyses".
- Autoavaliação: a classificação "provides an accurate characterization of Galactic molecular clouds and serves as a foundation for future studies" — atribuir aos autores.

### 1. Introdução (p. 1–2)

- Classificação como estratégia: estrelas (Baade 1944; Fuhrmann et al. 2017) e galáxias (Strateva et al. 2001; Lintott et al. 2008) (p. 1).
- Classificações anteriores de nuvens moleculares, todas como exemplos ("e.g."): morfologia — filamentares e não filamentares (Yuan et al. 2021; Neralwar et al. 2022); escala de massa — nuvens moleculares gigantes, GMCs (Solomon et al. 1987; Chevance et al. 2023); velocidade radial — nuvens de alta velocidade (Richter et al. 1999); ambiente galáctico — braços espirais, regiões entre braços, barras e centros de galáxias (Rosolowsky et al. 2021; Finn et al. 2024; Su et al. 2024); formação estelar — nuvens com formação de estrelas e quiescentes (Kainulainen et al. 2009; Demachi et al. 2024) (p. 1).
- A lacuna: esses esquemas "often focus on molecular clouds with particular or extreme properties, while a systematic classification applicable to the broader population of molecular clouds remains relatively limited" (p. 1).
- H2, principal constituinte, "lacks a permanent electric dipole moment because it is a symmetric homonuclear molecule", o que dificulta observá-lo no gás frio; CO e isotopólogos são usados como traçadores (revisão de Heyer & Dame 2015) (p. 2).
- Estudos antigos: amostras compiladas da literatura, viés para GMCs; identificação por inspeção visual ou contornos de temperatura de brilho (Cohen et al. 1980; Solomon et al. 1985); mesmo assim estabeleceram relações de escala (Larson 1981; Solomon et al. 1987), "suggesting that such relations are relatively robust against sample selection effects" (p. 2).
- Levantamentos de CO melhores (Heyer et al. 1998; Dame et al. 2001) motivaram algoritmos automáticos: Clumpfind (Williams et al. 1994), dendrogramas (Rosolowsky et al. 2008); aplicações (Brunt et al. 2003; Rice et al. 2016; Miville-Deschênes et al. 2017); distribuição galáctica (Dame et al. 2001; Jackson et al. 2006); dependência ambiental das relações de escala (Heyer et al. 2009) (p. 2).
- Catálogos em isotopólogos (Rathborne et al. 2009; Benedettini et al. 2021) e em transições de J alto (Colombo et al. 2019; Rigby et al. 2019; Duarte-Cabral et al. 2021); algoritmos SCIMES (Colombo et al. 2015), DBSCAN (Yan et al. 2022), DPConCFil (Jiang et al. 2025) para cubos posição–posição–velocidade (PPV) (p. 2).
- Catálogos dependem de sensibilidade, resolução e algoritmo (Yan et al. 2022; Rani et al. 2023), mas permitem estatística robusta (p. 2).
- O passo à frente: a DR1 do MWISP (J. Yang et al. 2026), com catálogo de 103.517 nuvens a partir de observações uniformes de vários isotopólogos: "wide sky coverage, high sensitivity, and moderate spatial resolution" (p. 2).

### 2. Dados de CO e amostras de nuvens (p. 2–5)

- DR1 do MWISP (J. Yang et al. 2026): 2.310 graus quadrados do plano galáctico norte, 9,75° ⩽ l ⩽ 229,75° e |b| ⩽ 5,25° (p. 2). Pelas contas do dossiê: 220° × 10,5° = 2.310 graus quadrados (bate); cerca de 5,6% do céu inteiro (41.253 graus quadrados).
- 12CO, 13CO e C18O observados simultaneamente; resolução angular ∼50″; resolução em velocidade ∼0,16 km s⁻¹ (p. 2 e 4).
- Ruído rms: 0,47 ± 0,05 K (12CO), 0,25 ± 0,03 K (13CO), 0,25 ± 0,03 K (C18O) (p. 4).
- Catálogo: bordas definidas pelo 12CO ("which traces the most extended cloud regions"); 13CO e C18O tratados como grumos e núcleos internos, respectivamente (p. 4).
- Identificação: estruturas conectadas independentes em cubos PPV, borda no limiar de 2σ; quatro critérios contra ruído (Yan et al. 2020): (1) tamanho projetado mínimo de 2 × 2 pixels, "approximately one beam"; (2) pelo menos três canais de velocidade; (3) pelo menos 16 voxels; (4) pico de pelo menos 5σ (p. 4).
- Atlas de cada nuvem (imagem composta da intensidade integrada, perfis de linha empilhados, mapas de Tex, profundidade óptica e densidade de coluna) no ScienceDB, DOI 10.57760/sciencedb.28684 (p. 4 e 11). O PDF traz também um "private link" anônimo para o repositório: NÃO publicar; citar só o DOI.
- Contagens: Tipo 1, 92.727; Tipo 2, 10.486; Tipo 3, 304; 89,6%, 10,1% e 0,3% (p. 4). Pelas contas do dossiê: soma 103.517 (bate); frações exatas 89,58%, 10,13% e 0,29%; Tipos 2 + 3 = 10.790, o número de nuvens "com 13CO" citado no resumo do artigo de dados.
- Ressalva central (p. 4–5): a classificação "is based on observations"; "may be affected by the detection limits of the observations"; técnicas de empilhamento (C. Wang et al. 2026) podem revelar emissão fraca demais para espectros individuais e mudar a classe de nuvens perto dos limites de detecção de 13CO e C18O, e portanto as frações; isso "unlikely to alter the overall picture", dada a grande diferença entre os tamanhos das amostras; como as frações mudariam com mais sensibilidade "remains to be determined through deeper observations".
- Esquema da Tabela 1: azul = só 12CO; verde = 12CO e 13CO; vermelho = as três linhas; área de cada região colorida proporcional à área mediana do isotopólogo correspondente (p. 3 e 5). Desenho: um ponto azul (Tipo 1); disco azul com miolo verde (Tipo 2); disco grande em degradê azul–verde com centro vermelho (Tipo 3).
- Coincidência dos ~7 arcmin²: as áreas medianas de 12CO no Tipo 1, 13CO no Tipo 2 e C18O no Tipo 3 são "all close to 7 arcmin2" (p. 5).

Tabela 1 (p. 3) — medianas e intervalo 1σ (16º a 84º percentis), Tipos 1, 2 e 3:

- Área angular 12CO (arcmin²): 7,00 (+11,25/−3,75); 38,25 (+125,00/−26,75); 313,12 (+2614,83/−263,37).
- Temperatura de brilho 12CO (K; média por nuvem, mediana das médias): 1,48 (+0,21/−0,17); 2,05 (+0,47/−0,30); 2,99 (+1,00/−0,64).
- Dispersão de velocidade 12CO (km s⁻¹): 0,40 (+0,29/−0,15); 0,77 (+0,56/−0,29); 1,28 (+1,08/−0,52).
- Fluxo 12CO (K km s⁻¹ arcmin²): 6,80 (+17,86/−4,42); 107,00 (+421,98/−79,92); 2039,52 (+16351,17/−1742,15).
- Área angular 13CO (arcmin²): —; 7,00 (+21,25/−4,00); 131,12 (+869,03/−107,77).
- Temperatura de brilho 13CO (K): —; 0,84 (+0,18/−0,12); 1,34 (+0,38/−0,28).
- Dispersão de velocidade 13CO (km s⁻¹): —; 0,39 (+0,38/−0,16); 0,94 (+1,02/−0,40).
- Fluxo 13CO (K km s⁻¹ arcmin²): —; 4,29 (+17,99/−2,98); 241,70 (+1330,70/−195,46).
- Área angular C18O (arcmin²): —; —; 7,00 (+21,25/−4,25).
- Temperatura de brilho C18O (K): —; —; 0,76 (+0,11/−0,08).
- Dispersão de velocidade C18O (km s⁻¹): —; —; 0,37 (+0,49/−0,16).
- Fluxo C18O (K km s⁻¹ arcmin²): —; —; 3,27 (+11,72/−2,16).
- Pelas contas do dossiê: o fluxo mediano de 12CO do Tipo 3 é ~300 vezes o do Tipo 1; a área mediana, ~45 vezes.

Tabela 2 (p. 4) — mínimos e máximos [mín., máx.], Tipos 1, 2 e 3:

- Área angular 12CO (arcmin²): [1,00; 1522,00]; [2,00; 55861,25]; [7,25; 40544,50]. A maior nuvem em área é do Tipo 2, não do Tipo 3: o crescimento "do Tipo 1 ao Tipo 3" vale para medianas e distribuições, não para cada nuvem.
- Temperatura de brilho 12CO (K): [0,52; 3,10]; [0,84; 5,96]; [1,78; 7,68].
- Dispersão de velocidade 12CO (km s⁻¹): [0,07; 6,76]; [0,14; 12,33]; [0,32; 20,52].
- Fluxo 12CO (K km s⁻¹ arcmin²): [0,44; 2147,91]; [1,91; 289704,93]; [23,38; 460395,72].
- Área angular 13CO (arcmin²): —; [1,00; 12207,00]; [3,50; 20303,00].
- Temperatura de brilho 13CO (K): —; [0,28; 2,14]; [0,76; 2,88].
- Dispersão de velocidade 13CO (km s⁻¹): —; [0,09; 11,73]; [0,20; 20,82].
- Fluxo 13CO (K km s⁻¹ arcmin²): —; [0,23; 11724,85]; [5,77; 56631,55].
- Área angular C18O (arcmin²): —; —; [1,50; 1354,25].
- Temperatura de brilho C18O (K): —; —; [0,40; 1,16].
- Dispersão de velocidade C18O (km s⁻¹): —; —; [0,12; 16,80].
- Fluxo C18O (K km s⁻¹ arcmin²): —; —; [0,41; 920,85].

Desvios-padrão impressos nas legendas internas da Figura 1 (p. 5): área 21,48, 689,87 e 4621,25 arcmin²; temperatura de brilho 0,21, 0,45 e 0,84 K; dispersão de velocidade 0,29, 0,57 e 1,55 km s⁻¹; fluxo 41,85, 3413,27 e 48750,24 K km s⁻¹ arcmin².

### 3. Propriedades das nuvens (p. 5–11)

- Para o Tipo 1, a ausência de 13CO e C18O impede estimar profundidade óptica e densidade de coluna. Análise baseada em médias por nuvem, salvo indicação; análise por pixel na seção 5.7 (p. 5–6).

3.1 Propriedades observacionais (p. 6)

- As medianas das quatro propriedades (temperatura de brilho, área, dispersão de velocidade, fluxo) "increase systematically from Type 1 to Type 3 clouds" (p. 6).
- Razões de área entre isotopólogos "consistent with the hierarchical structure illustrated schematically in Table 1" (p. 6).
- Sem distâncias confiáveis para toda a amostra, usam área angular. Pela distribuição nos planos VLSR e l–b (Yuan & Yang 2025), "most Type 3 clouds appear to be local rather than distant"; apoiado por distâncias cinemáticas calculadas como em Reid et al. (2019), "without assuming a spiral-arm association"; as áreas físicas "exhibit trends similar to those of the angular area distributions" (p. 6). (O texto começa com "n the absence", erro de digitação da fonte.)

3.2 Temperatura de excitação (p. 6–7)

- Tex pode ser derivada aproximadamente de linhas opticamente espessas como 12CO (J = 1 → 0); estudos anteriores: Roman-Duval et al. 2010; Sun et al. 2024b (p. 6).
- Procedimento de Pineda et al. (2008), desprezando o preenchimento do feixe. Equação 1: Tex = 5,5 K / ln{1 + 5,5 K/[Tmax(12CO) + 0,82]}, com Tmax(12CO) a temperatura de brilho de pico do 12CO, em kelvin (p. 6).
- Nuvens de exemplo (Figura 3) com áreas próximas das medianas de cada tipo. De Tipo 1 a Tipo 3, Tex "increases significantly, accompanied by a broadening of its distribution"; "no obvious systematic differences in Tex among Galactic regions" (p. 6).
- Medianas de Tex (Tabela 3, p. 11): 4,70 (+0,29/−0,23), 5,52 (+0,61/−0,40) e 6,92 (+1,23/−0,83) K; desvios-padrão 0,29, 0,59 e 1,07 K (Figura 4, p. 7).
- Fusão de nuvens: num cenário simples, a coalescência de nuvens pequenas aumenta a escala espacial "but does not necessarily lead to higher excitation temperatures. Therefore, the observed increase in excitation temperature suggests that additional physical processes are required to explain this trend" (p. 6–7).
- Figura 4: faixas de latitude |b| ≤ 1,0°; 1,0° < |b| ≤ 2,0°; 2,0° < |b| ≤ 3,0°; 3,0° < |b| ≤ 4,0°; 4,0° < |b| ≤ 5,25°; longitude: Galáxia interna (l ≤ 90°) e externa (l > 90°) (p. 7).

3.3 Profundidade óptica (p. 8–9)

- Profundidade óptica acoplada a Tex; não se determina com uma só linha; usa-se a linha espessa para Tex e aplica-se à mais fina sob equilíbrio termodinâmico local (LTE) (p. 8–9).
- 3.3.1 τ(13CO): estudada em regiões isoladas (Shimajiri et al. 2014; Benedettini et al. 2021), em geral baixa; "a systematic characterization based on a large, homogeneous sample is still lacking" (p. 9). Propriedades de isotopólogos caracterizam só a região onde o isotopólogo é detectado, "rather than the entire cloud" (p. 9).
- LTE: 12CO e 13CO com a mesma Tex. Equação 2: τ(13CO) = −ln[1 − (Tmb(13CO)/5,29) / (1/(e^(5,29/Tex) − 1) − 0,17)], com Tmb(13CO) em geral o pico do espectro de 13CO (p. 9).
- τ(13CO) "generally low, with localized regions of enhanced optical depth"; Tipo 3 com valores "marginally higher" que o Tipo 2, distribuições "broadly comparable" (p. 9). Medianas: 0,29 (+0,09/−0,06) e 0,32 (+0,07/−0,05) (Tabela 3, p. 11); desvios-padrão 0,09 e 0,07 (Figura 6, p. 8).
- 3.3.2 τ(C18O): útil pela baixa profundidade óptica (Shimajiri et al. 2014) e por sondar regiões densas com formação estelar (Goldsmith et al. 1997). Depleção molecular em ambientes muito densos (Kramer et al. 1999; Cosentino et al. 2026), significativa a extinções visuais AV ≳ 15 mag (Lada et al. 1994); "by comparison, 13CO is more susceptible to depletion", significativa a AV ≳ 3–5 mag (Lada et al. 1994) (p. 9).
- Supondo fator de preenchimento unitário e LTE, Tex(C18O) = Tex(12CO). Equação 3: τ(C18O) = −ln[1 − (Tmax(C18O)/5,27) / (1/(e^(5,27/Tex) − 1) − 0,16)] (C. Wang et al. 2023) (p. 9).
- Na nuvem 41430 (Figura 7) e no conjunto do Tipo 3 (Figura 8): região de C18O mais compacta que a de 13CO e com profundidade óptica média menor, "consistent with C18O being the most optically thin of the three CO isotopologues" (p. 9). Mediana τ(C18O) = 0,11 (+0,04/−0,04); desvio-padrão 0,05 (Tabela 3; Figura 8).

3.4 Densidade de coluna (p. 9–10)

- Usam diretamente N(13CO), sem converter para N(H2), porque a conversão exige premissas sobre abundância de CO e calibração (Goodman et al. 2009; Ripple et al. 2013) (p. 9).
- Equação 4 (sem aproximação de linha fina; Bourke et al. 1997): N(13CO) = 2,42 × 10¹⁴ × (Tex + 0,88)/(1 − e^(−5,29/Tex)) × ∫τv(13CO) dv cm⁻², com τv calculado canal a canal pela Equação 2 (p. 9).
- N(13CO) do Tipo 3 "significantly higher" que a do Tipo 2. Medianas: (6,24 +4,28/−2,17) × 10¹⁴ e (2,06 +1,53/−0,72) × 10¹⁵ cm⁻² (Tabela 3); desvios-padrão 4,14 × 10¹⁴ e 1,42 × 10¹⁵ (Figura 6). Pelas contas do dossiê, a mediana do Tipo 3 é 3,3 vezes a do Tipo 2.
- Incertezas de N(13CO) por propagação de erros, sem os sistemáticos do LTE, "which may dominate the total uncertainty"; exemplos: Ripple et al. (2013), mudança de 5 K em Tex induz erro relativo de ∼30% em N(13CO); Heyer et al. (2009), 10%–40% associados ao LTE (p. 10).
- Equação 5: N(C18O) = 2,42 × 10¹⁴ × (Tex + 0,88)/(1 − e^(−5,27/Tex)) × ∫τv(C18O) dv cm⁻² (C. Wang et al. 2023) (p. 10).
- N(C18O) "substantially lower" que N(13CO); razão N(C18O)/N(13CO) "about 0.2" (p. 10). Mediana N(C18O) = (5,00 +3,07/−1,71) × 10¹⁴ cm⁻² (Tabela 3); desvio-padrão 2,91 × 10¹⁴ (Figura 8). Pelas contas do dossiê, a razão entre as medianas do Tipo 3 é 0,24 (compatível com "about 0.2"; a fonte não diz se o 0,2 é razão de medianas ou mediana de razões).
- Tabela 3 (p. 11): Tex 4,70 (+0,29/−0,23), 5,52 (+0,61/−0,40), 6,92 (+1,23/−0,83) K; τ(13CO) —, 0,29 (+0,09/−0,06), 0,32 (+0,07/−0,05); N(13CO) —, (6,24 +4,28/−2,17) × 10¹⁴, (2,06 +1,53/−0,72) × 10¹⁵ cm⁻²; τ(C18O) —, —, 0,11 (+0,04/−0,04); N(C18O) —, —, (5,00 +3,07/−1,71) × 10¹⁴ cm⁻². Medianas e intervalos 16º–84º percentis.
- Dados completos das 103.517 nuvens, com a tabela legível por máquina, no ScienceDB (DOI 10.57760/sciencedb.28684) (p. 10–11).

### 4. Grumos e núcleos (p. 11–13)

- Densidades críticas efetivas (Yan et al. 2019a): ∼10², 10³ e 10⁴ cm⁻³ para 12CO, 13CO e C18O; por isso 13CO e C18O são "tracers of progressively denser gas"; as nuvens do Tipo 3 são "an ideal sample for this analysis" (p. 11). A conclusão (p. 21) confirma que as três comparações (largura de linha, deslocamento de centroide e semelhança de perfil) são "in Type 3 clouds".
- 4.1 Largura de linha equivalente (p. 12): espectros de CO frequentemente não gaussianos; ΔVequivalent = largura de um retângulo com altura igual ao pico e área igual à intensidade integrada do espectro médio da nuvem. O 13CO "shows a strong correlation" com o 12CO; o C18O tem "substantial scatter", em parte pela menor razão sinal-ruído, mas "SNR alone cannot fully explain the large dispersion of C18O"; algumas nuvens grandes, como a nuvem gigante de Maddalena (Maddalena & Thaddeus 1985), "indeed contain small amounts of C18O gas". O 13CO "appears to inherit much of the velocity structure of the lower-density component, whereas the formation of C18O gas may follow a different path". Distâncias de Kolmogorov–Smirnov: DKS = 0,286 (13CO) e 0,776 (C18O) (p. 11–12).
- 4.2 Deslocamento de centroide (p. 12): definem "eccentricity" como o deslocamento entre os centroides do 12CO e dos grumos e núcleos associados (centroides ponderados pela intensidade em coordenadas galácticas; Apêndice B). Núcleos de C18O excluídos pela baixa razão sinal-ruído. A "excentricidade" dos grumos de 13CO tem relação linear com o tamanho angular em espaço logarítmico; deslocamentos maiores em nuvens maiores "suggest that clumps and cores are generally not centrally concentrated within the parent molecular cloud", indicando distribuição "more complex than expected in a simple, centrally concentrated collapse scenario". "This may be consistent with global hierarchical collapse (GHC; E. Vázquez-Semadeni et al. 2019)", com colapsos não homólogos em escalas diferentes: os de menor escala começam depois mas são mais rápidos (p. 12). ATENÇÃO: "eccentricity" aqui é distância em minutos de arco, não excentricidade geométrica. O resumo chama a mesma coisa de "centroid separation", e a conclusão, de "centroid offset". O texto também tem o erro de digitação "ndicating".
- 4.3 Semelhança de perfis (p. 13): métrica nova, Channel-wise Windowed Spectral Similarity (CWSS), janela de 2 km s⁻¹ (raio de 1 km s⁻¹); perfis de referência: 12CO para o 13CO e 13CO para o C18O. Resultados: índices do C18O "systematically lower" que os do 13CO, sugerindo "a systematic change in spectral structure with increasing gas density"; os índices de ambos caem com a área. Junto com os deslocamentos de centroide, "these trends suggest that clumps and cores become progressively more spatially and kinematically distinct from the surrounding lower-density material in larger clouds" (p. 13).
- Ajustes da Figura 10(b) (p. 12): y = 5,07x^−0,096 (13CO) e y = 6,62x^−0,342 (C18O). A legenda diz que o índice do C18O "decreases more rapidly with increasing area".

### 5. Discussão (p. 13–20)

5.1 Incertezas de medida (p. 13–14)

- Propagação de erros padrão, por derivadas parciais em relação às temperaturas de brilho (Apêndice A). Incertezas de área, dispersão de velocidade e fluxo de 12CO tiradas de J. Yang et al. (2026) (p. 13).
- Exemplo: nuvem 70793 (Tipo 3), "which has a relatively large angular area" (Figuras 11 e 12). Em espaço logarítmico, incertezas relativas e absolutas com correlação aproximadamente linear com os parâmetros, sugerindo leis de potência. No extremo baixo, incerteza relativa de τ(13CO) e N(13CO) "about 40%"; a incerteza absoluta de Tex é próxima da incerteza da temperatura de brilho, ∼0,5 K, "only about 10% at the low end" (p. 13). Ajustes da Figura 11: y = 0,69x^−1,16 (Tex), y = 0,15x^−0,52 (τ(13CO)), y = (7,33e+07)x^−0,58 (N(13CO)) (p. 14). Lido no gráfico: no extremo baixo de N(13CO), alguns pixels chegam a ~0,5–0,6 de incerteza relativa.
- Medianas, entre nuvens, das incertezas relativas médias: 11% Tex (todas as nuvens), 38% τ(13CO) (Tipos 2 e 3), 25% N(13CO) (Tipos 2 e 3), 33% τ(C18O) (Tipo 3), 25% N(C18O) (Tipo 3) (p. 13).
- Simulações tridimensionais simplificadas de Park & Hong (1995): incerteza de N(13CO) pelo LTE de ∼13%, menor que os valores deste trabalho, indicando que outras fontes de erro, como as de medida, pesam na prática (p. 13).
- Fator de preenchimento do feixe (método de Yan et al. 2021, aplicado a mapas bidimensionais de intensidade integrada, extrapolando para escala de suavização zero): ∼0,7, 0,8 e 0,9 para os Tipos 1, 2 e 3; aproximado como 20% de incerteza na temperatura de brilho (p. 13).
- Monte Carlo com 20% de incerteza na temperatura de brilho, temperaturas típicas de 2,19 K (12CO) e 0,95 K (13CO) (J. Yang et al. 2026), espectro típico com dispersão de 0,35 km s⁻¹ (mediana dos grumos de 13CO) em 15 canais: incertezas de ~10% (Tex), 50% (τ) e 10% (N) (p. 13–14).
- As incertezas relatadas incluem só erros de medida; as distribuições são menos confiáveis nos extremos baixos; não incluem afastamentos do LTE, variações de abundância nem incerteza do preenchimento do feixe: "they should be regarded as lower limits to the total uncertainties" (p. 14).

5.2 Massa (p. 14–15)

- Equação 6: M = (μ mH2 / X(13CO)) d² Σi Ni(13CO) dΩ, com d a distância, μ ≈ 1,36 (correção do hélio), X(13CO) ≡ N(13CO)/N(H2) a abundância (Shetty et al. 2011), dΩ a área angular de cada pixel (p. 14).
- Quatro fontes de incerteza: distância, N(13CO) total, abundância X(13CO) e preenchimento do feixe. 5% na distância (Yan et al. 2019b; Zucker et al. 2020) → 10% em d² (p. 14). Incerteza relativa de N(13CO) total cai com o número de pixels, mediana ∼3% (Figura 13, Tipo 2) (p. 14–15).
- Abundância: dispersão da razão de fluxos 13CO/12CO nas nuvens do Tipo 2 como proxy; média 0,25 e desvio-padrão 0,06, com o 12CO medido na mesma abertura do 13CO; incerteza estimada ∼24% em X(13CO), comparável à do fator de conversão 12CO–H2, "typically estimated to be of order 30%" (Bolatto et al. 2013) (p. 15).
- Preenchimento do feixe: 20% de incerteza → 10% por pixel na densidade de coluna; supondo erros não correlacionados, cai como 1/√N; nuvem do Tipo 2 de tamanho mediano, 38,25 arcmin² (153 pixels): ∼1% na coluna total. Se os erros forem sistemáticos, o impacto pode ser maior (p. 15).
- Total: "approximately 26%", dominado por distância e abundância; limite inferior; importante para parâmetros viriais (Kauffmann et al. 2013), "where a 26% uncertainty can blur the distinction between gravitationally bound and unbound clouds" (p. 15). Pelas contas do dossiê: √(10² + 24² + 3² + 1²) ≈ 26,2% (bate).
- Pelas contas do dossiê: 153 pixels × 0,25 arcmin² = 38,25 arcmin², coerente com pixel de 30″ (tamanho de pixel citado no resumo do artigo de dados, não neste artigo); e o mínimo de 1,00 arcmin² do Tipo 1 (Tabela 2) equivale aos 2 × 2 pixels do critério de detecção. Os 7 arcmin² equivalem a 28 pixels.

5.3 Sensibilidade (p. 15–16)

- Com ruído de 0,2 K (12CO) e 0,1 K (13CO), "an improvement in sensitivity by a factor of ∼2.5" (p. 15). Pelas contas do dossiê: 0,47/0,2 = 2,35 e 0,25/0,1 = 2,5.
- Redução de "approximately 50% for the excitation temperature and column density, and about 70% for the optical depth" (p. 15).
- Figura 14 (p. 16): ruído atual (0,47; 0,25 K) → incertezas relativas 0,10 (Tex), 0,64 (τ(13CO)), 0,22 (N(13CO)), 0,26 (massa); ruído menor (0,2; 0,1 K) → 0,04, 0,19, 0,11 e 0,26. Pelas contas do dossiê: quedas de 60%, 70% e 50%; massa inalterada. INCONSISTÊNCIA: o texto diz ~50% para Tex, o gráfico dá 60%; a legenda fala em "twice the sensitivity", o texto e a conclusão em ∼2,5.
- Massa pouco sensível ao ruído (153 pixels; coluna total com incerteza ~10 vezes menor que a de um pixel, talvez um pouco maior na prática por incertezas não uniformes); para melhorar a massa, "greater efforts should be directed toward more precise distance measurements (particularly for distant clouds) and better constraints on CO abundance" (p. 15–16).

5.4 Temperatura de excitação (p. 16)

- A temperatura é traçadora e reguladora de processos físicos e químicos; o censo de 103.517 nuvens permite caracterização estatística sistemática (p. 16).
- Tex cresce à medida que o gás fica mais denso e mais isotopólogos são detectados, com dispersão maior; na distribuição de Tex de pico (Figura 15), "Tex reaches values up to ∼40 K in Type 3 clouds" (p. 16). Medianas da Tex de pico: 6,07 (desvio 0,96), 9,62 (2,78) e 16,31 (7,81) K (Figura 15, p. 17). A fonte não define explicitamente "peak Tex"; pela Equação 1, deve ser a Tex do pixel de maior Tmax(12CO) de cada nuvem (inferência do dossiê, não confirmada).
- Sem variação sistemática no plano l–b; distribuições semelhantes em latitude e entre Galáxia interna e externa (p. 16).
- Efeito do tamanho do feixe: espectros de 12CO e 13CO de cada pixel suavizados pela média com os quatro vizinhos mais próximos (imitando resolução pior): Tex "slightly lower"; τ(13CO) também cai (Figura 16, nuvem 41430) (p. 16–17).

5.5 Correlações (p. 16–18)

- Coeficientes de Pearson (em espaço logarítmico) para os Tipos 2 e 3: fluxo e área "strongly correlated"; "the optical depth shows no clear correlation with other measured properties, apart from a weak correlation with column density", reflexo de τ(13CO) variar pouco do Tipo 2 ao Tipo 3 (p. 16).
- Correlações fracas entre densidade de coluna média e escalas da nuvem (área, fluxo) sugerem dependência fraca do tamanho, "broadly consistent with the surface density relation reported by R. B. Larson (1981)". "In contrast, the peak column density shows a stronger correlation with cloud scales" (não mostrado em figura nem tabela). A coluna média tem relação mais estreita com Tex. Nuvens com coluna de pico maior devem ter gás mais concentrado no centro, perfis radiais mais íngremes. "Detailed investigations of the Larson relations using accurate distance measurements will be presented in a separate work" (p. 17).
- Matriz da Figura 17 (p. 18), Tipo 2 / Tipo 3: Tmb de pico × área 0,31 / 0,29; Tmb × σv 0,19 / 0,24; área × σv 0,55 / 0,62; Tmb × fluxo 0,46 / 0,41; área × fluxo 0,96 / 0,98; σv × fluxo 0,66 / 0,68; Tmb × ⟨Tex⟩ 0,84 / 0,73; área × ⟨Tex⟩ 0,19 / 0,01; σv × ⟨Tex⟩ 0,06 / −0,10; fluxo × ⟨Tex⟩ 0,36 / 0,16; ⟨τ(13CO)⟩ com Tmb, área, σv, fluxo e ⟨Tex⟩: −0,44, −0,34, −0,15, −0,38, −0,34 / −0,58, −0,35, −0,30, −0,44, −0,47; ⟨N(13CO)⟩ com Tmb, área, σv, fluxo, ⟨Tex⟩ e ⟨τ⟩: 0,57, 0,08, 0,33, 0,27, 0,57, 0,25 / 0,65, −0,23, 0,05, −0,05, 0,74, −0,20. INCONSISTÊNCIA: o texto diz que τ não tem correlação clara salvo uma fraca com a coluna, mas a matriz mostra coeficientes de −0,44/−0,58 com o brilho de pico e −0,34/−0,47 com Tex, maiores em módulo que os com a coluna (0,25/−0,20).
- Figura 18 (p. 18): intensidade integrada de pico de 12CO e dispersão de velocidade no mesmo pixel "positively correlated" e com "systematic shift from Type 1 to Type 3"; os autores concluem: "regions with higher excitation temperatures are associated with larger velocity dispersion" (p. 18) — o gráfico mostra intensidade integrada de pico, não Tex: interpretação dos autores.

5.6 Dois métodos para N(13CO) (p. 18–19)

- Equação 7 (aproximação de linha opticamente fina; C. Wang et al. 2023): N(13CO) = 2,42 × 10¹⁴ × [τ(13CO)/(1 − e^−τ(13CO))] × [(1 + 0,88/Tex)/(1 − e^(−5,29/Tex))] × ∫Tmb(13CO) dv cm⁻², com τ da Equação 2 (um fator de correção único aplicado à intensidade integrada, em vez do cálculo canal a canal da Equação 4) (p. 18).
- Na nuvem 70793, a aproximação dá colunas "systematically lower ... by approximately 34%", acima da incerteza estatística típica de ∼25%: "the optically thin assumption may introduce a non-negligible bias in N(13CO) for individual clouds" (p. 18–19). Incertezas quase inalteradas (Figura 19).

5.7 Estatística por pixel (p. 19)

- Distribuições por pixel (Figura 20) têm faixa dinâmica maior; tendência do Tipo 1 ao Tipo 3 "remains evident"; picos menos separados, provavelmente pela mistura de regiões de condições diferentes; distribuições distintas pela distância K–S, mas "broadly consistent statistical trends" (p. 19).
- Figura 20 (p. 20), por pixel: Tex 4,68 (desvio 0,82; DKS 0,24), 5,39 (1,64; 0,30), 6,38 (2,84; 0,37) K; τ(13CO) 0,26 (0,13; 0,23) e 0,26 (0,16; 0,38); N(13CO) 5,94 × 10¹⁴ (1,19 × 10¹⁵; 0,25) e 1,17 × 10¹⁵ (4,34 × 10¹⁵; 0,43) cm⁻².
- Procedimentos de análise também importam: C. Wang et al. (2023) viram grande dispersão no extremo de baixo fluxo da relação entre fluxos de 12CO e 13CO e a atribuíram à sensibilidade; flutuações de linha de base também podem contribuir; avaliação completa das incertezas dependentes do algoritmo "is beyond the scope of this study. We defer a detailed investigation to future work" (p. 19).

5.8 Pistas para formação e evolução (p. 19–20)

- "The absence of a direct age indicator for molecular clouds has led to different scenarios for cloud formation and evolution, including bottom-up, top-down, and transient-cloud models (e.g., C. L. Dobbs et al. 2014)." A sequência evolutiva "remains uncertain", mas as frações "provide basic constraints on possible scenarios" (p. 19).
- Tipo 1: as mais numerosas e em geral as menores; distribuição espacial relativamente uniforme (Yuan & Yang 2025); "Any cloud formation and evolution model should be able to account for the prevalence of this population" (p. 19).
- Tipos 2 e 3: frações e propriedades de grumos e núcleos devem ser coerentes com o quadro evolutivo proposto. Nuvens com C18O são só ∼0,3% do total, "indicating that clouds containing star formation activity (e.g., T. Onishi et al. 1998; J. Hatchell et al. 2005) represent only a small fraction of the overall molecular cloud population" (p. 19). O artigo não mede formação estelar: a ligação C18O–formação estelar vem das referências.
- Coincidência dos ~7 arcmin² "for the emerging emission"; "This feature may arise from the finite telescope beam size or limited spatial resolution". Teste preliminar com o FUGIN (Umemoto et al. 2017) na mesma região do terceiro quadrante galáctico: 1.788 nuvens do Tipo 1 do FUGIN (com base no 12CO do FUGIN), 274 associadas a nuvens do Tipo 1 do MWISP; mediana de área dessas 274: 1,3 arcmin², "significantly lower than 7 arcmin2". A distribuição de tamanhos angulares "may largely depend on the spatial resolution" (Chevance et al. 2020); amostras do mesmo cubo e do mesmo algoritmo devem refletir as distribuições relativas entre tipos (Smullen et al. 2020; Yan et al. 2022), como as relações de escala (p. 20).

### 6. Conclusão (p. 20–21)

- Censo sistemático de 103.517 nuvens; propriedades e incertezas sob LTE; médias por nuvem revelam tendências; "This uniform dataset provides a statistical foundation for studies of molecular cloud formation and evolution, clump and core development, and star formation" (p. 20).
- Item 1: Tipo 1 com tamanhos angulares pequenos e brilho baixo; Tipo 3 com extensões maiores e temperaturas de brilho mais altas (p. 20–21).
- Item 2: isotopólogos adicionais traçam componentes de gás progressivamente mais densos; aumentos sistemáticos de área, brilho médio, dispersão de velocidade, fluxo de CO e densidade de coluna; τ(13CO) "only a slight increase" do Tipo 2 ao Tipo 3; médias por nuvem, com estrutura interna de profundidade óptica muito variável (p. 21).
- Item 3: frações "(Type 1:Type 2:Type 3 ≈ 90:10:0.3)" e relações entre propriedades "should be reproducible once observational conditions are properly taken into account"; coluna média pouco sensível ao tamanho; nuvens com coluna de pico maior, estruturas mais concentradas (p. 21).
- Item 4: transição estrutural sistemática rumo a regiões mais densas (redação truncada: "12CO and C18Ogas exhibits" — não citar entre aspas); em nuvens do Tipo 3, grumos e núcleos "increasingly distinct" do gás menos denso; semelhança cai e deslocamento cresce "toward larger, more evolved clouds" (p. 21) — "more evolved" é premissa dos autores (área como proxy de evolução).
- Item 5: incertezas 11%, 38%, 25%, 33% e 25%; limites inferiores; massa com "a lower-limit uncertainty of ∼26%" (p. 21).
- Item 6: ganho de ∼2,5 em sensibilidade reduziria ~50% (Tex e coluna) e ~70% (profundidade óptica); massa limitada por distância e abundância (p. 21).

### Agradecimentos, instrumentos e programas (p. 21)

- MWISP: "a multi-line survey in 12CO/13CO/C18O along the northern Galactic plane with the PMO-13.7m telescope"; agradecimento à equipe do telescópio PMO-13.7m (p. 21).
- Financiamento: National SKA Program of China (2025SKA0140100); MWISP: National Key R&D Program of China (2023YFA1608000 e 2017YFA0402701) e CAS Key Research Program of Frontier Sciences (QYZDJ-SSW-SLH047); C. Wang: National Natural Science Foundation of China (12563004) (p. 21).
- Instrumento: PMO-13.7m telescope. Software: Astropy (Astropy Collaboration et al. 2013), SciPy (Virtanen et al. 2020) (p. 21).

### Apêndices (p. 22–24)

- A (p. 22–23): fórmulas de propagação de incerteza de Tex (A1–A2), τ(13CO) (A3–A5), N(13CO) (A6–A8), τ(C18O) (A9–A11) e N(C18O) (A12–A14); só componentes propagados da temperatura de brilho; aproximação unidimensional (mesma variância em todos os canais).
- B (p. 23): centroide como média de l e b ponderada pela intensidade integrada (B15–B16); distância entre centroides Δ = √[(l₁ − l₂)² + (b₁ − b₂)²], válida porque a região fica perto do plano galáctico (B17).
- C (p. 24): CWSS. (1) Para cada canal vᵢ, vetor (Lᵢ, Rᵢ) com a intensidade integrada no 1 km s⁻¹ anterior e no posterior (~5 canais); (2) normalização pelo maior dos dois; (3) dissimilaridade por canal sᵢ = máximo das diferenças absolutas entre os vetores normalizados dos dois perfis; (4) S = raiz da média quadrática de sᵢ; fração de concordância f = fração de canais com sᵢ < 0,25 (limiar ~1σ abaixo da média de s para vetores aleatórios); CWSS = f/S. "Modest variations in the window size do not significantly affect the results."

### Contexto do levantamento, do artigo de dados (registro do arXiv e Crossref; não está no PDF lido)

- "The Milky Way Imaging Scroll Painting Survey: Data Release 1", Ji Yang, Qing-Zeng Yan e outros (35 nomes no registro do arXiv), The Astrophysical Journal Supplement Series, 282, 65 (2026), DOI 10.3847/1538-4365/ae29e7; arXiv:2512.08260 (v1 9/12/2025; v2 11/12/2025); licença CC BY 4.0 segundo a Crossref.
- Resumo desse registro: mapeamento nas linhas J=(1−0) de 12CO, 13CO e C18O do plano galáctico norte "during 2011-2022"; PMO 13.7 m; resolução ~50″ e 0,16 km/s "at 115 GHz"; células de 30′ × 30′ mapeadas em modo On-The-Fly (OTF); pixel de 30″; ruído mediano 0,47, 0,25 e 0,25 K; sensibilidade 3σ equivalente em luminosidade de 12CO ≈ 0,23 K km/s, "making MWISP the most sensitive survey of its kind" (afirmação dos autores); cerca de 3,33 × 10⁷ espectros por linha; catálogo construído com o algoritmo DBSCAN no cubo de 12CO: 103.517 nuvens, "10,790 of which exhibit 13CO emission and 304 of which show C18O emission"; fluxo total de 12CO de 7,69 ± 0,38 × 10⁷ K km/s arcmin², 82% capturado pelo DBSCAN.

## 3. Citações possíveis (original, com página)

1. "we propose a three-type cloud classification" (p. 1)
2. "Angular area, excitation temperature (Tex), velocity dispersion, and flux all show a monotonic increase from Type 1 to Type 3 clouds." (p. 1)
3. "The predominance of Type 1 clouds and their small sizes place important constraints on theories of cloud formation and evolution." (p. 1)
4. "we find evidence for the progressive decoupling of clumps (or cores) from their lower-density environments" (p. 1) — a condição é "Using cloud area and volume density as proxies for evolutionary trends"; não cortar.
5. "molecular cloud masses derived from CO emission are uncertain at the ∼26% level, potentially limiting the accuracy of virial analyses." (p. 1)
6. "Classification is a fundamental strategy for understanding astronomical systems" (p. 1)
7. "a systematic classification applicable to the broader population of molecular clouds remains relatively limited." (p. 1)
8. "Molecular hydrogen (H2), the primary constituent of molecular clouds, lacks a permanent electric dipole moment because it is a symmetric homonuclear molecule" (p. 2)
9. "This classification is based on observations, and our primary aim is to investigate whether different types of molecular clouds exhibit systematic trends." (p. 4)
10. "The classification may be affected by the detection limits of the observations." (p. 4)
11. "How the relative fractions would change with increased sensitivity in all three isotopologue lines remains to be determined through deeper observations." (p. 5)
12. "most Type 3 clouds appear to be local rather than distant." (p. 6)
13. "the observed increase in excitation temperature suggests that additional physical processes are required to explain this trend." (p. 7)
14. "The 13CO gas appears to inherit much of the velocity structure of the lower-density component, whereas the formation of C18O gas may follow a different path." (p. 12)
15. "This may be consistent with global hierarchical collapse" (p. 12) — hipótese compatível, não conclusão.
16. "clumps and cores become progressively more spatially and kinematically distinct from the surrounding lower-density material in larger clouds." (p. 13)
17. "Therefore, they should be regarded as lower limits to the total uncertainties." (p. 14)
18. "a 26% uncertainty can blur the distinction between gravitationally bound and unbound clouds." (p. 15)
19. "greater efforts should be directed toward more precise distance measurements (particularly for distant clouds) and better constraints on CO abundance." (p. 16)
20. "the optically thin assumption may introduce a non-negligible bias in N(13CO) for individual clouds." (p. 19)
21. "The absence of a direct age indicator for molecular clouds has led to different scenarios for cloud formation and evolution" (p. 19)
22. "Although the evolutionary sequence of molecular clouds remains uncertain, the observed number fractions of different cloud types provide basic constraints on possible scenarios." (p. 19)
23. "Any cloud formation and evolution model should be able to account for the prevalence of this population." (p. 19)
24. "This feature may arise from the finite telescope beam size or limited spatial resolution." (p. 20)
25. "This uniform dataset provides a statistical foundation for studies of molecular cloud formation and evolution, clump and core development, and star formation." (p. 20)
26. "This three-type classification, together with the corresponding statistics, provides an accurate characterization of Galactic molecular clouds" (p. 1) — autoavaliação; sempre atribuir.

Não citar entre aspas o item 4 da conclusão (redação truncada, p. 21). Na frase dos ~0,3% (p. 19), o trecho entre parênteses é de referências; se cortar, indicar o corte e manter "indicating" atribuído aos autores.

## 4. Ressalvas e limitações declaradas pela fonte

- A classificação depende dos limites de detecção: "Tipo 1" significa "só 12CO detectado com esta sensibilidade", não ausência de 13CO; empilhamento pode reclassificar nuvens perto do limite; frações com observações mais profundas "remains to be determined" (p. 4–5).
- Área angular, não física, por falta de distâncias confiáveis para toda a amostra; a maioria das nuvens do Tipo 3 parece próxima; distâncias cinemáticas dão tendências semelhantes (p. 6).
- Propriedades de 13CO e C18O valem só para a região onde a linha é detectada, não para a nuvem inteira (p. 9; legendas das Figuras 6 e 8).
- Tudo sob LTE e, nas fórmulas básicas, fator de preenchimento unitário (p. 6, 9).
- Incertezas incluem só erro de medida: limites inferiores; não incluem afastamentos do LTE, variações de abundância nem preenchimento do feixe (p. 14, 21).
- Massa: incerteza ≥ ~26%, dominada por distância e abundância; pode borrar a análise virial (p. 15, 21); se os erros de preenchimento do feixe forem sistemáticos, o impacto pode ser maior (p. 15).
- A aproximação de linha fina subestima N(13CO) em ~34% na nuvem 70793 (p. 18–19).
- A coincidência dos ~7 arcmin² pode ser efeito do feixe ou da resolução (teste preliminar com o FUGIN) (p. 20).
- A distribuição de tamanhos angulares pode depender muito da resolução (p. 20).
- Incertezas dependentes do algoritmo (linha de base, por exemplo) não foram avaliadas: "beyond the scope of this study" (p. 19).
- Não há indicador direto de idade; a sequência evolutiva "remains uncertain"; área e densidade são usadas "as proxies for evolutionary trends" (p. 1, 19).
- A baixa razão sinal-ruído do C18O contribui para a dispersão da largura de linha e exclui os núcleos de C18O da análise de centroides (p. 12).
- Médias por nuvem escondem estrutura interna de profundidade óptica muito variável (p. 21); estatística por pixel dá distribuições distintas, com as mesmas tendências (p. 19).

## 5. Mapa de contexto

FONTE (antecedentes citados no artigo, autor e ano conforme a lista de referências):
- Classificação em astronomia: Baade (1944) para estrelas; Fuhrmann et al. (2017); Strateva et al. (2001) e Lintott et al. (2008) para galáxias.
- Classificações de nuvens: Yuan et al. (2021), Neralwar et al. (2022) — morfologia; Solomon et al. (1987), Chevance et al. (2023) — GMCs; Richter et al. (1999) — nuvens de alta velocidade; Rosolowsky et al. (2021), Finn et al. (2024), Su et al. (2024) — ambiente; Kainulainen et al. (2009), Demachi et al. (2024) — formação estelar.
- Revisão sobre CO como traçador: Heyer & Dame (2015).
- Primeiros estudos e relações de escala: Cohen et al. (1980); Solomon et al. (1985, 1987); Larson (1981).
- Levantamentos e algoritmos: Heyer et al. (1998); Dame et al. (2001); Williams et al. (1994, Clumpfind); Rosolowsky et al. (2008, dendrogramas); Brunt et al. (2003); Rice et al. (2016); Miville-Deschênes et al. (2017); Jackson et al. (2006); Heyer et al. (2009); Colombo et al. (2015, SCIMES); Yan et al. (2022, DBSCAN); Jiang et al. (2025, DPConCFil); Rani et al. (2023).
- MWISP: Yang et al. (2026, DR1, ApJS 282, 65); Sun et al. (2015); Su et al. (2021, 2024); Sun et al. (2024a, b); Yan et al. (2020, critérios; 2021, preenchimento do feixe; 2022; 2024; 2025); Wang et al. (2023, AJ; 2026, ApJ 1008, 83, empilhamento); Yuan & Yang (2025).
- Métodos físicos: Pineda et al. (2008, 2010); Bourke et al. (1997); Areal et al. (2018); Shimajiri et al. (2014); Goldsmith et al. (1997); Kramer et al. (1999); Cosentino et al. (2026); Lada et al. (1994); Ripple et al. (2013); Goodman et al. (2009); Park & Hong (1995); Shetty et al. (2011); Bolatto et al. (2013); Kauffmann et al. (2013); Reid et al. (2019); Zucker et al. (2020).
- Formação e evolução de nuvens: Dobbs et al. (2014, Protostars and Planets VI); Vázquez-Semadeni et al. (2019, colapso hierárquico global); Onishi et al. (1998); Hatchell et al. (2005); Chevance et al. (2020); Smullen et al. (2020).
- Nuvem gigante de Maddalena: Maddalena & Thaddeus (1985). FUGIN: Umemoto et al. (2017, PASJ 69, 78).

O que o trabalho acrescenta, segundo os autores: uma classificação sistemática aplicada a toda uma população (não só a nuvens extremas), feita com uma amostra grande e homogênea; a primeira caracterização estatística de τ(13CO) com amostra grande e homogênea ("still lacking", p. 9); uma métrica nova (CWSS); e um orçamento explícito de incertezas para Tex, τ, N e massa. Trabalho anterior do mesmo grupo: o artigo de dados do DR1 já trazia as contagens (103.517 nuvens; 10.790 com 13CO; 304 com C18O); a divisão em três tipos e a estatística por tipo são apresentadas aqui como proposta nova (não verificado se o artigo de dados já usava a mesma divisão: só seu resumo foi lido).

Implicações e próximos passos apontados pela fonte: as frações 90:10:0,3 e o predomínio de nuvens pequenas do Tipo 1 são restrições para modelos de baixo para cima, de cima para baixo e de nuvens transitórias; observações mais profundas (e empilhamento) para fixar as frações; estudo das relações de Larson com distâncias precisas "in a separate work" (p. 17); avaliação futura das incertezas dependentes do algoritmo (p. 19); melhores distâncias e abundância de CO para massas e análise virial (p. 16); maior sensibilidade reduziria as incertezas de Tex, τ e N (p. 15–16, 21).

CONTEXTO (fora da fonte; grau de confiança indicado):
- O CO foi detectado no meio interestelar em 1970, na Nebulosa de Órion, por Wilson, Jefferts e Penzias (confiança alta).
- Dame, Hartmann & Thaddeus (2001) é o mapa composto de CO da Via Láctea feito com os dois telescópios de 1,2 m do CfA, com resolução de cerca de 8,5′, várias vezes mais grossa que os ~50″ do MWISP (confiança alta para o telescópio; resolução aproximada).
- Heyer et al. (1998) é o levantamento da Galáxia externa do FCRAO; Jackson et al. (2006), o Galactic Ring Survey em 13CO (Boston University–FCRAO) (confiança alta).
- Lintott et al. (2008) é o Galaxy Zoo, classificação de galáxias por voluntários (confiança alta); Baade (1944) definiu as populações estelares I e II (confiança alta).
- FUGIN é o levantamento do plano galáctico do radiotelescópio de 45 m de Nobeyama, no Japão, de resolução angular melhor que a do MWISP (confiança alta para o telescópio; o artigo não diz o telescópio nem a resolução).
- Colombo et al. (2019) refere-se ao COHRS (JCMT, CO 3–2) e Duarte-Cabral et al. (2021) ao SEDIGISM (APEX, 13CO 2–1, céu sul) (confiança média; não confirmado nos arquivos).
- O telescópio PMO-13.7m fica em Delingha, na província de Qinghai (confiança alta, mas NÃO está nos arquivos baixados; a ficha manda não usar ou marcar como não confirmado).
- O nome "Scroll Painting" evoca os rolos horizontais da pintura tradicional chinesa (interpretação; não confirmado).
- Ponte com a astrobiologia: as estrelas e seus discos protoplanetários nascem nos núcleos densos das nuvens moleculares, e é nessas nuvens que a química interestelar forma moléculas orgânicas que acabam nos discos (consenso da área, confiança alta). O artigo NÃO trata de vida, química prebiótica nem planetas; qualquer ponte é contexto da reportagem.

## 6. Lacunas para o leitor leigo

- Nuvem molecular. FONTE: constituída principalmente de H2 (p. 2); usa-se o CO como traçador. CONTEXTO: nuvens de gás e poeira frias (tipicamente 10 a 20 K) e relativamente densas, onde o hidrogênio está na forma molecular; são os berços das estrelas. As maiores, as nuvens moleculares gigantes, têm dezenas de parsecs e massas de 10⁴ a 10⁶ massas solares (confiança alta, valores típicos).
- Por que não observar o H2 direto. FONTE: molécula homonuclear simétrica, sem momento de dipolo elétrico permanente (p. 2). CONTEXTO: sem dipolo, as transições rotacionais do H2 são quadrupolares, fracas e exigem temperaturas de dezenas a centenas de kelvin; no gás a 10–20 K ele fica praticamente "mudo". O CO, com dipolo, emite com facilidade em ondas milimétricas e serve de lanterna indireta (confiança alta).
- Isotopólogos (12CO, 13CO, C18O). FONTE: três "versões" do CO observadas ao mesmo tempo; 13CO e C18O mais opticamente finos e traçadores de gás mais denso (p. 9, 11). CONTEXTO: isotopólogos são a mesma molécula com isótopos diferentes; o 13C é cerca de 60 a 70 vezes mais raro que o 12C no meio interestelar local, e o 18O cerca de 500 vezes mais raro que o 16O; por isso o C18O é centenas de vezes mais raro que o 12CO (confiança alta para a ordem de grandeza; razões variam com a posição na Galáxia).
- Linha J=1–0. FONTE: transição J = 1 → 0 (p. 6); o resumo do artigo de dados cita 115 GHz. CONTEXTO: é a transição entre os dois estados de rotação mais baixos da molécula; 12CO em 115,27 GHz (comprimento de onda de ~2,6 mm), 13CO em 110,20 GHz e C18O em 109,78 GHz (confiança alta, mas as duas últimas frequências não estão nos arquivos baixados; não escrever que as três estão em 115 GHz).
- Radiotelescópio de prato único, feixe e resolução angular. FONTE: PMO-13.7m, resolução ∼50″ (p. 2, 21). CONTEXTO: o limite de difração de uma antena é proporcional a comprimento de onda/diâmetro; pelas contas do dossiê, 1,22 × 2,6 mm / 13,7 m ≈ 48″, coerente com os ∼50″ citados. O "feixe" é a mancha do céu vista de uma vez. 50″ é pouco menos que um minuto de arco, cerca de 1/37 do diâmetro aparente da Lua cheia (pelas contas do dossiê: Lua ≈ 31′).
- Minuto de arco quadrado. FONTE: unidade das áreas (Tabela 1). CONTEXTO: um minuto de arco é 1/60 de grau; a Lua cheia ocupa cerca de 760 minutos de arco quadrados. Pelas contas do dossiê: a área mediana do Tipo 1 (7 arcmin²) é ~1% da área da Lua; a do Tipo 3 (313,12 arcmin²) é ~40%; os 2.310 graus quadrados do DR1 equivalem a cerca de 11 mil luas cheias. Sem distância, área angular não é tamanho real (a 1 kpc, 1′ corresponde a ~0,29 parsec — conversão geométrica, só ilustrativa).
- Cubo posição–posição–velocidade (PPV) e efeito Doppler. FONTE: nuvens identificadas como estruturas conectadas em cubos PPV (p. 2, 4); resolução em velocidade ∼0,16 km/s. CONTEXTO: para cada ponto do céu o telescópio grava um espectro; o deslocamento Doppler da linha dá a velocidade do gás ao longo da linha de visada; empilhando os espectros forma-se um "cubo" com duas coordenadas de céu e uma de velocidade. Um voxel é um "pixel" desse cubo.
- Ruído rms e σ. FONTE: 0,47, 0,25 e 0,25 K (p. 4); bordas a 2σ, pico ≥ 5σ (p. 4). CONTEXTO: σ é o nível típico do ruído; um pico de 5σ é cinco vezes esse ruído, o que torna improvável que seja flutuação aleatória.
- Temperatura de brilho. FONTE: Tmb, em kelvin (Tabela 1). CONTEXTO: radioastrônomos medem intensidade em "temperatura": a de um corpo negro que emitiria aquela intensidade naquele comprimento de onda; não é a temperatura do gás medida por termômetro.
- Temperatura de excitação (Tex). FONTE: derivada do pico do 12CO pela Equação 1 (p. 6). CONTEXTO: temperatura "efetiva" que descreve como as moléculas se distribuem entre os níveis de energia; em LTE coincide com a temperatura cinética do gás; com gás pouco denso ou com o feixe não preenchido, subestima a temperatura real (confiança alta). Por isso 4,7 a 6,9 K não significa que o gás esteja a essa temperatura.
- Equilíbrio termodinâmico local (LTE). FONTE: hipótese de cálculo (p. 9). CONTEXTO: supõe que colisões mantêm os níveis de energia populados como numa temperatura única, a mesma para os três isotopólogos.
- Profundidade óptica (τ). FONTE: τ(13CO) mediana 0,29–0,32; τ(C18O) 0,11 (Tabela 3). CONTEXTO: mede a opacidade; com τ ≪ 1 a linha é "opticamente fina" e enxerga-se a nuvem inteira ao longo da linha de visada; com τ ≫ 1 é "opticamente espessa" e só se vê a camada externa. O 12CO é espesso; 13CO e C18O, finos.
- Densidade de coluna (N). FONTE: N(13CO) ~10¹⁴–10¹⁵ cm⁻² (Tabela 3). CONTEXTO: número de moléculas numa coluna de 1 cm² de seção ao longo da linha de visada, atravessando a nuvem inteira.
- Densidade crítica. FONTE: ~10², 10³ e 10⁴ cm⁻³ (efetivas) (p. 11). CONTEXTO: densidade acima da qual as colisões conseguem manter a molécula excitada antes que ela perca energia emitindo; abaixo dela a linha emite pouco. Por isso cada isotopólogo "acende" em gás de densidade diferente (o valor efetivo leva em conta o aprisionamento de fótons).
- Dispersão de velocidade. FONTE: 0,40 a 1,28 km/s (medianas) (Tabela 1). CONTEXTO: largura da linha espectral, que mede o quanto o gás se agita (movimentos térmicos e turbulentos) ao longo da linha de visada.
- Fluxo. FONTE: K km s⁻¹ arcmin² (Tabela 1). CONTEXTO: soma da emissão sobre toda a área e todas as velocidades da nuvem; cresce com tamanho e brilho.
- Grumos (clumps) e núcleos (cores). FONTE: 13CO marca grumos e C18O núcleos dentro da nuvem de 12CO (p. 4). CONTEXTO: hierarquia de estruturas cada vez menores e mais densas; os núcleos densos são onde estrelas individuais ou pequenos grupos se formam.
- Fator de preenchimento do feixe. FONTE: ~0,7, 0,8 e 0,9 (p. 13). CONTEXTO: fração do feixe do telescópio ocupada de fato pela emissão; se a nuvem não preenche o feixe, o brilho medido é diluído.
- Massa, distância e abundância. FONTE: Equação 6; massa ∝ d² (p. 14). CONTEXTO: o telescópio mede brilho por área de céu; para converter em massa é preciso a distância (área real cresce com o quadrado dela) e quanto H2 há para cada molécula de 13CO (abundância).
- Distância cinemática. FONTE: método de Reid et al. (2019) (p. 6). CONTEXTO: usa a velocidade da nuvem e um modelo da rotação da Galáxia para estimar a que distância ela está; no interior da órbita do Sol há ambiguidade entre duas distâncias possíveis (confiança alta).
- Análise virial. FONTE: parâmetros viriais, nuvens ligadas e não ligadas (p. 15). CONTEXTO: compara a energia de movimento do gás com a energia gravitacional para saber se a gravidade "segura" a nuvem (e pode fazê-la colapsar) ou se ela tende a se dispersar.
- Kolmogorov–Smirnov e Pearson. FONTE: DKS 0,286 e 0,776 (p. 11–12); coeficientes de Pearson na Figura 17. CONTEXTO: a distância K–S é a maior diferença entre duas distribuições acumuladas (0 = idênticas, 1 = sem sobreposição); o coeficiente de Pearson vai de −1 a 1 e mede quanto duas grandezas variam juntas em linha reta (aqui, nos logaritmos).
- Mediana e intervalo 16º–84º percentil. FONTE: "1σ intervals" (Tabela 1, nota b). CONTEXTO: metade das nuvens fica abaixo da mediana; entre os percentis 16 e 84 ficam cerca de dois terços das nuvens, o equivalente a ±1σ numa distribuição normal.
- Lei de potência. FONTE: ajustes y = a·xᵇ (Figuras 10 e 11). CONTEXTO: relação em que dobrar x multiplica y por um fator fixo; em escala log–log aparece como reta.
- Empilhamento (stacking). FONTE: pode revelar emissão fraca (p. 4; Wang et al. 2026). CONTEXTO: somar muitos espectros para que o sinal fraco se acumule e o ruído aleatório se compense.
- Depleção molecular. FONTE: C18O afetado a AV ≳ 15 mag; 13CO a AV ≳ 3–5 mag (p. 9). CONTEXTO: no frio e no escuro do interior denso, o CO congela sobre os grãos de poeira e some da fase gasosa; AV é a extinção da luz visível em magnitudes (5 mag = luz atenuada 100 vezes).
- Coordenadas galácticas, quadrantes, Galáxia interna e externa. FONTE: l de 9,75° a 229,75°, |b| ≤ 5,25°; interna l ≤ 90° (p. 2, 7). CONTEXTO: a longitude galáctica l é medida ao longo do plano da Via Láctea a partir da direção do centro galáctico (l = 0°); a latitude b, acima ou abaixo do plano. Entre 0° e 90° a linha de visada cruza regiões mais próximas do centro que o Sol ("Galáxia interna"); acima de 90°, olha-se para fora. O terceiro quadrante vai de 180° a 270°.
- Modelos de formação de nuvens. FONTE: bottom-up, top-down e transitórias (p. 19). CONTEXTO: de baixo para cima, nuvens grandes se formam pela junção de nuvens menores; de cima para baixo, estruturas grandes (por instabilidades no disco ou em braços espirais) se fragmentam; nas transitórias, as nuvens se formam e se dispersam rapidamente em fluxos convergentes de gás (descrição geral, confiança média; a fonte só nomeia os três).
- Colapso hierárquico global. FONTE: GHC, colapsos não homólogos em escalas diferentes, os menores começam depois mas são mais rápidos (p. 12). CONTEXTO: modelo de Vázquez-Semadeni e colaboradores em que a nuvem inteira colapsa sob a própria gravidade e, dentro dela, pedaços menores colapsam por conta própria, como redemoinhos dentro de um ralo maior.
- Nuvem gigante de Maddalena. FONTE: grande e com pouco C18O (p. 12; Figura 10). CONTEXTO: designação G216−2.5, na Galáxia externa, conhecida pela formação estelar muito baixa para o seu tamanho (confiança média; não confirmado nos arquivos).
- DBSCAN. FONTE: algoritmo de agrupamento por densidade (Yan et al. 2022) (p. 2); resumo do artigo de dados. CONTEXTO: agrupa pontos que têm vizinhos suficientes num raio dado e descarta pontos isolados como ruído.

## 7. Analogias e cenas de abertura

Analogias:
1. Multidão num estádio (profundidade óptica e raridade). O 12CO é como uma torcida inteira gritando: de fora, só se ouve quem está na beira da arquibancada, porque o som de dentro é abafado pelos corpos (linha opticamente espessa, que mostra só a "pele" da nuvem). O 13CO é como uns poucos torcedores com apito espalhados pela multidão: são raros, então o som de todos chega até você, e dá para saber onde a torcida é mais compacta. O C18O é ainda mais raro: só se ouve onde a multidão é densíssima.
2. Alvo de tiro ou ovo frito (o esquema dos três tipos). O desenho da Tabela 1 é um conjunto de discos concêntricos: borda azul de 12CO, miolo verde de 13CO, centro vermelho de C18O. Uma nuvem do Tipo 1 é só a borda; a do Tipo 2 já tem gema; a do Tipo 3 tem também o ponto central. Como num censo de cidades, 90% são vilarejos (só a borda), 10% são cidades médias e 0,3% são metrópoles com centro.
3. Faróis distantes numa foto desfocada (os ~7 arcmin²). Numa foto noturna tirada de longe com lente embaçada, todas as luzes pequenas aparecem como bolinhas do mesmo tamanho, o tamanho do borrão da lente, por menores que sejam. A mediana de ~7 arcmin² da linha mais fraca de cada tipo pode ser esse "tamanho do borrão" do telescópio: o FUGIN, de imagem mais nítida, mediu 1,3 arcmin² nas mesmas nuvens.
4. (extra) Pesar uma montanha pela fotografia (incerteza da massa). Estimar a massa de uma nuvem pelo brilho é como estimar a área de um terreno numa foto aérea sem saber de que altura ela foi tirada: um erro de 5% na distância vira 10% na área (e na massa), e ainda é preciso adivinhar a "densidade" do terreno (a abundância de 13CO, incerta em ~24%).

Cenas de abertura:
1. A faixa do céu. Uma tira do plano galáctico norte com 220 graus de comprimento e 10,5 de largura, que começa a 9,75 graus da direção do centro da Via Láctea e avança até 229,75 graus de longitude, varrida célula por célula de 30′ × 30′, de 2011 a 2022, por uma antena de 13,7 metros, até somar cerca de 33 milhões de espectros por linha (números do resumo do artigo de dados). Pelas contas do dossiê, 2.310 graus quadrados, ou cerca de 11 mil luas cheias.
2. O censo. 103.517 nuvens frias, invisíveis a olho nu, organizadas como um recenseamento: 92.727 só "falam" a língua mais comum do monóxido de carbono; 10.486 falam também um dialeto mais raro; só 304 falam as três. São essas 304, três em cada mil, que guardam o gás mais denso, onde, segundo os autores com base em outros trabalhos, nascem estrelas.
3. As faixas escuras da Via Láctea. Numa noite sem Lua, longe das cidades, a Via Láctea aparece rasgada por faixas escuras; o olho vê ausência de luz, mas um radiotelescópio sintonizado em 2,6 milímetros vê ali gás frio brilhando. (Contexto: as faixas escuras são poeira de nuvens próximas; não atribuir aos autores.)

## 8. Inventário visual (20 figuras; todas extraídas)

### fig01 — Figure 1 (p. 5)

Legenda original: "Figure 1. Distributions of four basic observational properties of three cloud types. See Table 1 for the classification of molecular clouds. 12CO Tmb is averaged over the PPV volume of each individual cloud."

O que mostra: Painéis: (sup. esq.) área angular de 12CO, eixo x log de 10⁰ a 10⁷ arcmin², eixo y densidade de probabilidade log; (sup. dir.) Tmb médio de 12CO, 0–10 K; (inf. esq.) σv de 12CO, 0–5 km/s; (inf. dir.) fluxo de 12CO, 10⁰–10⁸ K km/s arcmin², log. Tipo 1 azul fino, Tipo 2 verde, Tipo 3 vermelho grosso; tracejados nas medianas (7,00/38,25/313,12; 1,48/2,05/2,99; 0,40/0,77/1,28; 6,80/107,00/2039,52). Leitura: as quatro grandezas crescem do Tipo 1 ao 3, com muita sobreposição entre tipos.

### fig02 — Figure 2 (p. 6)

Legenda original: "Figure 2. Comparison of the median angular areas traced by CO isotopologue emission for each cloud type. Type 1 clouds contain only 12CO (blue), Type 2 clouds contain both 12CO and 13CO (green), and Type 3 clouds contain all three CO isotopologue lines. The median angular areas of 12CO in Type 1 clouds, 13CO in Type 2 clouds, and C18O (red) in Type 3 clouds are all approximately 7 arcmin2."

O que mostra: Barras em escala log (10⁰ a 10³ arcmin²): Tipo 1 — 12CO 7; Tipo 2 — 12CO 38,25, 13CO 7; Tipo 3 — 12CO 313,12, 13CO 131,125, C18O 7; linha tracejada em 7 arcmin². Leitura: a linha mais fraca detectada em cada tipo tem sempre mediana ~7 arcmin² (provável efeito de resolução, segundo os autores, p. 20).

### fig03 — Figure 3 (p. 7)

Legenda original: "Figure 3. Integrated 12CO intensity maps (top row) and corresponding Tex maps (bottom row) for three example clouds of different types. In the upper-right corner of each panel, a histogram shows the distribution of pixel values in that map."

O que mostra: Seis mapas (l no eixo x, b no eixo y, em graus e minutos de arco). Linha de cima: W(12CO) de 2 a 20 K km/s; linha de baixo: Tex de 3 a 10 K; histograma rosa dos pixels no canto de cada painel. Nuvens 9952 (Tipo 1; l ≈ 24°09′–24°12′, b ≈ 1°07′–1°09′, lido no gráfico), 29787 (Tipo 2; l ≈ 53°02′–53°08′, b ≈ 1°02′–1°10′) e 41430 (Tipo 3; l ≈ 73°50′–74°10′, b ≈ −0°50′ a −1°05′). Leitura: a do Tipo 3 é maior, com núcleos de W(12CO) acima de 16 K km/s e Tex saturando a escala (≥10 K), lido no gráfico.

### fig04 — Figure 4 (p. 7)

Legenda original: "Figure 4. Distributions of cloud Tex for subsamples grouped by cloud type (left), Galactic latitude (middle), and Galactic longitude (right). Tex increases systematically from Type 1 to Type 3 clouds, but shows no significant variation with Galactic latitude or longitude."

O que mostra: Três painéis de Tex por nuvem: (esq.) por tipo, medianas 4,70/5,52/6,92 K, desvios 0,29/0,59/1,07; (centro) 103.517 nuvens em cinco faixas de |b| (≤1,0°; 1,0–2,0°; 2,0–3,0°; 3,0–4,0°; 4,0–5,25°), eixo y log; (dir.) Galáxia interna (l ≤ 90°, azul) e externa (l > 90°, vermelho). Leitura: sem variação significativa com a posição.

### fig05 — Figure 5 (p. 8)

Legenda original: "Figure 5. Example maps of 13CO optical depth (top row) and 13CO column density (bottom row) for two cloud types. The left column, corresponding to Type 1 clouds, is left blank because 13CO is not detected. The middle and right columns show Type 2 and Type 3 clouds, respectively. The gray background indicates the area of 12CO emission."

O que mostra: Quatro mapas: τ(13CO) (cima, escala 0–1,0) e N(13CO) (baixo, escala 0–1,0 × 10¹⁶ cm⁻²) das nuvens 29787 (Tipo 2) e 41430 (Tipo 3); fundo cinza = área com 12CO; histogramas rosa nos cantos. No PDF há um espaço em branco à esquerda (coluna do Tipo 1, sem 13CO), removido no recorte. Leitura: τ baixa (maioria < 0,4, lido no gráfico) com poucos pixels opacos; N maior no Tipo 3.

### fig06 — Figure 6 (p. 8)

Legenda original: "Figure 6. Distributions of 13CO optical depth (left) and N(13CO) (right) for Type 2 (green) and Type 3 (red) clouds. Compared with Type 2 clouds, Type 3 clouds show a more pronounced shift toward higher N(13CO), whereas the shift in 13CO optical depth is relatively small. The 13CO optical depth and column density characterize only the regions where 13CO emission is detected, rather than the entire cloud."

O que mostra: Dois histogramas: τ(13CO) de 0,1 a 1,0 (medianas 0,29 e 0,32; desvios 0,09 e 0,07); N(13CO) de 10¹⁴ a 10¹⁸ cm⁻², eixo y log (medianas 6,24 × 10¹⁴ e 2,06 × 10¹⁵; desvios 4,14 × 10¹⁴ e 1,42 × 10¹⁵). Tipo 2 verde, Tipo 3 vermelho. Leitura: τ quase igual; N deslocada para cima no Tipo 3.

### fig07 — Figure 7 (p. 10)

Legenda original: "Figure 7. Maps of C18O optical depth (left) and C18O column density (right) for a Type 3 cloud (index 41430). The gray background indicates the area of 12CO emission. The C18O area is significantly smaller than those of 12CO and 13CO."

O que mostra: Dois mapas da nuvem 41430: τ(C18O) (escala 0–1,0) e N(C18O) (escala 0–5 × 10¹⁵ cm⁻²); fundo cinza = 12CO; histogramas rosa (τ ~0,05–0,25; N ~10¹⁴–10¹⁵, lidos no gráfico). Leitura: C18O ocupa só uma mancha de poucas dezenas de pixels (lido no gráfico) no lado de maior longitude, l ≈ 74°06′–74°09′, b ≈ −1°00′ a −1°03′ (lido no gráfico).

### fig08 — Figure 8 (p. 10)

Legenda original: "Figure 8. Distributions of optical depth (left) and column density (right) of C18O for Type 3 clouds. The C18O optical depth and column density characterize only the regions where C18O emission is detected, rather than the entire cloud. The median values of τ(C18O) and N(C18O) are both significantly lower than those of 13CO."

O que mostra: Dois histogramas vermelhos das 304 nuvens do Tipo 3: τ(C18O) de 0,1 a 0,5 (mediana 0,11, desvio 0,05); N(C18O) de 10¹⁴ a ~3 × 10¹⁵ cm⁻², eixo y log (mediana 5,00 × 10¹⁴, desvio 2,91 × 10¹⁴). Leitura: o C18O é a linha mais fina (menos opaca).

### fig09 — Figure 9 (p. 11)

Legenda original: "Figure 9. Distributions of (a) the equivalent line width and (b) eccentricity. Uncertainties in the equivalent line width are estimated by standard error propagation based on uncertainties in the brightness temperature. The eccentricity is defined as the separation between centroids of 13CO clumps and 12CO emission. Clumps in single-clump clouds are marked in red. The two-sample Kolmogorov–Smirnov (K-S) distances are DKS = 0.286 for 13CO and DKS = 0.776 for C18O, indicating that the 13CO line-width distribution is more similar to that of 12CO, whereas the C18O distribution differs from that of 12CO substantially."

O que mostra: (a) Dispersão log–log: largura equivalente do gás denso (13CO verde, C18O vermelho, com barras de erro) contra a do 12CO, de ~0,8 a ~40 km/s; DKS(13CO) = 0,286, DKS(C18O) = 0,776. (b) 'Eccentricity' do 13CO (distância entre centroides, de ~4 × 10⁻² a ~2 × 10² arcmin, lido no gráfico) contra área de 12CO (~7 a ~4 × 10⁴ arcmin²); vermelho = nuvens com um só grumo; azul = vários grumos (colunas verticais = muitos grumos da mesma nuvem). Leitura: 13CO herda a cinemática do 12CO, C18O não; grumos se afastam do centro em nuvens maiores.

### fig10 — Figure 10 (p. 12)

Legenda original: "Figure 10. Relationship between cloud 12CO angular area and the similarity indices based on cloud-averaged line profiles. The reference spectra for 13CO and C18O are 12CO and 13CO, respectively. As an individual case, we highlight the similarity indices of the Maddalena GMC with distinctive colors. The right panel shows the binned mean similarity indices for clouds within each area range. The similarity index of C18O decreases more rapidly with increasing area than that of 13CO. See Appendix C for the definition of similarity index."

O que mostra: (a) Índice CWSS (10⁻² a ~2 × 10¹, log) contra área da nuvem (10¹ a ~4 × 10⁴ arcmin²): pontos verdes (13CO vs 12CO) e quadrados vermelhos (C18O vs 13CO), com retas tracejadas de ajuste; nuvem de Maddalena em verde-claro (~2,4, área ~2,5 × 10⁴) e roxo (~0,007), valores lidos no gráfico. (b) Médias por faixa de área (escada) e ajustes y = 5,07x^−0,096 e y = 6,62x^−0,342. Leitura: semelhança cai com a área, muito mais depressa no C18O.

### fig11 — Figure 11 (p. 14)

Legenda original: "Figure 11. Relative uncertainties in pixel-wise Tex (left), τ(13CO) (middle), and N(13CO) (right) for a Type 3 cloud (index 70793). Both axes are shown on logarithmic scales, and the red lines show the power-law fits."

O que mostra: Três dispersões log–log da nuvem 70793 (Tipo 3), pontos azuis por pixel e retas vermelhas: incerteza relativa de Tex (0,04–0,16 para Tex de ~4 a 14 K; y = 0,69x^−1,16), τ(13CO) (0,1–~1; y = 0,15x^−0,52) e N(13CO) (de ~1 até valores abaixo de 0,1 para N de 10¹⁴ a 10¹⁶ cm⁻², escala do eixo pouco confiável; y = 7,33 × 10⁷ x^−0,58). O eixo do painel direito repete o rótulo '0.1' (provável erro da fonte). Leitura: erro relativo cai com o valor.

### fig12 — Figure 12 (p. 14)

Legenda original: "Figure 12. Absolute uncertainties in pixel-wise Tex (left), τ(13CO) (middle), and N(13CO) (right) for a Type 3 cloud (index 70793). Both axes are shown on logarithmic scales."

O que mostra: Três dispersões da nuvem 70793: incerteza absoluta de Tex (0,40–0,70 K), de τ(13CO) (~0,04 a ~2) e de N(13CO) (~5 × 10¹³ a ~2 × 10¹⁵ cm⁻²), todas com eixos log. Leitura: a de Tex fica perto de 0,5 K e cai levemente com Tex; as outras crescem com o valor.

### fig13 — Figure 13 (p. 15)

Legenda original: "Figure 13. Distribution of relative uncertainties in the total 13CO column density for Type 2 clouds. The total 13CO column density for each cloud is obtained by summing the pixel values over the entire cloud. Histograms of the number of pixels per cloud and the relative uncertainty in N(13CO) are also shown."

O que mostra: Dispersão log–log: incerteza relativa de N(13CO) total (10⁻³ a ~1) contra número de pixels da nuvem (~4 a ~10⁴), nuvens do Tipo 2; histograma de pixels em cima (pico perto de 10 pixels, lido no gráfico) e de incerteza à direita, com linha na mediana (3%). Leitura: nuvens maiores, menor erro relativo na coluna total.

### fig14 — Figure 14 (p. 16)

Legenda original: "Figure 14. Comparison of uncertainties between MWISP DR1 (blue) and anticipated higher-sensitivity observations (red). The red bars represent observations with twice the sensitivity of the MWISP survey. Uncertainties in Tex τ(13CO), and N(13CO) all decrease significantly, whereas the mass uncertainty remains essentially unchanged."

O que mostra: Barras de incerteza relativa (0–1,0): Tex 0,10 → 0,04; τ(13CO) 0,64 → 0,19; N(13CO) 0,22 → 0,11; massa 0,26 → 0,26 (azul: ruído 0,47/0,25 K; vermelho: 0,2/0,1 K). Leitura: tudo melhora com mais sensibilidade, menos a massa.

### fig15 — Figure 15 (p. 17)

Legenda original: "Figure 15. Distributions of the peak Tex for the three cloud types. The peak Tex distributions are significantly broader than those of the cloud-averaged Tex."

O que mostra: Histograma da Tex de pico por nuvem, 0–40 K: medianas 6,07 (desvio 0,96), 9,62 (2,78) e 16,31 (7,81) K. Leitura: distribuições largas; cauda do Tipo 3 até ~40 K.

### fig16 — Figure 16 (p. 17)

Legenda original: "Figure 16. Comparison of Tex and τ(13CO) derived from the original MWISP DR1 data (blue) and the smoothed data (red) for a Type 3 cloud (index 41430). This smoothing is performed by averaging each spectrum with its four neighboring spectra. The larger effective beam size results in a slight decrease in both Tex and τ(13CO). See Figure 3 for the Tex images of this cloud."

O que mostra: Dois histogramas de contagem de pixels da nuvem 41430: Tex (2,5–15 K) e τ(13CO) (0–1,0); azul = dados originais MWISP DR1, vermelho = suavizados (média com os quatro vizinhos). Leitura: a suavização desloca as duas distribuições levemente para baixo (pico de Tex de ~4,5 para ~4,2 K, lido no gráfico).

### fig17 — Figure 17 (p. 18)

Legenda original: "Figure 17. Pearson correlation coefficients between measured properties and derived parameters for Type 2 (left) and Type 3 (right) clouds. The coefficients are calculated in logarithmic space. τ(13CO) exhibits weak correlations with the other quantities in both cloud types."

O que mostra: Duas matrizes triangulares de Pearson (log) com sete grandezas: Tmb de pico de 12CO, área, σv, fluxo, ⟨Tex⟩, ⟨τ(13CO)⟩, ⟨N(13CO)⟩; escala −1 (azul) a +1 (vermelho). Valores completos na seção 2 (5.5). Leitura: fluxo × área 0,96/0,98; Tex × Tmb 0,84/0,73; τ com coeficientes de −0,58 a 0,25.

### fig18 — Figure 18 (p. 18)

Legenda original: "Figure 18. Scaling relation between the peak integrated intensity and the velocity dispersion measured at corresponding pixel positions. The three cloud types span distinct parameter ranges but follow a similar increasing trend."

O que mostra: Dispersão log–log: σv no pixel de W(12CO) máximo (10⁻¹ a 10² km/s) contra W(12CO) máximo da nuvem (~0,4 a ~400 K km/s); azul Tipo 1 (92.727), verde Tipo 2 (10.486), quadrados vermelhos Tipo 3 (304). Faixas horizontais discretas no canto inferior esquerdo (σv ~0,2 e ~0,3 km/s), provavelmente efeito da resolução em velocidade (inferência do dossiê, não discutida na fonte). Leitura: mesma tendência crescente, faixas diferentes por tipo.

### fig19 — Figure 19 (p. 19)

Legenda original: "Figure 19. Comparison of two methods for estimating 13CO column density (left) and its uncertainty (right). The optically thin approximation (red) systematically underestimates the column density relative to the full radiative transfer solution (blue), while producing only a minor change in the associated uncertainties."

O que mostra: Dois histogramas log da nuvem 70793: N(13CO) por pixel (10¹⁴ a ~10¹⁶ cm⁻²) e sua incerteza (10¹⁴ a ~5 × 10¹⁵), azul = sem aproximação (Equação 4), vermelho = aproximação de linha fina (Equação 7). Leitura: a aproximação puxa a distribuição para valores menores (−34% segundo o texto), incertezas quase iguais.

### fig20 — Figure 20 (p. 20)

Legenda original: "Figure 20. Distributions of pixel-wise Tex (left), τ(13CO) (middle), and N(13CO) (right) for three cloud types (top panels). Each distribution is constructed from all pixels in clouds of the corresponding type. This approach differs from the cloud-averaged distributions shown elsewhere, which are constructed from the mean values of individual clouds. For comparison, the distributions of cloud mean values are reproduced in the bottom panels, and the K–S distances between the distributions of pixel-wise values and cloud mean values are presented in the top panels."

O que mostra: Seis histogramas. Em cima, por pixel: Tex (medianas 4,68/5,39/6,38 K; DKS 0,24/0,30/0,37), τ(13CO) (0,26/0,26; DKS 0,23/0,38), N(13CO) (5,94 × 10¹⁴ e 1,17 × 10¹⁵ cm⁻²; DKS 0,25/0,43; eixo y log). Embaixo, por média de nuvem (repetição das distribuições anteriores: 4,70/5,52/6,92 K; 0,29/0,32; 6,24 × 10¹⁴ e 2,06 × 10¹⁵). Leitura: tendências iguais, picos menos separados por pixel.

Não há figura em apêndice nem resumo gráfico. As três tabelas (Tabelas 1, 2 e 3, p. 3, 4 e 11) não entram como imagem; o esquema dos três tipos (discos concêntricos azul, verde e vermelho) faz parte da Tabela 1 e deve ser descrito no texto. As duas imagens do post do Astrobiology.com (Three-type.png e Three-type1.png) são recortes da Tabela 1 e não foram usadas. Todos os recortes automáticos foram conferidos visualmente contra as páginas; nenhum precisou de ajuste manual.

## 9. Dúvidas de apuração e alertas para a redação

- Estágio: "aceito para publicação no The Astrophysical Journal, segundo o registro do arXiv"; "enviado ao arXiv em 4 de dezembro de 2026". Não escrever "publicado no ApJ" nem "publicado em 4 de dezembro". A folha de rosto do PDF diz "Submitted to ApJ" e "December 7, 2026": registrar como inconsistência; o texto final da revista pode mudar.
- Licença do arXiv não aberta: figuras com crédito "reprodução para fins jornalísticos"; decisão em aberto do editor (pendência).
- Sete autores: plural ("os autores", "a equipe"). Afiliação não é formação.
- Natureza: classificação e estatística de catálogo existente; nada de "descoberta de nuvens", "detecção nova" ou "simulação".
- Evolução: os autores usam área e densidade "as proxies" e dizem que a sequência evolutiva "remains uncertain". Não escrever que as nuvens "evoluem do Tipo 1 para o Tipo 3"; "mais evoluídas" (conclusão, item 4) é premissa dos autores.
- "Find evidence" = "encontraram indícios/evidências", nunca "provaram"; GHC = "pode ser compatível".
- Tipo depende da sensibilidade: "Tipo 1" é "só 12CO detectado", não "sem 13CO".
- Incertezas (11%, 38%, 25%, 33%, 25%) e os 26% da massa são limites inferiores. Não confundir com os ~10%, 50% e 10% do teste de preenchimento do feixe (p. 13–14) nem com os 0,10, 0,64 e 0,22 da Figura 14.
- Sensibilidade: texto e conclusão dizem ∼2,5 vezes; legenda da Figura 14 diz "twice". Usar "cerca de 2,5 vezes", atribuído ao texto. Tex cai 60% no gráfico e "approximately 50%" no texto.
- Correlações de τ(13CO): o texto diz "no clear correlation ... apart from a weak correlation with column density", mas a matriz mostra −0,44/−0,58 com o brilho de pico e −0,34/−0,47 com Tex. Não escrever "nenhuma correlação".
- Coluna de pico "shows a stronger correlation with cloud scales" (p. 17): afirmação sem gráfico nem tabela.
- Figura 18: o gráfico mostra intensidade integrada de pico de 12CO, não Tex; a ligação com Tex é interpretação dos autores.
- Figura 5: a legenda original fala de uma coluna da esquerda "left blank" para o Tipo 1. Na página do PDF há de fato um espaço em branco à esquerda dos mapas; o recorte da matéria removeu esse espaço vazio (não é licença ND), por isso a legenda em português não menciona coluna vazia.
- Figura 11, painel da direita: o eixo vertical traz o rótulo "0.1" duas vezes (provável erro de rótulo da fonte; o de baixo deveria ser menor); não ler valores dessa escala.
- "Eccentricity" = distância entre centroides, em minutos de arco; o resumo diz "centroid separation" e a conclusão "centroid offset". Na matéria, "deslocamento do centro" ou "distância entre centros".
- "Peak Tex" não é definido explicitamente no artigo (ver seção 2, 5.4).
- A frase "most Type 3 clouds appear to be local rather than distant" (p. 6) é qualitativa: não há distância nem porcentagem.
- Frações: os autores arredondam para 90:10:0,3 (p. 21); pelas contas do dossiê, 89,58%, 10,13% e 0,29%.
- 10.790 (resumo do artigo de dados) = Tipos 2 + 3; não escrever "10.790 nuvens do Tipo 2".
- Os 7 arcmin² NÃO são lei física; segundo os autores, provavelmente efeito de feixe ou resolução (teste preliminar). A mediana de 1,3 arcmin² é só das 274 nuvens do FUGIN associadas, não das 1.788.
- Nuvens com C18O ≈ 0,3% → "clouds containing star formation activity represent only a small fraction": inferência dos autores apoiada em referências; o artigo não mede formação estelar.
- Não publicar o "private link" do ScienceDB que aparece no PDF; citar só o DOI 10.57760/sciencedb.28684 (host scidb.cn não testado).
- O local do telescópio (Delingha, Qinghai) não está nos arquivos: não usar, ou marcar como não confirmado.
- Frequências de 13CO e C18O (~110 GHz) são contexto externo; o arquivo só cita 115 GHz (12CO).
- Sem astrobiologia no artigo, embora o post tenha recebido a etiqueta "Astrobiology"; ponte nuvens → estrelas → planetas é contexto da reportagem.
- O post do Astrobiology.com (26/12/2026, Keith Cowing) reproduz o resumo sem a primeira frase (que vira legenda da imagem de destaque) e cola as notas a, b e c da Tabela 1; as duas imagens do post são recortes da Tabela 1 e não entram na matéria.
- Matéria irmã na edição (04-mapa-astroquimica, Nebulosa da Lagoa, gás ionizado): não misturar gás ionizado com gás molecular frio nem os dois levantamentos.
