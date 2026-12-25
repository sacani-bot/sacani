# Dossiê — convecção oblíqua contra turbilhões baroclínicos nos oceanos das luas geladas

Fonte primária: Yaoxuan Zeng e Malte F. Jansen, "Competition between slantwise convection and baroclinic eddies in icy moon oceans: the role of ice shell thickness gradients", preprint arXiv:2612.31828v1 [astro-ph.EP], enviado em 19 de dezembro de 2026 (01:37:32 UTC), 29 páginas, 10 figuras, 3 tabelas. Cabeçalho de todas as páginas: "manuscript submitted to JGR: Planets". Estágio: submetido ao Journal of Geophysical Research: Planets, sem revisão por pares concluída (não escrever "publicado" nem "aceito"). Licença da versão do arXiv: CC BY 4.0. DOI do arXiv: 10.48550/arXiv.2612.31828. Pauta: post do Astrobiology.com de 23 de dezembro de 2026, assinado por Keith Cowing, que reproduz o resumo do arXiv, os autores e o histórico de envio.

Natureza do trabalho: teoria (lei de escala) e simulação numérica. Nenhuma medição nova. Ninguém observou as correntes desses oceanos. Verbos adequados: "preveem", "estimam", "sugerem", "o modelo indica".

Convenção deste dossiê: "p. N" é a página do PDF (numeração impressa no rodapé, de 1 a 29). Contas marcadas "pelas contas do dossiê" não estão no artigo; se forem usadas, entram como "pelas contas da reportagem".

---

## 1. Fato central

Em um preprint submetido ao Journal of Geophysical Research: Planets e posto no arXiv em 19 de dezembro de 2026, Yaoxuan Zeng e Malte F. Jansen, do Departamento de Ciências Geofísicas da Universidade de Chicago (Zeng está hoje no MIT, segundo o artigo), deduzem e testam em simulações globais de um oceano com parâmetros "amplamente representativos de Europa" uma lei de escala que diz qual de dois processos domina o transporte de calor nos oceanos sob o gelo das luas geladas: a convecção oblíqua, movida pelo calor do fundo, que leva calor aos polos e favorece gelo polar mais fino, ou os turbilhões baroclínicos, movidos pela diferença de espessura do gelo, que levam calor ao equador e tendem a aplainar essa diferença. A conclusão é que em Encélado e Titã os turbilhões dominariam, de modo que o oceano, sozinho, dificilmente mantém o gelo mais fino nos polos inferido para essas luas; em Europa e Ganimedes o limiar seria de apenas cerca de 10 a 20 metros e 2 a 8 metros de diferença de espessura entre equador e polo, e o regime real é incerto porque essa diferença não é conhecida. Importa porque a forma da casca de gelo, que pode ser medida de fora por sondas, vira uma janela para a circulação de oceanos que não podem ser observados diretamente e que estão entre os principais alvos da busca por vida fora da Terra.

---

## 2. Inventário de dados (na ordem do artigo)

### 2.1 Primeira página (p. 1)

- Título: "Competition between slantwise convection and baroclinic eddies in icy moon oceans: the role of ice shell thickness gradients".
- Autores: Yaoxuan Zeng (1) e Malte F. Jansen (1). Dois autores.
- Afiliação 1: Department of the Geophysical Sciences, The University of Chicago, Chicago, IL 60637, EUA.
- Autor correspondente: Yaoxuan Zeng. Endereço atual: Department of Earth, Atmospheric and Planetary Sciences, Massachusetts Institute of Technology, Cambridge, MA 02139, EUA. (O PDF traz o e-mail; não reproduzir.) O PDF não informa cargo nem formação de ninguém.
- Carimbo lateral: "arXiv:2612.31828v1 [astro-ph.EP] 19 Dec 2026".
- Key Points (três):
  1. "Competition between slantwise convection and baroclinic eddies in ocean heat transport is studied under icy-moon-relevant conditions".
  2. "Ocean heat transport smooths ice shell topography if baroclinic eddies dominate but favors poleward-thinning ice if convection dominates".
  3. "Ocean heat transport alone is unlikely to maintain the present-day ice shell topography on Enceladus and Titan".

### 2.2 Resumo e resumo em linguagem simples (p. 2)

- Dois processos principais estudados por modelos anteriores: convecção oblíqua (slantwise convection), movida pelo aquecimento do fundo, e turbilhões baroclínicos (baroclinic eddies), movidos por gradientes de flutuação na superfície do oceano.
- Os dois podem transportar calor em sentidos meridionais (norte–sul) opostos, afetando congelamento e derretimento e, portanto, a geometria da casca de gelo.
- As variações de espessura da casca, por sua vez, movem a circulação, porque criam gradientes de flutuação na superfície por meio da dependência do ponto de congelamento com a pressão.
- Quando o gradiente meridional de espessura é grande ou o aquecimento do fundo é fraco, dominam os turbilhões baroclínicos, que tendem a reduzir o contraste de espessura; quando o gradiente é pequeno ou o aquecimento é forte, domina a convecção oblíqua, que favorece gelo polar mais fino.
- Os autores deduzem uma lei de escala para o contraste crítico de espessura entre equador e polo e a testam com simulações numéricas globais.
- Encélado e Titã: os turbilhões dominariam; o transporte de calor oceânico sozinho provavelmente não mantém a geometria atual inferida para a casca.
- Europa e Ganimedes (contrastes mal conhecidos): contrastes críticos "of order 10 m" e "several meters", respectivamente. Contrastes maiores seriam reduzidos pelo oceano, a menos que sustentados por outros processos, "such as tidal dissipation within the ice shell" (exemplo, não lista fechada).
- Resumo em linguagem simples (Plain Language Summary): "slantwise convection driven by seafloor heating and baroclinic eddies generated by surface density differences"; "Ice shell geometry may therefore reveal the circulation of these hidden oceans"; usa "theory and global ocean simulations"; com contraste grande ou aquecimento fraco, dominam os turbilhões e tendem a reduzir o contraste; com contraste pequeno ou aquecimento forte, domina a convecção oblíqua, que leva calor aos polos e favorece gelo polar mais fino; Encélado e Titã "are likely in the former regime"; limiares "about ten meters on Europa and several meters on Ganymede".

### 2.3 Introdução (seção 1, p. 2–4)

- As missões Galileo e Cassini revelaram, nas últimas décadas, oceanos subterrâneos em várias luas geladas de planetas gigantes (Iess et al., 2012; Khurana et al., 1998; Kivelson et al., 2002; McKinnon, 2015; Neubauer, 1998; Thomas et al., 2016; Zimmer et al., 2000) (p. 2).
- Em Encélado e Europa, o oceano estaria em contato com o interior rochoso, onde interações água–rocha podem fornecer energia química para vida microbiana (Hsu et al., 2015; McKay et al., 2008; Moran et al., 2008; Sekine et al., 2015; Waite et al., 2017; Weber et al., 2023; Zolotov & Shock, 2001). Essas luas são "prime targets in the search for life beyond Earth" (p. 2).
- Estudar esses oceanos é difícil: estão sob cascas de gelo espessas, o que torna a observação direta inviável (p. 2).
- Primeiro grupo de estudos: oceanos como sistemas de convecção em rotação (Amit et al., 2020; Bire et al., 2022; Cabanes et al., 2024; Gastine & Favier, 2025; Kvorka & Čadek, 2022; Lemasquerier et al., 2023; Soderlund, 2019; Terra-Nova et al., 2026), com convecção movida pelo calor do núcleo e pelo resfriamento na interface gelo–oceano. Com forte controle da rotação, a convecção se organiza em colunas alinhadas com o eixo de rotação. Dentro do cilindro tangente ("a virtual cylinder parallel to the rotation axis and tangent to the solid core"), os movimentos convectivos se alinham ao eixo de rotação: é a convecção oblíqua. Fora do cilindro tangente, a convecção toma a forma de rolos equatoriais (Ashkenazy & Tziperman, 2021; Bire et al., 2022) (p. 3).
- Segundo grupo: oceanos como sistemas baroclínicos, "similar to Earth's atmosphere" (Kang, 2022; Kang & Zhang, 2026; Zhang et al., 2024, 2026). Circulação movida por gradientes de flutuação na superfície causados pela variação do ponto de congelamento com a espessura do gelo; alguns incluem variações de salinidade por congelamento e derretimento desiguais. O gradiente meridional de flutuação move turbilhões baroclínicos, que transportam flutuação principalmente ao longo de isopicnais (superfícies de densidade constante). Nesse quadro, a energia que sustenta a circulação vem da mistura vertical num oceano estavelmente estratificado, movida por marés e librações, cuja intensidade é mal conhecida (Jansen et al., 2023) (p. 3).
- Estudos com aquecimento do fundo e gradientes de flutuação juntos: Kang, 2023; Kang et al., 2022; Kvorka & Čadek, 2024; Zeng & Jansen, 2024. Exploraram regimes diferentes e previram padrões de circulação e transporte de calor substancialmente diferentes (p. 3).
- A convecção oblíqua leva calor preferencialmente para os polos; os turbilhões baroclínicos levam calor a favor do gradiente de temperatura (do quente para o frio), que em Encélado aponta para o equador (p. 3).
- A espessura da casca evolui por fluxo do gelo e por congelamento e derretimento na interface gelo–oceano; estes dependem do balanço local de calor: perda condutiva para o espaço, aquecimento de maré no núcleo sólido e na casca, e redistribuição de calor pelo oceano (Kang et al., 2022) (p. 3).
- Encélado: medidas de forma, gravidade e libração da Cassini indicam casca não uniforme (Iess et al., 2014; Nimmo et al., 2011; Tajeddine et al., 2017; Thomas et al., 2016). Supondo compensação isostática de Airy (a topografia de grande comprimento de onda compensada por deflexões da interface gelo–oceano), a casca polar é mais fina que a equatorial. Contrastes representativos entre equador e polo: cerca de 15 a 25 km (Beuthe et al., 2016; Čadek et al., 2016; Hemingway & Mittal, 2019) (p. 3).
- Titã: gravidade e topografia medidas pela Cassini indicam topografia de grande comprimento de onda fortemente compensada; lida como compensação de Airy, implica variações de espessura "of order 10 km" (Lefèvre et al., 2014; Nimmo & Bills, 2010; Soderlund et al., 2020) (p. 3).
- Alternativa: a topografia pode ser compensada por variações laterais de densidade dentro da casca, compensação de Pratt (Hemingway & Mittal, 2019, para Encélado; Čadek et al., 2021, para Titã); nesse caso a topografia pode não produzir gradiente de ponto de congelamento na interface gelo–oceano (p. 3).
- Europa: vínculos observacionais mais fracos. Com perfis de limbo da Galileo e vínculos do campo de gravidade, Nimmo et al. (2007) inferiram limite superior de aproximadamente 7 km para variações laterais de espessura de grande comprimento de onda, supondo isostasia de Airy e casca condutiva com fluxo de calor basal uniforme (p. 3–4).
- Estudos anteriores sobre a competição entre turbilhões e convecção: Callies & Ferrari, 2018a; Jeffery & Wingate, 2009; Kang, 2023; Kvorka & Čadek, 2024; Stone, 1966, 1971; Wang et al., 2026 (p. 4).
- Kang (2023): investigou para onde os turbilhões e a convecção levam o calor do fundo até a interface. Água sob gelo mais grosso tende a ser mais fria e densa, afunda e preenche o fundo, criando uma camada estratificada sob o gelo mais fino. Quando as isopicnais que partem da interface sob o gelo fino não chegam ao fundo, o calor do fundo é desviado pelos turbilhões para as regiões de gelo grosso; com mais aquecimento, as isopicnais ficam mais íngremes e chegam ao fundo, permitindo que parte do calor alcance as regiões de gelo fino. Wang et al. (2026) estenderam essa transição com simulações locais que resolvem melhor a convecção (p. 4).
- Argumento dos autores: essa transição não indica necessariamente mudança do mecanismo dominante; mesmo com isopicnais tocando o fundo, os turbilhões podem sustentar o fluxo de flutuação para cima e uma estratificação estável, suprimindo a convecção. Proposta: a transição ocorre quando os turbilhões já não conseguem sustentar o fluxo de flutuação para cima fornecido pelo aquecimento do fundo (p. 4).
- Estrutura: seção 2 teoria; 3 simulações; 4 aplicação às luas; 5 comparação com estudos anteriores; 6 discussão; 7 conclusões (p. 4).

### 2.4 Teoria (seção 2, p. 4–8)

- Força dos turbilhões ligada às variações de espessura: casca não uniforme produz variações de pressão na interface, que mudam o ponto de congelamento local e geram gradiente meridional de flutuação. A convecção oblíqua depende do fluxo de flutuação no fundo. Expectativa: convecção domina com aquecimento forte e gradiente fraco, e vice-versa (p. 4).
- Partida: regime dominado por turbilhões, oceano estavelmente estratificado, turbilhões levando todo o fluxo de flutuação do fundo até a superfície; transporte aproximadamente adiabático, ao longo das isopicnais, representado por uma função de corrente dos turbilhões ψe (Vallis, 2017) (p. 4).
- Equação 1: B_r,BC = −ψe ∂_y b; B_y,BC = ψe ∂_r b, com b a flutuação, ∂_y ≡ (1/r)(∂/∂θ), r o raio, θ a latitude, BC = turbilhões baroclínicos (p. 4).
- Equação 2: |ψe| ∼ Ve De (Ve, escala de velocidade dos turbilhões; De, deslocamento vertical característico das isopicnais) (McDougall & McIntosh, 2001) (p. 5).
- Equação 3: |B_r,BC| ∼ Ve³ Lβ⁻¹ (equilíbrio estatístico: taxa de cascata de energia igual à conversão baroclínica; Held & Larichev, 1996) (p. 5).
- Equação 4: Lβ ∼ |B_r,BC|^(1/5) β^(−3/5), escala horizontal dos turbilhões limitada pelo efeito β (Vallis & Maltrud, 1993); β ∼ 2Ω/R (gradiente meridional da vorticidade planetária; Ω, taxa de rotação; R, raio) (p. 5).
- Equação 5: Ve ∼ |B_r,BC|^(2/5) β^(−1/5) (p. 5).
- De ∼ |s| Lβ, com s ≡ −∂_y b / ∂_r b (inclinação das isopicnais). Quando |s|Lβ ≳ D (D, profundidade do oceano), a profundidade finita limita o deslocamento vertical e o fluxo vertical máximo dos turbilhões ocorre perto de |s|Lβ ∼ D (p. 5).
- Equação 6: B_r,BC,max ∼ (D|∂_y b|)^(5/3) β^(−1/3), quando |s|Lβ ∼ D (p. 5).
- Se B_r,BC,max < B_bot (fluxo de flutuação imposto no fundo), os turbilhões não dão conta e a convecção oblíqua precisa contribuir (Fig. 1). A escala não vale no regime da convecção, mas prevê a quebra do regime dos turbilhões (p. 5).
- Equação 7: |s| ≃ k_s |B_bot|^(2/5) β^(4/5) |∂_y b|^(−1); De ≃ k_D |B_bot|^(3/5) β^(1/5) |∂_y b|^(−1), com k_s e k_D prefatores adimensionais (p. 5).
- A inclinação cresce com mais aquecimento no fundo ou com gradiente meridional mais fraco (controlado pelo gradiente de espessura do gelo) (p. 5–7).
- k_D ≈ 5,1, obtido do deslocamento vertical RMS (raiz do valor quadrático médio) nas simulações dominadas por turbilhões de Kang (2023) (Fig. 2; Apêndice B) (p. 7).
- Suposição: deslocamento pico a pico ≈ 3 vezes o RMS; transição quando De ≃ D/3 (p. 7).
- Equação 8: |∂_y b|_c ≃ 3 k_D B_bot^(3/5) β^(1/5) D^(−1) (p. 7).
- Contraste de flutuação na superfície vindo só do ponto de congelamento: Δb_s = g α_T ΔT_f (p. 7).
- Equação 9: |ΔT_f| = k_p |Δp| = k_p ρ_i g |ΔH_ice|, com k_p = 7,61 × 10⁻⁸ K Pa⁻¹ (dependência do ponto de congelamento com a pressão) e ρ_i = 917 kg m⁻³ (densidade do gelo). |∂_y b| ∼ Δb_s/(πR/2); β ∼ 2Ω/R (p. 7).
- Equação 10: ΔH_ice,c ≃ (3k_D π/2) B_bot^(3/5) k_b^(−1) (2Ω)^(1/5) R^(4/5) D^(−1), com k_b ≡ k_p ρ_i α_T g² (contraste de flutuação por unidade de contraste de espessura) e B_bot = Q_bot g α_T/(ρ_w c_pw) (Q_bot, fluxo de calor no fundo; g, gravidade; α_T, expansividade térmica; ρ_w, densidade da água; c_pw, calor específico da água) (p. 7).
- Equação 11 (a lei de escala explícita): ΔH_ice,c ≃ (3k_D π/2)(k_p ρ_i)^(−1) α_T^(−2/5) (Q_bot/(ρ_w c_pw))^(3/5) (2Ω)^(1/5) R^(4/5) g^(−7/5) D^(−1) (p. 7).
- Turbilhões dominam para contrastes maiores que ΔH_ice,c; abaixo dele a convecção oblíqua se torna essencial (p. 7).
- Equação 12 (luas de densidade parecida, g ∝ R): ΔH_ice,c ∝ Q_bot^(3/5) α_T^(−2/5) (2Ω)^(1/5) R^(−3/5) D^(−1) (p. 7).
- Para um contraste fixo, os turbilhões dominam mais facilmente em luas com aquecimento mais fraco, expansividade térmica maior, rotação mais lenta, raio maior ou oceano mais fundo (p. 7). Coerente com Kang (2022, Equação 31), que tratou de outro cenário: sem aquecimento no fundo, circulação mantida por difusão vertical, competição entre transporte por turbilhões e aquecimento de maré desigual na casca (p. 7–8).

### 2.5 Simulações: configuração (seção 3.1, p. 8–9)

- Modelo: MITgcm (Massachusetts Institute of Technology General Circulation Model). Equações não hidrostáticas para fluido de Boussinesq numa casca esférica 3-D em rotação, com todos os termos de esfericidade e todas as componentes da força de Coriolis (Adcroft et al., 2018) (p. 8).
- Propriedades do oceano: ρ_w = 1000 kg m⁻³; c_pw = 4000 J kg⁻¹ K⁻¹; α_T = 3 × 10⁻⁴ K⁻¹ (p. 8).
- Rotação: Ω = 2,1 × 10⁻⁵ s⁻¹ (p. 8).
- Raios: fundo r_bot = 1431 km; superfície do oceano r_surf = 1551 km; profundidade do oceano 120 km (p. 8).
- Gravidade: 1,3 m s⁻² na superfície, com variação com a profundidade incluída (Fig. 3a; Apêndice B de Zeng & Jansen, 2021). Na figura, cerca de 1,31 m s⁻² a 1.550 km e cerca de 1,43 m s⁻² a 1.430 km (leitura do gráfico) (p. 8–9).
- Fluxo de calor no fundo: varia no espaço, com pico nos polos, seguindo o padrão da dissipação de maré (Beuthe, 2013; Choblet et al., 2017), média global de 0,2 W m⁻² (Fig. 3b). Na figura, de cerca de 0,16 W m⁻² no equador a cerca de 0,26 W m⁻² nas latitudes mais altas (leitura do gráfico) (p. 8–9).
- "These parameters are broadly representative of Europa (Table 1)" (p. 8).
- Com esses valores, a Equação 11 dá ΔH_ice,c ≈ 25 m: inclinação de gelo muito pequena, de efeito topográfico direto desprezível e pequena demais para a grade vertical. Por isso o topo do modelo é plano e a variação de espessura entra só pela distribuição prescrita do ponto de congelamento (p. 8).
- Casos: ΔH_ice = 0; 1,5; 15; 50 e 150 m, correspondentes a ΔT_f = 0; 1,4 × 10⁻⁴; 1,4 × 10⁻³; 4,7 × 10⁻³ e 1,4 × 10⁻² K (p. 8).
- Equação 13: temperatura de superfície restaurada para T_s(θ) = T_0 − ΔT_f (cos²θ − 1/2), com velocidade de pistão w_T = 9 × 10⁻³ m s⁻¹ e T_0 = −3,94 °C (ponto de congelamento de referência) (Fig. 3c). A temperatura real nas células de superfície desvia de T_s por menos de 10⁻⁵ K (p. 8–9). Na Fig. 3c (caso de 150 m), o ponto de congelamento vai de cerca de −0,0073 K no equador a cerca de +0,0073 K perto dos polos, relativo a −3,94 °C (leitura do gráfico): mais baixo sob o gelo equatorial, mais grosso.
- Resolução vertical: 900 m junto à interface gelo–oceano, cerca de 6 km no interior, cerca de 3 km junto ao fundo (p. 9).
- Resolução horizontal: 0,25°, para resolver os turbilhões que contêm energia, de escala estimada em cerca de 99 km (cerca de 3,8° de latitude a meia profundidade; Apêndice B) (p. 9).
- Domínio meridional: de 85,5° S a 85,5° N (evita singularidades nos polos). Domínio zonal: setor de 15° com condições periódicas, ou seja, simetria suposta de 24 vezes; quantidades integradas multiplicadas para os 360° (p. 9).
- Difusividades de fundo: horizontal κ_h = 4 × 10⁻³ m² s⁻¹; vertical κ_r = 5 × 10⁻⁴ m² s⁻¹. Viscosidades (ν_h, ν_r) dez vezes as difusividades, para estabilidade numérica. Viscosidade de Smagorinsky para amortecer ruído de grade (p. 9).
- Convecção oblíqua: ocorre em escalas pequenas demais para essas simulações globais; representada pela parametrização de Zeng e Jansen (2026a), preprint arXiv:2606.22547 (p. 9).
- Contornos: sem fluxo normal e sem atrito (free-slip) no topo e no fundo; arrasto linear no fundo relaxa a velocidade horizontal para zero com velocidade de pistão w_u = 10⁻⁴ m s⁻¹ (p. 9).
- Testes de sensibilidade (Apêndice C): fluxo de calor do fundo reduzido e esquema de convecção alternativo, com resolução de 0,5° e difusividades e viscosidades horizontais ajustadas pela escala de Kolmogorov, ν_h, κ_h ∝ L_grid^(4/3) (p. 9).
- Todas integradas até o estado estatisticamente estacionário: fluxo vertical de calor integrado na horizontal igual ao fluxo imposto no fundo, em todos os níveis, com diferença de até 10% (p. 9).

### 2.6 Simulações: resultados (seção 3.2, p. 9–13)

- Há transição do regime dos turbilhões para o da convecção oblíqua à medida que ΔH_ice diminui, como prevê a teoria (Fig. 4) (p. 9–10).
- 150 m: regime dos turbilhões. Transporte meridional dominado pelos turbilhões resolvidos e dirigido ao equador (Fig. 4a1). A maior parte do oceano é estável, com instabilidade em pequenas regiões junto aos contornos. No interior, o transporte de calor está aproximadamente alinhado às isopicnais (Fig. 5a). Dentro do cilindro tangente, jatos com forte cisalhamento ao longo do eixo de rotação, coerente com o vento térmico (Apêndice D2) (p. 10). Fração estável no cilindro tangente: 96,2% (rótulo da Fig. 4c1). Na Fig. 4a1, o transporte chega a cerca de +250 GW no hemisfério sul e cerca de −310 GW no norte (leitura do gráfico; positivo = para o norte), ou seja, rumo ao equador nos dois hemisférios.
- 50 m e 15 m: perto do contraste crítico previsto, ΔH_ice,c ≈ 25 m (p. 10).
- 50 m: transporte ainda dominado pelos turbilhões (Fig. 4a2), mas regiões perto dos polos ficam instáveis (Fig. 4b2, c2). Nas latitudes médias, fluxo de calor ainda alinhado às isopicnais (Fig. 5b) (p. 10). Fração estável: 78,7% (Fig. 4c2).
- 15 m: a convecção oblíqua parametrizada contribui de forma substancial, sobretudo em altas latitudes; dentro do cilindro tangente, as contribuições da convecção parametrizada e dos turbilhões resolvidos ao transporte meridional ficam comparáveis (p. 10–12). Nas latitudes médias (cerca de 30° a 60°) o interior continua estável e os turbilhões dominam o transporte rumo ao equador. As isopicnais ali são muito mais íngremes que nos casos de contraste maior e em alguns pontos têm inclinação de sinal oposto (Fig. 5c). Nas altas latitudes a estratificação fica instável e a convecção oblíqua leva calor para os polos. O cisalhamento de vento térmico persiste nos casos de 50 e 15 m, mais fraco que no de 150 m. Nas baixas latitudes, a convecção parametrizada domina o fluxo meridional, mas a parametrização pode não ser adequada fora do cilindro tangente (Zeng & Jansen, 2026a), e a magnitude ali deve ser vista com cautela (p. 12). Fração estável: 38,2% (Fig. 4c3), o que pela regra de classificação o coloca no regime da convecção (cores da Fig. 6; Apêndice C2).
- 1,5 m e 0 m: regime da convecção oblíqua. Transporte meridional dominado pela convecção parametrizada (linhas azuis, Fig. 4a4, a5). Praticamente toda a estratificação é instável ou quase neutra. Transporte de calor deixa de ser adiabático, com fluxos atravessando as isopicnais (Fig. 5d, e). Dentro do cilindro tangente, jatos alternados aproximadamente barotrópicos ao longo do eixo de rotação (p. 12). Frações estáveis: 2,1% e 1,2% (Fig. 4c4, c5).
- Teste das hipóteses da escala: deslocamentos verticais RMS das isopicnais coerentes com a lei de escala, mas um pouco maiores que os previstos com o prefator de Kang (2023) (Fig. 2), possivelmente pela viscosidade maior das simulações, que reduziria a velocidade dos turbilhões. A escala capta a ordem de grandeza (p. 12).
- Com k_s = k_D = 5,1, a Equação 7 prevê inclinações |s| ≈ 0,42 (150 m) e 1,24 (50 m), coerentes com as diagnosticadas nas regiões estáveis (Fig. 5a, b). Escala horizontal dos turbilhões comparável à escala β (Apêndice B) (p. 12).
- Representações diferentes da convecção mal resolvida podem mudar a contribuição quantitativa; esquemas tradicionais de "ajuste convectivo" ou convecção muito mal resolvida podem não captar o transporte convectivo rumo aos polos (p. 12).
- Critério de classificação dos regimes: se mais de 50% do volume do oceano dentro do cilindro tangente estiver estavelmente estratificado, a simulação é classificada como dominada por turbilhões; senão, como dominada pela convecção oblíqua. Restrição ao cilindro tangente porque fora dele a escala dos turbilhões pode não valer e a convecção é dominada por rolos equatoriais (Ashkenazy & Tziperman, 2021; Bire et al., 2022; Zeng & Jansen, 2025). Com a parametrização usada, essa classificação coincide com a mudança de sentido do transporte meridional (p. 12).
- As simulações deste trabalho e as de Kang (2023) e de Kvorka e Čadek (2024) são "broadly consistent" com a previsão (Fig. 6) (p. 12).
- Desvios em Kang (2023), casos com R = 250 km e o maior fluxo de calor no fundo: a escala prevê regime dos turbilhões, mas o contraste imposto (4,5 km) está relativamente perto do crítico previsto (2,2 km). Na simulação padrão e na de troca de calor gelo–oceano reforçada (convecção mal resolvida e não parametrizada), as frações estáveis são 38% e 42%, o que as põe no regime da convecção pelo critério; com o esquema de "ajuste convectivo", a fração sobe para 61% (regime dos turbilhões). Os autores atribuem as discrepâncias a incertezas no diagnóstico da transição e na representação da convecção; ainda assim, "our scaling law captures the order of magnitude of the critical ice shell thickness contrast" (p. 13).

### 2.7 Aplicação às luas (seção 4 e Tabela 1, p. 8 e 13)

Tabela 1 (p. 8), adaptada da Tabela 1 de Soderlund (2019), detalhes no Apêndice A:

| Parâmetro | Encélado | Titã | Europa | Ganimedes |
|---|---|---|---|---|
| R (km) | 252 | 2575 | 1561 | 2631 |
| g (m s⁻²) | 0,1 | 1,4 | 1,3 | 1,4 |
| 2Ω (s⁻¹) | 1,1 × 10⁻⁴ | 9,2 × 10⁻⁶ | 4,2 × 10⁻⁵ | 2,0 × 10⁻⁵ |
| D (km) | 12–63 | 91–420 | 97–131 | 119–518 |
| B_bot (10⁻¹³ m² s⁻³) | 0,0392–2,63 | 3,11–28,7 | 14,6–96,7 | 14,8–156 |
| R/Lβ | 196–454 | 71–111 | 113–165 | 81,3–130 |
| \|s_c\| | 4,73–23,8 | 1,3–3,95 | 3,05–3,52 | 1,96–7,06 |
| ΔH_ice (m), observacional | 1,5 × 10⁴ – 2,5 × 10⁴ | 1 × 10³ – 1 × 10⁴ | < 7 × 10³ | / (nenhum) |
| ΔH_ice,c (m), previsto | 4,0 × 10² – 2,2 × 10³ | 1,6–20 | 9,0–21 | 2,1–8,4 |

Seção 4 (p. 13):
- Acima da reta 1:1 da Fig. 6 (ΔH_ice > ΔH_ice,c) dominam os turbilhões; abaixo, a convecção oblíqua. A pergunta é se o transporte de calor do oceano, sozinho, consegue manter uma casca não uniforme contra o fluxo do gelo, que tende a aplainar as variações. Efeitos do aquecimento de maré desigual na geometria da casca (Beuthe, 2019; Kang & Flierl, 2020) não são discutidos (p. 13).
- Europa e Ganimedes: ΔH_ice,c ≈ 10–20 m e 2–8 m. Contrastes reais mal conhecidos; regime incerto. Acima do crítico, turbilhões levam calor para as regiões de gelo grosso e aplainam; abaixo, a convecção oblíqua favorece casca mais fina nos polos. ΔH_ice,c é "a characteristic upper scale for the thickness contrast that ocean heat transport alone could maintain against ice flow" (p. 13).
- Encélado: ΔH_ice,c ≈ 0,4–2,2 km, abaixo do contraste inferido de cerca de 20 km (Hemingway & Mittal, 2019). Regime dos turbilhões, coerente com estudos anteriores (Kang, 2022, 2023; Zeng & Jansen, 2024). Turbilhões levam calor ao equador, onde o gelo é mais grosso, favorecendo derretimento ali e reduzindo o contraste; o oceano sozinho provavelmente não mantém a geometria de gelo mais fino nos polos (p. 13).
- Titã: ΔH_ice,c ≈ 2–20 m. Supondo oceano global e isostasia de Airy, a topografia é compatível com variações de espessura na escala de quilômetros (Soderlund et al., 2020): regime dos turbilhões, com o oceano tendendo a aplainar as variações. Ressalvas do próprio artigo: variações laterais de densidade na casca explicam a topografia de outro modo (Čadek et al., 2021), e a existência de um oceano global "has itself been challenged" (Petricca et al., 2025) (p. 13).

### 2.8 Comparação com estudos anteriores (seção 5, p. 13–16)

- Análises de instabilidade linear preveem o modo que cresce mais rápido no início do escoamento. Stone (1966) num plano f: o modo mais rápido muda de simétrico (ligado à convecção oblíqua) para baroclínico quando o número de Richardson Ri passa por cerca de 1; Ri ≡ N²/Λ², N² ≡ ∂b/∂r, Λ = ∂u/∂r (cisalhamento vertical do escoamento zonal). Stone (1971): efeitos não hidrostáticos modificam as taxas. Jeffery & Wingate (2009), plano f inclinado: o Ri de transição pode passar de 1 para cisalhamento positivo (p. 15).
- No regime dos turbilhões, pelo vento térmico (|fΛ| ∼ |∂_y b|, f = 2Ω sin θ), Ri ∼ (f/βLβ)² ∼ (R/Lβ)²; como R/Lβ ≫ 1 (Tabela 1), Ri > 1, mas o critério de Richardson pressupõe a estratificação e não a determina; perto da transição Ri ≫ 1 continua valendo, então ele não prevê a transição estudada (p. 15).
- Callies & Ferrari (2018a), camada de mistura do oceano da Terra: comparam o fluxo desestabilizador B_bot com o reestratificador dos turbilhões B_BC (Callies & Ferrari, 2018b; Fox-Kemper et al., 2008), ϵ ≡ B_bot/B_BC = B_bot/(fΛ²H²), H a espessura da camada de mistura. Ideia parecida, mas plano f (sem efeito β, turbilhões limitados pelo tamanho do domínio) e Λ/f = 1 (número de Rossby de cisalhamento de ordem 1, enquanto no interior dos oceanos das luas ele é muito menor que 1). Resultados da Terra não diretamente aplicáveis (p. 15).
- Kvorka e Čadek (2024), foco em Titã, acoplaram circulação oceânica e evolução da casca (ponto de congelamento evoluindo com a espessura). As simulações caem no regime da convecção oblíqua no quadro de Zeng e Jansen (Fig. 6), mas num regime diferente do esperado para Titã: fluxo vertical efetivo de flutuação muito maior que o estimado para Titã e gradiente meridional mais fraco para um dado contraste. Não devem ser extrapoladas para o oceano de Titã (Apêndice E) (p. 15).
- Kang (2023): simulações no regime dos turbilhões, algumas perto da transição, em geral coerentes com a escala. Kang (2023) e Wang et al. (2026), juntos chamados KWL, relacionaram a transição de desvio completo para incompleto do calor do fundo à geometria das isopicnais ("incomplete heat deflection"). O critério KWL prevê quando as isopicnais ficam mais íngremes que a razão de aspecto do domínio e tocam o fundo. Para Zeng e Jansen, os turbilhões podem continuar dominando o transporte vertical e meridional mesmo assim: a simulação de 150 m está no regime de "desvio incompleto" de KWL, com isopicnais tocando o fundo, e ainda assim é majoritariamente estável e dominada por turbilhões (p. 15–16).

### 2.9 Discussão (seção 6, p. 16–17)

- A convecção oblíqua, pequena demais para simulações globais, entra pela parametrização de Zeng e Jansen (2026a). Testes com outro esquema e as simulações de Kang (2023) sugerem que a transição qualitativa é robusta, o que é esperado porque o critério deriva só de teorias de turbilhões. O transporte meridional quantitativo no regime da convecção depende da representação da convecção. O esquema usado capta sentido e ordem de grandeza do transporte meridional integrado no cilindro tangente; parte do transporte convectivo é carregada por movimentos mal resolvidos no campo de turbilhões resolvidos, o que provavelmente subestima o transporte convectivo total para os polos. Os resultados preveem melhor a transição que a magnitude do transporte no regime da convecção (p. 16).
- O critério vem do transporte vertical; o meridional afeta mais diretamente o gelo. A razão entre fluxo meridional e vertical da convecção oblíqua é de ordem 1 (Fig. 3c,d de Zeng & Jansen, 2026b); perto da transição, |B_r,BC/B_y,BC| = |s| também é de ordem 1 (Tabela 1); por isso as duas transições devem ocorrer em faixas de parâmetros parecidas (p. 16).
- Encélado: a inclinação crítica pode chegar à ordem de dez, ou seja, fluxo meridional dos turbilhões muito mais fraco que o vertical perto da transição; a convecção oblíqua pode já dominar o transporte meridional na transição prevista. Simulações de Kang (2023) perto da transição com parâmetros de Encélado não mostram inversão do transporte meridional (talvez por incertezas no regime de transição ou convecção mal resolvida). Isso não muda a previsão para Encélado, cujo contraste inferido está bem acima do limiar (p. 16).
- Suposição de casca mais fina nos polos, ponto de congelamento mais baixo no equador e turbilhões levando calor ao equador (Kang & Zhang, 2026; Zhang et al., 2026). Coerente com a geometria inferida de Encélado e com expectativas teóricas: o aquecimento de maré amplificado nos polos (Beuthe, 2013; Choblet et al., 2017) e o transporte da convecção oblíqua para os polos favorecem casca polar fina, enquanto fluxo do gelo e turbilhões aplainam (p. 16–17).
- Cenários não considerados: gradiente de flutuação invertido mesmo com casca polar fina. Num oceano de Encélado de baixa salinidade a expansividade térmica pode ficar negativa, invertendo o gradiente; isso também pode criar oceano superior estratificado em escala global que suprime a convecção (Zeng & Jansen, 2021). Congelamento nos polos e derretimento no equador gerariam gradiente de salinidade que poderia inverter o de flutuação, mas exigiriam casca fora de equilíbrio (Zeng & Jansen, 2024). Efeitos de gradientes invertidos e de inclinações da interface examinados por Zhang et al. (2026). Mesmo com gradiente invertido, os turbilhões ainda reduziriam as variações de espessura, porque levam calor a favor do gradiente de temperatura (p. 17).
- Salinidade: Kang (2022) argumentou que a contribuição da salinidade à flutuação se compara à da temperatura em luas com raio menor ou comparável ao de Encélado. Simulações de Kang et al. (2022) e Kang (2024): em condições de Encélado, a salinidade reforça o gradiente térmico, com contribuição relativa de ordem 1 ou menor. Conclusão: a salinidade pode reduzir ΔH_ice,c sem mudar sua ordem de grandeza (p. 17).

### 2.10 Conclusões (seção 7, p. 17–18)

- Lei de escala para o contraste crítico (Equação 11, Fig. 6), baseada no ponto em que os turbilhões já não sustentam o fluxo de flutuação para cima exigido pelo aquecimento do fundo; testada em simulações globais que mostram transição coerente com a teoria (p. 17).
- Encélado: crítico de 0,4–2,2 km, "much smaller" que o contraste inferido de 20 km (Hemingway & Mittal, 2019). Transporte meridional dominado por turbilhões e dirigido ao equador, coerente com estudos anteriores (Kang, 2022, 2023; Zeng & Jansen, 2024) (p. 17).
- Titã: crítico de ≈ 2–20 m. "Assuming a global subsurface ocean and an equator-to-pole ice thickness contrast of several kilometers", também regime dos turbilhões (p. 17).
- Nos dois casos, o transporte de calor rumo ao equador pelos turbilhões tenderia a reduzir as variações de espessura; o oceano sozinho provavelmente não mantém a geometria inferida de gelo mais fino nos polos (p. 17).
- Europa e Ganimedes: críticos de aproximadamente 10–20 m e 2–8 m. Acima, turbilhões dominariam e reduziriam as variações; abaixo, a convecção oblíqua pode ajudar a manter casca polar mais fina. Os valores críticos são escalas superiores aproximadas para as variações que o oceano sozinho conseguiria manter (p. 17–18).
- A geometria da casca também depende de aquecimento de maré heterogêneo e do fluxo do gelo, e pode não estar em estado estacionário. "Future missions may provide better constraints on ice shell thickness variations" (sem citar missões pelo nome) (p. 18).

### 2.11 Apêndice A e Tabela A1 (p. 18)

- Valores da Tabela 1 calculados para diferentes modelos de interior de cada lua, com parâmetros planetários de Vance et al. (2018) e propriedades da água conforme a Tabela 1 de Soderlund (2019). Casos com expansividade térmica negativa excluídos (com α_T < 0, o aquecimento do fundo estabiliza o oceano em vez de causar convecção; Zeng & Jansen, 2021). Faixas = mínimo e máximo entre os modelos. Para s_c, k_s = k_D = 5,1.
- Composições: MgSO₄ (10% em massa), água do mar (Seawater) e água pura (Water).
- D (km): Encélado MgSO₄ 13, 63; água do mar 12, 55. Titã MgSO₄ 91, 333, 403; água 130, 369, 420. Europa MgSO₄ 103, 131; água do mar 99, 126; água 97, 124. Ganimedes MgSO₄ 287, 493; água 119, 361, 518.
- Q_bot (mW m⁻²): Encélado MgSO₄ 16, 83; água do mar 16, 82. Titã MgSO₄ 14, 17, 19; água 14, 18, 20. Europa MgSO₄ 24, 123; água do mar 23, 121; água 24, 119. Ganimedes MgSO₄ 18, 25; água 16, 20, 107.
- ρ_w (10³ kg m⁻³): Encélado 1,11, 1,11 (MgSO₄); 1,02, 1,02 (água do mar). Titã 1,20, 1,23, 1,24 (MgSO₄); 1,11, 1,14, 1,14 (água). Europa 1,15, 1,14 (MgSO₄); 1,07, 1,07 (água do mar); 1,04, 1,04 (água). Ganimedes 1,23, 1,24 (MgSO₄); 1,11, 1,14, 1,14 (água).
- c_pw (10³ J kg⁻¹ K⁻¹): Encélado 3,6, 3,7; 4,0, 4,0. Titã 2,1, 2,5, 2,8; 3,0, 3,5, 3,6. Europa 3,3, 3,5; 3,8, 3,8; 3,9, 3,9. Ganimedes 2,4, 3,0; 3,0, 3,5, 3,7.
- α_T (10⁻⁴ K⁻¹): Encélado 1,2, 1,3; 0,1, 0,1. Titã 0,4, 2,1, 2,7; 2,3, 4,0, 4,2. Europa 2,1, 2,3; 2,5, 2,5; 1,9, 1,9. Ganimedes 1,9, 3,2; 2,2, 4,0, 4,4.
- B_bot (10⁻¹³ m² s⁻³): Encélado 0,48, 2,63; 0,0392, 0,201. Titã 3,11, 16,3, 20,7; 13,5, 25,3, 28,7. Europa 17,3, 92,2; 18,4, 96,7; 14,6, 72,5. Ganimedes 16,2, 30,1; 14,8, 28,1, 156.
- |s_c|: Encélado 4,73, 16,3; 7,21, 23,8. Titã 1,3, 3,43, 3,95; 1,39, 3,48, 3,86. Europa 3,52, 3,2; 3,34, 3,05; 3,42, 3,18. Ganimedes 4,65, 7,06; 1,96, 5,24, 5,33.
- R/Lβ: Encélado 275, 196; 454, 327. Titã 111, 79,5, 75,8; 82,5, 72,8, 71. Europa 160, 114; 158, 113; 165, 120. Ganimedes 128, 113; 130, 115, 81,3.
- ΔH_ice,c (m): Encélado 756, 399 (MgSO₄); 2,18 × 10³, 1,27 × 10³ (água do mar). Titã 20, 2,8, 2,08 (MgSO₄); 5,87, 1,73, 1,56 (água). Europa 9,88, 19,4 (MgSO₄); 8,97, 19,1 (água do mar); 10,5, 21,5 (água). Ganimedes 4,26, 2,14 (MgSO₄); 8,4, 2,24, 3,97 (água).
- Conferência do dossiê: os mínimos e máximos da Tabela A1 batem com as faixas da Tabela 1 (por exemplo, Titã 1,56 → "1,6" e 20; Europa 8,97 → "9,0" e 21,5 → "21"; Ganimedes 2,14 → "2,1" e 8,4).

### 2.12 Apêndice B: escalas de comprimento (p. 19–20)

- Deslocamento vertical RMS das isopicnais diagnosticado com dez instantâneos (Equações B1 e B2, média ponderada pelo gradiente vertical de temperatura, só em células estáveis dentro do cilindro tangente) (p. 19).
- Ajustando o prefator com as seis simulações dominadas por turbilhões deste trabalho, k_D ≈ 13,2. As seis: dois controles (150 e 50 m), três com fluxo do fundo reduzido (150, 50 e 15 m) e uma com ajuste convectivo (50 m). Diferença de menos de um fator três em relação a k_D ≈ 5,1 de Kang (2023), possivelmente pela viscosidade maior. Os autores mantêm k_D = 5,1 para que suas simulações sejam um teste independente. Com k_D = 13,2, o contraste crítico subiria de 25 para 66 m nos controles e de 6,4 para 16,5 m nos casos de aquecimento reduzido. A escala capta a ordem de grandeza, mas o valor exato depende do prefator (p. 19).
- Escalas horizontais por três diagnósticos espectrais (energia cinética dos turbilhões, variância de temperatura, coespectro do fluxo meridional de calor), com L_i = 2π/k_i (p. 19).
- Escala β teórica: 2πLβ ≈ 99 km nas cinco simulações de controle, que corresponde aproximadamente ao tamanho dos turbilhões nos casos de 150 e 50 m. Nos casos de 1,5 e 0 m, as escalas são bem menores, sobretudo na direção zonal, e a escala dos turbilhões deixa de prever o tamanho (p. 19–20).
- Tabela B1 (p. 20), escalas horizontais em km (Lx zonal, Ly meridional):

| ΔH_ice (m) | EKE Lx | EKE Ly | T′ Lx | T′ Ly | v′T′ Lx | v′T′ Ly |
|---|---|---|---|---|---|---|
| 150 | 106 | 146 | 122 | 131 | 113 | 136 |
| 50 | 77 | 116 | 105 | 131 | 83 | 112 |
| 15 | 57 | 92 | 56 | 76 | 53 | 76 |
| 1,5 | 51 | 78 | 46 | 62 | 46 | 64 |
| 0 | 51 | 80 | 46 | 62 | 46 | 63 |

- Fig. B1: tamanhos meridionais pela energia cinética (146, 116, 92, 78 e 80 km), equivalentes a 5,62°, 4,46°, 3,54°, 3,00° e 3,08° de latitude a r = 1490 km (p. 20).

### 2.13 Apêndice C: testes de sensibilidade (p. 20–22)

- C1, aquecimento do fundo dez vezes menor, resolução de 0,5°, casos de 150, 50, 15 e 1,5 m. Previsão: ΔH_ice,c ≈ 6,4 m. Resultado: 150, 50 e 15 m no regime dos turbilhões e 1,5 m no da convecção (Fig. C1 e Fig. 6) (p. 20). Frações estáveis (rótulos da Fig. C1): 93,6%, 83,5%, 64,3% e 29,9%.
- C2, esquema tradicional de "ajuste convectivo" do MITgcm (aumenta κ_r onde N² < 0; difusividade reforçada de 13,8 m² s⁻¹, contra o valor de fundo de 5 × 10⁻⁴ m² s⁻¹, representativa da difusividade efetiva da convecção oblíqua), resolução de 0,5°, casos de 50, 15 e 1,5 m. O esquema não capta o transporte da convecção oblíqua para os polos (Zeng & Jansen, 2026a), mas foi usado em estudos anteriores (Kang, 2023; Kang et al., 2022; Zeng & Jansen, 2024). Classificação igual à do esquema oblíquo: 50 m nos turbilhões; 15 e 1,5 m na convecção (p. 20–22). Frações estáveis (Fig. C2): 79,9%, 40,1% e 14,1%.
- O transporte meridional depende do esquema: em 50 m, magnitude e sentido parecidos, porque quase todo o oceano é estável e o ajuste só atua perto dos polos, onde eixo de rotação e gravidade convergem (Zeng & Jansen, 2026b); em 15 e 1,5 m, o transporte meridional continua rumo ao equador com o ajuste convectivo. Coerente com Zeng e Jansen (2026a), que acharam que o ajuste convectivo tradicional subestima e inverte o sentido do transporte meridional da convecção oblíqua. A transição qualitativa é relativamente insensível ao esquema; o transporte meridional no regime da convecção exige representação adequada (p. 22).

### 2.14 Apêndice D: diagnósticos (p. 22–24)

- D1: decomposição do transporte meridional de calor (Equações D1 e D2) em circulação média, turbilhões resolvidos, convecção oblíqua parametrizada e difusão horizontal de fundo. A parcela dos turbilhões resolvidos pode incluir convecção resolvida. Na Fig. 4a, circulação média e difusão de fundo somadas; nas Figs. C1a e C2a, circulação média e turbilhões resolvidos somados (ruído espacial) (p. 22–23).
- D2: equilíbrio de vento térmico, 2Ω ∂u/∂z = −(1/r) ∂b/∂θ (Equação D3), z ao longo do eixo de rotação (cf. Zeng & Jansen, 2025). No caso de 150 m e no interior estável de latitudes médias dos casos de 50 e 15 m, o cisalhamento axial segue de perto o vento térmico; em 1,5 e 0 m, o cisalhamento é muito mais fraco, com variações de pequena escala e desvios relativos maiores, o esperado porque o vento térmico exige equilíbrio hidrostático (p. 23). Na Fig. D1, as escalas de cisalhamento normalizado por 2Ω vão até cerca de 0,002 (150 m) e 0,0002 (1,5 e 0 m) (leitura das barras de cor), ou seja, números de Rossby de cisalhamento muito menores que 1.

### 2.15 Apêndice E: comparação com Kvorka e Čadek (2024) (p. 23–25)

- Conversão dos parâmetros adimensionais em dimensionais. ΔH_ice = contraste máximo de cada simulação. Para a Equação 10: Ω = 4,6 × 10⁻⁶ s⁻¹, R = 2575 km e D = 500 km (Tabela 1 de Kvorka e Čadek). Despreza a variação de g com a profundidade e a área das superfícies esféricas (efeito menor que um fator dois) (p. 23).
- Números de Ekman, Rayleigh e Prandtl (E1, E2); Nusselt (E3); B_bot = Nu Ra Ek³ Ω³ D²/Pr² (E4); parâmetro K de Kvorka e Čadek (E5); k_b = ρ_i K B_bot/(ρ_w κ) (E6) (p. 23–25).
- Resultado: simulações no regime da convecção, ao contrário do regime dos turbilhões esperado para Titã. Fluxo efetivo de flutuação no fundo de 1,1 × 10⁻⁸ a 2,4 × 10⁻⁸ m² s⁻³, contra 3,1 × 10⁻¹³ a 2,9 × 10⁻¹² m² s⁻³ estimados para Titã. k_b de 5,2 × 10⁻¹¹ a 2,4 × 10⁻⁹ s⁻², contra 5,5 × 10⁻⁹ a 5,7 × 10⁻⁸ s⁻² esperados para Titã (forçamento lateral mais fraco para um mesmo contraste) (p. 25).

### 2.16 Dados, conflito de interesses, agradecimentos (p. 25)

- Dados processados irão ao Zenodo "upon acceptance of this manuscript", com DOI reservado 10.5281/zenodo.25368138 (segundo a ficha, ainda não resolve em doi.org; não pôr link). Dados originais de Kang (2023) e Kvorka e Čadek (2024): nas publicações respectivas.
- Conflito de interesses: nenhum declarado.
- Agradecimentos: Wanying Kang, Shuang Wang e Edwin Kite (discussões e comentários); Wanying Kang pela saída das simulações de Kang (2023); recursos do University of Chicago Research Computing Center. ChatGPT (OpenAI) e Claude (Anthropic) usados para melhorar clareza e gramática; Codex (OpenAI) para depurar e refinar scripts de análise; o primeiro autor revisou e testou todas as modificações feitas com IA. Nenhuma agência de fomento declarada.

### 2.17 Contas do dossiê (não estão no artigo; usar como "pelas contas da reportagem")

- Equação 11 com os parâmetros da simulação: cerca de 24 a 25 m (conforme o raio usado entre 1.431 e 1.561 km), o que confere com os "≈ 25 m" do texto; com aquecimento dez vezes menor, cerca de 6,0 a 6,4 m (texto: 6,4 m); com k_D = 13,2, cerca de 62 a 66 m (texto: 66 m).
- ΔT_f = k_p ρ_i g ΔH_ice com g = 1,3 m s⁻²: 1,5 m → 1,36 × 10⁻⁴ K; 15 m → 1,36 × 10⁻³ K; 50 m → 4,54 × 10⁻³ K; 150 m → 1,36 × 10⁻² K (o texto arredonda para 1,4 × 10⁻⁴, 1,4 × 10⁻³, 4,7 × 10⁻³ e 1,4 × 10⁻² K; o valor de 50 m sai 4,5 × 10⁻³ nesta conta, não 4,7 × 10⁻³ — diferença pequena, talvez por g variável ou arredondamento; não resolver, só registrar). Cada quilômetro de diferença de espessura, com g = 1,3 m s⁻², baixa o ponto de congelamento em cerca de 0,09 K. Os 25 m críticos equivalem a cerca de 0,002 K.
- Calor total que entra pelo fundo na simulação: 0,2 W m⁻² × área da esfera de 1.431 km (cerca de 2,6 × 10¹³ m²) ≈ 5 × 10¹² W, ou cerca de 5 terawatts. O transporte meridional de pico no caso de 150 m, na Fig. 4a1, é de algumas centenas de gigawatts (leitura do gráfico).
- B_bot da simulação: Q_bot g α_T/(ρ_w c_pw) = 0,2 × 1,3 × 3 × 10⁻⁴ / (1000 × 4000) ≈ 1,95 × 10⁻¹¹ m² s⁻³ = 195 × 10⁻¹³, cerca de duas vezes o máximo da faixa de Europa na Tabela 1 (96,7 × 10⁻¹³). O fluxo de 200 mW m⁻² também passa do máximo de Q_bot dos modelos de Europa na Tabela A1 (123 mW m⁻²). O caso de aquecimento reduzido (20 mW m⁻²; 19,5 × 10⁻¹³) fica dentro da faixa de Europa. Por isso o artigo diz "broadly representative", e a reportagem não deve escrever que "simularam o oceano de Europa".
- Cilindro tangente na simulação: cos θ = 1431/1551 → θ ≈ 22,7°. Na superfície do oceano, a região fora do cilindro tangente vai de cerca de 23° S a 23° N, o que confere com as faixas cinza das Figs. 3 e 4.
- Grade: 0,25° equivalem a cerca de 6,8 km na superfície do oceano simulado (raio de 1.551 km) e cerca de 6,5 km a meia profundidade; 3,8° a meia profundidade (r = 1.490 km) ≈ 99 km, conferindo com o texto. O setor de 15° de longitude mede cerca de 400 km no equador da superfície do oceano simulado.

### 2.18 Inconsistências internas e variações de forma registradas (não resolvidas)

- Contraste inferido de Encélado: 15–25 km (introdução, p. 3; Tabela 1, p. 8) e "approximately 20 km"/"20 km" (seções 4 e 7, p. 13 e 17, citando Hemingway & Mittal, 2019). Coerentes (20 km é o valor central), mas a reportagem deve escolher uma forma e atribuir.
- Contraste de Titã: "of order 10 km" (p. 3), 1 × 10³ a 1 × 10⁴ m (Tabela 1), "kilometer-scale" (p. 13), "several kilometers" (p. 17). Usar "de um a dez quilômetros, segundo a Tabela 1".
- Críticos arredondados de modo diferente: Europa "of order 10 m" (resumo), "about ten meters" (resumo simples), "10–20 m" (p. 13, 17), 9,0–21 m (Tabela 1); Ganimedes "several meters" (resumo), "2–8 m" (texto), 2,1–8,4 m (Tabela 1); Titã "2–20 m" (texto), 1,6–20 m (Tabela 1); Encélado "0,4–2,2 km" (texto), 4,0 × 10² a 2,2 × 10³ m (Tabela 1).
- ΔT_f do caso de 50 m: 4,7 × 10⁻³ K no texto, 4,5 × 10⁻³ K pela Equação 9 com g = 1,3 m s⁻² (conta do dossiê; ver 2.17). Na Fig. 3c (caso de 150 m), a curva vai de cerca de −0,0073 K no equador a cerca de +0,0073 K perto dos polos (leitura do gráfico), o que dá contraste de cerca de 0,0147 K, um pouco acima dos 1,4 × 10⁻² K do texto e dos 1,36 × 10⁻² K da Equação 9 com g = 1,3 m s⁻². Diferenças de poucos por cento, talvez pelo valor de g usado no cálculo; não resolver, e na reportagem usar os valores do texto (p. 8).
- Legenda da Fig. 4 chama de "purple" a linha que a legenda interna da figura identifica como "Others", em magenta. Legenda da Fig. D1 fala em velocidade zonal "u"; o título da coluna na figura é "U". Diferenças de forma, sem efeito no conteúdo.
- Classificação do caso de 15 m: o texto o descreve como misto (latitudes médias estáveis com turbilhões; altas latitudes com convecção), e a fração estável de 38,2% o põe no regime da convecção pela regra dos 50%; com aquecimento reduzido, o de 15 m vai para os turbilhões (64,3%).

---

## 3. Citações possíveis (originais em inglês, com página)

1. "Observing icy moon oceans is challenging because they are hidden beneath thick ice shells." (p. 2, resumo)
2. "These processes can transport heat in opposite meridional directions, affecting ice freezing and melting and hence ice shell geometry." (p. 2, resumo)
3. "Therefore, observations of ice shell geometry may help constrain ocean dynamics." (p. 2, resumo)
4. "Ice shell geometry may therefore reveal the circulation of these hidden oceans." (p. 2, resumo em linguagem simples)
5. "These moons are therefore prime targets in the search for life beyond Earth." (p. 2)
6. "Enceladus and Titan are likely in the former regime, so ocean heat transport alone is unlikely to maintain their thinner polar ice." (p. 2, resumo em linguagem simples)
7. "We propose that the transition occurs when baroclinic eddies can no longer sustain the upward buoyancy flux supplied by bottom heating" (p. 4)
8. "Thus, for a fixed ice shell thickness contrast, baroclinic eddies are more likely to dominate on moons with weaker bottom heating, larger thermal expansivity, slower rotation, larger planetary radius, or a deeper ocean." (p. 7)
9. "These parameters are broadly representative of Europa" (p. 8)
10. "Nevertheless, these results indicate that our scaling law captures the order of magnitude of the critical ice shell thickness contrast." (p. 13)
11. "Thus, ∆Hice,c provides a characteristic upper scale for the thickness contrast that ocean heat transport alone could maintain against ice flow." (p. 13)
12. "Therefore, ocean heat transport alone is unlikely to maintain the observed poleward-thinning ice geometry on Enceladus." (p. 13)
13. "the existence of a global subsurface ocean has itself been challenged" (p. 13, sobre Titã, citando Petricca et al., 2025)
14. "Our results therefore provide a more robust prediction of the regime transition than of the precise magnitude of heat transport in the slantwise-convection-dominated regime." (p. 16)
15. "It should be noted that, even if the meridional buoyancy gradient is reversed, we still expect baroclinic eddies to reduce ice shell thickness variations because they transport heat down the temperature gradient." (p. 17)
16. "In both cases, equatorward heat transport by baroclinic eddies would tend to reduce ice thickness variations rather than maintain them." (p. 17)
17. "However, ice shell geometry is also influenced by other processes, including heterogeneous tidal heating and ice flow, and may not be in a steady state." (p. 18)
18. "Future missions may provide better constraints on ice shell thickness variations, helping to assess the role of ocean heat transport in shaping the ice shells." (p. 18)
19. "Ocean heat transport smooths ice shell topography if baroclinic eddies dominate but favors poleward-thinning ice if convection dominates" (p. 1, Key Points)

Atribuição: são frases escritas no artigo ("escrevem os autores", "afirmam Zeng e Jansen no artigo"). Não houve entrevista; não apresentar como fala.

---

## 4. Ressalvas e limitações declaradas pela fonte

- A convecção oblíqua não é resolvida nas simulações globais; entra por parametrização dos próprios autores (Zeng & Jansen, 2026a, preprint). A parametrização pode não ser adequada fora do cilindro tangente; a magnitude do fluxo parametrizado nas baixas latitudes deve ser vista "with caution" (p. 12).
- Parte do transporte convectivo fica com movimentos mal resolvidos dentro dos turbilhões resolvidos, o que provavelmente subestima o transporte convectivo total para os polos. A previsão da transição é mais robusta que a da magnitude do transporte no regime da convecção (p. 16).
- O prefator k_D = 5,1 vem das simulações de Kang (2023); as próprias simulações dariam 13,2, o que subiria o crítico dos controles de 25 para 66 m (e de 6,4 para 16,5 m no aquecimento reduzido). O valor exato depende do prefator; a escala capta a ordem de grandeza (p. 19).
- Suposição de deslocamento pico a pico ≈ 3 vezes o RMS (p. 7). k_s tomado igual a k_D (p. 12, Tabela A1).
- Viscosidade maior nas simulações (dez vezes as difusividades) pode reduzir a velocidade dos turbilhões e aumentar os deslocamentos (p. 12, 19).
- Topo do oceano plano: a espessura do gelo entra só pelo ponto de congelamento (p. 8). Setor de 15° com simetria de 24 vezes suposta (p. 9). Testes de sensibilidade com grade mais grossa, 0,5° (p. 9).
- O critério vem do transporte vertical, mas o meridional é o que mais afeta o gelo; em Encélado, a convecção oblíqua poderia dominar o transporte meridional já na transição prevista (p. 16).
- Desvios em casos de Kang (2023) perto da transição refletem incertezas no diagnóstico da transição e na representação da convecção (p. 13).
- Supõe casca mais fina nos polos e gradiente de flutuação no sentido "normal"; não considera expansividade térmica negativa (oceano pouco salgado em Encélado) nem gradientes de salinidade de congelamento e derretimento desiguais (p. 16–17). A salinidade pode reduzir ΔH_ice,c sem mudar a ordem de grandeza (p. 17).
- Não discute o efeito do aquecimento de maré desigual na casca sobre a geometria (p. 13). A geometria do gelo também depende de aquecimento de maré heterogêneo e fluxo do gelo e pode não estar em estado estacionário (p. 18).
- Conclusões para Encélado e Titã dependem da leitura da topografia por isostasia de Airy; compensação de Pratt é alternativa (p. 3, 13). Titã: conclusão vale "assuming a global subsurface ocean"; a existência desse oceano foi contestada (Petricca et al., 2025) (p. 13, 17).
- Europa: só limite superior (~7 km), sob hipóteses de Airy e casca condutiva com fluxo basal uniforme (p. 3–4). Ganimedes: nenhum vínculo observacional adotado (p. 14, legenda da Fig. 6).
- As faixas da Tabela 1 dependem dos modelos de interior de Vance et al. (2018) e das composições de Soderlund (2019); casos com α_T < 0 excluídos (p. 18).
- Comparação com Kvorka e Čadek (2024) usa aproximações (g constante, áreas esféricas desprezadas; efeito menor que fator dois) (p. 23); essas simulações não devem ser extrapoladas para Titã (p. 15).
- O critério de Richardson não prevê a transição; resultados de Callies e Ferrari (2018a) para a Terra não se aplicam diretamente (p. 15).
- Os parâmetros da simulação são "broadly representative of Europa", não um modelo de Europa; o fluxo do fundo simulado (0,2 W m⁻²) está acima da faixa dos modelos de interior de Europa na Tabela A1 (23–123 mW m⁻²) (p. 8, 18; ver contas em 2.17).
- Preprint submetido, sem revisão por pares concluída; os dados processados só serão públicos após a aceitação (p. 25).

---

## 5. Mapa de contexto

### 5.1 Antecedentes e estado da área (como o artigo os apresenta)

- Descoberta dos oceanos: Galileo e Cassini (Iess et al., 2012; Khurana et al., 1998; Kivelson et al., 2002; McKinnon, 2015; Neubauer, 1998; Thomas et al., 2016; Zimmer et al., 2000).
- Habitabilidade de Encélado e Europa: Hsu et al., 2015 (atividade hidrotermal em Encélado, Nature); McKay et al., 2008; Moran et al., 2008; Sekine et al., 2015; Waite et al., 2017 (hidrogênio molecular na pluma de Encélado, Science); Weber et al., 2023; Zolotov & Shock, 2001.
- Linha "convecção em rotação": Amit et al., 2020; Bire et al., 2022; Cabanes et al., 2024; Gastine & Favier, 2025; Kvorka & Čadek, 2022; Lemasquerier et al., 2023; Soderlund, 2019; Terra-Nova et al., 2026; Ashkenazy & Tziperman, 2021.
- Linha "sistemas baroclínicos": Kang, 2022; Kang & Zhang, 2026; Zhang et al., 2024 ("Ocean weather systems on icy moons, with application to Enceladus", Science Advances) e 2026; energia da mistura vertical: Jansen et al., 2023.
- Estudos com os dois ingredientes: Kang, 2023; Kang et al., 2022; Kvorka & Čadek, 2024; Zeng & Jansen, 2024.
- Forma da casca: Encélado (Iess et al., 2014; Nimmo et al., 2011; Tajeddine et al., 2017; Thomas et al., 2016; Beuthe et al., 2016; Čadek et al., 2016; Hemingway & Mittal, 2019); Titã (Lefèvre et al., 2014; Nimmo & Bills, 2010; Soderlund et al., 2020; Čadek et al., 2021); Europa (Nimmo et al., 2007).
- Teoria de turbilhões usada: Held & Larichev, 1996; Vallis & Maltrud, 1993; McDougall & McIntosh, 2001; Vallis, 2017; Fox-Kemper et al., 2008.
- Competição convecção × turbilhões: Stone, 1966 e 1971; Jeffery & Wingate, 2009; Callies & Ferrari, 2018a e 2018b; Kang, 2023; Kvorka & Čadek, 2024; Wang, Kang & Li, 2026 (preprint arXiv:2603.17185).
- Padrão do aquecimento de maré: Beuthe, 2013; Choblet et al., 2017. Efeitos do aquecimento de maré na casca (não tratados aqui): Beuthe, 2019; Kang & Flierl, 2020 ("Spontaneous formation of geysers at only one pole on Enceladus's ice shell", PNAS).
- Salinidade: Kang, 2022; Kang et al., 2022; Kang, 2024; Zeng & Jansen, 2021 (expansividade negativa em oceano pouco salgado).
- Trabalhos dos próprios autores: Zeng & Jansen 2021 (Planetary Science Journal), 2024 (Planetary Science Journal), 2025 ("Symmetric instability in a Boussinesq fluid on a rotating planet", JGR: Planets 130(7)), 2026a ("Parameterizing slantwise convection in icy moon oceans", preprint arXiv:2606.22547), 2026b ("Slantwise convection and heat transport in icy moon oceans", Geophysical Research Letters 53(3), e2025GL118761, segundo a lista de referências); Jansen et al., 2023.
- Titã sem oceano: Petricca et al., 2025, "Titan's strong tidal dissipation precludes a subsurface ocean", Nature 648, 556–561.
- Modelo: Adcroft et al., 2018 (manual do MITgcm).
- Parâmetros das luas: Vance et al., 2018; Soderlund, 2019.

### 5.2 Apuração complementar (páginas do arXiv fornecidas pela coordenação; contexto com atribuição)

- Zeng e Jansen, "Slantwise convection and heat transport in icy moon oceans", arXiv:2508.06480 (v1 de 8 de agosto de 2025; v2 de 12 de dezembro de 2025; CC BY 4.0). Resumo: com simulações de alta resolução que resolvem a convecção, o transporte total segue a escala "Coriolis-Inertial-Archimedean" com dependência adicional da latitude; o transporte vertical cresce com a latitude e o meridional é para os polos; a convecção oblíqua redistribui calor rumo aos polos e favorece casca mais fina nos polos, "qualitatively consistent with Enceladus's observed ice thickness distribution". O artigo atual cita trabalho de mesmo título como publicado na Geophysical Research Letters em 2026 (não conferido pela apuração).
- Zeng e Jansen, "Parameterizing slantwise convection in icy moon oceans", arXiv:2606.22547 (21 de junho de 2026; preprint; CC BY 4.0). Esquema de convecção oblíqua implementado em modelo global; reproduz o transporte meridional dentro do cilindro tangente; diz ser aplicável a outros oceanos de rotação rápida com número de Rossby natural pequeno, "including deep ocean worlds on exoplanets".
- Shuang Wang, Wanying Kang e Cheng Li, "A Tug-of-War Between Baroclinic Eddies and Convection: Implications for Icy Moon Oceans", arXiv:2603.17185 (17 de março de 2026; preprint). Resumo: uma camada estratificada persiste perto da superfície até Ra_v ∼ Ra_h^(5/2); abaixo disso, os turbilhões dominam e desviam completamente o calor do fundo para transporte meridional; acima, plumas convectivas atravessam a estratificação e levam o calor na vertical com desvio desprezível. Zeng e Jansen explicam, na seção 5, que esse critério (de desvio do calor) e o deles (de mecanismo dominante) medem coisas diferentes. O próprio título usa a imagem de "cabo de guerra".
- Pista não conferida e que não deve ser citada: possível tese da Universidade de Chicago com capítulo de título parecido (host não liberado).

### 5.3 Implicações e próximos passos apontados pela fonte

- Se a geometria da casca for medida melhor, ela ajuda a restringir a dinâmica do oceano (p. 2).
- Em Encélado e Titã, outro processo além do transporte oceânico seria necessário para manter o gelo mais fino nos polos (o resumo dá como exemplo a dissipação de maré dentro da casca; as conclusões citam aquecimento de maré heterogêneo, fluxo do gelo e possível estado não estacionário).
- Em Europa e Ganimedes, contrastes acima de dezenas de metros (Europa) ou de alguns metros (Ganimedes) seriam aplainados pelo oceano, a menos que sustentados por outros processos.
- Missões futuras podem restringir melhor as variações de espessura (sem nomes no artigo).

### 5.4 Contexto externo (CONTEXTO; conferido em matérias anteriores do Space Today ou conhecimento consolidado)

- A sonda Galileo, da NASA, orbitou Júpiter de 1995 a 2003 (como já publicado pelo Space Today em 9 e 13 de dezembro de 2026). A Cassini (NASA, ESA e Agência Espacial Italiana) chegou a Saturno em 2004 e operou até 2017; em 2005 descobriu os jatos de vapor e grãos de gelo do polo sul de Encélado (Space Today, 5 e 15 de dezembro de 2026).
- Europa Clipper, da NASA: lançada em 14 de outubro de 2024 num Falcon Heavy, do Centro Espacial Kennedy; entrada em órbita de Júpiter prevista para abril de 2030 (Space Today, 10 de dezembro de 2026). Juice, da ESA: lançada em abril de 2023; chegada a Júpiter prevista para julho de 2031; alvo principal é Ganimedes, e também vai observar Europa (Space Today, 10 e 21 de dezembro de 2026). Não atribuir essas missões aos autores.
- Petricca et al. (Nature): o Space Today, na matéria de 19 de dezembro de 2026 sobre a metanimina em Titã, deu a data de publicação como 17 de dezembro de 2025 (data não conferida por esta apuração). Na de 15 de dezembro, o oceano de Titã aparece como "suposto (embora contestado)". Não contradizer.
- Encélado e Titã orbitam Saturno; Europa e Ganimedes orbitam Júpiter. Ganimedes é a maior lua do Sistema Solar; Titã, a segunda (conhecimento consolidado). Raios usados no artigo: 252, 2575, 1561 e 2631 km (Tabela 1).
- O MITgcm é um modelo numérico de circulação de oceano e atmosfera, de código aberto, desenvolvido no MIT e muito usado em oceanografia (conhecimento consolidado; data de criação não confirmada aqui).
- Experimentos de laboratório com tanques giratórios aquecidos na borda e resfriados no centro ("dishpan experiments"), feitos nos anos 1950 por Dave Fultz na Universidade de Chicago e por Raymond Hide na Inglaterra, reproduziram turbilhões baroclínicos como os do tempo atmosférico (conhecimento consolidado; anos exatos não confirmados aqui). Possível ponte com a instituição dos autores, sem sugerir ligação entre os trabalhos.
- Matéria vizinha da mesma edição: circulação e oxigênio no oceano profundo da Terra (01-fossa-oceanica-oxigenio). Ponte possível com a circulação oceânica terrestre, sem importar números dela.

---

## 6. Lacunas para o leitor leigo (conceito, explicação correta, origem)

1. Luas geladas com oceano. FONTE: Galileo e Cassini revelaram oceanos subterrâneos em luas de planetas gigantes; em Encélado e Europa a água tocaria o interior rochoso, e reações água–rocha poderiam fornecer energia química para micróbios, por isso são alvos na busca por vida (p. 2). CONTEXTO: Encélado e Titã são luas de Saturno; Europa e Ganimedes, de Júpiter. A água fica líquida sob uma casca de gelo graças ao calor interno, em boa parte gerado por marés.

2. Casca de gelo e contraste de espessura entre equador e polo. FONTE: a casca não tem espessura uniforme; em Encélado, os dados da Cassini indicam gelo mais fino nos polos que no equador, por cerca de 15 a 25 km (p. 3). O que o artigo calcula é a DIFERENÇA de espessura entre equador e polo, não a espessura total. CONTEXTO: o gelo pode fluir lentamente, como geleiras, o que tende a apagar diferenças de espessura com o tempo (o artigo também diz que o fluxo do gelo aplaina as variações, p. 13).

3. Ponto de congelamento que cai com a pressão. FONTE: k_p = 7,61 × 10⁻⁸ K por pascal; sob gelo mais grosso a pressão na base é maior e a água ali congela a temperatura mais baixa; na simulação, o ponto de referência é −3,94 °C (p. 7–9). CONTEXTO: isso acontece porque o gelo comum é menos denso que a água líquida; a pressão favorece a fase mais densa, a líquida, e por isso é preciso esfriar mais para congelar. Pelas contas do dossiê, cada quilômetro a mais de gelo, com a gravidade de Europa, baixa o ponto de congelamento em cerca de 0,09 °C.

4. Flutuação (empuxo) e densidade. FONTE: a "buoyancy" b mede o quanto uma parcela de água tende a subir ou afundar; com α_T = 3 × 10⁻⁴ por kelvin na simulação, água mais fria é mais densa (p. 7–8). CONTEXTO: água mais densa que a vizinha afunda, mais leve sobe, como o ar quente de um balão. Em água doce a baixa pressão, abaixo de cerca de 4 °C, a relação se inverte (a água fica menos densa ao esfriar); o artigo menciona esse risco para um Encélado pouco salgado e exclui esses casos (p. 17–18).

5. Isopicnal. FONTE: "surfaces of constant density" (p. 3). CONTEXTO: são como curvas de nível da densidade; mover-se ao longo delas não exige trabalho contra a gravidade, por isso os turbilhões transportam calor e sal preferencialmente ao longo dessas superfícies.

6. Transporte meridional. FONTE: transporte de calor na direção norte–sul (p. 2). CONTEXTO: "meridional" vem de meridiano, as linhas que ligam os polos.

7. Convecção e o efeito da rotação. FONTE: com rotação forte, a convecção se organiza em colunas alinhadas com o eixo de rotação; dentro do cilindro tangente os movimentos convectivos seguem o eixo, e isso é a convecção oblíqua; ela leva calor para os polos (p. 3). Perto dos polos, eixo de rotação e gravidade quase coincidem (p. 22). CONTEXTO: convecção é o sobe e desce de fluido aquecido por baixo, como numa panela no fogão. Num corpo que gira depressa, a força de Coriolis "enrijece" o fluido ao longo do eixo (teorema de Taylor–Proudman), e as plumas, em vez de subirem na vertical local, sobem inclinadas, paralelas ao eixo. Daí "oblíqua": em latitudes médias, a coluna fica inclinada em relação ao "para cima" local.

8. Cilindro tangente. FONTE: "a virtual cylinder parallel to the rotation axis and tangent to the solid core" (p. 3). Fora dele, a convecção vira rolos equatoriais e o critério de estabilidade pode não valer. CONTEXTO/conta do dossiê: no oceano simulado, a borda do cilindro chega à superfície do oceano a cerca de 23° de latitude; só as latitudes mais altas ficam dentro dele.

9. Turbilhões baroclínicos. FONTE: redemoinhos movidos pelo gradiente de flutuação na superfície, transportam flutuação ao longo das isopicnais, levam calor do quente para o frio (aqui, para o equador), num quadro "similar to Earth's atmosphere" (p. 3). CONTEXTO: na Terra, os ciclones e anticiclones das latitudes médias (as frentes frias e quentes das previsões do tempo) nascem da instabilidade baroclínica, alimentada pela diferença de temperatura entre trópicos e polos; eles levam calor do equador para os polos. "Baroclínico" designa um fluido em que as superfícies de densidade e de pressão não coincidem, o que armazena energia que os redemoinhos liberam.

10. Efeito beta. FONTE: β ∼ 2Ω/R limita o tamanho dos turbilhões; na simulação, o comprimento de onda característico é de cerca de 99 km (p. 5, 9, 19). CONTEXTO: o efeito Coriolis é nulo no equador e máximo nos polos; essa variação com a latitude (o "beta") faz os redemoinhos crescerem até certo tamanho e depois se alongarem em jatos leste–oeste, como as faixas de Júpiter.

11. Lei de escala. FONTE: a Equação 11 diz como o contraste crítico cresce com o calor do fundo (potência 3/5), diminui com a expansividade térmica (−2/5), cresce com a rotação (1/5) e varia com raio, gravidade e profundidade (p. 7). CONTEXTO: fórmula que não dá o resultado exato, mas como uma grandeza aumenta ou diminui quando as outras mudam, com um fator numérico calibrado em simulações.

12. Modelo de circulação geral e parametrização. FONTE: MITgcm, equações não hidrostáticas numa casca esférica em rotação (p. 8); convecção oblíqua parametrizada (p. 9). CONTEXTO: modelo de circulação geral é um programa que divide o oceano em células e resolve as leis da física passo a passo; o que é menor que a célula não aparece e entra por "parametrização", uma regra simplificada que imita o efeito médio do fenômeno, como acontece com nuvens em modelos de clima.

13. Isostasia de Airy e de Pratt. FONTE: Airy: a topografia de grande comprimento de onda é compensada por deflexões da interface gelo–oceano (gelo mais alto em cima tem raiz mais funda embaixo); Pratt: compensada por variações laterais de densidade na casca; com Pratt, a topografia pode não criar gradiente de ponto de congelamento (p. 3). CONTEXTO: hipóteses formuladas em meados do século XIX para explicar a gravidade perto do Himalaia; a imagem é a de icebergs ou blocos flutuando: um bloco mais grosso afunda mais e sobe mais (Airy), um bloco menos denso flutua mais alto (Pratt).

14. Dissipação de maré. FONTE: o padrão do calor no fundo da simulação, com pico nos polos, segue o da dissipação de maré (Beuthe, 2013; Choblet et al., 2017) (p. 8); a dissipação dentro da casca é um dos processos que poderiam manter contrastes maiores (p. 2). CONTEXTO: a gravidade do planeta deforma periodicamente a lua em órbita levemente excêntrica; esse amassar e desamassar dissipa energia como calor, como um clipe de papel que esquenta quando é dobrado várias vezes.

15. Estratificação estável e instável. FONTE: o critério usado é (∂b/∂z) sin θ ao longo do eixo de rotação (positivo = estável), diferente do critério radial usual N² ≡ ∂b/∂r (p. 10); regime dos turbilhões se mais de 50% do volume dentro do cilindro tangente for estável (p. 12). CONTEXTO: estável é a água leve sobre a pesada, que resiste à mistura; instável, a pesada sobre a leve, que tende a virar.

16. Vento térmico e número de Rossby. FONTE: equilíbrio entre o cisalhamento ao longo do eixo e a variação de flutuação com a latitude (Equação D3); cisalhamento dividido por 2Ω dá o número de Rossby de cisalhamento, muito menor que 1 no interior desses oceanos (p. 23–24, 15). CONTEXTO: na Terra, a corrente de jato existe porque há diferença de temperatura entre equador e polo; número de Rossby pequeno significa que a rotação domina o movimento.

17. Número de Richardson. FONTE: Ri ≡ N²/Λ², estratificação dividida pelo quadrado do cisalhamento (p. 15). CONTEXTO: mede se a estratificação consegue resistir ao cisalhamento que tenta misturar o fluido.

18. Ajuste convectivo. FONTE: esquema tradicional que aumenta a mistura vertical onde a água fica instável (no teste, difusividade de 13,8 m² s⁻¹); não capta o transporte da convecção oblíqua para os polos (p. 20–22). CONTEXTO: é o modo clássico de representar convecção em modelos de oceano da Terra, onde a rotação pesa menos na convecção.

19. Preprint e revisão por pares. CONTEXTO: preprint é a versão que os autores divulgam antes da avaliação de especialistas independentes; o arXiv é um repositório público desses textos. Este artigo foi submetido ao JGR: Planets e ainda não passou por revisão concluída.

20. Escalas e unidades. CONTEXTO: W/m² (watt por metro quadrado) mede fluxo de calor; 0,2 W/m² é cerca de cinco mil vezes menos que o sol a pino na superfície da Terra, que chega a perto de 1.000 W/m² (conhecimento consolidado; conta do dossiê). Kelvin e grau Celsius têm o mesmo tamanho de degrau; as diferenças de ponto de congelamento simuladas vão de 0,00014 a 0,014 grau.

---

## 7. Ideias de analogias e de cenas de abertura

Analogias (fiéis à física):
1. Cabo de guerra: dois processos puxam o calor em sentidos opostos, um para os polos, outro para o equador; a espessura desigual do gelo dá força a um lado, o calor do fundo dá força ao outro. (O próprio trabalho concorrente de Wang, Kang e Li usa "tug-of-war" no título.)
2. Escada que não passa do teto: os turbilhões levam calor para cima fazendo a água subir e descer ao longo de superfícies inclinadas, e quanto mais íngremes elas ficam, maior o sobe e desce; mas esse deslocamento não pode passar da profundidade do oceano. Quando o calor do fundo exige mais do que esse teto permite, a convecção precisa entrar em cena. Variante: elevador com lotação máxima, em que o excedente vai pela escada.
3. A previsão do tempo sob o gelo: os turbilhões baroclínicos são parentes dos ciclones e anticiclones das latitudes médias da Terra, que levam calor dos trópicos para os polos; lá, a diferença de temperatura vem do Sol, e nas luas vem da espessura do gelo, que muda o ponto de congelamento da água de contato.
Complementares: a panela que gira (convecção num tanque giratório forma colunas paralelas ao eixo); o iceberg (isostasia: o gelo mais grosso afunda mais e tem "raiz" mais funda); a panela de pressão às avessas (a pressão eleva o ponto de ebulição da água; sob o gelo, baixa o de congelamento, porque o gelo é menos denso que a água).

Cenas de abertura:
1. As plumas de Encélado: em 2005 a Cassini viu jatos de vapor e grãos de gelo saindo das fraturas do polo sul, onde a casca é mais fina; embaixo, um oceano cujas correntes ninguém viu, e a pergunta de quem esculpe essa casca, o calor do fundo ou os redemoinhos do próprio oceano.
2. Um oceano de 120 km de profundidade num computador: no escuro sob o gelo de um mundo parecido com Europa, uma diferença de poucos milésimos de grau no ponto de congelamento entre o equador e os polos decide para que lado o calor viaja. (Deixar claro que é o oceano simulado, com parâmetros "amplamente representativos de Europa".)
3. O mapa do tempo: as frentes frias e os ciclones que cruzam as latitudes médias da Terra; a mesma física pode estar girando redemoinhos sob quilômetros de gelo em Encélado e Titã, e eles estariam desfazendo o desenho da casca que as sondas mediram.

---

## 8. Inventário visual

O PDF tem 10 figuras (Figures 1 a 6 no corpo; B1, C1, C2 e D1 nos apêndices) e três tabelas (1, A1 e B1, que não entram como figura). Todas as figuras foram extraídas, na ordem do PDF. A Figure 1 é vetorial (renderizada da página); as outras nove são imagens embutidas no PDF, extraídas na resolução original. A imagem de destaque do post do Astrobiology.com é um recorte da Figure 5 e não é usada. Crédito de todas: "Crédito: Zeng e Jansen (2026), preprint submetido ao Journal of Geophysical Research: Planets, arXiv:2612.31828 · CC BY 4.0". A página renumera as figuras (fig01 a fig10); nas legendas e no texto, não citar o número do artigo.

| Arquivo | Rótulo original | Página | Conteúdo resumido |
|---|---|---|---|
| fig01 | Figure 1 | 6 | Esquema da transição de regime (dois painéis) |
| fig02 | Figure 2 | 6 | Deslocamento vertical das isopicnais: simulações contra a escala |
| fig03 | Figure 3 | 9 | Configuração: gravidade, calor do fundo, ponto de congelamento |
| fig04 | Figure 4 | 10 | Transporte meridional, temperatura e estabilidade nas cinco simulações |
| fig05 | Figure 5 | 11 | Fluxo de calor e inclinação das isopicnais em latitudes médias |
| fig06 | Figure 6 | 14 | Mapa dos regimes com as quatro luas e as simulações |
| fig07 | Figure B1 | 20 | Tamanho dos turbilhões a meia profundidade |
| fig08 | Figure C1 | 21 | Teste com aquecimento do fundo dez vezes menor |
| fig09 | Figure C2 | 21 | Teste com o esquema de ajuste convectivo |
| fig10 | Figure D1 | 24 | Equilíbrio de vento térmico nas cinco simulações |

Legendas originais integrais:

- Figure 1 (p. 6): "Schematic of the regime transition. Blue lines represent isopycnals, green loops represent schematic baroclinic eddy motions along isopycnals, thin red arrows represent the meridional and vertical components of the baroclinic eddy buoyancy flux, and thick red arrows denote the prescribed bottom buoyancy flux. See text for details." Rótulos internos: (a) "Large ΔH_ice / Small B_bot", com De ∼ |s|Lβ; (b) "Small ΔH_ice / Large B_bot", com |s|Lβ ≳ D; eixos b_s contra lat (y); D, B_bot, B_r,BC, B_y,BC, Lβ.

- Figure 2 (p. 6): "Vertical isopycnal displacement. The horizontal axis shows the scaling B_bot^(3/5) β^(1/5) |∂_y b|^(−1), and the vertical axis shows the diagnostic from simulations for the RMS vertical isopycnal displacement, D_e. Circles indicate baroclinic-eddy-dominated simulations in Kang (2023), with the black line indicating the prediction with the fitted prefactor, k_D ≈ 5.1. Stars show the six baroclinic-eddy-dominated simulations in this study, including sensitivity tests. See Appendix B for the detailed diagnostic method." Rótulos das estrelas: 150 m; 50 m; 150 m, 0.1 B; 50 m, 0.1 B; 15 m, 0.1 B; 50 m, CA. Eixos de 0,3 a cerca de 4,5 km (horizontal) e de 1 a 100 km (vertical), logarítmicos.

- Figure 3 (p. 9): "Simulation setup. Panels (a)-(c) show the vertical gravity profile, the bottom heat flux profile, and the surface freezing point (relative to −3.94 °C), respectively. Panel (c) corresponds to the simulation with ΔH_ice = 150 m. For other simulations, the amplitude of the freezing point variation is scaled in proportion to ΔH_ice. In panels (b) and (c), the gray shading indicates the region outside the tangent cylinder."

- Figure 4 (p. 10): "Meridional heat transport and stratification. From left to right, the five columns correspond to simulations with ΔH_ice = 150, 50, 15, 1.5, and 0 m, respectively. Panels (a) show the vertically integrated meridional heat transport. Red, blue, purple, and black lines represent the transport by resolved eddies, parameterized slantwise convection, the combined contribution from background diffusion and mean circulation, and total transport, respectively (see Appendix D1 for details). Note that the resolved eddy contribution may include resolved convection and therefore cannot be attributed entirely to baroclinic eddies where the stratification is unstable. Gray shading indicates regions outside the tangent cylinder. Panels (b) show the zonal-mean temperature T, with gray dashed lines indicating the tangent cylinder. The magenta box indicates regions shown in Fig. 5. Panels (c) show the stability measure, (∂b/∂z) sin θ, where z denotes the direction along the rotation axis. Positive and negative values indicate stable and unstable stratification along the rotation axis, respectively. Black lines mark the zero contours. This criterion applies in the low-Rossby-number regime relevant to convection in icy moon oceans and differs from the conventional radial stability criterion, N² ≡ ∂b/∂r. Regions outside the tangent cylinder are masked in (c) because the stability criterion for slantwise convection may not apply there (Zeng & Jansen, 2025)." Rótulos internos: legenda "Sum, SL flux, Eddy flux, Others"; frações estáveis 96.2%, 78.7%, 38.2%, 2.1%, 1.2%.

- Figure 5 (p. 11): "Heat flux and isopycnal slopes. Shading and black contours show the zonal-mean, time-averaged temperature. Gray contours mark ∂b/∂z sin θ = 0, i.e., boundaries between stable and unstable stratification. Contour labels in (a)–(c) give the isopycnal slope s at mid-depth (r = 1490 km), and green arrows show the total heat flux. The aspect ratio of the plots represents the realistic aspect ratio at mid-depth of the ocean." Rótulos de inclinação: (a) −0,63, −0,54, −0,57, −0,37, −0,45, −0,41, −0,38, −0,39, −0,46, −0,4, −0,38; (b) −2,6, −1,2, −0,99, −2,2, −1,8, −1,9, −2, −1,6, −1,7, −1,2, −1,4, −1,7, −2, −1,2, −1,7; (c) 4,4, 12, 2,6, 38, −7,7, −6, −45, 4,6, 36, 6,1, 3,1. Latitudes de cerca de 33° a 60°.

- Figure 6 (p. 14): "Ocean heat transport regimes for different icy moons. The horizontal axis shows the critical equator-to-pole ice thickness contrast ΔH_ice,c predicted by Equation 11. The vertical axis shows the equator-to-pole ice shell thickness contrast, ΔH_ice, from simulations or inferred from observational constraints for icy moons. The black one-to-one line marks the estimated transition between the baroclinic-eddy-dominated regime above the line and the slantwise-convection-dominated regime below it. Shaded rectangles indicate the parameter ranges considered for each moon. The horizontal ranges are calculated using the planetary parameters listed in Table 1. The vertical ranges are based on observationally constrained models: Enceladus from Hemingway and Mittal (2019); Europa from Nimmo et al. (2007); Titan from Soderlund et al. (2020); and Ganymede spans the full plotted vertical range because no observational constraint on its equator-to-pole thickness contrast is adopted (cf. Sections 1 and 4 for details). Markers denote simulation results. Marker shapes distinguish the simulations: stars for this study, circles for Kang (2023), and squares for Kvorka and Čadek (2024). Marker colors indicate the fraction of the ocean volume within the tangent cylinder that is stably stratified along the rotation axis. Red and blue indicate baroclinic-eddy-dominated and slantwise-convection-dominated regimes, respectively, with white indicating the 50% threshold between the two regimes. For clarity, markers for sensitivity experiments that share the same coordinates as their corresponding control experiments are slightly offset and plotted behind the control markers. The simulations with ΔH_ice = 0 m are not shown on the logarithmic vertical axis. Slantwise convection dominates heat transport in these simulations, consistent with the theoretical prediction." Leitura do gráfico: eixos de 10⁻² a 10⁶ m; rótulos internos "Baroclinic Eddies Dominated", "Slantwise Convection Dominated", Enceladus, Titan, Europa, Ganymede; o retângulo de Europa vai do pé do gráfico até cerca de 7 × 10³ m (só limite superior); os círculos de Kang (2023) ficam em torno de 4,5 km de contraste imposto; os quadrados de Kvorka e Čadek ficam entre cerca de 500 m e 3 km de contraste, à direita da diagonal.

- Figure B1 (p. 20): "Eddy size at mid-latitudes and mid-depth. Color shading shows the temperature anomaly from the zonal mean (T_e), and arrows show the horizontal velocity. From left to right, the meridional eddy sizes diagnosed from EKE are labeled in the upper-left corner, corresponding to latitude at this radius (r = 1490 km) as 5.62°, 4.46°, 3.54°, 3.00°, and 3.08°." Rótulos: L_e = 146, 116, 92, 78 e 80 km; setas de referência de 3e-3 m s⁻¹ (150, 50 e 15 m) e 2e-3 m s⁻¹ (1,5 e 0 m); anomalias de temperatura na escala de 10⁻⁴ K.

- Figure C1 (p. 21): "Sensitivity test with decreased B_bot. The same as Fig. 4, but with B_bot reduced by a factor of 10, and with a coarser resolution of 0.5° in the horizontal direction. From left to right, the four columns correspond to ΔH_ice = 150, 50, 15, and 1.5 m, respectively. Here, we combine the heat transport by the mean circulation and resolved eddies into the total advective contribution." Frações estáveis: 93.6%, 83.5%, 64.3%, 29.9%.

- Figure C2 (p. 21): "Sensitivity test with a different convection scheme. The same as Fig. 4, but with the “convective adjustment” (CA) scheme, and a coarser resolution of 0.5° in the horizontal direction. Here, we combine the heat transport by the mean circulation and resolved eddies into the total advective contribution." Colunas: 50, 15 e 1,5 m (CA); frações estáveis 79.9%, 40.1%, 14.1%.

- Figure D1 (p. 24): "Thermal wind balance in the simulations. From top to bottom, the rows correspond to simulations with ΔH_ice = 150, 50, 15, 1.5, and 0 m, respectively. The first column shows the zonal-mean zonal velocity u. The color scale is saturated outside the tangent cylinder to better illustrate the mid-latitude jets. The second column shows the diagnosed shear along the rotational axis, ∂u/∂z. The third column shows the thermal wind prediction, −(1/2Ωr)(∂b/∂θ). The fourth column shows the diagnosed shear minus the predicted shear. All shear values are normalized by 2Ω to represent shear-based Rossby numbers. Black dashed lines indicate the tangent cylinder."

Sugestão de uso: a Figure 6 (fig06) é a principal para o leitor (o mapa dos regimes com as quatro luas); a Figure 1 (fig01) explica o mecanismo; a Figure 4 (fig04) mostra a inversão do transporte entre 150 m e 0 m. A ordem de entrada na página segue a do PDF.
