# DOSSIÊ — ExoMOD II. A Statistical Model of Transit Timing Variations in Kepler Multi-Planet Systems

Matéria 07 da edição de 5 de dezembro de 2026 (Space Today / newsletter). Dossiê fechado em 6 de dezembro de 2026.
Fonte primária: `paper.pdf` (arXiv:2608.28550v1 [astro-ph.EP], 28 de agosto de 2026, 38 páginas, AASTeX; comentário do arXiv: "ApJ, in press"). Numeração de páginas = numeração impressa no PDF (pág. 1 = folha de rosto; "– 2 –" = pág. 2 etc.).
Fontes auxiliares: `astrobiology_post.txt` (post do Astrobiology.com de 5/12/2026, que apenas reproduz o resumo do arXiv), `abs.html` (página do arXiv) e o PDF da Parte I (ExoMOD I, arXiv:2608.28548), lido no resumo, introdução, trechos de método/resultados e conclusões.
Não existem material suplementar (si.pdf), XML nem figuras originais de editora no diretório de fontes: só `paper.pdf`, `abs.html` e `astrobiology_post.txt`.

Convenções: "FONTE" = está no artigo (com página). "FONTE (Parte I)" = está no artigo ExoMOD I, não neste. "CONTEXTO" = conhecimento externo consolidado, não está na fonte. "não confirmado" = não usar como fato sem checar.
Notação: P_TTV = período da TTV; A_TTV = amplitude da TTV; P_orb ou P_trans = período orbital do planeta que transita; P*_TTV = P_TTV/P_trans (período de TTV normalizado, isto é, medido em número de órbitas); m_obs = multiplicidade observada (quantos planetas o Kepler detectou em trânsito no sistema); m_int = multiplicidade intrínseca (quantos planetas o sistema realmente tem no domínio do modelo); M219, M220, M221, M222, M228 = nomes dos modelos populacionais (no PDF, "M" caligráfico com índice).

---

## 1. FATO CENTRAL (uma frase)

Uma equipe liderada por David Nesvorný (Southwest Research Institute, Boulder, EUA), com Daniel A. Yahalomi e Sarah C. Millholland (MIT), David Kipping (Universidade Columbia) e Cristian Beaugé (Universidade Nacional de Córdoba, Argentina), usou o modelo populacional ExoMOD — calibrado no catálogo final DR25 do telescópio espacial Kepler — para prever estatisticamente, com simulações de N corpos, as variações do tempo de trânsito (TTVs) que a gravidade entre planetas vizinhos deveria produzir, e, ao comparar a previsão com os catálogos de TTVs medidos pelo Kepler, concluiu (preprint arXiv:2608.28550 de 28 de agosto de 2026, aceito no The Astrophysical Journal) que a maior parte dos sinais de período curto (P_TTV/P_orb < 10) não vem de interação planeta-planeta, que os planetas detectados sozinhos exibem TTVs de período longo quase tão frequentemente quanto os de sistemas duplos (logo, têm companheiros que não transitam, o que descarta um predomínio de sistemas com planeta único) e que a fração de planetas com TTV de período longo salta para cerca de 15-18% nos sistemas com três ou mais planetas detectados, com cerca de 10% dos sistemas de alta multiplicidade formados e preservados em cadeias próximas da ressonância 3:2 — o que importa porque transforma os atrasos e adiantamentos dos trânsitos em um teste independente da arquitetura real dos sistemas planetários e das teorias de formação.

Versão curta para lide: o ExoMOD "sabe" o que a gravidade entre planetas deveria fazer com o relógio dos trânsitos; comparado ao que o Kepler mediu, mostra que (a) cerca de dois terços dos sinais catalogados são rápidos demais para serem obra de planetas, (b) planetas aparentemente solitários têm companhia invisível, e (c) os sistemas mais populosos guardam memória de como nasceram.

---

## 2. INVENTÁRIO DE DADOS (na ordem das seções da fonte)

### 2.0 Identificação (pág. 1; abs.html; astrobiology_post.txt)
- Título: "ExoMOD II. A Statistical Model of Transit Timing Variations in Kepler Multi-Planet Systems" (pág. 1).
- Autores e afiliações, como na pág. 1:
  - David Nesvorný (1) — Solar System Science & Exploration Division, Southwest Research Institute, 1301 Walnut Street, Suite 400, Boulder, CO 80302, USA.
  - Daniel A. Yahalomi (2,3) — MIT Kavli Institute for Astrophysics and Space Research, 70 Vassar Street, Cambridge, MA 02139, USA; (3) Juan Carlos Torres Postdoctoral Fellow.
  - David Kipping (4) — Department of Astronomy, Columbia University, 550 W 120th Street, New York, NY 10027, USA.
  - Cristian Beaugé (5) — Instituto de Astronomía Teórica y Experimental (IATE), Observatorio Astronómico, Universidad Nacional de Córdoba, Laprida 854, X5000BGR Córdoba, Argentina.
  - Sarah C. Millholland (6,7) — Department of Physics, Massachusetts Institute of Technology, Cambridge, MA 02139, USA; Kavli Institute for Astrophysics and Space Research, MIT.
  - Grafias conferidas no PDF: "Nesvorný" (com acento agudo no y) e "Beaugé" (com acento); os metadados do arXiv e o post do Astrobiology.com trazem as formas sem acento ("Nesvorny", "Beauge").
- arXiv:2608.28550v1 [astro-ph.EP], carimbo lateral "28 Aug 2026" (pág. 1). Histórico de submissão: [v1] sexta-feira, 28 de agosto de 2026, 17:27:53 UTC (955 KB); enviado por David Nesvorny (astrobiology_post.txt / abs.html).
- Comentário do arXiv: "ApJ, in press". Categorias: Earth and Planetary Astrophysics (astro-ph.EP); Instrumentation and Methods for Astrophysics (astro-ph.IM).
- DOI de periódico: não consta em lugar nenhum. Existe apenas o DOI do próprio preprint (DataCite): https://doi.org/10.48550/arXiv.2608.28550. Volume e páginas do ApJ: não constam.
- Licença no arXiv: "view license" → http://arxiv.org/licenses/nonexclusive-distrib/1.0/ (licença não exclusiva de distribuição do arXiv; não é Creative Commons).
- Post de origem: https://astrobiology.com/2026/12/05/exomod-ii-a-statistical-model-of-transit-timing-variations-in-kepler-multi-planet-systems/ — 5 de dezembro de 2026, Astrobiology.com (Keith Cowing). O post contém somente o resumo do arXiv, sem texto próprio nem imagens.
- Formato: 38 páginas; texto principal págs. 1-20; Apêndice A págs. 20-21; referências págs. 21-24; Tabela 1 pág. 25; 13 figuras, uma por página, págs. 26-38. Preparado com "AAS LaTeX macros v5.0" (pág. 24).

### 2.1 Resumo (págs. 1-2)
- A Parte I ("Paper I", Nesvorný et al. 2026) modelou diretamente (forward modeling) as observações de trânsito do Kepler para caracterizar as propriedades orbitais de sistemas planetários próximos de suas estrelas (close-in). O modelo populacional ExoMOD foi calibrado nos dados DR25 do Kepler.
- Neste artigo: o ExoMOD é usado para prever estatisticamente TTVs de planetas que interagem gravitacionalmente, e as previsões são comparadas com as TTVs efetivamente detectadas nos dados do Kepler.
- Resultado 1: interações planeta-planeta não devem produzir TTVs significativas de período curto, P_TTV/P_orb < 10, com frequência suficiente para explicar os sinais de período curto inferidos dos dados do Kepler. "Most measured short-period signals must therefore have a different origin."
- Resultado 2: a estatística das TTVs de período longo — provavelmente de origem gravitacional — indica que planetas únicos em trânsito têm companheiros indutores de TTV quase tão frequentemente quanto os duplos, descartando distribuições de multiplicidade com predomínio de sistemas intrinsecamente únicos.
- Resultado 3: a fração de planetas com TTVs de período longo medidas sobe para ≃ 15-18% para multiplicidades observadas m ≥ 3, sugerindo mudança na arquitetura orbital.
- Sistemas de alta multiplicidade têm baixa complexidade de lacunas (gap complexity) e provavelmente retiveram memória de suas condições de formação.
- Objetivo final declarado: desenvolver uma realimentação mais informativa entre observações e teorias de formação planetária.

### 2.2 Introdução (págs. 2-3)
- ExoMOD: novo modelo populacional para os sistemas próximos do Kepler, calibrado no DR25. Segue o método de modelagem direta de Mulders et al. 2018; Zhu et al. 2018; He et al. 2019, 2020, 2021 (pág. 2).
- Três passos do ExoMOD (pág. 2): (1) define representações analíticas das propriedades físicas e dinâmicas dos sistemas (multiplicidade intrínseca, distribuição de raios físicos, modelo de Déficit de Momento Angular — AMD — para a excitação orbital etc.); (2) gera amostras estatísticas de sistemas planetários e aplica o algoritmo de detecção de trânsitos do Kepler (Kipping & Sandford 2016) para produzir conjuntos de planetas "detectados pelo modelo"; (3) otimiza os parâmetros comparando esses planetas com o catálogo de entrada do Kepler.
- Cortes do catálogo de entrada (pág. 2): estrelas anãs FGK; raios planetários 0.5 < R_pl/R_⊕ < 7; períodos orbitais 3 < P_orb < 300 dias. Ajustes executados com o MultiNest (o texto cita "Feroz & Hobson 2018, Feroz et al. 2019"; a lista de referências traz Feroz & Hobson 2008 e Feroz, Hobson & Bridges 2009 — ver alertas).
- TTVs: citadas como Agol et al. 2005 e Holman & Murray 2005. Dados de TTV do Kepler: Hadden & Lithwick 2014, 2017; Holczer et al. 2016; Ofir et al. 2018; Yahalomi et al. 2025 (pág. 2).
- Nota de rodapé 1 (pág. 2): distinção entre multiplicidade do sistema, m_sys (número de planetas do sistema), e multiplicidade do planeta, m_pla (número de planetas do sistema ao qual o planeta pertence); Pr(m_pla) ∝ m_sys Pr(m_sys). O artigo usa sempre m_pla; todo "m" significa m_pla.
- TTVs e TDVs (Transit Duration Variations, variações da duração do trânsito) já foram muito usadas para caracterizar sistemas individuais (Hadden & Lithwick 2014, 2017; Jontof-Hutter et al. 2021), inclusive "a handful" de planetas que não transitam (Ballard et al. 2011; Nesvorný et al. 2012, 2013; Dawson et al. 2014) (págs. 2-3).
- A inversão de TTV é intrinsecamente degenerada quando o período do planeta perturbador é desconhecido: sinais semelhantes podem vir de várias configurações (Yahalomi & Kipping 2026), o que limita detecções únicas em sistemas individuais (Lammers & Winn 2026). "Nonetheless, TTV statistics remain informative at the population level." (pág. 3)
- Vantagem básica das TTVs: a amplitude é relativamente insensível à inclinação mútua das órbitas (Nesvorný 2009). Um planeta em trânsito com companheiro inclinado mostra TTVs — se o companheiro for massivo/próximo o bastante — independentemente de o companheiro transitar (pág. 3).
- Telescópio Kepler citado como Borucki et al. 2010 (pág. 3).
- Análises estatísticas anteriores com TTVs/TDVs: Zhu et al. 2018, Millholland et al. 2021, Shahaf et al. 2021, Kipping & Yahalomi 2023, Yahalomi & Kipping 2026 (pág. 3).
- Três avanços deste trabalho (pág. 3): (1) usa a reanálise sistemática recente de TTVs periódicas (Yahalomi et al. 2025) do catálogo Holczer (Holczer et al. 2016); (2) calcula TTVs precisas com um integrador de N corpos eficiente (Deck et al. 2014); (3) integra as TTVs a uma modelagem direta em que arquiteturas planetárias são testadas contra vínculos de trânsito e de TTV.
- Comparação: Zhu et al. (2018) incluiu só ∼20% das TTVs de Holczer et al. (2016) e usou um indicador aproximado de amplitude baseado em razões de períodos orbitais, independente das massas (pág. 3; detalhes no Apêndice A).
- Nota de rodapé 2 (pág. 3): TDVs não são consideradas porque o interesse é a distribuição de multiplicidade de planetas com baixas inclinações mútuas, onde TDVs não são esperadas; TDVs e variações do parâmetro de impacto ("TbDs", Judkovsky et al. 2024) servem mais para excluir perturbadores muito inclinados (Millholland et al. 2021).

### 2.3 Seção 2.1 — Catálogos de TTV (págs. 4-6)
Catálogo Holczer et al. (2016) (pág. 4):
- Catálogo de tempos de trânsito para KOIs (Kepler Objects of Interest) de toda a duração da missão Kepler.
- Amostra reduzida de 2599 para 2339 KOIs com pelo menos seis trânsitos.
- Um KOI era classificado com TTV significativa de longo prazo se algum de quatro testes fosse significativo: (1) teste χ² modificado (dispersão O-C acima da incerteza esperada); (2) espectro de potência modificado (sinal periódico significativo); (3) "alarm score" (desvios consecutivos correlacionados); (4) ajuste polinomial (tendência de longo prazo).
- Exigências: teste (1) com valor-p < 10⁻⁴; período P_TTV > 100 dias; sinal julgado genuinamente astrofísico e não artefato. Resultado: 187 sistemas.
- Mais 73 KOIs que não passaram no limiar mas mostravam evidência convincente por inspeção visual — total de 260 sinais de longo prazo.
- Também destacou 14 KOIs com TTVs significativas de curto prazo (3 < P_TTV < 80 d): dez novos, exigindo sinal periódico no espectro de potência modificado com valor-p < 3 × 10⁻⁴; e quatro adicionais (dois de Mazeh et al. 2013 e dois de Holczer et al. 2015).
- Nem toda modulação de período curto é TTV física (Szabó et al. 2013, Mazeh et al. 2013): periodicidade aparente pode ser induzida pela amostragem de cadência longa do Kepler ou pelo cruzamento de manchas estelares em rotação.
- Em cinco sistemas — KOI-203.01, 217.01, 883.01, 895.01 e 1074.01 — a frequência de rotação estelar, ou seus harmônicos baixos, coincide com o pico mais alto do periodograma de TTV, sugerindo origem em cruzamento de manchas. KOI-883.01 mostra ainda forte efeito estroboscópico com a amostragem de cadência longa.
- Os cinco KOIs com TTVs anômalas estão em sistemas de planeta único (m_obs = 1). "These considerations imply that one must be careful when interpreting the short-period TTVs of single-detected planets."

Reanálise de Yahalomi et al. (2025) (pág. 5):
- Reanalisaram os dados de Holczer et al. (2016); removeram agressivamente trânsitos com qualquer sinal estatístico de anomalia e ajustaram, via periodograma de Lomb-Scargle (LS), um único modelo senoidal aos tempos de trânsito.
- Período mínimo = duas vezes a amostragem mínima entre épocas para cada KOI (limite de Nyquist).
- Para cada KOI: período da TTV (P_TTV), amplitude (A_TTV) e ΔBIC = BIC da solução de efeméride linear menos BIC da solução com TTV.
- É uma seleção de modelos (o ganho do modelo periódico justifica os parâmetros extras?), não um teste de significância contra hipótese nula; otimizada para TTVs periódicas, aproximadamente senoidais, enquanto o catálogo Holczer original buscava uma gama mais ampla de comportamentos.
- Os autores preferem ΔBIC ao valor-p por ser menos sensível à calibração absoluta das incertezas de Holczer et al. (2016): dispersão extra aleatória e não periódica infla o χ² dos dois modelos de modo comparável e se cancela em ΔBIC.
- 1441 KOIs em Yahalomi et al. (2025) com forte evidência (ΔBIC > 6) a favor do modelo senoidal.
- Cruzando com o catálogo de entrada da Parte I: 958 KOIs com TTVs significativas no domínio do ExoMOD.
- Análise adicional dos autores, ignorando todos os harmônicos de período curto com P_TTV/P_orb < 10: 502 KOIs com TTVs significativas de período longo no domínio do ExoMOD (págs. 5-6).
- Nota 3 (pág. 5): quatro dos cinco sistemas anômalos (KOI-203.01, 217.01, 883.01 e 1074.01) estão no catálogo conjunto. Quase 50% dos KOIs com TTVs significativas — 687 no total em Yahalomi et al. (2025) — têm P_TTV < 100 d; remover quatro seria irrelevante.
- Nota 4 (pág. 5): domínio do ExoMOD = log g > 4 (cgs), 0.7 < R_*/R_⊙ < 1.6, 0.5 < R_pl/R_⊕ < 7 e 3 < P_orb < 300 dias.

Ofir et al. (2018) (pág. 6):
- Abordagem espectral: supõe uma TTV senoidal e calcula a melhora de χ² sobre a efeméride linear; detecta TTVs mesmo quando os trânsitos são rasos demais para serem cronometrados individualmente.
- Cruzado com o catálogo de entrada, mesmos cortes: 218 KOIs com TTVs significativas no domínio do ExoMOD.

Hadden & Lithwick (2014, 2017) (pág. 6):
- Conjunto muito mais estritamente controlado: sistemas em que o período de TTV medido (Rowe et al. 2015) é consistente com o superperíodo calculado dos períodos orbitais de pares de planetas detectados; o critério praticamente garante TTVs reais produzidas por interação entre os planetas detectados (Steffen et al. 2013).
- Cruzamento: 60 KOIs com TTVs significativas no domínio do ExoMOD; "here the smaller statistics is a pay off for confidence."

### 2.4 Seção 2.2 — Modelagem das TTVs (págs. 6-7)
- Os modelos populacionais preferidos da Parte I geram amostras estatísticas de TTVs planetárias. Cada sistema com pelo menos um planeta detectado pelo modelo é integrado numericamente com o mapa simplético de Wisdom-Holman (Wisdom & Holman 1991), implementado no código Swift (Levison & Duncan 1994); integração em coordenadas de Jacobi; corretor simplético de Wisdom et al. (1996).
- A rotina eficiente de detecção de trânsitos no Swift foi desenvolvida por Nesvorný et al. (2013). Os instantes centrais dos trânsitos são calculados por interpolação: propaga-se o planeta para a frente em órbita kepleriana ideal a partir do início do passo de integração e para trás a partir do fim; faz-se média ponderada das duas trajetórias, com peso crescente para a trajetória retrógrada à medida que o tempo se aproxima do fim do passo.
- Erros nos tempos de trânsito resultantes: < 1 segundo.
- O código TTVFast (Deck et al. 2014), muito usado, implementa o mesmo esquema; os dois códigos foram comparados em detalhe: igualmente rápidos e de acurácia semelhante (pág. 7).
- Para cada trânsito j o Swift calcula o instante central t_mid,j, o parâmetro de impacto b_j e a duração T_dur,j; médias de b_j e T_dur,j conferidas com os valores analíticos (Millholland et al. 2021), com resultados consistentes.
- Depois: identificam-se os trimestres (quarters) em que a estrela foi observada; trânsitos em trimestres de apagão (sem observação) são removidos; aplica-se o periodograma LS para obter o melhor harmônico senoidal único de cada planeta (amplitude e período de TTV).
- Cautelas na comparação com Yahalomi et al. (2025) e Ofir et al. (2018): (1) sinais de período curto dos catálogos podem não vir de interação gravitacional entre planetas; (2) o modelo não injeta ruído fotométrico, o que permite modelar amplitudes muito pequenas (≲ 1 min) que o Kepler não detectaria. A comparação com Hadden & Lithwick (2014, 2017) é menos suscetível a (1).
- Nota 5 (pág. 7): ilustrações de TTVs de modelo em Deck et al. (2014) e de TTVs medidas em Holczer et al. (2016).

### 2.5 Seção 3 — Previsões de TTV do ExoMOD: os modelos (págs. 7-9) e Tabela 1 (pág. 25)
- Modelos-base da Parte I: diferentes distribuições de multiplicidade intrínseca (m_int; Poisson ou Zipf) e frações de AMD (f_AMD). AMD crítico, AMD_crit, definido pela estabilidade segundo Laskar & Petit (2017) e Petit et al. (2017).
- Equação (1), pág. 8: AMD_tot = f_AMD · AMD_crit.
- Quatro modelos-base: M219 (Poisson, f_AMD = 1), M220 (Poisson, f_AMD = 0.3), M221 (Zipf, f_AMD = 1), M222 (Zipf, f_AMD = 0.3).
- Modelo auxiliar preferido M228: multiplicidade de Poisson, com f_AMD ajustado pelo MultiNest: f_AMD = 0.62 ± 0.12 (pág. 8; as legendas das Figs. 8, 9 e 11 dão f_AMD = 0.623). Inclui transição para raios orbitais idealmente correlacionados para m_int > m*, com m* = 4.5 como melhor ajuste aos dados do Kepler (incluindo a métrica de complexidade de lacunas).
- Os modelos-base reproduzem muitas características dos planetas do DR25 (Christiansen et al. 2025): (1) multiplicidade observada; (2) distribuição de períodos orbitais (3 < P_orb < 300 d, separadamente para únicos, múltiplos e conjunto); (3) razão de períodos de planetas vizinhos; (4) distribuição de raios (0.5 < R_pl/R_⊕ < 7); (5) razão de raios de vizinhos; (5, numeração repetida no original) profundidade do trânsito; (6) duração do trânsito; (7) razão das durações de trânsito normalizadas pelo período; (8) partição e monotonicidade de raios (Gilbert & Fabrycky 2020). O M228 também reproduz a complexidade de lacunas observada (separadamente para multiplicidade 3, maior que 3 e conjunto), que modelos anteriores não reproduziam (Mulders et al. 2018; He et al. 2019, 2020) (pág. 8).
- Os modelos foram selecionados entre "centenas" testados na Parte I; são favorecidos por ampla margem. As diferenças de fator de Bayes entre os quatro modelos-base não bastam para preferir um deles, por isso os quatro entram. M228 é favorecido por ampla margem entre os auxiliares. Como a complexidade de lacunas entra na verossimilhança de M228 mas não na dos modelos-base, não se pode comparar base e auxiliar pelo fator de Bayes (págs. 8-9).
- Cinco modelos populacionais preferidos no total (pág. 9).
- Três questões investigadas (pág. 9): (i) causas das TTVs observadas (interação gravitacional, outros fenômenos astrofísicos, efeitos instrumentais); (ii) inferências sobre a distribuição de multiplicidade; (iii) teorias de formação que sugerem fração significativa de planetas perto de ressonâncias orbitais, onde TTVs são amplificadas (Izidoro et al. 2017).
- Tabela 1 (pág. 25) — "A summary of our models from Paper I". Colunas: modelo; multiplicidade; f_AMD; m*; Δ ln Z (diferença de fator de Bayes relativa ao melhor modelo de cada categoria):
  - M219 — Poisson — 1.0 — – — −0.5
  - M220 — Poisson — 0.3 — – — −3.6
  - M221 — Zipfian — 1.0 — – — 0
  - M222 — Zipfian — 0.3 — – — −2.9
  - M230 — Poisson — – — 2.5 — −17.4
  - M229 — Poisson — – — 3.5 — −7.1
  - M228 — Poisson — – — 4.5 — 0
  - M231 — Poisson — – — 5.5 — −17.1
  - Os quatro de cima são modelos-base (seis priors, dois arranjos de verossimilhança); os quatro de baixo são auxiliares (sete priors, três arranjos de verossimilhança). "The auxiliary model M228 is strongly favored over all other auxiliary models."

### 2.6 Seção 3.1 — O empilhamento de TTVs de período curto (págs. 9-12; Figs. 1-4)
- O período de TTV é normalizado pelo período orbital do planeta em trânsito: P*_TTV = P_TTV/P_trans (pág. 9). Justificativa: P_trans é a unidade natural de tempo das TTVs planetárias (um ponto de TTV por órbita; o aliasing escala com o período orbital).
- Gráficos sem normalização não revelam informação nova; o empilhamento para P*_TTV < 10 também aparece para P_TTV < 100 d. A mediana do período de trânsito nos dados do Kepler é de aproximadamente 10 dias; o limiar P_TTV/P_trans = 10 é uma reparametrização do limiar P_TTV > 100 dias (Mazeh et al. 2013, Holczer et al. 2016) em base mais física/dinâmica (pág. 10).
- Nos modelos-base, P*_TTV vai até ≃ 500 (Fig. 1), limitado pelo menor período orbital considerado (P_orb = 3 d) e pela duração da missão. Amplitudes de A_TTV = 1 min (a menor considerada) a A_TTV > 1000 min (pág. 10).
- Indício de correlação entre P*_TTV e A_TTV nos modelos: amplitudes maiores perto de ressonâncias, onde o superperíodo — e o período de TTV — cresce (Lithwick et al. 2012).
- Nota 6 (pág. 10): com dupla normalização, A*_TTV = A_TTV/P_trans, a amplitude máxima no ExoMOD segue A*_TTV,max ∼ 10⁻⁵ (P*_TTV)², dependência esperada para excentricidades livres baixas (Lithwick et al. 2012).
- A análise do catálogo Holczer original por Yahalomi et al. (2025) produz um empilhamento (pile-up) de TTVs com 5 < A_TTV < 100 min e 2 < P*_TTV < 5 (painel esquerdo da Fig. 1). Isso não é esperado nos modelos em que todas as TTVs vêm da interação gravitacional (pág. 10).
- Números-chave (pág. 10), considerando só A_TTV > 10 min: no M219, apenas 12% dos planetas com TTV deveriam ter TTVs de período curto (P*_TTV < 10) e 88% de período longo (P*_TTV > 10). Nos dados do Kepler, "in stark disagreement": 66% de sinais de período curto e apenas 34% de período longo.
- O empilhamento ocorre para todos os planetas, qualquer que seja a multiplicidade observada, mas a fração de sinais de período curto cai com a multiplicidade: de 70% para m_obs = 1 a 51% para m_obs = 4 (págs. 10-11).
- "We therefore suggest that the pile-up of short-period TTVs in Yahalomi et al. (2025) is unrelated to the gravitational interaction between planets." (pág. 11)
- Dois argumentos adicionais (pág. 11): (1) as TTVs de Hadden & Lithwick (2017), conjunto mais controlado, correspondem muito melhor às previsões (painel direito da Fig. 1); (2) o termo dominante de TTV dinâmica deve seguir um perfil de "tenda de circo" (circus tent) perto das ressonâncias quando P*_TTV é plotado contra P_pert/P_trans (P_pert = período orbital do planeta perturbador); o M219 reproduz a tendência (Fig. 2). As TTVs de Yahalomi com P*_TTV > 10 e as de Hadden & Lithwick (2017) tendem a seguir o perfil; as com P*_TTV < 10, não. "Hence, the short-period TTVs are probably not (in general) produced by interacting planets."
- Fig. 3 (pág. 11): distribuição de P*_TTV para planetas com A_TTV > 10 min; distribuições observada e do modelo "markedly different" (legenda da Fig. 3: valores-p dos testes de Kolmogorov-Smirnov e Anderson-Darling < 10⁻⁶).
- A distribuição observada tem pico no período de Nyquist, P_Nyquist = 2 P_trans, o menor período detectável com observações de trânsito. Todo termo de alta frequência com P_TTV < P_Nyquist é rebatido (aliased) para P_TTV > P_Nyquist. O pico em P_Nyquist sugere que muitos períodos observados, sobretudo logo acima de P_Nyquist, podem ser aliases de frequências mais altas não resolvidas (pág. 11).
- Kipping (2021) estudou o problema e encontrou que um perfil totalmente rebatido segue Pr(P*_TTV) ∝ (P*_TTV)² [assim impresso; ver alerta sobre o sinal do expoente], confirmado pelos autores (linha tracejada no painel esquerdo da Fig. 3). "The origin of high-frequency terms in the Yahalomi's TTV catalog is unclear."
- Modelo de mistura de dois componentes (pág. 12): as TTVs de Yahalomi et al. (2025) teriam contribuição dinâmica (planeta-planeta), prevista pelo ExoMOD, f_dyn(P*_TTV), e contribuição de aliasing, f_alias(P*_TTV), tirada do ajuste ao perfil rebatido da Fig. 3. Probabilidade de a TTV observada ser dinâmica: f_dyn/(f_dyn + f_alias), em função de P*_TTV (Fig. 4).
- Resultado: P*_TTV ≃ 10 é onde as contribuições dinâmica e de aliasing são aproximadamente iguais; para P*_TTV > 10, a maioria dos casos de Yahalomi et al. (2025) deve ser dinâmica (pág. 12). Legenda da Fig. 4: TTVs longas (P* > 10 ou P_TTV > 100 d) têm probabilidade maior de serem dinâmicas; curtas (P* < 10 ou P_TTV < 100 d), de terem outra origem. O limiar não é rígido: nem toda TTV longa é dinâmica e algumas curtas são.

### 2.7 Seção 3.2 — Análise das TTVs de período longo (págs. 12-13; Figs. 5-7)
- Problema: como usar as TTVs do Kepler se os sinais curtos não são confiavelmente ligados a interações planetárias. Os autores repetiram a análise de Yahalomi et al. (2025) ignorando todos os harmônicos LS com P*_TTV < 10: os sinais curtos somem, mas surge novo empilhamento logo acima de P*_TTV = 10 (Fig. 5) (pág. 12).
- "There is clearly an unidentified source of apparent short-period TTVs in the Kepler data"; o periodograma LS frequentemente escolhe o menor período de TTV permitido (Fig. 6). Ou se modela a rampa de TTV em períodos curtos, ou se acham formas melhores de filtrá-la. Neste trabalho, "as a preliminary study of the problem", adota-se a nova análise e ignora-se P*_TTV < 10.
- Fig. 7: fração de planetas com TTV significativa, f_TTV(m_obs), definida por P*_TTV > 10, A_TTV > 10 min e P_TTV < 1000 d (para evitar complicações da duração da missão) (págs. 12-13).
- Nota 7 (pág. 13): com poucos trânsitos de um planeta de período muito longo, o LS não determina bem período e amplitude e tipicamente propõe P_TTV ≳ 1000 d; esses casos são excluídos.
- Todos os modelos-base mostram um degrau: a fração cresce por fator ∼ 2 de m_obs = 1 para m_obs = 2, f_TTV(2) ∼ 2 f_TTV(1). Nos dados do Kepler, f_TTV(2) ∼ f_TTV(1) (pág. 13).
- Solução mais simples aventada: ∼ 50% das TTVs dos planetas únicos do Kepler não teriam relação com interação dinâmica. Mesmo com essa redução, a fração relativamente grande de planetas detectados sozinhos com TTV longa significativa indica que eles "cannot be singles": só se explica com companheiros que não transitam (pág. 13).
- A fração de planetas do Kepler com TTV longa significativa cresce por fator de pelo menos ∼ 2 de m_obs = 2 para m_obs = 3 e forma um patamar com f_TTV ≃ 15-18% para m_obs = 3, 4 e 5 (Fig. 7). Os modelos, ao contrário, dão f_TTV aproximadamente constante para 2 ≤ m_obs ≤ 5 (pág. 13).
- Leitura visual aproximada da Fig. 7 (NÃO são números do texto; servem só de apoio): Kepler ≈ 0,07 (m_obs = 1), ≈ 0,08 (2), ≈ 0,18 (3), ≈ 0,15 (4), ≈ 0,155 (5). Modelos (m_obs = 1 a 5): M219 ≈ 0,15 / 0,22 / 0,22 / 0,21 / 0,19; M220 ≈ 0,065 / 0,13 / 0,13 / 0,14 / 0,145; M221 ≈ 0,11 / 0,18 / 0,17 / 0,18 / 0,17; M222 ≈ 0,045 / 0,11 / 0,10 / 0,09 / 0,11.
- A distribuição da razão de períodos de vizinhos, só para planetas com TTV significativa, tem pico nos dados do Kepler perto de P_j/P_j−1 = 1.5, como esperado para interação perto da ressonância 3:2 (gráficos de baixo da Fig. 6); comportamento semelhante ao dos sistemas de baixa complexidade de lacunas da Parte I (exemplo: KOI-82) (pág. 13).
- Modelos de Poisson (M219, M220) dão f_TTV um pouco maior que os de Zipf (M221, M222): os de Poisson, com expectativa média λ_pl = 3-3.5 planetas (Parte I), colocam a grande maioria dos planetas em sistemas múltiplos; os de Zipf, com assimetria β_zipf < 0, têm componente importante de planetas únicos (sem TTVs de interação). Os de Poisson sugerem f_TTV algo maior que o observado, sobretudo para m_obs = 2, o que se entenderia por perda modesta de sinais nos dados reais (atividade estelar, precisão fotométrica) (pág. 13).

### 2.8 Seção 3.3 — O componente 3:2 (págs. 14-15; Figs. 6, 8-11)
- Os dados do Kepler têm fração relativamente grande de sistemas com TTV e P_j/P_j−1 ≃ 1.5 (ressonância orbital 3:2). O M219 não reproduz isso: os modelos-base não têm meios de gerar órbitas perto de ressonâncias; mostram, em vez disso, fração relativamente grande de TTVs significativas para P_j/P_j−1 < 1.5, pois a interação entre planetas muito próximos é mais forte (pág. 14).
- Solução: componente 3:2 nos modelos auxiliares — uma fração pequena, f_3:2, dos sistemas altamente correlacionados com m_int > m* tem órbitas perto da ressonância 3:2 (distribuição gaussiana de razões de períodos com média P_j/P_j−1 = 1.55 e variância 0.02). Por tentativa e erro, f_3:2 ≃ 0.1 é o melhor valor. Os ajustes auxiliares da Parte I, incluindo M228, já tinham f_3:2 = 0.1 (pág. 14).
- Comparação M228 × Hadden & Lithwick (2017) (Fig. 8): vantagem = dados mais controlados; desvantagem = estatística pequena, "only the total of 22 robust planet pairs". Distribuições de período normalizado e de amplitude razoavelmente reproduzidas: probabilidades do teste KS de 0.15 e 0.34, respectivamente; valores-p do teste de Anderson-Darling (AD) também > 0.1 — "even though this is not particularly significant because of the small sample size" (pág. 14). Legenda da Fig. 8: m_obs = 3 (11 casos), m_obs ≥ 4 (9 casos); m_obs = 2 não plotado (só dois casos).
- Razões de períodos (duas fileiras de baixo da Fig. 8): o componente 3:2 do M228 reproduz de perto a distribuição para m_obs ≥ 4, onde pares com P_j/P_j−1 ≃ 1.5 são aproximadamente 50% dos sistemas com TTV significativa. Para m_obs ≤ 3 o componente 3:2 é menos proeminente no M228 (esses sistemas vêm muitas vezes de m_int < m*, com períodos não correlacionados). Para m_obs ≤ 3, é o componente 2:1 (P_j/P_j−1 ≃ 2) que representa aproximadamente 50% dos pares com TTV de Hadden & Lithwick (2017) (págs. 14-15).
- "These differences are intriguing." Podem ser influenciadas pela duração da missão (é mais difícil espremer cadeias 2:1 longas em P_orb < 300 d) ou ser pistas da formação: Bitsch & Izidoro (2024) acharam que migração mais lenta em discos de baixa viscosidade leva frequentemente à captura nas ressonâncias 2:1 e 3:2, enquanto discos de alta viscosidade geram configurações mais compactas, que muitas vezes ficam instáveis após a dispersão do gás (pág. 15).
- Fig. 9: mesma análise para o catálogo que o texto chama "Yahalomi et al. (2016)" [sic; ver alertas]. Do menor para o maior m_obs, o componente 3:2 fica mais proeminente. Teste KS: 25% para m_obs ≥ 4 (valor-p AD 0.3). Resultados "encouraging". Um tratamento semelhante poderia modelar o componente 2:1, deixado para trabalho futuro. "The statistics will need to be improved for further progress." (pág. 15) Legenda da Fig. 9: m_obs = 2 (28 casos), m_obs = 3 (11 casos [ver alertas]) e m_obs ≥ 4 (25 casos).
- Fig. 10: M228 × Ofir et al. (2018). Ainda há excesso modesto de TTVs de período curto em relação ao modelo, mas a concordância geral é muito melhor que com Yahalomi et al. (2025). Fig. 11: distribuições de período normalizado de M228 e Ofir concordam relativamente bem (teste KS 12%); amplitudes e razões de períodos também (KS p > 0.1). Como M219 e M228 diferem pouco, a melhora reflete as características do catálogo de Ofir, "less affected by the aliasing problem" (pág. 15). Legenda da Fig. 11: m_obs = 2 (8 casos), m_obs = 3 (14 casos), m_obs ≥ 4 (8 casos).
- Incluir o componente 3:2 no M228 não resolve o problema da fração f_TTV(m_obs), que nos dados cresce por fator de pelo menos ∼ 2 de m_obs = 2 para 3; o M228, como os modelos-base, prevê fração aproximadamente constante para 2 ≤ m_obs ≤ 5. Os dados de Hadden & Lithwick (2017) e Ofir et al. (2018) poderiam estar mais alinhados com o modelo, mas a estatística precisa melhorar (pág. 15).

### 2.9 Seção 4 — Discussão (págs. 16-18; Figs. 12-13)
- Por que o empilhamento curto (P_TTV/P_orb < 10) provavelmente não é planeta-planeta: (1) as TTVs do ExoMOD não têm empilhamento; (2) as TTVs observadas não seguem a tenda de circo para P_TTV/P_orb < 10 (Fig. 2). Ele também não aparece em Hadden & Lithwick (2017) e é muito reduzido em Ofir et al. (2018) (Fig. 10) (pág. 16).
- Pode estar ligado a altas frequências rebatidas (P_TTV/P_orb < 2), pois a queda do sinal para P_TTV > 2 P_orb segue aproximadamente o perfil esperado (Fig. 3; Kipping 2021). O sinal rebatido herda propriedades do sinal original subamostrado (por exemplo, a mesma amplitude). Procura-se, portanto, um efeito capaz de produzir variações de ∼ 3-100 min nos instantes centrais dos trânsitos com periodicidade curta, < 2 P_orb (pág. 16).
- Hipótese astrofísica: atividade estelar. Se for isso, a amplitude deve escalar com o nível de manchas (e com a amplitude da modulação rotacional). Manchas nunca induzem TTVs maiores que a duração do trânsito, logo as amplitudes escalariam com a duração do trânsito. As TTVs também deveriam exibir a correlação com a inclinação fora do trânsito prevista por Mazeh et al. (2015). Holczer et al. (2015) aplicou o método aos KOIs e identificou só nove sistemas com modulação por manchas grande o bastante e cronometragem precisa o bastante para detectar a correlação. Como modulações rotacionais raramente são coerentes por muito tempo, espera-se espectro de Fourier complexo (pág. 16).
- Testes dos autores: para os casos problemáticos (P_TTV/P_orb < 10) há correlação direta entre a duração do trânsito (T_dur) e A_TTV; o texto diz "As T_dur ∝ P_orb", isso se reflete em correlação entre A_TTV e P_orb (Fig. 12). As amplitudes dos planetas do empilhamento são maiores que o máximo esperado de interações planetárias no ExoMOD. Para P_TTV/P_orb > 10, a distribuição A_TTV-P_orb observada é totalmente consistente com o ExoMOD (painel direito da Fig. 12). Sem correlação significativa de A_TTV com raio do planeta, profundidade do trânsito etc. (págs. 16-17).
- Checagem separada (pág. 17): cruzamento do catálogo de rotação estelar de Kamai & Perets (2025) com os dados Holczer → 873 planetas no catálogo conjunto. Removidos todos os planetas com suspeita de que o período de TTV medido seja igual ao período de rotação estelar P*_spin ou a um de seus aliases, P′ = (1/P*_spin ± m/P_orb)⁻¹. Melhores resultados com tolerância generosa de 70% ("probably too high"): removidos os planetas com |P′ − P_TTV|/P_TTV < 0.7. Só 291 planetas sobreviveram ao filtro agressivo.
- Fig. 13: distribuição do período de TTV desses 291 planetas comparada ao ExoMOD: "In a vast improvement over Fig. 3", as duas distribuições agora são comparáveis; o empilhamento de período curto desaparece por completo e o período normalizado mostra a distribuição em forma de sino esperada do ExoMOD (pág. 17).
- Lado ruim: o filtro elimina muito sinal de TTV provavelmente sem relação com a rotação estelar; é questionável se a tolerância alta se justifica, pois as incertezas de P*_spin, P_TTV e P_orb são muito menores. Tolerância mais estrita (< 50%) desloca rapidamente a distribuição para períodos curtos e o empilhamento reaparece. Investigação detalhada do efeito da atividade estelar fica para trabalho futuro (pág. 17).
- Hipótese instrumental/metodológica (pág. 17): o faseamento entre os dados de cadência longa (LC) do Kepler e os instantes centrais dos trânsitos poderia induzir TTVs de alta frequência (Kipping & Bakos 2018), tipicamente rebatidas para 2 < P_TTV/P_orb < 10. A amplitude poderia ser consistente com as medidas; seria preciso estudo dedicado.
- Testes preliminares (págs. 17-18): trânsito com perfil perfeitamente trapezoidal (Carter et al. 2008), sem ruído fotométrico nem desvios por manchas; trânsitos em efeméride linear (período fixo, sem TTV planetária); convolução da intensidade com a exposição de 30 min das observações LC; novos instantes centrais; periodograma LS. Nessas condições idealizadas: A_TTV ≃ 7-20 min (depende do faseamento exato entre o trânsito e o meio da exposição). Isso explicaria só pequena fração das TTVs curtas da Fig. 1, onde a maioria tem A_TTV ≳ 20 min, e não explica a preferência das TTVs curtas por períodos orbitais curtos (Fig. 12). O faseamento não pode ser totalmente responsável pelas TTVs curtas de Yahalomi et al. (2025), mas poderia explicar a maioria das TTVs curtas da Fig. 10 (Ofir et al. 2018). Os períodos rebatidos do efeito de faseamento seguem Pr(P*_TTV) ∝ (P*_TTV)² [sic], como qualquer sinal rebatido (Kipping 2021), e P*_TTV < 10 na grande maioria dos casos (pág. 18).
- Limitação principal (pág. 18): incapacidade de determinar se um sinal de TTV do modelo, de dada amplitude, seria detectável nos dados do Kepler. Adotou-se A_TTV > 10 min como referência, sem certeza de que seja o limiar adequado. Um limite robusto exigiria modelo realista com os efeitos instrumentais e astrofísicos injetados nos instantes centrais gerados pelo ExoMOD, seguido de recomputação das TTVs. Os limites dependeriam do nível de atividade estelar, do método de determinar t_mid e das frequências induzidas. Identificar a origem do empilhamento curto é "arguably the first necessary step".

### 2.10 Seção 5 — Conclusões (págs. 18-20)
1. O ExoMOD reproduz muitas características dos planetas próximos do Kepler, o que indica certa homogeneidade da população e provavelmente reflete processos físicos comuns de formação (por exemplo, migração induzida pelo disco e ressonâncias orbitais) (págs. 18-19).
2. A caracterização dos sistemas do Kepler poderia melhorar com TTVs, mas isso é difícil no momento por causa da fonte desconhecida do empilhamento em períodos curtos (P_TTV/P_orb < 10), que provavelmente contamina também a distribuição para P_TTV/P_orb > 10. O empilhamento em Yahalomi et al. (2025) é muito provavelmente consequência de altas frequências rebatidas (P_TTV/P_orb < 2), potencialmente ligadas a alguma questão metodológica não resolvida. Outras causas possíveis: cruzamento de manchas estelares em rotação, exoluas (Kipping 2021), estrelas ativas com variabilidade de alta frequência etc. (pág. 19).
3. A ocorrência frequente de TTVs longas significativas (P_TTV/P_orb > 10) em muitos planetas únicos do Kepler sugere companheiros que não transitam. O ExoMOD estima que a fração de sistemas com TTV longa significativa deveria crescer por fator ∼ 2 de m_obs = 1 para m_obs = 2, o que não aparece nos dados de Yahalomi et al. (2025). Pode significar que ∼ 50% das TTVs longas obtidas para planetas detectados sozinhos não têm relação com perturbações dinâmicas (pág. 19).
4. Há um surto (surge) de TTVs longas significativas para planetas do Kepler com m_obs ≥ 3 que os modelos não explicam (eles indicam fração constante para 2 ≤ m_obs ≤ 5). O surto pode estar ligado a uma classe de planetas com razões de períodos altamente correlacionadas perto das ressonâncias 3:2 e 2:1, mas incluir o componente 3:2 no ExoMOD não ajudou a explicá-lo (pág. 19).
5. O componente 3:2 dos modelos auxiliares (f_3:2 = 0.1 para m* = 4.5, isto é, em 10% dos sistemas de alta multiplicidade com m_int ≥ 5) ajudou a explicar a distribuição de razões de períodos dos planetas com TTV significativa (A_TTV > 10 min; Figs. 9 e 11). "This indicates that ∼ 10% of high multiplicity systems formed and survived near the 3:2 resonance chains." (pág. 19)
- Disponibilidade (pág. 20): dez amostras do M228, geradas com sementes aleatórias diferentes, em www.boulder.swri.edu/~davidn/ExoMOD/; o catálogo inclui períodos e amplitudes de TTV dos planetas do modelo. Informações adicionais mediante pedido. Agradecimento ao revisor anônimo.
- Agradecimentos (pág. 20): simulações no NASA Athena Supercomputer; apoio da divisão de computação NASA NAS; trabalho de D.N. financiado pelo programa NASA XRP; D.A.Y. apoiado por uma Juan Carlos Torres Postdoctoral Fellowship no MIT.

### 2.11 Apêndice A — Comparação com Zhu et al. (2018) (págs. 20-21)
- Zhu et al. (2018) usou indicador aproximado: selecionava os dois planetas mais próximos entre si do sistema-modelo, achava um termo ressonante próximo e calculava o superperíodo do par, supondo que o período de TTV fosse esse. Não considera se os planetas têm massa para produzir TTVs mensuráveis; e as TTVs dominantes podem vir de perturbadores mais massivos e distantes. No ExoMOD, período e amplitude do termo dominante são calculados com simulações numéricas (pág. 20).
- Zhu et al. (2018) estimou se as TTVs seriam detectáveis, mas não discutiu a distribuição de amplitudes/períodos. Usou multiplicidade segundo Tremaine & Dong (2012) (abordagem mais geral que as distribuições de Poisson e Zipf do ExoMOD), parâmetro de trânsito ϵ = R_*/a de Tremaine & Dong (2012), distribuição de Rayleigh para inclinações com parâmetro de escala σ_i ∝ m_int^α, critérios de estabilidade de Deck et al. (2013) e detectabilidade pela condição geométrica (págs. 20-21).
- ExoMOD: excentricidades e inclinações inferidas de critérios baseados em AMD (Parte I; He et al. 2020); detectabilidade com os critérios de Kipping & Sandford (2016) (pág. 21).
- Diferença de estratégia: Zhu et al. (2018) incluiu TTVs na verossimilhança; o ExoMOD primeiro calibra no DR25 (sem TTVs na verossimilhança), depois prevê a distribuição de TTVs e por fim compara com os dados. Justificativa: TTVs medidas podem ter várias causas astrofísicas e/ou instrumentais, que precisam ser entendidas antes de as TTVs calibrarem diretamente modelos populacionais (pág. 21).

### 2.12 Dados da Parte I úteis para entender o modelo — FONTE (Parte I), arXiv:2608.28548
(Não são resultados deste artigo; usar com a atribuição "Parte I". A Parte I é a matéria 06 da mesma edição, de outra equipe.)
- Título: "ExoMOD I. A Forward Model for the Orbital Architecture of Kepler Multi-Planet Systems"; autores Nesvorný, Yahalomi, Kipping, Beaugé (sem Millholland); arXiv:2608.28548v1, 28 de agosto de 2026; "ApJ, in press".
- Ideia do problema (Parte I, pág. 2): trânsitos só veem planetas com órbitas quase de perfil; em sistemas múltiplos, não se sabe se faltam planetas porque as inclinações mútuas são grandes ou porque os planetas não existem.
- A Parte I declara (pág. 3) que a ideia principal do ExoMOD é justamente servir para prever TTVs estatisticamente (o que a Parte II faz).
- Catálogo de entrada (Parte I, pág. 4): 2761 planetas; por multiplicidade observada: 1591 únicos, 657 (m = 2), 327 (m = 3), 129 (m = 4), 45 (m = 5), 12 (m = 6), 0 para m ≥ 7; exigidos ao menos três trânsitos observados.
- Complexidade de lacunas C (Gilbert & Fabrycky 2020): vai de 0 (planetas igualmente espaçados em logaritmo do período) a 1 (complexidade máxima) (Parte I, pág. 17). Quase 60% dos sistemas do Kepler têm C < 0.1, contra cerca de 40% no M219 (pág. 18). Sistemas de baixa C frequentemente têm razões de períodos ≃ 1.5 ou 2 (ressonâncias 3:2 e 2:1); exemplo: KOI-82 (Kepler-102), com quatro pares de planetas todos com 1.33 < P_j/P_j−1 < 1.7 (pág. 18).
- Melhor modelo auxiliar M228: multiplicidade de Poisson com λ_pl = 3.25 ± 0.14 e f_AMD ≃ 0.62 ± 0.12 (conclusão 4; no corpo do texto, f_AMD = 0.62 +0.12/−0.10); transição para razões de períodos idealmente correlacionadas entre multiplicidades intrínsecas 4 e 5 (m* = 4.5).
- Uma anã FGK do campo do Kepler deve ter em média ≃ 2.4 ± 0.2 planetas com 0.5 < R_pl/R_⊕ < 7 e 3 < P_orb < 300 dias; a maioria (60-85%) dos planetas detectados sozinhos tem companheiros não detectados (84% no M219, 81% no M220, 71% no M221, 62% no M222, 85% no M228; pág. 24); quase todas as estrelas do Kepler (> 95%) devem ter ao menos um planeta nesse domínio; para um sistema detectado, ∼ 50% de chance de o Kepler ter perdido ao menos um planeta interno ou de período intermediário (conclusão 6).
- Eta-Terra: 15-18% das estrelas do Kepler com planeta de 0.5 < R_pl/R_⊕ < 2 na zona habitável (definição simples da Parte I); ≃ 0.05 se não houver planetas com P_orb > 300 d (conclusão 7).

---

## 3. CITAÇÕES POSSÍVEIS (original em inglês, com página)

1. "Most measured short-period signals must therefore have a different origin." (resumo, pág. 1)
2. "The statistics of long-period TTVs – likely arising from the gravitational interaction between planets – indicates that single transiting planets have TTV-inducing companions nearly as often as doubles, thus ruling out multiplicity distributions with a prevalence of intrinsic singles." (resumo, págs. 1-2)
3. "High-multiplicity planetary systems have low gap complexities and probably retained a memory of their formation conditions." (resumo, pág. 2)
4. "Ultimately, our work aims at developing a more informative feedback between observations and planet formation theories." (resumo, pág. 2)
5. "Nonetheless, TTV statistics remain informative at the population level." (pág. 3)
6. "The basic advantage of TTVs is that the TTV amplitude is relatively insensitive to the mutual inclination of orbits" (pág. 3)
7. "These considerations imply that one must be careful when interpreting the short-period TTVs of single-detected planets." (pág. 4)
8. "here the smaller statistics is a pay off for confidence." (pág. 6)
9. "We therefore suggest that the pile-up of short-period TTVs in Yahalomi et al. (2025) is unrelated to the gravitational interaction between planets." (pág. 11)
10. "Hence, the short-period TTVs are probably not (in general) produced by interacting planets." (pág. 11)
11. "There is clearly an unidentified source of apparent short-period TTVs in the Kepler data" (pág. 12)
12. "The large TTVs fraction for m_obs = 1 could only be explained if they have non-transiting companions that dynamically interact with them." (pág. 13)
13. "These differences are intriguing." (pág. 15)
14. "The statistics will need to be improved for further progress." (pág. 15)
15. "The short-period pile-up has completely disappeared, and the normalized TTV period now shows the bell-shaped distribution expected from ExoMOD." (pág. 17)
16. "The downside of this procedure is that our aggressive filter kills a lot of TTV signal much of which is probably unrelated to the stellar spin." (pág. 17)
17. "A major limitation of this work is our inability to determine whether a model TTV signal of a given amplitude would be detectable in the Kepler data." (pág. 18)
18. "Identifying the origin of the short-period TTV pile-up is arguably the first necessary step toward constructing a more complete model." (pág. 18)
19. "This indicates that ∼ 10% of high multiplicity systems formed and survived near the 3:2 resonance chains." (pág. 19)
20. "We believe that this approach is reasonable because measured TTVs may have a number of astrophysical and/or instrumental causes, which will need to be understood before TTVs can be used to directly calibrate population models." (pág. 21)

Observação de atribuição: todas são frases do artigo (voz coletiva dos autores). Não há entrevista nem comunicado de imprensa; atribuir a "os autores escrevem", nunca a uma pessoa falando.

---

## 4. RESSALVAS E LIMITAÇÕES DECLARADAS PELOS AUTORES

- O modelo não injeta ruído fotométrico: simula amplitudes muito pequenas (≲ 1 min) que o Kepler não detectaria; a comparação com os catálogos exige cautela (pág. 7).
- "Major limitation": não se sabe se um sinal do modelo de dada amplitude seria detectável; o corte A_TTV > 10 min é só uma referência cuja adequação é incerta (pág. 18).
- A origem do empilhamento de período curto continua desconhecida; "most likely" aliasing de altas frequências, "potentially" ligado a questão metodológica não resolvida; manchas estelares, exoluas e estrelas ativas seguem como possibilidades (págs. 16-19). O artigo não afirma ter encontrado a causa.
- A fonte desconhecida provavelmente contamina também a distribuição para P_TTV/P_orb > 10 (conclusão 2); ignorar P*_TTV < 10 cria novo empilhamento logo acima de 10 (pág. 12). A análise de período longo é declarada "preliminary" (pág. 12).
- O limiar P*_TTV = 10 não é rígido (pág. 12).
- O filtro de rotação estelar usa tolerância de 70%, "probably too high"; elimina muito sinal provavelmente não relacionado à rotação; com tolerância < 50% o empilhamento volta (pág. 17). Não é prova de que a rotação estelar seja a causa.
- O teste do efeito de faseamento é idealizado (trapézio perfeito, sem ruído) e explica só pequena fração das TTVs curtas de Yahalomi et al. (2025) (pág. 18).
- Estatística pequena no conjunto de Hadden & Lithwick: 22 pares; os testes KS/AD "not particularly significant" (pág. 14). "The statistics will need to be improved" (pág. 15).
- O surto de TTVs para m_obs ≥ 3 e o fato de f_TTV(2) ∼ f_TTV(1) não são reproduzidos por nenhum modelo, nem com o componente 3:2 (págs. 13, 15, 19): tensões abertas.
- A interpretação de que ∼ 50% das TTVs longas dos únicos não são dinâmicas é hipótese ("could mean", "perhaps the simplest solution").
- O componente 3:2 foi posto à mão (f_3:2 ≃ 0.1 "by trials and errors"), não ajustado formalmente; o componente 2:1 não foi modelado (págs. 14-15).
- As diferenças 3:2 × 2:1 entre baixa e alta multiplicidade podem ser efeito da duração da missão (pág. 15).
- TDVs não foram consideradas (nota 2).
- Base e auxiliar não são comparáveis por fator de Bayes; os quatro modelos-base não se distinguem estatisticamente (págs. 8-9).
- Domínio restrito: anãs FGK, 0.5-7 raios terrestres, períodos de 3 a 300 dias. Nada se conclui sobre planetas fora dele.
- FONTE (Parte I, nota 1): o DR25 usa os parâmetros estelares originais do pipeline do Kepler, sem as atualizações baseadas no Gaia (Berger et al. 2020, 2026).

---

## 5. MAPA DE CONTEXTO

### Antecedentes citados na fonte (autor e ano conforme a lista de referências, págs. 21-24)
- Origem do método: Agol et al. 2005 (MNRAS 359, 567) e Holman & Murray 2005 (Science 307, 1288). Telescópio Kepler: Borucki et al. 2010 (Science 327, 977).
- Planetas que não transitam achados por TTV: Ballard et al. 2011 (ApJ 743, 200); Nesvorný et al. 2012 (Science 336, 1133); Nesvorný et al. 2013 (ApJ 777, 3); Dawson et al. 2014 (ApJ 791, 89).
- Teoria: Nesvorný 2009 (ApJ 701, 1116) — amplitude pouco sensível à inclinação mútua; Lithwick et al. 2012 — superperíodo e amplificação perto de ressonâncias (citado no texto, ausente da lista de referências); Steffen et al. 2013 (MNRAS 428, 1077).
- Catálogos de TTV do Kepler: Mazeh et al. 2013 (ApJS 208, 16); Rowe et al. 2015 (ApJS 217, 16); Holczer et al. 2015 (ApJ 807, 170); Holczer et al. 2016 (ApJS 225, 9); Hadden & Lithwick 2014 (ApJ 787, 80) e 2017 (AJ 154, 5); Ofir et al. 2018 (ApJS 234, 9); Yahalomi et al. 2025 (ApJ 984, L67); Jontof-Hutter et al. 2021 (AJ 161, 246).
- TTVs espúrias: Szabó et al. 2013 (A&A 553, A17); Mazeh et al. 2015 (ApJ 800, 142); Kipping & Bakos 2018 (listado só como "ArXiv"); Kipping 2021 (MNRAS 500, 1851) — aliasing e exoluas; Kamai & Perets 2025 (AJ 169, 59) — catálogo de rotação estelar.
- Modelos populacionais: Tremaine & Dong 2012 (AJ 143, 94); Mulders et al. 2018 (AJ 156, 24); Zhu et al. 2018 (ApJ 860, 101); He et al. 2019 (MNRAS 490, 4575), 2020 (AJ 160, 276), 2021 (AJ 161, 16); Gilbert & Fabrycky 2020 (AJ 159, 281); Kipping & Sandford 2016 (MNRAS 463, 1323); Laskar & Petit 2017 (A&A 605, A72); Petit et al. 2017 (A&A 607, A35); Christiansen et al. 2025 (PSJ 6, 186) — citado para o DR25.
- Estatística com TTV/TDV: Millholland et al. 2021 (AJ 162, 166); Shahaf et al. 2021 (MNRAS 505, 1293); Kipping & Yahalomi 2023 (MNRAS 518, 3482); Yahalomi & Kipping 2026 (ApJ 998, 136); Judkovsky et al. 2024 (AJ 167, 103).
- Ferramentas: Wisdom & Holman 1991 (AJ 102, 1528); Levison & Duncan 1994 (Icarus 108, 18) — Swift; Wisdom et al. 1996; Deck et al. 2014 (ApJ 787, 132) — TTVFast; Feroz & Hobson 2008 e Feroz et al. 2009 — MultiNest.
- Formação: Izidoro et al. 2017 (MNRAS 470, 1750); Bitsch & Izidoro 2024 (A&A 692, A246). Na lista, mas não citados no texto: Carrera et al. 2019, Dai et al. 2024, Izidoro et al. 2021.
- Parte I: "Nesvorný, D., Yahalomi, D., Kipping, D., Beaugé, C. 2026 (Paper I), ApJ, submitted" (assim na lista; o arXiv da Parte I já diz "ApJ, in press").

### Estado da área segundo a fonte
- Trânsitos sozinhos não fixam a distribuição de inclinações nem a multiplicidade real (FONTE, Parte I, pág. 2, citando Tremaine & Dong 2012). TTVs são uma alavanca independente porque não dependem de o companheiro transitar (pág. 3).
- Em sistemas individuais a inversão é degenerada; em populações, a estatística continua informativa (pág. 3).
- Catálogos diferentes dão retratos diferentes: o de Yahalomi et al. (2025) tem forte excesso de sinais curtos; o de Ofir et al. (2018), excesso modesto; o de Hadden & Lithwick (2017), nenhum, mas é pequeno.

### Implicações apontadas pelos autores
- Planetas detectados sozinhos pelo Kepler em geral não são solitários: têm companheiros fora do alinhamento de trânsito. Distribuições de multiplicidade dominadas por sistemas de planeta único ficam descartadas (resumo; pág. 13; conclusão 3). Isso bate com a Parte I (60-85% dos únicos com companheiros não detectados).
- Algo muda na arquitetura a partir de três planetas detectados: mais TTVs, mais pares perto de 3:2; sistemas de alta multiplicidade e baixa complexidade de lacunas "probably retained a memory of their formation conditions".
- ∼ 10% dos sistemas de alta multiplicidade teriam se formado e sobrevivido perto de cadeias ressonantes 3:2 (conclusão 5) — vínculo quantitativo para modelos de migração e captura em ressonância (Izidoro et al. 2017; Bitsch & Izidoro 2024).
- Aviso metodológico para a comunidade: sinais de TTV com período menor que cerca de 10 órbitas (ou cerca de 100 dias) em catálogos do Kepler não devem ser lidos automaticamente como planetas (nem como exoluas).

### Próximos passos apontados pelos autores
- Identificar a origem do empilhamento de período curto ("first necessary step", pág. 18).
- Investigar em detalhe o efeito da atividade estelar (pág. 17) e fazer estudo dedicado do faseamento da cadência longa (pág. 17).
- Construir modelo realista de detecção de TTVs: injetar efeitos instrumentais e astrofísicos nos tempos de trânsito do ExoMOD e recomputar as TTVs (pág. 18).
- Modelar a rampa de TTVs em períodos curtos ou filtrá-la melhor (pág. 12).
- Modelar o componente 2:1 (pág. 15) e melhorar a estatística (pág. 15).
- Só depois usar TTVs para calibrar diretamente os modelos populacionais (pág. 21).
- FONTE (Parte I, nota 1): atualizar o ExoMOD com os parâmetros estelares de Berger et al. (2026) "in the near future".

---

## 6. LACUNAS PARA O LEITOR LEIGO (conceitos a explicar)

1. Método de trânsito.
   CONTEXTO: quando a órbita de um planeta está quase de perfil para nós, ele passa na frente da estrela a cada volta e bloqueia uma fração minúscula da luz. A queda periódica de brilho revela o planeta, seu tamanho relativo à estrela e seu período orbital. Só uma pequena fração dos sistemas tem a geometria certa.
   FONTE (Parte I, pág. 2): trânsitos são cegos a planetas cujas órbitas não estão quase de perfil.

2. Telescópio espacial Kepler.
   CONTEXTO: missão da NASA lançada em março de 2009 (7 de março em UTC; noite de 6 de março no horário da Flórida) para medir a frequência de planetas pelo método de trânsito. Um fotômetro de 0,95 m de abertura vigiou continuamente mais de 150 mil estrelas em um único campo nas constelações do Cisne e da Lira por cerca de quatro anos (maio de 2009 a maio de 2013), até a falha da segunda roda de reação. Operou depois como missão K2 e foi aposentado em 30 de outubro de 2018, sem combustível. Tem mais de 2.600 planetas confirmados.
   FONTE: citado como Borucki et al. 2010; o artigo fala em "Kepler baseline", "quarters" e "long cadence" sem dar esses números.

3. DR25 e KOI.
   FONTE: DR25 é o catálogo do Kepler em que o ExoMOD foi calibrado; KOI = Kepler Object of Interest. O número depois do ponto (KOI-883.01) identifica o candidato naquela estrela.
   CONTEXTO: o DR25 (Data Release 25) é o catálogo final e uniforme da missão principal. Quantos KOIs e candidatos ele tem ao todo: não confirmado — não citar número (a memória aponta para cerca de 8 mil KOIs e 4 mil candidatos, mas não foi checado).

4. Anãs FGK.
   CONTEXTO: estrelas da sequência principal dos tipos espectrais F, G e K, isto é, parecidas com o Sol (que é G2), um pouco mais quentes ou mais frias.
   FONTE: cortes log g > 4 e 0.7 < R_*/R_⊙ < 1.6.

5. Variações do tempo de trânsito (TTVs).
   CONTEXTO: um planeta sozinho em torno da estrela é um relógio perfeito, com trânsitos em intervalos idênticos. Se há outro planeta, a atração mútua acelera e atrasa alternadamente cada um, e os trânsitos passam a chegar minutos (às vezes horas) adiantados ou atrasados em relação ao calendário ideal, a "efeméride linear". É a mesma lógica que levou a Netuno em 1846, a partir dos desvios de Urano. O método foi proposto em 2005 e o Kepler-9 (2010) foi o primeiro sistema confirmado por TTV.
   FONTE: TTVs citadas como Agol et al. 2005 e Holman & Murray 2005; a amplitude quase não depende da inclinação mútua (pág. 3); o companheiro não precisa transitar.

6. Amplitude e período de uma TTV; O-C.
   FONTE: os catálogos ajustam uma senoide aos desvios; A_TTV é a amplitude (em minutos) e P_TTV o período do vaivém.
   CONTEXTO: "O-C" (observado menos calculado) é a diferença entre o instante medido e o previsto pelo calendário ideal. P_TTV não é o período do planeta perturbador: é o ritmo lento do ciclo de adiantamentos e atrasos.

7. Período de TTV normalizado (P*_TTV).
   FONTE: P_TTV dividido pelo período orbital do planeta que transita, isto é, o período do vaivém contado em número de órbitas. P*_TTV = 10 significa um ciclo a cada dez trânsitos. Como a mediana do período orbital no Kepler é de cerca de 10 dias, P* < 10 corresponde grosso modo a P_TTV < 100 dias (pág. 10).

8. Ressonância orbital (3:2, 2:1) e cadeias ressonantes.
   CONTEXTO: dois planetas estão em ressonância de movimento médio quando seus períodos guardam razão de inteiros pequenos; em 3:2, o interno dá três voltas enquanto o externo dá duas (razão 1,5); em 2:1, duas por uma. Os puxões se repetem sempre no mesmo ponto da órbita e se somam, como empurrões ritmados em um balanço. Exemplos no Sistema Solar: Netuno e Plutão (3:2) e as luas Io, Europa e Ganimedes de Júpiter (4:2:1). Cadeia ressonante é uma sequência de vizinhos presos assim, assinatura de migração no disco de gás.
   FONTE: perto de ressonâncias as TTVs são amplificadas (pág. 9); P_j/P_j−1 ≃ 1.5 corresponde a 3:2 e ≃ 2 a 2:1.

9. Superperíodo e "tenda de circo".
   CONTEXTO: perto (mas não exatamente) de uma ressonância, o alinhamento dos dois planetas deriva devagar e a TTV oscila com o "superperíodo", análogo ao batimento de duas notas quase iguais; para uma ressonância de primeira ordem j:(j−1), o superperíodo é 1/|j/P_externo − (j−1)/P_interno| (Lithwick, Xie & Wu 2012). Quanto mais perto da razão exata, mais longo o superperíodo.
   FONTE: num gráfico de P*_TTV contra a razão de períodos P_pert/P_trans, isso desenha picos agudos nas ressonâncias, o perfil de "circus tent" (Yahalomi et al. 2025; Fig. 2). TTVs reais de planetas ficam nas lonas da tenda; as de período curto do catálogo, não.

10. Limite de Nyquist e aliasing.
    CONTEXTO: um sinal amostrado em intervalos regulares só pode ser reconstruído se variar mais devagar que duas amostras por ciclo; acima disso, a variação rápida aparece disfarçada de variação lenta — o aliasing, o mesmo efeito estroboscópico que faz rodas parecerem girar para trás no cinema.
    FONTE: há uma medida de TTV por órbita, logo o menor período detectável é P_Nyquist = 2 P_trans; tudo mais rápido é rebatido para períodos maiores. A distribuição observada tem pico justamente em 2 órbitas e cai como o esperado para sinais rebatidos (Kipping 2021; Fig. 3).

11. Periodograma de Lomb-Scargle e ΔBIC.
    CONTEXTO: o periodograma de Lomb-Scargle procura a senoide que melhor descreve dados amostrados de forma irregular e é a ferramenta padrão para achar periodicidades em séries astronômicas. O BIC (critério de informação bayesiano) compara modelos premiando o bom ajuste e punindo parâmetros a mais.
    FONTE: ΔBIC > 6 a favor da senoide sobre a linha reta = TTV significativa em Yahalomi et al. (2025); o LS tende a escolher o menor período permitido (pág. 12).

12. Modelo populacional e modelagem direta (forward modeling).
    FONTE: em vez de corrigir o catálogo observado, criam-se universos sintéticos de sistemas planetários com regras estatísticas, "observa-se" cada um com um simulador da detecção do Kepler e ajustam-se as regras até o catálogo sintético ficar indistinguível do real (três passos, pág. 2). O ExoMOD é esse modelo; foi calibrado sem usar TTVs e depois posto para prevê-las, um teste independente (pág. 21).

13. Multiplicidade observada × intrínseca; "únicos".
    FONTE: m_obs = quantos planetas o Kepler viu transitar; m_int = quantos o sistema tem de fato no domínio do modelo. Um "single" do Kepler pode ter vários irmãos fora do alinhamento.
    CONTEXTO: o excesso de sistemas com um único planeta em trânsito ficou conhecido como "dicotomia do Kepler" e motivou a hipótese de duas populações (uma de planetas solitários ou muito inclinados, outra de sistemas planos e populosos). O resultado deste artigo pesa contra uma população grande de solitários de verdade.

14. Distribuições de Poisson e de Zipf.
    CONTEXTO: a de Poisson concentra os sistemas em torno de um número médio de planetas; a de Zipf é uma lei de potência, com muitos sistemas de poucos planetas e uma cauda de sistemas populosos.
    FONTE: Poisson com λ_pl = 3-3.5 põe a grande maioria dos planetas em sistemas múltiplos; Zipf com β_zipf < 0 tem componente importante de planetas únicos (pág. 13).

15. Déficit de Momento Angular (AMD).
    CONTEXTO: diferença entre o momento angular que o sistema teria com órbitas perfeitamente circulares e coplanares e o que ele tem de fato; mede quanto as órbitas estão "excitadas" (excêntricas e inclinadas). Acima de um valor crítico, as órbitas podem se cruzar e o sistema fica instável (Laskar & Petit 2017).
    FONTE: f_AMD é a fração do AMD crítico distribuída entre os planetas; 1 = no limite da estabilidade; M228 prefere 0.62 ± 0.12.

16. Complexidade de lacunas (gap complexity).
    FONTE (Parte I): métrica de Gilbert & Fabrycky (2020), de 0 a 1; 0 = planetas igualmente espaçados em logaritmo do período ("ervilhas na vagem"), 1 = espaçamento o mais irregular possível. Sistemas de alta multiplicidade do Kepler têm complexidade baixa, e o M228 só a reproduz dando razões de períodos idealmente correlacionadas aos sistemas com cinco ou mais planetas.

17. Simulação de N corpos, integrador simplético, Swift e TTVFast.
    CONTEXTO: simulação de N corpos calcula passo a passo a gravidade mútua entre estrela e planetas. Integradores simpléticos, como o mapa de Wisdom-Holman (1991), preservam a estrutura das equações e não acumulam erro de energia, o que os tornou padrão em dinâmica planetária.
    FONTE: Swift (Levison & Duncan 1994) com rotina de trânsitos de Nesvorný et al. (2013); erro < 1 segundo nos tempos de trânsito; equivalente ao TTVFast (Deck et al. 2014).

18. MultiNest e fator de Bayes.
    CONTEXTO: MultiNest é um algoritmo de amostragem aninhada (nested sampling) que explora os parâmetros de um modelo e calcula sua evidência bayesiana; a diferença de logaritmos das evidências (Δ ln Z) diz quanto os dados preferem um modelo a outro.
    FONTE: Tabela 1; por exemplo, auxiliares com m* = 2.5 e 5.5 têm Δ ln Z ≈ −17 em relação ao M228.

19. Testes de Kolmogorov-Smirnov (KS) e Anderson-Darling (AD).
    CONTEXTO: testes que medem se duas distribuições são compatíveis; valor-p alto = não dá para distingui-las; valor-p minúsculo = são diferentes.
    FONTE: p < 10⁻⁶ entre modelo e catálogo de Yahalomi et al. (2025) (Fig. 3); p de 0,12 a 0,34 nas comparações com Hadden & Lithwick e Ofir.

20. Manchas estelares e rotação estelar.
    CONTEXTO: manchas são regiões mais frias e escuras na superfície da estrela, que giram com ela. Se o planeta passa sobre uma mancha durante o trânsito, a curva de luz ganha um calombo que deforma o trânsito e desloca o instante central medido, imitando uma TTV.
    FONTE: manchas não induzem TTVs maiores que a duração do trânsito (pág. 16); em cinco KOIs o período da "TTV" coincide com a rotação estelar (pág. 4); o filtro baseado em Kamai & Perets (2025) faz o empilhamento sumir, mas com tolerância provavelmente alta demais.

21. Cadência longa e efeito de faseamento.
    CONTEXTO: o Kepler somava a luz em exposições de cerca de 29,4 minutos (cadência longa) para a maioria das estrelas; só uma pequena parte dos alvos tinha cadência curta, de cerca de 1 minuto.
    FONTE: o artigo fala em "30 min exposure"; como o trânsito cai em fases diferentes da grade de exposições a cada órbita, o instante central medido oscila artificialmente; no teste idealizado o efeito gera 7-20 min de amplitude, insuficiente para explicar o catálogo de Yahalomi et al. (2025) (pág. 18).

22. Trimestres (quarters) e apagões.
    CONTEXTO: o Kepler girava 90 graus a cada cerca de três meses para manter os painéis solares voltados para o Sol; cada intervalo é um "quarter", e algumas estrelas ficaram sem dados em certos trimestres.
    FONTE: trânsitos em trimestres sem observação são removidos do modelo (pág. 7).

23. Exoluas.
    CONTEXTO: luas de exoplanetas; uma lua faz o planeta bambolear em torno do centro de massa comum e produz TTVs de período curto que, por aliasing, cairiam em poucos ciclos orbitais (o "corredor das exoluas" de Kipping 2021). Nenhuma exolua está confirmada; há candidatas como Kepler-1625b-i e Kepler-1708b-i.
    FONTE: exoluas aparecem só como uma das causas possíveis do empilhamento (conclusão 2); o artigo não afirma nada sobre detecção de exoluas.

24. TDVs.
    FONTE: variações da duração do trânsito; não usadas aqui; servem mais para excluir perturbadores muito inclinados (nota 2).

25. Raio terrestre e a faixa 0,5-7.
    CONTEXTO: 1 R_⊕ ≈ 6.371 km; Netuno tem cerca de 3,9 R_⊕ e Saturno cerca de 9 R_⊕. A faixa do modelo vai de planetas menores que a Terra a mundos maiores que Netuno, e exclui gigantes como Júpiter.

26. Quem são os autores (CONTEXTO; conferir antes de adjetivar).
    David Nesvorný é dinamicista do Southwest Research Institute, conhecido por trabalhos sobre a história dinâmica do Sistema Solar e por ter caracterizado planetas que não transitam via TTV. David Kipping lidera o Cool Worlds Lab em Columbia e é referência na busca por exoluas. Cristian Beaugé é dinamicista argentino de Córdoba. As afiliações estão na FONTE (pág. 1); descrições de carreira além disso: não confirmado para 2026.

27. Izidoro et al. 2017 e a hipótese de "quebrar as correntes".
    FONTE: citado como teoria de formação segundo a qual fração significativa dos planetas do Kepler pode estar perto de ressonâncias (pág. 9).
    CONTEXTO: no cenário "breaking the chains", planetas migram no disco de gás e formam cadeias ressonantes; quando o gás some, a maioria das cadeias fica instável e se desfaz em colisões, sobrando uma minoria ressonante. O primeiro autor, André Izidoro, é brasileiro, formado na UNESP. As frações exatas do artigo de 2017 e a afiliação atual dele: não confirmado — não citar números.

28. NASA Athena, NAS e XRP.
    FONTE: simulações no "NASA Athena Supercomputer", apoio da "NASA NAS computing division", verba do "NASA XRP program".
    CONTEXTO: NAS = NASA Advanced Supercomputing, no Centro de Pesquisa Ames; XRP = Exoplanets Research Program. Especificações e data de entrada em operação do Athena: não confirmado.

---

## 7. IDEIAS DE ANALOGIAS E DE CENAS DE ABERTURA

### Analogias (fiéis à física)
1. O relógio que atrasa. Um planeta sozinho é um trem que passa na plataforma sempre no mesmo minuto; com um vizinho invisível puxando, ele chega 10, 20, 100 minutos antes ou depois, num vaivém que se repete. Medir o padrão dos atrasos é deduzir o vizinho sem vê-lo — como Le Verrier com Urano e Netuno. (Cuidado: a TTV é um desvio do instante do trânsito, não mudança permanente do período.)
2. A roda que gira para trás. No cinema, a câmera fotografa 24 vezes por segundo; uma roda que gira mais rápido que isso parece rodar devagar, ou ao contrário. O Kepler "fotografa" a posição do planeta uma vez por órbita; qualquer perturbação mais rápida que duas órbitas aparece disfarçada de oscilação lenta. É o aliasing que os autores apontam como origem provável do excesso de sinais curtos.
3. O batimento de duas cordas quase afinadas. Duas cordas de violão quase na mesma nota produzem um "uá-uá" lento, tanto mais lento quanto mais próximas as notas. Dois planetas quase em ressonância 3:2 fazem o mesmo: o vaivém dos trânsitos tem um superperíodo que se alonga perto da razão exata — por isso o gráfico parece o mastro de uma tenda de circo.
4. (Reserva) O censo simulado. Para saber quantas pessoas moram em casas das quais só se veem as janelas acesas, constrói-se uma cidade de maquete, com regras de quem acende a luz, e ajusta-se a maquete até ela reproduzir a vista real. O ExoMOD é a maquete; as TTVs são um segundo teste que a maquete não tinha visto.
5. (Reserva) Empurrar o balanço. Empurrões dados sempre no mesmo ponto do vaivém se somam; é o que a ressonância faz com os puxões gravitacionais.

### Cenas de abertura
1. Berlim, noite de 23 de setembro de 1846: Johann Galle aponta o telescópio para onde as contas de Urbain Le Verrier mandavam e encontra Netuno, um planeta denunciado pelos desvios de outro. Corte para 2026: a mesma ideia aplicada a milhares de planetas de outras estrelas, com resultado duplo — os vizinhos invisíveis existem, mas boa parte dos "atrasos" catalogados não é obra deles. (CONTEXTO seguro: data, Galle, Le Verrier, Observatório de Berlim.)
2. Um planeta a centenas de anos-luz deveria cruzar o disco de sua estrela em um minuto exato; o Kepler registra o mergulho de luz vinte minutos depois. Quem atrasou o relógio? Durante uma década a resposta padrão foi "outro planeta". O artigo mostra que, em cerca de dois terços dos sinais (66%), o culpado provavelmente é outro. (Não usar a palavra "mergulhar" como metáfora de texto; aqui é só rascunho de cena.)
3. Uma sala de cinema, um faroeste, a roda da diligência girando ao contrário. A ilusão tem nome — aliasing — e talvez engane os astrônomos em centenas de sinais do catálogo do Kepler: há uma única "fotografia" por órbita, e o que varia mais rápido que isso aparece disfarçado.

---

## 8. INVENTÁRIO VISUAL

O artigo tem 13 figuras numeradas (Figs. 1 a 13), todas no fim do manuscrito, uma por página (págs. 26-38), cada uma embutida como imagem raster única. Não há esquemas, figuras de apêndice nem resumo gráfico. Há uma tabela (Tabela 1, pág. 25), que não entra. Checagem página a página: págs. 1-25 não têm nenhuma imagem (só texto, uma equação e a tabela). Arquivos: `imagens/fig01.png` a `imagens/fig13.png`. Nas figuras, o que as legendas chamam de "blue" aparece em azul-claro (ciano).

- fig01 — "Fig. 1" — pág. 26 — Legenda original: "Fig. 1.— The TTV amplitude and TTV period normalized by the orbital period of the transiting planet, P*_TTV = P_TTV/P_trans. TTVs obtained from M219 are shown as red dots. There are many model TTV points shown here because they were generated from a large ensemble of model systems. The black dots in the left panel are the original analysis of Holczer et al. (2016) TTV data from Yahalomi et al. (2025). The black dots in the right panel are the TTV data from Hadden & Lithwick (2017)."
- fig02 — "Fig. 2" — pág. 27 — "Fig. 2.— Following Yahalomi et al. (2025), we plot the normalized TTV period, P*_orb = P_TTV/P_trans, where P_trans is the orbital period of a transiting planet with the TTV period P_TTV, with respect to the orbital period ratio P_pert/P_trans, where P_pert is the perturbing's planet orbital period (i.e., the one causing the measured TTVs). The red dots, which follow the circus tent profile at resonances, as expected from Yahalomi et al. (2025), are obtained from M219. This generalizes the original result of Yahalomi et al. (2025) to systems with multiplicities higher than two. The black dots in the top panel are from the original analysis of Holczer et al. (2016) TTV data from Yahalomi et al. (2025). The black dots in the bottom panel show the TTV data from Hadden & Lithwick (2017)."
- fig03 — "Fig. 3" — pág. 28 — "Fig. 3.— The distribution of TTV periods, normalized by the orbital periods, for Kepler planets with significant TTVs (blue histogram and blue line; A_TTV > 10 min; Yahalomi et al. 2025). The two plots show the differential (left) and cumulative distribution functions (right). The red lines are the distributions obtained from M219. The model and measured distributions are clearly different from each other (Kolmogorov-Smirnov and Anderson-Darling test p-values < 10^−6). The dashed line in the left panel is Pr(P*_TTV) ∝ (P*_TTV)^2, as expected if the distribution for P*_TTV > 2 is aliased from frequencies above the Nyquist limit (Kipping 2021)."
- fig04 — "Fig. 4" — pág. 29 — "Fig. 4.— The probability that a TTV planet in Yahalomi et al. (2025) shows TTVs due to the dynamical interaction of planets. Our two component mixing model is described in Section 3.1. Here we only consider A_TTV > 10 min. Panel (a) shows the probability as a function of the normalized TTV period, P*_orb = P_TTV/P_trans, and panel (b) shows the probability as a function of P_TTV. The long-period TTVs with P*_orb > 10 (or P_TTV > 100 d) are more likely to be dynamical, whereas the short-period TTVs with P*_orb < 10 (or P_TTV < 100 d) are more likely to have a different origin."
- fig05 — "Fig. 5" — pág. 30 — "Fig. 5.— The TTV amplitude and TTV period normalized by the orbital period of the transiting planet, P*_TTV = P_TTV/P_trans, where P_trans is the orbital period of a transiting planet with the TTV period P_TTV, TTVs obtained from M219 (left panel, Poisson) and M221 (right panel, Zipfian) are shown as red dots. The Poisson and Zipfian multiplicity models imply similar TTV distributions. The black dots show our new analysis of Holczer et al. (2016) TTV data that ignored terms with P_TTV/P_orb < 10."
- fig06 — "Fig. 6" — pág. 31 — "Fig. 6.— The TTV period normalized by the orbital period (P*_TTV, top), TTV amplitude (A_TTV, middle), and orbital period ratio between the Kepler planets showing significant long-period TTVs (blue histograms and blue lines; P*_TTV > 10, A_TTV > 10 min; Yahalomi et al. 2025). The two columns of plots show the differential (left) and cumulative distribution functions (right). The red lines are the distributions obtained from M219."
- fig07 — "Fig. 7" — pág. 32 — "Fig. 7.— The fraction of detected planets showing significant TTVs as a function of observed multiplicity, f_TTV(m_obs). The four panels show the results for M219 (top left), M220 (top right), M221 (bottom left), and M222 (bottom right); the red lines are the model TTV fractions. The Kepler TTV data from our new analysis of Holczer et al. (2016) are shown as the blue histograms."
- fig08 — "Fig. 8" — pág. 33 — "Fig. 8.— TTVs from M228 (m* = 4.5, f_AMD = 0.623 and f_3:2 = 0.1) are compared with Hadden & Lithwick (2017): the TTV period normalized by the orbital period (P*_TTV, top row), TTV amplitude (A_TTV, second row), and orbital period ratio between the neighbor planets showing significant TTVs – the bottom two rows for m_obs = 3 (11 cases) and m_obs ≥ 4 (9 cases). We do not plot the results for m_obs = 2, where Hadden & Lithwick (2017) only had two cases. The two columns of plots show the differential (left) and cumulative distribution functions (right)."
- fig09 — "Fig. 9" — pág. 34 — "Fig. 9.— The period ratio between neighbor planets showing significant TTVs (A_TTV > 10 min). The two columns of plots show the differential (left) and cumulative distribution functions (right). The three rows of plots show m_obs = 2 (top; 28 cases in Holczer et al. 2016; blue histograms and blue lines), m_obs = 3 (middle; 11 cases) and m_obs ≥ 4 (bottom; 25 cases). The red lines show the results from M228 (m* = 4.5, f_AMD = 0.623 and f_3:2 = 0.1)."
- fig10 — "Fig. 10" — pág. 35 — "Fig. 10.— The TTV amplitude and TTV period normalized by the orbital period of the transiting planet, P*_TTV = P_TTV/P_trans. The black dots is the analysis of Ofir et al. (2018). The model TTVs obtained from M228 are shown as red dots. No cut was applied here to eliminate the short-period TTVs."
- fig11 — "Fig. 11" — pág. 36 — "Fig. 11.— TTVs from M228 (Poisson multiplicity, m* = 4.5, f_AMD = 0.623 and f_3:2 = 0.1) are compared with Ofir et al. (2018): the TTV period normalized by the orbital period (P*_TTV, top row), TTV amplitude (A_TTV, second row), and orbital period ratio between neighbor planets showing significant TTVs – the bottom three rows for m_obs = 2 (8 cases), m_obs = 3 (14 cases) and m_obs ≥ 4 (8 cases). The two columns of plots show the differential (left) and cumulative distribution functions (right)."
- fig12 — "Fig. 12" — pág. 37 — "Fig. 12.— The orbital period and TTV amplitude of planets with P*_TTV < 10 (left panel) and P*_TTV > 10 (right panel). TTVs obtained from M228 are shown as red dots. The black dots are the original analysis of Holczer et al. (2016) TTV data from Yahalomi et al. (2025)."
- fig13 — "Fig. 13" — pág. 38 — "Fig. 13.— The distribution of TTV periods, normalized by the orbital period of transiting planets, for Kepler planets (blue histogram and blue line; Yahalomi et al. 2025). Following the method described in Section 4, we aggressively removed all planets with TTVs that can potentially result from stellar rotation or its aliases. The two plots show the differential (left) and cumulative distribution functions (right). The red lines are the distributions obtained from M228."

Sugestão de uso editorial: fig01 (o empilhamento), fig02 (a tenda de circo), fig03 e fig13 (antes e depois do filtro de rotação estelar), fig04 (o limiar de 10 órbitas), fig07 (únicos × duplos × triplos) e fig09 (o pico em 3:2) carregam a narrativa; as demais são de apoio técnico, mas todas foram extraídas.

Direitos: o preprint está sob a licença não exclusiva de distribuição do arXiv, que não concede a terceiros direito de reúso (não é Creative Commons). A reprodução das figuras se apoia em uso jornalístico com crédito integral: "Crédito: Nesvorný et al. (2026), ApJ (no prelo), arXiv:2608.28550 · reprodução para fins jornalísticos, direitos reservados aos autores". A decisão final é da redação (ver FASE 6.3 da skill).

---

## 9. ALERTAS DE APURAÇÃO (inconsistências e armadilhas da própria fonte)

1. Sinal do expoente no perfil de aliasing. O PDF imprime Pr(P*_TTV) ∝ (P*_TTV)² em três lugares (pág. 11, pág. 18 e legenda da Fig. 3), mas a curva tracejada da Fig. 3 decresce com o período. CONTEXTO: o resultado de Kipping (2021) equivale a uma distribuição uniforme em frequência, que em período cai com o inverso do quadrado; tudo indica sinal de menos perdido na composição. Recomendação: descrever em palavras ("cai rapidamente à medida que o período aumenta, como previsto para sinais rebatidos"), sem citar o expoente.
2. "Yahalomi et al. (2016)" aparece na pág. 15 (Fig. 9) e na conclusão 3 (pág. 19), e "Ofir et al. (2016)" na pág. 15. Não existem na lista de referências; pelo contexto são Yahalomi et al. (2025) — a reanálise do catálogo Holczer et al. (2016) — e Ofir et al. (2018). Usar 2025 e 2018.
3. Legendas das Figs. 2 e 4 escrevem "P*_orb = P_TTV/P_trans"; no texto a mesma grandeza é P*_TTV. É a mesma coisa (período de TTV normalizado).
4. Legenda da Fig. 9: "m_obs = 3 (middle; 11 cases)". O histograma do painel do meio soma perto de 38 pares (contagem visual das barras), não 11; os números 28 (m_obs = 2) e 25 (m_obs ≥ 4) batem com os painéis. "11 cases" parece herdado da Fig. 8. Não citar esse 11 da Fig. 9.
5. MultiNest citado no texto como "Feroz & Hobson 2018, Feroz et al. 2019" (pág. 2); a lista de referências traz 2008 e 2009 (os anos corretos dos artigos do MultiNest).
6. Citados no texto e ausentes da lista de referências: Lithwick et al. 2012, Carter et al. 2008, Lammers & Winn 2026, Deck et al. 2013. Não inventar título, periódico nem volume para eles.
7. f_AMD do M228: 0.62 ± 0.12 no texto (pág. 8), 0.623 nas legendas; na Parte I, 0.62 +0.12/−0.10 no corpo e ≃ 0.62 ± 0.12 nas conclusões. Usar "0,62 ± 0,12".
8. "As T_dur ∝ P_orb" (pág. 16) é formulação frouxa. CONTEXTO: para órbitas circulares em torno de uma mesma estrela, a duração do trânsito cresce com a raiz cúbica do período. Escrever "a duração do trânsito aumenta com o período orbital", não "é proporcional".
9. Tamanhos de amostra: não confundir 1441 (KOIs com ΔBIC > 6 em Yahalomi et al. 2025), 958 (desses, no domínio do ExoMOD), 502 (com TTV longa, na nova análise), 687 (com P_TTV < 100 d no catálogo de Yahalomi), 260 (sinais de longo prazo de Holczer et al. 2016), 218 (Ofir), 60 KOIs e 22 pares (Hadden & Lithwick), 873 e 291 (filtro de rotação).
10. As porcentagens 66%/34% (Kepler) e 12%/88% (M219) valem para TTVs com A_TTV > 10 min. As 70% e 51% são frações de sinais curtos por multiplicidade observada (m_obs = 1 e m_obs = 4).
11. "15-18%" é a fração de planetas detectados com TTV longa significativa (P*_TTV > 10, A_TTV > 10 min, P_TTV < 1000 d) em sistemas com 3, 4 e 5 planetas detectados; não é fração de sistemas em ressonância. O "∼ 10%" refere-se a sistemas de alta multiplicidade intrínseca (m_int ≥ 5) perto de 3:2 e vem de um parâmetro escolhido por tentativa e erro.
12. A fonte não dá a fração numérica de planetas únicos e duplos com TTV longa; diz apenas que são parecidas, f_TTV(2) ∼ f_TTV(1). Os valores de cerca de 7-8% lidos na Fig. 7 são leitura visual deste dossiê; se usados, dizer "cerca de" e atribuir ao gráfico.
13. O artigo não anuncia descoberta de planeta, de exolua nem de sistema específico; é um estudo estatístico de população. Os únicos objetos nomeados são os KOIs 203.01, 217.01, 883.01, 895.01 e 1074.01 (TTVs espúrias ligadas à rotação estelar) e, por remissão à Parte I, o KOI-82 (Kepler-102, identificação dada só na Parte I).
14. Status de publicação: "ApJ, in press" segundo o arXiv; sem volume, páginas ou DOI do periódico. A Parte I aparece na lista de referências deste artigo como "ApJ, submitted", embora o arXiv dela também diga "in press". Escrever "aceito para publicação no The Astrophysical Journal (no prelo)".
15. O post do Astrobiology.com não acrescenta nada ao resumo; não há declarações de autores, comunicado de imprensa nem imagem de divulgação. Qualquer aspa tem de ser tradução de frase do artigo.
16. Datas: preprint de 28 de agosto de 2026; post do Astrobiology.com de 5 de dezembro de 2026. Não escrever que o estudo "foi publicado nesta semana".
17. Fig. 13 × texto: a pág. 17 diz que 291 planetas sobrevivem ao filtro de rotação estelar e que a Fig. 13 compara "these planets" com o ExoMOD, mas as barras do histograma da Fig. 13 somam cerca de 130 (contagem visual). É provável que a figura aplique também o corte A_TTV > 10 min, como a Fig. 3, mas a legenda não diz. Usar "291 planetas sobreviveram ao filtro" (texto) sem afirmar que o histograma mostra 291.
18. Qualidade das figuras: todas estão embutidas no PDF como imagens raster de baixa resolução (de 477 a 837 pixels de largura no original). Os recortes foram gerados a 300 dpi, mas isso apenas amplia o original; letras e pontos aparecem levemente serrilhados, sobretudo nas Figs. 1, 3, 5, 6, 8, 10, 11, 12 e 13. Não há versão vetorial nem figuras de editora disponíveis.
19. Rótulos internos das figuras estão em inglês ("TTV amplitude (min)", "TTV period/orbital period", "Number", "CDF", "Observed multiplicity m_obs", "Orbital period ratio"); as legendas em português explicam os eixos. "CDF" = função de distribuição acumulada.
