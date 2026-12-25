# Dossiê — Quantos planetas orbitam HD 102272? (TAPAS IX)

Fonte lida: PDF do arXiv (arXiv:2612.30673v1, 18 páginas, provas da revista "A&A proofs: manuscript no. aa62193-26corr2"), lido do título às referências e aos apêndices A e B. Páginas citadas pela numeração do PDF, que coincide com a "Article number, page N" impressa no rodapé. Registro do arXiv (abs.html), post do Astrobiology.com e arquivos de apuração da coordenação conferidos.

## 1. Fato central

Uma equipe de cinco astrônomos da Polônia (Universidade Nicolau Copérnico, em Toruń), dos EUA (Penn State) e da Espanha (Instituto de Astrofísica de Canarias), liderada por Andrzej Niedzielski, reanalisou quase 15 anos de velocidades radiais (fevereiro de 2004 a março de 2019; 58 épocas do espectrógrafo HRS do Telescópio Hobby-Eberly e 24 épocas de arquivo do HARPS, em La Silla) da gigante evoluída HD 102272 e concluiu, em artigo aceito pela Astronomy & Astrophysics (enviado ao arXiv em 18 de dezembro de 2026), que o sinal de 128,5 dias, estável em amplitude e fase, tem no planeta HD 102272 b (massa mínima de 4,52 ± 0,35 massas de Júpiter, a 0,501 ua) "a explicação mais provável", que o segundo planeta proposto em 2009 fica excluído e que surge no lugar dele um candidato de 1.824 dias e 1,25 ± 0,34 massa de Júpiter, apoiado só por "evidência fraca" — o que importa porque gigantes vermelhas já produziram planetas falsos (γ Draconis, Aldebarã, 42 Draconis) e, nesta estrela, indicadores do HARPS acompanham o sinal, de modo que a equipe testou e não conseguiu eliminar por completo explicações estelares (oscilações não radiais, efeito Zeeman).

Natureza do trabalho: análise de dados observacionais de velocidade radial (dados próprios do HET/HRS, já parcialmente usados em 2009 e reprocessados, mais dados públicos de arquivo do HARPS), com modelagem orbital de N corpos, processos gaussianos, simulação de espectros com oscilações não radiais e uma busca estatística no banco público do HARPS. Não há observação nova obtida para este artigo além das duas épocas de HARPS-N, descartadas.

## 2. Inventário de dados (ordem das seções da fonte)

### Registro e cabeçalho (p. 1; abs.html)

- Título no PDF: "Tracking advanced planetary systems (TAPAS) with HARPS-N IX. On the number of planets orbiting HD 102272" (a Crossref registra "…HARPS-N. IX. …").
- Autores: A. Niedzielski (autor de correspondência, ⋆1), D. Srivastava (1), S. Ali (1), A. Wolszczan (2), E. Villaver (3). Prenomes confirmados pela coordenação: Andrzej Niedzielski, Aleksander Wolszczan, Eva Villaver. Srivastava e Ali: só iniciais.
- Afiliações: (1) Institute of Astronomy, Faculty of Physics, Astronomy and Applied Informatics, Nicolaus Copernicus University in Toruń, Grudziądzka 5, 87-100 Toruń, Polônia; (2) Department of Astronomy and Astrophysics, Pennsylvania State University, 525 Davey Laboratory, University Park, PA 16802, EUA; (3) Instituto de Astrofísica de Canarias, 38200 La Laguna, Tenerife, Espanha.
- "Received 24 July 2026 / Accepted dd December 2026" (dia do aceite em branco no PDF). Cabeçalho: "Astronomy & Astrophysics manuscript no. aa62193-26corr2 ©ESO 2026", data "December 21, 2026"; páginas seguintes: "A&A proofs".
- arXiv:2612.30673v1 [astro-ph.EP] 18 Dec 2026; também astro-ph.IM e astro-ph.SR. Envio: sexta-feira, 18 de dezembro de 2026, 13h03min41s UTC (1.007 KB). Só v1. Comentário: "13 pages, 18 figures. Accepted by Astronomy & Astrophysics". Licença do arXiv: CC BY 4.0.
- DOI da revista 10.1051/0004-6361/202662193 (Crossref: journal-article, EDP Sciences, published-online 21/12/2026, sem volume, página nem número de artigo; registro do DOI criado em 18/12/2026). DOI do arXiv 10.48550/arXiv.2612.30673.
- Palavras-chave: stars: late-type – planets and satellites: detection – techniques: radial velocities – techniques: spectroscopic.

### Resumo (p. 1)

- Objetivo: "updated, in-depth radial-velocity (RV) analysis and dynamical orbital solutions for the solar-mass, low-metallicity, evolved star HD 102272". A estrela "was previously reported to host at least one planet, HD 102272 b, in a 128.5 d orbit".
- Métodos: velocidades "spanning over 15 years", HET/HRS e HARPS no telescópio de 3,6 m do ESO em La Silla; rebound para estabilidade dinâmica do sistema de dois planetas; processo gaussiano para atividade; tentativa de modelar oscilações não radiais com os dados do HARPS; busca de atividade magnética por alargamento Zeeman.
- Resultados: sinal de 128,5 dias consistente, planeta como explicação mais provável; "evidence of another candidate companion in a 1824 d orbit"; modelos de NRO reproduzem a amplitude da velocidade, mas não a do índice cromático (CRX); a diferença de larguras das linhas Fe I λ6842,7 Å e λ6810,3 Å (ΔFe) é apresentada como "possible indicator of magnetic activity"; a cromaticidade da velocidade (correlação RV–CRX) é mais comum em gigantes que em anãs M.

### 1. Introdução (p. 1–2)

- Primeiro sistema planetário em torno de outra estrela: Wolszczan & Frail (1992), planetas de massa terrestre em torno do pulsar PSR 1257+12. Primeiro planeta em estrela do tipo solar: Mayor & Queloz (1995), Júpiter quente em 51 Pegasi, fruto de décadas de desenvolvimento da técnica de velocidade radial (Griffin 1967; Griffin & Griffin 1973; Baranne et al. 1979; Serkowski et al. 1979; Campbell & Walker 1979; Campbell et al. 1988; Latham et al. 1989; Baranne et al. 1996; Marcy & Butler 1996).
- "over 6400 known exoplanets" (nota de rodapé: NASA Exoplanet Archive); exoplanetas são comuns (Gillis et al. 2026), mas a amostra é enviesada pelas técnicas e pelas estrelas hospedeiras. Planetas de massa muito baixa continuam difíceis; planetas em estrelas evoluídas ou massivas são difíceis por causa da atividade estelar ou da temperatura alta. Júpiteres quentes são intrinsecamente raros, mas bem representados por serem fáceis de detectar.
- Estrelas evoluídas são escolha óbvia para procurar planetas em estrelas bem mais massivas que o Sol: na sequência principal, temperatura alta e rotação rápida dão linhas esparsas e largas; como subgigantes e gigantes, giram mais devagar, esfriam e têm linhas mais estreitas. Trânsitos rasos tornam essas estrelas menos adequadas a buscas fotométricas. "a sample of about 150 planets around evolved red giants has been assembled through several dedicated RV surveys".
- Júpiteres quentes em estrelas evoluídas: desde Kepler-91 b (Lillo-Box et al. 2014). Cerca de 10% das gigantes têm gigantes gasosos (Johnson et al. 2010; Wolthoff et al. 2022), fração semelhante à de estrelas da sequência principal (Winn & Petigura 2024). A ocorrência cresce com a massa estelar até cerca de 1,9 M☉ e cai fortemente acima disso (Johnson et al. 2010; Reffert et al. 2015; Jones et al. 2016; Wolthoff et al. 2022); cresce com a metalicidade (Hekker & Meléndez 2007; Johnson et al. 2010; Wittenmyer et al. 2017; Wolthoff et al. 2022).
- Interações de maré (Villaver & Livio 2009) reduzem a ocorrência de gigantes em órbitas de 1–12 dias ou menos em estrelas evoluídas (Bryant & Van Eylen 2025): 0,35 ± 0,05% em subgigantes e 0,11 (+0,06/−0,05)% em gigantes vermelhas jovens, contra 0,49 ± 0,28% em estrelas da sequência principal (Borucki et al. 2010).
- Falsos positivos em gigantes vermelhas, "The three best-studied cases": γ Draconis — observada por Hatzes et al. (2018) entre 2003 e 2011, variações coerentes de 702 dias, interpretáveis como planeta de m sen i = 10,7 MJup, não confirmadas por medidas de 2011–2017; Aldebarã — companheiro de m sen i = 6,47 ± 0,53 MJup, a 1,46 ± 0,27 ua (P = 628,96 ± 0,90 d, e = 0,10 ± 0,05), detectado por Hatzes et al. (2015) com medidas de quase 34 anos, rejeitado por Reichert et al. (2019) com mais dados; 42 Draconis — planeta de Döllinger et al. (2009) mostrado falso positivo por Hatzes et al. (2025) com fotometria do Diffuse Infrared Background Experiment (DIRBE), a bordo do Cosmic Background Explorer (COBE). Nesses casos o sinal não se manteve coerente (mudou de amplitude ou de fase); em 42 Dra a fotometria também descartou o planeta. Esses falsos positivos também enviesam as taxas de ocorrência. "The true origin of this type of long-term RV variability in evolved red giants is not yet known."
- Hatzes & Cochran (1993): variações de longo período e baixa amplitude em gigantes vermelhas (identificadas por Walker et al. 1989) podem vir de modulação rotacional por mancha, pulsações não radiais ou companheiros de massa planetária. Hatzes (1996): o bissetor de linhas (BIS) distingue deslocamento Doppler de oscilações não radiais (NRO) desde que R > 100.000 e S/N > 500.
- Modos convectivos oscilatórios (Saio et al. 2015), propostos para os longos períodos secundários de gigantes vermelhas luminosas (Wood et al. 1999), foram sugeridos como causa (Hatzes et al. 2018; Reichert et al. 2019). Spaeth et al. (2024) criaram um código que simula o efeito de NRO em espectros de alta resolução e o aplicaram a uma anã marrom em torno da gigante de aglomerado NGC 4349 No. 127.
- Histórico do sistema: companheiro de massa planetária anunciado por Niedzielski et al. (2009), que também sugeriu outro objeto mais distante. A solução preliminar de dois planetas mostrou-se dinamicamente instável em longo prazo (Antoniadou & Voyatzis 2016), embora configurações estáveis possíveis tenham sido identificadas. O novo trabalho usa um conjunto "substantially larger" do HET (Ramsey et al. 1998) e de seu HRS (Tull 1998), dados de arquivo do HARPS de Perdelwitz et al. (2024) e massa estelar atualizada.

### 2. Parâmetros estelares (p. 2)

- HD 102272 = BD+14 2434 = TYC 870-114-1, da amostra do PennState–Toruń Planet Search (Niedzielski et al. 2007; Niedzielski & Wolszczan 2008a,b).
- Zieliński et al. (2012): Teff = 4908 ± 35 K; log g = 3,07 ± 0,12; [Fe/H] = −0,26 ± 0,08, em "very good agreement" com Mortier et al. (2013) e Perdelwitz et al. (2024).
- Adamczyk et al. (2016): M = 1,01 ± 0,12 M☉; R = 8,0 ± 2,1 R☉; log L/L☉ = 1,63 ± 0,12. Massa "almost identical" à de Mortier et al. (2013); luminosidade e raio em "excellent agreement" com Gaia Collaboration et al. (2018). (Na seção 4.2, p. 8, o raio aparece como 8,02 ± 2,14 R☉ — mesmo valor com mais casas.)
- v sen i = 2,1 ± 0,9 km/s (Adamów et al. 2014) → período de rotação máximo, "face value", de 193 ± 98 d.
- Modos p previstos (Kjeldsen & Bedding 1995): período de cerca de cinco horas, amplitude de cerca de 10 m/s, amplitude fotométrica de 0,3 mmag na banda V.

### 3. Dados (p. 2–6)

3.1 Observações (p. 2)
- HET de 9,2 m e seu HRS, em modo de fila (Shetrone et al. 2007). Temporada 1: 40 épocas em 1.827 dias, de fevereiro de 2004 a fevereiro de 2009. Temporada 2: 18 épocas em 890 dias, de dezembro de 2010 a maio de 2013. Dados na Tabela A.1.
- Duas épocas com o HARPS-N, "as part of the TAPAS project", em dezembro de 2017 e janeiro de 2018. Como as observações não continuaram e havia 24 épocas do HARPS na mesma temporada, "the two HARPS-N epochs were ultimately excluded from the analysis".
- Arquivo público do HARPS (Perdelwitz et al. 2024): temporada 3, 24 épocas em 989 dias, de junho de 2016 a março de 2019.

3.2 Dados do HRS (p. 3)
- Redução com rotinas padrão do IRAF; velocidades e BIS pela técnica da célula de iodo (I2) (Marcy & Butler 1992; Butler et al. 1996), conforme Nowak (2012) e Nowak et al. (2013). BIS dos mesmos espectros: linhas de iodo removidas dividindo cada ordem pelo flat de iodo deslocado (Martínez Fiorenzano et al. 2005); diferenças de perfil instrumental não modeladas; BIS a partir do bissetor da função de correlação cruzada (CCF) com máscara numérica.
- As velocidades do HRS não foram publicadas em 2009; as atuais "are not identical to those reported in that paper", recalculadas com o código ALICE (Nowak 2012; Nowak et al. 2013).
- 58 épocas do HRS, incerteza média de 7 m/s; a amplitude do sinal é "more than 50 times greater than the typical RV uncertainty".
- BIS mede assimetria de linha (mistura de linhas, manchas, oscilações, pulsações, granulação; Gray 2005); é ferramenta para manchas e binárias de fundo (Queloz et al. 2001; Santos et al. 2002; Santerne et al. 2015; Günther et al. 2018), mas "less sensitive" em gigantes de rotação lenta como HD 102272 (Santos et al. 2003, 2014).
- Ca II H&K fracas demais no HRS para gigantes vermelhas; usou-se o índice Hα dos espectros vermelhos (Gomes da Silva et al. 2012; Robertson et al. 2013; procedimento de Maciejewski et al. 2013). HRS não é estabilizado em temperatura nem pressão; Hα é fraca em gigantes K e sujeita a efeitos instrumentais; por isso, índice de controle na linha Fe I λ654,6239 nm, insensível à atividade.

3.3 Dados do HARPS (p. 3)
- 24 observações do arquivo público (Perdelwitz et al. 2024), reduzidas localmente com serval (Zechmeister et al. 2018). Indicadores do programa oficial (DRS): FWHM, contraste e BIS; do serval: índice cromático (CRX), largura diferencial de linha (dLW) e índice Hα. A equipe calculou um índice S_HK "Mount-Wilson-like".
- Incerteza média "typically below 2 m s−1". BIS e Hα do HARPS não são comparáveis diretamente aos do HRS.

3.4 Resumo da amostra (p. 3–4)
- Para exibição, média ponderada pelo inverso da variância subtraída de cada conjunto (figura 1); o ajuste usa um deslocamento de zero livre por instrumento, marginalizado.
- Amplitudes por temporada: 395, 378 e 345 m/s (pico a pico). "This similarity suggests that the observed RV variations are persistent". Amplitudes ≈ 35–40 vezes a dos modos p; período ≈ 600 vezes o de ~5 h. Periodicidade de ≈128 d em cada temporada e no conjunto, pico mais forte nos periodogramas GLS (Zechmeister & Kürster 2009). Pico significativo se FAP < 0,1%; níveis de 10%, 1% e 0,1% analíticos (Baluev 2008). Cadência esparsa, observações separadas tipicamente por 2–6 semanas: os modos p não são resolvidos e entram como jitter.
- Picos por conjunto, na figura 2 (p. 3): HRS temporada 1 (n = 40, MJD 53042–54869) 128,1 d; HRS temporada 2 (n = 18, MJD 55549–56440) 129,5 d; só HARPS (n = 24) 128,5 d; todo o HRS (n = 58) 128,3 d; tudo (n = 82) 128,3 d.

3.5 Resumo dos indicadores (p. 4)
- HRS: nenhuma correlação com a velocidade — BIS r = −0,06, p = 0,65 (0,654 na figura); Hα r = +0,10, p = 0,45 (0,452); Fe r = −0,01, p = 0,93 (0,934). Limiar adotado: p < 0,02 para correlação de Pearson significativa, "while recognising the limitations imposed by the small sample size". Periodogramas do HRS (figura B.1) sem periodicidade semelhante.
- HARPS: sem correlação significativa com DRS BIS (r = −0,29, p = 0,164), DRS FWHM (r = +0,47, p = 0,022), contraste (r = −0,34, p = 0,109), Hα (r = +0,11, p = 0,612), dLW (r = +0,42, p = 0,039, "statistically insignificant"). Correlação positiva significativa com CRX (r = +0,75, p < 0,001) e anticorrelação significativa com S_HK (r = −0,67, p < 0,001). dLW, DRS FWHM e DRS contraste quase perfeitamente correlacionados entre si (|r| = 0,99, p < 0,001), como em Zechmeister et al. (2018).
- Outros valores da matriz HARPS (figura 3, p. 5): CRX–dLW −0,07 (p = 0,752); CRX–Hα +0,33 (0,120); dLW–Hα −0,60 (0,002); S_HK–CRX −0,53 (0,008); S_HK–dLW −0,40 (0,053); S_HK–Hα −0,15 (0,476); FWHM–Hα −0,58 (0,003); FWHM–S_HK −0,41 (0,049); contraste–Hα +0,65 (<0,001); DRS BIS–CRX −0,48 (0,018); ΔFe–RV +0,47 (0,022); ΔFe–CRX +0,57 (0,004); ΔFe–S_HK −0,59 (0,002); ΔFe–Hα +0,36 (0,080); ΔFe–DRS BIS −0,30 (0,157). Matriz HRS: BIS–Hα −0,00 (0,978); IFe–BIS −0,25 (0,060); IFe–Hα +0,15 (0,282).
- Periodogramas das 24 épocas do HARPS (figura 4): pico mais forte da velocidade em 128,50 d. CRX, dLW, FWHM e contraste com potência acima do FAP de 0,1% perto de 128,50 d, mas picos mais fortes em outro lugar: CRX perto de 39,5 d; dLW, FWHM e contraste perto de 214–217 d. Hα e S_HK sem potência significativa no período. Bootstrap com 10^5 permutações: FAP abaixo de 10^−5 em 128,5 d para RV, dLW, FWHM e contraste, e 7 × 10^−5 para CRX; "Given the small number of observations (24 epochs obtained over 10 nights), these values should be regarded as optimistic".

3.6 Indicadores do HARPS e processo gaussiano (p. 4–5)
- dLW e CRX com potência no período de 128,5 d, picos mais fortes perto de 217 d e 39,5 d: "Therefore, an activity origin of the RV signal must be taken seriously."
- Método (Rajpaul et al. 2015): uma única função latente G(t), processo gaussiano com covariância quase periódica (Eq. 1: k(t,t′) = exp[−(t−t′)²/2τ² − sen²(π(t−t′)/P_GP)/2w²]); cada observável y_j(t) = C_j + a_j G(t) + b_j Ġ(t), j ∈ {RV, CRX, dLW, Hα} (Eq. 2). Compara-se o modelo só de atividade com o mesmo modelo mais uma senoide de 128,5 d na velocidade (aproximação circular, pois e_b ≈ 0,03).
- Evidências bayesianas Z com dynesty (Speagle 2020). Escala (Trotta 2008): Δ ln Z ≳ 2,5 moderada; ≳ 5 forte. A evidência penaliza automaticamente os dois parâmetros extras (amplitude K e fase).
- Resultados (figura 5): só RV, Δ ln Z = 1,7, inconclusivo ("with just 24 points from 10 nights of observations, an unconstrained quasi-periodic process is flexible enough to reproduce the RVs, whatever their origin"); com indicadores, o modelo só de atividade "becomes locked onto a GP period of ∼64 d and can no longer account for the RVs"; RV + dLW 14,3; RV + Hα 6,9; RV + os três 13,1 (preferência forte); RV + CRX 3,4 (moderada). Semiamplitude recuperada K = 179 (+26/−29) m/s, que concorda com a do ajuste da Tabela 1.
- Ressalva dos autores: "given the small number of epochs, this should be regarded as a useful check against an activity origin rather than as a validation."

3.7 Fotometria ASAS e ASAS-SN (p. 5–6)
- ASAS 3 (Pojmanski 1997), banda V, quase 6,5 anos (dezembro de 2002 a julho de 2009), linha de base de 2.400,63 d; 328 pontos de grau A e B; após corte por desvio absoluto mediano (MAD) e agrupamento de 1 dia, 299 pontos (326 após o corte, na figura B.3). V médio = 8,69 ± 0,03 mag, rms de 0,02 mag. Cobertura de ≈19 períodos de 128,5 d; nenhum sinal significativo.
- ASAS-SN (Shappee et al. 2014), outubro de 2013 a novembro de 2018 (1.858,96 d), 1.684 pontos na banda V (excluindo a câmera "bb"), "roughly contemporaneous" com os dados do HARPS; após corte e agrupamento, 481 pontos. V médio = 8,88 ± 0,04 mag, rms de 0,09 mag, "attributed to different ASAS-SN camera configurations".
- Os periodogramas são dominados por condições sazonais: ASAS 3, picos na faixa de "aliases" anuais (330–360 d; pico em 333,411 d); ASAS-SN, sinal mais forte de longo prazo e "presumably of instrumental origin" (2.583,1 d). Picos dentro dos níveis de FAP. Após pré-branqueamento, maior pico residual em 7,098 d (ASAS 3) e 94,2692 d (ASAS-SN). Senoide do sinal mais forte: amplitude de cerca de 0,005 mag (ASAS 3) e 0,02 mag (ASAS-SN), o que "sets limits on the putative spot size". Regiões de "aliases" lunares mensais e quinzenais marcadas.
- Conclusão: "no significant periodicity was found similar to that present in RV, resembling transits, star spots, or pulsations."

### 4. Análise e resultados (p. 6–9)

4.1 Modelagem Doppler (p. 6–7)
- 2009: 35 épocas em cerca de 1.500 d. Agora: 82 épocas em 5.506 d, de fevereiro de 2004 a março de 2019 ("nearly 15 years"), em três temporadas.
- GLS dominado por 128,5 d; nos resíduos, pico mais forte perto de 1.800 d (1.780,8 d na figura 6); por isso, segundo planeta no modelo.
- Integração completa de N corpos ajustada simultaneamente aos dados: rebound (Rein & Liu 2012), integrador IAS15 de passo variável (Rein & Spiegel 2015), que conserva energia à precisão de máquina. Amostragem com dynesty. Espaço de 15 parâmetros: massa estelar, elementos orbitais dos dois planetas na parametrização (h, k) = (e sen ω, e cos ω), deslocamentos dos dois instrumentos e jitter por instrumento. 65 épocas agrupadas por noite (55 do HRS, 10 do HARPS); 500 pontos vivos; parada quando a log-evidência restante estimada < Δ ln Z = 0,5.
- Tabela 1 (p. 7), solução dinâmica:
  - Estrela: M⋆ = 1,01 ± 0,12 M☉.
  - Planeta b: Pb = 128,448 (+0,040/−0,049) d; Kb = 180,8 (+3,2/−3,4) m/s; eb = 0,031 (+0,010/−0,012); ωb = 87 ± 20°; ab = 0,501 ua; mb sen i = 4,52 ± 0,35 MJup.
  - Planeta c: Pc = 1824 (+115/−98) d (≈ 5,0 anos, no texto); Kc = 21,4 (+5,9/−5,2) m/s; ec = 0,23 (+0,22/−0,16); ωc = 188 (+71/−90)°; ac = 2,94 ua; mc sen i = 1,25 ± 0,34 MJup.
  - Instrumentos: γHRS = 22,7 ± 3,7 m/s; γHARPS = 36,9 (+10,7/−9,5) m/s; σj,HRS = 16,8 (+2,3/−1,9) m/s; σj,HARPS = 25,0 (+11,6/−6,8) m/s.
- "Planet b is tightly constrained"; órbita "nearly circular". Pc consistente com o pico residual (figuras 6 e B.5), mas ec e ωc "remain poorly constrained because of the limited orbital phase coverage". Semieixos "0.50 and 2.94 au" no texto. Pc/Pb ≈ 14,2, "well away from any low-order mean-motion resonance". Resíduos do ajuste: RMS = 17,2 m/s (figura 7).
- Dois planetas contra um (kepleriano único, mesmo procedimento): Δ ln Z = 1,45 ± 0,28, "weak evidence (Trotta 2008)". "These data do not strongly favour the two-planet model over the single-planet model. Therefore, we present the outer signal as a candidate." Só parte da órbita é coberta; o máximo da segunda temporada é definido por uma única época (MJD = 56440,19), separada da anterior por 468 d.

4.1.1 Comparação com a solução kepleriana (p. 7)
- Modelo de N corpos contra kepleriano nos mesmos parâmetros de máximo a posteriori (figura B.6): resíduo com modulação senoidal de longo período, do acoplamento gravitacional secular entre os planetas. "This is a genuine physical effect, but it is entirely negligible at the current measurement precision." Não faz diferença prática nos parâmetros.
- Números da figura B.6: legenda, rms de 0,230 m/s em 15 anos, "more than two orders of magnitude lower than the highest fitted instrumental jitter"; painel inferior, "RMS = 0.0644 m/s max = 0.2042 m/s" (ver inconsistências, seção 9).

4.1.2 Estabilidade de longo prazo (p. 7)
- Teste com a solução de máximo a posteriori, "solely to demonstrate that the proposed fit is dynamically stable"; não é evidência da existência de c, mas uma solução instável teria descartado a hipótese.
- Separação mútua de Hill Δ = 11,6 RH, bem acima do limiar de 2√3 RH ≈ 3,46 RH (Gladman 1993); todas as amostras da posterior satisfazem o critério. MEGNO ⟨Y⟩ ≈ 2,00 no melhor ajuste: movimento quase periódico, não caótico (Cincotta & Simó 2000). Critério de déficit de momento angular (Laskar & Petit 2017) satisfeito "by a large margin": déficit total < 4,4% do valor crítico.

4.2 Oscilações não radiais (p. 7–8)
- O período de ≈128,5 d aparece também nos diagnósticos de forma de linha e cromáticos do HARPS. "A genuine orbital Doppler shift should move the entire spectrum nearly rigidly, whereas stellar surface velocity fields can produce wavelength-dependent RV shifts and line-width variations."
- Nem Hα nem S_HK mostram potência no período, mas ele coincide com potência em CRX e dLW (e DRS FWHM e contraste): "This argues against a purely Doppler interpretation".
- NRO: padrão de harmônicos esféricos Yℓm (ℓ grau angular, m ordem azimutal); para modos mistos dominados pela gravidade, k ≡ vh/vr pode ser muito grande; a integração no disco desloca e distorce linhas e pode gerar sinal em CRX. Relação RV–CRX observada positiva (r = 0,75, p < 0,001).
- Código pyoscillot (Spaeth et al. 2024, que propuseram NRO para NGC 4349 No. 127): espectros sintéticos integrados no disco passados pelo serval. Modo adotado: setorial (ℓ, m) = (1, +1), i = 90°, k = 2410, da relação de modos g de baixa frequência k ≈ GM⋆/(ω²R⋆³), ω = 2π/Posc (Eq. 3), com M⋆ = 1,01 ± 0,12 M☉, R⋆ = 8,02 ± 2,14 R☉ e Posc = 128,5 d; propagando incertezas, k = 2,4 (+4,4/−1,4) × 10³. Parâmetros dos espectros sintéticos: Teff = 4800 K, log g = 2,5, [Fe/H] = −0,5, v sen i = 2,1 km/s ("grid approximations" de Zieliński et al. 2012); vr = 0,175 m/s; Nϕ = 48 fases; grade Nstar = 75; sem perturbação de temperatura.
- RV e CRX sintéticos fortemente correlacionados na fase (r = 0,996). Período de melhor ajuste: 129,3 d (ajuste conjunto RV, CRX, dLW) e 128,15 d (só RV) — "a consistency check rather than an independent determination of the period".
- Tabela 2 (p. 8), amplitudes pico a pico, sintético/observado/razão: RV 351,7/346,1 m/s/1,02; CRX 40,0/83,0 m s⁻¹ Np⁻¹/0,48; dLW 245,5/63,3 m² s⁻²/3,88 (valores brutos). Com fator f_dLW = 0,235, dLW sintético = 57,7 m² s⁻², perto de 63,3. CRX sem reescalonamento: o modelo subestima a razão CRX/RV "by about a factor of two"; a linha sintética capta o sinal e a morfologia aproximada, mas "remains too shallow".
- Conclusão da seção: NRO "physically plausible and important to consider", mas sem reproduzir quantitativamente a razão CRX/RV; "NROs cannot be ruled out, but neither can they be claimed to provide a complete explanation of the 128.5 d signal."

4.3 Manifestação de campo magnético (p. 9)
- S_HK correlaciona com a velocidade (r = −0,67, p = 3,4 × 10⁻⁴), mas sem periodicidade alguma: "erratic variations".
- Reiners et al. (2013): a amplitude do sinal de velocidade pelo efeito Zeeman pode igualar a do contraste de temperatura (campo de mancha de ∼1000 G ≈ contraste de ∼1000 K), e o sinal de manchas frias e magnéticas cresce com o comprimento de onda — o que ocorre no CRX de HD 102272. Kossakowski et al. (2022) invocaram isso para a correlação RV–CRX positiva de AD Leo.
- "no measurements of the strength of the surface magnetic field are available for our target". Gigantes G e K grandes e lentas não devem ter campos fortes, mas há exemplos: EK Eri, 100 G (Aurière et al. 2008), variações de cerca de 100 m/s com o período de rotação e correlação RV–BIS positiva (Dall et al. 2005); Pólux (β Gem), campo detectado (Aurière et al. 2009), companheiro planetário em órbita de 589,7 ± 3,5 d, mas campo que varia com período de rotação de 660 ± 15 d, próximo ao do sinal (Aurière et al. 2021).
- Método de Robinson (1980), como em Doyle et al. (2014): par de linhas com fatores de Landé alto e baixo. Fe I λ6842 Å (g = 2,5; 2,50 na figura 12) e Fe I λ6810 Å (0,86). A linha sensível parece mais larga, mas as linhas diferem em intensidade; por isso, só as variações da diferença de largura. ΔFe = FWHM(λ6842) − FWHM(λ6810), em km/s. FWHM ajustadas dos perfis somados das 24 épocas: 8,63 e 8,36 km/s (figura 12).
- ΔFe contra velocidade (24 épocas): "the correlation is weak and statistically insignificant (r = +0.47, p = 0.022)", mas "nevertheless intriguing". ΔFe correlaciona significativamente com CRX (r = +0,57, p = 0,004) e S_HK (r = −0,59, p = 0,002).

### 5. Discussão (p. 9–12)

- Variações de curto período em gigantes (modos p: Kjeldsen & Bedding 1995, Corsaro et al. 2013; oscilações multimodais: Buzasi et al. 2000; "flicker" de granulação: Corsaro et al. 2017, Tayar et al. 2019; NRO de baixa amplitude/modos mistos: Dziembowski et al. 2001, Hekker et al. 2006, De Ridder et al. 2009), de horas a dias, não são resolvidas com baixa cadência e viram jitter; observáveis em fotometria de CoRoT, Kepler e TESS, com determinações de massa precisas.
- Variações de longo período são "a more serious problem", podem gerar falsas detecções. Processos invocados: manchas girando (Vogt et al. 1987; Walker et al. 1992; Saar & Donahue 1997; Hatzes 2002), com período próximo ao de rotação e variação de brilho; pulsações radiais (períodos curtos demais em gigantes como HD 102272; Cox et al. 1972; Hatzes & Cochran 1993); modos convectivos oscilatórios (modos g não adiabáticos em gigantes com log L/L☉ ≥ 3; Saio et al. 2015; Takayama & Ita 2020 para os longos períodos secundários de estrelas do ramo assintótico e gigantes K5–M mais brilhantes que log L/L☉ ∼ 2,7, identificados pelo MACHO, Wood et al. 1999, e pelo OGLE, Soszyński 2007, 2009, 2011, 2013; alternativa: binaridade com objetos de baixa massa, Soszyński et al. 2021); NRO (Hatzes 1996; Hatzes & Cochran 1999; Spaeth et al. 2024).
- Em HD 102272: jitter de ∼17 m/s no HRS, "in good agreement" com Kjeldsen & Bedding (1995); período de ∼5 h não resolvido.
- Mancha: período de rotação máximo 193 ± 98 d; sem sinal fotométrico (até 0,02 mag), sem correlação ou periodicidade em Hα (HRS e HARPS) e com correlação RV–CRX positiva, "a spot rotating with the star may be excluded". Uma mancha capaz de explicar o sinal cobriria cerca de 12% da superfície (Hatzes 2002), com variação de cerca de 0,11 mag, "easily detectable even with the available ASAS photometry".
- Modos r (Rossby; Saio et al. 2018; Lanza et al. 2019): com Prot ≲ 193 d poderiam, em princípio, dar 128,5 d, mas só imitam deslocamento distorcendo o perfil; esperar-se-ia variação de BIS maior que a da velocidade; o BIS do HRS não mostra sinal, com limite superior de 22 m/s na semiamplitude, contra 181 m/s na velocidade: "an r-mode is an unlikely cause".
- Modos convectivos/longos períodos secundários: log L/L☉ = 1,63 ± 0,12, "apparently insufficiently evolved"; R⋆ = 8,0 ± 2,1 R☉, bem menor que ∼21 R☉, abaixo do qual Döllinger & Hartmann (2021) acharam candidatos em ampla faixa de períodos; os casos duvidosos envolvem estrelas maiores, com períodos de 300–800 d.
- "Since there is no correlation between RV and BIS, DRS FWHM, DRS contrast, or dLW, and no periodic signal similar to that in RV is present in BIS, our Doppler interpretation is justified." Sem mancha, sem periodicidade em S_HK ou Hα. "The observed RV variations show a stable amplitude and phase over 15 years." Amplitude ∼40 vezes a dos modos p; período ∼600 vezes mais longo; ∼128 d no conjunto e nas três temporadas.
- Solução dinâmica estável: m sen i ≈ 4,52 MJup, a ≈ 0,501 ua (e ≈ 0,031), e candidato m sen i ≈ 1,25 MJup, a ≈ 2,94 ua (e ≈ 0,23). Após retirar as duas órbitas, nenhum sinal residual semelhante.
- "The main source of doubt": correlações RV–CRX e RV–S_HK e sinal periódico semelhante em CRX e dLW (DRS FWHM e contraste). A correlação forte e o período significativo fazem de HD 102272 "an even more extreme example of a possible NRO candidate than the putative brown dwarf orbiting the cluster giant NGC 4349 No. 127".
- Correlação RV–CRX surge quando a velocidade depende do comprimento de onda (da ordem do espectro); quando observada, é tipicamente negativa, manifestação de mancha girando (Zechmeister et al. 2018). Jeffers et al. (2025), CARMENES: 215 anãs M, 39 (18 ± 3%) com correlação CRX–RV forte a moderada, 13 (6 ± 2%) lineares, todas com gradiente negativo.
- Busca no banco público do HARPS (Perdelwitz et al. 2024): 96 anãs M (log g > 4,5 e 2380 K ≤ Teff ≤ 3850 K, ao menos 20 épocas de RV e CRX), só 7 (7 ± 3%) com correlação significativa (p < 0,02); só GJ 606 positiva (r = 0,62, p = 0,001). Gigantes: entre 529 com log g < 3,5, 65 com mais de 20 medidas de RV e CRX (após remover pontos discrepantes); 27 (42 ± 8%) com correlação significativa (p < 0,02), "a much higher fraction" que nas anãs M; 18 negativas e 9 positivas. Oito gigantes com planetas conhecidos mostram correlação negativa. Entre as nove positivas ("33 ± 11% of cases of statistically significant CRX–RV correlations among giant stars with log g < 3.5"), quatro hospedeiras de candidatos: HD 175541, HD 4313, HD 5891 e HD 102272.
- Tabela 3 (p. 10), N(ΔFe), ΔFe somado [km/s], r e p ΔFe–RV, N(CRX), r e p CRX–RV:
  - HD 102272: 24; 0,262; 0,466; 0,022; 24; 0,745; < 0,001
  - HD 5891: 25; 0,207; −0,265; 0,200; 25; 0,840; < 0,001
  - HD 4313: 40; −0,222; 0,094; 0,563; 40; 0,372; 0,0181
  - HD 175541: 76; 0,006; −0,103; 0,378; 76; 0,285; 0,0124
  - HD 11977: 280; −0,207; −0,164; 0,006; 290; −0,424; < 0,001
  - HD 100655: 42; −0,057; −0,102; 0,522; 42; −0,768; < 0,001
- Em gigantes, a correlação RV–CRX é mais comum que em anãs M, "which are known to exhibit magnetic activity and rotate more rapidly", e há correlações positivas, ao contrário das anãs M. A positiva pode vir de NRO (Spaeth et al. 2024) ou do efeito Zeeman (Reiners et al. 2013). A simulação reproduziu a correlação positiva e sua fase, mas não a amplitude de CRX: NRO explica as variações "only qualitatively"; quantitativamente, "only a fraction of the observed CRX gradient". "We therefore consider it less likely than the planetary interpretation."
- Correlação CRX–RV positiva não prova NRO: Kossakowski et al. (2022) viram sinais opostos para AD Leonis (M3.0 V) conforme o instrumento e a faixa (CARMENES e HARPS) e talvez a época; mudança de sinal depende do mecanismo dominante (NRO ou Zeeman); "It is, however, unclear how such effects could vary for the same star with time and wavelength range." Discrepâncias semelhantes em GJ 3379 (Zechmeister et al. 2018) e K2-18 (Radica et al. 2022).
- Zeeman: ΔFe "very well correlated with CRX and S_HK" (figura 3), sem sinal periódico semelhante ao da velocidade (figura 4). "The ∆Fe–CRX correlation suggests that Zeeman broadening may be responsible for the observed chromaticity." Não é prova, mas "casts doubt on the NRO hypothesis". Correlação "intriguing" entre ΔFe e S_HK.
- Especulação declarada: NRO e Zeeman ao mesmo tempo. Navalha de Occam: deslocamentos reais, movimento kepleriano de companheiros de baixa massa, "with some perturbations of generally unknown origin", possivelmente NRO (correlação RV–CRX e coperiodicidade) ou Zeeman (indícios de campo e correlação com CRX).
- Planeta b, "if indeed real", a apenas 13,4 R⋆ de uma gigante evoluída com atmosfera convectiva estendida: "a scaled-up version of a hot-Jupiter system". Provavelmente interage com bolhas quentes magnetizadas, presentes por períodos limitados no vento da estrela (Suzuki 2007; Suzuki et al. 2025), o que "might at least qualitatively explain the behaviour of S_HK (correlated with RV but not periodic)". Conclusões "somewhat consistent" com Delgado Mena et al. (2023).
- "Obviously, planet c needs confirmation, as only a fraction of its orbital phase is covered by our observations." HD 102272 é "an interesting object for testing various scenarios of long-term activity in red giants and warrants further observations".

### 6. Conclusões (p. 12)

- Solução de dois planetas dinamicamente estável: companheiro de m sen i = 4,52 ± 0,35 MJup "remains the most likely explanation for the 128.5 d signal"; o companheiro externo de Niedzielski et al. (2009) "is excluded"; candidato de m sen i = 1,25 ± 0,34 MJup em órbita de 1.824 d, "which remains to be confirmed".
- "Applying a GP analysis to the HARPS data, we exclude the possibility that the observed RV signal is caused by stellar activity alone."
- NRO com pyoscillot não reproduziu a amplitude de CRX; "indication of the Zeeman effect as an alternative explanation for the positive RV–CRX correlation".
- Banco público do HARPS: 7 ± 3% das anãs M com correlação RV–CRX (semelhante aos 6 ± 2% de Jeffers et al. 2025), todas negativas menos GJ 606 (1 ± 1% das anãs M); gigantes, 42 ± 8% com correlação e 14 ± 5% com correlação positiva. "We stress the need for further observations to study the system in more detail."

### Disponibilidade de dados, agradecimentos (p. 12)

- Velocidades, bissetores e índices do HRS (Tabela A.1) no Zenodo, doi:10.5281/zenodo.24943308 (a referência aparece como "(?)" no PDF, citação não resolvida).
- Agradecimentos: árbitro anônimo; observações do HET, do Telescopio Nazionale Galileo (TNG), operado em La Palma pela Fundación Galileo Galilei do INAF no Observatorio del Roque de los Muchachos do IAC, e do ESO nos programas 097.C-0090(A), 0100.C-0414(B), 0101.C-0232(A) e 0102.C-0338(C). O HET é projeto conjunto da Universidade do Texas em Austin, Penn State, Stanford, Ludwig-Maximilians-Universität München e Georg-August-Universität Göttingen, com nome em homenagem a William P. Hobby e Robert E. Eberly. E. Villaver: projeto DISCOBOLO, Ministerio de Ciencia, Innovación y Universidades da Espanha, PID2021-127289NB-I00. IRAF (NOAO/AURA/NSF), SIMBAD (CDS) e NASA ADS.

### Apêndices (p. 14–18)

- Tabela A.1 (p. 14): velocidades e indicadores do HRS, "To be available in the electronic version only. The first 10 rows are presented." Primeira época MJD 53042,48616, RV −102,76 ± 9,47 m/s, BIS −22,87 ± 13,58 m/s, IHα 0,0360 ± 0,0016, IFe 0,0133 ± 0,0010. As dez linhas vão até MJD 53889,16768 (RV 180,94 ± 6,84 m/s).
- Figuras B.1 a B.6 (seção 8).

### Contas da reportagem (refeitas; marcar "pelas contas da reportagem")

- 128,448 d ≈ 4,2 meses; 1.824 d ≈ 5,0 anos (o artigo diz ≈ 5,0 anos).
- 0,501 ua ≈ 75 milhões de km; 2,94 ua ≈ 440 milhões de km.
- 4,52 MJup ≈ 1.440 massas terrestres; 1,25 MJup ≈ 400 massas terrestres (1 MJup ≈ 317,8 M⊕).
- Raio de 8,0 R☉ ≈ 5,6 milhões de km ≈ 0,037 ua; 0,501 ua ≈ 13,5 raios estelares (o artigo dá 13,4 R⋆, compatível).
- Visto do planeta b, o disco da estrela teria cerca de 8,5° de diâmetro, cerca de 16 vezes a largura aparente do Sol visto da Terra (0,53°).
- log L/L☉ = 1,63 → cerca de 43 vezes a luminosidade solar; no planeta b, cerca de 170 vezes a radiação que a Terra recebe do Sol; no candidato c, cerca de 5 vezes.
- [Fe/H] = −0,26 → cerca de 55% da proporção de ferro do Sol.
- Δ ln Z = 1,45 → razão de chances de cerca de 4 para 1 a favor de dois planetas, supondo chances iguais a priori. (Usar com cuidado; o artigo só diz "weak evidence".)
- Linha de base de 5.506 d ≈ 15,1 anos ≈ 43 órbitas de b e ≈ 3 períodos de c; as lacunas, porém, deixam partes da órbita de c sem medida (o artigo diz que só parte da órbita foi coberta).
- Kb = 180,8 m/s ≈ 14 vezes o balanço que Júpiter impõe ao Sol (cerca de 12,5 m/s; contexto).
- Kepler com M = 1,01 M☉: P = 128,448 d → a ≈ 0,500 ua; P = 1.824 d → a ≈ 2,93 ua; massas mínimas recalculadas com K, P, e: 4,52 e 1,26 MJup — os números da Tabela 1 fecham.
- Separação de Hill recalculada: 11,6 raios de Hill mútuos — fecha.
- Distância (NASA Exoplanet Archive, não está no PDF): 347,1 pc ≈ 1.130 anos-luz.

## 3. Citações possíveis (original, com página)

1. "We find a consistent 128.5-day periodic signal in the RVs and propose a planet as the most likely explanation for this signal." (p. 1, resumo)
2. "We further present evidence of another candidate companion in a 1824 d orbit." (p. 1, resumo)
3. "Some of the planets reported around red giants have since turned out to be false positives caused by intrinsic stellar variability." (p. 2)
4. "The true origin of this type of long-term RV variability in evolved red giants is not yet known." (p. 2)
5. "Therefore, an activity origin of the RV signal must be taken seriously." (p. 4)
6. "Therefore, it is clear that, even when given every opportunity to explain the 128.5 d RV variation, the stellar activity indicators failed to account for it on their own, and a separate 128.5 d component with a planetary amplitude was required." (p. 5)
7. "We note, however, that, given the small number of epochs, this should be regarded as a useful check against an activity origin rather than as a validation." (p. 5)
8. "These data do not strongly favour the two-planet model over the single-planet model. Therefore, we present the outer signal as a candidate." (p. 6)
9. "Since the outer signal is only a candidate, this test does not provide evidence of its existence; however, an unstable solution would have conclusively ruled out the planet hypothesis." (p. 7)
10. "This is a genuine physical effect, but it is entirely negligible at the current measurement precision." (p. 7)
11. "A genuine orbital Doppler shift should move the entire spectrum nearly rigidly, whereas stellar surface velocity fields can produce wavelength-dependent RV shifts and line-width variations." (p. 7)
12. "This argues against a purely Doppler interpretation and motivates testing whether a surface velocity field can reproduce the coupled behaviour of RV, CRX, and dLW." (p. 8)
13. "On the basis of the current single-mode calculation, NROs cannot be ruled out, but neither can they be claimed to provide a complete explanation of the 128.5 d signal." (p. 8)
14. "Although the correlation is weak and statistically insignificant (r = +0.47, p = 0.022), the relation between ∆Fe and RV is nevertheless intriguing." (p. 9)
15. "The observed RV variations show a stable amplitude and phase over 15 years." (p. 11)
16. "…makes it an even more extreme example of a possible NRO candidate than the putative brown dwarf orbiting the cluster giant NGC 4349 No. 127…" (p. 11; trecho de frase: "In fact, the strong RV–CRX correlation, together with a statistically significant period similar to that in the RVs in the HARPS data for HD 102272, makes it…")
17. "We therefore consider it less likely than the planetary interpretation." (p. 12, sobre as NRO)
18. "Although this finding is certainly not proof that the CRX–RV correlation originates from the Zeeman effect, it casts doubt on the NRO hypothesis." (p. 12)
19. "…the simplest interpretation (Occam's razor) is based on the assumption that the observed RV displacements are real and represent the Keplerian motion of low-mass companions, with some perturbations of generally unknown origin." (p. 12)
20. "We also note that planet b, if indeed real, orbits HD 102272, an evolved giant with an extended convective atmosphere, at a distance of only 13.4 R⋆, making this system a scaled-up version of a hot-Jupiter system." (p. 12)
21. "Obviously, planet c needs confirmation, as only a fraction of its orbital phase is covered by our observations." (p. 12)
22. "Overall, HD 102272 appears to be an interesting object for testing various scenarios of long-term activity in red giants and warrants further observations." (p. 12)
23. "Applying a GP analysis to the HARPS data, we exclude the possibility that the observed RV signal is caused by stellar activity alone." (p. 12) — citar junto com a nº 7.
24. "We stress the need for further observations to study the system in more detail." (p. 12)
25. "Planets orbiting evolved or massive stars are also difficult to detect because of stellar activity or the high effective temperatures of their host stars." (p. 1)

Atribuição: artigo de cinco autores ("os autores", "a equipe"); Niedzielski é o autor de correspondência. Não há entrevista nem comunicado: toda fala vem do artigo.

## 4. Ressalvas e limitações declaradas pela fonte

- Candidato c: Δ ln Z = 1,45 ± 0,28, "weak evidence"; dados "do not strongly favour" dois planetas; "candidate"; "remains to be confirmed"; "needs confirmation". Só parte da órbita coberta; o máximo da segunda temporada depende de uma única época (MJD 56440,19), após lacuna de 468 d. ec e ωc mal determinados.
- Planeta b: "the most likely explanation", não confirmado; "if indeed real".
- Estabilidade: teste "solely to demonstrate that the proposed fit is dynamically stable"; não é evidência da existência de c.
- Processo gaussiano: com 24 épocas em 10 noites, é "a useful check against an activity origin rather than as a validation"; só com velocidades, inconclusivo (1,7). Bootstrap de FAP "should be regarded as optimistic".
- Indicadores do HARPS: CRX, dLW, FWHM e contraste têm potência no período do sinal; correlações RV–CRX (+0,75) e RV–S_HK (−0,67) significativas: "an activity origin of the RV signal must be taken seriously"; "This argues against a purely Doppler interpretation"; "The main source of doubt".
- NRO: "cannot be ruled out"; o modelo de um único modo, só de velocidade, é simples, e as diferenças de amplitude "should not be over-interpreted"; o dLW exige fator de escala (0,235), como em Spaeth et al. (2024), porque as amplitudes de dLW do serval dependem do espectro-modelo.
- Zeeman: sem medida direta do campo magnético da estrela; ΔFe–RV fraca e não significativa (p = 0,022, acima do limiar p < 0,02); indício "not proof".
- Limiar p < 0,02 adotado "while recognising the limitations imposed by the small sample size".
- HRS: não estabilizado em temperatura nem pressão; efeitos instrumentais podem afetar indicadores; Hα fraca em gigantes K; diferenças de perfil instrumental não modeladas no BIS.
- BIS é indicador menos sensível em gigantes lentas.
- Cadência esparsa (2–6 semanas): modos p não resolvidos, entram no jitter.
- Fotometria ASAS dominada por efeitos sazonais e instrumentais; ASAS-SN com rms de 0,09 mag por mudanças de câmera.
- Período de rotação: 193 ± 98 d é valor máximo "face value".
- Mecanismo de mudança de sinal da correlação RV–CRX numa mesma estrela: "unclear".
- Interação com bolhas magnetizadas do vento: especulação ("likely", "might at least qualitatively explain").
- "We stress the need for further observations".

## 5. Mapa de contexto

- Antecedentes da própria fonte: técnica de velocidade radial (Griffin 1967 a Marcy & Butler 1996); Wolszczan & Frail (1992) e Mayor & Queloz (1995); cerca de 150 planetas em gigantes vermelhas; ocorrência de cerca de 10% de gigantes gasosos em gigantes (Johnson et al. 2010; Wolthoff et al. 2022); pico de ocorrência perto de 1,9 M☉ (Reffert et al. 2015; Jones et al. 2016); efeito da metalicidade; marés reduzem Júpiteres quentes (Villaver & Livio 2009; Bryant & Van Eylen 2025); Kepler-91 b (Lillo-Box et al. 2014).
- Falsos positivos: γ Dra (Hatzes et al. 2018), Aldebarã (Hatzes et al. 2015; Reichert et al. 2019), 42 Dra (Döllinger et al. 2009; Hatzes et al. 2025); exemplos magnéticos: EK Eri (Dall et al. 2005; Aurière et al. 2008), Pólux (Hatzes & Cochran 1993; Larson et al. 1993; Reffert et al. 2006; Aurière et al. 2009, 2021); NRO e NGC 4349 No. 127 (Spaeth et al. 2024); cromaticidade em anãs M (Zechmeister et al. 2018; Kossakowski et al. 2022, AD Leo; Jeffers et al. 2025); GJ 3379 e K2-18 (Radica et al. 2022).
- Histórico do sistema: descoberta por Niedzielski et al. (2009), ApJ 693, 276 (enviada ao arXiv em 9 de outubro de 2008, arXiv:0810.1710): com massa estelar de 1,9 M☉, planeta de massa mínima 5,9 MJup, e = 0,05, a = 0,61 ua, "the most compact one discovered so far around GK-giants"; indícios de um segundo planeta "insufficient to obtain an unambiguous two-orbit solution" (registro do arXiv da descoberta, arquivo de apuração). Instabilidade da solução de dois planetas: Antoniadou & Voyatzis (2016), MNRAS 461, 3822 (arXiv:1606.07743). A busca do arXiv por "HD 102272" também traz "Bisector Measurements of HD 102272" (Nowak, Niedzielski e Wolszczan, arXiv:0902.4551, enviado em 26 de fevereiro de 2009), não citado nas referências do artigo novo.
- Por que os números de b mudaram (explicação da reportagem, não do artigo): a massa mínima por velocidade radial escala com a massa da estrela elevada a 2/3; a massa estelar adotada passou de 1,9 M☉ (2009) para 1,01 M☉ (Adamczyk et al. 2016); o semieixo maior, com a raiz cúbica da massa. As velocidades do HRS também foram recalculadas (ALICE).
- Série TAPAS (registro do arXiv, arquivo de apuração): I (out. 2014, sistema múltiplo em TYC 1422-614-1); II (jul. 2015, gigante super-rica em lítio HD 107028); III (jan. 2016, HD 5583 e BD+15 2375); V (jun. 2017, BD+03 2562 e possível planeta em HD 103485); VI (jan. 2018, HD 238914 e TYC 3318-01333-1, gigantes ricas em lítio); VII (jan. 2021, "Elder suns with low-mass companions", A&A 648, A58); VIII (jul. 2024, companheiro distante no sistema de Júpiter quente HD 118203); IX (este). O IV não apareceu na busca: não afirmar nada sobre ele.
- Programa-mãe: PennState–Toruń Planet Search (PTPS), com o HET/HRS desde 2004 (Niedzielski et al. 2007).
- Implicações e próximos passos apontados pela fonte: confirmar c; mais observações; HD 102272 como laboratório para cenários de atividade de longo prazo em gigantes vermelhas; ΔFe como possível indicador de atividade magnética; a cromaticidade positiva RV–CRX é relativamente comum em gigantes (14 ± 5%) e aparece em quatro hospedeiras de candidatos, o que pesa sobre a confiabilidade de planetas em gigantes. O artigo não trata de habitabilidade.

## 6. Lacunas para o leitor leigo

- Velocidade radial e efeito Doppler. CONTEXTO: estrela e planeta giram em torno do centro de massa comum; a estrela se aproxima e se afasta de nós, e suas linhas espectrais se deslocam para o azul e para o vermelho. Medindo esse deslocamento com espectrógrafos estáveis, obtém-se a velocidade da estrela ao longo da linha de visada. Júpiter faz o Sol balançar cerca de 12,5 m/s; HD 102272 b, segundo o artigo, 180,8 m/s (FONTE).
- Semiamplitude K. CONTEXTO: metade da variação total da velocidade da estrela ao longo da órbita; depende da massa do planeta, do período, da excentricidade e da massa da estrela.
- Massa mínima (m sen i). CONTEXTO: a velocidade radial mede só a componente do movimento na linha de visada; sem saber a inclinação da órbita (i), obtém-se m × sen i, um piso para a massa real. Ela também depende da massa adotada para a estrela — daí a mudança de 5,9 para 4,52 massas de Júpiter entre 2009 e 2026 (FONTE para os números; explicação da reportagem).
- Unidade astronômica e massa de Júpiter. CONTEXTO: 1 ua ≈ 149,6 milhões de km (distância média Terra–Sol); 1 massa de Júpiter ≈ 318 massas terrestres ≈ 1/1.047 da massa do Sol. Mercúrio orbita a 0,39 ua (88 dias), Vênus a 0,72 ua (225 dias), Marte a 1,52 ua, Júpiter a 5,2 ua: 0,50 ua fica entre Mercúrio e Vênus; 2,94 ua, entre Marte e Júpiter, na região do cinturão de asteroides.
- Gigante vermelha/estrela evoluída. CONTEXTO: estrela que esgotou o hidrogênio do núcleo, passou a queimá-lo numa camada em volta e inchou, esfriando na superfície; o Sol fará isso daqui a cerca de 5 bilhões de anos. FONTE: HD 102272 tem cerca de 1 massa solar, 8 raios solares, 4.908 K (o Sol tem cerca de 5.772 K — CONTEXTO) e cerca de 43 vezes a luminosidade do Sol (pelas contas da reportagem).
- Metalicidade [Fe/H]. CONTEXTO: logaritmo da razão ferro/hidrogênio da estrela comparada à do Sol; −0,26 equivale a cerca de 55% do ferro solar (conta da reportagem).
- log g. CONTEXTO: logaritmo da gravidade superficial em unidades cgs; o Sol tem 4,44; gigantes têm valores menores porque são enormes. FONTE: 3,07 ± 0,12. Observação: a gravidade calculada com a massa e o raio de Adamczyk et al. não coincide exatamente com o log g espectroscópico; usar só qualitativamente.
- Periodograma (GLS) e probabilidade de alarme falso. CONTEXTO: o periodograma de Lomb-Scargle testa, período a período, quanto uma senoide explica dados desigualmente espaçados; a FAP é a chance de ruído puro produzir um pico daquela altura. FONTE: pico significativo se FAP < 0,1%.
- Periodograma kepleriano. FONTE (figura B.5): em vez de senoide, ajusta uma órbita completa com excentricidade a cada período de teste.
- "Aliases" (falsos períodos). CONTEXTO: picos espúrios criados pelo ritmo das observações (ano, mês lunar), não pela estrela.
- Bissetor (BIS). CONTEXTO: linha que une os pontos médios de um perfil de absorção em várias alturas; manchas e pulsações entortam o perfil e mudam o bissetor, um planeta só desloca o perfil inteiro.
- FWHM, contraste, dLW. CONTEXTO: largura a meia altura e profundidade das linhas (ou da função de correlação cruzada); dLW, do programa serval, mede variações de largura em relação a um espectro-modelo.
- Índice cromático (CRX). CONTEXTO/FONTE: inclinação da velocidade medida em função do comprimento de onda (ordem a ordem do espectro). Um planeta desloca todas as cores igualmente (CRX sem correlação); fenômenos da superfície estelar produzem velocidades que mudam com a cor. Em manchas, a correlação RV–CRX costuma ser negativa (Zechmeister et al. 2018).
- Hα e S_HK. CONTEXTO: medem emissão cromosférica (no centro da linha de hidrogênio Hα e nas linhas H e K do cálcio ionizado), indicadores clássicos de atividade magnética; o índice S foi padronizado no programa do Observatório Mount Wilson.
- Jitter. CONTEXTO/FONTE: ruído extra, além do erro de medida, causado pela própria estrela (oscilações, granulação) e pelo instrumento; aqui, cerca de 17 m/s no HRS, compatível com os modos p previstos.
- Modos p. CONTEXTO: oscilações acústicas excitadas pela convecção; no Sol têm período de cerca de 5 minutos; em gigantes, horas. FONTE: cerca de cinco horas e 10 m/s em HD 102272.
- Oscilações não radiais (NRO). CONTEXTO: a superfície vibra em padrões descritos por harmônicos esféricos, com regiões subindo e outras descendo; ℓ é o número de linhas nodais e m quantas cruzam o equador; num modo setorial (|m| = ℓ), faixas em gomos giram em torno da estrela. Integradas no disco, deformam e deslocam as linhas e podem imitar um planeta.
- Modos r (de Rossby). CONTEXTO/FONTE: ondas ligadas à rotação; deslocam tanta superfície para perto quanto para longe, imitando velocidade só por distorção do perfil — daí a expectativa de BIS grande.
- Modos convectivos oscilatórios e longos períodos secundários. FONTE: propostos para gigantes muito luminosas (log L/L☉ ≥ 3); HD 102272 é pouco luminosa (1,63).
- Manchas estelares. CONTEXTO: regiões mais frias e magnetizadas que giram com a estrela; mudam o brilho e o perfil das linhas. FONTE: mancha capaz do sinal cobriria cerca de 12% da superfície e mudaria o brilho em cerca de 0,11 mag.
- Magnitude. CONTEXTO: escala invertida e logarítmica; 5 magnitudes = fator 100 em brilho; limite do olho nu perto de 6; V = 8,69 exige binóculo.
- Efeito Zeeman e fator de Landé. CONTEXTO: campo magnético desdobra níveis atômicos e alarga (ou divide) as linhas; o fator de Landé mede a sensibilidade de cada linha. Comparar uma linha sensível (2,50) com uma pouco sensível (0,86) permite procurar campo de forma indireta. FONTE: ΔFe.
- Processo gaussiano. CONTEXTO: modelo estatístico que descreve sinais irregulares, mas com "memória" e quase periodicidade, sem fórmula fixa; usado para representar a atividade estelar.
- Evidência bayesiana (Δ ln Z). CONTEXTO: compara a probabilidade dos dados sob dois modelos, penalizando o mais complexo; escala de Trotta (2008): abaixo de 1 inconclusivo, 1 a 2,5 fraco, 2,5 a 5 moderado, acima de 5 forte (a fonte cita 2,5 e 5).
- Amostragem aninhada (dynesty). CONTEXTO: algoritmo que explora o espaço de parâmetros e calcula a evidência.
- Integração de N corpos (rebound, IAS15). CONTEXTO: cálculo numérico das órbitas com a atração de todos os corpos entre si, em vez de órbitas keplerianas independentes. FONTE: diferença desprezível (menos de um quarto de metro por segundo).
- Estabilidade de Hill, MEGNO, déficit de momento angular. CONTEXTO: o critério de Hill (Gladman 1993) diz que dois planetas em órbitas quase circulares não se cruzam se separados por mais de 2√3 ≈ 3,46 raios de Hill mútuos; MEGNO ≈ 2 indica movimento regular (valores crescentes, caos); o déficit de momento angular mede o quanto as órbitas se afastam de círculos coplanares.
- Ressonância de movimento médio. CONTEXTO: períodos em razão de números inteiros pequenos (2:1, 3:2) que amplificam interações; 14,2 está longe disso.
- Data juliana modificada (MJD). CONTEXTO: contagem contínua de dias usada em astronomia, MJD = JD − 2.400.000,5; MJD 53042 ≈ fevereiro de 2004, MJD 58548 ≈ março de 2019 (conta da reportagem, coerente com o artigo).
- Telescópios e instrumentos. FONTE: HET de 9,2 m com HRS (célula de iodo); HARPS no telescópio de 3,6 m do ESO em La Silla (Chile); HARPS-N no TNG, em La Palma (agradecimentos). CONTEXTO: o HARPS começou a operar em 2003; o HARPS-N, em 2012; o TNG tem 3,58 m (confiança alta).
- Júpiter quente. CONTEXTO: gigante gasoso em órbita de poucos dias, muito perto da estrela (51 Peg b: 4,2 dias, cerca de 0,05 ua). FONTE: b como versão em escala ampliada, a 13,4 raios estelares.
- Prêmio Nobel. CONTEXTO: Mayor e Queloz dividiram o Nobel de Física de 2019 (com James Peebles) pela descoberta de 51 Peg b.
- Wolszczan. CONTEXTO (confiança alta, não dito no artigo): o coautor Aleksander Wolszczan, da Penn State, é o mesmo astrônomo que, com Dale Frail, anunciou em 1992 os planetas do pulsar PSR 1257+12, artigo citado na primeira linha da introdução. Se usar, atribuir como contexto da reportagem.

## 7. Analogias e cenas de abertura

Analogias
1. O cão e o dono na praça: quem olha de longe não vê a coleira (o planeta), só o dono sendo puxado para lá e para cá num ritmo regular de quatro meses; a velocidade radial mede o puxão.
2. O apito do trem (Doppler) aplicado à luz: a estrela "soa" mais azul quando vem e mais vermelha quando vai; a diferença aqui é de cerca de 180 m/s, menos que a velocidade de um avião de passageiros (CONTEXTO: cruzeiro de cerca de 250 m/s).
3. O teste das cores: um planeta empurra a estrela inteira, e todas as cores do espectro se deslocam juntas, como um coro que muda de nota em uníssono; uma estrela que vibra ou tem campo magnético desafina por naipes — o azul vai para um lado, o vermelho para outro. O CRX mede essa desafinação, e em HD 102272 ela existe.
4. O sino que toca: oscilações não radiais são como um sino grande vibrando num modo em que metade sobe e metade desce; o som (o sinal) pode ser regular como um relógio, sem nenhum planeta.
5. Um Júpiter quente ampliado: se a estrela encolhesse ao tamanho do Sol mantendo as proporções, o planeta ficaria a 13,4 raios estelares, distância parecida com a de muitos Júpiteres quentes.

Cenas de abertura
1. O céu do planeta b: um gigante gasoso com mais de quatro massas de Júpiter vê sua estrela alaranjada ocupar cerca de 8,5° do céu, 16 vezes a largura do Sol visto daqui (conta da reportagem), e completa uma volta a cada quatro meses; 15 anos de medidas e ainda há quem pergunte se ele existe.
2. A lista dos fantasmas: em 2015, Aldebarã, o olho do Touro, ganhou um planeta de mais de seis massas de Júpiter, medido ao longo de quase 34 anos; em 2019, ele foi retirado. Gama Draconis, 42 Draconis: gigantes vermelhas que enganaram astrônomos. HD 102272 entra nesse tribunal.
3. O mesmo homem, 34 anos depois: em 1992, Aleksander Wolszczan anunciou os primeiros planetas fora do Sistema Solar, em torno de um pulsar; em 2026, assina o artigo que pergunta quantos planetas há em torno de uma estrela que já morre devagar (usar só como contexto confirmado pela redação; ver seção 6).
4. O ritmo que não muda: três temporadas, três instrumentos de épocas diferentes, e o mesmo compasso de 128 dias, com amplitudes de 395, 378 e 345 m/s — um metrônomo de 15 anos.

## 8. Inventário visual (19 figuras; todas extraídas)

- Figure 1 (p. 2): "Fig. 1: Combined RV time series for HD 102272 with data from HRS (58 epochs) and HARPS (24 epochs)."
- Figure 2 (p. 3): "Fig. 2: Combined GLS periodogram for HD 102272 RVs. The top panel shows GLS for season 1 of the HRS data. The second one is for season 2 of the HRS data. The third one is for the HARPS data alone. GLS for all HRS data combined is presented in the fourth panel, while the last, bottom one shows GLS for all data combined. The 128 d period appears dominant in each distribution."
- Figure 3 (p. 5): "Fig. 3: Correlation matrices of parameters from HRS and HARPS. ∆Fe will be introduced in Sect. 4.3."
- Figure 4 (p. 5): "Fig. 4: GLS periodograms of the HARPS RV and spectroscopic diagnostics for the 24 HARPS epochs. The vertical dashed line marks the RV peak at P = 128.50 d."
- Figure 5 (p. 5): "Fig. 5: Bayesian evidence difference ∆ln Z = ln Z_GP+128.5 d − ln Z_GP only between the joint RV–activity GP model including the 128.5 d sinusoid and the activity-only GP model."
- Figure 6 (p. 6): "Fig. 6: GLS periodograms of the RV data. The top panel shows the periodogram of the combined RV measurements. The middle panel shows the periodogram of the residuals after subtracting the best-fit Keplerian model for the dominant 128.5 d signal. The bottom panel shows the residual periodogram after subtracting both planetary signals. No significant periodicity remains after the two-planet fit. All three panels are weighted using the same uncertainties as those adopted in the orbital fit, that is, the formal measurement errors added in quadrature to the fitted per-instrument jitter."
- Figure 7 (p. 7): "Fig. 7: N-body best-fit RV model and the observations. The instrument-specific zero-point offsets and jitter terms are applied and they are free parameters of the fit."
- Figure 8 (p. 7): "Fig. 8: Phase-folded RV models for planet b (top) and planet c (bottom). Data are shown with total uncertainties (measurement ⊕ jitter). The solid curves are the best N-body solution and the grey lines are 50 random draws from the posterior."
- Figure 9 (p. 8): "Fig. 9: Time series of the RV residuals after the 128.5 d Keplerian of planet b has been removed. The solid curve is the ∼1800 d component of the solution and its 68% posterior range is shown as the grey band. The error bars are the total uncertainties (measurement ⊕ jitter). The three observing seasons are separated by gaps of 680 and 1119 d. All 24 HARPS exposures behind the 10 nightly means have been shown so that the sampling is clearly visible."
- Figure 10 (p. 9): "Fig. 10. Left: Synthetic serval RV and CRX as a function of pulsation phase for the (ℓ, m, k, i) = (1, 1, 2410, 90°) NRO model. Right: Observed HARPS RVs phased with the best-fitting NRO template period, with the synthetic RV model template overplotted as a line."
- Figure 11 (p. 9): "Fig. 11. Comparison between the HARPS observations and the adopted NRO model. The points are observed HARPS measurements colour-coded by fitted NRO phase. Left: Observed ∆CRX versus ∆RV (r = 0.754, p = 2.1 × 10⁻⁵). The small dots show the simulated values along the ascending and descending phases, together with a black fit to the simulations. The model produces a positive CRX–RV correlation but underpredicts the observed CRX amplitude; no independent CRX scaling is applied. Right: ∆dLW versus ∆RV. The dLW loop is shown after applying the separate dLW scale factor f_dLW = 0.235."
- Figure 12 (p. 10): "Fig. 12: All 24-epoch HARPS co-added line profiles of the Fe I λ6842 and λ6810 high–low Landé pair in HD 102272. Red crosses (data) and the red curve (fit) show Fe I λ6842.7 Å (g_eff = 2.50), while black open circles (data) and the black curve (fit) show Fe I λ6810.3 Å (g_eff = 0.86), shifted into the λ6842 Å wavelength frame for direct comparison. The horizontal bars indicate the fitted FWHM values: 8.63 km s⁻¹ for Fe I λ6842 and 8.36 km s⁻¹ for Fe I λ6810."
- Figure 13 (p. 10): "Fig. 13: Relation between ∆Fe and the RV variation of HD 102272, for the 24 HARPS epochs alone, with the weighted mean of that single dataset removed. Although it shows a weak statistically insignificant correlation, it is intriguing."
- Figure B.1 (p. 14): "Fig. B.1. GLS periodograms of the HRS spectroscopic diagnostics. The RV period marked here corresponds to the most significant period we found in our RV datasets (P ≈ 128 d)."
- Figure B.2 (p. 15): "Fig. B.2. Scatter plots of the correlations of RV and various activity indicators. Open blue circles are the HRS data (58 epochs for BIS, 56 for IHα and IFe) and the filled red circles are the 24 HARPS epochs. The Pearson r and p values are given in the text and in Fig. 3."
- Figure B.3 (p. 16): "Fig. B.3. ASAS 3 photometric time-series analysis of HD 102272. The observations here are in the V filter, observed between December 2002 and July 2009. (a) Raw light curve consisting of 328 data points. (b) MAD-clipped data (326 data points) overplotted with 1-d binned data (299 data points). (c) GLS periodogram of the binned data. The top GLS peak is identified at P = 333.411 d (red dashed line). The established RV period of 128.5 d is indicated by the solid black line. Lunar alias regions are shaded in grey. (d) Residual GLS periodogram after pre-whitening the primary 333.411 d signal."
- Figure B.4 (p. 17): "Fig. B.4. Same as Fig. B.3 but for ASAS-SN data collected between October 2013 and November 2018."
- Figure B.5 (p. 18): "Fig. B.5. Keplerian periodograms of the RV data, for the same 65 nightly binned epochs and the same error model as Fig. 6. At each trial period a full Keplerian (K, e, ω, M0) is fitted by maximum likelihood together with a zero-point offset and a jitter term for each instrument. The quantity plotted is the resulting improvement in log-likelihood over a model retaining the offsets and jitter terms alone. Panel (a) shows the periodogram for the original time series, panel (b) the residuals after the Keplerian of planet b has been removed, and panel (c) the residuals after both signals have been removed. The dotted vertical lines mark the fitted orbital periods of planets b and c from Table 1. They are only drawn here for reference. Unlike the GLS, this search does not assume the signal to be sinusoidal, which matters for the outer orbit, whose eccentricity is poorly constrained."
- Figure B.6 (p. 18): "Fig. B.6. Comparison of the N-body model (solid) and the Keplerian (dashed) evaluated at the maximum-a-posteriori parameters. The difference between the two models has an rms of 0.230 m s⁻¹ over a 15-yr baseline, which is more than two orders of magnitude lower than the highest fitted instrumental jitter."

Leitura principal de cada figura, para o redator: 1, o sinal nas três temporadas; 2, o mesmo período em cada conjunto; 3, quais indicadores acompanham a velocidade (só no HARPS: CRX e S_HK); 4, indicadores do HARPS com potência perto de 128,5 d, mas picos próprios em outros períodos; 5, o teste do processo gaussiano; 6 e B.5, o candidato c aparece nos resíduos; 7 a 9, o ajuste de dois planetas; 10 e 11, o modelo de pulsação acerta a velocidade e erra a amplitude cromática; 12 e 13, o teste do campo magnético; B.1 e B.2, dados dos indicadores; B.3 e B.4, a fotometria sem sinal; B.6, a gravidade mútua desprezível. Figuras 4 e 13 mostram também o painel de ΔFe e o código de cores de sinal-ruído. Imagem de destaque do post do Astrobiology.com: cópia da figura 9; não usar.

## 9. Dúvidas de apuração e alertas para a redação

- Título enganoso: o HARPS-N do nome da série não entrou na análise (duas épocas de 2017–2018 excluídas). Os dados são do HET/HRS (2004–2013) e do arquivo público do HARPS (2016–2019). Nunca escrever que o HARPS-N mediu ou confirmou algo.
- Inconsistências internas da fonte (registrar, não resolver):
  - Figura B.6: legenda diz rms de 0,230 m/s; o painel mostra "RMS = 0.0644 m/s" e máximo de 0,2042 m/s. Usar "menos de um quarto de metro por segundo" ou atribuir o 0,230 à legenda.
  - Correlação RV–CRX de HD 102272: r = 0,745 na Tabela 3; r = 0,754 (p = 2,1 × 10⁻⁵) na legenda da figura 11; +0,75 no texto. Possível troca de dígitos; usar "cerca de 0,75".
  - Número de figuras: o arXiv diz "18 figures"; o PDF tem 19 legendas (1 a 13 e B.1 a B.6). Também "13 pages" contra 18 páginas do PDF (13 de artigo e referências, mais apêndices).
  - Modelo de NRO: a legenda da figura 10 escreve (1, 1, 2410, 90°); texto e Tabela 2, (1, +1, 2410, 90°). Mesmo modo, grafia diferente.
  - Período: o resumo e o texto falam em "128.5 d" (pico do periodograma; 128,50 d no HARPS); o período ajustado na Tabela 1 é 128,448 d, que arredonda para 128,4. Não é erro, mas os dois números não são a mesma grandeza.
  - Raio: 8,0 ± 2,1 R☉ (seção 2) e 8,02 ± 2,14 R☉ (seção 4.2), mesmo valor com precisões diferentes.
  - ΔFe somado: 0,262 km/s na Tabela 3; a diferença das FWHM da figura 12 (8,63 − 8,36) dá 0,27 km/s — compatível dentro do arredondamento.
  - Duas formulações sobre atividade: "useful check … rather than … validation" (p. 5) e "we exclude the possibility that the observed RV signal is caused by stellar activity alone" (p. 12). Levar as duas.
  - Seção 3.5 chama as correlações RV–FWHM (p = 0,022) e RV–dLW (p = 0,039) de não significativas pelo limiar p < 0,02; a discussão diz "there is no correlation between RV and … DRS FWHM, DRS contrast, or dLW" e, na mesma página, aponta o sinal periódico em CRX e dLW como "main source of doubt".
  - Referência do Zenodo aparece como "(?)" (citação não resolvida no PDF).
- Escolha que chama a atenção (não é inconsistência declarada): os espectros sintéticos do modelo de NRO usam log g = 2,5 e [Fe/H] = −0,5, que os autores chamam de "grid approximations" de Zieliński et al. (2012) (3,07 e −0,26).
- Estágio: aceito pela A&A; on-line na revista em 21 de dezembro de 2026 segundo a Crossref, sem volume nem páginas; enviado ao arXiv em 18 de dezembro. Dia do aceite em branco no PDF. Não escrever "publicado em 18 de dezembro".
- Licença: CC BY 4.0 na versão do arXiv (as figuras saem dela); licença da versão da revista não confirmada (Crossref só aponta a página de direitos da EDP Sciences para o manuscrito aceito). Página da revista recusou acesso (verificação antirrobô); não tentar de novo.
- NASA Exoplanet Archive (tabela composta, arquivo de apuração): traz para HD 102272 b P = 127,58 d, m sen i = 4,94 MJup, a = 0,51 ua, e = 0,05, massa estelar 1,45 M☉ e raio 10,3 R☉ — valores que não coincidem nem com o artigo de 2009 nem com o novo. Não usar esses parâmetros; do Archive, só a distância (347,1 pc), o ano (2008) e o local da descoberta (Observatório McDonald), atribuídos. O Archive ainda não lista o candidato c.
- Constelação: as coordenadas do Archive (AR 176,598°, Dec +14,124°) caem a menos de um grau de Denebola, na constelação de Leão (conta do leitor científico, confiança alta), mas a ficha manda não citar a constelação sem documento; decisão da coordenação.
- Hobby-Eberly: o artigo diz 9,2 m; a matéria de 15/12 usou 10 m. Uma explicação provável (abertura efetiva original de 9,2 m, ampliada para 10 m na reforma de campo largo concluída por volta de 2015) não está em nenhuma fonte baixada: não confirmado; usar 9,2 m atribuído ao artigo, sem explicar a diferença. "Observatório McDonald" não está no PDF.
- Prenomes de D. Srivastava e S. Ali não confirmados: só iniciais.
- O período do segundo planeta de 2009 não está no PDF novo: não citar.
- Não escrever "confirmado" para b nem "descoberto" para c; o companheiro de 2009 está "excluído".
- ΔFe–RV (p = 0,022) é não significativa pelos próprios autores; não apresentar como detecção de campo magnético. Não há medida direta do campo.
- Especulações declaradas: bolhas magnetizadas do vento explicando S_HK; NRO e Zeeman simultâneos.
- O artigo não trata de habitabilidade; qualquer ligação com astrobiologia é contexto geral da reportagem.
- Massas são mínimas. A queda de 5,9 para 4,52 MJup vem principalmente da massa estelar revista (1,9 → 1,01 M☉) — explicação da reportagem, não do artigo.
