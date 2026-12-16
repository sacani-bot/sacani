# Dossiê — Basecamp Research monta o Trillion Gene Atlas com a NVIDIA e acelera a anotação de proteínas

Fonte principal: "Building the Trillion Gene Atlas with NVIDIA", texto institucional da Basecamp Research, sem autor assinado, publicado no site da empresa em 7 de dezembro de 2026 (https://www.basecamp-research.com/news-research/basecamp-research-building-the-trillion-gene-atlas-with-nvidia). Republicado pelo Astrobiology.com em 14 de dezembro de 2026 com o título "Basecamp Research Is Building the Trillion Gene Atlas with NVIDIA" e uma nota do editor, Keith Cowing (https://astrobiology.com/2026/12/14/basecamp-research-is-building-the-trillion-gene-atlas-with-nvidia/).

Natureza da fonte: texto de EMPRESA, com interesse comercial (a Basecamp desenvolve medicamentos com IA e, no fim da própria página, oferece parcerias: "Partner with us, from asset to platform"). Não há artigo revisado por pares sobre o resultado de 84 vezes. Os trabalhos que o texto cita como base (referências [1] e [5]) são preprints no bioRxiv e não foram lidos nesta apuração. Todo número de desempenho entra na matéria como "segundo a empresa".

Convenção de localização: a fonte tem uma única página web (página 1). Os trechos são indicados pela seção do texto original, na ordem em que aparecem: [Abertura] (seis parágrafos antes do primeiro intertítulo), [Do campo ao trilhão] ("From field samples to a trillion genes"), [Trabalho com a NVIDIA] ("Our ongoing work with NVIDIA"), [Anotação 84x] ("An 84x accelerated protein annotation"), [Teste 100x] ("Tested on 100× more data"), [Rumo ao trilhão] ("Towards one trillion genes"), [Referências]. A versão do Astrobiology.com é indicada como [AB].

---

## 1. Fato central

A empresa britânica Basecamp Research, que coleta amostras ambientais em mais de 30 países para treinar modelos de inteligência artificial voltados ao desenho de medicamentos, informou em 7 de dezembro de 2026 que, com versões do programa de código aberto HMMER otimizadas pela NVIDIA para processador comum (CPU) e para placa gráfica (GPU), tornou 84 vezes mais rápida a busca que classifica as proteínas de suas amostras em famílias conhecidas (42 vezes só com a otimização de CPU), com resultados idênticos aos da versão padrão; isso importa, segundo a empresa, porque o projeto Trillion Gene Atlas pretende chegar a 100 bilhões de sequências de proteína previstas até o fim de 2026 e a 1 trilhão de genes até o fim de 2027, escala em que a anotação feita do jeito tradicional levaria anos (os números são da empresa, sem revisão por pares; o Astrobiology.com republicou o texto em 14 de dezembro de 2026 com uma nota do editor que liga o tema à astrobiologia).

---

## 2. Inventário de dados (FONTE, na ordem do texto original)

### [Abertura]
- Cientistas e parceiros da Basecamp Research coletam amostras biológicas "em florestas tropicais, fontes termais vulcânicas e sob o gelo antártico" ("in rainforests, volcanic hot springs, and beneath Antarctic ice"). [Abertura, §1]
- O trabalho com a NVIDIA tornou "uma busca central por famílias de proteínas" 84× mais rápida ("a core protein-family search 84× faster"). [Abertura, §1]
- Para a Basecamp, desenhar novas terapias com IA começa por aprender com o mundo natural; a empresa coleta "dados genômicos evolutivos" em ecossistemas diversos para preencher lacunas nos dados de treino biológico e ampliar o entendimento de seus modelos sobre "como a vida funciona". [Abertura, §2]
- Um único esfregaço (swab) da parede de uma caverna pode conter DNA de organismos nunca estudados. [Abertura, §3]
- Equipes de campo e "parceiros de biodiversidade" coletam amostras em "mais de 30 países, nos sete continentes" ("more than 30 countries across all seven continents"). [Abertura, §3]
- Toda amostra é coletada sob acordos de consentimento e de repartição de benefícios com os países e as comunidades envolvidos ("consent and benefit-sharing agreements"). [Abertura, §3]
- Etapas: extração e sequenciamento do DNA, reconstrução dos genomas dos organismos e identificação das proteínas que eles codificam. [Abertura, §3]
- BaseData™ [ref. 1]: conjunto de dados proprietário com "aproximadamente 10 bilhões de sequências previstas de genes codificadores de proteína em janeiro de 2026" ("approximately 10 billion predicted protein-coding sequences as of January 2026"). [Abertura, §4]
- BaseData é a base do EDEN [ref. 2], descrito como "nosso modelo de linguagem genômica" ("our genomic language model"), treinado com dados genômicos coletados pelos cientistas de campo e parceiros nos sete continentes. [Abertura, §4]
- Trillion Gene Atlas (TGA): esforço para ampliar a diversidade dos dados de treino e o contexto genômico disponível para o EDEN [ref. 2]. [Abertura, §5]
- O atlas é construído "em colaboração com PacBio, Ultima Genomics, NVIDIA e Anthropic" para treinar a próxima geração de "modelos de fundação biológicos" da empresa para desenhar novos medicamentos. [Abertura, §5]
- A anotação de proteínas liga proteínas previstas a famílias e domínios conhecidos [refs. 3 e 4]. [Abertura, §6]

### [Do campo ao trilhão]
- Fase 1 do TGA: 100 bilhões de sequências de proteína previstas até o fim de 2026; depois, 1 trilhão de genes até o fim de 2027. [§1]
- O programa parte dos "10 bilhões de genes no BaseData™ no início de 2026". [§1] (Nota: a abertura fala em "10 billion predicted protein-coding sequences as of January 2026" e esta seção em "10 billion genes"; a fonte usa as duas expressões como equivalentes.)
- O TGA completo mira "um quatrilhão de tokens de nucleotídeos" ("a quadrillion nucleotide tokens"). [§2]
- Comparação da empresa: impresso em Times New Roman corpo 12, encheria 400 bilhões de folhas A4, o bastante para cobrir cada metro quadrado da Grande Londres com uma pilha de 15 folhas. [§2]
- Trabalho com a PacBio para preparar e sequenciar amostras das colaborações de biodiversidade; com a NVIDIA para desenvolver os sistemas de computação que processam os dados de sequenciamento. [§3]
- Analogia da própria empresa: "como cartógrafos", é preciso saber o que já foi mapeado para saber o que é novo. [§4]
- Figura 1 (ver item 8): dados da Basecamp em verde, bancos públicos em laranja. [§5]
- Fluxo: as equipes geram "um fluxo de DNA"; a empresa identifica as proteínas codificadas e compara suas sequências com "bibliotecas de referência". [§6]
- Buscar algumas famílias de proteínas é tarefa "relativamente pequena"; anotar bilhões de proteínas previstas contra bancos conhecidos exige muito mais computação e tempo. [§7]
- HMMER é "uma ferramenta-chave" para anotar as proteínas das amostras; reconhece famílias conhecidas e "seus parentes distantes" em dados recém-sequenciados; com outros métodos de comparação, ajuda a identificar diversidade nova e escolher proteínas para estudo. [§8]

### [Trabalho com a NVIDIA]
- A colaboração inclui desenvolver e treinar o EDEN, processar dados do TGA e acelerar a montagem metagenômica ("accelerating metagenomic assembly"). [§1]
- Artigo do BaseData [ref. 1]: desafio de crescer o conjunto preservando o contexto biológico (quais genes ocorrem juntos, onde a amostra foi coletada, condições em que os organismos evoluíram); sistema de registros ligados mantém cada sequência conectada a vizinhos genômicos, ambiente e procedência. [§2]
- Trabalho sobre o EDEN descrito em artigo "coassinado com a NVIDIA" [ref. 5]; o treino exigiu tornar manejáveis grandes volumes de DNA mantendo o contexto biológico local; métodos publicados descrevem a leitura do DNA "em segmentos sobrepostos" para preservar o contexto nas fronteiras entre segmentos. [§3]
- Modelos EDEN implementados com o NVIDIA BioNeMo™ Framework [ref. 6], construído sobre NVIDIA NeMo 2.0 [ref. 7] e Megatron-LM, com treino distribuído em GPUs da NVIDIA. [§3]
- A Basecamp "construiu e validou" um fluxo de trabalho que aplica implementações de CPU e GPU otimizadas pela NVIDIA do software de código aberto HMMER aos dados do TGA, "tornando nosso pipeline de anotação de proteínas 84x mais rápido". [§4]

### [Anotação 84x] (seção ausente na republicação do Astrobiology.com)
- Montagem metagenômica reconstrói sequências genômicas a partir de DNA ambiental; a predição de genes identifica quadros abertos de leitura (ORFs), que podem ser traduzidos em proteínas previstas; anotar essas proteínas ajuda a organizar coleções, comparar amostras e escolher candidatas. [§1]
- Pfam representa famílias de proteínas por "modelos ocultos de Markov de perfil" (profile HMMs), que descrevem padrões compartilhados por sequências aparentadas; o HMMER busca sequências contra esses modelos para identificar correspondências de família e domínio. [§2]
- Anotações do HMMER dão evidência sobre relações evolutivas e possível papel biológico de uma proteína e permitem reconhecer se ela é nova ou ligada a biologia conhecida [refs. 3 e 4]; permitem priorizar proteínas sem família conhecida para análises de sequência, estrutura e experimentos. [§3]
- Experimentos de otimização: três implementações construídas a partir da mesma árvore de código-fonte do HMMER 3.4: (a) HMMER padrão ("stock HMMER"; programa hmmsearch); (b) versão da NVIDIA otimizada para CPU, baseada na implementação OpenMP de William Arndt no NERSC [ref. 8] (cpu_hpc_hmmsearch); (c) versão da NVIDIA para GPU baseada em CUDA™ (cu_hpc_hmmsearch). [§3; nomes dos programas na tabela da página, ver item 8]
- Amostra de teste: mesma amostra aleatória de "aproximadamente 1,5 milhão de proteínas previstas", cerca de 1% de um conjunto de "~150 milhões de proteínas" vindas de 603 amostras do TGA. [§4]
- Limiares: "gathering thresholds" curados do Pfam, que determinam se uma correspondência qualifica para anotação. [§4]
- Hardware: a versão de GPU rodou numa única NVIDIA H200, "junto com 64 linhas de execução (threads) de CPU". [§5]
- Repetições: versões de GPU e de CPU otimizada rodaram três vezes cada, com tempos dados como medianas; o HMMER padrão rodou uma vez, porque cada execução leva "cerca de 17 horas". [§5]
- Resultados: CPU otimizada da NVIDIA 42× mais rápida que o HMMER padrão; a versão de GPU "dobrou esse desempenho", chegando a 84×. [§6]
- As três versões devolveram as mesmas correspondências de família de proteína no conjunto de comparação. [§6]
- Figura 2: velocidade relativa ao HMMER padrão, mesmas entradas e configurações; "a melhoria de 84× combina otimização de CPU e aceleração por GPU". [legenda da Figura 2]
- A versão de GPU "pode, portanto, reduzir a espera" entre sequenciar uma amostra de campo e identificar suas famílias de proteínas. [§7]

### [Teste 100x] (seção ausente na republicação do Astrobiology.com)
- A equipe de Genômica da Basecamp confirmou que as buscas aceleradas encontraram "exatamente as mesmas correspondências" do HMMER padrão; execuções repetidas também deram resultados idênticos. [§1]
- Experimento de escala "focado": coleção 100 vezes maior que a de comparação, "aproximadamente 150 milhões de proteínas previstas de 603 amostras" do TGA. [§2]
- Dados divididos em lotes para processamento paralelo; a empresa verificou que o loteamento preservou os resultados. [§3]
- Com quatro GPUs NVIDIA H200, a busca terminou em 5,7 horas. [§4]
- Com base no teste da amostra, a equipe "estimou" que o HMMER padrão levaria "aproximadamente 72 dias" para a mesma busca na configuração de CPU testada (não foi executado). [§4]
- Extrapolação (conferida): para uma coleção de 10 bilhões de ORFs, "aproximadamente o tamanho do BaseData", supondo escala linear e a mesma configuração de quatro H200, a busca levaria "aproximadamente 16 dias", contra "aproximadamente 13 anos" com o HMMER padrão na configuração de CPU testada. [§5]

### [Rumo ao trilhão]
- A exploração nessa escala dá ao EDEN mais exemplos de como genes e o DNA ao redor funcionam juntos. Objetivo declarado: que o EDEN desenhe novos medicamentos, "de proteínas que inserem DNA terapêutico a sistemas genéticos que reprogramam células para tratar doenças". [§1]
- A Basecamp continuará usando versões aceleradas do HMMER. [§2]
- No TGA como um todo, melhorias em sequenciamento, montagem e anotação devem reduzir o tempo de processamento "de mais de 20 anos para menos de dois anos" [refs. 2 e 9]. [§2]

### [Referências] (lista integral do original)
- [1] Vince, O. et al. (2025). Breaking Through Biology's Data Wall: Expanding the Known Tree of Life by Over 10x using a Global Biodiscovery Pipeline. bioRxiv. (link: https://www.biorxiv.org/content/10.1101/2025.06.11.658620v1)
- [2] Basecamp Research (2026). Basecamp Research Launches Trillion Gene Atlas to Scale AI-Designed Therapeutics. PR Newswire. (link no original; o host não abriu nesta apuração)
- [3] EMBL-EBI Training. Pfam: Quick tour.
- [4] HMMER: biosequence analysis using profile hidden Markov models. (hmmer.org)
- [5] Munsamy, G. et al. (2026). Designing AI-programmable therapeutics with the EDEN family of foundation models. bioRxiv. (link: https://www.biorxiv.org/content/10.64898/2026.01.12.699009v1)
- [6] NVIDIA. Overview of BioNeMo. BioNeMo Framework documentation.
- [7] NVIDIA. NVIDIA NeMo.
- [8] Arndt, W. (2018). Modifying HMMER3 to Run Efficiently on the Cori Supercomputer Using OpenMP Tasking. IEEE International Parallel and Distributed Processing Symposium Workshops (IPDPSW), pp. 239–246. (DOI 10.1109/IPDPSW.2018.00048)
- [9] NVIDIA Writers (2026). NVIDIA GTC 2026: Live Updates on What's Next in AI. NVIDIA Blog.

### [AB] Republicação do Astrobiology.com (14 de dezembro de 2026, 18h23 UTC)
- Título: "Basecamp Research Is Building the Trillion Gene Atlas with NVIDIA". Assinatura do post: Keith Cowing.
- Traz a abertura (os seis primeiros parágrafos), a seção do campo ao trilhão, a seção do trabalho com a NVIDIA e a seção final; NÃO traz as seções técnicas [Anotação 84x] e [Teste 100x] nem a lista de referências. Termina com "Continue reading at Basecamp Research".
- Nota do editor, integral (inclui o erro de digitação "fo" do original): "Astrobiology.com Editor's note: If we aspire to mount expeditions to new worlds and then embrace the task of characterizing and quantifying whatever life forms we find, the ability to map and understand whatever metabolic and genomic systems are in operation is important. Not only do we need to know how alien biota function, but also how they evolved – what differences and similarities they may have with the origin and evolution of life on Earth. We also need to have databases capable of storing large amounts of data beyond what we understand – most likely regarding genomic systems of an alien origin. And all of this needs to be merged with AI and storage embedded in hardware and software we take with us to these new worlds. Increasing in situ capabilities like this for Earth genomics can allow us to get better at understanding the totality fo a world's genomics – in preparation for being ready for the task of understanding another world's genomics. The Trillion Gene Atlas is certainly a large step in this direction and Basecamp Research is taking an important lead in this regard."
- Tags do post: Anthropic, Basecamp Research, bioinformatics, Biosafety, extremophile, genomics, NVIDIA, origin of life, Sample Return, sequencing, Trillion Gene Atlas. Links internos: post anterior "Planetary Genomics: Basecamp Research Launches The Trillion Gene Atlas" e busca por "Basecamp research".
- A nota é OPINIÃO do editor do Astrobiology.com: atribuir ("na nota que acompanhou a republicação, o editor do Astrobiology.com, Keith Cowing, escreveu..."). O começo dela ("If we aspire to mount expeditions to new worlds...") é o mesmo das notas dos posts de 11/06/2026 e 27/06/2025 sobre a Basecamp (ver item 5), ou seja, é um texto que o editor reaproveita.

### Contas de conferência (feitas pela redação, NÃO estão na fonte; usar só como apoio, sem atribuir à empresa)
- 17 horas / 84 ≈ 12 minutos; 17 horas / 42 ≈ 24 minutos (tempo implícito das versões aceleradas na amostra de 1,5 milhão; a fonte não informa esses tempos).
- 150 milhões de proteínas / 603 amostras ≈ 250 mil proteínas por amostra, em média.
- 100 × 17 horas ≈ 71 dias, coerente com a estimativa de ~72 dias da empresa.
- 72 dias / 5,7 horas ≈ 300 vezes; atenção: compara quatro GPUs contra a configuração de CPU testada (não é o mesmo que o fator 84, medido com uma GPU).
- 10 bilhões / 150 milhões ≈ 67; 5,7 h × 67 ≈ 16 dias e 72 dias × 67 ≈ 13 anos: a extrapolação da empresa é aritmeticamente coerente com a hipótese de escala linear.
- Folha A4 = 0,210 m × 0,297 m ≈ 0,0624 m²; 400 bilhões de folhas ≈ 25 mil km²; Grande Londres ≈ 1.572 km² (CONTEXTO, verbete Greater London via busca na web) → ≈ 15,9 folhas de espessura: coerente com "15 folhas".
- 10^15 tokens / 400 bilhões de folhas = 2.500 caracteres por folha.
- 84 = 2 × 42: "dobrou esse desempenho" é exato.
- Escada de metas: 10 bilhões (início de 2026) → 100 bilhões (fim de 2026, 10×) → 1 trilhão (fim de 2027, outros 10×).

---

## 3. Citações possíveis (originais em inglês, página 1)

1. "Our work with NVIDIA has made a core protein-family search 84× faster." [Abertura, §1]
2. "A single swab from a cave wall can contain DNA from organisms that have never been studied before." [Abertura, §3]
3. "Every sample is collected under consent and benefit-sharing agreements with the countries and communities involved." [Abertura, §3]
4. "The more environments we explore, the broader the range of unfamiliar biology we need to understand." [Abertura, §3]
5. "Like map-makers, we need to know what has already been charted to know what is novel." [Do campo ao trilhão, §4]
6. "Searching for a few protein families is a relatively small task, but annotating billions of predicted proteins against known protein databases requires far more computation and time." [Do campo ao trilhão, §7]
7. "It recognises known protein families and their distant relatives in newly sequenced data." [Do campo ao trilhão, §8, sobre o HMMER]
8. "Its GPU version doubled that performance, reaching 84× faster search." [Anotação 84x, §6]
9. "All three returned the same protein-family matches on the comparison dataset." [Anotação 84x, §6]
10. "Basecamp's Genomics team confirmed that the accelerated searches found exactly the same matches as standard HMMER." [Teste 100x, §1]
11. "Using four NVIDIA H200 GPUs for this experiment, we completed the search in 5.7 hours." [Teste 100x, §4]
12. "Our aim is for EDEN to use that knowledge to design new medicines, from proteins that insert therapeutic DNA to genetic systems that reprogram cells to treat disease." [Rumo ao trilhão, §1]
13. Nota do editor [AB]: "Not only do we need to know how alien biota function, but also how they evolved". Atribuir a Keith Cowing, editor do Astrobiology.com.
14. Nota do editor [AB]: "The Trillion Gene Atlas is certainly a large step in this direction". Atribuir a Keith Cowing; é opinião.

O texto não tem autor assinado nem falas de pessoas identificadas: as citações são da empresa ("escreve a Basecamp Research", "diz o texto da empresa"), nunca de um pesquisador nomeado.

---

## 4. Ressalvas e limitações (declaradas pela fonte ou evidentes nela)

- Não há artigo revisado por pares sobre o resultado de 84×; o texto é institucional, de uma empresa com interesse comercial (oferece parcerias na mesma página).
- O fator 84× foi medido numa amostra de ~1,5 milhão de proteínas (1% do conjunto); o HMMER padrão rodou uma única vez (cerca de 17 horas por execução), enquanto as versões aceleradas rodaram três vezes (medianas).
- O tempo de ~72 dias do HMMER padrão no conjunto de 150 milhões é ESTIMATIVA ("the team estimated"), não medição.
- Os 16 dias contra 13 anos para 10 bilhões de ORFs são EXTRAPOLAÇÃO que supõe escala linear ("Assuming linear scaling") com a mesma configuração de quatro H200.
- A configuração de CPU usada para o HMMER padrão e para a versão otimizada de CPU não é descrita (só se diz "on the tested CPU configuration"); para a GPU, uma H200 com 64 threads de CPU.
- A igualdade de resultados vale "no conjunto de comparação"; a empresa afirma ter verificado também que o loteamento preservou os resultados no conjunto de 150 milhões.
- O ganho é da etapa de busca por famílias (hmmsearch contra o Pfam); o texto fala ora em "core protein-family search 84× faster", ora em "protein annotation pipeline 84x faster". O pipeline inteiro (sequenciamento, montagem, predição de genes) não foi medido como 84× mais rápido.
- A redução "de mais de 20 anos para menos de dois anos" é expectativa ("are expected to") para o TGA inteiro, apoiada no comunicado da própria empresa [2] e num blog da NVIDIA [9]; não é resultado.
- Metas (100 bilhões até o fim de 2026; 1 trilhão até o fim de 2027) são planos, não fatos consumados. Em 16 de dezembro de 2026 a fonte não informa se a meta de 2026 foi atingida.
- O texto declara que a NVIDIA desenvolveu as versões otimizadas e coassinou o artigo do EDEN: a parceira é parte interessada no resultado.
- A Figura 1 não explica o que os ramos e os pontos representam nem como o diagrama foi calculado.

---

## 5. Mapa de contexto

### Apuração complementar lida (URL, data de publicação, acesso em 16/12/2026)
- Basecamp Research, página "News & Research" (índice; lida com curl): https://www.basecamp-research.com/news-research — lista o texto de 7/12/2026 e itens anteriores; registra o lançamento do Trillion Gene Atlas em 18 de março de 2026 (com links para a cobertura da GEN e da Endpoints News, esta com o título "Basecamp debuts an ambitious plan to sequence a trillion genes, but questions remain"; essas páginas não foram lidas).
- Basecamp Research, "Basecamp Research raises $140M to advance AI-designed therapeutics", 23/09/2026: https://www.basecamp-research.com/news-research/basecamp-research-raises-140m-to-advance-ai-designed-therapeutics — rodada Série C de US$ 140 milhões liderada pela S32; a lista de investidores inclui a NVIDIA; sede em Londres, escritórios e laboratórios em Cambridge, Massachusetts; descreve o TGA como "o maior conjunto proprietário de dados de treino de IA biológica do mundo" (autodescrição) e "mais de 30 países nos sete continentes". ATENÇÃO (ficha): a ficha manda não acrescentar nada sobre os parceiros que não esteja no texto; o fato de a NVIDIA ser também investidora fica aqui só para a redação decidir (ver dúvidas no fim).
- Basecamp Research, página "Our Data": https://www.basecamp-research.com/our-data — afirmações da empresa: 68% dos dados públicos vêm de cinco espécies; 70% de dez países; BaseData com "mais de 10 bilhões de genes e um milhão de espécies não caracterizadas", mas a mesma página traz também ">100 billion novel genes", ">10 million new species" e ">100x larger than public datasets"; TGA como expansão de "1.000 vezes" da diversidade genética evolutiva conhecida, "100x growth on the current BaseData corpus", "100M+ species"; mais de 200 acordos de acesso e repartição de benefícios, royalties pagos a 21 países, mais de 100 cientistas treinados. Números conflitantes entre si (ver Inconsistências).
- Basecamp Research, "Biology's bitter lesson", 23/06/2026: https://www.basecamp-research.com/news-research/biologys-bitter-lesson — BaseData com "mais de 10 bilhões de genes de mais de 1 milhão de espécies novas para a ciência, mais de um trilhão de tokens de nucleotídeos proprietários, de mais de 30 países em seis continentes"; TGA "mais de um quatrilhão de tokens de DNA" e genomas de "mais de 100 milhões de espécies novas"; primeiro modelo EDEN publicado em janeiro (2026), com 28 bilhões de parâmetros; texto de opinião inspirado no ensaio "The Bitter Lesson", de Richard Sutton.
- Basecamp Research, página "About": https://www.basecamp-research.com/about — "BaseData... over 100 billion novel genes" (conflita com os 10 bilhões do texto de 7/12); cofundadores Glen Gowers e Oliver Vince; sede em Londres. Não usar nomes da equipe como fonte de falas (não há falas no texto de 7/12).
- Astrobiology.com, tag "Basecamp Research" (lida via WebFetch; o curl recebeu HTTP 403 do servidor do site): https://astrobiology.com/tag/basecamp-research/ — seis posts: 14/12/2026 (este); 11/06/2026 "Planetary Genomics: Basecamp Research Launches The Trillion Gene Atlas"; 27/06/2025 "Planetary Bioinformatics: Breaking Through Biology's Data Wall On Earth"; 11/06/2025 "Basecamp Research Announces Breakthrough Discovery of Over One Million New Species"; 01/02/2024 (palestra na COP28 sobre biodescoberta oceânica); 04/12/2023 "These Away Teams Are Building The Largest Knowledge Graph Of Life On Earth".
- Astrobiology.com, 11/06/2026, "Planetary Genomics: Basecamp Research Launches The Trillion Gene Atlas" (via WebFetch, resumo): https://astrobiology.com/2026/06/11/planetary-genomics-basecamp-research-launches-the-trillion-gene-atlas/ — republica o anúncio de 18 de março de 2026: parceiros Anthropic, Ultima Genomics e PacBio, infraestrutura de IA da NVIDIA; meta de ampliar "100 vezes" a diversidade genética evolutiva conhecida com dados de mais de 100 milhões de espécies em milhares de locais; comprimir mais de 20 anos de sequenciamento, montagem, anotação e treino em menos de dois anos; parceiros de biodiversidade em 31 países; novas colaborações no Chile, na Argentina e na Antártida; nota do editor com a mesma abertura da nota de 14/12. Uma das imagens daquele post era gerada por IA (Grok), com crédito "Grok/Astrobiology.com" (não usada aqui).
- Astrobiology.com, 27/06/2025, "Planetary Bioinformatics: Breaking Through Biology's Data Wall On Earth" (via WebFetch, resumo): https://astrobiology.com/2025/06/27/planetary-bioinformatics-breaking-through-biologys-data-wall-on-earth/ — resumo do preprint do BaseData [ref. 1]: 9,8 bilhões de genes novos no fim de 2024; expansão de 10 vezes da diversidade conhecida de proteínas, descontada a redundância; mais de 1 milhão de espécies ausentes de outros bancos; parcerias em 26 países e regiões autônomas; crescimento de até 2 bilhões de genes novos por mês; 68% dos dados de sequência do SRA vêm de cinco espécies. Nota do editor: "Learning how to do this on our home world first is the best way to practice for the onslaught of alien genomics information".
- Astrobiology.com, 04/12/2023, "These Away Teams Are Building The Largest Knowledge Graph Of Life On Earth" (via WebFetch, resumo): https://astrobiology.com/2023/12/04/these-away-teams-are-building-the-largest-knowledge-graph-of-life-on-earth/ — BaseGraph em Neo4j liga sequências a dados ambientais e químicos; cada amostra começa com licença de coleta e metadados como temperatura e pH do solo; nota do editor: "Using Earth – with its trillion-plus species – as an analog for planetary-level genomic modeling elsewhere".
- Nature Biotechnology, "Tech giants plunge into life sciences", News in Brief, 11/08/2026, vol. 44, p. 1248: https://www.nature.com/articles/s41587-026-03271-5 — registra a parceria de uma empresa de IA com a Basecamp em 30/06/2026. Não usar (a ficha manda não destacar parceiro além da NVIDIA).
- PubMed (eutils, NCBI): Eddy SR (1998) "Profile hidden Markov models", Bioinformatics 14(9):755-63, PMID 9918945; Eddy SR (2011) "Accelerated Profile HMM Searches", PLoS Comput Biol 7(10):e1002195, PMID 22039361; Sonnhammer EL, Eddy SR, Durbin R (1997) "Pfam: a comprehensive database of protein domain families based on seed alignments", Proteins 28(3):405-20, PMID 9223186; Mistry J et al. (2021) "Pfam: The protein families database in 2021", Nucleic Acids Res 49(D1):D412-D419, PMID 33125078; Paysan-Lafosse T et al. (2025) "The Pfam protein families database: embracing AI/ML", Nucleic Acids Res 53(D1):D523-D534, PMID 39540428; Rajković A et al. (2026) "HMMER web server: 2026 update", Nucleic Acids Res 54(W1):W272-W278, PMID 42037125; Handelsman J et al. (1998) Chem Biol 5(10):R245-9, PMID 9818143.
- arXiv: Bommasani R et al., "On the Opportunities and Risks of Foundation Models", arXiv:2108.07258, submetido em 16/08/2021: https://arxiv.org/abs/2108.07258
- Busca na web (WebSearch, 16/12/2026), para confirmar: data de lançamento do TGA (18/03/2026, comunicado distribuído pela PR Newswire e reproduzido por AAP, GEN, Pharmaphorum e outros); referência de Arndt (2018), DOI 10.1109/IPDPSW.2018.00048, e o fato de Arndt ser engenheiro do NERSC dedicado a otimizar aplicações de bioinformática (página de equipe do NERSC); NVIDIA H200 anunciada em 13/11/2023 na conferência SC23, arquitetura Hopper, 141 GB de memória HBM3e, 4,8 TB/s (comunicado da NVIDIA); HMMER 3.4 lançado em agosto de 2023, licença BSD de 3 cláusulas (guia do usuário 3.4 e verbete HMMER); área da Grande Londres de 1.572 km² (verbete Greater London); Fundo Cali criado em 2024 na COP16 da Convenção sobre Diversidade Biológica, em Cali, Colômbia, como braço financeiro do mecanismo multilateral para informação de sequência digital (cbd.int).
- NÃO abriram: PR Newswire (referência [2]; host recusado pelo proxy); curl para astrobiology.com (HTTP 403 do servidor; contornado com WebFetch, que funcionou, sem insistir); bioRxiv (referências [1] e [5]) não foi tentado, conforme a ficha (os preprints não foram lidos).

### Antecedentes e estado da área
- CONTEXTO: o problema que o texto descreve, a busca por semelhança entre uma sequência nova e famílias conhecidas, é o núcleo da bioinformática há décadas. O HMMER, do laboratório de Sean Eddy, aplica modelos ocultos de Markov de perfil, que "transformam um alinhamento múltiplo de sequências num sistema de pontuação por posição, adequado para buscar em bancos de dados sequências homólogas remotas" (Eddy 1998, Bioinformatics).
- CONTEXTO: o Pfam foi apresentado em 1997 por Sonnhammer, Eddy e Durbin, no Sanger Centre (Hinxton, Reino Unido), como banco de famílias de domínios de proteínas baseado em perfis de HMM, com uma parte curada (Pfam-A) e uma automática (Pfam-B); permitiu classificar muitas proteínas antes sem anotação do genoma do verme C. elegans (Proteins, 1997).
- CONTEXTO: em 2011, o HMMER3 foi descrito como "100 a 1.000 vezes mais rápido que o HMMER2" e "quase tão rápido quanto o BLAST" para buscas de proteínas, graças a um filtro heurístico (MSV) e a cálculos vetoriais paralelos (Eddy 2011, PLoS Computational Biology). A aceleração de 2026 é, portanto, mais um degrau numa longa história de otimizações do mesmo programa.
- CONTEXTO: em 2018, William Arndt, do NERSC (centro de supercomputação do Departamento de Energia dos EUA, no Laboratório Nacional Lawrence Berkeley), publicou a adaptação do HMMER3 ao supercomputador Cori com tarefas OpenMP (IPDPSW 2018, pp. 239–246). É a base da versão de CPU usada pela NVIDIA, segundo a fonte.
- CONTEXTO: o Pfam deixou de ter site próprio e foi integrado ao InterPro, no EMBL-EBI; a atualização de 2025 relata uso de previsões de estrutura do AlphaFold e de aprendizado profundo (Pfam-N) e afirma que "muitas famílias de proteínas ainda faltam ser classificadas" (Paysan-Lafosse et al., 2025, NAR).
- CONTEXTO: a atualização de 2026 do servidor web do HMMER, no EMBL-EBI, diz que o "crescimento exponencial contínuo dos bancos de sequências" exigiu refazer a infraestrutura para manter a velocidade das buscas (Rajković et al., 2026, NAR). Isso confirma, de fonte independente, que o gargalo de escala não é só da Basecamp.
- CONTEXTO: a metagenômica, sequenciar o DNA de uma amostra ambiental inteira sem cultivar os organismos, ganhou o nome em 1998 (Handelsman et al., Chemistry & Biology, que propõe "clonar o metagenoma" do solo porque "só uma pequena fração dos micróbios do solo é cultivada com facilidade").
- FONTE/empresa (antecedente da própria Basecamp): preprint do BaseData (2025, ref. [1]) com 9,8 bilhões de genes no fim de 2024 (segundo o resumo republicado pelo Astrobiology.com em 27/06/2025); EDEN publicado em janeiro de 2026 (ref. [5], preprint coassinado com a NVIDIA); TGA anunciado em 18/03/2026 (ref. [2]).

### Implicações e próximos passos apontados pela fonte
- Continuar usando versões aceleradas do HMMER para anotar sequências em escala. [Rumo ao trilhão]
- Atingir 100 bilhões de sequências até o fim de 2026 e 1 trilhão de genes até o fim de 2027. [Do campo ao trilhão]
- Reduzir o processamento do TGA de mais de 20 anos para menos de dois. [Rumo ao trilhão]
- Dar ao EDEN mais exemplos para desenhar medicamentos (proteínas que inserem DNA terapêutico, sistemas que reprogramam células). [Rumo ao trilhão]
- Priorizar proteínas sem família conhecida para estudo de sequência, estrutura e laboratório. [Anotação 84x]
- Ligação com a astrobiologia: SÓ a da nota do editor, atribuída a Keith Cowing (bancos de dados e IA levados a outros mundos; praticar na genômica da Terra antes de enfrentar a de outro mundo). Nada de aplicação espacial inventada.

### Inconsistências registradas (não resolver em silêncio)
- Tamanho do BaseData: 10 bilhões de sequências/genes (texto de 7/12/2026; "Biology's bitter lesson"; "Our Data", num trecho) contra "over 100 billion novel genes" (página "About") e ">100 billion novel genes" (outro trecho de "Our Data"). Na matéria, usar só os 10 bilhões do texto de 7/12, como a ficha determina.
- Continentes: "all seven continents" (texto de 7/12) contra "six continents" ("Biology's bitter lesson", 23/06/2026). Usar sete, como no texto-fonte.
- Países: "more than 30 countries" (texto de 7/12) contra "31 countries" (post de 11/06/2026) e "26 countries and autonomous regions" (preprint de 2025, fim de 2024). Não conflitam necessariamente (são datas diferentes); usar "mais de 30".
- Expansão da diversidade com o TGA: "100 vezes" (anúncio de 18/03/2026) contra "1.000 vezes" (página "Our Data"). Não usar nenhum dos dois, ou usar com atribuição e registro da divergência.
- "Pipeline de anotação 84x mais rápido" contra "busca central por famílias 84× mais rápida": o teste mediu a busca (hmmsearch).
- Unidades: a Fase 1 fala em "100 billion predicted protein sequences", a meta final em "1 trillion genes" e o atlas completo em "a quadrillion nucleotide tokens". São métricas diferentes; não converter uma na outra.
- Datas: texto original de 7/12/2026; republicação de 14/12/2026. Lançamento do TGA em 18/03/2026, mas o Astrobiology.com só o republicou em 11/06/2026.

---

## 6. Lacunas para o leitor leigo

- Gene. CONTEXTO: trecho do DNA que contém a receita de um produto funcional, em geral uma proteína. O DNA é escrito com quatro letras químicas (as bases A, C, G e T); a ordem delas num gene determina, de três em três, a ordem dos aminoácidos da proteína. A fonte trata "gene" e "sequência codificadora de proteína prevista" como equivalentes.
- Proteína. CONTEXTO: cadeia de aminoácidos (há 20 tipos comuns) que se dobra numa forma tridimensional; a forma define a função (enzima, transportador, estrutura, sinalização). Proteínas aparentadas por evolução compartilham trechos parecidos de sequência, o que permite reconhecer parentescos mesmo entre organismos distantes.
- Quadro aberto de leitura (ORF, open reading frame). FONTE: a predição de genes identifica ORFs, que podem ser traduzidos em proteínas previstas. CONTEXTO: é um trecho de DNA que começa num códon de início e segue, de três em três letras, sem códon de parada por um comprimento suficiente para codificar uma proteína. "Prevista" significa que a proteína foi deduzida da sequência pelo computador, não observada em laboratório.
- Metagenômica e montagem metagenômica. FONTE: a montagem reconstrói sequências genômicas a partir do DNA ambiental. CONTEXTO: em vez de isolar e cultivar um micróbio, sequencia-se o DNA de todos os organismos de uma amostra de solo, água ou rocha de uma vez; os sequenciadores leem pedaços curtos ou médios, e programas de montagem juntam os pedaços sobrepostos, como quem remonta páginas rasgadas de vários livros misturados. A maioria dos micróbios não cresce com facilidade em laboratório, por isso a técnica revela organismos nunca vistos (Handelsman et al., 1998).
- Anotação. FONTE: liga proteínas previstas a famílias e domínios conhecidos; o HMMER devolve as famílias e os domínios que cada proteína casa, a posição deles na sequência e pontuações da força de cada correspondência (diagrama da Figura sem número). CONTEXTO: é a etapa que transforma uma longa sequência de letras numa hipótese sobre o que a proteína faz; proteína sem nenhuma correspondência é candidata a "novidade".
- Família e domínio de proteína. CONTEXTO: família é um grupo de proteínas que descendem de um ancestral comum e guardam semelhança de sequência e, em geral, de função; domínio é uma unidade que se dobra de forma independente e pode aparecer combinada com outras em proteínas diferentes, como peças de montar. O Pfam cataloga famílias e domínios (Sonnhammer et al., 1997).
- Pfam. FONTE: representa famílias por modelos ocultos de Markov de perfil; usa limiares curados ("gathering thresholds"). CONTEXTO: banco criado em 1997, mantido hoje dentro do InterPro, no EMBL-EBI (Paysan-Lafosse et al., 2025). O "gathering threshold" é uma pontuação mínima definida por curadores para cada família: abaixo dela, a correspondência não é aceita como membro da família. Número atual de famílias: não confirmado nesta apuração (não usar número).
- Modelo oculto de Markov de perfil (sem fórmula). FONTE: descreve padrões compartilhados por sequências aparentadas. CONTEXTO: a partir de um alinhamento de muitas proteínas da mesma família, o modelo registra, posição por posição, quais aminoácidos são frequentes, quais são raros e onde é comum haver inserções ou falhas; uma sequência nova é então pontuada pela probabilidade de ter sido "gerada" por esse modelo. "Oculto" porque o estado do modelo em cada letra (casamento, inserção, falha) não é observado diretamente, só inferido. Isso permite achar parentes distantes que uma comparação letra a letra deixaria passar (Eddy 1998).
- HMMER. FONTE: software de código aberto; versão 3.4 usada nos testes; programa hmmsearch. CONTEXTO: desenvolvido pelo laboratório de Sean Eddy; o HMMER3 ficou 100 a 1.000 vezes mais rápido que o HMMER2 (Eddy 2011); a versão 3.4 saiu em agosto de 2023, sob licença BSD.
- CPU, GPU e linhas de execução (threads). CONTEXTO: a CPU é o processador geral do computador, com poucos núcleos potentes, bons em tarefas sequenciais e variadas; a GPU nasceu para gráficos e tem milhares de núcleos mais simples, que fazem a mesma conta em muitos dados ao mesmo tempo. Thread é uma linha de execução de um programa; 64 threads significa dividir o trabalho em 64 frentes simultâneas na CPU. OpenMP é um padrão para paralelizar programas em processadores com vários núcleos; CUDA é a plataforma da NVIDIA para programar suas GPUs.
- NVIDIA H200. FONTE: uma H200 no teste de 1,5 milhão; quatro no teste de 150 milhões. CONTEXTO: GPU para centros de dados da arquitetura Hopper, anunciada em 13 de novembro de 2023, com 141 GB de memória HBM3e e 4,8 TB/s de banda (comunicado da NVIDIA).
- NERSC. CONTEXTO: National Energy Research Scientific Computing Center, centro de supercomputação do Departamento de Energia dos EUA, no Laboratório Nacional Lawrence Berkeley; o Cori foi um de seus supercomputadores (Arndt 2018).
- Modelo de fundação e modelo de linguagem genômica. FONTE: o EDEN é "nosso modelo de linguagem genômica" e a empresa fala em "modelos de fundação biológicos". CONTEXTO: modelo de fundação é um modelo de IA treinado com dados amplos e em grande escala que pode ser adaptado a muitas tarefas (termo proposto em 2021 por pesquisadores de Stanford, arXiv:2108.07258). Um modelo de linguagem genômica aprende a "gramática" do DNA da mesma forma que um modelo de texto aprende a de uma língua: prevendo pedaços de sequência a partir do contexto.
- Token. FONTE: o atlas completo mira um quatrilhão de "tokens de nucleotídeos". CONTEXTO: token é a unidade mínima que um modelo de IA lê; em texto, pedaços de palavra; em DNA, pode ser uma letra (nucleotídeo) ou um grupo de letras. A fonte não diz como a Basecamp define o token; não afirmar que um token é exatamente uma base.
- Repartição de benefícios. FONTE: toda amostra é coletada sob acordos de consentimento e repartição de benefícios. CONTEXTO: o Protocolo de Nagoya, da Convenção sobre Diversidade Biológica, garante aos países o direito de regular o acesso a seus recursos genéticos e de participar dos benefícios do uso deles (adoção em 2010 e vigência desde 2014: conhecimento consolidado, datas não conferidas em página lida nesta apuração); em 2024, na COP16, em Cali, foi criado o Fundo Cali para contribuições de quem lucra com informação de sequência digital (cbd.int, via busca).

---

## 7. Analogias e cenas de abertura

### Analogias
1. O cartógrafo e o mapa em branco (a própria fonte usa "como cartógrafos"): cada proteína nova é um ponto num território; o Pfam é o mapa já desenhado; o HMMER é o agrimensor que diz se o ponto cai numa região conhecida ou além da margem. Só se reconhece o desconhecido comparando-o com o que já está mapeado.
2. O perfil de suspeito, não a impressão digital: comparar letra a letra é como exigir a mesma impressão digital; o modelo de perfil é como o retrato falado de uma família inteira, que reconhece um primo distante pelo formato do nariz e do queixo mesmo quando a cor do cabelo mudou. Por isso acha "parentes distantes".
3. A fila do cartório e os mil guichês: a CPU é um atendente muito competente que processa um pedido de cada vez (ou alguns, com várias threads); a GPU é um salão com milhares de guichês simples que atendem a mesma papelada em paralelo. O ganho de 84× vem da soma de reorganizar o trabalho do atendente (42×) com abrir os guichês (o dobro). Conta da escala: o que levaria 13 anos numa fila caberia em 16 dias com quatro salões, segundo a extrapolação da empresa.
(Extra, da própria empresa: o quatrilhão de tokens impresso em 400 bilhões de folhas A4 cobriria a Grande Londres com 15 folhas de espessura; pela conta da redação, são cerca de 25 mil km² de papel, perto de 16 vezes a área da Grande Londres, de 1.572 km². Comparação com área de estado brasileiro: não confirmada nesta apuração; não usar sem conferir.)

### Cenas de abertura
1. A caverna: uma lanterna ilumina a rocha porosa e amarelada; mãos enluvadas passam um cotonete na parede (a foto de abertura da Basecamp). Naquele esfregaço pode haver DNA de organismos que ninguém estudou, diz a empresa. O problema começa depois: saber o que é aquilo.
2. A contagem regressiva do computador: uma busca que levaria cerca de 17 horas na versão padrão do HMMER, numa amostra de 1,5 milhão de proteínas, e um conjunto 100 vezes maior que levaria cerca de 72 dias (estimativa) e terminou em 5,7 horas com quatro placas gráficas. A cena é a do pesquisador que, em vez de esperar dois meses e meio, volta do almoço e encontra a resposta.
3. A pilha de papel sobre Londres: imprimir o atlas completo, um quatrilhão de letras de DNA, encheria 400 bilhões de folhas A4, o bastante para cobrir cada metro quadrado da Grande Londres com uma pilha de 15 folhas (comparação da empresa). A abertura passa do papel à pergunta: quem lê tudo isso?

---

## 8. Inventário visual (página 1, na ordem da fonte)

Imagens usadas (instrução da ficha; arquivos em imagens/):
- fig01 (basecamp_caverna.png, 1920 × 1008 px): imagem de abertura do texto original, sem legenda e sem texto alternativo (alt vazio no HTML). Nome do arquivo no servidor: "marlon-cave-website.png". Mostra uma pessoa de camiseta clara e luvas azuis com as mãos no teto de uma caverna de rocha amarelada e porosa, com uma lâmpada ao fundo. Local e pessoa não identificados. O Astrobiology.com usou uma cópia menor (1280 × 714) como imagem de destaque (Basecamp.png).
- fig02 (basecamp_fig1_diversidade.png, 2047 × 1965 px): rótulo "Figure 1". Legenda original integral: "Figure 1. Basecamp Research data in green and public databases in orange. The comparison makes the results of our global exploration visible, showing how our data extend the diversity recorded in existing databases." Texto alternativo: "Restyled biological diversity figure". Texto dentro da imagem: "TRILLION GENE ATLAS / MAPPING BIOLOGICAL DIVERSITY / Basecamp Research data compared with public databases." e legenda de cores "All public databases" (laranja) e "Basecamp Research" (verde). O Astrobiology.com usou cópia menor (Basecamp2.png, 1000 × 937).
- fig03 (basecamp_diagrama_anotacao.png, 2047 × 938 px): diagrama sem número e sem legenda; texto alternativo integral: "Restyled protein annotation diagram". Texto dentro da imagem: "INPUT — PROTEIN SEQUENCES — Proteins predicted from the DNA in our field samples, plus Pfam's reference models of known protein families and domains." e "OUTPUT — BIOLOGICAL ANNOTATIONS — The families and domains each protein matches, their positions within the sequence, and scores describing the strength of each match." Aparece logo depois do parágrafo sobre Pfam e HMMs.
- fig04 (basecamp_fig2_hmmer_b.png, 2046 × 1364 px): rótulo "Figure 2". Legenda original integral: "Figure 2. Search speed relative to standard HMMER, using identical inputs and settings. The 84× improvement combines CPU optimisation and GPU acceleration." Texto alternativo: "Restyled HMMER search speed chart". Texto dentro da imagem: "ACCELERATING A CORE ATLAS WORKFLOW / 84× FASTER SEARCH / Same protein inputs. Same reference library. Same annotation calls." Barras: "Standard HMMER 1×", "NVIDIA CPU-optimised HMMER 42×", "NVIDIA GPU HMMER 84×"; rodapé "Relative search speed · standard HMMER = 1× · higher is faster".

Imagens não usadas (e por quê):
- basecamp_fig2_hmmer_a.png (2047 × 1194 px): NÃO é uma segunda versão da Figura 2, ao contrário do que supunha o LEIAME das fotos. É uma tabela própria, sem número e sem legenda, que aparece ANTES da Figura 2 (logo após o parágrafo que apresenta as três implementações). Texto alternativo integral: "HMMER implementations comparison. hmmsearch: Stock HMMER 3.4; cpu_hpc_hmmsearch: NVIDIA's CPU-optimised build, based on William Arndt's OpenMP implementation at NERSC [8]; cu_hpc_hmmsearch: NVIDIA's GPU build (CUDA)". Título na imagem: "PROTEIN ANNOTATION / HMMER IMPLEMENTATIONS", colunas "Program" e "Description". Ficou de fora porque a ficha manda usar só uma imagem do bloco da Figura 2; a versão usada é a que leva a legenda "Figure 2" (fig04). Os nomes dos três programas estão registrados no item 2.
- Basecamp.png (1280 × 714) e Basecamp2.png (1000 × 937): cópias menores, feitas pelo Astrobiology.com, da foto da caverna e da Figura 1; nada acrescentam.
- Basecamp1.jpg (1000 × 434): ilustração com o logotipo "TRILLION GENE ATLAS™" (células e uma seta verde), material de marca da empresa usado pelo Astrobiology.com; não está no texto original de 7/12 e é decorativa. Não parece gerada por IA, mas não ilustra o assunto específico do texto.
- Logotipos de parceiros e ícones do site (partner-1/2/3.webp, webclip.png): decorativos.
- Nenhuma das imagens usadas parece gerada por inteligência artificial: fig01 é fotografia; fig02 a fig04 são gráficos e esquemas com texto da empresa.

Crédito de todas as imagens usadas: "Crédito: Basecamp Research (2026) · direitos reservados, reprodução jornalística com crédito".

## Adendo e errata da checagem

- Seção 8 (inventário visual), revisão final da edição: a tabela basecamp_fig2_hmmer_a.png ("PROTEIN ANNOTATION / HMMER IMPLEMENTATIONS"), listada acima entre as imagens não usadas, entrou na matéria como fig04, depois do parágrafo das três implementações. A Figura 2 (basecamp_fig2_hmmer_b.png), descrita acima como fig04, passou a fig05. Os ids da seção 8 são os da produção; os atuais estão em figuras.json e na seção 6 de verificacao.md.
