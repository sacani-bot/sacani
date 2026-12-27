# DOSSIÊ — Atmospheric Escape and Replenishment in Planetary Systems: The State of the Art in Theory and Observations

Matéria 07 da edição de 26 de dezembro de 2026.

**Fonte.** Artigo de revisão com 51 autores, liderados por Leonardo A. Dos Santos e Joshua D. Lothringer, ambos do Space Telescope Science Institute (STScI), em Baltimore (EUA).
- Identificador: arXiv:2612.34943v1 [astro-ph.EP].
- Extensão: 42 páginas, 15 figuras e 1 tabela (Tabela 1, p. 20). Não há apêndice nem material suplementar.
- Páginas: as citadas abaixo são as do PDF e coincidem com a numeração impressa; a p. 1 não traz número.

**Natureza do trabalho: REVISÃO.** O texto resume o workshop "Atmospheric Escape and Replenishment in Planetary Systems", realizado no STScI de 4 a 7 de novembro de 2025.
- Não há observação nova, experimento, dado novo nem descoberta: cada resultado citado é de outro trabalho e vai atribuído a ele.
- O que a revisão produz por conta própria são ilustrações e compilações:
  - a curva da Fig. 4, feita com o código Wind-AE;
  - os cálculos de equilíbrio de gases vulcânicos da Fig. 8, sem fonte declarada;
  - a compilação da Fig. 10;
  - a comparação de duas curvas publicadas que dá o "fator de ~11" (p. 10).
- As "respostas" das conclusões (pp. 29-31) são o consenso relatado pelos participantes, não resultados medidos.

---

## 1. Fato central em uma frase

Num artigo de revisão aceito para publicação na revista Publications of the Astronomical Society of the Pacific (segundo o registro do arXiv, onde foi posto em 21 de dezembro de 2026), 51 pesquisadores reúnem o que se discutiu no workshop do STScI de novembro de 2025 sobre a disputa entre o escape de atmosferas para o espaço e a reposição de gás pelo interior dos planetas.

O balanço, nas palavras dos autores:
- Até agora não há "a single confident detection" de atmosfera secundária num planeta rochoso de anã M, e ainda é "too early to establish a consensus" sobre se esses planetas retêm atmosferas detectáveis.
- Os indícios mais promissores vêm de mundos de lava muito quentes, que contrariam a hipótese da "costa cósmica".
- A interpretação dos sinais de escape (hidrogênio, hélio e metais) esbarra na atividade das estrelas, no ultravioleta extremo desconhecido delas e em modelos ainda incompletos ("Even the physics of the helium atom is not a solved problem").

Por que importa: saber quais planetas guardam atmosfera é, para os autores, condição para avaliar a habitabilidade e preparar a busca de bioassinaturas do Habitable Worlds Observatory (p. 31).

---

## 2. Inventário de dados (na ordem da fonte, com página)

### 2.0 Registro e estágio de publicação

- **Título** (p. 1; abs.html): "Atmospheric Escape and Replenishment in Planetary Systems: The State of the Art in Theory and Observations". Nota do título (p. 1): "∗ A workshop held at the Space Telescope Science Institute on November 4-7, 2025."
- **Identificador**: arXiv:2612.34943v1 [astro-ph.EP]. O carimbo lateral da p. 1 diz "arXiv:2612.34943v1 [astro-ph.EP] 21 Dec 2026".
- **Histórico** (abs.html): v1 enviada em Mon, 21 Dec 2026 14:51:52 UTC (2.622 KB); versão única.
- **Cabeçalho do PDF**: "Draft version December 22, 2026" e "Typeset using LATEX twocolumn style in AASTeX7.0.1". É a data de compilação, não data de publicação.
- **Comments** (abs.html): "42 pages, 15 figures, accepted on PASP, summary of the STScI AER2025 workshop".
  - Estágio: ACEITO na PASP, segundo o registro do arXiv.
  - Não há Journal-ref nem DOI de revista. A busca da coordenação no Crossref não achou registro na PASP (não confirmado).
  - Não escrever "publicado na PASP" nem dar volume ou página.
- **DOI do arXiv**: 10.48550/arXiv.2612.34943, que resolve para a página do arXiv (apuração da coordenação).
- **Licença da versão do arXiv** (abs.html): CC BY-NC-SA 4.0, http://creativecommons.org/licenses/by-nc-sa/4.0/.
  - As figuras entram inteiras e só para uso não comercial; adaptações ficam sob a mesma licença.
  - Quatro figuras (Figs. 2, 9, 11 e 12) trazem material de terceiros "reproduzido com permissão", fora da licença.
- **Autor correspondente**: Leonardo A. Dos Santos (p. 1). Há um e-mail no PDF; não reproduzir.
- **Notas de autores** (p. 2): "† E. Margaret Burbidge Postdoctoral Fellow" (Caroline Piaulet-Ghorayeb) e "‡ 51 Pegasi b Fellow" (Michael Zhang).
- **Palavras-chave** (p. 2): Aeronomy (22) — Exoplanet atmospheres (487) — Interdisciplinary astronomy (804) — Planet hosting stars (1242) — Planetary atmospheres (1244) — Exoplanet structure (495) — Exoplanet dynamics (490).
- **Afiliações**: 41, nas pp. 1-2. Dos Santos, Lothringer, Alam, Diamond-Lowe e Dyrek têm a afiliação 1 (STScI). Broome tem as afiliações 3 e 1 (UC Santa Cruz e STScI).
- **Liderança**: "LADS and JDL conceptualized and chaired the workshop, and led the writing of this manuscript" (p. 32).

### 2.1 Resumo (p. 2)

- "The competition between atmospheric mass loss through escape to space versus replenishment by outgassing determines the formation, evolution, and ultimate fate of planetary atmospheres inside and outside the Solar System."
- Novas descobertas vieram de espectroscopia espacial em ampla faixa de comprimentos de onda, de espectroscopia de alta resolução do solo (óptico e infravermelho próximo) e da exploração in situ do Sistema Solar. Fornecer modelos para interpretá-las "remains an important challenge".
- O objetivo do workshop foi reunir especialistas em teoria, observação e instrumentação para responder perguntas-chave. "We identified which of these questions can already be answered, those that still need work and which ones will be the drivers for future research."
- "In this manuscript, we provide a summary of the workshop and discuss strategies for advancing the field in light of new techniques, discoveries and new instruments."

### 2.2 Introdução (pp. 2-4)

**Histórico (p. 2):**
- A pergunta sobre a retenção de atmosferas tem "two centuries" de investigação (Waterston 1843; Waterston & Rayleigh 1892).
- Os primeiros estudos dos rochosos do Sistema Solar foram de Öpik 1963, Chamberlain 1963 e Hunten et al. 1987.
- Definição dos autores: "Atmospheric escape is the loss of a planet's atmosphere to space occurring when atmospheric particles gain enough energy to overcome the planet's gravitational attraction". Pode ocorrer em regime quase hidrostático (Jeans 1925) ou hidrodinâmico (Watson et al. 1981).
- Spitzer (1949) discutiu as primeiras evidências de átomos quentes na alta atmosfera da Terra.
- Hunten & Strobel (1974) mostraram que o escape preferencial de hidrogênio pode oxidar a atmosfera da Terra.
- Marte e Vênus são "excellent testbeds" para os modelos.

**Exoplanetas (p. 2):**
- Após a descoberta do primeiro exoplaneta (Mayor & Queloz 1995), uma questão aberta era se um planeta do tamanho de Júpiter manteria o envelope tão perto da estrela (Guillot et al. 1996).
- Com o Hubble, Vidal-Madjar et al. (2003) detectaram "a large neutral hydrogen (H i) cloud around the hot Jupiter HD 209458b". A morfologia da nuvem implicava perda de atmosfera "at a rate several orders of magnitude higher than that on Earth".

**Traçadores e demografia (p. 3):**
- O hélio metaestável abriu a observação a partir do solo (Oklopčić & Hirata 2018; Allart et al. 2018; Nortmann et al. 2018).
- H-alfa (Balmer-α) e Paschen-β são vistos mais em gigantes ultraquentes.
- Deserto de netunos quentes: "P ≲ 3–5 days, Mp ∼ 0.03–0.3 MJup, Rp ∼ 0.18–0.54 RJup". Pelas contas da reportagem, isso dá cerca de 10 a 95 massas terrestres e cerca de 2 a 6 raios terrestres.
- Vale de raios: "an observed dearth of planets around 1.8 R⊕".
- Cautela dos autores: "it seems that atmospheric escape could be one of the underlying causes for their existence". O escape é causa possível, não comprovada.

**Rochosos de anãs M (p. 3):**
- Esses planetas passaram a ser escrutinados depois do TESS e do JWST: as anãs M são as estrelas mais comuns da vizinhança, e o tamanho pequeno favorece a espectroscopia de transmissão.
- Tentativas de detectar atmosfera deram "sometimes hints for the presence of an atmosphere, but most have yielded inconclusive results".
- Anãs M "are proportionally much more active than earlier-type stars and remain as such for longer".

**Reposição (p. 3):**
- Vulcanismo pode repor uma atmosfera secundária. As condições são "two-fold": voláteis no interior e calor para fusão ou metamorfismo (Jackson et al. 2008).
- Simulações preveem desgaseificação suficiente em alguns rochosos, "but it is yet unclear if the gas can be retained".
- "JWST may give us the first hints on an answer."

**As seis perguntas do workshop (pp. 3-4):**
1. "What observational strategies maximize information content about the physics of atmospheric escape?"
2. "What observational strategies maximize information content about the presence or properties of secondary atmospheres?"
3. "What are the conditions necessary for outgassing a secondary atmosphere?"
4. "Can rocky planets around M dwarfs retain detectable secondary atmospheres?"
5. "What is the role of atmospheric chemical makeup in regulating hydrodynamic escape?"
6. "How can we accurately describe the physics that shape upper atmospheres?"

O texto se organiza assim: §2 física do escape; §3 física da desgaseificação e do vulcanismo; §4 observações de escape; §5 observações de atmosferas secundárias; §6 conclusões (p. 4).

### 2.3 Física do escape: aeronomia e regimes (pp. 4-6)

**Definições (p. 4):**
- Aeronomia: "traditionally the study of the upper atmospheres of planets" (Banks & Kockarts 1973).
- Alta atmosfera: a região entre a troposfera convectiva e a exobase.

**Regimes de escape (p. 4):**
- A exobase marca aproximadamente a transição de comportamento dominado por colisões para não colisional.
- Jeans: partículas da cauda de alta velocidade de uma distribuição maxwelliana local, perto da exobase.
- Escape não térmico, com exemplos: partículas neutras energéticas produzidas por reações fotoquímicas; sputtering por íons energéticos que precipitam; aceleração de íons por captura pelo vento estelar (pickup).
- Com aquecimento suficiente, surge um escoamento global. Se colisional, gradientes de pressão o aceleram, e ele pode ficar subsônico ou virar transônico, se o ponto sônico estiver no domínio colisional (Parker 1958).
- "For a transonic wind, the mass-loss rate is determined by the hydrodynamic flow rather than by Jeans effusion at a hydrostatic exobase."

**Júpiteres quentes e subnetunos (p. 4):**
- Nos Júpiteres quentes, estudos numéricos mostram que a fotoionização dissocia o H2 e cria uma região atômica e ionizada "with temperatures reaching ∼ 10,000 K, driving an outflow ∼ 10s km s−1" (Yelle 2004; García Muñoz 2007; Murray-Clay et al. 2009). A Fig. 2 mostra uma simulação de Yelle (2004).
- Subnetunos: atmosferas mais ricas em elementos pesados e potencial gravitacional mais raso. O gás não esquenta tanto, e "molecules may not dissociate in these planets" (Fig. 3; Taylor et al. 2026).
- Atmosferas secundárias de alto peso molecular são "very compact" e podem passar ao escape balístico pela exobase.

**Composições pesadas e resfriamento (p. 5):**
- Atmosferas pesadas, do tipo terrestre e de vapor d'água, podem ter escape transônico "under sufficiently strong XUV heating".
- Resfriamento radiativo "can substantially suppress thermal mass loss". Nakayama et al. (2022): numa atmosfera N2-O2, o resfriamento por linhas atômicas mantém a termosfera quase hidrostática. Ressalva dos autores: aquele modelo usa uma condição de contorno de Jeans neutra em condições em que a atmosfera fica totalmente ionizada.
- Chatterjee & Pierrehumbert (2026) "suggest" que o campo elétrico ambipolar promove o escape, que pode ser hidrodinâmico abaixo do maior fluxo XUV considerado, "∼ 1000× present Earth levels".
- Envelopes ricos em H2O: o resfriamento molecular reduz muito a perda sem necessariamente levar ao regime de Jeans (Yoshida & Gaidos 2025).
- As exobases de neutros e de íons podem não coincidir; a separação "is system-dependent rather than universal".

**Campos magnéticos (pp. 5-6):**
- Medeiam processos não térmicos, "although it is not clear whether a magnetic field actually lowers or increases escape rates" (Gronoff et al. 2020).
- Podem confinar parte do escoamento em linhas fechadas e reduzir a perda global (Owen & Adams 2014), além de mudar geometria e assinaturas observáveis (Schreyer et al. 2024).

### 2.4 Papel da composição (pp. 6-9)

**Perda limitada por energia (Eq. 1, p. 6):**
- Ṁ = ηπRp³F_XUV / (GMpK), em que η é a eficiência de aquecimento e K corrige efeitos do lóbulo de Roche (Erkaev et al. 2007).
- Faixas: EUV, "100 – 911 Å"; raios X, "< 100 Å"; XUV, as duas juntas.
- Para a reportagem: explicar em palavras, sem fórmula.

**Altura de escala (Eq. 2, p. 6):**
- h = k_B T / (μ̄ m_p g).
- Maior peso molecular dá altura de escala menor; a atmosfera fica "comprimida", a absorção acontece mais fundo no poço gravitacional e "the mass loss rate decreases".

**Supressão da perda (pp. 6-7):**
- Mesmo numa atmosfera só de H e He, a fração de hélio importa: composições pobres em hélio têm temperaturas mais altas e perda maior (Dos Santos et al. 2022; McCreery et al. 2025) (p. 6).
- Grandes seções de choque de fotoionização por raios X de C, N, O, Ne e Mg. Metais absorvem bem e também irradiam bem (p. 6).
- O resfriamento por linhas atômicas importa menos em escoamentos frios (< 3.000 K), dominados por moléculas com transições no infravermelho (Nakayama et al. 2022).
- Yelle (2004) e Koskinen et al. (2007) destacaram o resfriamento por H3+ nos Júpiteres quentes.
- Yoshida & Gaidos (2025): mudanças de uma ordem de grandeza na abundância de H2O no nível de 0,1 mbar, ou de OH em pressões mais altas, "produces a factor of 10 difference in escape rates". Em escalas de bilhões de anos, isso decide se um subnetuno perde o envelope e vira superterra (pp. 6-7).
- Mudanças grandes de H2O na alta atmosfera podem ocorrer "at about one terrestrial irradiance level due to saturation/condensation", com implicações para subnetunos na zona habitável de anãs M (p. 7).
- Modelos precisarão incluir CO, CH4 e CO2 como resfriadores. Em irradiação extrema, o resfriamento por linhas atômicas (por exemplo, do oxigênio) pode regular o escape de rochosos (p. 7).

**Perda movida pelo calor do núcleo (p. 7):**
- Quando os raios de absorção do UV ficam fora da esfera de Hill, a perda passa ao regime "core-powered" (Ginzburg et al. 2018), com trabalho feito pela radiação de corpo negro da estrela.
- Nesse caso surgem ventos de Parker modificados (Schulik et al. 2025).

**Metalicidade e velocidade de escape (p. 7; ver inconsistência na seção 9):**
- Texto: "The reduction in mass loss rate with increased metallicity seems to be steeper for planets with lower escape velocities than for planets with high escape velocities (Figure 4, M. I. Broome et al. 2025)."
- Causas prováveis apontadas: resfriamento por linhas de metais (Lyman-α, O i/O ii, C ii) e aumento de μ, "with the increasing µ appearing to be the dominant source".

**Fig. 4 (p. 7):** planetas a 0,05 ua de uma estrela parecida com o Sol, com XUV de "1095 ergs s−1 cm−2".
- Feita com o Wind-AE, que supõe todas as espécies arrastadas e "likely returns lower mass loss rates than a fractionating atmosphere will".
- Legenda interna, por velocidade de escape: 15 km/s (superterra), 18 km/s (superterra), 23 km/s (supernetuno), 35 km/s (subnetuno), 42 km/s (Júpiter quente) e 45 km/s (Netuno). Leitura de gráfico.

**Fórmulas e regimes (p. 7):**
- Não existe equação única, tão simples quanto a Eq. 1, que inclua todos os efeitos.
- Tang et al. (2025) levaram aos exoplanetas um regime de baixa gravidade (Sekiya et al. 1980), com solução explícita de Ṁ(μ) para planetas muito inflados.
- Owen & Schlichting (2024) e Misener et al. (2026) acham, em regimes parecidos, perda movida pelo calor do núcleo.

**Hélio metaestável e metalicidade (pp. 7-8):**
- O sinal cai com a metalicidade (Zhang et al. 2022b; Linssen et al. 2024; Zhang et al. 2025; Saidel et al. 2025a).
- É "extremely sensitive to changes in atmospheric metallicity between 10-200× solar".
- Nos casos mais severos, largura equivalente e absorção caem "by an order of magnitude" (p. 8).
- Cuidado dos autores: a queda pode vir de XUV estelar menor que o esperado ou de fracionamento (p. 8).

**Fracionamento (p. 8; Fig. 5; Eq. 3):**
- Definição: escape diferencial de espécies de massas diferentes, pelo desacoplamento parcial entre leves e pesadas.
- Controle principal: a taxa de perda da espécie leve. Controle secundário: o grau de ionização.
- Em Júpiteres quentes, a gravidade alta pode causar fracionamento forte, "stronger than the scaling laws forcing the outflow".
- Em subnetunos ricos em água, o escape preferencial de H pode enriquecer a atmosfera em O.
- Eq. 3: fator de fracionamento χ (Zahnle & Kasting 1986).
- Massa de cruzamento (Hunten et al. 1987): a maior massa que o escoamento leve consegue arrastar. É útil em modelos evolutivos, mas pode divergir de soluções autoconsistentes.

**Modelos multiespécie (p. 9):**
- Para subnetunos ricos em água, a estrutura térmica pode determinar o escape de O (Chen et al., em preparação, trabalho não publicado).
- "Analytical approximations may therefore overestimate the degree of fractionation and underestimate the O massloss rate."

### 2.5 Papel da atividade estelar (pp. 9-11)

**Atividade e estabilidade das atmosferas (p. 9):**
- O EUV do Sol "varies by up to two orders of magnitude, depending on the wavelength range and timescales" (Woods et al. 2012).
- Fluxos EUV de "5 – 10 times the present Earth-Sun level" são "predicted to drive rapid mass loss from terrestrial atmospheres" (Tian et al. 2008; Tu et al. 2015).
- Nakayama et al. (2022) mostraram que o resfriamento por linhas atômicas pode contrabalançar esse aquecimento.
- Chatterjee & Pierrehumbert (2026): esse efeito é "least effective for sub-Earths and most effective for super-Earths".
- Alto EUV e impactos frequentes podem ter removido a maior parte dos voláteis das atmosferas primárias terrestres nos primeiros "few hundred Myr" (Airapetian et al. 2020).
- "the long-term retention of atmospheres on M dwarf planets is currently in question".

**§2.3.1, EUV de análogos solares contra anãs M (pp. 9-10):**
- Temperaturas de formação das linhas EUV: "roughly 10^4 - 10^7 K". XUV: "(X-ray + EUV; 1 – 911 Å)" (p. 9).
- O HWO (Arney et al. 2026) torna importante a história EUV das estrelas F, G e K. Pergunta dos autores: "Are rocky planets orbiting K and late G-type stars able to support long-lived atmospheres or do they follow the apparent fate of most M dwarf planets?" (p. 9).
- A integral no tempo do EUV "defines the y-axis of the Cosmic Shoreline formulation" (p. 9).

**Ajuste da atividade com a idade (Eq. 4, p. 10; France et al. 2025):**
- Rsat = 9.7 (± 1.6) × 10−5.
- tbreak = 73 ± 16 Myr.
- α = −1.12 ± 0.06.

**Comparação com as anãs M do início da sequência (p. 10; Pineda et al. 2021):** "early M", de tipo espectral inicial, não "jovens".
- Ponto de quebra "∼ 1 Gyr vs 75 Myr" (o 75 é arredondamento do 73 ± 16).
- Saturação "approximately 0.5 dex higher": pelas contas da reportagem, cerca de 3,2 vezes.
- "We find that early M dwarfs deposit a factor of ∼11 times more EUV energy relative to bolometric at a given orbital distance over the full 10 Myr – 10 Gyr range." É comparação de curvas publicadas; a legenda da Fig. 6 diz "∼10".

**§2.3.2, atividade estelar e observações (p. 10):**
- Traçadores: Lyman-α (H i), He 10830 Å (He i) e linhas de metais.
- Llama & Shkolnik (2015) mostraram com dados solares que a variabilidade de Lyman-α não explica os trânsitos estendidos de HD 189733 b e GJ 436 b. A linha pode variar em escalas relevantes para exosferas mais compactas (Rockcliffe et al. 2025).
- A linha estelar He 10830 Å traça atividade, sobretudo em estrelas jovens (Krolikowski et al. 2024).
- A atividade pode variar o fluxo da linha durante o trânsito ou ionizar o material em trânsito, levando a não detecções.
- "Stellar activity and variability remains a thorn in the side of interpreting these observations, potentially explaining non-detections and episodic detections."
- Consenso relatado: "good stellar out-of-transit baselines and XUV characterization are needed". As linhas de base devem ser tomadas o mais perto possível do trânsito, pelo maior tempo possível. Observações simultâneas de linhas estelares de atividade "provide the most accurate results".

**§2.3.3, interações estrela-planeta (pp. 10-11):**
- Canais: acoplamento magnético, marés, ventos estelares e efeitos radiativos (Vidotto 2025).
- Regime sub-alfvénico ou super-alfvénico, conforme o equilíbrio entre tensões magnéticas e pressão dinâmica.
- Simulações de radiação-MHD (Presa et al. 2024) dão topologias que vão de caudas tipo cometa e fluxos polares a compressão da magnetosfera e choques em arco (Fig. 7).
- Estrelas F tardias a K: ventos mais lentos e densos. Assimetrias de trânsito no UV ficam associadas a material a jusante do planeta (exemplos: WASP-12b, HD 189733b, WASP-121b).
- Pressão de radiação: explica as altas velocidades de H em HD 209458 b (Bourrier & Lecavelier des Etangs 2013). Para HD 189733 b é preciso também a troca de carga com prótons do vento estelar. Em GJ 436 b, a pressão de radiação mais fraca permite uma exosfera estendida por "radiative braking" (Bourrier et al. 2015).

### 2.6 Física da reposição: desgaseificação e vulcanismo (pp. 11-14)

**Atmosferas primárias e secundárias (p. 11):**
- Gigantes gasosos retêm a atmosfera "primária" de gás nebular.
- Rochosos, depois de perder a nebular, podem ganhar atmosferas "secundárias" por entrega em impactos, desvolatilização, desgaseificação no oceano de magma e vulcanismo posterior.
- Desgaseificação e vulcanismo são "the fundamental source term" contra escape e sequestro mineral por intemperismo.

**Ordem de grandeza na Terra (pp. 11-12):**
- "Outgassing fluxes can easily rival or exceed escape rates" (p. 11).
- Vulcões da Terra liberam "100 Tmol H2O yr−1 and 10 Tmol CO2 yr−1" (Catling & Kasting 2017, livro) (p. 11).
- Isso "implies 7 Earth oceans and 400 bar CO2 degassed over Earth history, assuming constant degassing rates" (pp. 11-12).
- Só a água equivale a "5.7 × 10^7 g/s", "more than making up Earth's atmospheric escape rate of about 3 × 10^3 g/s of hydrogen" (p. 12).
- Pelas contas da reportagem, a razão é de cerca de 19 mil vezes. A conta dos 7 oceanos: ver a seção 9.

**§3.1, desgaseificação (p. 12):**
- Também metamórfica e por liberação de clatratos; o texto foca em cristalização do oceano de magma e vulcanismo magmático.
- A desgaseificação é mais eficiente na fase de oceano de magma. Ao recristalizar, os silicatos excluem os voláteis.
- Fontes de calor: na Terra, energia primordial e radiogênica; Io, "the most volcanically active place in the solar system", é aquecido por marés com Júpiter.

**O que controla os gases vulcânicos (p. 12):**
- Composição do manto (voláteis S, H, C, N).
- Fugacidade de oxigênio do magma, "the primary factor that determines chemical speciation in the gas".
- Elementos refratários (ferro).
- Taxa de produção de magma.
- Pressão na superfície. Pressões extremas, como as de hidrosferas espessas, podem suprimir a fusão.
- Massa e raio dão pistas do interior, mas com degenerescências (Dorn et al. 2015).

**§3.1.1, balanço da atmosfera (pp. 12-13):**
- Eq. 5: dM_atm/dt ≈ F_outgas − F_escape (p. 12).
- Regime dominado pelo escape (F_escape ≫ F_outgas): sem atmosfera duradoura, "expected to be common for highly irradiated planets, particularly those orbiting active M dwarfs" (p. 13).
- Com F_outgas ≳ F_escape, pode haver estado estacionário (p. 13).
- Com o envelhecimento da estrela, o escape pode passar de fotoevaporação a erosão pelo vento estelar, "potentially enabling atmospheric revival, particularly for super-Earths around inactive M dwarfs" (Taylor, J. et al. 2025a) (p. 13).
- Há outros termos: intemperismo, oxidação da crosta, deposição mineral, reações aquosas (p. 13).

**§3.1.2, áreas de estudo (p. 13):**
- "(1) the volcanic outgassing rate on a planet cannot be directly measured at present and (2) the underlying parameters that determine volcanic outgassing are difficult to constrain".
- A desgaseificação é tratada em modelos como condição de contorno inferior.
- Fig. 8: com magma mais oxidado, a mistura passa de rica em H2 a rica em H2O, e CO2 e SO2 crescem. O peso molecular médio "rises from about 6 amu under strongly reducing conditions to several tens of amu under oxidizing conditions".
- Maior μ reduz a altura de escala e a velocidade do som (u_s ∝ μ^−1/2). Num vento de Parker isotérmico, o ponto sônico se afasta, podendo sair da região colisional, onde "a transonic hydrodynamic outflow cannot be sustained" (Gkouvelis et al. 2025).

**Rochosos de anãs M (pp. 13-14):**
- Modelos evolutivos mostram retenção possível "under the right initial conditions".
- Thomas et al. (2025): a desgaseificação atual pode sustentar atmosferas, "but it requires that the planets have relatively dry mantles with very high magma production rates despite their old age" (p. 14).
- Planetas mais massivos ou menos irradiados podem reter atmosferas de desgaseificação de longo prazo (p. 14).
- Rochosos muito irradiados são favoráveis à observação, porque temperaturas altas aumentam a altura de escala e o contraste térmico (Wordsworth & Kreidberg 2022) (p. 14).

### 2.7 A costa cósmica (pp. 14-17)

**Origem e formulação (pp. 14-15):**
- Proposta por K. Zahnle (1998) como fronteira entre os planetas do Sistema Solar com e sem atmosfera.
- No Sistema Solar, os dois grupos se separam numa "linha" em que a insolação I é proporcional a v_esc^4 (Zahnle & Catling 2013) (p. 14).
- "This formulation suggests that atmospheric retention is governed by a competition between gravitational binding and external forcing from stellar irradiation." (p. 14)
- Zahnle & Catling (2017) extrapolaram a lei com exoplanetas e testaram outras escalas, entre elas a irradiação XUV acumulada (p. 15).
- A costa cósmica de XUV virou guia de escolha de alvos para o JWST, porque os rochosos acessíveis são próximos de estrelas pequenas (p. 15).

**§3.2.1, incertezas (p. 15):**
- Do lado estelar: rotação inicial e evolução da estrela; extrapolação do EUV a partir de indicadores; variação do tempo de saturação com a massa estelar; fulgurações e ejeções de massa coronal.
- Pass et al. (2025): para anãs M médias e tardias, a relação clássica subestima a dose histórica de XUV "by a factor of 2–3", quando se consideram tempo de atividade, pré-sequência principal e fulgurações.
- do Amaral et al. (2025): para envelopes primordiais, fulgurações pesam mais para planetas na zona habitável do que para os mais próximos.
- Ji et al. (2025): com taxas de escape de CO2 de Tian (2009), o resfriamento em superterras mais massivas reduz a eficiência do escape.
- Com N2, o resfriamento por linhas atômicas cria um "termostato" (Nakayama et al. 2022; Chatterjee & Pierrehumbert 2026). Com as taxas desses últimos, "the 50% atmospheric survival shoreline can be pushed all the way to the tidal deformation limit".
- Ressalva dos autores: "These differences, however, reflect model assumptions rather than true compositional dependence, and so the different shorelines for CO2- and N2-dominated atmospheres in X. Ji et al. (2025) are model-dependent, not composition-dependent."
- Modelos apresentados no workshop: Brain et al. (2026), atmosferas de CO2 tipo Marte; Frelikh & Murray-Clay (2025) e Taylor et al. (2025), vapor d'água; Broome et al. (2025) planejam grades de opacidade de metais.

**§3.2.2, contexto observacional (pp. 15-17):**
- Os estudos estatísticos são limitados pela falta de confirmações de atmosfera em rochosos (p. 15).
- Combinar transmissão e eclipse do JWST (GO 7073 e Rocky Worlds DDT) permite caracterizar a costa por limites de pressão, "rather than binary atmosphere detection or rejection" (K. Stevenson & K. Bennett, "this workshop": apresentação no evento, não artigo) (p. 15).
- "In particular, 5 out of 9 tentative atmosphere detections are lava worlds orbiting solar-like stars" (Zieba et al. 2022; Hu et al. 2024; Monaghan et al. 2025; Teske et al. 2025; Coy et al. 2026) (pp. 15-16).
- Os temperados de baixo XUV não mostram atmosfera espessa (p. 16): TRAPPIST-1 b, c, d e e; GJ 357 b; LTT 1445 A b; GJ 3929 b.

**Os outros quatro casos tentativos (pp. 16-17):**
- 6º, LHS 1478 b: "a controversial detection, as the two observations from the program do not yield consistent results" (August et al. 2025) (p. 16).
- 7º, LHS 1140 b: "the detection of escaping He from the habitable-zone planet LHS 1140 b (C. Cherubim et al. 2026)" (p. 16).
  - Na referência, é artigo da Science 393, 998.
  - "The signal was absent in a second ground-based epoch, which may reflect variable stellar XUV flux" (o link leva a Cherubim, Cunningham & Dittmann 2026, arXiv:2609.31859).
  - "JWST NIRISS/SOSS transits show no helium absorption" (Bennett et al. 2026; Radica 2026; Gressier et al. 2026; os três são preprints do arXiv na lista de referências) (pp. 16-17).
  - Nota 42 (p. 17): "These studies are recent developments and were not discussed during the workshop."
- 8º e 9º, L 98-59 b e L 98-59 d, de anã M: espectros do JWST "suggest the presence of secondary atmospheres" (p. 17).

**Perguntas abertas (p. 17):**
- Existe temperatura ou insolação crítica acima da qual a atmosfera volta a ser permitida?
- Mundos de lava operam com outros mecanismos?
- O inventário de voláteis depende da massa da estrela?
- Qual o papel da desgaseificação na posição da costa?

**Respostas parciais e balanço (p. 17):**
- Teske et al. (2025) "suggest" temperatura crítica de irradiação diurna de "∼2000–2500 K, but the observational sample is still too small to be definitive".
- Mundos de lava podem ter atmosfera por troca com um oceano de magma permanente.
- "these preliminary discoveries imply that there may be additional physical mechanisms governing the cosmic shoreline".
- Limitações do modelo original, segundo os autores: "(1) uncertainty in the history and evolution of the stellar XUV environment for stars of different spectral types, (2) uncertainty in where and when different atmospheric heating and cooling mechanisms dominate, and (3) uncertainty in how these mechanisms are affected by planet mass, volatile inventory, and temperature".
- "We have seen these limitations manifest in the detection of substantial atmospheres where the cosmic shoreline predicted there should be none."

### 2.8 Observações de escape no Sistema Solar (pp. 17-19)

**Visão geral (p. 17):** nos rochosos internos domina o escape de Jeans e o não térmico, porque já perderam as atmosferas primárias e a irradiação é branda; os gigantes têm escape qualitativamente diferente.

**Marte (pp. 17-18):**
- A MAVEN foi "the workhorse instrument". "MAVEN had nine instruments" que medem in situ a alta atmosfera e o vento solar (o texto usa o passado; ver seção 9) (p. 17).
- Marte poderia ter tido água líquida com "one more bar of CO2" (Pollack et al. 1987) (p. 17).
- Hoje: "6 mbar atmosphere" (p. 18).
- A razão 38Ar/36Ar medida pela MAVEN indica que "∼66% of the Ar atoms were lost to space through pickup ion sputtering" (Jakosky et al. 2017) (p. 18).
- Perda total atual: "(2–3)×10^3 g s−1" (Jakosky et al. 2018), inferida dos átomos de H i da exosfera (p. 18).
- O escape de H não acompanha o EUV solar, "as it is diffusion limited instead of energy limited". Há evidência de reforço por convecção profunda em tempestades de poeira (Heavens et al. 2018) (p. 18).
- Outras missões citadas: Mars Express (ESA), Tianwen-1 (China), Hubble, sondas Mariner (p. 18).

**Vênus (p. 18):**
- Indícios de fracionamento forte pela razão D/H (Donahue et al. 1982), com interpretação complicada pela desgaseificação.
- Não se sabe se teve água líquida; modelos recentes sugerem que talvez nunca tenha podido mantê-la (Turbet et al. 2021).
- O escape não térmico domina; a espécie observável principal é O+.
- A Venus Express deu escape de O+ de "(3 − 6) × 10^24 s−1, or 26.6 g/s" (Futaana et al. 2017). Ver inconsistência na seção 9.
- Persson et al. (2020) estimam perda total de "0.02–0.6 m of a global equivalent layer of water", com atmosfera "more water poor than previously assumed".

**Terra (p. 18):**
- Escape de hidrogênio de "about 3 kg/s" (Catling & Zahnle 2009), "surprisingly comparable to the present day Martian escape rate", mas uma fração muito menor da atmosfera.
- Outros processos: troca de carga de íons presos magneticamente e fluxos de íons.
- Exosfera "extends to more than 38 R⊕" (Kameda et al. 2017), pela sonda PROCYON, que observou a geocorona "from a distance of 0.1 au".
- Joshi et al. (2019): o fluxo de H é quase constante ao longo de meio ciclo solar, o que indica escape limitado por difusão vertical.

**Gigantes (p. 19):**
- Gravidade entre "Uranus' 8.87 ms−2 (log gcgs ≈ 2.9) and Jupiter's 24.8 ms−2 (log gcgs ≈ 3.4)".
- Parâmetro de Jeans λex "about 100 − 300" em Júpiter e Saturno; "about 34 and 48" em Urano e Netuno.
- Não estão em regime hidrodinâmico, mas permitem medir in situ mecanismos difíceis.
- Júpiter e Saturno: o H3+ resfria a termosfera; "very few measurements of active escape".
- Saturno: "may be unique in the Solar System in that its total mass is actually thought to be increasing over time rather than decreasing, thanks to in-fall from ring material". Acreção de "10^7 g s−1" sugerida por medidas do Grand Finale da Cassini (Serigano et al. 2022). A interação com Titã pode aumentar a perda de Titã.
- Urano e Netuno: a Voyager 2 é a única exploração in situ. Um plasmoide na magnetosfera de Urano pode responder por "7 ± 4 g s−1", "15-55% of the planet's entire massloss" (DiBraccio & Gershman 2019). Essas taxas podem ser sensíveis à configuração variável da magnetosfera.
- Em Netuno, H e N na magnetosfera vêm provavelmente de Tritão; "It is possible that, like Saturn, Neptune is overall gaining mass".

### 2.9 Exoplanetas evaporando (pp. 19-24)

**Hidrogênio (pp. 19-20):**
- Primeira detecção em Lyman-α: HD 209458 b (Vidal-Madjar et al. 2003). "only a few additional detections have been achieved with this atmospheric tracer in the following 23 years" (Dos Santos 2023) (p. 19).
- Vantagem: trânsitos profundos, "e.g. 47% in the case of GJ 436b" (p. 19).
- Dificuldades (p. 19):
  - "only the HST is capable of observing it";
  - a linha é "severely attenuated by the interstellar medium", e só as asas são visíveis, que correspondem a velocidades de "tens to hundreds of km s−1";
  - as asas sondam mecanismos de aceleração e confinamento, e Lyman-α "may struggle to place strong constraints on planetary mass-loss rates".
- Programa STELα do Hubble (GO 17804, 17997 e 18226; PIs Loyd & Vissapragada): vai medir Lyman-α em "nearly 50 nearby systems" (p. 20).
- H-alfa "detected in over a dozen systems", sobretudo em planetas de estrelas quentes; Balmer e Paschen em Júpiteres ultraquentes como KELT-9b (p. 20).

**Hélio (pp. 20-22):**
- O tripleto em 1,083 µm foi sugerido por Seager & Sasselov (2000) e procurado sem sucesso em HD 209458b por Moutou et al. (2003). Vieram depois a teoria de Oklopčić & Hirata (2018), a primeira detecção por Spake et al. (2018) e a caracterização do perfil (Allart et al. 2018; Nortmann et al. 2018). Hoje é "the most prolific outflow tracer" (p. 20).
- Catálogo de Orell-Miquel et al. (2024): "17 detections and 52 upper limits" (p. 20).
- Instrumentos (p. 20): espectrógrafos de alta resolução no solo (Tabela 1: CARMENES no 3,5 m CAHA; NIRSPEC no Keck; GIANO-B no TNG; SPIRou no CFHT; HPF no HET; X-SHOOTER e CRIRES+ no VLT; NIRPS no 3,6 m do ESO; WINERED no Magellan); NIRISS no JWST e WFC3 no Hubble; e fotometria de banda ultraestreita (WIRC no telescópio Hale).
- Exemplos de planetas (p. 20): WASP-121b (ultraquente), HD 189733b (quente), HAT-P-11b (netuno morno), TOI 1430b (subnetuno).
- Zhang et al. (2023b): subnetunos "must have at least some primordial atmosphere", podem perder o envelope em alguns bilhões de anos, e a largura dos sinais é compatível com fotoevaporação, não com perda movida pelo núcleo (p. 20).
- Sinais fracos na borda superior do deserto de Netuno sugerem fotoevaporação ineficiente em gigantes (p. 20).
- Desafios:
  - "increasing evidence that the helium signal is variable", possivelmente pela variação do EUV estelar (p. 20);
  - fluxo e largura equivalente provavelmente suprimidos "at high (≳ 100× Solar) metallicities" (p. 21);
  - processos negligenciados: separação difusiva, peso molecular, resfriamento molecular, campos magnéticos, efeitos 3D, caudas longas além da cobertura de fase (p. 21);
  - "Even the physics of the helium atom is not a solved problem" (p. 21).
- Próximos passos (p. 22): espectrógrafo VIPER (maior resolução) e instrumento dedicado NIGHT.
- "self-consistent radiation-hydrodynamic models are generally unable to predict (as opposed to retrodict) the observed helium signals". Mas a correlação entre a taxa limitada por energia e a largura equivalente do hélio "suggests we are understanding at least some of the relevant physics" (p. 22).
- Gkouvelis (2026a): em regime de saturação, a inversão entre absorção e taxa de perda "becomes intrinsically non-unique" (p. 22).
- "the lack of helium detection through its metastable triplet does not necessarily indicate a lack of helium or of its escape" (p. 22).

**Metais (pp. 22-23):**
- Observados desde o início dos anos 2000 (Vidal-Madjar et al. 2004), em linhas de ressonância no UV de C, N, O, Si, Mg e Fe (p. 22).
- Planetas com absorção (p. 22): HD 209458b, WASP-12b, WASP-121b e KELT-9b; os subnetunos π Men c (García Muñoz et al. 2021) e HAT-P-11b (Ben-Jaffel et al. 2022).
- Vantagens (p. 22): sensíveis à ionização, à aceleração radiativa e à química; "little to no absorption by the ISM", permitindo estudar o centro da linha.
- Mg I e Mg II em HD 209458b restringem a ionização e a altitude (p. 22).
- Linhas propostas e pouco estabelecidas (p. 22): C III λ977 Å, Si II λ1264 Å e Si III λ1206 Å.
- Lothringer et al. (2020): espécies refratárias (Fe I/II, Ti I, Ni I, Ca I/II, SiO, Cr I, Mn I) dominam o UV próximo. WASP-178b é compatível com refratários gasosos (Lothringer et al. 2022) (p. 22). HST + JWST no mesmo planeta (Lothringer et al. 2025) (p. 23).
- "HST/STIS and HST/COS remain the only practical facilities for most of this work" (p. 23).
- Campanha PanCET de GJ 436b: sinal estável em Lyman-α, "but no convincing evidence for associated metal-ion absorption" (Dos Santos et al. 2019) (p. 23).

**Estrelas do tipo A (pp. 23-24):**
- Ventos rápidos e mais radiais podem comprimir o lado diurno do planeta (Duann et al. 2025).
- "the presence of a shock or compression alone does not guarantee detectability".
- O sinal de entrada antecipada no UV próximo em WASP-189b surge "episodically" (Fig. 14).

**Contaminação da fotosfera estelar (pp. 23-24):**
- Parte do gás que escapa pode cair na estrela e alterar a composição superficial.
- Eq. 6: f_ph ≈ (Ṁ/M_mix)(h²/D_mix) (p. 23).
- Em estrelas A-F, de zona convectiva rasa, massas modestas mudam a abundância. Escape "at rates typical of UHJs may generate detectable stellar abundance signatures over Myr timescales" (p. 23).
- Eq. 7: razão β entre pressão de radiação e gravidade estelar (p. 23); se β > 1, "radiative escape occurs" (p. 24).
- O material acretado deve ser fracionado. As anomalias de abundância "do not require favorable transit geometries" (p. 24).
- Toros circunstelares: Schreyer & Murray-Clay (2026) sugerem identificar excesso em Ca II H&K e He 2³S comparando com estrelas de campo; WASP-12 (Fossati et al. 2013) (p. 24).

### 2.10 Atmosferas em exoplanetas pequenos (pp. 24-29)

**Técnicas (pp. 24-25):** transmissão, emissão e eclipse ou curva de fase. Os sinais de mundos sub-jovianos são "comparable to the noise level of state-of-the-art instruments".

**Anãs M (p. 25):**
- O JWST "has been revolutionary", mas, apesar de esforço nos melhores alvos (TRAPPIST-1 b, c, d e e; GJ 357 b; LTT 1445 A b), "to date there has not been a single confident detection of a secondary atmosphere around an M dwarf rocky planet, with most results pointing towards bare-rock planets or tenuous atmospheres below our detection limits".
- Evidência tentativa em L 98-59 b (Bello-Arufe et al. 2025), L 98-59 d (Banerjee et al. 2024; Gressier et al. 2024), LHS 1478 b (August et al. 2025) e LHS 1140 b (Damiano et al. 2024; Cadieux et al. 2024), "but these have yet to be verified".
- Nota 43: evidência tentativa também em 55 Cnc e, K2-141b e TOI-561 b, "which orbit more solar-type stars".

**Transmissão (p. 25):**
- Sinal de atmosferas secundárias rochosas: "only 5-10 ppm". Não estaria abaixo do piso de ruído do JWST, mas exigiria "on the order of tens of transits".
- A contaminação por regiões ativas da estrela cria feições "comparable to or much larger than expected planetary features".
- Estratégias: ampla cobertura espectral; empilhar trânsitos ("unclear how robust"); usar um planeta presumivelmente nu do mesmo sistema para "normalizar" os espectros (Rathcke et al. 2025; Allen et al. 2026).

**Eclipse secundário (pp. 25-26):**
- MIRI (5-25 µm) é o "workhorse" (p. 25); a técnica é menos suscetível à contaminação estelar.
- Desafios (p. 26): incerteza do instante do eclipse (excentricidade); ausência de eclipse pode ser atmosfera ou eclipse perdido; espectros-modelo de anãs M tardias erram "as much as 100 ppm in the case of an M8" (Fauchez et al. 2025).

**Resultados (p. 26):**
- Hot Rocks Survey (GO 3730), Rocky Worlds DDT (nota 44: rockyworlds.stsci.edu) e programas GO menores.
- A maioria dos alvos cai no lado "sem ar" da costa, por custo observacional. O Rocky Worlds DDT inclui alvos mais frios, de órbita longa, "high-risk, high-reward".
- "many findings only rule out CO2-bearing atmospheres (because the MIRI 15-µm filter ... is primarily sensitive to detecting CO2) or thicker atmospheres down to ∼1 bar of surface pressure, and may still allow tenuous atmospheres or those without significant CO2".
- Temperaturas de brilho podem revelar composição de superfície ou intemperismo (Coy et al. 2025).
- Mundos de lava: temperatura de equilíbrio "greater than ∼1000 K", em geral de estrelas FGK. Com oceano de magma permanente, "atmospheres can be retained, possibly composed of vaporized silicate material ... and/or volatiles".

**Estratégias adicionais (pp. 26-27):**
- Combinar transmissão (sensível a atmosferas tênues e leves) e emissão (sensível a pressões mais altas e a atmosferas pesadas) (Bennett et al. 2025) (p. 26).
- DDT com fotometria de 15 µm do MIRI; GO 7073 com transmissão de 1-5 µm pelo NIRISS e pelo NIRSpec, com alvos em comum (p. 27).
- Curvas de fase e "color phase curves" (Deming et al. 2026) (p. 27).
- "not all M dwarfs are made equal": as menores são totalmente convectivas, com XUV mais volátil (p. 27).
- Alvos ótimos como LTT 1445A b e GJ 486 b são brilhantes demais e chegam ao limite de saturação dos instrumentos do JWST (p. 27).
- O ELT talvez detecte O2/O3 em rochosos de anãs M por correlação cruzada (p. 27).
- Debate: estratégia "deep vs. broad" (p. 27).

**Subnetunos (pp. 27-29):**
- Sem equivalente no Sistema Solar. A perda de massa deve moldar a população. Massa e raio não distinguem composição rochosa, gelada ou enriquecida (pp. 27-28).
- O JWST identificou "a handful of molecules", mas muitos espectros são planos: nuvens altas e atmosferas de alta metalicidade explicam igualmente (p. 28).
- O escape serve de ferramenta complementar: "gas dwarf" instável como argumento de navalha de Occam (Piaulet et al. 2023) (p. 28).
- TOI-836 c: "strong (0.7%) excess He absorption" com Keck II/NIRSPEC (Zhang et al. 2025), ao passo que o JWST deu espectro plano (Wallack et al. 2024) (p. 28).
- TOI-776 (Hubble/STIS, Loyd et al. 2025) (p. 28):
  - raios: c com "2.02 ± 0.14 R⊕", b com "1.85 ± 0.13 R⊕";
  - escape compatível com "0.03–0.6% and 0.1–0.9% of the total mass per billion years of each planet";
  - idades "mature (1–4 Gyr)";
  - Rogers et al. (2026) usam as taxas para limitar o peso molecular médio.
- NIRISS/SOSS: sensibilidade limitada ao hélio, com "R ∼ 600" na feição de 10833 Å (p. 28).
- GJ 3090 b, "2R⊕, 700 K" (p. 29):
  - NIRISS: "1.0±0.2%; 5σ";
  - WINERED: "2.033±0.086%; 23.6σ and 1.619±0.122%; 13.3σ";
  - o sinal é "variable in amplitude and deeper than anticipated from SOSS alone" (Ahrer et al. 2025; Vissapragada et al. 2026);
  - reforça a hipótese de alta metalicidade.
- GJ 9827 d: sem hélio com o JWST; interpretação de "steam world"; Lyman-α vira "a poor tracer" pela fração de íons (Piaulet-Ghorayeb et al. 2024) (p. 29).
- NIRSpec/G140H é sensível a perdas "two orders of magnitude lower than what is discernible from the ground" (Dos Santos et al. 2023) (p. 29).

### 2.11 Conclusões: as respostas do workshop (pp. 29-31)

- **Q1, estratégias para o escape (p. 29).** "The overall consensus on this topic is that we need to strive to observe multiple tracers of atmospheric escape and over multiple epochs corresponding to different phases of stellar activity cycles."
  - Como se faz em Marte.
  - A composição da alta atmosfera é uma das maiores incertezas, e os espectros EUV das estrelas são desconhecidos.
  - A linha de base fora do trânsito precisa ser limpa, porque a absorção pode persistir "well outside of the optical transit".
  - Faltam observações de planetas jovens.
- **Q2, atmosferas secundárias (pp. 29-30).**
  - Abordagem combinada de transmissão, emissão e curvas de fase: cara, adequada a acompanhamento dedicado, precedido de levantamentos amplos.
  - Caracterização profunda das estrelas.
  - "a knowledge ladder that first attempts to better understand atmospheres in sub-Neptunes first before moving forward to rocky planets" (p. 30).
- **Q3, condições para desgaseificar (p. 30).**
  - "Volcanic activity and the availability of volatiles in the planetary interior are the main ingredients."
  - A via principal é a modelagem; atmosferas possivelmente desgaseificadas em rochosos de período ultracurto (Hu et al. 2024) dão vínculos.
- **Q4, rochosos de anãs M (p. 30).**
  - "At the moment, it is still too early to establish a consensus on an answer to this question."
  - Modelos chegam a conclusões opostas (por exemplo, TRAPPIST-1).
  - Os resultados mais decisivos são não detecções, que indicam corpos sem ar (o exemplo dado é "LHS-3844", grafia da fonte; Kreidberg et al. 2019).
  - "The most promising candidates for rocky planet atmospheres are actually coming from the hottest planets, which appear to be able to retain high-temperature rock vapor atmospheres."
  - "Perhaps the most convincing observation of an atmosphere at lower temperatures is the recent detection of escaping He in LHS 1140b (C. Cherubim et al. 2026), a result that raises more questions than answers."
  - Limites: tecnologia, ruído estelar e tempo de observação.
- **Q5, papel da composição (p. 30).** Consenso:
  - maior peso molecular comprime a atmosfera;
  - metais aumentam o resfriamento radiativo (Broome et al. 2025);
  - os sub-jovianos são os mais afetados;
  - nuance: em metalicidade moderada, os sinais de escape "can actually be enhanced compared to pure H/He models", embora a taxa de perda seja menos afetada (Taylor et al. 2025);
  - taxas atômicas desatualizadas;
  - retroalimentação negativa entre escape e metalicidade (Louca & Miguel 2025).
- **Q6, física das exosferas (pp. 30-31).**
  - Exosferas exigem simulações 3D acima do lóbulo de Roche.
  - Próximos passos: "(i) modeling of observed signals in sub-Jovian, cooler worlds, (ii) multi-fluid frameworks, and (iii) coupling with lower-atmosphere models".
  - Se o acoplamento "is numerically tractable remains an open question" (p. 31).
- **Outras perguntas em aberto (p. 31):**
  - o que se precisa da próxima geração de instrumentos;
  - uso da demografia;
  - uso do escape para medir campos magnéticos estelares;
  - estudos comparativos;
  - importância do escape de Jeans e do não térmico na evolução de rochosos.
- **Fecho (p. 31).**
  - "Understanding which planets host atmospheres, as well as the evolution of those atmospheres, is of fundamental importance to determining the habitability of any planet."
  - As perguntas são "significant precursor science to fulfilling HWO's goal of identifying and quantifying biosignatures."

### 2.12 Agradecimentos e contribuições (pp. 31-32)

- Agradecimento aos participantes do "STScI Fall Workshop 2025" (p. 31).
- Financiamentos (pp. 31-32): UKRI, Fundação Sloan, NSTC de Taiwan, Severo Ochoa (Espanha), NASA (inclusive Hubble Fellowship), Heising-Simons (bolsa 51 Pegasi b), SNSF (Suíça), Horizonte Europa (EXOHOST), NWO (Países Baixos), ERC (EVAPORATOR), NSF.
- Contribuições (p. 32):
  - LADS e JDL conceberam e presidiram o workshop e lideraram a redação;
  - MKA, KAB, MIB, RDC, YC, YD, AE, KF, LG, XJ, CP-G, KER, ES, MSc e "MD" deram "significant contributions to the writing" (ver "MD" na seção 9);
  - os demais escreveram e editaram, ou revisaram.

---

## 3. Citações possíveis (no original, com página)

1. "The competition between atmospheric mass loss through escape to space versus replenishment by outgassing determines the formation, evolution, and ultimate fate of planetary atmospheres inside and outside the Solar System." (p. 2)
2. "In this manuscript, we provide a summary of the workshop and discuss strategies for advancing the field in light of new techniques, discoveries and new instruments." (p. 2)
3. "The ability of a planet to retain an atmosphere over time has been a question for scientific investigation over the past two centuries" (p. 2)
4. "While the exact mechanisms that carve these two demographic features are still under extensive investigation, it seems that atmospheric escape could be one of the underlying causes for their existence." (p. 3)
5. "Stellar activity and variability remains a thorn in the side of interpreting these observations, potentially explaining non-detections and episodic detections." (p. 10)
6. "Outgassing fluxes can easily rival or exceed escape rates" (p. 11)
7. "These differences, however, reflect model assumptions rather than true compositional dependence, and so the different shorelines for CO2- and N2-dominated atmospheres in X. Ji et al. (2025) are model-dependent, not composition-dependent." (p. 15)
8. "We have seen these limitations manifest in the detection of substantial atmospheres where the cosmic shoreline predicted there should be none." (p. 17)
9. "Saturn may be unique in the Solar System in that its total mass is actually thought to be increasing over time rather than decreasing, thanks to in-fall from ring material." (p. 19)
10. "Even the physics of the helium atom is not a solved problem" (p. 21)
11. "self-consistent radiation-hydrodynamic models are generally unable to predict (as opposed to retrodict) the observed helium signals" (p. 22)
12. "the lack of helium detection through its metastable triplet does not necessarily indicate a lack of helium or of its escape in a planet's atmosphere, but that its metastable state might not be sufficiently populated to be detected." (p. 22)
13. "to date there has not been a single confident detection of a secondary atmosphere around an M dwarf rocky planet, with most results pointing towards bare-rock planets or tenuous atmospheres below our detection limits." (p. 25)
14. "All efforts should continue to bridge the gap between exoplanet science and M dwarf astrophysics, while doing well to remember that not all M dwarfs are made equal." (p. 27)
15. "At the moment, it is still too early to establish a consensus on an answer to this question." (p. 30; pergunta sobre rochosos de anãs M)
16. "The most promising candidates for rocky planet atmospheres are actually coming from the hottest planets, which appear to be able to retain high-temperature rock vapor atmospheres" (p. 30)
17. "Perhaps the most convincing observation of an atmosphere at lower temperatures is the recent detection of escaping He in LHS 1140b (C. Cherubim et al. 2026), a result that raises more questions than answers." (p. 30)
18. "Understanding which planets host atmospheres, as well as the evolution of those atmospheres, is of fundamental importance to determining the habitability of any planet." (p. 31)
19. "the open questions we pose here can be considered significant precursor science to fulfilling HWO's goal of identifying and quantifying biosignatures." (p. 31)

Cuidados na tradução:
- 7: manter "dependem do modelo, não da composição".
- 13: manter "até hoje" e "confiante", e a segunda metade da frase (rocha nua ou atmosferas tênues abaixo do limite de detecção).
- 15: dizer de que pergunta se trata.
- 17: manter "talvez" e "levanta mais perguntas do que respostas".

---

## 4. Ressalvas e limitações declaradas pela própria fonte

- **É resumo de workshop.** As respostas são o consenso relatado pelos participantes (pp. 29-31). Na Q4 não há consenso: "too early" (p. 30).
- **Escape e demografia.** O escape "could be one of the underlying causes" do deserto de netunos quentes e do vale de raios; os mecanismos "are still under extensive investigation" (p. 3).
- **Modelos e premissas:**
  - Nakayama et al. (2022) usam condição de contorno de Jeans neutra em atmosferas totalmente ionizadas (p. 5).
  - O Wind-AE da Fig. 4 "likely returns lower mass loss rates than a fractionating atmosphere will" (p. 7).
  - Não há equação simples que junte todos os efeitos de composição (p. 7).
  - Aproximações analíticas podem superestimar o fracionamento e subestimar o escape de O (p. 9).
- **Costa cósmica.** As diferenças entre as versões com CO2 e com N2 são "model-dependent, not composition-dependent" (p. 15). A temperatura crítica de Teske et al. vem de uma amostra "still too small to be definitive" (p. 17). A hipótese tem limitações que a própria revisão lista (p. 17).
- **Detecções em rochosos:**
  - Os nove casos são "tentative" (p. 15).
  - LHS 1478 b é "controversial" (p. 16).
  - O hélio de LHS 1140 b não apareceu numa segunda época, e o JWST não vê hélio (pp. 16-17); esses estudos do JWST não foram discutidos no workshop (nota 42).
  - L 98-59 b e d: "suggest" (p. 17).
  - Todos "have yet to be verified" (p. 25).
- **Atividade estelar.** É "a thorn in the side", e pode explicar não detecções e detecções episódicas (p. 10).
- **Hélio.** O sinal é variável (p. 20); os modelos não preveem, só reproduzem depois (p. 22); a inversão é "non-unique" na saturação (p. 22); a física do átomo não está resolvida (p. 21); ausência de sinal não é ausência de hélio (p. 22).
- **Lyman-α.** Só o Hubble observa; o meio interestelar apaga o centro da linha; restringe mal a taxa de perda (p. 19).
- **UV.** Hubble/STIS e COS são as únicas opções práticas (p. 23).
- **Transmissão em rochosos.** 5-10 ppm, dezenas de trânsitos, contaminação estelar maior que o sinal (p. 25).
- **Eclipse.** Instante incerto e modelos estelares com erro de até 100 ppm (p. 26). O filtro de 15 µm do MIRI só descarta atmosferas com CO2 ou espessas (∼1 bar ou mais) (p. 26).
- **Desgaseificação.** A taxa "cannot be directly measured at present", e os parâmetros são degenerados (p. 13). Retenção em rochosos de anãs M só com mantos secos e alta produção de magma (p. 14).
- **Exosferas.** O acoplamento com a baixa atmosfera é "a difficult problem", e não se sabe se é tratável numericamente (p. 31).
- **Trabalhos não publicados citados:** Chen et al., em preparação (p. 9); K. Stevenson & K. Bennett, apresentação no workshop (p. 15); vários preprints do arXiv na lista de referências.

---

## 5. Mapa de contexto

- **Linha do tempo (FONTE):**
  - Waterston, 1843: a pergunta da retenção de atmosferas (p. 2).
  - Jeans, 1925 (p. 2).
  - Parker, 1958: vento transônico (p. 4).
  - Zahnle, 1998: costa cósmica (p. 14).
  - Seager & Sasselov, 2000: hélio proposto (p. 20).
  - Vidal-Madjar et al., 2003: hidrogênio escapando de HD 209458 b (p. 2).
  - Moutou et al., 2003: não detecção de hélio (p. 20).
  - Ehrenreich et al., 2015: GJ 436 b (p. 19).
  - Zahnle & Catling, 2017 (p. 15).
  - Spake et al., 2018: primeira detecção de hélio (p. 20).
  - Orell-Miquel et al., 2024: catálogo de 17 detecções e 52 limites (p. 20).
  - Workshop, novembro de 2025 (p. 1).
  - Preprint no arXiv, 21 de dezembro de 2026.
- **Debates abertos que a revisão organiza:**
  - se rochosos de anãs M retêm atmosferas (Q4);
  - o que explica os mundos de lava com indícios de atmosfera, contra a costa cósmica;
  - a variabilidade dos sinais de hélio;
  - o papel da metalicidade e do fracionamento;
  - o EUV desconhecido das estrelas.
- **Casos-chave da reportagem:** HD 209458 b, GJ 436 b, HAT-P-11 b, GJ 1214 b, HD 189733 b, WASP-189 b, TRAPPIST-1, LHS 1140 b, L 98-59 b e d, LHS 1478 b, 55 Cnc e, K2-141 b, TOI-561 b, TOI-836 c, TOI-776 b e c, GJ 3090 b, GJ 9827 d; Marte, Vênus, Terra e Saturno.
- **Instrumentos e programas:** Hubble (STIS, COS, WFC3; STELα), JWST (NIRISS/SOSS, NIRSpec G140H, MIRI; Rocky Worlds DDT, Hot Rocks Survey GO 3730, GO 7073), CUTE, MAVEN, Venus Express, PROCYON, Voyager 2, Cassini; Tabela 1 (espectrógrafos de solo); futuros HWO e ELT; instrumentos VIPER e NIGHT.
- **Edições anteriores do Space Today:** coerência de termos, segundo a ficha. Conferir no materia.md antes de citar.
  - 17/12, 08-exoplanetas-rochosos-quentes: outra revisão, com costa cósmica, Pass et al. 2025 e mundos de lava.
  - 22/12, 07-trappist1h-webb-atmosfera.
  - 14/12, 07-trappist1-hubble-variabilidade.
  - 23/12, 05-deserto-netuno-20-planetas.
  - 24/12, 05-exonetuno-mais-quente-agua (hélio metaestável).
  - 23/12, 03-webb-compass-hd15337b (vale de raios; TOI-776 b, TOI-836 b).
  - 18/12, 10-criterio-termodinamico-atmosferas.
  - 21/12, 10-l9859b-mare-calor (L 98-59 b).
  - 22/12, 10-atividade-estelar-exoterras.
  - 05/12, 04-vento-solar-marte-maven.
  - Termo já usado: "costa cósmica".
- **Na mesma edição (26/12):** nenhuma outra matéria sobre escape. Se citar Marte ou o CO2 vulcânico da Terra, usar os números desta revisão, atribuídos.

---

## 6. Lacunas para o leitor leigo (FONTE / CONTEXTO)

- **Escape atmosférico.**
  - FONTE: "the loss of a planet's atmosphere to space occurring when atmospheric particles gain enough energy to overcome the planet's gravitational attraction" (p. 2).
- **Aeronomia, alta atmosfera, exobase.**
  - FONTE: aeronomia é o estudo das altas atmosferas; alta atmosfera é a região entre a troposfera e a exobase; a exobase é a transição para o regime sem colisões (p. 4).
  - CONTEXTO (alta confiança): acima da exobase, uma partícula rápida para cima tende a não colidir mais.
- **Escape de Jeans.**
  - FONTE: partículas da cauda rápida da distribuição de velocidades (p. 4).
  - CONTEXTO (alta confiança): é um "vazamento" lento, como a evaporação das moléculas mais rápidas de um copo d'água.
- **Escape hidrodinâmico, vento de Parker, ponto sônico.**
  - FONTE: o gás escoa em bloco, acelerado por gradientes de pressão, e pode passar pela velocidade do som (pp. 4, 13).
  - CONTEXTO (alta confiança): Eugene Parker usou esse modelo para explicar o vento solar em 1958; o planeta cria um "vento planetário" análogo.
- **Escape não térmico.**
  - FONTE, exemplos: partículas energéticas produzidas por fotoquímica; sputtering, o "arrancamento" de átomos por íons que caem na atmosfera; captura de íons pelo vento estelar (p. 4); troca de carga (pp. 11, 18).
  - Em Vênus, o O+ é a espécie principal (p. 18).
- **XUV, EUV, raios X, ångström.**
  - FONTE: EUV 100-911 Å; raios X < 100 Å; XUV 1-911 Å (pp. 6, 9).
  - CONTEXTO (alta confiança): 1 ångström = 0,1 nanômetro. 911 Å é o limite abaixo do qual a luz ioniza o hidrogênio. A atmosfera da Terra bloqueia esse ultravioleta, e só telescópios espaciais o observam.
- **Perda limitada por energia.**
  - FONTE: uma fração da energia XUV que chega vira trabalho para erguer o gás (p. 6).
- **Altura de escala e peso molecular médio.**
  - FONTE: atmosfera mais pesada tem menor altura de escala, é mais "comprimida" e escapa menos (p. 6).
  - CONTEXTO (alta confiança): a altura de escala é a altitude em que a pressão cai a cerca de um terço (fator e ≈ 2,7).
- **Metalicidade, "metais".**
  - FONTE: "metals – species heavier than He" (p. 10); "species heavier than H and He" (p. 22).
  - CONTEXTO (alta confiança): em astronomia, "metal" é qualquer elemento além do hidrogênio e do hélio, inclusive carbono e oxigênio.
- **Resfriamento radiativo.**
  - FONTE: átomos, íons e moléculas emitem a energia e freiam o escape (pp. 5-7). O H3+ resfria Júpiter e Saturno (p. 19).
- **Fracionamento e massa de cruzamento.**
  - FONTE: o gás leve foge mais; o pesado só é arrastado se o fluxo leve for forte o suficiente (p. 8).
- **Fotoevaporação e perda movida pelo núcleo.**
  - FONTE: fotoevaporação é o escape movido pelo XUV (p. 7, Fig. 4). Na perda movida pelo núcleo ("core-powered"), o trabalho vem da radiação de corpo negro da estrela quando a absorção do UV fica fora da esfera de Hill (p. 7).
  - CONTEXTO (média confiança): na literatura em geral, também se fala do calor interno do planeta como motor dessa perda; a revisão descreve o regime assim (p. 7).
- **Lóbulo de Roche, esfera de Hill.**
  - FONTE: K corrige efeitos do lóbulo de Roche (p. 6); acima dele, a exosfera perde a simetria esférica (p. 30).
  - CONTEXTO (alta confiança): é a região em que a gravidade do planeta domina sobre a da estrela.
- **Vento sub-alfvénico e super-alfvénico, choque em arco.**
  - FONTE: depende do equilíbrio entre tensões magnéticas e pressão dinâmica do vento (p. 11).
  - CONTEXTO (alta confiança): no regime super-alfvénico, o vento é mais rápido que as ondas magnéticas e forma uma onda de choque à frente do obstáculo, como a da proa de um barco.
- **Pressão de radiação, razão β.**
  - FONTE: razão entre a força da luz da estrela e a gravidade; se β > 1, a espécie é expulsa (pp. 23-24).
- **Atmosfera primária e secundária.**
  - FONTE: primária é o gás nebular capturado; secundária vem do interior (impactos, oceano de magma, vulcanismo) (p. 11).
- **Desgaseificação, oceano de magma, fugacidade de oxigênio, tampão ferro-wüstita.**
  - FONTE: fugacidade é a pressão parcial efetiva do oxigênio em equilíbrio com o magma e mede a disponibilidade de oxigênio (p. 12). A Fig. 8 a expressa em relação ao tampão ferro-wüstita (p. 14).
  - CONTEXTO (alta confiança): a wüstita é um óxido de ferro (FeO). Abaixo do tampão, o magma é "redutor" e solta H2 e CO; acima, "oxidante", e solta H2O e CO2.
- **Tmol.**
  - CONTEXTO (alta confiança): teramol, 10^12 mols.
- **Costa cósmica.**
  - FONTE: linha em que a insolação cresce com a quarta potência da velocidade de escape, separando corpos com e sem atmosfera (p. 14). É hipótese e quadro de trabalho.
- **Anãs M.**
  - FONTE: as estrelas mais comuns da vizinhança, pequenas e ativas por mais tempo (p. 3); as menores são totalmente convectivas (p. 27).
  - CONTEXTO (alta confiança): têm de cerca de 0,1 a 0,6 massa solar e brilho muito menor que o do Sol.
  - "Early M" quer dizer de tipo espectral inicial (as maiores), não jovens.
- **Fulgurações e ejeções de massa coronal.**
  - FONTE: fontes de incerteza no XUV (p. 15).
  - CONTEXTO: explosões de radiação e de plasma da estrela.
- **Deserto de netunos quentes, vale de raios.**
  - FONTE: números na seção 2.2 (p. 3).
- **Subnetuno.**
  - FONTE: maior que a Terra e menor que Netuno, de baixa densidade, sem equivalente no Sistema Solar (pp. 27-28).
- **Júpiter quente, Júpiter ultraquente.**
  - CONTEXTO (alta confiança): gigantes gasosos em órbitas de poucos dias. Nos ultraquentes, o lado diurno passa de cerca de 2.000 K a 2.500 K (faixa usual na literatura; não confirmado na fonte).
- **Mundo de lava.**
  - FONTE: temperatura de equilíbrio acima de cerca de 1.000 K, em geral em torno de estrelas FGK (p. 26).
- **Transmissão, eclipse secundário, curva de fase.**
  - FONTE: pp. 24-27.
  - CONTEXTO: na transmissão, a luz da estrela atravessa a borda da atmosfera durante o trânsito; no eclipse, o planeta some atrás da estrela e mede-se a luz que ele próprio emitia.
- **Lyman-alfa e meio interestelar.**
  - FONTE: só o Hubble observa; o meio interestelar apaga o centro da linha (p. 19).
  - CONTEXTO (alta confiança): é a linha mais forte do hidrogênio, em 1.216 Å.
- **Hélio metaestável a 1,083 µm (10.830 Å).**
  - FONTE: tripleto de linhas cujo nível de baixo é metaestável (p. 20); observável do solo (p. 3).
  - CONTEXTO (alta confiança): o nível metaestável é um estado excitado de vida longa; a linha cai no infravermelho próximo, onde a atmosfera da Terra é transparente.
- **Largura equivalente, ppm, σ.**
  - CONTEXTO (alta confiança): largura equivalente é a medida da "quantidade" de absorção de uma linha; ppm são partes por milhão; σ mede a significância estatística (5σ é o patamar usual de detecção).
- **Missões e instrumentos (FONTE):**
  - MAVEN, nove instrumentos (p. 17).
  - Venus Express (p. 18).
  - PROCYON, a 0,1 ua (p. 18).
  - Voyager 2, única visita in situ a Urano e Netuno (p. 19).
  - Grand Finale da Cassini (p. 19).
  - CUTE, "SmallSat" (legenda da Fig. 14, p. 24).
  - HWO (pp. 9, 31); ELT (p. 27).
- **Datas de missões (CONTEXTO, alta confiança, conhecimento geral sem fonte baixada; usar só se necessário e sem números novos na postagem):**
  - lançamento do Hubble em 1990 e do JWST em 25 de dezembro de 2021;
  - TESS, 2018;
  - chegada da MAVEN a Marte em 2014;
  - Venus Express em Vênus de 2006 a 2014;
  - Grand Finale da Cassini em 2017;
  - Voyager 2 em Urano em 1986 e em Netuno em 1989.
- **Estado atual da MAVEN.** O texto usa o passado ("Until recently, the workhorse"; "MAVEN had nine instruments", p. 17) sem explicar. Não confirmado: não afirmar que a missão acabou.
- **Formação e nacionalidade de Dos Santos e Lothringer.** Não confirmado: o PDF dá só a afiliação (STScI).

---

## 7. Analogias e cenas de abertura

### Analogias

1. **O balde furado com a torneira aberta** (Eq. 5, p. 12). A atmosfera de um planeta rochoso é a água de um balde. Os vulcões são a torneira, o escape para o espaço é o furo no fundo. Se o furo vaza mais que a torneira enche (o caso esperado para rochosos muito irradiados de anãs M, p. 13), o balde seca. Se a torneira compensa, o nível se estabiliza. Na Terra, a torneira de vapor d'água (5,7 × 10^7 g/s) é muito maior que o furo de hidrogênio (cerca de 3 × 10^3 g/s) (p. 12).
2. **A multidão que sai do estádio** (fracionamento, p. 8). Quando o fluxo de gente leve e rápida (o hidrogênio) é forte, ela arrasta pelo caminho quem anda devagar (oxigênio, hélio neutro). Quando o fluxo enfraquece, os lentos ficam para trás. Por isso a atmosfera que sobra vai ficando mais "pesada". A Fig. 5 mostra isso no hélio de um Júpiter quente simulado.
3. **A linha da maré na praia** (costa cósmica, p. 14). Na areia de uma praia, a linha da maré separa a faixa molhada da seca. No Sistema Solar, uma linha parecida separa os corpos com atmosfera (Terra, Vênus, Titã) dos sem ar (Lua, Mercúrio). Os mundos de lava com indícios de atmosfera seriam poças d'água no meio da areia seca (pp. 15-17). Ou a linha está no lugar errado, ou há outra fonte de água.

Opção extra (altura de escala, p. 6): uma atmosfera "pesada" é como um colchão de ar murcho, mais baixo e compacto. A luz ultravioleta precisa descer mais fundo para aquecê-la, e erguer o gás de lá custa mais trabalho.

### Cenas de abertura (apenas fatos da fonte; não inventar detalhes de ambiente)

1. **1843** (p. 2). J. J. Waterston já perguntava como um planeta segura sua atmosfera. Quase dois séculos depois (a revisão fala em "the past two centuries"), 51 pesquisadores reunidos em Baltimore ainda tentam responder para planetas de outras estrelas.
   - CONTEXTO, média confiança, não confirmado na fonte: o trabalho de Waterston sobre teoria cinética só foi publicado na íntegra em 1892, por Lord Rayleigh, e a referência "Waterston & Rayleigh 1892" é compatível com isso. Usar com cautela ou omitir.
2. **2003** (p. 2). O Hubble flagra uma nuvem de hidrogênio neutro em volta do Júpiter quente HD 209458 b, perdendo atmosfera a uma taxa "several orders of magnitude higher than that on Earth". Em 23 anos, segundo a revisão, só "a few additional detections" com o mesmo traçador (p. 19).
3. **A Terra também vaza** (p. 18). Vista de 0,1 ua pela sonda PROCYON, a geocorona, a nuvem de hidrogênio que escapa da Terra, estende-se por mais de 38 raios terrestres. A Terra perde cerca de 3 kg de hidrogênio por segundo, mais ou menos o mesmo que Marte.

Alternativas:
- Saturno ganhando massa com a "chuva" dos anéis, cerca de 10^7 g/s, segundo medidas do Grand Finale da Cassini (p. 19).
- O workshop no STScI, de 4 a 7 de novembro de 2025, com seis perguntas na mesa (pp. 1, 3-4); só os fatos, sem descrever sala ou pessoas.

---

## 8. Inventário visual (rótulo, página, legenda original integral)

Todas as 15 figuras do PDF foram recortadas inteiras (imagens/fig01.png a fig15.png), na ordem do PDF. A Tabela 1 (p. 20) não entra. Não usar a imagem de destaque do post, que é um recorte da Fig. 7 cortado nas bordas.

1. **Figure 1** (p. 3) — arquivo fig01. Crédito padrão; adaptada de Doyle et al. (2025).
   "Figure 1. Population of known transiting exoplanets. Two features that are related to the evolutionary impact of atmospheric escape are highlighted: the hot-Neptune desert and the radius valley (approximate location). Adapted from L. Doyle et al. (2025)."
   O que se vê: período orbital (dias, log) contra raio (raios terrestres, log). Pontos cinza ("Exoplanets") sobre manchas de densidade, tracejado do deserto, pontilhado do vale. Círculos coloridos pela fração de massa do envelope (barra de 0 a 0,6). Boa miniatura de capa.

2. **Figure 2** (p. 5) — arquivo fig02. Material de terceiros (Elsevier), fora da licença.
   "Figure 2. Outflow profiles for a typical Hot Jupiter (with properties similar to HD209458b) around a Sun-like star. Reprinted from Icarus, Vol 170, Yelle et al., Aeronomy of extra-solar giant planets at small orbital distances, Pages 167-179, ©2004, with permission from Elsevier."
   O que se vê: modelo. Painéis (a) temperatura (K), (b) velocidade (cm/s), (c) densidade (cm−3) e, embaixo, densidades de H2, H, H+, He e H3+, contra Rp/R (1,0 na base; valores menores, mais longe).
   Leituras aproximadas: temperatura com pico perto de 14.000 K; velocidade só até cerca de 10^5 cm/s (1 a 3 km/s) no trecho mostrado.

3. **Figure 3** (p. 5) — arquivo fig03. Crédito padrão; adaptada de Taylor et al. (2026).
   "Figure 3. Outflow profiles for the representative sub-Neptune GJ 1214b. Figure adapted from A. R. Taylor et al. (2026)."
   O que se vê: modelo. Em cima, densidade numérica (m−3) de H2, H2+, H3+, HeH+, H, H+, H(2S/2P), He, He+, He(2³S) e e−, contra r/Rp. Embaixo, temperatura (laranja, eixo esquerdo) e velocidade (amarelo, eixo direito, km/s), com a caixa "Mass loss rate: 7.33 × 10^8 g/s" (número só da figura).
   Leituras aproximadas: pico de cerca de 3.000 K perto de 1,6 Rp; cerca de 1.700 K em 9 Rp; velocidade até cerca de 3,8 km/s.

4. **Figure 4** (p. 7) — arquivo fig04. Crédito padrão.
   "Figure 4. Normalized photoevaporative mass loss rates as a function of upper atmosphere metallicity. For planets at 0.05 au around a solar-like star with XUV flux of 1095 ergs s−1 cm−2. Produced using Wind-AE (M. I. Broome et al. 2025), which assumes all atomic species are entrained in the outflow and, therefore, likely returns lower mass loss rates than a fractionating atmosphere will."
   O que se vê: seis curvas (15, 18, 23, 35, 42 e 45 km/s). As de velocidade de escape alta são curtas e íngremes; as de baixa, longas e suaves. Contradiz a frase do texto (seção 9).

5. **Figure 5** (p. 8) — arquivo fig05. Crédito padrão; adaptada de Schulik & Owen (2025).
   "Figure 5. Impact of ionization and stellar tides on fractionation. Left panel: Increasing the UV flux shortwards of 24 eV, in which He predominantly absorbs photons, shows that the total He flux ṁHe is linearly sensitive to the He-ionizing flux and not solely determined by ṁH, as in (K. J. Zahnle & J. F. Kasting 1986; D. M. Hunten et al. 1987). He+ is dragged into the outflow, while neutral He fractionates and flows back towards the planet. Right panel: The mass-flux ratio ṁHe/ṁH as function of planet-star distance d for stellar spectra of different types. A ratio deviating from a constant value indicates fractionation. This value scales more strongly than either the stellar high-energy flux SUV ∝ d−2 or tidal force scaling Ftidal ∝ d−3. All simulations analogues of the Hot Jupiter HD189733b run with AIOLOS, adapted from M. Schulik & J. E. Owen (2025)."
   O que se vê: à esquerda, fluxo de massa (g/s) de H (cheio) e He (tracejado) contra a distância planetocêntrica, nas rodadas nominal, F_UV,He × 3 e × 10. À direita, razão de fluxos para G2, K2 e M2 entre 0,03 e 0,1 ua, com retas de referência d^−2 e d^−3.
   Leituras aproximadas: a K2 cai mais (até cerca de 6 × 10^−5), depois a M2 (cerca de 6 × 10^−4), depois a G2 (cerca de 10^−2), partindo de cerca de 0,2.

6. **Figure 6** (p. 10) — arquivo fig06. Crédito padrão; dados de France et al. (2025 e 2018), Duvvuri et al. (2025) e Pineda et al. (2021).
   "Figure 6. The fractional 90 – 360 Å EUV activity level of solar analogs as a function of time. The data are comprised of pre-main sequence solar analogs located in the Upper Scorpius star-forming region (K. France et al. 2025; orange triangles), the young Suns with available synthetic spectra in the literature (dark magenta open squares, e.g., G. M. Duvvuri et al. 2025), and fractional EUV luminosities derived from the N V-based scaling relations developed by (K. France et al. 2018; open black circles); early-M dwarf EUV activity evolution from J. S. Pineda et al. (2021) is shown in brown. The integrated L(EUV)/Lbol area in the M dwarf EUV history is a factor of ∼10 higher than the solar case."
   O que se vê: L(EUV)/L_bol contra idade (Gyr, log). Legenda interna: "Main Seq. G", "DEM", "Upper Sco". Ajuste verde-azulado (cor lida na figura) plano em cerca de 10^−4 até cerca de 0,07 Gyr e depois em queda. Curva marrom "M dwarfs / Pineda+21" mais alta, caindo depois de algumas centenas de milhões de anos.

7. **Figure 7** (p. 11) — arquivo fig07. Crédito padrão; adaptada de Presa et al. (2024).
   "Figure 7. Schematic of the three main atmospheric escape dynamic structures. (Left) Unmagnetized or weakly magnetized planet. (Middle) Magnetized planet under a sub-Alfvénic interaction with the stellar wind. (Right) Magnetized planet under a super-Alfvénic interaction with the stellar wind. Adapted from A. Presa et al. (2024)."
   O que se vê: três desenhos.
   - Rótulos: "Comet-like tail"; "Polar outflow", "Field lines connecting to the star"; "Bow-shock", "Polar outflows".
   - Rótulos de crédito internos: "e.g. Carolan et al. 2021 / Presa et al. (this work)", "e.g. Presa et al. 2024", "e.g. Carolan et al. 2021". "This work" é o artigo de Presa et al. (2024), não esta revisão. Carolan et al. 2021 não está na lista de referências da revisão.

8. **Figure 8** (p. 14) — arquivo fig08. Crédito padrão; cálculo sem fonte declarada.
   "Figure 8. Equilibrium composition of volcanic gases as a function of magma redox state. Both panels use oxygen fugacity relative to the iron–wüstite (IW) buffer, ∆IW = log10(fO2/fO2,IW). Top. Logarithmic volume mixing ratios, log10 Xi, at P = 1 bar. As oxygen fugacity increases, H2 gives way to H2O as the dominant species, while CO2 and SO2 become more abundant. Bottom. Mean molecular weight µ of the outgassed gas at surface pressures of 0.1, 1, 10, and 100 bar. The curves nearly coincide at µ ≃ 6 amu under strongly reducing conditions and diverge as µ rises under more oxidizing conditions. A higher µ in the atmosphere can inhibit hydrodynamic escape (L. Gkouvelis et al. 2025). All calculations use a melt temperature of 1600 K, a graphite activity of ac = 10−6, a sulfur fugacity offset of ∆ log fS2 = −8, and a nitrogen partial pressure of pN2 = 5 × 10−5 bar."
   O que se vê: em cima, H2O, CO2, CH4, H2, CO, SO2, NH3 e N2. Embaixo, μ (amu) para 0,1, 1, 10 e 100 bar. Seta de "reducing" a "oxidizing" com "fO2 − IW".

9. **Figure 9** (p. 14) — arquivo fig09. Material de terceiros (AAS), fora da licença.
   "Figure 9. Cosmic shoreline identifying bodies that are more or less likely to retain atmospheres, as described in K. J. Zahnle & D. C. Catling (2017). Reproduced with permission, ©The American Astronomical Society."
   O que se vê: I (insolação relativa à da Terra, log) contra velocidade de escape (km/s, log). Corpos do Sistema Solar rotulados (Venus, Earth, Mars, Titan, Moon, Mercury, asteroides, satélites, transnetunianos, gigantes), exoplanetas no alto à direita ("extrasolar planets"), faixa "H2O greenhouse runaway", reta verde-água e outras curvas.

10. **Figure 10** (p. 16) — arquivo fig10. Crédito padrão; compilação.
    "Figure 10. Rocky exoplanets with confirmed/tentative atmospheric detections or rejections relative to proposed cosmic shorelines, where planets above a given shaded region are expected to have lost their atmosphere and those below to have retained them. The gray shaded region represents the original XUV-driven shoreline from K. J. Zahnle & D. C. Catling (2017), with the cumulative XUV flux converted to bolometric for stellar mass ranging from 0.1 M⊙ (lower boundary) to 1 M⊙ (upper boundary), following their Equation (27). The yellow shading is based on Equation (10) of E. K. Pass et al. (2025), using a refined cumulative XUV history and pre-main-sequence/flare corrections for M dwarfs with 0.1 M⊙ ≤ M∗ ≤ 0.3M⊙. The red shading represents a 90% retention probability shoreline from X. Ji et al. (2025), estimated from the hydrodynamic escape of the CO2 atmosphere, assuming an initial carbon inventory of 1 wt% planetary mass. The y-axis shows bolometric insolation (left) and the corresponding equilibrium temperature (right) assuming zero albedo and full heat redistribution. There is a group of rocky planets with detected atmospheres that are very highly irradiated, in contradiction with the cosmic shoreline hypothesis."
    O que se vê: título "Cosmic shorelines for 0.1 M⊙ < Ms < 1 M⊙".
    - Cinco círculos azuis (TOI-561 b, TOI-431 b, K2-141 b, HD 3167 b, 55 Cnc e; "Lava worlds around solar-type stars (more conclusive detections)").
    - Quatro quadrados (L 98-59 b, L 98-59 d, LHS 1478 b, LHS 1140 b; "Tentative detections around M dwarfs").
    - X para "No thick atmosphere" (rótulos lidos na figura: GJ 367 b, GJ 1252 b, TOI-1685 b, GJ 486 b, TOI-1468 b, GJ 1132 b, GJ 3929 b, LHS 1140 c, TRAPPIST-1 b e c, LTT 1445 A b; alguns rótulos ficam sobrepostos) e pontos cinza ("Rocky planets").
    - Eixo direito: T_eq (K).

11. **Figure 11** (p. 21) — arquivo fig11. Material de terceiros (ESO), fora da licença.
    "Figure 11. Lyman-α transit spectroscopy time-series observations of GJ 436b. Left panel: Lyman-α spectra showing absorption in the blue wing of the emission line. Right panel: Lyman-α blue wing light curve displaying a ∼50% absorption during the planet's transit (L. A. Dos Santos et al. 2019, reproduced with permission ©ESO)."
    O que se vê: à esquerda, "Lyman-α profile of GJ 436" com "Out of transit", "Exospheric ingress", "Exospheric transit" e "Exospheric tail". À direita, "Lyman-α absorbed blue wing [-120, -40] km s−1" contra a fase em horas, com pontos de "Dos Santos+2019", "Dos Santos+2019, binned" e "Lavie+ 2017".

12. **Figure 12** (p. 21) — arquivo fig12. Material de terceiros (ESO), fora da licença.
    "Figure 12. CARMENES transmission spectrum of HAT-P-11b showing an excess absorption of metastable He at 1.083 µm caused by the planet's escaping atmosphere (black symbols; R. Allart et al. 2018). The red curves correspond to a family of isothermal Parker-wind models fit to the data (L. A. Dos Santos et al. 2022, reproduced with permission ©ESO)."
    O que se vê: fluxo normalizado (0,985 a 1,005) contra comprimento de onda (10.827 a 10.831 Å). Queda até cerca de 0,986 perto de 10.830 Å (leitura de gráfico).

13. **Figure 13** (p. 21) — arquivo fig13. Crédito padrão; adaptada de Orell-Miquel et al. (2024).
    "Figure 13. Metastable helium equivalent scale height (a measure of signal strength) relative to atmospheric scale height as a function of XUV irradiation for a sample of observed exoplanets (J. Orell-Miquel et al. 2024). Blue symbols represent detections and red symbols represent the upper limits for non-detections."
    O que se vê: δ_Rp/H_eq (log) contra F_XUV (W m^−2, log). Círculos azuis e triângulos vermelhos rotulados; entre os azuis aparece HD209458 b (ver seção 9). Entre os vermelhos: TRAPPIST-1 b, e e f, 55 Cnc e, WASP-12 b, GJ436 b, GJ1214 b e GJ9827 d, entre outros.

14. **Figure 14** (p. 24) — arquivo fig14. Crédito padrão; adaptada de Duann et al. (2025).
    "Figure 14. The The Colorado Ultraviolet Transit Experiment (CUTE) SmallSat mission observed WASP-189b NUV transit light curves illustrating how a phase-shifted early-ingress component (orange dashed curve) can be tested against a nominal planet-only transit model (blue solid curve) across multiple visits. The insets show the corresponding residuals, ∆F, relative to each model. The EI model is constructed as the pointwise minimum of the base transit and a phase-shifted replica, providing a diagnostic test for the presence of an earlier ingress. Early-ingress signatures, when present, may appear only in specific epochs, consistent with geometry- or regime-dependent SPI conditions. Adapted from (Y. Duann et al. 2025)."
    O que se vê: três painéis ("Visit 1", "Visit 2", "Visit 3"), cada um com "Data", "Fit: Planet Only", "Fit: Planet + EI" e "Optical Ingress"; "White Light Curve" contra a fase; quadro de resíduos ΔF (× 10^−2).

15. **Figure 15** (p. 24) — arquivo fig15. Crédito padrão; adaptada de Lehtmets et al. (2026).
    "Figure 15. Schematic illustration of chemically selective atmospheric escape and stellar accretion in ultrahot Jupiter systems. Species with β > 1 experience radiative acceleration and escape the system, while material with β < 1 remains gravitationally bound and may accrete onto the stellar photosphere. Sustained accretion can modify the composition of the stellar surface layer, producing a measurable photospheric contamination fraction fph. Adapted from (A. Lehtmets et al. 2026)."
    O que se vê: disco amarelo ("Stellar photosphere") com faixa escura e "f_ph". À direita, "Planet atmosphere" com setas "ACCRETION β < 1" (para a estrela) e "EVAPORATION β > 1" (para fora).

---

## 9. Dúvidas de apuração e alertas para a redação

### Estágio, licença e créditos

1. **Estágio.**
   - Aceito na PASP só segundo o campo Comments do arXiv; sem DOI de revista, volume ou página.
   - Escrever "aceito para publicação na revista Publications of the Astronomical Society of the Pacific" e "disponível no arXiv"; nunca "publicado na PASP".
   - A data que vale é 21 de dezembro de 2026 (envio ao arXiv); "Draft version December 22, 2026" é só compilação.
2. **Licença CC BY-NC-SA 4.0 (pendência).**
   - A cláusula NC pode impedir uso comercial, e a SA exige que adaptações fiquem sob a mesma licença.
   - Figuras inteiras, sem separar painéis nem retocar.
3. **Figuras de terceiros (pendência, sem licença aberta).** As Figs. 2 (Elsevier), 9 (AAS), 11 (ESO) e 12 (ESO) foram "reproduzidas com permissão" na revisão e não são cobertas pela licença do arXiv. Crédito "reprodução para fins jornalísticos"; decisão do editor.

### Inconsistências internas (registradas, não resolvidas)

4. **Fig. 4 contra o texto (p. 7).**
   - O texto diz que a queda é "steeper for planets with lower escape velocities".
   - No gráfico, as curvas de 42 km/s (Júpiter quente) e 45 km/s (Netuno), e também a de 35 km/s, caem mais depressa.
   - Descrever o gráfico; não repetir a frase do texto como fato.
5. **Vênus (p. 18).**
   - Pelas contas da reportagem (massa do O+ ≈ 16 u ≈ 2,66 × 10^−23 g), (3–6) × 10^24 íons/s equivalem a cerca de 80 a 160 g/s; 26,6 g/s corresponde a cerca de 1,0 × 10^24 íons/s.
   - Não juntar os dois números. Se citar, usar um só, atribuído a Futaana et al. (2017) via revisão.
6. **Fator das anãs M.** "∼11" no texto contra "∼10" na legenda da Fig. 6, ambos na p. 10. Também "73 ± 16 Myr" (ajuste) contra "75 Myr" (comparação), na mesma página. Arredondamentos; preferir "cerca de dez vezes" ou citar o texto ("cerca de 11 vezes").
7. **"Tentative" contra "detected".**
   - O texto (p. 15) e a nota 43 (p. 25) falam em detecções e evidência "tentative".
   - A legenda da Fig. 10 diz "confirmed/tentative" e "rocky planets with detected atmospheres"; a legenda interna, "more conclusive detections".
   - Na reportagem: "indícios" ou "detecções ainda tentativas".
8. **Lyman-α em GJ 436 b.** "47%" no texto (p. 19) contra "∼50% absorption" na legenda da Fig. 11 (p. 21). Compatíveis como arredondamento; usar o do texto, atribuído.
9. **Bandas de EUV.** A Fig. 6 usa "90 – 360 Å EUV"; o texto define EUV como 100-911 Å (pp. 6, 9). Não misturar; dizer "parte do ultravioleta extremo" na figura.
10. **Sete oceanos (pp. 11-12).**
    - Pelas contas da reportagem, 100 Tmol/ano de H2O (cerca de 1,8 × 10^15 g/ano) durante 4,5 bilhões de anos dão cerca de 8 × 10^21 kg, perto de 6 oceanos atuais (massa dos oceanos ≈ 1,4 × 10^21 kg, contexto de alta confiança). Os 400 bar de CO2 e os 5,7 × 10^7 g/s conferem.
    - A diferença pode vir de premissas não declaradas (idade, massa de referência do oceano).
    - Se usar, atribuir: "cerca de sete oceanos, pela conta dos autores".
11. **Perguntas do workshop com redação diferente.** Q2 diz "presence or properties" na p. 4 e "presence and/or properties" na p. 29. Q6 diz "upper atmospheres" na p. 4 e "exospheres" na p. 30. Citar a versão da introdução e dizer a página.
12. **Fig. 2.** A legenda diz "Yelle et al.", mas a referência é de autor único (Yelle 2004, Icarus 170, 167). Usar "Yelle (2004)".
13. **Rótulos da Fig. 7.**
    - "Presa et al. (this work)" refere-se ao artigo de Presa et al. (2024), não a esta revisão.
    - "Carolan et al. 2021" aparece no desenho, mas não na lista de referências.
14. **Erros de digitação.** "The The" na legenda da Fig. 14; "TRAPIST-1b" e "L-98-59 b/d" na p. 25. Usar "TRAPPIST-1 b" e "L 98-59 b".
15. **Contribuições (p. 32).** A lista cita "MD", mas nenhum autor tem essas iniciais. Michael Zhang (MZ), o 17º autor, é o único do primeiro bloco ausente da lista; provável erro de digitação (não confirmado). A frase não está truncada: "MKA," continua no alto da coluna da direita.
16. **Lista de referências com problemas** (não afetam a reportagem):
    - Broome et al. 2025 aparece duas vezes com o mesmo DOI.
    - Há pares de entradas "2025a/2025b" que parecem duplicadas (García Muñoz; Taylor, J.).
    - Moran et al. "2026" traz "ApJL, 948, L11" e um DOI do tipo dos de 2023 (volume 948 é de 2023, contexto de média confiança). Não citar esse trabalho com data.
    - O DOI de Persson et al. 2020 está concatenado com outro.

### Armadilhas de leitura

17. **LHS 1140 b, duas linhas de evidência diferentes.**
    - Hélio escapando: Cherubim et al. 2026, Science 393, 998 (pp. 16, 30). O sinal faltou numa segunda época observada do solo (arXiv:2609.31859). Três preprints do JWST não veem hélio, e esses estudos não foram discutidos no workshop (nota 42).
    - Na p. 25, a "evidência tentativa" de atmosfera em LHS 1140 b é atribuída a outros trabalhos, Damiano et al. 2024 e Cadieux et al. 2024, de espectroscopia de transmissão.
    - Não confundir os dois e não chamar de atmosfera confirmada. A frase da p. 30 ("raises more questions than answers") é a posição da revisão.
18. **HD 209458 b na Fig. 13.** Aparece entre as detecções de hélio (azul) da compilação de Orell-Miquel et al. (2024), mas o texto só menciona a não detecção de Moutou et al. (2003) (p. 20). A revisão não diz qual trabalho posterior está por trás do ponto azul. Não escrever nada sobre detecção de hélio em HD 209458 b sem fonte.
19. **Fig. 2 e "dezenas de km/s".** No trecho mostrado na Fig. 2, a velocidade do modelo só chega a cerca de 10^5 cm/s (1 a 3 km/s; leitura de gráfico). A frase "∼10s km s−1" do texto (p. 4) cita outros trabalhos. Não usar a figura para ilustrar as dezenas de km/s.
20. **Fig. 3.** O número "7,33 × 10^8 g/s" está só na figura (leitura de caixa) e é de modelo.
21. **Fig. 5, "UV flux shortwards of 24 eV".** Quer dizer radiação de comprimento de onda menor que o correspondente a 24 eV, isto é, fótons de energia acima de cerca de 24 eV. CONTEXTO (alta confiança): o potencial de ionização do hélio é de 24,6 eV.
22. **"Early M dwarfs".** Quer dizer anãs M de tipo espectral inicial (as maiores e mais quentes), não anãs M jovens.
23. **TOI-776.** O texto não diz "respectivamente" para as faixas 0,03-0,6% e 0,1-0,9% por bilhão de anos ("of each planet"). Não atribuir cada faixa a um planeta sem cuidado.
24. **Simulação não é observação.** As Figs. 2, 3, 4, 5 e 8 são resultados de modelos ou cálculos. As Figs. 7 e 15 são esquemas. A Fig. 10 é compilação.
25. **Listas com "e.g." e "such as"** são exemplos, não inventários.
26. **Trabalhos não publicados.** "Chen et al., in prep." (p. 9) e "K. Stevenson & K. Bennett, this workshop" (p. 15) não são artigos. Vários resultados citados são preprints do arXiv: Bennett et al. 2026, Radica 2026, Gressier et al. 2026 e Cherubim, Cunningham & Dittmann 2026.
27. **MAVEN no passado.** "Until recently, the workhorse"; "MAVEN had nine instruments" (p. 17). A revisão não explica; não afirmar o estado atual da missão (não confirmado).
28. **Atribuição.** Afiliação não é nacionalidade nem formação: não escrever "o brasileiro" sobre Dos Santos. A fórmula segura é "51 autores, liderados por Leonardo A. Dos Santos e Joshua D. Lothringer, do STScI".
29. **E-mail.** Não publicar o e-mail do autor correspondente (está no PDF).
