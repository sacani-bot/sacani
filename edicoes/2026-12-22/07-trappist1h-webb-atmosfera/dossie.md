# Dossiê — Caracterização atmosférica de TRAPPIST-1 h e de sua estrela ativa com o JWST/NIRSpec-PRISM

Fonte principal: Peacock, S., Rustamkulov, Z., Moran, S. E., Sotzen, K. S., MacDonald, R. J., Lustig-Yaeger, J., Alam, M. K., Bennett, K. A., Kirk, J., Perez, J., Sing, D. K., Stevenson, K. B., Valenti, J. A., & May, E. M. (2026). "Atmospheric Characterization of TRAPPIST-1 h and its Active Host Star with JWST/NIRSpec-PRISM". The Astronomical Journal, 172, 347. DOI 10.3847/1538-3881/aeb943. Versão lida: arXiv:2612.29605v1 [astro-ph.EP], PDF de 55 páginas, 30 figuras e 8 tabelas, licença CC BY 4.0.

Fontes de apoio: página do arXiv (resumo, histórico de submissão, campo "Journal reference", DOI relacionado e licença); post do Astrobiology.com de 22 de dezembro de 2026, assinado por Keith Cowing (reproduz o resumo e os metadados do arXiv; a imagem de destaque é uma cópia menor da Figura 24); tabela do NASA Exoplanet Archive com os sete planetas de TRAPPIST-1 (parâmetros de Agol et al. 2021), baixada pela coordenação.

ALERTA CENTRAL: o artigo NÃO diz que TRAPPIST-1 h não tem atmosfera. Diz que o espectro é plano (melhor ajuste: uma reta), que descarta atmosferas limpas de baixa massa molecular (ricas em hidrogênio) e atmosferas espessas dominadas por CH4, NH3, H2O ou SO2, e que NÃO consegue excluir uma atmosfera de N2 e CH4 com névoa, parecida com a de Titã. A "atmosfera" que aparece na primeira visita é um falso positivo ("merely a mirage", p. 24), produzido por manchas da estrela e por modelos estelares imperfeitos. A correção da segunda visita com o planeta b depende de supor que b não tem ar (premissa, não medida). As "9 novas visitas" necessárias são um limite inferior.

Notação: os números abaixo seguem a fonte, com vírgula decimal; as citações ficam no original em inglês. "V1" é a primeira visita (14 de julho de 2023) e "V2" a segunda (11 de dezembro de 2023).

---

## 1. Fato central em uma frase

Num artigo publicado na revista The Astronomical Journal (volume 172, artigo 347) e enviado ao arXiv em 17 de dezembro de 2026, Sarah Peacock (Universidade de Maryland, Condado de Baltimore, e Centro de Voo Espacial Goddard da NASA), Zafar Rustamkulov (IPAC/Caltech e Universidade Johns Hopkins) e mais 12 pesquisadores analisaram dois trânsitos de TRAPPIST-1 h, o planeta mais externo e mais frio do sistema, observados pelo telescópio espacial James Webb em julho e dezembro de 2023, e concluíram que o espectro do planeta é plano: não há sinal de atmosfera, ficam descartadas atmosferas limpas ricas em hidrogênio e atmosferas espessas de metano, amônia, água ou dióxido de enxofre, mas uma atmosfera nebulosa de nitrogênio e metano, parecida com a de Titã, continua possível; a primeira observação foi distorcida por manchas na estrela, e a segunda captou uma erupção de cerca de 6.100 kelvin seguida de um trânsito simultâneo do planeta b.

---

## 2. Inventário de dados (na ordem das seções da fonte)

### 2.0 Metadados (p. 1, p. 38; página do arXiv; post)

- Cabeçalho do PDF: "Draft version December 21, 2026"; "Typeset using LATEX default style in AASTeX7.0.1" (p. 1). A data do rascunho não é data de publicação; ignorar.
- Margem: "arXiv:2612.29605v1 [astro-ph.EP] 17 Dec 2026" (p. 1). Página do arXiv: uma única versão (v1), enviada em 17 de dezembro de 2026, às 20h01 UTC; listagem cruzada em astro-ph.SR; DOI do arXiv 10.48550/arXiv.2612.29605; "Journal reference": AJ 172, 347 (2026); DOI relacionado 10.3847/1538-3881/aeb943; licença CC BY 4.0 (http://creativecommons.org/licenses/by/4.0/).
- 14 autores, na ordem do PDF (p. 1): Sarah Peacock (1, 2, ∗), Zafar Rustamkulov (3, 4, ∗), Sarah E. Moran (5, †), Kristin S. Sotzen (6), Ryan J. MacDonald (7), Jacob Lustig-Yaeger (6), Munazza K. Alam (5), Katherine A. Bennett (4), James Kirk (8), Junellie Perez (4), David K. Sing (9, 10), Kevin B. Stevenson (6), Jeff A. Valenti (5) e E. M. May (6).
- Notas (p. 1): "∗ These authors contributed equally" (primeira autoria dividida entre Peacock e Rustamkulov; o cabeçalho das páginas pares diz "Peacock & Rustamkulov"); "† NHFP Sagan Fellow" (Moran; bolsa do programa NASA Hubble Fellowship, não é título acadêmico).
- Afiliações (p. 1): 1 University of Maryland, Baltimore County, MD; 2 NASA Goddard Space Flight Center, Greenbelt, MD; 3 IPAC/Caltech, Pasadena, CA; 4 Department of Earth and Planetary Sciences, Johns Hopkins University, Baltimore, MD; 5 Space Telescope Science Institute, Baltimore, MD; 6 Johns Hopkins APL, Laurel, MD; 7 School of Physics and Astronomy, University of St Andrews, Reino Unido; 8 Department of Physics, Imperial College London, Reino Unido; 9 Department of Earth & Planetary Sciences, Johns Hopkins University (mesmo departamento da afiliação 4, grafado de outro modo); 10 William H. Miller III Department of Physics & Astronomy, Johns Hopkins University.
- Programa: Ciclo 1 do JWST, General Observer (GO) 1981, investigadores principais K. Stevenson e J. Lustig-Yaeger (p. 3); o programa busca atmosferas de planetas rochosos em torno de anãs M.
- Post do Astrobiology.com: 22 de dezembro de 2026, por Keith Cowing; reproduz o resumo e os metadados; imagem de destaque = Figura 24 reduzida (não usar).

### 2.1 Resumo (p. 1)

- "ultra-precise JWST/NIRSpec-PRISM transit spectroscopy" dos planetas terrestres TRAPPIST-1 b e h, com caracterização ampla da estrela anã ultrafria variável.
- Dois trânsitos de h separados por 150 dias dão espectros de transmissão "markedly different".
- A segunda visita teve uma erupção brilhante, com possível pulsação quase periódica depois dela, e um trânsito simultâneo do planeta b.
- Modelagem conjunta de espectros e curvas de luz das duas visitas restringe trânsitos, escurecimento de borda, emissão da erupção e efeitos instrumentais.
- Para h, modelos diretos e recuperações atmosféricas favorecem um espectro plano.
- "We rule out clear-sky low–mean-molecular-weight atmospheres up to ∼1000× solar metallicity" e impõem limites superiores à pressão na superfície para várias composições; nenhuma das abordagens exclui "a N2/CH4-rich Titan-like atmosphere". (Ver inconsistência (a), seção 4.2.)
- Corrigir o sinal estelar da V2 com o trânsito simultâneo de b produz mudanças "negligible" nas restrições atmosféricas.
- Análise estelar: propriedades da erupção, espectro de contaminação da V1, escurecimento de borda dependente do comprimento de onda e evolução de indicadores de atividade da cromosfera ao longo de uma rotação.
- Erupção "typical for TRAPPIST-1", temperatura de ∼6100 K e energia bolométrica de ∼10^32 erg (= ∼10^25 joules).
- Novos modelos PHOENIX calculados; é preciso investigar se o desajuste na região de 1,5–2 µm vem da estrutura atmosférica, das opacidades ou do tratamento das heterogeneidades da superfície. (Ver inconsistência (c).)

### 2.2 Seção 1 — Introdução (p. 1–4)

- TRAPPIST-1 tem 7 exoplanetas terrestres com trânsitos profundos, de ∼1% (Gillon et al. 2016, 2017; Luger et al. 2017; Agol et al. 2021); temperaturas de equilíbrio de 400 a 170 K; raios de 0,76 a 1,1 R⊕ (p. 1).
- "no atmospheres have yet been detected in the system"; mesmo atmosferas de alta massa molecular parecidas com a da Terra dariam sinais de ∼50 ppm, no limite do JWST (Morley et al. 2017; de Wit et al. 2018; Lustig-Yaeger et al. 2019) (p. 1).
- Estrela: pequena, 0,12 R☉, totalmente convectiva, anã vermelha ultrafria de 2550 K (Van Grootel et al. 2018), com erupções frequentes (p. 1–2).
- Anãs M frias ficam magneticamente ativas por até vários bilhões de anos (Pass et al. 2025); a borda interna da zona habitável de uma anã totalmente convectiva migra de ≈0,2 para ≈0,02 UA em ∼1 bilhão de anos; h, a 0,06 UA, teria passado os primeiros ∼30 milhões de anos dentro da borda interna da zona habitável (Luger & Barnes 2015), supondo migração orbital desprezível (p. 2).
- h ainda recebe "hundreds to thousands of times Earth's X-ray and EUV flux budget" (Peacock et al. 2019; Van Looveren et al. 2024) (p. 2).
- Rotação de 3,3 dias; idade cinemática de 7,6 ± 2,2 bilhões de anos (Burgasser & Mamajek 2017) (p. 2).
- Vida et al. (2017): 42 erupções no K2, energias típicas de 10^30 a 10^33 erg; 12% complexas, com vários picos. Erupções acima de 10^29 erg a cada 1–2 dias; superflares acima de 10^33 erg de 4 a 6 vezes por ano (Paudel et al. 2018, 2019; Glazier et al. 2020) (p. 2).
- Erupções em luz branca de anãs M costumam ser descritas por corpos negros de 9000–10000 K (Hawley & Fisher 1992); em TRAPPIST-1, Maas et al. (2022) e Howard et al. (2023) acharam 2900–8000 K (p. 2).
- Efeito da fonte de luz do trânsito (TLS): "can mimic, obscure, or confuse atmospheric signals"; a fotosfera fria permite água molecular, feição dominante do espectro da estrela; o brilho óptico varia ∼1% em minutos, horas e dias; sinais espúrios de centenas de ppm nas curvas de trânsito; ultravioleta e raios X milhares de vezes mais intensos que na Terra; planetas com rotação travada por maré (p. 2).
- Nenhum espectro publicado alcança sensibilidade para detecção convincente de atmosfera compacta de 1 bar; nenhuma atmosfera dominada por hidrogênio detectada em planeta rochoso (p. 2).
- Antecedentes no sistema (p. 2–3): b e c, atmosferas limpas ricas em hidrogênio descartadas, com contaminação estelar (Lim et al. 2023; Radica et al. 2024); emissão térmica de b e c com MIRI compatível com pouca ou nenhuma atmosfera (Greene et al. 2023; Zieba et al. 2023); b em 12,8 µm inconclusivo (Ducrot et al. 2024); curva de fase de b e c (Gillon et al. 2025): b provavelmente sem atmosfera substancial, c ambíguo; c, atmosferas acima de 1 bar descartadas com significância tentativa de 2σ (Radica et al. 2025); f, atmosferas limpas de H2/He acima de 3 mbar descartadas, mas não uma de N2 acima de 1 bar (Lim et al. 2026); d, inclinações de contaminação de 500–1000 ppm, espectro plano a ±100–150 ppm depois da correção, H2 limpo descartado a mais de 3σ (Piaulet-Ghorayeb et al. 2025); e, quatro trânsitos com contaminação que os modelos não reproduzem; só atmosferas primárias nubladas com ≥80% de H2 descartadas a mais de 3σ (Espinoza et al. 2025); cenários ricos em CO2 fracamente desfavorecidos, rocha nua e N2 com traços de CO2/CH4 ainda viáveis (Glidden et al. 2025).
- Trânsitos quase simultâneos: campanha e/b (Allen et al. 2026); b usado para corrigir c reduziu a contaminação por um fator de 2,5 nos comprimentos de onda curtos (Rathcke et al. 2025) (p. 3).
- Linha costeira cósmica (Zahnle & Catling 2017): relação empírica I ∝ v_esc^4 entre insolação e velocidade de escape que separa corpos com e sem atmosfera no Sistema Solar; os alvos do GO 1981 foram escolhidos perto da linha. Os quatro primeiros (LHS 475 b, GJ 486 b, GJ 1132 b e GJ 341 b) deram resultados inconclusivos (p. 3).
- Ruído vermelho sistemático típico de séries temporais do JWST: ∼100 ppm/h, comparável a eclipses secundários (p. 3).
- "The lack of convincing atmosphere detections with JWST may indicate that the shoreline should be more conservative for X-ray-active M-dwarf host stars." (p. 3)
- TRAPPIST-1 h: "the lowest equilibrium temperature of all confirmed transiting terrestrial planets (Teq = 172 K)" (Christiansen et al. 2025; Mullally et al. 2019); Mp = 0,326 ± 0,02 M⊕; Rp = 0,755 ± 0,014 R⊕; velocidade de escape 7,3 km/s (Agol et al. 2021) (p. 3–4).
- Pela linha costeira cósmica, a baixa irradiação de h sugere mais chance de reter atmosfera que a dos planetas mais quentes, apesar da baixa gravidade (p. 4).
- Hubble/WFC3 só descartou atmosfera de H/He sem aerossóis (Gressier et al. 2021; Garcia et al. 2022) (p. 4).
- Água e CO2 congelam na temperatura de equilíbrio de h; a priori, uma atmosfera de nitrogênio como a de Titã ou a da Terra seria a mais provável de sobreviver; N2 condensa a ≈77 K a 1 bar (p. 4).

### 2.3 Seção 2 — Observações e redução (p. 4–12)

Resumo das observações (p. 4):
- Trânsitos de h em 14 de julho e 11 de dezembro de 2023; cada visita: 10.550 integrações em 4,036 horas; NIRSpec PRISM, modo Bright Object Time Series (BOTS), subarranjo SUB512 de 32×512 pixels, fenda de 1,6″×1,6″ (grafada "SUB1600A1" no texto); 5 grupos por integração; leitura NRSRAPID; cadência efetiva de 1,377 s; ciclo de trabalho de 67%.
- Cobertura de 0,6 a 5,3 µm; resolução R de 200 no óptico, caindo para 65 em 1,2 µm e subindo linearmente até 850 na borda vermelha do detector.
- Saturação parcial planejada na região brilhante de 1,1–1,8 µm (o núcleo satura após dois grupos), para melhorar o ciclo de trabalho.
- Inclinação de acomodação de 200 ppm nos primeiros 30 minutos; dados de "exquisite quality".
- Duas reduções independentes: FIREFLy e Eureka!.

FIREFLy (p. 4–6):
- Pipeline jwst versão 1.12.5; contextos CRDS 1188 e 1197; etapa de "jump" pulada para não afetar o salto da erupção (e pulada também na V1, por uniformidade).
- Sinalização manual de saturação antes de ∼80% do poço cheio (65536 contagens); nenhuma parte do espectro mostrou não linearidade nos três primeiros grupos.
- Tremor do traço ≤0,01 pixel RMS, com exceção de um deslocamento breve de 0,06 pixel causado pela erupção azul da V2.

Eureka! (p. 6): 47 canais na V1 e 30 na V2, de 0,8 a 5,3 µm; escurecimento de borda calculado com SPAM; metalicidade 0,04, log g 5,24 e Teff 2566 K para a estrela.

Ajuste das curvas de luz (p. 6–11):
- Modelo de erupção (equações 1–6) com impulso e decaimento e um oscilador harmônico amortecido para a pulsação; trânsitos com batman; ajustes com lmfit/emcee (1.200 passos, 400 de queima, 100 caminhantes, ∼120 mil chamadas); densidade estelar fixa em 75,05 g/cm³ (Agol et al. 2021).
- Diferença de 2,5σ no parâmetro de impacto de h entre as visitas, atribuída a ruído vermelho propagado por covariâncias (p. 8).
- "Planet h's white-light transit depth is 3-σ discrepant between the two visits" — atribuída ao TLS (p. 8). (Ver inconsistência (k).)
- Duração do trânsito de h: incerteza calculada de 6 s em cada visita; valores centrais concordam em 3,6 s (p. 8).
- Resíduos chegam a 20 ppm em escalas de ∼1 h; excesso de ruído vermelho de 50 ± 10 ppm em 1–10 minutos (p. 8).
- Espectros em três resoluções médias: R = 17, 23 e 51; q2 fixo no valor da luz branca da V2, 0,3 (Spitzer: 0,26 ± 0,19 e 0,49 ± 0,2) (p. 11).

Tabela 1 (FIREFLy, luz branca; p. 10):
- Período: b 1,510826 d; h 18,772866 d. a/R⋆: 20,84 e 111,8. Excentricidade 0.
- Parâmetro de impacto: b 0,1144 ± 0,0100; h 0,3673 ± 0,0032 (V2) e 0,3748 ± 0,0043 (V1).
- Profundidade do trânsito: b 0,7275 ± 0,0024%; h 0,3184 ± 0,0031% (V2) e 0,3408 ± 0,0014% (V1).
- q1 e q2: 0,2197 ± 0,0181 e 0,2975 ± 0,0311 (V2); 0,3112 ± 0,0369 e 0,1578 ± 0,0471 (V1).
- Inclinação: b 89,685 ± 0,027°; h 89,8118 ± 0,0016° (V2) e 89,8079 ± 0,0022° (V1).
- Rp/R⋆: b 0,085293 ± 0,000140; h 0,056430 ± 0,000276 (V2) e 0,058379 ± 0,000120 (V1).
- Rp: b 7073 ± 12(78) km; h 4680 ± 23(56) km (V2) e 4841 ± 10(54) km (V1). O artigo não explica o número entre parênteses (provavelmente a incerteza total com o raio da estrela; não confirmado).
- Duração total: b 35,881 ± 0,033 min; h 76,240 ± 0,098 min (V2) e 76,184 ± 0,115 min (V1). Entrada/saída: b 2,857 min; h 4,671 min (V2) e 4,848 min (V1).
- Legenda da Figura 1: a curva da V2 não mostra trânsito planeta-planeta, porque os parâmetros de impacto de b e h são diferentes.

### 2.4 Seção 3 — Espectros de trânsito dos planetas (p. 13–17)

- As duas reduções concordam; a V1 mostra estrutura de ∼500 ppm; a V2 é plana (p. 13–15).
- Descontaminação de h com b (equação 12; p. 13), sob três premissas: 1) as cordas de trânsito dos dois planetas cobrem fotosfera de espectro semelhante; 2) o espectro da estrela muda pouco durante os dois trânsitos; 3) "planet b is an airless world". Método semelhante ao de Rathcke et al. (2025).
- Efeito da correção em h: incerteza média de 68 para 96 ppm; dispersão RMS de 57 para 83 ppm (p. 13).
- Planeta b: a reta é preferida (χ²ν = 1,07); modelos de 1 bar de SO2 e de CO2 são piores a 1,39σ e 1,60σ, respectivamente (legenda da Figura 7: χ²ν 1,25 e 1,33) (p. 13).
- A excursão positiva tentativa de ∼2σ no canal óptico de 0,55–0,95 µm desaparece após a correção (p. 13–14).
- "in this case planet b has limited information content and is only marginally useful for contamination correction"; os autores preferem o espectro original (p. 14).
- GO 6456 (P.I. Allen) observou 6 pares de trânsitos quase simultâneos de b e e (p. 14).
- Ressalvas da correção (p. 14): parâmetros de impacto de b e h diferem em ∼0,25; latitudes estelares das cordas diferem em ∼15°; variações de ∼0,1% dentro da visita e de ∼1% entre visitas.

Seção 3.1 — Contaminação por atividade na V1 (p. 15–17):
- V2 descarta feições maiores que 100 ppm; V1 mostra variações de 600 ppm (p. 15).
- Aumento de 500 ppm no canal mais azul: a corda de h passa por região mais azul/quente que a média, ou o resto da estrela tem mais regiões vermelhas/frias (p. 15).
- Equação 13 (variação relativa da profundidade). "The Visit 2 deviations range from ϵ2.05 µm = −6.4% ± 2 to ϵ0.7 µm = 10% ± 2 (Fig. 8)" — o contexto indica que se trata da V1 (ver inconsistência (e)). Elevação de ∼7% abaixo de 1 µm; mínimos locais em 1,1, 1,5 e 2,0 µm; máximos em 1,28, 1,68 e possivelmente 1,95 e 2,25 µm (p. 15).
- Os máximos de profundidade coincidem com os picos de brilho entre bandas de água do espectro estelar, que vêm de regiões mais profundas e quentes da fotosfera; anticorrelação marcante com a razão entre os espectros da estrela nas duas datas (p. 15–16).
- A V2 tem pelo menos ∼3× menos dispersão estruturada que a V1 (p. 16–17); discussão de escurecimento de borda magnético (Kostogryz et al. 2024).

### 2.5 Seção 4.1 — Modelos diretos (p. 17–20)

- Modelos comparados: atmosferas de uma só espécie a 1 bar; atmosferas de metalicidade solar variada; espectro empírico de Titã de Robinson et al. (2014), reescalado para a escala de altura esperada de h (∼9 km contra ∼20 km de Titã); reta (planeta muito nublado, nebuloso ou sem atmosfera) (p. 17–18).
- Parâmetros (Agol et al. 2021): raio estelar 0,1192 R☉; b: 1,374 M⊕, 1,116 R⊕, Teq 400 K; h: 0,326 M⊕, 0,755 R⊕, Teq 170 K (p. 18). (Ver inconsistência (d) sobre 172 K.)
- CHIMERA para equilíbrio termoquímico (temperatura intrínseca 150 K, superfície a 10 bar); PICASO para transferência radiativa, opacidades reamostradas a R = 60 mil (p. 18).
- CO2 deve condensar totalmente em h, mesmo numa atmosfera tênue; os ajustes com CO2 servem como teste (p. 18).
- "all models for planet b are ruled out, although not with strong significance, suggesting that stellar contamination dominates the measured spectrum" (p. 18). (Ver inconsistência (l).)
- Critério de Trotta (2008): rejeição acima de 2,1σ = "weakly rejected" (p. 18).
- h, espectro original: reta χ²ν 0,51–0,81; Titã reescalado 0,58–0,82; descontaminado: reta 0,70–0,97, Titã reescalado 0,73–0,97. "Therefore, the data do not statistically distinguish between a flat spectrum and a Titan-like atmosphere." (p. 18)
- Titã limpo: isotérmico a 170 K, 0,94 N2, 0,057 CH4, 0,001 H2, 1,5 bar na superfície; χ²ν 0,95–1,03 no espectro original (p. 18; Mandt et al. 2022 sobre h como exo-Titã). (Ver inconsistência (b).)

Tabela 2 (p. 20) — resoluções baixa/média/alta:
- Original, χ²ν: CO2 0,61/0,77/0,85 ("allowed but unphysical"); CH4 1,56/1,62/1,24 (fracamente rejeitado; σ 2,19/2,61/1,85); 1000× solar 0,87/0,89/0,95 ("Allowed"; σ 0,43/0,44/0,49); Titã limpo 0,74/0,93/0,91; Titã reescalado 0,58/0,69/0,82; reta 0,51/0,70/0,81.
- Original, RMS dos resíduos (ppm): reta 57,4/72,0/108,8; Titã reescalado 58,2/69,4/108,7; Titã limpo 67,2/82,4/115,1; 1000× solar 77,4/82,0/117,1; CH4 91,4/107,7/134,0; CO2 61,0/76,1/111,7.
- Descontaminado, χ²ν: CO2 0,72/0,97/0,98; CH4 1,31/1,50/1,22 (σ 1,53/2,26/1,74); 1000× solar 0,95/1,10/1,06 (RMS 98,6/115,5/168,8; "Allowed"); Titã limpo 0,86/1,12/1,04; Titã reescalado 0,73/0,95/0,97; reta 0,70/0,96/0,97.

### 2.6 Seção 4.2 — Recuperações atmosféricas (p. 18–25)

Configuração (p. 18–21):
- POSEIDON; contaminação estelar com duas heterogeneidades (regiões frias e quentes); modelos PHOENIX via PyMSG; R⋆ = 0,12, Teff 2566 K, log g 5,2396, [Fe/H] 0,04.
- Sete gases livres (N2, H2O, CH4, CO2, CO, NH3, SO2) mais H2+He (0,8547:0,1453); atmosfera de 10^-7 a 100 bar em 100 camadas; espectros a R = 20.000 de 0,46 a 6,0 µm; 2.000 pontos vivos (PyMultiNest).
- Recuperações usam a versão R ∼ 51 do espectro FIREFLy de h (p. 19).
- Tabela 3 (p. 21): Tphot N(2566, 50²) K; Tspot U(2300, 2716) K; Tfac U(2416, 3079) K; frações de cobertura U(0; 0,5); raio de referência U(0,9605; 1,2995) R; log10 Psurf U(−7, 2) ou U(−7, 0); temperatura U(200, 900) K; razões de mistura com prior CLR(−12, 0); expoente de névoa U(−20, 2); fator de Rayleigh log10 a U(−4, 8). Teto de 100 bar sem refração ou de 1 bar para aproximar o limite da refração.
- Refração: para os parâmetros de h e 100% N2, a pressão máxima que pode ser sondada é de 0,1–1 bar, conforme a temperatura (Robinson et al. 2017); "while TRAPPIST-1 h could theoretically possess an atmosphere thicker than 1 bar, we would not see it as such in transit" (p. 21).

Resultados (p. 21–25):
- V1: contaminação estelar clara; fator de Bayes de 1212 contra a reta; χ²ν 1,92 contra 2,25; manchas "≈ 80 K colder than the photosphere covering > 28% of the stellar hemisphere" (p. 21–23). (Ver inconsistência (j).)
- O modelo de contaminação não explica um aglomerado de profundidades elevadas em 4,2–4,4 µm e subestima a maior parte abaixo de 1 µm; resíduos atribuídos a modelos estelares imprecisos, como listas de linhas desatualizadas (Husser et al. 2013) (p. 23).
- Sem refração, o ajuste conjunto produz "an ∼10 bar N2-dominated atmosphere with ∼10 ppb CH4" (χ²ν 1,85 contra 1,92), por causa de CH4 "misidentified" em 3,3 µm e da absorção induzida por colisão N2–N2 em 3,7–5,2 µm; a refração impõe pressão efetiva máxima de ∼1 bar; incluída, a evidência some (p. 23–24). (Ver inconsistência (f).)
- "an important failure mode in joint stellar + atmosphere retrievals for rocky planets transiting ultra-cool M dwarf stars" (p. 24).
- V2: nem contaminação nem atmosfera; reta preferida (χ²ν 0,85); com o prior de refração, log10 Psurf < −2,09, ou < 8 mbar (95%); "confirms that the atmospheric solution seen for Visit 1 is merely a mirage" (p. 24).
- V2 descontaminada, um só gás: CH4 < 0,6 mbar; NH3 < 0,6 mbar; H2O < 2 mbar; SO2 < 19 mbar; CO < 81 mbar (p. 24). Com a versão R ∼ 17, o limite de CH4 enfraquece para "log Psurf < 5 mbar" (p. 24; ver inconsistência (g)).
- Rótulos da Figura 11 (log10 Psurf, bar): CH4 < −3,21; NH3 < −3,19; H2O < −2,64; SO2 < −1,73; CO < −1,09; CO2 < −0,59 (este último, ≈0,26 bar, só aparece na figura). Raios de referência: 0,74–0,77; temperaturas < 361–379 K.
- Atmosfera tipo Titã (N2 com CH4 minoritário): limite de CH4 ≈ 10% (log10 CH4 < −1,02), sem restrição à pressão na superfície (p. 24–25).
- Figura 12 (p. 25): exceto para CO2, os limites recuperados são mais restritivos que as superfícies impostas pela refração; "thick clear atmospheres can be largely ruled out". CO2 é o único gás cujo limite é compatível com o limite de refração, e é fisicamente implausível em h.
- Atmosferas espessas com nuvens altas não são excluídas (Turbet et al. 2023); composição tipo Titã (Mandt et al. 2022) "remains viable" (p. 25).

Tabela 4 (p. 23) — ln Z, χ², graus de liberdade, χ²ν:
- V1: reta 652,3 / 196,1 / 87 / 2,25; contaminação estelar 659,4 / 157,8 / 82 / 1,92; contaminação + atmosfera sem refração 663,0 / 131,0 / 71 / 1,85; com refração 655,4 / 152,3 / 71 / 2,15.
- V2: reta 668,7 / 73,0 / 86 / 0,85; contaminação 665,8 / 72,1 / 81 / 0,89; contaminação + atmosfera: ln Z 664,4 e 664,6, χ²ν 1,03 em ambos.
- V2 descontaminada: reta 632,1 / 86,3 / 86 / 1,00; gases únicos χ²ν 1,05; tipo Titã 632,2 / 1,06; vários gases 631,3 / 1,15.

Figura 10 (rótulos legíveis na figura, com sinais de menos):
- V1 sem refração: log N2 = −0,00; log CH4 = −7,69; log CO2 = −9,35; T = 378 K; log Psurf = 1,41 (≈26 bar).
- V1 com refração: log N2 = −4,11; log CH4 = −7,26; log CO2 = −7,41; T = 272 K; log Psurf = −1,43.
- V1 estrela: fspot > 0,22–0,28; ffac < 0,35–0,40; Tspot 2635–2652 K; Tfac 2715–2728 K; Tphot 2689–2705 K.
- V2: log Psurf < −1,42 (sem refração) e < −2,09 (com refração); T < 351 K; fspot < 0,39–0,41; Tspot ≈ 2493–2495 K; Tfac ≈ 2618–2624 K; Tphot ≈ 2566–2569 K.

### 2.7 Seção 5.1 — A erupção (p. 25–32)

- Estrela cinematicamente velha, mas com atividade diária documentada; cada visita mostrou fenômenos estelares próprios (p. 25).
- Monitoramento em solo de 5 noites com o espectrógrafo KOSMOS no telescópio de 3,5 m do Observatório Apache Point (APO) (p. 26; Apêndice D).
- Erupção identificada visualmente na V2, antes dos trânsitos simultâneos de b e h (p. 26).
- Dados agrupados de ∼1,3 s para ∼30 s (ganho de sinal-ruído de 3,3–5,4×); linha de base do fluxo pré-erupção calculada entre 22 e 85 minutos após o início (p. 26; ver inconsistência (n)).
- Linhas não resolvidas (elementos de ∼40–200 Å entre 0,6 e 1,5 µm); Hα (0,6565 µm) é a única linha com aumento significativo acima do contínuo; espectro da erupção dominado pelo contínuo, com subida acentuada no azul; 0,6–3 µm bem descrito pela cauda de Rayleigh-Jeans de um corpo negro (p. 26).
- Equação 14 (Howard et al. 2023); R⋆ = 0,1192 ± 0,0013 (Agol et al. 2021); d⋆ = 12,46 ± 0,02 pc (Gaia DR3) (p. 26).
- Resultado: Teff = 6100 ± 400 K; Xeff = 0,004% (fração do disco em erupção; = 4 × 10^-5, como na Figura 13); típico de anãs M e das erupções de TRAPPIST-1 (2900–7940 K; Maas et al. 2022; Howard et al. 2023) (p. 26).
- Aumento de fluxo perto de 1,3 µm, próximo da região saturada (1,1–1,3 µm) e do salto de Brackett (∼1,5 µm); origem astrofísica ou instrumental incerta; mascarar não muda o resultado (p. 26).
- Pico da erupção bem acima de 10σ em todos os canais ópticos; excesso não térmico com Hα e possivelmente He I 6678 Å por ∼1 hora; excesso persistente em 1,5–1,57, 1,65–1,7 e 1,9–2,3 µm até o fim da observação; elevação temporária em 1,02 e 1,08 µm que some após 50 minutos e volta 40 minutos depois, durante o trânsito de b (p. 26–27).
- Pelo menos 43 picos espectrais distintos, todos ≥3σ; identificações prováveis via banco NIST: séries de Pfund (β a ϵ), Brackett (α a ϵ), Paschen (α a ϵ), Balmer (α) e Humphreys (ϵ); V I, Fe I, K I, O I, Na I (p. 27).
- He I 10830 Å: pico de 10σ durante a erupção e fluxo 2–3σ acima durante o trânsito de b, possível sinal de TLS (p. 27).
- Excesso contínuo persistente acima de 1,6 µm após a erupção, talvez por aquecimento ou mudança estrutural na superfície (Vasilyev et al. 2025) (p. 27).
- Curvas de linhas: Hα detectada com clareza; Ca IRT e Pδ tentativas (< 1% acima do contínuo); He I, Pϵ e He IRT desprezíveis (< 0,1%) (p. 27–28).
- Hα mostra subida secundária 30 minutos após o início: erupção complexa, pulsação quase periódica (QPP) amortecida ou arcada de erupção. Oscilador: amplitude de 400 ± 40 ppm em luz branca, período P = 2,15 ± 0,05 h, mais longo que as QPPs típicas de anãs M (segundos a dezenas de minutos) (p. 28).
- Figura 14: "No other flares are apparent." (p. 28)

Tabela 5 (p. 31) — duração (min), amplitude (ΔF/F), log L0 (erg/s), ED (s), log E (erg):
- Hα: 0,6565 µm; 52,0; 0,117 ± 0,008; 26,4 ± 0,03; 334 ± 23; log E 28,93 ± 0,07.
- Ca IRT (tentativa): 0,8544 µm; 46,5; 0,008 ± 0,001.
- Pδ (tentativa): 1,0052 µm; 37,9; 0,004 ± 0,001.
- TESS (0,6–1,1 µm): 31,8; 1,535 ± 1,4236; 29,34 ± 1,1; 310 ± 288; log E 31,83 ± 0,06.
- J (1,1–1,4 µm): 40,9; 0,031 ± 0,001; 29,42 ± 0,01; 21 ± 1; log E 30,74 ± 0,04.
- H (1,3–1,9 µm): 60,1; 0,054 ± 0,0002; 29,42 ± 0,002; 65 ± 2; log E 31,24 ± 0,004.
- Ks (1,9–2,4 µm): 59,1; 0,047 ± 0,0002; 29,18 ± 0,002; 133 ± 4; log E 31,31 ± 0,004.
- Duração definida como o tempo entre a subida e o momento em que o fluxo acumulado chega a 95% do total.

Comparação (p. 30):
- Temperatura ∼1000–2000 K mais alta que a das erupções de TRAPPIST-1 vistas com NIRSpec por Howard et al. (2023); energia mais concentrada no contínuo.
- Hα com 12% acima do contínuo (contra 22–34% em Howard et al. 2023 e ∼0,2% em Radica et al. 2024); 2–3× menos energia em Hα; uma ordem de grandeza mais energia no contínuo.
- Banda Ks permanece elevada até o fim, como em erupções vistas com NIRISS (Vasilyev et al. 2025).

### 2.8 Seção 5.2 — Modelos da estrela (p. 30–36)

- Espectro estelar fora do trânsito calibrado em fluxo (Apêndice E); resultados apresentados para as duas visitas, porque a superfície muda em 150 dias (p. 30).
- Com os parâmetros da literatura: grade BT-Settl (Allard et al. 2012), χ²ν 6,7/6,6 com log g 5,5 e 10,7/8,4 com log g 5,0 (V1/V2); NewEra, 9,5/9,1 com log g 5,5 e 6,1/4,8 com log g 5,0 (p. 32).
- Melhor modelo único: Allard, Teff 2500 K, log g 5,5, Z = 0,5, χ²ν 6,2/5,9; NewEra, Teff 2500 K, log g 4,5, Z = 0,5, χ²ν 4,3/3,0 (p. 33).
- Multicomponente Allard: 67% fotosfera a 2500 K, 18% manchas a 2400 K, 15% fáculas a 2700 K, χ²ν 5,2 (V1); V2: 22% manchas a 2300 K, 20% fáculas a 2700 K, χ²ν 3,9. NewEra: 81% fotosfera, 0% manchas, 19% fáculas a 2600 K, χ²ν 4,2/2,9 (p. 33).
- "No model is able to reproduce the observation between 1.6 – 1.7 µm." (legenda da Figura 18, p. 33)
- Nova grade PHOENIX V20.01 (p. 34): Teff 2300–2700 K; log g 4,25–5,25; Z −0,2 a 0,2; carbono 8,34–8,47; oxigênio 8,60–8,72; comprimento de mistura α = 0,5, 2, 4; várias listas de linhas de água (BT2, AMES, SCAN, POKAZATEL); a nova versão do PHOENIX usa uma ordem de grandeza mais linhas que a anterior. O modelo revisto com os parâmetros de Agol et al. (2021) ajusta pior que os melhores Allard e NewEra, com χ²ν 7,3, por desvios em 1,1–1,3 e 1,6–1,7 µm.
- Aumentar a razão C/O melhora 1,3–2,1 µm, mas reduz o fluxo abaixo de 1,2 µm (p. 34).
- Melhor modelo único da nova grade: Teff 2600 (+0/−50) K, log g 5,24 (+0/−0,74), Z = 0, C/O = 0,7, α = 2; χ²ν 4,8 (V1) e 3,8 (V2) (p. 34).
- Melhor multicomponente: Teff 2600 (+0/−150) K, log g 5,0, Z = 0,2, C/O = 0,7, α = 2; manchas a 2300 (+200/−0) K cobrindo 26 (+23/−26)% (V1) e 25 (+24/−25)% (V2); fáculas a 2650 (+50/−0) K cobrindo 49 (+0/−37)%; χ²ν 4,5 e 3,5 (p. 34). (Ver inconsistência (m).)
- Comparação: fáculas mais extensas que os 7–27% de trabalhos anteriores (Lim et al. 2023; Radica et al. 2025); Piaulet-Ghorayeb et al. (2025) favorecem fáculas muito mais quentes (∼3000–3300 K) e menores (≲3%) (p. 34).
- Figura 20: espectro SpeX de 2016 (Gillon et al. 2016), cerca de 10 anos antes, confirma que a saturação parcial não explica o desajuste em 1,6–1,7 µm; os maiores efeitos de gravidade ficam em 0,6–0,8 µm e 2,25–2,33 µm (p. 36).
- Escurecimento de borda modelado pelo PHOENIX fica dentro de 1σ do medido (χ²ν 2,6 e 1,5) (p. 36–37).
- Causas candidatas do desajuste: modelos 1D contra 3D (Witzke et al. 2022; Norris et al. 2023), hidretos metálicos (Gharib-Nezhad et al. 2021), alargamento de Van der Waals (Glidden et al. 2026), poeira, granulação 3D (p. 35–36).

### 2.9 Seção 6 — Conclusão (p. 36–38)

- Dois trânsitos com 150 dias de intervalo; a configuração compacta e a atividade da estrela fizeram a segunda visita captar, por coincidência, uma erupção com possível QPP de horas e o trânsito simultâneo do planeta mais interno e do mais externo (p. 36).
- Erupção semelhante a outras: temperatura "around 6000 K" e energia total da ordem de 10^32 erg (p. 36). (Ver inconsistência (d).)
- V1 muito contaminada, com bandas de água invertidas que indicam regiões ricas em água não ocultadas (p. 36).
- Espectros de b e h na V2 sem sinais significativos de contaminação; b, "which is likely airless", não deu correção útil (p. 37).
- Para h, modelos diretos não distinguem entre espectro plano e atmosferas de N2/CH4 de 1 bar; recuperações descartam atmosferas espessas dominadas por CH4, NH3, H2O ou SO2 (p. 37–38).
- "a minimum of approximately 9 more uncontaminated transits are needed to reject a featureless spectrum at 5σ significance", supondo atmosfera nebulosa análoga à de Titã e ruído que cai como √N; o TLS pode complicar, e a estimativa é um limite inferior (p. 38).
- "nearly 2,000 new models"; o disco pode ter "∼25% spots and ∼50% faculae"; os modelos não reproduzem 1,6–1,7 µm; detalhes não capturados por modelos PHOENIX 1D não magnetizados (p. 38).
- KOSMOS: variação de 500% de uma noite para outra nas larguras equivalentes de Hα e Hβ, aproximadamente em fase com a rotação de 3,3 dias, e não com erupções individuais; regiões ativas da cromosfera podem ter vida longa e não estar ligadas de forma simples às heterogeneidades da fotosfera (p. 38).

### 2.10 Agradecimentos e instalações (p. 38)

- Observações do JWST (NASA/ESA/CSA), dados do Mikulski Archive for Space Telescopes (MAST); apoio ao programa GO-1981 pela NASA via STScI; parte do trabalho usou dados do ESO Science Archive Facility (DOI 10.18727/archive/71).
- Financiamentos: S.P., NASA 80GSFC24M0006; S.E.M., NASA Hubble Fellowship HST-HF2-51563; "L.C.M. and J.L.Y." pelo Exoplanet Research Program, 80NSSC23K0268. L.C.M. não está na lista de autores.
- Instalação: JWST/NIRSpec-PRISM.

### 2.11 Apêndices (p. 44–55)

- A, ruído vermelho e não linearidade (p. 44–45): até 40 ppm de incerteza extra no canal vermelho-óptico da V1 e até 80 ppm na V2 (modulação forte de Hα); incertezas formais de ∼40 ppm (V1) e ∼60 ppm (V2) além de 2–2,5 µm; viés de não linearidade ≤30 ppm diante de incertezas de 60–120 ppm; 1% de não linearidade dá ≤10 ppm (Regan & Bergeron 2023).
- B, tabelas adicionais (p. 45–49): Tabela 6 (Eureka!, luz branca): profundidade de h 0,373 ± 0,004% (V2) e 0,353 ± 0,001% (V1); b 0,755 ± 0,003%; Rp de h 5063 ± 25(42) km (V2) e 4930 ± 8(41) km (V1); b 7213 ± 19(60) km. Tabelas 7 e 8: profundidades FIREFLy por canal (V1, h entre 3260 e 3676 ppm; V2, h entre 3174 e 3689 ppm e b entre 6919 e 7663 ppm).
- C, escurecimento de borda e correlações (p. 46–49): fixar o coeficiente no PHOENIX introduz desvios espúrios de ∼100 ppm; efeito da QPP < 50 ppm; correlações médias δb/δh −0,53, δb/q1 −0,67, A_QPP/q1 −0,2; alternar entre ajustar e fixar q1 e A_QPP muda as profundidades em < 1σ.
- D, variabilidade da cromosfera (p. 49–53): KOSMOS no APO de 10 a 14 de dezembro (2023); fenda de 4,5′×7,1″; estrela de referência UCAC4 425-132254 (a 1,85′); grismas de 380–660 e 560–940 nm; R ∼ 2000; padrão de fluxo Feige 110 (V = 11,5); larguras equivalentes de Hα de −4 a −15 Å (média ∼−10); variação de 500% em Hα e Hβ nas 5 noites; anãs M8 típicas variam 50–300%; queda por um fator de 3 na segunda noite.
- E, calibração absoluta do fluxo (p. 54–55): precisão absoluta de 2% (Zeidler et al. 2025).

### 2.12 Dados de apoio (fora do artigo)

- NASA Exoplanet Archive (parâmetros de Agol et al. 2021): TRAPPIST-1 h, período 18,772866 dias, semieixo 0,06189 UA, raio 0,755 R⊕, massa 0,326 M⊕, ano de descoberta 2017 (o ano não está no artigo); b, 1,510826 dias, 1,116 R⊕, 1,374 M⊕, descoberto em 2016.
- Distância: 12,46 pc (p. 26) ≈ 40,6 anos-luz (conversão da coordenação; usar "a pouco mais de 40 anos-luz").
- Temperatura de 172 K ≈ −101 °C; 170 K ≈ −103 °C (conversão).
- Raio de h, 0,755 R⊕ ≈ 4.810 km (conversão com raio terrestre de 6.371 km).

---

## 3. Citações possíveis (original em inglês, com página)

Atribuir ao artigo (Peacock, Rustamkulov e colegas); não há entrevista nem comunicado à imprensa.

1. "We present ultra-precise JWST/NIRSpec-PRISM transit spectroscopy of the terrestrial exoplanets TRAPPIST-1 b and h, together with a comprehensive characterization of their variable ultracool dwarf host star." (p. 1)
2. "Two transits of TRAPPIST-1 h, separated by 150 days, yield markedly different transmission spectra." (p. 1)
3. "For TRAPPIST-1 h, both forward models and atmospheric retrievals favor a flat spectrum as the best-fitting scenario." (p. 1)
4. "neither approach can conclusively exclude a N2/CH4-rich Titan-like atmosphere." (p. 1)
5. "The flare is typical for TRAPPIST-1, with a temperature of ∼6100 K and a bolometric energy of ∼10^32 erg." (p. 1)
6. "This paints a pessimistic picture for the retention of a primordial atmosphere and places strong constraints on the survival of any secondary atmosphere" (p. 2)
7. "The TLS effect can mimic, obscure, or confuse atmospheric signals, depending on the prevalence and location of hot and cold regions at the time of transit." (p. 2)
8. "The lack of convincing atmosphere detections with JWST may indicate that the shoreline should be more conservative for X-ray-active M-dwarf host stars." (p. 3)
9. "TRAPPIST-1 h has the lowest equilibrium temperature of all confirmed transiting terrestrial planets" (p. 3)
10. "Water and carbon dioxide gas readily freeze out at its low equilibrium temperature, perhaps indicating a priori that a Titan- or Earth-like nitrogen-dominated atmosphere would be the most likely to survive" (p. 4)
11. "Therefore, the data do not statistically distinguish between a flat spectrum and a Titan-like atmosphere." (p. 18)
12. "while TRAPPIST-1 h could theoretically possess an atmosphere thicker than 1 bar, we would not see it as such in transit." (p. 21)
13. "This stringent constraint on TRAPPIST-1 h's atmospheric surface pressure, during a fortuitous epoch with little stellar contamination, confirms that the atmospheric solution seen for Visit 1 is merely a mirage." (p. 24)
14. "These results highlight both an important failure mode in joint stellar + atmosphere retrievals for rocky planets transiting ultra-cool M dwarf stars and the importance of accounting for the effect of refraction in atmospheric retrievals for rocky planets with larger values of a/Rs." (p. 24)
15. "No model is able to reproduce the observation between 1.6 – 1.7 µm." (p. 33)
16. "The compact configuration of the planetary system and the high activity of the host star resulted in the second transit coincidentally capturing a flare with plausible hours-long decaying QPP and a simultaneous transit of the inner- and outer-most planets." (p. 36)
17. "Neither method can rule out a hazy Titan-like atmosphere – a minimum of approximately 9 more uncontaminated transits are needed to reject a featureless spectrum at 5σ significance" (p. 38)
18. "Ultimately, stellar contamination remains a significant challenge in the interpretation and signal-stacking of red dwarf transit spectra." (p. 38)
19. "The extraordinary precision of JWST has highlighted the limitations of current 1D stellar models, particularly in addressing stellar heterogeneity." (p. 38)

---

## 4. Ressalvas e limitações declaradas pela fonte

- O espectro plano não distingue entre ausência de ar, atmosfera muito nublada ou nebulosa e atmosfera tipo Titã; a reta representa "a very cloudy or hazy planet or a planet without an atmosphere at all" (p. 18).
- A atmosfera tipo Titã com névoa continua viável; seriam necessários pelo menos ∼9 trânsitos adicionais sem contaminação para rejeitar um espectro sem feições a 5σ, sob premissas (ruído caindo como √N; atmosfera análoga à de Titã); o TLS pode complicar o empilhamento, e a estimativa é um limite inferior (p. 38).
- A refração impede ver camadas abaixo de ∼0,1–1 bar; uma atmosfera mais espessa que 1 bar não apareceria como tal no trânsito (p. 21); o teto de 1 bar nas recuperações é só uma aproximação de um tratamento completo de traçado de raios (p. 21).
- Atmosferas espessas com nuvens altas não são excluídas (p. 25, citando Turbet et al. 2023).
- O limite para CO2 é o único compatível com o limite de refração, mas CO2 deveria condensar em h (p. 18, p. 25).
- Atribuir as variações da V1 ao TLS supõe que h não tem ar e que não houve erupção nem cruzamento de mancha visível (p. 15). A V1 foi dominada por contaminação estelar; os resíduos do modelo de contaminação (χ²ν 1,92) vêm provavelmente de modelos estelares imprecisos; o modelo não explica o aglomerado de 4,2–4,4 µm (p. 23).
- A descontaminação com b exige três premissas, entre elas que b não tenha atmosfera, e "all three of the aforementioned assumptions are also difficult to verify" (p. 14): as cordas de b e h diferem em parâmetro de impacto (∼0,25) e latitude (15°); a atividade da estrela pode se concentrar em faixas de latitude, como no Sol; há mudanças de 0,1% dependentes do comprimento de onda nas 3 horas da V2 (talvez instrumentais) e de 1% entre visitas (provavelmente estelares); a oscilação pós-erupção se sobrepõe aos dois trânsitos; observações anteriores reforçam que b não tem ar, mas nenhuma exclui atmosferas muito além da sensibilidade da V2. b tem "limited information content" e foi "only marginally useful" (p. 13–14).
- A diferença de 2,5σ no parâmetro de impacto de h entre visitas é "likely a spurious outcome" de ruído vermelho propagado por covariâncias (p. 8).
- A saturação parcial em 1,1–1,8 µm pode subestimar incertezas (legenda da Figura 4, p. 12); a sinalização manual de saturação reduz vieses "though a rigorous test of this assertion was beyond the scope of this analysis" (p. 4–5).
- O excesso perto de 1,3 µm na erupção pode ser instrumental (p. 26); Ca IRT e Pδ são detecções tentativas (p. 27–28); a identificação das 43 linhas é plausível, mas não confirmada com certeza (p. 27).
- A QPP de 2,15 h é "plausible"/"potential"; pode ser erupção complexa ou arcada (p. 28).
- Modelos estelares 1D não magnetizados não reproduzem 1,6–1,7 µm; causas não identificadas (p. 35–38). As frações de manchas e fáculas do melhor modelo multicomponente têm barras de erro enormes (p. 34).
- Incertezas de T e τ podem estar algo subestimadas (premissa de posteriores gaussianas) (p. 8).

### Inconsistências internas e pontos de atenção (registrados, não resolvidos)

(a) Resumo (p. 1): "We rule out clear-sky low–mean-molecular-weight atmospheres up to ∼1000× solar metallicity". Tabela 2 (p. 20): o modelo "1000× Solar" aparece como "Allowed" nos espectros original (χ²ν 0,87–0,95; σ 0,43–0,49) e descontaminado (χ²ν 0,95–1,10). Ou a frase do resumo quer dizer "abaixo de ∼1000×" (com 1000× no limite permitido), ou há contradição. Não dizer que 1000× solar foi descartado.

(b) Titã limpo: o texto da seção 4.1 dá χ²ν de 0,95–1,03 "for the original uncontaminated spectrum" (p. 18); a Tabela 2 dá 0,74/0,93/0,91 (original) e 0,86/1,12/1,04 (descontaminado). A faixa do texto não bate com nenhuma das duas linhas. A conclusão qualitativa (compatível) é a mesma.

(c) Região espectral problemática: o resumo fala em "1.5–2 µm" (p. 1); a conclusão (p. 38), a legenda da Figura 18 (p. 33) e a Figura 20 falam em 1,6–1,7 µm; a seção 5.2.1 fala de bandas de água em 1,3–2,1 µm (p. 34).

(d) Temperatura de equilíbrio de h: 172 K na introdução (p. 3) e 170 K nos modelos e na Figura 12 (p. 18, p. 25). Temperatura da erupção: ∼6100 K no resumo e na seção 5.1 (6100 ± 400 K), "around 6000 K" na conclusão (p. 36). Diferenças de arredondamento; usar 6.100 ± 400 K e "cerca de 170 K".

(e) "The Visit 2 deviations range from ϵ2.05 µm = −6.4% ± 2 to ϵ0.7 µm = 10% ± 2 (Fig. 8)" (p. 15): a seção é sobre a contaminação da V1, a Figura 8 traz "Visit 1, planet h", e a V2 é descrita como plana. Quase certamente é a V1 (erro de digitação).

(f) Atmosfera-miragem da V1 sem refração: o texto diz "∼10 bar" de N2 com "∼10 ppb" de CH4 (p. 23); os rótulos da Figura 10 dão log Psurf = 1,41 (≈26 bar) e log CH4 = −7,69 (≈20 ppb). Ordem de grandeza compatível, números diferentes. Usar "dezenas de bar"/"traços de metano" ou citar o texto com cautela.

(g) "finding the CH4 constraint weakens to log Psurf < 5 mbar" (p. 24): mistura logaritmo com unidade; provavelmente quer dizer Psurf < 5 mbar.

(h) Fator de preenchimento da erupção: "Xeff = 0.004%" no texto (p. 26) e "Filling Factor = 4e-05" na Figura 13: são o mesmo número (4 × 10^-5 = 0,004%), não há conflito.

(i) Limite de CO2 (log Psurf < −0,59, ≈0,26 bar) só aparece nas Figuras 11 e 12; o texto lista os outros cinco gases.

(j) Manchas da V1 "≈ 80 K colder than the photosphere" (p. 21–23); as medianas da Figura 10 (Tphot ≈ 2689–2705 K; Tspot ≈ 2635–2652 K) dão diferença de ∼50–60 K. Além disso, as Tphot medianas da V1 (≈2690–2705 K) ficam bem acima do prior de 2566 ± 50 K. Não confirmado qual valor o texto usa.

(k) Profundidade de h em luz branca: Tabela 1 (FIREFLy) dá V1 0,3408% > V2 0,3184%; mas os espectros FIREFLy por canal (Tabelas 7 e 8; Figuras 5 e 6) e a luz branca do Eureka! (Tabela 6: V1 0,353%, V2 0,373%) põem a V2 acima da V1 (V2 em torno de 3.500–3.600 ppm). O texto diz "3-σ discrepant" (p. 8), mas a diferença da Tabela 1 é de ∼6σ e a do Eureka!, de ∼5σ. Recomendação: não citar profundidades de luz branca nem o raio de h derivado delas (4680 e 4841 km, Tabela 1; 5063 e 4930 km, Tabela 6); usar o raio de Agol et al. (2021), 0,755 R⊕.

(l) Planeta b: a seção 3 diz que a reta é preferida (χ²ν 1,07) e que "the spectrum is not appreciably modulated by planetary or stellar signals" (p. 13); a seção 4.1 diz que "all models for planet b are ruled out, although not with strong significance, suggesting that stellar contamination dominates the measured spectrum" (p. 18). Tensão de interpretação.

(m) Frações de manchas e fáculas: a conclusão diz "∼25% spots and ∼50% faculae" (p. 38), mas o melhor modelo da nova grade tem manchas em 26 (+23/−26)% e 25 (+24/−25)% — compatíveis com zero — e fáculas em 49 (+0/−37)% (p. 34). A NewEra dá 0% de manchas. Tratar como indicação fraca.

(n) Linha de base da erupção "between 22 – 85 min after the start of the observation" (p. 26), mas a erupção aparece em ∼65–68 minutos nas Figuras 1, 3 e 14. Pode ser outro zero de tempo; não confirmado.

(o) Energia bolométrica de ∼10^32 erg: aparece só no resumo e na conclusão; o texto não mostra o cálculo. A maior energia por banda na Tabela 5 é a do TESS, log E = 31,83 (≈6,8 × 10^31 erg), com amplitude 1,535 ± 1,4236 (incerteza quase do tamanho do valor).

(p) Agradecimentos citam "L.C.M.", que não está entre os 14 autores (pessoa apoiada pela mesma verba que J.L.Y.).

(q) A fenda é grafada "SUB1600A1" (p. 4); no JWST o nome usual é S1600A1. Irrelevante para a matéria.

---

## 5. Mapa de contexto

### 5.1 Antecedentes citados pela fonte (autor e ano)

- Descoberta e parâmetros do sistema: Gillon et al. 2016, 2017; Luger et al. 2017; Agol et al. 2021 (massas, raios, densidade estelar, escurecimento de borda no Spitzer); Van Grootel et al. 2018 (estrela de 2550 K); Burgasser & Mamajek 2017 (idade de 7,6 ± 2,2 bilhões de anos).
- Atividade da estrela: Vida et al. 2017 (42 erupções no K2); Paudel et al. 2018, 2019; Glazier et al. 2020 (frequência de erupções e superflares); Maas et al. 2022 e Howard et al. 2023 (temperaturas de 2900–8000 K); Morris et al. 2018; Peacock et al. 2019 (radiação de alta energia); Vasilyev et al. 2025 (fluxo infravermelho elevado após erupções, NIRISS).
- Evolução e sobrevivência de atmosferas: Luger & Barnes 2015 (zona habitável migrando); Pass et al. 2025; Bourrier et al. 2017; Wheatley et al. 2017; Dong et al. 2018; Turbet et al. 2018, 2020; Van Looveren et al. 2024; Zahnle & Catling 2017 (linha costeira cósmica).
- Efeito da fonte de luz do trânsito: Pont et al. 2013; Oshagh et al. 2014; McCullough et al. 2014; Llama & Shkolnik 2015; Rackham et al. 2018, 2023.
- Webb no sistema: Lim et al. 2023 e Radica et al. 2024 (b, c); Greene et al. 2023 e Zieba et al. 2023 (emissão térmica de b e c); Ducrot et al. 2024; Gillon et al. 2025 (curva de fase); Radica et al. 2025 (c); Lim et al. 2026 (f); Piaulet-Ghorayeb et al. 2025 (d); Espinoza et al. 2025 e Glidden et al. 2025 (e); Allen et al. 2026 (e/b); Rathcke et al. 2025 (b corrige c).
- Hubble em h: Gressier et al. 2021; Garcia et al. 2022.
- Programa GO 1981 (resultados para LHS 475 b, GJ 486 b, GJ 1132 b e GJ 341 b): Lustig-Yaeger et al. 2023; Moran et al. 2023a; May et al. 2023; Kirk et al. 2024; Bennett et al. 2025 (o artigo não diz qual trabalho corresponde a qual planeta).
- Titã: Robinson et al. 2014 (espectro empírico de Titã); Mandt et al. 2022 (h como exo-Titã).
- Refração: Misra et al. 2014; Bétrémieux & Kaltenegger 2015; Robinson et al. 2017.
- Modelos estelares: Allard et al. 2012 (BT-Settl); Husser et al. 2013; Witzke et al. 2022; Norris et al. 2023; Gharib-Nezhad et al. 2021; Glidden et al. 2026; Kostogryz et al. 2024.

### 5.2 Implicações e próximos passos apontados pela fonte

- Pelo menos ∼9 trânsitos adicionais sem contaminação para testar a atmosfera tipo Titã a 5σ (p. 38).
- Trânsitos simultâneos de dois planetas como ferramenta de correção da contaminação (programas e/b, GO 6456) (p. 3, p. 14).
- Incluir refração nas recuperações de planetas rochosos com órbitas largas (a/R⋆ grande); cuidado com recuperações conjuntas estrela + atmosfera (p. 24).
- Melhorar modelos estelares de anãs ultrafrias (3D, magnéticos, opacidades) (p. 35–38).
- Explorar a ligação entre cromosfera, manchas fotosféricas, granulação e assimetrias longitudinais (p. 38).
- A falta de detecções convincentes pode indicar que a linha costeira cósmica deve ser mais conservadora para anãs M ativas em raios X (p. 3).
- Durações de trânsito medidas com precisão de segundos podem servir a estudos dinâmicos futuros (p. 8).

### 5.3 Contexto externo (CONTEXTO, conhecimento consolidado)

- TRAPPIST-1 fica na constelação de Aquário; três planetas anunciados em 2016 com o telescópio TRAPPIST, no Chile; sete em 2017, com o Spitzer e telescópios em solo. O Exoplanet Archive lista 2017 como ano de descoberta de h.
- O Webb foi lançado em 25 de dezembro de 2021 (cinco anos de lançamento em 25 de dezembro de 2026). O NIRSpec é um instrumento fornecido pela ESA. O modo PRISM cobre de 0,6 a 5,3 µm em baixa resolução.
- Titã: atmosfera de ∼1,5 bar na superfície, dominada por nitrogênio (∼95%) com alguns por cento de metano, envolta numa névoa laranja de compostos orgânicos que esconde a superfície; a sonda Huygens pousou lá em janeiro de 2005.
- Pressão de referência: Terra, 1 bar ao nível do mar; Marte, cerca de 6 milibares em média (não está no artigo; confirmar antes de usar).
- Sol: temperatura efetiva de ∼5.772 K; a erupção, a ∼6.100 K, foi mais quente que a superfície do Sol (comparação da redação, não do artigo).
- Raio de TRAPPIST-1 (0,12 R☉) é um pouco maior que o de Júpiter (∼0,10 R☉).
- Velocidade de escape: Terra 11,2 km/s, Marte 5,0 km/s; h, 7,3 km/s (p. 4).
- Outras matérias do Space Today com o mesmo pano de fundo (informação da coordenação): edição de 14 de dezembro de 2026 (variabilidade de TRAPPIST-1 vista pelo Hubble; Amaro et al.); edição de 11 de dezembro de 2026 (falsos sinais de vida; Sneed et al., com uma "Sarah R. Peacock" entre os autores; não confirmado se é a mesma pessoa); na mesma edição de 22 de dezembro, atividade estelar e exo-Terras, o levantamento simulado do Habitable Worlds Observatory e o observatório híbrido do NIAC; na edição de 23 de dezembro, o programa COMPASS do Webb com HD 15337 b (outro programa, outro instrumento).

---

## 6. Lacunas para o leitor leigo (conceitos a explicar)

- Trânsito (FONTE + CONTEXTO): quando um planeta passa na frente da estrela, do nosso ponto de vista, bloqueia uma pequena fração da luz. Em TRAPPIST-1, por ser uma estrela minúscula, essa queda é de cerca de 1% para os planetas maiores (p. 1); para h, de alguns décimos de por cento.
- Espectroscopia de transmissão (CONTEXTO): durante o trânsito, parte da luz da estrela atravessa a borda da atmosfera do planeta, se houver uma. Cada gás absorve cores específicas, e o planeta parece um pouco maior nessas cores. Medir a profundidade do trânsito cor por cor revela, em princípio, a composição do ar.
- Espectro plano (FONTE): se a profundidade é a mesma em todas as cores, não há assinatura de gás. Isso acontece se não há atmosfera, se a atmosfera é fina demais, ou se nuvens e névoas altas escondem as camadas de baixo.
- Partes por milhão, ppm (CONTEXTO): unidade de fração; 3.500 ppm = 0,35%. Sinais de atmosferas rochosas parecidas com a da Terra seriam de ∼50 ppm (FONTE, p. 1).
- Micrômetro (CONTEXTO): milésimo de milímetro; a luz visível vai de ∼0,4 a 0,7 µm; o PRISM mede de 0,6 a 5,3 µm, quase todo no infravermelho.
- Anã ultrafria (FONTE + CONTEXTO): estrela muito pequena e fria, no limite inferior de massa para estrelas. TRAPPIST-1 tem 0,12 raio solar e cerca de 2.550 K (p. 1–2), menos da metade da temperatura do Sol. É fria o bastante para ter vapor de água na própria atmosfera (p. 2).
- Efeito da fonte de luz do trânsito, TLS (FONTE): a estrela tem regiões frias (manchas) e quentes (fáculas). Se a faixa de disco que o planeta cobre não é igual à média da estrela, a profundidade do trânsito muda de forma diferente em cada cor, imitando ou escondendo assinaturas de gases (p. 2).
- Manchas e fáculas (FONTE + CONTEXTO): manchas são regiões mais frias e escuras, como as manchas solares; fáculas são regiões mais quentes e brilhantes; ambas nascem do magnetismo da estrela e giram com ela (rotação de 3,3 dias, p. 2).
- Escurecimento de borda (FONTE + CONTEXTO): o disco de uma estrela é mais brilhante no centro e mais escuro na borda, porque na borda vemos camadas mais altas e frias. Isso molda o fundo arredondado das curvas de trânsito e muda com a cor (p. 11–12).
- Erupção estelar (FONTE): liberação súbita de energia magnética que aquece parte da atmosfera da estrela e faz o brilho saltar em minutos; a de dezembro de 2023 teve ∼6.100 K e ∼10^32 erg (= ∼10^25 joules) (p. 1, p. 26).
- Corpo negro e fator de preenchimento (FONTE + CONTEXTO): um corpo negro é um objeto ideal cujo brilho em cada cor depende só da temperatura; ajustar essa curva ao excesso de luz da erupção dá a temperatura. O fator de preenchimento é a fração do disco que precisaria estar a essa temperatura para produzir a luz vista: 0,004% (p. 26).
- Pulsação quase periódica, QPP (FONTE): oscilação do brilho depois de uma erupção; aqui, amplitude de 400 ppm e período de 2,15 horas, mais longa que o comum em anãs M (p. 28).
- Cromosfera e linhas de emissão (FONTE + CONTEXTO): camada acima da superfície visível, onde o gás aquecido emite em cores específicas, como a linha H-alfa do hidrogênio (656 nm). A intensidade dessas linhas mede a atividade magnética; o KOSMOS viu variação de 500% em cinco noites (p. 38).
- Largura equivalente (CONTEXTO): medida da força de uma linha espectral em unidades de comprimento de onda (ångströms); valores negativos, por convenção usada no artigo, indicam emissão.
- Massa molecular média (CONTEXTO): massa média das moléculas do ar. Atmosferas leves, ricas em hidrogênio, são "inchadas" e dão sinais grandes; atmosferas pesadas, de nitrogênio ou dióxido de carbono, são compactas e dão sinais pequenos.
- "1000× solar" (CONTEXTO): atmosfera rica em hidrogênio com mil vezes mais elementos pesados que o Sol, em proporção; ainda assim de massa molecular mais baixa que uma atmosfera de nitrogênio.
- Modelos diretos e recuperações (FONTE + CONTEXTO): modelos diretos são atmosferas montadas à mão e comparadas com os dados; recuperações (retrievals) exploram estatisticamente milhares de combinações de parâmetros e devolvem os valores aceitáveis (p. 17–21).
- Qui-quadrado reduzido e fator de Bayes (CONTEXTO): o χ²ν mede a distância entre modelo e dados; perto de 1 é um bom ajuste. O fator de Bayes compara dois modelos considerando a complexidade; 1212 indica preferência muito forte (p. 21).
- Desvio-padrão e "5σ" (CONTEXTO): medida de confiança estatística; 5σ é o padrão usual para uma detecção ou rejeição robusta.
- Limite de refração (FONTE): a atmosfera curva a luz como uma lente; em planetas distantes da estrela, os raios que passariam pelas camadas mais densas são desviados e não chegam ao telescópio. Em h, só dá para enxergar acima de ∼0,1–1 bar (p. 21).
- Absorção induzida por colisão N2–N2 (FONTE + CONTEXTO): o nitrogênio quase não absorve luz sozinho, mas pares de moléculas em colisão absorvem no infravermelho quando o gás é muito denso; na V1, essa feição foi "encontrada" por engano (p. 23).
- Bar e milibar (CONTEXTO): unidade de pressão; 1 bar ≈ pressão ao nível do mar na Terra; 8 mbar ≈ 0,8% disso.
- Temperatura de equilíbrio (CONTEXTO): temperatura que o planeta teria só pelo equilíbrio entre a luz recebida e o calor irradiado, sem efeito estufa; 172 K ≈ −101 °C (p. 3).
- Linha costeira cósmica (FONTE): fronteira empírica, no Sistema Solar, entre corpos com e sem atmosfera, em função da insolação e da velocidade de escape (p. 3).
- Rotação travada por maré (FONTE + CONTEXTO): o planeta mostra sempre a mesma face à estrela, com um lado de dia permanente e outro de noite permanente (p. 2).
- Zona habitável (FONTE + CONTEXTO): faixa de distâncias em que um planeta rochoso com atmosfera poderia ter água líquida; em torno de anãs M, ela migra para dentro enquanto a estrela jovem esfria (p. 2). Se h está hoje dentro ou fora da zona habitável: não está no artigo (não confirmado).
- Saturação do detector e ruído vermelho (FONTE): quando a luz é forte demais, os pixels se enchem e deixam de responder em linha reta; ruído vermelho é ruído que varia lentamente, correlacionado no tempo, e não some com a simples média (p. 4, p. 8, apêndice A).
- Modelos PHOENIX 1D (FONTE + CONTEXTO): simulações de atmosferas estelares em camadas planas, sem manchas nem campo magnético; o artigo calculou ∼2.000 novos e nenhum reproduz 1,6–1,7 µm (p. 34, p. 38).

---

## 7. Analogias e cenas de abertura

### Analogias (fiéis à física)

1. Contaminação estelar: medir a sombra de uma moeda projetada numa cúpula de abajur cheia de manchas. Se o trecho que a moeda cobre for mais claro ou mais escuro que o resto, a sombra parece maior ou menor, e de modo diferente em cada cor de lâmpada. Na primeira visita, a cúpula estava manchada; na segunda, quase limpa.
2. Descontaminação com o planeta b: pesar um pote vazio para descontar a tara. Supondo que b não tem ar, qualquer variação de cor no trânsito dele seria culpa da estrela, e essa "tara" pode ser descontada do trânsito de h. Funciona só se o pote estiver mesmo vazio (premissa) e se os dois potes forem pesados na mesma balança, no mesmo momento.
3. Limite de refração: olhar o fundo de uma piscina de lado; a partir de certo ângulo, a luz do fundo se curva e não chega aos olhos. Em h, a atmosfera funciona como uma lente que desvia os raios das camadas mais densas para fora da linha de visada; abaixo de ∼1 bar, o telescópio fica cego.
4. A atmosfera-miragem: como ver água no asfalto quente. Os dados da primeira visita "mostravam" uma atmosfera espessa de nitrogênio, mas o sinal vinha de um modelo de estrela imperfeito e desaparecia quando a física da refração entrava na conta.
5. Erupção durante o trânsito: um flash de câmera disparado no meio de uma longa exposição fotográfica; os pesquisadores tiveram de modelar o flash e o rastro que ele deixou para recuperar a imagem que queriam.

### Cenas de abertura

1. 11 de dezembro de 2023: o Webb encara, havia pouco mais de uma hora, uma estrela vermelha e fraca a pouco mais de 40 anos-luz quando o brilho dela salta de repente, numa erupção mais quente que a superfície do Sol. Pouco depois, dois planetas, o mais interno e o mais externo do sistema, cruzam o disco ao mesmo tempo (Figuras 1 e 24).
2. Julho de 2023: o primeiro espectro de TRAPPIST-1 h chega cheio de degraus e ondulações, o tipo de coisa que, à primeira vista, parece uma atmosfera. Cinco meses depois, a segunda visita mostra uma linha quase reta. O que parecia ar era a própria estrela.
3. Titã como molde: em 2005, a sonda Huygens desceu por uma névoa laranja até uma superfície gelada a cerca de −180 °C (CONTEXTO). Duas décadas depois, a mesma névoa é a hipótese que o Webb não consegue descartar num mundo a mais de 40 anos-luz, o planeta rochoso de trânsito mais frio já confirmado.

---

## 8. Inventário visual

As 30 figuras do artigo, na ordem do PDF, todas extraídas da versão do arXiv (CC BY 4.0) em imagens/fig01.png a imagens/fig30.png. As Figuras 22 a 30 ficam nos apêndices. A Figura 2 tem três painéis com sublegendas (a), (b) e (c), reunidas abaixo. A Figura 24 é uma visualização calculada em cores reais, não uma fotografia.

- Figure 1 (p. 5; imagens/fig01.png): "Figure 1. FIREFLy white light curves (top) and residuals (bottom) from two visits of TRAPPIST-1. Both visits yield a transit of the outermost planet, TRAPPIST-1 h. Visit 2 (right) also captured a stellar flare preceding the simultaneous transit of planet h with the innermost planet, b. The Visit 2 light curve shows no evidence of a planet-planet transit event, owing to the planets’ measurably different impact parameters."
- Figure 2 (p. 9; imagens/fig02.png): "Figure 2. Summary of white light curve diagnostics. (a) Separate components of the FIREFLy white light curve for Visit 2. Left panel: the excess flux produced by the stellar flare and potential quasi-periodic pulsation can be fit with a combination of a simple piece-wise impulse-decay model (solid blue) and a damped harmonic oscillator (dashed purple). Right panel: baseline normalized transits for planets h (solid blue) and b (dashed purple). (b) RMS scatter versus bin width for the FIREFLy reductions of both visits, overplotted with a 1/√N power law, and simple best-fit logistic red noise models. The spectra bin down to the white noise level at the timescale of the transit durations (≥30 min.), but exhibit a “knee” of excess noise from 1 to 20 minute timescales, perhaps due to instrumental systematics or stellar granulation noise. (c) The white light curve residual noise levels at 4, 10, and 60s timescales across both PRISM observations in the same 14-minute temporal bins. The residual scatter levels change insignificantly across each observation, and their magnitude does not increase in-transit, despite a slight increase in the 60s noise in the aftermath of the flare. This indicates the planets did not occult large, high-contrast inhomogeneities, and that the flare is well-fit by a single flare model."
- Figure 3 (p. 11; imagens/fig03.png): "Figure 3. Spectroscopic light curves for the fiducial R = 17 low-resolution FIREFLy fit for Visits 1 and 2. The strong chromaticity of the stellar limb darkening and the flare amplitude are visibly evident."
- Figure 4 (p. 12; imagens/fig04.png): "Figure 4. The JWST Visit 1 and Visit 2 q1 stellar limb darkening spectra of TRAPPIST-1 compared to their white light curve values (shaded magenta/purple regions), a PHOENIX model (gray line), and the Agol et al. (2021) Spitzer Channel 1 and 2 values (shaded orange and yellow regions). The heights of the shaded regions correspond to the 1-σ uncertainty intervals of the respective measurements, while the weight of the shading is proportional to the wavelength-dependent flux of the star. Our value of q2 is fixed to the white-light curve value of 0.3, since it shows no fluctuation with wavelength. The two JWST visits show similar limb spectra, with a few statistically significant outliers. The 1.1-1.7 µm region is affected by saturation effects, and therefore may have underestimated uncertainties."
- Figure 5 (p. 14; imagens/fig05.png): "Figure 5. Transmission spectra of TRAPPIST-1 h produced using the FIREFLy (orange) and Eureka! (purple) data reduction pipelines for Visit 1 (top panel) and Visit 2 (middle panel), with residuals shown in the bottom panel. The spectra from the two pipelines are in excellent agreement across both visits; the small discrepancy around 1 µm in Visit 1 is likely due to differences in the treatment of stellar limb darkening."
- Figure 6 (p. 15; imagens/fig06.png): "Figure 6. Transmission spectra of TRAPPIST-1 h from each NIRSpec PRISM transit compared to the white-light transit depths derived from joint Spitzer and K2 analyses, with Spitzer providing the primary constraint (Agol et al. 2021; Luger et al. 2017). The two spectra differ significantly, with the structure in Visit 1 indicating contamination by cool spots in the stellar photosphere. The flatness of the Visit 2 spectrum suggests weaker or destructively interfering contamination in that epoch. The region affected by saturation is indicated with a faint vertical gray bar."
- Figure 7 (p. 16; imagens/fig07.png): "Figure 7. The Visit 2 transmission spectra of TRAPPIST-1 b (top) and h (bottom) compared to statistically allowed (h) and disfavored (b) forward models. The contamination-corrected spectrum of planet h, using the spectrum of b, is shown as triangles in the bottom panel and is used to compute the χ²ν values given. Neither the original nor the corrected spectra show significant evidence for atmospheric features. While the Titan-like models remain statistically permissible, a flat line is the most favored fit to the data. The region affected by saturation is indicated with a faint vertical gray bar."
- Figure 8 (p. 17; imagens/fig08.png): "Figure 8. Top: The Visit 1 and 2 pre-transit (and pre-flare for Visit 2) stellar spectra (faint red and blue lines) overlaid with the Visit 1 stellar contamination spectrum, which is represented as dots of varying size/color proportional to signal magnitude/direction. The Visit 1 stellar activity modulates planet h’s transit depths to larger values via the TLS effect at visible wavelengths and near the peaks of the stellar spectrum, while significant transit depth decreases are present on the red sides of the water absorption bands. Bottom: The same Visit 1 contamination spectrum plotted with the smoothed ratio of the calibrated stellar out-of-transit spectrum ((F2/F1 - 1)×100%; light blue), which shows a similar blue upward trend and a striking anti-correlation with the measured sharp peaks and troughs between 1 and 2.5 µm."
- Figure 9 (p. 19; imagens/fig09.png): "Figure 9. The Visit 2 transmission spectrum of planet h at three spectral resolutions: λ/∆λ = 17 (top), 23 (middle), and 51 (bottom), shown alongside six atmosphere forward models. Contamination-corrected transit depths are shown as faint triangles in the background. The goodness-of-fit of each model is shown as χ²ν in the legend, with the contamination-corrected spectra generally showing poorer fits. All three resolutions similarly favor the flat line/no air scenario. The region affected by saturation is indicated with a faint vertical gray bar."
- Figure 10 (p. 22; imagens/fig10.png): "Figure 10. Retrieval results for TRAPPIST-1 h. Full width panels: retrieval model transmission spectra for Visit 1 (top) and Visit 2 (bottom) for three retrieval models: (i) stellar contamination alone (orange); stellar contamination and an atmosphere neglecting refraction (purple); and (iii) the same, but including refraction (green). For each model, the median retrieved spectra (solid lines) and 1σ and 2σ credible intervals (dark and light contours) are overlaid. Square panels: corresponding posterior distributions for the atmosphere and stellar parameters. The Visit 1 atmosphere model without refraction erroneously identifies an N2-rich thick atmosphere solution (left, purple histograms; likely due to inaccurate stellar models being compensated by N2-N2 collision-induced absorption), but this is ruled out when refraction is included for Visit 1 (left, green histograms) and by Visit 2’s independent constraints (right histograms)."
- Figure 11 (p. 24; imagens/fig11.png): "Figure 11. TRAPPIST-1 h atmosphere constraints from the decontaminated Visit 2 transmission spectrum. A subset of the corner plots for 6 single-gas retrievals are overplotted: 100% CH4 (orange), NH3 (pink), H2O (blue), SO2 (green), CO (grey), and CO2 (brown). While no atmospheric features are detected, 95% upper limits (arrows and associated text labels) can be placed on the allowable surface pressure for each composition."
- Figure 12 (p. 25; imagens/fig12.png): "Figure 12. Surface pressure limits vs the maximum accessible pressures due to refraction. Left: comparison between the retrieved 95% upper limits for various single-gas atmospheres (downward arrows) and the temperature-dependent maximum pressure that can be probed for a clear atmosphere with the corresponding composition (curves, after Equation 15 in Robinson et al. 2017). The temperature-dependent refractive limits are shown for wavelength-averaged refractivities from 0.6–5.3 µm, and TRAPPIST-1h’s equilibrium temperature (≈170 K) is annotated. Right: the same, but evaluated at TRAPPIST-1h’s equilibrium temperature and showing the (weak) wavelength-dependence of the maximum pressure due to refraction. The x-axis locations of the upper limit arrows are arbitrary. With the exception of CO2, the retrieval upper limits are more stringent than the surfaces induced by refraction, and hence thick clear atmospheres can be largely ruled out."
- Figure 13 (p. 27; imagens/fig13.png): "Figure 13. A blackbody curve fit to the continuum flare-only flux density (blue points) implies a temperature of the flare of 6100 ± 400 K (pink line, 1σ range filled in transparent pink). The masked emission line points and the flux increase near 1.3 µm are shown in grey and orange, respectively. Masking the orange points near 1.3 µm yielded the same temperature and filling factor as including them in the fit."
- Figure 14 (p. 28; imagens/fig14.png): "Figure 14. The transit-removed, linearly detrended, and 1-minute binned Visit 2 native resolution PRISM spectrophotometry, with the color axis representing the excess flux in units of standard deviations above the pre-flare quiescent noise level at each wavelength pixel. The colorbar is capped at 8σ to accentuate the fainter residual structure. The flare shows a highly structured decay profile, with several lines remaining activated and above the pre-flare noise level for the full duration of the observation at high significance. The stellar flux remains elevated redward of 1 µm. The ingress/egress times of both transits are shown as light grey vertical lines. No other flares are apparent."
- Figure 15 (p. 29; imagens/fig15.png): "Figure 15. The 1-minute binned distilled flare spectrophotometry, obtained by subtracting the quiescent stellar spectrum from the stellar spectrum at the flare peak, is shown as a σ-significance above the quiescent noise level for each wavelength channel at native resolution. This differential spectrum isolates the continuum and emission-line enhancements associated with the flare, which appear as bright, highly prominent peaks across the entire wavelength range. Prominent features are labeled with plausible line identifications."
- Figure 16 (p. 29; imagens/fig16.png): "Figure 16. Light curves of detected chromospheric lines binned to ∼30 seconds. Colored dots show the extracted line-only flux that have been corrected for systematics and have the transits removed. The pre-corrected light curves (with continuum flux, planet transits, and systematics) are shown in grey. Flare duration is highlighted in yellow, and the baseline is marked with an orange dashed line. We note that Ca IRT and Pδ are tentative detections, as the extracted flare amplitudes are each less than 1% above the surrounding continuum."
- Figure 17 (p. 32; imagens/fig17.png): "Figure 17. Continuum band light curves binned to ∼30 seconds. Detrended curves are shown as colored points. Light curves with systematics and planet transits still included are shown in gray for reference. Flare duration (encompassing 95% of the cumulative flux) is highlighted in yellow, and the baseline is marked with an orange dashed line."
- Figure 18 (p. 33; imagens/fig18.png): "Figure 18. A comparison between our flux-calibrated spectra (gray, Visit 1; black, Visit 2) and various PHOENIX models from the Allard et al. (2012) BT-Settl grid (pink) the NewEra grid (orange) or newly computed for this work (blue) that are best matched to Visit 1. No model is able to reproduce the observation between 1.6 – 1.7 µm. Top: Models with Agol et al. (2021) values for Teff, log(g), and Z. Middle: Single-component models that yield χ²ν values closest to 1. Bottom: Three-component models that yield χ²ν values closest to 1."
- Figure 19 (p. 35; imagens/fig19.png): "Figure 19. A comparison between our flux-calibrated spectra from Visit 1 (black) and PHOENIX models with different varying stellar parameters: effective temperature (top left), surface gravity (top right), metallicity (middle left), carbon to oxygen ratio (middle right), mixing length parameter (bottom left), and water vapor line list (bottom right). The internal PHOENIX water line list is similar to (and underlying) the POKAZATEL and AMES list curves. References for the water vapor line lists: BT2 (Barber et al. 2006), AMES (Partridge & Schwenke 1997; Schwenke & Partridge 2000), SCAN (Jørgensen et al. 2001), POKAZATEL (Polyansky et al. 2018)."
- Figure 20 (p. 36; imagens/fig20.png): "Figure 20. A comparison between our flux-calibrated spectrum of Visit 2 (black) and PHOENIX models with different surface gravities. Residuals between the model with log(g) = 5.25 and the other models (computed as log(F_log(g)=5.25) − log(F_log(g)=X)) are shown in the bottom panel in corresponding colors. The largest differences driven by surface gravity at these wavelengths occur between 0.6 – 0.8 µm and between 2.25 – 2.33 µm. We also include a SpeX Prism spectrum of TRAPPIST-1 from Gillon et al. 2016 (green dashed line) to illustrate that our partial detector saturation in the 1.1-1.8 µm region is not significant and that instrumental effects are unlikely to be responsible for the model discrepancies between 1.6–1.7 µm."
- Figure 21 (p. 37; imagens/fig21.png): "Figure 21. Observed and modeled limb darkening for Visit 2. Top: The PHOENIX computed intensity profiles (orange dashed line) are within the 1 σ uncertainty of the measured values (gray shading) across the entire center-to-limb. Middle and Bottom: 2D projections of the observed and modeled intensity profiles at 0.56 µm demonstrate the accuracy of the modeled center-to-limb variation."
- Figure 22 (p. 45; imagens/fig22.png): "Figure 22. The transit depth uncertainties for the “low” resolution reduction with (dashed lines) and without (solid lines) the effect of systematic red noise taken into account. The excess red noise is computed at the transit timescales, resulting in as much as 40 ppm of additional uncertainty in the red-optical channel of Visit 1, and as much as 80 ppm in the same channel for Visit 2, owing to the strong Hα modulation in that visit. Additionally, excess noise is seen in the brightest regions of the detector, where the spectrum approaches detector non-linearity. These systematic uncertainties are propagated through the subsequent analysis."
- Figure 23 (p. 46; imagens/fig23.png): "Figure 23. Median out-of-transit ramp residuals relative to linear fits to Groups 1–3 for the saturated region, shown for the central row of trace pixels and its directly adjacent neighbor rows. Residuals are shown as a percentage of the expected total accumulated signal. The gray horizontal band marks ±2%, while the colored vertical regions indicate the detector columns in which the corresponding groups were manually flagged as saturated (red band indicates we only used Groups 1 and 2, orange band indicates we used Groups 1–3, yellow means we used Groups 1–4)."
- Figure 24 (p. 50; imagens/fig24.png): "Figure 24. A true-color visualization of TRAPPIST-1 being transited by planets b and h, based on an extrapolation of our measured optical limb darkening spectrum and best-fit planetary and orbital parameters. The color is obtained from true empirical measurements of ultracool dwarfs (Harre & Heller 2021). While the planets do not appear to directly occult large active regions, the actual star likely has light yellow and dark red patches of unknown size and distribution."
- Figure 25 (p. 50; imagens/fig25.png): "Figure 25. Corner plot showing the posterior distributions of 3 representative wavelength channels spanning PRISM in the Visit 2 low resolution spectral light curves. Upper right panel shows the 2-minute cadence binned spectrophotometry overplotted with the best-fit model, and the best-fit QPP model. The lack of trends in transit depth versus the QPP amplitude (AQPP), the transit depth of planet b (δb), and the limb darkening coefficient (q1) suggest that our spectra are not biased by the covariances between parameters."
- Figure 26 (p. 51; imagens/fig26.png): "Figure 26. The low-resolution spectral flux density of the plausible QPP signal shows strong features that correlate with the overlaid stellar spectrum."
- Figure 27 (p. 51; imagens/fig27.png): "Figure 27. The Pearson-R correlation matrix of all fitted parameters averaged over the 30 spectroscopic channels of the Visit 2 low resolution reduction. Correlation significance is represented by the color and opacity of each cell, and the 1-σ standard deviations of the coefficients in wavelength are faintly shown. Parameters are defined as follows: δb,h are the transit depths of planets b and h, f0 is the baseline flux, q1 is the limb darkening coefficient, AQPP is the amplitude of the QPP, and lin. is the global linear systematic trend. The flare parameters are described in Eq. 1."
- Figure 28 (p. 52; imagens/fig28.png): "Figure 28. The same Pearson-R correlation matrix for Visit 1 is much simpler. As expected, some correlation relates the transit depth with the limb darkening term q1, but to a larger extent than Visit 2 due to the lack of a second simultaneous transit."
- Figure 29 (p. 53; imagens/fig29.png): "Figure 29. The flux-calibrated night-averaged KOSMOS spectra of TRAPPIST-1 taken with the Blue and Red detector channels (red lines; the shaded envelope indicates the minimum-to-maximum range across the five nights) compared to the flux-calibrated PRISM Visit 2 spectrum (red dots) obtained 4 hours later. Yellow dots show the calibrated PRISM spectrum during the flare, with a notable flux increase at wavelengths blueward of 8000 Å. The chromospheric 6562 Å Hα and 4861 Å Hβ lines are prominently visible with similar equivalent widths. The noticeable difference in Hα peak height between the Blue and Red detectors (see overlapping lines in figure inset) is the result of subtle differences in the spectral resolution between the two diffraction gratings, and does not impact the resulting equivalent width measurements."
- Figure 30 (p. 54; imagens/fig30.png): "Figure 30. Left: the night-to-night chromospheric activity levels of TRAPPIST-1 obtained from our KOSMOS campaign (dots) and Visit 2 (thin lines) overlaid by a sinusoid with the star’s 3.3-day rotational period. Both chromospheric indicators tend to align well with the 3.3 day signal, while the Hα emission restored to quiescent levels shortly after the Visit 2 flare. Right: the flare-subtracted anomalous relative flux in the two PRISM pixels surrounding Hα show significant post-flare brightening that returns to pre-flare levels within a few hours."

---

## 9. Dúvidas de apuração e alertas para a redação

1. Estágio e data: o artigo está publicado na The Astronomical Journal (volume 172, artigo 347; "Journal reference" do arXiv), mas a data de publicação na revista não foi verificada (a página da editora não abriu na apuração). Escrever "publicado na revista The Astronomical Journal", sem data. A versão lida é a dos autores no arXiv (v1 de 17 de dezembro de 2026); ignorar "Draft version December 21, 2026". (Atualização de 25 de dezembro de 2026: segundo a Crossref, consultada pela coordenação, o artigo saiu on-line em 26 de novembro de 2026, na edição de 1º de dezembro de 2026, e a versão da revista também tem licença CC BY 4.0.)
2. Licença: CC BY 4.0 é a licença da versão do arXiv, de onde vêm as figuras. Crédito das figuras: "Crédito: Peacock et al. (2026), The Astronomical Journal, arXiv:2612.29605 · CC BY 4.0".
3. Primeira autoria dividida: Peacock e Rustamkulov "contributed equally". Não apresentar só um como "autor principal".
4. Não escrever que h "não tem atmosfera". O correto: espectro plano, nenhuma atmosfera detectada, atmosferas limpas leves e atmosferas espessas de CH4, NH3, H2O ou SO2 descartadas, atmosfera tipo Titã com névoa ainda possível.
5. A atmosfera da primeira visita é uma miragem: não escrever que "o Webb viu uma atmosfera e depois ela sumiu". O sinal nunca foi do planeta.
6. O limite de 8 mbar (V2, com refração) vale para o modelo de contaminação + atmosfera com o prior de refração; os limites por gás (0,6 a 81 mbar) valem para atmosferas de um único gás, na V2 descontaminada. Não generalizar como "nenhuma atmosfera acima de 8 mbar".
7. "1000× solar": não dizer que foi descartado (Tabela 2 o lista como "Allowed"; inconsistência (a)).
8. As "9 novas visitas" são um mínimo, sob premissas; não transformar em previsão de quando a questão será resolvida.
9. Planeta b sem ar é premissa da correção, apoiada por observações anteriores, não resultado deste artigo.
10. Erupção: usar 6.100 ± 400 K e ∼10^32 erg (∼10^25 J); a energia bolométrica não tem cálculo mostrado no texto (inconsistência (o)). "Típica para TRAPPIST-1" é a avaliação do artigo; comparada com Howard et al. (2023), foi mais quente e mais concentrada no contínuo.
11. QPP de 2,15 horas: "possível"/"plausível" no artigo; não apresentar como detecção firme.
12. Profundidades de trânsito e raio de h em luz branca: os números da Tabela 1 e da Tabela 6 não batem entre si nem com os espectros (inconsistência (k)). Para o tamanho de h, usar 0,755 R⊕ (Agol et al. 2021), cerca de três quartos do raio da Terra.
13. Manchas e fáculas (∼25% e ∼50%): barras de erro enormes, manchas compatíveis com zero (inconsistência (m)).
14. Temperatura de equilíbrio: 172 K na introdução e 170 K nos modelos. Escrever "cerca de 170 kelvin (perto de −100 °C)".
15. "O planeta rochoso de trânsito mais frio confirmado": é afirmação do artigo, com a qualificação "confirmed transiting terrestrial planets" (p. 3). Manter a qualificação.
16. Distância: 12,46 ± 0,02 pc (Gaia DR3, p. 26) ≈ 40,6 anos-luz; usar "a pouco mais de 40 anos-luz".
17. Marte a ∼6 mbar não está no artigo (CONTEXTO); conferir antes de usar como comparação.
18. "Sarah R. Peacock" (matéria de 11 de dezembro sobre falsos sinais de vida): não confirmado que seja a mesma Sarah Peacock deste artigo; não afirmar.
19. L.C.M. aparece nos agradecimentos, mas não é autor; não incluir na lista.
20. A imagem do post do Astrobiology.com é a Figura 24 reduzida; usar a figura extraída do artigo. A Figura 24 é visualização calculada, não fotografia.
