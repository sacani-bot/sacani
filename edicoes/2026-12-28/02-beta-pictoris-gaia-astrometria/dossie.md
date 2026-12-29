# Dossiê — Gaia time-series astrometry of the Beta Pictoris system

Fonte principal: Klaudia P. Jaworska, H. Jens Hoeijmakers, David Hobbs, Philipp Siebold, Adrien Simonnin, Aline Novais, Brian Thorsbro e Anders Johansen, "Gaia time-series astrometry of the Beta Pictoris system". arXiv:2612.31651v1 [astro-ph.EP], enviado em 18 de dezembro de 2026 (21:10:42 UTC) por Klaudia Jaworska; DOI do arXiv 10.48550/arXiv.2612.31651 ("pending registration" na página do arXiv); 27 páginas no PDF; 25 figuras (6 no corpo e 19 nos apêndices A a D); 8 tabelas (1, 2 e 3 no corpo; B1 a B4 e E1 nos apêndices).

Estágio: o campo Comments do arXiv diz "Submitted to MNRAS on December 18, 2026". É um preprint SUBMETIDO à Monthly Notices of the Royal Astronomical Society, ainda sem revisão por pares. Não está aceito nem publicado. O cabeçalho do PDF ("MNRAS 000, 1–25 (2026)", "Accepted XXX. Received YYY; in original form ZZZ") é o modelo da revista, não registro de aceite.

Licença da versão do arXiv: CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/). Figuras só inteiras, sem separar painéis nem retocar.

Post de origem: Astrobiology.com, 28 de dezembro de 2026, que reproduz o resumo do arXiv e é assinado por Keith Cowing. A imagem de destaque do post é uma cópia da Figure 2 do artigo (não é imagem nova nem ilustração).

Autores e afiliações (p. 1): Jaworska (1, autora de correspondência), Hoeijmakers (1, também correspondência), Hobbs (1), Siebold (1, 2), Simonnin (1), Novais (1), Thorsbro (1, 3), Johansen (1, 4). 1 = Lund Observatory, Division of Astrophysics, Department of Physics, Lund University (Suécia); 2 = Universität Bonn, Argelander-Institut für Astronomie (Alemanha); 3 = Université Côte d'Azur, Observatoire de la Côte d'Azur, Laboratoire Lagrange, CNRS, Nice (França); 4 = Center for Star and Planet Formation, Globe Institute, University of Copenhagen (Dinamarca). Afiliação não é formação: o artigo não diz cargos nem titulação.

## 1. Fato central

Uma equipe de oito pesquisadores liderada pelo Observatório de Lund, na Suécia, combinou as séries temporais de posições da estrela beta Pictoris medidas pelo satélite Gaia, da ESA (catálogo DR4), com as posições antigas do satélite Hipparcos, com imagens diretas dos planetas e com 22 anos de velocidades radiais do espectrógrafo HARPS (2003 a 2025), reprocessadas do zero, e mediu a massa do planeta gigante beta Pictoris b em 12,59 (+0,53/−0,51) massas de Júpiter, muito mais precisa que as estimativas anteriores, de 8 a 12 massas de Júpiter, e perto do limite de queima de deutério (cerca de 13 massas de Júpiter), que separa, por convenção, planetas de anãs marrons; o trabalho também acha a órbita de beta Pictoris c um pouco mais excêntrica (e = 0,450) do que se pensava, o que pesa nos modelos dos exocometas do sistema, e dá uma primeira estimativa dinâmica, ainda marginal, da massa do recém-descoberto planeta d (1,7 +0,9/−0,6 massa de Júpiter). É preprint submetido à MNRAS, sem revisão por pares.

## 2. Inventário de dados (na ordem do artigo)

### Resumo (p. 1)
- "Gaia Data Release 4 enables the detection of nearby exoplanets through their stars' reflex motion with unprecedented precision and on an unprecedented scale."
- Dados combinados: astrometria em série temporal do Gaia DR4, imagens de alto contraste (HCI) já publicadas, velocidades radiais (RV) e astrometria do Hipparcos. Objetivo: refinar as órbitas dos dois gigantes internos (b e c) e obter massas dinâmicas dos planetas e da estrela.
- Métodos de RV: método do interespectro de Fourier ("previously developed for fast-rotators and early-type stars") e processo gaussiano (GP) para corrigir as pulsações delta Scuti.
- Avaliam o efeito de incluir o Hipparcos e as incertezas sistemáticas das escolhas de parâmetros do método de RV e da calibração Hipparcos-Gaia.
- Hipparcos "meaningfully narrows the uncertainty on the mass of planet b".
- Massa de b: 12,59 (+0,53/−0,51) MJup; "substantial probability that β Pic b exceeds the deuterium-burning limit".
- Excentricidade de c: 0,450 (+0,055/−0,061), "marginally higher than previously reported with implications for the dynamical evolution of exocomets".
- Planeta d ajustado como terceiro companheiro: "first dynamical estimate of its mass", 1,7 (+0,9/−0,6) MJup; muda a massa de b em menos de 0,2 MJup; "This detection is marginally significant and reliant on the extended baseline offered by Hipparcos."
- Frase final: "Our results demonstrate that giant planet formation processes around A-type stars can produce objects with masses at or above the deuterium-burning limit."
- Palavras-chave: astrometry; planets and satellites: individual: β Pictoris; planets and satellites: fundamental parameters.

### 1. Introdução (p. 1–2)
- Gaia DR3 provou que o Gaia detecta o movimento orbital projetado de estrelas causado por gigantes (Gaia Collaboration et al. 2023b); descobertas de Gaia-3b (Sozzetti et al. 2023; Fitzmaurice et al. 2026) e Gaia-4b (Stefánsson et al. 2025) (p. 1).
- DR3 dava soluções orbitais de melhor ajuste e ruído astrométrico residual; o DR4 permite examinar diretamente as séries temporais de astrometria (p. 1).
- Astrometria + RV dá vínculos muito mais fortes (Winn 2022); para planetas de RV, a astrometria resolve a inclinação e quebra a degenerescência de m sin i; combinação usada pela primeira vez numa massa de exoplaneta por Benedict et al. (2002) (p. 1).
- Medir a massa pelo movimento reflexo exige supor a massa da estrela (Andrews et al. 2019); a posição relativa do planeta por HCI dá a separação real, permite resolver a terceira lei de Kepler e produz massa dinâmica da estrela e dos planetas (Brandt et al. 2019; Rickman et al. 2022). Técnica bem estabelecida em estrelas binárias (Strand 1951; Morbey 1975; Irwin et al. 1992) (p. 1).
- β Pic: brilhante (Vmag = 3,86, Ducati 2002), tipo A6V (Gray et al. 2006), a "just 19.50 ± 0.022 pc" (Gaia Collaboration et al. 2026a) (p. 1). [Precisão do número copiada como está.]
- Disco de detritos visto de perfil, detectado pelo excesso infravermelho do IRAS (Aumann 1985); depois imageado diretamente (Smith & Terrile 1984); a deformação (warp) do disco (Burrows et al. 1995) levou à previsão de pelo menos um planeta gigante (Mouillet et al. 1997) "a decade before the discovery of β Pic b" (p. 2).
- β Pic b descoberto por HCI com o instrumento NACO, no Very Large Telescope (Lagrange et al. 2009; 2010); massa e órbita vinculadas por análises conjuntas de RV e imagens (Lagrange et al. 2019; Nielsen et al. 2020; Lagrange et al. 2020; Vandal et al. 2020; Nowak et al. 2020; GRAVITY Collaboration 2020; Brandt et al. 2021; Lacour et al. 2021; Feng et al. 2022) (p. 2).
- "It is a long-period giant planet, however its mass has not been consistently determined." Estimativas de "∼ 8 MJup, to as big as ∼ 12 MJup"; Lagrange et al. (2020): priors diferentes dão massas diferentes; Feng et al. (2022): grande diferença conforme o método da massa estelar (p. 2).
- β Pic c revelado por RV (Lagrange et al. 2019), confirmado por imagem interferométrica (Nowak et al. 2020): e = 0,37 ± 0,12, semieixo 2,72 ± 0,02 UA, período 1246 ± 13 dias "(3.448 ± 0.038) years" (Nowak et al. 2020). [Ver inconsistência 9.5.] Massa de c "consistently been measured to lie around ∼ 9 MJup", com dispersão (p. 2).
- Primeira astrometria em série temporal de b: Snellen & Brown (2018), com Hipparcos + base Hipparcos–Gaia DR2: período > 22,2 anos e massa 11 ± 2 MJup; refinamentos depois (Feng et al. 2022) (p. 2).
- Terceiro planeta, exterior a b, descoberto com VLT/ERIS e VLT/SPHERE (Sutlieff et al. 2026) e JWST/NIRSpec (Gibbs et al. 2026). Temperatura mais baixa sugere massa bem menor que b e c; planeta e órbita "remain poorly constrained"; período estimado 91 (+18/−27) anos (Sutlieff et al. 2026), o que deixa o DR4 "largely insensitive" a ele (p. 2). [O artigo não dá a data da descoberta de d.]
- Exocometas: absorções variáveis e deslocadas por Doppler (Ferlet et al. 1987), sobretudo no dubleto K e H do cálcio ionizado (Kiefer et al. 2014), também em ferro, alumínio, carbono e sódio (Hoeijmakers et al. 2025) "among other species"; "thousands of spectroscopic exocomet observations"; duas populações (Kiefer et al. 2014); trânsitos fotométricos (Zieba et al. 2019). Simulações dinâmicas (Rodet & Lai 2024; Beust et al. 2024; Jaworska & Hoeijmakers 2026; Torres et al. 2026) concluem que os planetas espalham planetesimais em direção à estrela; dependem das massas e órbitas dos planetas e da massa da estrela (p. 2).
- RV dificultada pela rotação, v sin i ≈ 124 km/s, e por pulsações delta Scuti que deformam as linhas em escalas de ≲ 1 hora (Koen et al. 2003) (p. 2).
- Nova série de RV de mais de duas décadas com o HARPS, seguindo Lagrange et al. (2019). Escolhas do método de extração podem causar desvios de ∼ 50 m/s (Lagrange et al. 2019). Softwares: Numpy, Astropy, Scipy (p. 2).

### 2.1 Astrometria em série temporal (p. 2–3)
- Precisão do Gaia piora para estrelas mais brilhantes que o limite G ≤ 5,7 mag do projeto (Gaia Collaboration 2016), por limitações de calibração (Lindegren et al. 2018; Kiefer et al. 2021). β Pic tem G ∼ 3,82 mag (Gaia Collaboration 2023a), perto do limite brilhante de astrometria confiável, com incerteza bem maior (p. 2).
- Sahlmann et al. (2026) recuperaram a órbita de c no DR4, "proving that DR4 data is sensitive to the reflex motion of β Pictoris" (p. 2).
- Identificador no DR4: 4792774797545800832 (p. 2).
- O Gaia mede ângulos unidimensionais ao longo da varredura (AL) a cada trânsito; equação (1): AL_i = ΔRA*_i sin ψ_i + ΔDec_i cos ψ_i. A componente perpendicular (AC) não sai só do Gaia; o movimento bidimensional é resolvido porque cada fonte é vista com muitos ângulos de varredura (p. 3).
- Fig. 1: movimento próprio + paralaxe; resíduo com os dois planetas; o sinal de b parece com o de b + c porque os sinais se sobrepõem, consequência da geometria de perfil; a curvatura de c aparece na borda inferior direita do sinal combinado (p. 3).
- Dados de HCI: Nielsen et al. (2020, Tabela 1) e Lacour et al. (2021, Tabela 1). Software: ExoPlanetLab (Hobbs 2026), feito para séries astrométricas do Gaia. Planeta d: seis medidas de astrometria relativa (Tabela 1 de Sutlieff et al. 2026); não usam as duas posições JWST/NIRSpec de Gibbs et al. (2026), cujo ângulo de posição difere 2,7σ da medida VLT/ERIS contemporânea (p. 3).
- Hipparcos: dados intermediários (IAD) da nova redução de 2007 (van Leeuwen 2007), do arquivo da ESA, com a ferramenta Java Hipparcos-2. Base astrométrica passa de 5,5 anos para 26,25 anos. Diferenças sistemáticas entre Gaia e Hipparcos "for DR4 these have not yet been calibrated" (calibradas antes para o DR3: Brandt 2021; Brandt et al. 2023). O ExoPlanetLab descarta registros rejeitados, desfaz a reescala de incertezas do catálogo e remove órbitas com registros duplicados; posição, paralaxe e movimento próprio propagados de J2017.5 para J1991.25; resíduos seguem distribuição t de Student com escala e graus de liberdade livres. Referencial do Hipparcos alinhado ao ICRS só a 0,6 mas em J1991.25 e 0,25 mas/ano de rotação por eixo (Kovalevsky et al. 1997): ajustam deslocamento e rotação com priors gaussianos dessas larguras e marginalizam (p. 3).

### 2.2 Velocidades radiais (p. 3–5)
- Arquivo do ESO: 9358 exposições científicas de β Pic com o HARPS, de 28 de outubro de 2003 a 11 de outubro de 2025. Lagrange et al. (2020) analisaram a maioria, sem os dados anteriores a 2008. 225 espectros novos em 2024 e 2025. Antes de 2008 e depois de 2020: "a full additional orbit of β Pic c and a quarter of the orbit of β Pic b" desde Lagrange et al. (2020). Decidiram fazer análise nova e independente (p. 3).
- A correlação cruzada com máscaras do pipeline (DRS) não é confiável em estrelas quentes de rotação rápida. Lagrange et al. usaram "template matching in Fourier space" formalizado por Chelli (2000), em código proprietário de Galland et al. (2005). "To our knowledge, this method has not been independently reproduced for the observations of β Pictoris." (p. 4)
- Pulsações delta Scuti enviesam as RV "by hundreds of m/s". Lagrange et al. (2019) modelaram com senoides em sequências de 1,5 a 2 horas, agrupando observações separadas por até 8 dias: 28 épocas. Vandal et al. (2020) aplicaram GP e acrescentaram 8 grupos de 2003 a 2008. Lagrange et al. (2020): mais de 1900 medidas em 4 épocas novas, sem os grupos anteriores a 2008. Os 225 espectros de 2024–2025 nunca analisados com o restante (p. 4).
- Rejeitados 203 espectros de má qualidade ou atribuídos erradamente a β Pic. DRS versão 3.5 antes da atualização do enlace de fibra de junho de 2015 (Lo Curto et al. 2015) e 3.8 depois; essa atualização não enviesa as RV em mais de 10–20 m/s (Lagrange et al. 2019). Correção baricêntrica; sem correção telúrica (descartam ordens contaminadas) (p. 4).
- Nota de rodapé 2: lista de 41 programas do ESO (contagem da reportagem) (de 60.A-9036(A) a 192.C-0224(G)); DOI do arquivo: 10.18727/archive/33 (p. 4).
- Método do interespectro: modelo médio de todos os espectros; correlação no espaço de Fourier; rejeição de modos fora da escala das linhas; minimização da defasagem complexa (teorema do deslocamento de Fourier). Tukey com parâmetro α. Parâmetros adotados: kmin = 200 km/s, kmax = 750 km/s e α = 0,5 (p. 4).
- Grupo nº 15 (MJD 55170): diferença de 20,3 m/s para a média de Vandal et al. (esperada, por causa do modelo diferente); incerteza ≈ ±20,4 m/s contra ≈ 21,7 m/s de Vandal; incertezas formais devem subestimar a real; termo de jitter livre somado em quadratura; amplitude pico a vale das pulsações "nearly exactly matches" a de Vandal; mudanças em kmin, kmax e α deslocam a média do grupo em ∼ 10 m/s (p. 4–5).
- Fig. 2: velocidade do grupo 41,5 (+20,0/−20,7) m/s (p. 5).
- Correção de pulsações (2.2.3): GP de Vandal et al. treinado em fotometria de 2017 do telescópio ASTEP400 na estação Concordia, Antártida (Daban et al. 2010; Mékarnia et al. 2017). Reconstrução: mesma fotometria (Kenworthy et al. 2021), dois componentes de oscilador harmônico amortecido (SHO), hiperparâmetros "nearly identical" aos de Vandal; KDE 2D de Q e ω0 como prior; mesmas épocas de Vandal (Tabela B1) + "over 25 groups of our own" (Tabela B2) (p. 5).

### Tabela 1 — priors (p. 5)
- P: logU(1, 10958) dias; P_HIP: logU(1, 21985) dias; e: U(10⁻⁴, 1 − 10⁻⁴); T0: U(−11930, 11873) dias; T0,HIP: U(−22957, 22901) dias; constantes de Thiele–Innes A, B, F, G: isotrópicas (uniforme em cos i em (−1, 1), em Ω e ω em (0, 360°), log-uniforme em a0 acima de 0,001 mas, truncadas em |A|, |B|, |F|, |G| < 10 mas); s: logU(1, 10⁶); γ (deslocamento de RV): U(−50466, 50318) m/s; jitter de RV: logU(0,01, 1000) m/s; jitter de HCI: logU(0,001, 3,265) mas; ν e ν_HIP: logU(1, 100); f e f_HIP: logU(0,1, 10); deslocamento do referencial Hipparcos: N(0, 0,6) mas; rotação: N(0, 0,25) mas/ano. T0 relativo a 2017,5.

### 2.3 Inferência estatística (p. 5–6)
- ExoPlanetLab ajusta período, excentricidade, T0 e coeficientes de Thiele–Innes (equações 2–5) (Thiele 1883; van den Bos 1926); a★ é o semieixo baricêntrico da estrela, na aproximação de companheiro escuro (p. 5–6).
- Assinatura astrométrica (equação 6, Perryman et al. 2014). Com valores de Lacour et al. (2021) — M★ = 1,75 M⊙, Mc = 8,89 MJup, ac = 2,68 UA, Mb = 11,90 MJup, ab = 9,93 UA — e d = 19 pc (Crifo et al. 1997): αc ≈ 0,7 mas e αb ≈ 3,4 mas (p. 6).
- Três análises: (1) Gaia DR4 + HCI; (2) + Hipparcos IAD; (3) + RV, variando kmin, kmax e α (p. 6).

### 2.4 Massas astrométricas (p. 6)
- Escala s (eq. 7): 1/s = Mp/Mtot; a_rel = a★ + ap = s a★/ϖ (eq. 8); terceira lei de Kepler Mtot = a_rel³/P² (eq. 9). A HCI de b inclui o deslocamento da estrela pelo planeta c, então a massa total da órbita de b é M★ + Mc + Mb. A HCI de b vincula a massa estelar melhor, e ela foi adotada para os dois planetas (p. 6).

### 3.1 Só astrometria (p. 6–8)
- Intervalos de 16% a 84% (p. 6).
- Massa de b correlacionada com o movimento próprio, "as expected for a long-period planet" (Black & Scargle 1982; Sozzetti 2005) (p. 7).
- Massa astrométrica de b: 12,6 (+3,2/−2,1) MJup só com Gaia DR4; 12,69 (+0,56/−0,57) MJup com Hipparcos (p. 7).
- Hipparcos reduz a incerteza do período de c de ∼ 24 dias para ∼ 9 dias (p. 7).
- Período de c 1237,5 (+9,5/−8,0) dias; HCI anterior: 1170 ± 40 dias (Lacour et al. 2021); Sahlmann et al. (2026), só DR4 e um planeta: Pc = 1313 ± 54 dias, "largely consistent with ours, however with much larger uncertainties" (p. 7).
- Excentricidade de c 0,469 (+0,072/−0,075) contra 0,32 (+0,03/−0,02) de Lacour et al. (2021), "discrepant at the 1.8σ level"; só com o Gaia DR4 não dá para vincular a excentricidade; Gaia Collaboration et al. (2026b) mediram 0,33 ± 0,32 (p. 8).
- Massa de c: 8,34 (+0,68/−0,68) MJup, um pouco menor mas consistente com 9,15 (+1,08/−1,06) de Lacour et al. (2021); calculada com Mc = (M★,b − Mb)/sc (p. 8).
- Período de b 8605 (+67/−65) dias, contra 8716 (+39/−26) de Lacour et al. (2021), "discrepant at the 1.5σ level"; excentricidade 0,1019 (+0,0039/−0,0034) contra 0,106 ± 0,004; outros: Pb = 8217 ± 51 dias e eb = 0,07 ± 0,01 (Lagrange et al. 2020); Pb = 8943 (+531/−398) dias e eb = 0,12 (+0,04/−0,03) (Nielsen et al. 2020) (p. 8).
- Massa de b em linha com a astrométrica de Nielsen et al. (2020), 12,8 (+5,5/−3,2) MJup; com RV, Nielsen et al. achavam 8,0 ± 2,6 MJup (p. 8).

### Tabela 2 (p. 8) — mediana [16%, 84%]
| Objeto | Parâmetro | Gaia DR4 | + Hipparcos | + Hipparcos + melhor RV |
|---|---|---|---|---|
| β Pic | M★ (M⊙) | 1,76 [1,74; 1,78] | 1,76 [1,74; 1,79] | 1,76 [1,74; 1,78] |
| c | Mc (MJup) | 8,35 [7,66; 9,04] | 8,34 [7,66; 9,02] | 8,45 [7,90; 9,02] |
| c | Pc (dias) | 1241 [1217; 1263] | 1237,5 [1229,5; 1247,0] | 1234,1 [1226,8; 1241,6] |
| c | ec | 0,465 [0,346; 0,559] | 0,469 [0,393; 0,540] | 0,450 [0,389; 0,505] |
| c | ic (°) | 89,03 [88,87; 89,18] | 89,03 [88,88; 89,18] | 89,03 [88,89; 89,15] |
| c | Ωc (°) | 30,86 [30,69; 31,05] | 30,84 [30,70; 30,98] | 30,87 [30,75; 30,98] |
| c | ωc (°) | 77,7 [69,7; 81,8] | 77,7 [74,1; 80,4] | 76,8 [73,8; 79,2] |
| c | T0,c (dias) | −461 [−485; −443] | −455 [−477; −439] | −455 [−471; −442] |
| b | Mb (MJup) | 12,6 [10,5; 15,8] | 12,69 [12,12; 13,25] | 12,59 [12,08; 13,12] |
| b | Pb (dias) | 8624 [8561; 8689] | 8605 [8540; 8672] | 8629 [8564; 8694] |
| b | eb | 0,1030 [0,0993; 0,1067] | 0,1019 [0,0985; 0,1058] | 0,1032 [0,0996; 0,1070] |
| b | ib (°) | 88,909 [88,869; 88,957] | 88,910 [88,868; 88,956] | 88,914 [88,871; 88,962] |
| b | Ωb (°) | 31,919 [31,859; 31,965] | 31,923 [31,865; 31,970] | 31,911 [31,852; 31,961] |
| b | ωb (°) | 199,2 [195,6; 202,5] | 198,2 [194,6; 201,7] | 199,6 [195,9; 202,9] |
| b | T0,b (dias) | −1364 [−1442; −1291] | −1383 [−1462; −1309] | −1356 [−1435; −1282] |

Valores impressos só na Fig. 3 (lidos da figura, não da tabela): movimento próprio μα* = 4,953 (+0,127/−0,077) mas/ano (DR4 + HCI) e 4,954 (+0,016/−0,015) mas/ano (+ Hipparcos); μδ = 83,95 (+0,21/−0,13) e 83,974 (+0,020/−0,022) mas/ano; M★ = 1,758 (+0,022/−0,021) e 1,763 (+0,022/−0,022) M⊙.

### 3.2 Com velocidade radial (p. 8–11)
- Estimativas anteriores de Mb: baixas de ∼ 7–9 MJup (Nielsen et al. 2020; Nowak et al. 2020; Brandt et al. 2021; Feng et al. 2022) e altas de ∼ 11–12 MJup (Snellen & Brown 2018; Lagrange et al. 2020; Vandal et al. 2020; Lacour et al. 2021; Feng et al. 2022), com incertezas de ∼ 2 MJup; Lagrange et al. (2020): 11,1 ± 0,8 MJup, mas com prior informativo do qual o resultado dependia (p. 8).
- Feng et al. (2022): a escolha do conjunto de RV pesa; atribuíram às pulsações, mas Vandal et al. (2020) mostraram boa concordância com Lagrange et al. (2019). Diferença principal: cobertura temporal. Feng et al.: 7,56 (+1,35/−1,69) MJup com as RV de Lagrange et al. (2020) e 11,73 (+2,34/−2,14) MJup com as de Vandal et al. (2020) (p. 8–9).
- RV reanalisadas com as duas coberturas e as épocas de 2024–2025; Fig. 5; Tabelas B3 e B4 (o texto escreve "Tables B3 and B3") (p. 9).
- Combinações de parâmetros dão semiamplitudes consistentes. α = 0,5 e kmin = 100 km/s exige o menor jitter, mas adotaram α = 0,5 e kmin = 200 km/s "for reasons of comparison", por reproduzir melhor a forma das pulsações de Vandal et al.; reconhecem que os dados de Lagrange dependem de escolhas não documentadas e "we have no evidence that their measurement of the pulsation signal is the most reliable"; kmin = 100 km/s pode ser "slightly more reliable", sem impacto significativo nas massas (p. 9).
- Com RV: Mb = 12,59 (+0,53/−0,51) MJup, consistente com a massa astrométrica; ao contrário de Nielsen et al. (2020), em que a massa caía com as RV; "the extended RV baseline now firmly agrees with the astrometric measurement" (p. 9).
- Limite de queima de deutério: "usually estimated to lie at ∼ 13 MJup", mas pode variar de ∼ 11 a 16 MJup conforme a composição (Spiegel et al. 2011); a massa de b cai nesse intervalo "with 3σ confidence"; não dá para dizer se b é anã marrom ou planeta só pela massa; a metalicidade ajudaria; pequenas diferenças no método de RV podem mudar a classificação; mediana acima de 13 MJup com kmin = 100, kmax = 750, α = 1,0 (Fig. D5); b é candidato importante a buscas de exoluas (Macias et al. 2026; Kenworthy et al. 2026), e seu status de planeta afeta o status de eventuais exoluas (p. 9–10).
- Massa de c com RV: 8,45 (+0,58/−0,5) MJup [assim no texto; ver 9.2], consistente com estudos anteriores (Tabela 4 de Feng et al. 2022); c completa mais de uma órbita no DR4 e fica bem caracterizado mesmo sem Hipparcos; RV não muda a massa de c significativamente (p. 10).
- Período de b 8629 (+65/−65) dias; excentricidade 0,1032 (+0,0038/−0,0036) (p. 10).
- c: período 1234,1 (+7,5/−7,3) dias e excentricidade 0,450 (+0,055/−0,061), maior que 0,27 ± 0,07 (Lagrange et al. 2020), 0,37 ± 0,12 (Nowak et al. 2020), 0,206 (+0,074/−0,063) (Vandal et al. 2020), 0,21 (+0,16/−0,09) (Brandt et al. 2021) e 0,32 (+0,03/−0,02) (Lacour et al. 2021); "The discrepancy with these measurements is within 2σ, besides for the result of Nowak et al. (2020) (2.5σ)" [ver 9.6]. RV estreitam a excentricidade e desfavorecem a cauda de valores altos (p. 10).
- A alta excentricidade de c é "a crucial element in the scattering of planetesimals" para perto da estrela (Rodet & Lai 2024; Beust et al. 2024; Jaworska & Hoeijmakers 2026), onde aparecem como exocometas (Ferlet et al. 1987; Kiefer et al. 2014); "Our analysis suggests an even more eccentric orbit of this planet, potentially strengthening the proposed exocomet formation channel via mean-motion resonant interactions with β Pic c" (Beust et al. 2024; Jaworska & Hoeijmakers 2026) (p. 10).
- Massa da estrela: 1,76 (+0,02/−0,02) M⊙, consistente em 2σ com medidas recentes (p. 10–11).

### Tabela 3 (p. 10) — semiamplitudes e jitter (kmax = 750 km/s)
| α, kmin | Kc (m/s) | Kb (m/s) | σjitter (m/s) |
|---|---|---|---|
| 0,5; 100 | 121 [114; 129] | 87 [84; 90] | 34 [30; 39] |
| 0,5; 150 | 124 [115; 134] | 86 [83; 90] | 44 [38; 51] |
| 0,5; 200 | 130 [119; 142] | 86 [82; 89] | 63 [56; 71] |
| 0,5; 300 | 128 [116; 140] | 85 [82; 88] | 73 [65; 82] |
| 1; 100 | 129 [119; 139] | 89 [86; 93] | 53 [47; 60] |
| 1; 150 | 128 [117; 139] | 88 [85; 92] | 64 [57; 72] |
| 1; 200 | 127 [115; 139] | 87,5 [83,9; 90,9] | 82,1 [73,7; 91,8] |

### Testes de robustez (p. 11 e Apêndice E, p. 21 e 25)
- Testes: outra semente aleatória; priors diferentes para a rotação do referencial Hipparcos; inclusão de d; K desacoplado das massas; deslocamentos de RV livres antes e depois da atualização de fibra de 2015; tendência linear de RV.
- Incluir d aumenta a massa de b em 0,08–0,19 MJup (p. 11).
- Sementes diferentes: mesmos posteriores em 0,01 MJup. Fixar a rotação em zero ou reduzir o prior à metade muda Mb em no máximo 0,06 MJup. K ajustado livremente: Kb = 79 ± 15 m/s, consistente com 86 ± 3,5 m/s da astrometria. Deslocamento na atualização de 2015: −32 (+19/−18) m/s, 1,7σ de zero, reduz Mb em 0,24 MJup. Tendência linear: −2,0 (+1,7/−1,8) m/s por ano, Mb inalterada. "Over all these choices, Mb lies between 12.4 and 12.9 MJup, and the probability that it exceeds 13 MJup lies between 0.15 and 0.42." (p. 25)

### Tabela E1 (p. 27) — medianas [16%–84%]
| Ajuste | Mb (MJup) | P(Mb > 13) | Mc (MJup) | Kb (m/s) | Md (MJup) |
|---|---|---|---|---|---|
| DR4 + HCI + Hipparcos | 12,68 (+0,55/−0,60) | 0,28 | 8,33 (+0,72/−0,65) | – | – |
| + planeta d | 12,87 (+0,60/−0,59) | 0,42 | 8,28 (+0,71/−0,64) | – | 2,35 (+1,09/−0,84) |
| + d, prior de rotação 0,5 mas/ano | 12,85 (+0,61/−0,59) | 0,39 | 8,16 (+0,75/−0,66) | – | 1,77 (+1,09/−0,65) |
| DR4 + HCI + Hipparcos + RV (referência) | 12,63 (+0,55/−0,53) | 0,25 | 8,45 (+0,58/−0,55) | 85,8 (+3,5/−3,5) | – |
| outra semente | 12,64 (+0,53/−0,54) | 0,25 | 8,44 (+0,59/−0,54) | 85,9 (+3,4/−3,6) | – |
| K independente da astrometria | 12,75 (+0,54/−0,61) | 0,31 | 8,32 (+0,68/−0,66) | 78,6 (+14,9/−16,1) | – |
| rotação do Hipparcos fixa em 0 | 12,66 (+0,52/−0,53) | 0,26 | 8,31 (+0,55/−0,53) | 85,8 (+3,3/−3,4) | – |
| prior de rotação 0,125 mas/ano | 12,69 (+0,51/−0,54) | 0,27 | 8,39 (+0,53/−0,52) | 86,0 (+3,4/−3,4) | – |
| γ separado antes/depois de 2015 | 12,39 (+0,57/−0,55) | 0,15 | 8,54 (+0,55/−0,52) | 84,2 (+3,6/−3,6) | – |
| tendência linear de RV | 12,60 (+0,55/−0,54) | 0,23 | 8,45 (+0,55/−0,55) | 85,6 (+3,4/−3,6) | – |
| + planeta d | 12,76 (+0,54/−0,58) | 0,33 | 8,40 (+0,57/−0,55) | 86,5 (+3,7/−3,7) | 1,72 (+0,91/−0,58) |
| + d, prior de rotação 0,5 mas/ano | 12,71 (+0,55/−0,56) | 0,30 | 8,41 (+0,50/−0,50) | 86,3 (+3,6/−3,7) | 1,70 (+1,21/−0,65) |
| + d, sem a posição de 2014 | 12,71 (+0,57/−0,52) | 0,32 | 8,46 (+0,55/−0,63) | 86,3 (+3,7/−3,5) | 1,72 (+1,18/−0,72) |
| + d, limite de período de 300 anos | 12,81 (+0,60/−0,55) | 0,37 | 8,48 (+0,60/−0,62) | 86,9 (+3,9/−3,7) | 1,57 (+0,79/−0,55) |

Observação: segundo a legenda, cada linha indentada modifica o ajuste não indentado acima dela; as duas linhas não indentadas são "DR4 + HCI + Hipparcos" e "DR4 + HCI + Hipparcos + RV (referência)". Assim, o segundo bloco de linhas "+ planeta d" é a referência com RV mais o planeta d (Md = 1,72), e não a tendência linear mais d.

### 3.3 O planeta d (p. 11)
- Detecção de um terceiro gigante exterior a b (Sutlieff et al. 2026; Gibbs et al. 2026); massa provavelmente bem menor que b, mas pela distância pode induzir movimento reflexo comparável ao de b e c; para período de ∼ 100 anos, a base Hipparcos–Gaia de 26 anos cobre cerca de um quarto da órbita (p. 11).
- Com HCI de Sutlieff et al. (2026), prior log-uniforme no período até 150 anos e na massa: Md = 2,4 (+1,1/−0,8) MJup só com astrometria e 1,7 (+0,9/−0,6) MJup com RV (intervalo de 95%: 0,7–4,0 MJup), consistente com 2,4 ± 0,6 MJup dos modelos evolutivos de Sutlieff et al. (2026). Dobrando a largura do prior de rotação do Hipparcos para 0,5 mas/ano: 1,8 (+1,1/−0,7) e 1,7 (+1,2/−0,7) MJup. "As this estimate rests on the Hipparcos data and their alignment with the Gaia frame, we regard this as a preliminary dynamical constraint on the mass of planet d, rather than a reliable detection of its astrometric signal." (p. 11)

### 4. Conclusões (p. 11–12)
- Três ajustes mutuamente consistentes; Hipparcos melhora a massa de b e o período de c; as escolhas do estimador de RV têm efeito sistemático fraco.
- Mb = 12,59 (+0,53/−0,51) MJup, "larger than some previous estimates, with a substantially smaller uncertainty"; "considerable probability" de passar do limite de deutério, mas não determinável conclusivamente; "currently not possible to classify β Pic b a planet or as a brown dwarf with certainty".
- ec = 0,450 (+0,055/−0,061), "statistically marginally higher than previously estimated".
- Períodos, excentricidades, inclinações, nós e argumentos de periastro de b e c "to a high precision".
- M★ = 1,76 (+0,02/−0,02) M⊙.
- Robustez: resultados estáveis frente ao tipo de dado e às escolhas; a massa de b, historicamente sensível às RV, agora é consistente com ou sem elas.
- Planeta d: "marginal signal", "weak dynamical constraint", com limite superior de 95% de 4,0 MJup.

### Agradecimentos e disponibilidade (p. 12)
- Dados do Gaia (ESA; DPAC) e do Hipparcos (ESA; ferramenta de Floor van Leeuwen, Instituto de Astronomia de Cambridge).
- Financiamento: Fundação Nacional Suíça de Ciência (bolsa 200021-231596), eSSENCE (eSSENCE@LU 9:3), Conselho Nacional de Pesquisa da Suécia (2023-05307), Real Sociedade Fisiográfica, Fundo Märta e Eric Holmberg (K.J. e B.T.), Fundação Walter Gyllenberg (H.J.H., A.S. e A.N.), Fundação Wenner-Gren (B.T., FT2025-0009), Fundação Carlsberg, Fundação Knut e Alice Wallenberg e Conselho Sueco de Pesquisa (A.J.).
- ExoPlanetLab 1.2.0 (Zenodo DOI 10.5281/zenodo.24833481).
- Declaração sobre IA: os autores usaram "Generative Artificial Intelligence (GAI)" para achar, pesquisar e analisar literatura, desenvolver funções de análise, depurar código e escolher terminologia; "We certify that all written text in this manuscript is our own."
- Dedicatória pessoal de H.J.H. a um irmão falecido (não usar na matéria).
- Todos os dados são públicos: HARPS no arquivo do ESO; DR4 no arquivo da ESA; Hipparcos IAD no catálogo Hipparcos-2; HCI de Nielsen et al. (2020) e Lacour et al. (2021).

### Apêndice A — interespectro de Fourier (p. 13–18)
- Reproduzem o método de Lagrange et al. (2019; 2020), baseado no código proprietário de Galland et al. (2005); ordem por ordem (como em Ehrenreich et al. 2011), somando χ² das ordens (p. 13).
- Correção de blaze e contínuo: perfil mestre de blaze por ordem a partir dos espectros 1D; envelope do contínuo pelo percentil de 95% em 6 faixas e polinômio de grau 2 (p. 13).
- Modelo (template): interpolação em x = c ln λ, sobreamostragem de 2, spline cúbica (p. 13).
- Deriva com a correção baricêntrica (BERV) detectada; não é telúrica nem luz espalhada; maioria dos espectros com a fibra B iluminada pela fonte de calibração; 1430 com fibra B no escuro (DARK) e 222 no céu (SKY): o modelo usa só esses 1652, por suspeita de contaminação cruzada da lâmpada de ThAr (antes de 2011) ou do Fabry-Pérot (depois; Wildi et al. 2010) (p. 14).
- Pré-processamento: polinômio de Chebyshev multiplicativo; corte de bordas; janela de Tukey; α = 1,0 equivale à função de Hann; α pequeno reduz a sensibilidade em até 14% nos testes (p. 14).
- Ordens usadas: 8–38, 42–46, 49–51, 59–61 e 69; evitam as sete ordens mais azuis (baixo sinal-ruído; Chelli 2000 viu aumento forte do ruído abaixo de 400 nm no ELODIE) e as linhas H e K do cálcio, contaminadas por exocometas e pelo disco (p. 14).
- Equações A1–A6 (interespectro, teorema do deslocamento, χ²(δ), variância); o modelo é feito com mais de 1000 espectros, e seu ruído de fótons é desprezado (p. 14–15).
- Incertezas por simulação de Monte Carlo (como Galland et al. 2005, seção 3.1) (p. 16).
- Calibração de ruído: ordem de referência nº 25 (450 nm); SNR médio 200; deslocamentos de ±1 km/s; estimador sem viés para todas as combinações de kmin e kmax; α pequeno subestima até 14%; 200 realizações de ruído por SNR (p. 16).
- Sinal de b injetado nos dados reais (Fig. A8): recuperado bem; discrepância mediana de 1,2% (p. 16 e 18).
- Fig. A5: incertezas exposição a exposição tipicamente melhores que 100 m/s; informação relevante em escalas acima de 250 km/s; convergência para kmax ∼ 750 km/s (p. 17).

### Apêndice B — correção das pulsações (p. 16–20)
- Fotometria do repositório público de Kenworthy et al. (2021): 106500 medidas de BJD 2457828,03 a 2458022,32 (16 de março a 26 de setembro de 2017). Vandal et al. usaram 7 dias (BJD 2457910 a 2457917), com 6358 pontos declarados; a equipe achou 6702 medidas, 6687 com bandeira de qualidade positiva; exatamente 6358 sobram com corte de 5σ (p. 16).
- Processamento próprio: BJD 2457903 a 2457924 (15113 pontos com bandeira positiva); dobra no dia solar mostra correlação com o brilho do céu; mediana móvel de 0,06 dia em 1000 passos; polinômio de grau 3 e corte de 8σ, repetido; produto final de 6428 valores; incerteza por medida de 512 ppm, que o GP mostra subestimar a variabilidade real (p. 17–18).
- Periodograma: p-modo mais forte em 47,44 d⁻¹, praticamente igual aos 47,43 d⁻¹ de Mékarnia et al. (2017); modos de baixa frequência perto de 7, 8 e 10 d⁻¹ e possivelmente 3 a 4 d⁻¹, que Lagrange et al. (2019) propuseram ser modos g do tipo gama Doradus; Zwintz et al. (2019), com séries mais longas, não acharam modos g até 36 ppm; os autores concluem que esses sinais "are unlikely to be related to the star" (p. 18).
- GP com celerite2 (Foreman-Mackey et al. 2017; Foreman-Mackey 2018): kernel SHO com ω0, Q e S0; segundo SHO com Q = 0,25 fixo (superamortecido) para a variação lenta, com σslow e ω0,slow; ruído branco σjitter; amostragem NUTS (Hoffman & Gelman 2014) em Numpyro (Phan et al. 2019; Bingham et al. 2019) (p. 18–19).
- Valores impressos na Fig. B4 (lidos da figura): log Q = 2,48 (+0,14/−0,13); log S0 = 6,06 ± 0,10 (ppm² d); log ω0 = 5,73 ± 0,01 (d⁻¹); log ωslow = 3,61 (+0,15/−0,16) (d⁻¹); σ = 1248 ± 12 ppm; σslow = 1185 (+111/−95) ppm.
- Transferência para as RV: KDE 2D de ln Q e ln ω0; S0 ajustado de novo às RV, porque as amplitudes fotométrica e de RV não são intercambiáveis (p. 19).
- Tabela B1: 36 grupos (nº 0 a 35, 2003 a 2018), iguais aos de Vandal et al. (2020). Tabela B2: 27 grupos novos (nº 36 a 62, 2005 a 2025); os 6 últimos (nº 57 a 62, 2024–2025) somam 225 espectros. Tabelas B3 e B4: a velocidade de cada grupo, com σ+ e σ−; menores incertezas ≈ 6 a 7 m/s (grupos nº 31 e 35 da B3), maiores ≈ 200 m/s (grupos nº 4 e 5).

### Apêndice C — posteriores de c (p. 19–21)
- O Hipparcos melhora o período de c; outros parâmetros pouco mudam. A massa de c sai bem só com DR4 + HCI porque o período de c é menor que a base do DR4; para b, o Hipparcos ajuda muito.
- A massa estelar derivada das imagens de c é menos confiável; os valores impressos na Fig. C1 (lidos da figura: Mc = 10,0 (+2,3/−1,5) e 10,2 (+1,7/−1,5) MJup; M★ = 2,10 (+0,47/−0,30) e 2,13 (+0,31/−0,24) M⊙) NÃO são os adotados (8,34–8,45 MJup e 1,76 M⊙).
- A maioria dos parâmetros de c está em linha com valores anteriores, "with the eccentricity being a marginal exception at the 1.5 to 2σ level" (p. 20).

### Apêndice D — escolha dos parâmetros do interespectro (p. 20–25)
- Esperavam kmin de 10 a 100, dado v sin i = 124 km/s (Koen et al. 2003); mas kmax até 250 km/s suprime sensibilidade; exigiram suavidade das RV em grupos densos e "qualitative reproduction" das pulsações de Vandal et al. (nota 3: sem acesso aos valores numéricos, comparação visual). Convergência para kmin ≳ 150 km/s e kmax ≲ 750 km/s (kmax > 1000 km/s causa viés, por exemplo no grupo nº 31); α ≲ 0,2 causa viés (por exemplo no grupo nº 27); combinação adotada: kmin = 200, kmax = 750 km/s e α = 0,5; kmin = 100 km/s dá jitter menor e "may indicate" escolha mais confiável, não adotada (p. 20–21).
- Escolha dos parâmetros não muda as massas significativamente, "however there are differences"; Mb acima de 13 MJup com kmin = 100, kmax = 750 e α = 1 (painel direito da Fig. D5), "pushing the planet further towards the brown dwarf regime"; períodos e excentricidades sem efeito significativo (Fig. D6) (p. 21).

## 3. Citações possíveis (original em inglês, com página)

1. "Gaia Data Release 4 enables the detection of nearby exoplanets through their stars' reflex motion with unprecedented precision and on an unprecedented scale." (p. 1, resumo)
2. "We find that the inclusion of Hipparcos data meaningfully narrows the uncertainty on the mass of planet b." (p. 1, resumo)
3. "It is a long-period giant planet, however its mass has not been consistently determined." (p. 2)
4. "To our knowledge, this method has not been independently reproduced for the observations of β Pictoris." (p. 4)
5. "In our analysis, the extended RV baseline now firmly agrees with the astrometric measurement." (p. 9)
6. "We conclude that it is not possible to distinguish whether β Pic b should be classified as a brown dwarf or a planet based on its mass alone." (p. 9; frase original: "...and we conclude that it is not possible to distinguish whether β Pic b should be classified as a brown dwarf or a planet based on its mass alone.")
7. "Our analysis suggests an even more eccentric orbit of this planet, potentially strengthening the proposed exocomet formation channel via mean-motion resonant interactions with β Pic c." (p. 10)
8. "As this estimate rests on the Hipparcos data and their alignment with the Gaia frame, we regard this as a preliminary dynamical constraint on the mass of planet d, rather than a reliable detection of its astrometric signal." (p. 11)
9. "We conclude that it is currently not possible to classify β Pic b a planet or as a brown dwarf with certainty." (p. 11; assim, com a falta de "as" antes de "a planet", no original)
10. "Our results demonstrate that giant planet formation processes around A-type stars can produce objects with masses at or above the deuterium-burning limit." (p. 1, resumo)
11. "This detection is marginally significant and reliant on the extended baseline offered by Hipparcos." (p. 1, resumo, sobre o planeta d)
12. "The classification of β Pic b as a brown dwarf bears relevance because it is a prime candidate for exomoon searches" (p. 9; a frase continua com "(e.g. Macias et al. 2026; Kenworthy et al. 2026), and the status of β Pic b as a planet may affect the status of any future exomoon discoveries.")
13. "Over all these choices, Mb lies between 12.4 and 12.9 MJup, and the probability that it exceeds 13 MJup lies between 0.15 and 0.42." (p. 25)

Atribuição: são frases de um artigo assinado por oito autores; usar "escrevem os autores", "segundo a equipe". Não atribuir a uma pessoa específica nem dizer que alguém "afirmou" ou "disse" em entrevista.

## 4. Ressalvas e limitações declaradas pela fonte

- Estágio: preprint submetido à MNRAS, sem revisão por pares.
- β Pic (G ∼ 3,82) está perto do limite brilhante de astrometria confiável do Gaia, com incerteza "significantly increased" (p. 2).
- As diferenças sistemáticas entre Hipparcos e Gaia DR4 "have not yet been calibrated" como foram para o DR3; tratadas com deslocamento e rotação livres (p. 3).
- O método de RV de Lagrange et al. é proprietário e não documentado em todos os parâmetros; a equipe reconstruiu-o e escolheu parâmetros por comparação visual com Vandal et al. (sem os números) (p. 4, 9, 20 e nota 3).
- As incertezas formais das RV "significantly under-estimate the true uncertainty"; usam jitter (p. 4–5).
- A escolha de parâmetros (kmin, α) desloca resultados: a mediana de Mb passa de 13 MJup numa das combinações; "small differences in the RV analysis method could change the classification of this body in the future" (p. 9).
- Massa de b perto do limite de deutério, mas: limite depende da composição (11 a 16 MJup); probabilidade de Mb > 13 MJup entre 0,15 e 0,42 conforme as escolhas (0,25 no ajuste de referência, Tabela E1); a classificação planeta ou anã marrom não é possível "with certainty" (p. 9, 11, 25 e 27).
- Planeta d: estimativa preliminar, "marginal signal", "weak dynamical constraint", dependente do Hipparcos e do alinhamento dos referenciais; não é detecção confiável do sinal astrométrico (p. 1, 11, 12).
- Excentricidade de c: "marginally higher", discrepâncias dentro de 2σ com a maioria dos valores anteriores; não é uma diferença firme (p. 10, 11 e 20).
- Equação (6) da assinatura astrométrica vale para órbitas circulares; usada como aproximação (p. 6).
- Dados de 2017 do ASTEP: a equipe não conseguiu reproduzir exatamente o pré-processamento de Vandal et al. (não documentado) e acrescentou um componente lento ao GP (p. 16 e 18).
- Os modos de baixa frequência na fotometria provavelmente não são da estrela (p. 18).
- Massas da Fig. C1 (a partir das imagens de c) são menos confiáveis e não são as adotadas (p. 19–20).

## 5. Mapa de contexto

- Antecedentes do sistema, segundo a fonte: disco por excesso infravermelho do IRAS (Aumann 1985) e imagem direta (Smith & Terrile 1984); deformação do disco (Burrows et al. 1995) e previsão de planeta (Mouillet et al. 1997); b por imagem com NACO/VLT (Lagrange et al. 2009; 2010); c por RV (Lagrange et al. 2019) e por interferometria (Nowak et al. 2020); d por ERIS e SPHERE no VLT (Sutlieff et al. 2026) e JWST/NIRSpec (Gibbs et al. 2026); exocometas desde Ferlet et al. (1987).
- Antecedentes do método: astrometria + RV na primeira massa de exoplaneta por Benedict et al. (2002); Snellen & Brown (2018): primeira astrometria em série temporal de b (Hipparcos + Gaia DR2), > 22,2 anos e 11 ± 2 MJup; Feng et al. (2022): comparação ampla e efeito do conjunto de RV; Brandt (2021) e Brandt et al. (2023): calibração Hipparcos–Gaia do DR3.
- Gaia DR3 e DR4: Gaia-3b e Gaia-4b; DR4 traz pela primeira vez as séries temporais (Gaia Collaboration et al. 2026a, arXiv:2612.06191); Sahlmann et al. (2026, arXiv:2612.02820) recuperaram c no DR4 (período 1313 ± 54 dias, ajuste de um planeta); Gaia Collaboration et al. (2026b, arXiv:2612.15775) mediu ec = 0,33 ± 0,32.
- Software: ExoPlanetLab, de David Hobbs (coautor), arXiv:2611.13770.
- Trabalho anterior do mesmo grupo: Jaworska & Hoeijmakers (2026, A&A 708, A59), sobre dinâmica de exocometas e ressonâncias com c; Hoeijmakers, Jaworska & Prinoth (2025, A&A 700, A239), sódio em exocometas. O artigo não diz se os resultados deste trabalho saíram antes em outra versão.
- Implicações e próximos passos apontados: a metalicidade do planeta ajudaria a definir onde fica o limite de anã marrom; o status de b importa para buscas de exoluas (Macias et al. 2026; Kenworthy et al. 2026); a excentricidade maior de c pode reforçar o canal ressonante de formação de exocometas (Beust et al. 2024; Jaworska & Hoeijmakers 2026); o sinal de d depende de calibração Hipparcos–Gaia ainda por fazer para o DR4.
- Matérias anteriores do Space Today ligadas (somente referência, mesmos números): 7/12 (órbitas de exoplanetas no DR4, Sahlmann et al., com β Pic c a 1313 dias), 13/12 (planetas no DR4), 14/12 (conteúdo do DR4: 2,8 bilhões de fontes, 66 meses de dados, de julho de 2014 a janeiro de 2020; divulgado em 2 de dezembro de 2026 segundo o NASA Exoplanet Archive, data ainda não confirmada em página da ESA), 18/12 (gigantes do Gaia perto de planetas pequenos).

## 6. Lacunas para o leitor leigo

- **Astrometria e movimento reflexo.** FONTE: o Gaia mede posições da estrela ao longo do tempo; planetas fazem a estrela girar em torno do centro de massa, e esse bamboleio aparece nas posições (p. 1–3). CONTEXTO: estrela e planeta orbitam o centro de massa comum; como a estrela tem massa muito maior, sua órbita é minúscula. Pelas contas da reportagem, b tem cerca de 1/146 da massa de beta Pictoris.
- **Paralaxe e movimento próprio.** FONTE: são retirados antes de procurar os planetas (Fig. 1). CONTEXTO: a paralaxe é o vaivém aparente anual causado pela órbita da Terra; o movimento próprio é o deslocamento da estrela no céu ao longo dos anos. Somados, desenham a espiral da figura.
- **Milissegundo de arco (mas).** FONTE: sinais esperados de 3,4 mas (b) e 0,7 mas (c) (p. 6). CONTEXTO: 1 mas é um 3.600.000-ésimo de grau. Pelas contas da reportagem, 3,4 mas equivalem a um objeto de cerca de 6 m visto na distância da Lua (cerca de 384 mil km), e 0,7 mas a pouco mais de 1 m.
- **Velocidade radial e efeito Doppler.** FONTE: RV medem a componente da velocidade da estrela na linha de visada; HARPS. CONTEXTO: o movimento de aproximação ou afastamento desloca as linhas do espectro para o azul ou o vermelho; o HARPS é o espectrógrafo de alta precisão do telescópio de 3,6 m do ESO em La Silla, no Chile, em operação desde 2003.
- **Degenerescência m sin i.** FONTE: a astrometria resolve a inclinação e quebra a degenerescência (p. 1). CONTEXTO: a RV só mede a massa mínima, multiplicada pelo seno da inclinação; a astrometria mostra a órbita no céu e dá a inclinação.
- **Massa dinâmica e terceira lei de Kepler.** FONTE: as imagens diretas dão a separação real entre estrela e planeta; com o período, a terceira lei de Kepler dá a massa total, e a razão entre as órbitas da estrela e do planeta reparte essa massa (p. 6). CONTEXTO: a massa dinâmica não depende de modelos de evolução e brilho do planeta; depende só da gravidade. Pelas contas da reportagem (não estão na fonte), com P = 8629 dias e massa total de 1,78 massa solar, o semieixo da órbita relativa de b é de cerca de 10 UA; o de c, com 1234 dias, cerca de 2,7 UA; com e = 0,45, c iria de cerca de 1,5 UA a cerca de 3,9 UA da estrela.
- **Imagem de alto contraste (HCI) e interferometria.** FONTE: posições relativas de Nielsen et al. (2020) e Lacour et al. (2021), e de Sutlieff et al. (2026) para d. CONTEXTO: técnicas que bloqueiam ou separam a luz da estrela para ver o planeta ao lado; o GRAVITY, no VLT, combina a luz de quatro telescópios. Não confirmado aqui quais instrumentos estão em cada tabela citada.
- **Hipparcos.** FONTE: IAD da redução de 2007; estende a base para 26,25 anos; referencial alinhado ao ICRS a 0,6 mas em J1991.25 (p. 3). CONTEXTO: satélite astrométrico da ESA que operou de 1989 a 1993; a época de referência do catálogo é 1991,25. O Gaia, também da ESA, foi lançado em dezembro de 2013 e observou de 2014 a janeiro de 2025.
- **Gaia DR4.** FONTE: astrometria em série temporal, época de referência J2017.5, base de 5,5 anos (p. 3, 5, 10). CONTEXTO (das matérias anteriores): 66 meses de dados (julho de 2014 a janeiro de 2020), 2,8 bilhões de fontes; data de divulgação de 2 de dezembro de 2026 segundo o NASA Exoplanet Archive.
- **Pulsações delta Scuti.** FONTE: deformam as linhas em escalas ≲ 1 hora e enviesam as RV em centenas de m/s; modo mais forte em 47,44 ciclos por dia (p. 2, 4 e 18). CONTEXTO: estrelas do tipo A e F que pulsam com períodos de cerca de meia hora a algumas horas, porque camadas da estrela se expandem e contraem; pelas contas da reportagem, 47,44 ciclos por dia correspondem a um período de cerca de 30 minutos.
- **Rotação rápida e linhas largas.** FONTE: v sin i ≈ 124 km/s (p. 2). CONTEXTO: a rotação alarga as linhas do espectro e dificulta medir deslocamentos pequenos; o Sol gira a cerca de 2 km/s no equador.
- **Interespectro de Fourier.** FONTE: decompõe espectro e modelo em componentes de Fourier, descarta escalas fora de 200–750 km/s e acha o deslocamento que zera a defasagem (p. 4 e 14–15). CONTEXTO: é como decompor uma música em notas e medir o atraso de cada nota em relação à gravação de referência: um deslocamento Doppler atrasa cada componente de forma previsível.
- **Processo gaussiano (GP).** FONTE: modelo treinado na fotometria do ASTEP que aprende o ritmo das pulsações e as retira das RV (p. 5 e 18–19). CONTEXTO: técnica estatística que descreve um sinal pelo seu padrão de correlação no tempo, sem exigir uma fórmula exata.
- **Limite de queima de deutério e anã marrom.** FONTE: ∼ 13 MJup, entre ∼ 11 e 16 conforme a composição (Spiegel et al. 2011) (p. 9). CONTEXTO: acima de cerca de 13 massas de Júpiter um objeto queima deutério (hidrogênio pesado) por algum tempo; a definição de trabalho da União Astronômica Internacional usa esse limite para separar planetas de anãs marrons, mas há quem prefira separar pelo modo de formação. Uma massa de Júpiter equivale a cerca de 318 massas da Terra.
- **Excentricidade.** FONTE: ec = 0,450; eb = 0,1032. CONTEXTO: 0 é círculo; quanto mais perto de 1, mais alongada a elipse. A Terra tem cerca de 0,017.
- **Exocometas e ressonâncias.** FONTE: absorções variáveis atribuídas a cometas que caem na estrela; os planetas, sobretudo c excêntrico, espalham planetesimais por ressonâncias de movimento médio (p. 2 e 10). CONTEXTO: ressonância de movimento médio ocorre quando os períodos de dois corpos têm razão de números inteiros, e os puxões repetidos acumulam efeito.
- **Posterior, 16% a 84%, σ.** FONTE: medianas com intervalos de 16% a 84% (equivalente a ±1σ numa distribuição normal) (p. 6). CONTEXTO: "3σ" significa cerca de 99,7% de confiança; 1,5σ a 2σ é discrepância fraca.
- **Beta Pictoris.** FONTE: A6V, V = 3,86, 19,50 pc (p. 1). CONTEXTO: na constelação do Pintor, céu do hemisfério Sul, visível a olho nu; pelas contas da reportagem, 19,50 pc são cerca de 63,6 anos-luz; estrela jovem, de cerca de 20 a 25 milhões de anos (idade exata não está na fonte; não confirmado com precisão aqui).

## 7. Analogias e cenas de abertura

Analogias:
1. **O cão e o dono.** Visto de longe, num parque escuro, só se enxerga o dono andando com uma lanterna; o cão, invisível, puxa a guia e faz a lanterna balançar. Pelo balanço e pelo ritmo dá para calcular o tamanho do cão. O Gaia mede o balanço da estrela; as imagens diretas mostram, de vez em quando, onde está o cão.
2. **A balança de dois pratos.** A terceira lei de Kepler dá o peso total do sistema; a razão entre a órbita minúscula da estrela e a órbita grande do planeta diz como esse peso se reparte, como o ponto de equilíbrio de uma gangorra revela quem é mais pesado.
3. **A música e o tom.** O interespectro de Fourier trata o espectro como uma gravação: o desvio Doppler é como tocar a mesma música meio tom acima; comparando as notas com a gravação de referência, mede-se o desvio mesmo com o som "borrado" pela rotação da estrela. As pulsações são alguém batendo palmas fora do ritmo, que o processo gaussiano aprende a filtrar.

Cenas de abertura:
1. **Um planeta na fronteira.** Doze vírgula seis massas de Júpiter: a balança aponta para um número logo abaixo da linha que, por convenção, separa os planetas das anãs marrons, e a margem de erro atravessa essa linha. Beta Pictoris b, um dos primeiros planetas fotografados fora do Sistema Solar, continua sem categoria definida.
2. **Seis metros na Lua.** O bamboleio de beta Pictoris causado pelo seu maior planeta equivale, visto da Terra, a um objeto de seis metros na superfície da Lua (pelas contas da reportagem, com o sinal de 3,4 mas previsto no artigo). O Gaia mediu esse vaivém, e o Hipparcos, três décadas antes, guardou o começo da história.
3. **Vinte e dois anos de noites em La Silla.** De outubro de 2003 a outubro de 2025, o HARPS apontou para beta Pictoris 9.358 vezes. A estrela pulsa a cada meia hora e gira tão rápido que suas linhas se espalham; a equipe de Lund reconstruiu do zero um método que só existia em código fechado para tirar dessas noites o passo lento de dois planetas gigantes.

## 8. Inventário visual

25 figuras no PDF (6 no corpo, 19 nos apêndices A, B, C e D), todas extraídas como imagens/fig01.png a fig25.png, na ordem do artigo. Tabelas não entram. Licença CC BY-NC-ND 4.0: figuras inteiras, sem separar painéis. A imagem de destaque do post do Astrobiology.com é cópia da Figure 2 (não usar em separado). Legendas originais integrais abaixo (símbolos matemáticos normalizados para texto simples; hifenizações de fim de linha desfeitas).

- **fig01 — Figure 1 (p. 3).** Figure 1. The Gaia DR4 astrometric motion of β Pictoris in sky-plane coordinates, shown in four stages. Top-left panel: The modeled proper motion and parallax of the β Pic star. The model shown is the posterior median. Top-right panel: The residual astrometric positions after subtraction of the modeled proper motion and parallax motion. An orbital model with the contributions of the two planets (b and c) is shown in pink. Bottom-left panel: The residual astrometric positions after further subtraction of the modeled orbital motion of β Pic c, a model of the motion of β Pic b is shown in blue. Bottom-right panel: The residual astrometric positions after additional subtraction of the modeled orbital motion of β Pic b.

- **fig02 — Figure 2 (p. 5).** Figure 2. RV’s measured for group #15 (MJD 55170) using the Fourier interspectrum method, with parameters kmin, kmax and α set to 200 km/s, 750 km/s and 0.5 respectively. 500 posterior Gaussian-Process realizations and their mean are overplot in red. The group velocity is 41.5 (+20.0/−20.7) m/s, shown in green. The extent of the vertical scale is identical to that of Fig. 5 in Vandal et al. (2020) to allow for straightforward comparison.

- **fig03 — Figure 3 (p. 7).** Figure 3. Joint posterior distributions of the orbital parameters and masses of β Pic b and the star, through fitting of the Gaia DR4 astrometric time-series together with HCI relative astrometry. The blue posteriors correspond to a fit that included only Gaia DR4 and HCI astrometry, while the posteriors shown in pink from a fit additionally containing Hipparcos IAD. The mass of planet β Pic b and the proper motion are constrained significantly more precisely due to the longer baseline obtained by the inclusion of Hipparcos IAD. The mass estimates presented here are astrometric masses as explained in Section 2.4.

- **fig04 — Figure 4 (p. 9).** Figure 4. Marginalized posteriors of the stellar mass and the masses of β Pic c and b, shown for different cases. Note that the stellar mass presented here was derived from the astrometric measurements of β Pic b and the mass of β Pic c was calculated by sampling from the posterior distribution of the stellar mass derived from β Pic b. Case 1 (purple): Including only Gaia DR4 together with HCI relative astrometry. Case 2 (pink): Including Hipparcos IAD. Case 3 (green): Additionally including RV measurements shown in Figure 5.

- **fig05 — Figure 5 (p. 10).** Figure 5. The median fit and 68% credible posterior interval for the RV measurements of β Pic, obtained using the Fourier interspectrum method and after correction of pulsations (see Section 2.2). The errors are squared addition of the measurement uncertainty and the fitted jitter term (σjitter). Time is given in days relative to J2017.5, the reference epoch of Gaia DR4. The fit shown here was performed using Gaia DR4 time-series astrometry, Hipparcos IAD, HCI relative astrometry and stellar RVs extracted with Fourier interspectrum parameters kmin = 200 km/s, kmax = 750 km/s and α = 0.5. A comparison with RV measurements obtained using a different parameter combination is shown in Fig. D4, while fit results using a spread of parameters is provided in Table 3.

- **fig06 — Figure 6 (p. 11).** Figure 6. Marginalized posteriors of the period and eccentricity of β Pic c (top panels) and β Pic b (bottom panels). Including the Hipparcos data narrows the posterior distribution of the period and eccentricity of planet c, while the addition of RV data narrows the eccentricity of planet c further.

- **fig07 — Figure A1 (p. 14).** Figure A1. Construction of a master blaze, continuum and template. Stellar lines overlap with the edges of this spectral order, causing a discontinuity, motivating our use of a Tukey apodization window (see Fig. A2).

- **fig08 — Figure A2 (p. 14).** Figure A2. Edge-clipping and apodization of a single exposure and the template for a Tukey window width of α = 0.5. Tukey windows with various widths are shown for comparison.

- **fig09 — Figure A3 (p. 15).** Figure A3. The discrete Fourier interspectrum of the spectrum and the template shown in Fig. A2 (top panel) as well as the phase of each Fourier mode (bottom panel). Vertical lines indicate the typical range of feature scales within which we minimize the imaginary part by phase-shifting (kmin = 200 km/s and kmax = 750 km/s), while Fourier modes exterior to this region are discarded. The complex phase of a Fourier mode is related to the radial velocity shift as indicated by the labeled dashed red lines. In this example, Fourier modes at feature scales of a few times 10² to 10³ km/s are seen to cluster at phases consistent with negative radial velocities of a few times 100 m/s. This clustering constitutes the RV measurement. Note that this example is computed for only one order of one exposure individually, and the RV constraint is consequently poor. The RV estimate becomes robust by summing the χ²(δ) of many spectral orders.

- **fig10 — Figure A4 (p. 16).** Figure A4. Injection-recovery tests for variations of the parameters α, kmin and kmax of the Fourier interspectrum estimator. For the variation in α (top panel), kmin is fixed to 100 km/s and kmax to 1000 km/s. For the variation in kmin (middle panel), α is fixed to 0.5 and kmax to 1000 km/s. For the variation in kmax (bottom panel), α is fixed to 0.5 and kmin is fixed to 100 km/s. For most parameter combinations, the estimator is unbiased, although steep edge tapers (low α) can result in RV under-estimates of up to 14%.

- **fig11 — Figure A5 (p. 17).** Figure A5. RV scatter realized for a range of signal-to-noise ratios of the model spectrum as normalized to the SNR in order 25, as a function of the maximum feature scale kmax. The distribution of SNR ratio’s of the entire HARPS dataset is shown in gray, indicating that we typically expect to realize exposure-to-exposure photon-noise uncertainties better than 100 m/s. We interpret the increased scatter for smaller values of kmax as evidence that significant RV information is contained in Fourier modes at scales greater than 250 km/s. The uncertainty converges for kmax ∼ 750 km/s, which implies that most RV information is contained up to Fourier modes at that scale. While varying kmax, α is fixed to 0.5 and kmin to 100 km/s.

- **fig12 — Figure A6 (p. 17).** Figure A6. Same as Fig. A5, for varying kmin. An increase in the minimum cutoff progressively removes relevant RV information. While varying kmin, α is fixed to 0.5 and kmax to 1000 km/s.

- **fig13 — Figure A7 (p. 17).** Figure A7. Same as Fig. A5, for varying α. α does not significantly impact the theoretical precision of the RV estimator, meaning that SNR ratio is not useful a motivator for the choice of α in this method. While varying α, kmax is fixed 1000 km/s and kmin to 100 km/s.

- **fig14 — Figure A8 (p. 18).** Figure A8. Injection-recovery test using a Keplerian signal corresponding to the expected long-period signal of β Pictoris b, matching its period and phase, for a range of semi-amplitudes from 100 m/s to 300 m/s (coloured lines). The signal is injected into the dataset by Doppler-shifting the wavelength axis of each spectrum, and compared to the RV obtained for the same spectra without shift. This test uses values of 150 km/s, 750 km/s and 1.0 for the Fourier interspectrum parameters kmin, kmax and α. The median relative discrepancy between the injected model and the measured RVs is 1.2%.

- **fig15 — Figure B1 (p. 18).** Figure B1. Processing steps of the ASTEP photometry. Top panel: Light-curve as obtained from Kenworthy et al. (2025), selected in a window ±7 days surrounding the interval studied by Vandal et al. (2020). Second panel: Phase-folding to the solar day reveals strong correlation, caused by an increase in the sky background near highest solar elevation. A running-median filter is applied to decorrelate the photometry. Third panel: Residual after sky-background detrending, with 8σ outlier rejection and a polynomial fit of degree 3 to remove additional slow continuum variation. Fourth panel: Final detrended light-curve after a repeated 8σ outlier rejection step.

- **fig16 — Figure B2 (p. 19).** Figure B2. The entire de-trended photometric time-series in the 7-day window of Vandal et al. (2020), sliced and offset for clarity. This dataproduct (without slicing) is the input of our GP fitting function, and the posterior distribution of GP models is shown in red. Several regions of slow variability not corrected by our polynomial detrending are successfully captured by the slow SHO component.

- **fig17 — Figure B3 (p. 19).** Figure B3. Lomb-Scargle periodogram of the ASTEP photometry before and after our detrending process. The strongest p-mode at 47.44 d−1 is indicated. The detrending steps have strongly reduced the diurnal variability.

- **fig18 — Figure B4 (p. 19).** Figure B4. Posterior distributions of the GP hyperparameters and noise terms as fit to the ASTEP photometry. To be compared with Fig. 3 of Vandal et al. (2020).

- **fig19 — Figure C1 (p. 21).** Figure C1. Posteriors constraining the orbit and mass estimations of β Pic c through fitting of the Gaia DR4 astrometric time-series and HCI relative astrometry, shown in green. In purple shown are the posteriors obtained from a second fit which combined Gaia DR4, HCI and additionally also Hipparcos IAD. Note that the masses of the planet and the star are astrometric masses, estimated from the astrometry alone, not including any RVs.

- **fig20 — Figure D1 (p. 22).** Figure D1. RV measurements in a set of example groups, varying the value of kmax, with kmin fixed to 100 km/s and α to 0.5. The RV measurements converge for a value of 1000 km/s or smaller. Larger values lead to biases on the order of 100 m/s in some groups (e.g. #27, #31 and #34).

- **fig21 — Figure D2 (p. 23).** Figure D2. RV measurements in a set of example groups, varying the value of kmin, with kmax fixed to 750 km/s and α to 0.5. The RV measurements converge for a value of 150 km/s or higher. Smaller values can lead to qualitative changes in how the estimator senses the pulsation signal (e.g. groups #11 & #12).

- **fig22 — Figure D3 (p. 24).** Figure D3. RV measurements in a set of example groups, varying the value of α, with kmin fixed to 100 km/s and kmax to 750 km/s. The RV estimator is general insensitive for α equal to 0.5 or greater, while a value of 0.2 leads to biases of a few tens of m/s in some cases (e.g. group #27).

- **fig23 — Figure D4 (p. 25).** Figure D4. Similar to Fig. 5. These fits compare the results obtained with Fourier interspectrum parameters: kmin = 100 km/s, kmax = 750 km/s, α = 0.5 (red) and kmin = 200 km/s, kmax = 750 km/s, α = 0.5 (green). Note that for the purpose of visualization, an artificial offset was added to the kmin = 100 km/s (red) RV set, the zero-reference level is indicated with a dotted line.

- **fig24 — Figure D5 (p. 25).** Figure D5. Marginalized posterior distributions of the stellar mass of β Pic and the planetary masses of β Pic c and β Pic b, shown for different set of RV measurements included in the fitting procedure. The different RV sets were produced using different sets of Fourier interspectrum parameters. All results shown here used kmax = 750 km/s. Note that the unit is km/s for values presented for kmin in the figure legend.

- **fig25 — Figure D6 (p. 26).** Figure D6. Marginalized posterior distributions of the planetary periods and eccentricities of β Pic c (top row) and β Pic b (bottom row), shown for different set of RV measurements included in the fitting procedure. The different RV sets were produced using different sets of Fourier interspectrum parameters. All results shown here used kmax = 750 km/s.

### O que cada figura mostra e o que o leitor deve tirar dela

- fig01 (Figure 1): quatro painéis de posição no céu (ascensão reta × declinação, em mas). Espiral de movimento próprio + paralaxe com as épocas do Gaia; resíduo de cerca de ±2 mas alinhado numa direção (órbitas de perfil) com o modelo b + c em rosa; resíduo sem c com o modelo de b em azul; resíduo final em torno de zero (±0,75 mas). Leitura: o Gaia vê o bamboleio dos planetas mesmo numa estrela muito brilhante.
- fig02 (Figure 2): RV (m/s) de um grupo de 2009 em cerca de 0,06 dia; pulsações de ±300 a ±400 m/s; 500 realizações do GP em vermelho; velocidade do grupo em verde (41,5 m/s); resíduos de ±100 m/s. Leitura: as pulsações são muito maiores que o sinal dos planetas, e o GP as separa.
- fig03 (Figure 3): gráfico de canto de b (Pb, eb, ib, Ωb, ωb, T0,b, Mb, M★, μα*, μδ); azul = DR4 + HCI, vinho (a legenda diz "pink") = + Hipparcos. Leitura: Mb e o movimento próprio se estreitam muito com o Hipparcos; os demais parâmetros quase não mudam.
- fig04 (Figure 4): histogramas de M★ (M⊙), Mc e Mb (MJup) para os três casos. Leitura: M★ e Mc estáveis; Mb de largo a estreito com o Hipparcos; RV não deslocam Mb.
- fig05 (Figure 5): RV × tempo (dias desde J2017.5, de cerca de −5000 a +3100); dentes de serra de c (cerca de 1234 dias) sobre a variação lenta de b; faixa de 68%. Leitura: 22 anos de RV concordam com a órbita astrométrica.
- fig06 (Figure 6): histogramas de período e excentricidade de c (alto) e b (embaixo), três casos. Leitura: Hipparcos estreita o período de c; RV cortam a cauda de alta excentricidade de c; b estável.
- fig07 (Figure A1): fluxo normalizado × comprimento de onda (444–449 nm, ordem 24): blaze mestre, contínuo e modelo médio. Leitura: preparação técnica dos espectros.
- fig08 (Figure A2): espectro e modelo apodizados com Tukey α = 0,5; janelas α = 0,2; 0,5; 0,8; 1,0 no eixo direito. Leitura: suavização das bordas.
- fig09 (Figure A3): módulo do interespectro (cima) e fase (baixo) × escala de Fourier (km/s, eixo log invertido); linhas verticais em 750 e 200 km/s; curvas tracejadas de ±0,5, ±1, ±2 km/s. Leitura: a fase dos modos úteis mede a velocidade.
- fig10 (Figure A4): RV recuperada × injetada (±1000 m/s) para variações de α, kmin e kmax. Leitura: sem viés, exceto α pequeno (até 14% de subestimativa).
- fig11 (Figure A5): dispersão de RV (m/s) × SNR na ordem 25, para kmax de 250 a 4000 km/s; histograma do SNR real (pico perto de 200); painel de resíduo em %. Leitura: kmax baixo perde informação; convergência perto de 750 km/s; incerteza típica < 100 m/s.
- fig12 (Figure A6): o mesmo para kmin de 40 a 340 km/s. Leitura: kmin alto aumenta o ruído. O rótulo do eixo do painel inferior já aparece cortado no próprio PDF ("esidual from mean (%)").
- fig13 (Figure A7): o mesmo para α de 0 a 1. Leitura: α quase não muda a precisão teórica. Mesmo corte de rótulo do original.
- fig14 (Figure A8): sinal de b injetado (100 a 300 m/s) × MJD (52000–61500). Leitura: recuperação com discrepância mediana de 1,2%.
- fig15 (Figure B1): quatro painéis do tratamento da fotometria do ASTEP (fluxo normalizado × BJD; dobra no dia solar; polinômio e cortes de 8σ; curva final). Leitura: limpeza do efeito dia-noite.
- fig16 (Figure B2): sete dias de fotometria em dez fatias de 0,7 dia, com o GP em vermelho. Leitura: as pulsações são visíveis e bem modeladas.
- fig17 (Figure B3): periodograma (potência × frequência em ciclos por dia, log); picos de 1, 2, 3 d⁻¹ antes da limpeza; p-modo em 47,44 d⁻¹ depois. Leitura: a pulsação dominante tem cerca de meia hora de período (pelas contas da reportagem).
- fig18 (Figure B4): gráfico de canto dos hiperparâmetros do GP (log Q, log S0, log ω0, log ωslow, σ, σslow). Leitura: técnica.
- fig19 (Figure C1): gráfico de canto de c, verde = DR4 + HCI, roxo = + Hipparcos. Leitura: Hipparcos estreita o período de c; as massas impressas (cerca de 10 MJup e 2,1 M⊙) são da estimativa a partir das imagens de c, menos confiável e não adotada.
- fig20–22 (Figures D1–D3): RV × MJD em doze grupos, variando kmax (500 a 2000 km/s), kmin (75 a 300 km/s) e α (0,2 a 1,0). Leitura: justificativa dos parâmetros adotados (kmax ≤ 750–1000, kmin ≥ 150, α ≥ 0,5). Atenção: os números de grupo impressos nos painéis não batem com a Tabela B1 (ver 9.7); a matéria não deve citar números de grupo destas figuras.
- fig23 (Figure D4): duas séries de RV (kmin = 100 km/s em vinho, deslocada para cima; kmin = 200 km/s em verde-azulado), com linhas de referência pontilhadas. Leitura: as duas extrações dão a mesma forma.
- fig24 (Figure D5): histogramas de M★, Mc e Mb para sete combinações de α e kmin. Leitura: Mb varia de cerca de 12,5 a 13,3 (valores de pico lidos do gráfico, aproximados); mediana acima de 13 com α = 1,0 e kmin = 100 km/s, segundo o texto.
- fig25 (Figure D6): períodos e excentricidades de c e b para as sete combinações. Leitura do gráfico (aproximada): ec com pico entre cerca de 0,38 e 0,47 conforme a combinação, o mais baixo com α = 0,5 e kmin = 100 km/s; o texto diz que as escolhas não têm efeito significativo nesses parâmetros.

## 9. Alertas de apuração e inconsistências internas da fonte (para a redação)

### Alertas de redação
- 9.0a Estágio: "submetido à MNRAS", "preprint", "sem revisão por pares". Nunca "publicado na MNRAS" nem "aceito". O DOI do arXiv aparece como "pending registration".
- 9.0b A massa de 12,59 MJup NÃO põe b acima do limite de deutério: a mediana fica abaixo de 13 MJup, e a probabilidade de passar de 13 é de 0,25 no ajuste de referência (Tabela E1), entre 0,15 e 0,42 conforme as escolhas. O resumo fala em "substantial probability"; as conclusões, em "considerable probability". Escrever "uma chance considerável, de cerca de um quarto no ajuste de referência" e "não dá para classificar com certeza". Não escrever "é uma anã marrom" nem "provavelmente é uma anã marrom".
- 9.0c Frase forte do resumo: "Our results demonstrate that giant planet formation processes around A-type stars can produce objects with masses at or above the deuterium-burning limit." Atribuir aos autores; o corpo do texto é mais cauteloso.
- 9.0d Planeta d: "primeira estimativa dinâmica", "preliminar", "marginal", dependente do Hipparcos; o próprio artigo diz que não é "a reliable detection of its astrometric signal". O limite superior de 95% é 4,0 MJup. Não dizer que o Gaia "detectou" ou "confirmou" d. A descoberta de d é de outros grupos (Sutlieff et al. 2026; Gibbs et al. 2026), em data que o artigo não informa.
- 9.0e Excentricidade de c: "um pouco maior", "marginalmente"; discrepâncias de 1,5σ a 2σ com a maioria dos valores anteriores. Não é medida que derruba as anteriores. O efeito sobre exocometas é "potentially strengthening" (pode reforçar), não demonstração.
- 9.0f As massas adotadas são as da Tabela 2 e do resumo. Os números impressos na Fig. C1 (Mc ≈ 10 MJup, M★ ≈ 2,1 M⊙) são outra estimativa, menos confiável; não usar como resultado.
- 9.0g Massa estelar: 1,76 (+0,02/−0,02) M⊙ é dinâmica (sai da órbita de b). O artigo não fala em idade da estrela.
- 9.0h "Reconstruíram um método proprietário": a fonte diz que o método de Lagrange et al. vinha de código proprietário de Galland et al. (2005) e que, até onde os autores sabem, nunca tinha sido reproduzido de forma independente para beta Pictoris.
- 9.0i Data de divulgação do DR4: o artigo não informa; matérias anteriores usaram "2 de dezembro de 2026, segundo o NASA Exoplanet Archive" (sem confirmação em página da ESA). O artigo chama a astrometria do DR4 de "newly released"/"newly published".
- 9.0j Contas da reportagem marcadas como tais no dossiê: 1/146 da massa da estrela; semieixos de cerca de 10 UA e 2,7 UA; periastro e apoastro de c (1,5 e 3,9 UA); 63,6 anos-luz; 3,4 mas = cerca de 6 m na distância da Lua; período de pulsação de cerca de 30 minutos; 23,6 anos para 8629 dias. Na matéria, sempre "pelas contas da reportagem".
- 9.0k Coplanaridade: ic = 89,03° e ib = 88,91°, Ωc = 30,87° e Ωb = 31,91° (Tabela 2). O artigo não discute a inclinação mútua; não afirmar que as órbitas são coplanares além de "quase de perfil e quase alinhadas", com atribuição aos números.

### Inconsistências internas (registradas, não resolvidas)
- 9.1 Massa de b no ajuste com RV: 12,59 (+0,53/−0,51) MJup no resumo, no texto e na Tabela 2; 12,63 (+0,55/−0,53) MJup na linha "reference" da Tabela E1 (p. 27). No ajuste sem RV: 12,69 (+0,56/−0,57) na Tabela 2 e no texto; 12,68 (+0,55/−0,60) na Tabela E1. Mc sem RV: 8,34 (+0,68/−0,68) no texto; 8,33 (+0,72/−0,65) na Tabela E1. Os efeitos dos testes (por exemplo, −0,24 MJup com deslocamento em 2015) são relativos à Tabela E1. Usar os valores do resumo e da Tabela 2.
- 9.2 Mc com RV: "8,45 (+0,58/−0,5)" no texto (p. 10); a Tabela 2 dá [7,90; 9,02], isto é, +0,57/−0,55; a Tabela E1 dá +0,58/−0,55.
- 9.3 ec com Hipparcos: texto 0,469 (+0,072/−0,075); Tabela 2 [0,393; 0,540] dá +0,071/−0,076 (arredondamento).
- 9.4 Fig. 3 (só DR4): eb = 0,1030 (+0,0038/−0,0036) e T0,b = −1364 (+72/−78); a Tabela 2 dá [0,0993; 0,1067] e [−1442; −1291] (+0,0037/−0,0037 e +73/−78). Diferenças de arredondamento.
- 9.5 Período de c de Nowak et al. (2020), citado na p. 2: "1246 ± 13 days (3.448 ± 0.038) years". Pelas contas da reportagem, 1246 dias são 3,41 anos, e 3,448 anos são cerca de 1259 dias. Não usar a conversão em anos.
- 9.6 Na p. 10 o texto diz que as discrepâncias de ec = 0,450 com os valores anteriores ficam dentro de 2σ "besides for the result of Nowak et al. (2020) (2.5σ)". Pelas contas da reportagem, a diferença para Nowak (0,37 ± 0,12) é de cerca de 0,6σ, e a de 2,5σ corresponde a Vandal et al. (2020) (0,206 +0,074/−0,063). Provável troca de referência na fonte. Na matéria, não atribuir o "2,5σ" a nenhum estudo específico; dizer que a maior discrepância chega a 2,5σ.
- 9.7 Figuras D1, D2 e D3: os rótulos "Group #11, #12, #13, #15, #18, #20, #23, #27, #31, #32, #34" não correspondem às datas dos grupos de mesmo número na Tabela B1. As datas impressas batem com os grupos de número dois a menos (por exemplo, "Group #15" das figuras D mostra MJD 54913, que é o grupo nº 13 da Tabela B1; a Fig. 2 chama de grupo nº 15 o de MJD 55170, coerente com a Tabela B1). O texto do Apêndice D cita "#27" e "#31" seguindo os rótulos das figuras.
- 9.8 Apêndice D (texto): convergência para "kmax ≲ 750 km/s (with kmax > 1000 km/s causing bias...)"; legenda da Fig. D1: as RV "converge for a value of 1000 km/s or smaller".
- 9.9 Dados do ASTEP: o texto atribui a série a "Kenworthy et al. (2021)" (p. 5 e 16); a legenda da Fig. B1 diz "Kenworthy et al. (2025)". As duas obras estão nas referências.
- 9.10 Contagem de espectros: 9358 exposições no arquivo, das quais 203 rejeitadas (sobram 9155, pelas contas da reportagem); a soma da coluna Nspectra das Tabelas B1 e B2 dá 9284 (contas da reportagem). A diferença de 129 espectros não é explicada.
- 9.11 Cabeçalho do PDF: "Preprint 22 December 2026", embora a versão v1 tenha sido enviada em 18 de dezembro; "MNRAS 000, 1–25 (2026)", mas o PDF tem 27 páginas (as duas últimas com tabelas e figura D6).
- 9.12 Cronologia da introdução: diz que o disco, detectado pelo IRAS (Aumann 1985), "was later also directly imaged (Smith & Terrile 1984)"; a referência da imagem é anterior à do IRAS. CONTEXTO: o excesso infravermelho e a imagem saíram ambos em meados dos anos 1980; não usar "depois" sem conferir.
- 9.13 Erros tipográficos sem efeito no conteúdo: "Tables B3 and B3" (p. 9, deveria ser B3 e B4), "group %15" (p. 20), "Hipaprcos" (p. 19), "classify β Pic b a planet" (p. 11).
- 9.14 Distância "19.50 ± 0.022 pc" (p. 1): número de casas decimais diferente entre valor e incerteza; copiar como está ou escrever "cerca de 19,5 parsecs".
