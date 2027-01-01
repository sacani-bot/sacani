# Dossiê — o que o MICADO, do ELT, poderá ler na atmosfera de AF Lep b (simulações)

Fonte: P. Palma-Bifani e outros dez autores, "Exoplanet atmospheric characterization with ELT/MICADO through simulated long-slit spectroscopy of AF Lep b", arXiv:2612.37662v1 [astro-ph.EP], enviado em 22 de dezembro de 2026. Estágio a usar: "manuscrito no formato da Astronomy & Astrophysics, com data de aceitação de 13 de novembro de 2026". Nunca "publicado". Licença CC BY-SA 4.0. 21 páginas, 14 no corpo principal.

**Natureza do trabalho: simulação.** O ELT está em construção e o MICADO ainda não observou nada. Planeta, estrela, turbulência e dados do MICADO são artificiais. O conjunto "SPHERE+GRAVITY-like" também é simulado: parte do mesmo planeta sintético, com a cobertura e as incertezas das observações reais de Balmer et al. (2025).

## 1. Fato central

Uma equipe liderada por P. Palma-Bifani (LIRA, Observatório de Paris) simulou 30 minutos de observação de um planeta semelhante a AF Lep b com o espectrógrafo de fenda longa do MICADO, o primeiro instrumento do ELT, e mostrou que, mesmo com a luz da estrela contaminando os dados, os parâmetros atmosféricos inseridos na simulação são recuperados com exatidão melhor que 1%; isso importa porque define, antes da primeira luz prevista para 2030, que planetas vale a pena observar e com que estratégia.

## 2. Inventário de dados

### Resumo (p. 1)
- MICADO será o primeiro instrumento do ELT a permitir observações diretas de exoplanetas no infravermelho próximo.
- Espectrógrafo de fenda longa (LSS): resolução espectral Rλ ∼ 20 000, nas bandas IzY, J e HK. O trabalho simula só a HK.
- PSF simulada com a ferramenta MISTHIC (Python), com turbulência ao longo de 30 minutos. Análise com ForMoSA.
- AF Lep b na separação prevista para 2030; contraste e separação também variados.
- Com speckles, parâmetros recuperados com "< 1% accuracy".
- Alargamento ∼linear com o contraste: planeta 10× mais fraco, margens 10× mais largas.
- "MICADO matches the combined performance of VLT/SPHERE and VLT/GRAVITY for planets 100 times fainter"; programa de 9 horas do GRAVITY cai para 30 minutos (ver inconsistências, seção 4).

### 1. Introdução (p. 1-2)
- Mais de 6000 exoplanetas confirmados.
- Imagem direta: restrita a companheiros maciços, jovens e em órbitas largas.
- Gigantes jovens compartilham características com anãs marrons isoladas; sequência espectral das quentes M e L às frias T e Y.
- Técnica HCI+HDS (imageamento de alto contraste + espectroscopia de alta dispersão; Snellen et al. 2015). Instrumentos atuais: VLT/CRIRES, VLT/HiRISE, Keck/KPIC, Subaru/REACH. Custo: muitas horas em telescópios da classe de 8 metros.
- ELT: 39 metros; em estágio avançado de construção, estrutura principal e cúpula quase completas, primeira luz "planned for the end of the decade" (p. 2); "anticipated for 2030" (p. 13).
- Instrumentos do ELT citados: MICADO, MORFEO, METIS, HARMONI, ANDES e, por fim, PCS.
- MICADO = Multi-AO Imaging Camera for Deep Observations (Davies et al. 2021). Fenda de 20 mas × 15″.

### 2.1 O alvo (p. 2; Tabela A.1, p. 15)
- AF Lep b: descoberto em 2023 (Franson et al.; Mesa et al.; De Rosa et al.); ∼3 M_Jup; órbita quase circular; semieixo maior ∼9 AU (Balmer et al. 2025; Denis et al. 2025); dentro de um disco de detritos que lembra o Cinturão de Kuiper (Pearce et al. 2022).
- Muito vermelho, na transição L-T; bandas HK são as de traços mais fortes.
- Mais enriquecido em metais que a estrela (Zhang et al. 2023; Palma-Bifani et al. 2024), o que sugere formação por acreção de núcleo.
- JWST/NIRSpec: CO2 e H2S, enxofre S/H = 4.7 ± 0.7× solar (Xuan et al. 2026). Observação de outro grupo, não deste artigo.
- Em 2030: separação projetada de 217 mas; contraste 1.5 × 10⁻⁴.
- Contraste calculado como 10^(−0.4∆K), com ∆K aproximado.
- Tabela A.1 (época 2030), separação / PA / ∆K / contraste: PDS 70 b 119.0 mas / 100.2° / 9.3 / 1.9 × 10⁻⁴; β Pic c 146.1 / 211.6° / 11.0 / 3.9 × 10⁻⁵; AF Lep b 217.1 / 192.5° / 9.6 / 1.5 × 10⁻⁴; 51 Eri b 233.6 / 234.7° / 12.9 / 6.9 × 10⁻⁶; HR 8799 e 422.5 / 3.3° / 10.9 / 4.3 × 10⁻⁵. AF Lep b: ∆RA −46.7 ± 22.5 mas, ∆Dec −210.0 ± 8.0 mas.

### 2.2 Instrumento e estratégia (p. 2-3)
- Modo simulado: SCAO (óptica adaptativa com a própria estrela como guia), não o MCAO com o MORFEO. Espelho deformável M4.
- Strehl de até 68.8% na banda K para estrela de magnitude 10, contra requisito de 60% (Vidal et al. 2019).
- Seeing mediano de 0.7″; alvos brilhantes, R < 10.
- Sem corretor de dispersão atmosférica (ADC) no modo de fenda: a fenda fica antes do ADC. A 50° do zênite, o desvio alonga a PSF em mais de 50 mas, contra 20 mas de fenda. Solução: alinhar a fenda com o ângulo paralático.
- Duas formas de acompanhar o alvo: pelo campo ou pela pupila. A simulação supõe a pupila; a escolha real fica para o comissionamento e, segundo os autores, não altera o resultado fundamental.

### 2.3 e 2.4 PSF e fenda (p. 3-5)
- MISTHIC, desenvolvida no LIRA. Zênite fixado em 0°, supondo a dispersão totalmente corrigida depois.
- Telas de turbulência a 1 Hz por 30 minutos: 30 telas por exposição de 30 segundos, 60 exposições (1800 quadros).
- 60 comprimentos de onda nas bandas HK, depois interpolados para Rλ ∼ 20 000.
- Ângulo de posição de 30° a 90° (a Figura C.1 termina em 89°).
- Ângulo isoplanático: θ0 ≈ 19″ em K, ≈ 13–14″ em H, ≈ 9–10″ em J. A 217 mas a perda relativa de Strehl é ≈ 0.1% em H e ≈ 0.06% em K: estrela e planeta atravessam quase o mesmo ar (feixes separados por ≈ 1 cm a 10 km de altitude, menos de 0.03% da pupila de 39 m).
- Sub-região de ±60 mas da fenda; abertura de extração de 10 pixels (∼1 λ/D, ∼ ±5 mas).

### 2.5 e 2.6 Espectros (p. 5-6)
- Estrela: AF Lep A, ∼24 Myr, F8V, 26.8 pc, 1.2 M⊙. Modelo BT-Dusty com T_eff = 6000 K, log(g) = 4.5, [M/H] = 0.0. Magnitude K aparente 4.926.
- Planeta: modelo Exo-REM k26 (Radcliffe et al. 2026), T_eff = 750 K, log(g) = 3.5, [M/H] = 0.5 dex (arredondado de 0.4997), C/O = 0.55, f_sed = 1.5, velocidade radial 10.5 km/s (Denis et al. 2025). Não coincidem exatamente com os valores mais recentes do planeta real.
- Área coletora efetiva do M1 ∼ 994 m²; ∼ 2.07 × 10¹¹ fótons da estrela na banda K por exposição de 30 s.

### 2.7 Ruído (p. 6-7)
- Ruído de fótons (Poisson), dominante, e de leitura (15 e⁻ por leitura; detectores HAWAII-4RG), muito pequeno.
- Deixados de fora: absorção telúrica (transmissão perfeita suposta), fundo térmico (máximo de 12000 fótons/s/µm; ∼1.2 fótons/s/bin; 36 fótons/bin em 30 s, σ = 6 e⁻), crosstalk, corrente de escuro, persistência, lacunas entre os nove detectores e franjas ópticas.

### 2.8 Grade (p. 7, Tabela 1)
- Contrastes: 1.5 × 10⁻³, 10⁻⁴ (AF Lep b), 10⁻⁵ e 10⁻⁶. Separações: 50, 100, 150, 217 e 300 mas. O contraste mais brilhante só foi simulado a 217 mas.
- Controles: sem estrela; só estrela; modelo perfeito sem ruído; SPHERE+GRAVITY-like.

### 3. Análise (p. 7-8)
- ForMoSA: pacote bayesiano aberto, com amostragem aninhada (nested sampling).
- Modo HCI+HDS, criado para o VLT/HiRISE: separa o sinal em termo do planeta e termo dos speckles; filtro Savitzky-Golay isola o contínuo.
- Priors (Tabela 2): T_eff gaussiano 750 ± 100 K; log(g) [3, 4.5]; [M/H] [−0.5, 1]; C/O [0.35, 0.7]; f_sed [0.3, 9]; RV [0, 20] km/s.

### 4. Resultados (p. 8-11)
- Sem estrela, exposição única: erros da ordem de 0.5 K e 0.001 dex. Exposições isoladas: 749.5 (+0.4/−0.5), 748.6 (+0.6/−0.8), 747.3 (±0.5) K; as 60 juntas: 749 ± 1 K; [M/H] = 0.501 (+0.003/−0.002).
- As 60 exposições flutuam mais do que a margem de cada uma, porque a turbulência desloca a imagem na fenda.
- SPHERE+GRAVITY-like: 744 (+22/−20) K; [M/H] = 0.43 (+0.07/−0.06); log(g) = 3.5 (+0.3/−0.2); C/O = 0.53 ± 0.04; RV = 11 (+5/−6) km/s; f_sed = 1.6 ± 0.1 (Figuras 8 e D.3).
- MICADO sem estrela, 60 exposições: log(g) = 3.491 ± 0.006; C/O = 0.5506 (+0.0010/−0.0007); RV = 10.51 ± 0.02; f_sed = 1.498 (+0.004/−0.005).
- "40 to 75 times more precise for T_eff and [M/H], respectively, and up to 100 times more precise for other parameters" (p. 9). Comparação SEM luz da estrela, justificada porque os dados reais do SPHERE e do GRAVITY já tiveram os speckles removidos.
- Contraste, sem estrela (Figura 10), T_eff: 748.9 (+0.7/−1.1); 749 ± 1; 747 (+4/−5); 765 (+46/−47) K.
- Com estrela, caso AF Lep b, 60 exposições (Figuras 11 e D.5): 749 (+1/−2) K; [M/H] = 0.499 (+0.003/−0.004); log(g) = 3.493 (+0.007/−0.009); C/O = 0.550 ± 0.001; RV = 10.51 ± 0.02 km/s; f_sed = 1.495 (+0.006/−0.008).
- Speckles mais remoção do contínuo: margens ∼2× mais largas, cerca de metade da perda para cada causa.
- Com estrela, por contraste, a 217 mas (Figura D.7), T_eff: 749.7 (+0.4/−1.1); 749 (+1/−2); 745 (+12/−13); 765 (+76/−74) K. [M/H]: 0.4998; 0.499; 0.50 (+0.04/−0.05); 0.5 ± 0.3.
- Por separação, no contraste de AF Lep b (Figura D.8), T_eff: 747 (+3/−5) K a 50 mas; 749 ± 2 a 100 e a 150; 749 (+1/−2) a 217.
- 960 análises independentes com estrela (16 × 60).
- Erro combinado RMSE, em % (Figura E.1, p. 21), no caso AF Lep b: T_eff 0.23; log(g) 0.31; [M/H] 0.71; C/O 0.25; f_sed 0.59; RV 0.25. A 50 mas: 0.64; 0.72; 2.1; 0.77; 1.7; 0.68. Contraste 1.5 × 10⁻⁵ a 217 mas: 1.8; 2.5; 8.8; 2.9; 4.4; 2.2. Contraste 1.5 × 10⁻⁶ a 217 mas: 10; 15; 63; 18; 39; 22.
- T_eff, log(g) e C/O são mais estáveis; f_sed, [M/H] e RV pioram mais depressa.

### 5. Discussão (p. 11-12)
- A precisão absoluta pode não se repetir no céu; a escala relativa, segundo os autores, sim.
- Recomendação: sequências de dezenas de minutos, não uma exposição única.
- SPHERE foi levemente penalizado: excluídos comprimentos de onda abaixo de 1.5 µm.
- GRAVITY: 9 horas de integração total (Balmer et al. 2025).
- Seis frentes propostas: (1) minilevantamento em poucas noites, incluindo companheiros esperados do Gaia DR4 e DR5; (2) regiões mais distantes, como Órion e Híades; (3) química fina: isótopos (13C/12C, 18O/16O, D/H), linhas de acreção de hidrogênio, FeH, Na I, Ca I, NH3, H2S; (4) séries temporais e mapeamento Doppler, com β Pictoris b como candidato, para rotação acima de 20 km/s; (5) discos, jatos e binárias próximas, com o modo IFU como alternativa; (6) sinergia com Roman, METIS, HARMONI, ANDES (Rλ ∼ 100 000) e PCS. HARMONI e ANDES: meados da década de 2030.

### 6. Conclusões (p. 12-13)
- "first in-depth performance analysis" do modo LSS para exoplanetas de imagem direta.
- Gigantes jovens 50-100 vezes mais fracos que AF Lep b e pelo menos na metade da distância à estrela, em menos de uma hora.

### Apêndices (p. 15-21)
- B: diâmetro 38.542 m, latitude −24.5°, obstrução central de 24%. Configuração da Figura B.1: 500 canais de 1.5 a 2.5 µm, sem turbulência, ∼17 horas de cálculo (1043.89 min), 6.5 GB. Configuração principal: 60 comprimentos de onda entre 1.50093 e 2.48426 µm, ∼30 minutos cada, ∼30 horas no total, 380 GB.
- C: contaminação maior no começo e no fim, perto dos braços do telescópio.
- D: caso perfeito em geral 10× mais preciso que o MICADO sem estrela (T_eff = 749.98 ± 0.04 K). Só estrela, a 50 mas: valores saltam de quadro a quadro. Com planeta de 1.5 × 10⁻⁶ a 50 mas, a análise segue "weakly sensitive".
- E: moléculas esperadas em HK: CH4, CO, H2O e espécies menores. O modelo usado não coincide perfeitamente com os dados reais de SPHERE e GRAVITY.

## 3. Citações possíveis

1. "MICADO will be the first Extremely Large Telescope (ELT) instrument to enable direct near-infrared observations of exoplanets." (p. 1)
2. "The 39-meter Extremely Large Telescope (ELT) is our next discovery machine" (p. 2)
3. "Because ELT time will be highly competitive, its efficiency will rely on meticulously selected targets and optimized observing strategies." (p. 2)
4. "AF Lep serves as an ideal scaled-up laboratory for understanding our own Solar System at an earlier age." (p. 2)
5. "The MICADO posteriors collapse into remarkably sharp distributions, underscoring the unprecedented precision that will be offered by the ELT." (p. 9; vale para a comparação sem speckles)
6. "While the absolute precision of our retrieved parameters may not perfectly match on-sky MICADO observations, the relative scaling of uncertainties as a function of target contrast and angular separation accurately reflects reality." (p. 11)
7. "a single frame cannot properly capture or quantify slit-loss variations driven by dynamic atmospheric turbulence" (p. 11)
8. "Our work captures fundamental contrast limits and proposes a modeling strategy for MICADO's first light, but several instrumental and observational effects remain to be incorporated in future first-light preparatory work." (p. 11)
9. "In real observations, model systematics combined with the loss of continuum information can bias the inferred parameters." (p. 11)
10. "the scope of this study is not to perform a rigorous AF Lep b analysis, but to comprehensively analyze the capabilities of the MICADO LSS mode" (p. 21)

Atribuição: as frases são do artigo, assinado por onze autores ("escrevem os autores"), não de uma pessoa.

## 4. Ressalvas, limitações e inconsistências

Declaradas pelos autores:
- O ajuste supõe que modelo e dados coincidem perfeitamente: o planeta foi criado e analisado com a mesma família de modelos (p. 10-11). No céu, as margens serão maiores e pode haver viés; em β Pic b, análises sem contínuo deram temperatura superestimada (Landman et al. 2024).
- Sem absorção telúrica, fundo térmico, artefatos de detector nem franjas; dispersão atmosférica suposta corrigida; acompanhamento pela pupila ainda em debate; centragem na fenda pode ser pior.
- Detectabilidade de isótopos, linhas de acreção e moléculas menores não foi calculada.
- Curvas de contraste para outros alvos ainda não existem (p. 15).

Inconsistências da fonte (registradas, não resolvidas):
- **"100 vezes mais fraco".** Resumo: 100 vezes. Conclusões: "50-100 times fainter" e, adiante, "∼ 100× fainter". Nas figuras com a estrela incluída, a margem em T_eff a 100× mais fraco é ±75 K, contra cerca de ±21 K do SPHERE+GRAVITY-like; em [M/H], ±0.3 contra ±0.065; em C/O, cerca de ±0.1 contra ±0.04; em f_sed, +0.7/−0.4 contra ±0.1. Só a velocidade radial é melhor (±2 contra 5 a 6 km/s). A 10× mais fraco, T_eff, [M/H], C/O e f_sed já são melhores que os atuais. A equivalência a 100× deve ser atribuída aos autores, com a ressalva.
- **"40 a 75 vezes".** O texto remete à comparação com as 60 exposições (±1 K contra cerca de ±21 K, razão perto de 20 pelas contas da reportagem). A razão de 40 aparece com a margem de uma exposição única (0.5 K).
- Ampliação da segunda diagonal: "three brightest scenarios" na Figura 10, "two brightest" na D.4, que é a mesma com todos os parâmetros.
- Figura D.8: a legenda cita cinco separações; a figura identifica quatro (falta 300 mas).
- PDS 70 b: 1.9 × 10⁻⁴ na Tabela A.1, perto de 7 × 10⁻⁴ na Figura A.1 (lido no gráfico).
- Ângulo final: 90° (Figura 3) ou 89° (Figura C.1).
- "< 1%" vale para o caso AF Lep b. A 50 mas, [M/H] tem 2.1% e f_sed 1.7%.
- Estágio: o PDF traz data de aceitação; o registro do arXiv não cita revista.

## 5. Mapa de contexto

- Antecedentes (FONTE): imagem direta (revisões de Bowler 2016; Currie et al. 2023; Follette 2023); HCI+HDS (Snellen et al. 2015); descoberta de AF Lep b (2023); dados de SPHERE e GRAVITY (Balmer et al. 2025); HiRISE (Denis et al. 2025); JWST (Xuan et al. 2026).
- O que há de novo: segundo os autores, a primeira análise aprofundada do desempenho do modo LSS do MICADO para exoplanetas de imagem direta. Estudo preliminar do grupo: Palma-Bifani et al. (2023a), nos anais da SF2A.
- Simulações vizinhas: imageamento do MICADO (Baudoz et al. 2024), METIS (Carlomagno et al. 2020), ANDES (Marconi et al. 2022; Dash et al. 2026), HARMONI (Houllé et al. 2021; Vaughan et al. 2024), PCS (Kasper et al. 2021).
- Próximos passos: ajustar junto com espectros de baixa resolução ou fotometria; subtração avançada (4S; Bonse et al. 2025); ScopeSIM; outros tipos de planeta; atmosferas 3D; modo IFU.

## 6. Lacunas para o leitor leigo

- **Imagem direta.** CONTEXTO: fotografar a luz do próprio planeta, separada da estrela, em vez de inferi-lo por trânsito ou oscilação. Funciona melhor com gigantes jovens, ainda quentes da formação e brilhantes no infravermelho.
- **Contraste.** FONTE: 1.5 × 10⁻⁴. Pelas contas da reportagem, a estrela é cerca de 6.700 vezes mais brilhante que o planeta na banda K.
- **Milissegundo de arco.** CONTEXTO: um milésimo de segundo de arco; um grau tem 3.600 segundos de arco. Pelas contas da reportagem, 217 mas a 26,8 parsecs equivalem a cerca de 5,8 unidades astronômicas projetadas, menos que o semieixo de ∼9, porque se vê a projeção da órbita.
- **PSF e speckles.** CONTEXTO: uma estrela não aparece como ponto, mas como mancha com anéis e raios, por causa da difração. Imperfeições e turbulência criam grãos de luz, os speckles, que podem imitar ou encobrir um planeta.
- **Óptica adaptativa e Strehl.** CONTEXTO: espelhos deformáveis corrigem em tempo real a distorção do ar. A razão de Strehl compara o pico da imagem obtida ao da imagem perfeita; 100% seria o limite teórico.
- **Fenda longa e resolução.** CONTEXTO: a fenda deixa passar só a luz de uma faixa do céu, depois aberta em cores. Resolução de 20 000 significa distinguir comprimentos de onda que diferem em uma parte em 20 mil (0,1 nm em 2 µm, valor da FONTE).
- **Contínuo e linhas.** CONTEXTO: o contínuo é a forma geral e suave do espectro; as linhas são os cortes finos deixados por moléculas. A luz da estrela deforma o contínuo, mas as linhas do planeta têm padrão próprio.
- **Inferência bayesiana.** CONTEXTO: o programa testa muitas combinações de parâmetros e devolve uma distribuição de probabilidades, a posterior; quanto mais estreita, mais precisa a resposta.
- **Precisão e exatidão.** FONTE: precisão é a largura da posterior; exatidão é a distância ao valor verdadeiro, que só se conhece porque a simulação o definiu.
- **Metalicidade, C/O e f_sed.** CONTEXTO: metais, em astronomia, são os elementos além de hidrogênio e hélio; 0,5 dex equivale a cerca de três vezes o valor solar. C/O ajuda a investigar onde e como o planeta se formou. f_sed mede a eficiência com que as partículas das nuvens se depositam: valores baixos indicam nuvens mais espessas.
- **Transição L-T.** CONTEXTO: faixa em que objetos subestelares, ao esfriar, perdem nuvens da parte visível da atmosfera e passam a exibir metano.
- **Acreção de núcleo.** CONTEXTO: forma-se primeiro um núcleo sólido, que depois captura gás do disco.
- **Dispersão atmosférica.** CONTEXTO: o ar desvia cada cor em grau diferente, como um prisma fraco, mais perto do horizonte.
- **SPHERE e GRAVITY.** CONTEXTO: instrumentos do VLT, no Chile; o primeiro faz imagens de alto contraste, o segundo combina a luz de telescópios por interferometria. O ELT é construído no Cerro Armazones, no Chile.

## 7. Analogias e cenas de abertura

Analogias:
1. Speckles: reflexos tremidos de um farol na água, entre os quais se procura a luz fixa de uma lanterna fraca.
2. Simulação com resposta conhecida: um simulado com gabarito, em que se mede o quanto o aluno erra antes da prova real.
3. Linhas espectrais: reconhecer uma voz pelo timbre em um salão barulhento, mesmo sem saber o volume em que ela fala.

Cenas de abertura:
1. Um telescópio que ainda não abriu os olhos já tem 30 minutos de observação gravados, em 380 gigabytes de céu artificial.
2. Uma fenda de 20 milésimos de segundo de arco persegue um planeta enquanto a Terra gira e os raios da estrela varrem o campo.
3. Nove horas de GRAVITY de um lado, meia hora simulada de MICADO do outro, sobre o mesmo planeta (deixar claro que a meia hora é simulada).

## 8. Inventário visual

31 figuras no artigo (14 no corpo, 17 nos apêndices), todas extraídas. Tabelas (1, 2, A.1, B.1, B.2) não entram.

- **fig01** — Figure 1, p. 2. Legenda original: Fig. 1. Left panel: Distribution of a selection of the currently known exoplanets as a function of semi-major axis and mass (Extrasolar Planets Encyclopaedia). Directly imaged companions are highlighted as orange squares, with AF Lep b in blue. Middle panel: Color-magnitude diagram showing the overlap between field brown dwarfs (gray) and directly imaged companions (orange), extracted from Best et al. (2025). Right panel: Synthetic spectrum corresponding to the AF Lep b-like atmosphere used in this work, extracted from the Exo-REM k26 models (Radcliffe et al. 2026). The band classification is marked, and the orange region indicates the HK band of MICADO LSS.
- **fig02** — Figure 2, p. 3. Legenda original: Fig. 2. View of the PSF temporal sampling at λ = 1.5 µm. The first five columns show individual phase screens sampled at 1 Hz, with the speckle field varying. The rightmost column shows the normalized 30-second integrated exposure (comprising the average of 30 individual screens). Note the significant stabilization of the speckle field following the 30-second integration.
- **fig03** — Figure 3, p. 4. Legenda original: Fig. 3. Integrated 30-second PSF at 1.5 µm illustrating the slit geometry. The white rectangles highlight the regions used to characterize the stellar speckle contribution. The white points forming an arc indicate the companion position (AF Lep b at 217 mas), as the sequence tracks the planet’s motion due to Earth’s rotation. The initial position is at 30°, while the final position is at 90°, with 60 anticlockwise exposures. The black rectangle indicates the planetary slit PSF position. Note that while the MICADO long slit is 15" long, here we simulate a sub-region.
- **fig04** — Figure 4, p. 4. Legenda original: Fig. 4. Left: The stellar LSS PSF speckle contribution. As the field rotates and the pupil is fixed, the diffraction features vary across the slit. Right: The planetary LSS PSF contribution, which remains fixed and centered within the slit. The flux is integrated over the 20 mas slit width during each exposure (horizontal axis). The planet contribution is scaled by a factor of 1.5×10⁻⁴ for visualization.
- **fig05** — Figure 5, p. 5. Legenda original: Fig. 5. LSS PSF behavior for the planetary (pink) and stellar speckles (blue) components at the planetary position. The level of the signal of the planetary component was multiplied by 1.5×10⁻⁴ to highlight the contrast level.
- **fig06** — Figure 6, p. 5. Legenda original: Fig. 6. Stellar (gray) and planetary (pink) models in units of photon density for AF Lep A- and b-like objects, respectively. The spectra are normalized so that the integrated photon count over the K band filter equals exactly 1.
- **fig07** — Figure 7, p. 8. Legenda original: Fig. 7. Posterior distributions for the exposures at contrast of 1.5 × 10⁻⁴ without stellar speckles (□ in Table 1). Orange tones show the posteriors for three individual exposures in the sequence, while the gray contours represent the concatenated posterior across the 60 exposures. The black vertical dashed lines show the true injected values.
- **fig08** — Figure 8, p. 8. Legenda original: Fig. 8. Posterior distributions comparing the concatenated baseline MICADO results in orange (same as gray in Figure 7) with the SPHERE+GRAVITY-like posteriors in purple (□ vs c in Table 1).
- **fig09** — Figure 9, p. 9. Legenda original: Fig. 9. Simulated data (gray) and corresponding best-fit models for the SPHERE+GRAVITY-like observations (purple) and a single MICADO exposure (orange). An arbitrary vertical flux offset has been applied to the SPHERE+GRAVITY spectra for visualization.
- **fig10** — Figure 10, p. 9. Legenda original: Fig. 10. Posterior distributions in the absence of stellar contamination across varying planet-to-star contrasts (⋄’s and □ in Table 1). The baseline scenario (orange) is compared to cases where the contrast is scaled by 10× (blue), 0.1× (green), and 0.01× (red). This corner plot shows two diagonals, with the second providing a zoomed-in view of the three brightest scenarios.
- **fig11** — Figure 11, p. 9. Legenda original: Fig. 11. Posterior distributions analogous to Figure 7, but including stellar speckle contamination (⋆ in Table 1). Adding stellar speckles and removing the continuum together degrade the individual exposure constraints by roughly a factor of two, yet the sequential exposures behave more stably over time. Consequently, the combined posterior shape is also approximately a factor of two wider than the speckle-free case.
- **fig12** — Figure 12, p. 10. Legenda original: Fig. 12. Simulation and best-fit spectral decomposition obtained with the ForMoSA HCI+HDS mode for the 1st exposure of the stellar-contaminated AF Lep b-like simulation. The simulated MICADO data are shown in black (with a vertical offset for visualization), alongside the combined best-fit model in brown. This model is further decomposed into the continuum-free planetary contribution (orange) and the stellar speckle model (gray). The bottom panel displays the residuals (data - final combined model) in brown.
- **fig13** — Figure 13, p. 10. Legenda original: Fig. 13. Comparison of concatenated posterior distributions for AF Lep b (contrast = 1.5×10⁻⁴) simulations for three cases: without stellar contamination fitted with the continuum (blue; □ in Table 1), without stellar contamination fitted with the continuum removed (green; □ in Table 1), and with stellar contamination fitted with the continuum removed (orange; ⋆ in Table 1).
- **fig14** — Figure 14, p. 12. Legenda original: Fig. 14. Posterior standard deviation (σ, inverted y-axis) versus absolute bias (∆θ = |θ_ret − θ_true|) for each parameter. The metrics are compared across three separations (speckle-free: solid lines/circles; 217 mas: dashed/squares; 50 mas: dotted/squares) and three planet-to-star contrasts (baseline 1.5×10⁻⁴ in orange, 1.5×10⁻⁵ in green, and 1.5×10⁻⁶ in red). Purple diamonds with orange outlines show the SPHERE+GRAVITY-like results. The black cross and black star represent the "perfect" Exo-REM and the pure stellar contamination (no planetary signal) cases, respectively.
- **fig15** — Figure A.1, p. 15. Legenda original: Fig. A.1. K band contrast versus angular semi-major axis (in mas) for known directly imaged exoplanets. The colorbar indicates the apparent K band magnitude of each target.
- **fig16** — Figure B.1, p. 16. Legenda original: Fig. B.1. MICADO PSF simulation generated with MISTHIC for a zenith angle of 50° and the parameters listed in Table B.1. Top panel: Flux integrated over the wavelength range. The vertical asymmetry due to atmospheric dispersion is visible. Bottom panel: Vertical cross-section of the PSF core as a function of wavelength. The chromatic shift in the centroid position follows the atmospheric dispersion. The 20 mas slit width is indicated by the white rectangles in both panels (vertical in the top panel and horizontal in the bottom panel). To prevent wavelength-dependent flux loss, the slit must remain aligned with the parallactic angle (as in the top panel), ensuring that atmospheric dispersion occurs along the slit length.
- **fig17** — Figure C.1, p. 17. Legenda original: Fig. C.1. Sequence of 60 simulated 30-second exposures for the AF Lep b scenario, tracking the companion as it passes between two telescope spider arms (from a position angle of 30° at the bottom to 89° at the top). The horizontal axis covers the MICADO LSS HK band wavelength range, while the vertical axis displays the extracted flux in photon counts, with an arbitrary offset applied to separate successive exposures.
- **fig18** — Figure D.1, p. 18. Legenda original: Fig. D.1. Wavelength zoomed view of one exposure of the AF Lep b-like planet without stellar contamination. The data and uncertainties are in orange, while the best-fit model is in black. The bottom panel displays the residuals in units of σ, representing the number of standard deviations each observed data point deviates from the best-fit model.
- **fig19** — Figure D.2, p. 18. Legenda original: Fig. D.2. Posterior distributions for the sequence of exposures at a contrast of 1.5×10⁻⁴ without stellar speckle contamination. Same as Figure 7, but for all free parameters.
- **fig20** — Figure D.3, p. 18. Legenda original: Fig. D.3. Same as Figure 8, but for all free parameters.
- **fig21** — Figure D.4, p. 18. Legenda original: Fig. D.4. Same as Figure 10, but for all free parameters. This corner plot features two diagonals, where the second diagonal provides a zoomed-in view of the two brightest scenarios.
- **fig22** — Figure D.5, p. 19. Legenda original: Fig. D.5. Same as Figure 11, but for all free parameters.
- **fig23** — Figure D.6, p. 19. Legenda original: Fig. D.6. Concatenated posterior distributions across all free parameters, comparing the AF Lep b contrast (1.5 × 10⁻⁴) simulation for three cases: without stellar contamination fitted with the continuum (blue), without stellar contamination fitted with the continuum removed (green), and with stellar contamination fitted with the continuum removed (orange).
- **fig24** — Figure D.7, p. 19. Legenda original: Fig. D.7. Full posterior distributions across all free parameters for the concatenated sequences at varying contrasts, including stellar speckle contamination at a fixed separation of 217 mas. This corner plot features two diagonals, where the second diagonal provides a zoomed-in view of the two brightest scenarios.
- **fig25** — Figure D.8, p. 19. Legenda original: Fig. D.8. Full posterior distributions across all free parameters for the concatenated sequences at varying angular separations (50, 100, 150, 217, and 300 mas), including stellar speckle contamination at a fixed contrast of 1.5 × 10⁻⁴.
- **fig26** — Figure D.9, p. 20. Legenda original: Fig. D.9. Zoomed-in spectral region of the idealized, noiseless Exo-REM k26 AF Lep b model. The input data are shown in blue, with the corresponding best-fit model overlaid in black. The bottom panel displays the residuals scaled by the uncertainties.
- **fig27** — Figure D.10, p. 20. Legenda original: Fig. D.10. Posterior distributions for the fit of the idealized, noiseless Exo-REM k26 model at our selected AF Lep b-scenario values.
- **fig28** — Figure D.11, p. 20. Legenda original: Fig. D.11. Posterior distributions for the first seven exposures of the pure stellar speckle control case at a separation of 50 mas.
- **fig29** — Figure D.12, p. 20. Legenda original: Fig. D.12. Concatenated posterior distributions (60 exposures) for the pure stellar speckle control case and the scenario containing a planet at contrast of 1.5 × 10⁻⁶ and separation of 50 mas.
- **fig30** — Figure E.1, p. 21. Legenda original: Fig. E.1. Heatmap representing the RMSE variations for each free parameter. The y-axis represents the contrast (c_p) and the x-axis the separation between the planet and the star in mas. Each parameter is displayed as a sub-grid corresponding to the simulation scenarios detailed in Table 1.
- **fig31** — Figure E.2, p. 21. Legenda original: Fig. E.2. Visualization of the Exo-REM k26 grid spectral sensitivity. The baseline AF Lep b-like model is shown in black, plotted four times with arbitrary vertical flux offsets. For each sequence, as indicated on the right, a single parameter is varied by a specific amount while keeping all other underlying parameters fixed; the resulting spectral variations are plotted in color. The uppermost spectra shows the actual SPHERE+GRAVITY observations (gray) compared to the baseline Exo-REM k26 model used in this work (black).
