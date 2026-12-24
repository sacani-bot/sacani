# Dossiê de apuração: "Mitigating stellar activity to characterise Earth-sized exoplanets"

Fonte: tese de doutorado de José Rodrigues (autor único), Programa Doutoral em Astronomia, Departamento de Física e Astronomia, Faculdade de Ciências da Universidade do Porto (FCUP). Orientadora: Susana C. C. Barros; coorientador: Nuno C. Santos, ambos da Universidade do Porto e do Instituto de Astrofísica e Ciências do Espaço (IA). Depositada no arXiv como 2612.29777v1 [astro-ph.EP], com cruzamento em astro-ph.IM, enviada em 17 de dezembro de 2026; campo Comments: "PhD thesis. Defended on 30 October 2026". DOI 10.48550/arXiv.2612.29777. Licença da versão do arXiv: CC BY 4.0. PDF de 148 páginas, 46 figuras numeradas. Post do Astrobiology.com de 22 de dezembro de 2026.

Como descrever a fonte: "tese de doutorado defendida na Universidade do Porto e disponível no arXiv". Não é artigo de revista nem preprint de artigo. Atribuição no singular: "escreve o autor" ou "escreve Rodrigues", nunca "os autores". O capítulo 4 adapta um artigo já publicado: Rodrigues et al. (2025), Astronomy & Astrophysics 695, A237.

Convenção de páginas: "p. N" é a numeração impressa da tese (rodapé "FCUP N"); a página do PDF é N + 18. As páginas iniciais têm numeração romana (o Abstract é a p. vii, PDF 10). No inventário visual vão as duas.

---

## 1. Fato central em uma frase

Na tese de doutorado defendida na Universidade do Porto e disponível no arXiv desde 17 de dezembro de 2026, José Rodrigues argumenta que o principal obstáculo para encontrar e caracterizar planetas do tamanho da Terra já não é a precisão dos instrumentos, mas a atividade das próprias estrelas, e reúne três trabalhos para enfrentá-la. São eles o programa FULMAR, que recuperou trânsitos que o processamento oficial do TESS deixara escapar em HD 23472 e confirmou na fotometria dois planetas de TOI-469 vistos antes nas velocidades radiais do ESPRESSO, e a confirmação da superterra TOI-512 b (publicada na A&A em 2025), cuja densidade pede um pouco de água ou de voláteis, com o descarte do suposto segundo planeta do sistema.

---

## 2. Inventário de dados (na ordem da fonte)

### Resumo (Abstract, p. vii) e Resumo em português (p. vi)
- Planetas são caracterizados pelo raio (fotometria) e pela massa (velocidades radiais), combinados na densidade média.
- "The main obstacle is no longer the instrument but the star." Sinais de origem estelar ("stellar activity") têm amplitude comparável ou maior que a do planeta.
- A tese apresenta o FULMAR, pipeline para curvas de luz do TESS que detecta, caracteriza e prioriza candidatos para seguimento em velocidade radial; aplicado a HD 23472 e TOI-469, "recovered transiting planets that the standard pipelines had missed".
- Combina fotometria do TESS e velocidades radiais do ESPRESSO para confirmar a superterra TOI-512b, modelar seu interior e mostrar que um segundo candidato "is not supported by the data".
- Palavras-chave: Physics, Astronomy, Exoplanets, Stellar Activity. O Resumo em português usa a grafia europeia anterior ao Acordo Ortográfico ("actividade estelar"); para citar, traduzir o Abstract em inglês.
- Financiamento (agradecimentos, PDF 8): FCT, projetos POCI-01-0145-FEDER-028953, PTDC/FIS-AST-28953/2017 e EXPL/FIS-AST/0615/2021.

### Capítulo 1, Introdução (revisão; pp. 1–40)
- p. 1: Epicuro (c. 300 a.C.), na carta a Heródoto, fala em "infinite worlds both like and unlike this world of ours"; Giordano Bruno (1584). Em 1995, Mayor & Queloz descobrem 51 Pegasi b, gigante gasoso com órbita de 4,2 dias; nota de rodapé: Nobel de Física de 2019. "more than 6100" exoplanetas; nota: "6 153 As of April 8th, 2026. From the NASA Exoplanet Archive". Estrelas do tipo solar têm em média 1–2 planetas (Dattilo et al. 2023); cerca de 50% das estrelas do tipo solar têm ao menos um planeta entre o tamanho da Terra e o de Netuno com órbita de menos de 100 dias (Petigura et al. 2013). Vale de raios em ~1,7 R⊕ (Fulton et al. 2017; Fulton & Petigura 2018).
- p. 2: outros métodos respondem por "less that [sic] 10%" das descobertas. LHS 1140b, Proxima Centauri b e TRAPPIST-1 como candidatos em torno de anãs M. Atividade (manchas, fáculas, convecção) induz variações de "several meters per second", enquanto um análogo da Terra produz "∼ 9 cm s−1 signal over one-year".
- p. 3: γ Cephei A (1988; 2,7 anos; 1,7 MJ); HD 114762 (11 MJ, 84 dias; massa verdadeira 108 +31/−26 MJ, Kiefer et al. 2019); β Gem (2,9 MJ, 558 dias); pulsar PSR 1257+12 (1992). 51 Peg b: massa mínima 0,47 MJ, período de 4,2 dias.
- p. 4: HD 209458 b, primeiro planeta em trânsito: raio 1,27 RJ, massa verdadeira 0,62 MJ, densidade 0,38 g cm−3; sódio na atmosfera em 2002.
- p. 5: OGLE-TR-56 b, primeiro descoberto por trânsito. 2M1207 b (2004), imagem direta. Dos planetas confirmados, só 91 (~1,5%) por imagem direta; velocidades radiais dominaram os primeiros 15 anos e respondem hoje por 19%; trânsitos por ~73,8%.
- p. 6: nota sobre a Gaia DR4, "expected in December 2026" (situação não conferida).
- p. 7: o movimento da Terra introduz sinal de ±30 km s−1 ao longo do ano e a rotação cerca de 0,6 km s−1 por noite (correção baricêntrica).
- p. 8–9: equações da velocidade radial (Eq. 1.1–1.5), constante de 28,4329 m s−1. Júpiter induz 12,5 m s−1 no Sol (11,9 anos; 318 M⊕); a Terra, 0,09 m s−1. 51 Peg b: semiamplitude de 59 m s−1. 1 m s−1 equivale a deslocamento de 10−5 Å a 500 nm, 1/3000 da largura de uma linha, ou 1/1000 de pixel com R = 100 000.
- p. 10: função de correlação cruzada (CCF; Baranne et al. 1996); ruído de fótons (Eq. 1.6); espectrógrafos com R ≥ 50 000.
- p. 12: probabilidade de trânsito ≈ R⋆/a; para a Terra a 1 au, "Ptransit,⊕ ≃ 0.005".
- p. 13: Júpiter causaria queda de 1% no brilho do Sol; a Terra, 84 ppm.
- p. 15: escurecimento de limbo quadrático; parâmetros q1 e q2 (Kipping 2013).
- p. 16: temperatura de equilíbrio (Eq. 1.15) e insolação (Eq. 1.16, com o Sol a 5778 K).
- p. 17: estrutura interna em camadas; degenerescência entre envelope de H/He e camada de água; deformação de maré de WASP-103b (Barros et al. 2022, A&A 657, A52).
- p. 18: exoplanetas são "systematically iron-enriched relative to their hosts" (Adibekyan et al. 2021, 2024). Cintilação atmosférica de milhares de ppm; derivas de espectrógrafos de vários m s−1.
- p. 18–19: "Exoplanets are hard to detect." O ELODIE foi projetado para medir velocidades radiais por longos períodos. Instrumentos iniciais: precisão de 15 m s−1; ocorrência de Júpiteres quentes ~1%; probabilidade de trânsito deles ~10%. A Terra produz 86 ppm (p. 19; ver inconsistência com os 84 ppm da p. 13) e 0,09 m s−1.
- p. 20: variação de 0,01 K ou 0,01 mbar basta para deslocar 1 m s−1; derivas de ~10 nm. HARPS no telescópio de 3,6 m de La Silla, operando desde outubro de 2003.
- p. 21: HARPS cobre 380–690 nm com R = 115 000 e mira 1 m s−1; fibras octogonais (2015) levaram a precisão rumo a 0,5 m s−1; em 2019 a lâmpada de ThAr foi acompanhada por "a FR étalon [sic; Fabry-Pérot] and a LFC"; NIRPS desde abril de 2023.
- p. 22: µ Ara c e 55 Cnc e, primeiras Netunos/superterras; HD 10180 (sete planetas); Proxima b, massa mínima de 1,3 M⊕ na zona habitável; CoRoT-7b; LHS 1140b. VLT em Paranal: quatro telescópios de 8,2 m; ESPRESSO pode combinar os quatro, equivalente a um telescópio de 16 m (p. 22–23).
- p. 23: ESPRESSO, consórcio de Suíça, Portugal, Itália e Espanha com o ESO; meta de 10 cm s−1; 378,2–788,7 nm; R ~140 000 (HR), 190 000 (UHR), 70 000 (MR, quatro telescópios). Precisão melhor que 25 cm/s numa noite (Pepe et al. 2021) e 45 cm/s em 3,5 anos (Figueira et al. 2025). Primeira luz em 27 de novembro de 2017; operação desde 1º de outubro de 2018. 273 noites de tempo garantido (GTO) em quatro anos: 80% exoplanetas, 10% constantes fundamentais, 10% outros. Grupos WG1 a WG4.
- p. 24: WG3 (seguimento de candidatos do K2 e do TESS), em que o autor trabalhou: amostra com Rp < 2 R⊕, V ≤ 14,5, ampliada para Rp < 4 R⊕ na faixa de 50–200 S⊕; resultou em "64 planets in 29 systems". TOI-174 d, e e f com semiamplitude "below 30 cm s−1" (Barros et al. 2022). HD 209458 b detectado com telescópio de 200 mm (Charbonneau et al. 2000).
- p. 25: levantamentos em solo (HATNet, TrES, WASP, KELT, HATSouth); cintilação de ~800 ppm; nenhum achou períodos acima de 20 dias.
- p. 26: CoRoT (2006): 35 planetas em sete anos, incluindo CoRoT-7b. Kepler, lançado em março de 2009: espelho de 0,95 m, 42 CCDs, campo de 116 graus quadrados, ~150 000 estrelas até agosto de 2013; Kepler-37b com trânsito de 11,9 ppm.
- p. 27: Kepler: 2783 planetas confirmados e 1979 candidatos; vale de raios em 1,5–2 R⊕. K2 (após a falha de duas das quatro rodas de reação, agosto de 2013): campos de ~80 dias, 549 confirmados de 1525 candidatos.
- p. 28: TESS, lançado em abril de 2018: meta de mais de 50 planetas menores que 4 R⊕; câmeras de 10 cm; 600–1000 nm; 200 ppm por hora para estrelas de magnitude I = 10, sistemáticos abaixo de 60 ppm por hora.
- p. 29: setores de 24° × 96°, ~27,4 dias; órbita de ~13,7 dias; cobertura de 75% e depois 95% do céu; missão estendida até pelo menos julho de 2026; zona de visão contínua de até 351 dias.
- p. 30: imagens completas a cada 30 min, depois 10 min (ciclos 3–4) e 200 s (ciclos 5+); cadências de 2 min e 20 s. "As of February 2026, TESS has discovered over 7 700 TOIs, with more than 750 confirmed planets." "more than 6 100 exoplanets" em três décadas.
- p. 31–34: em estrelas FGK, 1–2 planetas de 0,5–16 R⊕ com P < 400 d; anãs M, 2–3. Gigantes de 95 a 4100 M⊕; KELT-9b acima de 4000 K; Júpiteres quentes em 0,4–1,2% das estrelas; Júpiteres frios em ~15% (até 40%). Netunos de 2–10 R⊕ com 10–20% de H-He; superterras até ~10 M⊕; super-Mercúrios (p. 34).
- p. 36–37: deserto de Netunos e a "ridge" (Castro-González et al. 2024a), acúmulo de Netunos mornos na borda interna, com órbitas excêntricas e desalinhadas.
- p. 37–38: vale de raios em ~1,5–2 R⊕: fotoevaporação, perda de massa movida pelo núcleo ("core-powered"), cenário de formação de Venturini et al. (2020) e Burn et al. (2024).
- p. 39: o telescópio solar do HARPS-N mostra o Sol variando vários m s−1, comparado ao sinal de uma Terra (figura adaptada de Santos et al. 2025).
- p. 40: espectrógrafos já têm precisão interna abaixo da amplitude de um análogo da Terra, "yet no Earth twin has been found around a Sun-like star. The obstacle is no longer the instrument but the star."

### Capítulo 2, Atividade estelar (revisão; pp. 41–58)
- p. 41: descoberta de planetas por velocidade radial "has stalled near 0.5–1 m s−1 since approximately 2010"; precisões internas "below 30 cm s−1".
- p. 42–43: o Sol como laboratório; telescópio solar do HARPS-N desde 2015; alimentações solares em HARPS (HELIOS), HARPS-N, NIRPS, NEID, EXPRES, KPF e o PoET no ESPRESSO.
- p. 44: grânulos com menos de 2000 km e vida de até 25 min; supergranulação de 24–48 h e 30 000–35 000 km; variações de 0,3 e 0,7 m s−1 (Al Moulla et al. 2023). Umbra das manchas ~3700 K contra 5778 K da fotosfera. Granulação fotométrica de algumas centenas de ppm, contra 86 ppm de uma Terra.
- p. 45: manchas não ocultadas inflam a profundidade do trânsito e o raio inferido; manchas ocultadas causam ressaltos na curva de luz (exemplo de TOI-3884 b, Chakraborty et al. 2025).
- p. 46: fáculas suprimem o desvio para o azul da convecção (Meunier et al. 2010).
- p. 47: modos p, períodos de poucos minutos, 0,1–4 m s−1 e 100–300 ppm; exposições de 15 min ou mais os atenuam.
- p. 48: supergranulação prevista em 0,5–1 m s−1; medida σSG ≈ 0,75–0,83 m s−1 em oito anos de HARPS-N (Klein et al. 2024; O'Sullivan et al. 2025). Rotação: "several tens of m s−1 for active stars" e 1–2 m s−1 no nível solar.
- p. 49: ciclo magnético de 11 anos; efeito de 8–10 m s−1 (Meunier et al. 2010).
- p. 50: CoRoT-7 como exemplo de que métodos diferentes de correção levam a 1, 2 ou 3 planetas.
- p. 50–52: indicadores: Ca II H e K (3968 e 3934 Å), índice S (Mount Wilson), log R'HK (Noyes et al. 1984), H-alfa (6563 Å), tripleto infravermelho do cálcio, ΔTeff; da CCF: FWHM, contraste, bissetor em C, BIS.
- p. 53: fotometria e velocidade radial podem divergir em até três ordens de grandeza (Bastien et al. 2014).
- p. 55–57: processos gaussianos com kernel quase periódico (Eq. 2.1) e processos gaussianos multidimensionais (Rajpaul et al. 2015, Eq. 2.2); ferramentas pyaneti, PyORBIT, tinygp, S+LEAF, FENRIR; métodos LBL, YARARA, SCALPELS e redes neurais. Risco de modelos flexíveis absorverem o sinal do planeta (Blunt et al. 2023).

### Capítulo 3, FULMAR (trabalho do autor; pp. 59–74)
- p. 59: TESS levou à confirmação de 895 planetas (~14% dos conhecidos) e 7931 candidatos (NASA Exoplanet Archive, "accessed May 2026"). O pipeline SPOC usa máscara fixa e pode deixar planetas sem detectar ou produzir falsos positivos.
- p. 60: "We called it FULMAR, like the seabird." Código em github.com/astrojose9/fulmar-companion (não conferido).
- p. 61–64: parâmetros estelares do TIC v8, Gaia DR3 e SWEET-Cat; escurecimento de limbo com LDTk; curvas via lightkurve; limpeza por janela biweight (padrão de 0,75 dia, adequada até ~40 dias); remoção de pontos a mais de 5σ.
- p. 65: busca TLS (versão de Geert Jan Talens); limiar SDE > 9 (na literatura, de 6 a 10).
- p. 67: máscara de 1,4 vez a duração; até 10 iterações; saídas organizadas em quatro diretórios.
- p. 68: programa HARPS-NOMADS (108.21YY.001/.002, PI Armstrong). HD 23472 (TOI-174, TIC 425997655), estrela K3.5V, V = 9,72; setores 1, 2, 3, 4, 11, 29, 30, 31 e 34. Ordem de detecção: b (17,667 d, SDE 87,30), c (29,798 d, SDE 54,23), e (7,908 d, SDE 28,75), f (12,162 d, SDE 28,45), d (3,977 d, SDE 23,23). Não detecção em 34,863 d (SNR = 2,5). "We detected a fifth transiting planet that was missed by the official TESS pipeline."
- p. 69: b e c já eram conhecidos (Trifonov et al. 2019); 12,162 d e 3,977 d eram candidatos TOI 174.03 e 174.04; o planeta e, perto da ressonância 2:1 com d, escapou à máscara fixa. Barros et al. (2022): d e e são super-Mercúrios, com núcleo de ferro de 30–60% da massa; os três externos, abaixo de 20%.
- p. 70: HD 23472 d, e e f detêm o recorde de menor semiamplitude do WG3, "all at 29–30 cm s−1" (Hobson et al. 2026). Barros et al. (2022) tinha 35 citações em dezembro de 2025.
- p. 71 (Tabelas 3.1–3.2): raios b 2,251; c 2,017; d 0,828; e 0,995; f 1,238 R⊕; profundidades 799, 642, 108, 156 e 242 ppm. TOI-469/HIP 29442 (TIC 33692729), estrela K da sequência principal; candidato TOI-469.01 de 13,6 d e 3,3 R⊕ (Giacalone et al. 2020).
- p. 72: massa preliminar de 5,8 ± 2,4 M⊕ (Keck-HIRES, Akana Murphy et al. 2023). Setores 6 (11/12/2018 a 07/01/2019) e 33 (17/12/2020 a 13/01/2021); 32 149 exposições de 2 min, mediana de 533 ppm. Processo gaussiano treinado em versão com médias de 44 min (duas cadeias, 2500 passos de ajuste e 2500 amostras). Primeira busca: TOI-469b com SDE = 29,16; segunda: ~3,54 d, SDE = 12,31; terceira: ~6,43 d, SDE = 7,06, abaixo do limiar, aceito porque "independently detected in the ESPRESSO radial velocity data" (p. 73). Primeira não detecção: picos acima de 17 dias com SDE = 6,46.
- p. 73: após nova correção com os trânsitos mascarados, SDE de 3,54 d e 6,43 d sobe para 18,4 e 8,9. TOI-469b com ~3,6 R⊕ (subnetuno); c (1,55 R⊕) e d (1,42 R⊕) "in the super-Earth regime".
- p. 74 (Tabela 3.3): b 13,630855 d, 3,57 R⊕, 1005 ppm; c 3,537943 d, 1,55 R⊕, 200 ppm; d 6,42976 d, 1,42 R⊕, 167 ppm. Os planetas internos foram "prompted by signals identified in the ESPRESSO radial velocities and confirmed through the FULMAR light curve analysis"; chamados aqui de "Earth-sized planets". Seguimento com o CHEOPS (Egger et al. 2024). Damasso et al. (2023): 17 citações em dezembro de 2025.

### Capítulo 4, TOI-512 b (adaptado de Rodrigues et al. 2025; pp. 75–94)
- p. 75: estrela K0V, V = 9,74; 37 medidas do ESPRESSO e três setores do TESS. Raio 1,54 ± 0,10 R⊕; massa 3,57 +0,53/−0,55 M⊕; densidade 1,02 +0,29/−0,23 ρ⊕, "marginally below" a de um interior terrestre dessa massa. TOI-512.02 "is recovered neither in the photometry nor in the radial velocities". Contribuições: imagem speckle de C. Ziegler; parâmetros estelares de S. Sousa e V. Adibekyan; modelo de interior de J. Davoult.
- p. 76: TOI-512 = TIC 119292328 = CD–38 2650 = Gaia DR3 5574111674620962688. "In 2020, ExoFOP reported two candidates": .01 com 1,53 R⊕ e 112 S⊕; .02 com 1,74 R⊕ e 57 S⊕. Setores 6, 7 (08/01 a 01/02/2019) e 33; 48 492 exposições de 2 min, mediana de 596 ppm.
- p. 77: TLS recupera TOI-512.01 com SDE 32,04: P = 7,1885 ± 0,00205 d, profundidade 277 ± 31 ppm, 1,58 ± 0,09 R⊕. ".02" "reported in 2021" com P = 20,27494 ± 0,00045 d, profundidade 410 ± 1,8 ppm, 1,74 ± 0,16 R⊕. Buscas com máscara de 1,2 vez a duração, por combinação de setores (6-7, 6-33, 7-33), curvas SPOC e QLP e método de Barros et al. (2016): nada além de .01. Pixel do TESS de 21″; nenhuma fonte Gaia comparável dentro da máscara.
- p. 78: imagem speckle com o SOAR de 4,1 m em 18 de maio de 2019, banda I de Cousins: contraste de 5,2 mag a 1″, nenhuma companheira a menos de 3″. 37 espectros do ESPRESSO entre 2 de setembro de 2021 e 28 de abril de 2022.
- p. 79: programas 106.21M2.007, 108.2254.002, .005 e .006 (PI F. Pepe); modo HR21, referência Fabry-Pérot, 380–788 nm, R = 140 000, S/N 60 a 650 nm; DRS 3.0.0, máscara G9; incerteza mediana de 0,35 m s−1. Sinal de TOI-512.01 na velocidade radial com FAP de 10−4,1. H-alfa com pico em 0,97 d (FAP de 0,21%), alias de um sinal de 37,72 d (FAP de 3%).
- p. 80: rotação prevista de 37,79 +5,75/−4,99 d (relação de Suárez Mascareño et al. 2015).
- p. 81–82 (Tabela 4.1): PARAM/PARSEC; massa 0,74 ± 0,03 M☉; raio 0,89 ± 0,03 R☉; idade 8,235 ± 4,386 bilhões de anos (idade por atividade 8,44 +1,56/−1,84); paralaxe 14,8818 ± 0,0098 mas; distância 67,196 ± 0,044 pc; ⟨RV⟩ 68 076,93 ± 0,15 m s−1; Teff 5277 ± 67 K; log g 4,35 ± 0,12 (Gaia: 4,44 ± 0,03); [Fe/H] −0,11; log R'HK −5,1 ± 0,01; v sen i 1,63 ± 0,86 km s−1; magnitudes TESS 8,9767, V 9,74, G 9,4877.
- p. 82: RMS dos resíduos de 0,81 m s−1; alias de 1,16 d; tendência linear de 1,24 ± 0,34 m s−1 por ano.
- p. 83: RUWE de 0,88, abaixo do limite de 1,4.
- p. 84 (Tabela 4.2): ajuste conjunto com exoplanet/PyMC3 (NUTS; 1000 de aquecimento e 8000 amostras em 8 cadeias); ⟨RV⟩ 68 076,96 ± 0,14; b = 0,34 ± 0,21.
- p. 85 (Tabela 4.3): P = 7,18886 (+6,9·10−5/−7,7·10−5) d; T0 = 58 471,212; Rp = 1,54 ± 0,10 R⊕; Mp = 3,57 +0,53/−0,55 M⊕; ρ = 1,02 +0,29/−0,23 ρ⊕; K = 1,54 ± 0,21 m s−1; Rp/R⋆ = 0,0157; b = 0,30 ± 0,2; profundidade 246 +31/−30 ppm; duração 3,31 +0,20/−0,22 h; e = 0,02 +0,06/−0,03; i = 88,92 ± 0,66°; insolação 127 +9/−8 S⊕; Teq 1009 ± 29 K.
- p. 86: densidade 5,28 +1,47/−1,19 g cm−3; "marginally below" o esperado para rocha e ferro; "a modest complement of water or a thin volatile envelope".
- p. 88: no diagrama raio–insolação, entre as superterras, abaixo do vale de raios.
- p. 89–90: modelo de interior (Jeanne Davoult; método de Dorn et al. 2015, 2017): 5000 realizações da estrela × 2000 estruturas; núcleo de ferro e enxofre 0,13 +0,13/−0,11; manto 0,69 +0,20/−0,22; água "constrained below 0.16"; gás "below 10−8.93". Modelos sem água e sem H-He não reproduzem massa e raio. A 1009 K, H-He primordial teria escapado; água estaria em vapor; não é possível distinguir água misturada ao interior de atmosfera fina de vapor.
- p. 92: TSM (terrestre) = 5 ± 1 e TSM (subnetuno) = 41 +7/−10, 5σ abaixo dos limiares de Kempton et al. (2018); ESM = 2,8 +0,4/−0,5, ~12σ abaixo; 1 000 000 de sorteios.
- p. 93: eficiência de maré de ~9 × 10−19 (limiar de 10−15); anomalia Rossiter-McLaughlin máxima de ~0,38 m/s.
- p. 94: ANDES no ELT como próximo passo.

### Capítulo 5, Conclusão (pp. 95–98)
- p. 95: um análogo da Terra produz ~9 cm s−1; o FULMAR recuperou o quinto planeta de HD 23472 e, em TOI-469, "confirmed two additional transiting companions identified in the radial velocities"; TOI-512 confirmou uma superterra e "retired a spurious second candidate".
- p. 96: a atividade (rotação, ciclos e sobretudo supergranulação) pode impor um piso de ruído de "several tens of cm s−1". O PoET (Paranal solar ESPRESSO Telescope) teve primeira luz em 1º de abril de 2026; observa regiões resolvidas do disco solar e o disco inteiro ao mesmo tempo, com R ~200 000.
- p. 97: PLATO (Rauer et al. 2025) trará idades por asterossismologia para testar as explicações do vale de raios; o FULMAR também ajudou a selecionar candidatos do HARPS-NOMADS (deserto de Netunos); ANDES no ELT.
- p. 98: "the detection of an Earth twin around a Sun-like star remains a genuinely open quest"; alvo mais próximo: planetas rochosos na zona habitável de anãs K, "generally quiet, similar to the Sun in spectral type, and bright". Frase final sobre ler a estrela.

---

## 3. Citações curtas em inglês (com página)

1. "The main obstacle is no longer the instrument but the star." (Abstract, p. vii; variante "The obstacle is no longer the instrument but the star.", p. 40)
2. "we treat stellar activity not as a nuisance to be removed but as a signal to be understood" (Abstract, p. vii)
3. "Exoplanets are hard to detect. The signal they imprint on starlight is quite faint." (p. 18)
4. "no Earth twin has been found around a Sun-like star" (p. 40)
5. "RV planet discovery has stalled near 0.5–1 m s−1 since approximately 2010" (p. 41)
6. "We called it FULMAR, like the seabird." (p. 60)
7. "We detected a fifth transiting planet that was missed by the official TESS pipeline." (p. 68)
8. "we find no evidence that it exists" (sobre TOI-512.02, p. 75)
9. "may set a noise floor of several tens of cm s−1 that no instrumental improvement alone can overcome" (p. 96)
10. "the bottleneck is no longer how faint a signal we can measure but how confidently we can attribute it to a planet rather than to the star" (p. 98)
11. "the detection of an Earth twin around a Sun-like star remains a genuinely open quest" (p. 98)
12. "The first Earth twin will not be found by precision alone, but by learning to read the star as carefully as the planet." (p. 98)
13. "infinite worlds both like and unlike this world of ours" (Epicuro, citado na p. 1)

---

## 4. Ressalvas e limitações

### Natureza da fonte
- É uma tese, não um estudo novo. Boa parte do capítulo 1 e todo o capítulo 2 são revisão da literatura: atribuir esses dados aos trabalhos originais, não ao autor.
- Os resultados próprios já foram publicados antes, com datas diferentes: HD 23472 em Barros et al. (2022), A&A 665, A154 (não foi conferido se Rodrigues assina); TOI-469 em Damasso et al. (2023), A&A 679, A33, com Rodrigues como segundo autor; TOI-512 em Rodrigues et al. (2025), A&A 695, A237 (41 autores; arXiv:2502.14472, de 20 de fevereiro de 2025; recebido em 5 de novembro de 2024 e aceito em 10 de fevereiro de 2025). Dar a data de cada resultado.
- A data da defesa (30 de outubro de 2026) só aparece no campo Comments do arXiv; no PDF, a data da declaração da orientadora ("Porto, ___/___/____") está em branco, e uma nota diz que "Todas as correções determinadas pelo júri, e só essas, foram efetuadas". Não usar "estudo publicado" nem "preprint sem revisão".

### Alcance dos resultados
- Nenhum gêmeo da Terra foi encontrado. TOI-512 b recebe 127 vezes a insolação da Terra e tem temperatura de equilíbrio de cerca de 1000 K (1009 ± 29 K); não é habitável.
- A estrela de TOI-512 é calma (log R'HK = −5,1), e o sinal de atividade (rotação de ~38 dias) fica bem separado do planeta (7,19 dias). Não dizer que a tese "removeu a atividade" nesse caso; o planeta foi detectado com sinal limpo, e a atividade foi verificada pelos indicadores.
- TOI-469 c e d apareceram primeiro nas velocidades radiais do ESPRESSO e depois foram confirmados na fotometria pelo FULMAR; o terceiro sinal (SDE 7,06) ficou abaixo do limiar de 9. Não dizer que o FULMAR os descobriu sozinho.
- Em HD 23472, o FULMAR recuperou o planeta e, que o processamento oficial (SPOC) não identificou; b e c eram conhecidos desde 2019, e d e f já eram candidatos TOI.
- Composição de TOI-512 b: degenerada. A água pode estar misturada ao interior ou numa atmosfera fina de vapor; só a observação da atmosfera decidiria, e as métricas para o JWST (TSM e ESM) ficam muito abaixo dos limiares.
- O modelo interno depende de hipóteses (quatro camadas, priors uniformes, fração de água limitada a 0,5).

### Inconsistências internas (registradas, não resolvidas)
1. Densidade de TOI-512 b: 5,28 +1,47/−1,19 g cm−3 (tese, p. 86, e corpo do artigo da A&A) contra 5,62 +1,59/−1,28 g cm−3 no resumo do artigo da A&A. Os 1,02 ρ⊕ da Tabela 4.3, multiplicados pela densidade média da Terra (cerca de 5,51 g cm−3), dão cerca de 5,6 g cm−3, mais próximos do valor do resumo.
2. Período no resumo da A&A: 7,19 (+7·10−5/−6,1·10−5) d; na tese, Tabela 4.3: 7,18886 (+6,9·10−5/−7,7·10−5) d. Mesma ordem, incertezas diferentes.
3. TOI-512.02: "In 2020, ExoFOP reported two candidates" (p. 76) contra "A second candidate was reported in 2021" (p. 77).
4. Parâmetro de impacto: 0,34 ± 0,21 (Tabela 4.2, p. 84) contra 0,30 ± 0,2 (Tabela 4.3, p. 85). Velocidade sistêmica: 68 076,93 ± 0,15 (Tabela 4.1) contra 68 076,96 ± 0,14 m s−1 (Tabela 4.2).
5. Raio de TOI-512 b: 1,58 ± 0,09 R⊕ na busca TLS (p. 77), 1,53 R⊕ no ExoFOP (p. 76) e 1,54 ± 0,10 R⊕ no ajuste final. Insolação: 112 S⊕ (ExoFOP) contra 127 S⊕ (final). São etapas diferentes, mas convém usar só os valores finais.
6. Fração de água e de gás: o texto diz "water mass fraction constrained below 0.16" e "gas mass fraction below 10−8.93" (p. 90 e 93; o artigo da A&A diz "upper limit of the water layer of 0.16"), mas o gráfico do modelo interno mostra 0,16 +0,26/−0,14 e −8,93 +3,24/−2,76, ou seja, medianas com barras de erro, não limites superiores. Evitar "menos de 16% de água" como fato fechado; se usar, atribuir.
7. Profundidade do trânsito da Terra: 84 ppm (p. 13) contra 86 ppm (p. 19 e p. 44).
8. Números do TESS: "over 7 700 TOIs, with more than 750 confirmed planets" (fevereiro de 2026, p. 30) contra 895 confirmados e 7931 candidatos (maio de 2026, p. 59). Datas diferentes; usar com a data.
9. HD 23472 d, e e f: "below 30 cm s−1" (p. 24, sob o nome TOI-174) contra "all at 29–30 cm s−1" (p. 70).
10. TOI-469 c e d: "in the super-Earth regime" (p. 73) contra "Earth-sized planets" (p. 74). Raio de TOI-469b: "∼ 3.6 R⊕" (p. 73) contra 3,57 R⊕ (Tabela 3.3).
11. Valores de SDE de TOI-469: o texto dá 29,16, 12,31 e 7,06 na primeira rodada e 18,4 e 8,9 na rodada final, que diz mostrada no gráfico das três buscas; os rótulos do próprio gráfico trazem 26,92, 9,10 e 7,23, que não batem com nenhuma das duas.
12. Precisão do ESPRESSO: "better than 25 cm/s during a single night" (p. 23) contra precisões internas "below 30 cm s−1" (p. 41). Contextos diferentes, sem conflito de fundo.
13. Sinal de uma Terra: o texto usa ~9 cm s−1 (p. 2, 59, 95), mas o rótulo da figura do Sol medido pelo HARPS-N (adaptada de Santos et al. 2025) traz "K = 0.08 ms−1", ou 8 cm/s.
14. Legenda do diagrama massa–raio de TOI-512 b fala em "Solid composition tracks", mas as curvas de composição aparecem tracejadas no gráfico.
15. Erros de digitação do original: "FR étalon" (Fabry-Pérot, p. 21), "Swizerland" (p. 23), "less that 10%" (p. 2), "The the ecliptic poles" (legenda da cobertura do TESS), "variablity" (legenda de TOI-119). Na legenda de Hippke & Heller, falta o símbolo solar em "5.4 R⊕/R".
16. Título: "Earth-sized" na capa do PDF; "Earth-Sized" no registro do arXiv; o post do Astrobiology.com usa caixa alta em todas as palavras.
17. Estrela de TOI-512: classificada como K0V na tese; o título do artigo da A&A diz "K-type star". Sem conflito.

### Não conferido
- Data da defesa fora do arXiv; datas da Astronomy Picture of the Day das duas fotos do autor (10/10/2025 e 01/12/2023, "segundo a tese"); situação da Gaia DR4 (a tese diz "expected in December 2026").
- Data de publicação online do artigo de TOI-512 na A&A: a página da revista e o registro do Crossref não puderam ser consultados nesta apuração; o DOI 10.1051/0004-6361/202452887 resolve para a revista.
- Licenças das 13 figuras de terceiros: créditos seguem a fonte original; o diagrama de borboleta pode ter sido refeito pelo autor com dados de Hathaway et al. (2025).
- Repositório do FULMAR no GitHub.
- O post do Astrobiology.com mistura no texto as legendas de duas figuras da tese (a da cobertura do TESS, de Ricker et al. 2015, e a da foto do campo do Kepler) com erros; não usar como fonte.

---

## 5. Mapa de contexto

### Antecedentes (citados na tese)
- Mayor & Queloz (1995), Nature 378, 355: 51 Pegasi b, com o ELODIE no Observatório da Alta Provença.
- Charbonneau et al. (2000): trânsito de HD 209458 b com telescópio de 200 mm.
- Fulton et al. (2017), AJ 154, 109, e Fulton & Petigura (2018): o vale de raios.
- Petigura et al. (2013), PNAS 110, 19273; Dattilo et al. (2023), AJ 166, 122: ocorrência de planetas.
- Meunier et al. (2010), A&A 512, A39: efeito do ciclo e das fáculas na velocidade radial do Sol.
- Boisse et al. (2011): sinal de uma mancha na velocidade radial.
- Rajpaul et al. (2015), MNRAS 452, 2269: processos gaussianos multidimensionais.
- Collier Cameron et al. (2019) e Dumusque et al. (2021), A&A 648, A103: o Sol pelo telescópio solar do HARPS-N.
- Al Moulla et al. (2023), A&A 669, A39; Klein et al. (2024), MNRAS 531, 4238; O'Sullivan et al. (2025): granulação e supergranulação.
- Hippke & Heller (2019), A&A 623, A39: o método TLS.
- Ricker et al. (2015), JATIS 1, 014003: o TESS.
- Pepe et al. (2021), A&A 645, A96: o ESPRESSO; Figueira et al. (2025), A&A 700, A174: estabilidade de longo prazo.
- Kempton et al. (2018), PASP 130, 114401: métricas TSM e ESM.
- Zeng et al. (2016), ApJ 819, 127, e Turbet et al. (2020), A&A 638, A41: modelos de composição e de atmosferas de vapor.
- Venturini et al. (2020), A&A 643, L1: formação de núcleos ricos em água além da linha do gelo.
- Castro-González et al. (2024a), A&A 689, A250: deserto, crista e savana de Netunos.
- Parc et al. (2024), A&A 688, A59: catálogo PlanetS.
- Burt et al. (2025): revisão sobre velocidades radiais precisas (arXiv).
- Santos et al. (2025), The Messenger 194, 21: o PoET.
- Hobson et al. (2026): população de planetas pequenos do WG3 do ESPRESSO (arXiv).

### Trabalhos do próprio grupo que a tese reúne
- Barros et al. (2022), A&A 665, A154: HD 23472 (TOI-174), cinco planetas, dois super-Mercúrios.
- Damasso et al. (2023), A&A 679, A33: TOI-469/HIP 29442, três planetas dos dois lados do vale de raios; Egger et al. (2024), A&A 688, A223: seguimento com o CHEOPS.
- Rodrigues et al. (2025), A&A 695, A237: TOI-512 b.
- Trifonov et al. (2019), A&A 622, L7: b e c de HD 23472 com o HARPS.

### Implicações apontadas pelo autor
- A precisão instrumental deixou de ser o gargalo; o problema é atribuir um sinal ao planeta e não à estrela (p. 40, p. 98).
- Buscas que refinam e mascaram cada trânsito, alvo a alvo, recuperam planetas em sistemas compactos e evitam gastar tempo de espectrógrafo com falsos positivos (p. 59, p. 95).
- Planetas perto do vale de raios têm composição degenerada: a densidade sozinha não basta (p. 95).
- Gêmeo da Terra em torno de estrela como o Sol: ainda fora de alcance; meta mais próxima, planetas rochosos na zona habitável de anãs K (p. 98).

### Próximos passos citados
- PoET (primeira luz em 1º de abril de 2026), para separar o efeito de cada estrutura da superfície solar (p. 96).
- Modelos de atividade ligados à física da superfície, em vez de puramente estatísticos (p. 97).
- PLATO, com idades estelares por asterossismologia (p. 97).
- ANDES no ELT, para velocidades radiais e espectroscopia de transmissão de alvos menores e mais fracos (p. 94, p. 97).
- Medir o ângulo spin–órbita de TOI-512 b com técnicas novas de Rossiter-McLaughlin (p. 93).

### Coerência com outras matérias do Space Today (consultar antes de redigir)
- Mesma edição (22/12): 07-trappist1h-webb-atmosfera, 06-hwo-levantamento-exoterras, 04-niac-observatorio-hibrido-hoee.
- 23/12: 03-webb-compass-hd15337b (TSM, grafia "superterra"); 05-deserto-netuno-20-planetas (deserto de Netunos).
- Anteriores: 15/12, 07-atividade-estelar-hpf; 19/12, 04-cinco-planetas-keck-hires (HD 23472 = TOI-174, Trifonov 2019); 14/12, 07-trappist1-hubble-variabilidade; 07/12, 02-plato-estrategias-observacao; 18/12, 05-plato-rendimento-planetas.
- Grafia: "superterra" e "subnetuno" (alinhar com as matérias irmãs).

---

## 6. Lacunas para o leigo

- **Velocidade radial (FONTE, pp. 6–10).** A estrela e o planeta giram em torno de um centro de massa comum; a estrela balança de leve, aproximando-se e afastando-se de nós. Esse vaivém aparece como deslocamento das linhas do espectro (efeito Doppler). A amplitude do balanço (K) dá a massa mínima do planeta.
- **Efeito Doppler (CONTEXTO).** Luz de uma fonte que se aproxima chega com comprimento de onda mais curto (mais azul); de uma que se afasta, mais longo (mais vermelho). É o mesmo princípio da sirene que muda de tom ao passar.
- **Massa mínima (FONTE, p. 8).** Como não se sabe a inclinação da órbita, a velocidade radial sozinha dá apenas o limite inferior da massa (M sen i). Quando o planeta também transita, a inclinação é conhecida e a massa passa a ser a verdadeira.
- **Trânsito (FONTE, pp. 10–15).** Quando a órbita é vista de perfil, o planeta passa na frente da estrela e bloqueia uma fração da luz. A profundidade da queda dá o raio do planeta em relação ao da estrela. Só uma fração pequena das órbitas está alinhada (0,5% para a Terra).
- **Densidade média (FONTE).** Massa (velocidade radial) dividida pelo volume (trânsito). Indica se o planeta é de rocha, ferro, água ou gás, mas composições diferentes podem dar a mesma densidade.
- **Atividade estelar (FONTE, cap. 2).** Conjunto de fenômenos na superfície da estrela (convecção, manchas, fáculas, oscilações, ciclo magnético) que mudam o brilho e deformam as linhas do espectro, imitando ou escondendo planetas.
- **Granulação e supergranulação (FONTE, p. 44).** A superfície do Sol borbulha em células de gás quente que sobem e frio que desce: grânulos de menos de 2000 km que duram minutos, e supergrânulos de 30 000–35 000 km que duram um a dois dias. Os supergrânulos são os mais difíceis de cancelar com exposições mais longas.
- **Manchas e fáculas (FONTE, pp. 44–46).** Manchas são regiões escuras e mais frias, onde o campo magnético inibe a convecção; fáculas são regiões magnéticas brilhantes. Ao girar com a estrela, elas desequilibram a luz que vem dos lados que se aproximam e se afastam de nós.
- **Modos p (FONTE, p. 47).** Oscilações de pressão da estrela, de poucos minutos; exposições de 15 minutos ou mais as atenuam.
- **Ciclo magnético (FONTE, p. 49).** O Sol alterna máximo e mínimo de manchas a cada ~11 anos; em outras estrelas o ciclo pode criar sinais lentos de vários metros por segundo.
- **Indicadores de atividade (FONTE, pp. 50–52).** Medidas tiradas do próprio espectro que acompanham a atividade, mas não o planeta: emissão do cálcio ionizado (índice S e log R'HK), linha H-alfa, largura (FWHM) e assimetria (BIS) da linha média. Se um sinal aparece neles, provavelmente é da estrela.
- **Periodograma e FAP (FONTE, p. 79).** O periodograma procura repetições numa série de medidas e mostra picos nos períodos mais prováveis. A probabilidade de alarme falso (FAP) diz a chance de um pico daquele tamanho surgir só por acaso.
- **Processo gaussiano (FONTE, pp. 55–57).** Ferramenta estatística que modela variações correlacionadas no tempo sem fórmula fixa, usada para descrever a atividade e separá-la do planeta. O risco é o modelo ser flexível demais e engolir o sinal planetário.
- **TLS e SDE (FONTE, p. 65).** O Transit Least Squares procura quedas periódicas com o formato real de um trânsito; o SDE mede o quanto o pico se destaca do fundo. O FULMAR aceita candidatos com SDE acima de 9.
- **Pipeline (CONTEXTO).** Cadeia automática de programas que transforma dados brutos em resultados. O SPOC é o pipeline oficial do TESS; o FULMAR é o do autor.
- **Correção da curva de luz (detrending) (FONTE, p. 64).** Retirar as variações lentas da estrela antes de procurar os trânsitos, sem deformá-los.
- **ESPRESSO (FONTE, pp. 22–23).** Espectrógrafo do Very Large Telescope, no Chile, feito para medir velocidades radiais com precisão de dezenas de centímetros por segundo; Portugal é parte do consórcio.
- **HARPS e HARPS-N (FONTE, pp. 20–21, 39).** Espectrógrafos de alta precisão em La Silla (Chile) e no Telescopio Nazionale Galileo (Canárias, CONTEXTO); o HARPS-N observa o Sol diariamente por um pequeno telescópio solar.
- **TESS (FONTE, pp. 28–30).** Satélite da NASA, lançado em 2018, que mede o brilho de estrelas próximas em faixas do céu de 27 dias e já produziu milhares de candidatos (TOIs).
- **TOI (FONTE, p. 30).** "TESS Object of Interest": estrela com um candidato a planeta apontado pelo TESS; o número após o ponto distingue candidatos no mesmo sistema (TOI-512.01, TOI-512.02).
- **Superterra e subnetuno (FONTE, pp. 1, 34).** Planetas entre o tamanho da Terra e o de Netuno, sem equivalente no Sistema Solar; as superterras são rochosas, os subnetunos têm envelope de gás ou muita água.
- **Vale de raios (FONTE, pp. 1, 37).** Escassez de planetas com cerca de 1,5–2 raios terrestres, que separa superterras de subnetunos; as explicações incluem perda de atmosfera e diferenças de formação.
- **Deserto de Netunos (FONTE, pp. 36–37).** Falta de planetas do tamanho de Netuno em órbitas de poucos dias; na borda há um acúmulo chamado de "crista".
- **Super-Mercúrio (FONTE, pp. 34, 69).** Planeta rochoso muito denso, com núcleo de ferro grande, como Mercúrio.
- **Insolação e temperatura de equilíbrio (FONTE, p. 16).** Insolação é a radiação que o planeta recebe, em múltiplos da que a Terra recebe; temperatura de equilíbrio é a que ele teria só aquecido pela estrela, sem efeito estufa.
- **TSM e ESM (FONTE, p. 92).** Métricas que estimam o sinal esperado ao observar a atmosfera de um planeta com o JWST, em transmissão (TSM) ou em emissão térmica (ESM). Valores baixos significam observação difícil.
- **Efeito Rossiter-McLaughlin (FONTE, p. 93; CONTEXTO na explicação).** Durante o trânsito, o planeta cobre ora o lado da estrela que se aproxima, ora o que se afasta, e distorce a velocidade radial; isso revela se a órbita está alinhada com a rotação da estrela.
- **Imagem speckle (FONTE, p. 78; CONTEXTO na explicação).** Série de exposições muito curtas que "congela" a turbulência do ar e permite ver companheiras próximas; serve para descartar estrelas vizinhas que imitariam ou diluiriam o trânsito.
- **Binária eclipsante (CONTEXTO).** Par de estrelas que se eclipsam; quando misturado à luz de outra estrela, pode imitar o trânsito de um planeta.
- **Escurecimento de limbo (FONTE, p. 15).** A borda do disco de uma estrela parece mais escura que o centro, o que arredonda o fundo da curva de trânsito.
- **Parâmetro de impacto (FONTE, p. 13).** Distância do trajeto do planeta ao centro do disco estelar, em unidades do raio da estrela: 0 é passagem pelo centro, perto de 1 é rasante.
- **Anã K (FONTE, p. 98).** Estrela um pouco menor e mais fria que o Sol; o autor as considera calmas, parecidas com o Sol e brilhantes, bons alvos para planetas rochosos temperados.
- **PoET (FONTE, p. 96).** Telescópio solar em Paranal que manda luz do Sol para o ESPRESSO, observando regiões do disco solar e o disco inteiro ao mesmo tempo; primeira luz em 1º de abril de 2026.
- **PLATO (FONTE, p. 97).** Missão espacial europeia que vai medir trânsitos em estrelas brilhantes e, pela asterossismologia, as idades delas (lançamento não citado na tese).
- **ANDES e ELT (FONTE, p. 97).** Espectrógrafo planejado para o Extremely Large Telescope do ESO; ampliará velocidades radiais e espectroscopia de atmosferas para alvos menores e mais fracos (datas não citadas; não confirmado).

---

## 7. Analogias e cenas de abertura

### Analogias
1. **O sussurro na feira.** Medir o balanço de 9 centímetros por segundo que uma Terra imprime no Sol, enquanto a superfície da estrela varia vários metros por segundo, é como tentar ouvir um sussurro numa feira barulhenta: o microfone já é bom o bastante; o problema é o barulho de fundo, que vem da própria estrela.
2. **A panela fervendo.** A superfície do Sol borbulha como uma panela de água fervendo: bolhas pequenas que duram minutos (grânulos) e correntes maiores que duram um ou dois dias (supergrânulos). Cada bolha que sobe ou desce mexe um pouco na luz, e o planeta precisa ser separado desse borbulhar.
3. **Caminhar devagar.** TOI-512 b balança sua estrela a cerca de 1,5 metro por segundo, pouco mais que o passo de uma pessoa caminhando, e a estrela está a 67 parsecs (cerca de 219 anos-luz, conversão própria). O ESPRESSO mede esse vaivém com incerteza típica de 35 centímetros por segundo por medida.

### Cenas de abertura (ancoradas na fonte)
1. **A cúpula de 51 Pegasi.** Uma noite no Observatório da Alta Provença, na França: a cúpula do telescópio T193, com a fenda aberta, e no céu a posição marcada de 51 Pegasi, a estrela do primeiro planeta descoberto em torno de um sol, em 1995. A foto é do próprio autor e, segundo a tese, foi destaque da Astronomy Picture of the Day em 10 de outubro de 2025. Trinta anos depois, os espectrógrafos medem centímetros por segundo, e o gêmeo da Terra continua sem aparecer.
2. **O Sol entra no ESPRESSO.** Em 1º de abril de 2026, em Paranal, no Chile, um pequeno telescópio solar, o PoET, mandou pela primeira vez a luz do Sol para o ESPRESSO, o espectrógrafo que mede o balanço de estrelas distantes. A ideia é estudar regiões do disco solar uma a uma e aprender a reconhecer, em outras estrelas, o que é planeta e o que é estrela.
3. **Um pássaro marinho e um planeta perdido.** O autor batizou seu programa de busca de trânsitos de FULMAR, "like the seabird". Ao reprocessar os dados do TESS sobre a estrela HD 23472, a cerca de 9,7 de magnitude, o programa achou cinco planetas, um deles, de 7,9 dias, que escapara ao processamento oficial; o autor suspeita que por causa da máscara fixa do pipeline e da proximidade, quase em ressonância 2:1, com o planeta vizinho. Variante: as 37 noites de ESPRESSO sobre TOI-512 entre setembro de 2021 e abril de 2022, que transformaram um ponto de luz numa superterra de 3,6 massas terrestres.


---

## 8. Inventário visual

São 46 figuras numeradas no PDF (18 no capítulo 1, 10 no 2, 7 no 3 e 11 no 4), sem figuras em apêndice; a capa não conta. Todas foram extraídas, na ordem do PDF, como fig01 a fig46. Página: numeração impressa da tese e página do PDF. Legenda original copiada do PDF; acentos de nomes próprios corrigidos onde a extração os quebrou. Origem: 33 do autor (incluindo cinco fotos dele e uma com dados de Hathaway et al. 2025), 6 adaptadas de outros trabalhos e 7 reproduzidas de terceiros.

- **fig01 · Figure 1.1** (p. 4; PDF 22; foto do autor). Figure 1.1: Dome of the T193 telescope of Observatoire de Haute-Provence, used for the detection of 51 Peg b. Picture: José Rodrigues. Astronomy Picture of the Day on October 10th, 2025.
- **fig02 · Figure 1.2** (p. 6; PDF 24; do autor). Figure 1.2: Confirmed exoplanet detections over the years, by detection method from the NASA Exoplanet Archive.
- **fig03 · Figure 1.3** (p. 7; PDF 25; do autor). Figure 1.3: Illustration of the Doppler shift of a stellar spectrum. The spectrum is redshifted when the star (orange circle) moves away from the observer, and blueshifted when it moves towards the observer, located in your position.
- **fig04 · Figure 1.4** (p. 8; PDF 26; adaptada pelo autor). Figure 1.4: Representation of orbital elements describing the star’s orbit around the system’s center of mass (CM). The radial velocity (vr) corresponds to the star’s velocity ˙r1 projected along the line of sight. The inclination of the orbit is i, the longitude of the periastron is ω and the true anomaly is f. Adapted from Murray & Correia (2010)
- **fig05 · Figure 1.5** (p. 11; PDF 29; reproduzida de terceiros). Figure 1.5: Illustration of a transit, showing the four contact points discussed in Sect. 1.2.2.2. From Winn (2010).
- **fig06 · Figure 1.6** (p. 12; PDF 30; do autor). Figure 1.6: Geometry of a transit, showing the conditions for a full and grazing transit.
- **fig07 · Figure 1.7** (p. 14; PDF 32; do autor). Figure 1.7: Simulated transits for a uniform and a quadratic limb darkened source (Mandel & Agol 2002). Implemented through Pytransit (Parviainen 2015) .
- **fig08 · Figure 1.8** (p. 17; PDF 35; do autor). Figure 1.8: M −R diagram for planets with precise mass and radius measurements from the PlanetS catalogue (Otegi et al. 2020; Parc et al. 2024). Overplotted composition models are from (Zeng et al. 2016) and (Zeng et al. 2019) .
- **fig09 · Figure 1.9** (p. 19; PDF 37; do autor). Figure 1.9: Timeline of key photometric missions (top) and european radial velocity spectrographs (bottom) used in exoplanet detection. Future is in dashed lines.
- **fig10 · Figure 1.10** (p. 21; PDF 39; foto do autor). Figure 1.10: Left: New Technology Telescope. Right: ESO 3.6-meter telescope, home of the exoplanet hunting HARPS and NIRPS spectrographs. Picture: José Rodrigues. Astronomy Picture of the Day on December 1st, 2023.
- **fig11 · Figure 1.11** (p. 27; PDF 45; foto do autor). Figure 1.11: The Kepler field lies at the border between Cygnus and Lyra. White lines represent the borders of the CCDs. Picture: José Rodrigues.
- **fig12 · Figure 1.12** (p. 28; PDF 46; reproduzida de terceiros). Figure 1.12: K2 fields of view for all 20 campaigns. Image from https://archive.stsci.edu/k2/ffi_display.php
- **fig13 · Figure 1.13** (p. 29; PDF 47; reproduzida de terceiros). Figure 1.13: Left. Field of view of the four TESS cameras. Middle. TESS sectors projected onto the celestial sphere, 13 per hemisphere. Right. Duration of observations on the celestial sphere in one cycle, accounting for overlaps between sectors. The the ecliptic poles (dashed black circle) are a continuous viewing zone which JWST will be able to observe at any time From Ricker et al. (2015)
- **fig14 · Figure 1.14** (p. 31; PDF 49; adaptada pelo autor). Figure 1.14: Mass-radius diagram of known exoplanets, with planets having the most precise parameter measurements shown in dark green. Adapted from Parc et al. (2024).
- **fig15 · Figure 1.15** (p. 35; PDF 53; do autor). Figure 1.15: M–R diagram of small planets, showing different interior structure models (Zeng et al. 2016; Zeng et al. 2019; Turbet et al. 2020)
- **fig16 · Figure 1.16** (p. 37; PDF 55; adaptada pelo autor). Figure 1.16: Planet radius as a function of orbital period for all known exoplanets. Adapted from Castro-González et al. (2024a)
- **fig17 · Figure 1.17** (p. 38; PDF 56; adaptada pelo autor). Figure 1.17: The distribution of close-in planet sizes for FGK stars observed by Kepler. The solid line shows the number of planets per star with orbital periods less than 100 days as a function of planet size. Adapted from Fulton & Petigura (2018)
- **fig18 · Figure 1.18** (p. 39; PDF 57; adaptada pelo autor). Figure 1.18: Radial velocity time series of the Sun (green points) obtained with the HARPS-N solar telescope (Dumusque et al. 2021), compared with the expected signature of an Earth-like planet orbiting a Sun-like star (red curve). Adapted from Santos et al. (2025).
- **fig19 · Figure 2.1** (p. 41; PDF 59; do autor). Figure 2.1: Rv semiamplitude as a function of discovery year for exoplanets discovered by the transit method (green) or RV (orange). The 9 cm s−1 threshold corresponds to an Earth-analogue. Data from the NASA Exoplanet Archive.
- **fig20 · Figure 2.2** (p. 42; PDF 60; foto do autor). Figure 2.2: Hα image of the Sun showing active regions, spots, and eruptions. Picture: José Rodrigues
- **fig21 · Figure 2.3** (p. 44; PDF 62; foto do autor). Figure 2.3: White light image of AR4420. Picture: José Rodrigues.
- **fig22 · Figure 2.4** (p. 45; PDF 63; reproduzida de terceiros). Figure 2.4: “Phase-folded EulerCam light curves of TOI-3884 b. Top panels: normalised flux corrected for instrumental systematics. The best-fit PyTranSpot models, obtained using the second approach (i.e. spin-spot misalignment), are overlaid. Lower panels: model residuals.” Caption and figure from Chakraborty et al. (2025).
- **fig23 · Figure 2.5** (p. 46; PDF 64; reproduzida de terceiros). Figure 2.5: “RV modulations due to one spot as a function of time (expressed in rotational period unit). At t = 0, the dark spot of 1% of the visible stellar surface is in front of the line of sight. The shape of the signal changes with the inclination i of the star and the latitude lat of the spot, labelled in the top left of each panel”. From Boisse et al. (2011).
- **fig24 · Figure 2.6** (p. 47; PDF 65; reproduzida de terceiros). Figure 2.6: “Summary of the approximate timescales and RV semi-amplitudes of the stellar phenomena that most directly impact EPRV science efforts for a Sun-like star, with the RV semi-amplitudes of Earth, Jupiter, and 51 Peg b for reference. These phenomena span timescales from minutes to decades and RV semi-amplitudes of cm s−1 to dozens of m s−1. The background grayscale image represents the solar power spectrum density from (Al Moulla et al. 2023) with fitted contributions for the different stellar phenomena as colored dashed lines. Adapted from (Al Moulla et al. 2023) and a figure concept from Ryan Rubenzahl.” Figure and caption adapted from Burt et al. (2025).
- **fig25 · Figure 2.7** (p. 48; PDF 66; do autor). Figure 2.7: PDCSAP lightcurve of TOI-119 showing rotation-modulated variablity.
- **fig26 · Figure 2.8** (p. 49; PDF 67; do autor, com dados de terceiros). Figure 2.8: Solar butterfly diagram (top) and average daily sunspot area (bottom) from 1874 to present, based on the combined RGO/USAF/NOAA dataset (Hathaway et al. 2025). The butterfly diagram, first created by astronomer Edward Walter Maunder (1904), shows the distribution of sunspot area as a function of heliographic latitude and time. Each solar cycle begins with spots emerging at mid-latitudes and drifting equatorward as the cycle progresses. Solar cycle numbers are indicated in grey.
- **fig27 · Figure 2.9** (p. 51; PDF 69; adaptada pelo autor). Figure 2.9: Ca II K line (left) and Ca II H line (right) of τ Ceti. Adapted from Gomes da Silva et al. (2011)
- **fig28 · Figure 2.10** (p. 52; PDF 70; do autor). Figure 2.10: Schematic CCF showing the exaggerated contributions from the blueshifted hot granules and the redshifted cool intergranular lanes. The resulting combined profile displays a characteristic C-shaped bisector. The contrast and full width at half maximum (FWHM) are indicated.
- **fig29 · Figure 3.1** (p. 61; PDF 79; do autor). Figure 3.1: FULMAR workflow overview
- **fig30 · Figure 3.2** (p. 65; PDF 83; reproduzida de terceiros). Figure 3.2: “Left panel: transit light curves for all 2346 transiting Kepler planets from the Exoplanet Orbit Database (as of 1 November 2018) with Rp/Rs < 0.05 ∼ 5.4 R⊕/R (black lines, one per planet). The default template for TLS is shown with a red dashed line and the optional grazing planet template is shown with a black dotted line. The best-fitting box is shown as a light blue solid line for comparison. Right panel, gray histogram: reduced χ2 residuals between the TLS default (median) transit template and the real transit light curves in the left panel. Open histogram: reduced χ2 residuals between the box and the real transit light curves. The separation between the two histograms confirms that the TLS default transit template is a substantially better match to the observations than a box in > 99% of the cases”. From Hippke & Heller (2019)
- **fig31 · Figure 3.3** (p. 66; PDF 84; do autor). Figure 3.3: Auto-generated phase-folded transit plot of the first detection in the TOI-119 system.
- **fig32 · Figure 3.4** (p. 70; PDF 88; do autor). Figure 3.4: SDE periodograms from the iterative TLS transit search on HD 23472, shown after masking each previously detected transit. Panels 1–5 correspond to the five detected planets in detection order (b, c, e, f, d); the final panel shows the first non-detection, rejected based on insufficient signal-to-noise (SNR = 2.5) at P = 34.863 days. The period axis is cut at 42 days as all detected signals have P < 40 days.
- **fig33 · Figure 3.5** (p. 70; PDF 88; do autor). Figure 3.5: Phase-folded transits of the five planets in the HD 23472 system, from left to right: HD 23472b, HD 23472c, HD 23472d, HD 23472e, and HD 23472f. Grey points show the 2-minute cadence TESS photometry, orange points show the data binned to 25 phase bins, the green line shows the best-fit PyTransit model.
- **fig34 · Figure 3.6** (p. 73; PDF 91; do autor). Figure 3.6: Raw TESS PDCSAP Lightcurve of TOI-469 in S6 and S33, with 2 minute data shown in light gray and 1.3-day binned data shown in green. The GP model used to detrend the stellar activity is shown in dark gray.
- **fig35 · Figure 3.7** (p. 73; PDF 91; do autor). Figure 3.7: Iterative TLS periodograms of the detrended TESS light curve for the three planets. The green dashed lines correspond to the harmonics of the orbital periods.
- **fig36 · Figure 4.1** (p. 77; PDF 95; do autor). Figure 4.1: TESS Target Pixel File for sector 6, produced with tpfplotter (Aller et al. 2020). Orange squares mark the aperture mask used to extract the light curve. Sources cross-matched with the Gaia DR3 catalogue are shown as red circles, scaled by their magnitude relative to TOI-512. The pixel scale is 21′′ pixel−1.
- **fig37 · Figure 4.2** (p. 78; PDF 96; do autor). Figure 4.2: Speckle imaging of TOI-512 obtained with SOAR on 18 May 2019 in the Cousins I-band. The curve shows the 5σ contrast limit as a function of angular separation. No companion is detected within 3′′ of the target. The absence of a nearby source rules out blended eclipsing binaries as the origin of the transit and confirms that the TESS photometry is not significantly diluted.
- **fig38 · Figure 4.3** (p. 80; PDF 98; do autor). Figure 4.3: Left panel: Timeseries of the RV observations and spectroscopic activity indicators presented in Sec.4.2.3. Right panel: GLS periodograms of the RV and activity indicators’ timeseries. Horizontal lines represent the 0.1%, 1% and 10% False-Alarm Probability (FAP) derived following Baluev (2008). The green dashed vertical line represents the period of TOI-512b. The orange dotted vertical line represents the stellar rotational period from Suárez Mascareño et al. (2015)
- **fig39 · Figure 4.4** (p. 83; PDF 101; do autor). Figure 4.4: Top panel: Timeseries of ESPRESSO RV observations of TOI-512. The green solid line and overlay display the best-fit RV component of the joint model presented in this study (cf. Sect. 4.3.4) with its relative 1-σ uncertainty. The grey dashed line represents the best-fit linear trend. Lower panel: RV residuals
- **fig40 · Figure 4.5** (p. 83; PDF 101; do autor). Figure 4.5: Top panel: GLS periodogram of the RV time series. Bottom panel: GLS periodogram of the RV residuals. The green dashed vertical line represents the period of TOI-512b. Horizontal lines represent the 0.1%, 1% and 10% False-Alarm Probability
- **fig41 · Figure 4.6** (p. 86; PDF 104; do autor). Figure 4.6: Posterior distribution for fitted parameters from the joint fit of TOI-512 b
- **fig42 · Figure 4.7** (p. 87; PDF 105; do autor). Figure 4.7: Top: Phase-folded TESS light curve of TOI-512 at the period P = 7.18886 days. Black dots represent TESS 2-min cadence data. For clarity, we plot the binned light curve in big orange dots. The solid green line and overlay correspond to our best-fit solution and its relative 1−σ uncertainty.
- **fig43 · Figure 4.8** (p. 88; PDF 106; do autor). Figure 4.8: Top: Phase-folded ESPRESSO observations of TOI-512 at the period P = 7.18886 days. The solid green line and overlay correspond to our best-fit solution and its relative 1−σ uncertainty. Bottom: The residuals of the best model.
- **fig44 · Figure 4.9** (p. 89; PDF 107; do autor). Figure 4.9: Mass-radius diagram for planets with mass < 30 M⊕ and radius < 2.5 R⊕ from the exoplanet.eu archive (Schneider et al. 2011), restricted to a fractional precision better than 20% in mass and 10% in radius. TOI-512b is the green pentagon. Solid composition tracks are from Zeng et al. (2016) and the steam-atmosphere models from Turbet et al. (2020). The diagram was produced with mr-plotter https://github.com/castro-gzlz/mr-plotter.
- **fig45 · Figure 4.10** (p. 90; PDF 108; do autor). Figure 4.10: Radius-instellation diagram for known planets from the exoplanet.eu archive (Schneider et al. 2011). Grey dots show planets with known radius and instellation; TOI-512b is the green diamond. Its radius and instellation place it among the rocky super-Earths below the radius valley.
- **fig46 · Figure 4.11** (p. 91; PDF 109; do autor). Figure 4.11: Corner plot of the derived internal structure parameters of TOI-512b.

Observações sobre as figuras:
- As legendas de Chakraborty et al. (2025), Boisse et al. (2011), Burt et al. (2025) e Hippke & Heller (2019) são citações literais dos artigos originais, entre aspas no PDF; não atribuí-las ao autor da tese.
- A imagem speckle de TOI-512 usa dados obtidos e analisados por C. Ziegler; o gráfico do modelo interno vem do modelo de Jeanne Davoult. Crédito padrão da tese, com a menção na legenda.
- O gráfico da contagem de exoplanetas traz o carimbo "exoplanetarchive.ipac.caltech.edu, 2026-01-08".
- O histograma de Fulton & Petigura tem leves artefatos no alto, que já estão na imagem embutida no PDF.
- No trânsito de TOI-512 b visto pelo TESS, os números dos eixos se sobrepõem na junção dos dois painéis; está assim no original.
- Os rótulos de SDE do gráfico das três buscas em TOI-469 (26,92, 9,10 e 7,23) não coincidem com os valores do texto (ver seção 4).
- O post do Astrobiology.com reproduz três figuras da tese (cobertura do TESS, foto do campo do Kepler e escalas de tempo da atividade); as versões usadas aqui saem do PDF da tese.
