# Dossiê — Formação de planetas em discos compactos ao redor de anãs M de pouca massa

Fonte principal: Sanchez, M., van der Marel, N., Lambrechts, M., & Mulders, G. D. (2026). "Planet formation in compact disks around low-mass M dwarfs: super-Earths abundance and giant planets scarcity". Astronomy & Astrophysics, aceito para publicação (manuscrito aa61389-26; recebido em 10 de junho de 2026, aceito em 1º de dezembro de 2026). arXiv:2612.07419v1 [astro-ph.EP], enviado em 4 de dezembro de 2026. DOI do arXiv: 10.48550/arXiv.2612.07419. Licença da versão do arXiv: CC BY 4.0. PDF de 16 páginas, 12 figuras (9 numeradas no corpo e 3 no apêndice A) e 1 tabela.

Pauta: post do Astrobiology.com de 9 de dezembro de 2026 (Keith Cowing), que reproduz o resumo do arXiv e a legenda da Figura 8; etiquetas do post: exoplanet, gas giant, M dwarf, Protoplanetary Disk, super Earth.

Convenções deste dossiê: "p. N" é a página do PDF. "FONTE" indica o que vem do artigo; "CONTEXTO" indica conhecimento externo consolidado. Valores marcados "leitura do gráfico" foram lidos nas figuras e são aproximados; não aparecem escritos no texto do artigo.

Alerta de estágio: o artigo foi ACEITO pela Astronomy & Astrophysics (segundo o campo Comments do arXiv, "Accepted for publication in A&A", e o próprio PDF, "Received 10 June 2026 / Accepted 1 December 2026"), mas ainda não tem volume, páginas nem DOI da revista. Não escrever "publicado na A&A". Escrever "aceito para publicação na Astronomy & Astrophysics, disponível no arXiv".

Alerta de natureza: é um trabalho de SIMULAÇÃO NUMÉRICA. Os planetas "formados" são do modelo de computador. A comparação é com estatísticas de planetas observados (CARMENES por velocidade radial; TESS, Kepler e K2 por trânsito; HARPS, OGLE e MOA por velocidade radial e microlente). As frases citáveis são texto escrito do artigo, não declarações dadas à imprensa: atribuir como "escrevem os autores no artigo".

---

## 1. Fato central em uma frase

Uma equipe liderada por Mariana Sanchez (Observatório de Leiden e Instituto Max Planck de Pesquisa do Sistema Solar), com Nienke van der Marel, Michiel Lambrechts e Gijs D. Mulders, simulou em computador (N-corpos com migração e crescimento por acreção de seixos e de gás) a formação de planetas em discos compactos, com raio de poeira abaixo de 40 unidades astronômicas e gás pouco turbulento, ao redor de uma estrela de 0,1 massa solar, e concluiu, em artigo aceito pela Astronomy & Astrophysics e depositado no arXiv em 4 de dezembro de 2026, que discos com menos de 30 massas terrestres em seixos e mais de 5 massas de Júpiter em gás reproduzem o que se observa nas anãs vermelhas mais leves (muitos planetas de 1 a 3 massas terrestres em órbitas curtas, planetas de até 66 massas terrestres dentro de 0,2 unidade astronômica com menos frequência, e gigantes raros e só além de 1 unidade astronômica), o que sugere que a abundância de superterras e a escassez de gigantes nessas estrelas podem ser consequência do tamanho pequeno e da calmaria dos discos onde os planetas nascem.

---

## 2. Inventário de dados (na ordem do artigo)

### 2.0 Identificação e metadados

- Título no PDF: "Planet formation in compact disks around low-mass M dwarfs: super-Earths abundance and giant planets scarcity" (p. 1). Título corrido no cabeçalho das páginas ímpares: "M. Sanchez et al.: Insights from planet formation around late M dwarfs" (p. 3, 5, 7…).
- Cabeçalho: "Astronomy & Astrophysics manuscript no. aa61389-26", "December 7, 2026", "©ESO 2026" (p. 1); páginas pares: "A&A proofs: manuscript no. aa61389-26".
- Autores no PDF: M. Sanchez (1, 2; autora para correspondência), N. van der Marel (1), M. Lambrechts (3), G. D. Mulders (4) (p. 1). Nomes completos no registro do arXiv: Mariana Sanchez, Nienke van der Marel, Michiel Lambrechts, Gijs D. Mulders. Quem enviou ao arXiv: "Mariana Belen Sanchez".
- Afiliações (p. 1): (1) Leiden Observatory, Leiden University, Leiden, Países Baixos; (2) Max-Planck-Institut für Sonnensystemforschung, Göttingen, Alemanha; (3) Center for Star and Planet Formation, Globe Institute, University of Copenhagen, Copenhague, Dinamarca; (4) Instituto de Astrofísica, Pontificia Universidad Católica de Chile, Santiago (Macul), Chile.
  - Portanto: Sanchez = Leiden + Max Planck (Göttingen); van der Marel = Leiden; Lambrechts = Copenhague; Mulders = PUC Chile.
- Datas: "Received 10 June 2026 / Accepted 1 December 2026" (p. 1). arXiv v1: sexta-feira, 4 de dezembro de 2026, 12:58:01 UTC (3.031 KB). Área: Earth and Planetary Astrophysics (astro-ph.EP). Comments: "Accepted for publication in A&A".
- Palavras-chave (p. 1): methods: numerical – catalogs – planets and satellites: formation – planet-disk interactions.
- Agradecimentos (p. 13): computação no cluster ALICE (Academic Leiden Interdisciplinary Cluster Environment), da Universidade de Leiden; uso do NASA Exoplanet Archive (operado pelo Caltech sob contrato com a NASA, Exoplanet Exploration Program); G.D.M. com apoio de ANID Fondecyt Regular 1252141, ANID Basal FB210003 e "Programa de Inserción Académica 2025" da PUC Chile; agradecem ao árbitro (referee).

### 2.1 Resumo (p. 1)

- Contexto: entender a demografia de exoplanetas em estrelas de massa muito baixa exige considerar seus discos compactos, porque processos-chave de formação dependem sensivelmente das propriedades do disco.
- Objetivo: formação de planetas ao redor de uma estrela de 0,1 M☉ em discos de poeira compactos (raios < 40 au), com baixa turbulência do gás (αt = 10⁻⁴). Variam o reservatório de seixos (10–30 M⊕), a massa do disco de gás (1–10% da massa da estrela) e a distribuição inicial dos embriões, de 0,1 au até bordas externas de 2–10 au.
- Métodos: simulações de N-corpos com interações planeta–disco, migração dos tipos I e II em discos de baixa viscosidade e transição suave entre os regimes; embriões crescem por acreção de seixos e de gás; análise de massas, arquiteturas orbitais e taxas de ocorrência.
- Resultados: discos com reservatório de seixos abaixo de 30 M⊕ e gás acima de 5 MJup reproduzem traços-chave da população observada de planetas próximos: formação comum de planetas de massa terrestre e de superterras (1–3 M⊕) e formação menos frequente de planetas massivos, de até 66 M⊕, dentro de 0,2 au. Mais seixos superproduzem planetas de massa intermediária; menos gás gera sistemas "excessivamente ordenados", inconsistentes com a demografia observada.
- Conclusões: as taxas de ocorrência simuladas batem, em linhas gerais, com as observações para planetas próximos (dentro de 0,2 au) e para gigantes (Mp > 100 M⊕) até 5 au, embora planetas abaixo de 3 M⊕ sejam superproduzidos. A demografia observada em anãs M de baixa massa, em particular a abundância de superterras e a escassez de gigantes, pode resultar da formação em discos de gás de baixa viscosidade e discos de poeira compactos.

### 2.2 Introdução (p. 1–2)

- Na última década, exoplanetas foram descobertos até em anãs M de baixa massa (0,08 < M⋆/M☉ < 0,2) (p. 1).
- População mais detectada: planetas rochosos com massas abaixo de 3 M⊕ (Mulders 2018; Sabotta et al. 2021; Ment & Charbonneau 2023) (p. 1).
- Descobertas recentes: planetas abaixo de 1 M⊕ (Basant et al. 2025; Suárez Mascareño et al. 2025) e planetas acima de 10 M⊕ dentro de 0,1 au (Delrez et al. 2022; Stefánsson et al. 2023; Hori et al. 2024) (p. 1).
- Gigantes em órbitas mais largas, da ordem de 2 au, identificados por microlente e velocidade radial (Han et al. 2019, 2024; Morales et al. 2025) (p. 1).
- ALMA (Atacama Large Millimeter/submillimeter Array) na região de formação estelar de Lupus, com resolução de ~4 au: discos de poeira compactos (raio < 30 au) e principalmente ultracompactos (raio < 5 au) são os mais comuns em anãs M (Guerra-Alvarado et al. 2025) (p. 1).
- Massas de poeira estimadas desses discos: entre 0,2 e 23 M⊕ (p. 1).
- Quase 60% dos discos entre 8 e 30 au não mostram subestruturas visíveis; 90% dos discos com raio abaixo de 8 au não têm subestrutura detectável (p. 1).
- Para esses discos compactos, as observações são consistentes com evolução da poeira dominada pela deriva radial, com alto fluxo de seixos para dentro (Pinilla et al. 2013; Banzatti et al. 2020, 2023) (p. 1).
- Trabalhos anteriores: modelos de síntese populacional (Liu et al. 2019a; Mulders et al. 2021), alguns com N-corpos (Dugaro et al. 2016; Coleman et al. 2019; Miguel et al. 2020; Sánchez et al. 2022) (p. 1).
- Burn et al. (2021): síntese populacional com acreção de gás mas sem acreção de seixos (Emsenhuber et al. 2021); produz sobretudo planetas de baixa massa e tem dificuldade de formar gigantes em estrelas com menos de 0,5 M☉ (p. 1).
- Sanchez et al. (2024): superterras próximas em discos compactos de baixa viscosidade, com N-corpos, interações planeta–disco e de maré, embriões com massa da Lua crescendo por acreção de seixos ou de planetesimais; reproduz massas e semieixos dos planetas próximos de baixa massa, mas limitado a planetas abaixo de ~10 M⊕ (p. 1–2).
- Pan et al. (2024): gigantes próximos (períodos < 100 dias) em anãs M tardias podem se formar se os discos forem suficientemente massivos (Mdust > 50 M⊕, Mgas ~ 15 MJup = 15% M⋆) e turbulentos (αt > 10⁻³); mas o modelo assume migração exclusivamente para dentro dos gigantes (Kanagawa et al. 2018), o que nem sempre vale (p. 2).
- Sanchez et al. (2025): com viscosidade turbulenta baixa (αt = 10⁻⁴), planetas com mais de ~66 M⊕ ao redor de estrela de 0,1 M☉ podem migrar para fora (p. 2).
- Sanchez et al. (2026): gigantes podem se formar em anãs M tardias em órbitas próximas, crescendo até 66 M⊕ antes de terminar em separações de 1 a 5 au, com massas finais entre as de Saturno e de Júpiter (p. 2).
- Modelos de síntese populacional já reproduziram taxas de ocorrência (Mulders et al. 2021; Schlecker et al. 2022; Pan et al. 2025), mas nenhum arcabouço explicou de forma consistente as estimativas em toda a faixa de massas e separações em anãs M tardias (p. 2).
- Objetivo do trabalho: quais caminhos de formação geram a diversidade observada, e sob quais condições de disco; condições iniciais baseadas em propriedades de discos jovens observados (p. 2).

### 2.3 Metodologia — processos físicos (Sect. 2.1, p. 2–3)

- Código: versão modificada do código de N-corpos Mercury (Chambers 1999), a mesma de Sanchez et al. (2026); descrição em Sánchez et al. (2022) e Sanchez et al. (2024, 2026) (p. 2).
- Marés estrela–planeta e relatividade geral: marés mudam semieixo, excentricidade e argumento do periastro e aumentam colisões entre embriões próximos (< 0,1 au) (Sanchez et al. 2024). Modelo de maré de equilíbrio de Hut (1981) e Eggleton et al. (1998), reformulado por Bolmont et al. (2011, 2015) para anãs M. Correções relativísticas segundo Anderson et al. (1975) (precessão do periastro) (p. 2).
- Interações planeta–disco: fricção dinâmica de Ida et al. (2020); torques não isotérmicos de Paardekooper et al. (2010, 2011) para planetas que não abrem lacuna; para planetas que abrem lacuna com razão de massa planeta/estrela q < 0,002, prescrição de Kanagawa et al. (2018), válida quando K < 10⁴, com K = (Mp/M⋆)² h⁻⁵ αt⁻¹ (Eq. 1; h = escala de altura do disco); para q > 0,002, nova prescrição de torque de Sanchez et al. (2025) (p. 2).
- Acreção de seixos: modelo de Lambrechts et al. (2014) para densidade, escala de altura e número de Stokes dos seixos; eficiências para órbitas excêntricas de Ormel & Liu (2018) e Liu & Ormel (2018). Sem fragmentação de seixos; fluxo dependente do tempo. O fluxo disponível a um planeta é reduzido pelo que planetas mais externos já acretaram. Ao atingir a massa de isolamento de seixos, o planeta bloqueia o fluxo para dentro (Lambrechts et al. 2014; Bitsch et al. 2018). Ignorado: seixos que atravessam órbitas sob fragmentação eficiente (Stammler et al. 2023; Houge et al. 2026) (p. 2).
- Acreção de gás: começa ao atingir a massa de isolamento. Taxa = mínimo entre (i) contração de Kelvin–Helmholtz (Ikoma et al. 2000), com opacidade do envelope κenv = 0,1 cm² g⁻¹; (ii) regime de Hill (só parte do gás da esfera de Hill é acretada; Tanigawa & Watanabe 2002; Liu et al. 2019b); (iii) taxa de acreção de gás sobre a estrela (Manara et al. 2012), assumindo taxa constante no disco (p. 2–3).
- Massa de abertura de lacuna: Eq. 7 de Kanagawa et al. (2015), com profundidade de lacuna 0,08; fica um pouco acima da massa de isolamento de Bitsch et al. (2018) (p. 3).
- Disco de baixa viscosidade: αt = 10⁻⁴, que controla a agitação turbulenta dos seixos e entra nas prescrições de interação planeta–disco, inclusive abertura e profundidade de lacuna (p. 3).

### 2.4 Modelo de disco (Sect. 2.2, p. 3)

- Raio externo da poeira escolhido para que, quando os embriões externos atingem a massa de isolamento, quase todos os seixos já tenham derivado para dentro; assim, massa inicial de poeira ≈ fluxo acumulado de seixos durante o crescimento dos núcleos (p. 3).
- Raios externos iniciais da poeira: entre 30 e 40 au, consistentes com observações de discos em anãs M (Guerra-Alvarado et al. 2025); mesma hipótese de Sanchez et al. (2024), em vez de usar diretamente as massas de poeira de discos classe II ultracompactos de 1–2 milhões de anos (p. 3).
- Fluxo de seixos (Sanchez et al. 2026; Appelgren et al. 2023): Fpeb = F0 exp(−t²), com t em milhões de anos (Eq. 2) (p. 3).
- Densidade superficial de seixos (Lambrechts & Johansen 2014): Σpeb = √[2 Fpeb Σg / (√3 εp r² Ωk)] (Eq. 3), com εp = 0,5 (eficiência de coagulação), Ωk velocidade angular kepleriana, Σg densidade superficial do gás (p. 3).
- Fluxos iniciais: F0 = 5 × 10⁻⁵ M⊕/ano (valor de referência de Sanchez et al. 2024), 2F0, 4F0 e 10F0, que correspondem a massas iniciais de seixos de aproximadamente 10, 15, 20 e 30 M⊕ num disco de poeira de 30 au (p. 3).
- Integradas na fase de acreção de seixos (menos de 0,3 milhão de anos), as massas sobem para 14, 17, 22 e 30 M⊕, correspondentes a raios externos de 39, 33, 32 e 30 au (p. 3).
- Comparação com massas de poeira observadas: classe I em Perseus (Tychoniec et al. 2020); classe II compactos, sobretudo em anãs M de Lupus (Guerra-Alvarado et al. 2025); classe III em anãs M de várias regiões (Michel et al. 2021) (p. 3). Valores na legenda interna da Fig. 1 (p. 4): classe I, μ = 33 M⊕; classe II, μ = 3,4 M⊕; classe III, μ = 0,3 M⊕.
- Números de Stokes (Lambrechts & Johansen 2014, igualando tempo de crescimento e de deriva): 0,01–0,04 para o menor fluxo e 0,06–0,12 para o maior (p. 3).
- Disco de gás: modelo evolutivo de Ida et al. (2016) (disco interno viscoso e externo irradiado), como em Sanchez et al. (2024). Luminosidade estelar de Baraffe et al. (2015); evolução da taxa de acreção de Manara et al. (2012) (p. 3).
- Idade inicial do disco: 1 milhão de anos; tempo de vida do disco: 10 milhões de anos (Downes et al. 2015; Pfalzner et al. 2022) (p. 3).
- Massa do gás variada pelo parâmetro de viscosidade de acreção αg = 10⁻⁴, 5 × 10⁻⁴ e 10⁻³, com raio característico de 30 au, correspondendo a massas iniciais de gás de 10%, 5% e 1% da massa estelar (aproximadamente 10, 5 e 1 massas de Júpiter). A massa inicial é o reservatório máximo, que depois se esgota (p. 3).

### 2.5 Distribuições iniciais de embriões (Sect. 2.3, p. 3)

- Referência: 25 embriões de massa lunar, distribuídos uniformemente entre 0,1 e 2 au (Sanchez et al. 2024), dentro e fora da linha de gelo, posta em 0,3 au (modelo de Ida et al. 2016) (p. 3).
- Alternativas: 32 embriões entre 0,1 e 5 au; 38 embriões entre 0,1 e 10 au (p. 3).
- Separações mútuas: 10–15, 10–20 e 10–30 raios de Hill nas três amostras (Kokubo & Ida 1998; Coleman et al. 2019; Liu et al. 2019a) (p. 3).
- Massa inicial típica de estudos anteriores (Coleman et al. 2019; Sanchez et al. 2024; Pan et al. 2024), supondo que embriões assim se formam cedo por colisões de planetesimais (Kokubo & Ida 1998; Ogihara & Ida 2009) (p. 3).
- Composição: embriões dentro da linha de gelo, secos; fora, 50% de água em massa. Mesmo critério para os seixos, conforme o local do embrião (p. 3).
- Órbitas iniciais: e < 0,02; i < 0,5°; ω, Ω e M aleatórios entre 0° e 360° (p. 3).
- Densidade física: 5 g/cm³ inicial; 3 g/cm³ para planetas entre 3,5 e 15 M⊕; 1 g/cm³ acima de 15 M⊕ (motivado por densidades do Sistema Solar; Izidoro et al. 2015); usada para calcular raios, que afetam encontros e colisões (p. 3–4).

### 2.6 Tabela 1 (p. 4) — parâmetros de entrada

| Mpeb,0 (M⊕) | Mgas,0 (MJup) / αg | Embriões iniciais |
|---|---|---|
| 10 | 10 / 10⁻⁴ | 0,1–2 au |
| 15 | 10 / 10⁻⁴ | 0,1–2 au |
| 20 | 10 / 10⁻⁴ | 0,1–2 au |
| 30 | 10 / 10⁻⁴ | 0,1–2 au |
| 10 | 5 / 5 × 10⁻³ | 0,1–2 au |
| 10 | 1 / 10⁻³ | 0,1–2 au |
| 10 | 10 / 10⁻⁴ | 0,1–5 au |
| 10 | 10 / 10⁻⁴ | 0,1–10 au |

INCONSISTÊNCIA: a Tabela 1 dá αg = 5 × 10⁻³ para o disco de 5 MJup; o texto da Sect. 2.2 (p. 3) dá 5 × 10⁻⁴. Pela lógica do texto (10⁻⁴ → 10%, 10⁻³ → 1%), o valor intermediário seria 5 × 10⁻⁴; não resolver: citar só "massa de 5% da estrela" na matéria.

### 2.7 Código (Sect. 2.4, p. 4)

- Integrador híbrido: algoritmo simplético de segunda ordem para objetos separados por mais de 3 raios de Hill e Bulirsch–Stoer para encontros próximos. Colisões = fusões perfeitas (p. 4).
- 80 simulações de 50 milhões de anos cada, para acompanhar a estabilidade depois que o gás se dissipa, aos 10 milhões de anos (p. 4).
- Passo de integração: 0,1 dia (resolve ao menos dez órbitas de um planeta de período de 1 dia) (p. 4).
- Planeta ejetado ao atingir 100 au; colisão com a estrela abaixo de 0,005 au (aproximadamente o raio máximo de uma estrela de 0,1 M☉; valor fixo para evitar erros numéricos) (p. 4).
- 10 simulações por cenário (p. 4). Com os 8 cenários da Tabela 1 = 80 simulações. Somadas às 10 de Mpeb = 6 M⊕ (feitas em Sanchez et al. 2026, mas ainda não apresentadas), totalizam 90 (p. 8, p. 10).

### 2.8 Categorias de massa (Sect. 3, p. 4)

- Subterras: Mp < 1 M⊕
- Massa terrestre: 1 < Mp/M⊕ < 3
- Superterra: 3 < Mp/M⊕ < 10
- Massa de Netuno: 10 < Mp/M⊕ < 30
- Sub-Saturno: 30 < Mp/M⊕ < 66
- Massa de Saturno a Júpiter: 66 < Mp/M⊕ < 300
- Motivação: faixas usadas em estudos demográficos (Howard et al. 2010; Mayor et al. 2011) e expectativas teóricas (Valencia et al. 2007; Petigura et al. 2017). Limiar de 66 M⊕ = limite previsto para migração para fora (Sanchez et al. 2025) (p. 4).
- Cores nas figuras: azul (< 1), vermelho (1–3), verde (3–10), laranja (10–30), roxo/violeta (30–66), preto (> 66).

### 2.9 Caminhos de formação e história dinâmica (Sect. 3.1, p. 4–5)

- Quatro tipos de sistema analisados: só subterras e planetas de massa terrestre; esses com uma superterra e/ou planeta de massa de Netuno; sistemas com sub-Saturno; sistemas com gigante frio entre Saturno e Júpiter (p. 4).
- Fig. 2: casos representativos com Mgas = 10 MJup e embriões até 2 au (p. 4).
- Em todos os casos: migração rápida para dentro nos primeiros 300.000 anos, quando o planeta mais externo atinge a massa de isolamento, tipicamente cerca de 1 M⊕; muitas colisões entre embriões nessa fase (p. 4).
- Sem novas colisões: sistema compacto de subterras e planetas de massa terrestre dentro de 0,1 au, muitas vezes em cadeias ressonantes ou quase ressonantes, órbitas quase circulares (p. 4).
- Com colisões posteriores: corpos que chegam a 1,5–2 M⊕ viram superterras ou planetas de massa de Netuno, conforme o quão cedo atingem esse núcleo; um corpo de 2–3 M⊕ pode virar sub-Saturno. Nesses casos, os planetas ficam dentro de 0,2 au, em órbitas quase circulares (p. 4–5).
- Núcleo de 3–5 M⊕ perto da borda interna do disco: pode formar um gigante, que termina numa órbita mais larga, em torno de 1–5 au (p. 5).
- No exemplo da Fig. 2, uma superterra atinge a massa final só por crescimento do núcleo e colisões antes de migrar para a borda interna (p. 5).
- No sistema com gigante frio, o gigante captura e carrega um planeta subterra mais externo durante a migração para fora; pode acretar planetas rochosos de cerca de 1 M⊕ (impactos não incluídos na composição final; enriqueceriam o envelope: Madhusudhan et al. 2017; Shibata et al. 2020; Danti et al. 2023) (p. 5).
- Inversão: ao atingir cerca de 66 M⊕ (q = 0,002), o planeta pode inverter a migração e ir para fora (Sanchez et al. 2026) (p. 5).
- Borda interna do disco de gás: 0,02 au (legenda da Fig. 2, p. 5; Apêndice A, p. 15).
- Fig. 3 resume a dependência de tempos e massas de núcleo em relação a seixos, gás e embriões (p. 5).

Sect. 3.1.1 — massa inicial de seixos (p. 5–6):
- Mais seixos → migração para dentro mais rápida (planetas mais massivos migram mais depressa). Com Mpeb = 30 M⊕, a migração ocorre nos primeiros 60.000 anos, com vários núcleos de 1,5–2 M⊕ e sistemas compactos com um ou mais planetas de massa de Netuno (Fig. A.2) (p. 5).
- Massas de núcleo finais parecidas entre cenários, porque o isolamento ocorre em tempos e massas semelhantes; o reservatório de seixos afeta sobretudo crescimento e migração iniciais; massas finais dependem mais de interações planeta–planeta e acreção de gás (p. 6).

Sect. 3.1.2 — massa inicial do gás (p. 6):
- Menos gás → mais massa total de núcleos, arquiteturas mais estendidas, mais planetas entre 0,05 e 0,2 au, porque a migração é mais lenta: cerca de 1 milhão de anos no disco de 5 MJup (contra ~300.000 anos no de 10 MJup) e entre 1 e 2 milhões de anos no de 1 MJup (p. 6).
- No caso de 1 MJup, sistemas formam consistentemente planetas de massa de Netuno como corpos mais externos, entre 0,05 e 0,2 au (Fig. A.1) (p. 6).

Sect. 3.1.3 — distribuição de embriões (p. 6):
- Estender os embriões (e aumentar um pouco seu número) atrasa colisões e estabilização e reduz a massa total de núcleos (p. 6).
- Estabilização: ~700.000 anos com embriões até 5 au; ~1 milhão de anos até 10 au; ~300.000 anos até 2 au (p. 6).
- Massas médias totais de núcleos: ~5–14 M⊕, abaixo da massa integrada de seixos disponível, que fica abaixo de 20 M⊕ no caso mais estendido (p. 6).
- Mais embriões → mais encontros, cadeias ressonantes temporárias que se sobrepõem e quebram, mais colisões precoces com a estrela; massa total perdida nesses eventos abaixo de 2 M⊕ (p. 6).

### 2.10 Ocorrência nas simulações (Sect. 3.2, p. 6–7; Fig. 4)

- Fig. 4: fração de simulações com ao menos um planeta de cada categoria; inclui também Mpeb = 6 M⊕ (fluxo inicial F0/2) de Sanchez et al. (2026) (p. 6).
- Planetas terminam em órbitas quase circulares e coplanares (Fig. A.1–A.3) (p. 6).
- Sect. 3.2.1: mais seixos deslocam a ocorrência para planetas mais massivos e aumentam os de massa de Netuno. Para 10 < Mpeb/M⊕ < 20, planetas de massa terrestre são o resultado mais comum; para Mpeb > 20 M⊕, subterras ficam menos frequentes. Mesmo 6 M⊕ em 30 au produzem ampla gama de massas; a massa integrada de seixos sobe para ~10 M⊕ nesse caso quando o raio externo da poeira chega a ~40 au (p. 6).
- Sect. 3.2.2: o disco de baixa massa (Mgas = 1 MJup) produz excesso de planetas de massa de Netuno próximos (dentro de 0,2 au); discos mais massivos reproduzem sistemas compactos de subterras e planetas de massa terrestre (p. 6).
- Sect. 3.2.3: embriões mais longe e mais espaçados mudam força e frequência das interações. Até 5 au, podem se formar gigantes frios e sub-Saturnos; até 10 au, só uma pequena fração de planetas acima de 3 M⊕, a maioria de massa terrestre e subterras. Explicação: evolução dinâmica mais longa, menos tempo para núcleos crescerem o bastante para acretar gás com eficiência antes de ~1 milhão de anos (p. 6–7).
- Leitura do gráfico (Fig. 4, aproximada), porcentagem das 10 simulações de cada cenário:
  - Mpeb = 30: preto ~20; roxo ~10; laranja ~70; verde ~20; vermelho ~40; azul 0.
  - Mpeb = 20: roxo ~10; laranja ~40; verde ~20; vermelho ~70; azul ~20.
  - Mpeb = 15: preto ~10; roxo ~10; laranja ~20; verde ~30; vermelho ~60; azul ~60.
  - Mpeb = 10 (referência): laranja ~50; verde ~50; vermelho ~90; azul ~50.
  - Mpeb = 6: preto ~30; laranja ~30; verde ~40; vermelho ~50; azul ~40.
  - Mgas = 0,01 M⋆: laranja ~100; verde ~60; vermelho ~90; azul ~30.
  - Mgas = 0,05 M⋆: laranja ~30; verde ~50; vermelho ~100; azul ~80.
  - ai < 10 au: roxo ~10; laranja ~10; verde ~30; vermelho ~90; azul ~90.
  - ai < 5 au: preto ~10; laranja ~50; verde ~50; vermelho ~40; azul ~60.
  - INCONSISTÊNCIA: o texto (p. 6) diz que com embriões até 5 au se formam "cold giants and sub-Saturn planets"; na Fig. 4 e na Fig. A.3, a barra roxa (sub-Saturno) está no cenário de 10 au, e o gigante (preto), no de 5 au.

### 2.11 Composição (Sect. 3.3, p. 7–8; Fig. 5)

- Embriões e seixos dentro da linha de gelo (rsnow = 0,3 au) rochosos; fora, 50% de água em massa (p. 7).
- Envelope final depende da massa do núcleo, da posição e do tempo de acreção (p. 7).
- Sem diferenças qualitativas entre cenários; planetas mais ricos em água ligados aos cenários com embriões mais distantes (p. 7).
- Subterras: núcleos 70–80% rocha e 20–30% água; tendem a sobreviver sem muitas colisões e nascem além da linha de gelo; água média 22%. Gás: até ~8% da massa total (~0,06 M⊕), muitas sem atmosfera; média 2% (p. 7).
- Massa terrestre: núcleos 60–100% rocha e 0–40% água (várias colisões; nascem pouco dentro ou além da linha de gelo); água média 14%. Gás: de nenhum até 15% da massa total (~0,3 M⊕); média 10%. "Alvos interessantes" para evolução e habitabilidade (p. 7).
- Superterras, massa de Netuno e sub-Saturnos: núcleos 75–95% rocha e 5–25% água; média 10% (sempre de embriões ou seixos de além da linha de gelo) (p. 7).
- Superterras: podem ficar sem atmosfera se migrarem cedo para a cavidade interna, ou acretar até 50% da massa em gás se atingirem núcleo de ~1,5 M⊕ logo após 1–2 milhões de anos; média 28% (p. 7).
- Netunos e sub-Saturnos: envelopes de 85–95% da massa total, dominados por gás; média 90%; atingem núcleos de ~2–3 M⊕ até 1 milhão de anos (p. 7).
- Gigantes (Saturno a Júpiter): núcleos 70–90% rocha e 10–30% água; média 20%; ~98% da massa no envelope; núcleo de ~5 M⊕ (p. 7).
- Núcleos de ~2–3 M⊕ para Netunos e ~5 M⊕ para Saturnos e Júpiteres são consistentes com modelos anteriores (Rafikov 2006; Fortney & Nettelmann 2010; Wahl et al. 2017; Helled & Guillot 2018) (p. 7–8).
- Modelo simplificado ignora enriquecimento do envelope por colisões tardias (Danti et al. 2023) (p. 8).
- Fig. 5 (p. 7): faixas desenhadas "3 < Mp/M⊕ < 60" e "60 < Mp/M⊕ < 300"; gás dos gigantes "97%–99%"; gás "0%–50% / 85%–95%" para superterras / Netunos e sub-Saturnos. INCONSISTÊNCIA: a figura usa 60 M⊕ como divisa; o texto, 66 M⊕.

### 2.12 Comparação com observações (Sect. 4, p. 8–11)

Geral (p. 8): amostra observada em estrelas de 0,08 ≤ M⋆/M☉ ≤ 0,2; primeiro planetas próximos (a < 0,2 au), depois gigantes em separações maiores. Inclui as simulações de Mpeb = 6 M⊕ de Sanchez et al. (2026), "not presented yet".

Sect. 4.1.1 — taxas de ocorrência e seleção (p. 8):
- Planetas com períodos < 100 dias; dados do levantamento CARMENES (Calar Alto high-Resolution search for M dwarfs with Exoearths with Near-infrared and optical Échelle Spectrographs; Quirrenbach et al. 2014) (p. 8).
- Sabotta et al. (2021): planetas de 10–100 M⊕ em estrelas abaixo de 0,34 M☉. Kaminski et al. (2025): planetas de 0,5–3 e 3–10 M⊕ em estrelas de ~0,1 M☉ (p. 8).
- Ocorrência observacional = número médio de planetas por estrela numa faixa de massa e período (p. 8).
- Método nas simulações: mapas de probabilidade de detecção; planetas com probabilidade > 0,5; cada planeta ponderado pela probabilidade; soma sobre sistemas e normalização pelo número de sistemas (p. 8).
- Incertezas observacionais: percentis 16 e "86" de distribuições log-uniformes (assim está escrito; o par usual seria 16 e 84 — registrar sem corrigir); simulações com incertezas de Poisson (p. 8).
- Cenários Mpeb = 30 M⊕ e Mgas = 0,01 M⋆ (10 sistemas cada): discrepâncias grandes, sobretudo em 10–100 dias. Nessa faixa: ocorrência simulada abaixo de 30% para planetas < 3 M⊕ (Mgas = 0,01 M⋆) e até 0% (Mpeb = 30 M⊕), contra ~65% observado; planetas de 10–100 M⊕ superproduzidos, ocorrência acima de 70%, contra limite superior observacional abaixo de 10%. Esses dois cenários são excluídos (p. 8).
- Restam sete cenários, 70 sistemas simulados (Fig. 7) (p. 8).
- Tendências reproduzidas: planetas de massa terrestre os mais comuns; ocorrência de sub-Netunos e planetas mais massivos cai muito em anãs M médias e tardias (Sabotta et al. 2021; Ment & Charbonneau 2023; Kaminski et al. 2025); pico em massa terrestre; menos superterras; escassez de planetas mais massivos (p. 8).
- Discrepância: ocorrência simulada de planetas < 3 M⊕ com períodos de 1–10 dias "almost a factor of two higher" que a observada (p. 8).
- Possíveis causas: (1) sem evolução dinâmica de longo prazo (instabilidades tardias, colisões, ejeções; Obertas et al. 2017); (2) vieses observacionais: sinais pequenos confundidos com atividade estelar, sobretudo perto do período de rotação ou seus aliases (Lafarga et al. 2021) (p. 8).
- Leitura do gráfico (Fig. 6, aproximada): 1–10 dias — 0,5–3 M⊕: obs. ~0,72; Mgas = 0,01 M⋆ ~2,5; Mpeb = 30 ~0,6. 3–10 M⊕: obs. ~0,11; verde ~0,5; laranja ~0,3. 10–100 M⊕: obs. ~0,1; laranja ~0,6; verde ~0,5. 10–100 dias — 0,5–3 M⊕: obs. ~0,63; verde ~0,3; laranja ~0. 3–10 M⊕: obs. ~0,06; verde ~0,3; laranja ~0. 10–100 M⊕: obs. ~0,1; verde ~1,6; laranja ~0,7.
- Leitura do gráfico (Fig. 7, aproximada): 1–10 dias — 0,5–3 M⊕: simulação ~1,9, obs. ~0,72; 3–10 M⊕: ~0,3 vs ~0,11; 10–100 M⊕: ~0,3 vs ~0,1. 10–100 dias — 0,5–3 M⊕: ~0,6 vs ~0,63; 3–10 M⊕: ~0,1 vs ~0,06; 10–100 M⊕: ~0,05 vs ~0,1.
- OBSERVAÇÃO: pela leitura do gráfico, a razão simulação/observação para < 3 M⊕ em 1–10 dias parece maior que dois (≈1,9 contra ≈0,7); o texto diz "almost a factor of two higher". Na matéria, usar a formulação do texto ("quase o dobro", segundo os autores) ou "bem acima", sem calcular razão própria.

Sect. 4.1.2 — distribuição e detectabilidade (p. 8–10):
- Planetas confirmados por TESS (Transiting Exoplanet Survey Satellite; Ricker et al. 2015), Kepler (Borucki et al. 2010) e K2 (Howell et al. 2014), do NASA Exoplanet Archive, tabela PSCompPars, consultada em 30 de agosto de 2026 (p. 9).
- 25 planetas confirmados por TESS, Kepler e K2, de um total de 72 confirmados na amostra observacional (p. 9).
- Eficiência de detecção do TESS (Brandenberger et al. 2026): função logística da razão sinal-ruído do trânsito, limiar 7,3 e inclinação 1,0 (Christiansen et al. 2015; Sullivan et al. 2015); cadência de 2 minutos; ruído fotométrico representativo de 2000 ppm para anãs M médias e tardias próximas (Sullivan et al. 2015; Barclay et al. 2018). A eficiência do TESS é qualitativamente parecida com a esperada para o Kepler (p. 9).
- Probabilidade geométrica de trânsito: fator R⋆/a (p. 9).
- Cada planeta simulado ponderado pela probabilidade corrigida; normalização pelo total esperado de detecções; mesma normalização para a amostra observada (p. 9–10).
- Fig. 8 (p. 10): linhas verticais = semieixos em que o Kepler veria três e um trânsito; linha tracejada cinza = massa de isolamento; linha roxa = limiar de migração para fora (~66 M⊕).
- Resultados (p. 10): para 1–10 M⊕ no conjunto, acordo razoável; para 10–100 M⊕, acordo igualmente bom. Em detalhe: simulações ponderadas preveem fração maior abaixo de 3 M⊕ e menor em 3–10 M⊕ que a observada. O excesso abaixo de 3 M⊕ aparece também na comparação com CARMENES, mas lá há bom acordo acima de 3 M⊕. A discrepância em 3–10 M⊕ pode refletir incertezas de massa na PSCompPars: muitas massas inferidas de raios por relações massa–raio (p. 10).
- Amostra do CARMENES (Kaminski et al. 2025): onze planetas na faixa de massa estelar considerada, todos abaixo de 3 M⊕; excluída da comparação final por ser pequena (p. 10).
- Leitura do gráfico (Fig. 8, direita, aproximada, simulação ponderada vs. TESS+Kepler+K2, em %): < 1 M⊕: ~25 vs ~16; 1–3: ~50 vs ~32; 3–10: ~12 vs ~32; 10–30: ~11 vs ~12; 30–66: ~1 vs ~8.

Sect. 4.2 — gigantes (p. 10–11):
- Nas simulações, planetas acima de 66 M⊕ se formam exclusivamente além de 1 au, porque a migração se inverte e vira para fora (Sanchez et al. 2026) (p. 10).
- Ocorrência em função do período para separações 0,01 < a/au < 5 numa estrela de 0,1 M☉ (Fig. 9) (p. 10).
- Dados observacionais: HARPS (High Accuracy Radial velocity Planet Search; Mayor et al. 2003), OGLE (Optical Gravitational Lensing Experiment; Udalski et al. 1992) e MOA (Microlensing Observations in Astrophysics; Bond et al. 2001), via Clanton & Gaudi (2014), para 100–1000 M⊕; e restrições mais recentes do HARPS para gigantes de 100–3000 M⊕ em estrelas abaixo de 0,35 M☉ (Mignon et al. 2025) (p. 10).
- Para 1–10 dias e 100–1000 dias, as taxas observacionais não têm incertezas reportadas e devem ser lidas como limites superiores (p. 10).
- Ocorrência simulada normalizada pelos 70 sistemas, com incertezas de Poisson; usar os 90 sistemas (sem excluir Mpeb = 30 M⊕ nem Mgas = 1 MJup) dá resultados muito parecidos, com ocorrência um pouco maior entre 1 e 5 au (p. 10).
- Nenhum gigante se forma dentro de 1 au nas simulações, consistente com os limites superiores baixos observados (p. 10).
- Canais alternativos podem ser necessários para as taxas não desprezíveis de gigantes com períodos de 10–100 dias (p. 10).
- Em 10³–10⁴ dias, taxas simuladas consistentes com Clanton & Gaudi (2014) dentro das incertezas, embora a média simulada seja um pouco maior; acima do limite superior de Mignon et al. (2025) (p. 10).
- O acordo geral apoia o cenário de que crescimento e migração além de 1 au produzem gigantes frios; a diferença com a restrição observacional mais baixa pode indicar outras condições ambientais ou eficiências de formação (p. 11).
- Painel inferior da Fig. 9: massa vs. semieixo de simulados e observados (velocidade radial e microlente) do NASA Exoplanet Archive; probabilidades de detecção de CARMENES e OGLE nessa região são aproximadamente 1, logo a amostra observada é representativa (p. 11).
- Leitura do gráfico (Fig. 9, aproximada): simulação (azul) = 0 de 1 a 10³ dias e ~0,07 em 10³–10⁴ dias; Clanton & Gaudi 2014 (preto) ~0,01 (1–10 d), ~0,02 (10–100 d), ~0,01 (100–1000 d), ~0,04 (10³–10⁴ d); Mignon et al. 2025 (marrom) ~0,02, ~0,04, ~0,02, ~0,03. Painel inferior: cinco gigantes simulados, entre ~0,8 e ~2,6 au, com ~105 a ~190 M⊕; dois detectados por velocidade radial (~0,33 e ~1,7 au, ~145 M⊕); cerca de oito por microlente, entre ~0,7 e ~3,4 au, com ~110 a ~340 M⊕.
- Conferência de consistência (cálculo da redação, não do artigo): pelas Figs. 4 e A.2–A.3, há gigantes em 3 das 10 simulações de 6 M⊕, 1 de 15 M⊕, 1 de embriões até 5 au (total 5 na amostra de 70 → ≈0,07, igual ao valor da Fig. 9) e 2 de 30 M⊕ (amostra de 90 → 7, ≈0,08, "slightly higher").

### 2.13 Discussão (Sect. 5, p. 11–13)

- Acordo com observações de planetas próximos obtido para reservatório inicial de seixos < 30 M⊕ e massa inicial de gás > 1 MJup (densidades de gás relativamente altas, αg < 10⁻³) (p. 11).
- Excesso de planetas < 3 M⊕ para períodos < 10 dias; falta de planetas de 3–10 M⊕ na comparação com trânsitos (talvez incertezas de massas inferidas de raios). O excesso pode vir das integrações curtas (50 milhões de anos) sem evolução de longo prazo (p. 11).
- "Close-in Earth-mass planets form naturally across all explored scenarios" — resultado robusto (p. 11).
- Além de 1 au surgem gigantes frios entre Saturno e Júpiter, geralmente isolados; só um sistema retém um gigante frio com um planeta rochoso interno, que chegou à borda interna do disco durante a fase gasosa e evitou encontro com o gigante (Sanchez et al. 2026). Esse tipo de sistema ainda não foi identificado em observações (p. 11).
- 30 M⊕ de seixos superproduzem Netunos e sub-Saturnos; o disco de 1 MJup leva a massa crescente com a distância e excesso de Netunos próximos (p. 11).
- Ressalva: seria preciso um conjunto maior de simulações para estabelecer as tendências com robustez estatística (p. 11).
- Planetas menos massivos que Saturno com a > 0,2 au não se formam isoladamente no modelo; podem exigir outras condições de disco ou processos (p. 11).
- Danti et al. (2026): possível quebra na ocorrência de planetas de anãs M além de 1 au, mas sem migração para fora de gigantes e sem interações de N-corpos (p. 11).
- Demografia em 1–10 au mal restrita; será melhorada por levantamentos de microlente, em particular com o Telescópio Espacial Nancy Grace Roman (Spergel et al. 2015; Akeson et al. 2019) (p. 11).
- Região até ~0,02 au (períodos < ~3 dias) sem planetas acima de 3 M⊕ (Fig. 8); pode ter relação com o "deserto de Netunos" (Mazeh et al. 2016) (p. 11).
- População pronunciada abaixo de 3 M⊕ seguida de queda: talvez ligada ao vale de raios, estimado em ~1,7 R⊕ para anãs M (Cloutier & Menou 2020; Venturini et al. 2024; Parashivamurthy & Mulders 2025) (p. 12).
- Queda acima de 10 M⊕: talvez ligada ao "penhasco de raios" de ~3 R⊕ (Howard et al. 2012; Petigura et al. 2018; Dattilo & Batalha 2024; Chakrabarty et al. 2026), que pode se deslocar para raios menores em anãs M (Yaptangco et al. 2026). Conexões "tentativas" (p. 12).
- Armstrong et al. (2025): planetas perto e abaixo do vale de raios em estrelas de massa solar compatíveis com composição rochosa, com corte abrupto em ~10 M⊕ (p. 12).
- Ocorrência compatível com velocidade radial para gigantes em ampla faixa de períodos (até 10⁴ dias) e para planetas próximos de baixa massa (até 10² dias); superestimam planetas > 10 M⊕ em 1–10 dias e de Saturno a Júpiter em 10³–10⁴ dias (p. 12).
- Explicação plausível: ausência de fragmentação de seixos. Seixos de silicato no disco interno teriam velocidades relativas de 1–2 m/s (Güttler et al. 2010), fragmentando-se, reduzindo tamanho e fluxo, a eficiência de acreção e o crescimento (Birnstiel et al. 2012; Drążkowska et al. 2021). Incluir fragmentação poderia reduzir a eficiência de formação de planetas próximos (p. 12).
- O fluxo prescrito não impõe conservação do reservatório global de sólidos (ao contrário de modelos autoconsistentes: Okuzumi 2009; Birnstiel et al. 2012; Drążkowska et al. 2021; Gurrutxaga et al. 2024; Appelgren et al. 2025); será explorado em trabalho futuro (p. 12).
- Opacidade do envelope: κenv = 0,1 cm² g⁻¹ (mais baixa que a do disco, 1 cm² g⁻¹, por filtragem de seixos, sedimentação, coagulação e evaporação de grãos; Pan et al. 2024). Com ela, núcleos de ~5 M⊕ atingem acreção de gás de 10⁻⁵ M⊕/ano. Com a dependência da temperatura local (Piso & Youdin 2014), κenv efetiva sobe para ~0,5 cm² g⁻¹ a 800 K (típico do disco interno no primeiro ~1 milhão de anos), e a mesma taxa só é atingida com núcleo e envelope comparáveis, Mcore = Menv = 5 M⊕. A opacidade é crítica para disparar a acreção descontrolada de gás no primeiro ~1 milhão de anos e, portanto, para os gigantes frios do modelo (p. 12).
- Outros processos: simulações 3D mostram gás que atravessa o envelope sem ser acretado (Lambrechts et al. 2019); interação entre aquecimento por acreção de sólidos e resfriamento radiativo (Kuwahara et al. 2026) (p. 12).
- Torques de poeira e térmicos ignorados (Benítez-Llambay et al. 2015; Masset 2017; Benítez-Llambay & Pessah 2018); afetariam sobretudo embriões ≲ 0,5 M⊕; estudados para estrelas tipo Sol (Guilera et al. 2019, 2023, 2025) (p. 12).
- Sem escalas de bilhões de anos: instabilidades de longo prazo e interações de maré e magnéticas estrela–planeta não captadas (Bolmont et al. 2012; Ahuir et al. 2021); separações finais não devem mudar muito (p. 12).
- Atmosferas: muitos planetas de massa terrestre e superterras acretam atmosfera significativa na fase de disco; retenção em bilhões de anos é questão aberta; parte do envelope primordial pode ser retida quando é fração alta da massa (Johnstone et al. 2019; Wordsworth & Kreidberg 2022) (p. 12).
- Muitos desses planetas estão na zona habitável de suas estrelas (Kopparapu et al. 2013; Bolmont et al. 2016; Shields et al. 2016); retenção ou perda atmosférica afeta a habitabilidade potencial; tema de estudo futuro (p. 13).

### 2.14 Conclusões (Sect. 6, p. 13)

- Simulações de N-corpos em estrela de 0,1 M☉, com interações planeta–disco e marés; discos de vida longa, αt = 10⁻⁴, tempo de vida de 10 milhões de anos; reservatório inicial de seixos em disco compacto (raio < 40 au), fluxo dependente do tempo (p. 13).
- Planetas de até ~66 M⊕ dentro de 0,2 au, reproduzindo distribuições de massa e órbita observadas; vêm de reservatórios de seixos abaixo de 30 M⊕ em discos de gás massivos de 5–10 MJup (p. 13).
- Ocorrência de planetas < 100 M⊕ com períodos < 100 dias compatível com velocidade radial, com excesso abaixo de 3 M⊕ (p. 13).
- Gigantes (> 100 M⊕) em 1–10 au compatíveis com velocidade radial e microlente (p. 13).
- Importância de discos compactos de baixa viscosidade e dos reservatórios iniciais; interações planeta–planeta cruciais para arquiteturas e massas finais (p. 13).

### 2.15 Apêndice A (p. 15–16)

- Fig. A.1: arquiteturas finais com Mgas = 1, 5 e 10 MJup (Mpeb = 10 M⊕, embriões até 2 au). Multiplicidade aumenta quando a massa de gás diminui. Discos massivos (Mgas ≥ 5 MJup): sem correlação entre massa e distância; no disco de 1 MJup, planetas mais massivos mais longe. Discos massivos reproduzem sistemas compactos multiplanetários de subterras e planetas de massa terrestre (p. 15).
- Fig. A.2: arquiteturas para diferentes massas de seixos (Mgas = 10 MJup, embriões até 2 au). Sistemas com planetas abaixo de 66 M⊕ são compactos, todos dentro de 0,2 au. Sistemas multiplanetários de massa terrestre só com Mpeb < 20 M⊕. Gigantes frios isolados, de 100 a 300 M⊕, entre 1 e 5 au (p. 15).
- Fig. A.3: embriões até 10 au aumentam o número de sistemas multiplanetários de subterras e planetas de massa terrestre, por haver menos colisões (p. 15).
- Espaçamento orbital consistente com Sanchez et al. (2024): razões de período de planetas vizinhos não reproduzem o espaçamento observado na faixa de razões 3–10; talvez falta de integrações de bilhões de anos, ou incompletude dos levantamentos (p. 15).
- Período do planeta mais interno: nenhum sistema simulado tem planetas com períodos entre 3 e 10 dias como o mais interno; borda interna fixa em 0,02 au; Brandenberger et al. (2026) mostraram que posição e evolução temporal da borda interna definem o período do planeta mais interno; uma borda que evolui para dentro, talvez com diferentes períodos iniciais de rotação estelar, poderia ajudar (p. 15).

### 2.16 Inconsistências internas e pontos de atenção (registrados, não resolvidos)

1. αg do disco de 5 MJup: 5 × 10⁻³ na Tabela 1 (p. 4) contra 5 × 10⁻⁴ no texto (p. 3).
2. Limite de gás que reproduz as observações: "gas masses above 5 MJup" (resumo, p. 1) e "massive gas disks of 5–10 MJup" (conclusões, p. 13) contra "initial gas-disk mass > 1 MJup ... (set by αg < 10⁻³)" (discussão, p. 11).
3. Alcance dos gigantes comparados: "out to 5 au" (resumo, p. 1) contra "at 1—10 au" (conclusões, p. 13).
4. Fig. 5 usa 60 M⊕ como divisa entre categorias; o texto usa 66 M⊕ (p. 4, p. 7). Gás dos gigantes: "97%–99%" na figura, "∼ 98%" no texto.
5. Sect. 3.2.3 (p. 6) atribui sub-Saturnos ao cenário de embriões até 5 au; Fig. 4 e Fig. A.3 mostram o sub-Saturno no cenário de 10 au.
6. "Almost a factor of two higher" (p. 8) contra leitura da Fig. 7 (≈1,9 contra ≈0,72).
7. Percentis "16th and 86th" (p. 8), provável erro de digitação para 84; registrar sem corrigir.
8. A Introdução (p. 2) diz que a comparação com observações está na "Sect. 3.3"; está na Sect. 4 (a 3.3 é composição). A Discussão (p. 11) remete a "Sect. 3.3" sobre evolução de longo prazo, tema tratado na Sect. 4.1.1.
9. Fig. 1: texto fala em "median dust mass" (p. 3), legenda em "mean dust masses" e a figura em "μ" (p. 4).
10. Rótulo do resumo: "Earth- and super-Earth-mass planets (1-3 M⊕)"; pelas categorias da p. 4, 1–3 M⊕ é "massa terrestre", e superterra é 3–10 M⊕. O título fala em "super-Earths abundance". Na matéria, explicar que o termo superterra é usado de forma ampla no título e no resumo.
11. O limiar de 66 M⊕ é atribuído a Sanchez et al. (2025) na Introdução, nas categorias e na legenda da Fig. 8, e a Sanchez et al. (2026) na Sect. 3.1 e na 4.2 (o de 2025 previu a migração para fora; o de 2026 mostrou a formação dos gigantes frios).
12. Data do cabeçalho do manuscrito "December 7, 2026" (p. 1) é posterior ao envio ao arXiv (4 de dezembro de 2026); provável data de compilação do arquivo.
13. A ficha de apuração falava em 9 figuras e 2 tabelas; o PDF tem 12 figuras (Fig. 1 a 9 e Fig. A.1 a A.3) e 1 tabela (Tabela 1).

---

## 3. Citações possíveis (texto escrito do artigo; atribuir como "escrevem os autores")

1. "Understanding the diverse exoplanet demographics around very low-mass stars requires considering their compact disks, as key planet formation processes depend sensitively on disk properties." (p. 1)
2. "Higher pebble masses overproduce intermediate-mass planets, whereas lower gas disk masses yield overly ordered systems inconsistent with observed demographics." (p. 1)
3. "Our results suggest that the observed demographics around low-mass M dwarfs, particularly the abundance of super-Earths and scarcity of giant planets, may result from planet formation in low-viscosity gas and compact dust disks." (p. 1)
4. "Despite these advances, it remains unclear which formation pathways can fully explain the observed exoplanet population around late M dwarfs." (p. 2)
5. "no single framework has yet been able to consistently explain the different occurrence rate estimates across the full range of planetary masses and orbital separations around late M dwarfs." (p. 2)
6. "In all cases, we observe rapid inward migration within the first 300,000 years, corresponding to the time when the outermost planet reaches the isolation mass, typically around 1 M⊕." (p. 4)
7. "once the planet reaches a mass of roughly 66 M⊕, corresponding to a planet-to-star mass ratio of q = 0.002, it can reverse its migration direction and move outwards" (p. 5)
8. "the initial pebble reservoir primarily influences the early growth and migration of planets, while their final masses are shaped more strongly by subsequent planet–planet interactions and gas accretion." (p. 6)
9. "We highlight that planets reaching such high atmospheric mass fractions may represent interesting targets for studies of planetary evolution and potential habitability" (p. 7)
10. "No giant planets form within 1 au in our simulations, consistent with the low observational upper limits in this region." (p. 10)
11. "Nevertheless, close-in Earth-mass planets form naturally across all explored scenarios, demonstrating that their formation is a robust outcome of the initial conditions considered here." (p. 11)
12. "We emphasize, however, that a broader and more extensive suite of simulations would be required to establish these trends through a statistically robust population-level comparison." (p. 11)
13. "The exoplanet demographics in the 1–10 au range remain poorly constrained, but will be significantly improved by future microlensing surveys, in particular with the Nancy Grace Roman Space Telescope" (p. 11)
14. "These possible connections remain tentative and warrant further investigation." (p. 12)
15. "These results demonstrate that the assumed envelope opacity plays a critical role in determining whether relatively low-mass planetary cores can trigger runaway gas accretion within the first ∼ 1 Myr" (p. 12)
16. "A significant number of these planets are also located within the habitable zone of their host systems" (p. 13)
17. "It is therefore of particular interest to assess the long-term atmospheric retention or loss in these objects, as this directly affects their potential habitability." (p. 13)
18. "planet–planet interactions play a crucial role in determining the final orbital architectures and mass distributions, ultimately contributing to the diversity of planetary systems around very low-mass stars." (p. 13)

---

## 4. Ressalvas e limitações declaradas pela fonte

- Sem fragmentação de seixos (p. 2, p. 12): seixos de silicato no disco interno deveriam se fragmentar a 1–2 m/s; incluir isso poderia reduzir a formação de planetas próximos e melhorar o acordo.
- Ignora seixos que atravessam órbitas sob fragmentação eficiente (p. 2).
- Fluxo de seixos prescrito não conserva o reservatório global de sólidos (p. 12).
- Integrações de 50 milhões de anos, sem evolução de bilhões de anos: instabilidades tardias, colisões, ejeções, marés e interações magnéticas não captadas; pode explicar o excesso de planetas < 3 M⊕ e o espaçamento orbital (p. 8, p. 11, p. 12, p. 15).
- Vieses observacionais: atividade estelar mascara sinais de velocidade radial (p. 8); massas de planetas em trânsito inferidas de raios (p. 10).
- Amostra do CARMENES com onze planetas, todos < 3 M⊕, pequena demais para comparação completa (p. 10).
- Taxas observacionais sem incertezas em 1–10 e 100–1000 dias, tratadas como limites superiores (p. 10).
- Simulações superestimam gigantes em 10³–10⁴ dias em relação a Mignon et al. (2025) e planetas > 10 M⊕ em 1–10 dias (p. 10, p. 12).
- Não explicam gigantes com períodos de 10–100 dias (canais alternativos) (p. 10).
- Planetas menores que Saturno além de 0,2 au não se formam isolados no modelo (p. 11).
- Opacidade do envelope é hipótese crítica (0,1 cm² g⁻¹); com 0,5 cm² g⁻¹ a acreção de gás fica mais difícil (p. 12). Prescrições simplificadas de acreção de gás (p. 12).
- Torques de poeira e térmicos ignorados (p. 12).
- Composição simplificada: sem enriquecimento do envelope por colisões tardias; impactos de planetas de ~1 M⊕ nos gigantes não contabilizados (p. 5, p. 8).
- Conjunto de simulações limitado: "a broader and more extensive suite of simulations would be required" (p. 11). 10 simulações por cenário.
- Borda interna do disco fixa em 0,02 au; nenhum planeta mais interno com período de 3–10 dias (p. 15).
- Uma única massa estelar (0,1 M☉) e um único αt (10⁻⁴) (p. 1–3).
- Ligações com vale e penhasco de raios são "tentativas" (p. 12).
- Atmosferas e habitabilidade não avaliadas a longo prazo (p. 12–13).

---

## 5. Mapa de contexto

Antecedentes que a fonte cita (autor e ano conforme a lista de referências):
- Demografia em anãs M: Mulders (2018); Sabotta et al. (2021); Ment & Charbonneau (2023); Kaminski et al. (2025); Basant et al. (2025); Suárez Mascareño et al. (2025); Delrez et al. (2022); Stefánsson et al. (2023); Hori et al. (2024); Han et al. (2019, 2024); Morales et al. (2025); Clanton & Gaudi (2014); Mignon et al. (2025).
- Discos: Guerra-Alvarado et al. (2025) (ALMA em Lupus); Pinilla et al. (2013); Banzatti et al. (2020, 2023); Tychoniec et al. (2020); Michel et al. (2021); Appelgren et al. (2023, 2025).
- Modelos de formação: Liu et al. (2019a); Mulders et al. (2021); Dugaro et al. (2016); Coleman et al. (2019); Miguel et al. (2020); Sánchez et al. (2022); Burn et al. (2021); Emsenhuber et al. (2021); Sanchez et al. (2024, 2025, 2026); Pan et al. (2024, 2025); Schlecker et al. (2022); Danti et al. (2026).
- Física: Chambers (1999) (Mercury); Lambrechts & Johansen (2014); Lambrechts et al. (2014, 2019); Bitsch et al. (2018); Ormel & Liu (2018); Liu & Ormel (2018); Paardekooper et al. (2010, 2011); Kanagawa et al. (2015, 2018); Ida et al. (2016, 2020); Ikoma et al. (2000); Tanigawa & Watanabe (2002); Hut (1981); Eggleton et al. (1998); Bolmont et al. (2011, 2015); Kokubo & Ida (1998).
- Observatórios e missões: CARMENES (Quirrenbach et al. 2014); TESS (Ricker et al. 2015); Kepler (Borucki et al. 2010); K2 (Howell et al. 2014); HARPS (Mayor et al. 2003); OGLE (Udalski et al. 1992); MOA (Bond et al. 2001); Roman (Spergel et al. 2015; Akeson et al. 2019).

Estado da área (FONTE): população de planetas rochosos < 3 M⊕ domina em anãs M tardias; gigantes raros; discos compactos são os mais comuns; modelos anteriores ou não formam gigantes (Burn et al. 2021) ou exigem discos massivos e turbulentos e só migração para dentro (Pan et al. 2024); nenhum modelo explica todas as taxas de ocorrência.

Novidade (FONTE): combinar discos compactos e calmos, migração com inversão para fora acima de ~66 M⊕ em discos de baixa viscosidade (prescrição de Sanchez et al. 2025), acreção de seixos e de gás e N-corpos, e comparar ao mesmo tempo com dados de velocidade radial, trânsito e microlente.

Implicações e próximos passos (FONTE): fragmentação de seixos e conservação de sólidos (trabalho futuro); opacidade de envelope e acreção de gás; torques de poeira e térmicos; integrações de bilhões de anos; estrutura interna e raios para testar vale e penhasco de raios; retenção de atmosferas e habitabilidade; borda interna móvel; microlente com o Roman para a faixa de 1–10 au; conjunto maior de simulações.

CONTEXTO sobre o Roman: segundo a apuração da edição do Space Today de 7 de dezembro de 2026 (comunicado da NASA), o Telescópio Espacial Nancy Grace Roman foi lançado em 30 de agosto de 2026, num Falcon Heavy, do Centro Espacial Kennedy, e divulgou as primeiras imagens em 7 de dezembro de 2026, ainda em comissionamento. O artigo (escrito antes) fala em "future microlensing surveys".

CONTEXTO: o Astrobiology.com noticiou em 1º de abril de 2026 um artigo do arXiv intitulado "A Break In Planet Occurrence Near The Pebble Isolation Mass Should Be Observable By The Roman Microlensing Survey"; se é o mesmo Danti et al. (2026) citado aqui: não confirmado.

---

## 6. Lacunas para o leitor leigo

- Anã M (anã vermelha). FONTE: o artigo trata de anãs M de baixa massa / tardias, com 0,08 a 0,2 massa solar, e simula uma estrela de 0,1 massa solar, cujo raio máximo é de cerca de 0,005 au. CONTEXTO: estrelas pequenas, frias e pouco luminosas, de cor avermelhada; são o tipo de estrela mais comum da Via Láctea (estimativas usuais ficam em torno de 70% das estrelas). Vivem muito mais que o Sol. Exemplos com cerca de 0,1 massa solar: TRAPPIST-1 (cerca de 0,09 massa solar, sete planetas do tamanho da Terra anunciados em 2017, todos a menos de ~0,06 au) e Proxima Centauri (cerca de 0,12 massa solar, com Proxima b, de massa mínima pouco acima de 1 massa terrestre, órbita de ~11,2 dias). Abaixo de ~0,08 massa solar o objeto não sustenta fusão de hidrogênio e é uma anã marrom.
- Massa solar, massa terrestre, massa de Júpiter. CONTEXTO: 1 massa de Júpiter ≈ 318 massas terrestres; 1 massa solar ≈ 1.047 massas de Júpiter ≈ 333 mil massas terrestres; Saturno ≈ 95 massas terrestres; Netuno ≈ 17 massas terrestres. FONTE: 10% de uma estrela de 0,1 massa solar ≈ 10 massas de Júpiter (p. 3). CONTEXTO (cálculo): 66 massas terrestres ≈ 0,2 massa de Júpiter (cerca de dois terços da massa de Saturno); 30 massas terrestres de seixos ≈ um décimo da massa de Júpiter.
- Unidade astronômica (au). CONTEXTO: distância média Terra–Sol, cerca de 149,6 milhões de km. Mercúrio orbita a ~0,39 au; Júpiter a ~5,2 au; Plutão, em média, a ~39,5 au. FONTE: planetas próximos = dentro de 0,2 au; borda interna do disco de gás a 0,02 au (≈ 3 milhões de km, cerca de oito vezes a distância Terra–Lua — cálculo CONTEXTO).
- Disco protoplanetário compacto. FONTE: discos de poeira com raio < 30 au (compactos) e < 5 au (ultracompactos) são os mais comuns em anãs M em Lupus, segundo o ALMA (Guerra-Alvarado et al. 2025); no modelo, poeira até 30–40 au. CONTEXTO: o disco de gás e poeira que sobra em volta de uma estrela recém-nascida; dele saem os planetas. Discos de estrelas como o Sol muitas vezes se estendem por dezenas a centenas de au e mostram anéis e lacunas.
- Classes I, II e III. CONTEXTO: estágios evolutivos de estrelas jovens e seus discos; classe I ainda envolta no envelope de gás e poeira; classe II com disco bem visível; classe III com disco já tênue ou ausente.
- Seixos (pebbles) e acreção de seixos. FONTE: seixos com número de Stokes 0,01–0,12 derivam para dentro; o fluxo diminui com o tempo (Eq. 2). CONTEXTO: no jargão, "seixos" são grãos de poeira e gelo de milímetros a centímetros, pequenos o bastante para sentir o arrasto do gás e grandes o bastante para não acompanharem o gás. O gás gira um pouco mais devagar que a velocidade orbital, criando um "vento contrário" que faz os seixos perderem energia e espiralarem para dentro. Um embrião planetário consegue capturar com eficiência os seixos que passam (teoria proposta por Ormel & Klahr 2010 e Lambrechts & Johansen 2012).
- Número de Stokes. CONTEXTO: número adimensional que mede quão acoplado ao gás um grão está; valores perto de 0,01–0,1 caracterizam os seixos que derivam mais depressa.
- Massa de isolamento de seixos. FONTE: ao atingi-la, o planeta bloqueia o fluxo de seixos para dentro (p. 2); começa a acretar gás (p. 2); tipicamente ~1 M⊕ no modelo (p. 4). CONTEXTO: o planeta fica grande o bastante para perturbar a pressão do gás e criar uma barreira de pressão logo além de sua órbita, onde os seixos ficam presos.
- Embrião planetário. FONTE: corpos de massa lunar (25, 32 ou 38) no início (p. 3). CONTEXTO: protoplaneta, corpo intermediário entre planetesimais (quilômetros) e planetas; a Lua tem ~0,012 massa terrestre.
- Linha de gelo (snowline). FONTE: 0,3 au no modelo; dentro, material seco; fora, 50% de água (p. 3). CONTEXTO: distância a partir da qual a água congela no disco; em estrelas frias fica muito mais perto da estrela que no Sistema Solar primitivo, onde costuma ser estimada em torno de 2,7 au.
- Migração planetária (tipos I e II). FONTE: prescrições de Paardekooper (tipo I), Kanagawa e Sanchez et al. 2025 (tipo II, baixa viscosidade); inversão acima de ~66 M⊕ (q = 0,002). CONTEXTO: o planeta perturba o gás e cria braços espirais que puxam o planeta gravitacionalmente; o saldo das trocas de momento angular muda a órbita. Tipo I: planetas pequenos, sem lacuna, em geral migram para dentro depressa. Tipo II: planetas que abrem lacuna e acompanham, em parte, a evolução do disco. O artigo usa um modelo em que, em disco muito calmo, gigantes podem ser empurrados para fora.
- Turbulência e viscosidade α. FONTE: αt = 10⁻⁴ (turbulência local que agita seixos e entra na migração); αg = 10⁻⁴ a 10⁻³ (viscosidade de acreção que define o perfil e a massa do gás). CONTEXTO: o "parâmetro alfa" (Shakura & Sunyaev, 1973) resume a turbulência do disco; 10⁻⁴ é um disco muito calmo; valores de 10⁻³ a 10⁻² eram comuns em modelos antigos.
- Acreção de gás e envelope; opacidade. FONTE: κenv = 0,1 cm² g⁻¹; acreção de 10⁻⁵ M⊕/ano para núcleos de ~5 M⊕. CONTEXTO: o núcleo puxa gás do disco; o gás só cai se conseguir esfriar e se contrair; envelope mais opaco retém calor e atrasa a acreção; acima de certa massa, a acreção dispara ("descontrolada").
- Raio de Hill / esfera de Hill. CONTEXTO: região em torno de um planeta onde a gravidade dele domina sobre a da estrela.
- Simulação de N-corpos. FONTE: Mercury modificado, 0,1 dia de passo, 50 milhões de anos. CONTEXTO: o computador calcula a força gravitacional de cada corpo sobre todos os outros, passo a passo.
- Semieixo maior, excentricidade, ressonância. CONTEXTO: semieixo = "raio médio" da órbita elíptica; excentricidade = quanto a órbita foge do círculo (0 = círculo); ressonância = períodos em proporção de números inteiros pequenos (ex.: 3:2), comuns em sistemas compactos como TRAPPIST-1.
- Taxa de ocorrência. FONTE: número médio de planetas por estrela numa faixa de massa e período; corrigida pela probabilidade de detecção (p. 8). CONTEXTO: pode passar de 1, pois uma estrela pode ter vários planetas.
- Superterra; subterra; sub-Saturno; massa de Netuno. FONTE: categorias da p. 4 (1–3, 3–10, 10–30, 30–66 M⊕). CONTEXTO: na literatura, "superterra" costuma designar planetas entre a Terra e Netuno em massa ou raio, sem implicar habitabilidade; o resumo do artigo usa o termo para 1–3 M⊕.
- Métodos de detecção. CONTEXTO: velocidade radial (oscilação da estrela medida pelo efeito Doppler; favorece planetas massivos e próximos); trânsito (queda de brilho quando o planeta passa na frente da estrela; exige alinhamento, probabilidade ~R⋆/a); microlente gravitacional (a gravidade de uma estrela com planeta amplifica a luz de uma estrela de fundo; sensível a planetas a algumas au). TESS lançado em 2018; Kepler lançado em 2009, com a fase K2 de 2014 a 2018. CARMENES: espectrógrafo do telescópio de 3,5 m do Observatório de Calar Alto (Espanha). HARPS: espectrógrafo do telescópio de 3,6 m do ESO em La Silla (Chile). OGLE: levantamento polonês de microlentes no Observatório de Las Campanas (Chile). MOA: colaboração Japão–Nova Zelândia. ALMA: rede de antenas no deserto do Atacama, Chile.
- Vale de raios e "deserto de Netunos". FONTE: vale ~1,7 R⊕ em anãs M; penhasco de raios ~3 R⊕ (p. 12); deserto de Netunos (Mazeh et al. 2016) (p. 11). CONTEXTO: o vale de raios é a escassez de planetas com cerca de 1,5–2 raios terrestres em estrelas tipo Sol, identificada com dados do Kepler (Fulton et al. 2017); o deserto de Netunos é a falta de planetas do porte de Netuno em órbitas muito curtas.
- Zona habitável. FONTE: muitos planetas simulados de massa terrestre e superterras estão nela (p. 13). CONTEXTO: faixa de distâncias em que um planeta rochoso poderia manter água líquida na superfície; em anãs M de 0,1 massa solar, fica a poucos centésimos de au.
- Por que gigantes são raros em anãs vermelhas. CONTEXTO: o modelo clássico de acreção de núcleo já previa poucos Júpiteres em anãs vermelhas, porque os discos têm pouca massa e o crescimento é lento (Laughlin, Bodenheimer & Adams, 2004).
- Artigo aceito e preprint. CONTEXTO: o arXiv é um repositório aberto de manuscritos; "aceito" significa que o texto passou pela revisão por pares da revista e aguarda edição e publicação formal.

---

## 7. Analogias e cenas de abertura

Analogias (fiéis à física):
1. Rede no rio e represa: os seixos derivam para dentro como sedimentos levados por um rio; cada embrião é uma rede que pega parte do que passa, e o que fica nas redes de fora não chega às de dentro (o artigo reduz o fluxo de cada planeta pelo que os de fora já acretaram). Quando um planeta atinge a massa de isolamento, vira uma represa: barra o fluxo e deixa os de dentro sem material.
2. Escala do berçário: um disco de poeira de 30 a 40 au caberia dentro da órbita de Plutão; todos os planetas próximos simulados terminam dentro de 0,2 au, a metade da distância de Mercúrio ao Sol; a borda interna do gás, a 0,02 au, fica a cerca de oito distâncias Terra–Lua da estrela.
3. Lago parado contra mar agitado: com αt = 10⁻⁴ o gás é um lago quase sem ondas; os seixos assentam numa camada fina no plano do disco, e um embrião os varre como quem recolhe folhas de um lago calmo, em vez de pescá-las num mar revolto.
4. Esteira do barco (migração): o planeta deixa no gás uma esteira em espiral, como um barco; a gravidade dessa esteira puxa o próprio planeta e muda sua órbita, em geral para dentro; nos discos calmos do modelo, um planeta grande o bastante (cerca de 66 massas terrestres) inverte o saldo e é empurrado para fora.
5. Orçamento apertado: todo o estoque de seixos do disco mais rico (30 massas terrestres) equivale a cerca de um décimo de Júpiter; com tão pouco material sólido, fazer um gigante exige um núcleo de ~5 massas terrestres no lugar e no momento certos, o que ajuda a entender por que os gigantes são raros nas simulações.

Cenas de abertura:
1. O céu de um planeta de massa terrestre colado a uma anã vermelha de 0,1 massa solar, a menos de 0,1 au: a estrela como um disco avermelhado e grande no céu, outros mundos rochosos girando ainda mais perto — e a pergunta de por que, em volta das estrelas mais numerosas da Galáxia, quase nunca há um Júpiter.
2. Um computador do cluster ALICE, em Leiden, "planta" 25 corpos do tamanho da Lua entre 0,1 e 2 au de uma estrela minúscula e aperta o play: em 300 mil anos, todos despencam em espiral para perto da estrela, colidem, se fundem; 50 milhões de anos depois, sobram mundos rochosos enfileirados em ressonância — e, às vezes, um gigante que foi empurrado para fora.
3. As imagens do ALMA da região de Lupus: os berçários de planetas das anãs vermelhas são minúsculos, a maioria com menos de 30 au e muitos com menos de 5 au, sem anéis nem lacunas visíveis — "fábricas pequenas" que, segundo a nova simulação, explicam o tipo de planeta que sai delas.

---

## 8. Inventário visual

Doze figuras, todas extraídas em 300 dpi (arquivos imagens/fig01.png a fig12.png). Não há resumo gráfico nem esquemas. Tabela 1 (p. 4) não entra como figura.

- fig01 — Figure 1 (p. 4): "Fig. 1. Left: Initial pebble surface densities along the disk for the different initial pebble fluxes (F0 = 5 × 10⁻⁵ M⊕ yr⁻¹) and the corresponding initial pebble masses in a 30 au dust disk. Right: Time evolution of the total pebble mass for the same initial fluxes. Horizontal lines indicate representative mean dust masses for Class I disks around FGKM stars (Tychoniec et al. 2020), interpreted here as upper limits, as well as for compact Class II disks (Guerra-Alvarado et al. 2025) and Class III disks primarily around M dwarfs (Michel et al. 2021)."
- fig02 — Figure 2 (p. 5): "Fig. 2. Evolution of planetary mass, semi-major axis, and eccentricity for representative simulated planetary systems (embryos shown in gray; surviving planets are color-coded).(a) System with only sub-Earth (blue) and Earth-mass (red) planets. (b) System with sub-Earth or Earth-mass planet together with a super-Earth (green) and a Neptune-mass planet (orange). (c) Only a sub-Saturn (violet) planet. (d) Only a cold giant planet with mass between Saturn and Jupiter (black). The inner edge of the gas disk (0.02 au) is over-plotted (horizontal dashed line)."
- fig03 — Figure 3 (p. 6): "Fig. 3. Final solid masses and formation times for different initial pebble reservoirs (light blue), gas masses (orange), and embryo distributions (green). Arrows indicate trends toward longer formation times for smaller pebble reservoirs, lower gas masses, and more extended embryo distributions, with the latter yielding lower final masses."
- fig04 — Figure 4 (p. 7): "Fig. 4. Fraction of simulations hosting planets of each mass category (same color pallet as Fig. 2), for scenarios with different initial pebble mass reservoirs (reference values for a 30 au dust disc; left), with different initial gas-disk mass (middle), and with different initial planetary embryo distributions (right)."
- fig05 — Figure 5 (p. 7): "Fig. 5. Illustrative planetary compositions, showing the percentage of rock and water in the core, and accreted gas in the envelope for planets in each mass category."
- fig06 — Figure 6 (p. 9): "Fig. 6. Occurrence rates, expressed as the average number of planets per star in each mass bin. Observational estimates from CARMENES are taken from Sabotta et al. (2021) (S21) for planets with masses of 10–100 M⊕ and from Kaminski et al. (2025) (K25) for planets with masses of 0.5–3 and 3–10 M⊕ (black lines). These are compared with simulated populations from the scenario where Mpeb = 30 M⊕ (orange lines) and the one where Mgas = 0.01M⋆ (green lines), each consisting of 10 systems. Shaded regions represent the observational uncertainties (grey) and the Poisson uncertainties of the simulations (orange and green). Left: orbital periods of 1–10 days (0.01 < a/au < 0.042). Right: orbital periods of 10–100 days (0.042 < a/au < 0.2), assuming a 0.1 M⊙ host star."
- fig07 — Figure 7 (p. 9): "Fig. 7. Analogous to Fig. 6, comparing observed occurrence rates with those from the reduced sample of 70 simulated systems (blue lines), excluding the scenarios where Mpeb = 30 M⊕ and Mgas = 0.01M⋆."
- fig08 — Figure 8 (p. 10): "Fig. 8. Comparison of confirmed planets around late M dwarfs (0.08–0.2 M⊙) detected by TESS, Kepler, and K2 with simulated planets within 0.2 au from the reduced sample. Left: Planetary mass versus semi-major axis, with the isolation mass (dashed gray line), the threshold for outward migration (∼ 66 M⊕; Sanchez et al. (2025)), and the transit detection probability using TESS detection efficiency shown in the background Brandenberger et al. (2026). Vertical lines indicate the semi-major axis corresponding to orbital periods for which the Kepler mission would observe three and one transit, respectively. The white region at the bottom right represents zero probability. Right: Fraction of planets in each mass category for observed (dark colors) and simulated populations weighted by the transit detection probability accounting for the TESS detection efficiency (light colors)." (É a figura cuja legenda o post do Astrobiology.com reproduz.)
- fig09 — Figure 9 (p. 11): "Fig. 9. Comparison of simulated and observed giant planets. Top: Occurrence rates versus orbital period for simulated planets (blue) and observational estimates from radial velocity and microlensing surveys such as HARPS, OGLE, and MOA (Clanton & Gaudi (2014), black) together with recent estimates from HARPS (Mignon et al. (2025), brown). Shaded regions indicate observational (gray) and Poisson (light blue) uncertainties; bins without error bars denote upper limits. Bottom: Mass–semi-major-axis distribution of simulated planets (open blue circles) and observed planets detected by radial velocity (black circles) and microlensing (black triangles)."
- fig10 — Figure A.1 (p. 15): "Fig. A.1. Final semi-major axes of planetary systems at 50 Myr for different initial gas-disk masses: Mgas = 10, 5, and 1 MJup, corresponding to 10%, 5%, and 1% of the stellar mass, respectively. Planets are shown by category using distinct colors and sizes: sub-Earths (blue), Earth-mass (red), super-Earths (green), Neptune-mass (orange), sub-Saturns (violet), and cold Giants (black)."
- fig11 — Figure A.2 (p. 16): "Fig. A.2. Final semi-major axes of planetary systems at 50 Myr for different initial pebble masses: Mpeb = 6, 10, 15, 20, and 30 M⊕, within a 30 au dust disk. Planets are shown by category using distinct colors and sizes as Fig. A.1."
- fig12 — Figure A.3 (p. 16): "Fig. A.3. Final semi-major axes of planetary systems at 50 Myr for different initial planetary embryos distributions: ai < 2, 5, and 10 au. Planets are shown by category using distinct colors and sizes as Fig. A.1."

Crédito de todas: "Crédito: Sanchez et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.07419 · CC BY 4.0".

Sugestão de encaixe na matéria: fig01 (discos e seixos), fig02 (história de um sistema; migração e inversão), fig03 e fig04 (efeito dos ingredientes), fig05 (composição e atmosferas), fig06 e fig07 (teste contra o CARMENES), fig08 (teste contra os trânsitos; figura do post de origem), fig09 (gigantes), fig10 a fig12 (arquiteturas finais, perto do trecho sobre sistemas compactos).
