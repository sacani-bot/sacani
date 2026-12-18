# Dossiê — O ciclo de vida das nuvens moleculares, III: mapeando as taxas de formação de H2 em ambientes diferentes

Fonte principal: Johnson, M., Burkhart, B., Malamud, U., Bialy, S., Godard, B., & Dharmawardena, T. (2026). "The Molecular Cloud Lifecycle. III. Mapping H2 Formation Rates in Different Environments". Preprint no arXiv (arXiv:2612.19255v1 [astro-ph.GA], enviado em 11 de dezembro de 2026), submetido ao The Astrophysical Journal ("Submitted to ApJ 12/9/2026", campo Comments do arXiv). Sem revisão por pares. Licença da versão do arXiv: CC BY 4.0. 27 páginas, 17 figuras, 3 tabelas. DOI do arXiv: 10.48550/arXiv.2612.19255 (a página do arXiv o descreve como "arXiv-issued DOI via DataCite (pending registration)").

Fonte da pauta: post do Astrobiology.com de 17 de dezembro de 2026 (assinado por Keith Cowing), que reproduz o resumo do artigo e marca as etiquetas astro-ph.GA, astrochemistry, imaging, Interstellar, interstellar medium, photodissociation, RAMSES, Spectroscopy. O post não traz falas dos autores nem dados além do resumo.

Estágio: preprint submetido. Não escrever "publicado". Linha sugerida pela ficha: "O trabalho foi submetido à revista The Astrophysical Journal e está disponível no arXiv, ainda sem revisão por pares."

---

## 1. Fato central em uma frase

Uma equipe liderada por Madisen Johnson e Blakesley Burkhart (Universidade Rutgers), com colegas do Instituto Flatiron, do Technion, do Observatório de Paris, da Escola Normal Superior, da Universidade Monash e da Universidade de Nova York, usou simulações de computador do gás entre as estrelas para criar uma receita que estima, a partir de mapas observáveis de hidrogênio, quanto hidrogênio molecular (H2) se forma em cada ponto de uma nuvem conforme a intensidade da radiação ultravioleta local, e, aplicando-a à nuvem Eos, a cerca de 94 a 130 parsecs do Sol, concluiu que ali a radiação destrói H2 cerca de 20 vezes mais depressa do que a poeira o fabrica (taxas médias de 0,0153 contra 0,304 massa solar por parsec quadrado por milhão de anos), de modo que a nuvem está se desfazendo em uma escala de cerca de 6 milhões de anos; o trabalho, divulgado no arXiv em 11 de dezembro de 2026 e submetido ao The Astrophysical Journal, importa porque oferece, segundo os autores, um modo prático de mapear o "ciclo de vida" do hidrogênio molecular dentro de nuvens próximas, levando em conta o ambiente.

(Observação: "cerca de 20 vezes" é aritmética da redação: 0,304 / 0,0153 ≈ 19,9; a fonte dá a razão das médias, 0,0502, e diz "an order of magnitude below destruction".)

---

## 2. Inventário de dados (na ordem do artigo, com página)

### Metadados (p. 1 e registro do arXiv)
- Título: "The Molecular Cloud Lifecycle. III. Mapping H2 Formation Rates in Different Environments" (p. 1).
- Cabeçalho do PDF: "Draft version December 15, 2026"; "Typeset using LATEX twocolumn style in AASTeX7.0.2" (p. 1).
- Carimbo lateral: "arXiv:2612.19255v1 [astro-ph.GA] 11 Dec 2026" (p. 1).
- Registro do arXiv: [v1] Fri, 11 Dec 2026 19:00:03 UTC (6.761 KB); Comments: "27 pages, 17 figures, 3 tables, Submitted to ApJ 12/9/2026"; Subjects: Astrophysics of Galaxies (astro-ph.GA); licença CC BY 4.0 (link creativecommons.org/licenses/by/4.0/).
- Autores e afiliações (p. 1):
  - Madisen Johnson (1)
  - Blakesley Burkhart (1, 2)
  - Uri Malamud (3)
  - Shmuel Bialy (3)
  - Benjamin Godard (4, 5)
  - Thavisha Dharmawardena (6, 2, 7)
  - 1 Rutgers University, Department of Physics and Astronomy, Piscataway, NJ, USA
  - 2 Center for Computational Astrophysics, Flatiron Institute, 162 Fifth Avenue, New York, NY 10010, USA
  - 3 Technion – Israel Institute of Technology, Haifa, Israel
  - 4 Observatoire de Paris, Université PSL, Sorbonne Université, LERMA, 75014, Paris, France
  - 5 Laboratoire de Physique de l'École Normale Supérieure, ENS, Université PSL, CNRS, Sorbonne Université, Université de Paris, 75005, Paris, France
  - 6 Monash University, 10 College Walk, Clayton, VIC 3800, Australia
  - 7 Center for Cosmology and Particle Physics, New York University, 726 Broadway, New York, 10003, NY, USA
- Palavras-chave (p. 1): methods: analytical; methods: numerical; ISM: clouds; ISM: lines and bands; ISM: photodissociation regions (PDR); galaxies: ISM; galaxies: star formation.

### Resumo (p. 1)
- A formação e a destruição de H2 regulam o conteúdo molecular e a evolução do meio interestelar (ISM); mapear esses processos nas nuvens moleculares continua observacionalmente difícil.
- Os autores desenvolvem um arcabouço observacional para estimar taxas de formação e destruição de H2 espacialmente resolvidas, calibrando a prescrição de formação com simulações RAMSES fora do equilíbrio do ISM multifásico.
- A taxa efetiva de formação segue uma lei de potência quebrada na densidade de coluna total de hidrogênio, com normalizações kWNM = 7,9 × 10⁻¹⁸ s⁻¹ e kCNM = 3,2 × 10⁻¹⁶ s⁻¹.
- A coluna de transição escala com o campo ultravioleta distante incidente como Ntrans ∝ G0^0,89 e marca aproximadamente a coluna em que a probabilidade de encontrar gás do meio neutro frio chega a 50%.
- Em Eos: densidades superficiais médias de taxa de formação e de destruição de 1,53 × 10⁻² e 0,30 M☉ pc⁻² Myr⁻¹, respectivamente.
- A fotodissociação domina na maior parte da nuvem; a região MBM 40 tem formação aumentada (no PDF: "the CO bright MBM 40 region"; no resumo do arXiv e do Astrobiology.com: "the dense MBM 40 region").

### Introdução (p. 1–3)
- H2 é a molécula mais abundante do universo e o principal constituinte das nuvens moleculares, locais de formação estelar nas galáxias (McKee & Ostriker 2007; Kennicutt & Evans 2012) (p. 1).
- Formação e destruição de H2 têm papel central no "ciclo bariônico galáctico": montagem de gás atômico difuso em nuvens moleculares, sobrevivência e dispersão das nuvens e conversão de gás em estrelas (Tacconi et al. 2020; Chevance et al. 2023) (p. 1).
- O H2 se forma principalmente na superfície de grãos de poeira interestelar: átomos de hidrogênio adsorvem, migram e se recombinam antes de voltar à fase gasosa como moléculas (Hollenbach & Salpeter 1971; Jura 1974; Wakelam et al. 2017) (p. 1).
- Coeficiente de formação típico: R ≈ 3 × 10⁻¹⁷ cm³ s⁻¹ (Jura 1974) (p. 1).
- O H2 é fotodissociado por fótons do ultravioleta distante (FUV) nas bandas de Lyman–Werner, hν = 11,2–13,6 eV; a absorção excita a molécula a um estado eletrônico, seguida de decaimento radiativo, e uma fração desses decaimentos leva à dissociação (Stecher & Williams 1967; Draine & Bertoldi 1996) (p. 1).
- A competição entre formação em grãos e fotodissociação regula a transição atômico-molecular em regiões de fotodissociação (PDRs) e nas nuvens (Tielens & Hollenbach 1985; Hollenbach & Tielens 1999) (p. 2).
- Nenhuma das duas taxas é medida diretamente. A taxa de fotodissociação se relaciona com a intensidade da emissão fluorescente produzida pelo bombeamento de H2 por FUV; a fluorescência observada permite inferir a destruição integrada ao longo da linha de visada (Bialy et al. 2015, 2025). A formação não tem diagnóstico de emissão análogo; é estimada a partir das colunas total e atômica de hidrogênio, por meio de uma relação entre coluna e taxa de formação integrada (p. 2).
- O coeficiente efetivo ⟨Rn⟩eff descreve a taxa de formação ponderada pela densidade, integrada numa linha de visada, levando em conta a estrutura de densidade não resolvida; depende da distribuição de condições físicas e precisa ser calibrado com simulações (p. 2).
- Teorias analíticas da transição HI–H2 mostram que a coluna de transição depende do parâmetro adimensional αG (razão entre a taxa de fotodissociação não atenuada e a taxa de formação) (Sternberg et al. 2014; Bialy & Sternberg 2016; Bialy et al. 2017; Krumholz et al. 2008, 2009; McKee & Krumholz 2010); a coluna de blindagem atômica cresce com a intensidade da radiação, mas a dependência não é universalmente linear. Aplicações a PDRs e a gás molecular próximo e extragaláctico: Bialy & Sternberg 2015; Schruba et al. 2018; Sternberg et al. 2021; Ranjan et al. 2018; Bialy et al. 2017; Syed et al. 2022; Park et al. 2023; Imara & Burkhart 2016; Johnson et al. 2025. Essas teorias caracterizam a transição em equilíbrio e não dão, sozinhas, estimativas resolvidas das taxas integradas (p. 2).
- Nota de rodapé 8: o G de αG é distinto de G0, que denota a intensidade do campo FUV incidente (p. 2).
- Bialy et al. (2025): combinar emissão fluorescente de H2 com medidas das colunas total e atômica de hidrogênio restringe as taxas integradas de formação e destruição em linhas de visada individuais; com simulações SILCC-Zoom (Walch et al. 2015; Seifried et al. 2017), derivaram relação de lei de potência entre ⟨Rn⟩eff e N com normalização k0 = 2,0 × 10⁻¹⁶ s⁻¹ e inclinação α = 1,3; o coeficiente efetivo cresce com a coluna em vez de ser constante (p. 2).
- Burkhart et al. (2024) estenderam o arcabouço investigando a evolução temporal das taxas e sua ligação com a evolução das nuvens e a eficiência de formação estelar (p. 2).
- Limitação da calibração de Bialy et al. (2025): derivada de uma simulação com um conjunto específico de parâmetros ambientais; a relação pode depender do campo FUV, do forçamento turbulento e da taxa de ionização por raios cósmicos (CRIR) (p. 2).
- O campo FUV ambiente varia muito, de regiões fracamente irradiadas longe de estrelas massivas a ambientes intensos perto de associações OB (Mathis et al. 1983; Draine 2011); em nuvens próximas é difícil de restringir, pois depende dos traçadores, das propriedades da poeira e da geometria das fontes (p. 2).
- Este trabalho: prescrição dependente da radiação para a taxa efetiva de formação em função da coluna total; suíte de simulações RAMSES fora do equilíbrio do ISM multifásico com G0 de 0,2 a 3,2; uma única lei de potência não descreve toda a faixa de colunas; há dois regimes (baixa e alta densidade) ligados por uma coluna de transição Ntrans; lei de potência quebrada; a dependência dominante na radiação está no deslocamento de Ntrans; investigação da origem física via surgimento de gás CNM nas linhas de visada; sensibilidade a turbulência e CRIR (p. 2–3).
- Aplicação à nuvem Eos (Burkhart et al. 2025) combinando HI 21 cm do GALFA-HI (Peek et al. 2018), colunas totais pela emissão de poeira do Planck (Planck Collaboration 2014) e restrições de FUV sobre a fotodissociação (p. 3).
- Organização: Seção 2 (simulações e cálculo das taxas), 3 (prescrição de lei de potência quebrada e origem física da transição), 4 (validação e comparação com modelos anteriores), 5 (aplicação a Eos), 6 (implicações, limitações e conclusões) (p. 3–4).

### Seção 2.1 — Simulações RAMSES (p. 4–5; Tabela 1, p. 5)
- Simulações magneto-hidrodinâmicas (MHD) tridimensionais com o código RAMSES (Teyssier 2002; Fromang et al. 2006) (p. 4).
- Turbulência forçada numa caixa periódica de lado Lbox = 200 pc, grade cartesiana uniforme (p. 4).
- Suíte de radiação (fiducial): 512³ células, resolução espacial de 0,39 pc (p. 4).
- Simulações que variam turbulência e CRIR: 256³ e 128³ células, respectivamente (p. 4; Tabela 1).
- Estudo de convergência com 128³, 256³ e 512³ no Apêndice B (p. 4).
- Iluminação externa por todos os lados, campo FUV isotrópico baseado no campo interestelar padrão de Mathis et al. (1983); G0 = 1 corresponde ao campo de Mathis adotado (p. 4).
- Quatro intensidades: G0 = 0,2, 0,4, 1,0 e 3,2 (p. 4).
- Física incluída: aquecimento fotoelétrico e por raios cósmicos; resfriamento radiativo (emissão Lyman-α, linhas de estrutura fina de [C II] e [O I]); rede química fora do equilíbrio de H2, hidrogênio ionizado, elétrons e PAHs (hidrocarbonetos aromáticos policíclicos); H2 se forma em grãos e é fotodissociado nas bandas de Lyman–Werner; atenuação do FUV por absorção da poeira e autoblindagem do H2 (p. 4).
- Resultado: meio neutro multifásico, com gás atômico quente a cerca de 10⁴ K, gás atômico frio e gás molecular em regiões densas e blindadas (p. 4).
- Suítes de parâmetros com G0 = 1 fixo: forçamento turbulento F′ = F/F0 = 0,3, 1 e 3, com F0 = 10⁴ kpc Myr⁻²; ionização por raios cósmicos ζ′ = ζ/ζ0 = 0,1, 1, 10 e 100, com ζ0 = 2 × 10⁻¹⁶ s⁻¹ (p. 4).
- Instantâneos analisados depois que a estrutura multifásica se estabelece estatisticamente; CNM definido como gás com T < 300 K; linhas de visada pelos três eixos cartesianos (p. 4).
- Tabela 1 (p. 5): caixa L = 200 pc nas três suítes; resolução 512³ (radiação), 256³ (turbulência), 128³ (CRIR); densidade média n̄H = 1,5 cm⁻³; metalicidade Z = 1 Z☉; campo magnético Bx = 3,8 µG; G0 (unidades de Mathis) = 0,2, 0,4, 1,0, 3,2 (radiação), 1,0 (as outras); F (kpc Myr⁻²) = 10⁴ (radiação), 3 × 10³, 10⁴, 3 × 10⁴ (turbulência), 10⁴ (CRIR); ζ/ζ☉ = 1, 1, e 0,1, 1, 10, 100 (CRIR); ζ☉ = 2 × 10⁻¹⁶ s⁻¹.

### Seção 2.2 — Taxas efetivas de formação e destruição (p. 4–5)
- Taxa volumétrica de formação jF = R n n(H), com R o coeficiente de formação em grãos, n a densidade total de hidrogênio e n(H) a densidade de hidrogênio atômico; estruturas densas de CNM podem dominar a formação total mesmo ocupando fração modesta do volume ou da coluna (Jura 1974; Bialy & Sternberg 2016); estimativas por densidade média ou equilíbrio podem não recuperar a química fora do equilíbrio (Glover & Jappsen 2007; Glover & Mac Low 2007) (p. 4).
- Equação 1: ⟨Rn⟩eff = ∫(Rn) n(H) ds / ∫ n(H) ds, s ao longo da linha de visada (p. 4).
- Equação 2: R(T) = 3 × 10⁻¹⁷ [(T/100 K)^1/2] / [1 + (T/464 K)^3/2] cm³ s⁻¹ (Le Bourlot et al. 2012; Valdivia et al. 2016) (p. 5).
- Equação 3: Σ̇F = m̄ ⟨Rn⟩eff N(H), com N(H) a coluna de hidrogênio atômico e m̄ = 2mH × 1,4 = 4,6 × 10⁻²⁴ g (massa por molécula de H2 incluindo o hélio para abundância cósmica) (p. 5).
- Procedimento: colunas N21 e ⟨Rn⟩eff para cada linha de visada nos três eixos; bins de 0,1 dex em log N21; para bins com mais de 50 linhas de visada, o valor característico é a moda da distribuição de log⟨Rn⟩eff; o desvio padrão dá o espalhamento (p. 5).
- Destruição (Equação 4): Σ̇D^obs = [4π pdiss m̄ / (1 − pdiss)] Itot [τtot / (1 − e^−τtot)] = 0,30 I5 [N21 / (1 − e^(−1,9 N21))] M☉ pc⁻² Myr⁻¹; Itot é a intensidade total de fótons somada sobre todas as linhas de emissão FUV do H2 (fótons cm⁻² s⁻¹ sr⁻¹); τtot = σN é a profundidade óptica da poeira na banda de Lyman–Werner; I5 ≡ Itot / (10⁵ fótons cm⁻² s⁻¹ sr⁻¹); σ = 1,9 × 10⁻²¹ cm² (Sternberg et al. 2014); prescrição de Bialy et al. (2025) adotada sem modificação (p. 5). O valor numérico de pdiss não é dado neste artigo.

### Seção 3.1 — Fórmula fechada para Σ̇F–N (p. 5–7; Figura 2, p. 6)
- N21 ≡ N / 10²¹ cm⁻² (p. 5).
- O coeficiente efetivo segue dois ramos separados por transição abrupta em Ntrans; o meio termicamente instável (UNM) conecta WNM e CNM sem exigir componente separado (p. 6).
- Equação 5: ⟨Rn⟩eff = (1 − w) kWNM N21^αWNM + w kCNM N21^αCNM, com kWNM = 7,9 × 10⁻¹⁸ s⁻¹ e kCNM = 3,2 × 10⁻¹⁶ s⁻¹ (p. 6).
- Equação 6: w(N21) = ½ [1 + tanh((log10 N21 − log10 N21,trans)/δ)]; w → 0 em colunas baixas (ramo WNM), w → 1 em colunas altas (ramo CNM), w = ½ em NH = Ntrans; δ = 0,05 para incorporar a transição abrupta do UNM (p. 6).
- Como a inclinação de melhor ajuste é α = 1 nos dois regimes, a forma mais simples (Equação 7) é por partes: ⟨Rn⟩eff = kWNM N21 para N21 < N21,trans e kCNM N21 para N21 ≥ N21,trans (p. 6).
- A normalização maior do ramo de alta coluna reflete a contribuição crescente do gás denso e frio (p. 6). (Aritmética da redação: kCNM/kWNM ≈ 40.)
- Bialy et al. (2025): lei de potência única com k0 = 2,0 × 10⁻¹⁶ s⁻¹ e α = 1,3, "rough agreement" com o ramo CNM deste trabalho (p. 6).
- Equação 8: Σ̇F = m̄ N(H) × (kWNM N21^α ou kCNM N21^α) (p. 6).
- A coluna de transição é o parâmetro principal da dependência ambiental; parametrizações mais flexíveis no Apêndice A (p. 7).
- Interpretação da escala quase linear: em gás predominantemente atômico, jF ∝ nH²; o coeficiente efetivo, ponderado pela densidade atômica, depende da densidade média ponderada pela massa; para comprimentos de caminho aproximadamente uniformes isso produz relação linear com a coluna; consistente com Bellomi et al. (2020): a coluna atômica se acumula em estruturas grandes de WNM e CNM, enquanto a formação de H2 se concentra em estruturas menores e mais densas de CNM (p. 7).
- Valores de transição na Figura 2 (p. 6): log N21,tr = −1,35 ± 0,15 (G0 = 0,2), −0,79 ± 0,05 (G0 = 0,4), −0,39 ± 0,03 (G0 = 1), 0,00 ± 0,03 (G0 = 3,2). (Conversão da redação: cerca de 4,5 × 10¹⁹, 1,6 × 10²⁰, 4,1 × 10²⁰ e 1,0 × 10²¹ cm⁻².)

### Seção 3.2.1 — Transição WNM–CNM (p. 7; Figura 3, p. 8)
- Em colunas baixas, linhas de visada dominadas por WNM; em colunas altas, cruzam cada vez mais estruturas de CNM; mesmo pequena contribuição de CNM denso aumenta muito o coeficiente efetivo (p. 7).
- Figura 3: fração de massa em CNM e fração molecular crescem com N21; fração de linhas de visada sem CNM (fCNM = 0): 7% (G0 = 0,2), 17% (0,4), 37% (1), 75% (3,2) (p. 8).
- A transição não é fronteira nítida entre gás quente e frio, nem as transições CNM e molecular são idênticas; descreve mudança estatística da contribuição do gás frio (p. 7).

### Seção 3.2.2 — Coluna de transição contra G0 (p. 7–8; Figura 4, p. 9)
- Probabilidade P(fCNM > 0) de uma linha de visada conter CNM, em função da coluna; para cada simulação, a coluna em que a probabilidade chega a 0,5; esses valores ficam perto dos Ntrans ajustados (p. 7).
- Ntrans marca aproximadamente a escala em que a linha de visada tem probabilidade igual de conter ou não CNM (p. 7).
- Equação 9 (ajuste ponderado): Ntrans = (3,73 ± 0,30) × 10²⁰ G0^(0,89 ± 0,09) cm⁻² (p. 7).
- Campos mais fortes deslocam a transição para colunas maiores; escala quase linear indica que a radiação é o principal parâmetro ambiental (p. 7–8).
- Figura 5 (p. 10): com G0 maior, frações de massa e de volume do CNM caem e a densidade característica do CNM sobe; é preciso coluna maior para ter a mesma probabilidade de cruzar CNM (p. 8). Leitura visual da Figura 5: mediana de fM,CNM ≈ 0,6 (G0 = 0,2), ≈ 0,47 (0,4), ≈ 0,21 (1), ≈ 0 (3,2); densidade mediana do CNM ≈ 8 cm⁻³ (0,2) até ≈ 50 cm⁻³ (3,2); comprimento característico de ≈ 3 pc a ≈ 1,7 pc; linha de limite de resolução em 0,39 pc/pixel (valores aproximados lidos no gráfico).
- Interpretação ligada ao equilíbrio térmico e à instabilidade térmica do ISM neutro; consistente com Bellomi et al. (2020); Ntrans deve ser visto principalmente como traçador da mudança de estrutura de fases WNM-CNM, "rather than as a universal shielding threshold for H2" (p. 8).

### Seção 3.3 — Dependências secundárias (p. 8–9; Figura 6, p. 11)
- Turbulência: F = 3 × 10³, 10⁴ e 3 × 10⁴ kpc Myr⁻²; raios cósmicos: ζ/ζ☉ = 0,1, 1, 10 e 100 (o texto escreve "s⁻¹" após a razão), faixa que "far exceeds the expected variation in the Milky Way CRIR"; G0 = 1 fixo (p. 8).
- Equação 10: Ntrans ∝ (F′)^−0,09 e Ntrans ∝ (ζ′)^0,09 (p. 9). Figura 6 informa as incertezas: F^(−0,09 ± 0,11), (ζ/ζ☉)^(0,09 ± 0,03), G0^(0,89 ± 0,09) (p. 11).
- A dependência fraca na turbulência é consistente com Bellomi et al. (2020); a radiação continua sendo a dependência dominante (p. 9).
- Para aplicações observacionais, restringir o campo de radiação local é particularmente importante (p. 9).

### Seção 4 — Validação (p. 9–12; Figuras 7 e 8; Tabela 2, p. 11)
- 4.1: o modelo reproduz a distribuição espacial ampla da formação (regiões de alta coluna e regiões de WNM), mas o mapa da razão inferido/verdadeiro revela discrepâncias locais, sobretudo perto da transição WNM–CNM; linhas de visada com colunas semelhantes podem ter estruturas de densidade e temperatura diferentes (p. 9–10).
- 4.2 (Tabela 2, p. 11) — taxa integrada verdadeira e do modelo (projeções x, y, z), diferença percentual e média:
  - G0 = 0,2: verdadeira 0,69; modelo (0,71, 0,73, 0,68); Δ (2, 5, 2)%; média 3%.
  - G0 = 0,4: 0,84; (0,73, 0,91, 0,74); (14, 8, 12)%; 11%.
  - G0 = 1,0: 1,09; (0,98, 1,01, 0,91); (10, 7, 16)%; 11%.
  - G0 = 3,2: 0,92; (0,69, 0,72, 0,57); (25, 22, 38)%; 28%.
  - A tabela não informa a unidade de ṀF.
- Texto (p. 10): 2–5% para G0 = 0,2; 8–14% para 0,4; 7–16% para 1; em G0 = 3,2 o modelo subestima em 22–38%; recupera o orçamento integrado "to within 40% across the full suite"; em G0 alto o erro poderia cair com uma leve dependência kCNM ∝ G0^(0,12 ± 0,05) (Apêndice A, Figura 11).
- Fontes de erro: dificuldade de restringir Ntrans quando uma fase é rara (G0 extremos); contribuição do UNM, não tratada explicitamente pelos dois ramos; efeito da geometria de projeção (p. 10–11).
- 4.3 (Figura 8, p. 13; texto p. 11–12): viés logarítmico b e fração f2 de linhas de visada dentro de fator 2:
  - Este trabalho: b = +0,05, −0,02, −0,03, −0,20 e f2 = 0,74, 0,69, 0,65, 0,71 (G0 = 0,2, 0,4, 1,0, 3,2).
  - Bialy et al. (2025): b = −0,20, −0,14, +0,16, +0,84 e f2 = 0,60, 0,52, 0,46, 0,21; a maior discrepância no campo mais forte, onde a prescrição de campo fixo superestima muito a formação.
  - Nenhuma das prescrições recupera toda variação local, pois a coluna total não especifica de modo único a estrutura multifásica (p. 12).

### Seção 5 — Nuvem Eos (p. 12–17; Figuras 9 e 10)
- Eos (Burkhart et al. 2025; Karoly et al. 2025; Saxena et al. 2025): nuvem molecular próxima, predominantemente escura em CO, a cerca de 94–130 pc do Sol, na borda da Bolha Local (p. 12).
- Identificada pela emissão fluorescente de H2 no FUV, espacialmente extensa, que traça gás molecular em grande parte invisível aos levantamentos de CO (p. 12).
- Reconstruções 3D de poeira mostram uma única nuvem nessas linhas de visada; no céu: l ≈ 25°–45°, b ≈ 40°–63°; raio de volume equivalente de 25,5 pc (Burkhart et al. 2025) (p. 12).
- Massa total ~5,5 × 10³ M☉, dos quais 3,4 × 10³ M☉ de H2 (Burkhart et al. 2025); emissão de CO em alta latitude traça só ~20–40 M☉ de gás molecular brilhante em CO, quase tudo no pequeno núcleo MBM 40; a vasta maioria do material molecular é escura em CO (p. 13).
- Proximidade, baixa densidade média e isolamento na linha de visada tornam Eos útil para estudar o processamento de gás molecular no ISM difuso (p. 13).
- Objetivo: mapas de formação e destruição e sua importância relativa; verificar se MBM 40 está mais perto do equilíbrio formação–destruição (p. 13).
- Quatro conjuntos de dados: fluorescência FUV do H2 (FIMS/SPEAR), coluna atômica (GALFA-HI), coluna total pela poeira (Planck) e campo de radiação local (LightCube); conversões de coluna seguem Burkhart et al. (2025) (p. 13).
- 5.1.1 FIMS/SPEAR (p. 13–14): Far-ultraviolet IMaging Spectrograph, também chamado SPEAR, espectrógrafo FUV de dois canais a bordo do satélite coreano STSAT-1 (Edelstein et al. 2006); faixas de 900–1150 Å e 1350–1740 Å; resolução espectral λ/Δλ ~ 550; resolução de imagem instrumental ~5–10′; mapas de céu inteiro públicos de Jo et al. (2017a), com intensidade fluorescente detectada Idet e contínuo IFUV; HEALPix Nside = 64 (pixels de ~55′); suavização adaptativa para relação sinal-ruído de pelo menos 15 por bin espectral; a resolução efetiva varia no céu.
- FIMS/SPEAR registra só uma fração η da fluorescência total: Itot = Idet/η, com η = (8,96 ± 2,11) × 10⁻² para Eos (Burkhart et al. 2025); fronteira de Eos: contorno Idet/IFUV = 10% (p. 14).
- Raios de suavização em direção a Eos: ~6° a 9°, mediana 7°; na distância da nuvem, ~10–15 pc (p. 14).
- 5.1.2 GALFA-HI DR2 (Peek et al. 2018): mapa corrigido de radiação espúria, integrado em −90 < vLSR < +90 km s⁻¹, resolução de 4′ (p. 14).
- Planck 545 GHz: poeira opticamente fina a temperatura única Td = 10 K, opacidade κ545 = 4,73 cm² g⁻¹, razão gás/poeira 100, massa 1,4 mp por núcleo de hidrogênio; resolução ~4,83′ (p. 14).
- NH (total) define a coluna normalizada e a transição entre os regimes; NHI entra no prefator da taxa; a fração molecular não é desprezível nas regiões mais densas de Eos (p. 14).
- 5.1.3 LightCube (Bish et al. 2026): reconstrução 3D do campo de radiação entre 912 e 2000 Å numa grade de 1 pc, em unidades do campo de Draine; conversão para unidades de Mathis por G0^Draine × (1,69/1,14); média sobre voxels entre 94 e 136 pc dentro da fronteira de Eos, ponderada pela densidade 3D de poeira de Edenhofer et al. (2024): ⟨G0⟩ = 0,69 (p. 14–15).
- Sem incertezas por voxel; desvio padrão da distribuição ponderada ~0,09; faixa dos percentis 16–84: G0 = 0,61–0,77; variação entre médias por linha de visada ~±0,05 (p. 15).
- Para ⟨G0⟩ = 0,69: Ntrans = 3,728 × 10²⁰ G0^0,887 ≈ 2,7 × 10²⁰ cm⁻² (p. 15).
- 5.1.4 Construção dos mapas (p. 15): GALFA-HI (4′) levado à resolução do Planck (4,83′) por convolução gaussiana de FWHM 2,71′; formação calculada na resolução nativa (prescrição não linear na coluna total) e só depois suavizada; para comparar com a destruição, kernel gaussiano com FWHM = 2rp (rp é o raio de suavização do pixel p do FIMS/SPEAR), truncado em 3σ; destruição calculada com a coluna total suavizada e a fluorescência observada; sem esse casamento, a formação manteria estrutura fina não resolvida na fluorescência, inflando artificialmente a razão formação/destruição.
- 5.2 Resultados (p. 16):
  - O mapa do Planck destaca estruturas densas, em especial MBM 40; o GALFA-HI traça o componente atômico mais extenso; formação aumentada onde a coluna cruza a transição e entra no regime CNM.
  - Fronteira de Eos: 231 pixels do FIMS; área projetada ~522 pc² a 94 pc; G0 = 0,69 (percentis 16–84: 0,61–0,77); η = 0,0896.
  - Na resolução casada, as taxas variam suavemente; "destruction consistently exceeds formation throughout the Eos boundary".
  - ⟨Σ̇F⟩ = 0,0153 M☉ pc⁻² Myr⁻¹; ⟨Σ̇D⟩ = 0,304 M☉ pc⁻² Myr⁻¹.
  - Média das razões pixel a pixel ⟨Σ̇F/Σ̇D⟩ = 0,0488; mediana 0,0465; desvio padrão 0,014; percentis 16–84: 0,0353–0,0633; razão das médias ⟨Σ̇F⟩/⟨Σ̇D⟩ = 0,0502.
  - Com a área projetada correspondente ao raio de volume equivalente de 25 pc: ṀF = 30 M☉ Myr⁻¹ e ṀD = 598 M☉ Myr⁻¹.
  - Escala de destruição líquida: tdest = MH2 / (ṀD − ṀF), com MH2 = 3,4 × 10³ M☉: tdest = 5,99 Myr; "Eos is undergoing net molecular destruction on a timescale of approximately 6 Myr".
  - Junto com a natureza "quasi-Jeans-supported" da nuvem, os resultados sustentam Eos como estrutura molecular em dispersão, fora de equilíbrio químico.
  - Como a maioria das linhas de visada de Eos está no ramo CNM, a taxa do modelo novo é parecida com a calibração de ambiente único usada por Burkhart et al. (2025) (campo fraco: normalizações e inclinações comparáveis); a formação fica uma ordem de grandeza abaixo da destruição para qualquer dessas escolhas.
- 5.3 MBM 40 (p. 16):
  - Única estrutura proeminente brilhante em CO dentro da fronteira de Eos; reservatório mais concentrado de gás molecular.
  - Dentro do contorno de CO: coluna GALFA-HI ~5 × 10²⁰ cm⁻²; coluna do Planck ~8 × 10²⁰ cm⁻²; fração substancial do gás do núcleo é molecular.
  - Taxas calculadas só com a coluna atômica subestimam a formação em MBM 40; com a coluna total, o núcleo vira estrutura proeminente de formação na resolução nativa.
  - O mapa de destruição não resolve o núcleo: raio de suavização ~8°, contra ~0,5 grau² da região brilhante em CO, ~0,3% da área efetiva da abertura; a razão formação/destruição na resolução casada não determina o equilíbrio local do núcleo.
  - "MBM 40 has enhanced formation activity relative to the more diffuse cloud", mas os dados de fluorescência não dizem se o núcleo está mais perto do equilíbrio químico; resolver isso exige fluorescência de maior resolução.
- 5.4 Limitações e perspectivas (p. 16–17): resolução do mapa de destruição (6°–9°, 10–15 pc); GALFA-HI não traça H2 (subestima a coluna nas regiões densas); conversão do Planck com temperatura única não é estimador absoluto confiável no ISM difuso; futuras missões como o conceito de missão Eos (Hamden et al. 2022) devem obter espectroscopia FUV espacialmente resolvida do H2 fluorescente; aplicar o arcabouço a outras nuvens próximas.

### Seção 6 — Conclusões (p. 17–18)
- Modelo de um parâmetro: lei de potência quebrada na coluna total; Ntrans captura a variação ambiental dominante; simples de calcular a partir de mapas de coluna.
- Ntrans traça o surgimento do gás neutro frio; coincide aproximadamente com a coluna de 50% de probabilidade de CNM; Ntrans ∝ G0^0,89; dependências mais fracas: Ntrans ∝ F^−0,09 e ∝ ζ^0,09.
- O modelo calibrado pela radiação reduz vieses sistemáticos da calibração anterior; recupera taxas integradas dentro de 40%, com diferenças de no máximo 16% nas três projeções para G0 = 0,2, 0,4 e 1; maiores discrepâncias na transição WNM–CNM; reduz a superestimativa sistemática em colunas baixas da calibração de campo único de Bialy et al. (2025).
- O arcabouço permite estimativas resolvidas de formação e destruição a partir de mapas observacionais.
- Em Eos, destruição supera formação em toda a nuvem, razão média ~0,05; MBM 40 com formação aumentada; resolução da fluorescência impede determinar seu equilíbrio local.
- Próximos passos: aplicar a nuvens com faixa maior de metalicidades, campos de radiação e condições dinâmicas, e a outras galáxias; trabalho futuro usará STARFORGE para investigar mecanismos de feedback e condições iniciais (p. 18).

### Agradecimentos (p. 18)
- B.B.: NSF AST-2009679; NASA 80NSSC20K0500; Fundação David e Lucile Packard; Fundação Alfred P. Sloan; Centro de Astrofísica Computacional (CCA) do Instituto Flatiron e divisão MPS da Fundação Simons. O Instituto Flatiron é mantido pela Fundação Simons.
- T.E.D.: NASA Hubble Fellowship Program, bolsa HST-HF2-51529, concedida pelo Space Telescope Science Institute (operado pela AURA para a NASA, contrato NAS 5-26555).
- S.B.: ISF 2071540; GIF I-1568-303.7/2024; NSF-BSF 2023761; prêmio Alon Fellowship para docentes juniores.

### Apêndice A — Ajuste e formas alternativas (p. 18–20; Figuras 11 e 12)
- Modelo de 5 parâmetros (tudo livre por campo): αWNM = 1,50, 1,28, 0,77, 1,11; log kWNM = −16,28, −16,69, −17,26, −17,10; αCNM = 1,11, 0,97, 0,88, 1,22; log kCNM = −15,60, −15,50, −15,45, −15,45; log N21,trans = −1,35, −0,78, −0,39, 0,00 (G0 = 0,2, 0,4, 1, 3,2) (Figura 11, p. 19).
- Modelo de 3 parâmetros (WNM fixo em α = 1,00, log k = −17,10): αCNM = 1,11, 0,98, 0,88, 1,22; log kCNM = −15,60, −15,50, −15,45, −15,45; log N21,trans = −1,36, −0,79, −0,39, 0,00 (p. 19).
- Modelo de 1 parâmetro: αWNM = αCNM = 1,00, log kWNM = −17,10, log kCNM = −15,50 fixos; log N21,trans = −1,35, −0,79, −0,39, 0,00 (p. 19). (Conferência da redação: 10^−17,10 ≈ 7,9 × 10⁻¹⁸ e 10^−15,50 ≈ 3,2 × 10⁻¹⁶, coerentes com o resumo.)
- Inclinações e normalizações quase constantes; só Ntrans varia sistematicamente com G0 (p. 18).
- A.2 (Figura 12, p. 20): comparação por χ² reduzido, BIC e RMS; o modelo de um parâmetro oferece bom equilíbrio entre ajuste e simplicidade. Leitura visual da Figura 12: BIC do modelo de 1 parâmetro ≈ 8,6, 4, 6, 11,8 (o menor em todos os G0); RMS do modelo de 1 parâmetro ≈ 0,22 dex em G0 = 0,2 e ≈ 0,13 dex em 3,2, contra ≈ 0,07 dex em 0,4 e 1 (valores aproximados).
- Fixar parâmetros que ficam constantes torna o modelo aplicável quando a estrutura de fases não é resolvida (p. 20).

### Apêndice B — Resolução numérica (p. 20–22; Figuras 13, 14, 15)
- Comparação 128³, 256³, 512³: distribuições parecidas; diferenças nas caudas e cortes (p. 20).
- Equações B1–B3 (p. 20): Ntrans ∝ G0^(0,89 ± 0,06) (128³); ∝ G0^(0,82 ± 0,06) (256³); ∝ G0^(0,89 ± 0,09) (512³). Legenda da Figura 15 (p. 22): a = 1,08 ± 0,06 (128³), 0,83 ± 0,06 (256³), 0,89 ± 0,09 (512³) — ver inconsistências.
- Normalizações semelhantes; todas as resoluções mostram Ntrans crescente com G0; expoente com alguma sensibilidade numérica; maiores diferenças no extremo de G0 baixo; diferenças não monotônicas com a resolução (p. 21).
- Conclusão do apêndice: o resultado principal é robusto, mas as diferenças "motivate caution when interpreting the precise scaling or the detailed structure of the lowest-column-density gas" (p. 21).

### Apêndice C — Turbulência e raios cósmicos (p. 22–25; Figuras 16, 17; Tabela 3)
- Tabela 3 (p. 23): F = 3 × 10³ → Ntrans = 4,13 × 10²⁰ cm⁻², Ms = 1,03, MA = 0,71, Ms,CNM = 5,47, Ms,WNM = 0,761; F = 1 × 10⁴ → 4,08 × 10²⁰, 1,97, 1,01, 12,2, 1,33; F = 3 × 10⁴ → 2,68 × 10²⁰, 4,34, 1,42, 20,8, 3,51.
- Ms global de 1,03 a 4,34 (de transônico a fortemente supersônico); WNM de 0,761 a 3,51; CNM altamente supersônico (5,47–20,8); MA cresce (de sub- a super-Alfvénico) (p. 23).
- Figura 16 (p. 23): log N21,tr = −0,38 ± 0,03 (F = 3000), −0,39 ± 0,03 (10⁴), −0,57 ± 0,08 (30000); −0,57 ± 0,04 (ζ/ζ☉ = 0,1), −0,37 ± 0,04 (1), −0,38 ± 0,03 (10), −0,28 ± 0,04 (100).
- Equação C4: Ntrans ∝ F^−0,09; "slight decreases in Ntrans by a factor of approximately 1.54" ao longo da década de F (p. 24).
- Equação C5: Ntrans ∝ (ζ/ζ☉)^0,09; Equação C6 resume as três escalas (p. 25).
- C.3 (Figura 17, p. 24): leitura visual: com ζ′ = 10 e 100, mediana da fração de massa de CNM ≈ 0; densidade do CNM sobe para ≈ 3 × 10¹ cm⁻³ em ζ′ = 100; com F′ maior, densidade aproximadamente estável (≈ 2 × 10¹ cm⁻³) (valores aproximados).
- A coluna de transição resume como mudanças físicas deslocam a relação; ambientes muito diferentes podem exigir calibração adicional (p. 25).

### Referências citadas (p. 25–27) — ver item 5.

---

## 3. Citações possíveis (original em inglês, com página)

Todas são frases do texto do artigo (não há entrevistas nem comunicado). Atribuir como "escrevem os autores no artigo".

1. "Molecular hydrogen (H2) is the most abundant molecule in the universe and the primary constituent of molecular clouds (MCs), the sites of star formation in galaxies" (p. 1).
2. "Although neither rate is measured directly, the two processes can be constrained through different observational diagnostics." (p. 2)
3. "The formation rate, in contrast, cannot be inferred from an analogous emission diagnostic." (p. 2)
4. "We find that a single power law does not adequately describe the full column-density range." (p. 3)
5. "Ntrans approximately marks the column-density scale at which a sightline has an equal probability of containing or not containing CNM." (p. 7)
6. "stronger radiation fields reduce the overall contribution of cold gas, while the CNM that remains is increasingly concentrated in denser structures." (p. 8)
7. "the incident radiation field remains the dominant dependence in the simulation suites considered here." (p. 9)
8. "the model recovers the integrated formation budget to within 40% across the full suite." (p. 10)
9. "Eos is a nearby, predominantly CO-dark molecular cloud located approximately 94–130 pc from the Sun, along the boundary of the Local Bubble." (p. 12)
10. "Thus, the vast majority of the molecular material is CO-dark." (p. 13)
11. "Nevertheless, destruction consistently exceeds formation throughout the Eos boundary." (p. 16)
12. "This timescale indicates that Eos is undergoing net molecular destruction on a timescale of approximately 6 Myr." (p. 16)
13. "ongoing molecular formation is insufficient to replenish the gas being dissociated." (p. 16)
14. "these results support the interpretation of Eos as a dispersing molecular structure rather than one in chemical equilibrium." (p. 16)
15. "Formation remains an order of magnitude below destruction for any of these choices, so the conclusion that Eos is far from balance does not depend on the formation calibration." (p. 16)
16. "the available fluorescent emission data cannot determine whether its molecular core is closer to chemical equilibrium than the surrounding CO-dark gas." (p. 16)
17. "The primary observational limitation of this analysis is the spatial resolution of the FIMS/SPEAR destruction map." (p. 16)
18. "the differences in the fitted exponents and in the tails of the gas distributions motivate caution when interpreting the precise scaling" (p. 21)
19. "This framework provides a means of mapping molecular hydrogen cycling in nearby clouds" (p. 1, resumo)
20. "rather than as a universal shielding threshold for H2" (p. 8, sobre como interpretar Ntrans)

---

## 4. Ressalvas e limitações declaradas pela fonte

- Preprint submetido ao ApJ, sem revisão por pares (registro do arXiv).
- O modelo é calibrado em simulações de uma caixa de 200 pc com metalicidade solar, densidade média 1,5 cm⁻³ e campo magnético de 3,8 µG; aplicações a metalicidades, campos de radiação e condições dinâmicas diferentes exigem testes (p. 5, 18).
- A coluna total não determina de modo único a estrutura de densidade e temperatura de uma linha de visada; o modelo capta a dependência dominante mas não toda a variação de uma linha de visada para outra (p. 9–10, 12).
- As maiores discrepâncias locais ficam na transição WNM–CNM (p. 10, 17).
- O modelo subestima a taxa integrada em 22–38% no campo mais forte (G0 = 3,2); poderia melhorar com kCNM ∝ G0^(0,12 ± 0,05) (p. 10).
- Nos campos extremos, a raridade de uma das fases enfraquece a calibração de Ntrans (p. 10).
- O UNM (meio termicamente instável) não é tratado explicitamente pelos dois ramos (p. 10).
- A geometria de projeção altera as estimativas integradas; em observações a estrutura 3D não é acessível (p. 10–11).
- O expoente de Ntrans com G0 tem alguma sensibilidade à resolução numérica (0,82–0,89 nas equações; 1,08 na legenda da Figura 15 para 128³); cautela com a escala exata e com o gás de coluna mais baixa (p. 20–21).
- Ntrans não é um limiar universal de blindagem do H2, e sim traçador estatístico da estrutura de fases (p. 8).
- A faixa de raios cósmicos explorada excede muito a variação esperada na Via Láctea (p. 8).
- Calibração adicional pode ser necessária em ambientes com condições físicas substancialmente diferentes (p. 25).
- Em Eos: resolução do mapa de destruição (suavização de 6°–9°, 10–15 pc) só permite interpretar a razão formação/destruição na escala grosseira; não resolve MBM 40 (raio ~8° contra ~0,5 grau², ~0,3% da área) (p. 16–17).
- GALFA-HI não traça o H2, subestimando a coluna total nas regiões densas; a conversão do Planck com temperatura única não é estimador absoluto confiável no ISM difuso (p. 17).
- LightCube não fornece incertezas por voxel; a variação foi caracterizada pela distribuição ponderada (desvio ~0,09) (p. 15).
- A eficiência de detecção do FIMS/SPEAR para Eos tem incerteza grande: η = (8,96 ± 2,11) × 10⁻² (p. 14).

### Inconsistências internas e pontos de atenção (registrados, não resolvidos)
- Resumo do PDF: "the CO bright MBM 40 region"; resumo do arXiv e do Astrobiology.com: "the dense MBM 40 region" (p. 1 e registro do arXiv).
- Cabeçalho do PDF diz "Draft version December 15, 2026", data posterior ao envio ao arXiv (11 de dezembro) e à submissão ao ApJ (9 de dezembro) (p. 1).
- Seção 3.3 escreve "ζ/ζ☉ = 0.1, 1, 10, and 100 s⁻¹", com unidade numa razão adimensional (p. 8).
- Resolução da suíte de turbulência: Tabela 1, Seção 2.1 e legendas das Figuras 6 e 17 dizem 256³; a introdução do Apêndice C diz "These simulations use 128³ grids" para as duas suítes (p. 23).
- Expoentes do estudo de resolução: Equação B1 dá 0,89 ± 0,06 para 128³, mas a legenda da Figura 15 dá a = 1,08 ± 0,06; Equação B2 dá 0,82 ± 0,06 para 256³ e a legenda dá 0,83 ± 0,06 (p. 20 e 22).
- Turbulência: o texto diz que a relação ajustada corresponde a queda de Ntrans por fator ~1,54 ao longo da década de F (p. 24); esse fator bate com os extremos da Tabela 3 (4,13 / 2,68 ≈ 1,54), mas a lei F^−0,09 implicaria fator ~1,23 numa década (aritmética da redação). Além disso, o expoente −0,09 ± 0,11 (Figura 6) é compatível com zero.
- Figura 2: a legenda fala em linhas tracejadas verdes e amarelas para os ramos e linhas verticais tracejadas vermelhas para Ntrans; na imagem os ramos são pontilhados e as linhas de Ntrans são pretas (na Figura 11, elas são vermelhas). Figura 6: a legenda fala em "Solid curves", mas as retas são tracejadas.
- Figuras 5 e 17: as legendas dizem "From left to right" para os painéis, que estão empilhados verticalmente; na Figura 17 a legenda diz F na "top row" e ζ na "bottom row", mas F′ ocupa a coluna da esquerda e ζ′ a da direita.
- Figura 6, painel da direita (leitura visual, incerta): os pontos parecem coincidir com os valores de 128³ da Figura 15 (log N21,trans ≈ −1,25, −0,97, −0,46, 0,00) e não com os de 512³ das Figuras 2 e 4 (−1,35, −0,79, −0,39, 0,00), embora a legenda diga "512³ suite".
- Figura 4: a legenda do painel direito chama os círculos pretos de "Ntrans (observational fit)", enquanto o texto os descreve como as colunas obtidas pelo ajuste da relação de formação nas simulações (p. 7, 9).
- Distância de Eos: "approximately 94–130 pc" (p. 12), mas a média do LightCube usa voxels "between 94 and 136 pc" (p. 14).
- Raio de volume equivalente: 25,5 pc (p. 12) e "25 pc" no cálculo de ṀF e ṀD (p. 16).
- Área: a fronteira de Eos tem ~522 pc² projetados a 94 pc (231 pixels), mas ṀF = 30 e ṀD = 598 M☉ Myr⁻¹ só fecham com a área de um disco de 25 pc de raio (π × 25² ≈ 1.963 pc²; aritmética da redação). Como tdest = MH2/(ṀD − ṀF), o valor de ~6 Myr depende dessa escolha de área: com 522 pc² daria ~23 Myr (aritmética da redação, não está na fonte; não é resultado do artigo, apenas indica que a precisão do número depende da área adotada). A razão formação/destruição (~0,05) não depende da área.
- m̄ = 2mH × 1,4 = 4,6 × 10⁻²⁴ g (p. 5); a multiplicação dá ~4,7 × 10⁻²⁴ g (aritmética da redação; diferença pequena).
- Tabela 2 não informa a unidade de ṀF (p. 11).
- "The cloud-averaged formation and destruction rates are ⟨Σ̇F⟩ = 0.0153 ... and ⟨Σ̇D⟩ = 0.304" (p. 16) e o resumo arredonda para 1,53 × 10⁻² e 0,30 (coerente).
- A página do arXiv diz que o DOI 10.48550/arXiv.2612.19255 está "pending registration" (o link doi.org pode não resolver de imediato).

---

## 5. Mapa de contexto

### Antecedentes citados pela fonte (autor e ano conforme a lista de referências)
- Formação de H2 em grãos: Hollenbach & Salpeter 1971 (ApJ 163, 155); Jura 1974 (ApJ 191, 375), que estimou R ≈ 3 × 10⁻¹⁷ cm³ s⁻¹; Wakelam et al. 2017 (Molecular Astrophysics 9, 1), revisão.
- Fotodissociação por Lyman–Werner: Stecher & Williams 1967 (ApJL 149, L29); Draine & Bertoldi 1996 (ApJ 468, 269).
- Regiões de fotodissociação: Tielens & Hollenbach 1985 (ApJ 291, 722); Hollenbach & Tielens 1999 (Reviews of Modern Physics 71, 173).
- Teorias da transição HI–H2: Krumholz, McKee & Tumlinson 2008 (ApJ 689, 865) e 2009 (ApJ 693, 216); McKee & Krumholz 2010 (ApJ 709, 308); Sternberg et al. 2014 (ApJ 790, 10); Bialy & Sternberg 2015 (MNRAS 450, 4424) e 2016 (ApJ 822, 83); Bialy, Burkhart & Sternberg 2017 (ApJ 843, 92); Bialy et al. 2017 (ApJ 835, 126); Sternberg, Gurman & Bialy 2021 (ApJ 920, 83).
- Aplicações observacionais: Schruba, Bialy & Sternberg 2018 (ApJ 862, 110); Ranjan et al. 2018 (A&A 618, A184); Syed et al. 2022 (A&A 657, A1); Park et al. 2023 (ApJ 955, 145); Imara & Burkhart 2016 (ApJ 829, 102); Johnson et al. 2025 (ApJ 992, 196).
- Diagnóstico por fluorescência e calibração anterior: Bialy et al. 2015 (ApJ 809, 122); Bialy et al. 2025 (ApJ 982, 24) — calibração com SILCC-Zoom (Walch et al. 2015, MNRAS 454, 238; Seifried et al. 2017, MNRAS 472, 4797), k0 = 2,0 × 10⁻¹⁶ s⁻¹ e α = 1,3; Burkhart et al. 2024 (arXiv:2402.01587), evolução temporal das taxas.
- Estrutura multifásica e química fora do equilíbrio: Bellomi et al. 2020 (A&A 643, A36); Glover & Jappsen 2007 (ApJ 666, 1); Glover & Mac Low 2007 (ApJS 169, 239); Le Bourlot et al. 2012 (A&A 541, A76); Valdivia et al. 2016 (SF2A-2016).
- Código e campo de radiação: Teyssier 2002 (A&A 385, 337), RAMSES; Fromang, Hennebelle & Teyssier 2006 (A&A 457, 371); Mathis, Mezger & Panagia 1983 (A&A 128, 212); Draine 2011 (livro Physics of the Interstellar and Intergalactic Medium, Princeton University Press).
- Panorama: McKee & Ostriker 2007 (ARA&A 45, 565); Kennicutt & Evans 2012 (ARA&A 50, 531); Tacconi, Genzel & Sternberg 2020 (ARA&A 58, 157); Chevance et al. 2023 (ASPC 534, 1).
- Eos: Burkhart et al. 2025 (Nature Astronomy 9, 1064, doi 10.1038/s41550-025-02541-7), descoberta; Karoly et al. 2025 (ApJ 992, 132); Saxena et al. 2025 (MNRAS 540, L109).
- Dados: Edelstein et al. 2006 (ApJL 644, L159), FIMS/SPEAR; Jo et al. 2017a (ApJS 231, 21), mapas de céu inteiro; Peek et al. 2018 (ApJS 234, 2), GALFA-HI DR2; Planck Collaboration 2014 (A&A 571, A11); Edenhofer et al. 2024 (A&A 685, A82), poeira 3D; Bish et al. 2026 (arXiv:2608.27389), LightCube; Dame & Thaddeus 2022 (ApJS 262, 5), CO.
- Futuro: Hamden et al. 2022 (JATIS 8, 044008), conceito de missão Eos.

### Série "The Molecular Cloud Lifecycle"
- O "III" indica uma série, mas a lista de referências do PDF não traz títulos, então a fonte NÃO identifica quais trabalhos são os artigos I e II. Candidatos óbvios pela autoria e pelo tema: Bialy et al. 2025 (ApJ 982, 24) e Burkhart et al. 2024 (arXiv:2402.01587). Não confirmado pela fonte: não citar como "artigo I" e "artigo II" na matéria; dizer apenas que o trabalho dá sequência a estudos anteriores do grupo, com os dados que o PDF traz (Bialy et al. 2025 calibrou a relação com uma simulação de ambiente único; Burkhart et al. 2024 estudou a evolução temporal das taxas).

### Estado da área (CONTEXTO, conhecimento consolidado)
- A linha de 21 cm do hidrogênio atômico foi prevista por Hendrik van de Hulst em 1944 e detectada em 1951 (Ewen e Purcell).
- O H2 interestelar foi detectado pela primeira vez em 1970 por George Carruthers, com espectrógrafo ultravioleta levado por foguete; o satélite Copernicus, lançado em 1972, mediu a absorção ultravioleta do H2 em muitas linhas de visada.
- O monóxido de carbono (CO) foi detectado no meio interestelar em 1970 (Wilson, Jefferts e Penzias) e virou o traçador padrão do gás molecular.
- Gás "escuro em CO" (CO-dark): regiões onde o H2 sobrevive por autoblindagem mas o CO é destruído pela radiação; estimativas indicam que é uma fração considerável do gás molecular da Galáxia (valor exato varia entre estudos; não confirmado aqui).
- Modelo de duas fases do meio neutro: Field, Goldsmith e Habing (1969); modelo de três fases: McKee e Ostriker (1977).

### Implicações e próximos passos apontados pela fonte
- Mapear onde o H2 se forma e se destrói dentro de nuvens próximas, em vez de usar só médias da nuvem (p. 17–18).
- Ligar a evolução do H2 às condições físicas do ISM multifásico (p. 1).
- Testar se núcleos densos brilhantes em CO se aproximam do equilíbrio enquanto o material escuro em CO ao redor sofre destruição líquida (p. 17).
- Aplicar a outras nuvens próximas e a outras galáxias; usar STARFORGE para estudar feedback e condições iniciais (p. 17–18).
- Observações FUV de maior resolução, como o conceito de missão Eos (Hamden et al. 2022) (p. 17).

### Ponte com a astrobiologia (CONTEXTO, não está na fonte)
- O artigo não fala de vida nem de química prebiótica. Contexto seguro: nuvens moleculares são berçários de estrelas e sistemas planetários; o H2 é o ponto de partida da química interestelar (raios cósmicos ionizam o H2, formando H2⁺ e depois H3⁺, que inicia cadeias de reações que levam a água e a moléculas orgânicas). Usar com moderação e sem atribuir à fonte.

---

## 6. Lacunas para o leitor leigo

- Hidrogênio molecular (H2). FONTE: molécula mais abundante do universo, principal constituinte das nuvens moleculares (p. 1). CONTEXTO: dois átomos de hidrogênio ligados, com energia de ligação de cerca de 4,5 eV. Por ser simétrico, não tem momento de dipolo elétrico permanente; seus níveis de rotação mais baixos que emitem estão a cerca de 500 K de energia, então o H2 frio (dezenas de kelvins) praticamente não brilha. Por isso os astrônomos usam traçadores indiretos, como o CO.
- Por que é difícil observar. FONTE: nenhuma das taxas é medida diretamente; a destruição se vê pela fluorescência no ultravioleta, a formação não tem sinal próprio (p. 2). CONTEXTO: a fluorescência e a absorção do H2 estão no ultravioleta distante, bloqueado pela atmosfera; só instrumentos no espaço (foguetes e satélites) as registram.
- Nuvem molecular. FONTE: locais de formação estelar nas galáxias (p. 1). CONTEXTO: regiões frias e relativamente densas do meio interestelar onde boa parte do hidrogênio está em moléculas; vão de poucas massas solares a milhões de massas solares; dentro delas nascem estrelas e planetas.
- Gás escuro em CO e Eos. FONTE: Eos é predominantemente escura em CO; ~5,5 × 10³ M☉ no total, 3,4 × 10³ M☉ de H2, mas só ~20–40 M☉ brilham em CO, quase tudo em MBM 40 (p. 12–13). CONTEXTO: em gás pouco denso e iluminado, o H2 se protege sozinho (autoblindagem) antes do CO; o gás fica molecular mas invisível aos mapas de CO.
- Meio interestelar multifásico (WNM, CNM, UNM). FONTE: WNM a cerca de 10⁴ K; CNM definido nas simulações como T < 300 K; UNM é o meio termicamente instável entre os dois (p. 4, 6). CONTEXTO: o gás atômico neutro tende a se separar em duas fases estáveis em equilíbrio de pressão: uma quente e rarefeita (milhares de kelvins, menos de 1 átomo por cm³) e uma fria e densa (dezenas de kelvins, dezenas de átomos por cm³) (Field, Goldsmith e Habing, 1969). O gás no meio do caminho é instável e tende a cair para uma das fases.
- Formação de H2 na poeira. FONTE: átomos adsorvem na superfície dos grãos, migram e se recombinam, voltando ao gás como molécula; R ≈ 3 × 10⁻¹⁷ cm³ s⁻¹ (p. 1); taxa volumétrica jF = R n n(H) (p. 4). CONTEXTO: no gás puro, dois átomos de H quase não conseguem formar uma molécula porque não têm como se livrar da energia de ligação (a molécula sem dipolo irradia mal); o grão funciona como catalisador e terceiro corpo que absorve essa energia. Como a taxa depende do produto de duas densidades, dobrar a densidade quadruplica a formação por volume.
- Fotodissociação e bandas de Lyman–Werner. FONTE: fótons FUV de 11,2 a 13,6 eV excitam o H2 a um estado eletrônico; no decaimento, uma fração leva à dissociação (p. 1). CONTEXTO: o processo é conhecido como processo de Solomon; tipicamente cerca de 10% a 15% das excitações terminam em dissociação (valor exato depende das condições; não está no artigo, que usa o parâmetro pdiss sem dar valor). As demais excitações terminam em emissão de fótons ultravioleta: é a fluorescência.
- Fluorescência do H2 como medidor de destruição. FONTE: como uma fração das excitações termina em dissociação, a intensidade fluorescente total mede a taxa de destruição integrada (p. 5, Equação 4). CONTEXTO: é como contar os fótons emitidos para inferir quantas moléculas foram excitadas e, por uma proporção fixa, quantas se partiram.
- Campo G0. FONTE: intensidade do campo FUV incidente em unidades do campo de Mathis et al. (1983), G0 = 1 é o campo de referência; LightCube usa unidades do campo de Draine, convertidas por 1,69/1,14 (p. 4, 14). CONTEXTO: há várias unidades históricas para o campo ultravioleta interestelar (Habing 1968; Draine 1978; Mathis 1983). O fator 1,69 é o valor usual do campo de Draine em unidades de Habing; 1,14 seria o de Mathis na mesma unidade (inferido da conversão da fonte; não confirmado de forma independente). G0 = 0,69 em Eos significa um campo ultravioleta cerca de 30% mais fraco que o de referência.
- Densidade de coluna. FONTE: N, N21 ≡ N/10²¹ cm⁻² (p. 5). CONTEXTO: número de átomos contidos num tubo de 1 cm² de seção que atravessa todo o gás ao longo da linha de visada. 10²¹ átomos por cm² corresponde a cerca de meia magnitude de extinção visual na poeira (relação de Bohlin, Savage e Drake, 1978: N_H/A_V ≈ 1,9 × 10²¹ cm⁻² mag⁻¹).
- Linha de visada (sightline). FONTE: as simulações são cortadas por linhas de visada nos três eixos (p. 4). CONTEXTO: o "furo" de observação: cada pixel de um mapa do céu soma tudo o que está ao longo daquela direção.
- Lei de potência e lei de potência quebrada. FONTE: duas leis de potência (α = 1) com normalizações diferentes, unidas numa transição suave de largura δ = 0,05 em log (p. 6). CONTEXTO: lei de potência é y ∝ x^α; num gráfico log-log vira reta. "Quebrada" significa que a reta muda de patamar ou de inclinação num ponto; aqui, com α = 1 nos dois lados, a taxa simplesmente salta para um patamar cerca de 40 vezes mais alto (aritmética da redação: 3,2 × 10⁻¹⁶ / 7,9 × 10⁻¹⁸).
- Coeficiente efetivo ⟨Rn⟩eff e suas unidades. FONTE: média ponderada pela densidade atômica de R × n ao longo da linha de visada (Equação 1, p. 4); kWNM e kCNM em s⁻¹ (p. 6). CONTEXTO: ⟨Rn⟩eff tem unidade de inverso de tempo: dá a fração do hidrogênio atômico convertida em molécula por segundo. 7,9 × 10⁻¹⁸ s⁻¹ equivale a uma escala de cerca de 4 bilhões de anos; 3,2 × 10⁻¹⁶ s⁻¹, a cerca de 100 milhões de anos, para N21 = 1 (aritmética da redação: 1/k convertido em anos; usar com cuidado, pois ⟨Rn⟩eff também cresce com a coluna).
- Unidade M☉ pc⁻² Myr⁻¹ (massas solares por parsec quadrado por milhão de anos). CONTEXTO: quanto hidrogênio molecular, em massas solares, se forma ou se destrói a cada milhão de anos numa área de 1 parsec por 1 parsec vista no céu. 1 parsec = 3,26 anos-luz (cerca de 31 trilhões de km). Em Eos, a destruição média de 0,30 significa que cada "ladrilho" de 3,26 anos-luz de lado perde cerca de um terço de massa solar de H2 por milhão de anos, enquanto ganha só 0,015.
- Simulações RAMSES, MHD e química fora do equilíbrio. FONTE: RAMSES (Teyssier 2002), MHD 3D, caixa de 200 pc, grade 512³ (0,39 pc), química de H2, H⁺, elétrons e PAHs calculada no próprio passo (p. 4). CONTEXTO: RAMSES é um código de dinâmica de fluidos astrofísica criado por Romain Teyssier, conhecido pelo refinamento adaptativo de malha (aqui usado com grade uniforme). "Fora do equilíbrio" significa que a abundância de H2 é acompanhada no tempo, sem supor que formação e destruição já se compensaram, o que importa porque o gás turbulento muda mais depressa do que a química se ajusta. 200 pc são cerca de 650 anos-luz.
- Forçamento turbulento e números de Mach. FONTE: F em kpc Myr⁻²; Mach sônico global de 1,03 a 4,34 (Tabela 3, p. 23). CONTEXTO: as simulações "mexem" o gás continuamente para imitar a turbulência injetada por supernovas e outras fontes; o número de Mach compara a velocidade das turbulências com a do som no gás (supersônico > 1); o Mach Alfvénico compara com a velocidade das ondas magnéticas.
- Taxa de ionização por raios cósmicos. FONTE: ζ0 = 2 × 10⁻¹⁶ s⁻¹ (p. 4). CONTEXTO: raios cósmicos são partículas de alta energia que atravessam as nuvens e ionizam moléculas; ζ é a probabilidade, por segundo, de um átomo ou molécula ser ionizado. Também aquecem o gás.
- Mediana, moda, faixa interquartil, χ², BIC. CONTEXTO: moda é o valor mais frequente; faixa interquartil contém a metade central dos dados; χ² reduzido mede o desvio entre modelo e dados; o critério de informação bayesiano (BIC) penaliza modelos com parâmetros demais.
- Viés logarítmico e f2. FONTE: b e f2 (p. 11). CONTEXTO: b = 0,84 em escala log significa que o modelo antigo previa, em média, cerca de 7 vezes mais formação que a real no campo mais forte (10^0,84 ≈ 6,9; aritmética da redação, supondo b em dex, o que a fonte não diz explicitamente).
- Linha de 21 cm e GALFA-HI. FONTE: GALFA-HI DR2, resolução 4′ (p. 14). CONTEXTO: o hidrogênio atômico neutro emite em 21 cm (1420 MHz) por uma transição hiperfina; GALFA-HI foi feito com o radiotelescópio de Arecibo (Porto Rico), que desabou em dezembro de 2020.
- Planck e emissão de poeira. FONTE: 545 GHz, Td = 10 K, κ = 4,73 cm² g⁻¹, gás/poeira = 100 (p. 14). CONTEXTO: a poeira fria brilha em ondas submilimétricas; como a poeira acompanha o gás, seu brilho dá a coluna total de hidrogênio (atômico mais molecular). O satélite Planck, da ESA, observou o céu entre 2009 e 2013.
- FIMS/SPEAR e STSAT-1. FONTE: espectrógrafo FUV de dois canais a bordo do satélite coreano STSAT-1 (p. 13). CONTEXTO: STSAT-1 foi lançado em 2003 (não confirmado o mês aqui); o instrumento produziu mapas do céu no ultravioleta distante.
- HEALPix. FONTE: Nside = 64, pixels de ~55′ (p. 13). CONTEXTO: esquema de divisão da esfera celeste em pixels de área igual.
- Bolha Local. FONTE: Eos está na borda da Bolha Local (p. 12). CONTEXTO: cavidade de gás quente e rarefeito com algumas centenas de anos-luz em volta do Sol, escavada por explosões de supernovas nos últimos milhões de anos.
- MBM 40. FONTE: única estrutura proeminente brilhante em CO dentro de Eos; colunas de ~5 × 10²⁰ (HI) e ~8 × 10²⁰ cm⁻² (total) (p. 16). CONTEXTO: MBM vem do catálogo de nuvens moleculares de alta latitude de Magnani, Blitz e Mundy (1985). As coordenadas do contorno na Figura 9 (l ≈ 37–38°, b ≈ 44–45°) equivalem a cerca de AR 16h10min e declinação +22° (cálculo aproximado da redação), na região do céu entre Hércules, Coroa Boreal e Serpente (constelação exata não confirmada).
- Escala de 6 milhões de anos e "quasi-Jeans-supported". FONTE: tdest = 5,99 Myr; nuvem em dispersão (p. 16). CONTEXTO: o critério de Jeans compara gravidade com pressão interna; uma nuvem "quase sustentada" não está colapsando com força para formar estrelas. 6 milhões de anos é pouco em escala galáctica (o Sol leva cerca de 230 milhões de anos para dar uma volta na Galáxia).
- Preprint e revisão por pares. CONTEXTO: o arXiv publica manuscritos antes da avaliação por especialistas; "submetido" quer dizer enviado à revista, sem garantia de aceitação; números podem mudar.
- LightCube. FONTE: reconstrução 3D do campo de radiação de 912–2000 Å em grade de 1 pc (Bish et al. 2026, preprint) (p. 14). CONTEXTO: combina mapas 3D de poeira e posições de estrelas para estimar o ultravioleta em cada ponto da vizinhança solar (detalhes não confirmados aqui).
- STARFORGE. FONTE: futuro trabalho usará STARFORGE (p. 18). CONTEXTO: arcabouço de simulações de formação estelar em nuvens moleculares com feedback de estrelas (Grudić e colegas, 2021).

---

## 7. Analogias e cenas de abertura

### Analogias (fiéis à física)
1. Banheira com ralo aberto: em Eos, a torneira (formação na poeira, 0,0153) despeja cerca de 20 vezes menos do que o ralo (fotodissociação, 0,304) escoa. A banheira (3.400 massas solares de H2) esvazia em cerca de 6 milhões de anos. O balanço de massa (MH2/(ṀD − ṀF)) é exatamente o que a fonte calcula.
2. Salão de baile cheio: a poeira é o salão onde átomos de hidrogênio chegam, circulam e saem em pares. Quanto mais gente no salão, mais encontros: a formação cresce com o quadrado da densidade, por isso alguns bolsões frios e densos fabricam a maior parte das moléculas mesmo ocupando pouco espaço (p. 4, 7).
3. Atravessar uma cidade e passar por um parque: quanto mais longo o trajeto (maior a coluna), maior a chance de cruzar um parque (um aglomerado de gás frio). Com sol mais forte (mais ultravioleta), os parques ficam mais raros e mais compactos, e é preciso andar mais para ter 50% de chance de passar por um. Essa distância de 50% é a coluna de transição, que cresce com G0^0,89. A fonte frisa que não é um limiar universal de blindagem, e sim uma estatística de fases (p. 7–8).
4. Luz negra e marca-texto: o H2 absorve ultravioleta e reemite em outras cores do ultravioleta, como a tinta fluorescente sob a luz negra; como uma fração fixa das excitações parte a molécula, contar o brilho é contar as quebras (p. 5).
5. Régua calibrada: a receita é como uma tabela que converte o tamanho da sombra em altura de um prédio; foi calibrada em prédios conhecidos (as simulações, onde a resposta certa existe) e só depois aplicada a um prédio real (Eos). O teste na simulação mostrou erro de até 38% no "sol" mais forte (p. 10).

### Cenas de abertura
1. A deusa da aurora no céu de dezembro: Eos fica na direção de AR ~16h, dec. +22° (cálculo aproximado da redação a partir de l ≈ 25°–45°, b ≈ 40°–63°), região que em dezembro nasce pouco antes do Sol, no céu da madrugada; a olho nu não se vê nada, mas ali, a cerca de 300 anos-luz (94 pc ≈ 306 anos-luz), uma nuvem de 5.500 massas solares se desfaz sob a luz ultravioleta. (Verificar a visibilidade antes de usar; o nome da deusa grega da aurora é CONTEXTO.)
2. Um único grão de poeira, menor que o comprimento de onda da luz visível, flutuando a dezenas de kelvins: um átomo de hidrogênio pousa, vagueia pela superfície, encontra outro, e os dois partem como molécula; a mais de 11 eV, um fóton ultravioleta chega e, uma vez em cada poucas tentativas, desfaz o par. A disputa entre esses dois gestos decide o destino da nuvem.
3. Quatro galáxias de bolso num supercomputador: a mesma caixa de 200 parsecs (cerca de 650 anos-luz) de gás turbulento, rodada quatro vezes com "sóis" de intensidades diferentes (G0 de 0,2 a 3,2); na mais escura o gás frio se espalha em filamentos, na mais iluminada quase tudo vira gás quente (Figura 1 do artigo).

---

## 8. Inventário visual (17 figuras; todas extraídas)

Crédito único: "Crédito: Johnson et al. (2026), arXiv:2612.19255 (preprint) · CC BY 4.0".

- fig01 — Figure 1 (p. 3): "Figure 1. Visual overview of the ramses simulations used throughout this work. From top to bottom we show projected total hydrogen column density, gas temperature, and molecular hydrogen fraction spanning G0 = 0.2–3.2. All simulations share identical initial conditions and differ only in the strength of the incident FUV radiation field. Increasing G0 suppresses the formation of cold dense gas and shifts efficient H2 formation toward higher column densities."
- fig02 — Figure 2 (p. 6): "Figure 2. Effective H2 formation rate (⟨Rn⟩eff) as a function of normalized total hydrogen column density (N21 ≡ NH/10²¹ cm⁻²) for the four incident radiation fields. The color scale indicates the number of sightlines in each column density bin. The circles show the max of the formation rate probability distribution function in each bin, with error bars indicating the dispersion of the rates within that bin. The cyan curve shows the one-parameter model; the green and yellow dashed lines shows its WNM-dominated and CNM-dominated asymptotic branches, respectively. The red vertical dashed lines mark the fitted transition column densities (Ntrans). The relation retains a similar overall form across the explored radiation fields, while Ntrans systematically shifts toward higher column densities as G0 increases."
- fig03 — Figure 3 (p. 8): "Figure 3. CNM mass fraction and molecular fraction as functions of normalized total hydrogen column density. The increase in both quantities toward higher columns shows that the transition in the formation rate relation can be associated with a growing contribution from cold gas."
- fig04 — Figure 4 (p. 9): "Figure 4. Left: Probability that a sightline contains any cold neutral medium, (P(fCNM > 0)), as a function of total hydrogen column density for the four values of G0. The points mark the column density at which this probability reaches 0.5. Right: Fitted transition column density, Ntrans, as a function of G0, with the inverse-variance weighted power-law fit compared to the probability points from the left panel."
- fig05 — Figure 5 (p. 10): "Figure 5. Cold neutral medium (CNM) properties as a function of the incident radiation field (G0). From left to right, the panels show the CNM mass fraction (fM,CNM), CNM volume fraction (fV,CNM), characteristic structure length (LCNM), and CNM density (nCNM). Increasing G0 reduces the fraction of gas in the CNM while increasing the characteristic density of the CNM that remains, indicating that stronger radiation confines cold gas to a smaller fraction of the volume."
- fig06 — Figure 6 (p. 11): "Figure 6. Left: Transition column density (Ntrans) as a function of turbulent forcing parameter (F) for G0 = 1, 256³ simulation suite. Middle: Ntrans as a function of cosmic-ray ionization rate (ζ/ζ⊙) for the G0 = 1, 128³ CRIR suite. Right: Ntrans as a function of the strength of the incident FUV field G0 for the 512³ suite. Solid curves show the fitted power law relations, with the fitted exponents and uncertainties indicated in the panels."
- fig07 — Figure 7 (p. 12): "Figure 7. Comparison of the true and model-inferred H2 formation rate surface densities projected along the z-axis for the four incident radiation fields. The top row shows the true formation rate surface density (Σ̇F,true) calculated directly from the non-equilibrium chemical network. The middle row shows the rate (Σ̇F,model) inferred by applying the one-parameter model to the corresponding total hydrogen column density map. The bottom row shows the ratio Σ̇F,model/Σ̇F,true where unity indicates exact agreement, values below unity indicate underestimation, and values above indicate overestimation."
- fig08 — Figure 8 (p. 13): "Figure 8. Comparison of predicted and true H2 formation rate surface densities for the radiation-dependent one-parameter model developed in this work (top row) and the single-radiation field calibration of S. Bialy et al. (2025) (bottom row). Each panel reports the logarithmic bias (b), the fraction of sightlines for which the inferred rates agree with the true rates to within a factor of two (f2), and the one-to-one line in cyan. The radiation-dependent model reduces systematic bias across the radiation fields relative to the single-field calibration, particularly at the lowest and highest G0."
- fig09 — Figure 9 (p. 14): "Figure 9. Native-resolution hydrogen column-density and H2 formation-rate maps across the Eos molecular cloud. From left to right: atomic hydrogen column density from GALFA-HI, total hydrogen column density derived from the Planck 545 GHz dust intensity, and the resulting H2 formation rate calculated using the radiation-dependent formation prescription with G0 = 0.69. The formation rate is evaluated at the native column-density resolution prior to smoothing to the effective FIMS/SPEAR resolution. The magenta contour delineates the adopted Eos cloud boundary, defined by the 10% contour of the FIMS/SPEAR fluorescent-to-continuum intensity ratio (B. Burkhart et al. 2025), while the black contours indicate the CO-bright MBM 40 region (T. M. Dame & P. Thaddeus 2022)."
- fig10 — Figure 10 (p. 15): "Figure 10. H2 formation, destruction, and their ratio across Eos after matching the maps to the effective FIMS/SPEAR spatial resolution. From left to right: H2 formation rate, H2 destruction rate, and the formation-to-destruction ratio, Σ̇F/Σ̇D. The native-resolution formation map and total hydrogen column-density map are spatially smoothed using Gaussian kernels corresponding to the adaptive FIMS/SPEAR smoothing radii before calculating the destruction rate and rate ratio. The magenta contour outlines the adopted Eos cloud boundary (B. Burkhart et al. 2025), and the black contours indicate the CO-bright MBM 40 region (T. M. Dame & P. Thaddeus 2022)."
- fig11 — Figure 11 (p. 19): "Figure 11. Effective H2 formation rate (⟨Rn⟩eff) as a function of normalized total hydrogen column density (N21) for the four incident radiation fields. The rows show the fully free model with independently fitted parameters, the three-parameter model with WNM parameters fixed, and the one-parameter model in which only Ntrans varies between radiation environments. The color scale indicates the number of sightlines per bin; fitted branch parameters and transition columns are annotated in each panel. Asterisks identify the fixed parameters. The comparison illustrates how progressively constraining the model retains overall formation rate behavior while reducing the number of free parameters required to describe the radiation-field dependence."
- fig12 — Figure 12 (p. 20): "Figure 12. Comparison of the five-parameter, three-parameter, and one-parameter H2 formation models as a function of incident radiation field (G0). From left to right the panels show the reduced chi-squared statistic (χ²ν), Bayesian information criterion (BIC), and root-mean-square residual scatter (RMS, in dex). These diagnostics quantity the trade-off between model complexity and goodness of fit. The one-parameter model provides a compact description of the formation rate relation while retaining accuracy comparable to the more flexible models across the explored radiation fields."
- fig13 — Figure 13 (p. 21): "Figure 13. Comparison of gas properties in the 128³, 256³, and 512³ ramses simulations for incident FUV radiation fields G0 = 0.2, 0.4, 1.0, and 3.2, arranged from left to right. The rows show the mass-weighted density distribution, the distribution of total hydrogen column density along sightlines, and the median molecular hydrogen fraction as a function of column density. Line colors distinguish the numerical resolution. The comparison assesses how the density structure, column-density distribution, and molecular fraction depend on spatial resolution."
- fig14 — Figure 14 (p. 22): "Figure 14. Effective H2 formation rate (⟨Rn⟩eff) as function of normalized total hydrogen column density for the 128³, 256³, and 512³ ramses simulations. Each panel corresponds to one incident radiation field, G0 = 0.2, 0.4, 1.0, and 3.2. Points show the inferred modal formation rates in column-density bins, with error bars indicating the associated dispersion or uncertainty, solid curves show the fitted relations, and vertical dashed lines mark the inferred transition columns. The overall formation rate relation is similar across resolutions, although differences at low column densities indicate residual sensitivity to numerical resolution."
- fig15 — Figure 15 (p. 22): "Figure 15. Transition column density (Ntrans) as function of incident radiation field (G0) for the 128³, 256³, and 512³ ramses simulations. The upper panel shows the measured transition columns and their best-fitting power-law relations with fitted slopes and intercepts, with uncertainties indicated in the legend. The lower panel shows the difference (log10 Ntrans) relative to the 512³ simulations. The results test the numerical robustness of the inferred dependence of the transition column on the radiation field."
- fig16 — Figure 16 (p. 23): "Figure 16. Effective H2 formation rate (⟨Rn⟩eff) as a function of normalized total hydrogen column density for the additional turbulence simulations (top row) and cosmic-ray ionization simulations (bottom row). The top panels show turbulent forcing strengths F = 3×10³, 10⁴, and 3×10⁴ and the bottom panels show CRIR ζ/ζ⊙ = 0.1, 1, 10, and 100. The color scale indicates the number of sightlines per bin. The fitted transition column density is annotated in each panel, along with the fitted model, including its WNM- and CNM-dominated branches. The simulations preserve the broad form of the formation-rate relation, while changes in F and ζ are primarily reflected in shifts of Ntrans."
- fig17 — Figure 17 (p. 24): "Figure 17. CNM properties measured in the additional ramses simulations as a function of turbulent forcing parameter F (top row) and cosmic-ray ionization rate relative to the adopted solar-neighborhood value ζ/ζ⊙ (bottom row). From left to right, the panels show the CNM mass fraction, CNM volume fraction, characteristic CNM structure length, and CNM density. The simulations use 256³ and 128³ grids for the turbulence and CRIR, respectively. The suites vary their indicated environmental parameter while holding the remaining simulation parameters fixed. These diagnostics illustrate how turbulence and cosmic-ray ionization modify the amount, scale, and density of cold gas, providing physical context for the corresponding shifts in Ntrans."

Sugestão de uso na matéria: fig01 (abertura sobre as simulações), fig02 e fig04 (a lei quebrada e a coluna de transição), fig05 (por que a radiação desloca a transição), fig08 (comparação com o modelo anterior), fig09 e fig10 (Eos), as demais em trechos sobre validação, robustez e dependências secundárias. As figuras 9 e 10 são as mais fortes para o leitor leigo.

Tabelas (não entram como figuras): Tabela 1 (p. 5, parâmetros das simulações), Tabela 2 (p. 11, taxas integradas), Tabela 3 (p. 23, turbulência e números de Mach).
