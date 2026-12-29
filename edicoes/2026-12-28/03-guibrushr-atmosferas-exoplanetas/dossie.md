# Dossiê — GUIBRUSHR: uma ferramenta única para ler atmosferas de exoplanetas em alta e baixa resolução

Fonte: Amadori, F., Giacobbe, P., Brogi, M., et al. (16 autores) (2026). "GUIBRUSHR - A comprehensive tool to characterize exoplanet atmospheres at different spectroscopic resolutions and with a multi-instrument approach". arXiv:2612.40685v1 [astro-ph.EP], enviado em 24 de dezembro de 2026 (quinta-feira, 09:46:05 UTC); o campo Comments do registro diz "29 pages, 14 figures, 5 tables. Published in the Open Journal of Astrophysics". Áreas: astro-ph.EP (principal) e astro-ph.IM. Licença da versão do arXiv: CC BY 4.0. DOI do arXiv: 10.48550/arXiv.2612.40685 (o registro marca "DOI via DataCite (pending registration)"). Não há campo Journal-ref nem DOI de revista no registro; uma consulta ao Crossref em 29 de dezembro de 2026 (por título e no prefixo 10.33232 do Open Journal of Astrophysics) não encontrou DOI da revista. O cabeçalho do PDF diz "Version December 25, 2026" e "Preprint typeset using LaTeX style openjournal v. 09/06/15". A última página diz que o artigo foi composto no modelo LaTeX do Open Journal of Astrophysics, "a journal which provides fast and easy peer review for new papers in the astro-ph section of the arXiv" (p. 29).

Estágio para a redação: publicado no Open Journal of Astrophysics segundo o registro do arXiv; texto lido é a versão do arXiv; sem volume, páginas nem DOI de revista localizados. Escrever "segundo o registro do arXiv".

Natureza do trabalho: artigo de software e método (descrição de uma ferramenta) com validação por reanálise de dados públicos já publicados (IGRINS/Gemini South e JWST/NIRSpec do planeta WASP-77Ab). Não há observação nova nem descoberta nova: os resultados sobre o planeta replicam, com a ferramenta nova, análises já publicadas por Line et al. (2021), August et al. (2023) e Smith et al. (2024).

---

## 1. Fato central em uma frase

Uma equipe de 16 pesquisadores, liderada por Francesco Amadori e Paolo Giacobbe (contribuição igual) no Observatório Astrofísico de Turim (INAF), na Itália, apresentou em 24 de dezembro de 2026 o GUIBRUSHR (Graphic User Interface for Bayesian Retrieval Using Spectroscopy at High Resolution), um programa gratuito em Python, com interface gráfica e banco de dados local, que reúne num só ambiente toda a cadeia de análise de atmosferas de exoplanetas — da limpeza da contaminação da atmosfera terrestre em espectros de alta resolução feitos em solo, passando pela correlação cruzada que revela moléculas, até a recuperação bayesiana que combina esses dados com espectros de baixa resolução de telescópios espaciais como o JWST — e o validou reproduzindo, para o Júpiter quente WASP-77Ab, as abundâncias de água e monóxido de carbono, a razão carbono/oxigênio e a metalicidade já publicadas; segundo os autores, "to our knowledge", é a primeira ferramenta a juntar remoção telúrica, correlação cruzada e recuperação bayesiana em múltiplas resoluções numa única interface gráfica apoiada num banco de dados local (p. 2).

---

## 2. Inventário de dados (na ordem das seções; página do PDF, que coincide com a numeração impressa)

### Cabeçalho, autoria e afiliações (p. 1)

- Autores, na ordem: Francesco Amadori (1, 2), Paolo Giacobbe (1), Matteo Brogi (2, 1), Patricio E. Cubillos (3, 1), Alessia di Paola (1, 2), Mario Basilicata (4), Federico Biassoni (4), Aldo Stefano Bonomo (1), Francesco Borsa (4), Mattia Claudio D'Arpa (5), Gloria Guilluy (1), Michael R. Line (6), Monica Rainer (4), Peter C. B. Smith (6), Alessandro Sozzetti (1) e Tiziano Zingales (7, 8).
- Amadori e Giacobbe têm o símbolo "These authors contributed equally to this work" (p. 1).
- Afiliações: (1) INAF – Osservatorio Astrofisico di Torino, Pino Torinese, Itália; (2) Dipartimento di Fisica, Università degli Studi di Torino, Itália; (3) Space Research Institute, Austrian Academy of Sciences, Graz, Áustria; (4) INAF – Osservatorio Astronomico di Brera, Merate, Itália; (5) INAF – Osservatorio Astronomico di Palermo, Itália; (6) School of Earth and Space Exploration, Arizona State University, Tempe, EUA; (7) Dipartimento di Fisica e Astronomia, Università di Padova, Itália; (8) INAF – Osservatorio Astronomico di Padova, Itália.
- Na seção de contato (p. 20): Francesco Amadori é descrito como "main developer and co-creator of the tool"; Paolo Giacobbe como "creator of the project".
- Palavras-chave (Subject headings): Exoplanet atmospheres characterization, Exoplanet atmospheric composition, Spectroscopy, High resolution spectroscopy, Low resolution spectroscopy, Python (p. 1).

### Resumo (p. 1)

- A composição das atmosferas de exoplanetas traz pistas sobre formação, evolução e habitabilidade potencial.
- Espectroscopia de alta resolução (HR) em solo, com espectrógrafos échelle ópticos e de infravermelho próximo, e espectrofotometria de baixa resolução (LR) no espaço dão informações complementares "thanks to their sensitivity to different atmospheric depths".
- A caracterização exige várias ferramentas numéricas separadas: pipelines de processamento espectral para contaminação telúrica e estelar nos dados HR, códigos de transferência radiativa e métodos de inferência bayesiana.
- "retrieval frameworks that account for the different spectral content and analysis steps of space- and ground-based observations are still scarce."
- GUIBRUSHR: ferramenta modular que unifica análise de dados e recuperações atmosféricas, incluindo etapas específicas de HR como remoção de linhas telúricas e análise da função de correlação cruzada; arquitetura modular para facilitar a extensão a instrumentos atuais e futuros "such as ANDES@ELT and ARIEL" (exemplos, não lista fechada).

### 1. Introdução (pp. 1–4)

- Detecções pioneiras de atmosferas com o Spitzer e o Telescópio Espacial Hubble (HST); recuperação atmosférica ("atmospheric retrieval") definida como "the inverse-modeling technique that combines radiative transfer calculations with Bayesian inference to constrain atmospheric properties from observed spectra", hoje a abordagem padrão (p. 1).
- A maioria dos códigos de recuperação foi feita para dados espaciais de baixa resolução. Dois públicos, petitRADTRANS (Nasedkin et al. 2024) e POSEIDON (MacDonald & Madhusudhan 2017; Wang et al. 2025), também fazem recuperações em dados HR; os dados HR de solo exigem processamento prévio dedicado, normalmente com códigos separados (p. 1).
- Afirmação de prioridade, com ressalva: "To our knowledge, GUIBRUSHR is the first tool to combine telluric removal, cross-correlation analysis, and multi-resolution Bayesian retrieval within a single graphical interface backed by a local database" (p. 2).
- Licença do software: GNU General Public License v3.0; manual em atualização contínua no GitLab do INAF (p. 2).
- Definições: HR é R > 25000 (p. 2); LR é R < 4 000 (p. 2); poder de resolução R = λ/Δλ.
- Exemplos de espectrógrafos échelle HR (lista introduzida por "e.g."): IGRINS, Giano-b, CRIRES+, CARMENES, NIRPS (p. 2).
- Espécies atmosféricas produzem "thousands to billions of narrow absorption lines" que se misturam (p. 2).
- Em HR os núcleos das linhas são resolvidos; isso importa para absorvedores secundários (gases-traço como NH3, HCN ou H2S), que de outro modo ficam escondidos nas feições misturadas de espécies primárias (H2O e CO) (p. 2).
- Os núcleos das linhas se formam a pressões menores que as asas e o contínuo; como os espectros HR são normalizados pelo contínuo, a HR é mais sensível às camadas altas e "may, in principle, detect molecular signatures even when clouds obscure the lower atmospheric regions" (p. 2).
- Preço: os espectros HR de solo são dominados pela atmosfera da Terra e pela estrela, cujas marcas são "orders of magnitude stronger than the planetary signal" (p. 2). O sinal do planeta é separado das contribuições quase estacionárias por correlação cruzada, graças ao desvio Doppler do movimento orbital (Brogi et al. 2012; de Kok et al. 2013; Giacobbe et al. 2021). Linhas individuais não são visíveis a olho porque as assinaturas planetárias são "typically several times weaker than the combined noise" (p. 2).
- O processamento HR (remoção telúrica por PCA, mascaramento, normalização do contínuo) remove a informação de fluxo absoluto; a HR sozinha "generally lacks an absolute continuum anchor", mas o contraste núcleo-contínuo, o contraste entre linhas e a forma da parte resolvida de cada linha restringem abundâncias relativas e absolutas (Brogi & Line 2019), de modo análogo à determinação de abundâncias estelares (Gray 2005) (p. 2).
- LR espacial, sobretudo JWST: razão sinal-ruído muito maior por canal, livre de absorção telúrica e de "airglow"; preserva o nível do contínuo planetário relativo à estrela, que restringe a opacidade de nuvens e a inclinação espectral geral (August et al. 2023); mas dificulta separar bandas sobrepostas (p. 2).
- HR já detectou muitas espécies atômicas e moleculares em Júpiteres ultraquentes e traçou absorção até a alta atmosfera (Prinoth et al. 2022; Pelletier et al. 2023; Maguire et al. 2023) (p. 2).
- Combinação HR+LR identificada cedo como estratégia poderosa (Brogi et al. 2017): HR quebra as degenerescências de abundância das recuperações LR; LR retém o nível do contínuo perdido na normalização HR; ambos restringem abundâncias absolutas (p. 2).
- Para WASP-77Ab, os dados IGRINS sozinhos dão incertezas na abundância de H2O e na metalicidade "comparable to or smaller than those from the NIRSpec data alone (Tables 2 and 3)" (p. 2).
- Demonstração anterior: Gandhi et al. (2019), código HyDRA-H, aplicado ao Júpiter quente HD 209458b, ajustando conjuntamente HST/WFC3, fotometria Spitzer/IRAC e CRIRES/VLT a 2,3 µm, com restrições mais apertadas que cada conjunto sozinho (p. 2). Smith et al. (2024) combinaram IGRINS e JWST/NIRSpec para WASP-77Ab (pp. 2 e 4).
- Problema prático: os códigos HR atuais em geral supõem que a análise prévia (remoção telúrica, mascaramento) foi feita fora; isso complica a consistência entre o processamento dos dados e o do modelo (por exemplo, aplicar a mesma matriz de PCA ao espectro sintético), o manejo de produtos intermediários e a reprodutibilidade (p. 4).
- Estrutura: seções 2 a 7 descrevem a ferramenta; seção 8 valida com WASP-77Ab (IGRINS/Gemini South, Line et al. 2021; JWST/NIRSpec, August et al. 2023) em três configurações (HR, LR e HR+LR), comparando com Line et al. (2021), August et al. (2023) e Smith et al. (2024); a Tabela 5 (apêndice B) traz todos os parâmetros das cinco recuperações (p. 4).

### 2. Visão geral (pp. 4–6)

- Alvo: atmosferas de exoplanetas em trânsito, por espectroscopia de transmissão (trânsito) e de emissão (eclipse) (p. 4).
- Funções: remoção telúrica e estelar de espectros HR de solo; correlação cruzada para detectar moléculas; modelagem direta de espectros em alta e baixa resolução; recuperações bayesianas; geração de dados sintéticos ou simulados (p. 4).
- Pacote Python com muitos submódulos; interface gráfica em tkinter (Lundh 1999); compatível com Python 3.10 e acima; todos os dados ficam num banco SQLite3 local (p. 4).
- Abas da interface (legenda da Fig. 1, p. 3): General configuration; Run Retrievals; Retrieval Analysis and Cross Correlation; Telluric Removal; Forward Model; Cross Correlation Night-Forward; Create simulated HR data; DB and Data Interactions.

2.1 Dados e fluxo em HR (pp. 4–6)
- Pipeline de redução próprio, o Data Reduction Tool (Amadori & Giacobbe 2026a), hoje compatível com Giano-b, HARPS-N, ESPRESSO e CRIRES+; mas o GUIBRUSHR aceita espectros reduzidos de qualquer espectrógrafo e banda no formato de entrada (p. 4). Os espectros IGRINS da seção 8 estão publicamente disponíveis em forma reduzida (Smith et al. 2024) e foram apenas convertidos (p. 4).
- Entrada: espectros já com extração instrumental padrão (bias, flat, traçado de ordens, alinhamento, calibração em comprimento de onda); correção de blaze, normalização do contínuo e remoção telúrica/estelar são feitas pelo GUIBRUSHR (p. 4).
- Por noite: quatro entradas obrigatórias e uma opcional — cubo de fluxo F (n_ord × n_φ × n_pix), solução de comprimento de onda (2D ou 3D), efemérides (fase orbital φ, correção baricêntrica v_bary, tempos em HJD e BJD_TDB; os HJD não são usados hoje), lista de ordens válidas; opcional: S/N por ordem para dados sintéticos (p. 4).
- Fluxo típico em cinco passos: (1) remoção telúrica por PCA em cada ordem; (2) modelagem direta (modelos servem de modelos-molde para a correlação); (3) correlação cruzada no espaço V_rest–K_p; (4) otimização iterativa do número de componentes PCA e da seleção de ordens (Basilicata et al. 2025; Spring e Birkby, em preparação); (5) recuperação bayesiana com modelo baseado em petitRADTRANS (Mollière et al. 2019; Blain et al. 2024), verossimilhança de Brogi & Line (2019) e Gibson et al. (2020), amostragem por DE-MCMC (Braak 2006; Eastman et al. 2013), parametrizando abundâncias (VMRs), perfil T–P, pressão do topo das nuvens e velocidades orbital e rotacional (pp. 4–5).
- Dados de noites e espectrógrafos diferentes podem ser analisados juntos; cada noite tem sua própria remoção telúrica e reprocessamento PCA; o modelo é convolvido com a função de espalhamento de linha (LSF) de cada instrumento, uma gaussiana fixada pelo R, o que exige R conhecido e perfil instrumental aproximadamente gaussiano de largura constante; não são necessários parâmetros de deslocamento de fluxo entre instrumentos (pp. 5–6). A recuperação pode incluir fator de escala do ruído β_HR por noite, fator de escala do modelo por noite ou instrumento e deslocamento de velocidade ΔV_sys para noites adicionais do mesmo instrumento (p. 6).

2.2 Dados e fluxo em LR (p. 6)
- Dados LR chegam já reduzidos (calibração, extração das curvas de luz espectroscópicas, correção de sistemáticas, ajuste da profundidade de trânsito ou eclipse por canal), com pipelines consagrados para HST e JWST (Tsiaras et al. 2016; Bell et al. 2022). Entrada: um dicionário Python com comprimentos de onda centrais, larguras dos canais, profundidades e incertezas.
- Transmissão: δ(λ) = (Rp/Rs)²; espectro armazenado F_obs,trans(λ) = 1 − (Rp/Rs)² (Eq. 1).
- Emissão: F_obs,emis(λ) = (Fs + Fp)/Fs = 1 + Fp/Fs (Eq. 2); Fp/Fs é a profundidade do eclipse secundário.
- Recuperações HR+LR: as contribuições de log-verossimilhança de cada conjunto são somadas (p. 6).

### 3. Remoção telúrica (pp. 6–7)

- Método atual: análise de componentes principais (PCA; Pearson 1901; Hotelling 1933), amplamente usado (de Kok et al. 2013; Giacobbe et al. 2021), "although every group adopts slightly different recipes" (p. 6).
- Mascaramento em seis passos sobre a matriz de cada ordem (comprimento de onda × fase):
  1. Correção de transmissão: cada espectro dividido pela mediana de seus 50 pixels mais brilhantes; fluxo fica entre 0 e 1.
  2. Primeira máscara: canais com fluxo abaixo de F_TH (padrão F_TH = 0.3) (Eq. 3).
  3. Correção de blaze: espectro médio dividido em 40 janelas; mediana dos dez maiores valores em cada uma; ajuste de uma gaussiana assimétrica.
  4. Segunda máscara (contaminação telúrica e estelar): canais com fluxo normalizado abaixo de F_cutoff (padrão 0.8) (Eq. 4). "In our tests, we found no significant variations in the recovered detection significances for Fcutoff within the range [0.75, 0.85]" (p. 6); o valor ótimo depende da faixa de massa de ar, do vapor d'água precipitável e da configuração espectral. Canais nos núcleos de linhas telúricas saturadas trazem muito ruído de fótons e pouco sinal (p. 7).
  5. Terceira máscara (variabilidade com a fase): dupla normalização; canais com desvio-padrão acima de σ_factor vezes a mediana são marcados; padrão σ_factor = 3 (Eq. 5).
  6. Máscara combinada: OU lógico das três.
- PCA (segue Giacobbe et al. 2021): logaritmo de base 10 da matriz (a dependência da absorção telúrica com a massa de ar é exponencial); subtração da média de cada canal (sempre) e, opcionalmente, do espectro médio de cada fase (remove a maior parte das feições estelares); decomposição em componentes ortogonais ordenados por variância; os de maior variância são dominados por telúricas e estrela, "while the planetary signal remains comparatively stationary"; reconstrução com os primeiros N_PCA componentes e subtração (subtrair em log equivale a dividir no espaço linear, nota 3) (p. 7).
- N_PCA: poucos deixam resíduos; muitos removem parte do sinal planetário. Opções: número fixo ou algoritmo automático "tangent method" por ordem, baseado na primeira e segunda derivadas normalizadas da curva σ_n, com limiar −τ_tangent e valor de recurso (p. 7). "visual confirmation of successful detrending is ultimately left to the user" (p. 7). A matriz PCA reconstruída é guardada em FITS para uso na verossimilhança (p. 7).

### 4. Modelagem direta (pp. 7–10)

- Código principal: petitRADTRANS v3.0 (Mollière et al. 2019; Blain et al. 2024). A validação do artigo se concentra no modo de emissão (p. 7).
- Atmosfera em camadas igualmente espaçadas em log10 P; padrão de 100 camadas de log10 P = −9 a 2 bar (p. 7).
- 4.1 Opacidades (p. 8): HR usa só o modo linha a linha; LR aceita linha a linha e k correlacionado.
  - Linha a linha: opacidades HR do petitRADTRANS em R = 10^6; fator de amostragem que pega um ponto a cada n; fator 4 dá R ~ 2.5 × 10^5, "adequate for instruments with R ≲ 100 000 such as IGRINS or CRIRES+". Os autores avisam: "We stress that this operation is an approximation" — a grade é subamostrada, não integrada, e núcleos de linhas ou transições fracas podem ser perdidos; a aproximação é segura se a resolução amostrada ficar bem acima da instrumental (p. 8). Para dados LR em modo linha a linha, o modelo é calculado em alta resolução e depois integrado em janelas retangulares com a função bin_spectrum do PyratBay (Cubillos & Blecic 2021) (p. 8).
  - k correlacionado (Goody et al. 1989; Lacis & Oinas 1991): opacidades de cada canal reordenadas numa distribuição cumulativa suave; quadratura gaussiana com "typically 8–16 per bin" pontos; supõe que a ordenação das opacidades se mantém correlacionada entre camadas; tabelas do petitRADTRANS tipicamente em R = 1000 (outras, como R = 5000, podem ser usadas) (p. 8).
  - Listas de linhas: HITEMP (Rothman et al. 2010) e ExoMol (Polyansky et al. 2018; Yurchenko et al. 2020; Hargreaves et al. 2020; Coles et al. 2019; Harris et al. 2006; Azzam et al. 2016) (p. 8).
  - Nuvens e aerossóis (do módulo do petitRADTRANS): nuvem cinza com topo log10 Pc; espalhamento em lei de potência κ(λ) = κ0 (λ/λ0)^γ com λ0 = 0.35 µm; Rayleigh escalado por fator de névoa; nuvens de condensados com seções de choque de Mie (f_sed, Kzz, σ_g; Ackerman & Marley 2001); fração de nuvem c_f, F = c_f F_cloudy + (1 − c_f) F_clear; e a opacidade analítica de condensado de Welbanks et al. (2024), feição gaussiana assimétrica (Eq. 6) (pp. 8–9).
- 4.2 Espectros estelares de referência (p. 9): Planck (HR e LR); Phoenix HR (biblioteca PHOENIX, Husser et al. 2013), alargado por rotação com perfil de Gray (2005, cap. 18) a partir do v sin i, convolvido com a LSF e deslocado pela velocidade radial da estrela em cada exposição (HR e LR); Phoenix LR (só LR). Erros no espectro estelar se propagam para as razões linha/contínuo e daí para as abundâncias (p. 9).
- 4.3 Perfis pressão–temperatura (pp. 9–10): cinco opções — isotérmico (1 parâmetro; em emissão "produces no spectral features, so this option should not be used for emission observations"); Madhusudhan & Seager (2009), seis parâmetros (log10 P1, P2, P3, α1, α2, T0); Guillot (2010; Line et al. 2013), quatro parâmetros (κ_IR, γ, T_int, T_eq); isotérmico duplo, quatro parâmetros; spline de quatro nós (Smith et al. 2024), seis parâmetros livres, com curvas de Bézier, capaz de representar inversões térmicas.
- 4.4 Química (p. 10): química livre (cada log10 VMR livre e constante com a altura; fundo de H2 e He com X_H2 = 0.855 e X_He = 0.145, derivados de log ε_He = 10.93 na escala log ε_H = 12, n_He/n_H = 10^−1.07 ≃ 0.085, n_He/n_H2 ≃ 0.170); química de equilíbrio por minimização da energia livre de Gibbs com o pacote chemcat (Cubillos et al. 2026), parametrizada por [M/H] e C/O, com abundâncias solares de Asplund et al. (2021) e C/O imposto ajustando só o carbono; e equilíbrio com abundâncias elementares ("Hybrid" na interface: [O/H], [C/H], [N/H]…).

### 5. Correlação cruzada (pp. 10–11)

- CCF entre a matriz corrigida das telúricas e o modelo-molde deslocado por Doppler numa grade de velocidades; correlação de Pearson padrão ou ponderada (Nortmann et al. 2025), com incertezas por pixel estimadas dos próprios dados (Eq. 7, produto externo de um termo por canal e um termo por exposição); CCF por ordem (Eq. 8) somada sobre as ordens (Eq. 9) (pp. 10–11).
- A variação da velocidade radial do planeta durante cada exposição não é modelada; para os dados IGRINS, ela vale 0.7–1.4 km s^−1 nos 140 s de cada quadro AB (Smith et al. 2024), contra uma FWHM instrumental de "about 6.7 km s^−1 at R ≈ 45 000" (p. 11).
- Opções: órbitas excêntricas, correção da sombra Doppler em trânsitos (Rainer et al. 2021; Cegla et al. 2016), máscaras de faixas de velocidade ou de fase (p. 11).
- Mapa 2D (velocidade × fase) em que o planeta aparece como trilha inclinada; noites e instrumentos combinados concatenando as séries por fase (p. 11).
- Significância: CCFs somadas no referencial do planeta numa grade de K_p e v_sys; S/N = pico dividido pelo desvio-padrão do mapa longe do sinal (tipicamente a 25–75 km s^−1 do melhor v_sys); filtro passa-alta opcional (média móvel de 40 amostras, 40 km s^−1 para passo de 1 km s^−1) que "was not applied to the CCF maps shown in Section 8" (p. 11). O filtro não afeta a recuperação (p. 11).

### 6. Amostrador bayesiano (pp. 11–13)

- Versão própria, paralelizada, do algoritmo EXOFAST (Eastman et al. 2013), baseada em DE-MCMC (Braak 2006): várias cadeias que aprendem umas com as outras; a proposta de cada cadeia vem da diferença entre duas outras escolhidas ao acaso (p. 11).
- Número de parâmetros livres em recuperações atmosféricas "can easily exceed 10–15" (p. 11). Amostragem aninhada (Skilling 2006; Feroz et al. 2009) é alternativa poderosa, sobretudo para estimar a evidência bayesiana; "a systematic benchmark against modern nested samplers is beyond the scope of this work" (p. 11).
- Padrão: duas cadeias por parâmetro livre, cada uma num núcleo de CPU (p. 11).
- A cada passo: espectro pelo petitRADTRANS; convolução instrumental e rotacional (HR); passagem pelo mesmo filtro PCA dos dados (HR); verossimilhança (pp. 11–12).
- 6.1 Convolução (p. 12): LSF gaussiana com HWHM = c/(2R) (para IGRINS, R ≈ 45 000, HWHM ≈ 3.3 km s^−1); núcleo tabelado em ±30 km s^−1 com passo de 0.1 km s^−1 (601 pontos); modelo em grade de R_model constante (δv ≃ 1.2 km s^−1 para R_model = 2.5 × 10^5); núcleo reamostrado em 321 pontos; descarte de 160 pixels de borda. Rotação de corpo rígido (Boucher et al. 2023): em emissão, perfil semielíptico K(v) ∝ √(1 − (v/v_eq)²) (Eq. 10), sem escurecimento de limbo; em transmissão, anel atmosférico até z = 5H, H = k_B T_eq/(μ m_H g) (Eq. 11), com parâmetro f_rot de assimetria entre terminadores. Parâmetro omegad amostrado em log10 de ω em d^−1.
- 6.2 Pré-processamento do modelo por PCA (pp. 12–13): o mesmo filtro que distorce o sinal planetário nos dados é aplicado ao modelo a cada passo (Brogi & Line 2019; Gibson et al. 2020); modo "hard" (padrão, injeção do modelo na reconstrução PCA, Eqs. 12–16) e modo "soft" (sem PCA, só para dados sintéticos sem contaminação). "Real ground-based data, whose residuals come from the PCA filtering, require the hard mode" (p. 13).
- 6.3 Verossimilhanças (p. 13): HR (Eq. 17) com fator de escala espectral SF (amostrado em log10) e β_HR por noite; LR (Eq. 18) com β_LR por instrumento e incerteza superior ou inferior conforme o sinal do resíduo; total log L_TOT = log L_HR + log L_LR (Eq. 19), "which assumes that the HR and LR datasets are statistically independent, as expected when they are obtained with different instruments at different epochs" (p. 13).

### 7. Geração de dados HR (pp. 13–14)

- Modo simulação: fases reais embaralhadas para remover correlações temporais (p. 14).
- Modo sintético: sinal planetário do próprio GUIBRUSHR, deslocado por Doppler; espectro estelar PHOENIX (Teff, gravidade, metalicidade); espectro telúrico pelo ESO SkyCalc a cada fase (massa de ar e vapor d'água precipitável) ou por grade pré-calculada escalada pela lei de Beer-Lambert, com série temporal de vapor d'água gerada por processo autorregressivo AR(1); S_syn = T_λ · F_cont · S_⋆,norm · S_planet + ε (Eq. 20), com ruído de fótons escalável ou tirado de observações reais (p. 14).

### 8. Validação com WASP-77Ab (pp. 14–19)

Alvo (p. 14 e Tabela 1, p. 15)
- "WASP-77Ab is a tidally locked transiting hot Jupiter orbiting a G8V star (Maxted et al. 2013)". T_eq = 1715 K (Cortés-Zuleta et al. 2020).
- O mesmo conjunto IGRINS já serviu de teste para o módulo HR do POSEIDON (Wang et al. 2025) e para o pipeline independente de Bazinet et al. (2024), e foi combinado ao espectro do NIRSpec por Smith et al. (2024) (p. 14).
- Tabela 1 (p. 15). Planeta: raio 1.21 R_J (Maxted et al. 2013); massa 1.76 M_J (Bonomo et al. 2017); gravidade superficial 2979.6 cm s^−2 (derivada); T de equilíbrio 1715 K (Cortés-Zuleta et al. 2020). Estrela: raio 0.955 R_⊙, massa 1.002 M_⊙, T efetiva 5500 K, v_sys 1.6845 km/s (todos Maxted et al. 2013). Órbita: T0 = 2458693.870688 BJD_TDB e período 1.360028949 dias (Kokori et al. 2023); K_p 192.08 km/s (derivado); K_s 0.322 km/s (derivado).

8.1 Alta resolução (pp. 15–17)
- Comparação com Line et al. (2021) e Smith et al. (2024). Smith et al. usaram três noites IGRINS (uma antes do eclipse, duas depois); as pós-eclipse deram resultados mais fracos; por consistência com Line et al. (2021), só a noite pré-eclipse é usada (p. 15).
- Observação: lado diurno de WASP-77Ab numa única sequência contínua de 4.7 h em 14 de dezembro de 2020 com o IGRINS (Immersion GRating INfrared Spectrometer; Park et al. 2014; Mace et al. 2016) no Observatório Gemini South, Cerro Pachón, Chile; 79 espectros; fases de 0.32 a 0.47 (φ = 0 é o trânsito, φ = 0.5 o eclipse secundário) (p. 15).
- Remoção telúrica com PCA e as três máscaras nos valores padrão (F_TH = 0.3, F_cutoff = 0.8, σ_factor = 3); blaze ajustado e removido; subtração opcional do espectro médio ativada; número fixo de 4 componentes PCA em todas as ordens, guiado por testes preliminares com o método da tangente, que deram valores "consistently close to 4" (p. 15). Os mapas CCF confirmam ausência de resíduos telúricos significativos; restam pequenos resíduos estelares de CO, mascaráveis no espaço de velocidade (p. 15).
- Ordem 40 da Fig. 3 (noite de 2020-12-14): 760 canais mascarados de 1848 (legenda da Fig. 3, p. 5). Eixo da figura: cerca de 1488 a 1507 nm.

8.1.1 Correlação cruzada (p. 15 e Fig. 4, p. 14)
- Três modelos-molde com os mesmos parâmetros: química de equilíbrio, metalicidade subsolar [M/H]_⊙ = −0.5, C/O = 0.59 (log(C/O) = −0.229), perfil isotérmico duplo não invertido (T_bot = 2000 K em log10 P_bot = −1.0; T_top = 1100 K em log10 P_top = −4.0), grade padrão de 100 camadas de log10 P = −9 a 2; fundo VMR(H2) = 0.858 e VMR(He) = 0.141. Modelo 1: só H2O (VMR = 9.529 × 10^−5); Modelo 2: só CO (VMR = 1.530 × 10^−4); Modelo 3: os dois (p. 15; legenda da Fig. 4).
- "These atmospheric parameters were set manually, as generic templates for the detection of H2O and CO … and are not the outcome of an independent fit to the data" (p. 15). As VMRs da legenda da Fig. 4 "are not independently fitted" (p. 15).
- Máscara aplicada em −10 < v_rad < 20 km s^−1 (painel superior direito da Fig. 4 — na figura recortada, a faixa mascarada aparece no painel superior central), para ilustrar o mascaramento de resíduos telúricos (estacionários perto de 0 km/s) e estelares (governados pelas velocidades baricêntrica e sistêmica; v_sys de WASP-77Ab é só 1.6845 km s^−1). O intervalo é "deliberately asymmetric around zero" (p. 15). Ver item 9 sobre a posição do painel.
- S/N dos picos (Fig. 4 e p. 17): 9.4 (só H2O), 7.8 (só CO), 9.5 (H2O e CO).

8.1.2 Recuperação HR (pp. 15–17; Tabela 2, p. 17)
- Química livre; perfil T–P de seis parâmetros de Madhusudhan & Seager (2009); 100 camadas de log10 P = −7 a 2 bar (mais estreito que o padrão; comparável ao intervalo de −6 a 2.5 de Line et al. 2021, também usado por Smith et al. 2024) (pp. 15–16).
- Funções de contribuição do melhor modelo da recuperação combinada: camadas acima de 10^−6 bar respondem por no máximo 4% da contribuição em qualquer comprimento de onda do modelo HR e no máximo 0.3% em qualquer canal do NIRSpec; a camada do topo, a 10^−7 bar, no máximo 0.1% e 0.01% (p. 16).
- Moléculas: CO (HITEMP, abundâncias naturais; Rothman et al. 2010) e H2O (Polyansky et al. 2018), mais CH4 (Hargreaves et al. 2020), NH3 (Coles et al. 2019), HCN (Harris et al. 2006) e H2S (Azzam et al. 2016) (p. 16).
- Rotação: P_orb = 1.36 d e R_p = 1.21 R_J dão ω = 2π/P_orb ≈ 4.62 d^−1, ω_log ≈ 0.665, ω ≈ 5.35 × 10^−5 s^−1, v_eq = ωR_p ≈ 4.6 km s^−1 (Eq. 21); largura total 2v_eq ≈ 9.2 km s^−1, "comparable to, and slightly larger than, the IGRINS instrumental FWHM at R ≈ 45 000 (≈ 6.6 km s^−1)": a rotação "is therefore a leading-order effect to be modeled explicitly" (p. 16). Na Tabela 5, log10(ω_rot) = 0.66 fixo.
- "The HR retrieval yielded results consistent with the literature, as summarized in Table 2" (p. 16).
- Tabela 2 (GUIBRUSHR | Line et al. 2021 | Smith et al. 2024), mediana com percentis 16–84; "<" = limite superior no percentil 95 (convenção explicada na Tabela 5):
  - K_p (km/s): 192.80 +1.08/−1.08 | 190.7 +3.6/−3.4 | 190.84 +0.85/−0.85
  - RV offset (km/s): −7.29 +0.69/−0.67 | −7.7 +5.3/−5.4 | −5.27 +0.51/−0.53
  - log(SF): 0.25 +0.14/−0.12 | −0.17 +0.21/−0.11 | 0.15 +0.52/−0.33
  - log10(vmr CH4): < −6.22 | −9.3 +1.8/−1.7 | < −5.97
  - log10(vmr CO): −3.64 +0.23/−0.22 | −3.77 +0.18/−0.16 | −3.81 +0.19/−0.17
  - log10(vmr H2O): −3.85 +0.13/−0.12 | −3.93 +0.10/−0.09 | −3.97 +0.11/−0.11
  - log10(vmr H2S): < −4.13 | −8.2 +2.4/−2.4 | < −4.45
  - log10(vmr HCN): < −5.66 | −9.0 +2.0/−1.9 | < −5.69
  - log10(vmr NH3): < −6.24 | −9.0 +1.9/−2.0 | < −5.88
  - C/O: 0.62 +0.09/−0.10 | 0.59 +0.08/−0.08 | 0.59 +0.07/−0.07
  - [(C + O)/H]_⊙: −0.34 +0.20/−0.18 | −0.48 +0.13/−0.13 | −0.53 +0.16/−0.13
- Abundâncias, C/O e metalicidade "fully compatible" com Line et al. (2021) e Smith et al. (2024) (p. 17).
- Correlação cruzada do melhor modelo recuperado com os dados IGRINS: S/N de pico 11.5, maior que o 9.5 do Modelo 3 (p. 17). Os S/N de 9.4 e 7.8 dos modelos de uma espécie "are not directly comparable" (p. 17).
- Moldes com dez vezes a metalicidade solar ([M/H] = 1.0, C/O = 0.55) dão S/N maior que os subsolares: 10.7 (H2O), 8.0 (CO) e 10.2 (os dois). "The S/N values obtained with templates of different metallicity show that the CCF is not suited to model selection" — uma seleção só pelo S/N favoreceria os modelos 10× solares, enquanto as recuperações bayesianas dão metalicidades subsolares: −0.34 +0.20/−0.18 (este trabalho), −0.48 +0.13/−0.13 (Line et al. 2021) e −0.53 +0.16/−0.13 (Smith et al. 2024); NIRSpec sozinho −0.34 +0.33/−0.25; combinado −0.42 +0.15/−0.13 (p. 17).
- K_p e RV offset concordam com Line et al. (2021) dentro de 0.6σ e 0.1σ e diferem dos de Smith et al. (2024) por 1.4σ e 2.3σ; "These marginal differences neglect the strong anticorrelation between the two parameters (correlation coefficient −0.95 in our posterior), so they do not give the significance of the joint difference" (p. 17). As fases dos espectros usados aqui são menores em 0.00095 (1.9 min) que as de Smith et al. (2024) para as mesmas 79 exposições; com K_p fixo, isso muda a velocidade prevista em 0.5 a 1.1 km s^−1 ao longo da sequência, comparável à incerteza do RV offset (p. 17).
- Perfil térmico do melhor ajuste em vermelho na Fig. 8 (p. 17).

8.2 Baixa resolução (pp. 17–18; Tabela 3, p. 18)
- Comparação com August et al. (2023), que publicaram o espectro, e Smith et al. (2024), que o reanalisaram (p. 17).
- Observação: eclipse secundário com o NIRSpec (Jakobsen et al. 2022) do JWST em 24–25 de agosto de 2022, 6.4 h, modo Bright Object Time Series (BOTS), grade G395H e filtro F290LP (Birkmann et al. 2022); detectores NRS1 (2.674–3.716 µm) e NRS2 (3.827–5.173 µm) (p. 17).
- Redução com o pipeline Eureka! (Bell et al. 2022), em seis estágios; os dois primeiros baseados no JWST Science Calibration Pipeline (jwst; Bushouse et al. 2023) (p. 17).
- Recuperação com as mesmas premissas da HR (química livre, 100 camadas de −7 a 2, perfil Madhusudhan & Seager), mais CO2 (Yurchenko et al. 2020) (p. 17).
- Modos k correlacionado e linha a linha "were tested in this work, yielding consistent results"; apresenta-se a solução linha a linha (p. 17). Ver item 9 sobre a diferença de C/O na Tabela 5.
- χ²_MAP/dof = 0.8481 sem o parâmetro β e 1.1022 com ele (p. 17).
- "The retrieved parameters (Fig. 6) are fully compatible with Smith et al. (2024) (Table 3)" (p. 17). Distribuição completa na Fig. A.2; k correlacionado a R = 2000 na Fig. A.3.
- Tabela 3 (GUIBRUSHR | August et al. 2023 | Smith et al. 2024):
  - log10(vmr CO): −3.63 +0.36/−0.29 | −4.58 +0.27/−0.24 | −3.73 +0.55/−0.52
  - log10(vmr CO2): < −7.23 | < −7.50 | < −6.34
  - log10(vmr H2O): −3.88 +0.20/−0.16 | −4.26 +0.14/−0.10 | −3.80 +0.34/−0.28
  - C/O: 0.64 +0.09/−0.09 | 0.36 +0.09/−0.10 | 0.54 +0.15/−0.16
  - [(C + O)/H]_⊙: −0.34 +0.33/−0.25 | −0.91 +0.16/−0.24 | −0.42 +0.49/−0.42

8.3 Combinação das resoluções (pp. 18–19; Tabela 4, p. 19)
- HR fornece "unambiguous molecular identification through Doppler-resolved line detections"; LR restringe o nível do contínuo relativo à estrela, como na recuperação combinada de Smith et al. (2024), referência da validação (p. 18).
- Configurações replicam as das recuperações separadas; comparação com Smith et al. (2024) "suggesting broad compatibility between the two sets of results" (p. 18). Perfil T–P em azul na Fig. 8; distribuição completa na Fig. A.4.
- Correlação cruzada do melhor modelo HR com os dados IGRINS: S/N de pico 11.0 (p. 18).
- χ²_MAP/dof = 0.8774 sem β e 1.0857 com β (p. 19). Versão com k correlacionado a R = 2000 para o LR na Fig. A.5.
- Tabela 4 (GUIBRUSHR | Smith et al. 2024):
  - K_p (km/s): 192.91 +1.13/−1.12 | 190.81 +0.75/−0.78
  - RV offset (km/s): −7.35 +0.70/−0.70 | −5.27 +0.48/−0.47
  - log(SF): 0.04 +0.03/−0.03 | 0.03 +0.04/−0.04
  - log10(vmr CO): −3.71 +0.17/−0.15 | −3.91 +0.13/−0.13
  - log10(vmr CO2): < −7.40 | < −7.25
  - log10(vmr H2O): −3.94 +0.09/−0.09 | −4.02 +0.07/−0.06
  - C/O: 0.63 +0.06/−0.06 | 0.57 +0.06/−0.06
  - [(C + O)/H]_⊙: −0.42 +0.15/−0.13 | −0.53 +0.16/−0.13

### 9. Conclusões (pp. 19–20)

- Validação "by replicating the published results for the hot Jupiter WASP-77Ab across three distinct retrieval configurations"; "In all cases, the retrieved atmospheric parameters (including molecular abundances of CO and H2O, the C/O ratio, and the atmospheric metallicity) are fully consistent with the findings of Line et al. (2021), August et al. (2023), and Smith et al. (2024)" (p. 19) — ver o alerta do item 9 sobre August et al. (2023).
- As análises de CCF "further confirm the detection of the expected molecular species at the predicted planetary radial velocity" (p. 19).
- Cinco pontos fortes declarados: (i) a interface gráfica simplifica todas as operações, sem arquivos de configuração manuais; (ii) a estrutura multirresolução explora HR e LR em sinergia; (iii) arquitetura multi-instrumento; (iv) cenários explorados ajustando parâmetros e iniciando rodadas "with a single click"; (v) ambiente integrado garante consistência interna e reduz erros de manipulação manual (p. 19).
- Próximos passos: integração completa do PyratBay (Cubillos & Blecic 2021) num ambiente acelerado por GPU (Guilluy et al. 2026); algoritmos alternativos de remoção telúrica e de amostragem bayesiana; plugins definidos pelo usuário; preparação para dados de ANDES no ELT (Marconi et al. 2024) e da missão ARIEL (Tinetti et al. 2018), "which will dramatically expand the volume of exoplanetary atmospheric observations" (pp. 19–20).

### Contato, disponibilidade, agradecimentos (pp. 20–21) e apêndice C (p. 29)

- Versão de publicação do software: 1.0; "minor bugs that have not yet been identified or resolved in the current publication version (1.0) cannot be excluded" (p. 20). Atualizações frequentes prometidas.
- Disponível sob GPL v3.0 em: repositório GitLab do INAF (https://www.ict.inaf.it/gitlab/guibrushr/guibrushr), documentação no ReadTheDocs (https://guibrushr.readthedocs.io), PyPI (https://pypi.org/project/guibrushr/) e Zenodo (Amadori & Giacobbe 2026b, DOI 10.5281/ZENODO.21888697) (pp. 21 e 29). O Data Reduction Tool tem DOI 10.5281/ZENODO.22943605 (referências, p. 21).
- Pacotes usados: Python, NumPy, SciPy, Matplotlib, pandas, Astropy, barycorrpy, celerite, petitRADTRANS, PyratBay, RadVel, chemcat (p. 21).
- Financiamento: Fondazione ICSC, Spoke 3 Astrophysics and Cosmos Observations, Plano Nacional de Recuperação e Resiliência italiano (PNRR), Project ID CN 00000013 "Italian Research Center on High-Performance Computing, Big Data, and Quantum Computing", financiado pelo MUR (Missione 4 Componente 2 Investimento 1.4), Next Generation EU; e União Europeia – Next Generation EU RRF M4C2 1.1, PRIN MUR 2022, projeto 2022CERJ49 (ESPLORA) (p. 21).

### Apêndice B — Tabela 5 (p. 28)

Priors, valores fixos, posteriores e configuração das cinco recuperações (HR só; LR só linha a linha; LR só k correlacionado; HR+LR linha a linha; HR+LR k correlacionado). Medianas com percentis 16–84; espécies não restritas como limites superiores no percentil 95.
- K_p: prior U(0, 240); 192.80 +1.08/−1.08 | — | — | 192.91 +1.13/−1.12 | 193.01 +1.12/−1.10.
- RV offset: U(−10, 10); −7.29 +0.69/−0.67 | — | — | −7.35 +0.70/−0.70 | −7.42 +0.68/−0.69.
- log(SF): U(−2, 2); 0.25 +0.14/−0.12 | — | — | 0.04 +0.03/−0.03 | 0.00 +0.02/−0.02.
- β_HR: U(0, 999999); 0.9920 +0.0003/−0.0003 nas três rodadas com HR.
- β_LR: U(0, 999999); — | 0.9156 +0.0565/−0.0502 | 0.9295 +0.0579/−0.0528 | 0.9113 +0.0549/−0.0510 | 1.0141 +0.0627/−0.0578.
- R_p (R_J): U(1.089, 1.331); fixo (1.21) | 1.31 +0.01/−0.02 | fixo (1.21) | 1.31 +0.01/−0.01 | fixo (1.21).
- log10(ω_rot) (rad/dia) 0.66 e log10(f_rot) 0.00, fixos nas rodadas com HR.
- T0 (K): U(300, 3000); 1422 +120/−160 | 1348 +84/−59 | 1198 +46/−44 | 1347 +91/−59 | 1396 +60/−34.
- log10(P1) (bar): U(−6, 2); −2.97 +1.81/−2.10 | −4.17 +1.29/−1.24 | 0.63 +0.58/−0.47 | −3.84 +1.21/−1.33 | −4.61 +1.00/−0.94.
- log10(P2) (bar): U(−6, 2); −5.27 +0.98/−0.52 | −5.85 +0.18/−0.11 | −2.07 +2.75/−2.70 | −5.84 +0.17/−0.12 | −5.97 +0.05/−0.02.
- log10(P3) (bar): U(−6, 2); 1.02 +0.66/−0.66 | 1.13 +0.59/−0.62 | 1.42 +0.41/−0.60 | 1.10 +0.60/−0.62 | 1.16 +0.56/−0.54.
- α1: U(0.5, 3); 1.45 +1.03/−0.79 | 1.78 +0.83/−0.83 | 0.51 +0.01/−0.00 | 1.83 +0.81/−0.82 | 1.75 +0.85/−0.87.
- α2: U(0.5, 3); 0.55 +0.08/−0.03 | 0.51 +0.01/−0.01 | 1.73 +0.86/−0.85 | 0.51 +0.01/−0.01 | 0.50 +0.00/−0.00.
- vmr H2/vmr He: 0.855/0.145, fixo.
- log10(vmr CH4): U(−10, −1); < −6.22 (só HR).
- log10(vmr CO): U(−10, −1); −3.64 +0.23/−0.22 | −3.63 +0.36/−0.29 | −3.80 +0.40/−0.35 | −3.71 +0.17/−0.15 | −3.74 +0.16/−0.15.
- log10(vmr CO2): U(−10, −1); — | < −7.23 | < −7.04 | < −7.40 | < −7.50.
- log10(vmr H2O): U(−10, −1); −3.85 +0.13/−0.12 | −3.88 +0.20/−0.16 | −3.67 +0.23/−0.20 | −3.94 +0.09/−0.09 | −3.89 +0.09/−0.08.
- log10(vmr H2S) < −4.13; log10(vmr HCN) < −5.66; log10(vmr NH3) < −6.24 (só HR).
- C/O (derivado): 0.62 +0.09/−0.10 | 0.64 +0.09/−0.09 | 0.43 +0.11/−0.10 | 0.63 +0.06/−0.06 | 0.58 +0.06/−0.07.
- [(C + O)/H]_⊙ (derivado): −0.34 +0.20/−0.18 | −0.34 +0.33/−0.25 | −0.39 +0.33/−0.27 | −0.42 +0.15/−0.13 | −0.43 +0.14/−0.13.
- Configuração comum: petitRADTRANS; emissão; química livre; perfil Madhusudhan; 100 camadas; log10 P de −7 a 2; opacidades de contínuo H2–H2 e H2–He; espectro estelar Phoenix HR; remoção telúrica por PCA (scikit-learn) nas rodadas com HR; reprocessamento "hard"; amostrador "Snooker"; máximo de 100 000 passos; limiar de Gelman–Rubin 1.01. Subamostragem linha a linha (HR/LR): 4/— | —/10 | —/— | 4/10 | 4/—. Sementes aleatórias: 1604, 1752, 1604, 1752, 1604. Parâmetros livres: 16, 11, 10, 15, 14.

---

## 3. Citações possíveis (originais em inglês, com página)

1. "The composition of exoplanetary atmospheres contains important clues about planet formation, evolution, and potential habitability." (p. 1, resumo)
2. "However, retrieval frameworks that account for the different spectral content and analysis steps of space- and ground-based observations are still scarce." (p. 1, resumo)
3. "To our knowledge, GUIBRUSHR is the first tool to combine telluric removal, cross-correlation analysis, and multi-resolution Bayesian retrieval within a single graphical interface backed by a local database." (p. 2)
4. "This removes the need to coordinate separate scripts and configuration files across the analysis chain." (p. 2)
5. "Atmospheric species produce thousands to billions of narrow absorption lines that can blend and attenuate each other" (p. 2)
6. "These advantages, however, come at a price." (p. 2)
7. "Ground-based HR spectra are dominated by the Earth's own atmosphere and by the host star, whose imprints are orders of magnitude stronger than the planetary signal" (p. 2)
8. "As a result, HR spectroscopy alone generally lacks an absolute continuum anchor." (p. 2)
9. "HR data breaks the abundance degeneracies that affect LR retrievals, while LR data retains the level of the continuum relative to the star, which is lost when HR spectra are normalized." (p. 2)
10. "As is always the case in telluric removal from HR data, visual confirmation of successful detrending is ultimately left to the user" (p. 7)
11. "We stress that this operation is an approximation" (p. 8, sobre a subamostragem das opacidades)
12. "The S/N values obtained with templates of different metallicity show that the CCF is not suited to model selection." (p. 17)
13. "These marginal differences neglect the strong anticorrelation between the two parameters (correlation coefficient −0.95 in our posterior), so they do not give the significance of the joint difference." (p. 17)
14. "rotational broadening is therefore a leading-order effect to be modeled explicitly, not a sub-LSF correction." (p. 16)
15. "The tool has been validated by replicating the published results for the hot Jupiter WASP-77Ab across three distinct retrieval configurations" (p. 19)
16. "Looking ahead, GUIBRUSHR is under active development." (p. 19)
17. "minor bugs that have not yet been identified or resolved in the current publication version (1.0) cannot be excluded." (p. 20)

Observação para a redação: o artigo não traz falas pessoais (não há entrevista nem comunicado); citar como "escrevem os autores" ou "afirma o artigo". Na citação 3, manter o "to our knowledge" ("até onde sabemos").

---

## 4. Ressalvas e limitações declaradas pela própria fonte

- Prioridade com ressalva: "To our knowledge" (p. 2).
- A HR sozinha "generally lacks an absolute continuum anchor", porque o processamento remove o fluxo absoluto (p. 2).
- Remoção telúrica: cada grupo usa receitas um pouco diferentes (p. 6); a escolha de F_cutoff deve ser avaliada caso a caso (p. 7); o número de componentes PCA é parâmetro crítico, e a confirmação visual "is ultimately left to the user" (p. 7).
- Subamostragem das opacidades linha a linha "is an approximation"; núcleos de linhas ou transições fracas podem ser perdidos; é segura só se a resolução amostrada ficar bem acima da instrumental (p. 8).
- Combinação de instrumentos exige R conhecido e perfil instrumental próximo de uma gaussiana de largura constante (p. 5); a LSF é aproximada por uma única gaussiana (p. 12).
- A variação da velocidade do planeta durante cada exposição não é modelada (0.7–1.4 km s^−1 em 140 s para o IGRINS) (p. 11).
- O núcleo de rotação em emissão despreza o escurecimento de limbo (p. 12).
- Perfil isotérmico não deve ser usado em emissão (p. 9).
- A recuperação combinada supõe independência estatística entre HR e LR (p. 13).
- DE-MCMC escolhido para estimar parâmetros; amostragem aninhada é alternativa para evidência bayesiana e posteriores multimodais; comparação sistemática "is beyond the scope of this work" (p. 11).
- A CCF "is not suited to model selection" (p. 17).
- Diferenças de K_p e RV offset com Smith et al. (2024) (1.4σ e 2.3σ) não consideram a anticorrelação −0.95; há um deslocamento de fase de 0.00095 (1.9 min) entre os conjuntos (p. 17).
- Só a noite pré-eclipse do IGRINS foi usada (as pós-eclipse deram resultados mais fracos em Smith et al. 2024) (p. 15).
- Modelos-molde da Fig. 4 foram montados à mão, não ajustados (p. 15).
- A validação cobre só o modo de emissão (p. 7) e um único planeta.
- Versão 1.0 pode ter erros ainda não identificados (p. 20).

---

## 5. Mapa de contexto

Antecedentes que o artigo cita (autor e ano conforme a lista de referências):
- Teoria e primeiras ideias de atmosferas de exoplanetas: Rasio & Ford (1996); Seager & Sasselov (2000); Madhusudhan & Seager (2009); Seager (2010); Benneke & Seager (2012); Madhusudhan (2019, revisão).
- Códigos de recuperação: petitRADTRANS (Mollière et al. 2019; Blain et al. 2024; Nasedkin et al. 2024); PyratBay (Cubillos & Blecic 2021); POSEIDON (MacDonald & Madhusudhan 2017; Wang et al. 2025); HyDRA-H (Gandhi et al. 2019).
- Técnica de correlação cruzada em alta resolução: Brogi et al. (2012, Nature); de Kok et al. (2013); Giacobbe et al. (2021, Nature); verossimilhanças de Brogi & Line (2019) e Gibson et al. (2020).
- Combinação HR+LR: Brogi et al. (2017); Gandhi et al. (2019); Smith et al. (2024).
- Detecções em Júpiteres ultraquentes por HR: Prinoth et al. (2022, 2023); Pelletier et al. (2023, Nature); Maguire et al. (2023).
- WASP-77Ab: Maxted et al. (2013, descoberta e parâmetros estelares); Bonomo et al. (2017, massa); Cortés-Zuleta et al. (2020, T_eq); Kokori et al. (2023, efemérides); Line et al. (2021, Nature, IGRINS); August et al. (2023, ApJL, JWST/NIRSpec); Bazinet et al. (2024); Smith et al. (2024, AJ, combinação); Wang et al. (2025, POSEIDON).
- Instrumentos e pipelines: IGRINS (Park et al. 2014; Mace et al. 2016); NIRSpec (Jakobsen et al. 2022; Birkmann et al. 2022); Eureka! (Bell et al. 2022); jwst (Bushouse et al. 2023); Tsiaras et al. (2016) para HST.
- Futuro: ANDES no ELT (Marconi et al. 2024); ARIEL (Tinetti et al. 2018); GPU (Guilluy et al. 2026).

O que há de novo, segundo os autores: não é o resultado sobre WASP-77Ab (que replica trabalhos anteriores), mas a integração da cadeia inteira num só ambiente gráfico e reprodutível, com remoção telúrica, correlação cruzada e recuperação multirresolução e multi-instrumento, e com o mesmo filtro PCA aplicado a dados e modelo dentro do mesmo código. Não há indício no artigo de versão anterior do mesmo trabalho; o pipeline de redução (Data Reduction Tool) é um produto separado do mesmo grupo (Amadori & Giacobbe 2026a).

Implicações e próximos passos apontados pela fonte: GPU com PyratBay, novos algoritmos de remoção telúrica e de amostragem, plugins, e preparação para ANDES@ELT e ARIEL, que vão aumentar muito o volume de observações (pp. 19–20).

---

## 6. Lacunas para o leitor leigo

- Exoplaneta em trânsito, trânsito e eclipse secundário. CONTEXTO: quando a órbita é vista de perfil, o planeta passa na frente da estrela (trânsito) e, meia órbita depois, atrás dela (eclipse secundário). No trânsito, a luz da estrela atravessa a borda da atmosfera (espectroscopia de transmissão); no eclipse, a luz do lado diurno do planeta some por algumas horas, e a diferença revela o brilho próprio do planeta (espectroscopia de emissão). FONTE: o artigo usa φ = 0 para o trânsito e φ = 0.5 para o eclipse; os dados IGRINS vão de φ = 0.32 a 0.47, antes do eclipse (p. 15).
- Júpiter quente e travamento de maré. CONTEXTO: gigante gasoso em órbita de poucos dias, muito perto da estrela; a maré gravitacional faz o planeta mostrar sempre a mesma face para a estrela, com um lado diurno permanente. FONTE: WASP-77Ab é "tidally locked", com período de 1.360028949 dia e T_eq = 1715 K (pp. 14–15).
- Espectro e linhas de absorção. CONTEXTO: decompor a luz por comprimento de onda revela faixas escuras em posições exatas, onde cada molécula absorve; o conjunto funciona como impressão digital química. FONTE: "thousands to billions of narrow absorption lines" (p. 2).
- Poder de resolução R. FONTE: R = λ/Δλ; HR é R > 25000, LR é R < 4000 (p. 2); IGRINS tem R ≈ 45 000 (pp. 11–12). CONTEXTO: pelas contas da reportagem, a 1,5 micrômetro, R = 45 000 separa detalhes de cerca de 0,033 nanômetro.
- Espectrógrafo échelle. CONTEXTO: usa uma rede de difração em ângulo rasante que espalha a luz em dezenas de faixas (ordens) empilhadas no detector, o que dá alta resolução numa faixa ampla. FONTE: o artigo trabalha "ordem por ordem"; a Fig. 3 mostra a ordem 40 (p. 5).
- Linhas telúricas. CONTEXTO: a atmosfera da Terra (sobretudo vapor d'água, oxigênio, dióxido de carbono e metano) imprime suas próprias linhas no espectro de qualquer astro visto do chão, e elas mudam com a altura do astro no céu (massa de ar) e com a umidade. FONTE: dependem de massa de ar e vapor d'água precipitável (p. 7); são estacionárias perto de 0 km/s no referencial terrestre (p. 15).
- Efeito Doppler e correlação cruzada. CONTEXTO: a luz de uma fonte que se aproxima fica mais azul, e a de uma que se afasta, mais vermelha. Como o planeta gira rápido em torno da estrela, suas linhas se deslocam de uma exposição para outra, enquanto as da Terra e da estrela quase não se mexem. A correlação cruzada compara o espectro com um molde de milhares de linhas ao mesmo tempo e soma esse sinal fraco. FONTE: K_p ≈ 192 km/s para o planeta contra K_s = 0.322 km/s para a estrela (Tabela 1, p. 15); o sinal é a trilha inclinada da Fig. 4.
- Análise de componentes principais (PCA). CONTEXTO: técnica estatística que encontra os padrões que mais variam num conjunto de dados; aqui, telúricas e estrela variam muito durante a noite e são capturadas pelos primeiros componentes, que são subtraídos. FONTE: p. 7; foram usados 4 componentes em cada ordem (p. 15).
- Recuperação atmosférica (retrieval) e inferência bayesiana. FONTE: definição na p. 1. CONTEXTO: em vez de calcular um espectro a partir de uma atmosfera conhecida, faz-se o caminho inverso: testam-se milhões de atmosferas possíveis e mede-se quais produzem espectros compatíveis com os dados; o resultado é uma distribuição de probabilidade para cada parâmetro, não um número só.
- MCMC e DE-MCMC. CONTEXTO: cadeias de Markov via Monte Carlo são passeios aleatórios guiados pela probabilidade que mapeiam as regiões plausíveis dos parâmetros. FONTE: no DE-MCMC várias cadeias correm juntas e cada proposta usa a diferença entre duas outras (p. 11); até 100 000 passos e critério de Gelman–Rubin de 1.01 (Tabela 5).
- Gráfico de canto (corner plot). CONTEXTO: diagonal com o histograma de cada parâmetro e, abaixo, mapas que mostram como cada par varia junto; elipses inclinadas indicam correlação.
- Razão de mistura em volume (VMR) e escala logarítmica. CONTEXTO: fração das moléculas do gás que são de uma espécie. Pelas contas da reportagem, log10 VMR = −3.85 (água, HR) equivale a cerca de 1,4 molécula de água a cada 10 mil; −3.64 (CO) a cerca de 2,3 a cada 10 mil.
- Metalicidade e [(C+O)/H]. CONTEXTO: para astrônomos, "metais" são todos os elementos mais pesados que o hélio; a notação entre colchetes é o logaritmo da razão em relação ao Sol, de modo que 0 é solar e −1 é dez vezes menos. Pelas contas da reportagem, −0.34 equivale a cerca de 0,46 vez o valor solar e −0.42 a cerca de 0,38 vez. FONTE: valores subsolares em todas as recuperações (p. 17).
- Razão carbono/oxigênio (C/O). CONTEXTO: razão entre o número de átomos de carbono e de oxigênio; o valor solar é cerca de 0,55 segundo Asplund et al. (2009) e cerca de 0,59 segundo Asplund et al. (2021) (pelas contas da reportagem, a partir das abundâncias de carbono e oxigênio desses trabalhos). Serve de pista sobre onde e como o planeta se formou no disco protoplanetário. FONTE: os moldes usaram C/O = 0.59 (p. 15); as recuperações dão 0.62, 0.64 e 0.63 (Tabelas 2–4).
- Perfil pressão–temperatura. CONTEXTO: como a temperatura muda com a altitude; pressão maior significa mais fundo. Inversão térmica é quando a temperatura sobe com a altitude. FONTE: em WASP-77Ab a temperatura cai com a altitude nos três ajustes (Fig. 8; p. 15).
- Função de contribuição. CONTEXTO: indica de quais camadas vem a luz observada em cada comprimento de onda. FONTE: camadas acima de 10^−6 bar contribuem no máximo com 4% (HR) e 0.3% (NIRSpec) (p. 16).
- JWST e NIRSpec. CONTEXTO: o Telescópio Espacial James Webb foi lançado em 25 de dezembro de 2021; o NIRSpec é seu espectrógrafo de infravermelho próximo. FONTE: observação de 24–25 de agosto de 2022, 6.4 h, G395H/F290LP, 2.674–3.716 e 3.827–5.173 µm (p. 17).
- IGRINS e Gemini South. FONTE: Immersion GRating INfrared Spectrometer, no Gemini South, Cerro Pachón, Chile (p. 15). CONTEXTO: o Gemini South tem espelho principal de 8,1 metros; o IGRINS cobre simultaneamente as bandas H e K do infravermelho próximo (cerca de 1,45 a 2,45 micrômetros; limites exatos não confirmados).
- Telescopio Nazionale Galileo, HARPS-N e GIANO-B. CONTEXTO: o TNG, de 3,58 metros, fica em La Palma, nas Canárias; HARPS-N (óptico) e GIANO-B (infravermelho) são seus espectrógrafos de alta resolução. FONTE: o artigo os cita só como instrumentos atendidos pelo Data Reduction Tool e como exemplo multi-instrumento no fluxograma ("GIANO-B + HARPSN"); a validação não usa dados deles.
- ELT e ANDES. CONTEXTO: o Extremely Large Telescope, do ESO, terá espelho de 39 metros e está em construção no Cerro Armazones, no Chile; ANDES é o espectrógrafo de alta resolução planejado para ele (data de primeira luz não confirmada). FONTE: ANDES at the ELT (Marconi et al. 2024) (p. 19).
- ARIEL. CONTEXTO: missão da ESA dedicada a medir atmosferas de cerca de mil exoplanetas; lançamento previsto para 2029 (data não confirmada como mantida). FONTE: Tinetti et al. (2018) (p. 20).
- Open Journal of Astrophysics. FONTE: "a journal which provides fast and easy peer review for new papers in the astro-ph section of the arXiv" (p. 29). CONTEXTO: os artigos ficam hospedados no arXiv (modelo "overlay").
- Software livre e GPL v3.0. CONTEXTO: licença que permite usar, estudar, modificar e redistribuir o código, desde que versões derivadas sigam a mesma licença.

---

## 7. Analogias e cenas de abertura

Analogias:
1. Correlação cruzada como reconhecer uma música num estádio lotado: nenhuma nota isolada se ouve acima do barulho, mas quem conhece a partitura inteira consegue, comparando milhares de notas ao mesmo tempo, perceber que a melodia está lá. O molde do modelo é a partitura; as linhas do planeta, as notas.
2. Remoção telúrica como fotografar a rua através de uma janela de ônibus suja e embaçada, cujo embaçado muda ao longo da viagem: o que se repete em todas as fotos e varia junto com a umidade é a janela (Terra e estrela, removidas pela PCA); o que se desloca de foto em foto é a paisagem (o planeta, desviado por Doppler).
3. Alta e baixa resolução como partitura e medidor de volume: a alta resolução lê cada nota (as linhas individuais), mas perde a noção de quão alto a orquestra toca, porque o espectro é normalizado; a baixa resolução mede o volume total (o nível do contínuo) sem distinguir bem as notas. Juntas, contam a música inteira.
4. O GUIBRUSHR como uma bancada de oficina única no lugar de várias salas: antes, cada etapa exigia ir a um cômodo diferente, com ferramentas e manuais próprios (códigos e arquivos de configuração separados); agora a peça não sai da bancada, e o mesmo filtro aplicado aos dados é aplicado ao modelo.
5. Efeito Doppler como a sirene da ambulância que muda de tom ao passar: o planeta, a cerca de 192 km/s, muda de "tom" a cada exposição, enquanto a estrela, a 0,3 km/s, e a atmosfera terrestre ficam praticamente paradas.

Cenas de abertura (fiéis à fonte):
1. A noite de 14 de dezembro de 2020 no Cerro Pachón, Chile: o Gemini South aponta para WASP-77A durante 4,7 horas seguidas e o IGRINS registra 79 espectros enquanto o planeta caminha para trás da estrela (fases 0,32 a 0,47). No meio de linhas da atmosfera terrestre ordens de grandeza mais fortes, o sinal do planeta é invisível a olho.
2. 24 e 25 de agosto de 2022, a 1,5 milhão de quilômetros da Terra (CONTEXTO: o JWST orbita o ponto de Lagrange L2): durante 6,4 horas o JWST observa o planeta desaparecer atrás da estrela; a pequena queda de brilho no infravermelho, de alguns milésimos, revela o espectro do lado diurno.
3. A tela amarela do GUIBRUSHR: abas no alto, uma lista de rodadas, um perfil de temperatura em faixas roxas e o espectro do JWST com pontos vermelhos; o contraste com a prática que o artigo descreve, de coordenar scripts e arquivos de configuração separados ao longo da cadeia de análise.

---

## 8. Inventário visual (rótulo original, página, legenda integral)

O PDF tem 14 figuras (9 no corpo, 5 no apêndice A), como diz o campo Comments do arXiv. Tabelas (1 a 5) não entram. A imagem de destaque do post do Astrobiology.com é a própria Fig. 4 e não entra à parte.

- fig01 = Fig. 1 (p. 3): "Fig. 1.— Screenshot of GUIBRUSHR, illustrating the tab-based structure of the interface (top bar), which guides the user through the full analysis pipeline in order: General configuration, for setting up the tool itself (paths, default settings); Run Retrievals, where a new atmospheric retrieval is configured from scratch and launched; Retrieval Analysis and Cross Correlation, shown here, for inspecting the results of previously run or ongoing retrievals (posterior distributions, best-fit spectra, pressure-temperature profiles, and likelihood diagnostics); Telluric Removal, for configuring and running the designed algorithm for removing telluric and stellar contamination from ground-based HR data; Forward Model, for manually computing and visualizing a model spectrum for a given set of atmospheric parameters, independent of any retrieval; Cross Correlation Night-Forward, for running cross-correlation analysis of a given observing night against forward models; Create simulated HR data, for generating synthetic HR observations; and DB and Data Interactions, for managing the targets, instruments, and other entries stored in the underlying database." Painéis: barra de abas; tabela de rodadas (IDs com datas de 2026); janela de gráfico de canto (CO, CO2, H2O); janela de perfil T–P (pressão de 10^−7 a 10^1 bar contra temperatura de 1200 a 2600 K, faixas σ e 2σ); janela de espectro LR (1 + emissão em função do comprimento de onda em nm, com resíduos). Os números na captura são de uma rodada ilustrativa e diferem ligeiramente dos publicados: não citar.
- fig02 = Fig. 2 (p. 3): "Fig. 2.— Flowchart of the GUIBRUSHR pipeline: from telluric removal and forward atmospheric modeling, through cross-correlation (CC) for molecular detection, to Bayesian atmospheric retrievals supporting multi-instrument HR and LR data analysis. Lines are colored differently just to make the path easier to follow. For the reduction of HR datasets, we use the Data Reduction Tool (Amadori & Giacobbe 2026a), originally developed for Giano-b and later extended to other HR instruments." Título interno: "GUIBRUSHR: a user-friendly workspace to study and characterize exoplanets' atmospheres".
- fig03 = Fig. 3 (p. 5): "Fig. 3.— Telluric removal procedure for order 40 (shown here as a representative example) from IGRINS observations on 2020-12-14 of target WASP-77Ab. The same procedure is applied independently to each spectral order selected by the user for the analysis. Left: Masking procedures. The top panel shows the mean spectrum following throughput correction with fitted continuum and threshold for line evaluation; the middle panel displays the continuum-normalized spectrum with the telluric cutoff threshold (Fcutoff = 0.8, the value used in Sect. 8); the bottom panel indicates spectral channels excluded through the masking process. Right: Telluric correction steps. Each panel displays wavelength in nanometers along the horizontal axis and orbital phases along the vertical axis, showing the progression from initial data through masking, logarithmic transformation, normalization, and PCA reconstruction. The 760 masked spectral channels of this order (out of 1848) are shown in gray." Eixos: comprimento de onda de cerca de 1487.5 a 1507.5 nm; fase de 0.32 a 0.47; limiares 0.3 e 0.8; cruzes verdes "σ > 3.0 σ_mean" e vermelhas "Cutoff + Threshold mean spectrum".
- fig04 = Fig. 4 (p. 14): "Fig. 4.— Trail maps (top panels) and Vrest − Kp maps. Left: Model 1 including only H2O (VMR = 9.529 × 10−5). Center: Model 2 including only CO (VMR = 1.530 × 10−4). Right: Model 3 including both species at their respective abundances." Em cima: correlação por V_rad (−300 a 300 km/s) e fase (0.34 a 0.46), linha laranja "RV nominal", título "Instrument: igrins, Night: 20201214"; embaixo: S/N por ΔV_sys (−50 a 50 km/s) e K_p (0 a 300 km/s), picos rotulados S/N = 9.4, 7.8 e 9.5.
- fig05 = Fig. 5 (p. 16): "Fig. 5.— Posterior distributions for the main retrieved parameters for HR only: Kp, RV correction, spectral scale factor, metallicity, C/O ratio, and the abundances of the molecules detected in the HR spectra. Dashed lines indicate the 16th, 50th, and 84th percentiles of the posterior distributions; the magenta dashed lines mark the MAP values; blue lines represent values from the database. Metallicity and C/O are derived from the retrieved abundances and are not fitted parameters. Their panels are framed in green. They are shown to display their correlations with the fitted parameters."
- fig06 = Fig. 6 (p. 18): "Fig. 6.— Posterior distributions for the main retrieved parameters for LR only: metallicity, C/O ratio, and the abundances of the primary molecules detected in the LR spectra. See Fig.5 for the legend description."
- fig07 = Fig. 7 (p. 19): "Fig. 7.— Best-fit (MAP) models of the LR-only retrieval (orange, solid) and of the combined HR+LR retrieval (blue, dashed) overplotted on JWST datapoints (August et al. 2023; Smith et al. 2024). Thin lines show the models at the native resolution and thick lines the models binned to the data. The residuals of both fits are shown in the bottom panel, with a small horizontal offset between the two sets for readability." Eixo vertical 1 + (Fp/F⋆)(Rp/R⋆)² de 1.0010 a 1.0035; horizontal de cerca de 2.8 a 5.2 µm; resíduos de −200 a 400 ppm.
- fig08 = Fig. 8 (p. 19): "Fig. 8.— Comparison of the pressure-temperature profiles retrieved from the three retrieval setups. Red: high-resolution only; orange: low-resolution only; blue: combined resolutions. Solid lines show the median profiles, while the darker and lighter shaded areas mark the 1σ and 2σ confidence intervals, respectively." Título interno "PT profiles comparison"; pressão de 10^−7 a cerca de 10^2 bar; temperatura de 1000 a 2600 K. Valores lidos no gráfico (aproximados): no fundo, mediana HR perto de 2050 K e LR/combinada perto de 2270 K; no topo, HR perto de 1430 K e LR/combinada perto de 1350 K.
- fig09 = Fig. 9 (p. 20): "Fig. 9.— Posterior distributions for the main retrieved parameters for combined resolution: Kp, radial velocity correction, spectral scale factor, metallicity, C/O ratio, and the abundances of the primary molecules detected. See Fig. 5 for the legend description."
- fig10 = Fig. A.1 (p. 23): "Fig. A.1.— Complete posterior distributions for the retrieved parameters at HR only." (O apêndice abre com a frase "See Fig.5 for the legend description.", que vale para A.1 a A.5.)
- fig11 = Fig. A.2 (p. 24): "Fig. A.2.— Complete posterior distributions for the retrieved parameters at LR only."
- fig12 = Fig. A.3 (p. 25): "Fig. A.3.— Complete posterior distributions for the retrieved parameters at LR only using the correlated-k."
- fig13 = Fig. A.4 (p. 26): "Fig. A.4.— Complete posterior distributions for the retrieved parameters at combined resolution."
- fig14 = Fig. A.5 (p. 27): "Fig. A.5.— Complete posterior distributions for the retrieved parameters at combined resolution using the correlated-K for the LR dataset."

Licença das figuras: CC BY 4.0 (versão do arXiv). Crédito: "Crédito: Amadori et al. (2026), Open Journal of Astrophysics, arXiv:2612.40685 · CC BY 4.0".

---

## 9. Dúvidas de apuração e alertas para a redação

1. Estágio: "publicado no Open Journal of Astrophysics, segundo o registro do arXiv". Não há DOI, volume nem páginas da revista no registro, e o Crossref não tinha o DOI em 29 de dezembro de 2026. Usar o DOI do arXiv (10.48550/arXiv.2612.40685). Não escrever "publicado em 24 de dezembro": essa é a data de envio ao arXiv. O cabeçalho do PDF traz "Version December 25, 2026", um dia depois do envio; não usar essa data.
2. Natureza: artigo de ferramenta. A "descoberta" de água e CO em WASP-77Ab não é nova (Line et al. 2021; August et al. 2023; Smith et al. 2024); o GUIBRUSHR reproduz esses resultados com dados públicos. Não escrever que a ferramenta "descobriu" ou "detectou pela primeira vez" algo. A primazia ("primeira ferramenta…") vem com "até onde sabemos".
3. Instrumentos da validação: IGRINS no Gemini South (Chile) e NIRSpec no JWST. HARPS-N e GIANO-B, do Telescopio Nazionale Galileo, aparecem só como instrumentos atendidos pelo pipeline de redução do grupo e como exemplo no fluxograma; não foram usados na validação. ESPRESSO e CRIRES+ também são só compatíveis com o Data Reduction Tool.
4. Concordância com August et al. (2023): as conclusões (p. 19) dizem que, "in all cases", os parâmetros são "fully consistent" com Line et al. (2021), August et al. (2023) e Smith et al. (2024). Mas o texto da seção 8.2.1 afirma compatibilidade só com Smith et al. (2024), e a Tabela 3 mostra valores de August et al. (2023) bem diferentes dos do GUIBRUSHR só com LR: CO −4.58 contra −3.63; água −4.26 contra −3.88; C/O 0.36 contra 0.64; metalicidade −0.91 contra −0.34. Pelas contas do leitor (diferença dividida pela soma quadrática das incertezas do lado relevante; não está no artigo), são diferenças de cerca de 1,8σ a 2,4σ. Tensão interna da fonte, registrada e não resolvida. Recomendação: no LR, escrever "compatíveis com a reanálise de Smith et al. (2024)" e não afirmar concordância plena com August et al. (2023).
5. Linha a linha contra k correlacionado: a p. 17 diz que os dois modos deram "consistent results", mas a Tabela 5 dá C/O de 0.64 +0.09/−0.09 (linha a linha) e 0.43 +0.11/−0.10 (k correlacionado) para o LR só; metalicidades parecidas (−0.34 e −0.39). Pelas contas do leitor, a diferença em C/O é de cerca de 1,5σ. Registrado, não resolvido.
6. FWHM instrumental do IGRINS: "about 6.7 km s^−1" (p. 11) contra "≈ 6.6 km s^−1" (p. 16) para o mesmo R ≈ 45 000. Pelas contas do leitor, c/45 000 ≈ 6,66 km/s, o que explica as duas formas de arredondar. Usar "cerca de 6,7 km/s" ou "6,6 a 6,7 km/s".
7. Limites superiores, não medições: CH4, H2S, HCN, NH3 (HR) e CO2 (LR e combinado) são limites superiores no percentil 95. As figuras de distribuição mostram medianas para essas espécies (por exemplo, CH4 −8.18, H2S −6.02, HCN −7.76, NH3 −8.04 na figura do HR; CO2 −7.68 na do LR; CO2 −7.73 na combinada; CO2 −8.12 na combinada com k correlacionado); não citar esses números como medições. Na figura do HR, o histograma do H2S se acumula perto de −5, mas a tabela dá só < −4.13. O artigo não reivindica detecção dessas espécies.
8. Velocidades: K_p e RV offset diferem dos de Smith et al. (2024) por 1.4σ e 2.3σ, que os autores chamam de "marginal differences"; eles mesmos avisam que esses números ignoram a anticorrelação −0.95 e que há um deslocamento de fase de 1.9 min entre os conjuntos. Na combinação, RV offset −7.35 contra −5.27 de Smith et al. (2024); o artigo fala em "broad compatibility". Não escrever "idênticos".
9. Raio do planeta: nas recuperações LR só e HR+LR linha a linha, o raio ajustado é 1.31 R_J (prior U(1.089, 1.331)), perto do limite superior do prior e acima do 1.21 R_J da Tabela 1 usado nas rodadas com raio fixo. O artigo não comenta. Não interpretar; se mencionar, só como dado da tabela.
10. Fig. 4 e a máscara: o texto (p. 15) diz que a máscara de −10 a 20 km/s aparece no "upper-right panel"; na figura, a faixa mascarada visível está no painel superior central (modelo só de CO). Registrado; a legenda própria descreve o painel do meio.
11. Fluxograma: lista "Bayesian evidence → model selection (model plot)", mas o texto diz que o DE-MCMC foca na estimativa de parâmetros e que a evidência bayesiana é ponto forte da amostragem aninhada, não comparada neste trabalho. O artigo não explica como a evidência é calculada. Não afirmar que a ferramenta faz seleção de modelos por evidência.
12. Captura de tela: os números da janela de gráfico de canto (por exemplo, CO −3.64 +0.35/−0.28) são de uma rodada ilustrativa e diferem ligeiramente dos publicados (−3.63 +0.36/−0.29 na Tabela 3). Não citar.
13. Gás de fundo: em química livre, X_H2 = 0.855 e X_He = 0.145; os moldes de equilíbrio da Fig. 4 usaram VMR(H2) = 0.858 e VMR(He) = 0.141. São contextos diferentes, não erro.
14. Contas conferidas pelo leitor (batem com a fonte): gravidade 2979.6 cm s^−2 a partir de 1.76 M_J e 1.21 R_J; ω = 2π/1.36 d ≈ 4.62 d^−1 e v_eq ≈ 4.6 km/s; 0.00095 de fase × 1.360028949 d ≈ 1.86 min; 0.6σ e 0.1σ com Line et al. e 1.4σ com Smith et al. em K_p.
15. Figuras: licença CC BY 4.0, sem restrição NC/ND; as 14 figuras entram inteiras.
