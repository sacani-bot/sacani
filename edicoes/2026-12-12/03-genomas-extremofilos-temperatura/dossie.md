# Dossiê — Além da filogenia: padrões de sequência ligados à temperatura nos genomas de extremófilos

Fonte principal: Monireh Safari e Lila Kari, "Beyond phylogeny: pervasive temperature-associated sequence patterns in extremophile genomes suggest links to DNA physical properties", preprint no bioRxiv, versão 2, de 10 de dezembro de 2026 (DOI 10.64898/2026.06.16.732181). PDF oficial de 19 páginas: páginas 1 a 16 com o artigo (texto, figuras, tabelas, declarações e referências) e páginas 17 a 19 com as três figuras repetidas em tamanho grande, sem legenda. Licença CC BY 4.0. Estágio: preprint "not certified by peer review" (não certificado por revisão por pares). A primeira versão foi depositada em junho de 2026 (o DOI traz a data 2026.06.16 e foi registrado em 17 de junho de 2026, conforme o registro do DOI); a versão 2 saiu em 10 de dezembro de 2026. O dia exato da primeira versão não consta do PDF.

Pauta: post do Astrobiology.com de 12 de dezembro de 2026 (publicado às 13h27 no horário da Costa Leste dos EUA, 18h27 UTC), assinado por Keith Cowing, que reproduz o resumo do preprint, aponta para a versão 2 no bioRxiv e traz as categorias "Astrobiology, genomics" e as etiquetas "biochemistry, biosphysics [sic], DNA, epigenomics, extremophile, genome". O post não acrescenta dados ao resumo.

Material suplementar (Supplementary Materials, no Figshare, doi:10.6084/m9.figshare.c.8855816): NÃO foi baixado. O texto remete a ele para muitos detalhes (seções A a M, listadas no item 2.10). Nenhum número que só esteja no suplemento pode ser citado. A página HTML do bioRxiv devolveu verificação antirrobô e não foi lida.

---

## 1. Fato central em uma frase

Num preprint depositado em junho e revisto em 10 de dezembro de 2026 no bioRxiv (sem revisão por pares), Monireh Safari e Lila Kari, da Universidade de Waterloo (Canadá), aplicaram uma técnica estatística criada para achar "tópicos" em textos, a modelagem estrutural de tópicos (STM), às frequências de "palavras" curtas de DNA de 598 genomas de bactérias e arqueias e encontraram pequenas famílias muito seletivas de hexâmeros que distinguem micróbios amantes do calor (termófilos) e do frio (psicrófilos) mesmo depois de descontado o parentesco evolutivo, um sinal que não se reduz à proporção de G+C e que é compatível com propriedades físicas conhecidas do DNA, como o empilhamento de bases e a flexibilidade da dupla hélice; importa porque sugere que a temperatura deixa uma assinatura espalhada pelo genoma inteiro, e não só em genes isolados, embora o trabalho seja computacional e não demonstre causa.

---

## 2. Inventário de dados (na ordem das seções do PDF)

Convenção: "p. N" é a página impressa do artigo (igual à página do PDF). Números copiados exatamente como no PDF. O que for cálculo ou leitura da redação vem marcado como tal.

### 2.1 Cabeçalho, autoria e resumo (p. 1)

- Cabeçalho de todas as páginas: "bioRxiv preprint doi: https://doi.org/10.64898/2026.06.16.732181; this version posted December 10, 2026. The copyright holder for this preprint (which was not certified by peer review) is the author/funder, who has granted bioRxiv a license to display the preprint in perpetuity. It is made available under a CC-BY 4.0 International license." (p. 1 a 16)
- Título: "Beyond phylogeny: pervasive temperature-associated sequence patterns in extremophile genomes suggest links to DNA physical properties" (p. 1).
- Autoria: Monireh Safari (1) e Lila Kari (1, autora correspondente, com o asterisco). Afiliação 1: David R. Cheriton School of Computer Science, University of Waterloo, Waterloo, Ontario, Canada (p. 1). Contato de correspondência no PDF: e-mail institucional de Lila Kari (não reproduzir na matéria).
- Resumo (p. 1), pontos: temperatura é "fundamental constraint" dos sistemas biológicos; como a temperatura ótima de crescimento se reflete na organização das sequências em escala de genoma "remains incompletely understood"; as distribuições de sequências curtas de DNA em todo o genoma contêm um sinal "robust" ligado à temperatura "that extends beyond shared ancestry"; método: structural topic modelling sobre perfis de frequência de 6-mers e 9-mers canônicos de "genome proxies" de bactérias e arqueias; famílias de motivos ligadas a termófilos e psicrófilos; bactérias termófilas: hexâmeros "C-stacked, G-stacked and CG-periodic"; bactérias psicrófilas: motivos de baixa complexidade "A-run, T-run and AT-run"; arqueias termófilas: família "CTAG-centred" distinta; as famílias se repetem em linhagens diversas e suas frequências são consistentes entre proxies amostradas de forma independente; constituem "only a small, highly selective subset" dos motivos ricos em G+C e em A+T possíveis; o sinal envolve "specific sequence architectures rather than nucleotide composition alone"; os padrões são "consistent with" propriedades físicas do DNA dependentes da sequência, "including base stacking and conformational flexibility".
- Palavras-chave (p. 1): Structural Topic Modelling; extremophiles; bacteria; archaea; thermophiles; psychrophiles; DNA stability; DNA flexibility; sequence-dependent DNA physical properties.

### 2.2 Introdução (p. 2 e 3)

- Os "higher-order short DNA motifs" estudados são k-mers canônicos com k = 6 e k = 9, "considered collectively across the genome" (p. 2).
- Achados resumidos: esses motivos "systematically distinguish thermophilic and psychrophilic microorganisms"; a temperatura ótima estaria associada a "pervasive higher-order sequence constraints acting across the genome, rather than with isolated genes or simple shifts in nucleotide composition alone" (p. 2).
- Definições de temperatura na introdução: termófilos e hipertermófilos com crescimento ótimo acima de 45°C e de 80°C, respectivamente; psicrófilos com ótimo abaixo de 20°C (refs. [1][2]; p. 2).
- Sinais de adaptação térmica já foram identificados em vários níveis: proteínas, estruturas de RNA e composição de nucleotídeos (refs. [3][4]; p. 2). Mas "the specific motif families and higher-order sequence structures linked to optimal growth temperature remain to be elucidated" (p. 2).
- Conteúdo de G+C: embora confira maior estabilidade termodinâmica, análises comparativas não mostram correlação consistente, em escala de genoma, entre G+C e temperatura ótima "once phylogeny is accounted for" (refs. [5][6][7]); há correlações fortes em RNAs estruturais, onde mais G+C estabiliza estruturas secundárias em temperaturas altas (ref. [5]) (p. 2).
- Biofísica do DNA: a estabilidade da dupla hélice é governada "primarily by base-stacking interactions rather than base composition" (refs. [8][9][10]); propriedades mecânicas do DNA dependem do contexto de sequência em escalas de tetra- e hexanucleotídeos (refs. [11][12]) e são distribuídas de forma não aleatória pelos genomas (refs. [13][14]) (p. 2).
- Métodos sem alinhamento baseados em frequências de k-mers: padrões de ordem baixa (por exemplo k = 3), que refletem sobretudo o uso de códons e a composição, já previram temperatura ótima e detectaram sinais ambientais em genomas de extremófilos (refs. [15][16][17]); mas só no nível do genoma, "without identifying the specific motifs driving them or interpreting their biological basis" (p. 2).
- STM é descrita como "a statistical method used in Natural Language Processing (NLP) for discovering hidden topics in large text collections" (p. 2).
- STM identifica classes latentes de motivos cuja prevalência se associa à categoria de temperatura, "while controlling for phylogenetic effects" (p. 3).
- O sinal "is not reducible to overall G+C content: genomes with similar base composition can exhibit markedly different motif distributions"; a discriminação vem de "structured combinations and positional arrangements of nucleotides", recuperadas de forma consistente para k = 6 e k = 9 e em táxons diferentes (p. 3).
- Ressalva da própria introdução: "Although the mechanisms underlying these patterns may be multifactorial", as propriedades físicas do DNA "are likely to represent an important component" do sinal (p. 3).

### 2.3 Métodos: conjunto de dados (p. 3 e 4; Tabela 1; Figura 1)

- "Temperature Dataset", introduzido nas refs. [16][17]: 598 genomas, sendo 369 de bactérias e 229 de arqueias (p. 3).
- Categorias por temperatura ótima de crescimento (o artigo usa a sigla OTG, "optimal temperature for growth"): psicrófilos, OTG < 20°C; mesófilos, OTG de 20–45°C; termófilos, OTG > 45°C; categorias da ref. [18] (p. 3).
- Tabela 1 (p. 3 e 4), diversidade taxonômica (Genomes / Phyla / Classes / Orders / Families / Genera):
  - Bactérias, termófilos: 123 / 15 / 20 / 26 / 30 / 50
  - Bactérias, psicrófilos: 140 / 4 / 4 / 6 / 13 / 19
  - Bactérias, mesófilos: 106 / 3 / 3 / 6 / 10 / 14
  - Bactérias, total: 369 / 15 / 21 / 31 / 49 / 81
  - Arqueias, termófilos: 137 / 6 / 13 / 17 / 29 / 63
  - Arqueias, psicrófilos: 8 / 2 / 4 / 4 / 5 / 7
  - Arqueias, mesófilos: 84 / 4 / 6 / 7 / 20 / 45
  - Arqueias, total: 229 / 6 / 13 / 18 / 42 / 101
  - Nota da tabela: o total de cada domínio conta genomas e táxons únicos; táxons presentes em mais de uma categoria contam uma vez só.
- Cálculos da redação a partir da Tabela 1: 260 termófilos (123 + 137), 148 psicrófilos (140 + 8) e 190 mesófilos (106 + 84); bactérias são 61,7% do conjunto e arqueias, 38,3%; cerca de 95% dos psicrófilos (140 de 148, ou 94,6%) são bactérias.
- Figura 1 (p. 4): diagrama em anéis ("sunburst") da diversidade taxonômica, do domínio (anel interno) ao filo (anel do meio) e ao rótulo de temperatura (anel externo); largura do arco proporcional ao número de genomas; cores: termófilo laranja, mesófilo verde, psicrófilo azul. Leitura da redação na figura: filos bacterianos rotulados Firmicutes, Proteobacteria, Bacteroidota, Actinobacteriota, Deinococcota, Firmicutes_a, Thermotogota, Firmicutes_b, Aquificota, Firmicutes_e, Verrucomicrobiota, Dictyoglomota, Thermodesulfobiota, Acidobacteriota e Cyanobacteria (15, como na Tabela 1); filos de arqueias rotulados Halobacteriota, Thermoproteota, Methanobacteriota_b, Methanobacteriota, Methanobacteriota_a e Thermoplasmatota (6). Os psicrófilos aparecem sobretudo em Proteobacteria e Bacteroidota (e um arco em Actinobacteriota); entre as arqueias, só arcos estreitos de psicrófilos (por exemplo em Halobacteriota). Halobacteriota tem o maior arco de mesófilos entre as arqueias.
- Detalhamento por domínio no nível filo–classe: só no suplemento, Seção A (p. 3).

### 2.4 Métodos: "genome proxies" e perfis de k-mers (p. 4)

- Seguindo a ref. [17], cada genoma é representado por R = 10 "genome proxies" independentes: fragmentos compostos de DNA de comprimento fixo, 100 kbp, montados a partir de subfragmentos amostrados ao acaso ao longo do genoma (p. 4).
- A assinatura genômica de cada proxy é o seu vetor de frequências de k-mers canônicos; k-mer canônico é "the lexicographically smaller of a k-mer and its reverse complement" (refs. [17][16]) (p. 4).
- Cada proxy é tratada como um documento independente no corpus da STM, com o genoma de origem registrado para agrupar no nível de genoma nos testes de significância (p. 4).
- Cálculo da redação: 598 genomas × 10 proxies = 5.980 "documentos"; cada genoma contribui com 10 × 100 kbp = 1 milhão de pares de bases amostrados (soma das proxies; o texto não diz se os subfragmentos podem se repetir entre proxies).

### 2.5 Métodos: modelagem estrutural de tópicos (p. 5)

- STM, ref. [19] (Roberts et al., 2014). Cada proxy é um documento e cada k-mer canônico, uma palavra; tópicos são grupos de k-mers que tendem a co-ocorrer; a STM estima como a prevalência dos tópicos varia entre as categorias de temperatura "while controlling for genus-level phylogenetic structure" (p. 5).
- Especificação do modelo, covariáveis e ajuste: suplemento, Seções B–F (p. 5).
- Robustez: cada configuração foi ajustada 10 vezes com sementes aleatórias diferentes; tópicos alinhados entre rodadas por similaridade de cosseno das distribuições de k-mers (p. 5).
- "Driving k-mers": os k-mers mais característicos de um tópico em relação aos outros, medidos por um escore de distintividade baseado na divergência de Kullback–Leibler (KL), comparando cada tópico com o tópico mais parecido (ref. [20], Wang e Mount, 2024) (p. 5). Detalhes nas Seções E e F do suplemento.

### 2.6 Resultados: montagem (p. 5)

- Perfis avaliados: k = 6 e k = 9 (p. 5).
- Para k < 6 a STM "did not converge", possivelmente porque os vocabulários pequenos (32, 136 e 512 k-mers canônicos distintos para k = 3, 4 e 5) dariam pouca variação entre proxies (p. 5).
- Número de tópicos T escolhido com o diagnóstico searchK (ref. [21], pacote STM para R) para cada combinação de domínio, comparação e k (p. 5).
- Tópicos com estabilidade abaixo de 0,8 foram excluídos; driving k-mers dos demais identificados pelo escore de distintividade KL (suplemento, Seções F e G) (p. 5).
- Notação: sobrescritos "bac" e "arc" = bactérias e arqueias; subscritos "thr" e "psy" = termófilos e psicrófilos (p. 5 e 6).
- Cálculo da redação (não está no artigo): há 4^6 = 4.096 hexâmeros, que se reduzem a 2.080 canônicos (64 deles são palíndromos, iguais ao próprio complemento reverso); desses, 720 são ricos em G+C (pelo menos 4 G/C), 720 ricos em A+T e 640 equilibrados (3 G/C). Para k = 9 há 262.144 sequências e 131.072 canônicas, metade (65.536) rica em G+C (≥ 5 G/C) e metade rica em A+T. Esses números conferem com os 720 e os 65.536 citados pelo artigo.

### 2.7 Resultados: hexâmeros dos termófilos (p. 5 a 8; Figura 2; Tabela 2)

- Bactérias, termófilos × mesófilos (T = 5): dois tópicos de driving hexamers "exclusively G+C-rich": T(I)bac thr, com 30 hexâmeros, e T(II)bac thr, com 26; juntos, "only 7.8%" de todos os hexâmeros canônicos ricos em G+C possíveis (rico em G+C = pelo menos quatro bases G/C); recuperados em 15 filos (p. 5).
- "Driving hexamers": hexâmeros distintivos de um tópico e retidos de forma reprodutível entre rodadas independentes da STM (p. 5).
- Logotipos de sequência (refs. [22][23]) nos painéis a e b da Figura 2 (p. 6). A comparação termófilos × psicrófilos é "consistent" e está no suplemento, Seção H (p. 6).
- Arqueias, termófilos × mesófilos (T = 7): um tópico, Tarc thr, com 16 driving hexamers numa família centrada em CTAG; 14 deles contêm o tetranucleotídeo CTAG; 7 de 16 (43.8%) atendem ao critério de rico em G+C; o sinal das arqueias termófilas é caracterizado por padrões centrados em CTAG "rather than only G+C enrichment"; recuperado em 6 filos; logotipo no painel c da Figura 2 (p. 6). (Conferido pela redação na lista da Tabela 2: 14 contêm CTAG; os dois que não contêm são AGCCTA e AGGCTA; 7 têm quatro G/C.)
- A STM não identificou tópicos estáveis de famílias de motivos com k < 6, "consistent with previous studies showing that canonical 1-mer (G+C content) profiles have limited discriminatory power for environment-type classification in extremophiles" (refs. [16][17]) (p. 6 e 7). Conclusão do trecho: o sinal vem de famílias de motivos "highly selective, co-occurring" e não da composição geral (p. 7).
- Tabela 2 (p. 7 e 8), "Co-occurring overrepresented canonical 6-mers per STM topic":
  - Bactérias, thermo_meso, T(I)bac thr, super-representados em termófilos, n = 30, "C- or G-stacked": ACCCCC, AGGAGG, AGGCCC, AGGGCC, AGGGGG, CACCCC, CCACCC, CCAGGA, CCAGGG, CCCAGG, CCCCCA, CCCCCC, CCCCCG, CCCCGG, CCCCTC, CCCGGG, CCCTCC, CCTCCC, CCTGGA, CTCCCC, CTCCTC, GAGGCC, GAGGGC, GCCCCC, GCCTCC, GGCCCA, GGCCCC, GGGCCA, GGGCCC, GGGGGA.
  - Bactérias, thermo_meso, T(II)bac thr, termófilos, n = 26, "CG-periodic": ACGCGC, AGCGCG, CAGCGC, CCGCGA, CCGCGC, CCGTCG, CGACCG, CGACGC, CGAGCG, CGCAGC, CGCGAC, CGCGCA, CGCGCC, CGCGCG, CGCGGC, CGCGTC, CGCTGC, CGGCGC, CGTCGC, CTCGAC, CTGCGC, GCGCGA, GCGCGC, GCGGCA, GCTCGA, GGCGAC.
  - Bactérias, psychro_meso, Tbac psy, psicrófilos, n = 26, "A-, T-, or AT-runs": AAAAAA, AAAAAT, AAAAGA, AAAATA, AAAATT, AAAGAA, AAATAA, AAATAT, AAATTA, AAATTT, AAGAAA, AATAAA, AATTAA, AATTAT, AATTGT, AATTTA, AATTTC, AGAAAT, ATTAAA, ATTATA, ATTTAA, ATTTTA, TAAAAA, TTAAAA, TTAGAA, TTTAAA.
  - Arqueias, thermo_meso, Tarc thr, termófilos, n = 16, "CTAG-centered": ACCTAG, ACTAGG, AGCCTA, AGCTAG, AGGCTA, CCCTAG, CCTAGA, CCTAGC, CCTAGG, CGCTAG, CTAGAG, CTAGCC, CTAGGA, CTAGGC, GCTAGA, GCTAGC.
- Conferência da redação: nenhum hexâmero de T(I)bac thr nem de T(II)bac thr contém o passo TA (TpA), como o artigo afirma; 17 dos 30 de T(I)bac thr contêm GG, como o artigo afirma (p. 9).

### 2.8 Resultados: hexâmeros dos psicrófilos (p. 7)

- Bactérias, psicrófilos × mesófilos (T = 3): um tópico, Tbac psy, com 26 driving hexamers, todos "exclusively A+T-rich", coerente com o menor G+C dos genomas de psicrófilos, e "comprising only 3.6% of the 720 possible canonical A+T-rich hexamers"; o mesmo padrão aparece na comparação psicrófilos × termófilos (suplemento, Seção H); recuperados em 4 filos; logotipo no painel d da Figura 2; ao contrário dos termófilos, são "low-complexity A-, T-, or AT-runs" (p. 7).
- Arqueias psicrófilas: só 8 genomas, "insufficient for reliable STM application"; analisadas à parte (suplemento, Seção I). Projetados no espaço de tópicos dos psicrófilos bacterianos, 5 dos 8 genomas de arqueias psicrófilas mostraram "dominant loading" na família de baixa complexidade rica em AT; isso sugere que o viés "may extend to at least some archaeal psychrophiles" (p. 7).

### 2.9 Resultados: 9-mers (p. 8)

- "The k = 9 results are consistent with k = 6" (p. 8).
- Todos os 30 driving 9-mers dos termófilos bacterianos (T = 5) são ricos em G+C (≥ 5 G/C), cobrindo "only 0.046%" de todos os 65,536 9-mers canônicos ricos em G+C possíveis; 90% contêm um hexâmero super-representado como subsequência (cálculo da redação: 27 de 30) (p. 8).
- Todos os 21 driving 9-mers dos psicrófilos bacterianos (psychro_meso, T = 3) são ricos em A+T (≥ 5 A/T) e todos contêm um hexâmero super-representado; cobrem "only 0.032%" dos 65,536 9-mers canônicos ricos em A+T possíveis (p. 8).
- Arqueias termófilas: "Only four archaeal thermophile 9-mers passed the topic stability filters, forming a weak motif signal" (p. 8).
- Listas completas e logotipos dos 9-mers: suplemento, Seções J e K (p. 8).

### 2.10 Resultados: semelhança entre domínios em dois pares de termófilos (p. 8 e 9; Figura 3)

- Pergunta: espécies individuais de domínios diferentes poderiam mostrar uso parecido de motivos sob condições ambientais compartilhadas? (p. 8)
- Dois pares bactéria–arqueia termófilos identificados antes na ref. [17] como portadores de assinaturas genômicas muito parecidas "despite maximal taxonomic divergence" (p. 8):
  - Par 1: Thermoanaerobacterium thermosaccharolyticum (bactéria) e Caldisphaera lagunensis (arqueia); na legenda da Figura 3, "both polyextremophiles thriving at high temperature and low pH" (p. 9).
  - Par 2: Thermotoga petrophila (bactéria) e Geoglobus acetivorans (arqueia); na legenda, "both isolated from high-temperature hydrothermal environments" (p. 9). Ver alerta no item 4.
- Para cada par: distâncias de Manhattan normalizada e de Jensen–Shannon (JS) entre os perfis de frequência de hexâmeros canônicos das duas espécies, restritas aos driving hexamers de T(I)bac thr, T(II)bac thr e Tarc thr, comparadas a linhas de base de termófilos dentro de cada domínio (p. 8). A linha de base é a distância média par a par entre genomas termófilos do mesmo domínio (legenda da Figura 3, p. 9).
- Resultado: nos dois pares a distância bactéria–arqueia foi "substantially smaller than the mean within-domain distance across all three driving hexamer sets", com distâncias JS e de Manhattan normalizada "approximately 12-58% and 17-61% lower, respectively" (p. 8).
- Leitura aproximada do gráfico pela redação (o artigo NÃO publica os valores; não citar como número do estudo): painel a (C/G empilhados): par 1 ≈ 0,26 (Manhattan) e ≈ 0,14 (JS); par 2 ≈ 0,21 e ≈ 0,12; média de bactérias termófilas ≈ 0,43 e ≈ 0,22. Painel b (periódicos em CG): par 1 ≈ 0,32 e ≈ 0,18; par 2 ≈ 0,40 e ≈ 0,22; média ≈ 0,48 e ≈ 0,25. Painel c (CTAG): par 1 ≈ 0,21 e ≈ 0,11; par 2 ≈ 0,41 e ≈ 0,22; média de arqueias termófilas ≈ 0,53 e ≈ 0,27. Essas leituras são compatíveis com as faixas de 12–58% (JS) e 17–61% (Manhattan) do texto: o menor ganho é o do par 2 no painel b e o maior, o do par 1 no painel c.
- Interpretação do artigo: "although dominant thermophile-associated motif families differ between bacteria and archaea overall, individual species from the two domains can exhibit similar usage of these motif sets under shared high-temperature conditions" (p. 8).

### 2.11 Discussão: as quatro famílias e a física do DNA (p. 8 a 10)

- As famílias identificadas formam "four distinct topic families, each recovered consistently across comparison settings and extending coherently to the 9-mer scale": T(I)bac thr (C ou G empilhados), T(II)bac thr (periódicos em CG), Tbac psy (A, T ou AT em sequência, baixa complexidade) e Tarc thr (centrada em CTAG) (p. 8 e 9). Ver tensão com os 9-mers das arqueias no item 4.
- Estudos anteriores mostram que propriedades estruturais e mecânicas do DNA dependem do contexto local, inclusive na escala de hexanucleotídeos (refs. [24][12]) (p. 9).
- T(I)bac thr: dominado por motivos de C ou G empilhados; "notably, the TpA dinucleotide step is entirely absent"; estudos anteriores acharam o TpA "the most conformationally flexible" (ref. [12]); a ausência de TpA "suggests depletion of locally flexible sequence contexts"; o empilhamento de bases é "the main stabilizing factor in the DNA double helix", e passos com G e C contribuem mais para a estabilidade de empilhamento que os com A e T (ref. [10]) (p. 9).
- 17 dos 30 hexâmeros de T(I)bac thr contêm pelo menos um dinucleotídeo GG ("bias toward G-stacked sequence contexts"); guaninas consecutivas formam interações de empilhamento particularmente estáveis, com rigidez local extra (ref. [12]) (p. 9).
- G-quádruplex: sequências ricas em G capazes de formar G-quádruplex são enriquecidas em genomas de bactérias termófilas (ref. [25], Ding et al., 2018, ordens Deinococcales e Thermales); estudo recente mostrou que o potencial de G-quádruplex, especificamente em regiões do gene do RNA ribossômico 16S, se correlaciona positivamente com temperatura ótima alta entre procariontes, "whereas genomic G+C content does not" (ref. [26], Lyu et al., 2025) (p. 9). O artigo conclui que motivos G-empilhados enriquecidos "may contribute to G-quadruplex potential in functional genomic regions" (p. 10).
- T(II)bac thr (26 hexâmeros): estrutura periódica em CG pronunciada e ausência completa de TpA; a periodicidade CG se liga a passos CpG/GpC repetidos; sequências ricas em CpG já foram identificadas como regiões relativamente rígidas (ref. [12]), e seu enriquecimento "may therefore reflect reduced local flexibility at high temperature"; interpretação complementar: o arranjo periódico de CpG/GpC pode influenciar a resposta do DNA ao estresse torcional (ref. [27]), relevante na replicação e na transcrição em alta temperatura; "Whether this mechanism underlies the enrichment of T(II)bac thr remains an open question requiring further experimental investigation" (p. 10).
- Tbac psy: todos os 26 são sequências de A, T ou AT (exemplos citados: AAAAAA, TTAAAA, AAAATA, ATTTTA); TpA está entre os passos mais flexíveis (refs. [12][14]) e motivos alternados ricos em A+T contêm passos flexíveis repetidos; contextos ricos em A+T têm contribuição de empilhamento mais fraca (ref. [10]); o enriquecimento "is consistent with a shift toward sequence contexts with lower local duplex stability and potentially greater local deformability"; "Such properties may help maintain local DNA flexibility at low temperatures, where molecular motion is reduced" (p. 10).
- Tarc thr: família centrada em CTAG, diferente das famílias bacterianas; o achado "differs from earlier reports of CTAG depletion", vindos sobretudo de genomas de haloarqueias (refs. [28][29]) e de duas arqueias metanogênicas termófilas, Methanococcus jannaschii e Methanobacterium thermoautotrophicum (ref. [30]); o conjunto atual tem 229 genomas de arqueias, 137 termófilos de ampla gama taxonômica; hexâmeros com CTAG são consistentemente enriquecidos e co-ocorrentes; uma análise separada de frequência de motivos mostra que CTAG ocorre 3.41 vezes mais ("3.41-fold more frequently") em arqueias termófilas que em arqueias mesófilas; o enriquecimento "may be a more widespread feature of thermophilic archaeal genomes than previously recognized" (p. 10).
- Paradoxo apontado pelo artigo: CTAG contém o passo flexível TpA, que nas bactérias se associa aos psicrófilos; isso sugere que a organização ligada a altas temperaturas "may differ between domains, rather than reflecting a universal shift toward maximal duplex rigidity" (p. 10).

### 2.12 Discussão: robustez e distribuição no genoma (p. 10 e 11)

- Estabilidade entre as dez proxies de cada espécie: coeficientes de variação medianos dentro do genoma de 6.2% a 10.8% nas quatro famílias (suplemento, Seção M) (p. 11).
- Regiões codificantes × intergênicas: com 460 genomas (76.9% do conjunto) retidos após triagem de anotação (cálculo da redação: 138 genomas ficaram de fora), as quatro famílias aparecem tanto em sequências codificantes de proteínas (CDS) quanto em DNA intergênico; depois de normalizar pelo comprimento da região, os motivos periódicos em CG das bactérias termófilas (T(II)bac thr) foram enriquecidos em CDS, enquanto os motivos de C/G empilhados (T(I)bac thr) e os de A/T/AT dos psicrófilos (Tbac psy) foram enriquecidos no DNA intergênico; os motivos CTAG das arqueias (Tarc thr) não mostraram preferência regional significativa (suplemento, Seção L) (p. 11).
- CDS correspondem em média a cerca de 86.2% do comprimento do genoma nos genomas dessa análise, "a marked imbalance in genomic coverage"; por isso, "the results do not currently support a general conclusion about preferential localization" (p. 11).

### 2.13 Discussão: os pares entre domínios e a transferência horizontal (p. 11)

- Globalmente, bactérias e arqueias parecem usar famílias diferentes de motivos ligados a termófilos; mas os dois pares examinados mostram frequências "unusually similar" nos conjuntos de motivos bacterianos e arqueanos (p. 11).
- Transferência horizontal de genes (HGT): examinada em estudo anterior; comparações BLAST dos mesmos pares mostraram só 1-2% de cobertura da consulta ("query coverage") com discontiguous megablast (ref. [17]), "providing little evidence that extensive recent HGT is responsible" pela semelhança (p. 11).
- Conclusão do trecho: "in some cases, the temperature-associated signal can partially override the expected taxonomic signature in genome-wide hexamer motif usage" (p. 11).

### 2.14 Trabalhos futuros (p. 11 e 12)

- Metodologia: STM achou tópicos estáveis para hexâmeros e 9-mers, mas não convergiu para k < 6; motiva outras abordagens para motivos mais curtos (p. 11).
- Análises restritas a genes centrais de cópia única ("core single-copy genes") poderiam testar se os padrões persistem em sequências conservadas, herdadas verticalmente (p. 12).
- A análise CDS × intergênica usou 76.9% dos genomas; mais anotação pode refinar os padrões (p. 12).
- Mecanismos: os elos propostos com estabilidade, rigidez e flexibilidade do DNA são coerentes com evidências estabelecidas, mas "direct quantitative testing of the identified motifs through computational modelling or experimental measurements would provide stronger mechanistic validation"; as famílias diferem muito e seus efeitos podem diferir; "Other molecular and evolutionary processes may additionally contribute to the observed patterns" (p. 12).
- Amostragem: só 8 genomas de arqueias psicrófilas; ampliar a amostragem permitiria caracterização mais definitiva; estender a conjuntos maiores de extremófilos e a outras variáveis ambientais (p. 12).

### 2.15 Conclusões (p. 12)

- O sinal é "robust and selective" e "not explained by simple shifts in G+C or A+T content alone", mas pelo enriquecimento repetido de famílias específicas de hexâmeros co-ocorrentes (p. 12).
- "Remarkably, among the 720 possible G+C-rich hexamers, only 56 are associated with bacterial thermophiles, while among the 720 possible A+T-rich hexamers, only 26 are associated with bacterial psychrophiles" (p. 12). (56 = 30 + 26 dos dois tópicos termófilos; 56/720 = 7,8%, coerente com a p. 5.)
- Consistência entre proxies e presença em CDS e DNA intergênico sustentam a natureza "genome-wide" do sinal (p. 12).
- As classes de motivos "are consistent with sequence architectures expected to confer distinct DNA physical properties, including differences in stability, stacking and flexibility"; as arquiteturas "may contribute to DNA physical properties relevant to optimal growth temperature", e o sinal "extends beyond phylogenetic history and nucleotide composition" (p. 12).

### 2.16 Declarações (p. 13)

- Ética: não exigiu aprovação de comitê (p. 13).
- Dados: os 598 genomas, identificadores de montagem e metadados estão na ref. [31] (Safari e Butler, Zenodo, 2025, doi 10.5281/zenodo.17148767, versão 1.0.0); todo o código está no GitHub, repositório Kari-Genomics-Lab/extremophile_motif; suplemento na ref. [32] (Figshare, 2026) (p. 13).
- Uso de IA: "limited to verification of literature references and minor language and stylistic refinements"; os prompts e respostas não foram guardados (p. 13).
- Contribuições: M.S., investigação, metodologia, validação, redação do original, revisão e edição; L.K., investigação, supervisão, validação, revisão e edição (p. 13).
- Conflito de interesses: nenhum declarado (p. 13).
- Financiamento: Natural Sciences and Engineering Research Council of Canada (NSERC), Discovery grant RGPIN-2023-03663 para L.K. (p. 13).

---

## 3. Citações possíveis (originais em inglês)

1. "Temperature is a fundamental constraint on biological systems" (p. 1)
2. "genome-wide distributions of short DNA sequences contain a robust temperature-associated signal that extends beyond shared ancestry" (p. 1)
3. "they constitute only a small, highly selective subset of possible G+C-rich and A+T-rich sequence motifs" (p. 1)
4. "the temperature-associated signal involves specific sequence architectures rather than nucleotide composition alone" (p. 1)
5. "genomes with similar base composition can exhibit markedly different motif distributions" (p. 3)
6. "Although the mechanisms underlying these patterns may be multifactorial, our findings indicate that sequence-dependent DNA physical properties are likely to represent an important component of this temperature-associated genomic signal." (p. 3)
7. "the absence of TpA in the hexamers of T(I)bac thr suggests depletion of locally flexible sequence contexts" (p. 9)
8. "Such properties may help maintain local DNA flexibility at low temperatures, where molecular motion is reduced." (p. 10)
9. "enrichment of CTAG-centered motifs may be a more widespread feature of thermophilic archaeal genomes than previously recognized" (p. 10)
10. "high-temperature-associated sequence organization may differ between domains, rather than reflecting a universal shift toward maximal duplex rigidity" (p. 10)
11. "Whether this mechanism underlies the enrichment of T(II)bac thr remains an open question requiring further experimental investigation." (p. 10)
12. "the results do not currently support a general conclusion about preferential localization" (p. 11)
13. "in some cases, the temperature-associated signal can partially override the expected taxonomic signature in genome-wide hexamer motif usage" (p. 11)
14. "direct quantitative testing of the identified motifs through computational modelling or experimental measurements would provide stronger mechanistic validation" (p. 12)
15. "Remarkably, among the 720 possible G+C-rich hexamers, only 56 are associated with bacterial thermophiles" (p. 12)
16. "Only eight archaeal psychrophile genomes were available in the present dataset" (p. 12)

Atribuição: citar como texto do artigo ("escreveram Safari e Kari no artigo", "segundo o estudo", "a dupla de Waterloo"), nunca como entrevista; sem "as autoras" ou "os autores" para as duas pessoas.

---

## 4. Ressalvas, limitações e alertas

Declaradas pela própria fonte:
- Estudo estatístico e computacional: as ligações com propriedades físicas do DNA são "consistent with" evidências conhecidas; falta teste quantitativo direto por modelagem ou experimento (p. 12). Não houve medida de estabilidade ou flexibilidade de DNA em laboratório. Nada demonstra causa.
- Os mecanismos "may be multifactorial"; outros processos moleculares e evolutivos podem contribuir (p. 3 e 12).
- STM não convergiu para k < 6 (p. 5 e 11).
- Só 8 genomas de arqueias psicrófilas, insuficientes para a STM (p. 7 e 12).
- Para 9-mers, só quatro 9-mers de arqueias termófilas passaram nos filtros de estabilidade, um sinal "weak" (p. 8).
- A análise CDS × intergênica usou 460 genomas (76.9%); com CDS ocupando cerca de 86.2% do genoma, os resultados não sustentam conclusão geral sobre localização preferencial (p. 11 e 12).
- O mecanismo de estresse torcional para os motivos periódicos em CG é "an open question" (p. 10).
- Os pares entre domínios são dois estudos de caso; a hipótese de transferência horizontal foi examinada em trabalho anterior (ref. [17]), não neste (p. 11).

Alertas da apuração:
- Preprint sem revisão por pares; versão 2 de 10 de dezembro de 2026. Não escrever "publicado na revista".
- Suplemento não lido: nada de números das Seções A a M que não estejam no texto principal.
- Ligação com a astrobiologia: o artigo NÃO fala de astrobiologia, de outros planetas nem de vida fora da Terra. A única menção próxima é o título da ref. [18] (Merino et al., 2019, "Living at the extremes: Extremophiles and the limits of life in a planetary context"), citada só como fonte das categorias de temperatura. Toda ligação com astrobiologia na matéria é contexto da reportagem e não pode ser atribuída a Safari e Kari.
- Inconsistência ou imprecisão possível na legenda da Figura 3 (p. 9): o par 2 é descrito como "both isolated from high-temperature hydrothermal environments". A descrição original de Thermotoga petrophila (Takahata et al., 2001, International Journal of Systematic and Evolutionary Microbiology 51:1901–1909, resumo consultado no PubMed) diz que a linhagem-tipo RKU-1 foi isolada do fluido de produção do reservatório de petróleo de Kubiki, em Niigata, Japão, com crescimento ótimo a 80 °C. Geoglobus acetivorans, sim, vem de fonte hidrotermal do fundo do mar (ver item 6). O artigo não informa a linhagem cujo genoma usou. Sugestão: na matéria, dizer que a bactéria do par 2 veio de um reservatório de petróleo quente e a arqueia de uma fonte hidrotermal, ou atribuir a frase da legenda ao artigo.
- Tensão interna: a Discussão diz que as quatro famílias se estendem "coherently to the 9-mer scale" (p. 8), mas nos Resultados a família das arqueias termófilas só teve quatro 9-mers estáveis, "a weak motif signal" (p. 8). Registrado; não resolver em silêncio.
- Diferenças só de grafia: "CTAG-centred" no resumo e "CTAG-centered" no corpo; "Normalised Manhattan" na figura e "normalized" no texto; o resumo diz "C-stacked, G-stacked" e a Tabela 2, "C- or G-stacked". Não são contradições de conteúdo.
- O artigo anterior da mesma equipe (ref. [17], Safari et al., 2025) fala, no resumo do PubMed, em "a curated dataset of 693 extremophile microbial genomes", enquanto o "Temperature Dataset" daqui tem 598 genomas. Provavelmente o conjunto de 693 inclui extremófilos de outras categorias ambientais, mas isso não foi confirmado nesta apuração; não tratar os dois números como o mesmo conjunto.
- Termos de 9-mers: "covering only 0.046%" refere-se aos 30 driving 9-mers dos termófilos (os dois tópicos juntos, segundo a leitura do texto; o artigo não separa por tópico).
- A primeira versão do preprint (junho de 2026) não foi lida; não se sabe o que mudou na versão 2.

---

## 5. Mapa de contexto

Antecedentes que a própria fonte cita (autor e ano conforme a lista de referências):
- Física e evolução da adaptação térmica: Berezovsky e Shakhnovich (2005, PNAS) [1]; adaptações genômicas e proteômicas ao calor: Hickey e Singer (2004, Genome Biology) [2]; determinantes de sequência de proteínas e DNA: Zeldovich, Berezovsky e Shakhnovich (2007, PLoS Computational Biology) [3]; termoestabilidade de proteínas: Kumar, Tsai e Nussinov (2000, Protein Engineering) [4].
- Debate do G+C × temperatura ótima: Galtier e Lobry (1997, Journal of Molecular Evolution) [5], que relacionaram G+C, estruturas secundárias de RNA e temperatura; Musto et al. (2004, FEBS Letters) [6]; Wang, Susko e Roger (2006, Biochemical and Biophysical Research Communications) [7], sobre qualidade dos dados e fatores de confusão.
- Termodinâmica do DNA por vizinhos mais próximos: SantaLucia (1998, PNAS) [8]; SantaLucia e Hicks (2004, Annual Review of Biophysics and Biomolecular Structure) [9]; contribuições de empilhamento e pareamento para a estabilidade térmica: Yakovchuk, Protozanova e Frank-Kamenetskii (2006, Nucleic Acids Research) [10].
- Mecânica do DNA dependente da sequência: Pasi et al. (2014, Nucleic Acids Research, dinâmica molecular de tetranucleotídeos, "µABC") [11]; Marin-Gonzalez et al. (2021, Quarterly Reviews of Biophysics, flexibilidade do DNA) [12]; Basu et al. (2021, Nature, mecânica do DNA em escala de genoma) [13]; Back e Walther (2023, NAR Genomics and Bioinformatics) [14]; Slavníková et al. (2025, Journal of Chemical Information and Modeling, escala de hexanucleotídeos) [24]; Reymer, Zakrzewska e Lavery (2018, Nucleic Acids Research, estresse torcional) [27].
- Previsão de temperatura ótima a partir do genoma: Sauer e Wang (2019, Bioinformatics) [15].
- Trabalhos anteriores do grupo de Lila Kari: Millán Arias et al. (2023, Scientific Reports, "Environment and taxonomy shape the genomic signature of prokaryotic extremophiles") [16]; Safari et al. (2025, NAR Genomics and Bioinformatics, "Life at the extremes: maximally divergent microbes with similar genomic signatures linked to extreme environments") [17]. Pelo resumo do PubMed (consultado), o artigo de 2025 identificou 15 pares bactéria–arqueia com assinaturas de k-mers muito parecidas apesar da máxima divergência taxonômica, usou aprendizado de máquina supervisionado num conjunto curado de 693 genomas de extremófilos e concluiu que 6-mers e proxies de 100 kbp davam o melhor equilíbrio entre acurácia e custo computacional; validou os pares com perfis de 3-mers, semelhança de traços fenotípicos e coocorrência geográfica. O preprint de 2026 retoma dois desses 15 pares.
- Categorias de temperatura: Merino et al. (2019, Frontiers in Microbiology) [18].
- Métodos: Roberts et al. (2014, American Journal of Political Science, "Structural topic models for open-ended survey responses") [19], ou seja, a STM nasceu para analisar respostas abertas de questionários em ciência política; Roberts, Stewart e Tingley (2019, Journal of Statistical Software, pacote STM para R) [21]; Wang e Mount (2024, NAR Genomics and Bioinformatics, modelos de alocação latente de Dirichlet para sequências de nucleotídeos) [20]; logotipos de sequência: Schneider e Stephens (1990, Nucleic Acids Research) [22]; Logomaker: Tareen e Kinney (2020, Bioinformatics) [23].
- G-quádruplex e calor: Ding, Fleming e Burrows (2018, Scientific Reports) [25]; Lyu et al. (2025, Nucleic Acids Research) [26].
- CTAG em arqueias: Fullmer et al. (2019, Genes, sistemas de restrição–modificação em Halobacteria) [28]; Ouellette et al. (2018, Genes, metiltransferases de Haloferax volcanii) [29]; Karlin, Mrázek e Campbell (1997, Journal of Bacteriology, vieses de composição) [30].

Estado da área (segundo a fonte): sabe-se que a adaptação térmica aparece em proteínas, RNAs estruturais e composição; o G+C do genoma inteiro não se correlaciona de forma consistente com a temperatura ótima quando se desconta a filogenia; métodos de k-mers detectavam o sinal ambiental no genoma como um todo, mas sem dizer quais motivos o carregam. A novidade alegada é identificar as famílias específicas de motivos e interpretá-las à luz da física do DNA.

Implicações e próximos passos apontados pela fonte: testes diretos (modelagem ou experimentos) das propriedades físicas dos motivos; análise de genes centrais de cópia única; mais genomas de arqueias psicrófilas; conjuntos maiores de extremófilos; outras variáveis ambientais; métodos para motivos com k < 6.

---

## 6. Lacunas para o leitor leigo

Para cada conceito: o que diz a FONTE e o CONTEXTO externo (só fatos consolidados; "não confirmado" quando houver dúvida).

- Genoma. CONTEXTO: o conjunto completo do DNA de um organismo. Em bactérias e arqueias costuma ser um cromossomo circular de alguns milhões de pares de bases (o da bactéria Escherichia coli K-12 tem cerca de 4,6 milhões). FONTE: o estudo não usa genomas inteiros, mas amostras de 100 kbp (100 mil pares de bases) montadas com pedaços sorteados ao longo do genoma.
- DNA, bases e fitas. CONTEXTO: o DNA é uma dupla hélice de duas fitas complementares e antiparalelas, escritas num alfabeto de quatro bases: adenina (A), timina (T), guanina (G) e citosina (C). A pareia com T e G pareia com C; o par G–C tem três ligações de hidrogênio e o A–T, duas. Ler uma fita num sentido equivale a ler a outra de trás para frente trocando cada letra pela complementar (o "complemento reverso").
- Complemento reverso e k-mer canônico. FONTE: o k-mer canônico é o menor, em ordem alfabética, entre um k-mer e seu complemento reverso. CONTEXTO: como o mesmo trecho aparece nas duas fitas, contar os dois juntos evita contar duas vezes a mesma informação. Exemplo (cálculo da redação): o complemento reverso de ACCTAG é CTAGGT. O tetranucleotídeo CTAG é igual ao próprio complemento reverso (é um palíndromo), assim como os passos CG, GC e TA.
- k-mer, hexâmero e 9-mer. CONTEXTO: um k-mer é qualquer "palavra" de k letras lida em sequência no DNA. Um hexâmero é uma palavra de seis letras; há 4.096 possíveis (2.080 canônicos, cálculo da redação). FONTE: o estudo conta as frequências de 6-mers e de 9-mers canônicos em cada amostra de genoma.
- Dinucleotídeos e "passos" (TpA, CpG, GpC). CONTEXTO: o "p" indica a ligação de fosfato entre duas bases vizinhas da mesma fita; TpA é um T seguido de um A. Na biofísica do DNA, um "passo" é o par de pares de bases vizinhos, e cada tipo de passo tem rigidez e energia de empilhamento próprias. FONTE: TpA é o passo mais flexível (ref. [12]); sequências ricas em CpG são relativamente rígidas (ref. [12]).
- Conteúdo de G+C. CONTEXTO: a fração das bases do genoma que são G ou C; varia muito entre bactérias, de menos de 20% a mais de 70%. A ideia popular de que G+C "segura" melhor o DNA por causa da terceira ligação de hidrogênio é incompleta. FONTE: a estabilidade da dupla hélice é governada sobretudo pelo empilhamento de bases, não pela composição (refs. [8][9][10]); o G+C do genoma não se correlaciona de forma consistente com a temperatura ótima quando a filogenia é levada em conta (refs. [5][6][7]).
- Empilhamento de bases. CONTEXTO: as bases são placas planas empilhadas ao longo do eixo da hélice, como moedas numa pilha; as interações entre placas vizinhas (forças de van der Waals, efeitos hidrofóbicos e eletrostáticos) dependem de quais bases estão lado a lado, por isso a estabilidade depende da vizinhança, e não só da contagem de letras (modelo de vizinhos mais próximos). FONTE: o empilhamento é "the main stabilizing factor" e passos com G e C contribuem mais que os com A e T (ref. [10]); guaninas consecutivas formam empilhamentos particularmente estáveis (ref. [12]).
- Flexibilidade e rigidez do DNA. CONTEXTO: a dupla hélice se dobra, torce e abre localmente; essa deformabilidade importa para a replicação, a transcrição e a ligação de proteínas, e depende da sequência. FONTE: propriedades mecânicas dependem do contexto em escalas de tetra- e hexanucleotídeos (refs. [11][12][24]); a interpretação do estudo é que motivos rígidos e estáveis predominam nos termófilos bacterianos e motivos flexíveis, nos psicrófilos.
- Filogenia e "além da filogenia". CONTEXTO: filogenia é a árvore de parentesco evolutivo. Parentes próximos compartilham traços por herança; se num conjunto de dados os termófilos se concentram em poucas linhagens, um traço comum a eles pode refletir só o parentesco, e não uma adaptação ao calor. FONTE: a STM estima a associação com a temperatura "while controlling for genus-level phylogenetic structure" (p. 5); os motivos se repetem em 15 filos (termófilos bacterianos), 4 filos (psicrófilos bacterianos) e 6 filos (termófilos arqueanos).
- Termófilo, hipertermófilo, mesófilo e psicrófilo. FONTE: termófilos têm temperatura ótima de crescimento acima de 45 °C, hipertermófilos acima de 80 °C, psicrófilos abaixo de 20 °C, mesófilos entre 20 °C e 45 °C. CONTEXTO: os limites variam entre autores (há definições de psicrófilo com ótimo de até 15 °C). Recordes conhecidos: a arqueia Methanopyrus kandleri, linhagem 116, cresceu a 122 °C em laboratório (Takai et al., 2008); a bactéria Planococcus halocryophilus, do permafrost do Ártico, cresce a −15 °C (Mykytczuk et al., 2013).
- Temperatura ótima de crescimento. CONTEXTO: a temperatura em que a população cresce mais depressa; o organismo pode sobreviver numa faixa mais larga. FONTE: o artigo usa a sigla OTG ("optimal temperature for growth").
- Bactérias e arqueias. CONTEXTO: os dois domínios de seres unicelulares sem núcleo (procariontes). As arqueias foram reconhecidas como grupo à parte por Carl Woese e George Fox em 1977, comparando o RNA ribossômico 16S; em 1990, Woese, Kandler e Wheelis propuseram os três domínios (Bacteria, Archaea, Eukarya). As arqueias têm membranas com lipídios de ligação éter e incluem muitos extremófilos, mas não só. FONTE: o estudo encontra famílias de motivos diferentes nos termófilos dos dois domínios.
- Modelagem de tópicos e STM. CONTEXTO: modelos de tópicos são técnicas estatísticas que, a partir só das contagens de palavras, descobrem grupos de palavras que costumam aparecer juntas em muitos documentos (os "tópicos"); o modelo clássico é a alocação latente de Dirichlet (LDA), de Blei, Ng e Jordan (2003). A STM acrescenta covariáveis: informações sobre cada documento que podem mudar a frequência dos tópicos. FONTE: a STM nasceu para respostas abertas de questionários (ref. [19]); aqui cada amostra de genoma é um documento, cada k-mer canônico uma palavra, a categoria de temperatura é a covariável e o gênero entra como controle filogenético.
- Driving k-mers, divergência de Kullback–Leibler e similaridade de cosseno. CONTEXTO: a divergência de Kullback–Leibler mede o quanto uma distribuição de probabilidades difere de outra; a similaridade de cosseno compara a "direção" de dois vetores de frequências. FONTE: os driving k-mers são os mais distintivos de cada tópico pelo escore baseado em KL; os tópicos de rodadas diferentes são alinhados por cosseno; tópicos com estabilidade abaixo de 0,8 são descartados.
- Distâncias de Manhattan e de Jensen–Shannon. CONTEXTO: a de Manhattan soma as diferenças absolutas, palavra a palavra, entre dois perfis de frequência; a de Jensen–Shannon é uma versão simétrica e limitada derivada da divergência de Kullback–Leibler. Nas duas, zero significa perfis idênticos. FONTE: usadas para comparar os pares bactéria–arqueia com a média dentro de cada domínio.
- Logotipo de sequência. CONTEXTO: gráfico inventado por Schneider e Stephens (1990) em que, em cada posição, as letras são empilhadas com altura proporcional à frequência; a altura total mede o conteúdo de informação em bits (no DNA, no máximo 2 bits por posição). FONTE: a Figura 2 mostra os quatro conjuntos de driving hexamers nesse formato (refs. [22][23]).
- "Genome proxy". FONTE: amostra composta de 100 kbp de subfragmentos sorteados ao longo do genoma; dez por genoma; cada uma tratada como documento. CONTEXTO (cálculo da redação, ilustrativo): num genoma de 4 milhões de pares de bases, uma proxy equivale a 2,5% dele.
- Regiões codificantes (CDS) e DNA intergênico. CONTEXTO: CDS são os trechos que codificam proteínas; o intergênico fica entre genes e inclui regiões reguladoras. Genomas de procariontes são compactos, com a maior parte ocupada por genes. FONTE: 86.2% do comprimento, em média, nos genomas analisados.
- G-quádruplex. CONTEXTO: estrutura de quatro fitas formada por sequências ricas em guanina, em que quatro G se associam num quadrado plano (o quarteto G) e vários quartetos se empilham, estabilizados por íons como o potássio. FONTE: sequências capazes de formar G-quádruplex são mais comuns em bactérias termófilas (ref. [25]) e o potencial de G-quádruplex em regiões do RNA ribossômico 16S se correlaciona com temperatura ótima alta (ref. [26]).
- Estresse torcional e superenrolamento. CONTEXTO: abrir a dupla hélice para copiar ou transcrever torce o DNA à frente e atrás da maquinaria; enzimas (topoisomerases) aliviam ou introduzem essas torções. Em hipertermófilos existe a girase reversa, enzima que introduz superenrolamento positivo; a afirmação de que ela é a única proteína específica de hipertermófilos (Forterre, 2002) não foi conferida nesta apuração. FONTE: o arranjo periódico de CpG/GpC "may influence how DNA responds to torsional stress" (ref. [27]); questão em aberto.
- Transferência horizontal de genes e BLAST. CONTEXTO: transferência horizontal é a passagem de genes entre organismos que não são ancestral e descendente, comum entre micróbios; o BLAST é o programa clássico de busca de semelhança entre sequências (Altschul et al., 1990), e o "discontiguous megablast" é um modo dele para comparar sequências de espécies distantes. FONTE: nos dois pares, só 1-2% de cobertura, pouca evidência de transferência extensa recente (ref. [17]).
- Os organismos dos pares (CONTEXTO, conferido em resumos do PubMed):
  - Geoglobus acetivorans: arqueia hipertermófila, anaeróbia, que respira ferro(III); isolada de amostra do campo hidrotermal Ashadze, na Dorsal Mesoatlântica, a 4.100 m de profundidade; cresce de 50 °C a 85 °C, com ótimo a 81 °C, e pH ótimo 6,8 (Slobodkina et al., 2009, IJSEM 59:2880–2883).
  - Caldisphaera lagunensis: arqueia termoacidófila (Crenarchaeota) isolada de fonte termal ácida no monte Maquiling, nas Filipinas; cresce de 45 °C a 80 °C (ótimo 70–75 °C) e de pH 2,3 a 5,4 (ótimo 3,5–4,0); G+C de 31 mol% (Itoh et al., 2003, IJSEM 53:1149–1154).
  - Thermotoga petrophila: bactéria hipertermófila e anaeróbia, isolada do fluido de produção do reservatório de petróleo de Kubiki, em Niigata, Japão; cresce de 47 °C a 88 °C, ótimo a 80 °C; G+C de 46,8 mol% (Takahata et al., 2001, IJSEM 51:1901–1909).
  - Thermoanaerobacterium thermosaccharolyticum: bactéria termófila anaeróbia, chamada antes de Clostridium thermosaccharolyticum (o nome antigo aparece em Rainey et al., 1993, Journal of Bacteriology). Ano e autoria da reclassificação, habitat e pH ótimo: não confirmados nesta apuração; a FONTE a descreve como poliextremófila de alta temperatura e pH baixo.
  - Ligação com o par 2 (CONTEXTO): o gênero Thermotoga é conhecido por ter muitos genes parecidos com os de arqueias; no genoma de Thermotoga maritima, cerca de 24% dos genes eram mais semelhantes a genes de arqueias (Nelson et al., 1999, Nature). Isso torna relevante a ressalva do artigo de que a transferência horizontal extensa recente não explicaria a semelhança observada.
- Extremófilos e astrobiologia (CONTEXTO, não atribuível ao artigo): extremófilos servem de modelo para os limites da vida e para ambientes de outros mundos. A lua Encélado, de Saturno, tem um oceano subterrâneo com indícios de atividade hidrotermal (nanopartículas de sílica, Hsu et al., 2015, Nature; hidrogênio molecular nas plumas medido pela Cassini, Waite et al., 2017, Science); a lua Europa, de Júpiter, tem oceano sob o gelo, indicado pelo magnetômetro da sonda Galileo (Kivelson et al., 2000); Marte tem ambientes frios com sais como percloratos, detectados pela sonda Phoenix (2008). A taq polimerase, enzima de PCR, vem da bactéria termófila Thermus aquaticus, isolada por Thomas Brock e Hudson Freeze em fontes termais de Yellowstone (descrição de 1969).
- bioRxiv e preprint. CONTEXTO: o bioRxiv é um repositório de preprints de biologia lançado em 2013 pelo Cold Spring Harbor Laboratory; preprints são versões de trabalhos divulgadas antes (ou sem) revisão por pares. FONTE: o cabeçalho diz "not certified by peer review".

---

## 7. Ideias de analogias e de cenas de abertura

Analogias:
1. Anagramas. "Roma" e "amor" têm exatamente as mesmas letras, mas são palavras diferentes. Dois genomas podem ter o mesmo G+C (a mesma contagem de letras) e usar hexâmeros muito diferentes (outra ordem das letras): o estudo diz que o sinal da temperatura está nas palavras, não só no saco de letras ("genomes with similar base composition can exhibit markedly different motif distributions").
2. Pilha de moedas e corrente com elos. O empilhamento das bases funciona como uma pilha de moedas em que algumas aderem com força à vizinha (passos com G e C, guaninas em sequência) e outras deslizam com facilidade; o passo TpA é como um elo de dobradiça numa corrente. Os termófilos bacterianos quase não usam dobradiças nos seus motivos característicos (TpA ausente); os psicrófilos as usam muito.
3. Leitura de textos em massa. A técnica nasceu para descobrir, sem ninguém ler uma a uma, os assuntos recorrentes em milhares de respostas abertas de questionários; aqui os "textos" são 5.980 amostras de DNA e as "palavras", hexâmeros. Como um algoritmo que nota que textos escritos em cidades quentes usam um punhado de expressões próprias, independentemente da família do autor. Variante: sotaque regional; dois pares bactéria–arqueia, de "famílias" separadas desde a origem dos domínios, falam com o mesmo "sotaque térmico" (cuidado: é convergência estatística, não aprendizado).
Extra: a seletividade como cardápio; entre 720 "temperos" ricos em G+C possíveis, a cozinha dos termófilos bacterianos usa 56; entre 720 ricos em A+T, a dos psicrófilos usa 26.

Cenas de abertura:
1. Fundo do Atlântico, a 4.100 m de profundidade, no campo hidrotermal Ashadze, onde a água sai a mais de 80 °C e vive a arqueia Geoglobus acetivorans (ótimo de 81 °C); do outro lado do mundo, no fluido quente de um reservatório de petróleo no Japão, a bactéria Thermotoga petrophila (ótimo de 80 °C). Pertencem a domínios diferentes da vida e, no uso de certas palavras de DNA, se parecem mais entre si do que com parentes do próprio domínio.
2. Dois extremos com o mesmo alfabeto: uma fonte termal ácida nas Filipinas, onde Caldisphaera lagunensis cresce melhor a 70–75 °C e pH perto de 4, e o gelo marinho ou o permafrost, onde psicrófilos crescem abaixo de 20 °C (e há bactéria que cresce a −15 °C). Nos dois casos, a mesma molécula de quatro letras precisa ficar inteira e, ao mesmo tempo, abrir para ser lida; o estudo procura no texto do genoma as marcas desse compromisso.
3. O cientista político e o microbiologista: um método criado para ler respostas abertas de questionários (STM, 2014) aplicado por uma equipe de ciência da computação de Waterloo a 598 genomas; o computador não sabe o que é calor, recebe só contagens de "palavras" e devolve famílias como CCCCCC e GGGCCC nos termófilos e AAAAAA e TTTAAA nos psicrófilos. Variante com dado surpreendente: de 720 hexâmeros ricos em G+C possíveis, só 56 marcam as bactérias do calor.

---

## 8. Inventário visual

Todas as três figuras do artigo foram extraídas, na ordem do artigo, das versões no corpo do texto. As páginas 17, 18 e 19 do PDF repetem as Figuras 1, 2 e 3 em tamanho grande e sem legenda (a da página 17 tem o carimbo do cabeçalho do bioRxiv impresso por cima do gráfico; por isso foi usada a versão da página 4). As Tabelas 1 e 2 não entram como imagem. O post do Astrobiology.com tem uma imagem de destaque (Beyond-phylogeny.png) que não é usada.

- fig01 — Figure 1, p. 4. Legenda original: "Figure 1: Taxonomic diversity of the Temperature Dataset (598 genomes). The sunburst diagram shows the hierarchical breakdown from domain (inner ring) to phylum (middle ring) to temperature label (outer ring). Arc width is proportional to genome count; colours indicate temperature category: thermophile (orange), mesophile (green), and psychrophile (blue)."
- fig02 — Figure 2, p. 6. Legenda original: "Figure 2: Temperature-associated sequence motifs identified in bacterial and archaeal species. Sequence logos showing hexamers overrepresented and co-occurring in thermophile- and psychrophile-associated STM topics. (a) Driving hexamers identified in the bacterial thermophile topic T(I)^bac_thr. (b) Driving hexamers identified in the bacterial thermophile topic T(II)^bac_thr. (c) Driving hexamers identified in the archaeal thermophile topic T^arc_thr. (d) Driving hexamers identified in the bacterial psychrophile topic T^bac_psy." (sobrescritos e subscritos do PDF transcritos com ^ e _). Cores do logotipo: C azul, G amarelo, A verde, T vermelho; eixo vertical em bits (até 0,8 nos painéis a a c e até cerca de 1,3 no painel d).
- fig03 — Figure 3, p. 9. Legenda original: "Figure 3: Cross-Domain Driving Hexamer Distance in Two Thermophilic Bacterium–Archaeon Pairs. The normalized Manhattan distance and Jensen–Shannon (JS) distance between the canonical hexamer frequency profiles of two cross-domain thermophilic pairs and the within-domain thermophile baseline were computed over the driving hexamers of each STM topic. (a) T(I)^bac_thr: C- or G-stacked motifs. (b) T(II)^bac_thr: CG-periodic motifs. (c) T^arc_thr: CTAG-centered motifs. Pair 1: T. thermosaccharolyticum (bacterium) and C. lagunensis (archaeon), both polyextremophiles thriving at high temperature and low pH. Pair 2: T. petrophila (bacterium) and G. acetivorans (archaeon), both isolated from high-temperature hydrothermal environments. The within-domain baseline represents the mean pairwise distance between thermophilic genomes within the same domain. Both pairs show lower cross-domain distances than the within-domain baseline across all driving hexamer sets, indicating more similar usage of these motif sets under shared high-temperature conditions." Barras azul-escuras: "Normalised Manhattan"; verde-azuladas: "JS distance". Os três painéis são imagens rasterizadas embutidas no PDF.

Crédito de todas: "Crédito: Safari e Kari (2026), bioRxiv (preprint), doi:10.64898/2026.06.16.732181 · CC BY 4.0".
