# Dossiê: grupos de galáxias e o fim da formação de estrelas

Fonte principal (**ART**): Kakimoto et al. (2026), *The Astrophysical Journal*, 1011, 221, DOI 10.3847/1538-4357/aeaadf, 15 páginas, CC BY 4.0. Recebido em 6/1/2026, revisado em 20/8/2026, aceito em 20/9/2026, publicado em 4/11/2026 (p. 1; o fascículo traz a data de 10/11/2026).
Apoio: **K24** = Kakimoto et al. (2024), ApJ, 963, 49, DOI 10.3847/1538-4357/ad1ff1 (publicado em 28/2/2024); **NAOJ** = comunicado de 8/12/2026; **UT** = post de Evan Gough no Universe Today, 18/12/2026.
Natureza do trabalho: observação espectroscópica de um grupo + análise estatística de catálogo público. O resultado estatístico é uma **correlação**; o mecanismo (colisões, fusões, buraco negro) é interpretação.

## 1. Fato central

Uma equipe de 13 autores liderada por Takumi Kakimoto (SOKENDAI/NAOJ, Japão) usou o telescópio Subaru, no Havaí, para mostrar que ao menos três galáxias formadoras de estrelas estão na mesma distância que a galáxia quiescente COSMOS-1047519, vista como era há cerca de 12,5 bilhões de anos, e, num levantamento de dezenas de milhares de galáxias massivas do campo COSMOS, encontrou uma fração maior de galáxias quiescentes nas vizinhanças pequenas e apinhadas, sinal de que a companhia próxima pode acelerar o fim da formação de estrelas.

## 2. Inventário de dados (FONTE)

### Autoria e motivação (ART, p. 1-2)
- Autores: Takumi Kakimoto, Masayuki Tanaka, Makoto Ando, Kei Ito, Ken Mawatari, Masato Onodera, Rhythm Shimakawa, Francesco Valentino, Po-Feng Wu, Kiyoto Yabe, Shuowen Jin, Mariko Kubo, Sune Toft (13).
- Kakimoto é doutorando do 5º ano na SOKENDAI (NAOJ, UT).
- Elípticas massivas do Universo local: estrelas velhas, pouco gás frio e poeira, sem formação estelar ativa (p. 1). Passaram por surto intenso no Universo jovem e depois se apagaram rapidamente; as causas físicas "remain unclear" (p. 1).
- Formação das elípticas massivas em ambiente denso: aproximadamente 3 < z < 5 (p. 2).
- Efeito Butcher-Oemler (1984): aglomerados em 0,3 < z < 0,5 têm mais galáxias azuis (p. 2).
- Cosmologia: H0 = 70 km/s/Mpc, Ωm = 0,3, ΩΛ = 0,7; função de massa inicial de Chabrier (p. 2).

### Campo e catálogo (ART, p. 2, Tabela 1)
- COSMOS: levantamento de 2 graus quadrados. COSMOS2020: ~970.000 fontes, do ultravioleta ao infravermelho, mais de 30 filtros. Área útil: 1,279 grau quadrado.
- Instrumentos do catálogo: CFHT/MegaCam (CLAUDS); Subaru/Suprime-Cam; Subaru/Hyper Suprime-Cam (PDR2); VISTA/VIRCAM (UltraVISTA DR4); Spitzer/IRAC (Cosmic Dawn survey).
- O grupo fica **fora** da área do COSMOS-Web, o levantamento do JWST (p. 2).

### Observação do grupo (ART, p. 3-4)
- Alvo central: COSMOS-1047519; candidatas SFG1 (1048346), SFG2 (1046859), SFG3 (1048201), SFG4 (1041229).
- Espectrógrafo FOCAS, telescópio Subaru, modo multiobjeto, uma só máscara; grism/filtro 300B+SY47; 4700-9100 Å; R ~ 1000; março de 2024, meia noite, ~4 h de exposição.
- Esperavam Lyα em 10%-20% dos alvos; por isso expuseram o bastante para detectar o contínuo ultravioleta (p. 3).
- Nenhuma mostra Lyα forte; o contínuo acima de ~6700 Å é 2-3 vezes mais brilhante que abaixo (p. 4).
- Sinal-ruído mediano em 6800-7500 Å: 3,33 (SFG1), 3,75 (SFG3), por 13,4 Å; 4,25 (SFG2), 2,41 (SFG4), por 40,2 Å (p. 4).
- Magnitudes na banda i: SFG1 25,01 ± 0,03; SFG2 25,33 ± 0,03; SFG3 25,17 ± 0,03; SFG4 26,08 ± 0,05 (Figura 2, p. 4).
- Ajuste conjunto de espectro e fotometria com o programa prospector; Monte Carlo com emcee (p. 4).

### Tabela 2 (p. 5)
| Galáxia | Desvio para o vermelho | Distância projetada da QG | log(M*/M☉) | massa aproximada (conta da redação) |
|---|---|---|---|---|
| SFG1 | 4,53 (+0,01/−0,02), espectrofotométrico | 12,8 kpc | 10,26 ± 0,06 | 18 bilhões de sóis |
| SFG2 | 4,64 ± 0,02, espectrofotométrico | 75,0 kpc | 10,06 (+0,11/−0,07) | 11 bilhões |
| SFG3 | 4,55 ± 0,02, espectrofotométrico | 76,4 kpc | 9,74 ± 0,11 | 5,5 bilhões |
| SFG4 | 4,56 (+0,09/−0,08), espectrofotométrico | 150,8 kpc | 9,89 ± 0,08 | 7,8 bilhões |
| QG COSMOS-1047519 | 4,5313 ± 0,0005, espectroscópico (K24) | - | 10,71 ± 0,04 | 51 bilhões |

- SFG1, 3 e 4 concordam com a QG dentro de 1σ. SFG2 "has a slightly different redshift", mas não se descarta que esteja no mesmo (p. 4).
- Três ou quatro SFGs dentro de 23″ (151 pkpc) (p. 5).
- Densidade do grupo: 4,9 × 10⁻² por Mpc³ comóvel; a densidade média de galáxias com log M* > 9,5 no COSMOS, em 4,5 < z < 5,5, é 100 vezes menor (p. 5).
- Casos parecidos: "Jekyll and Hyde", par em z = 3,71; "Cosmic Vine", z = 3,44, com par de quiescentes em fusão (p. 5).

### A galáxia central segundo K24
- Descoberta com o Keck/MOSFIRE: ~9 h em três meias noites, março e abril de 2022 (K24, p. 2).
- Massa ≈ 6,0 × 10¹⁰ M☉ e formação estelar ≈ 10 M☉/ano, mais de 10 vezes abaixo da sequência principal (K24, p. 4). Pico passado: ~200-400 M☉/ano (p. 5), cerca de 2-3 vezes o das galáxias da sequência principal em z = 5.
- Apagamento rápido a partir de z ~ 5; prazo de ~100 milhões de anos (p. 5-6). Metade das estrelas formada até z ~ 5,2, cerca de 200 milhões de anos antes da época observada (resumo). Idade estelar no modelo delayed-tau: 198 (+44/−32) milhões de anos (p. 5).
- Não está totalmente apagada: "not completely quenched yet" (p. 5). Não detectada em raios X profundos do Chandra, o que não exclui núcleo ativo de baixa luminosidade (p. 6). Não observada com o ALMA até então (p. 5): **o gás não foi medido**.
- Quatro galáxias dentro de 150 kpc; três têm raio virial que se sobrepõe ao da central (~70 kpc) (resumo). É a região mais densa de galáxias massivas do COSMOS em 4,4 < zphot < 4,7 (p. 8).

### Amostra estatística (ART, p. 5-7)
- Tabela 3, galáxias com M* > 10¹⁰ M☉ (p. 6):

| Desvio para o vermelho | Galáxias massivas | Quiescentes | Fração (conta da redação) |
|---|---|---|---|
| 1,1-1,6 | 11.109 | 2.674 | 24,1% |
| 1,6-1,9 | 9.952 | 1.759 | 17,7% |
| 1,9-2,5 | 10.422 | 1.012 | 9,7% |
| 2,5-3,2 | 10.119 | 681 | 6,7% |
| 3,2-5,0 | 9.307 | 157 | 1,7% |
| Total (conta da redação) | 50.909 | 6.283 | 12,3% |

- Cortes: 1 < zphot < 5; completeza de 70% em massa; M* < 10^11,5 M☉; χ² reduzido < 5 (p. 6). Com limite de 10¹² M☉ nada muda.
- Quiescente = limite superior de 1σ da taxa de formação estelar 1 dex (10 vezes) abaixo da sequência principal de Popesso et al. (2023) (p. 6).
- Precisão do desvio fotométrico: quiescentes em 2 < z < 4, σNMAD = 0,03, mediana 0,011, 0,0% de erros grosseiros; todas em 1 < z < 5, 0,024, 0,008 e 6,5% (p. 5-6).
- Densidade: distância projetada à k-ésima vizinha, nk = k/(π rk²); excesso δ = (n − n̄)/n̄; fatia Δz = 0,036 × (1 + z) (p. 6). Só galáxias acima de 10¹⁰ M☉ contam para a densidade.
- 3ª vizinha: escala de grupo, r3 ~ 200 pkpc quando log(1+δ) ~ 1-1,5 (p. 7). 10ª vizinha: escala de protoaglomerado, r10 ~ 500-900 pkpc (p. 7).
- Rarefeito: log(1+δ) < 0; denso: 0 a 1; **grupo**: > 1, isto é, mais de 10 vezes a densidade média (p. 7-8). Variar o limiar em 1,0 ± 0,2 não altera as tendências.

### Resultados (ART, p. 7-11)
- Densidade média em torno das quiescentes maior que em torno das formadoras de estrelas por 3σ-5σ em z ≲ 3 e ~2σ em z > 3,2 (p. 7).
- Fração de quiescentes maior nas regiões densas, sobretudo log(1+δ) > 1, em todas as épocas, com a 3ª vizinha (p. 7). Com a 10ª vizinha, sem correlação significativa em 1,9 < z < 5; aumento claro em z < 1,9 (p. 7).
- Quiescentes em grupos como o de z = 4,53 "are not common" (p. 7).
- Massa: galáxias mais massivas têm fração maior de quiescentes em todas as épocas; em M* ≲ 10^10,5 M☉ a fração é quase nula em alto desvio (p. 7).
- Em z > 2,5 só as mais massivas mostram excesso aparente de quiescentes nas regiões densas (p. 8).
- Regressão logística, massa e ambiente juntos: em 1 < z < 3,2, massa com 60σ-20σ e ambiente com 4σ-2σ (p. 10); o ambiente passa de 95% de significância (p. 8). Em z > 3,2, sem correlação significativa, por causa do pequeno número de quiescentes, mas com coeficientes compatíveis com os das épocas posteriores (p. 8).
- *Downsizing*: frações parecidas para todas as massas em 3,2 < z < 5,0, para M* < 10¹¹ em 1,9 < z < 2,5 e para M* < 10^10,5 em 1,1 < z < 1,6 (p. 8).
- Figura B1, dez grupos: painel J (o grupo do estudo) com log(1+δ) = 2,45, o maior dos dez (p. 13); em número, ~280 vezes a densidade média (conta da redação). O painel F fica no protoaglomerado de z = 2,47.
- Seleções alternativas por cor (UVJ e NUVrJ) dão as mesmas tendências; UVJ seleciona mais quiescentes; com NUVrJ quase não sobra nenhuma em z > 4 (p. 11).

### Lido nos gráficos (aproximado)
- Figura 5, esquerda, 1,1 < z < 1,6: ~8% em densidade média ou pouco abaixo; ~22% em log(1+δ) ≈ 1,7; ~50% em ≈ 2,2 (barra de ~34% a mais de 65%). Em 3,2 < z < 5,0: ~2% subindo a ~5%, com barra até ~16%.
- Figura 6, galáxias mais massivas (log M* ≈ 11,4): ~63% na época mais recente e ~18% na mais remota.
- Figura 7, grupos com log M* > 11 em 2,5 < z < 3,2: ~55%, contra ~27% em região rarefeita.
- Figura 9: coeficiente do ambiente ~0,2-0,3; o da massa, ~2,4-4.

### Financiamento e agradecimentos (p. 11)
- JSPS, SOKENDAI, fundos dinamarqueses e Universidade Waseda. Dados do ESO, programa 179.A-2005. Reconhecem a relevância cultural do Maunakea.

## 3. Citações possíveis

1. "the physical drivers of this starburst and subsequent quenching remain unclear" (ART, p. 1)
2. "This group consists of at least three star-forming galaxies within 150 pkpc of the QG, suggesting a physical association necessary for galaxy quenching." (ART, p. 1)
3. "SFG2 has a slightly different redshift, but we cannot entirely rule out the solution that the galaxy is at the same redshift of the QG due to the low S/N of its spectrum." (ART, p. 4)
4. "While environment is one of the key drivers for quenching, stellar mass of galaxies is another key; most massive galaxies are quenched regardless of environment" (ART, p. 7)
5. "the small-scale (local) environment is more important to change the galaxy population at high redshift" (ART, p. 7)
6. "Therefore, this group is not common; rather, it is an example of accelerated evolution of massive galaxies by overabundance of galaxies inside the small-scale overdensity." (ART, p. 8)
7. "Deep and high resolution imaging data (such as from JWST) is required to confirm the evidence of mergers or interactions of the QG at z = 4.53." (ART, p. 9)
8. "there remains a possibility that potential QGs at high redshifts are being missed in current photometric selections" (ART, p. 9)
9. "the environmental dependence of the QG fraction is not very strong" (ART, p. 11, sobre 3 < z < 5)
10. "These processes might enhance the star formation activity and the activity of super massive black holes located at the centers of galaxies; and eventually stop a galaxy’s future star formation activity." (Kakimoto, NAOJ)
11. "However, our results did not show strong evidence that the quiescent galaxies are more common in galaxy group regions around 12.5 billion years ago" (Kakimoto, NAOJ)
12. "To further investigate how galaxies are distributed, we require more systems in that era which contain quiescent galaxies. We hope future observations with the Subaru Telescope will answer this question." (Kakimoto, NAOJ)

As falas de Kakimoto vêm do **comunicado do NAOJ**. O post do UT as repete sem indicar entrevista própria: não escrever "em entrevista ao Universe Today".

## 4. Ressalvas e limitações

- Correlação, não causa. Os verbos da fonte são "possibly driven", "likely enhances", "may contribute" (p. 1, 10, 11).
- O estudo de um grupo só é "a small and heterogeneous sample" (p. 5); por isso a parte estatística.
- Os desvios das vizinhas são **espectrofotométricos**, de espectros fracos somados às imagens, sem linha de emissão; a coluna de desvio puramente espectroscópico está vazia para elas (Tabela 2). O artigo e o comunicado falam em confirmação espectroscópica. Dizer "confirmou com o Subaru" é fiel, com a exceção da SFG2.
- Distâncias entre galáxias são projetadas no céu: distâncias mínimas.
- Em z > 3,2 há só 157 quiescentes, e o efeito do ambiente não é significativo. No nível das galáxias mais massivas o artigo vê uma correlação que persiste (resumo), mas a barra da eficiência nessa época inclui o zero (Figura 8, leitura de gráfico).
- A própria COSMOS-1047519 não passa no critério de quiescente quando se usam só imagens (p. 9, 12): pode haver outras perdidas.
- Não há imagem que mostre fusão ou interação no grupo (p. 9). Faltam galáxias de baixa massa para identificar o mecanismo (p. 10).
- Densidades vêm de desvios fotométricos, menos precisos a grandes distâncias (p. 6).

### Inconsistências e pontos de atenção
- **Figura B1**: a legenda impressa diz círculos = quiescentes e cruzes = formadoras de estrelas; o texto do Apêndice B (p. 12) e a legenda interna do gráfico dizem o contrário. Seguimos os dois últimos.
- **Massa da central**: log 10,71 na Tabela 2 (espectro e fotometria) e 11,18 na Figura B1 (catálogo fotométrico). O texto não comenta a diferença. O resumo de K24 traz ~10,8. Usar 10,71 (cerca de 50 bilhões de sóis).
- **Escala do ambiente**: ~200 pkpc (p. 1 e 7) e ~100 pkpc (p. 10).
- "Within 150 pkpc" (p. 1) contra 150,8 e 151 pkpc (p. 5): arredondamento.
- **Recorde**: p. 5 diz "the highest-redshift group with the QG at the center"; p. 7 restringe a "in the COSMOS field"; o NAOJ diz "the earliest small-scale galaxy group known to contain a quiescent galaxy". Atribuir sempre.
- O resumo diz que a dependência enfraquece em "z ≳ 3"; a análise usa o corte 3,2, e a conclusão, 3 < z < 5.
- **Mais massa, mais efeito?** O texto afirma isso, mas a Figura 8 não é uniforme: em 1,6 < z < 1,9 a eficiência das mais massivas fica perto de zero ou abaixo.

### Cuidados com o post do UT
- Situa a galáxia no "Cosmic Dawn"; 1,3 bilhão de anos após o Big Bang é depois disso. Não repetir.
- Diz que a galáxia ficou sem hidrogênio: nenhum dos dois artigos mediu o gás dela; o esgotamento é hipótese.
- Diz que a massa "clouds the issue". Pelo artigo: massa e ambiente atuam juntos; a massa pesa mais; a regressão separa os dois; o efeito do ambiente depende da massa e, em z > 2,5, só aparece nas mais massivas.

## 5. Mapa de contexto

- Antecedentes (FONTE): relação entre ambiente e tipo de galáxia (Dressler 1980; Bower et al. 1992); modelo de apagamento por massa e por ambiente com o SDSS em z < 1 (Peng et al. 2010); protoaglomerados (Overzier 2016, revisão); arqueologia estelar das elípticas (Thomas et al. 2005, 2010).
- Estado da área: há correlação entre densidade e fração de quiescentes até z = 1 (Darvish et al. 2016) e z = 2 (Shi et al. 2024); eficiência significativa até z ~ 3 (Darvish et al. 2016; Chartab et al. 2020) (p. 10).
- Resultados contrários: Singh et al. (2025), em z = 3,1, e Pan et al. (2025), em protoaglomerado de z = 2,6, não veem efeito do ambiente. Os autores atribuem parte da divergência à escala medida e, em Pan et al., à falta das galáxias mais massivas (p. 10).
- O que há de novo segundo os autores: o ambiente de **pequena escala** é o que mais se correlaciona com o apagamento em z > 2 (p. 10-11).
- Mecanismo proposto: em alto desvio, fusões e interações → surto de estrelas e atividade do buraco negro → gás consumido ou expulso. Em z < 2, retirada de gás em aglomerados maduros, que atinge sobretudo galáxias de baixa massa (p. 10-11).
- Destino provável: elípticas massivas ou galáxias mais brilhantes de aglomerados (p. 5).
- Próximos passos: imagem profunda (JWST) do grupo (p. 9); mais quiescentes confirmadas em alto desvio (p. 11); mais protoaglomerados com quiescentes (p. 10); novas observações com o Subaru (NAOJ).

### Conversão de tempo (CONTEXTO, conta da redação)
Cosmologia de Planck, idade atual de 13,8 bilhões de anos, que reproduz os números do NAOJ (12,5; 11,8-12,6). Com a cosmologia do artigo os valores ficam ~0,3 bilhão de anos menores: não misturar.

| z | há quantos bilhões de anos | idade do Universo (bilhões de anos) |
|---|---|---|
| 1,0 | 7,9 | 5,9 |
| 1,1 | 8,3 | 5,5 |
| 1,6 | 9,7 | 4,0 |
| 1,9 | 10,3 | 3,5 |
| 2,5 | 11,2 | 2,6 |
| 3,0 | 11,6 | 2,2 |
| 3,2 | 11,8 | 2,0 |
| 3,44 | 12,0 | 1,8 |
| 3,71 | 12,1 | 1,7 |
| 4,53 | 12,5 | 1,3 |
| 5,0 | 12,6 | 1,2 |

Distâncias (1 kpc = 3.262 anos-luz): 12,8 kpc = ~42 mil anos-luz; 75,0 = ~245 mil; 76,4 = ~249 mil; 150,8 = ~492 mil; 200 = ~650 mil; 500-900 = ~1,6-2,9 milhões.

## 6. Lacunas para o leitor leigo

- **Galáxia quiescente.** FONTE: taxa de formação estelar ao menos 10 vezes abaixo da típica para sua massa e época. CONTEXTO: não é galáxia morta; as estrelas continuam a brilhar, mas quase não nascem outras. Sem estrelas azuis novas, de vida curta, ela avermelha. A COSMOS-1047519 ainda formava ~10 sóis por ano (K24), mais que a Via Láctea de hoje (~1-2 por ano): "quiescente" é relativo.
- **Desvio para o vermelho (z).** CONTEXTO: a expansão do espaço estica a luz no caminho; quanto maior z, mais longa a viagem e mais antiga a imagem. Em z = 4,53 os comprimentos de onda chegam 5,53 vezes maiores.
- **Quebra de Lyman.** FONTE: queda do contínuo perto de Lyα causada pelo hidrogênio neutro (p. 3). CONTEXTO: Lyα tem 1216 Å no repouso; vezes 5,53, dá ~6.720 Å, justamente o degrau visto em ~6700 Å (conta da redação).
- **Desvio fotométrico e espectroscópico.** CONTEXTO: o primeiro estima a distância pelas cores em vários filtros; o segundo, pela luz decomposta. O primeiro serve para centenas de milhares de galáxias, com erro maior; o segundo exige horas de telescópio.
- **Quiloparsec físico.** FONTE: "p" indica distância própria (p. 2). CONTEXTO: 1 kpc são ~3.262 anos-luz; "físico" é a distância real naquela época, sem descontar a expansão posterior (a que desconta chama-se comóvel). O disco visível da Via Láctea tem ~100 mil anos-luz, e Andrômeda está a ~2,5 milhões.
- **Grupo, aglomerado e protoaglomerado.** CONTEXTO: grupos têm de poucas a dezenas de galáxias (a Via Láctea está no Grupo Local); aglomerados, centenas ou milhares. FONTE: protoaglomerados são regiões densas consideradas ancestrais dos aglomerados.
- **Sobredensidade e k-ésima vizinha.** FONTE: δ é o excesso em relação à média; mede-se a distância até a 3ª ou a 10ª vizinha. Vizinha perto significa bairro cheio. CONTEXTO: log(1+δ) = 1 são 10 vezes a média; 2 são 100 vezes.
- **Apagamento por massa e por ambiente.** FONTE: processos internos e externos (p. 1). CONTEXTO: nas massivas, a energia do buraco negro e o aquecimento do gás dificultam novas estrelas; no ambiente, colisões ou a retirada do gás fazem o papel.
- **Surto de formação estelar.** CONTEXTO: numa fusão, o gás perde rotação e cai para o centro, onde é comprimido e forma estrelas muito depressa, esvaziando o reservatório.
- **Núcleo ativo e retroalimentação.** CONTEXTO: gás que cai no buraco negro supermassivo libera energia em radiação, ventos e jatos, capaz de aquecer ou expulsar o gás da galáxia.
- **Pressão de arraste e estrangulamento.** CONTEXTO: no primeiro, o gás quente do aglomerado varre o da galáxia que o atravessa, como vento contra quem corre; no segundo, corta-se o reabastecimento e o gás restante se esgota.
- ***Downsizing*.** FONTE: as mais massivas se apagam primeiro e as menores depois (p. 7).
- **Sequência principal de formação estelar.** CONTEXTO: relação entre massa e taxa de nascimento de estrelas seguida pela maioria das galáxias ativas de uma época.
- **Sigma e 95%.** CONTEXTO: 2σ equivale a cerca de 5% de chance de flutuação (bilateral); 5σ é a exigência usual para descoberta em física de partículas.
- **Regressão logística.** CONTEXTO: técnica que estima a probabilidade de um "sim ou não" a partir de vários fatores ao mesmo tempo e separa o peso de cada um.
- **Subaru.** CONTEXTO: espelho principal de 8,2 metros, no Maunakea, Havaí, operado pelo NAOJ.

## 7. Analogias e cenas de abertura

Analogias:
1. Bairro: para saber se uma rua é cheia, meça a distância até a terceira casa, não a população da cidade; a décima casa já descreve o bairro inteiro.
2. Fogueira: uma ventania faz as chamas subirem e acaba com a lenha mais cedo; o surto que faz a galáxia brilhar é o mesmo que esgota o combustível (hipótese).
3. Fotografia plana: numa foto, um pássaro parece pousado na torre distante; só medir a profundidade diz se estão juntos. Foi esse o papel do espectro.

Aberturas:
1. Uma meia noite de março de 2024 no Maunakea: quatro pontos fracos entram juntos na mesma máscara do espectrógrafo, e cerca de 4 horas de luz decidem se são vizinhos ou coincidência.
2. O Universo com 1,3 bilhão de anos, em plena alta da formação de estrelas, e uma galáxia de 50 bilhões de sóis já quase parada, com uma companheira a cerca de 42 mil anos-luz (projetados).
3. O paradoxo da elíptica de hoje: um asilo de estrelas velhas cuja juventude foi um surto; é preciso olhar 12,5 bilhões de anos para trás para flagrar o momento da parada.

## 8. Inventário visual

O artigo tem 11 figuras (9 no corpo e 2 em apêndices); há 2 ilustrações de apoio. As 3 tabelas não foram extraídas.

- **fig01** · Figure 1 (p. 3): Figure 1. A pseudocolor image of the area around the QG (COSMOS-1047519) at zspec = 4.53 (red, VIRCAM/Ks band; green, VIRCAM/H band; blue, HSC/i band; H. J. McCracken et al. 2012; H. Aihara et al. 2022).
- **fig02** · Figure 2 (p. 4): Figure 2. Observed spectra of group members with Subaru/FOCAS (the blue line), spectral uncertainty (the yellow line), best-fitted SED from prospector (the red line), and photometry from COSMOS2020 (the black points). The spatial pixels (vertical axes) of 2D spectra on the upper panels are rescaled with the factor of 2. The right panels show the probability distribution of photometric redshift (the black line) and spectrophotometric redshift inferred from prospector (the red line).
- **fig03** · Figure 3 (p. 6): Figure 3. The stellar mass 70% completeness in COSMOS2020 (all galaxies, the pink line; QGs, the orange line; J. R. Weaver et al. 2023). The sky blue line shows the selected completeness limit for each redshift bin (Section 3.1). The dark color map shows the galaxy numbers at each redshift and stellar mass.
- **fig04** · Figure 4 (p. 6): Figure 4. The redshift evolution of overdensity values for massive QGs and SFGs (M* > 10^10 M⊙). Top panel: the significance of overdensity value for QGs against the average overdensity of SFGs according to the bins defined in Table 3. Here, σ = [δ(QG) − δ(SFG)]/√(σδ(QG)² + σδ(SFG)²) where σδ is a standard deviation of δ. Bottom panel: the average and the standard deviation of overdensity values at 1 < z < 5.
- **fig05** · Figure 5 (p. 7): Figure 5. Left panel: the fraction of QGs in overdensity bins (third nearest neighbor method). The uncertainty of the quiescent fraction is computed from (Bayesian) binomial confidence intervals (E. Cameron 2011). The fraction is shown only if there are more than four galaxies at each density bin. Right panel: the fraction of QGs in overdensity bins (10th nearest neighbor method).
- **fig06** · Figure 6 (p. 8): Figure 6. The fraction of QGs in stellar mass bins. The uncertainty is as in Figure 5.
- **fig07** · Figure 7 (p. 9): Figure 7. A QG fraction as functions of stellar mass and environment at 1 < z < 5. Environment is defined by three types (group, log(1 + δ) > 1; overdensity, 0 < log(1 + δ) < 1; and underdensity, log(1 + δ) < 0). The rainbow color shows the quiescent fraction at each stellar mass bin and density bin. The gray region represents no galaxies due to our sample selection (Section 3.1).
- **fig08** · Figure 8 (p. 9): Figure 8. The environmental quenching efficiency of galaxies as a function of stellar mass.
- **fig09** · Figure 9 (p. 9): Figure 9. Partial regression coefficients from a logistic regression analysis for mass quenching (â1) and environmental quenching (â2) as a function of redshift (the galaxy number density is from the third NN method). Both stellar mass and environment have positive coefficients, which indicates that QGs tend to be more massive and located in denser environment. A filled circle indicates that the coefficients are positive at more than 95% significance level, while the open circle means less than it.
- **fig10** · Figure A1 (p. 12): Figure A1. An sSFR distribution of galaxies at 1 < z < 5. The color selection methods are from UVJ (the orange histogram) and NUVrJ (the purple histogram). In the sSFR selection (the red histogram), we utilize the criteria of 1 dex below from the SFMS (P. Popesso et al. 2023). All galaxies (the black histogram) are from our sample selection (Section 3.1).
- **fig11** · Figure B1 (p. 13): Figure B1. A distribution of galaxies in groups at 1 < z < 5. The gray contours show the galaxy overdensity value (log(1 + δ)). The filled circles and crosses indicate the positions of QGs and SFGs, respectively, color coded by their photometric redshifts and with sizes scaled by their stellar masses. The sky-blue markers indicate galaxies with M* < 10^10 M⊙ that satisfy the mass completeness limit defined in Section 3.1 (i.e., galaxies not used for the environment measurement). Panel (J) corresponds to the group described in Section 2, and panel (F) is located within the protocluster at z = 2.47 (C. M. Casey et al. 2015).
- **fig12** · Imagem do comunicado do NAOJ (fora do artigo): An artist’s impression of the galaxy group discovered in this study, which contains a quiescent galaxy in the early Universe around 12.5 billion years ago. (Credit: NAOJ)
- **fig13** · Imagem do post do Universe Today (fora do artigo): These illustrations help explain what the researchers found in their work. The yellow galaxies represent galaxies that have stopped forming stars, and the other galaxies represent galaxies in the same group. Massive quiescent galaxies were found in galaxy groups between 11.8 and 12.6 billion years ago. They were more prevalent between 8 and 11.8 billion years ago, and even more common 8 billion years ago. Image Credit: NAOJ, Image created by S. Iwashita.

## 9. Imagens acrescentadas

Total da matéria: 15 imagens (11 do artigo, 1 do comunicado do NAOJ, 1 do post do Universe Today e 2 de acervo).

- **fig12** · Ilustração do comunicado do NAOJ, uso com crédito. É a mesma ut01 do post, aqui na versão maior. Rende mais na abertura ou na apresentação do grupo de COSMOS-1047519.
- **fig13** · Ilustração em três épocas (NAOJ, S. Iwashita), ut03 do post, uso com crédito. Rende mais ao lado da evolução da tendência ao longo do tempo.
- **fig14** · Campo COSMOS pelo VISTA (ESO, 2012), CC BY 4.0, https://www.eso.org/public/images/eso1213a/. É a região estudada, no infravermelho; rende mais ao lado da explicação do catálogo COSMOS2020 e da amostra estatística. Não dizer que COSMOS-1047519 está visível nela.
- **fig15** · Quinteto de Stephan pelo James Webb (NASA, ESA, CSA, STScI, 2022), conteúdo NASA em domínio público, https://science.nasa.gov/asset/webb/stephans-quintet-nircam-and-miri-composite-image/. É um grupo próximo, fora do estudo; rende mais ao lado da hipótese de colisões e fusões, sempre como interpretação, ou da explicação de vizinhança real e aparente (a galáxia da esquerda está em primeiro plano, como lembra o caso incerto da SFG2).

Fora: ut01 (repete a fig12) e ut02 (repete a fig01, extraída do artigo em resolução maior).
