# Dossiê — O que a geologia e o ambiente de Europa explicam no seu espectro infravermelho

Fonte principal: Gideon Yoffe e Jonathan I. Lunine, "Quantifying Geological and Environmental Associations in Europa's Near-Infrared Spectrum", preprint no arXiv (arXiv:2612.15726v1 [astro-ph.EP], enviado em 9 de dezembro de 2026; DOI do arXiv 10.48550/arXiv.2612.15726). PDF de 31 páginas, modelo AASTeX 7.0.1 em duas colunas, cabeçalho "Draft version December 11, 2026". 13 figuras e 10 tabelas. Licença da versão do arXiv: CC BY 4.0.
Pauta: post do Astrobiology.com de 13 de dezembro de 2026 (https://astrobiology.com/2026/12/13/quantifying-geological-and-environmental-associations-in-europas-near-infrared-spectrum/), que reproduz o resumo do arXiv, os autores e o registro de submissão; imagem de destaque "Quantifying.png", recorte da figura dos mapas de absorção de CO₂ (não usar; a figura entra direto do PDF).
Estágio: o registro do arXiv não traz comentário, revista nem DOI de revista. Tratar como preprint, sem revisão por pares conhecida: "segundo um artigo depositado no arXiv". Ver as ressalvas sobre os agradecimentos aos "referees" na seção 4 e no alerta 9.2.

Numeração das páginas: a do PDF (1 a 31), que coincide com a numeração impressa.

---

## 1. Fato central

Num artigo depositado no arXiv em 9 de dezembro de 2026, ainda sem revista indicada, Gideon Yoffe (Caltech e SETI Institute) e Jonathan I. Lunine (Caltech e JPL) aplicaram uma decomposição estatística (decomposição em valores singulares, SVD) a espectros de Europa no infravermelho próximo obtidos pelo espectrógrafo de campo integral do NIRSpec, no Telescópio Espacial James Webb, em quatro vistas da lua e sete bandas, e compararam os padrões que emergiram dos próprios dados com mapas independentes de geologia (dois tipos de terreno de caos), de albedo de Bond e, onde existe, de inércia térmica medida pela sonda Galileo; acharam que o CO₂ segue sobretudo o caos "mosqueado" e se concentra em três máximos (Tara, Powys ocidental e Annwn ocidental), que as bandas do gelo de água separam o caos no hemisfério anterior mas passam a seguir o albedo quando o terreno escuro e irradiado do hemisfério posterior entra na vista, e que em Powys Regio a absorção de CO₂ em 4,25 µm acompanha mais a baixa inércia térmica (regolito poroso) do que o caos (preferência modesta, de 1,57σ); isso importa porque mostra que a força e a forma das bandas de CO₂ dependem tanto da quantidade de CO₂ quanto da microfísica do regolito, o que limita o uso dessas bandas, sozinhas, como indicador de material vindo do oceano interno de Europa, um dos alvos centrais da busca por ambientes habitáveis.

---

## 2. Inventário de dados (na ordem da fonte)

### 2.1 Cabeçalho, autoria e resumo (p. 1)

- Título: "Quantifying Geological and Environmental Associations in Europa's Near-Infrared Spectrum" (p. 1).
- Cabeçalho: "Draft version December 11, 2026"; "Typeset using LATEX twocolumn style in AASTeX7.0.1" (p. 1).
- Selo lateral do arXiv: "arXiv:2612.15726v1 [astro-ph.EP] 9 Dec 2026" (p. 1).
- Autores: Gideon Yoffe (afiliações 1 e 2) e Jonathan I. Lunine (afiliações 1 e 3) (p. 1).
  - 1: Division of Geological and Planetary Sciences, California Institute of Technology, Pasadena, CA 91125, USA.
  - 2: SETI Institute, Mountain View, CA 94043, USA.
  - 3: Jet Propulsion Laboratory, California Institute of Technology, Pasadena, CA 91109, USA.
- Contato de correspondência: o PDF traz um endereço de e-mail do autor principal em domínio do Instituto Weizmann de Ciência (Israel), instituição que não aparece entre as afiliações (p. 1, rodapé). Não reproduzir o endereço.
- Registro do arXiv (abs.html e post): "[v1] Wed, 9 Dec 2026 19:36:26 UTC (10,458 KB)", enviado por Gideon Yoffe; assunto "Earth and Planetary Astrophysics (astro-ph.EP)"; licença CC BY 4.0 (link creativecommons.org/licenses/by/4.0/); sem campos "Comments" nem "Journal reference".
- Palavras-chave (p. 1): Jovian satellites (872) — Planetary surfaces (2113) — Surface processes (2116) — Spectroscopy (1558) — Data analysis techniques (1858).
- Resumo (p. 1), pontos:
  - A superfície gelada de Europa é um registro potencial de troca com o oceano subjacente; interpretar esse registro exige distinguir o suprimento vindo de baixo dos efeitos da irradiação e das condições locais da superfície.
  - Os autores desenvolvem um arcabouço quantitativo que recupera a variabilidade espectral dominante e sua distribuição espacial direto das observações e quantifica suas associações com geologia e propriedades de superfície mapeadas de forma independente.
  - Aplicação: observações do JWST da superfície de Europa, examinando bandas do gelo de água sensíveis ao estado físico do gelo e bandas de CO₂ que traçam material potencialmente vindo do interior.
  - As bandas diferem nas associações com geologia e propriedades de superfície, e essas associações variam por região.
  - No hemisfério anterior, as bandas do gelo de água distinguem o terreno de caos, geologicamente perturbado, das regiões em volta, mas passam a seguir contrastes mais amplos de refletividade quando o terreno posterior, mais escuro e irradiado, entra na vista.
  - A variabilidade do CO₂ se expressa mais fortemente em três máximos localizados de absorção, que se sobrepõem parcialmente ao terreno de caos do hemisfério anterior.
  - Onde há medidas termofísicas independentes, uma feição realçada de absorção de CO₂, de forma compatível com uma fase adsorvida, mostra associação mais forte com regiões de baixa inércia térmica do que com o terreno de caos; compatível com gelo poroso oferecendo mais área para adsorção.
  - Conclusão: força e forma das bandas de CO₂ refletem tanto abundância quanto microfísica do regolito, o que limita sua interpretação como indicadores únicos de suprimento subsuperficial; as associações regionais ajudam a separar contribuições geológicas e ambientais nos espectros, "informing inferences about Europa's ocean and potential habitability".

### 2.2 Introdução (p. 1–2)

- Espectroscopia de reflectância é uma das principais ferramentas para estudar superfícies planetárias; inferir composição só a partir dos espectros é "inherently non-unique" (p. 1).
- O espectro reflete a interação não linear entre absorção e espalhamento, que depende da composição e das propriedades microfísicas e térmicas do material solto da superfície (regolito) (Hapke 2012; Hansen & McCord 2004; Stephan et al. 2021) (p. 1).
- Abordagem comum: ajustar os espectros com modelos de materiais candidatos e misturas, ou com perfis de banda parametrizados; esses ajustes podem não capturar variabilidade fora do modelo adotado (p. 1).
- Europa: lua de Júpiter coberta de gelo cujo oceano subsuperficial a torna "one of the most compelling candidate habitats beyond Earth" (Chyba & Phillips 2002) (p. 1).
- Superfície geologicamente jovem pode preservar material trocado com o oceano, registro indireto da composição do oceano e da habitabilidade potencial (Pappalardo & Barr 2004; Becker et al. 2024) (p. 1).
- O registro é continuamente modificado: renovação endógena da superfície e possível troca com o subsolo coexistem com irradiação exógena, sputtering (arrancamento de átomos por impacto de partículas), ciclos térmicos e evolução do regolito (Nordheim et al. 2018; Becker et al. 2024; Pavlov et al. 2024; Yoffe et al. 2025) (p. 2).
- Hemisférios anterior e posterior: encaram para a frente e para trás ao longo da órbita (p. 2).
- O hemisfério posterior é preferencialmente bombardeado pelo plasma magnetosférico corrotante de Júpiter; elétrons de energia mais baixa depositam a maior parte da energia perto da superfície numa região em forma de lente nas baixas latitudes (Paranicas et al. 2009) (p. 2).
- Esses terrenos de baixa latitude têm o menor albedo de Bond de Europa, provavelmente em parte pelo enriquecimento em material hidratado com enxofre produzido por radiólise (Carlson et al. 2005; Hayes & Li 2025) (p. 2).
- O hemisfério anterior recebe menos elétrons, mais penetrantes, e tem assinatura radiolítica superficial mais fraca (Nordheim et al. 2018; Yoffe et al. 2026) (p. 2).
- Terrenos de caos no anterior: gelo preexistente quebrado em blocos irregulares cercados por material perturbado; mosaico de áreas mais claras e mais escuras, com restos reconhecíveis da superfície antiga em meio a entornos de lisos a acidentados (Leonard et al. 2024) (p. 2).
- Assinaturas localizadas de NaCl irradiado (Trumbo et al. 2019) e de CO₂ (Trumbo & Brown 2023; Villanueva et al. 2023) nesses terrenos sugerem influência da renovação ou da troca com o subsolo, "although neither species uniquely identifies its source" (p. 2).
- Espectros no infravermelho próximo: dominados pelas bandas de absorção e feições de refletância do gelo de H₂O, com absorção adicional de CO₂, H₂O₂ radiolítico, ácido sulfúrico hidratado e possivelmente sais hidratados (Carlson et al. 2005; Dalton 2007; Wu et al. 2024) (p. 2).
- O JWST resolveu componentes distintos do CO₂ perto de 4,25 e 4,27 µm e identificou máximos localizados de absorção nas porções do hemisfério anterior das regiões de caos Tara, Powys e Annwn, junto com feições anômalas do gelo de H₂O (citados: Trumbo & Brown 2023; Villanueva et al. 2023; Goldberg et al. 2025; Yoffe & Shahaf 2026) (p. 2). Ver alerta 9.6.
- A idade geológica relativamente jovem do caos sugere renovação recente (Nimmo & Manga 2009), mas permanece incerto se as associações espectrais refletem suprimento do subsolo ou condições locais que governam a retenção e a expressão espectral dos voláteis (p. 2).
- Proposta: arcabouço quantitativo para associar a variabilidade espaço-espectral de Europa a geologia e propriedades de superfície mapeadas independentemente; parte de uma abordagem de fatoração espectral recém-introduzida (Yoffe & Shahaf 2026); aplica SVD a sete bandas espectrais em observações do JWST/NIRSpec que cobrem a superfície; compara os modos espaciais com unidades geológicas e albedo de Bond, levando em conta padrões espaciais sobrepostos e incertezas de medida; repete a análise em combinações de geometrias de observação; onde há mapas de inércia térmica, compara com profundidades de absorção do CO₂ (p. 2).

### 2.3 Dados (seção 2.1, p. 2–3; detalhes no Apêndice A, p. 17–19)

- Observações espacialmente resolvidas com a unidade de campo integral (IFU) do JWST/NIRSpec em quatro geometrias de observação; a IFU dá um espectro por pixel espacial ("spaxel") (p. 2).
- Vistas centradas perto de 94° W (hemisfério anterior), 155° W (antijoviana, voltada para longe de Júpiter), 334° W (subjoviana, voltada para Júpiter) e 254° W (hemisfério posterior) (p. 2). Nas figuras e tabelas da grade G235H, as mesmas vistas aparecem como 92°, 153°, 332° e 252° W.
- Configurações usadas: G235H/F170LP e G395H/F290LP, comuns às quatro geometrias (p. 2; Figure 1).
- Vista adicional perto de 38° W: recuperou forma espectral principal compatível com as de 94°, 155° e 334° W sem ampliar os ambientes amostrados; mantida como observação de validação independente e excluída da análise principal (p. 2).
- Da G235H/F170LP: banda larga do H₂O em 2 µm, banda estreita de combinação do CO₂ perto de 2,7 µm e a asa de comprimento de onda curto da fundamental do H₂O em 3 µm. Da G395H/F290LP: pico de Fresnel do H₂O em 3,1 µm, complexo de absorção ν₃ do CO₂ perto de 4,25 µm e duas bandas de contínuo em torno do máximo largo de refletância do H₂O em 3,6 µm (Continuum I e II) (p. 3).
- Motivo de usar várias bandas do gelo: não são traçadores intercambiáveis de uma única propriedade; têm sensibilidades diferentes a tamanho de grão, porosidade, impurezas embutidas e fase do gelo (Hansen & McCord 2004; Cartwright et al. 2025) (p. 3).
- Para cada banda e geometria, o cubo foi convertido numa matriz spaxel × comprimento de onda; os espectros de CO₂ foram retificados pelo contínuo (divisão por um contínuo ajustado fora da banda); as bandas largas do H₂O e de contínuo foram analisadas em suas faixas nativas (p. 3).
- Programas do JWST (p. 17): #1250 (P.I. G. Villanueva), #4023 e #9230 (P.I. S. Trumbo).
  - Observação G235H/F170LP do hemisfério anterior: programa #1250 (observação 002, visita 001), em 23 de novembro de 2022.
  - Observação G395H/F290LP do hemisfério anterior: programa #9230 (observação 001, visita 001), em 10 de fevereiro de 2025.
  - As outras três geometrias, nas duas configurações: programa #4023 (observações 001–003, visita 001), em 10 de janeiro de 2024, 23 de setembro de 2024 e 27 de setembro de 2024 (a fonte não diz qual data corresponde a qual vista).
  - Pontos subobservador das observações G395H/F290LP: 2,56° N, 93,62° W; 3,21° N, 154,57° W; 2,75° N, 254,10° W; 2,74° N, 334,07° W.
- Pontilhamento e exposições (p. 17): programa #1250, pontilhamento de dois pontos ("two-point small-cycling dither"), uma exposição de 268,4 s em G235H/F170LP em cada posição; programa #9230, quatro pontos, exposição efetiva de 536,8 s por posição em G395H/F290LP; programa #4023, quatro pontos, 107,4 s por posição em G235H/F170LP e 268,4 s por posição em G395H/F290LP.
- Dados obtidos do Mikulski Archive for Space Telescopes (MAST) (p. 17).
- Redução (p. 17): pipeline de sistema solar de King et al. (2023), construído sobre o pipeline oficial de calibração do JWST (versão 2.0.1, contexto CRDS jwst_1550.pmap, nota 4); correções padrão de detector e espectroscópicas, ajuste de rampa, atribuição de WCS, flat-field, correções de pathloss e fotométricas, rejeição de outliers, construção do cubo; ruído correlacionado do detector removido com NSClean (Rauscher 2024); correções de franjas puladas; sem subtração de fundo separada, porque não havia exposições de céu vazio contemporâneas; não usaram os produtos de despiking ou dessaturação do wrapper; cubos Stage 3 com o algoritmo "emsm" no sistema de coordenadas alinhado à IFU.
- Seleção da profundidade de leitura (p. 17): para cada faixa de comprimento de onda e profundidade candidata, fração de spaxels do disco com fluxo e incerteza válidos, pesos válidos e sem a marca "DO NOT USE"; faixa "espacialmente completa" quando a fração chega a 90%; profundidade elegível quando pelo menos 90% das faixas cumprem o critério em todas as geometrias; escolhida a mais profunda elegível. Efeito mais forte perto de 2 µm, onde as reduções com todos os grupos falharam no critério e o "Group 1" preservou a banda.
- Teste de replicação entre posições de pontilhamento (p. 17): estatística q_rep; conjunto completo mantido quando q_rep ≥ 0,10; subconjuntos de pelo menos duas posições aceitos só se aumentassem q_rep e reproduzissem o padrão espacial (correlação mediana r ≥ 0,70) e a forma espectral (|r| mediano ≥ 0,90). Programa #1250 dá dois testes de deixar-um-fora; cada observação do #4023, quatro. Resultado: todos os pontilhamentos mantidos, exceto na banda de CO₂ de 2,7 µm em 153–155° W, em que D2 e D4 formaram o subconjunto. O modo isolado de 2,7 µm em 252° W e o modo de Continuum II em 254° W não passaram no critério e não foram interpretados separadamente (seus dados ficam nas decomposições de várias geometrias).
- Tabela 1 (p. 18), profundidade de leitura e pontilhamentos (92–94° W / 153–155° W / 252–254° W / 332–334° W; singleton sem suporte):
  - H₂O (2 µm), G235H/F170LP, Group 1: D1+D2 / D1–D4 / D1–D4 / D1–D4; –.
  - CO₂ (2,7 µm), G235H/F170LP, todos os grupos: D1+D2 / D2+D4 / D1–D4 / D1–D4; 252° W.
  - H₂O (3 µm), G235H/F170LP, todos os grupos: D1+D2 / D1–D4 / D1–D4 / D1–D4; –.
  - Continuum I, G395H/F290LP, todos: D1–D4 nas quatro; –.
  - Pico de Fresnel do H₂O, G395H/F290LP, todos: D1–D4 nas quatro; –.
  - Continuum II, G395H/F290LP, todos: D1–D4 nas quatro; 254° W.
  - CO₂ (4,25 µm), G395H/F290LP, todos: D1–D4 nas quatro; –.
- Geometria por spaxel (A.2, p. 18): WCS do JWST e kernels SPICE deram a escala do disco e as geometrias subobservador e subsolar; os centros previstos estavam deslocados em relação aos centroides de fluxo medidos por cerca de 2 spaxels ("O(2 spaxels)"); os discos foram recentrados no centroide; ajustes independentes do limbo recuperaram centros a cerca de 0,1 spaxel dos centroides em todos os cubos mantidos. Para cada spaxel: latitude planetocêntrica, longitude oeste, distância ao limbo, ângulos de incidência, emissão e fase.
- Calibração de refletância (A.3, p. 18–19): radiância convertida em fator de radiância I/F com a irradiância solar do Planetary Spectrum Generator (PSG; Villanueva et al. 2018), avaliada na distância heliocêntrica de Europa derivada do SPICE; o espectro do PSG foi convoluído e registrado separadamente nos segmentos NRS1 e NRS2; poderes resolventes adotados R = 4000 para G235H/F170LP e R = 3100 para G395H/F290LP (R = λ/Δλ); incertezas observacionais propagadas; espectro do PSG, registro de comprimento de onda e poderes resolventes tratados como fixos.
- Faixas analisadas (p. 18): 1,90–2,20 µm (banda de 2 µm do H₂O); 2,705–3,10 µm (asa curta da fundamental de 3 µm); 3,05–3,25 µm (pico de Fresnel); 2,89–3,05 µm e 3,76–4,00 µm (Continuum I e II).
- Retificação das bandas de CO₂ (p. 18–19): polinômio de segunda ordem C(λ) ajustado a cada spaxel em janelas de contínuo vizinhas; R_rect(λ) = R(λ)/C(λ) (Eq. A1). Banda de 2,693–2,700 µm com janelas 2,65–2,68 µm e 2,71–2,78 µm; complexo de 4,20–4,30 µm com janelas 4,19–4,20 µm, 4,30–4,375 µm e 4,39–4,46 µm.
- Forma matricial (A.4, p. 19): grade da IFU achatada em índice k = i_row·n_col + i_col (Eq. A2); matriz S ∈ R^(m×n).
- Estabilidade dos primeiros modos (p. 19): limite de perturbação de Davis–Kahan–Wedin (Apêndice B de Yoffe & Shahaf 2026); todos os primeiros modos mantidos têm max(sin Θ) < 0,9; o único limite saturado é o da banda de 2,7 µm na vista do hemisfério posterior, cujo primeiro modo não é mantido.
- Tabela 2 (p. 19), maior limite de perturbação do primeiro modo entre as vistas individuais, com 200 realizações de ruído propagado (banda; vista; σ̂⋆; δ01; δ12; ‖E‖; sin Θ; Θ em graus):
  - H₂O (2 µm); 92° W; 0,00261; 35,13333; 1,46915; 0,03637 ± 7,492 × 10⁻⁴; 0,0495; 2,84.
  - CO₂ (2,7 µm); 92° W; 5,464 × 10⁻⁴; 1,84156; 0,01501; 0,00404 ± 2,001 × 10⁻⁴; 0,5375; 32,52.
  - H₂O (3 µm); 92° W; 4,874 × 10⁻⁴; 2,64902; 0,29010; 0,00421 ± 1,487 × 10⁻⁴; 0,0290; 1,66.
  - Continuum I; 94° W; 1,212 × 10⁻⁴; 0,87744; 0,01675; 0,00121 ± 3,569 × 10⁻⁵; 0,1442; 8,29.
  - Pico de Fresnel; 94° W; 9,853 × 10⁻⁵; 1,95925; 0,03571; 0,00124 ± 2,885 × 10⁻⁵; 0,0697; 4,00.
  - Continuum II; 94° W; 2,147 × 10⁻⁴; 3,28847; 0,05243; 0,00291 ± 5,588 × 10⁻⁵; 0,1109; 6,37.
  - CO₂ (4,25 µm); 254° W; 7,334 × 10⁻⁵; 0,92550; 0,00292; 7,941 × 10⁻⁴ ± 2,075 × 10⁻⁵; 0,5435; 32,92.

### 2.4 Fatoração espectral (seção 2.2, p. 3–4; Apêndices A.4 e C)

- Todas as 2⁴ − 1 = 15 combinações das quatro geometrias: quatro vistas individuais, seis pares, quatro trios e o conjunto completo; cada combinação é uma "geometry stack" decomposta em conjunto (p. 3).
- As matrizes das geometrias incluídas são empilhadas ao longo do eixo espacial e decompostas juntas: S = U Σ Vᵀ (Eq. 1) (p. 3).
- Colunas de V: espectros principais, conjunto ortonormal de formas espectrais ordenadas pela contribuição; blocos de U: modos espaciais, como cada espectro principal se expressa nos spaxels; entradas diagonais σᵢ: amplitude de cada componente; σᵢ² é a potência espaço-espectral capturada; manter os componentes dominantes dá a melhor aproximação de posto baixo no sentido de mínimos quadrados (p. 4).
- Os componentes são determinados pelos dados sem impor modelos espectrais nem processos de superfície prescritos; formas e padrões podem mudar com as geometrias da combinação (p. 4).
- v⁽⁰⁾ e u⁽⁰⁾ (modo zero): forma espectral média da banda modulada por um fator de escala espacial. v⁽¹⁾ e u⁽¹⁾ (primeiro modo): maior mudança coerente de forma espectral na superfície observada (p. 4).
- Componentes além do zero e do primeiro: dominados por sistemáticas de subamostragem da NIRSpec-IFU (Yoffe & Shahaf 2026); excluídos. Os dois dominantes só são mantidos se estáveis sob propagação conservadora das incertezas; o primeiro componente da banda de CO₂ de 2,7 µm falha nesse critério na vista do hemisfério posterior e é excluído (p. 4).
- O modo zero contém todas as contribuições multiplicativas que escalam a banda sem mudar sua forma; a principal deve ser fotométrica (fase, incidência, emissão). Ajuste de log u⁽⁰⁾ com função linear desses parâmetros; o termo ajustado P é subtraído; resíduo u⁽⁰⁾ − P. O componente ajustado responde por 62%–93% da variância do modo zero nas bandas e combinações analisadas (p. 4).
- Modelo fotométrico (Apêndice C, p. 20): y = log u⁽⁰⁾ = Xβ + ε (Eq. C5); colunas de X: intercepto, ângulo de fase ψ, log μ₀ e log μ (μ₀ = cos i, μ = cos e); mínimos quadrados ponderados (Eq. C6) com pesos W_kk = σ_y,k⁻²; σ_y,k aproximado pela incerteza espectral integrada na banda (Eq. C7), aproximação conservadora; P = Xβ̂ e r⁽⁰⁾ = log u⁽⁰⁾ − P (Eq. C8).
- Exemplo (Figure 13, p. 20 e 23): complexo de CO₂ de 4,25 µm, geometria do hemisfério anterior; o modelo explica R² = 0,82 da variância do modo zero; o resíduo multiplicativo se concentra sobre Tara e Powys Regiones, onde a absorção realçada de CO₂ já havia sido identificada (Trumbo & Brown 2023; Villanueva et al. 2023; Yoffe & Shahaf 2026).
- Tabela 3 (p. 21): R² ± 1σ do modelo fotométrico para todas as bandas e combinações. Mínimo 0,61927 (H₂O 3 µm, 94° W); máximo 0,92682 (Continuum I, 155° W). Valores das vistas individuais no CO₂ de 4,25 µm: 94° W 0,81838; 155° W 0,78067; 254° W 0,85722; 334° W 0,75713; conjunto completo 0,68030. No CO₂ de 2,7 µm: 94° W 0,62272; 155° W 0,74132; 254° W 0,67393; 334° W 0,70510; completo 0,63703. Incertezas da ordem de 10⁻⁵ a 10⁻⁴ (desvio-padrão em realizações Monte Carlo com perturbação ε_kλ ~ N(0, σ²_S,kλ)).

### 2.5 Mapas de processos de superfície (seção 3, p. 4–5; Apêndice B)

- Comparação com mapas de terreno geológico e de albedo de Bond; referências complementares mas não independentes: os mapas geológicos identificam terrenos de morfologia distinta; o albedo de Bond traça variações contínuas do estado da superfície que atravessam e ultrapassam essas unidades (p. 4).
- Mapa geológico global de Europa (Leonard, Patthoff & Senske 2024, relatório técnico do US Geological Survey): classifica unidades por morfologia, brilho relativo, textura e relações de corte (p. 4).
- Foco em terrenos de caos: regiões em que materiais preexistentes foram fraturados em blocos irregulares. Duas unidades mantidas, as que formam as maiores estruturas coerentes na escala resolvida pela NIRSpec-IFU: caos mosqueado ("mottled chaos material", chm), de brilho em manchas em escalas de dezenas de quilômetros; e caos de baixo brilho relativo ("low-relative-brightness chaos material", chl), de brilho baixo comparativamente uniforme (p. 4–5).
- Irradiação: padrões dependem de modelo (Paranicas et al. 2009); tratada como hipótese interpretativa. Ciclo de temperatura depende de albedo e inércia térmica, "a measure of resistance to temperature changes that reflects regolith properties such as porosity and contact between grains", só parcialmente mapeada (Thelen et al. 2024; Lange et al. 2026; Howes et al. 2026) (p. 5).
- Albedo de Bond: mapa de alta resolução de Mergny et al. (2025a, Astronomy & Astrophysics 693, L21); reflete composição, escurecimento, espalhamento na escala das partículas, estrutura do regolito e alteração exógena; esta é mais evidente no posterior, onde a irradiação se associa a material hidratado com enxofre (p. 5).
- O campo de albedo se sobrepõe em parte ao chl; comparar os dois separa variabilidade associada ao caos escuro da ligada a variações amplas de estado de superfície (p. 5).
- Escala do mapa de albedo na figura: 0,22 a 0,80 (Figure 3c, p. 5).
- Contorno da lente de elétrons: envolve ≈75% do fluxo modelado de elétrons do hemisfério posterior (Yoffe et al. 2026) (Figure 3, p. 5).
- Projeção dos mapas (Apêndice B, p. 20): cada mapa global é projetado na geometria do detector (Eq. B3), convoluído com a PSF média da banda (webbpsf, nota 6) e reamostrado na grade nativa da IFU (Eq. B4); para o albedo, dá o albedo efetivo; para uma máscara binária de caos, a fração daquela unidade em cada spaxel. A Figure 12 mostra o caso do chm, com PSF de 3,5 µm (p. 22).

### 2.6 Associações dos modos espaciais (seção 4.1, p. 5–6; Apêndices D e D.1)

- Para cada banda e combinação, cada modo espacial é ajustado separadamente aos mapas projetados de albedo e caos por regressões lineares com interceptos por geometria; R² mede a fração da variância explicada por cada campo; R² parcial mede a fração da variância restante explicada por um campo depois de descontar os outros (p. 5).
- Incerteza por bootstrap pareado: em cada realização, os espectros são perturbados dentro das incertezas e blocos espaciais do tamanho da PSF efetiva são reamostrados para levar em conta correlações entre spaxels vizinhos (p. 5).
- Critérios (Apêndice D, p. 22–23): campo diretamente associado quando o intervalo bootstrap de 95% da correlação com sinal exclui zero; se nenhum, "none"; campo de maior R² é T_best; ΔR² = R²_best − R²_c (Eq. D11); se o intervalo de 95% de ΔR² exclui zero, T_c é descartado; se não, segue para a comparação por correlação parcial (Eq. D12, com pseudoinversa de Moore–Penrose); campos indistinguíveis são reportados juntos.
- Bootstrap (D.1, p. 24): N_boot = 2.000 realizações; blocos do tamanho da PSF (A_PSF = (Σ hᵢ²)⁻¹; R_block = max[√(A_PSF/π), 0,75]; B_j = max[1, round(N_j/A_PSF)], Eq. D13); perturbação S_kλ + ε_kλ, ε ~ N(0, σ²) (Eq. D14); separação |Z_Δ| = Φ⁻¹(1 − p_Δ/2), com p_Δ = min[1, 2(n_opp + 1)/(N_boot + 1)] (Eq. D15).
- |Z| mede a estabilidade da preferência entre campos concorrentes, não a significância da associação direta (p. 24–25).
- Resultado geral: o primeiro modo u⁽¹⁾ mostra as associações geograficamente mais coerentes; o modo zero corrigido (u⁽⁰⁾ − P) também pode ter associações fortes, mas variam mais entre combinações e ficam mais vezes sem resolução (p. 5–6).
- u⁽¹⁾ é mais consistentemente associado ao caos mosqueado (chm) nas bandas de CO₂; nas bandas de H₂O e contínuos, mais vezes ao albedo de Bond; a preferência pelo chm é mais robusta na banda de 2,7 µm do que na de 4,25 µm; com o anterior visto de frente, os modos do H₂O também seguem o chm, mas contrastes amplos de terreno de baixo albedo predominam nas outras vistas (p. 6).
- Espectros nos extremos de u⁽¹⁾ diferem em força e forma de absorção, mais claramente no pico de Fresnel de 3,1 µm de dois lóbulos, realçado no caos do anterior e suprimido sobre o terreno posterior de baixo albedo (p. 6).
- A absorção de CO₂ é mais localizada, com realces ocupando só partes das unidades de caos mapeadas e, em algumas regiões, passando de seus limites (p. 6).
- Tabela 4 (p. 25), u⁽¹⁾, bandas G235H (campo; maior R² direto; (ΔR²); |Z_Δ|). Formato: H₂O 2 µm | CO₂ 2,7 µm | H₂O 3 µm.
  - 92° W: chm 0,59; (0,41) 2,35σ | chm 0,67; (0,48) > 3σ | chm 0,78; (0,54) 2,75σ.
  - 153° W: A 0,86; (0,73) 2,97σ | chm/A 0,47; (0,47) 2,04σ | A 0,57; (0,35) 1,47σ.
  - 252° W: A 0,91; (0,33) > 3σ | – | A 0,59; (0,45) 2,70σ.
  - 332° W: chl/A 0,83; (0,25) 1,03σ | chl 0,26; (0,15) 1,15σ | chl 0,66; (0,17) 1,90σ.
  - 92+153° W: A 0,55; (0,39) 1,72σ | chm 0,58; (0,41) 2,88σ | chm/A 0,42; (0,09) < 1σ.
  - 92+252° W: A 0,64; (0,45) > 3σ | chm 0,59; (0,55) > 3σ | A 0,65; (0,48) 2,75σ.
  - 92+332° W: chl/A 0,68; (0,01) < 1σ | chm 0,52; (0,43) 2,81σ | chl/A 0,47; (0,19) < 1σ.
  - 153+252° W: A 0,86; (0,73) > 3σ | chm/A 0,43; (0,06) < 1σ | A 0,66; (0,60) > 3σ.
  - 153+332° W: A 0,84; (0,44) 2,81σ | chm/A 0,36; (0,14) 1,81σ | A 0,54; (0,28) 1,80σ.
  - 252+332° W: A 0,84; (0,17) > 3σ | chl 0,17; (0,08) 1,03σ | A 0,50; (0,12) 1,39σ.
  - 92+153+252° W: A 0,71; (0,65) > 3σ | chm 0,55; (0,47) > 3σ | A 0,59; (0,39) 2,61σ.
  - 92+153+332° W: A 0,72; (0,47) > 3σ | chm 0,51; (0,38) > 3σ | A 0,50; (0,34) 2,54σ.
  - 92+252+332° W: A 0,75; (0,26) > 3σ | chm 0,47; (0,41) > 3σ | A 0,53; (0,24) 2,88σ.
  - 153+252+332° W: A 0,84; (0,45) > 3σ | chm/A 0,32; (0,09) 1,73σ | A 0,56; (0,35) > 3σ.
  - 92+153+252+332° W: A 0,77; (0,46) > 3σ | chm 0,48; (0,39) > 3σ | A 0,55; (0,39) > 3σ.
- Tabela 5 (p. 25), u⁽¹⁾, bandas G395H. Formato: Continuum I | Pico de Fresnel | Continuum II | CO₂ 4,25 µm.
  - 94° W: chm 0,56; (0,40) 1,77σ | chm 0,31; (0,13) < 1σ | chm 0,49; (0,36) 1,84σ | chm 0,63; (0,48) 2,48σ.
  - 155° W: A 0,75; (0,63) 2,88σ | chm 0,72; (0,49) 1,95σ | A 0,82; (0,75) > 3σ | chm/A 0,36; (0,50) 1,53σ.
  - 254° W: A 0,81; (0,26) 1,85σ | A 0,76; (0,27) 1,92σ | – | none 0,20.
  - 334° W: chl/A 0,86; (0,20) 1,59σ | chl 0,87; (0,12) 1,58σ | chl/A 0,74; (0,35) 2,02σ | none 0,03.
  - 94+155° W: A 0,57; (0,52) 2,88σ | chm 0,49; (0,39) 2,33σ | A 0,52; (0,42) 1,86σ | chm/A 0,44; (0,24) 1,99σ.
  - 94+254° W: A 0,66; (0,33) 2,17σ | chm/A 0,38; (0,33) 2,31σ | chm 0,30; (0,01) < 1σ | chm 0,50; (0,44) 2,97σ.
  - 94+334° W: chl/A 0,76; (0,19) 1,79σ | chl 0,66; (0,19) 2,27σ | chm 0,41; (0,12) < 1σ | chm 0,16; (0,15) 1,16σ.
  - 155+254° W: A 0,73; (0,60) > 3σ | chm/A 0,46; (0,46) 2,27σ | A 0,59; (0,56) > 3σ | all 0,27.
  - 155+334° W: A 0,78; (0,41) 2,54σ | chl/A 0,53; (−0,13) < 1σ | A 0,57; (0,44) 2,61σ | none 0,08.
  - 254+334° W: A 0,82; (0,13) 1,86σ | chl/A 0,76; (0,10) < 1σ | chl/A 0,59; (0,22) 1,68σ | none 0,01.
  - 94+155+254° W: A 0,67; (0,57) > 3σ | chm/A 0,32; (0,43) > 3σ | A 0,49; (0,47) 2,41σ | chm 0,40; (0,30) 2,39σ.
  - 94+155+334° W: A 0,74; (0,44) 2,88σ | chl/A 0,46; (−0,18) 1,33σ | A 0,50; (0,42) > 3σ | chm 0,20; (0,17) 1,26σ.
  - 94+254+334° W: A 0,77; (0,19) 1,89σ | chl/A 0,57; (−0,07) < 1σ | A 0,43; (0,17) 1,38σ | chm 0,14; (0,13) 1,37σ.
  - 155+254+334° W: A 0,77; (0,38) 2,97σ | chl/A 0,58; (−0,18) 1,14σ | A 0,51; (0,39) 2,81σ | none 0,08.
  - 94+155+254+334° W: A 0,74; (0,40) > 3σ | A 0,47; (0,03) < 1σ | A 0,48; (0,40) > 3σ | chm 0,19; (0,16) 1,65σ.
- Tabelas 6 e 7 (p. 26): mesmas associações para u⁽⁰⁾ − P; muitas células "none", "all" ou com |Z| < 1σ. Exemplos: CO₂ 4,25 µm em 94° W, chm/A 0,78; (−0,06) < 1σ; em 155°, 254° e 334° W, "none" (0,34; 0,21; 0,19); H₂O 3 µm em 92° W, chm 0,75; (0,45) 1,74σ; CO₂ 2,7 µm em 92° W, chm/A 0,74; (−0,02) < 1σ; pico de Fresnel: "none" em todas as vistas individuais.
- Conferência interna: as atribuições das Tabelas 4 e 5 coincidem célula a célula com o quadro da Figure 4 ("unresolved" na figura = "all" na tabela).

### 2.7 Forma espectral entre combinações (seção 4.2, p. 6; Apêndice E)

- Cada combinação é decomposta separadamente; para comparar, a contribuição do espectro de ordem zero da decomposição conjunta das quatro geometrias, v⋆⁽⁰⁾, é projetada para fora de cada combinação (Eq. E17); decompor os resíduos dá os espectros residuais principais v⊥,i⁽⁰⁾ e seus modos espaciais u⊥,i⁽⁰⁾ (p. 6, 27).
- Distância de forma independente do sinal arbitrário do SVD: d_ij = [2(1 − |ṽᵢᵀṽⱼ|)]^(1/2) (Eq. E16); agrupamento hierárquico por ligação média para visualizar e partição por medoides (PAM; Rousseeuw & Kaufman 1987) para decidir; k = 2 a 14 avaliado pela largura média de silhueta (Rousseeuw 1987) (p. 27).
- Hipótese nula de forma única (E.1, p. 27–28): forma comum como vetor singular dominante dos 15 espectros; perturbações transportadas na esfera unitária (Pennec 2006; Eqs. E18–E19); dispersão observada (distância média entre pares, M = 15) comparada à nula (Eq. E20).
- Ilustração com o complexo de CO₂ de 4,25 µm (Figure 7) e o pico de Fresnel de 3,1 µm (Figure 8): para ambos, a hipótese de forma única é rejeitada a > 3σ; entre k = 2 a 14, k = 3 fica em primeiro nas duas bandas, mas a preferência sobre k = 2 é modesta (p. 6).
- CO₂: os três grupos separam combinações sem a vista de 254° W, combinações mistas que a contêm, e essa vista sozinha; as combinações sem 254° W mantêm um ombro de comprimento de onda curto mais forte perto de 4,23 µm; as que a contêm têm perfis residuais mais largos no lado longo, perto de 4,27 µm (p. 6). Medoides na figura: 94+155+334° W, 94+254+334° W e 254° W.
- Pico de Fresnel: grupos separam combinações só do anterior, combinações com a vista de baixo albedo de 334° W, e combinações com 254° W sem 334° W; as só do anterior têm pico de dois lóbulos mais pronunciado, associado espacialmente a Tara e Powys Regiones (p. 6). Medoides na figura: 94+155° W, 94+254+334° W e 155+254° W.
- Tabela 8 (p. 28), formas residuais depois de remover v⋆⁽⁰⁾ (banda; k adotado; H(k≠1); H(k = k_best); combinações mais distintas; d_max):
  - H₂O (2 µm); 5; > 3σ; > 3σ (vs. k = 4); 153° W – 252° W; 0,250.
  - CO₂ (2,7 µm); 3; > 3σ; 0,16σ (vs. k = 2); 153+252° W – 252+332° W; 0,457.
  - H₂O (3 µm); 2; > 3σ; > 3σ (vs. k = 3); 92° W – 92+252° W; 0,656.
  - H₂O Fresnel; 3; > 3σ; 1,06σ (vs. k = 2); 94° W – 254° W; 0,095.
  - Continuum I; 2; > 3σ; > 3σ (vs. k = 3); 94° W – 254° W; 0,211.
  - Continuum II; 2; > 3σ; > 3σ (vs. k = 3); 94° W – 334° W; 0,152.
  - CO₂ (4,25 µm); 3; > 3σ; 1,40σ (vs. k = 2); 94° W – 254° W; 0,319.
- Tabela 9 (p. 28), formas de v⁽⁰⁾ (mesmas colunas):
  - H₂O (2 µm); 2; > 3σ; > 3σ (vs. k = 3); 92° W – 252° W; 0,365.
  - CO₂ (2,7 µm); 3; > 3σ; 1,26σ (vs. k = 2); 153° W – 332° W; 0,127.
  - H₂O (3 µm); 3; > 3σ; > 3σ (vs. k = 4); 92° W – 332° W; 0,270.
  - H₂O Fresnel; 2; > 3σ; > 3σ (vs. k = 3); 94° W – 254° W; 1,267.
  - Continuum I; 2; > 3σ; > 3σ (vs. k = 4); 94° W – 254° W; 0,063.
  - Continuum II; 2; > 3σ; > 3σ (vs. k = 4); 94° W – 334° W; 0,193.
  - CO₂ (4,25 µm); 2; > 3σ; > 3σ (vs. k = 4); 94° W – 254° W; 0,312.
- Os autores interpretam as partições em três grupos (CO₂ de 4,25 µm e Fresnel) como refinamentos descritivos das divisões primárias; para o Fresnel, sugerem modulação adicional ligada ao albedo (p. 28).
- Anotações nas figuras: H(k≠1): > 3σ e H(k = 3): 1,40σ (CO₂, Figure 7c); H(k≠1): > 3σ e H(k = 3): 1,06σ (Fresnel, Figure 8c).

### 2.8 CO₂ e inércia térmica (seção 4.3, p. 6–7; Apêndice F, p. 29)

- Objetivo: ver se as assinaturas regionais de CO₂ se associam a propriedades termofísicas do regolito que não precisam seguir limites geológicos (p. 6).
- Mapa de inércia térmica de Europa de Howes et al. (2026, Monthly Notices of the Royal Astronomical Society), derivado do ajuste de um modelo termofísico às temperaturas de brilho diurnas medidas pelo Photopolarimeter-Radiometer (PPR) da sonda Galileo; inferir a inércia exige ajustar o albedo de Bond junto a medidas diurnas e noturnas, o que limita a cobertura espacial do mapa (p. 6).
- Foco na vista de 155° W, onde o mapa cobre Powys Regio e arredores, e na vista correspondente de 153° W para a banda de 2,7 µm; usado o mapa de melhor ajuste; as incertezas bootstrap quantificam incertezas espectrais e de amostragem espacial, condicionadas aos valores de inércia adotados (p. 6–7).
- Medida: profundidade de absorção do CO₂ no cubo retificado, comparada com a inércia térmica na área comum (Figure 10) (p. 7).
- Resultado, 4,25 µm (155° W): absorção mais forte permanece associada a inércia térmica mais baixa depois de descontar os dois campos de caos e o albedo (R² parcial = 0,85); maior cobertura de chm mantém associação positiva depois de descontar a inércia e os outros campos (R² parcial = 0,70); o bootstrap pareado indica "a modest preference for the thermal-inertia association", com os dois R² parciais separados por 1,57σ (p. 7).
- Resultado, 2,7 µm (153° W): absorção mais forte também acompanha inércia mais baixa e mais chm, mas qual associação prevalece fica estatisticamente sem resolução (p. 7).
- Detalhes (Apêndice F, p. 29): profundidades medidas nos espectros calibrados, filtrados pelo SVD de posto dois; mapa de inércia projetado com a PSF óptica e média por spaxel; exigência de pelo menos 80% de cobertura do mapa térmico: 31 spaxels (2,7 µm) e 29 (4,25 µm); 5.000 realizações do bootstrap pareado; áreas efetivas da PSF de 9,87 e 11,34 spaxels nativos (2,7 µm e 4,25 µm), o que dá três blocos reamostrados por realização; as áreas mantidas equivalem a 3,14 e 2,56 áreas nominais da PSF, "limiting the independent spatial information available"; incertezas condicionadas aos produtos calibrados, aos mapas adotados, à navegação, à PSF e ao modelo de erro.
- Tabela 10 (p. 29). Colunas CO₂ (2,7 µm) | CO₂ (4,25 µm):
  - Geometria: 153° W | 155° W. Spaxels mantidos: 31 | 29.
  - R² direto, chm: 0,26 | 0,29. R² direto, inércia térmica: 0,82 | 0,93.
  - R² parcial, chm: 0,56 | 0,70. R² parcial, inércia térmica: 0,32 | 0,85.
  - ΔR² (parcial térmico − parcial chm, das estimativas não arredondadas): −0,24 | +0,16.
  - |Z_Δ|: < 1σ | 1,57σ.
  - Nas estimativas pontuais, absorção mais forte acompanha menor inércia e maior cobertura de chm, nas correlações diretas e parciais.
- Escala de inércia térmica na Figure 10: contornos coloridos de cerca de 35 a 45 J m⁻² K⁻¹ s⁻¹ᐟ² (leitura da barra de cores da figura; o texto não dá valores).

### 2.9 Discussão (seção 5, p. 7–16)

Visão geral (p. 7–8):
- A variabilidade do CO₂ é mais consistentemente associada ao chm; a do gelo de água e dos contínuos, mais vezes ao albedo de Bond; a do gelo distingue o chm na vista do anterior, mas essa associação some quando vistas com terreno extenso de baixo albedo entram na decomposição conjunta (p. 7).
- u⁽¹⁾ tem associações mais fortes e estáveis do que u⁽⁰⁾ − P: os ambientes de superfície são distinguidos mais consistentemente por mudanças de forma espectral do que por mudanças na força de um perfil comum (p. 7–8).
- Depois de remover a componente comum, uma forma única compartilhada é rejeitada para todas as bandas (Table 8) (p. 8).
- Análises termofísicas independentes acham pouca correspondência sistemática entre inércia térmica e limites geológicos (Thelen et al. 2024; Howes et al. 2026; Lange et al. 2026): "geologic morphology does not uniquely determine surface state" (p. 8).

Banda de 2 µm do H₂O (5.1.1, p. 9–12):
- Associada mais ao albedo, mas ao chm na vista do anterior (p. 9).
- Banda larga e não saturada; profundidade sensível ao caminho óptico efetivo no gelo; v⁽¹⁾ capta sobretudo a profundidade (p. 9).
- Na vista posterior de menor albedo, espectros nos extremos positivo e negativo de u⁽¹⁾ têm forças relativas de absorção de cerca de 0,38 e 0,63 (Figure 5a) (p. 9).
- O espectro principal de ordem zero da vista posterior tem um ombro largo em 2,05 µm, compatível com distorção associada à irradiação (Hayes & Li 2025) (p. 9).
- No posterior, o fluxo intenso de elétrons de baixa energia deposita energia na camada rasa e pode modificar estrutura e composição do gelo (Cooper et al. 2001); distorção e alargamento semelhantes foram reproduzidos com ácido sulfúrico hidratado e sais hidratados (Carlson et al. 2005; Dalton 2007; Hayes & Li 2025) (p. 10).
- Galileo/NIMS inferiu grãos de gelo mais grossos no posterior, atribuídos ao sputtering magnetosférico (Cassidy et al. 2013); mas grãos mais grossos, sozinhos, fortaleceriam a absorção no gelo puro (Clark 1981) e não explicam o enfraquecimento observado; misturas de laboratório dão forças de banda comparáveis para combinações diferentes de tamanho de partícula, agente escurecedor e abundância (Hayes & Li 2026); análises bayesianas de transferência radiativa inferem gelo grosso em regolitos multicomponentes (Cruz-Mermy et al. 2025); conclusão: a profundidade da banda sozinha não distingue efeitos de tamanho de grão de mudanças de composição (p. 11).
- No anterior, forças relativas de cerca de 0,58 e 0,73 nos extremos de u⁽¹⁾; os espectros associados ao caos diferem em albedo só "by only several percent", têm perfis lisos sem o ombro de 2,05 µm; menos evidência de distorção por irradiação, compatível com a penetração maior e a menor deposição de energia perto da superfície dos elétrons do anterior (Paranicas et al. 2009; Nordheim et al. 2018) (p. 11).
- Textura anômala do gelo inferida em Tara e Powys Regiones (Ligier et al. 2016; Cartwright et al. 2025) e inércia térmica reduzida em Tara Regio e no lóbulo antijoviano de Powys Regio (Thelen et al. 2024; Howes et al. 2026): compatíveis com porosidade elevada, que pode modificar a absorção pelo transporte de fótons e espalhamento múltiplo (Hapke 2008) (p. 11–12).
- NaCl irradiado em Tara Regio e na parte leste de Powys Regio indica heterogeneidade composicional no caos do anterior (Trumbo et al. 2019); contribuição ao contraste de 2 µm incerta (p. 12).
- Síntese: a banda de 2 µm separa um contraste forte no posterior, compatível com misturas alteradas pela irradiação, de um contraste mais sutil no anterior, associado ao caos, que não é mais recuperado quando o terreno de baixo albedo domina (p. 12).

Banda de 3 µm do H₂O (5.1.2, p. 12):
- Associada sobretudo ao albedo, mas só fica pronunciada em combinações dominadas pelo terreno de menor albedo (p. 12).
- Fundamental quase saturada; amostra preferencialmente a camada óptica mais externa; v⁽¹⁾ modifica sobretudo o lóbulo do lado vermelho, com o núcleo quase inalterado (p. 12).
- Na vista do anterior, espectros nos dois extremos de u⁽¹⁾ se aproximam de refletância zero; na vista do posterior, onde o albedo é preferido de forma única, as forças de absorção caem cerca de 10% e 6% (Figure 5c) (p. 12).
- O espectro mais ligado a baixo albedo tem a absorção mais rasa e lóbulo vermelho quase plano entre cerca de 2,85 e 3,10 µm (p. 12).
- É a resposta ligada à temperatura mais coerente entre as bandas do gelo: modos espaciais alongados ao longo do equador; compatível com forçamento solar diurno como controle de grande escala; medidas de laboratório mostram que a fundamental varia com temperatura e fase do gelo, mas não distinguem as duas (Mastrapa et al. 2009) (p. 12).

Contínuos (5.1.3, p. 12–13):
- Dependências parecidas, mas não idênticas; única associação significativa com chm na vista do anterior, com modos centrados em Tara e Powys (p. 13).
- Continuum I tem ombro espectral estruturado; Continuum II mantém tendências mais fracas ao chm em outras combinações (p. 13).
- Na vista de 334° W, Continuum I segue mais o chl e o albedo; Continuum II se localiza mais no oeste, para as longitudes subjovianas (Figure 9c, e); nenhuma das associações é estatisticamente resolvida (p. 13).
- Separação entre espectros normalizados: perto da borda curta do Continuum I, de cerca de 0,06 para 0,39; perto da borda longa do Continuum II, de cerca de 0,13 para 0,21 (Figure 6a, c) (p. 13).
- Trabalho anterior usou o comprimento de onda do máximo de 3,6 µm como indicador de temperatura e a razão de refletâncias 3,63/2,27 µm com a profundidade da banda de 2 µm para estimar tamanho de grão (Filacchione et al. 2019) (p. 13).

Pico de Fresnel de 3,1 µm (5.1.4, p. 13):
- Comportamento mais distinto entre as bandas do gelo; traça a cristalinidade na camada óptica mais externa (Hansen & McCord 2004) (p. 13).
- Observações do JIRAM, a bordo da Juno, e do JWST mostraram que sua expressão varia muito em Europa (Filacchione et al. 2019; Cartwright et al. 2025) (p. 13).
- Reflete a competição entre recristalização térmica (ordena as moléculas numa rede cristalina) e amorfização induzida por radiação (desfaz a rede), cujas taxas dependem da temperatura e do ambiente de radiação (Mergny et al. 2025b; Moingeon et al. 2026) (p. 13).
- Enquanto as outras bandas do H₂O se fortalecem ou enfraquecem de modo parecido sobre o caos de baixa latitude do anterior e o terreno posterior de baixo albedo, a estrutura de dois lóbulos do Fresnel é realçada no primeiro e suprimida no segundo (p. 13).
- Esperado variar com a latitude (forçamento térmico diurno) e localmente com albedo e porosidade (Mergny et al. 2025b) (p. 13).
- Em combinações que cobrem sobretudo o anterior, segue o chm, com associação modesta; pode refletir cristalinidade maior em latitudes baixas e mais quentes, onde a recristalização pode superar a amorfização, com modulação local pelo albedo e textura do caos (p. 13).
- No posterior, baixo albedo e localização equatorial deveriam elevar o pico de temperatura diurna e favorecer a recristalização, fortalecendo os dois lóbulos; a supressão observada contraria o esperado só pela recristalização térmica, sugerindo influência composicional compatível com produtos radiolíticos no terreno equatorial de baixo albedo (Carlson et al. 2005; Hayes & Li 2025) (p. 13).

CO₂ (5.2, p. 13–14):
- Observações anteriores localizaram a absorção mais forte de 4,25 µm em Tara e Powys Regiones, ligando o enriquecimento ao caos, interpretado comumente como renovação relativamente recente (Trumbo & Brown 2023; Villanueva et al. 2023) (p. 13).
- Análises posteriores do JWST identificaram três máximos localizados de CO₂, todos restritos às porções do anterior de regiões de caos distintas, Tara, Powys e Annwn, com comportamento anômalo do gelo em algumas das mesmas áreas (Goldberg et al. 2025; Cartwright et al. 2025; Yoffe & Shahaf 2026) (p. 13).
- Essas observações estabelecem uma associação espacial recorrente, mas não distinguem suprimento recente de CO₂ de controles locais sobre sua retenção e expressão espectral (p. 13).
- As duas bandas de CO₂ se associam mais ao chm, sobretudo em combinações com o anterior; a de 2,7 µm preserva em grande parte esse padrão, passando ao chl ou ficando sem resolução com o albedo em vistas do lado posterior (Figure 5b); a de 4,25 µm resolve unicamente para o chm sempre que uma única associação é identificada, enfraquecendo ou ficando sem resolução nas vistas do posterior (Figure 6d) (p. 13).
- Depois de remover o espectro de referência comum, os resíduos rejeitam uma forma única de CO₂ (Figure 7) (p. 14).

CO₂ em 2,7 µm (5.2.1, p. 14):
- Feição estreita perto de 2,7 µm: modo de combinação ν₁ + ν₃ do CO₂ sólido, excitação simultânea dos estiramentos simétrico e assimétrico (He et al. 2018); perfil estreito e sensível à matriz; diagnóstico complementar à fundamental ν₃ em 4,25 µm; sensível ao estado físico do gelo de CO₂ (White et al. 2012; He et al. 2018) (p. 14).
- No anterior, u⁽¹⁾ delineia absorção realçada sobre Tara Regio e Powys Regio ocidental, ambas em terreno classificado como chm; a absorção chega a cerca de 17% e 15%, respectivamente; o máximo de Powys ocidental tem distribuição mais difusa (Figure 10a) (p. 14).
- No posterior, nenhum realce coerente; um máximo local de cerca de 14% ocorre na margem subjoviana do hemisfério anterior, dentro de Annwn Regio; restrito a parte de Annwn, não se estende pelo terreno chl mais amplo, boa parte do qual se sobrepõe à lente de irradiação de elétrons de baixa energia (Paranicas et al. 2009); como esses elétrons depositam energia sobretudo na camada rasa (Yoffe et al. 2026), o processamento poderia modificar a retenção do CO₂, seu ambiente hospedeiro ou a microfísica do regolito, enfraquecendo a absorção de 2,7 µm fora do máximo de Annwn (p. 14).
- Rótulos da Figure 10a: Powys 15,3 ± 0,7% (vista de 153° W); Tara 17,4 ± 0,6% (92° W); Annwn 14,4 ± 0,5% (332° W) (p. 14).

CO₂ em 4,25 µm (5.2.2, p. 14–15):
- O complexo ν₃ tem uma absorção larga perto de 4,25 µm e um mínimo mais estreito perto de 4,27 µm; origens físicas incertas; espectros de laboratório permitem vários ambientes hospedeiros e rotas de formação (p. 14).
- Misturas CO₂–H₂O associam 4,25 µm a moléculas de CO₂ em superfícies de poros ou fraturas, um componente intermediário perto de 4,26 µm a CO₂ segregado, e 4,27 µm a CO₂ embutido no gelo de H₂O (Schiltz et al. 2024) (p. 14).
- Irradiação de CaCO₃ por elétrons também produz e retém um dubleto parecido em 4,25–4,27 µm em condições como as de Europa (Pandya et al. 2026) (p. 14).
- Quando resolve um único campo, u⁽¹⁾ se associa ao chm (Figure 4); em combinações com o anterior, delineia absorção realçada sobre Tara Regio, Powys Regio ocidental e Annwn Regio ocidental, reproduzindo as "lentes" de CO₂ já identificadas (Yoffe & Shahaf 2026) (p. 14–15).
- Medidas diretas de profundidade de banda: máximos localizados nas três regiões, com profundidades comparáveis de cerca de 26% a 30% (Figure 10b); o máximo de Powys ocidental é mais localizado e pronunciado em 4,25 µm do que em 2,7 µm, embora centrado na mesma área (p. 15).
- Rótulos da Figure 10b: Powys 27,9 ± 0,3%; Tara 26,4 ± 0,4%; Annwn 30,1 ± 0,3% (p. 14).
- Na vista posterior de 254° W, nenhum campo mapeado tem associação estatisticamente sustentada com u⁽¹⁾; o modo residual mostra só realces fracos nos lóbulos sub e antijoviano do hemisfério observado (Figure 7d) (p. 15).
- Os espectros residuais mantêm forma larga, aproximadamente triangular, centrada perto de 4,25 µm, com a maior parte da variação perto de 4,23 e 4,27 µm; combinações com 254° W são mais largas para 4,27 µm; as sem ela mantêm ombro mais forte perto de 4,23 µm; amplitude dessa variabilidade bem menor na vista de 254° W (p. 15).
- Componente larga de 4,25 µm compatível com CO₂ em superfícies de poros ou fraturas; a variação no lado vermelho, 4,26–4,27 µm, pode refletir CO₂ segregado ou embutido no H₂O (Schiltz et al. 2024); cálculos de química quântica mostram que moléculas de CO₂ em sítios diferentes de adsorção no gelo amorfo têm frequências ν₃ diferentes, base molecular para o alargamento (Bulik et al. 2026) (p. 15).
- O ombro de 4,23 µm fica do lado azul desses componentes de laboratório e permanece espectralmente não resolvido; é mais forte nas mesmas combinações em que u⁽¹⁾ se associa ao chm, mas a correspondência não identifica seu portador; carbonatos irradiados são análogo alternativo, mas a evolução com a temperatura de seu componente de 4,27 µm não reproduz a forma recuperada (Pandya et al. 2026) (p. 15).

Restrições conjuntas das duas bandas de CO₂ (5.3, p. 15–16):
- Interpretação parcimoniosa: absorção realçada no caos e atenuada onde ele se sobrepõe à lente de bombardeio de elétrons de baixa energia do posterior (p. 15).
- A preferência pelo chm é mais robusta em 2,7 µm do que em 4,25 µm (Figure 4); mas em 4,25 µm a absorção realçada se estende por toda Tara Regio, enquanto em Powys a absorção comparável se concentra no lóbulo antijoviano e talvez passe dos limites do caos mapeado (Figure 10b), sugerindo controles locais adicionais de retenção e expressão espectral (p. 15).
- Restrições termofísicas independentes indicam baixa inércia térmica em Tara e Powys ocidental, compatível com regolito comparativamente poroso em regiões de absorção realçada de CO₂ (Thelen et al. 2024; Howes et al. 2026) (p. 15).
- A associação regional da absorção de 4,25 µm com baixa inércia térmica reforça um papel da estrutura do regolito na retenção e expressão do CO₂; laboratório: gelo de água poroso retém CO₂ por adsorção em superfícies internas e aprisionamento em poros (Gálvez et al. 2008; Schiltz et al. 2024); o CO₂ também pode se difundir e se agrupar em superfícies de gelo (He et al. 2017); mais área interna acessível acomoda mais CO₂ adsorvido no caminho óptico; ambientes variados de adsorção alargam o perfil (Gálvez et al. 2008; Bulik et al. 2026) (p. 15).
- Profundidades máximas comparáveis de cada banda de CO₂ em terrenos de caos morfologicamente distintos podem refletir limites semelhantes de retenção ou de força de absorção; nesse cenário, profundidade e forma refletem abundância e microfísica do regolito na camada opticamente ativa (a camada amostrada pela luz refletida), sem restringir de modo único o inventário mais profundo nem o mecanismo de reposição (p. 15).
- Superfície porosa também poderia amplificar a assinatura de NaCl no caos do anterior (Trumbo et al. 2019): inércia térmica reduzida pode elevar picos de temperatura diurnos e favorecer perda preferencial de H₂O; sublimação e sputtering podem concentrar sais residuais; sublimação de gelo com NaCl pode produzir crosta de sal porosa e opticamente dominante (Zolotov & Shock 2001; Ottersberg et al. 2025); segregação térmica pode aumentar a fração não gelada por sublimação preferencial, deixando resíduos escuros (Sorli et al. 2026) (p. 15).
- No posterior, o caos se sobrepõe ao terreno de baixo albedo e à lente de irradiação e mostra a absorção de CO₂ mais fraca entre as regiões associadas a caos; boa parte da energia dos elétrons é depositada em profundidades comparáveis às amostradas nesses comprimentos de onda (Yoffe et al. 2026), o que faz da irradiação possível contribuinte; compatível com depleção de CO₂ na camada óptica, sem restringir de modo único o inventário em profundidade; o contraste mais fraco e a forma mais larga no vermelho indicam ambientes de CO₂ diferentes dos do caos do anterior; implantação de enxofre e química radiolítica são outro meio de modificar esses ambientes (Carlson et al. 2005; Hayes & Li 2025) (p. 15–16).

### 2.10 Conclusão (seção 6, p. 16)

- Sete bandas espectrais em observações JWST/NIRSpec-IFU em quatro geometrias; a decomposição identifica variabilidade em força e forma espectral e mapeia sua distribuição sem prescrever perfil espectral (p. 16).
- CO₂: associação mais consistente com o chm no anterior, mas a absorção realçada ocupa só partes das unidades mapeadas e passa de seus limites (Figure 10) (p. 16).
- Bandas do gelo e contínuos distinguem o chm mais facilmente quando o terreno posterior de baixo albedo está fora da vista; quando ele entra, a variabilidade associada ao albedo pode esconder assinaturas locais de textura do gelo potencialmente relevantes para a retenção de CO₂ em Powys ocidental e Annwn (p. 16).
- As associações recuperadas sobre o caos do anterior não se estendem uniformemente por Europa; o padrão dominante depende da banda e das regiões amostradas (p. 16).
- Associações favorecem o chm nas duas bandas de CO₂, de modo mais robusto em 2,7 µm (Figure 4; Tables 4 e 5) (p. 16).
- Em Powys Regio e arredores, a absorção realçada de 4,25 µm parece mais fortemente associada a regiões de baixa inércia térmica do que à cobertura de chm (Table 10); em 2,7 µm, nem inércia nem chm tem associação adicional claramente resolvida (p. 16).
- A associação regional com a inércia térmica em 4,25 µm apoia um papel das propriedades microfísicas do regolito na retenção e expressão espectral do CO₂; restrições termofísicas em Tara, Powys ocidental e Annwn são compatíveis com regolito comparativamente poroso (Thelen et al. 2024; Lange et al. 2026; Howes et al. 2026) (p. 16).
- Superfícies internas de poros podem acomodar CO₂ adsorvido, potencialmente fortalecendo a absorção sem enriquecimento proporcional do material de base; sítios heterogêneos de adsorção alargam o perfil, compatível com a feição larga e aproximadamente triangular em v⁽¹⁾ realçada no caos do anterior em 4,25 µm (p. 16).
- Absorção mais fraca onde o caos se sobrepõe à lente de irradiação do posterior pode refletir depleção de CO₂ ou mudanças no material hospedeiro, com implantação de enxofre e química radiolítica (p. 16).
- "The association with chaos terrain alone cannot distinguish enhanced subsurface supply from surface conditions that favor CO2 retention or strengthen its absorption" (p. 16).
- Próximos passos: medidas termofísicas adicionais, caracterização experimental dos espectros do gelo de água e modelagem da retenção de voláteis e das feições espectrais resultantes; a Europa Clipper, com imagens do Europa Imaging System (EIS; Turtle et al. 2024), espectroscopia do Mapping Imaging Spectrometer for Europa (MISE; Blaney et al. 2024) e temperaturas do Europa Thermal Emission Imaging System (E-THEMIS; Christensen et al. 2024), vai testar essas relações em escalas espaciais mais finas (p. 16).

### 2.11 Agradecimentos (p. 16)

- Agradecem a Caroline Haslebacher e Tom Nordheim por discussões, a Sarah Howes por fornecer os mapas de inércia térmica, e "the referees, whose comments strengthened the clarity and impact of this work"; G.Y. agradece a Yohai Kaspi; parte do trabalho foi feita no JPL, Caltech, sob contrato com a NASA; "©2026. All rights reserved." (ver alerta 9.2).

---

## 3. Citações possíveis (originais em inglês, com página; atribuir a "os autores")

1. "Europa's icy surface provides a potential record of exchange with its underlying ocean." (p. 1)
2. "Interpreting this record requires distinguishing subsurface supply from the effects of irradiation and local surface conditions." (p. 1)
3. "However, inferring surface composition from these spectra alone is inherently non-unique." (p. 1)
4. "Different combinations of surface properties can produce similar spectral features, while a single process can affect several bands in different ways." (p. 1)
5. "[...] an ice-covered moon of Jupiter whose subsurface ocean makes it one of the most compelling candidate habitats beyond Earth" (p. 1)
6. "[...] whether these spectral associations reflect subsurface supply or local conditions governing volatile retention and spectral expression remains uncertain." (p. 2)
7. "This is consistent with porous ice providing more surface area for adsorption." (p. 1)
8. "Together, our results suggest that CO2 band strengths and shapes reflect both abundance and regolith microphysics, limiting their interpretation as unique indicators of subsurface supply." (p. 1)
9. "These observations establish a recurring spatial association, but do not distinguish recent CO2 supply from local controls on its retention and spectral expression." (p. 13)
10. "The association with chaos terrain alone cannot distinguish enhanced subsurface supply from surface conditions that favor CO2 retention or strengthen its absorption." (p. 16)
11. "The effects of these retention and modification mechanisms must first be distinguished from those of endogenous supply before surface observations can inform estimates of the composition and extent of subsurface reservoirs." (p. 16)
12. "[...] geologic morphology does not uniquely determine surface state." (p. 8)
13. "This evidence implies that the measured band depth alone cannot distinguish grain-size effects from compositional changes." (p. 11)
14. "A parsimonious interpretation of the two CO2 bands is that absorption is enhanced in chaos terrain and attenuated where it overlaps the trailing-hemisphere lens of low-energy electron bombardment." (p. 15)
15. "The paired bootstrap procedure indicates a modest preference for the thermal-inertia association [...]" (p. 7)
16. "[...] the associations recovered over leading-hemisphere chaos do not extend uniformly across Europa [...]" (p. 16)
17. "[...] the surface environments are more consistently distinguished by changes in spectral shape than by changes in the overall strength of a shared profile." (p. 7–8)
18. "[...] will test these relationships at finer spatial scales and help establish which surface signatures preserve information about their subsurface sources." (p. 16, sobre a Europa Clipper)
19. "Its geologically young surface may preserve material exchanged with the underlying ocean, thereby providing an indirect record of the ocean's composition and potential habitability" (p. 1)

---

## 4. Ressalvas e limitações declaradas pela fonte

- Estágio: preprint no arXiv, sem revista indicada; a ficha manda tratar como ainda sem revisão por pares conhecida. O texto agradece a "referees" (p. 16), o que sugere que passou ou passa por avaliação, mas a fonte não diz onde nem com que resultado. Não dizer "publicado" nem "aceito"; não adivinhar a revista.
- Inferir composição a partir do espectro é intrinsecamente não único; combinações diferentes de propriedades podem dar feições parecidas (p. 1).
- Nem o NaCl nem o CO₂ identificam de modo único sua origem (p. 2).
- Só os dois primeiros componentes da SVD são usados; os demais são dominados por sistemáticas de subamostragem da IFU (p. 4). O primeiro componente da banda de 2,7 µm na vista posterior falha no critério de estabilidade e é excluído (p. 4, 19). Modos isolados de 2,7 µm em 252° W e Continuum II em 254° W não são interpretados separadamente (p. 17).
- Os componentes recuperados dependem das geometrias incluídas na combinação (p. 4).
- O modelo fotométrico do modo zero é empírico; a aproximação da incerteza é conservadora e serve só para precisão relativa (p. 20).
- Mapas geológicos e de albedo são complementares mas não independentes; a estrutura espacial compartilhada exige comparação controlada (p. 4).
- Irradiação: padrões dependem de modelo; tratada só como hipótese interpretativa. Inércia térmica: mapeada só parcialmente (p. 5).
- A análise da inércia térmica cobre só uma vista (155° W; 153° W na banda de 2,7 µm), 29 e 31 spaxels, o equivalente a 2,56 e 3,14 áreas da PSF, o que "limits the independent spatial information available"; incertezas condicionadas ao mapa de melhor ajuste, aos mapas adotados, à navegação, à PSF e ao modelo de erro (p. 6–7, 29).
- A preferência pela inércia térmica sobre o caos em 4,25 µm é "modest": 1,57σ; em 2,7 µm, sem resolução (< 1σ), e a estimativa pontual do R² parcial favorece o chm (0,56 contra 0,32) (p. 7, 29).
- |Z| mede a estabilidade da preferência entre campos, não a significância da associação direta (p. 24–25).
- Preferência de k = 3 sobre k = 2 é modesta (1,40σ no CO₂, 1,06σ no Fresnel); as partições em três grupos são "refinamentos descritivos" (p. 6, 28).
- Origens físicas dos componentes de 4,25 e 4,27 µm são incertas; laboratório permite vários ambientes hospedeiros (p. 14). O ombro de 4,23 µm é espectralmente não resolvido e seu portador não é identificado (p. 15).
- A contribuição do NaCl ao contraste da banda de 2 µm é incerta (p. 12).
- Profundidade da banda de 2 µm não distingue tamanho de grão de composição (p. 11).
- Medidas de laboratório da banda de 3 µm não distinguem temperatura de fase do gelo (p. 12).
- Contínuos: nenhuma das associações na vista de 334° W é estatisticamente resolvida; as bandas não identificam de modo único as propriedades responsáveis (p. 13).
- Profundidades e formas do CO₂ não restringem de modo único o inventário profundo nem o mecanismo de reposição; a depleção no posterior não restringe o inventário em profundidade (p. 15).
- Associação com o caos, sozinha, não distingue suprimento do subsolo de condições de superfície que favorecem a retenção ou fortalecem a absorção (p. 16).
- Redução: correções de franjas puladas; sem subtração de fundo (não havia exposições de céu vazio); centros de disco corrigidos em cerca de 2 spaxels; espectro solar do PSG, registro de comprimento de onda e poderes resolventes tratados como fixos (p. 17–18).
- A vista de 38° W foi excluída da análise principal (p. 2).
- Medidas termofísicas, laboratório e modelagem adicionais, e a Europa Clipper, são necessários para separar as contribuições (p. 16).

---

## 5. Mapa de contexto

Antecedentes citados pela fonte (autor e ano conforme a lista de referências, p. 30–31):
- Oceano e habitabilidade: Chyba & Phillips 2002 (Origins of Life and Evolution of the Biosphere 32, 47); Pappalardo & Barr 2004 (Geophysical Research Letters 31); Becker et al. 2024 (Space Science Reviews 220, 49).
- Teoria de refletância: Hapke 2008 (Icarus 195, 918); Hapke 2012 (livro, Cambridge University Press); Hansen & McCord 2004 (JGR Planets 109); Stephan et al. 2021 (Minerals 11, 1328); Clark 1981 (JGR Solid Earth 86, 3087).
- Irradiação e posterior: Paranicas et al. 2009 (no livro "Europa", 529); Nordheim, Hand & Paranicas 2018 (Nature Astronomy 2, 673); Cooper et al. 2001 (Icarus 149, 133); Carlson et al. 2005 (Icarus 177, 461); Hayes & Li 2025 (Icarus 434, 116543) e 2026 (Icarus 117320); Dalton 2007 (Geophysical Research Letters 34); Cassidy et al. 2013 (Planetary and Space Science 77, 64); Yoffe et al. 2026 (ApJ Supplement 284, 80), fonte do contorno de 75% do fluxo de elétrons; Pavlov et al. 2024 (Astrobiology 24, 698); Yoffe et al. 2025 (Astrobiology).
- Geologia: Leonard, Patthoff & Senske 2024 (mapa geológico global, USGS); Nimmo & Manga 2009 (livro "Europa", 381).
- Composição: Trumbo, Brown & Hand 2019 (Science Advances 5, eaaw7123), NaCl; Trumbo & Brown 2023 (Science 381, 1308) e Villanueva et al. 2023 (Science 381, 1305), CO₂ concentrado em Tara Regio com o JWST; Goldberg et al. 2025 (resumo de congresso, "Investigating the Origin and State of Europa's CO2 with Global Observations from JWST", Copernicus Meetings); Cartwright et al. 2025 (arXiv:2504.05283); Wu et al. 2024 (The Planetary Science Journal 5, 220); Ligier et al. 2016 (The Astronomical Journal 151, 163).
- Método: Yoffe & Shahaf 2026 (The Astrophysical Journal 1001, 4), fatoração espectral de que este trabalho parte; Rousseeuw & Kaufman 1987 (PAM); Rousseeuw 1987 (silhueta); Pennec 2006.
- Albedo e temperatura: Mergny et al. 2025a (A&A 693, L21), mapa de albedo de Bond; Mergny, Schmidt & Keil 2025b (Icarus 116700), cristalinidade; Moingeon et al. 2026 (Icarus 116995); Filacchione et al. 2019 (Icarus 328, 1), JIRAM/Juno; Mastrapa et al. 2009 (ApJ 701, 1347).
- Inércia térmica: Thelen et al. 2024 (Planetary Science Journal 5, 56); Lange et al. 2026 (arXiv:2604.14374); Howes et al. 2026 (MNRAS, stag1507), mapa usado aqui; Sorli et al. 2026 (JGR Planets 131, e2025JE009408).
- Laboratório de CO₂: He et al. 2017 (ApJ 837, 65) e 2018 (ApJ 869, 41); White, Mastrapa & Sandford 2012 (Icarus 221, 1032); Gálvez et al. 2008 (Icarus 197, 599); Schiltz et al. 2024 (A&A 688, A155); Bulik et al. 2026 (arXiv:2605.13308); Pandya, Chandra & Brown 2026 (The Planetary Science Journal 7, 93).
- Sais: Zolotov & Shock 2001 (JGR Planets 106, 32815); Ottersberg et al. 2025 (Icarus 439, 116590).
- Redução: King et al. 2023 (Research Notes of the AAS 7, 223); Rauscher 2024 (PASP 136, 015001); Villanueva et al. 2018 (JQSRT 217, 86), PSG.
- Europa Clipper: Turtle et al. 2024 (EIS); Blaney et al. 2024 (MISE); Christensen et al. 2024 (E-THEMIS), todos em Space Science Reviews 220.

Estado da área (FONTE): o JWST mostrou CO₂ concentrado em Tara Regio (2023) e depois três máximos, em Tara, Powys e Annwn; a ligação com o caos foi lida como sinal de renovação recente e possível origem interna do carbono, mas a fonte diz que essa associação, sozinha, não separa suprimento de retenção.

Coerência com edições anteriores do Space Today (somente leitura):
- Edição de 9/12/2026, matéria sobre o artigo de Goldberg, Trumbo, Davis, Brown e Loeffler (aceito pela The Planetary Science Journal): mapa global do CO₂ pelo NIRSpec; Tara Regio (centrada perto de 75° W), Powys Regio (145° W), Annwn Regio (perto do ponto subjoviano) e Dyfed; usou também uma geometria centrada em 38° W. O artigo de hoje cita esse trabalho como resumo de congresso (Goldberg et al. 2025). Usar os mesmos nomes de regiões; os números de profundidade de hoje (Figure 10) são de outra medida (absorção relativa máxima por spaxel) e não se comparam diretamente com as áreas de banda daquele artigo; atribuir cada número ao seu artigo.
- Edição de 10/12/2026, Europa Clipper: chegada a Júpiter (entrada em órbita) prevista para abril de 2030; lançamento em 14 de outubro de 2024.

Implicações e próximos passos (FONTE, p. 16): separar retenção e modificação de suprimento endógeno antes de usar a superfície para estimar composição e extensão de reservatórios subsuperficiais; mais medidas termofísicas, laboratório e modelagem; Europa Clipper (EIS, MISE, E-THEMIS) em escalas mais finas.

---

## 6. Lacunas para o leitor leigo

- Europa (CONTEXTO): uma das quatro grandes luas de Júpiter descobertas por Galileu Galilei em janeiro de 1610; diâmetro de cerca de 3.120 km, pouco menor que a Lua; gira em sincronia com a órbita (cerca de 3,55 dias), sempre com a mesma face voltada para Júpiter. Sob a crosta de gelo há um oceano de água salgada, inferido sobretudo pelo campo magnético induzido medido pela sonda Galileo. Espessura da crosta: estimativas variam de poucos quilômetros a dezenas de quilômetros (valor exato não confirmado). FONTE: oceano subsuperficial torna Europa "um dos candidatos mais atraentes a hábitat fora da Terra" (p. 1).
- Hemisférios anterior e posterior (FONTE + CONTEXTO): FONTE, p. 2: o anterior olha para a frente na órbita, o posterior para trás; o posterior recebe preferencialmente o plasma da magnetosfera de Júpiter. CONTEXTO: o campo magnético de Júpiter gira com o planeta em cerca de 10 horas, muito mais depressa que Europa completa a órbita (cerca de 85 horas), então o plasma alcança a lua por trás e atinge a face posterior. Longitudes: o anterior é centrado em 90° W, o posterior em 270° W, a face subjoviana em 0° W e a antijoviana em 180° W (convenção usada pela fonte e pela edição de 9/12).
- Espectro de refletância e infravermelho próximo (CONTEXTO + FONTE): a luz do Sol refletida pela superfície é decomposta por comprimento de onda; cada material absorve certas faixas e deixa "vales" no espectro. O infravermelho próximo, aqui de cerca de 1,7 a 4,5 µm (FONTE, Figure 1), é invisível ao olho; o micrômetro é a milésima parte do milímetro. A refletância (I/F) é a razão entre a luz refletida e a que chega (FONTE, p. 18).
- Banda de absorção (CONTEXTO): faixa de comprimento de onda em que as moléculas absorvem energia ao vibrar; profundidade e forma dependem de quanto material há, mas também do caminho que a luz percorre dentro do gelo (tamanho de grão, porosidade, mistura). FONTE: absorção e espalhamento interagem de forma não linear (p. 1).
- Bandas do gelo de água (FONTE): 2 µm (larga, não saturada, sensível ao caminho óptico, p. 9); 3 µm (fundamental quase saturada, amostra a camada mais externa, p. 12); pico de Fresnel em 3,1 µm (traça a cristalinidade da camada mais externa, p. 13). CONTEXTO: o pico de Fresnel é um pico de reflexão que aparece junto à forte absorção de 3 µm, porque ali o índice de refração do gelo muda muito; é mais nítido no gelo cristalino.
- Gelo cristalino e amorfo (FONTE + CONTEXTO): FONTE, p. 13: a recristalização térmica ordena as moléculas numa rede; a amorfização induzida por radiação desfaz a rede; o saldo depende da temperatura e da radiação. CONTEXTO: no gelo amorfo, as moléculas ficam desordenadas como num vidro; no cristalino, em rede regular.
- CO₂ e suas bandas (FONTE): 2,7 µm é o modo de combinação ν₁ + ν₃ do CO₂ sólido (estiramentos simétrico e assimétrico ao mesmo tempo); 4,25 µm é a fundamental ν₃ (estiramento assimétrico), com um mínimo estreito em 4,27 µm (p. 14). Em laboratório, 4,25 µm se liga a CO₂ em superfícies de poros e fraturas; 4,26 µm, a CO₂ segregado; 4,27 µm, a CO₂ embutido no gelo (Schiltz et al. 2024) (p. 14). CONTEXTO: o CO₂ puro é volátil nas temperaturas da superfície de Europa e não deveria durar muito tempo exposto sem estar preso a outro material (formulação qualitativa; tempo de vida não confirmado).
- CO₂ adsorvido (FONTE + CONTEXTO): FONTE: o gelo poroso retém CO₂ por adsorção em superfícies internas e aprisionamento em poros (p. 15). CONTEXTO: adsorção é a fixação de moléculas na superfície de um sólido (com "d"), diferente de absorção, que é a entrada no volume; é o princípio do carvão ativado dos filtros, que tem enorme área interna.
- Terreno de caos (FONTE + CONTEXTO): FONTE: regiões onde o gelo preexistente foi quebrado em blocos irregulares cercados por material perturbado (p. 2, 4); unidades "mosqueado" (chm, brilho em manchas em dezenas de km) e "de baixo brilho relativo" (chl, brilho baixo e uniforme) (p. 4–5). CONTEXTO: a sonda Galileo fotografou exemplos como Conamara Chaos; parecem gelo marinho que rachou, se deslocou e congelou de novo. Os nomes das regiões (Tara, Powys, Annwn, Dyfed) vêm de lugares da mitologia celta, convenção da nomenclatura de Europa (Annwn é o "outro mundo" galês; Powys e Dyfed, antigos reinos galeses; Tara, a colina dos reis irlandeses).
- Albedo de Bond (FONTE + CONTEXTO): FONTE, p. 2, 5: fração da energia solar incidente refletida; menor nos terrenos de baixa latitude do posterior; mapa com valores de 0,22 a 0,80. CONTEXTO: soma toda a luz refletida, em todos os comprimentos de onda e direções; um albedo de 0,8 significa que 80% da energia volta ao espaço.
- Inércia térmica (FONTE + CONTEXTO): FONTE, p. 5: "medida da resistência a mudanças de temperatura que reflete propriedades do regolito como porosidade e contato entre grãos". CONTEXTO: material fofo e poroso (areia fina, neve recém-caída) esquenta e esfria depressa (baixa inércia); material compacto (rocha, gelo maciço) guarda calor (alta). Unidade: J m⁻² K⁻¹ s⁻¹ᐟ². Gelo de água compacto a cerca de 100 K tem inércia da ordem de 2.000 nessas unidades (ordem de grandeza; valor aproximado), contra os cerca de 35 a 45 dos contornos da Figure 10 (FONTE, leitura da figura).
- Regolito (FONTE): o material solto da superfície (p. 1); aqui, grãos de gelo misturados a outros compostos. CONTEXTO: na Lua é poeira de rocha; em Europa, sobretudo gelo granular.
- Irradiação e radiólise (FONTE + CONTEXTO): FONTE: elétrons de baixa energia depositam energia perto da superfície numa "lente" de baixas latitudes no posterior (p. 2); enxofre implantado e química radiolítica formam material hidratado com enxofre (p. 2, 16). CONTEXTO: radiólise é a quebra de moléculas por radiação; o enxofre vem em boa parte de Io, lua vulcânica cujo material ionizado preenche a magnetosfera de Júpiter.
- Sputtering (CONTEXTO): arrancamento de átomos e moléculas da superfície pelo impacto de partículas energéticas.
- JWST e NIRSpec (FONTE + CONTEXTO): FONTE: espectrógrafo de campo integral (IFU) do NIRSpec, um espectro por "spaxel" (p. 2); grades G235H/F170LP e G395H/F290LP (p. 2); dois detectores, NRS1 e NRS2, com uma lacuna entre eles (Figure 1). CONTEXTO: o Webb foi lançado em 25 de dezembro de 2021; o NIRSpec foi fornecido pela Agência Espacial Europeia; a IFU fatia um campo de 3 × 3 segundos de arco em pixels de 0,1 segundo; vista da Terra, Europa tem cerca de um segundo de arco, o que dá um disco de cerca de dez spaxels de diâmetro e algumas dezenas de spaxels no total (estimativa da redação; as figuras 2, 12 e 13 mostram discos dessa ordem). Resolução nominal das grades H da ordem de 2.700 (valor aproximado); a fonte adota R = 4000 e 3100 na calibração (p. 18).
- Espectroscopia de campo integral (CONTEXTO): em vez de uma fenda, o instrumento registra ao mesmo tempo o espectro de cada ponto do campo; o resultado é um "cubo" com duas dimensões de imagem e uma de comprimento de onda.
- Decomposição em valores singulares, SVD (FONTE + CONTEXTO): FONTE: S = U Σ Vᵀ; V traz formas espectrais ortonormais ordenadas pela contribuição; U, mapas de como cada forma aparece; Σ, amplitudes (p. 3–4). Modo zero = forma média modulada pelo brilho; modo um = maior mudança coerente de forma (p. 4). CONTEXTO: é a matemática por trás da análise de componentes principais (PCA); em vez de testar modelos de materiais prontos, deixa os próprios dados dizerem quais padrões explicam a maior parte da variação.
- R², R² parcial e confusão entre mapas (FONTE + CONTEXTO): FONTE: R² é a fração da variância do modo explicada por um mapa; o R² parcial mede o que um mapa explica depois de descontar os outros (p. 5). CONTEXTO: R² = 1 é ajuste perfeito, 0 é nenhuma relação; o parcial resolve o problema de dois mapas que se parecem (como o caos escuro e o albedo baixo).
- Bootstrap e "sigma" (FONTE + CONTEXTO): FONTE: perturbar os espectros dentro das incertezas e reamostrar blocos do tamanho da PSF, milhares de vezes (2.000 ou 5.000), para ver se uma preferência se mantém (p. 24, 29). CONTEXTO: 1σ, 2σ, 3σ são graus de confiança ligados à curva normal; 1,57σ corresponde a uma chance de cerca de 12% de o resultado sair por acaso em teste bicaudal (cálculo da redação a partir da curva normal; usar com cuidado ou não usar); em física, 3σ costuma ser o limiar de "evidência".
- PSF (CONTEXTO): função de espalhamento de ponto, o borrão com que o telescópio registra um ponto de luz; define a menor escala que se separa no mapa.
- Galileo, NIMS e PPR (FONTE + CONTEXTO): FONTE: o mapa de inércia térmica vem do Photopolarimeter-Radiometer (PPR) da Galileo (p. 6); NIMS inferiu grãos mais grossos no posterior (p. 10–11). CONTEXTO: a sonda Galileo orbitou Júpiter de dezembro de 1995 a setembro de 2003.
- Juno/JIRAM (FONTE + CONTEXTO): FONTE: JIRAM a bordo da Juno observou o pico de Fresnel em Europa (p. 13). CONTEXTO: a Juno chegou a Júpiter em julho de 2016 e fez um sobrevoo próximo de Europa em setembro de 2022.
- Temperatura da superfície (CONTEXTO, aproximado): de cerca de 50 K perto dos polos a cerca de 130 K no equador ao meio-dia (valores aproximados; não usar como números exatos sem fonte).
- Europa Clipper e JUICE (FONTE + CONTEXTO): FONTE: EIS, MISE e E-THEMIS (p. 16). CONTEXTO: lançamento em 14 de outubro de 2024 e chegada prevista em abril de 2030 (edição de 10/12/2026). A missão JUICE, da ESA, lançada em abril de 2023, deve chegar a Júpiter em 2031 e fazer dois sobrevoos de Europa (datas exatas dos sobrevoos não confirmadas).
- NaCl irradiado (FONTE + CONTEXTO): FONTE: assinatura em Tara Regio e no leste de Powys (Trumbo et al. 2019) (p. 12). CONTEXTO: o estudo de 2019 usou o Telescópio Espacial Hubble, com uma absorção no visível perto de 450 nm causada por defeitos na rede do sal irradiado.

---

## 7. Analogias e cenas de abertura

Analogias:
1. Pegada na neve: a profundidade de uma pegada depende do peso de quem passou, mas também de a neve estar fofa ou compactada. A profundidade de uma banda de CO₂ depende de quanto CO₂ há e também de o regolito ser poroso, com muita área interna para o gás se prender (FONTE, p. 15–16: "abundance and regolith microphysics").
2. Esponja e carvão ativado: um bloco de gelo maciço e um punhado de neve fofa com a mesma massa oferecem áreas de superfície muito diferentes; como o carvão ativado de um filtro, que prende moléculas na enorme área de seus poros, o gelo poroso pode segurar mais CO₂ adsorvido na camada que a luz atravessa, sem que haja mais CO₂ no material como um todo (FONTE, p. 16).
3. Areia e rocha ao sol: na praia, a areia fina queima os pés ao meio-dia e esfria logo ao anoitecer; a pedra demora a esquentar e guarda o calor. Esse é o sentido da inércia térmica baixa (material fofo) e alta (compacto). Em Powys, onde a absorção de CO₂ é forte, a superfície se comporta como a areia (FONTE, p. 6–7, 15).
4. Sorvete e afogamentos (correlação parcial): vendas de sorvete e afogamentos sobem juntos no verão porque ambos dependem do calor; o R² parcial é a conta que tira o "verão" da comparação. Aqui, caos escuro e albedo baixo se parecem nos mapas, e o método desconta um para ver o que sobra do outro (FONTE, p. 5).
5. Ciclista ultrapassado pelo vento (hemisfério posterior): Europa é como um ciclista lento numa pista circular onde um vento gira mais depressa; as costas levam o impacto. O "vento" é o plasma da magnetosfera de Júpiter, que gira em cerca de 10 horas, enquanto Europa leva cerca de 85 horas por volta (CONTEXTO; FONTE, p. 2, para o bombardeio do posterior).

Cenas de abertura:
1. Um borrão de um segundo de arco: o Webb aponta para um ponto de luz menor que a cabeça de um alfinete vista do outro lado de um estádio (comparação a conferir antes de usar) e devolve, para cada uma das algumas dezenas de pixels do disco, um espectro inteiro; dois cientistas tentam ler, nesse mosaico de quadradinhos, se a mancha de gás carbônico de Tara veio do oceano ou é efeito da textura do gelo.
2. Annwn sob Júpiter: na margem subjoviana do hemisfério anterior, onde está Annwn Regio, Júpiter fica quase parado no céu (Europa tem rotação sincronizada), um disco mais de 20 vezes mais largo que a Lua cheia vista da Terra (cálculo da redação: diâmetro de Júpiter de cerca de 140 mil km a cerca de 670 mil km de distância, cerca de 12 graus; conferir antes de usar). Ali o Webb mediu a absorção de CO₂ mais funda do estudo, 30,1% em 4,25 µm.
3. A mancha na vidraça: quem vê uma mancha numa janela quer saber se ela está do lado de dentro ou de fora. O CO₂ concentrado no caos de Europa foi lido como sinal do oceano, "de dentro"; o novo estudo mostra que parte do sinal pode depender do "vidro", a porosidade do gelo da superfície.

---

## 8. Inventário visual (13 figuras; tabelas não entram)

1. Figure 1 (p. 3) — fig01. "Figure 1. Normalized, disk-integrated reflectance spectra of Europa obtained with JWST/NIRSpec G235H/F170LP and G395H/F290LP at four observing geometries. The inset shows the 3.0–4.45 µm region independently peak-normalized. Gray shaded intervals indicate the regions analyzed, while the orange intervals mark the wavelength gaps between the NRS1 and NRS2 detectors: (a) the 2 µm H2O band, (b) the 2.7 µm CO2 feature, (c) the 3 µm H2O band, (d) broadband continuum feature I (Continuum I), (e) the 3.1 µm H2O Fresnel peak, (f) broadband continuum feature II (Continuum II), and (g) the 4.25 µm CO2 absorption complex. Labels above the panel identify the molecular bands and continuum regions."
2. Figure 2 (p. 4) — fig02. "Figure 2. Illustration of the spatial–spectral decomposition applied to each spectral band. (a) The IFU data cube is represented as a spaxel-by-wavelength matrix, S, with mapped chaos units shown for spatial context (E. J. Leonard et al. 2024). (b) Singular value decomposition, S = UΣV⊤, separates the dominant variability into spatial modes, u(i), and corresponding principal spectra, v(i), with the diagonal singular values, Σii, setting the contribution of each component to S. (c) Example reconstructed spectra at surface locations A and B, obtained from the weighted sum of the retained components, Σi u(i) Σii v(i)."
3. Figure 3 (p. 5) — fig03. "Figure 3. Surface-process maps used in this study. Panels (a) and (b) show the mottled-chaos (chm) and low-relative-brightness chaos (chl) units, respectively, from the global geologic map. Panel (c) shows the Bond-albedo field. The geologic masks identify morphologically defined chaos terrains independently of the JWST spectra, whereas Bond albedo traces continuous variations in surface state. The orange contour encloses ≈75% of the modeled trailing-hemisphere electron flux (G. Yoffe et al. 2026)."
4. Figure 4 (p. 7) — fig04. "Figure 4. Surface associations of dominant spectral variability across observing geometries. For each of seven spectral bands, cells show the surface-field assignment of the first spatial mode, u(1), obtained from the corresponding geometry stack. Columns represent the four individual observing geometries, six pairs, four triples, and the complete four-geometry stack; black dots above the matrix indicate the geometries included in each decomposition. Cell colors distinguish mottled chaos material (chm), low-relative-brightness chaos material (chl), and Bond albedo (A). Gray cells indicate statistically unresolved alternatives or no retained association (none); dashes indicate excluded cases. Multiple-field assignments represent unresolved alternatives. Colored dots within cells indicate the paired-bootstrap separation significance, |Z∆|, between competing surface-field assignments."
5. Figure 5 (p. 8) — fig05. "Figure 5. Spectral shapes and surface associations for the G235H/F170LP bands: (a) 2 µm H2O, (b) 2.7 µm CO2, and (c) 3 µm H2O. Each row connects the recovered spectral variability (left) to the observed spectral contrast (middle) and its spatial distribution (right). For each band, the upper and lower rows show the geometry stacks with the strongest controlled association with a chaos unit and Bond albedo (or another chaos unit), respectively. Left: principal spectra v(0) and v(1), compared with those selected for the alternative association ("opp."). Curves are rescaled for presentation; the ordinates indicate their respective extrema, with black and gray squares identifying the corresponding spectra. Middle: spectra sampled at the positive and negative extrema of the first spatial mode, u(1). Blue and red squares identify the spectra corresponding to the left and right ordinates, respectively. Uncertainties are shown but are generally smaller than the plotted line widths. Right: measured spaxel values of u(1) overlaid on the corresponding surface field. Green outlines mark the sampled spaxels; labels give the sub-observer west longitude, and color scales indicate u(1). White and black contours enclose regions with mean Bond albedo below 0.45 and ≈75% of the modeled trailing-hemisphere electron flux, respectively."
6. Figure 6 (p. 9) — fig06. "Figure 6. Spectral shapes and surface associations of Europa's first spatial mode, u(1), for the G395H/F290LP bands: (a) Continuum I, (b) the 3.1 µm H2O Fresnel peak, (c) Continuum II, and (d) the 4.25 µm CO2 absorption complex. The layout follows Figure 5."
7. Figure 7 (p. 10) — fig07. "Figure 7. Residual spectral shapes of the 4.25 µm CO2 absorption complex across geometry stacks. A common reference spectrum, v⋆(0), derived from the joint four-geometry decomposition, is projected out of each stack and recomputed in each bootstrap realization. (a) Average-linkage hierarchy of the mean-centered, unit-normalized residual spectra, using the spectral-shape distance. Colored labels identify the silhouette-optimal k = 3 PAM partition; dashed lines mark its division in the hierarchy. (b) Leading residual spectra, v⊥,i(0), recovered after removal of the common reference and colored by cluster, with medoids identified in the legend and departures from each medoid shown below. Shaded regions contain 80% of the morphological variance; the common reference, v⋆(0), is shown in gray. Spectra are normalized and sign-aligned for comparison. (c) Mean silhouette width for each number of clusters, k. Diamonds mark observed values. Gray violins show paired IFU-error bootstrap distributions, with black circles marking their medians and bars spanning the 16th–84th percentiles. Annotations give the significance of rejecting a common shape, H(k ≠ 1), and the preference for the selected number of clusters over the next-best alternative. (d) The two individual geometries with the greatest residual-shape separation. Left: the leading residual spectrum of geometry i, v⊥,i(0) (black), the common reference, v⋆(0) (gray), and the residual spectrum of the other geometry, v⊥,j(0) (pink). Middle: spectra sampled at the extrema of the spatial mode, u⊥,i(0). Right: maps of u⊥,i(0), with sampled spaxels outlined in green. Surface fields provide spatial context. White and black contours enclose regions with mean Bond albedo below 0.45 and ≈75% of the modeled trailing-hemisphere electron flux, respectively."
8. Figure 8 (p. 11) — fig08. "Figure 8. Dominant residual spectral morphology of the 3.1 µm H2O Fresnel peak across the 15 geometry stacks, presented as in Figure 7. Panels (a)–(c) compare the leading residual spectra after removal of the common four-geometry spectrum, v⋆(0), and show the silhouette-optimal k = 3 partition. Panel (d) compares the spectral and spatial modes of the two individual geometries with the largest residual-shape separation."
9. Figure 9 (p. 12) — fig09. "Figure 9. Spectral and spatial expression of the first spatial mode, u(1), in the ∼334°W sub-Jovian view, illustrating the spatial expression of the water-ice and continuum bands. Panels show (a) the 2 µm H2O band, (b) the 3 µm H2O band, (c) Continuum I, (d) the 3.1 µm Fresnel peak, and (e) Continuum II. The left panels show endmember spectra sampled at the positive and negative extrema of u(1); the right panels show the corresponding projected spaxel values of u(1), overlaid on the corresponding chaos or Bond-albedo field. The white and black contours enclose regions with a mean Bond albedo below 0.45 and ≈75% of the modeled trailing-hemisphere electron flux, respectively."
10. Figure 10 (p. 14) — fig10. "Figure 10. Relative CO2 absorption at (a) 2.7 and (b) 4.25 µm. Orange shading gives the maximum measured absorption in individual spaxels, projected onto Europa and overlaid on Bond albedo (gray) and the chm and chl chaos units (light and dark green, respectively). Labels give the maximum measured absorption within each localized region and its propagated uncertainty. The white and black contours enclose regions with a mean Bond albedo below 0.45 and ≈75% of the modeled trailing-hemisphere electron flux, respectively. Colored contours mark smoothed best-fit thermal-inertia levels for Galileo/Photopolarimeter-Radiometer (PPR) measurements (S. E. Howes et al. 2026)."
11. Figure 11 (p. 19) — fig11. "Figure 11. PSG solar spectral irradiance at Europa's mean heliocentric distance, convolved with the effective NIRSpec line-spread functions derived from the leading-hemisphere observation. We adopt R = 4000 for G235H/F170LP and R = 3100 for G395H/F290LP. The dashed red line marks the transition between gratings, and the orange intervals denote the NRS1–NRS2 detector gaps."
12. Figure 12 (p. 22) — fig12. "Figure 12. Projection of the mottled-chaos material mask, chm, into the four NIRSpec viewing geometries used in this work. Panels (a)–(d) show the high-resolution binary mask projected onto Europa's visible disk (M[Πg(ĩ, j̃)]) for sub-observer longitudes of 94° W, 155° W, 254° W, and 334° W, respectively. Panels (e)–(h) show the corresponding projections convolved with a 3.5 µm PSF, Mg,b(ĩ, j̃). Panels (i)–(l) show these maps after averaging onto the native IFU grid. The resulting values, pg,b,k, represent the fractional chm contribution to each spaxel after PSF convolution and spaxel averaging."
13. Figure 13 (p. 23) — fig13. "Figure 13. Empirical photometric correction of the zeroth spatial mode for the ∼4.25 µm CO2 absorption complex in the leading-hemisphere geometry. Panels (a) and (b) show the observed u(0) map and the fitted geometry-dependent component, exp(P), respectively, normalized to unity. Panel (c) shows the residual multiplicative structure, exp[log u(0) − P], after masking limb spaxels not fully contained within the projected disk. Panel (d) shows the corresponding σ0 v(0) spectrum in I/F units, scaled consistently with the normalized maps. Panel (e) gives the fitted phase-angle, log µ0, and log µ coefficients with their 1σ uncertainties; the corresponding R2 is shown above."

Imagem do post (Quantifying.png): recorte da figura dos mapas de absorção de CO₂ (quatro vistas); não usar, conforme a ficha.

---

## 9. Alertas para a redação (inconsistências e cuidados)

9.1. Datas. O arXiv registra o envio em 9 de dezembro de 2026 (selo lateral do PDF também diz "9 Dec 2026"), mas o cabeçalho do PDF diz "Draft version December 11, 2026". Provavelmente a data de compilação do PDF pelo arXiv (o modelo AASTeX imprime a data do dia em que o arquivo é gerado); não é contradição de conteúdo. Usar 9 de dezembro como data de depósito.

9.2. Revisão por pares e direitos. Os agradecimentos citam "the referees, whose comments strengthened the clarity and impact of this work" e terminam com "©2026. All rights reserved." O registro do arXiv não indica revista e dá licença CC BY 4.0. Na matéria: preprint no arXiv, sem revista indicada e sem revisão por pares conhecida (ficha); não especular sobre aceite. A licença das figuras é a da versão do arXiv (CC BY 4.0).

9.3. "Mais forte" no resumo, "modesta" no corpo. O resumo diz que a feição de CO₂ "shows a stronger association with regions of low thermal inertia than with chaos terrain"; o corpo qualifica: só no complexo de 4,25 µm, só na vista de 155° W (Powys e arredores), 29 spaxels, separação de 1,57σ, "modest preference". Em 2,7 µm o resultado é inconclusivo (< 1σ), e a estimativa pontual favorece o caos (R² parcial 0,56 contra 0,32). Título e linha fina não podem transformar isso em prova; e não podem dizer que o CO₂ vem do oceano nem que não vem (ficha).

9.4. Rótulos de longitude da Figure 10b. Os painéis do complexo de 4,25 µm (dados da grade G395H, vistas de 94°, 155°, 254° e 334° W no texto) estão rotulados com as longitudes da G235H (153°, 92°, 332° e 252° W). Diferença de 1° a 2°, sem efeito no conteúdo; na legenda própria, falar em "quatro vistas" sem repetir essas longitudes como se fossem as da banda.

9.5. Quais observações. A fonte não diz que usa "os conjuntos de Trumbo & Brown (2023) e Villanueva et al. (2023)"; diz que usa os programas #1250 (P.I. G. Villanueva; vista anterior em G235H, 23/11/2022), #4023 e #9230 (P.I. S. Trumbo). CONTEXTO não confirmado aqui: os dois artigos de 2023 na Science analisaram dados do programa #1250. Na matéria, descrever os programas como a fonte faz.

9.6. Quem achou Annwn. Na introdução (p. 2), a frase sobre máximos em Tara, Powys e Annwn cita juntos Trumbo & Brown 2023, Villanueva et al. 2023, Goldberg et al. 2025 e Yoffe & Shahaf 2026; na seção 5.2 (p. 13), a fonte é mais precisa: os trabalhos de 2023 localizaram a absorção mais forte em Tara e Powys; os três máximos (incluindo Annwn) vêm de análises posteriores (Goldberg et al. 2025; Cartwright et al. 2025; Yoffe & Shahaf 2026). Seguir a versão da p. 13. Coerente com a edição de 9/12 (Tara em 2023; Powys como associação tentativa; Annwn depois).

9.7. Números de hoje e de 9/12. As profundidades da Figure 10 (15,3%, 17,4%, 14,4% em 2,7 µm; 27,9%, 26,4%, 30,1% em 4,25 µm) são absorção relativa máxima por spaxel neste artigo; a matéria de 9/12 trazia profundidades e áreas de banda medidas de outro modo por Goldberg et al. Não comparar diretamente; atribuir cada número ao seu artigo.

9.8. Hemisférios das regiões. A fonte diz que os três máximos estão nas porções do hemisfério anterior de Tara, Powys e Annwn; Powys fica para o lado antijoviano (o máximo está no "lóbulo antijoviano" de Powys, p. 15) e o de Annwn na "margem subjoviana do hemisfério anterior" (p. 14). Não chamar Annwn de região do hemisfério posterior.

9.9. Variação das forças de absorção na banda de 3 µm. O texto dá quedas de "cerca de 10% e 6%" (p. 12); a leitura dos eixos da Figure 5c dá algo como 9% e 7%. Diferença de arredondamento; usar os números do texto, com "cerca de".

9.10. Autoria e falas. Dois autores: escrever "escrevem os autores", não atribuir falas a um só. Não há comunicado de imprensa nem entrevista; todas as aspas vêm do artigo.
