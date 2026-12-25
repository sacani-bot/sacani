# DOSSIÊ — matéria 04 (redes de civilizações, contatabilidade, SETI) · edição de 24 de dezembro de 2026

Fonte principal: Kohji Tsumura, "Contactability and Connectivity in Galactic Civilization Networks: A Network-Theoretic Framework for SETI", arXiv:2612.29475v1 [physics.soc-ph], enviado ao arXiv em 1 de novembro de 2026; segundo o campo Comments do arXiv, "20 pages, 5 figures, submitted to Acta Astronautica". Preprint, ainda sem revisão por pares; sem aceite, volume ou DOI de revista. DOI do arXiv: 10.48550/arXiv.2612.29475. Pauta: post do Astrobiology.com de 24 de dezembro de 2026 (assinado por Keith Cowing), que reproduz o resumo do arXiv.

Convenção de páginas deste dossiê: "p. N" é a página do PDF (20 páginas). A p. 1 traz o resumo gráfico, a p. 2 os Highlights; a numeração impressa começa na p. 3 (sem número impresso) e vale página impressa = página do PDF menos 2. O artigo tem 24 equações numeradas, 1 tabela, 5 figuras numeradas, 1 resumo gráfico e 34 referências.

Natureza do trabalho: modelo teórico com simulações de Monte Carlo (civilizações hipotéticas sorteadas no computador). Não há observação nova, sinal, catálogo de estrelas real nem detecção. Os únicos números de origem observacional vêm de trabalhos citados (densidade local de estrelas, de Bovy 2017; taxas de ocorrência de planetas, de Hsu et al. 2019 e Bryson et al. 2021; R_ASTRO, de Prantzos 2020). Autor único: atribuição sempre no singular ("escreve Tsumura", "segundo o autor"); o "we" do artigo é convenção.

---

## 1. Fato central em uma frase

Num preprint enviado ao arXiv em 1 de novembro de 2026 e submetido à revista Acta Astronautica, Kohji Tsumura (Universidade Tohoku e Tokyo City University, Japão), autor único, modela as civilizações tecnológicas da Galáxia como pontos sorteados num disco e ligados quando estão a menos da distância que a luz percorre durante o tempo de vida comunicativo, e mostra por simulações de Monte Carlo que a conectividade dessa rede é governada por um único número, a contatabilidade η = N(cL/R)², com um limiar de contato em η ≃ 1 e um limiar de rede galáctica em η ≃ 4,33; daí ele tira que o silêncio cósmico não exige, por si só, que civilizações sejam raras, o que oferece "uma possível interpretação" (não uma solução) do paradoxo de Fermi — e este é o primeiro artigo (Paper I) da série de quatro cujo quarto trabalho o Space Today noticiou em 7 de dezembro de 2026.

---

## 2. Inventário de dados (na ordem da fonte)

### 2.0 Registro e metadados

- Título: "Contactability and Connectivity in Galactic Civilization Networks: A Network-Theoretic Framework for SETI" (p. 1, 2, 3; abs.html).
- Autor: Kohji Tsumura, autor único e autor correspondente (p. 3: "Kohji Tsumura a,b,∗", "∗ Corresponding author"). A p. 3 traz um e-mail institucional, que não deve ser copiado.
- Afiliações (p. 3): (a) Frontier Research Institute for Interdisciplinary Sciences, Tohoku University, Sendai, Miyagi, Japão; (b) Department of Natural Science, Faculty of Science and Engineering, Tokyo City University, Setagaya, Tóquio, Japão. Forma da casa (matéria de 7/12): "Instituto de Pesquisa de Fronteira em Ciências Interdisciplinares da Universidade Tohoku, em Sendai, e Departamento de Ciências Naturais da Tokyo City University, em Tóquio". Afiliação não é formação: a fonte não diz a formação do autor.
- arXiv:2612.29475v1; categoria principal Physics and Society (physics.soc-ph); classificação cruzada em astro-ph.EP, astro-ph.GA e astro-ph.IM (abs.html; margem do PDF na p. 1: "arXiv:2612.29475v1 [physics.soc-ph] 1 Nov 2026").
- Histórico de envio: "[v1] Sun, 1 Nov 2026 15:02:13 UTC (8,436 KB)" (abs.html). Escrever "enviado ao arXiv em 1 de novembro de 2026".
- Comments: "20 pages, 5 figures, submitted to Acta Astronautica" (abs.html). O PDF não menciona a revista.
- Report number: 10.5281/zenodo.23190277 (abs.html) — depósito anterior no repositório Zenodo; data e conteúdo do depósito não conferidos (zenodo.org recusado pelo proxy na apuração).
- DOI do arXiv: 10.48550/arXiv.2612.29475 (abs.html; "arXiv-issued DOI via DataCite (pending registration)" no registro; a ficha registra que resolve em doi.org).
- Licença: licença não exclusiva de distribuição do arXiv 1.0 (link http://arxiv.org/licenses/nonexclusive-distrib/1.0/ no abs.html). Não é Creative Commons.
- PDF: 20 páginas, gerado pelo arXiv (tex2pdf), formato A4.
- Palavras-chave (p. 3): SETI, Fermi paradox, Drake equation, interstellar communication, random geometric graph, percolation theory.

### 2.1 Resumo gráfico (p. 1) e Highlights (p. 2)

- Resumo gráfico, título interno: "Galactic civilization networks: contact is not connectivity". Números na coluna da direita: "isolated fraction P₀ ≃ e^−η", "contact: η_contact ≃ 1", "network: η_network ≃ 4.3", "With Drake N = DL: η ∝ L³", "L_c ≈ 5.5 × 10³ yr, N_c ≈ 83", "for optimistic D ≈ 0.015 yr⁻¹" (p. 1). Detalhes na seção 8.
- Highlights (p. 2), textuais: "Interstellar contact is modeled as a random geometric network of civilizations"; "Network connectivity is governed by one parameter, contactability η = N(cL/R)2"; "Contact becomes typical at η ≃ 1, but a Galaxy-wide network emerges at η ≃ 4.3"; "Even optimistically, the Drake equation implies contact needs ∼ 5000-yr lifetimes"; "Silence need not imply rarity: civilizations may lie in an Isolation Phase".

### 2.2 Resumo (p. 3)

- Pergunta: a probabilidade de contato interestelar depende não só do número de civilizações tecnológicas, mas também da capacidade delas de formar redes de comunicação.
- Método: civilizações como nós distribuídos ao acaso num disco galáctico; ligação quando a separação é menor que uma distância característica de comunicação; simulações de Monte Carlo.
- Resultado: as propriedades da rede são governadas por um único parâmetro adimensional, η = N(cL/R)², com N o número de civilizações, L o tempo de vida comunicativo, c a velocidade da luz e R o raio galáctico.
- "The probability of isolation follows P0 ≃ e−η"; limiar de contato η_contact ≃ 1; limiar de rede η_network ≃ 4.33, "corresponding to the emergence of a giant connected component".
- Três regimes: "Isolation, Contact, and Network Phases".
- Combinação com a equação de Drake para "derive quantitative conditions for interstellar contact".
- Conclusão: "the absence of contact does not by itself require civilizations to be rare: insufficient Galactic connectivity, governed not by abundance alone but by the contactability parameter η, offers one possible interpretation of the Fermi paradox."

### 2.3 Seção 1.1 — O paradoxo de Fermi e o problema do contato (p. 3–4)

- Definição: contradição aparente entre a idade e o tamanho da Galáxia e a ausência de evidência convincente de inteligência extraterrestre; a pergunta de Fermi, "Where is everybody?" (p. 3). Referências: Hart (1975) [1]; Tarter (2001) [2], sobre o SETI como empreendimento que abrange busca de tecnoassinaturas, comunicação interestelar e detecção de evidências de civilizações tecnológicas.
- Soluções usuais focam na abundância: baixa probabilidade de abiogênese, raridade da inteligência, autodestruição de civilizações avançadas, limitações impostas por ambientes astrofísicos; em geral enquadradas no número esperado de civilizações, como na equação de Drake [3] (p. 3). A lista é de exemplos ("Such explanations typically invoke").
- "the existence of many civilizations does not necessarily imply that interstellar contact is likely"; civilizações podem ficar "spatially isolated or temporally disconnected"; cada uma comunica "only within a finite range and for a finite duration" (p. 3).
- O problema pode ser "not one of abundance alone, but also of connectivity" (p. 4). A ideia de "comunidades" galácticas de comunicação existe desde os primeiros anos do SETI: Bracewell (1960) [4] (p. 4). A maioria dos estudos quantitativos tratou de abundância e detectabilidade, não de conectividade (p. 4).

### 2.4 Seção 1.2 — Limitações da equação de Drake (p. 4)

- Equação (1): N = R⋆ · fp · ne · fl · fi · fc · L (p. 4). Definições do artigo: R⋆, taxa de formação de estrelas da Galáxia; fp, fração de estrelas com sistemas planetários; ne, número de planetas potencialmente habitáveis por sistema; fl, probabilidade de surgir vida; fi, probabilidade de evoluir inteligência; fc, fração das civilizações inteligentes que desenvolvem tecnologias de comunicação detectáveis; L, duração média da atividade comunicativa; N, número de civilizações simultaneamente capazes de comunicação na Galáxia.
- R_ASTRO = R⋆ · fp · ne ∼ 0.1 (Prantzos [5]) — sem unidade nesta passagem; na seção 4.5 aparece "RASTRO ∼ 0.1 yr−1" (p. 4 e p. 15).
- f_BIOTEC = fl · fi · fc, com estimativas de "highly pessimistic values approaching zero to optimistic values of order unity" (p. 4).
- Tsumura (2020) [6] estimou fi ∼ 0.15 "from the frequency distribution of mass extinction events on Earth"; com o caso mais otimista fl = fc = 1, f_BIOTEC ∼ 0.15 (p. 4). Referência [6]: Scientific Reports 10 (2020) 12795, DOI 10.1038/s41598-020-69724-2 (p. 18).
- Totani (2020) [7]: probabilidade de gerar vida com informação genética avançada por química abiótica aleatória "may be as low as fl ∼ 10−40" (p. 4).
- Westby e Conselice (2020) [8]: números esperados de civilizações sob hipóteses copernicanas astrobiológicas; grandes separações podem tornar a comunicação "extremely difficult" (p. 4).
- von Hoerner (1961) [9]: papel do tempo de vida na separação entre civilizações vizinhas (p. 4).
- Frank e Sullivan (2016) [10]: reformulação de Drake para o número total de espécies tecnológicas que já surgiram (p. 4).
- Prantzos (2020) [5]: importância de L; probabilidade de contato depende da extensão do volume galáctico influenciado por civilizações (p. 4). Referência: MNRAS 493 (2020) 3464–3472, DOI 10.1093/mnras/staa512 (p. 18).
- Kipping, Frank e Scharf (2020) [11]: contatos tendem a ser com civilizações mais velhas, porque espécies longevas têm mais chance de ser detectadas (p. 4).
- Crítica do autor: esses estudos "treat contact as a pairwise phenomenon" e não tratam se as civilizações formam uma rede conectada em escala galáctica (p. 4).

### 2.5 Seções 1.2 (fim) e 1.3 — Perspectiva de redes (p. 5–6)

- A equação de Drake trata de abundância, não de "mutual accessibility" (p. 5).
- Hetesi e Regaly (2006) [12]: a equação de Drake não estima diretamente com quantas civilizações a comunicação é possível; importância das distâncias finitas; tratamento "qualitative", sem conectividade global (p. 5).
- Oliver (1975) [13]: número esperado de civilizações próximas depende fortemente da longevidade (p. 5).
- Balbi (2018) [14]: estrutura temporal e contato causal no SETI; Grimaldi e Marcy (2018) [15]: arcabouço bayesiano para o número de sinais artificiais que cruzam a Terra; Grimaldi et al. (2018) [16]: sinais detectáveis podem vir de civilizações que já não existem (p. 5).
- Ciência de redes: redes sociais, infraestrutura tecnológica, sistemas biológicos, transportes (Newman 2018 [17]); teoria da percolação estuda a formação de aglomerados conectados conforme ligações são acrescentadas (Stauffer e Aharony 1992 [18]) (p. 5).
- Grafo geométrico aleatório (random geometric graph, RGG): nós distribuídos no espaço, ligados quando a separação é menor que uma distância de interação (Penrose 2003 [19]); aplicações citadas, como exemplos: "wireless communication networks, ecological systems, and distributed sensor networks"; propriedade-chave: transição de percolação; na percolação contínua surge "a giant connected component that spans the system" (Meester e Roy 1996 [20]) (p. 5).
- Nome do arcabouço: "Galactic Civilization Network Theory (GCNT)" (p. 5). Tradução da casa: teoria das redes de civilizações galácticas.
- Landis (1998) [21]: percolação aplicada à colonização; expansão local pode gerar aglomerados desconectados em vez de uma civilização galáctica. Diferença apontada: Landis trata da expansão de uma civilização colonizadora; aqui, civilizações que surgem de modo independente (p. 5–6).

### 2.6 Seção 1.4 — Objetivos e a série (p. 6)

- Objetivo: identificar o parâmetro que governa a conectividade e as condições em que civilizações ficam isoladas, fazem contato ou entram em redes de grande escala; "the present study provides a first quantitative realization of GCNT" (p. 6).
- Série de quatro artigos (p. 6): Paper I (este) — arcabouço básico sob uniformidade espacial e temporal; Paper II [22] — estrutura galáctica e modelos de Zona Habitável Galáctica (GHZ); Paper III [23] — causalidade de espaço-tempo explícita, separando alcance de detecção e horizonte de luz e distinguindo escuta (listening), audibilidade, escuta mútua e retransmissão (relay); Paper IV [24] — civilizações com tempos de vida e alcances de detecção diferentes.
- Referências da série (p. 19–20): [22] "The contact frontier in galactic civilization networks: radial structure and the galactic habitable zone", MNRAS (2026) stag2021, DOI 10.1093/mnras/stag2021; [23] "Spacetime Contactability in Galactic Civilization Networks: Contact Counts and Percolation", 2026, DOI Zenodo 10.5281/zenodo.23191437; [24] "Lifetime Distributions in Galactic Civilization Networks: A Hierarchy of Moments and Connectivity Thresholds", 2026, DOI Zenodo 10.5281/zenodo.23191579.
- Apuração complementar (arquivos de apuração, não o PDF): Paper II na Crossref — título com "Galactic" em maiúscula, MNRAS volume 553, número 2, artigo stag2021, publicado on-line em 24 de outubro de 2026, licença CC BY 4.0. Paper III — arXiv:2611.12923, enviado em 1 de novembro de 2026 (07:39:44 UTC), "24 pages, 4 figures, 5 tables, submitted to Acta Astronautica". Paper IV — arXiv:2612.00593, enviado em 1 de dezembro de 2026, "26 pages, 4 figures, 5 tables, submitted to Acta Astronautica" (matéria do Space Today de 7/12).

### 2.7 Seção 2.1 — O modelo (p. 6–7)

- Galáxia aproximada como disco circular de raio R = 50,000 ly, "comparable to the radius of the Milky Way" (p. 6). Disco plano, bidimensional.
- N civilizações colocadas ao acaso no disco, distribuição espacial homogênea (probabilidade igual em qualquer ponto) (p. 6).
- Todas coexistem na mesma época: "treated as if they emerged simultaneously and remained active throughout the duration of the simulation" (p. 6). Justificativa: isolar o papel da conectividade espacial sem efeitos de nascimento e extinção.
- Cada realização: coordenadas cartesianas sorteadas de modo independente (p. 6).
- O autor reconhece que a Galáxia real tem estrutura espiral e gradientes de densidade; o modelo idealizado é "sufficient for investigating the fundamental statistical properties" (p. 6). "the simplest GCNT limit, with civilizations distributed uniformly in space and time" (p. 6).
- Regra de ligação (p. 6): cada civilização fica ativa por um tempo de vida comunicativo L; sinais viajam à velocidade da luz c; duas civilizações i e j, separadas por d_ij, ficam ligadas quando d_ij ≤ cL. Rede não direcionada (grafo): civilizações são nós; ligações, arestas.
- Parâmetros: R (fixo em 50.000 anos-luz), N e L (variados) (p. 6).
- Amostragem (p. 6–7): 100 realizações independentes de Monte Carlo para cada par (N, L); 2 ≤ N ≤ 10⁴; 10² anos ≤ L ≤ 4 × 10⁴ anos; todos os inteiros de 2 a 40 para N; acima disso, valores espaçados logaritmicamente até 10⁴; L espaçado logaritmicamente em toda a faixa; resultados são médias sobre as realizações.
- Pelas contas da reportagem: L = 4 × 10⁴ anos dá cL/R = 0,8, o "maior alcance amostrado" citado na p. 7.

### 2.8 Seção 2.2 — Número esperado de contatos (p. 7)

- Equação (2): densidade superficial média n = N/(πR²).
- Equação (3): área de comunicação A = π(cL)².
- Equação (4): ⟨k⟩ = nA = N(cL/R)² — número esperado de parceiros diretos, o grau médio da rede.
- Equação (5): η = N(cL/R)² — contatabilidade; η = ⟨k⟩ no limite cL/R → 0 (p. 7).
- Correção de borda: civilizações perto da borda têm menos vizinhos; a equação (4) superestima o grau médio. Grau exato ⟨k⟩ = (N − 1) P(d ≤ cL). Equação (6): P(d ≤ cL) = (cL/R)² [1 − (4/3π)(cL/R) + O((cL)³/R³)] para cL/R ≪ 1 (p. 7).
- "The correction is 4% at cL/R = 0.1 and 8% at cL/R = 0.2, but reaches 33% at the largest communication distance sampled, cL/R = 0.8" (p. 7). Pelas contas da reportagem, o termo de primeira ordem 4/(3π) × cL/R dá 4,2%, 8,5% e 34%; uma simulação de conferência da reportagem dá cerca de 33% em 0,8. Usar os números do artigo.

### 2.9 Seção 3.1 — Probabilidade de isolamento e limiar de contato (p. 7–9)

- P₀: fração de civilizações sem nenhuma ligação numa realização; P₀ = 1, população totalmente isolada; P₀ = 0, toda civilização tem ao menos um parceiro (p. 7).
- Figura 1 (p. 8): diagrama de fase de P₀ no plano (N, L); transição clara; fronteira "approximately linear in logarithmic coordinates", sugerindo controle por uma combinação de N e L (p. 7–8).
- Leitura SETI do autor: a fronteira "suggests that the absence of observed extraterrestrial contact may not necessarily imply the absence of extraterrestrial civilizations" (p. 8).
- Equação (7): P₀ = e^(−η) (p. 8). "all simulation results collapse onto this universal relation" (p. 8). Forma esperada para um processo de Poisson espacial: número de parceiros segue distribuição de Poisson de média η; P(k = 0) = e^(−η) (p. 8). "The excellent agreement between simulation and theory confirms that η can be interpreted as the mean number of direct contacts per civilization" (p. 9).
- Dispersão em η pequeno (Figura 2, p. 9): "not purely statistical"; como cL/R = (η/N)^(1/2), N pequeno corresponde a alcance grande, onde a correção de borda é maior; η superestima o grau médio e prevê P₀ um pouco abaixo do medido; erro "only a few per cent for cL/R ≲ 0.2" (p. 9).
- Limiar de contato (seção 3.1.3, p. 9): "When η = 1, approximately 63% of civilizations possess at least one communication link, while 37% remain isolated." Equação (8): η_contact ≃ 1. "This threshold does not imply the existence of a Galactic-wide communication network." Pelas contas da reportagem, e^(−1) ≈ 0,368.
- Leitura de Fermi (p. 9): "the absence of contact does not necessarily require civilizations to be rare"; contato pode ser improvável sempre que o número esperado de contatos for "substantially smaller than unity".

### 2.10 Seção 3.2 — Componente gigante e limiar de rede (p. 10–12)

- Equação (9): g = S_max/N, fração no maior componente conectado; "order parameter" da conectividade; g ≪ 1, aglomerados pequenos; g ∼ 1, boa parte das civilizações na mesma rede (p. 10).
- Figura 3, painel esquerdo (p. 10): transição nítida, fronteira aproximadamente linear em coordenadas logarítmicas e "markedly distinct from the contact transition"; na região intermediária, civilizações isoladas já são raras, mas a rede continua fragmentada (p. 10).
- Equação (10): suscetibilidade χ = Σ s² n_s / Σ s n_s, com n_s o número de componentes com s civilizações, excluído o maior componente de cada realização; mede o tamanho característico dos aglomerados; tem máximo perto do ponto crítico (p. 11).
- Painel direito da Figura 3: crista de suscetibilidade que acompanha a fronteira; "well described by a constant value of the contactability parameter η" (p. 11).
- Equação (11): η_network = 4.33 ± 0.13 (p. 11).
- Comparação: grau médio crítico de RGGs e percolação contínua, "⟨k⟩ ≃ 4.5" (Dall e Christensen 2002 [25]; Penrose 2003 [19]) (p. 11).
- Dois efeitos sistemáticos (p. 11): (1) o pico de suscetibilidade é estimador de tamanho finito, que só converge para o limiar assintótico no sistema infinito; o parâmetro de tamanho R/(cL) diminui para N pequeno, e a amostragem densa de 2 a 40 puxa o ajuste para esse regime; (2) a correção de borda faz o grau médio verdadeiro ser um pouco menor que η. "The uncertainty quoted in Equation (11) includes only the scatter of the peak positions and does not account for either systematic effect." "The measured value should therefore be regarded as consistent with, but likely slightly below, the asymptotic critical mean degree of approximately 4.5."
- Continuidade (seção 3.2.3, p. 11; Figura 4, p. 12): g contra L para N = 10², 10³ e 10⁴; a transição fica mais íngreme com N, "consistent with a continuous phase transition"; inclinação dg/dL ajustada na faixa 0.05 < g < 0.99; equação (12): dg/dL ∝ N^(0.80±0.04). Junto com o limiar, apoia a interpretação de "a continuous percolation transition governed by the contactability parameter η" (p. 11).
- Limiar de rede (seção 3.2.4, p. 12): acima de η_network, "a large fraction of civilizations becomes connected through chains of intermediate civilizations, allowing information to propagate across distances much greater than the communication range of any individual civilization". Entre 1 e 4,33, civilizações têm parceiros, mas ficam em "numerous disconnected clusters". "interstellar contact and network formation are distinct processes."
- Pelas contas da reportagem: em η = 4,33, e^(−4,33) ≈ 0,013, ou seja, cerca de 1,3% isoladas (conta não está no artigo).

### 2.11 Seção 4.1–4.3 — Discussão: parâmetro único, RGG e três fases (p. 12–13)

- "A central result of this study is that the large-scale properties of Galactic civilization networks can be described by a single dimensionless quantity" (p. 12).
- "A large number of civilizations does not guarantee connectivity, whereas sufficiently long communication ranges can enable substantial network formation even for relatively small populations" (p. 13). η como "natural complement to the Drake equation" (p. 13).
- Equação (13): η = πn(cL)² — número esperado de nós dentro do raio cL (p. 13). O modelo é "mathematically equivalent to a RGG" (p. 13).
- O autor: as propriedades de conectividade "are not unique to SETI"; "GCNT may therefore be viewed as an application of RGG theory and continuum percolation to the problem of interstellar communication" (p. 13). Na discussão (p. 13), o limiar é dito "consistent with, although systematically below" o valor de cerca de 4,5.
- Três fases (seção 4.3, p. 13): Isolation Phase (η < η_contact): a separação típica entre vizinhos excede o alcance; comunicação direta rara ou ausente. Contact Phase (η_contact < η < η_network): a maioria tem ao menos um parceiro, rede fragmentada; "Information can circulate locally, yet no Galactic-scale communication network exists." Network Phase (η > η_network): componente gigante com fração substancial; informação atravessa escalas galácticas por civilizações intermediárias "even when direct communication is impossible". Tradução fixa: Fase de Isolamento, Fase de Contato, Fase de Rede.

### 2.12 Seção 4.4 — Implicações para o paradoxo de Fermi (p. 13–14)

- Formulação: se civilizações tecnológicas são comuns, por que nenhum contato confirmado? Ausência de contato costuma ser lida como evidência de N muito pequeno (p. 13).
- Mesmo com N ≫ 1, civilizações podem ficar isoladas se o alcance for pequeno ou a distribuição esparsa; nesse caso a rede está na Fase de Isolamento (η < 1) (p. 14).
- "the absence of confirmed extraterrestrial contact does not necessarily imply that humanity is alone in the Galaxy. Rather, it may indicate that Galactic civilization networks have not yet exceeded the contact threshold" (p. 14).
- "The present framework offers a possible interpretation of the Fermi paradox rather than a resolution of it. If the Galaxy lies below the contact threshold (η < 1), humanity may occupy the Isolation Phase of a Galactic civilization network (Section 4.7). Whether this is the case remains unknown, since current observations constrain η only weakly and the model relies on the assumptions discussed in Section 4.8." (p. 14).

### 2.13 Seção 4.5 — Extensão da equação de Drake (p. 14–15)

- Seguindo Prantzos (2020): equação (14) N = DL; equação (15) D = R_ASTRO · f_BIOTEC = R⋆ · fp · ne · fl · fi · fc, o "Drake parameter" (taxa de surgimento de civilizações comunicativas) (p. 14).
- Equação (16): η = (Dc²/R²) L³ (p. 15).
- Gott (1993) [26]: análises antrópicas sobre o futuro de civilizações tecnológicas (p. 15).
- Rahvar e Rouhani [27] (MNRAS 548, 2026, stag405, DOI 10.1093/mnras/stag405, título "Constraints on the lifespan of intelligent technological civilizations in the Galaxy", p. 20): sob hipóteses otimistas, a ausência de contato confirmado implica "an upper limit of order L ≲ 5 × 10³ yr" (p. 15).
- "whereas the Drake equation predicts that the number of civilizations increases linearly with lifetime (N ∝ L), the contactability parameter scales as η ∝ L³" (p. 15).
- Ressalva do autor (p. 15): "This result assumes that the communication range is the light horizon cL, so that range and lifetime are proportional. If range is instead set independently of L, η grows only linearly with L." O Paper III separa alcance de detecção e horizonte de luz.
- Equação (17): L_c = (R²/(Dc²))^(1/3), tempo de vida mínimo para o contato; equação (18): N_c = D L_c = (DR/c)^(3/2) (p. 15).
- Estimativa "optimistic": f_BIOTEC ∼ 0.15 [6] e R_ASTRO ∼ 0.1 yr⁻¹ [5] → D ∼ 0.015 yr⁻¹, "approximately one new communicative civilization every 70 years in the Galaxy"; L_c ∼ 5.5 × 10³ yr; N_c ∼ 83 (p. 15). Pelas contas da reportagem: 1/0,015 ≈ 67 anos; L_c ≈ 5.503 anos; N_c ≈ 82,5.
- "interstellar contact becomes likely only if communicative civilizations typically survive for several thousand years and if several tens of civilizations coexist within the Galaxy" (p. 15).
- "Interestingly, the characteristic lifetime implied by the contact threshold is comparable to the upper limit of order 5 × 10³ yr inferred independently by Rahvar and Rouhani [27]. The two estimates are derived from different considerations: Galactic connectivity in the present work and the Fermi paradox in theirs." (p. 15).
- Tabela 1 (p. 15), para η_contact = 1: D = 10⁻² por ano → L_c = 6.30 × 10³ anos, N_c = 63.0; D = 10⁻³ → 1.36 × 10⁴ anos, 13.6; D = 10⁻⁴ → 2.92 × 10⁴ anos, 2.92. Legenda: na última linha, cL_c/R ≃ 0.6 e N_c ≃ 3; "the boundary correction of Section 2.2 reaches approximately 25% and the number of civilizations is too small for a statistical description to be meaningful. This row is included only to indicate the trend." Todos os valores conferidos pelas contas da reportagem (6.300; 13.572; 29.240 anos; cL_c/R = 0,585 na última linha).

### 2.14 Seção 4.6 — Implicações do limiar de contato para o SETI (p. 16)

- Equação (19): n = ζΣ⋆, com Σ⋆ a densidade superficial de estrelas e ζ a fração de estrelas com civilizações comunicativas; equação (20): η = πζΣ⋆(cL)²; equação (21): ζ_contact = 1/(πΣ⋆(cL)²) (p. 16).
- Σ⋆ ≃ 80 pc⁻² (≃ 8 ly⁻²), "based on the stellar inventory of Bovy [28]" (Bovy 2017, MNRAS 470, 1360–1387, com Gaia DR1, p. 20); L_c ≃ 5500 anos → ζ_contact ≃ 1.4 × 10⁻⁹, "approximately one communicating civilization per 7 × 10⁸ stars" (p. 16).
- Equação (22): ζ = N/N⋆ = fp ne f_BIOTEC (L/T_G), com N⋆ ≃ R⋆ · T_G (número total de estrelas da Galáxia) e T_G a idade da Galáxia; equação (23): fp ne f_BIOTEC ≳ T_G/(πΣ⋆c²L³) (p. 16).
- Para Σ⋆ ≃ 8 ly⁻², L = 5500 anos e T_G = 10¹⁰ anos: fp ne f_BIOTEC ≳ 2.5 × 10⁻³ (p. 16).
- Com os valores ilustrativos fp = 0.1 e ne = 0.2 adotados por Prantzos: f_BIOTEC ≳ 0.125 (p. 16).
- Taxas de ocorrência atuais: fp ne ∼ 0.004–0.5 (Hsu et al. 2019 [29]; Bryson et al. 2021 [30]); o extremo baixo corresponde a taxas conservadoras para planetas do tamanho da Terra contando só estrelas parecidas com o Sol; o alto, a definições mais amplas de zona habitável (Kopparapu et al. 2013 [31]) e mais tipos de estrela, "notably M dwarfs, which dominate the Galactic stellar population [32] but whose habitability remains debated [33]" (Dressing e Charbonneau 2015; Shields, Ballard e Johnson 2016) (p. 16). Daí f_BIOTEC ≳ 5 × 10⁻³ − 6 × 10⁻¹ (p. 16).
- "Although the numerical value remains uncertain, the contact threshold can be reached even if only a modest fraction of potentially habitable planets ultimately develop communicating civilizations" (p. 16).
- Fator de ciclo de trabalho (duty cycle) L/T_G = 5.5 × 10⁻⁷ para L = 5500 anos e T_G = 10¹⁰ anos; "Thus even if communicating civilizations arise on a non-negligible fraction of habitable planets, only a tiny fraction are expected to exist simultaneously. This is another expression of the strong η ∝ L³ dependence" (p. 16).
- Pelas contas da reportagem: 80 por parsec quadrado são cerca de 7,5 por ano-luz quadrado (1 parsec ≈ 3,26 anos-luz); com 7,5 sai ζ ≈ 1,4 × 10⁻⁹ e 2,5 × 10⁻³; com 8 exatos sairiam 1,3 × 10⁻⁹ e 2,4 × 10⁻³ (ver seção 9).

### 2.15 Seção 4.7 — Implicações observacionais (p. 16–17)

- "humanity has been in a communicative technological phase for only about a century. The lack of confirmed extraterrestrial contact over such a short interval is therefore not unexpected, even under relatively optimistic assumptions regarding the abundance of Galactic civilizations" (p. 16).
- Não detecção compatível no nível de 5% se η ≤ −ln(0.05) = ln 20 ≃ 3, "the same value obtained from a Bayesian upper limit with a flat prior"; supõe que toda civilização dentro de cL teria sido detectada (p. 16).
- Equação (24): levantamento completo só até a distância r_s restringe N_s = η(r_s/cL)² = DLr_s²/R², para r_s ≪ R; "The quantity constrained by a null result is therefore N_s, not η"; o limite η ≤ ln 20 só vale com r_s = cL; como N_s depende linearmente de L e η de L³, levantamento muito mais raso que cL dá vínculo fraco (p. 16–17).
- "Current radio SETI surveys are not complete to the critical depth r*_s = (ln 20 cR/D)^1/2 ≃ 3 × 10³ ly [34], and therefore do not yet impose a strong observational limit on η" (Wright, Kanodia e Lubar 2018, AJ 156, 260) (p. 17).
- "The contact threshold η ≃ 1 should consequently be regarded as a physically meaningful reference point rather than an observational upper bound." O limite η ≤ ln 20 ≃ 3 é "adopted as a reference bound in the subsequent papers of this series" e corresponde ao caso idealizado de levantamento completo até r_s = cL (p. 17).
- Com N_s = ln 20 em r_s = cL: L ≲ 7.9 × 10³ anos, "only about 1.4 times larger than the critical lifetime L_c ≃ 5.5×10³ yr" (p. 17). Conferido pelas contas da reportagem: 7.933 anos; razão 1,44.
- "A survey complete to a depth of order 10⁴ ly with no detections would therefore place the Galaxy close to, or below, the contact threshold." Se essa completude é alcançável e se r_s = cL se justifica "lies beyond the scope of this paper"; o Paper III separa alcance detectável e tempo de vida (p. 17).
- Primeiro contato: implicaria η ≳ 1 e, com N = DL, L > L_c e N > N_c; numa leitura bayesiana, favoreceria regiões do espaço de parâmetros com η ≳ 1 (p. 17).
- "In principle, the absence of contact and the occurrence of first contact correspond, respectively, to the Isolation Phase and Contact Phase identified in Figure 5. Future SETI observations may thus provide the first empirical constraints on the connectivity state of the Galactic civilization network" (p. 17).

### 2.16 Seção 4.8 — Limitações e extensões (p. 17)

- "the simplest realization of GCNT, assuming a uniform, coeval population distributed in a two-dimensional Galactic disk" (p. 17).
- Três limitações: densidade homogênea (habitabilidade real varia com o ambiente); rede estática (sem nascimento, evolução e extinção); um só tempo de vida L e, pela identificação do alcance com cL, um só alcance (p. 17).
- Papers II a IV relaxam essas hipóteses; Paper IV substitui o tempo de vida e o alcance únicos "by a joint distribution of lifetimes and communication ranges" (p. 17).
- "Despite its simplicity, the present paper establishes the concepts of contactability and connectivity that underlie all subsequent extensions" (p. 17).

### 2.17 Seção 5 — Conclusões (p. 17–18)

- Reafirma o parâmetro único, os dois limiares (η_contact ≃ 1; η_network ≃ 4.33), as três fases e η ∝ L³ "when the communication distance is identified with the light horizon cL" (p. 17–18).
- "The present study suggests that the fundamental question for SETI is not only how many civilizations exist in the Galaxy, but also how well connected they are." "GCNT extends the Drake equation from abundance to connectivity" (p. 18).

### 2.18 Declarações (p. 18)

- IA generativa: o autor usou o Microsoft 365 Copilot (Microsoft Corporation) para ajudar no desenvolvimento do manuscrito (redação e revisão do texto, melhoria da expressão em inglês, refinamento da estrutura do argumento e preparação dos conceitos das figuras) e o Claude (Anthropic) para obter uma revisão crítica do manuscrito, fazer conferências numéricas independentes dos resultados e ajudar a redigir as passagens revistas. Todo o conteúdo gerado com ajuda de IA foi revisto, editado e verificado pelo autor, que assume total responsabilidade pelo conteúdo, inclusive análises, interpretações e conclusões.
- Conflito de interesses: o autor declara não ter interesses financeiros concorrentes nem relações pessoais conhecidas que pudessem influenciar o trabalho.
- Dados: código e dados disponíveis com o autor "upon reasonable request".
- Financiamento: o artigo não declara.

---

## 3. Citações possíveis (original em inglês, com página)

1. "the problem may not be one of abundance alone, but also of connectivity." (p. 4)
2. "the existence of many civilizations does not necessarily imply that interstellar contact is likely." (p. 3)
3. "Even if the Galaxy hosts a large number of technological societies, they may remain spatially isolated or temporally disconnected." (p. 3)
4. "This threshold does not imply the existence of a Galactic-wide communication network." (p. 9)
5. "A large number of civilizations does not guarantee connectivity, whereas sufficiently long communication ranges can enable substantial network formation even for relatively small populations." (p. 13)
6. "GCNT may therefore be viewed as an application of RGG theory and continuum percolation to the problem of interstellar communication." (p. 13)
7. "The present framework offers a possible interpretation of the Fermi paradox rather than a resolution of it." (p. 14)
8. "Whether this is the case remains unknown, since current observations constrain η only weakly and the model relies on the assumptions discussed in Section 4.8." (p. 14) — ao traduzir, trocar "Section 4.8" por "nas hipóteses do modelo".
9. "interstellar contact becomes likely only if communicative civilizations typically survive for several thousand years and if several tens of civilizations coexist within the Galaxy." (p. 15) — condição: sob a estimativa otimista de D.
10. "Compared with this timescale, humanity has been in a communicative technological phase for only about a century." (p. 16)
11. "The lack of confirmed extraterrestrial contact over such a short interval is therefore not unexpected, even under relatively optimistic assumptions regarding the abundance of Galactic civilizations." (p. 16)
12. "Thus even if communicating civilizations arise on a non-negligible fraction of habitable planets, only a tiny fraction are expected to exist simultaneously." (p. 16)
13. "The contact threshold η ≃ 1 should consequently be regarded as a physically meaningful reference point rather than an observational upper bound." (p. 17)
14. "the discovery of an extraterrestrial civilization would not merely reveal the existence of another civilization, but would also update our statistical expectations regarding the Galactic civilization population as a whole." (p. 17)
15. "Despite its simplicity, the present paper establishes the concepts of contactability and connectivity that underlie all subsequent extensions." (p. 17)
16. "The present study suggests that the fundamental question for SETI is not only how many civilizations exist in the Galaxy, but also how well connected they are." (p. 18)
17. "Silence need not imply rarity: civilizations may lie in an Isolation Phase" (Highlights, p. 2)
18. "Interestingly, the characteristic lifetime implied by the contact threshold is comparable to the upper limit of order 5 × 10³ yr inferred independently by Rahvar and Rouhani." (p. 15; no original a frase termina com a chamada "[27]")

Tradução: singular ("escreve Tsumura"); "we suggest"/"suggests" vira "sugere"; não cortar a condição das frases 9 e 11 (hipóteses otimistas).

---

## 4. Ressalvas e limitações declaradas pela fonte

- Modelo idealizado: disco plano bidimensional, uniforme, de raio 50.000 anos-luz; a Galáxia real tem estrutura espiral e gradientes de densidade (p. 6, p. 17).
- População coeva e estática: todas surgem juntas e ficam ativas o tempo todo; sem nascimento, evolução nem extinção (p. 6, p. 17). O próprio artigo diz na introdução que civilizações podem estar "temporally disconnected" (p. 3), mas este modelo não trata o tempo; isso fica para o Paper III.
- Tempo de vida único e, pela identificação do alcance com cL, alcance único (p. 17).
- η ∝ L³ depende de igualar o alcance ao horizonte de luz cL; com alcance independente de L, η cresce só linearmente com L (p. 15).
- Correção de borda: η superestima o grau médio; 4% em cL/R = 0,1, 8% em 0,2, 33% em 0,8 (p. 7); dispersão em η pequeno na Figura 2 (p. 9).
- O ± 0,13 do limiar de rede inclui só a dispersão dos picos, não os dois efeitos sistemáticos (tamanho finito e correção de borda); o valor é "consistent with, but likely slightly below" 4,5 (p. 11).
- Tabela 1, linha de D = 10⁻⁴: correção de borda de cerca de 25% e poucas civilizações para estatística; "included only to indicate the trend" (p. 15).
- O cálculo de L_c ∼ 5.500 anos usa a estimativa "optimistic" de D (f_BIOTEC ∼ 0,15 com fl = fc = 1) (p. 4, p. 15); com D menor, L_c cresce (Tabela 1).
- f_BIOTEC exigido depende do produto fp·ne, "poorly known" (p. 16); a habitabilidade em anãs M "remains debated" (p. 16).
- O limite de não detecção (η ≤ ln 20) supõe que toda civilização dentro de cL teria sido detectada; os levantamentos de rádio atuais não estão completos até a profundidade crítica, e o vínculo observacional sobre η é fraco (p. 16–17). Se r_s = cL se justifica fisicamente "lies beyond the scope of this paper" (p. 17).
- É "a possible interpretation of the Fermi paradox rather than a resolution of it"; não se sabe se a Galáxia está abaixo do limiar (p. 14).
- A matemática não é nova: o autor apresenta a GCNT como aplicação da teoria de grafos geométricos aleatórios e da percolação contínua; as propriedades "are not unique to SETI" (p. 13).
- Código e dados não públicos (sob pedido) (p. 18).

---

## 5. Mapa de contexto

FONTE — antecedentes citados no próprio artigo (cite como "segundo o artigo de Tsumura"):
- Hart (1975), "Explanation for the Absence of Extraterrestrials on Earth" [1]; Tarter (2001), revisão do SETI na Annual Review of Astronomy and Astrophysics [2]; Drake (1965), "The Radio Search for Intelligent Extraterrestrial Life", em Current aspects of exobiology [3]; Bracewell (1960), "Communications from Superior Galactic Communities", Nature [4]; von Hoerner (1961), Science [9]; Oliver (1975), Icarus [13]; Landis (1998), percolação e colonização, Journal of the British Interplanetary Society [21]; Hetesi e Regaly (2006), "A New Interpretation of Drake-Equation", JBIS [12]; Prantzos (2020) [5]; Frank e Sullivan (2016) [10]; Westby e Conselice (2020) [8]; Kipping, Frank e Scharf (2020) [11]; Balbi (2018) [14]; Grimaldi e Marcy (2018), PNAS [15]; Grimaldi et al. (2018), PASP [16]; Totani (2020) [7]; Tsumura (2020) [6]; Gott (1993), Nature [26]; Rahvar e Rouhani (2026), MNRAS [27]; Wright, Kanodia e Lubar (2018), AJ [34].
- Base matemática citada: Newman (2018), Networks [17]; Stauffer e Aharony (1992), Introduction to Percolation Theory [18]; Penrose (2003), Random Geometric Graphs [19]; Meester e Roy (1996), Continuum Percolation [20]; Dall e Christensen (2002), "Random geometric graphs", Physical Review E [25].
- Astrofísica citada: Bovy (2017), inventário estelar da vizinhança solar com Gaia DR1 [28]; Hsu et al. (2019) [29] e Bryson et al. (2021) [30], taxas de ocorrência de planetas com dados do Kepler; Kopparapu et al. (2013), zonas habitáveis [31]; Dressing e Charbonneau (2015), anãs M [32]; Shields, Ballard e Johnson (2016), habitabilidade em anãs M [33].
- Novidade segundo o autor: os trabalhos anteriores tratam contato como fenômeno entre pares (p. 4) ou de forma qualitativa (Hetesi e Regaly, p. 5); este artigo trata a conectividade global da rede e dá "a first quantitative realization of GCNT" (p. 6). A matemática (RGG, percolação contínua) é conhecida; o enquadramento para o SETI é a contribuição (p. 13).
- Implicações e próximos passos apontados: η como complemento da equação de Drake (p. 13, p. 15); converter resultados do SETI em vínculos quantitativos (p. 17); Papers II (estrutura galáctica e zona habitável galáctica), III (causalidade de espaço-tempo; escuta, audibilidade, escuta mútua, retransmissão; separação entre alcance e horizonte de luz) e IV (distribuições de tempo de vida e alcance) (p. 6, p. 17).

Histórico na casa (coerência):
- Matéria de 7/12 (edicoes/2026-12-07/08-redes-civilizacoes-galacticas): Paper IV da mesma série. Lá o Paper I aparece como depositado no Zenodo, tendo "introduziu a contatabilidade, representada pela letra grega η (eta)". Novidade agora: o Paper I chegou ao arXiv, submetido à Acta Astronautica, e foi noticiado pelo Astrobiology.com em 24/12. A matéria de 7/12 também contou a reunião de Green Bank (novembro de 1961), o Projeto Ozma e citou Prantzos (2020) e Kipping, Frank e Scharf (2020); usou o 2,75 do Paper II e os limiares do Paper III/IV (0,9718; 1,193; 1,303; 2,0278), que são de outras redes e outras definições: não comparar com o 4,33 deste artigo.
- Matérias vizinhas: 23/12 (04-tecnoassinaturas-duracao-radio: tempo de vida da tecnoassinatura, não da civilização); 22/12 (ALPACA, Hat Creek); 10/12 (silêncio a até 100 anos-luz, Marcy); 11/12 (raridade da vida tecnológica, Díaz-Pachón). Este artigo não cita nenhuma delas.

CONTEXTO (externo, com grau de confiança):
- Paradoxo de Fermi: a pergunta atribuída a Enrico Fermi, num almoço em Los Alamos em 1950, com colegas como Edward Teller, Herbert York e Emil Konopinski (alta confiança no ano e no lugar; a frase exata varia nos relatos).
- Equação de Drake: apresentada por Frank Drake na reunião de Green Bank, em novembro de 1961 (alta confiança; já usada em 7/12). O Projeto Ozma (1960) observou Tau Ceti e Epsilon Eridani em 1.420 MHz (alta confiança; já usado em 7/12).
- Teoria da percolação: introduzida por Simon Broadbent e John Hammersley em 1957 (alta confiança; usada em 7/12). Percolação contínua em redes planas aleatórias: Edgar Gilbert, "Random Plane Networks", 1961 (alta confiança; usada em 7/12).
- Grafos aleatórios sem geometria (Erdős e Rényi, por volta de 1959–1960): o componente gigante aparece quando o grau médio passa de 1 (alta confiança). Em grafos geométricos de duas dimensões, o limiar sobe para um grau médio de cerca de 4,51 (valor numérico consolidado na literatura, cerca de 4,512; alta confiança), porque vizinhos de um mesmo ponto tendem a ser vizinhos entre si, e muitas ligações ficam "redundantes" dentro de um mesmo bairro. Isso ajuda a explicar por que o limiar de contato (η ≈ 1) não basta para a rede. O resumo do Paper III (arquivo de apuração) chama 4,51 de "coeval value" do limiar de escuta.
- Wright, Kanodia e Lubar (2018) estimaram que o volume de busca SETI feito até então equivalia a examinar o volume de uma banheira de hidromassagem grande de água dos oceanos da Terra (alta confiança; analogia amplamente divulgada; não está neste artigo, que só cita o trabalho pela completude dos levantamentos). A analogia anterior, de Jill Tarter, falava num copo de água do oceano (confiança média-alta).
- Breakthrough Listen, maior programa SETI em rádio da última década, lançado em 2015 (alta confiança). Não citado pelo artigo.
- Raio da Via Láctea: o valor mais citado para o disco estelar é de cerca de 100 mil anos-luz de diâmetro, mas há estimativas maiores (confiança média-alta); o Sol fica a cerca de 26 mil a 27 mil anos-luz do centro (alta confiança). O artigo usa R = 50.000 anos-luz como aproximação "comparable to the radius of the Milky Way".
- Primeiras transmissões de rádio comerciais: década de 1920 (alta confiança), coerente com o "about a century" do artigo. Mensagem de Arecibo: 16 de novembro de 1974, rumo ao aglomerado M13 (alta confiança). Para a matéria, prefira o número do artigo ("cerca de um século").
- Acta Astronautica: revista da Academia Internacional de Astronáutica, publicada pela Elsevier (alta confiança pelo conhecimento geral, mas NÃO conferido nos arquivos baixados; a ficha manda usar só o nome da revista).
- Anãs M (anãs vermelhas): cerca de três quartos das estrelas da Galáxia (alta confiança na ordem de grandeza); a habitabilidade é debatida por causa de erupções estelares intensas e do travamento por maré (alta confiança).

---

## 6. Lacunas para o leitor leigo

- SETI (CONTEXTO): sigla em inglês para busca por inteligência extraterrestre; procura sinais de tecnologia de outras civilizações, sobretudo emissões de rádio e laser. É busca de tecnoassinaturas, não de vida em geral. FONTE: Tarter (2001) descreve o SETI como empreendimento que abrange tecnoassinaturas, comunicação interestelar e evidências de civilizações tecnológicas (p. 3).
- Tecnoassinatura (CONTEXTO): qualquer sinal observável de tecnologia (definição usada em 7/12; manter igual à matéria 01-padroes-evidencia-vida, se ela usar o termo). Bioassinatura é sinal de vida em geral, não necessariamente tecnológica.
- Paradoxo de Fermi (FONTE + CONTEXTO): contradição entre a idade e o tamanho da Galáxia, que sugerem muitas oportunidades para civilizações, e a ausência de evidência delas; resumido na pergunta "Where is everybody?" ("onde está todo mundo?") (p. 3). Data e lugar: Los Alamos, 1950 (CONTEXTO).
- Equação de Drake (FONTE): multiplica a taxa de formação de estrelas, a fração com planetas, o número de planetas habitáveis por sistema, as probabilidades de vida, de inteligência e de tecnologia de comunicação, e o tempo de vida comunicativo L, para estimar quantas civilizações comunicativas existem ao mesmo tempo (p. 4). Não é uma lei física: é uma organização da ignorância, com fatores biológicos e sociais muito incertos (as estimativas de N "span many orders of magnitude", p. 4).
- Parâmetro de Drake D (FONTE): o produto de todos os fatores menos L; é a taxa com que surgem civilizações comunicativas na Galáxia, em civilizações por ano. Com D ∼ 0,015 por ano, nasce uma a cada cerca de 70 anos (p. 15). N = D·L vale num estado estacionário em que surgimentos e desaparecimentos se equilibram (CONTEXTO: é a mesma lógica da lei de Little, citada em 7/12).
- Tempo de vida comunicativo L (FONTE): o período em que uma civilização se mantém tecnologicamente ativa, transmitindo e escutando (p. 6); não é a idade da espécie. Para a humanidade, "about a century" (p. 16). Não confundir com o tempo de vida de uma tecnoassinatura específica (matéria de 23/12).
- Ano-luz e horizonte de luz cL (FONTE + CONTEXTO): ano-luz é a distância que a luz percorre em um ano, cerca de 9,46 trilhões de quilômetros (CONTEXTO). Como nenhum sinal viaja mais rápido que a luz, uma civilização que transmite por L anos só pode trocar sinais com quem está a no máximo cL anos-luz (com c = 1 ano-luz por ano, cL anos-luz = L anos-luz) (p. 6). Uma civilização com 5.500 anos de rádio alcança um círculo de 5.500 anos-luz de raio.
- Parsec e densidade superficial (CONTEXTO + FONTE): 1 parsec ≈ 3,26 anos-luz; densidade superficial é o número de estrelas por unidade de área do disco, como se a Galáxia fosse vista de cima e achatada. Perto do Sol, cerca de 80 estrelas por parsec quadrado, ou cerca de 8 por ano-luz quadrado, segundo o artigo (p. 16).
- Simulação de Monte Carlo e realização (CONTEXTO + FONTE): método que usa sorteios aleatórios repetidos para estimar o comportamento médio de um sistema; o nome vem do cassino de Mônaco. Cada "realização" é uma Galáxia sorteada; o artigo faz 100 para cada par (N, L) e tira médias (p. 6–7).
- Rede, nó, ligação, grau e grau médio (FONTE + CONTEXTO): uma rede é um conjunto de pontos (nós) ligados por conexões (arestas); o grau de um nó é o número de ligações que ele tem; o grau médio é a média sobre todos os nós. Aqui, nós são civilizações, ligações são pares que podem se comunicar, e o grau médio é η (p. 7).
- Grafo geométrico aleatório (FONTE + CONTEXTO): pontos espalhados ao acaso num espaço, ligados sempre que estão a menos de certa distância; é o modelo de redes sem fio em que cada aparelho só conversa com quem está ao alcance do sinal (o artigo cita redes sem fio, sistemas ecológicos e redes de sensores como exemplos, p. 5).
- Distribuição de Poisson e e^(−η) (FONTE + CONTEXTO): quando pontos são espalhados ao acaso e de forma independente, o número que cai dentro de uma área segue a distribuição de Poisson; se a média é η, a chance de não cair nenhum é e^(−η), em que e ≈ 2,718 é a base dos logaritmos naturais (CONTEXTO). Com η = 1, 37% de chance de ficar sem vizinho; com η = 3, cerca de 5% (pelas contas da reportagem, e^(−3) ≈ 0,050) (p. 8–9, p. 16).
- Percolação e percolação contínua (FONTE + CONTEXTO): estudo de como aglomerados conectados se formam conforme ligações são acrescentadas (p. 5); acima de uma densidade crítica, surge de repente um aglomerado que atravessa o sistema. Percolação "contínua" é a versão em que os pontos estão num espaço contínuo (um plano), e não numa grade (CONTEXTO).
- Componente gigante e parâmetro de ordem (FONTE): o maior aglomerado conectado; sua fração g = S_max/N é o "parâmetro de ordem", o número que sai de perto de zero e salta para perto de 1 na transição (p. 10). CONTEXTO: o termo vem da física das transições de fase, como a magnetização de um ímã.
- Suscetibilidade χ (FONTE): tamanho típico dos aglomerados finitos, excluído o maior; tem pico na transição, porque ali os aglomerados médios estão no auge, prestes a se fundir no gigante (p. 11).
- Transição de fase contínua, efeitos de tamanho finito e limite termodinâmico (FONTE + CONTEXTO): numa transição contínua, a grandeza de ordem cresce sem salto descontínuo, mas cada vez mais rapidamente; num sistema finito, a transição aparece suavizada e fica mais abrupta conforme o sistema cresce (p. 11); no "limite termodinâmico", o sistema infinito, ela vira um ponto crítico nítido. Aqui, mais civilizações = sistema maior, por isso a inclinação cresce com N (equação 12).
- Lei de potência (FONTE + CONTEXTO): relação do tipo y ∝ x^a; em gráfico com os dois eixos logarítmicos vira uma reta de inclinação a; aqui, a ≈ 0,80 (p. 11–12).
- Escala logarítmica (CONTEXTO): cada marca do eixo multiplica o valor por dez; "log N = 3" é N = 1.000. Nas figuras, log L vai de 2 (100 anos) a cerca de 4,6 (40 mil anos).
- Número adimensional (CONTEXTO): grandeza sem unidade, que é a mesma qualquer que seja o sistema de unidades; η é contagem média de vizinhos, por isso é adimensional.
- Colapso de dados (FONTE): quando resultados de muitas combinações de parâmetros caem sobre uma única curva ao serem desenhados contra a variável certa; é a evidência de que η, e não N ou L separados, governa o isolamento (p. 8).
- Efeito de borda (FONTE): civilizações perto da borda do disco têm parte do círculo de alcance fora da Galáxia e, por isso, menos vizinhos que o previsto (p. 7).
- Limite de 5% e ln 20 (FONTE + CONTEXTO): se a chance de não ver nada é e^(−η), exigir que o silêncio tenha pelo menos 5% de probabilidade dá η ≤ ln 20 ≈ 3 (p. 16). CONTEXTO: ln é o logaritmo natural; ln 20 ≈ 2,996. "Prior plano" é a hipótese bayesiana de que, antes dos dados, todos os valores de η são igualmente plausíveis; com zero detecções, o limite superior de 95% é o mesmo ln 20 (o artigo diz isso, p. 16).
- Fração de estrelas ζ e ciclo de trabalho L/T_G (FONTE): ζ é a fração de estrelas que abrigam uma civilização comunicativa agora; L/T_G é a fração da idade da Galáxia que uma civilização passa ativa. Mesmo que muitos planetas habitáveis gerem civilizações ao longo da história, só uma fração mínima está ativa ao mesmo tempo (p. 16).
- Zona habitável e taxas de ocorrência fp·ne (CONTEXTO + FONTE): zona habitável é a faixa de distâncias de uma estrela em que um planeta rochoso poderia ter água líquida na superfície; fp·ne é a fração de estrelas com planeta potencialmente habitável, estimada com dados do telescópio Kepler, entre 0,004 e 0,5 conforme as hipóteses (p. 16).
- Anãs M (CONTEXTO + FONTE): estrelas pequenas e frias, as mais numerosas da Galáxia (p. 16); a habitabilidade de seus planetas é debatida (p. 16).
- Preprint e revisão por pares (CONTEXTO): preprint é a versão que o autor divulga antes ou durante a avaliação de uma revista; revisão por pares é a leitura crítica por especialistas anônimos que decide a publicação. arXiv é o repositório de preprints usado por físicos e astrônomos. Este artigo foi submetido, não aceito.

---

## 7. Analogias e cenas de abertura

Analogias (fiéis ao modelo):
1. Pedras para atravessar um rio: com poucas pedras no leito, muitas têm uma vizinha a um passo (contato), mas não há caminho de uma margem à outra (rede). Só acima de certa densidade surge uma trilha contínua. É exatamente a diferença entre η ≈ 1 (a maioria tem um parceiro) e η ≈ 4,3 (um aglomerado que atravessa a Galáxia).
2. Rádios de alcance curto numa região: cada aparelho só fala com quem está dentro de um círculo de alcance; com poucos aparelhos ou alcance pequeno, cada um fica sozinho; com mais, formam-se grupos; com o suficiente, um recado passado de mão em mão chega ao outro lado. É o grafo geométrico aleatório, usado de verdade para redes sem fio (p. 5). Ressalva: no modelo de Tsumura não há tempo de retransmissão; o repasse em cadeia é uma possibilidade estrutural da rede, não um processo simulado.
3. O peso de L (η ∝ L³): dobrar o tempo de vida de todas as civilizações dobra quantas existem ao mesmo tempo (N = D·L) e dobra o raio do círculo de alcance de cada uma, o que quadruplica a área; o número médio de vizinhos fica oito vezes maior (2 × 4 = 8, pela equação 16). Vale só se o alcance for o horizonte de luz cL.
4. Opção para percolação: café coado (a água só atravessa o pó quando os caminhos entre os grãos se conectam) ou incêndio florestal (só se alastra se as árvores estão perto o bastante; usado em 7/12 — evitar repetir).

Cenas de abertura:
1. A bolha de rádio humana: há cerca de um século a humanidade emite sinais de rádio; essa "bolha" teria uns 100 anos-luz de raio, contra os 50 mil anos-luz do disco do modelo. Pelas contas da reportagem, a área do círculo de 100 anos-luz é cerca de 4 milionésimos da área do disco (razão (100/50.000)² = 4 × 10⁻⁶). Um ponto quase invisível num mapa da Galáxia, que mostra por que o silêncio "não é inesperado", nas palavras do autor (p. 16).
2. A Galáxia refeita no computador: Tsumura sorteia milhares de pontos num disco, traça uma linha entre cada par mais próximo que cL, conta quantos ficaram sozinhos e repete 100 vezes para cada combinação — Galáxias de brinquedo, de 2 a 10 mil civilizações e de 100 a 40 mil anos de vida, em que aparece uma lei simples: P₀ = e^(−η).
3. Uma noite num arquipélago de ilhas com faróis: cada farol só enxerga os vizinhos dentro do alcance da luz; em muitas ilhas há quem veja um vizinho, mas nenhuma mensagem atravessa o arquipélago inteiro. Imagem para "contato não é conectividade", o título interno do resumo gráfico (p. 1). Ressalva: no modelo, o alcance é o tempo de vida vezes a velocidade da luz, e as civilizações são pontos num disco plano.

---

## 8. Inventário visual

Todas as figuras são imagens raster embutidas no PDF (resolução nativa: resumo gráfico 3984 × 1593 px; Figure 1, 3888 × 3696; Figure 2, 1618 × 1244; Figure 3, 8442 × 3774; Figure 4, 3306 × 1467; Figure 5, 757 × 582). Recortadas da página a 300 dpi. As Figures 1 a 4 são resultados de simulação de Monte Carlo com civilizações hipotéticas; o resumo gráfico e a Figure 5 são esquemas. Nenhuma mostra observação. Valores lidos nos gráficos são aproximados.

### fig01 — Graphical Abstract (p. 1)
- Legenda original: não há legenda; a imagem fica sob o título "Graphical Abstract", o título do artigo e o nome do autor.
- Conteúdo: título interno "Galactic civilization networks: contact is not connectivity". Centro: diagrama com eixo vertical "number of civilizations, N (log)" e horizontal "communicative lifetime, L (log)"; duas retas pretas descendentes rotuladas "η ≃ 1" e "η ≃ 4.3"; faixas "Isolation η < 1" (cinza), "Contact 1 < η < 4.3" (salmão) e "Network η > 4.3" (azul); reta tracejada ascendente "Drake: N = DL"; ponto marcado no cruzamento com η ≃ 1, com linhas pontilhadas até "N_c" e "L_c". À esquerda, dois discos: "Contact Phase — local contacts, fragmented clusters" (em cima, muitos pontos laranja e alguns círculos vazios) e "Isolation Phase — most civilizations isolated, P₀ ≈ 1" (embaixo, maioria de círculos vazios e poucos pares laranja); linhas tracejadas ligam cada disco a um ponto do diagrama. À direita: disco "Network Phase — a Galaxy-spanning giant component" com malha de pontos azuis ligados; legenda "isolated civilization" (círculo vazio), "local contact (finite cluster)" (ponto laranja), "Galaxy-spanning giant component" (ponto azul); coluna "Contactability η = N(cL/R)²", definições de N, L, R e η ("mean number of contact partners per civilization"), "isolated fraction P₀ ≃ e^−η", "contact: η_contact ≃ 1", "network: η_network ≃ 4.3", "With Drake N = DL: η ∝ L³", "L_c ≈ 5.5 × 10³ yr, N_c ≈ 83", "for optimistic D ≈ 0.015 yr⁻¹". O artigo não diz se os discos são realizações da simulação: tratar como ilustração esquemática.
- Observação: a imagem de destaque do post do Astrobiology.com é cópia reduzida deste resumo gráfico e não deve ser usada.

### fig02 — Figure 1 (p. 8)
- Legenda original integral: "Figure 1: Phase diagram of the isolation probability P0 in the (N, L) parameter space. The colour scale represents P0, the fraction of civilizations that remain isolated from all others. Three green dashed lines representing η = 0.1, 1, and 4.33 are overplotted, where ηcontact = 1 and ηnetwork = 4.33 are the contact and network thresholds, respectively. Regions with small N and short communicative lifetimes L are dominated by isolated civilizations (P0 ≃ 1), whereas increasing either quantity rapidly reduces the isolation probability. The transition separates a regime where interstellar contact is unlikely from one where contact becomes increasingly probable."
- Leitura: eixo horizontal log L (2,0 a cerca de 4,6); vertical log N (cerca de 0,3 a 4); barra de cores P₀ de 0,0 (preto) a 1,0 (branco), passando por vermelho e laranja. Três linhas tracejadas verdes paralelas, de inclinação −2 no plano log-log; da esquerda para a direita, η = 0,1, η = 1 e η = 4,33 (conferido pela reportagem com a equação 5 e R = 50.000 anos-luz: em log N = 4, as linhas cortam log L ≈ 2,2, 2,7 e 3,0). Os rótulos "η=1" e "η=0.1" estão desenhados entre a primeira e a segunda linha, de modo ambíguo; "η=4.33" fica à direita da terceira. Na parte de baixo (N pequeno), manchas e listras irregulares: flutuação estatística e efeito de borda com poucas civilizações.

### fig03 — Figure 2 (p. 9)
- Legenda original integral: "Figure 2: Isolation probability P0 as a function of the contactability parameter, η = N(cL/R)², which is the expected number of direct contacts per civilization in the limit cL/R → 0. Symbols represent Monte Carlo simulations for different combinations of N and L, while the red solid curve shows the Poisson prediction P0 = e^−η. The collapse of all simulation results onto a single curve indicates that the isolation probability is governed by the expected number of contacts per civilization. The departures from the curve at small η reflect the boundary deficit discussed in Section 3.1.2, since small η is necessarily reached at large cL/R."
- Leitura: eixo horizontal logarítmico "Contactability parameter, η", de 0,001 a 10; vertical "Isolation probability, P0", de 0 a 1; centenas de asteriscos pretos; curva vermelha em S invertido, que passa por cerca de 0,37 em η = 1. Dispersão visível abaixo da curva para η entre cerca de 0,001 e 0,5 (pontos com P₀ entre cerca de 0,2 e 0,9), atribuída pelo autor ao efeito de borda.

### fig04 — Figure 3 (p. 10)
- Legenda original integral: "Figure 3: Phase diagrams of Galactic civilization networks in the (N, L) parameter space. In both panels, the green dashed line indicates the relation η = ηnetwork = 4.33. Left: Giant component fraction, g = S_max/N. The colour scale represents the fraction of civilizations belonging to the largest connected component. A sharp transition is observed between a fragmented regime (g ≃ 0) and a highly connected regime (g ≃ 1), indicating the emergence of a Galactic-scale communication network. Right: Network susceptibility, log χ. The colour scale represents the characteristic size of finite connected components. A pronounced ridge of enhanced susceptibility coincides with the transition region seen in the left panel, identifying the percolation transition of the network."
- Leitura: dois painéis com os mesmos eixos de Figure 1 (log L na horizontal, log N na vertical). Esquerda: g de 0 (preto) a 1 (branco); metade inferior esquerda preta, superior direita branca, borda nítida sobre a linha verde η = 4,33; faixa avermelhada na base (N muito pequeno; leitura do leitor científico, não comentada pelo artigo: com N = 2, g vale no mínimo 0,5 por definição). Direita: log χ de 0 a 1 na barra de cores (o artigo não comenta a normalização da escala); fundo preto com faixa diagonal branca e brilhante sobre a linha verde. No alto do painel esquerdo há dois pequenos traços soltos que fazem parte da imagem original (resto de texto cortado no próprio arquivo do autor); a figura entra sem retoque.

### fig05 — Figure 4 (p. 12)
- Legenda original integral: "Figure 4: Sharpening of the network transition with civilization number. Left: Giant component fraction g as a function of communicative lifetime L for civilization number N = 10², 10³, and 10⁴. The transition becomes progressively steeper with increasing N. Right: Dependence of the transition slope dg/dL on civilization number N. The solid line shows the best-fitting power-law relation, dg/dL ∝ N^0.8."
- Leitura: esquerda, eixo horizontal log L de 2,0 a 5,0, vertical log g de −4,0 a 0; curvas preta (N = 100), vermelha (N = 1.000) e azul (N = 10.000). À esquerda, a curva de N = 100 começa em log g = −2 (g = 1/N: o maior "aglomerado" é uma civilização sozinha), e as de N = 1.000 e 10.000 começam um pouco acima de −3 e de −4 (cerca de −2,7 e −3,5: já há pares ou trios ligados); leitura do leitor científico, não comentada pelo artigo. As curvas chegam a log g = 0 em log L ≈ 4,1 (N = 100), 3,6 (N = 1.000) e 3,1 (N = 10.000), valores aproximados um pouco acima dos tempos de vida em que η = 4,33 (pelas contas da reportagem: L ≈ 10.400, 3.290 e 1.040 anos, ou log L ≈ 4,02, 3,52 e 3,02), o que é esperado, porque g chega a 1 só depois do limiar. Direita: eixo horizontal log N de 2,0 a 4,0, vertical log(dg/dL) de −4,5 a −2,0; cerca de 18 asteriscos (contagem visual) e reta ajustada de inclinação 0,8. Unidade de dg/dL não informada (presumivelmente por ano, não confirmado).

### fig06 — Figure 5 (p. 14)
- Legenda original integral: "Figure 5: Schematic phase diagram of Galactic civilization networks in the (L, N) parameter space. The solid lines correspond to the contact threshold, η = N(cL/R)² ≃ 1, and the network threshold, η = N(cL/R)² ≃ 4.3, which divide the parameter space into three connectivity regimes: the Isolation Phase, Contact Phase, and Network Phase. In the Isolation Phase (η < 1), most civilizations remain isolated (P0 ∼ 1). In the Contact Phase (1 < η < 4.3), interstellar contact becomes common, but the network remains fragmented into disconnected clusters (0 < P0 < 1). In the Network Phase (η > 4.3), a giant connected component emerges and Galactic-scale communication becomes possible (P0 ∼ 0). The dashed line represents the Drake relation, N = DL, for a fixed Drake parameter D. Its intersections with the contact threshold define the characteristic values (Lc, Nc) required for the onset of interstellar contact."
- Leitura: esquema sem dados; eixo horizontal "Communicative Lifetime, L", vertical "The Number of Civilizations, N" (sem indicação de escala logarítmica); duas retas descendentes paralelas; quadros "η = N(L/R)² ~1" e "η = N(L/R)² ~4.3" (sem o c, ao contrário do texto); rótulos "Isolation Phase η < 1, P0 ~ 1", "Contact Phase 1 < η < 4.3, 0 < P0 < 1", "Network Phase η > 4.3, P0 ~ 0"; reta tracejada ascendente "Drake Equation N = DL"; cruzamento com a reta de η ~ 1 marcado por linhas pontilhadas até N_c e L_c. Imagem embutida de baixa resolução (757 × 582 px).

### Não entram
- Tabela 1 (p. 15): não é figura; valores na seção 2.13.
- Imagem de destaque do post (cópia reduzida do resumo gráfico).

---

## 9. Dúvidas de apuração e alertas para a redação

1. Estágio: preprint enviado ao arXiv em 1 de novembro de 2026, submetido à Acta Astronautica, sem revisão por pares. Nunca "publicado na Acta Astronautica". O Astrobiology.com noticiou em 24 de dezembro.
2. Mesma série, artigo diferente da matéria de 7/12: este é o Paper I (fundador); a matéria de 7/12 tratou do Paper IV. Não repetir como novidade o que já saiu nem atribuir a este artigo nada do Paper IV (distribuições de tempo de vida, covariância C, fronteira de retransmissão, fatores 3,1 e 80%). O 2,75 é do Paper II; aqui, o limite de referência é ln 20 ≈ 3.
3. Não comparar o 4,33 deste artigo com os limiares citados em 7/12 (0,9718; 1,193; 1,303; 2,0278): são de redes diferentes (escuta, audibilidade, retransmissão, escuta mútua), no modelo de espaço-tempo do Paper III, com outra definição de alcance. O resumo do Paper III (arquivo de apuração) chama 4,51 de valor "coeval" do limiar de escuta, coerente com o "approximately 4.5" citado aqui.
4. Zenodo: o arXiv registra o DOI 10.5281/zenodo.23190277 como "Report number" (depósito anterior). Data e conteúdo do depósito não conferidos; não dizer quando foi depositado nem se é idêntico.
5. Inconsistências e arredondamentos internos da fonte (registrar, não resolver no texto):
   - Limiar de rede: 4.33 ± 0.13 no corpo (p. 11) e no resumo (p. 3); "≃ 4.3" nos Highlights (p. 2), no resumo gráfico (p. 1) e na Figure 5 (p. 14).
   - Tempo de vida crítico: "∼ 5000-yr lifetimes" nos Highlights (p. 2); "L_c ∼ 5.5 × 10³ yr" no corpo (p. 15); "L_c ≈ 5.5 × 10³ yr" no resumo gráfico; "L_c ≃ 5500 yr" na p. 16.
   - Figure 5: os quadros escrevem η = N(L/R)², sem a velocidade da luz c, enquanto o texto e a legenda usam N(cL/R)² (equivalentes se L for medido em anos e R em anos-luz, com c = 1 ano-luz por ano). A legenda diz "Its intersections" (plural), mas o esquema mostra um só cruzamento da reta de Drake com o limiar de contato.
   - Densidade de estrelas: "Σ⋆ ≃ 80 pc−2 (≃ 8 ly−2)" (p. 16). Pelas contas da reportagem, 80 por parsec quadrado são 7,5 por ano-luz quadrado; os resultados 1,4 × 10⁻⁹ e 2,5 × 10⁻³ saem com 7,5; com 8 exatos dariam 1,3 × 10⁻⁹ e 2,4 × 10⁻³. Diferença de arredondamento sem efeito; usar os números do artigo.
   - R_ASTRO ∼ 0.1 aparece sem unidade na p. 4 e como "∼ 0.1 yr−1" na p. 15.
   - Profundidade de levantamento: o artigo diz que os levantamentos atuais não estão completos até r*_s = (ln 20 · cR/D)^(1/2) ≃ 3 × 10³ anos-luz (p. 17), sem derivar a fórmula, e logo depois fala em levantamento completo até "a depth of order 10⁴ ly". Pelas contas da reportagem, r*_s equivale a pôr L = R/c (50 mil anos) na equação 24 (3.160 anos-luz com D = 0,015 por ano); o 10⁴ é cL com L ≈ 7.900 anos. Leitura do leitor científico, não declarada pelo artigo: r*_s seria a profundidade mínima para um levantamento sem detecções começar a limitar L dentro do disco (L ≤ R/c), e 10⁴ anos-luz a profundidade para levar a Galáxia ao limiar de contato; os dois números medem coisas diferentes. Na matéria, se citar, atribuir ("segundo o artigo, os levantamentos atuais ainda não estão completos até cerca de 3 mil anos-luz") e não conciliar.
   - Tensão de leitura (não erro numérico): a p. 17 diz que, "in principle", a ausência de contato corresponde à Fase de Isolamento; mas a própria p. 16 mostra que uma não detecção é compatível, a 5%, com η até cerca de 3, o que inclui boa parte da Fase de Contato (1 < η < 4,33). Não escrever que o silêncio "coloca" a Via Láctea na Fase de Isolamento.
6. Inferência que o artigo não faz: como 4,33 > ln 20 ≈ 3, uma Galáxia na Fase de Rede seria, no modelo coevo, incompatível a 5% com o silêncio de um levantamento ideal e completo até cL (pelas contas da reportagem, e^(−4,33) ≈ 1,3%). O resumo do Paper III diz algo nessa linha ("Unlike the coeval model, the spacetime model can satisfy both this benchmark and a local connectivity criterion"), mas com o limite de 2,75 e no modelo de espaço-tempo. Este Paper I não tira essa conclusão; recomenda-se não usar, ou usar só como conta da reportagem, com a ressalva do levantamento ideal (que não existe).
7. Não escrever "resolve o paradoxo de Fermi", "explica o silêncio", "prova que não estamos sozinhos", "a Via Láctea está na Fase de Isolamento", "descobriu", "detectou". O artigo diz "one possible interpretation" (p. 3), "a possible interpretation ... rather than a resolution" (p. 14).
8. Os 5.500 anos não são medida nem previsão: são o tempo de vida mínimo para o contato ficar típico, no modelo, sob a hipótese otimista D ∼ 0,015 por ano (f_BIOTEC ∼ 0,15, que vem de trabalho anterior do próprio autor, Tsumura 2020, com fl = fc = 1). A comparação com Rahvar e Rouhani (L ≲ 5 × 10³ anos) é do autor ("Interestingly ... comparable"), com outra premissa (paradoxo de Fermi); atribuir.
9. Novidade real: o enquadramento (RGG e percolação contínua aplicados ao SETI), não uma lei matemática nova; o próprio autor diz que as propriedades "are not unique to SETI" (p. 13).
10. Raio de 50 mil anos-luz é aproximação do modelo ("comparable to the radius of the Milky Way"), não medida.
11. Declaração de uso de IA (p. 18): pode entrar em uma frase, com a atribuição exata (Copilot para redação, revisão do inglês, estrutura do argumento e conceitos das figuras; Claude para revisão crítica, conferências numéricas independentes e ajuda na redação das passagens revistas; tudo revisto e verificado pelo autor, que assume a responsabilidade). Sem ser o foco e sem juízo de valor.
12. Figuras: licença não exclusiva do arXiv (não é Creative Commons; direitos do autor); reprodução para fins jornalísticos com crédito — fica como pendência para o editor. Cada figura entra inteira, sem retoque (inclusive os traços soltos no alto do painel esquerdo da Figure 3 e a linha cinza vertical na borda direita da Figure 1, que estão nos arquivos originais).
13. Na Figure 1, os rótulos das linhas são ambíguos; descrever as linhas pela ordem (η = 0,1, 1 e 4,33, da esquerda para a direita).
14. Coerência com 23/12: lá o "tempo de vida" é o da atividade que gera uma tecnoassinatura; aqui, o tempo de vida comunicativo de toda a civilização.
15. Post do Astrobiology.com: "η=N(cL/R)2" e "P0≃e−η" são perdas de formatação de η = N(cL/R)² e P₀ ≃ e^(−η); as etiquetas do post trazem "astro-ph.GA", mas a categoria principal é physics.soc-ph.
16. O artigo não declara financiamento; não inventar.
