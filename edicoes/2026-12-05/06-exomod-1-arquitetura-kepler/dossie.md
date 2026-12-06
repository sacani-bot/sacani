# DOSSIÊ — ExoMOD I. A Forward Model for the Orbital Architecture of Kepler Multi-Planet Systems

Matéria 06 da edição de 5 de dezembro de 2026 · apuração fechada em 6 de dezembro de 2026
Fonte lida na íntegra: `paper.pdf` (50 páginas; texto nas p. 1–27, agradecimentos e referências nas p. 28–32, tabelas nas p. 33–36, figuras nas p. 37–50; não há apêndices nem material suplementar no diretório de fontes), `abs.html` (página do arXiv) e `astrobiology_post.txt`.
Convenção de páginas: número da página do PDF (coincide com o número impresso "– N –" no alto de cada página).
Convenção de notação: as letras caligráficas do artigo (conjuntos de planetas e modelos) aparecem aqui como M_obs, M_int, D_kep, M_219 etc.; C é a complexidade de lacunas (*gap complexity*); R⊕ é o raio da Terra; "d" é dia.
Marcação: tudo o que está nas seções 1 a 5 e 8 vem da fonte, salvo quando marcado **CONTEXTO**. Na seção 6, cada item traz **FONTE** e **CONTEXTO** separados. "Cálculo próprio" indica conta feita pela apuração a partir de números da fonte ou de constantes consolidadas; não é dado do artigo.

---

## 1. FATO CENTRAL

Uma equipe liderada por David Nesvorný (Southwest Research Institute, Boulder, EUA), com Daniel A. Yahalomi (MIT), David Kipping (Columbia University) e Cristian Beaugé (Universidad Nacional de Córdoba, Argentina), apresentou em preprint de 28 de agosto de 2026 (arXiv:2608.28548, aceito pelo The Astrophysical Journal, "in press") o ExoMOD, um modelo populacional que cria sistemas planetários sintéticos, simula como o telescópio espacial Kepler os teria detectado e ajusta o resultado ao catálogo DR25 (2.761 planetas em torno de 107.983 anãs FGK), concluindo que uma estrela desse tipo abriga em média ≃ 2,4 ± 0,2 planetas com raio entre 0,5 e 7 raios terrestres e período entre 3 e 300 dias, que há cerca de 50% de chance de o Kepler ter perdido ao menos um planeta interno ou intermediário em cada sistema detectado e que os sistemas mais populosos e regularmente espaçados "provavelmente guardaram uma memória" das condições em que se formaram — o que importa porque o método de trânsito só enxerga órbitas quase de perfil e, sozinho, não distingue "planetas que não existem" de "planetas que não transitam".

---

## 2. INVENTÁRIO DE DADOS (na ordem das seções da fonte)

### 2.0 Identificação (p. 1; abs.html; astrobiology_post.txt)

- Título: "ExoMOD I. A Forward Model for the Orbital Architecture of Kepler Multi-Planet Systems" (p. 1).
- Autores e afiliações, como na p. 1: David Nesvorný (1), Daniel A. Yahalomi (2,3), David Kipping (4), Cristian Beaugé (5).
  - (1) Solar System Science & Exploration Division, Southwest Research Institute, 1301 Walnut Street, Suite 400, Boulder, CO 80302, USA.
  - (2) MIT Kavli Institute for Astrophysics and Space Research, 70 Vassar Street, Cambridge, MA 02139, USA.
  - (3) Juan Carlos Torres Postdoctoral Fellow (é uma bolsa de pós-doutorado, não uma instituição; os agradecimentos, p. 28, dizem "Juan Carlos Torres Postdoctoral Fellowship at the Massachusetts Institute of Technology").
  - (4) Department of Astronomy, Columbia University, 550 W 120th Street, New York, NY 10027, USA.
  - (5) Instituto de Astronomía Teórica y Experimental (IATE), Observatorio Astronómico, Universidad Nacional de Córdoba, Laprida 854, X5000BGR Córdoba, Argentina.
- Grafia: o PDF traz "Nesvorný" e "Beaugé" com acentos; os metadados do arXiv e o post do Astrobiology.com trazem "Nesvorny" e "Beauge" sem acentos. Usar a grafia do PDF.
- arXiv:2608.28548v1 [astro-ph.EP], 28 Aug 2026 (margem da p. 1). Página do arXiv: enviado por David Nesvorny, "[v1] Fri, 28 Aug 2026 17:23:47 UTC (928 KB)"; "Comments: ApJ, in press"; assuntos: Earth and Planetary Astrophysics (astro-ph.EP); Instrumentation and Methods for Astrophysics (astro-ph.IM); DOI do preprint: https://doi.org/10.48550/arXiv.2608.28548; licença: http://arxiv.org/licenses/nonexclusive-distrib/1.0/.
- Não há DOI de periódico, volume nem páginas na fonte. O rodapé da p. 32 diz "This preprint was prepared with the AAS LATEX macros v5.0." Os agradecimentos mencionam "the anonymous reviewer" (p. 28), coerente com artigo já revisado.
- Post de origem: Astrobiology.com, 5 de dezembro de 2026, assinado por Keith Cowing; o texto do post é o resumo (*abstract*) do artigo, sem acréscimos. URL: https://astrobiology.com/2026/12/05/exomod-i-a-forward-model-for-the-orbital-architecture-of-kepler-multi-planet-systems/
- O significado da sigla "ExoMOD" não é explicado em nenhum ponto da fonte.
- Série: este é o "Paper I". O "Paper II" (TTVs) é citado como "Nesvorný et al., submitted" (p. 3). **CONTEXTO (referência cruzada, PDF da matéria 07):** o Paper II é arXiv:2608.28550, "ExoMOD II. A Statistical Model of Transit Timing Variations in Kepler Multi-Planet Systems", com uma quinta autora, Sarah C. Millholland (MIT).

### 2.1 Resumo (p. 1–2)

- Observações de trânsito só detectam planetas com orientação favorável, quase de perfil ("near edge-on"), o que deixa "much freedom for various interpretations" sobre a arquitetura real dos sistemas.
- O trabalho faz modelagem direta (*forward modeling*) das observações de trânsito do telescópio Kepler para caracterizar as propriedades orbitais de sistemas planetários próximos de suas estrelas ("close-in").
- Escolhas: distribuições subjacentes de raios, massas e períodos orbitais; excitação orbital parametrizada pelo Déficit de Momento Angular (Angular Momentum Deficit, AMD); método acurado de detecção de trânsitos. Ajustes aos dados DR25 do Kepler executados com o MultiNest.
- Resultados do resumo: (a) as distribuições de período orbital de "singles" e "multis" do Kepler são estatisticamente diferentes — "possibly a consequence of Kepler's observational baseline"; (b) a distribuição observada de complexidade de lacunas é reproduzida quando os planetas de sistemas de alta multiplicidade (m ≥ 5) recebem razões de período "ideally correlated"; (c) os sistemas de alta multiplicidade "probably retained a memory of their formation conditions"; (d) a complexidade de lacunas também ajuda a restringir a distribuição de AMD; (e) sistemas com monotonicidade de raios positiva tipicamente abrigam planetas menores, como esperado se a monotonicidade for influenciada por não detecções; (f) uma anã FGK no campo do Kepler deve abrigar ≃ 2.4 ± 0.2 planetas em média com raios 0.5 < Rpl/R⊕ < 7 e períodos 3 < Porb < 300 d; (g) para um sistema detectado, há "roughly a 50% chance" de que o Kepler tenha perdido ao menos um planeta interno ou de período intermediário.

### 2.2 Introdução (p. 2–3)

- Trânsitos são "cegos" a planetas cujas órbitas não são quase perpendiculares ao plano do céu.
- Em sistemas multiplanetários, a probabilidade de detecção depende da inclinação mútua das órbitas: se perfeitamente alinhadas, detectar um planeta externo garante detectar todos os internos (desde que grandes o bastante para produzir sinal fotométrico); se as inclinações mútuas forem muito grandes, as probabilidades de detecção dos planetas do mesmo sistema são "essentially unrelated".
- Pergunta central (p. 2): não vemos mais planetas num sistema porque as inclinações mútuas são grandes ou porque esses planetas não existem?
- Velocidades radiais (RV) de acompanhamento poderiam resolver, mas "many Kepler stars are too faint for precise Doppler measurements".
- A degenerescência entre inclinação mútua e multiplicidade é tratada com modelos em que os parâmetros seguem distribuições específicas. Exemplos citados: distribuição de Rayleigh para inclinações (Fabrycky & Winn 2009, Lissauer et al. 2011, Fang & Margot 2012, Dawson et al. 2016, Zhu et al. 2018, Mulders et al. 2018); duas categorias de planetas, de baixa e alta inclinação (He et al. 2019); critérios informados pela dinâmica, distribuição baseada em AMD (He et al. 2020). Multiplicidade intrínseca modelada com distribuições dicotômica, de Poisson e de Zipf (Sandford et al. 2019 e referências).
- Essas escolhas "often lead to different results and interpretations" (Zhu & Dong 2021). Núcleo do problema: a fotometria de trânsito sozinha não restringe de modo único a distribuição de inclinações e/ou a multiplicidade (Tremaine & Dong 2012).
- Ideia principal: desenvolver um modelo populacional dos planetas do Kepler, o ExoMOD, e usá-lo para prever estatisticamente Variações do Tempo de Trânsito (TTVs) causadas pela interação gravitacional entre planetas. O algoritmo e a análise de TTV ficam para o Paper II, que comparará as previsões com TTVs inferidas dos dados do Kepler (Holczer et al. 2016, Hadden & Lithwick 2017, Ofir et al. 2018, Yahalomi et al. 2025).
- Quatro elementos do ExoMOD descritos no Paper I: (1) catálogo de entrada de estrelas e planetas do Kepler (Seção 2.1); (2) descrição das propriedades intrínsecas dos sistemas (2.2); (3) módulo de detecção de trânsitos (2.3); (4) inferência bayesiana para seleção de modelos e estimativa de parâmetros (2.4). Resultados na Seção 3, taxa de ocorrência na Seção 4, conclusões na Seção 5.

### 2.3 Catálogo de entrada — Seção 2.1 (p. 3–4)

- Conjunto de dados D_kep: catálogo de Kepler Objects of Interest (KOI) do Kepler DR25, baixado do NASA Exoplanet Archive (Akeson et al. 2013, Christiansen et al. 2025).
- Filtros: só KOIs cuja "Disposition using Kepler Data" não seja FALSE POSITIVE; anãs FGK definidas por gravidade superficial log g > 4 (cgs) e raio estelar 0.7 < R∗/R⊙ < 1.6; candidatos com raio físico estimado 0.5 < R/R⊕ < 7 e período orbital 3 < Porb < 300 d; ao menos três trânsitos observados.
- Comparação de cortes: Mulders et al. (2018) usaram 0.5 < R/R⊕ < 6 e 2 < Porb < 400 d; He et al. (2019, 2020, 2021) usaram 0.5 < R/R⊕ < 10 e 3 < Porb < 300 d.
- Nota 1 (p. 3): o catálogo DR25 não incorpora os parâmetros estelares baseados no Gaia de Berger et al. (2020) nem a atualização de Berger et al. (2026); lista as propriedades estelares usadas pelo *pipeline* original do DR25. "This is not ideal", mas facilita a comparação com estudos anteriores. "We will update ExoMOD with the data from Berger et al. (2026) in the near future."
- Resultado da seleção (p. 4): n(D_kep) = 2761 planetas no total, "most of which are dispositioned as CONFIRMED".
- Por multiplicidade observada (número de planetas, não de sistemas): n(D_kep,1) = 1591 solitários (m = 1); n(D_kep,2) = 657; n(D_kep,3) = 327; n(D_kep,4) = 129; n(D_kep,5) = 45; n(D_kep,6) = 12; n(D_kep,m) = 0 para m ≥ 7. (Soma: 2761, conferida.)
- Para cada planeta foram registrados: (1) multiplicidade observada do sistema; (2) período orbital Porb; (3) raio inferido Rpl; (4) profundidade do trânsito δ; (5) duração do trânsito Tdur; (6) razão sinal-ruído (SNR) da detecção. Para sistemas com m ≥ 2: (7) razão de períodos de vizinhos fP = Pj/Pj−1 e (8) razão de raios fR = Rj/Rj−1 (j externo, j−1 interno).

### 2.4 Modelo direto — Seção 2.2 (p. 4–11)

- O modelo intrínseco M_int envolve "a number of semi-arbitrary choices", porque a descrição estatística das arquiteturas intrínsecas tem "considerable uncertainty" (Tremaine & Dong 2012). Simulações de formação planetária poderiam informar, mas envolvem parâmetros físicos desconhecidos (por exemplo, migração em discos protoplanetários) e "do not have the required predictive power" (Izidoro et al. 2021). Por isso os autores adotam vários modelos e usam seleção bayesiana de modelos.

**2.2.1 Parâmetros estelares (p. 4–5)**
- Seguindo Sandford et al. (2019), consulta aos alvos do Kepler com os mesmos filtros (Mathur et al. 2017, Berger et al. 2018): 107,983 anãs FGK.
- Só se estuda a população combinada de anãs F, G e K, sem distinção entre tipos (cf. He et al. 2021).
- Para montar um sistema, sorteia-se uma estrela do catálogo filtrado: dá o raio R∗, a massa M∗ e o registro dos trimestres (*quarters*) do Kepler em que a estrela foi observada, usados para determinar a detectabilidade de cada planeta.

**2.2.2 Multiplicidade (p. 5–6)**
- Um sistema de m planetas é injetado em torno de cada estrela-alvo. Distinção entre multiplicidade intrínseca (planetas) e observada ("tranets", planetas que transitam).
- Distinção entre multiplicidade de sistema (m^sys) e multiplicidade de planeta (m^pla, propriedade de cada planeta: quantos planetas há no sistema a que pertence); Pr(m^pla) ∝ m^sys Pr(m^sys). O artigo usa sempre a multiplicidade de planeta. Consequência prática: histogramas e contagens por multiplicidade contam planetas, não sistemas.
- Modelo 1: Poisson truncada, Pr(m|λpl) = λpl^m exp(−λpl)/m! para 0 ≤ m ≤ m_max, com m_max = 10 (Eq. 1). λpl é o número médio de planetas por sistema na Poisson não truncada; inclui estrelas sem planetas (m_int = 0). A inferência sobre a taxa global "sensitively depends on the choice of the planet multiplicity model" e de suas implicações para o número de estrelas sem planetas.
- Modelo 2: Zipf (lei de potência discreta), Pr(m|βzipf) ∝ m^βzipf para 1 ≤ m ≤ m_max (Eq. 2). Nesse caso todas as estrelas têm ao menos um planeta. Sandford et al. (2019) encontraram βzipf = −1.86 ± 0.3, favorecendo fortemente baixas multiplicidades, e apontaram que uma distribuição dicotômica (por exemplo, Ballard & Johnson 2016) não é necessária para explicar o Kepler.

**2.2.3 Raios (p. 6–8)**
- Raio do planeta mais interno, 0.5 ≤ R1 ≤ 7 R⊕, segue lei de potência quebrada: Pr(R1) ∝ R1^(−αR) para R1 ≤ Rbreak e ∝ R1^(−βR) para R1 > Rbreak (Eqs. 3–4; Youdin 2011, Howard et al. 2012, Petigura et al. 2013, Mulders et al. 2018).
- Covariância "peas-in-a-pod" (Millholland et al. 2017, Weiss et al. 2018, Murchikova & Tremaine 2020, Weiss et al. 2022, Otegi et al. 2022, Goyal & Wang 2022): raios dos planetas externos Rj sorteados em torno de R1. Primeiro com distribuição normal de média R1 e desvio σR (Eq. 5); como as caudas da normal "are not heavy enough", adotou-se a distribuição t de Student com νR = 0.5, reescalada para a variância σR (Eq. 6).
- Nota 3 (p. 7): a distribuição log-normal agrupada de He et al. (2020) foi testada e não deu ajustes aceitáveis às razões de raio.
- A lei de potência dupla captura a virada na ocorrência em torno dos raios de mini-Netunos (Fressin et al. 2013, Petigura et al. 2013, Foreman-Mackey et al. 2014). Não inclui o vale de raios de Fulton et al. (2017), que "should not be influential enough to significantly affect our study" (He & Ford 2026).
- As distribuições de raio em sistemas solitários e múltiplos são quase idênticas (Lissauer et al. 2024); por isso Pr(R) não depende de m_int no modelo.
- Vários estudos acharam planetas maiores preferencialmente externos aos menores (Ciardi et al. 2013, Millholland et al. 2017, Kipping 2018, Weiss et al. 2018). Modelos com ordenação estrita (Rj/Rj−1 > 1) foram testados e desfavorecidos: produziam preferência forte demais. Decisão: ignorar qualquer correlação intrínseca entre tamanho e período. A ordenação surge em M_obs porque planetas mais distantes têm menos trânsitos, menor SNR e tendem a precisar ser maiores para ser detectados; esse efeito "contributes [to] the observed radius-period monotonicity but may not fully explain it".
- Limitação declarada: a abordagem "ignores any size ordering of planets with orbital radius" (p. 7).

**2.2.4 Massas (p. 8)**
- Massas calculadas dos raios: Mj = 0.972 Rj^3.58 para Rj < 1.23 R⊕ (Eq. 7) e Mj = 1.437 Rj^1.70 para Rj > 1.23 R⊕ (Eq. 8), de Chen & Kipping (2017). As unidades não são escritas nas equações; subentendem-se massas e raios terrestres (**CONTEXTO**: é a convenção de Chen & Kipping 2017).
- Outras prescrições testadas (Wolfgang et al. 2016, Ning et al. 2018, Otegi et al. 2020, Müller et al. 2024) "did not significantly influence the results".

**2.2.5 Períodos orbitais (p. 8–9)**
- Período do planeta mais interno, 3 d < P1 < 300 d, sorteado de lei de potência quebrada: Pr(P1) ∝ P1^(−αP) para P1 ≤ Pbreak e ∝ P1^(−βP) para P1 > Pbreak (Eqs. 9–10; Mulders et al. 2018). A quebra reflete o achatamento observado da ocorrência de sub-Netunos em torno de dez dias de período (Howard et al. 2012, Mulders et al. 2015), "possibly due [to] the inner disk edge or planet trap" (Millan-Gabet et al. 2007).
- Raio de Hill de vizinhos j e j−1: RH = [(Mj + Mj−1)/(3M∗)]^(1/3) a_(j−1) (Eq. 11). O planeta j ≥ 2 é colocado a um múltiplo fH de raios de Hill além do anterior: aj = a_(j−1) + fH RH (Eq. 12). fH segue distribuição normal de média µH e desvio ΣH (Eq. 13); relata-se a variância normalizada σH = ΣH/µH.
- O método foi desenhado para produzir a distribuição aproximadamente log-normal de períodos (Malhotra 2015) e as razões de período do Kepler. Diferença em relação a He et al. (2019, 2020, 2021), que distribuíam todos os planetas com log-normal.
- Observação da apuração: nas Tabelas 2, 4, 5, 6 e 7 o parâmetro (2) aparece como "fH" (valores entre 26.69 e 30.9, limites 15–35); pelo texto, trata-se da média µH da distribuição de fH.

**2.2.6 Modelo de AMD (p. 9–11)**
- Usa-se o modelo de AMD de He et al. (2020) para atribuir excentricidades e inclinações mútuas.
- Ao colocar cada planeta j, verifica-se a estabilidade do par em órbitas circulares (Wisdom 1980, Deck et al. 2013): com µj = Mj/M∗ e αj = a_(j−1)/aj < 1, exige-se αj < αcrit = 1 − 1.46(µ_(j−1) + µj)^(2/7) (Eq. 14). Se falha, o planeta é rejeitado e sorteia-se novo aj.
- AMD crítico do sistema segundo Laskar & Petit (2017) e Petit et al. (2017), com duas condições: (i) mesmo que todo o AMD seja transferido a um par de planetas, as órbitas não se cruzam e não há colisão; (ii) todos os pares são estáveis contra a sobreposição de ressonâncias de movimento médio (MMRs). AMDcrit é o máximo de AMD, para dadas massas e semieixos, compatível com órbitas estáveis.
- AMD total: AMDtot = fAMD × AMDcrit (Eq. 15), com fAMD = 0.3 ou 1 fixos nos modelos-base; nos modelos auxiliares, fAMD é parâmetro livre — o que só dá resultado com sentido se a complexidade de lacunas (Gilbert & Fabrycky 2020) entrar no ajuste.
- Equipartição: cada planeta recebe AMDj = AMDtot/m_int. Consequência: planetas mais massivos têm órbitas menos excitadas, como em simulações dinâmicas (Izidoro et al. 2017, 2021; Hansen & Murray 2012, 2013). Excentricidades ej e inclinações mútuas ij calculadas de AMDj pelo método de He et al. (2020; Eq. 33 deles).
- Para m_int = 1: i1 = 0 e excentricidade com distribuição de Rayleigh de parâmetro σe (⟨e1⟩ = σe √(π/2)); resultados insensíveis a σe (valor fixado: σe = 0.25, Tabela 2).
- Nota 4 (p. 10): o modelo de AMD é aplicado só a planetas próximos; desconsideram-se planetas grandes (R/R⊕ > 7) em órbitas largas (Porb > 300 d). "The terrestrial planets in the solar system are AMD-unstable, when the AMD is computed over all eight planets, because the outer planets represent a large AMD buffer." O modelo é "only approximate".
- Nota 5 (p. 10): fAMD = 1 se aplicaria a sistemas que começam com AMD alto, passam por órbitas cruzadas e colisões e chegam à estabilidade perto de AMDcrit; se, ao contrário, os planetas migraram em órbitas quase circulares e coplanares para cadeias ressonantes compactas (Izidoro et al. 2017, 2021; Goldberg & Batygin 2022), o AMD resultante seria pequeno.
- Análises anteriores de durações de trânsito normalizadas sugerem excentricidades menores em sistemas de maior multiplicidade (Steffen et al. 2010, Fang & Margot 2012, Fabrycky et al. 2014, He et al. 2019, 2020); a mesma correlação inversa aparece em dados de velocidade radial (Limbach & Turner 2015, Zinzi & Turrini 2017). No modelo, isso surge porque o AMD total é dividido entre m_int órbitas.

### 2.5 Detecção de trânsitos — Seção 2.3 (p. 11)

- Viés geométrico: sorteia-se a posição de um observador distante na esfera celeste e calcula-se o parâmetro de impacto bj de cada planeta; planetas com bj < 1 satisfazem a condição geométrica de trânsito.
- Exigem-se ao menos três trânsitos (mesmo critério do D_kep).
- Duração do trânsito Tdur pelas fórmulas analíticas de Millholland et al. (2021).
- SNR da curva de luz segundo Kipping & Sandford (2016; Eqs. 17 e 18 deles), método que trata com acurácia trânsitos rasantes; a SNR cresce com a raiz quadrada do número de trânsitos observados.
- Probabilidade de detecção derivada da SNR com parâmetros atualizados da "rampa" de Fressin et al. (2013).
- Nota 6: a probabilidade de detecção é reduzida em sistemas multiplanetários (Zink et al. 2019), "but that is not something we investigate here".
- O algoritmo aplicado a M_int produz o conjunto de planetas "observados" do modelo, M_obs, comparável a D_kep.

### 2.6 Inferência bayesiana com MultiNest — Seção 2.4 (p. 12–14)

- MultiNest (Feroz & Hobson 2008, Feroz et al. 2009): ferramenta de inferência bayesiana que calcula a evidência e produz amostras a posteriori em altas dimensões; implementa amostragem aninhada multimodal ("Skilling et al. (2014)", como escrito); "significantly outperforms the existing Markov Chain Monte Carlo techniques" no cálculo da evidência. A seleção de modelos compara a evidência bayesiana de cada um.
- Estatísticas-resumo dos modelos-base: (1) fração f = Np/N∗ (planetas detectados por estrela-alvo); (2) distribuição de multiplicidade observada; (3) distribuição de períodos observados; (4) distribuição de razões de período Pj/Pj−1. Modelos mais complexos incluem profundidade de trânsito, razão de profundidades, duração e duração normalizada pelo período, mais métricas adaptadas de Gilbert & Fabrycky (2020).
- Preferência por modelos simples, otimizados em poucas métricas, depois verificados contra um conjunto maior — "to show the predictive power of simple models".
- Verossimilhança por caixas (*bins*) num espaço 3D (multiplicidade normalizada, período, razão de períodos). Normalização do número de estrelas do modelo — tipicamente 10^7 estrelas por tentativa — para o número de estrelas do Kepler (107,983).
- Estatística de Poisson por caixa (Eqs. 16–17); log-verossimilhança L = ln P = −Σk λk + Σk nk ln λk (Eq. 18).
- Grade 3D completa é impraticável: numa tentativa típica com 10^7 estrelas, "roughly 200,000-300,000 planets are detected"; com 1,000 caixas (10 por dimensão) haveria só 200-300 planetas por caixa em média, com flutuações estatísticas fortes; aumentar o número de estrelas implicaria "excessive CPU requirements". "Clearly, some sort of smoothing is needed."
- Trabalhos anteriores (Mulders et al. 2018, He et al. 2019, 2020; Sandford et al. 2019) usavam funções de distância baseadas nos testes de Kolmogorov-Smirnov e Anderson-Darling por distribuição marginal, somadas com pesos; vantagem: menos ruído; desvantagem: não capturam correlações entre métricas.
- Solução do ExoMOD: projetar o espaço 3D em dois espaços 2D, (multiplicidade, Porb) e (multiplicidade ≥ 2, Pj/Pj−1), tratados separadamente (Nota 7: extensível a N dimensões com N − 1 grades 2D). Mesmo assim o modelo é "grainy", o que muitas vezes impede a convergência do MultiNest. Por isso: primeira passada para amostrar o espaço dos *priors* e registrar todas as avaliações de L; segunda passada calcula L de cada nova tentativa suavizando sobre as tentativas da primeira.
- Nota 8 (p. 14): suavização pela média dos L na vizinhança hiperesférica; espaço de parâmetros renormalizado num hipercubo unitário; raio da hiperesfera R_hypsph = 0.01-0.05; cerca de 3×10^7 avaliações na primeira passada.
- Nota 9 (p. 14): "We tested over two hundred models in this project"; cada modelo tem índice de três dígitos (daí M_219, M_228 etc.).
- Nota 10 (p. 15): grade com N_grid = 10 em multiplicidade (1 ≤ m ≤ 10), N_grid = 20 em Porb e N_grid = 36 em Pj/Pj−1 (mais pontos para resolver Pj/Pj−1 < 2).

### 2.7 Resultados: modelos-base — Seção 3.1 (p. 14–19; Tabelas 1, 2, 4, 5, 6; Figs. 1–7)

- Quatro modelos-base (Tabela 1, p. 33), com seis parâmetros livres (*priors*) — λpl (ou βzipf), fH, σH, Pbreak, αP, βP — e duas matrizes de verossimilhança:
  - M_219: Poisson, fAMD = 1.0, Δ ln Z = −0.5
  - M_220: Poisson, fAMD = 0.3, Δ ln Z = −3.6
  - M_221: Zipf, fAMD = 1.0, Δ ln Z = 0 (melhor da categoria)
  - M_222: Zipf, fAMD = 0.3, Δ ln Z = −2.9
- Fatores de Bayes parecidos: "we therefore cannot rule out any of them". M_219 é destacado por ser o mais parecido com o modelo de AMD máximo de He et al. (2020).
- Parâmetros de raio mantidos fixos em todos os modelos (Tabelas 2, 4–7): Rbreak = 3.0 R⊕; αR = −1.5; βR = −8.0; σR = 0.22; νR = 0.5; σe = 0.25. Esses valores foram "adopted from previous publications and were subsequently adjusted to produce acceptable fits" (p. 16).
- Tabela 2 (M_219; p. 33), valor e limites do *prior*: λpl = 3.42 (+0.12/−0.12), (1, 7); fH = 26.69 (+0.77/−0.76), (15, 35); σH = 0.3646 (+0.042/−0.040), (0, 1.5); Pbreak = 5.16 (+1.11/−0.76) dias, (3, 15); αP = −0.077 (+0.394/−0.305), (−1, 1.5); βP = −0.796 (+0.023/−0.027), (−1.5, 0); fAMD = 1.0 (fixo).
- Fig. 1 (M_219): posteriores bem comportadas; correlação inversa entre Pbreak e αP (Pbreak → 10 d implica αP → −0.6); valores preferidos Pbreak ≃ 5.2 d e αP ≃ 0 (distribuição plana abaixo da quebra). Nenhuma outra correlação aparente.
- Multiplicidade (Fig. 2, topo): "reasonably well reproduced". Leve tensão em M_219: o ajuste prefere λpl maiores (≳ 5) para a multiplicidade, mas o número total de planetas detectados limita λpl. A tensão cresce com fAMD = 0.3 (M_220), que "struggles to reproduce the observed number of singles" (Fig. 5). Modelos de Zipf (M_221, M_222) sofrem menos porque admitem fração grande de solitários intrínsecos.
- Razão solitários/duplos (em planetas): n(D_kep,1)/n(D_kep,2) = 1591/657 ≃ 2.4; Zhu et al. (2018), removendo mais agressivamente falsos positivos entre solitários, acharam 432/198 ≃ 2.2; no M_219, n(M_obs,1)/n(M_obs,2) ≃ 2.1. M_219 reproduz de perto D_kep para m_obs ≥ 2 — e não só as proporções: "it matches the actual number of planet detections".
- Períodos e razões de período marginalizados de M_219 são "statistically indistinguishable" do Kepler (Fig. 2): teste de Kolmogorov-Smirnov (KS) dá probabilidades de 33% (Porb) e 34% (Pj/Pj−1) de que modelo e dados amostrem a mesma distribuição.
- Solitários versus múltiplos: as distribuições de período de solitários e múltiplos observados em D_kep diferem (KS: probabilidade de apenas ∼ 10^−5 de serem iguais), e a diferença é replicada quantitativamente em M_219. Solitários tendem a períodos um pouco mais longos: ≃ 32% dos solitários têm Porb > 30 d, contra ≃ 23% dos múltiplos. "This difference is probably related [to] the Kepler mission baseline (also see Lissauer et al. 2024)." No modelo, é consequência da restrição Porb < 300 d: é difícil encaixar uma cadeia longa de planetas no domínio a menos que os internos tenham períodos suficientemente curtos. Os outros modelos-base mostram o mesmo.
- Fig. 3 (raio, razão de raios, profundidade, duração, ξ): "very good agreement" em todas as métricas (KS p > 0.05 em todas).
- Razão de durações normalizada pelo período: ξ = (Tdur,j/Tdur,j−1)(Pj/Pj−1)^(1/3), como escrito na p. 16 (Steffen et al. 2010, Fabrycky et al. 2014). Espera-se pico perto de 1 para planetas da mesma estrela; a largura do pico cresce com as inclinações mútuas. O modelo de AMD máximo implica inclinações menores em sistemas de maior multiplicidade, o que estreita o pico de ξ para m_obs maiores em M_219, "just as observed".
- Métricas de Gilbert & Fabrycky (2020) (p. 17):
  - Partição de raios Q_R (análoga à partição de massas; Eqs. 35–36 de He et al. 2020): Q_R = 0 se todos os planetas do sistema têm o mesmo raio; tende a 1 num sistema com um planeta dominante e m − 1 planetas minúsculos.
  - Monotonicidade de raios M_R (Eq. 37 de He et al. 2020): 0 para sistemas sem ordenação de raio com o período, −1 para perfeitamente monotônicos negativos, +1 para perfeitamente monotônicos positivos.
  - Complexidade de lacunas C (Eqs. 13–14 de Gilbert & Fabrycky 2020): entre 0 e 1; C = 0 para planetas igualmente espaçados em log-período; C = 1 é a complexidade máxima.
- Fig. 4 (M_219): Q_R concorda bem (KS p = 0.23). M_R do modelo pende para valores positivos "in much the same way the Kepler observations are"; como não há ordenação intrínseca no modelo, a assimetria vem do algoritmo de detecção (planetas distantes: menos trânsitos, menor SNR, precisam ser maiores). O efeito explica "reasonably well" o Kepler (KS p = 0.078), "but perhaps not fully": há leve excesso de sistemas com M_R < 0 no modelo. He et al. (2020) acharam viés observacional bem mais fraco; Gilbert & Fabrycky (2020) mostraram que o viés no modelo de Mulders et al. (2018) reproduzia a monotonicidade. "A detailed investigation of these subtle differences is left for future work."
- Complexidade de lacunas: "the most difficult parameter to match in the population models" (Mulders et al. 2018, Gilbert & Fabrycky 2020, He et al. 2020). M_219 produz distribuição larga de C, "clearly in tension with the Kepler data". C é influenciada pelo espaçamento (σH ≃ 0.36 em M_219) e por não detecções, que criam lacunas artificiais entre vizinhos detectados. Reduzir σH baixaria C, mas estragaria a distribuição de razões de período. O efeito das não detecções é maior com AMD alto (inclinações mútuas maiores). Resultados ligeiramente melhores com fAMD = 0.3 (M_220).
- Excesso de sistemas muito regulares no Kepler: "nearly 60% of Kepler systems have C < 0.1 compared to only about 40% in M_219".
- Fig. 6: os sistemas de baixo C têm frequentemente Pj/Pj−1 ≃ 1.5 ou 2, correspondentes às ressonâncias de movimento médio 3:2 e 2:1. Se um par está perto da 3:2, os outros planetas do mesmo sistema mostram afinidade pela 3:2 também. Exemplo: KOI-82 (Kepler-102), "with four pairs of planets all having 1.33 < Pj/Pj−1 < 1.7". Os modelos-base não geram esses sistemas com frequência suficiente porque não têm meios de produzir razões de período altamente correlacionadas. "The Kepler systems with C < 0.1, listed in Table 3, may have retained a memory of their formation conditions."
- Tabela 3 (p. 34) — KOIs com m_obs ≥ 3 e C < 0.1 (colunas: KOI, número de "tranets", razão de períodos média ⟨Pj/Pj−1⟩, C); a legenda diz que a tabela completa em formato legível por máquina está disponível para download (a lista impressa pode ser um extrato):
  - KOI 82: 5; 1.52; 0.053
  - KOI 111: 3; 2.13; 0.004
  - KOI 116: 4; 1.93; 0.036
  - KOI 117: 4; 1.67; 0.038
  - KOI 137: 3; 2.06; 0.020
  - KOI 168: 3; 1.47; 0.020
  - KOI 232: 5; 1.78; 0.064
  - KOI 271: 3; 1.85; 0.093
  - KOI 279: 3; 1.95; 0.018
  - KOI 282: 3; 3.22; 0.001
  - KOI 283: 3; 1.65; 0.014
  - KOI 408: 4; 2.10; 0.070
  - KOI 435: 5; 2.02; 0.064
  - KOI 474: 4; 2.70; 0.049
  - KOI 509: 3; 3.10; 0.031
- M_220 (Poisson, fAMD = 0.3; Tabela 4, p. 35): resultados parecidos com M_219; produz "17% fewer singles than observed" (Fig. 5); a separação de períodos entre solitários e múltiplos "is perfect"; C melhora um pouco, "but a large discrepancy persists"; prefere Pbreak e fH um pouco maiores. Tabela 4: λpl = 3.05 (+0.15/−0.19); fH = 29.29 (+0.86/−0.77); σH = 0.3864 (+0.044/−0.050); Pbreak = 6.48 (+2.57/−1.05) dias; αP = −0.109 (+0.339/−0.337); βP = −0.889 (+0.023/−0.032).
- M_221 (Zipf, fAMD = 1; Fig. 7; Tabela 5, p. 35): ajusta a multiplicidade observada melhor que M_219 e M_220; de resto comparável. βzipf = −0.76 ± 0.07 (tabela: −0.760 +0.072/−0.072), inclinação "considerably shallower" que −1.86 ± 0.3 de Sandford et al. (2019). Tabela 5: fH = 27.68 (+0.83/−0.81); σH = 0.3433 (+0.041/−0.039); Pbreak = 6.11 (+1.35/−0.82) dias; αP = −0.053 (+0.333/−0.230); βP = −0.868 (+0.027/−0.030); limites do *prior* de βzipf: (−2, 0).
- M_222 (Zipf, fAMD = 0.3; Tabela 6, p. 36): βzipf = −0.93 ± 0.08 (tabela: −0.926 +0.068/−0.077); distribuição bimodal de Pbreak; não replica totalmente a diferença de períodos entre solitários e múltiplos. Tabela 6: fH = 30.01 (+0.94/−0.87); σH = 0.3739 (+0.044/−0.043); Pbreak = 10.36 (+2.75/−2.27) dias; αP = −0.295 (+0.269/−0.132); βP = −0.987 (+0.050/−0.052).
- Síntese (p. 19): todos os modelos-base reproduzem plausivelmente o Kepler; a multiplicidade observada é mais bem ajustada por Zipf com fAMD = 1 (M_221), mas os outros não podem ser descartados. Isso apoia Tremaine & Dong (2012): a fotometria de trânsito sozinha não restringe de modo único a multiplicidade (e outras características). É "notable" que um método relativamente simples reproduza tantas características; isso "suggests certain homogeneity of the underlying population of Kepler planets, and probably reflects common physical mechanisms involved in their formation". Existe "a class of Kepler systems with m_obs ≥ 4" com razões de período altamente correlacionadas, incluindo uma fração perto das ressonâncias 3:2 e 2:1.

### 2.8 Resultados: modelos auxiliares — Seção 3.2 (p. 19–22; Tabelas 1 e 7; Figs. 8–11)

- Pergunta: qual o modelo mais simples que reproduz a complexidade de lacunas preservando o acordo nas outras métricas? Não funciona fixar µH e σH globais (σH grande → C grande; σH pequeno → C baixo, mas faltam pares com Pj/Pj−1 < 2). Também não funciona usar o mesmo fH para todos os planetas de todos os sistemas (C baixíssimo, mesmo com fAMD = 1). C diminui para fAMD menores (menos lacunas deixadas por planetas que não transitam).
- Solução: sistemas com multiplicidade intrínseca m_int < m∗ têm razões de período não correlacionadas (fH sorteado independentemente para cada planeta); sistemas com m_int > m∗ têm razões "ideally correlated" (o mesmo fH para todos os planetas do sistema).
- Testados m∗ = 2.5, 3.5, 4.5 e 5.5. Verossimilhança avaliada em três matrizes: (multiplicidade, Porb), (multiplicidade, Pj/Pj−1) e (multiplicidade, C). Sete parâmetros livres: os seis dos modelos-base (com multiplicidade de Poisson) mais fAMD.
- Tabela 1 (parte inferior, p. 33): M_230 (m∗ = 2.5): Δ ln Z = −17.4; M_229 (3.5): −7.1; M_228 (4.5): 0; M_231 (5.5): −17.1. Texto: m∗ = 2.5 e 5.5 "strongly disfavored" (Δ ln Z < −17); m∗ = 3.5 também desfavorecido.
- Nota 11 (p. 20): modelos auxiliares com Zipf não restringem bem m∗ nem fAMD (favorecem fAMD ∼ 1) e são todos desfavorecidos por fator de Bayes grande (Δ ln Z < −30) em relação a M_228.
- Nota 12 (p. 20): nos modelos-base, liberar fAMD leva a fAMD ∼ 1, resultado que os autores não consideram "particularly meaningful".
- Modelo preferido: M_228 (Poisson, m∗ = 4.5): a transição para raios orbitais estritamente correlacionados ocorre entre as multiplicidades intrínsecas 4 e 5 (ou seja, m_int ≥ 5).
- Tabela 7 (M_228; p. 36): λpl = 3.25 (+0.14/−0.14), (1, 7); fH = 30.9 (+1.1/−1.1), (15, 35); σH = 0.3432 (+0.053/−0.046), (0, 1.5); Pbreak = 5.97 (+0.97/−0.68) dias, (3, 15); αP = −0.004 (+0.341/−0.276), (−1, 1.5); βP = −0.876 (+0.031/−0.033), (−1.5, 0); fAMD = 0.623 (+0.119/−0.099), (0, 1); fixos: Rbreak = 3.0 R⊕, αR = −1.5, βR = −8.0, σR = 0.22, νR = 0.5, σe = 0.25.
- fAMD no texto (p. 20): 0.62 (+0.12/−0.10), "an intermediate value" entre 0.3 e 1. "This is significant because fAMD has not been constrained in the base models". Comparação: He et al. (2020) relataram que fAMD tem pico em ∼ 0.5 nas simulações de formação de Carrera et al. (2018), com cauda para valores maiores.
- Fig. 9 (M_228): "very good correspondence" em todos os parâmetros (KS p > 0.1 em todas as métricas). Maior melhora: complexidade de lacunas (Fig. 10 contra o painel inferior da Fig. 4). O modelo reproduz a distribuição de C para todos os sistemas com m_obs ≥ 3 e, separadamente, as distribuições distintas de m_obs = 3 e m_obs ≥ 4.
- As distribuições de C para m_obs = 3 e m_obs ≥ 4 em D_kep são "significantly different": multiplicidades maiores têm fração maior de sistemas de baixa complexidade. No M_228, isso decorre da transição em m∗ = 4.5: boa parte dos sistemas com m_obs = 3 vem de m_int = 3 e 4 (sem correlação estrita), e os de m_obs ≥ 4 vêm predominantemente de sistemas com períodos altamente correlacionados.
- Interpretação (p. 21): "If this interpretation is correct", os sistemas observados de alta multiplicidade (m_obs ≥ 4) "could have retained a memory of their formation conditions", que presumivelmente produziram raios orbitais correlacionados por acreção e migração planetária num disco protoplanetário de gás e por ressonâncias orbitais. Os de baixa multiplicidade (m_obs ≤ 3) "presumably evolved from these initial configurations by dynamical instabilities" (Izidoro et al. 2017, 2021; Goldberg & Batygin 2022).
- Nota 13 (p. 21): como C entra na verossimilhança de M_228 mas não na dos modelos-base, não se podem comparar estatisticamente as duas famílias por fator de Bayes; M_228 é preferido "because it better fits the gap complexity parameter".
- Monotonicidade de raios (Fig. 11; p. 21–22): depende do raio do planeta mais interno R1 e reproduz bem o Kepler. Para R1 < 2 R⊕: ≃ 75% dos sistemas com M_R > 0 (≃ 80% dos sistemas do Kepler com R1 < 1.5 R⊕ têm M_R > 0, mas a estatística é pobre). Para R1 > 2 R⊕: só ≃ 55% com M_R > 0 (sem preferência se R1 > 2.5 R⊕, estatística pobre). Interpretação: viés observacional — sistemas com planetas internos pequenos precisam ter planetas externos relativamente grandes para que estes sejam detectados, o sistema tenha m_obs ≥ 3 e M_R possa ser definido. Ressalva: "only 17 counts" para R1 > 2 R⊕; tendências "tentatively identified", a testar com mais dados.

### 2.9 Distribuições intrínsecas — Seção 3.3 (p. 22–23; Figs. 12–14)

- Comparam-se M_228 (Poisson, m∗ = 4.5) e M_235 (Zipf, m∗ = 4.5), os dois melhores de cada categoria com sete parâmetros e restrição de C (M_235 é desfavorecido em relação a M_228 e não consta da Tabela 1).
- Multiplicidade intrínseca: M_228 favorece sistemas com m_int = 2-4; em M_235 a distribuição é relativamente plana para m_int ≤ 3 e cai mais devagar em multiplicidades altas.
- Os dois modelos dão resultados muito parecidos para a distribuição global de períodos, a de múltiplos e a razão de períodos. Para solitários, M_235 tem proporção relativamente baixa de planetas com Porb > 100 d; eles são mais frequentes em M_228 por causa do corte do domínio (com Poisson, há muitos planetas com Porb > 300 d que não entram na conta).
- Viés observacional: ≃ 70% dos planetas detectados têm Porb < 30 d, contra só ≃ 30% na distribuição intrínseca. A distribuição observada de razões de período é mais larga que a intrínseca, porque as não detecções abrem lacunas e aumentam as razões aparentes. Os vieses alargam as distribuições de raio e de profundidade de trânsito, mas pouco alteram a de razão de raios.
- Monotonicidade intrínseca já pende para valores positivos (Fig. 14): surge em cadeias com planetas internos pequenos, porque, ao inserir os externos, planetas com R < 0.5 R⊕ são rejeitados. A mesma tendência existe no D_kep.
- M_235 (Zipf) mostra preferência mais forte por complexidades intrínsecas muito baixas, por ter mais sistemas com m_int > 4.5. A distribuição enviesada (observada) de C em M_228 é mais larga que as intrínsecas, por causa das lacunas deixadas por planetas que não transitam.

### 2.10 Ocorrência de planetas — Seção 4 (p. 23–25)

- Síntese de todos os modelos: uma anã FGK no campo do Kepler deve abrigar ≃ 2.4 ± 0.2 planetas em média com 0.5 < Rpl/R⊕ < 7 e 3 < Porb < 300 dias. Poisson (M_219, M_220): ≃ 2.5; Zipf (M_221, M_222): ≃ 2.3; M_228: ≃ 2.4.
- Nos modelos de Poisson, λpl = 3-3.5, mas cerca de 25% dos planetas gerados têm Porb > 300 d e não são contados.
- Com 107,983 anãs FGK: 240,000-280,000 planetas no total. Desses, ≃ 2.3% transitam e ≃ 1.0% transitam e são detectados pelo Kepler — o que "favorably compares" com os 2761 planetas do catálogo.
- Quase todas as estrelas do Kepler (97%) têm ao menos um planeta no domínio do modelo em M_219, M_220 e M_228; em M_221 e M_222 a fração é 100% por construção (Zipf só admite m_int ≥ 1).
- Solitários com companheiros não detectados (sistemas com m_int ≥ 2): 84% em M_219, 81% em M_220, 71% em M_221, 62% em M_222 e 85% em M_228. Nos modelos de Zipf, só ≃ 11% (M_221) e ≃ 15% (M_222) de todos os planetas gerados eram solitários intrínsecos. Número médio de companheiros não detectados em sistemas com um único "tranet": de ≃ 2.0 (M_219) a ≃ 1.5 (M_222).
- Planetas perdidos com P < 300 d em M_228, por multiplicidade observada m_obs = 1, 2, 3, 4 e 5: 1.85, 1.68, 1.42, 1.20 e 0.72, em média. O número cai com a multiplicidade por consequência do modelo de AMD. A grande maioria dos perdidos tem períodos mais longos que os dos detectados.
- Planetas perdidos com órbita interna à do planeta detectado mais externo: 0.39 em média para m_obs = 5 e ≃ 0.51-0.58 para m_obs ≤ 4. "As a rule of thumb, there is therefore a ∼ 50% probability that an observed Kepler system is missing inner or intermediate-period planets."
- Zona habitável (definição simples adotada): periastro q = apl(1 − epl) > rin e apoastro Q = apl(1 + epl) < rout, com rin = √(L∗/1.1) e rout = √(L∗/0.53), L∗ sendo a luminosidade estelar (unidades não explicitadas; subentende-se L em luminosidades solares e distâncias em unidades astronômicas).
- Em M_228: fração η = 0.28 das estrelas com planeta de 0.5 < Rpl/R⊕ < 7 na zona habitável; restringindo a 0.5 < Rpl/R⊕ < 2, eta-Terra η⊕ = 0.17 ("about 17% of Kepler stars host a habitable planet in M_228"). Poisson: η⊕ = 0.18 (M_219) e 0.15 (M_220). Conclusão: 15-18% das estrelas do Kepler devem ter planeta de 0.5–2 R⊕ na zona habitável. Zipf: η⊕ = 0.28 (M_221) e 0.16 (M_222).
- Comparações: Mulders et al. (2018), com 0.9 < P/P⊕ < 2.2 e 0.7 < R/R⊕ < 1.5, acharam η⊕ = 36 ± 14 %; com os mesmos critérios, M_228 dá 12% ("about a factor three below Mulders et al. (2018), but only 5% lower than what we obtained in M_228 with our definition", isto é, 17% contra 12%, cinco pontos percentuais) — "the main difference in η⊕ is the population model itself, rather than the definition of the habitable zone". Hsu et al. (2019) estimaram η⊕ = 16 (+11/−6) % para 0.65 < P/P⊕ < 1.37 e 0.75 < R/R⊕ < 1.5; o ExoMOD dá 13% para a mesma definição.
- Eta-Terra poderia ser maior com definição mais otimista de zona habitável e/ou se a eficiência de detecção for menor em sistemas de alta multiplicidade (Zink et al. 2019).
- Efeito de borda: os modelos foram calibrados com Porb < 300 d; para calcular η⊕ supôs-se que a arquitetura não muda em Porb ∼ 300 d. Millholland et al. (2022) acharam que os sistemas do Kepler tendem a ficar confinados a Porb < 100-300 d, com escassez além dessa borda. Supondo esquematicamente que não há planetas com Porb > 300 d, η⊕ em M_228 cai de 0.17 para 0.05. "A better observational characterization of Earth-size planets at large orbital radii is obviously needed."

### 2.11 Conclusões — Seção 5 (p. 25–27)

Sete itens numerados (resumo fiel):
1. O ExoMOD reproduz muitas características dos planetas próximos do Kepler; isso indica certa homogeneidade da população e provavelmente reflete processos físicos comuns de formação (migração guiada pelo disco, captura em ressonâncias orbitais, instabilidades dinâmicas etc.).
2. As distribuições de período de solitários e múltiplos são estatisticamente diferentes (observadas e intrínsecas); o ExoMOD reproduz a diferença como consequência da restrição Porb < 300 d, motivada pela duração da missão.
3. Os modelos-base não reproduzem a distribuição de C; boa parte dos sistemas de baixo C tem razões de período altamente correlacionadas, sugerindo espaçamento radial regular. Os modelos foram modificados para incluir razões (idealmente) correlacionadas em m_int ≥ 5, e passam a reproduzir C para m_obs ≥ 3 e separadamente para m_obs = 3 e m_obs ≥ 4 (Fig. 10). Sistemas de alta multiplicidade e baixa complexidade (Tabela 3) "probably retained a memory of their formation conditions".
4. A fotometria do Kepler sozinha não restringe de modo único a multiplicidade e/ou a distribuição de AMD nos modelos-base; a situação melhora quando C entra na verossimilhança. O melhor modelo auxiliar, M_228, favorece Poisson com λpl = 3.25 ± 0.14 (número médio de planetas sem cortes) e fAMD ≃ 0.62 ± 0.12.
5. Sistemas com monotonicidade de raios mais positiva tipicamente abrigam planetas menores, como esperado se a monotonicidade for influenciada pela não detecção de planetas pequenos: ≃ 75% com M_R > 0 para R1 < 2 R⊕; só ≃ 55% para R1 > 2 R⊕.
6. Uma anã FGK no campo do Kepler deve abrigar ≃ 2.4 ± 0.2 planetas em média (0.5 < Rpl/R⊕ < 7; 3 < Porb < 300 dias). A maioria (60-85%) dos "tranets" solitários detectados tem companheiros não detectados. Quase todas as estrelas do Kepler (> 95%) devem ter ao menos um planeta nesse domínio. Para um sistema detectado, há ∼ 50% de probabilidade de o Kepler ter perdido ao menos um planeta interno ou de período intermediário.
7. Com a definição simples de zona habitável e supondo arquitetura inalterada além de 300 d, 15-18% das estrelas do Kepler devem ter planeta de 0.5 < Rpl/R⊕ < 2 na zona habitável (η⊕ = 0.15-0.18). Removendo todos os planetas com Porb > 300 d (efeito de borda; Millholland et al. 2022), η⊕ ≃ 0.05. É preciso caracterizar melhor os planetas do tamanho da Terra em órbitas largas para "ancorar" eta-Terra.

- Produtos (p. 27): o ExoMOD gera amostras aleatórias de sistemas intrínsecos e detectados pelo Kepler. Dez amostras do modelo M_228, com sementes aleatórias diferentes, estão em www.boulder.swri.edu/~davidn/ExoMOD/. Usos sugeridos: prever propriedades de planetas ausentes (Dietrich & Apai 2020) e restringir modelos dinâmicos de formação (Izidoro et al. 2021). "Additional model information is available upon request."

### 2.12 Agradecimentos (p. 28)

- Simulações feitas no "NASA Athena Supercomputer"; agradecimento à "NASA NAS computing division".
- Financiamento: trabalho de D.N. pelo programa NASA XRP; D.A.Y. apoiado pela Juan Carlos Torres Postdoctoral Fellowship no Massachusetts Institute of Technology.
- Agradecimento ao revisor anônimo.

---

## 3. CITAÇÕES POSSÍVEIS (original em inglês, com página)

1. "Transit observations are blind to planets whose orbits are not nearly perpendicular to the sky plane." (p. 2)
2. "Are we not seeing more planets in a specific system because the mutual inclinations are large, or because these planets do not exist?" (p. 2)
3. "The core of the problem is that the transit photometry alone does not uniquely constrain the inclination distribution of orbits and/or planet multiplicity" (p. 2)
4. "This involves a number of semi-arbitrary choices because the statistical description of underlying (intrinsic) planet architectures is subject to a considerable uncertainty" (p. 4)
5. "Clearly, some sort of smoothing is needed." (p. 13)
6. "We tested over two hundred models in this project" (p. 14, nota 9)
7. "The gap complexity is the most difficult parameter to match in the population models" (p. 17–18)
8. "The Kepler systems with C < 0.1, listed in Table 3, may have retained a memory of their formation conditions." (p. 18)
9. "It is notable that the relatively simple method to generate planetary systems described in Section 2.2 is capable of accurately reproducing many observed characteristics" (p. 19)
10. "This suggests certain homogeneity of the underlying population of Kepler planets, and probably reflects common physical mechanisms involved in their formation." (p. 19)
11. "If this interpretation is correct, the observed high multiplicity systems (m_obs ≥ 4) could have retained a memory of their formation conditions" (p. 21)
12. "the trends tentatively identified here will need to be tested with more future data" (p. 22)
13. "The majority of detected single tranets have undetected companions in the model domain in all our models" (p. 24)
14. "As a rule of thumb, there is therefore a ∼ 50% probability that an observed Kepler system is missing inner or intermediate-period planets." (p. 24)
15. "This shows that the main difference in η⊕ is the population model itself, rather than the definition of the habitable zone." (p. 25)
16. "A better observational characterization of Earth-size planets at large orbital radii is obviously needed." (p. 25)
17. "Higher-multiplicity planetary systems with low gap complexities (Table 3) probably retained a memory of their formation conditions." (p. 26)
18. "A FGK dwarf in the Kepler field should host ≃ 2.4 ± 0.2 planets on average with radii 0.5 < Rpl/R⊕ < 7 and orbital periods 3 < Porb < 300 d." (p. 1–2, resumo)

Atenção ao citar: são frases de um artigo, não declarações dadas à reportagem. Atribuir a "os autores escrevem" ou "o artigo afirma"; nenhum autor foi entrevistado.

---

## 4. RESSALVAS E LIMITAÇÕES DECLARADAS PELOS AUTORES

- O modelo intrínseco depende de "semi-arbitrary choices" (p. 4); a fotometria de trânsito sozinha não fixa multiplicidade nem inclinações (p. 2, 19, 26).
- Os quatro modelos-base têm fatores de Bayes parecidos: nenhum pode ser descartado (p. 15, 19).
- A taxa global de ocorrência depende sensivelmente do modelo de multiplicidade e do que ele implica para estrelas sem planetas (p. 6).
- O catálogo DR25 usa parâmetros estelares antigos, sem Gaia (Berger et al. 2020, 2026): "This is not ideal" (nota 1, p. 3). Atualização prometida.
- Não há distinção entre estrelas F, G e K (p. 4).
- O vale de raios de Fulton et al. (2017) não é modelado (p. 7).
- O modelo ignora qualquer ordenação intrínseca de tamanho com a distância (p. 7–8); o viés de detecção explica a monotonicidade observada "but perhaps not fully" (p. 17); diferenças em relação a He et al. (2020) e Gilbert & Fabrycky (2020) ficam para trabalho futuro.
- O modelo de AMD é "only approximate": ignora planetas grandes e distantes; equipartição do AMD é hipótese (nota 4, p. 10).
- A redução da eficiência de detecção em sistemas multiplanetários (Zink et al. 2019) não foi investigada (nota 6, p. 11).
- A verossimilhança é ruidosa ("grainy") e exigiu suavização em duas passadas, com raio de suavização escolhido por teste (p. 14, nota 8).
- Os parâmetros de tamanho dos planetas foram fixados (adotados da literatura e depois "adjusted to produce acceptable fits"), não ajustados pelo MultiNest (p. 16).
- A correlação "ideal" das razões de período acima de m∗ é uma idealização encontrada "after some testing" (p. 20); a leitura de "memória da formação" é condicionada: "If this interpretation is correct" (p. 21), "probably" (p. 2, 26), "may have" (p. 18).
- Modelos-base e auxiliares não podem ser comparados por fator de Bayes (nota 13, p. 21).
- Modelos auxiliares com Zipf não restringem m∗ nem fAMD (nota 11, p. 20).
- Tendências de monotonicidade para R1 > 2 R⊕ apoiam-se em "only 17 counts" (p. 22).
- A diferença de períodos entre solitários e múltiplos é "possibly"/"probably" efeito da duração da missão (p. 1, 16), não necessariamente física.
- Eta-Terra: definição "simples" de zona habitável; extrapolação além do domínio calibrado (Porb < 300 d); cai de 0.17 para 0.05 se não houver planetas além de 300 d; a conta do efeito de borda é feita "crudely"/"schematically" (p. 25, 27).
- Tudo vale para o domínio 0.5–7 R⊕ e 3–300 d em torno de anãs FGK do campo do Kepler; nada se afirma sobre planetas menores, maiores, mais próximos ou mais distantes, nem sobre anãs M.

---

## 5. MAPA DE CONTEXTO

### 5.1 Antecedentes e estado da área, segundo a fonte (autor e ano conforme a lista de referências)

- Degenerescência entre inclinação e multiplicidade: Tremaine & Dong 2012 (AJ 143, 94); revisão de Zhu & Dong 2021 (ARA&A 59, 291).
- Modelos de inclinação com Rayleigh: Fabrycky & Winn 2009; Lissauer et al. 2011; Fang & Margot 2012; Dawson et al. 2016; Zhu et al. 2018; Mulders et al. 2018.
- Modelos populacionais diretos anteriores: Mulders et al. 2018 (AJ 156, 24); He, Ford & Ragozzine 2019 (MNRAS 490, 4575); He et al. 2020 (AJ 160, 276; modelo de AMD máximo); He, Ford & Ragozzine 2021 (AJ 161, 16); Sandford, Kipping & Collins 2019 (MNRAS 489, 3162; multiplicidade de Zipf); Ballard & Johnson 2016 (distribuição dicotômica).
- Estabilidade por AMD: Laskar & Petit 2017 (A&A 605, A72); Petit, Laskar & Boué 2017 (A&A 607, A35). Critério de estabilidade de pares: Wisdom 1980; Deck, Payne & Holman 2013.
- Relação massa–raio: Chen & Kipping 2017 (ApJ 834, 17); alternativas: Wolfgang et al. 2016, Ning et al. 2018, Otegi et al. 2020, Müller et al. 2024.
- "Peas in a pod": Millholland, Wang & Laughlin 2017; Weiss et al. 2018; Murchikova & Tremaine 2020; Otegi et al. 2022; Goyal & Wang 2022. Vale de raios: Fulton et al. 2017; He & Ford 2026.
- Métricas de arquitetura (partição, monotonicidade, complexidade de lacunas): Gilbert & Fabrycky 2020 (AJ 159, 281); Kipping 2018.
- Ocorrência: Youdin 2011; Howard et al. 2012; Fressin et al. 2013; Petigura et al. 2013 (dois artigos na lista: PNAS 110, 19273 e ApJ 770, 69); Foreman-Mackey et al. 2014; Mulders et al. 2015; Hsu et al. 2019.
- Detecção: Kipping & Sandford 2016 (SNR de trânsitos); Fressin et al. 2013 (rampa de detecção); Millholland et al. 2021 (durações); Zink et al. 2019 (eficiência em multis).
- Formação e dinâmica: Izidoro et al. 2017, 2021 (migração, cadeias ressonantes, instabilidades); Goldberg & Batygin 2022; Hansen & Murray 2012, 2013; Carrera et al. 2018; Millan-Gabet et al. 2007 (borda interna do disco).
- Borda externa dos sistemas: Millholland, He & Zink 2022 (AJ 164, 72). Multis do Kepler: Lissauer et al. 2024 (PSJ 5, 152). Malhotra 2015 (distribuição log-normal de períodos).
- Ferramenta estatística: Feroz & Hobson 2008; Feroz, Hobson & Bridges 2009 (MultiNest).
- TTVs do Kepler (insumo do Paper II): Holczer et al. 2016; Hadden & Lithwick 2017; Ofir et al. 2018; Yahalomi et al. 2025 (ApJ 984, L67).
- Catálogos: Akeson et al. 2013 (NASA Exoplanet Archive); Christiansen et al. 2025; Mathur et al. 2017; Berger et al. 2018.
- Citados no texto mas ausentes da lista de referências do PDF: Berger et al. (2020), Berger et al. (2026), Zhu (2019), Weiss et al. (2022), "Skilling et al. (2014)" e o próprio Paper II ("Nesvorný et al., submitted"). Na lista mas não citado no texto: Weiss & Petigura 2020. Não reproduzir dados bibliográficos desses itens.

### 5.2 Implicações e próximos passos apontados pelos autores

- Paper II: usar o ExoMOD para prever estatisticamente TTVs e compará-las às medidas do Kepler, atacando por outro caminho a multiplicidade real e as inclinações mútuas (p. 3). (Assunto da matéria 07; aqui, apenas mencionar.)
- Atualizar o ExoMOD com os parâmetros estelares de Berger et al. (2026) "in the near future" (nota 1).
- Investigar as diferenças na monotonicidade em relação a modelos anteriores (p. 17) e testar as tendências com mais dados (p. 22).
- Caracterizar planetas do tamanho da Terra em órbitas largas para ancorar eta-Terra (p. 25, 27).
- Uso público das dez amostras sintéticas do M_228 para prever planetas ausentes (Dietrich & Apai 2020) e testar modelos de formação (Izidoro et al. 2021).
- Leitura física proposta: sistemas ricos e regulares preservam a configuração de nascimento (migração no disco de gás, cadeias ressonantes); sistemas com menos planetas detectados seriam o produto de instabilidades dinâmicas posteriores.

### 5.3 Contexto externo que a matéria pode mobilizar (CONTEXTO — não está na fonte)

- Telescópio espacial Kepler (NASA): lançado em 7 de março de 2009 (UTC; noite de 6 de março na Flórida), monitorou continuamente cerca de 150 mil estrelas num campo de aproximadamente 115 graus quadrados entre as constelações do Cisne e da Lira; a missão primária terminou em maio de 2013, com a falha da segunda roda de reação; operou como missão K2 de 2014 a 2018; a NASA anunciou a aposentadoria em 30 de outubro de 2018, por falta de combustível. Investigador principal: William Borucki. Legado: mais de 2.600 planetas confirmados somando Kepler e K2 (número divulgado pela NASA em 2018).
- DR25 (Data Release 25): processamento final e uniforme dos cerca de quatro anos de dados da missão primária (trimestres Q1 a Q17); o catálogo de KOIs do DR25 foi publicado por Thompson et al. (2018) e tem 8.054 KOIs, dos quais 4.034 candidatos a planeta. A fonte não cita Thompson et al. nem esses totais.
- O satélite girava 90 graus a cada cerca de três meses para manter os painéis voltados para o Sol; cada intervalo é um "trimestre" (*quarter*).
- A técnica de TTV foi proposta em 2005 (Agol et al.; Holman & Murray) — referências citadas no Paper II, não no Paper I.
- Os modelos populacionais anteriores mais conhecidos têm nome: EPOS (Mulders et al. 2018) e SysSim (He, Ford, Ragozzine). A fonte os cita apenas por autor e ano.
- O excesso aparente de sistemas com um único planeta em trânsito ficou conhecido na literatura como "dicotomia do Kepler"; a fonte usa apenas "dichotomous distribution".
- "Tranet" (planeta que transita) é termo introduzido por Tremaine & Dong (2012).
- O conceito de AMD foi desenvolvido por Jacques Laskar no fim dos anos 1990 no estudo da estabilidade do Sistema Solar.
- A amostragem aninhada (*nested sampling*) foi proposta por John Skilling em 2004; a fonte grafa "Skilling et al. (2014)", provável lapso — não confirmado; não citar ano.
- Sistema Solar no domínio do ExoMOD (cálculo próprio com dados consolidados): entre 3 e 300 dias de período estão Mercúrio (88 dias; 0,38 raio terrestre) e Vênus (224,7 dias; 0,95 raio terrestre); a Terra (365,25 dias) fica fora. Com o corte de raio em 0,5 R⊕, só Vênus contaria: o Sistema Solar teria 1 planeta nesse domínio, abaixo da média de ≃ 2,4.
- Kepler-102 (KOI-82): cinco planetas conhecidos (b, c, d, e, f), com períodos de aproximadamente 5,29, 7,07, 10,31, 16,15 e 27,45 dias (razões sucessivas ≈ 1,34, 1,46, 1,57 e 1,70, média ≈ 1,52 — compatíveis com os números da fonte). Conferir no NASA Exoplanet Archive antes de publicar os períodos; tipo espectral e distância da estrela: não confirmado.
- Supercomputador Athena da NASA: a fonte só diz "NASA Athena Supercomputer" e "NASA NAS computing division". NAS é a divisão de supercomputação avançada da NASA, sediada no Centro de Pesquisa Ames, na Califórnia. Características e data de entrada em operação do Athena: não confirmado.
- Autores: David Nesvorný é dinamicista do SwRI conhecido por trabalhos sobre a evolução orbital do Sistema Solar; David Kipping lidera o Cool Worlds Lab, em Columbia. Trajetórias detalhadas dos demais: não confirmado.

---

## 6. LACUNAS PARA O LEITOR LEIGO

1. **Método de trânsito e viés geométrico**
   - FONTE: só se detectam planetas cuja órbita está quase de perfil; no modelo, um planeta "transita" se o parâmetro de impacto é menor que 1; apenas ≃ 2,3% dos planetas do modelo transitam e ≃ 1,0% transitam e são detectados.
   - CONTEXTO: no trânsito, o planeta passa na frente da estrela e bloqueia uma fração da luz igual à razão entre as áreas dos discos, (Rplaneta/Restrela)²; para uma Terra diante de um Sol, cerca de 84 partes por milhão. A probabilidade geométrica de alinhamento vale aproximadamente Restrela/a (a = raio da órbita): para uma estrela como o Sol, cerca de 11% em período de 3 dias, 5% em 10 dias, 2,5% em 30 dias e 0,5% em 300 dias (cálculo próprio com a terceira lei de Kepler).

2. **Por que três trânsitos e por que 3 a 300 dias**
   - FONTE: exigem-se ao menos três trânsitos; o corte em 300 dias é "motivated by the Kepler mission baseline".
   - CONTEXTO: o Kepler observou o mesmo campo por cerca de quatro anos; três passagens são o mínimo para confirmar que o sinal se repete com período fixo. Planetas de período longo transitam poucas vezes nesse intervalo e têm menor probabilidade geométrica, de modo que a completude do catálogo despenca além de algumas centenas de dias.

3. **Multiplicidade observada versus intrínseca; "tranet"**
   - FONTE: a multiplicidade intrínseca é o número real de planetas do sistema; a observada é o número de planetas que transitam e são detectados ("tranets"). A maioria dos solitários observados (62% a 85%, conforme o modelo) tem companheiros invisíveis.
   - CONTEXTO: se as órbitas de um sistema são bem alinhadas entre si, um observador que vê um planeta transitar tende a ver os vizinhos internos; se são inclinadas umas em relação às outras, cada planeta é uma loteria independente.

4. **Modelagem direta (forward modeling) e modelo populacional**
   - FONTE: o ExoMOD sorteia estrelas reais do catálogo, cria sistemas com regras estatísticas, sorteia um observador, aplica os critérios de detecção do Kepler e compara os planetas "detectados" com o catálogo real; os parâmetros são ajustados até coincidirem.
   - CONTEXTO: é o caminho inverso de "corrigir" os dados: em vez de tentar desfazer os vieses da observação, simula-se o universo completo e aplica-se a ele o mesmo viés. Um modelo populacional não descreve nenhum sistema individual; descreve a estatística do conjunto.

5. **Anãs FGK, log g, KOI, DR25**
   - FONTE: estrelas com log g > 4 e raio entre 0,7 e 1,6 raio solar; 107.983 estrelas; catálogo de KOIs do DR25.
   - CONTEXTO: F, G e K são classes espectrais de estrelas de temperatura intermediária; o Sol é G2. "Anã" designa estrela da sequência principal, que funde hidrogênio no núcleo. log g é o logaritmo da gravidade na superfície (em cm/s²): acima de 4 indica estrela compacta, não gigante (o Sol tem log g ≈ 4,44). KOI (Kepler Object of Interest) é cada sinal candidato a planeta registrado pela missão.

6. **Distribuição de Poisson versus lei de Zipf**
   - FONTE: Poisson truncada em 10 planetas, com média λpl, admite estrelas sem planetas e favorece sistemas com m ∼ λpl; Zipf é lei de potência discreta, Pr(m) ∝ m^β, com ao menos um planeta por estrela.
   - CONTEXTO: a Poisson descreve contagens de eventos independentes em torno de uma média (carros que passam num pedágio por minuto). A lei de Zipf, nomeada em referência ao linguista George Kingsley Zipf, descreve conjuntos dominados por poucos casos muito frequentes e uma longa cauda de raros, como a frequência das palavras num texto. Com expoente negativo, sistemas de poucos planetas são os mais comuns.

7. **Lei de potência quebrada**
   - FONTE: usada para o raio e para o período do planeta mais interno; quebra de raio em 3 R⊕ (fixa) e de período em ≃ 5–6 dias (ajustada; 10,4 dias no M_222).
   - CONTEXTO: é uma distribuição cuja inclinação muda num ponto: abaixo da quebra a frequência varia de um jeito, acima de outro. Atenção ao sinal dos expoentes: a fonte escreve Pr ∝ R^(−αR) e Pr ∝ P^(−αP) nas equações, mas lista valores negativos nas tabelas (αR = −1.5, βR = −8.0, βP ≈ −0.8 a −1.0); lidos ao pé da letra, dariam distribuições crescentes, o contrário do que as Figs. 12 e 13 mostram. A convenção de sinal é ambígua na fonte. Não traduzir os expoentes em palavras; limitar-se ao que as figuras e o texto sustentam: planetas pequenos são os mais numerosos, a ocorrência despenca acima de cerca de 3 raios terrestres e a distribuição de períodos do planeta mais interno é aproximadamente plana abaixo da quebra ("a flat distribution below Pbreak", p. 15).

8. **"Ervilhas na vagem" (peas in a pod)**
   - FONTE: os raios dos planetas externos são sorteados em torno do raio do mais interno (σR = 0,22), com caudas pesadas (t de Student).
   - CONTEXTO: padrão descrito por Weiss et al. (2018): planetas de um mesmo sistema tendem a ter tamanhos parecidos entre si e espaçamento regular.

9. **Relação massa–raio**
   - FONTE: Eqs. 7–8 (Chen & Kipping 2017), com quebra em 1,23 R⊕.
   - CONTEXTO: o trânsito mede o raio, não a massa; a relação empírica converte um no outro. Pelas equações da fonte, um planeta de 2 R⊕ teria cerca de 4,7 massas terrestres e um de 4 R⊕, cerca de 15 (cálculo próprio). Abaixo de 1,23 R⊕ a massa cresce depressa com o raio (planetas rochosos); acima, mais devagar (envelopes de gás incham o raio).

10. **Raio de Hill e espaçamento**
    - FONTE: os planetas são colocados a fH raios de Hill mútuos do vizinho interno; média de fH entre ≃ 27 e 31 e dispersão relativa σH ≃ 0,34–0,39.
    - CONTEXTO: o raio de Hill delimita a região em que a gravidade do planeta domina sobre a da estrela. Medir a separação em raios de Hill é medir em "unidades de alcance gravitacional": pares muito próximos nessa escala se perturbam até a instabilidade. Exemplo (cálculo próprio com as Eqs. 11–12): dois planetas de 5 massas terrestres em torno de uma estrela como o Sol, separados por 27 raios de Hill, ficam com razão de períodos ≈ 2.

11. **Déficit de Momento Angular (AMD), excentricidade e inclinação mútua**
    - FONTE: o AMD parametriza a "excitação orbital"; há um valor crítico acima do qual o sistema não é estável; o ExoMOD distribui uma fração fAMD desse valor em partes iguais entre os planetas; resultado preferido fAMD ≃ 0,62.
    - CONTEXTO: o AMD é a diferença entre o momento angular que o sistema teria se todas as órbitas fossem circulares e coplanares e o que ele tem de fato; vale zero para órbitas perfeitamente circulares e alinhadas e cresce com excentricidades (órbitas mais alongadas) e inclinações mútuas (planos orbitais desalinhados). Na evolução de longo prazo ele se conserva e apenas troca de mãos entre os planetas, por isso funciona como um "orçamento" de desordem. Como a parte de cada planeta é ponderada por sua massa, a mesma cota perturba menos um planeta massivo.

12. **Ressonância de movimento médio (3:2 e 2:1)**
    - FONTE: sistemas de baixa complexidade têm razões de período próximas de 1,5 e 2.
    - CONTEXTO: dois planetas estão em ressonância quando seus períodos guardam razão próxima de números inteiros pequenos; os puxões gravitacionais se repetem na mesma configuração e podem travar as órbitas. Exemplos: Netuno e Plutão (3:2); Io, Europa e Ganimedes, luas de Júpiter (cadeia 4:2:1). Cadeias ressonantes são assinatura esperada de planetas que migraram num disco de gás.

13. **Complexidade de lacunas (gap complexity)**
    - FONTE: varia de 0 a 1; C = 0 para planetas igualmente espaçados em log-período; "nearly 60%" dos sistemas do Kepler têm C < 0,1 contra "about 40%" no modelo-base; planetas não detectados criam lacunas artificiais e aumentam C.
    - CONTEXTO: igualmente espaçados em logaritmo significa razão constante entre períodos vizinhos (por exemplo, cada planeta com período 1,5 vez o do anterior). A métrica exige ao menos três planetas (duas lacunas) para ser calculada.

14. **Partição de raios e monotonicidade de raios**
    - FONTE: Q_R = 0 se todos os raios são iguais e tende a 1 com um planeta dominante; M_R vai de −1 a +1 e é positivo quando os raios crescem para fora.
    - CONTEXTO: são versões, para raios, de métricas criadas por Gilbert & Fabrycky (2020) para massas. A leitura de que M_R positivo significa "maiores mais longe" decorre do texto da fonte (planetas distantes precisam ser maiores para ser detectados e isso empurra M_R para o lado positivo).

15. **Inferência bayesiana, evidência, fator de Bayes, MultiNest**
    - FONTE: o MultiNest calcula a evidência de cada modelo e as distribuições a posteriori dos parâmetros; Δ ln Z é a diferença em relação ao melhor modelo da categoria.
    - CONTEXTO: a evidência (Z) mede quão bem um modelo, considerados todos os valores possíveis de seus parâmetros, prevê os dados; a razão entre evidências é o fator de Bayes. Uma diferença de 17 em ln Z corresponde a uma razão de cerca de 24 milhões para um; de 7,1, cerca de 1.200 para um; de 0,5 a 3,6 (modelos-base), entre 1,6 e 37 para um (cálculo próprio). Um gráfico de cantos (*corner plot*) mostra, na diagonal, a distribuição de cada parâmetro e, fora dela, como pares de parâmetros variam juntos.

16. **Teste de Kolmogorov-Smirnov (KS) e valor p**
    - FONTE: p de 33% e 34% (períodos e razões no M_219), p > 0,05 e p > 0,1 nas demais métricas; ∼ 10^−5 para solitários contra múltiplos.
    - CONTEXTO: o teste compara duas distribuições pela maior distância entre suas curvas acumuladas; p é a probabilidade de uma diferença tão grande surgir por acaso se as duas amostras viessem da mesma população. p alto não prova igualdade, só indica que os dados não permitem distinguir; p minúsculo indica diferença real.

17. **Histograma diferencial e curva acumulada (CDF)**
    - FONTE: todas as figuras de comparação têm contagens à esquerda e CDF à direita.
    - CONTEXTO: a curva acumulada mostra, para cada valor do eixo horizontal, a fração da amostra abaixo dele; por não depender da escolha das caixas do histograma, evidencia melhor pequenas diferenças.

18. **Duração de trânsito normalizada (ξ)**
    - FONTE: combina a razão entre durações de trânsito de dois planetas vizinhos com a razão de seus períodos; deve ter pico em 1 para planetas da mesma estrela, e o pico alarga com inclinações mútuas maiores.
    - CONTEXTO: planetas mais distantes andam mais devagar e demoram mais a cruzar o disco estelar, numa proporção previsível; desvios dessa proporção indicam que os planetas cruzam a estrela em latitudes diferentes, isto é, que os planos orbitais não coincidem. A fórmula impressa na p. 16 traz a razão de durações com o planeta externo no numerador, diferente da convenção usual (interno/externo); não reproduzir a fórmula na matéria, só o conceito.

19. **Zona habitável e eta-Terra (η⊕)**
    - FONTE: zona entre rin = √(L∗/1.1) e rout = √(L∗/0.53); η⊕ = 0,15–0,18 (0,5–2 R⊕) nos modelos de Poisson; 0,05 se não houver planetas além de 300 dias.
    - CONTEXTO: zona habitável é a faixa de distâncias em que um planeta rochoso com atmosfera adequada poderia manter água líquida na superfície; eta-Terra é a fração de estrelas com ao menos um planeta de tamanho próximo ao da Terra nessa faixa. Os limites da fonte equivalem a receber entre 1,1 e 0,53 vez o fluxo de luz que a Terra recebe; para o Sol, 0,95 a 1,37 unidade astronômica (cálculo próprio), intervalo idêntico ao da zona conservadora clássica de Kasting, Whitmire & Reynolds (1993), que a fonte não cita. Em torno de uma estrela como o Sol isso corresponde a períodos de cerca de 340 a 590 dias (cálculo próprio) — inteiramente fora do domínio calibrado (até 300 dias), o que explica o peso do "efeito de borda"; só em estrelas menos luminosas a zona habitável cai dentro dele. Estimativas de eta-Terra na literatura variam muito; valores de outros estudos além dos citados pela fonte (Mulders et al. 2018: 36 ± 14%; Hsu et al. 2019: 16 +11/−6 %): não confirmado.

20. **Variações do tempo de trânsito (TTV)**
    - FONTE: o ExoMOD foi criado para prever estatisticamente TTVs causadas pela interação gravitacional entre planetas (Paper II).
    - CONTEXTO: num sistema com um só planeta, os trânsitos ocorrem com a regularidade de um relógio; a atração de um vizinho adianta ou atrasa as passagens em segundos ou minutos, e isso denuncia planetas que não transitam. (Tema da matéria 07; aqui, uma frase de ponte basta.)

21. **Migração no disco, cadeias ressonantes e instabilidades**
    - FONTE: sistemas ricos e regulares teriam preservado o arranjo produzido por acreção e migração no disco protoplanetário de gás e por ressonâncias; sistemas de menor multiplicidade teriam evoluído dessas configurações por instabilidades dinâmicas (Izidoro et al. 2017, 2021; Goldberg & Batygin 2022).
    - CONTEXTO: planetas jovens trocam momento angular com o disco de gás e poeira e deslizam para perto da estrela; ao se aproximarem uns dos outros, podem ser capturados em ressonância, formando "correntes". Quando o gás se dissipa, muitas correntes se desestabilizam: órbitas se cruzam, planetas colidem e se fundem, e o sistema final fica menos populoso, mais espaçado e mais inclinado.

22. **Vale de raios e mini-Netunos**
    - FONTE: o modelo não inclui o vale de raios de Fulton et al. (2017); a quebra da lei de potência captura a virada na ocorrência perto dos raios de mini-Netunos.
    - CONTEXTO: o vale é a escassez de planetas entre cerca de 1,5 e 2 raios terrestres, que separa super-Terras rochosas de mini-Netunos com envelope gasoso. Netuno tem 3,9 raios terrestres; o limite superior de 7 R⊕ do estudo fica entre Netuno e Saturno (≈ 9 R⊕).

---

## 7. IDEIAS DE ANALOGIAS E DE CENAS DE ABERTURA

### Analogias (fiéis à física do problema)

1. **O braço do violão (complexidade de lacunas e ressonâncias).** Os trastes de um violão não são equidistantes em centímetros: cada um encurta a corda pela mesma proporção, de modo que estão igualmente espaçados em logaritmo — exatamente a definição de C = 0, em que cada planeta tem período igual ao do vizinho multiplicado por um fator constante. Arrancar um traste (um planeta que não transita) deixa um vão duplo e torna o padrão irregular: é assim que as não detecções inflam a complexidade. As razões 3:2 e 2:1, perto das quais os sistemas regulares se acumulam, são as mesmas da quinta justa e da oitava na música. Cuidado: nas órbitas as razões são próximas, não exatas.
2. **O censo pelas janelas (viés de observação e modelagem direta).** Contar os moradores de uma cidade olhando, de um único ponto da rua, apenas as janelas voltadas para você, e anotando só quem passa diante da vidraça ao menos três vezes durante a vigília e é grande o bastante para fazer sombra visível. Para saber quantos moram ali de verdade, o ExoMOD constrói cidades inteiras no computador, com moradores conhecidos, aplica a elas a mesma vigília limitada e procura a cidade simulada cuja "vista da rua" coincide com a real.
3. **O orçamento de desordem (AMD).** Cada sistema tem um teto de desordem orbital que pode gastar em órbitas alongadas e planos inclinados sem se desfazer; o ExoMOD descobre que os sistemas do Kepler gastam em média cerca de 62% desse teto. O valor é repartido em cotas iguais: com mais planetas, cada cota é menor (órbitas mais circulares e alinhadas), e a mesma cota desalinha menos um planeta pesado do que um leve — como o mesmo empurrão desloca menos um caminhão do que uma bicicleta. Imagem complementar: órbitas coplanares são discos de vinil empilhados, vistos de lado todos ao mesmo tempo; inclinados entre si, quem enxerga um de perfil perde os outros.

### Cenas de abertura

1. **O Sol visto por um Kepler alienígena.** Aplicadas ao Sistema Solar, as regras do estudo (períodos de 3 a 300 dias, raios de 0,5 a 7 Terras, três trânsitos) deixam um único planeta na conta: Vênus. Mercúrio é pequeno demais, a Terra demora demais. E um observador distante teria cerca de 0,6% de chance de estar alinhado para ver Vênus cruzar o Sol (cálculo próprio: raio solar dividido pelo raio da órbita, 0,00465/0,723 UA), num escurecimento de umas 76 partes por milhão. Para quase toda a galáxia, o Sol pareceria uma estrela sem planetas. Gancho: é esse o problema que o ExoMOD tenta inverter para as 107.983 estrelas do Kepler. (Tudo CONTEXTO, exceto os cortes.)
2. **A pergunta que quatro anos de dados não respondem.** Abrir com o Kepler fitando o mesmo retalho de céu entre o Cisne e a Lira e com a frase dos autores: não vemos mais planetas neste sistema porque as órbitas estão desalinhadas ou porque eles não existem? Números da fonte para o contraste: 2.761 planetas no catálogo filtrado; entre 240 mil e 280 mil no universo simulado que reproduz esse catálogo — para cada planeta registrado, perto de uma centena que o telescópio não tinha como ver (cálculo próprio a partir de ≃ 1,0% detectado).
3. **Dez milhões de sóis por rodada.** Dentro do supercomputador Athena, da NASA, cada tentativa do ExoMOD acende 10 milhões de estrelas fictícias, povoa cada uma com planetas, sorteia de onde um observador as olha e conta o que um Kepler de mentira registraria: 200 mil a 300 mil planetas por rodada. Foram cerca de 30 milhões de avaliações só na primeira passada, e mais de duzentos modelos testados, até que o céu simulado ficasse estatisticamente indistinguível do real. Alternativa de cena, se a redação preferir um objeto concreto: Kepler-102 (KOI-82), cinco planetas cujos períodos sobem como degraus de uma escada bem construída, cada um entre 1,33 e 1,7 vez o anterior — a "memória" de que fala o artigo.

---

## 8. INVENTÁRIO VISUAL

O artigo tem 14 figuras numeradas (Fig. 1 a Fig. 14), uma por página, nas p. 37–50. Não há esquemas, figuras de apêndice nem resumo gráfico. As sete tabelas (p. 33–36) não entram. Todas as figuras estão embutidas no PDF como imagens matriciais de baixa resolução (cerca de 600 a 750 pixels de largura); os recortes em 300 dpi são reamostragens e ficam levemente borrados — limitação do original. Os arquivos finais estão em `imagens/fig01.png` a `imagens/fig14.png`; metadados em `figuras.json`.

Nas figuras, os autores chamam de "blue" o que aparece em azul-claro (ciano) nos histogramas e curvas do Kepler.

- **Fig. 1 — p. 37 — fig01.png.** Legenda original: "Fig. 1.— A corner plot of posteriors from the M_219 model. See Table 2 for the definition of parameters (1) to (6), their prior bounds, and the best-fit values obtained from MultiNest."
- **Fig. 2 — p. 38 — fig02.png.** Legenda original: "Fig. 2.— Marginalized best-fit M_obs from the M_219 model (red lines) is compared to marginalized D_kep (blue histograms and blue lines). The two columns of plots show the differential (left) and cumulative distribution functions (right). From top to bottom, the rows of plots are the: (1) observed multiplicity (m_obs), (2) orbital periods of all planets (P_orb), (3) orbital periods of singles (planets in systems of observed multiplicity m_obs = 1), (4) orbital periods of multis (observed multiplicity m_obs ≥ 2), and (5) orbital period ratios of neighbor planets (P_j/P_{j−1} for 2 ≤ j ≤ m_obs). The green dashed lines in rows (3) and (4) are plotted for reference: the period distribution of multis in (3) and singles in (4). Note that the top plots show the planet multiplicity, as defined in Section 2.2.2, and not the system multiplicity as in Zhu et al. (2018) or He et al. (2020)."
- **Fig. 3 — p. 39 — fig03.png.** Legenda original: "Fig. 3.— Marginalized best-fit M_obs from the M_219 model (red lines) is compared to marginalized D_kep (blue histograms and blue lines). The two columns of plots show the differential (left) and cumulative distribution functions (right). From top to bottom, the rows of plots show: the (1) planet radius (R_pl), (2) radius ratio of neighbor planets (R_j/R_{j−1} for 2 ≤ j ≤ m_obs), (3) transit depth (δ), (4) transit duration (T_dur), and (5) period-normalized transit duration ratio (ξ)."
- **Fig. 4 — p. 40 — fig04.png.** Legenda original: "Fig. 4.— Marginalized best-fit M_obs from the M_219 model (red lines) is compared to marginalized D_kep (blue histograms and blue lines). The two columns of plots show the differential (left) and cumulative distribution functions (right). From top to bottom, the rows of plots show: the (1) radius partitioning (Q_R), (2) radius monotonicity (M_R), and (3) gap complexity (C) (Gilbert & Fabrycky 2020, He et al. 2020)."
- **Fig. 5 — p. 41 — fig05.png.** Legenda original: "Fig. 5.— Marginalized best-fit observed multiplicity distributions (red lines) from M_220 (top panel), M_221 (middle) and M_222 (bottom) are compared to marginalized D_kep (blue histogram and blue lines). The two columns of plots show the differential (left) and cumulative distribution functions (right)."
- **Fig. 6 — p. 42 — fig06.png.** Legenda original: "Fig. 6.— The orbital period ratios of all Kepler planets (blue histogram and blue line) are compared to that of Kepler planets in systems with the gap complexity C < 0.1 and observed multiplicity m_obs ≥ 4 (black lines). Planets in the low gap complexity systems are often found near the 3:2 and 2:1 mean motion resonances (vertical dashed lines). These systems contribute to the divergence between the model and observed gap complexities in Fig. 4." Nota: em várias caixas o histograma preto (subconjunto) fica acima do azul-claro (todos os planetas), o que só é possível se o preto estiver reescalado; a legenda não diz. Não descrever o eixo vertical como contagem absoluta do subconjunto.
- **Fig. 7 — p. 43 — fig07.png.** Legenda original: "Fig. 7.— A corner plot of posteriors from the M_221 model. See Table 5 for the definition of parameters (1) to (6), their prior bounds, and the best-fit values obtained from MultiNest."
- **Fig. 8 — p. 44 — fig08.png.** Legenda original: "Fig. 8.— A corner plot of posteriors from the M_228 model. See Table 7 for the definition of parameters (1) to (7), their prior bounds, and the best-fit values obtained from MultiNest."
- **Fig. 9 — p. 45 — fig09.png.** Legenda original: "Fig. 9.— Marginalized best-fit M_obs from the M_228 model (red lines) is compared to marginalized D_kep (blue histograms and blue lines). The two columns of plots show the differential (left) and cumulative distribution functions (right). From top to bottom, the rows of plots show the: (1) observed multiplicity (m_obs), (2) orbital periods of all planets (P_orb), (3) orbital periods of singles (planets in systems of observed multiplicity m_obs = 1), (4) orbital periods of multis (observed multiplicity m_obs ≥ 2), and (5) orbital period ratios of neighbor planets (P_j/P_{j−1} for 2 ≤ j ≤ m_obs). The green dashed lines in rows (3) and (4) are plotted for reference: the period distribution of multis in (3) and singles in (4)."
- **Fig. 10 — p. 46 — fig10.png.** Legenda original: "Fig. 10.— Marginalized best-fit M_obs from the M_228 model (m* = 4.5, red lines) is compared to marginalized D_kep (blue histograms and blue lines). The two columns of plots show the differential (left) and cumulative distribution functions (right). From top to bottom, the rows of plots show: the (1) gap complexity C for all Kepler systems (Gilbert & Fabrycky 2020, He et al. 2020), (2) C for systems with m_obs = 3, and (3) C for systems with m_obs ≥ 4. The green lines in rows (2) and (3) are plotted for reference: the C distribution for m_obs ≥ 4 in (2) and m_obs = 3 in (3)."
- **Fig. 11 — p. 47 — fig11.png.** Legenda original: "Fig. 11.— Marginalized best-fit M_obs from the M_228 model (m* = 4.5, red lines) is compared to marginalized D_kep (blue histograms and blue lines). The two columns of plots show the differential (left) and cumulative distribution functions (right). From top to bottom, the rows of plots show: the (1) radius monotonicity M_R for all Kepler systems (Gilbert & Fabrycky 2020, He et al. 2020), (2) M_R for systems with R_1 < 2 R⊕, and (3) M_R for systems with R_1 > 2 R⊕. The green lines in rows (2) and (3) are plotted for reference: the M_R distribution for R_1 > 2 R⊕ in (2) and R_1 > 2 R⊕ in (3)." Nota: a última frase repete "R_1 > 2 R⊕" para as duas fileiras; pela lógica das Figs. 2, 9 e 10 e pelo que o gráfico mostra, a curva verde da fileira (3) deve ser a de R_1 < 2 R⊕ (lapso do original, transcrito como está).
- **Fig. 12 — p. 48 — fig12.png.** Legenda original: "Fig. 12.— Marginalized best-fit M_int from the M_228 (Poisson, red lines) and M_235 (Zipfian, blue lines) models. The two columns of plots show the differential (left) and cumulative distribution functions (right). From top to bottom, the rows of plots show the: (1) intrinsic multiplicity (m_int), (2) orbital periods of all planets (P_orb), (3) orbital periods of singles (planets in systems of intrinsic multiplicity m_int = 1), (4) orbital periods of multis (intrinsic multiplicity m_int ≥ 2), and (5) orbital period ratios of neighbor planets (P_j/P_{j−1} for 2 ≤ j ≤ m_int). Note that the top plots show the planet multiplicity, as defined in Section 2.2.2, and not the system multiplicity as in Zhu et al. (2018) or He et al. (2020)." Nota: no painel esquerdo da segunda fileira, o rótulo superior do eixo vertical ("1.5×10⁴") está cortado na imagem original.
- **Fig. 13 — p. 49 — fig13.png.** Legenda original (termina truncada no PDF, com vírgula): "Fig. 13.— Marginalized best-fit M_int from the M_228 (Poisson, red lines) and M_235 (Zipfian, blue lines) models. The two columns of plots show the differential (left) and cumulative distribution functions (right). From top to bottom, the rows of plots show: the (1) planet radius (R_pl), (2) radius ratio of neighbor planets (R_j/R_{j−1} for 2 ≤ j ≤ m_int), (3) transit depth (δ)," Nota: a figura tem só três fileiras, de modo que nada parece faltar além do ponto final; no painel esquerdo da segunda fileira os rótulos do eixo vertical se sobrepõem na imagem original.
- **Fig. 14 — p. 50 — fig14.png.** Legenda original: "Fig. 14.— Marginalized best-fit M_int from the M_228 (Poisson, red lines) and M_235 (Zipfian, blue lines) models. The two columns of plots show the differential (left) and cumulative distribution functions (right). From top to bottom, the rows of plots show: the (1) radius partitioning (Q_R), (2) radius monotonicity (M_R), and (3) gap complexity (C) (Gilbert & Fabrycky 2020, He et al. 2020)."

Sugestão de uso na matéria (a critério das etapas seguintes): Fig. 2 ou 9 (o modelo reproduz o catálogo), Fig. 4 e Fig. 10 (o problema e a solução da complexidade de lacunas), Fig. 6 (ressonâncias 3:2 e 2:1), Fig. 11 (monotonicidade) e Fig. 12 (o que existe de fato, antes do viés). As Figs. 1, 7 e 8 (gráficos de cantos) são técnicas e pedem legenda mais didática.

Direitos: o preprint está sob a licença não exclusiva de distribuição do arXiv (não é Creative Commons); os direitos das figuras permanecem com os autores. Crédito adotado em todas: "Crédito: Nesvorný et al. (2026), ApJ (no prelo), arXiv:2608.28548 · reprodução para fins jornalísticos, direitos reservados aos autores".

---

## 9. PONTOS DE ATENÇÃO PARA A REDAÇÃO (inconsistências internas da fonte e armadilhas)

1. **Tabelas 4 e 6 contra o texto.** As tabelas dos modelos M_220 e M_222 listam fAMD = 1.0 na linha (7), mas suas legendas, a Tabela 1 e o texto dizem fAMD = 0.3. Tratar como lapso das tabelas: usar 0,3.
2. **Incerteza de fAMD.** Texto (p. 20): 0.62 +0.12/−0.10; Tabela 7: 0.623 +0.119/−0.099; conclusões (p. 26): ≃ 0.62 ± 0.12. Recomendado: "cerca de 0,62".
3. **Fração de estrelas com planetas.** 97% no texto (p. 24; modelos de Poisson) e "> 95%" nas conclusões (p. 26). Nos modelos de Zipf é 100% por construção, não por resultado.
4. **"m ≥ 5" do resumo é multiplicidade intrínseca** (transição em m∗ = 4.5). Os sistemas observados a que se atribui "memória" são os de m_obs ≥ 4 (p. 21); a Tabela 3 lista sistemas com m_obs ≥ 3 e C < 0.1; a Fig. 6 usa m_obs ≥ 4 e C < 0.1. Não misturar os três recortes.
5. **Contagens por multiplicidade são de planetas, não de sistemas.** 657 e 129 não são múltiplos de 2 e 4, e a fonte não explica o motivo. Não converter em "número de sistemas duplos" ou "quádruplos".
6. **2,4 planetas por estrela vale só para o domínio do modelo** (0,5–7 R⊕; 3–300 dias). Não é o número total de planetas por estrela.
7. **"50% de chance"** é regra prática dos autores, derivada de médias de 0,39 a 0,58 planeta interno ou intermediário não detectado por sistema no M_228.
8. **Eta-Terra**: 15–18% depende de extrapolar a arquitetura além de 300 dias; cai para cerca de 5% sem planetas além desse limite. Apresentar sempre os dois números juntos. O valor de 28% do M_221 é de um modelo de Zipf.
9. **Conclusão 2** remete as distribuições intrínsecas à "Section 4"; elas estão na Seção 3.3 (lapso sem efeito sobre o conteúdo).
10. **Legenda da Fig. 13 truncada e lapso na legenda da Fig. 11** (ver seção 8).
11. **Fórmula de ξ** (p. 16) aparentemente com índices invertidos em relação à definição usual; não reproduzir.
12. **Referências ausentes da lista** (Berger et al. 2020 e 2026, Zhu 2019, Weiss et al. 2022, "Skilling et al. 2014", Paper II): não inventar dados bibliográficos.
13. **O Paper II não tem identificador no Paper I** ("submitted"); o número arXiv:2608.28550 vem do PDF da matéria 07.
14. **Status de publicação**: "ApJ, in press" segundo o arXiv; sem volume, páginas nem DOI da revista. Não escrever "publicado no ApJ"; usar "aceito para publicação" ou "no prelo".
15. **O post do Astrobiology.com** é a reprodução do resumo; não há declarações, entrevistas nem comunicado de imprensa entre as fontes.
16. **Sinal dos expoentes das leis de potência**: equações (3)–(4) e (9)–(10) e tabelas usam convenções de sinal aparentemente opostas (ver item 7 da seção 6). Não descrever inclinações numéricas na matéria.
17. **Parâmetro "fH" das tabelas** é a média µH da distribuição de fH (ver 2.2.5); o espaçamento típico é de cerca de 27 a 31 raios de Hill mútuos, na definição da Eq. 11 (que usa o semieixo do planeta interno, não a média dos dois).
18. **Licença**: a licença do arXiv não autoriza terceiros a reproduzir as figuras; a skill (6.3) manda não embutir imagem quando a licença não permite. O crédito adotado segue a orientação da pauta ("reprodução para fins jornalísticos, direitos reservados aos autores"); a decisão de embutir cabe à redação.
