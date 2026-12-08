# Dossiê — A primeira busca em grande escala por tecnoassinaturas em aglomerados de galáxias com o MeerKAT

Fonte principal: Uno, Czech, Tremblay, Hashimoto, Chibueze, Chiu, Goto & Phan, "The First Large-scale Search for Technosignatures in Galaxy Clusters with MeerKAT", preprint arXiv:2612.01554v1 [astro-ph.GA], enviado em 1 de dezembro de 2026 (cabeçalho do PDF: "Draft version December 2, 2026"; "Typeset using LATEX twocolumn style in AASTeX631"). 23 páginas, 8 figuras, 5 tabelas, 2 apêndices. Comments do arXiv: "23 pages, 8 figures, accepted for publication in AJ". O registro do arXiv liga o DOI da revista 10.3847/1538-3881/aeaa4c (The Astronomical Journal). Estágio a usar no texto: aceito para publicação na revista The Astronomical Journal (não escrever "publicado"). Licença da versão do arXiv: CC BY 4.0. Áreas do arXiv: Astrophysics of Galaxies (astro-ph.GA); Instrumentation and Methods for Astrophysics (astro-ph.IM). Palavras-chave do artigo: Technosignatures (2128), Search for extraterrestrial intelligence (2127), Radio astronomy (1338), Galaxy clusters (584), Extragalactic radio sources (508), Astrobiology (74).

Post de origem: Astrobiology.com, 7 de dezembro de 2026 (Keith Cowing), que reproduz o resumo. O post perdeu os expoentes ("2×1012", "5×1028 W", "3×1028", "2×1029"); os valores corretos, do PDF, são 2×10^12, 5×10^28 W, 3×10^28 W e 2×10^29 W. A imagem de destaque do post é uma cópia reduzida da figura de comparação com buscas anteriores (Figure 6 do artigo), com a legenda original dela.

---

## 1. Fato central

Uma equipe de oito pesquisadores de Taiwan, Reino Unido, Estados Unidos, África do Sul e Nigéria, liderada por Yuri Uno (National Cheng Kung University e National Chung Hsing University), fez a primeira busca sistemática por sinais de rádio artificiais de banda estreita voltada a aglomerados de galáxias: aproveitando, "de carona", observações que o radiotelescópio MeerKAT, na África do Sul, fazia para outros projetos entre julho e dezembro de 2023, o sistema BLUSE, do Breakthrough Listen, examinou 18 aglomerados com desvio para o vermelho entre 0,75 e 1,6 — cerca de 1,9 trilhão de estrelas efetivamente cobertas na banda UHF e 1,8 trilhão na banda L —, filtrou 6.336.025 detecções brutas e não encontrou nenhum candidato; o resultado, aceito para publicação na revista The Astronomical Journal, impõe que menos de cerca de duas em cada trilhão de estrelas desses aglomerados abrigam um transmissor contínuo apontado para a Terra com potência isotrópica equivalente acima de cerca de 5×10^28 W (com as restrições de deriva, de faixa de potência e de geometria que o próprio artigo detalha), o que o coloca entre os limites mais restritivos já obtidos para tecnoassinaturas extragalácticas.

---

## 2. Inventário de dados (na ordem das seções da fonte)

### Cabeçalho e autoria (p. 1)

- Título: "The First Large-scale Search for Technosignatures in Galaxy Clusters with MeerKAT".
- Autores e afiliações, como no PDF (p. 1):
  - Yuri Uno (1, 2) — 1: Department of Physics, National Cheng Kung University, Tainan, Taiwan; 2: Department of Physics, National Chung Hsing University, Taichung, Taiwan. Nos agradecimentos (p. 18), o texto usa "her gratitude" para YU (a primeira autora é tratada no feminino).
  - Daniel Czech (3) — Breakthrough Listen, University of Oxford, Department of Physics, Oxford, Reino Unido.
  - Chenoa D. Tremblay (4, 5, 6, 7) — SETI Institute (Mountain View, Califórnia); Berkeley SETI Research Center, University of California, Berkeley; Department of Physics and Astronomy, University of New Mexico (Albuquerque); National Radio Astronomy Observatory (Socorro, Novo México).
  - Tetsuya Hashimoto (2) — National Chung Hsing University.
  - James O. Chibueze (8, 9, 10) — UNISA Centre for Astrophysics and Space Sciences (UCASS), University of South Africa (Roodepoort); Centre for Space Research, North-West University (Potchefstroom, África do Sul); Department of Physics and Astronomy, University of Nigeria (Nsukka, Nigéria).
  - I-Non Chiu (1) — National Cheng Kung University.
  - Tomotsugu Goto (11, 12) — Department of Physics e Institute of Astronomy, National Tsing Hua University (Hsinchu, Taiwan).
  - Terry Long Phan (12) — Institute of Astronomy, National Tsing Hua University.
- Nos metadados do arXiv o nome aparece como "Chenoa Tremblay"; no PDF, "Chenoa D. Tremblay".

### Resumo (p. 1)

- O SETI historicamente mirou estrelas individuais da Via Láctea; a falta de tecnoassinaturas confirmadas sugere a necessidade de ampliar drasticamente o volume de busca.
- "first and largest SETI survey of galaxy clusters ever attempted"; sondagem de "large-scale supercivilizations".
- Número de estrelas sondadas: "∼ 2 × 10^12", incluindo a população estelar intra-aglomerado, que não está ligada a nenhuma galáxia-membro.
- Viabilizado pelas capacidades de observação comensal ("commensal") recém-implantadas no MeerKAT.
- 18 aglomerados observados "serendipitously" (por acaso) entre julho e dezembro de 2023, nas bandas UHF e L.
- Processamento com o backend BLUSE para sinais de banda estreita: resolução de ∼1 Hz, deriva de ±10 Hz s^−1, integração de 290 s.
- Nenhum candidato com 10 < S/N < 40 e |ν̇| > 0,2 Hz s^−1.
- "one of the most stringent constraints to date on extragalactic technosignatures".
- Conclusão: menos de cerca de duas em um trilhão de estrelas abrigam um emissor contínuo, detectável, dirigido à Terra, com EIRP ≳ 5×10^28 W ("corresponding to our sensitivity limit at the highest redshift in the sample").
- O corte superior de S/N usado para rejeitar RFI limita a sensibilidade a transmissores acima de um teto de EIRP que varia de ∼3×10^28 a ∼2×10^29 W, conforme o redshift e a banda.

### 1. Introdução (p. 1–3)

- SETI: campo que explora a possibilidade de vida inteligente ou tecnologicamente capaz, uma das abordagens à questão das origens da vida (Tarter 2001; Wright et al. 2022) (p. 1).
- Os autores registram, citando Charbonneau (2024), uma observação de Philip Morrison: o que torna o SETI único é o potencial de revelar civilizações extraterrestres e também de dar pistas sobre o futuro da humanidade (Haqq-Misra et al. 2024) (p. 1).
- Escala de Kardashev: mede o avanço de uma civilização pelo consumo de energia. Equação (1), "as redefined by Wright et al. (2014); Gray (2020)": K = log(P)/10, com P em megawatts (MW) (p. 1–2).
- Consumo global de energia: 2,0×10^7 MW em 2025 (Ritchie et al. 2020) → K_Terra = 0,73 (p. 2).
- Crescimento exponencial constante de 2% ao ano → Tipo II (K = 2) em ∼1.500 anos, "less than half the length of recorded human history, which spans about 5,000 years (Woods 2010)" (p. 2).
- Essa estimativa fica cerca de 1.500 anos antes da projeção original de Kardashev, baseada em crescimento anual de 1%, de 1964 (p. 2).
- Legenda da Figure 1: dados históricos (Ritchie et al. 2020) bem descritos por modelo exponencial; extrapolação: Tipo I (K = 1) em "a few centuries", Tipo II em ∼1.500 anos, Tipo III (K = 3) em ∼2.800 anos; linha tracejada = 1% ao ano de Kardashev (1964) (p. 2).
- A transição rápida para uma tecnosfera mais energética depende de fatores complexos, como a longevidade operacional da civilização e limites termodinâmicos (Sullivan et al. 1978; Haqq-Misra et al. 2025; Sheikh et al. 2025) (p. 2).
- Kardashev observou que, se uma civilização Tipo II ou III existir em qualquer lugar do Universo, seus sinais de rádio poderiam ser detectáveis por radiotelescópios na Terra (Kardashev 1964; Sheikh et al. 2025) (p. 2).
- "since the beginning of radio SETI in 1959 by Frank Drake (Drake 1961)", o foco tem sido buscar tecnoassinaturas dentro da Via Láctea, uma estrela de cada vez (Shirai et al. 2004; Siemion et al. 2013; Harp et al. 2016; Enriquez et al. 2017; Margot et al. 2018; Pinchuk et al. 2019; Sheikh et al. 2020; Price et al. 2020; Margot et al. 2021; Traas et al. 2021; Franz et al. 2022; Tao et al. 2022; Luan et al. 2023; Suresh et al. 2023; Wandia et al. 2023; Tusay et al. 2023) (p. 2). Ver a ressalva sobre a data na seção 4.
- "more than a hundred radio SETI projects have been conducted, no confirmed detections have yet been reported (Tarter 2001; Wright et al. 2024)" (p. 2).
- Kardashev (1964) já mencionava a possibilidade de detectar civilizações extragalácticas; estudos sistemáticos de SETI extragaláctico só surgiram recentemente. Antes de 2020, menos de dez buscas desse tipo (Troitskii et al. 1971; Cohen et al. 1980; Shostak et al. 1996) (p. 2).
- Discussões teóricas pós-2000: Zackrisson et al. 2015; Nishino & Seto 2018; Lacki 2021 (p. 2).
- Vantagem do SETI extragaláctico: observar regiões com bilhões de estrelas de uma vez (Gray & Mooley 2017; Choza et al. 2024). Reanálise de dados de arquivo para identificar fontes extragalácticas de fundo dentro do feixe estabeleceu alguns dos limites mais restritivos à prevalência de transmissores potentes (Garrett & Siemion 2023; Uno et al. 2023; Tremblay & Tingay 2024) (p. 2).
- Estrelas ou galáxias individuais: entre 10^4 e 10^11 estrelas por alvo (Choza et al. 2024) (p. 2).
- Aglomerados de galáxias: centenas a milhares de galáxias, população estelar total de 10^10 a 10^13 estrelas (Schneider 2015) (p. 2).
- Aglomerados reúnem elípticas evoluídas e espirais com formação estelar ativa, sondando uma variedade maior de tipos e estágios evolutivos de civilizações (p. 2).
- Ambientes teoricamente favoráveis à expansão de tecnosferas em larga escala por sua alta "galactic traversability" (Lacki 2021): densidades estelares altas facilitariam a expansão (p. 2–3).
- Grande extensão angular e posições bem caracterizadas tornam os aglomerados adequados para observações dirigidas e comensais (p. 3).
- Amostra: 18 aglomerados observados incidentalmente, redshifts 0,75–1,6, com o backend do Breakthrough Listen no MeerKAT (p. 3).
- Cosmologia adotada: ΛCDM plana, H0 = 70 km s^−1 Mpc^−1 (h = 0,7), Ωm = 0,3, ΩΛ = 0,7, consistente com a usada para as massas M500 de Wen & Han (2022) (p. 3).

### 2. Observações (p. 3–5)

2.1 O MeerKAT e o BLUSE (p. 3)

- MeerKAT: região do Karoo, Northern Cape, África do Sul; 64 antenas de 13,5 m de diâmetro cada (p. 3).
- Três receptores principais: UHF (544 a 1.088 MHz), L (856 a 1.712 MHz) e S (1.750 a 3.500 MHz) (p. 3).
- Precursor do Square Kilometre Array (SKA); será integrado ao SKA-Mid (Siemion et al. 2015; Jonas & MeerKAT Team 2016; Tremblay et al. 2026a) (p. 3).
- BLUSE = "Breakthrough Listen User Supplied Equipment" (Czech et al. 2021, 2026), integrado ao backend do MeerKAT como parte do Breakthrough Listen (Worden et al. 2017). Atenção: o nome correto no PDF é "User Supplied Equipment" (singular), não "Users Supplied".
- Projetado para buscas autônomas, quase em tempo real, de sinais de banda estreita com deriva que possam indicar origem tecnológica; opera exclusivamente em modo comensal, em paralelo aos programas científicos principais, sem tempo de telescópio dedicado (p. 3).
- Produz dois tipos de dado: coerente e incoerente, à semelhança do sistema COSMIC (Commensal Open-source Multi-mode Interferometric Cluster) no Karl G. Jansky Very Large Array (VLA; Tremblay et al. 2024) (p. 3).
- Modo coerente: o conjunto opera como antena em fase (phased array); tensões de várias antenas alinhadas em fase e somadas; feixes "pencil beams" com resolução da ordem de segundos de arco; o BLUSE pode acompanhar até 64 alvos simultaneamente dentro do campo primário de cada antena (p. 3).
- Modo incoerente: soma de potência de todas as antenas sem alinhamento de fase; ganho de sensibilidade proporcional a √N; mantém o feixe primário largo de uma antena (∼1°) (p. 3).
- Um sinal celeste genuíno mantém coerência de fase no conjunto e responde forte no feixe coerente (S/N cresce proporcionalmente a N); a RFI em geral não tem coerência espacial e aparece fraca ou inalterada no feixe formado. Comparar soma incoerente e feixe coerente é "a definitive diagnostic of on-sky origin" (p. 3). Descrição técnica completa em Czech et al. (2026).

2.2 Alvos (p. 3–4)

- Como o BLUSE não faz observações próprias, os alvos se limitam ao que cai por acaso no feixe primário durante observações de outros projetos (p. 3).
- A lista original de alvos do BLUSE (Czech et al. 2021) foi ampliada com o catálogo de Wen & Han (2022): 151.244 aglomerados no céu austral, 0,1 < z ≲ 1,6, identificados com dados do Dark Energy Survey (DES) e do Wide-field Infrared Survey Explorer (WISE) (p. 3).
- O catálogo fornece redshift fotométrico e r500 — raio dentro do qual a densidade média de matéria é 500 vezes a densidade crítica do Universo (p. 3–4).
- Quando vários aglomerados do catálogo caem no mesmo feixe primário, os feixes coerentes são alocados a um subconjunto, na ordem do catálogo (por ascensão reta), não por critério astrofísico (p. 4).
- Figure 2: raio angular mediano dos aglomerados do catálogo = 1,3 minuto de arco (p. 4).

2.3 Coordenadas de ladrilhamento (p. 4–5)

- O tamanho angular típico dos aglomerados passa de um minuto de arco, bem maior que o feixe sintetizado coerente (p. 4).
- Padrão circular concêntrico; número de "ladrilhos": n = 3m(m − 1) + 1 (Eq. 2), m = número de anéis (incluindo o feixe central) (p. 4).
- FWHM do feixe sintetizado: θsyn ≃ λ/Bmax (Eq. 3); valores fixados: λ = 36,7 cm (centro da banda UHF) e Bmax = 8 km (linha de base mais longa do MeerKAT) (p. 4). [Cálculo da redação, não está na fonte: 0,367 m / 8.000 m ≈ 4,6×10^−5 rad ≈ 9,5 segundos de arco.]
- Posições dos feixes (Eqs. 4–7): anéis com raio ri = (2rbeam − roverlap) × i, rbeam = θsyn/2, roverlap = rbeam (cada anel avança um raio de feixe); seis feixes a mais por anel; θi,j = jπ/(3i) (p. 4–5).
- Limite: m = 5 (n = 61 feixes), a maior configuração dentro do limite de 64 feixes do beamformer do BLUSE (p. 5).
- O centro de cada aglomerado foi adicionado ao seletor de alvos do pipeline comensal, com prioridade de beamforming (p. 5).
- Na prática, as observações não seguiram uma rede hexagonal verdadeira: o algoritmo gerou uma grade radial, e a correção 1/cos(Dec) da Eq. 4 foi "inadvertently omitted" das coordenadas em tempo real. fcov e fNFW foram calculados a partir das posições realmente executadas. Perda de sensibilidade de, no pior caso, ∼9% em relação a uma rede hexagonal com o mesmo espaçamento (para m ≤ 5); não afeta as conclusões, porque os limites usam a sensibilidade mínima no centro do feixe. Os autores recomendam fortemente que futuros pipelines comensais adotem uma rede hexagonal verdadeira (p. 5).
- Figure 3 (p. 4): aglomerado J002432.6+000736, z = 0,916; r500 subtende ∼1′; 10 galáxias candidatas; feixes da banda UHF; desenho feito com linha de base de 2 km só para visualização (real: 8 km); imagem óptica do DES via Astro Data Lab (Fitzpatrick et al. 2014).

### 3. Análise (p. 5–12)

3.1 seticore (p. 5)

- seticore: pacote com implementação em C++ acelerada por GPU do turboSETI (código em github.com/lacker/seticore); inclui visualizador em Python dos arquivos "stamp" (p. 5).
- Busca sinais estreitos (canal de ∼1 Hz) com deriva, usando o algoritmo de árvore de Taylor (Taylor 1974; Sheikh et al. 2019) (p. 5).
- Roda no BLUSE quase em tempo real; canal fino acima de um limiar mínimo de S/N vira "hit" (Enriquez et al. 2017; Tremblay et al. 2024) (p. 5).
- Este trabalho analisa todos os hits com S/N > 6 e deriva dentro de ±10 Hz s^−1 (p. 5).
- Três tipos de arquivo: hits (metadados — frequência, S/N, deriva — e um trecho de filterbank de ∼±200 Hz em torno da detecção); stamps (tensões complexas brutas, "upchannelised", de cada antena, para sintetizar feixes coerentes e incoerentes a posteriori; por limite de armazenamento, só para os três melhores hits por S/N em cada segmento de observação); bfr5 (receitas do beamformer: configurações, coordenadas dos feixes, atrasos geométricos, ganhos de calibração) (p. 5).

3.2 Pipeline de mitigação de RFI (p. 5–9)

- Total bruto: 6.336.025 hits de 18 aglomerados, em ∼4,9 horas de observação comensal (61 observações individuais de 290 s cada), coletadas em 11 dias entre julho e dezembro de 2023, nas bandas UHF e L (nenhum dado da banda S analisado) (p. 5). [Conferência da redação: 61 × 290 s = 17.690 s ≈ 4,9 h.]
- Resolução espectral dos espectros dinâmicos: 1,01 Hz ou 1,59 Hz, com resolução temporal de ∼8 s ou ∼5 s, respectivamente, conforme a configuração escolhida pelo observador principal (p. 5).
- Volume de produtos de busca (hits e stamps): cerca de 2,5 TB (p. 5).
- As detecções iniciais são dominadas por RFI de origem humana: tons espúrios instrumentais, transmissões de TV, emissões de aviões e satélites (Ducharme & Pober 2025; Grigg et al. 2025) (p. 5–6).
- Figure 4 (p. 6): histograma das frequências dos hits antes dos filtros; faixas de RFI conhecidas do MeerKAT (laranja) e do NRAO (azul).

3.2.1 Deriva diferente de zero (p. 6)
- Fontes de RFI compartilham o referencial do telescópio e têm deriva nula ou quase; sinal extraterrestre genuíno teria deriva causada pelo movimento relativo (p. 6).
- Movimento orbital e de rotação da Terra (a∥ ≲ 0,04 m s^−2) produz deriva Doppler de até ∼0,15 Hz s^−1 a 1,1 GHz (Sheikh et al. 2019) (p. 6).
- Interferências estacionárias não aparecem exatamente em deriva zero (a busca de-Doppler usa tentativas discretas de deriva; potência residual vaza para tentativas vizinhas) → limiar adotado: |ν̇| > 0,2 Hz s^−1, encontrado empiricamente (p. 6).
- O limiar é "deliberately conservative": um transmissor com cinemática semelhante à da Terra em z ≃ 1 contribui só ∼0,05–0,07 Hz s^−1 à deriva observada; os limites valem para sinais observados com |ν̇| > 0,2 Hz s^−1, não para toda a população de transmissores (p. 6).
- Um transmissor que corrija a própria deriva (deriva zero no referencial baricêntrico do Sistema Solar) ainda mostraria a deriva do movimento da Terra nos dados topocêntricos; esses sinais também seriam removidos. Recuperar esse regime (com os testes espaciais da seção 4.1 ou classificação por aprendizado de máquina de candidatos de baixa deriva) é trabalho futuro (p. 6).
- Sinais com deriva fora de 0 ± 0,2 Hz s^−1 são classificados como "non-zero-drift candidates" (p. 6).

3.2.2 Limite de S/N (p. 6–8)
- Corte inferior estrito: S/N > 10 (p. 6).
- Equação do radiômetro para beamforming coerente (Price 2024; Tremblay et al. 2026b), Eq. 8: Fmin = [SEFD / (ηb N √(Npol × tint × Δν))] × (S/N / ηdrift) (p. 6–8).
- Parâmetros: S/N = 10; SEFD ∼ 400 Jy na banda L e ∼500 Jy na UHF; ηb = 0,9; N = 60; Δν = 1 Hz; tint = 290 s; Npol = 2 → limite de sensibilidade de ∼3 Jy (L) e ∼4 Jy (UHF), supondo ηdrift = 1 (p. 8). [Conferência da redação: 400/(0,9×60)×10/√580 ≈ 3,1 Jy; 500/(0,9×60)×10/√580 ≈ 3,8 Jy.] Observação: o MeerKAT tem 64 antenas, mas o cálculo usa N = 60; o artigo não explica a diferença.
- Comparação: rajadas rápidas de rádio (FRBs) estão entre os transientes extragalácticos mais brilhantes; FRB 20220610A, em z ∼ 1, teve fluência de 45 Jy ms (Ryder et al. 2023), pico de densidade de fluxo de ∼8 Jy (p. 8).
- Processos astrofísicos naturais não geram sinais ultraestreitos e extremamente brilhantes; S/N > 40 excederia muito o fluxo esperado de qualquer emissão extragaláctica plausível. S/N = 40 corresponde a EIRP da ordem de 10^29 W em z = 1. Na prática, detecções de S/N alto são dominadas por RFI local e artefatos → mantidos só hits com 10 < S/N < 40 (p. 8).
- Esse corte superior torna a busca insensível a transmissores acima de um teto de EIRP dependente do alvo: de ∼3×10^28 W a ∼2×10^29 W (Tabelas 1 e 2); as restrições valem só dentro dessas faixas (p. 8).

3.2.3 Frequências de RFI conhecidas (p. 8–9)
- Fontes de RFI: comunicações (torres de celular, Wi-Fi, TV), transmissores de aviões e satélites, eletrônica local (fontes de alimentação, computadores) e efeitos instrumentais (harmônicos de relógio) (p. 8).
- Principais fontes na banda L documentadas em Engelbrecht et al. (2025) e no banco de dados de RFI do NRAO (science.nrao.edu/facilities/vla/observing/RFI/L-Band); intervalos contaminados excluídos (p. 8–9).

3.2.4 Z-score robusto (p. 9)
- Taxa de hits por observação em cada faixa de frequência, ξi = N_hit,i / N_obs,i (Eq. 9) (p. 9).
- Sinais astrofísicos verdadeiros derivam em frequência entre dias por causa do movimento da Terra e se espalham por várias faixas; RFI fica estacionária no referencial topocêntrico (p. 9).
- Z_robust,i = (ξi − mediana(ξ)) / (1,4826 × MAD) (Eq. 10), MAD = desvio absoluto mediano; fator 1,4826 segundo Beers et al. (1990); abordagem semelhante em Li et al. (2026) (p. 9).
- Faixas com Z_robust > 8 são marcadas como dominadas por RFI e removidas (p. 9).

3.2.5 Validação com vários feixes (p. 9)
- Até 64 feixes coerentes simultâneos; mesmo sinal em vários feixes muito separados no céu → provavelmente terrestre. Sinal astrofísico forte pode vazar para feixes vizinhos (Tremblay et al. 2025) (p. 9).
- Modelo simplificado: sensibilidade uniforme dentro de cada feixe e resposta desprezível fora (p. 9).
- Critério: sinais pareados entre feixes se mesma observação e frequência (corrigida pela deriva) dentro de 1 Hz; classificados como RFI se a separação angular passa de 3 × θsyn (p. 9).

3.2.6 Inspeção visual (p. 9)
- Arquivos stamp com tensões por antena; um sinal astrofísico genuíno deve aparecer em todas as antenas participantes; sinal visto só por um subconjunto = RFI local (p. 9).

3.3 Componentes de deriva vindos dos aglomerados (p. 9–11)

- "To the best of our knowledge, this is the first study to conduct a technosignature search targeting galaxy clusters." (p. 9)
- Quatro contribuições em escala de aglomerado, a 1 GHz (p. 10):
  - Aceleração cósmica (efeito Sandage–Loeb; Sandage 1962; Loeb 1998; Darling 2012): ż = H0[(1 + z) − E(z)] (Eq. 11); em z = 1, ż ≈ 5,4×10^−19 s^−1; |ν̇| ≈ 3×10^−10 Hz s^−1 (Eq. 12), mais de dez ordens de grandeza abaixo da janela de ±10 Hz s^−1.
  - Movimento de translação do aglomerado: velocidades peculiares típicas ∼10^3 km s^−1 (Watkins et al. 2009); aceleração típica por estrutura em grande escala a ∼ 10^−10 m s^−2 (Quercellini et al. 2012) → ν̇ ∼ 3×10^−10 Hz s^−1 (Eq. 13); em 290 s, deslocamento acumulado ∼10^−7 Hz, muitas ordens abaixo da resolução de 1 Hz.
  - Rotação do aglomerado: amplitudes de algumas centenas de km s^−1 (Hwang & Lee 2007; Manolopoulou & Plionis 2017); com vrot ∼ 300 km s^−1 e R ∼ 1 Mpc, arot ≃ 3×10^−12 m s^−2 (Eq. 14), |ν̇| ≲ 10^−11 Hz s^−1 (Eq. 15).
  - Movimento virial das galáxias-membro: dispersões de velocidade de várias centenas a ∼1.000 km s^−1 (Rines et al. 2013); R ∼ 1 Mpc (Kravtsov & Borgani 2012); a_char ∼ σv²/R ≲ 3×10^−11 m s^−2 (Eqs. 16–17; Binney & Tremaine 2008); |ν̇| ≲ 10^−10 Hz s^−1 (Eq. 18); deslocamento em 290 s ∼3×10^−8 Hz, sete ordens abaixo do canal de ∼1 Hz e muito abaixo da resolução de deriva da busca (2,0×10^−3 – 1,0×10^−2 Hz s^−1) (p. 10).
- Conclusão: acelerações em escala de aglomerado podem ser desprezadas (p. 10).

3.3.5 Supressão da deriva pelo redshift (p. 11)
- Deriva no referencial do emissor ν̇emit = (νemit/c) a∥ é observada como ν̇obs = ν̇emit/(1 + z)² (Eq. 19) — frequência desviada por (1 + z) e intervalo de tempo dilatado pelo mesmo fator. Em frequência observada fixa: ν̇obs = (νobs a∥)/(c (1 + z)) (Eq. 20) (p. 11).
- Redução por fator (1 + z) em relação a uma fonte galáctica: 1,75–2,6 para z = 0,75–1,6 (p. 11).
- A cinemática do observador (Terra) não sofre essa supressão; pode igualar ou dominar a deriva observada. Exemplo: análogo da Terra com a∥ ≃ 0,034 m s^−2 em z = 1 → ν̇obs ∼ 0,07 Hz s^−1 no centro da banda L, comparado a ∼0,15 Hz s^−1 da rotação da Terra (p. 11).
- Para atingir a borda da janela de ±10 Hz s^−1 seriam necessárias acelerações a∥ ∼ 4–10 m s^−2: períodos de rotação de ∼1,4–2,2 h para um corpo do tamanho da Terra (o extremo curto coincide com o limite de ruptura rotacional de um corpo com a densidade da Terra) ou órbitas a ∼0,025–0,04 UA de uma estrela de massa solar. A janela "amply covers ordinary planetary transmitters" (p. 11).
- Mas a escala relevante para a sensibilidade é o limiar de borramento ν̇max (seção 4.3.3): o corte |ν̇| > 0,2 Hz s^−1 remove justamente o regime em que não haveria perda, de modo que a população sobrevivente tem necessariamente ηdrift < 1 na banda UHF (p. 11).

3.4 Efeitos de propagação (p. 11–12)
- Espalhamento por plasma turbulento alarga linhas estreitas; medida de espalhamento SM ≡ ∫ Cn² dl (Eq. 21; Cordes et al. 1991) (p. 11).
- Meio intergaláctico difuso: densidade eletrônica média ne ∼ 10^−7 cm^−3 (Macquart et al. 2020) → espalhamento fraco; aglomerados e filamentos densos podem aumentá-lo em certas linhas de visada (Macquart & Koay 2013; Zhu et al. 2018) (p. 11).
- Efeitos dominantes esperados: meios interestelares turbulentos da galáxia hospedeira e da Via Láctea (Cordes et al. 1991; Brzycki et al. 2023) (p. 11).
- Efeito potencialmente mais importante: turbulência no meio interplanetário da estrela hospedeira (Exo-IPM). Vento estelar e ejeções de massa coronal podem alargar o sinal, sobretudo para planetas próximos e anãs M ativas (Gajjar & Brown 2026). A ∼1 GHz, alargamento ≳10 Hz em fração substancial de sistemas simulados, mais forte em frequências menores (p. 11).
- Enlaces de rádio de sondas no Sistema Solar mostram alargamento por vento solar, sobretudo perto de conjunções solares (Morabito 2009) (p. 11).
- A janela de sensibilidade vale estritamente quando o alargamento é pequeno diante da resolução (∼1 Hz); alargamento reduz o pico de S/N, e EIRPmin e EIRPmax sobem pelo mesmo fator ("the window slides toward higher transmitter powers"). Futuras buscas podem usar filtros casados sensíveis à largura (p. 11–12).

### 4. Resultados e discussão (p. 12–17)

Funil de filtragem (p. 12; Figure 5, p. 8)
- Início: 6.336.025 hits.
- Filtro de deriva diferente de zero: removeu 5.743.397 hits (90,6%); restaram 592.628 (9,4%).
- Corte 10 < S/N < 40: removeu 250.015 (3,9%); restaram 342.613 (no fluxograma, "Yes (5.4%)").
- Faixas de RFI documentadas: removeu 291.730 (4,6%); restaram 50.883.
- Z-score robusto: removeu 47.636 (0,75%); restaram 3.247 (no fluxograma).
- Validação espacial com vários feixes: removeu 2.056 (0,03%); restaram 1.191.
- Revisão manual dos 1.191 hits restantes (0,02% do total): 100% classificados como RFI de origem humana ou artefatos instrumentais → zero candidatos (p. 12).
- As porcentagens do texto e do fluxograma são relativas ao total inicial. [Conferência da redação: 592.628 − 250.015 = 342.613; 342.613 − 291.730 = 50.883; 50.883 − 47.636 = 3.247; 3.247 − 2.056 = 1.191.]

4.1 Consistência no conjunto e entre feixes (p. 12–13)
- CASE 1 — inconsistência de frequência entre feixes: sinal idêntico, com desvio de frequência acima da tolerância de 1 Hz, aparece em outro ponto da observação, a mais de 3 θsyn. Por exceder a tolerância, escapa do filtro automático e chega à inspeção visual. Usa só posições e frequências dos hits, sem inspeção de tensões por antena. Característico de RFI de satélites ou de outra RFI que se propaga pelo céu: um satélite se move a vários quilômetros por segundo em relação às estações em solo, com velocidade na linha de visada mudando rápido; uma tecnoassinatura verdadeira de um sistema estelar distante manteria deriva estável e previsível (p. 12).
- CASE 2 — validação entre antenas: sinal aparece dentro do critério de S/N em poucos feixes (dentro de três larguras de feixe), mas não nas tensões de todas as antenas → interferência local ou de campo próximo, "can be confidently rejected" (p. 12).
- Estatística da inspeção visual (32 observações inspecionadas por completo): RFI óbvia = 774 de 1.191 hits (≈65%); CASE 1 = 272 hits (≈23%); CASE 2 = 145 hits (≈12%); CASE 1 aplicado em 10 e CASE 2 em 9 das 32 observações. Hierarquia: CASE 1 primeiro, CASE 2 como verificação secundária. Ressalva: contagem de hits é proxy imperfeito da quantidade de interferência (p. 12).
- Os diagnósticos são conceitualmente simples e podem ser incorporados a pipelines futuros; automatizar o CASE 1 é "particularly promising"; aprendizado de máquina pode melhorar a rejeição de RFI (p. 12–13).
- Exemplos nas Figures 7 e 8 (apêndices A e B).

4.2 Massa estelar dos aglomerados (p. 13–14)
- Hipótese: probabilidade de tecnoassinatura proporcional ao número de estrelas (p. 13).
- Massa estelar total M⋆ pela relação M⋆–M500 de Chiu et al. (2018); M500 do catálogo de Wen & Han (2022), calibrado em 500 vezes a densidade crítica (M500c). Chiu et al. (2018) usaram H0 = 68 e Ωm = 0,304; correção do H0 reescalando a massa pivô por 0,68/0,70; incerteza sistemática por diferença de seleção (SZ versus óptica) esperada ≲10–20% (p. 13).
- Decomposição em três componentes: galáxia mais brilhante do aglomerado (BCG, relação de Chiu et al. 2025), galáxias satélites (M⋆,sat = M⋆ − M⋆,BCG) e luz intra-aglomerado (ICL), M⋆,ICL = 0,097 M⋆,sat (Chen et al. 2022) (p. 13).
- Distribuição radial das galáxias segundo o perfil NFW (Navarro et al. 1997), Eq. 22, apoiada em medições de Lin et al. (2004) e Budzynski et al. (2012); concentração c500 = 3 (p. 13).
- fcov = cobertura geométrica; fNFW = cobertura ponderada pela densidade projetada NFW, por integração numérica em grade (p. 13).
- BCG tratada com indicador binário IBCG (1 se o centro do aglomerado cai na área coberta) (p. 13).
- M⋆,searched = (M⋆,sat + M⋆,ICL) fNFW + IBCG M⋆,BCG (Eq. 23) (p. 13).
- Ngal,searched = (Ngal − 1) fNFW + IBCG: de 0,06 a 5,0 (mediana ∼1,6). 6 de 19 combinações alvo-banda têm Ngal,searched < 1; até ∼94% de probabilidade de o aglomerado menos coberto não conter nenhuma galáxia-membro na área observada. Soma: 18,7 (UHF) e 13,6 (L) galáxias efetivas; incerteza de Poisson relativa agregada ≈23% (UHF) e ≈27% (L) (p. 13–14).
- Conversão em estrelas: uma estrela por massa solar (notas das Tabelas 1 e 5).

4.3 Figuras de mérito (p. 14–16)
- Contagem de detecções como processo de Poisson, µ = f Neff (Eq. 24; arcabouço de Choza et al. 2024); limite unilateral de 95% com zero detecções: µ95 = −ln(0,05) ≈ 3,00 (p. 14).
- Nível de aglomerado: Ncl,UHF = 10, Ncl,L = 9 → f_tr,95 ≈ 0,30 (UHF) e 0,33 (L): no máximo ∼30% e ∼33% dos aglomerados da amostra abrigam um transmissor contínuo de banda estreita detectável (Eqs. 25–26) (p. 14).
- Nível de galáxia: f_gal,95 = 3,00/18,7 ≈ 0,16 (UHF) e 3,00/13,6 ≈ 0,22 (L): menos de ∼16% e ∼22% das galáxias-membro efetivamente cobertas (Eqs. 27–28) (p. 14).
- Nível de estrela: N⋆,searched ≈ 1,9×10^12 (UHF) e 1,8×10^12 (L) → f⋆,95 ≈ 1,6×10^−12 (UHF) e 1,7×10^−12 (L) (Eqs. 29–30) (p. 14).
- CWTFM (Continuous Waveform Transmitter Figure of Merit; Enriquez et al. 2017): CWTFM = ζAO × EIRPmin / (N⋆ νrel) (Eq. 31); EIRPmin = 4π dL² Fmin; νrel = Δνtot/νmid; ζAO definido para que CWTFM = 1 numa busca de referência de 1.000 alvos, νrel = 0,5, capaz de detectar um transmissor da classe de Arecibo (10^13 W) → ζAO = 5×10^−11 W^−1. Valores: 1,1×10^6 (UHF) e 2,2×10^6 (L). Valores menores = restrições mais fortes; em buscas extragalácticas o CWTFM fica naturalmente alto por causa do EIRPmin enorme (p. 14).
- Tabela 5: UHF 544–1.088 MHz, N⋆ = 1,9×10^12, f⋆,95 = 1,6×10^−12, CWTFM = 1,1×10^6; L 856–1.712 MHz, 1,8×10^12, 1,7×10^−12, 2,2×10^6; CWTFM calculado com o maior EIRPmin de cada banda (p. 15).
- Taxa de transmissores = 1/(N⋆ νrel), sem a normalização de Arecibo; na Figure 6, os pontos deste trabalho: (log10(EIRPmin/W), log10(taxa)) ≈ (28,45; −12,09) na UHF e (28,71; −12,08) na L, "effectively probing the population of Type II civilizations" (p. 16). [Conferência da redação: νrel = 2/3 nas duas bandas; log10(2,81×10^28) = 28,45; log10(5,17×10^28) = 28,71.]
- Os EIRPmin supõem ηdrift = 1, válido para |ν̇| ≤ ν̇max = Δν/ΔT (Margot et al. 2021): ν̇max ≈ 0,13 Hz s^−1 (UHF) e ≈ 0,32 Hz s^−1 (L). Acima disso, ηdrift ≈ ν̇max/|ν̇|; sensibilidade degrada por um fator de alguns em |ν̇| ≈ 1 Hz s^−1 e muito mais perto de ±10 Hz s^−1. Como o corte de 0,2 Hz s^−1 fica acima de ν̇max na UHF, os EIRPmin e EIRPmax da UHF são otimistas por pelo menos um fator ∼1,6 (p. 16; nota da Tabela 1, p. 7).

Tabelas 1 e 2 (p. 7) — 10 aglomerados na UHF e 9 na L; J002446.3−260507 é o único observado nas duas bandas (18 aglomerados distintos, 19 combinações alvo-banda):
- UHF (z; M500 em 10^14 M⊙; Ngal; Nbeam; fcov; fNFW; N⋆,searched em 10^11; Ngal,searched; EIRPmin; EIRPmax):
  - J002415.7−261952: 0,7544; 0,79; 12; 1; 0,00608; 0,02801; 0,26; 0,31; 1,00×10^28; 4,02×10^28
  - J002429.2+001044: 0,8319; 1,24; 12; 19; 0,04695; 0,12470; 1,69; 1,37; 1,28×10^28; 5,11×10^28
  - J002431.6+000440: 0,8835; 0,76; 8; 39; 0,08207; 0,30737; 3,86; 3,15; 1,48×10^28; 5,93×10^28
  - J002432.6+000736: 0,9160; 0,82; 10; 4; 0,01554; 0,06775; 0,67; 0,61; 1,62×10^28; 6,48×10^28
  - J002444.5−252714: 0,9386; 0,85; 9; 1; 0,00660; 0,01993; 0,20; 0,16; 1,72×10^28; 6,88×10^28
  - J002446.3−260507: 0,9196; 0,91; 16; 14; 0,04314; 0,10709; 1,15; 1,61; 1,64×10^28; 6,54×10^28
  - J002520.6+000402: 1,1165; 1,67; 14; 1; 0,00405; 0,01457; 0,25; 0,19; 2,64×10^28; 1,06×10^29
  - J002522.1−262829: 1,1445; 0,92; 8; 2; 0,01072; 0,08121; 1,92; 1,57; 2,81×10^28; 1,12×10^29
  - J002535.2−263825: 0,8613; 1,19; 17; 48; 0,08178; 0,29624; 3,89; 4,74; 1,39×10^28; 5,57×10^28
  - J002611.8−264349: 0,8428; 1,09; 16; 40; 0,06436; 0,26730; 4,71; 5,01; 1,32×10^28; 5,28×10^28
- L:
  - J002220.7−415101: 1,4775; 1,88; 8; 18; 0,03459; 0,18055; 3,51; 1,26; 4,23×10^28; 1,69×10^29
  - J002236.8−421734: 1,4082; 0,97; 8; 7; 0,01528; 0,10700; 2,20; 1,75; 3,75×10^28; 1,50×10^29
  - J002344.4−422555: 1,1987; 1,06; 7; 18; 0,03037; 0,16774; 3,23; 2,01; 2,52×10^28; 1,01×10^29
  - J002410.2−261138: 0,9409; 0,86; 11; 1; 0,00262; 0,01187; 0,12; 0,12; 1,38×10^28; 5,54×10^28
  - J002418.3−421305: 1,6033; 1,31; 8; 7; 0,01300; 0,09560; 2,69; 1,67; 5,17×10^28; 2,07×10^29
  - J002438.6−420215: 0,8123; 0,84; 11; 12; 0,01608; 0,10723; 2,25; 2,07; 9,64×10^27; 3,85×10^28
  - J002445.1−262639: 0,7554; 0,87; 13; 42; 0,06832; 0,22144; 2,24; 2,66; 8,06×10^27; 3,22×10^28
  - J002446.3−260507: 0,9196; 0,91; 16; 20; 0,03270; 0,13152; 1,41; 1,97; 1,31×10^28; 5,23×10^28
  - J002452.4−421441: 1,5973; 2,42; 6; 1; 0,00208; 0,01131; 0,27; 0,06; 5,12×10^28; 2,05×10^29
- Leitura útil: a cobertura geométrica (fcov) vai de 0,2% a 8,2% da área de cada aglomerado; a ponderada (fNFW), de 1,1% a 30,7%. Redshift mínimo 0,7544 (J002415.7−261952); máximo 1,6033 (J002418.3−421305), cujo EIRPmin de 5,17×10^28 W é o "≳5×10^28 W" do resumo. EIRPmax de 3,22×10^28 W (mínimo) a 2,07×10^29 W (máximo) = o intervalo "∼3×10^28 a ∼2×10^29 W".
- Tabela 3 (p. 15): massas estelares totais por aglomerado de 10,26×10^11 a 26,34×10^11 M⊙ (J002452.4−421441 é o mais massivo); ICL de 0,82 a 2,09 ×10^11 M⊙; BCG de 0,95 a 2,71 ×10^11 M⊙; IBCG = 1 em 7 aglomerados (J002236.8, J002344.4, J002418.3, J002431.6, J002438.6, J002522.1, J002611.8). [Cálculo da redação, não está na fonte: soma das massas estelares totais dos 18 aglomerados ≈ 2,5×10^13 M⊙; a busca cobriu efetivamente uma fração da ordem de 10% a 15% disso.]
- Tabela 4 (p. 15): aglomerados UHF N = 10, f95 = 0,30 (30%); L N = 9, 0,33 (33%); galáxias UHF N = 18,7, 0,16 (16%); L N = 13,6, 0,22 (22%).

4.3.3 Implicações físicas (p. 16–17)
- Manter emissão de rádio contínua e isotrópica com EIRP ≳ 10^28 W traz desafios severos de gestão térmica e engenharia (Gray & Mooley 2017; Choza et al. 2024). Na prática, exigiria antenas de ganho altíssimo e feixe estreito (emissão muito colimada) (p. 16).
- Logo, f⋆,95 "should not be interpreted strictly as the absolute abundance of advanced civilizations": é uma convolução da taxa intrínseca de civilizações avançadas, da fração que usa faróis contínuos de alta potência e da probabilidade geométrica de o feixe cruzar nossa linha de visada (M. A. Garrett 2026, comunicação privada) (p. 16).
- Economia de energia de faróis interestelares pulsados e de custo otimizado (Benford et al. 2010): civilizações avançadas prefeririam emissões direcionais, de varredura ou pulsadas, que pareceriam transientes raros e intermitentes, semelhantes a FRBs, e não os faróis contínuos visados aqui (p. 16).
- Ainda assim, isso não exclui emissores contínuos; com N⋆ ∼ 10^12 por aglomerado observado, essas buscas seguem entre as maneiras mais eficazes de pôr limites empíricos a tecnosferas extremas; o trabalho é base para buscas futuras com algoritmos de detecção de pulsos (p. 16).

### 5. Conclusão (p. 16–17)

- Primeira busca sistemática por tecnoassinaturas de banda estreita em aglomerados de galáxias; 18 aglomerados, z = 0,75–1,6; ≈1,9×10^12 (UHF) e 1,8×10^12 (L) estrelas efetivamente cobertas; de 6,3 milhões de hits, nenhum sobreviveu (p. 16).
- f⋆,95 ≈ 1,6×10^−12 (UHF) e 1,7×10^−12 (L): menos de cerca de duas em um trilhão de estrelas efetivamente amostradas abrigam um emissor detectável dirigido à Terra durante o período de observação; f_tr,95 ≈ 0,30 e 0,33; f_gal,95 ≈ 0,16 e 0,22 (p. 16–17).
- Os limites dependem do ciclo de trabalho (duty cycle) e do ângulo sólido do feixe dos transmissores; "they reflect the detectability of advanced civilizations rather than their absolute prevalence" (p. 17).
- Espaço de busca extragaláctico complementar às buscas sensíveis de estrelas próximas e às observações de galáxias isoladas (p. 17).
- Resultado-chave: utilidade do beamforming multifeixe em phased array para rejeitar RFI; pode orientar classificadores automáticos para conjuntos futuros, incluindo o SKA (p. 17).
- Os feixes sintetizados são muito menores que os aglomerados; futuras buscas poderiam alargar o feixe, por exemplo reduzindo o peso das linhas de base longas, para aumentar a massa estelar coberta a um custo modesto de sensibilidade, desde que a rejeição espacial de RFI não seja comprometida (p. 17).
- "Our survey opens a new window in the search for technosignatures"; aglomerados contêm centenas de galáxias e até 10^13 estrelas (p. 17).

### Agradecimentos e instalações (p. 17–18)
- Parecerista anônimo agradecido. YU: bolsa e programa de estudos no exterior da NCHU; Breakthrough Listen financiou viagem à África do Sul e participação na Third Annual Conference of the African Astronomical Society (AfAS-2023); agradecimentos a Shotaro Yamasaki, Tomoki Wada e Michael Garrett. TH: National Science and Technology Council (NSTC) de Taiwan (projetos 113-2112-M-005-009-MY3, 113-2123-M-001-008, 111-2112-M-005-018-MY3) e Ministério da Educação de Taiwan (113RD109).
- O MeerKAT é operado pelo South African Radio Astronomy Observatory (SARAO), da National Research Foundation, agência do Department of Science and Innovation da África do Sul.
- O BLUSE é patrocinado pela Breakthrough Initiatives, organização ligada à Breakthrough Prize Foundation.
- Dados públicos de arquivo do DES; serviços do Astro Data Lab (CSDC, NSF NOIRLab). Entre os financiadores do DES estão as agências brasileiras Financiadora de Estudos e Projetos (Finep), Fundação Carlos Chagas Filho de Amparo à Pesquisa do Estado do Rio de Janeiro (Faperj), Conselho Nacional de Desenvolvimento Científico e Tecnológico (CNPq) e o Ministério da Ciência, Tecnologia e Inovação, e o consórcio DES-Brazil está entre as instituições colaboradoras (gancho brasileiro, só para os dados de arquivo do DES, não para esta busca).
- Instalações: MeerKAT, Astro Data Lab. Software: astropy.

### Apêndices (p. 19–20)
- A (Figure 7): exemplo de CASE 1; espectro dinâmico com sinal estreito com deriva perto de 647,223 MHz (eixo: "Relative frequency (Hz) from 647.223309 MHz"); antenas destacadas 46, 63, 60 e uma no núcleo ("01").
- B (Figure 8): exemplo de CASE 2; espectro perto de 863,990963 MHz; antenas destacadas 48, 59, 18 e 19; só uma das quatro mostra o sinal com clareza.

---

## 3. Citações possíveis (original em inglês, com página)

Atribuir sempre "os autores escrevem no artigo"; não há entrevista nem declaração fora do texto.

1. "The lack of confirmed technosignatures suggests the need to drastically expand this search volume." (p. 1, resumo)
2. "In the first and largest SETI survey of galaxy clusters ever attempted, we probed for large-scale supercivilizations" (p. 1, resumo)
3. "This unprecedented scale was made possible thanks to the newly implemented commensal observing capabilities of the MeerKAT telescope." (p. 1, resumo)
4. "We conclude that fewer than about two in a trillion stars in these clusters host a detectable, continuous emitter directed toward Earth" (p. 1, resumo)
5. "Although more than a hundred radio SETI projects have been conducted, no confirmed detections have yet been reported" (p. 2)
6. "This immense aggregation of potential habitats makes clusters exceptionally target-rich environments for technosignature searches." (p. 2)
7. "To the best of our knowledge, this is the first study to conduct a technosignature search targeting galaxy clusters." (p. 9)
8. "As is typical for commensal SETI surveys, the initial detections are heavily dominated by anthropogenic RFI" (p. 5)
9. "Because natural astrophysical processes do not generate extremely bright, ultra-narrowband signals" (p. 8)
10. "100% of these remaining candidates were classified as anthropogenic RFI or instrumental artifacts, resulting in zero surviving technosignature candidates." (p. 12)
11. "Maintaining a continuous, isotropic radio emission at an EIRP of ≳ 10^28 W presents severe thermal management and engineering challenges for any civilization" (p. 16)
12. "our derived upper limit on the per-star transmitter fraction (f⋆,95) should not be interpreted strictly as the absolute abundance of advanced civilizations." (p. 16)
13. "Such signals would appear to observers as rare, intermittent radio transients—phenomenologically resembling FRB-like events" (p. 16)
14. "they reflect the detectability of advanced civilizations rather than their absolute prevalence." (p. 17)
15. "Our survey opens a new window in the search for technosignatures." (p. 17)
16. "Galaxy clusters—containing hundreds of galaxies and up to 10^13 stars—represent one of the richest environments for potential advanced civilizations." (p. 17)
17. "we strongly recommend that future commensal pipelines adopt a true hexagonal lattice." (p. 5)
18. "what makes SETI unique is its potential not only to reveal the existence of extraterrestrial civilizations but also to provide insights into humanity's future" (p. 1 — atenção: os autores atribuem a ideia a Philip Morrison, via Charbonneau 2024; não é fala direta de Morrison citada entre aspas no artigo).

---

## 4. Ressalvas, limitações e inconsistências declaradas ou encontradas

Limitações declaradas pela fonte:
- É um resultado negativo: impõe limite superior; não prova que não existam civilizações. Os autores dizem que os limites refletem a detectabilidade de civilizações avançadas, e não sua abundância absoluta (p. 16–17).
- Os limites valem só para sinais contínuos, de banda estreita (∼1 Hz), dirigidos à Terra durante a observação, com deriva observada |ν̇| > 0,2 Hz s^−1 e S/N entre 10 e 40 (p. 6, 8, 16).
- O corte |ν̇| > 0,2 Hz s^−1 remove transmissores que corrijam a própria deriva e boa parte dos transmissores com cinemática "terrestre" (∼0,05–0,07 Hz s^−1 em z ≃ 1) (p. 6).
- O corte superior S/N < 40 torna a busca cega a transmissores ainda mais potentes, acima de ∼3×10^28 – ∼2×10^29 W conforme o alvo (p. 8; Fig. 6: "no constraint at higher EIRP").
- Borramento por deriva: na banda UHF, os EIRP citados são otimistas por pelo menos um fator ∼1,6; a sensibilidade piora por fator de alguns em 1 Hz s^−1 e por dezenas perto de ±10 Hz s^−1 (p. 7, 16).
- Cobertura espacial parcial: os feixes cobrem pequena fração de cada aglomerado (fcov de 0,2% a 8,2%); 6 de 19 combinações alvo-banda têm menos de uma galáxia-membro esperada na área coberta; até ∼94% de chance de o alvo menos coberto não ter nenhuma galáxia ali (p. 7, 13).
- Ladrilhamento executado diferente do planejado (grade radial em vez de hexagonal; correção 1/cos(Dec) omitida por descuido); perda de até ∼9%, sem efeito nas conclusões, segundo os autores (p. 5).
- A resposta detalhada dos feixes sintetizados não foi modelada; supõe-se sensibilidade uniforme dentro do feixe e nula fora (p. 9).
- Conversão de massa estelar em número de estrelas supõe uma estrela por massa solar (Tabelas 1 e 5); massas dependem de relações de escala com incerteza sistemática ≲10–20% (p. 13).
- Alargamento por propagação (sobretudo no meio interplanetário da estrela hospedeira) pode deslocar a janela de sensibilidade para potências maiores (p. 11–12).
- Faróis reais provavelmente seriam direcionais ou pulsados; a busca não visa transientes (p. 16).
- Contagem de hits é proxy imperfeito da quantidade de interferência (p. 12).
- Observações só nas bandas UHF e L; nenhum dado da banda S analisado (p. 5).

Inconsistências internas ou pontos de atenção (registrados, não resolvidos):
- "∼2×10^12 estrelas" (resumo) versus 1,9×10^12 (UHF, 10 aglomerados) e 1,8×10^12 (L, 9 aglomerados) no corpo do texto. O artigo nunca soma as duas bandas; a soma simples das colunas N⋆,searched dá ≈3,65×10^12 (com o aglomerado comum contado duas vezes, em áreas diferentes). O "∼2×10^12" do resumo corresponde ao valor de cada banda. Na matéria, a forma segura é "cerca de dois trilhões de estrelas em cada uma das duas bandas de frequência", ou simplesmente "cerca de dois trilhões de estrelas", como no resumo, sem somar.
- Fluxograma (Figure 5, p. 8): o losango pergunta "Is the Z-score>8?" e a saída "Yes" segue adiante, enquanto o texto (p. 9) diz que faixas com Z > 8 são removidas. A lógica do rótulo da figura parece invertida em relação ao texto; os números (50.883 → 3.247) batem com o texto.
- Legenda da Figure 6 (p. 17) cita "Tarter (1980)", "Tremblay (2020)" e "Garrett & Siemion (2021)", que não estão na lista de referências com esses anos (a lista traz Tarter 2001, Tremblay & Tingay 2024 e Garrett & Siemion 2023). Não atribuir anos a esses trabalhos com base só na figura.
- Legenda da Figure 6 diz "this work (red star)", mas o gráfico tem duas estrelas, laranja (UHF) e vermelha (L).
- "since the beginning of radio SETI in 1959 by Frank Drake (Drake 1961)" (p. 2): CONTEXTO — o marco usual de 1959 é o artigo de Giuseppe Cocconi e Philip Morrison na Nature; o Projeto Ozma, de Frank Drake, foi realizado em 1960. Na matéria, não repetir "Drake em 1959".
- O MeerKAT tem 64 antenas (p. 3), mas a equação de sensibilidade usa N = 60 (p. 8), sem explicação.
- Deriva da Terra: "até ∼0,15 Hz s^−1 a 1,1 GHz" (p. 6) e "∼0,15 Hz s^−1 da rotação da Terra" no centro da banda L (p. 11) — mesmo valor citado para frequências diferentes; diferença pequena, sem consequência.
- Data: cabeçalho do PDF "Draft version December 2, 2026"; envio ao arXiv em 1 de dezembro de 2026 (11:16 UTC). Usar a data do arXiv.
- Nome do sistema: no PDF, "Breakthrough Listen User Supplied Equipment" (não "Users").
- Post do Astrobiology.com: expoentes perdidos (ver cabeçalho do dossiê).

---

## 5. Mapa de contexto

Antecedentes históricos (FONTE quando indicado; demais itens CONTEXTO):
- FONTE: Kardashev (1964) propôs a escala e mencionou civilizações extragalácticas; previsão de crescimento de 1% ao ano (p. 2).
- FONTE: Drake (1961) citado como início do SETI de rádio (com a ressalva de data acima); mais de cem projetos de SETI de rádio, nenhuma detecção confirmada (Tarter 2001; Wright et al. 2024) (p. 2).
- FONTE: buscas extragalácticas antes de 2020, menos de dez: Troitskii et al. 1971; Cohen et al. 1980; Shostak et al. 1996 (p. 2).
- FONTE: teoria recente: Zackrisson et al. 2015; Nishino & Seto 2018; Lacki 2021 (p. 2).
- FONTE: galáxias como alvos: Gray & Mooley 2017; Choza et al. 2024 (p. 2).
- FONTE: reanálise de fontes extragalácticas de fundo em dados de arquivo: Garrett & Siemion 2023; Uno et al. 2023 (trabalho anterior da primeira autora, MNRAS 522, 4649); Tremblay & Tingay 2024 (p. 2).
- FONTE: buscas estelares na Via Láctea listadas na p. 2 (Shirai et al. 2004 a Tusay et al. 2023).
- FONTE: CWTFM e metodologia de Breakthrough Listen: Enriquez et al. 2017; algoritmo de árvore de Taylor (Taylor 1974; Sheikh et al. 2019); turboSETI/seticore (p. 5, 14).
- FONTE: sistema comensal irmão no VLA, COSMIC (Tremblay et al. 2024) (p. 3).
- FONTE: Breakthrough Listen (Worden et al. 2017); BLUSE (Czech et al. 2021, 2026) (p. 3).
- FONTE: Figure 6 compara com Tarter, Siemion (2013), Gray & Mooley (2017), Enriquez (2017), Price (2020), Tremblay, Garrett & Siemion, Uno (2023), Choza (2024).
- CONTEXTO: em 1959, Giuseppe Cocconi e Philip Morrison publicaram na Nature a proposta de buscar sinais interestelares em rádio, perto da linha de 21 cm do hidrogênio (1.420 MHz). Em 1960, Frank Drake fez o Projeto Ozma, em Green Bank (EUA), apontando uma antena de 26 m para as estrelas Tau Ceti e Epsilon Eridani. Em 1961, na reunião de Green Bank, Drake apresentou a equação que leva seu nome.
- CONTEXTO: o sinal "Wow!", captado em 15 de agosto de 1977 pelo radiotelescópio Big Ear, da Universidade Estadual de Ohio, nunca se repetiu.
- CONTEXTO: o Breakthrough Listen foi anunciado em julho de 2015, com financiamento de Yuri Milner e apresentação com Stephen Hawking, previsto em US$ 100 milhões ao longo de dez anos.
- CONTEXTO: o caso BLC1, um sinal em 982,002 MHz registrado em 2019 pelo radiotelescópio de Parkes na direção de Proxima Centauri, acabou atribuído a interferência humana (análise publicada em 2021) — bom exemplo de como a RFI imita tecnoassinaturas.
- CONTEXTO: Enriquez et al. (2017) examinaram 692 estrelas próximas com o telescópio de Green Bank na banda L (número segundo o título do trabalho; o artigo em pauta não dá esse número).
- CONTEXTO: o MeerKAT foi inaugurado em julho de 2018 e é operado pelo SARAO; o SKA-Mid, na África do Sul, deve somar 133 novas antenas às 64 do MeerKAT, num total de 197; o SKA-Low fica na Austrália.
- CONTEXTO: o radiotelescópio de Arecibo (305 m), em Porto Rico, desabou em 1º de dezembro de 2020; dele partiu a mensagem de Arecibo, em 16 de novembro de 1974. O artigo usa a "classe Arecibo" (10^13 W) só como referência de potência.
- CONTEXTO: FRBs foram descobertas em 2007 (a "rajada de Lorimer", em dados de 2001 do radiotelescópio de Parkes).
- CONTEXTO: a escala de Kardashev em forma contínua, K = (log10 P − 6)/10 com P em watts (equivalente à Eq. 1 com P em MW), é em geral atribuída a Carl Sagan (1973); o artigo credita a forma a Wright et al. (2014) e Gray (2020).

Estado da área (FONTE): buscas extragalácticas ganharam força porque cobrem bilhões de estrelas por apontamento; reanálises de fundo extragaláctico já deram limites fortes; aglomerados são o "próximo passo" natural (p. 2).

Implicações e próximos passos apontados pela fonte:
- Automatizar o critério CASE 1 e usar aprendizado de máquina na rejeição de RFI (p. 12–13).
- Adotar rede hexagonal verdadeira nos pipelines comensais (p. 5).
- Recuperar o regime de baixa deriva com testes espaciais ou aprendizado de máquina (p. 6).
- Filtros casados sensíveis à largura para sinais alargados (p. 12).
- Algoritmos de detecção de pulsos para o cenário de faróis transientes (p. 16).
- Alargar o feixe (menos peso às linhas de base longas) para cobrir mais massa estelar (p. 17).
- Integração do MeerKAT ao SKA-Mid e técnicas de rejeição de RFI úteis para o SKA (p. 3, 17).
- Modelar a resposta detalhada dos feixes sintetizados (p. 9).

Conexões com as matérias irmãs da edição: 04 (como outra civilização veria a Terra por microlente) e 08 (redes de civilizações e equação de Drake) — mesmos termos: SETI, tecnoassinatura.

---

## 6. Lacunas para o leitor leigo

- SETI. FONTE: "Search for Extraterrestrial Intelligence", campo que explora a possibilidade de vida inteligente ou tecnologicamente capaz (p. 1). CONTEXTO: na prática, procura-se não a vida em si, mas vestígios de tecnologia — sinais de rádio ou laser, estruturas, poluição — que só uma civilização produziria.
- Tecnoassinatura. CONTEXTO: qualquer sinal observável de tecnologia (por exemplo, uma emissão de rádio que a natureza não produz), em oposição à bioassinatura, que indicaria vida. FONTE: aqui, sinais de rádio de banda estreita com deriva (p. 3).
- Radiotelescópio de antenas múltiplas e MeerKAT. FONTE: 64 antenas de 13,5 m no Karoo, África do Sul; bandas UHF (544–1.088 MHz), L (856–1.712 MHz) e S (1.750–3.500 MHz); linha de base máxima de 8 km; precursor do SKA (p. 3–4). CONTEXTO: combinando antenas espalhadas por quilômetros, obtém-se a nitidez de uma antena tão grande quanto a distância entre elas; é o princípio da interferometria.
- Feixe coerente e incoerente (beamforming). FONTE: no modo coerente, os sinais das antenas são alinhados em fase e somados, formando "feixes lápis" estreitos que podem ser apontados por computador para até 64 direções ao mesmo tempo; no modo incoerente, somam-se as potências e se mantém o campo largo de uma antena (∼1°) (p. 3). CONTEXTO: é como um coral em que todas as vozes entram no mesmo tempo e reforçam umas às outras; o ruído, desalinhado, não se reforça.
- Observação comensal ("de carona"). FONTE: o BLUSE copia o fluxo de dados enquanto o telescópio observa para outros projetos, sem tempo próprio; por isso os alvos são os que "caem" no campo por acaso (p. 3).
- Breakthrough Listen e BLUSE. FONTE: o BLUSE (Breakthrough Listen User Supplied Equipment) é o equipamento do projeto Breakthrough Listen instalado no MeerKAT, patrocinado pela Breakthrough Initiatives (p. 3, 18). CONTEXTO: o Breakthrough Listen, lançado em 2015, é um dos maiores programas de SETI já feitos, com financiamento privado.
- Aglomerado de galáxias. FONTE: centenas a milhares de galáxias, de 10^10 a 10^13 estrelas (p. 2). CONTEXTO: são as maiores estruturas do Universo mantidas pela gravidade; a maior parte da massa é matéria escura, seguida de gás muito quente (dezenas de milhões de graus) que brilha em raios X; as galáxias são uma pequena fração da massa. Fritz Zwicky inferiu a existência de matéria escura em 1933 estudando o aglomerado de Coma.
- Estrelas intra-aglomerado (luz intra-aglomerado). FONTE: população estelar que não pertence a nenhuma galáxia-membro (p. 1); o artigo adota M⋆,ICL = 0,097 M⋆,sat (p. 13). CONTEXTO: são estrelas arrancadas das galáxias por forças de maré em encontros e fusões, que vagam pelo espaço entre elas e formam um brilho difuso muito tênue.
- BCG. FONTE: galáxia mais brilhante do aglomerado, tratada à parte porque fica no centro (p. 13). CONTEXTO: em geral uma elíptica gigante.
- Perfil NFW. FONTE: perfil de densidade de Navarro, Frenk e White (1997), usado para distribuir a massa estelar e calcular a fração coberta pelos feixes (p. 13). CONTEXTO: descreve como a densidade dos halos de matéria escura cai do centro para fora, quase como 1/r perto do centro e 1/r³ longe dele.
- Desvio para o vermelho (redshift, z). FONTE: amostra com z = 0,75–1,6 (p. 3). CONTEXTO: a expansão do Universo estica as ondas durante a viagem; z = 1 significa comprimentos de onda duplicados. Cálculo da redação com a cosmologia do artigo (H0 = 70, Ωm = 0,3): a luz (e o rádio) que chega de z = 0,75 partiu há cerca de 6,6 bilhões de anos; de z = 1,6, há cerca de 9,5 bilhões de anos. A Terra tem cerca de 4,5 bilhões de anos: qualquer sinal desses aglomerados teria sido emitido antes de o Sistema Solar existir. Distância de luminosidade: ≈4,7 Gpc em z = 0,75 e ≈11,8 Gpc em z = 1,6 (cálculo da redação).
- Sinal de banda estreita. FONTE: canais de ∼1 Hz; processos naturais não geram sinais ultraestreitos e extremamente brilhantes (p. 5, 8). CONTEXTO: as fontes naturais de rádio emitem em faixas largas de frequência; concentrar a energia em uma faixa de 1 Hz é marca de tecnologia, como a portadora de uma estação de rádio ou o sinal de uma sonda espacial.
- Deriva Doppler. FONTE: o movimento relativo entre transmissor e receptor (rotação e órbita dos planetas) faz a frequência deslizar; a Terra produz até ∼0,15 Hz s^−1 a 1,1 GHz; a busca cobre ±10 Hz s^−1 (p. 6, 11). CONTEXTO: é o mesmo efeito que muda o tom da sirene de uma ambulância que passa; como a velocidade na linha de visada muda continuamente, a frequência escorrega aos poucos.
- Interferência de rádio (RFI). FONTE: sinais humanos — celular, Wi-Fi, TV, aviões, satélites, eletrônica local, harmônicos de relógio — que dominam as detecções (p. 5, 8). CONTEXTO: o MeerKAT fica numa zona de silêncio de rádio protegida por lei na África do Sul, mas satélites passam sobre qualquer lugar.
- Relação sinal-ruído (S/N). FONTE: limiares de 6 (registro), 10 (análise) e 40 (corte superior) (p. 5–8). CONTEXTO: quantas vezes o sinal se destaca sobre as flutuações aleatórias do ruído.
- Jansky e SEFD. FONTE: sensibilidade de ∼3 Jy (L) e ∼4 Jy (UHF); SEFD ∼400–500 Jy (p. 8). CONTEXTO: o jansky (10^−26 W m^−2 Hz^−1) mede densidade de fluxo de rádio; a SEFD é o "ruído próprio" do sistema expresso como se fosse uma fonte no céu.
- EIRP (potência isotrópica radiada equivalente). FONTE: EIRPmin = 4π dL² Fmin; limite do resumo ≳5×10^28 W; referência de transmissor "classe Arecibo" de 10^13 W (p. 1, 14). CONTEXTO: é a potência que um transmissor precisaria ter se irradiasse igualmente em todas as direções para produzir o fluxo observado; uma antena que concentra o feixe atinge EIRP enorme com potência real muito menor. Comparações (cálculo da redação): 5×10^28 W é 5×10^15 vezes (cinco quatrilhões de vezes) o transmissor de referência da classe Arecibo, e cerca de 130 vezes a luminosidade total do Sol (3,828×10^26 W, valor nominal da IAU) — o que mostra por que só uma civilização do porte de Tipo II seria visível.
- Escala de Kardashev. FONTE: K = log(P)/10 com P em MW; Terra em 0,73; Tipo II em ∼1.500 anos com crescimento de 2% ao ano (p. 1–2); a Fig. 6 marca Tipo I a partir de 10^16 W e Tipo II a partir de 10^26 W. CONTEXTO: Tipo I usa a energia equivalente à que chega a um planeta; Tipo II, a de uma estrela inteira; Tipo III, a de uma galáxia.
- Limite superior estatístico (Poisson, 95%). FONTE: zero detecções → µ95 = −ln(0,05) ≈ 3,00 (p. 14). CONTEXTO: se nada foi visto, ainda é possível que a taxa verdadeira seja pequena mas não nula; com 95% de confiança, o número esperado de detecções não passa de 3; dividindo por quantas estrelas foram vistas, sai a fração máxima.
- CWTFM e taxa de transmissores. FONTE: figuras de mérito para comparar buscas; menor = mais restritivo (p. 14–16).
- Rajadas rápidas de rádio (FRBs). FONTE: transientes extragalácticos brilhantes; FRB 20220610A em z ∼ 1 com 45 Jy ms (p. 8); faróis pulsados poderiam parecer FRBs (p. 16). CONTEXTO: pulsos de rádio de milissegundos, de origem natural ainda debatida; em 2020, uma rajada desse tipo foi ligada a um magnetar (estrela de nêutrons muito magnetizada) da própria Via Láctea.
- Espectro dinâmico ("cascata"). FONTE: Figs. 7 e 8 (tempo × frequência). CONTEXTO: gráfico em que cada linha é um instante e cada coluna uma frequência; um sinal com deriva aparece como uma linha inclinada.
- Z-score robusto. FONTE: medida de quanto uma faixa de frequência foge do comportamento típico, usando mediana e desvio absoluto mediano para não ser enganada pelos próprios outliers (p. 9).
- Efeito Sandage–Loeb. FONTE: deriva lenta do redshift pela evolução da expansão; ∼3×10^−10 Hz s^−1 a 1 GHz, desprezível (p. 10).

---

## 7. Analogias e cenas de abertura

Analogias:
1. Estádio e megafone: procurar uma civilização numa estrela próxima é encostar o ouvido numa pessoa que sussurra; apontar para um aglomerado a bilhões de anos-luz é pôr um microfone diante de um estádio inteiro, de longe: não dá para ouvir conversas, só alguém gritando num megafone virado para nós. O resultado diz que, em dois trilhões de "torcedores", menos de cerca de dois por trilhão gritavam assim naquele momento (o limite vale para megafones dessa potência e apontados para cá).
2. Farol e lâmpada nua (EIRP): uma lâmpada de 100 W vista no foco de um farol parece, para o navio no caminho do feixe, muitíssimo mais forte do que nua; a EIRP mede o "parecer forte" visto de onde estamos, e por isso o limite depende de o feixe estar virado para a Terra.
3. Sirene que desafina (deriva Doppler): o tom da sirene muda ao passar; num planeta que gira e orbita, um transmissor fixo no chão desliza devagar em frequência, como uma rádio cujo dial alguém gira sem parar. Interferência local, presa ao chão junto com o telescópio, não desliza — e é por isso que o primeiro filtro descarta 90,6% das detecções.
4. Carona (observação comensal): o BLUSE é um passageiro que fotografa a paisagem de um ônibus cuja rota outra pessoa escolheu; os aglomerados entraram na janela por acaso.
5. Peneiras sucessivas (funil): seis peneiras de malha cada vez mais fina reduziram 6,3 milhões de grãos a 1.191, e a última, a olho, a zero.
6. Voz em duas salas (CASE 1): se a mesma voz soa ao mesmo tempo em duas salas distantes, vem do alto-falante do prédio, não de alguém numa das salas; um sinal que aparece em pontos do céu muito separados vem de perto (um satélite), não de uma estrela distante.
7. Microfone batido (CASE 2): num coral de 64 microfones, um som que só um deles capta é alguém batendo naquele microfone, não uma voz no palco.
8. Escala de "dois em um trilhão": um trilhão é cerca de 125 vezes a população atual da Terra (cerca de 8 bilhões); o limite equivale a menos de duas pessoas entre 125 planetas cheios de gente.

Cenas de abertura:
1. Noite no Karoo: 64 antenas brancas giram juntas para seguir o alvo de outra equipe; numa sala de servidores, sem que ninguém tenha apontado nada para os aglomerados, um computador copia em silêncio o fluxo de dados e procura, em 61 janelas de 290 segundos, uma nota de rádio pura que nenhuma estrela produz.
2. A viagem do sinal: as ondas que o MeerKAT recolheu desses aglomerados partiram entre cerca de 6,6 e 9,5 bilhões de anos atrás (cálculo com a cosmologia do artigo) — antes de existir a Terra. Se houvesse ali um farol, ele teria sido aceso para ninguém.
3. De duas estrelas a dois trilhões: em 1960, Frank Drake apontou uma antena de 26 m para Tau Ceti e Epsilon Eridani, uma estrela de cada vez; em 2023, em cerca de 4,9 horas de carona, uma equipe cobriu o equivalente a cerca de dois trilhões de estrelas em cada banda — e o silêncio foi o mesmo.

---

## 8. Inventário visual

O PDF tem 8 figuras numeradas (Figures 1 a 8), duas delas nos apêndices A e B; não há esquema, resumo gráfico nem figura de apêndice com outra numeração. As outras imagens do PDF são ícones do ORCID ao lado dos nomes, na p. 1. Tabelas 1 a 5 (p. 7 e 15) não entram como figura. O arXiv também informa 8 figuras. A contagem preliminar de 9 legendas provavelmente incluiu a menção "(see Figure 5)" no corpo do texto (p. 12); não há nona figura.

- Figure 1 (p. 2): "Figure 1. Global energy consumption and the Kardashev scale. Historical data (Ritchie et al. 2020) are well described by an exponential model (solid line). Extrapolating this trend suggests that human civilization would reach Type I (K = 1) in a few centuries, Type II (K = 2) in ∼1500 years, and Type III (K = 3) in ∼2800 years. The dashed line shows the 1% annual growth rate proposed by Kardashev (1964)." → fig01.png
- Figure 2 (p. 4): "Figure 2. Distribution of angular radii for the galaxy cluster sample from Wen & Han (2022), converted from physical r₅₀₀ radii using the angular diameter distance D_A(z_cl). The median angular radius is 1.3 arcmin." → fig02.png
- Figure 3 (p. 4): "Figure 3. Tiling pattern for the galaxy cluster J002432.6+000736 at z = 0.916. The yellow dashed circle indicates the apparent cluster size, defined by the r₅₀₀ radius (subtending ∼ 1′), within which 10 galaxy candidates are identified. The white dashed circles represent the MeerKAT synthesized beams in the UHF band. Note that a 2 km maximum baseline is assumed here solely for visualization purposes to clearly illustrate the tiling geometry; the actual MeerKAT maximum baseline is 8 km. The background optical image is from DES, retrieved via the Astro Data Lab (Fitzpatrick et al. 2014)." → fig03.png
- Figure 4 (p. 6): "Figure 4. Histogram of all detected hit frequencies across the UHF and L-band coverage (black) before applying any RFI criteria. Hatched vertical intervals denote known RFI-contaminated frequencies: orange forward-slashed bars for MeerKAT RFI and blue back-slashed bars for NRAO RFI. To ensure consistency, the RFI highlights are mapped directly to the histogram's frequency bins; any bin containing a known RFI frequency is fully highlighted. The close alignment between the hit distribution and these intervals indicates that a substantial fraction of raw detections arises from persistent narrowband interference, rather than astronomical signals." → fig04.png
- Figure 5 (p. 8): "Figure 5. Flowchart of the RFI-mitigation pipeline applied in this work. Starting from all detected hits, successive filters remove zero-drift-rate events, hits outside 10 < S/N < 40, signals in known RFI bands, outliers in robust Z-score, and events inconsistent across multiple beams. The remaining hits undergo visual inspection. No technosignature candidates were identified." → fig05.png
- Figure 6 (p. 17): "Figure 6. Transmitter-rate limits from this work (red star) compared with previous narrowband SETI surveys. The two horizontal segments (L- and UHF-band) each span EIRP_min–EIRP_max for the least sensitive target in that band; the upper bound reflects an S/N>40 cut used for RFI rejection, above which our sensitivity to bright transmitters is reduced. This EIRP_max threshold is target-dependent, ranging from ∼ 3 × 10²⁸ to ∼ 2 × 10²⁹ W across our full sample (Table 1 for UHF, Table 2 for L)." → fig06.png (é a imagem de destaque do post do Astrobiology.com)
- Figure 7 (p. 19, apêndice A): "Figure 7. Schematic figure illustrating the multi-beam RFI-mitigation process for CASE 1. Top left: Relative sky positions of the hits sharing the same spectral feature, with respect to the pointing center. Most lie within the beam containing the detection, but one matching hit (upper left) falls well outside three times the synthesized beam FWHM (3 θ_syn, dashed circle; note that the full primary field of view is much larger) and is offset in frequency by more than our 1 Hz matching tolerance. This spatial and spectral mismatch alone is sufficient to classify the event as RFI; the per-antenna consistency check of CASE 2 is not required here. Top middle: Antenna positions, with the antennas shown at right highlighted. Right: Dynamic spectra for those individual antennas. Bottom: Dynamic spectrum of the hit, showing a drifting narrowband feature near 647.223 MHz." → fig07.png
- Figure 8 (p. 20, apêndice B): "Figure 8. Same as Fig. 7, but for CASE 2, in which the signal appears within the nominal beam but is detected only by a subset of antennas. The dynamic spectrum shows a narrow drifting feature; this event is classified as RFI because of its inconsistent appearance across antennas." → fig08.png

Crédito de todas: "Crédito: Uno et al. (2026), The Astronomical Journal (aceito), arXiv:2612.01554 · CC BY 4.0". A imagem de fundo da Figure 3 é do DES (via Astro Data Lab), já incorporada à figura do artigo.
