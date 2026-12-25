# Dossiê — Núcleo, manto e proteção magnetosférica de nove exoplanetas rochosos (Hart, 2026)

**Registro da fonte**

- Título: "First-Order Geophysical Modeling of Core Size, Mantle Lithology, and Magnetospheric Shielding for Selected Rocky Exoplanets".
- Autor único: Roger M. Hart, Department of Physics and Engineering, Community College of Rhode Island, Lincoln, Rhode Island (EUA) (p. 1). O texto inteiro está na primeira pessoa do singular ("I tested", "I compared").
- Registro: arXiv:2612.27503v1 [astro-ph.EP], com categoria cruzada physics.geo-ph. Enviado ao arXiv em 16 de dezembro de 2026, às 20h31min49 UTC; só existe a versão 1 (3.782 KB). DOI do arXiv: 10.48550/arXiv.2612.27503.
- Estágio: preprint sem revisão por pares. O registro do arXiv não tem campo de comentários, nem referência de revista, nem DOI de revista. O PDF não diz a que periódico o trabalho foi submetido.
- O cabeçalho do PDF diz "Draft version December 18, 2026 / Typeset using LaTeX twocolumn style in AASTeX7.0.1". É o modelo de diagramação da AAS e não indica revista. A data do cabeçalho difere da data de envio (ver seção 9).
- Licença da versão do arXiv: CC BY-NC-ND 4.0.
- PDF: 47 páginas. Há 5 figuras (páginas 17 a 21) e 6 tabelas (páginas 10, 22–24, 25–29, 30–34, 35–38 e 39–47). Não há resumo gráfico nem figura de apêndice, e nenhum material suplementar acompanha o registro.
- Financiamento: NASA Rhode Island Space Grant, prêmio 80NSSC20M0053, subprêmio 00002512. Conflito de interesses: o autor declara não ter nenhum (p. 12).
- Pauta: post do Astrobiology.com de 24 de dezembro de 2026, assinado por Keith Cowing. O post reproduz o resumo do arXiv, que é a versão curta e não traz os exemplos PREM e SWMF que aparecem no resumo do PDF, e aponta para o DOI e para a página do arXiv. Na fórmula, o post achata os expoentes ("M∝R11/3c").

---

## 1. Fato central

Em um preprint enviado ao arXiv em 16 de dezembro de 2026, ainda sem revisão por pares, Roger M. Hart, do Departamento de Física e Engenharia do Community College of Rhode Island (EUA), usou 20.000 sorteios de Monte Carlo por planeta para simular como o tamanho do núcleo metálico afeta a capacidade do campo magnético de nove exoplanetas rochosos escolhidos por ele de manter o vento estelar fora da atmosfera. Os planetas são 55 Cancri e, HD 219134 b e c, Kepler-442b, LHS 1140 b, Proxima Centauri b e TRAPPIST-1e, f e g. O modelo supõe que todos têm dínamo ativo e recalcula os núcleos exigindo que o ferro do planeta seja conservado.

Com essa exigência, a fração de massa dos núcleos cai de 0,400–0,517 para 0,166–0,202. Os campos modelados enfraquecem, e a fração de sorteios em que a magnetopausa fica além de dois raios planetários diminui em todos os nove planetas.

O próprio autor ressalva que passar nesse teste "só mostra que exoplaneta examinar mais a fundo". Nenhum campo foi medido, e o modelo não indica sobrevivência da atmosfera nem habitabilidade.

---

## 2. Inventário de dados (na ordem da fonte)

### 2.1 Resumo (p. 1)

- Contexto, nas palavras do autor: exoplanetas terrestres são casos interessantes de modelagem geofísica "primarily for their aspects of being fringe cases and for habitability".
- Premissa: a capacidade de um planeta rochoso de manter o vento estelar longe da atmosfera depende em parte do tamanho do núcleo metálico.
- Desenho do estudo: o modelo supõe dínamo ativo e compara sete modelos de interior para nove exoplanetas, com 20.000 sorteios de Monte Carlo pareados por planeta.
- Fora da amostra principal, o autor analisa em separado oito casos de comparação e cinco corpos do Sistema Solar.
- O autor chama os resultados de "first-order estimates", ponto de partida para modelos mais completos de interior (por exemplo, os baseados no PREM, Preliminary Reference Earth Model) e de magnetosfera (por exemplo, o SWMF, Space Weather Modeling Framework). Os dois exemplos só existem no resumo do PDF; o resumo do arXiv não os traz.
- Exigir balanço de massa de ferro e níquel "a seco" reduz a fração de massa do núcleo de 0,400–0,517 para 0,166–0,202, e os nove mantos ficam no campo do peridotito. Isso vale para o modelo C1.
- Núcleos menores dão campos modelados mais fracos, e menos sorteios liberam o limite atmosférico de dois raios planetários.
- Nas duas maiores super-Terras da amostra, a fração de liberação cai de 66,1% para 26,4% em 55 Cancri e e de 55,1% para 17,3% em LHS 1140 b.
- Fixar o "fator de casca termodinâmico" muda a escala do momento de dipolo de M ∝ Rc^(11/3) para M ∝ Rc^3. Isso derruba ainda mais a liberação nesses dois planetas (16,9% e 11,3%) e a eleva nos planetas de núcleo pequeno, como TRAPPIST-1e (de 0,4% para 2,3%).
- A pressão do vento estelar foi a entrada que mais contribuiu para a incerteza entre as entradas da linha de base.
- Reduzir o dipolo a um décimo da força baixa a liberação até de Kepler-442b, o planeta de maior margem nominal, de 99,5% para 34,1%.
- Fecho do resumo: passar no teste "really only shows what exoplanet to examine further". A ressalva vem na mesma frase (ver citações).
- Palavras-chave: rocky exoplanets; planetary interiors; planetary dynamos; magnetospheric shielding; mantle lithology; comparative planetology.

### 2.2 Introdução (pp. 1–3)

- Massa e raio determinam a densidade média, mas planetas com proporções muito diferentes de metal, silicato e voláteis podem ocupar a mesma região do diagrama massa–raio. O autor cita Seager et al. 2007, Sotin et al. 2010, Zeng & Sasselov 2013 e Van Hoolst et al. 2019 (p. 1).
- Fração do núcleo, composição do manto, pressão interna, estado de oxidação, elementos leves e camadas de voláteis geram muitos interiores possíveis para o mesmo planeta (Unterborn et al. 2016; Suissa et al. 2018; Baumeister et al. 2025) (p. 1).
- Zona habitável e temperatura de equilíbrio são métricas úteis de primeira ordem, mas não estabelecem sozinhas se o planeta retém atmosfera, mantém ambientes aquosos ou desequilíbrios químicos (pp. 1–2).
- O autor lista fatores de habitabilidade com a ressalva "including but certainly not limited to": inventário inicial de voláteis, composição da atmosfera, gravidade de superfície, histórico de impactos, fusão do manto e desgaseificação, sequestro na crosta, troca superfície–interior e eficiência acumulada da perda atmosférica (p. 2).
- Habitabilidade como processo estelar e geofísico interativo (Kopparapu et al. 2020; Spohn et al. 2026) (p. 2).
- Triagens orbital, composicional e climática não estabelecem habitabilidade sustentada (Barnes et al. 2015; Hill et al. 2023; Jiang et al. 2024) (p. 2).
- Planetas de anãs M temperadas podem sofrer exposição aumentada a XUV e partículas (Ribas et al. 2016; Kubyshkina et al. 2026; Segura et al. 2026) e pressões de vento variáveis (Vidotto et al. 2013; Garraffo et al. 2016, 2017, 2022) (p. 2).
- Perda de água na pré-sequência principal (Luger & Barnes 2015) (p. 2).
- O campo planetário escala aproximadamente com a raiz cúbica do fluxo de empuxo (Olson & Christensen 2006). A potência convectiva controla sobretudo a intensidade do campo, e a rotação, sua estrutura (Christensen 2010) (p. 2).
- Estimativas de teto da intensidade do campo não preveem sua evolução no tempo geológico (López-Morales et al. 2011; McIntyre et al. 2019) (p. 2).
- Um campo forte nem sempre protege melhor: pode interceptar mais potência do vento e, em alguns casos, aumentar o escape pelas regiões polares (Gunell et al. 2018; Blackman & Tarduno 2018) (p. 2).
- Planetas sem dínamo podem formar barreiras magnéticas induzidas (Brain et al. 2024) (p. 2).
- Abundâncias estelares de Fe, Mg e Si dão as restrições iniciais da composição de planetas rochosos (Unterborn et al. 2016; Hinkel & Unterborn 2018; Putirka & Rarick 2019). Diferenças entre medições e os efeitos da formação e da diferenciação limitam esse uso (Hinkel et al. 2014, 2016; Dorn et al. 2017; Baumeister et al. 2025) (p. 2).
- Modelos baseados no PREM já foram estendidos para estimar propriedades magnéticas de interiores secos e ricos em água (Rodríguez-Mozos & Moya 2022) (p. 2).
- Procedimento declarado: supor dínamo ativo com potência convectiva especificada, estimar o dipolo relativo ao da Terra e calcular a distância da magnetopausa equilibrando a pressão magnética do planeta com a pressão externa (p. 2).
- Equação (1): Ssh = Rmp/Ratm > 1, em que Ratm é o raio de interação atmosférica adotado. Valor acima de 1 indica magnetopausa fora do limite (p. 2).
- O modelo não considera reconexão magnética, precipitação de partículas nem escape atmosférico (Nichols & Milan 2016; McIntyre et al. 2019; Brain et al. 2024) (pp. 2–3).
- Os modelos de atmosfera publicados não dão um limite atmosférico único e definido de forma consistente para todos os planetas (p. 3).
- Seleção: o autor "filtered and selected interesting rocky exoplanets". τ Ceti e entra como controle (Feng et al. 2017; Figueira et al. 2025), e os planetas de Kepler-11 como representantes de condições ricas em voláteis (Lissauer et al. 2013; Kubyshkina et al. 2019) (p. 3).
- Antecedente direto: Zuluaga et al. 2013. "The present study extends this type of comparison" (p. 3).
- Implementação em Python/NumPy (p. 3).
- Os sete modelos: L0 (linha de base, que preserva a composição e as premissas de interior originais); C1 (geoquímica–núcleo com conservação de massa, por balanço de Fe–Ni); P1–P3 (intermediários, que testam associação das fontes, amostragem e fração do núcleo fixa ou variável); C2–C3 (sensibilidade à partição do Fe) (p. 3).
- Escala de dínamo normalizada (Christensen & Aubert 2006; Christensen et al. 2009). A modelagem supõe núcleo condutor em convecção, dínamo ativo e componente de dipolo (p. 3).
- Matriz fatorial: objeto, ramo estrutural, lei de campo, amplitude do dipolo e limite atmosférico. Os conjuntos ficam separados e sem pesos (p. 3).

### 2.3 Materiais e métodos (pp. 3–8)

**Amostra (seção 2.2, pp. 3–4)**

- Fontes dos dados: literatura e NASA Exoplanet Archive (Akeson et al. 2013; NASA Exoplanet Science Institute 2026).
- Organização: cinco grupos, com nove "rocky/maximum-rocky endmembers" na amostra principal.
- Kepler-442b tem massa inferida (Torres et al. 2015).
- Proxima b tem massa mínima por velocidade radial e raio inferido (Anglada-Escudé et al. 2016).
- LHS 1140 b entra como caso "maximum-rocky", embora haja indícios de muitos voláteis ou água (Cadieux et al. 2024; Damiano et al. 2024).
- Fontes dos parâmetros: HD 219134 b/c, solução asterossísmica revisada de Li et al. 2025; TRAPPIST-1e/f/g, Agol et al. 2021.
- Kepler-11 b–g servem para testar resultados enganosos de pressão magnética quando se aplica interior rochoso a planetas ricos em voláteis.
- τ Ceti: "the observations by Echelle SPectrograph for Rocky Exoplanets and Stable Spectroscopic Observations (ESPRESSO) does not support the detectable 3.93M⊕, 162-day signal; the 636-day candidate remains below detection limits" (Figueira et al. 2025). O autor diz que esses planetas "are more speculative, but I still included them".
- Corpos de referência: Terra, Vênus, Marte, Mercúrio e Ganimedes servem como checagem empírica do estado magnético. Ficam fora dos rankings de composição estelar.
- Abundâncias: dados do catálogo Hypatia (Hinkel et al. 2014, 2016), compilações externas "incomplete or inconclusive", composições "scaled-solar" atribuídas e marcadores do Sistema Solar. O autor optou por composições solares escalonadas que preservam a metalicidade adotada com razões Fe/Mg/Si solares.

**Linha de base L0 e química (seção 2.3, pp. 4–5)**

- Densidade: ρp = ρ⊕ (Mp/M⊕)/(Rp/R⊕)^3, com ρ⊕ = 5,513 g/cm³.
- Raio do núcleo reescalado com a fração do núcleo fixa: Rc,0 = Rc,src (Mp/Mp,src)^(1/3).
- Frações de ferro: f_Fe^core = MFe,core/MFe,bulk (ferro do núcleo sobre o ferro total) e α_Fe^BSP = MFe,BSP/MFe,bulk (ferro do "planeta silicático total"). A soma é 1. Fora de [0, 1], os valores são mascarados.
- Razão litológica de Putirka & Rarick (2019): Rlith = (FeO + MgO)/SiO2, aplicada às porcentagens em massa dos óxidos.
- Classes de rocha do manto: piroxenito normativo em quartzo (Rlith < 0,62); piroxenito (0,62 ≤ Rlith < 0,85); peridotito (0,85 ≤ Rlith < 1,8); peridotito normativo em magnésio-wüstita (Rlith ≥ 1,8).
- Abundâncias normalizadas pelo silício como proxy da química total. Deslocamentos uniformes de [i/H] se cancelam.
- Razões de concentração de cátion: q_Fe^cat = 0,494 e q_Ni^cat = 0,08 em C1. O multiplicador do fluxo de calor na fronteira núcleo–manto é qf.
- Óxidos considerados: FeO, Na2O, MgO, MnO, Al2O3, SiO2, CaO, NiO, TiO2, Cr2O3 e K2O. O oxigênio é atribuído estequiometricamente.
- CMF_C1 = (kFe + kNi)/(1 + O) e XFe,core = kFe/(kFe + kNi) (Eq. 13). Massas negativas são rejeitadas.
- P1–P3 pareiam massa do planeta, massa do núcleo e raio do núcleo a partir de uma coluna "Fe in Core kg", interpretada como massa total do núcleo. A densidade do núcleo vem de médias de igual peso (Eq. 16).
- C1: Rc,C1 = (3 CMF_C1 Mp/(4π ρc,P))^(1/3) (Eq. 17). Na lei A0: Rc ∝ (CMF Mp/ρc)^(1/3); M ∝ Rc^(11/3) qf^(1/3); Bsurf ∝ (CMF Mp/ρc)^(11/9) qf^(1/3) Rp^(−3); Ssh ∝ (CMF Mp/ρc)^(11/27) qf^(1/9) Rp^(−1) Pext^(−1/6) ξatm^(−1) (Eq. 18).

**Lei de campo A0 e pressão externa (seção 2.4, p. 5)**

- A0 usa a área da fronteira núcleo–manto como proxy da potência convectiva: Pconv = Pconv,⊕ (Rc/Rc,⊕)^2 (Eq. 19).
- Bdip/Bdip,⊕ = (Pconv/Pconv,⊕)^(1/3) (Eq. 20) e M/M⊕ = (Bdip/Bdip,⊕)(Rc/Rc,⊕)^3 (Eq. 21). M aqui é o momento magnético (ℳ no PDF), não a massa. O desligamento do dínamo faz M = 0.
- Campo equatorial de superfície: Bsurf = 31,2 µT (M/M⊕)(R⊕/Rp)^3 (Eq. 22).
- Pressão magnética: Pmag = (Bsurf × 10^−6)^2/(2µ0) (Eq. 23). Com momento fixo, Pmag ∝ Rp^−6.
- Pressão externa: Pext,0 = 2,0 × 10^−9 Pa × W⋆ × (1 UA/a)^2 (Eq. 24). O peso W⋆ vale 1 para estrela G, 2 para K, 50 para M e 100 para anã M ultrafria.
- Faixa sorteada: de 0,1 a 10 vezes Pext,0. Em múltiplos da pressão terrestre de referência, de 2 × 10^3 a 2 × 10^6 para Proxima b e de 10^3 a 10^5 para TRAPPIST-1e, f e g (Garraffo et al. 2016, 2017, 2022).
- Razão de pressões: E = Pext,0/Pmag (Eq. 25). Escore de equilíbrio: SP = 1/(1 + E) (Eq. 26).
- Distância da magnetopausa: Rmp/Rp = E^(−1/6) (Eq. 27). Com Rmp/Rp ≤ 1, a magnetopausa alcança a superfície.

**Lei F1 e comparação controlada (seção 2.5, pp. 5–6)**

- Escala por fluxo de energia (Christensen & Aubert 2006; Christensen et al. 2009): Brms²/(2µ0) = cB fohm ρc^(1/3) (F q0)^(2/3), em que F é o fator de casca termodinâmico (Eq. 28).
- Normalização com r = Rc/Rc,ref, u = Rp/R⊕ e qf = q0/q0,ref (Eq. 29).
- Na A0, F/Fref = r² e Bsurf^A0/Bsurf,ref = r^(11/3) u^(−3) qf^(1/3) (Eq. 30). Com d e fohm fixos, o expoente é 11/3.
- Na F1, F é fixo e Bsurf^F1 = 31,2 µT r³ u^(−3) qf^(1/3) (Eq. 31).
- As duas leis usam Rc,ref = 3.850 km e Bsurf,ref = 31,2 µT; a coordenada do gráfico é 30 µT.
- Razões F1/A0 (Eq. 32): campo e momento r^(−2/3); pressão magnética r^(−4/3); margem r^(−2/9). F1 dá campo mais forte para Rc < 3.850 km e mais fraco para Rc > 3.850 km.
- Amplitude (seção 2.5.1, Eq. 33): L0 e C1 testam ηB = 0; 0,1; 0,3 e 1 nas duas leis. A margem escala com ηB^(1/3) e a pressão crítica com ηB². Com ηB = 0, distância e liberação desaparecem e a geometria das calotas fica indefinida.

**Limites atmosféricos e proteção (seção 2.6, p. 6)**

- Ratm = Rp + hatm e ξatm = Ratm/Rp = 1 + hatm/Rp (Eq. 34).
- Proxima b usa uma exobase modelada a cerca de 200 km para uma atmosfera tipo Vênus de 1 bar dominada por CO2, excluindo coroas (Lee et al. 2021).
- Valores genéricos de ξatm: 1,01; 1,05; 1,10; 1,25; 1,50 e 2,00 (Eq. 35).
- Margem: Ssh = (Rmp/Rp)/ξatm = E^(−1/6)/ξatm (Eq. 36). Pressão crítica: Pext,crit = Pmag ξatm^(−6) (Eq. 37). O critério de liberação Ssh > 1 equivale a Pext < Pext,crit.
- Fração de liberação: fsh = N(Ssh > 1)/Ndraw (Eq. 38).
- Calotas polares abertas num dipolo axissimétrico ideal: θpc = arcsin(Ssh^(−1/2)) (Eq. 39). Fração aberta: fopen = 1 − cos θpc; fração fechada: fclosed = cos θpc (Eq. 40). Com Rmp ≤ Ratm, essas grandezas ficam indefinidas ("boundary_not_cleared").
- Efeitos excluídos: reconexão, orientação, inclinação, multipolos, regime de Alfvén, variabilidade orbital e correntes da magnetopausa.

**Estatística (seção 2.7, p. 7)**

- 20.000 sorteios por exoplaneta e caso de controle (NumPy PCG64, semente 20260811) (Helton et al. 2006).
- Massa e raio vêm de distribuições normais assimétricas cortadas em 0,01 massa terrestre e 0,1 raio terrestre.
- CMF ~ N(CMF0, (0,25 CMF0)²), cortada em [0,03; 0,80].
- qf é sorteado log-uniforme em [0,1; 10]; a pressão também é log-uniforme.
- Na reescala do núcleo a densidade fica fixa (Eq. 41). A0 usa Pconv = Pconv,⊕ (Rc/Rc,⊕)² qf (Eq. 42).
- Saídas: percentis 16/50/84 de Bsurf, log E, Rmp/Rp, Ssh e log10 Ssh; liberação da superfície f(Rmp > Rp) = N/20.000 (Eq. 43); fsh.
- Sensibilidade: correlação de Spearman com log10 Ssh (Spearman 1904) e larguras 16–84 de um fator por vez.
- L0 e P1 cortam os sorteios nos limites. P2 condiciona massa e raio acima dos limites inferiores e trunca a CMF. P3 usa CMF fixa pareada às fontes. C1–C3 fixam a CMF derivada da química, porque variações independentes de 25% quebrariam o balanço de massa.
- C2 e C3: q_Fe^cat = 0,2 e 0,8, contra 0,494 da linha de base, com Ni, densidade e forçante fixos.
- Ramos revisados exigem geometria finita positiva, 0 ≤ CMF < 1, Rc < Rp e núcleo mais denso que o manto (Eq. 44). Fração com máscara de validade: Eq. 45.
- Para Proxima b, ξatm = 1 + 200 km/Rp, o que pode mudar a ordem dos planetas em relação aos ξatm fixos.
- Comparações pareadas (seção 2.7.1): A0 e F1 usam os mesmos sorteios e a mesma máscara. Intervalos de Clopper–Pearson medem o erro finito de Monte Carlo. Derivadas logarítmicas de Ssh: 11/27 (A0) ou 1/3 (F1) para massa ou CMF; −1 para o raio; 1/9 para o fluxo de calor; −1/6 para a pressão.

**Verificação (seção 2.8, p. 7)**

- Confere a pressão magnética, o equilíbrio do dipolo, a equivalência pressão–liberação e a geometria das calotas (sin²θpc = Ratm/Rmp; fopen + fclosed = 1).

**Premissas e limitações (seção 2.9, pp. 7–8)**

- Ver a seção 4 deste dossiê. A verificação estabelece "computational consistency with archived outputs". Entradas de incerteza incompletas, código original e vetores de sorteios indisponíveis "limit reproducibility".

**Fluxo de trabalho com IA (seção 2.10, p. 8)**

- "Following the AAS guidelines on AI and large language models ( American Astronomical Society 2026), I used ChatGPT (GPT-6) for Python computation, data processing, uncertainty analysis, figure code, and manuscript drafting, chiefly of the methods."
- O autor afirma que todos os resultados derivam dos dados, equações e premissas relatados, que "no data were generated by AI" e que assume total responsabilidade.
- Nos agradecimentos (p. 12), a ferramenta aparece como "OpenAI ChatGPT (GPT-6 Pro; accessed 2026 November)", que ajudou na edição de linguagem, no rascunho de código Python, em checagens de consistência numérica e na preparação preliminar de figuras e tabelas.

### 2.4 Resultados (pp. 9–10)

**Abertura (p. 9)**

- Na lei A0, trocar L0 por C1 reduziu a liberação a 2 Rp nos nove planetas principais.
- 55 Cancri e: de 0,66130 para 0,26390. Kepler-442b: de 0,99930 para 0,99300.

**Partição do ferro e capacidade magnética (seção 3.1, p. 9)**

- Só TRAPPIST-1f e g respeitavam o orçamento de ferro de L0 (f_Fe^core = 0,949 e 0,932, respectivamente). As outras sete razões passavam de 1 e foram excluídas das estimativas de partição.
- C1 conservou o Fe e reduziu a CMF nominal de 0,400–0,517 para 0,1659–0,2021.
- Os nove mantos de C1 caíram no campo do peridotito. Só 55 Cancri e e HD 219134 b/c usaram razões refratárias da própria estrela.
- 55 Cancri e: substituir a média das componentes A e B (L0) pela receita C1 só com a componente A deslocou Rlith de 1,196 para 1,118 e Ol/Opx/Cpx de 0,549/0,352/0,099 para 0,432/0,485/0,082.
- C2 e C3 mudaram a CMF e Rlith, mas não as coordenadas minerais normalizadas.
- Com q_Fe^cat = 0,2 (C2), a composição solar escalonada compartilhada por seis planetas passou para o campo do piroxenito (Rlith = 0,808) e deu resíduo negativo de FeO.
- Núcleos menores de C1 deram campos nominais mais fracos nas duas leis. Na A0, Bsurf ∝ (CMF/ρc)^(11/9) e Rmp ∝ (CMF/ρc)^(11/27).

**Pressão e extensão da atmosfera (seção 3.2, p. 9)**

- Com ξatm = 1,10, a Pext,crit nominal de L0/A0 vai de 1,47 × 10^−4 Pa (TRAPPIST-1e) a 7,23 × 10^−4 Pa (55 Cancri e).
- Kepler-442b tem a maior margem (Ssh = 4,84) "because its assumed external pressure was lowest".
- TRAPPIST-1e: a pressão externa nominal (2,34 × 10^−4 Pa) passava do teto de amostragem (2,00 × 10^−4 Pa). Por isso Ssh = 0,93 a 1,10 Rp, embora 17.033 dos 20.000 sorteios tenham liberado esse limite.
- TRAPPIST-1e, f e g: as distâncias medianas (1,51–1,60 Rp) superam as nominais (1,02–1,26 Rp). A liberação nominal falha primeiro em ξatm = 1,05, 1,25 e 1,50, respectivamente.
- Proxima b: Rmp/Rp nominal de 1,45, acima da mediana de 1,20. Com o raio inferido, 65,4% dos sorteios liberaram a superfície. A 1,10 Rp, a margem nominal é Ssh = 1,32, mas o percentil 16 fica abaixo de 1; só 11.415 sorteios liberaram (fsh = 0,571). A liberação nominal falha em ξatm = 1,50.
- Proxima b com atmosfera de CO2 de 1 bar ("one possible case"), exobase modelada a cerca de 200 km abaixo da coroa quente de oxigênio (Lee et al. 2021; Ribas et al. 2016): ξatm nominal = 1,0308, Ssh = 1,405 (mediana 1,162), liberação 0,629 (não liberação 0,371).

**Lei de campo e amplitude do dipolo (seção 3.3, p. 9)**

- O teste de densidade de C1 manteve os 20.000 sorteios, exceto em HD 219134 c e b (19.996 e 19.998 válidos).
- A 2 Rp, F1 elevou a contagem de liberações de C1 de 27 para 101 em Proxima b e de 71 para 468 em TRAPPIST-1e.
- As medianas das calotas de C1/A0 para TRAPPIST-1f e g se apoiam em só 185 e 277 sorteios liberados.
- Kepler-442b ganhou 39 liberações líquidas (0,00195) com F1, apesar do campo nominal mais fraco.
- Dipolo de C1/F1 a ηB = 0,3: liberação a 2 Rp de 0,78780 para Kepler-442b e 0,13928 para HD 219134 c. A Tabela 6 dá ainda 0,02125 para HD 219134 b, valor que o texto não menciona.
- Com ηB = 0,1, só Kepler-442b tem liberações (0,34085). Com amplitude zero, a liberação intrínseca é impossível por construção. O texto cita "originally Data S17".
- A pressão externa ficou em primeiro lugar para log10 Ssh nos nove casos de L0/A0. Em oito planetas, a pressão sozinha deu largura 16–84 de 0,226–0,228 dex e correlação absoluta de Spearman de 0,738–0,776. Em Proxima b, 0,341 dex e 0,874. O fluxo de calor vem em segundo lugar, seguido da CMF.

**Casos de comparação e checagens numéricas (seção 3.4, p. 9)**

- Entre os oito casos de comparação, τ Ceti f teve o menor E nominal, condicionado ao sinal disputado de 636 dias e ao raio inferido. O sinal desfavorecido de 162 dias de τ Ceti e serviu de controle. Os dois deram coordenadas de olivina negativas.
- Kepler-11: o planeta f exigiu a maior correção de raio. Usar 1 R⊕ em vez de 2,49 R⊕ inflava a pressão magnética por um fator de 238 (2,38 dex). Valores corrigidos: Bsurf = 2,08 µT, Pmag = 1,72 × 10^−6 Pa, log E = −1,730, Rmp/Rp = 1,94.
- Sistema Solar: "Earth and Ganymede sustain dynamos, Mercury has a weak field despite its large core, and Venus and Mars lack present global dynamos" (Stevenson 2003; Kivelson et al. 2002; Brain et al. 2024). Esses cinco corpos ficam fora dos rankings.
- Robustez: trocar a semente (20.000 sorteios) mudou a liberação em no máximo 0,01085; subir para 100.000 sorteios, em no máximo 0,00605. Os dois máximos ocorreram em TRAPPIST-1f, em C1 com ξatm = 1,10.

### 2.5 Tabela 1 (p. 10), na íntegra

A legenda diz: "Values rounded to 1.000 can include failures".

**(a) Composição de C1**

| Fonte das abundâncias | Planetas | CMF | XFe,core | Rlith |
|---|---|---|---|---|
| 55 Cancri A | 55 Cancri e | 0,1919 | 0,9194 | 1,118 |
| HD 219134 | HD 219134 b, c | 0,1659 | 0,9176 | 1,117 |
| Solar escalonada | Kepler-442b, LHS 1140 b, Proxima b, TRAPPIST-1e, f, g | 0,2021 | 0,9200 | 1,035 |

**(b) Campo equatorial nominal de superfície (µT)**

| Planeta | L0/A0 | L0/F1 | P/A0 | C1/A0 | C1/F1 |
|---|---|---|---|---|---|
| Kepler-442b | 37,04 | 30,61 | 38,33 | 13,92 | 13,74 |
| HD 219134 c | 49,97 | 37,38 | 67,25 | 17,42 | 15,78 |
| HD 219134 b | 46,39 | 34,08 | 57,91 | 16,17 | 14,39 |
| 55 Cancri e | 56,74 | 36,12 | 71,65 | 21,17 | 16,12 |
| LHS 1140 b | 49,49 | 33,75 | 55,51 | 18,60 | 15,15 |
| Proxima b | 31,41 | 31,03 | 32,85 | 11,80 | 13,93 |
| TRAPPIST-1g | 30,46 | 28,63 | 26,38 | 11,45 | 12,86 |
| TRAPPIST-1f | 28,67 | 28,42 | 25,37 | 10,77 | 12,76 |
| TRAPPIST-1e | 25,57 | 27,74 | 24,31 | 9,60 | 12,45 |

**(c) Margens, áreas abertas e frações de liberação**

Ssh é nominal; f̃open é a mediana sobre os sorteios liberados.

| Planeta | L0/A0 Ssh (1,10) | L0/A0 f̃open (1,10) | L0/A0 fsh (1,10) | L0/A0 fsh (1,50) | L0/A0 fsh (2,00) | C1/A0 fsh (1,10) | C1/A0 fsh (2,00) | C1/F1 fsh (2,00) |
|---|---|---|---|---|---|---|---|---|
| Kepler-442b | 4,84 | 0,112 | 1,000 | 1,000 | 0,99930 | 1,000 | 0,99300 | 0,99495 |
| HD 219134 c | 2,90 | 0,193 | 1,000 | 0,996 | 0,93965 | 1,000 | 0,65218 | 0,60847 |
| HD 219134 b | 2,38 | 0,241 | 0,999 | 0,971 | 0,79615 | 0,977 | 0,39494 | 0,34538 |
| 55 Cancri e | 2,10 | 0,280 | 0,996 | 0,921 | 0,66130 | 0,937 | 0,26390 | 0,16940 |
| LHS 1140 b | 1,91 | 0,312 | 0,990 | 0,862 | 0,55115 | 0,877 | 0,17260 | 0,11330 |
| Proxima b | 1,32 | 0,470 | 0,571 | 0,301 | 0,09670 | 0,298 | 0,00135 | 0,00505 |
| TRAPPIST-1g | 1,15 | 0,416 | 0,893 | 0,578 | 0,23425 | 0,578 | 0,01385 | 0,02585 |
| TRAPPIST-1f | 1,05 | 0,422 | 0,882 | 0,565 | 0,21905 | 0,563 | 0,00925 | 0,02535 |
| TRAPPIST-1e | 0,93 | 0,437 | 0,852 | 0,509 | 0,18280 | 0,506 | 0,00355 | 0,02340 |

### 2.6 Discussão (pp. 10–12)

**O que o orçamento de ferro restringe (seção 4.1, pp. 10–11)**

- A classificação como peridotito persiste numa faixa ampla de massas de núcleo.
- Massa e raio sozinhos admitem misturas de metal, silicato e água. Elementos leves no núcleo, estrutura do manto, equação de estado e camadas de água também mudam o raio inferido do núcleo.
- Fe, Mg e Si estelares estreitam as possibilidades, "although Hypatia coverage and abundance scales vary among surveys".
- Violar 0 ≤ f_Fe^core ≤ 1 exclui a alocação de ferro de L0 na base de massa adotada, "It does not identify which input failed".
- C1 equilibra o Fe nas três receitas secas, mas os raios do núcleo continuam dependendo das densidades adotadas.
- A razão de Putirka & Rarick responde ao FeO do manto. As coordenadas Ol/Opx/Cpx dependem só de Mg, Si e Ca. As seis mudanças de classe em C2 refletem uma única composição compartilhada que cruza um limiar de óxido.
- O resíduo negativo de FeO impede uma mistura de quatro fases não negativa nessa base. Diferenciação e conteúdo de voláteis continuam incertos.
- Baixas densidades (Lissauer et al. 2013) e modelos de evolução atmosférica (Kubyshkina et al. 2019) põem Kepler-11 fora do domínio do modelo seco.
- LHS 1140 b só entra como caso máximo rochoso.

**Tamanho do núcleo versus lei de escala (seção 4.2, p. 11)**

- 55 Cancri e: com núcleo pareado da componente A, o campo nominal A0 subiu de 56,74 para 71,65 µT; derivar a CMF do orçamento de Fe–Ni baixou-o para 21,17 µT.
- A 2 Rp, P3 e C1 (ambos com CMF fixa) dão 0,7745 e 0,2639. P2 também varia a CMF, então sua comparação com C1 mistura os efeitos de tamanho do núcleo e de amostragem.
- O aumento do momento com Rc "follows directly from the assumed laws". As leis se cruzam no raio de referência de 3.850 km.
- O núcleo nominal de Kepler-442b em C1 (3.925 km) fica logo acima do cruzamento; sorteios de massa menor caem abaixo e ganham liberação com F1.
- As amplitudes "presuppose a working dynamo" (López-Morales et al. 2011). Resfriamento e cristalização do núcleo afetam a duração do dínamo (Gaidos et al. 2010). A energética do núcleo se relaciona à geração de campo (Driscoll & Olson 2011), e a evolução térmica muda a proteção (Zuluaga et al. 2013).
- "Even an active dynamo can yield a weak dipole" (Rodríguez-Mozos & Moya 2022).
- Vênus e Marte mostram que o tamanho do núcleo não estabelece atividade presente (Laneuville et al. 2020; Brain et al. 2024).
- Um oceano de magma basal poderia gerar campo comparável ao do núcleo (Lherm et al. 2026).

**Por que liberação nominal e por sorteio diferem (seção 4.3, p. 11)**

- O teste relevante, seguindo a seção 6.1 de Zuluaga et al. (2013), é Rmp > Ratm.
- A ξatm = 1,10, Kepler-442b e HD 219134 c arredondam para 1,000 em L0/A0, mas Kepler-442b liberou os 20.000 sorteios e HD 219134 c perdeu cinco. As margens são 4,84 e 2,90. A ξatm = 2,00, as frações caem para 0,99930 e 0,93965.
- "Kepler-442b's mass is inferred." Em HD 219134 b/c, a irradiação e o aquecimento da alta atmosfera também afetam o escape (Kubyshkina et al. 2018).
- Com o campo fixo, dobrar o raio do limite reduz Pext,crit por um fator de 64.
- 55 Cancri e: fsh de L0/A0 = 0,996 a 1,10 Rp e 0,921 a 1,50; "This calculation omits magma–atmosphere exchange".
- A distância varia com a raiz sexta inversa da pressão externa. As pressões adotadas cobrem duas décadas na maioria dos planetas e três em Proxima b, sensibilidade "consistent with variable M-dwarf winds".
- A exobase de 200 km de Proxima b pertence a uma atmosfera tipo Vênus; irradiação e histórico de voláteis permitem outros estados (Ribas et al. 2016). A pressão do vento varia com a fase orbital e a estrutura magnética da estrela, e o fluxo de íons depende da resposta atmosférica (Garcia-Sage et al. 2017).
- TRAPPIST-1e, f e g: margens nominais de 0,93, 1,05 e 1,15 a 1,10 Rp correspondem a fsh = 0,852, 0,882 e 0,893. As pressões sorteadas (10^3–10^5 vezes a referência terrestre) muitas vezes ficam bem abaixo das nominais. Variabilidade do vento, escape de íons e diferenças nas atmosferas secundárias complicam a escolha de um limite representativo.

**O que a liberação diz sobre uma atmosfera (seção 4.4, pp. 11–12)**

- Num dipolo ideal, a margem também fixa a área das calotas, que se expandem quando Ssh se aproxima de 1 por cima.
- Proxima b a 1,10 Rp: a mediana fopen = 0,470 descreve só os 11.415 sorteios liberados. Nos 42,9% restantes, a área fica indefinida.
- Reconexão e orientação do campo alteram a conectividade. Pode haver obstáculo induzido sem dipolo intrínseco, e um campo intrínseco pode interceptar mais potência do vento e canalizar íons pelas linhas polares (Gunell et al. 2018).
- O fluxo de saída depende de composição, forçante, suprimento de íons, transferência de energia e transporte (Garcia-Sage et al. 2017; Dong et al. 2018; Ramstad & Barabash 2021). A evolução atmosférica depende de XUV estelar e do suprimento de voláteis do interior.
- Em fluxo sub-alfvênico, asas de Alfvén podem levar energia entre estrela e planeta (Saur et al. 2013). O escape pode aumentar essa potência (Presa et al. 2026), e escalas do Sistema Solar podem superestimar a emissão de rádio (Elekes & Vidotto 2026). Estimativas indiretas de campo exigem modelo de plasma e geometria (Brain et al. 2024; Strugarek et al. 2025).
- O sinal recorrente em GJ 436 (Revilla et al. 2026) e a variabilidade magnética de GJ 729 (Brown et al. 2026) mostram o valor de observar vários ciclos estelares.

**Composição do manto e habitabilidade (seção 4.5, p. 12)**

- As classes de manto descrevem química total. Traduzi-las em condições de superfície requer modelos de transporte de calor e troca de voláteis.
- A convecção do manto afeta resfriamento e desgaseificação, e a fração do núcleo pode influir na vida útil de um dínamo silicático (Lherm et al. 2026).
- "In C1, chemistry affects clearance only through core geometry. Neither Rlith nor a serpentinization weight enters Ssh, fsh, or fopen."
- O intemperismo de silicatos pode regular o clima (Walker et al. 1981). O ciclo do carbono pode persistir sob tampa estagnada (Foley & Smye 2018). Mundos-oceano podem manter água líquida com pouca troca com o manto (Kite & Ford 2018).
- O SEPHI 2.0 combina critérios magnéticos e atmosféricos (Rodríguez-Mozos & Moya 2025). A zona habitável fotossintética exige água líquida na superfície e fotossíntese oxigênica líquida positiva (Hall et al. 2023).
- "A peridotitic mantle and a large standoff distance establish neither condition."

### 2.7 Conclusões (p. 12)

- O modelo seco de Fe–Ni deu núcleos menores e dipolos nominais mais fracos nos nove planetas, mas os nove mantos continuaram peridotíticos.
- A ξatm = 2, a maior queda absoluta da liberação A0 foi a de HD 219134 b, de 0,79615 para 0,39494. Kepler-442b manteve a maior fração, 0,99300, "conditional on its inferred mass and an active dipole".
- A 2 Rp, trocar A0 por F1 nos mesmos sorteios de C1 baixou a liberação de 0,26390 para 0,16940 em 55 Cancri e e a elevou de 0,00135 para 0,00505 em Proxima b. Mesmo em Kepler-442b, reduzir o dipolo de F1 a um décimo baixou a liberação de 0,99495 para 0,34085.
- O autor estende o teste de exobase de Zuluaga et al. (2013) a limites de ξatm = 1,01–2,00.
- Sob as premissas de L0/A0, a pressão externa foi a maior fonte de incerteza da margem.
- Próximo passo para Proxima b e TRAPPIST-1: combinar modelos de vento estelar com raios atmosféricos calculados para cada planeta.
- Ressalva final: a liberação geométrica sozinha não estabelece sobrevivência da atmosfera, dose de radiação na superfície nem habitabilidade.

### 2.8 Contribuições, agradecimentos, abreviações (p. 12)

- Todas as funções (concepção, metodologia, análise, visualização, redação, captação de recursos) são de R.M.H.
- Agradece aos sistemas do NASA Exoplanet Archive e do catálogo Hypatia "represented in the source database".
- Ferramenta de IA: ver 2.3. Financiamento e ausência de conflito: ver o registro no topo. O aviso padrão fala em "those of the authors", no plural.
- Abreviações: BSP (bulk silicate planet), CMB (core–mantle boundary), CMF (core mass fraction), MHD, Opx, Cpx, RV, TTV.

### 2.9 Tabelas 2 a 6 (pp. 22–47): dados que não estão no texto corrido

**Tabela 2 (pp. 22–24): espaço de modelos e reprodutibilidade**

- (a) L0: "Original draft geometry and CMF"; amostragem com corte nos extremos e CMF sorteada; interpretação "Historical numerical baseline; chemistry not repaired".
- (a) P1: registros das fontes pareados, só a componente A de 55 Cnc, "Source-pairing control; no chemical closure assertion".
- (a) P2: "Sampling control"; amostragem por condicionamento verdadeiro.
- (a) P3: "Fixed-CMF control for comparison with C1".
- (a) C1: "Dry Fe–Ni core + stoichiometric BSP", "Conserving recipe; q_Fe^cat = 0.494".
- (a) C2 e C3: "Partition sensitivity", com q_Fe^cat = 0,2 e 0,8.
- Nota da Tabela 2: "L0 and C1 are the principal before–after frameworks". C1–C3 supõem que não há elementos leves no núcleo nem camadas de voláteis.
- (b) A0: "Constant-density homology endmember". F1: "Fixed-efficiency endmember; not a correction". Normalização: "Laws cross at the reference core radius".
- (b) ξ: "Generic interaction radii — Not predictions of atmospheric extent". LEE–200 vale só para Proxima. Não há sorteios para o Sistema Solar nem covariância entre planetas da mesma estrela.
- (b) C1 rejeita 4 sorteios de HD 219134 c e 2 de HD 219134 b; "rejected draws are not non-clearance".
- (c) Elasticidades da margem: Mp e CMF, 11/27 (A0) e 1/3 (F1); Rp, −1; qf, 1/9; Pext, −1/6; ξ, −1.
- (d) Constantes: ρ⊕ = 5,513 g/cm³; Rc,⊕ = 3.850 km ("Source-model core-radius normalization"); Pconv,⊕ = 9,31 × 10^12 W; Bdip,⊕ = 30,0 µT; Bsurf,⊕ = 31,2 µT; µ0 = 4π × 10^−7 H/m; Psw,⊕ = 2,0 × 10^−9 Pa ("Reference terrestrial solar-wind pressure"); Ndraw = 20.000; semente 20260811.
- (e) Modificadores históricos: peridotito, flith = 0,90 e fserp = 1,10; campo de razão alta/normativo em Mw, 0,85 e 0,85. Servem "Sensitivity only; not multiplied into SP".
- (f) Pipeline histórico de 13 etapas. A etapa 1 inventaria "the supplied manuscript, data, code, spreadsheets, validation records, and historical poster".
- Escopo da compilação (p. 24): "Data S1–S20, latent arrays, original numerical code, and workbooks are not present here. The present scripts regenerate the consolidated presentation from printed, closed-form-derived, and vector-extracted values only."

**Tabela 3 (pp. 25–29): amostra de 22 corpos**

(a) Valores adotados:

| Objeto | Grupo | Mp (M⊕) | Rp (R⊕) | ρp (g/cm³) |
|---|---|---|---|---|
| Kepler-442b | principal | 2,360 | 1,340 | 5,407 |
| HD 219134 c | principal | 4,230 | 1,455 | 7,571 |
| HD 219134 b | principal | 4,590 | 1,542 | 6,902 |
| 55 Cancri e | principal | 7,990 | 1,875 | 6,682 |
| LHS 1140 b | principal | 5,600 | 1,730 | 5,963 |
| Proxima Centauri b | principal | 1,055 | 1,020 | 5,481 |
| TRAPPIST-1g | principal | 1,321 | 1,129 | 5,061 |
| TRAPPIST-1f | principal | 1,039 | 1,045 | 5,019 |
| TRAPPIST-1e | principal | 0,692 | 0,920 | 4,899 |
| τ Ceti f | RV controverso | 3,930 | 1,810 | 3,654 |
| Kepler-11 b | teste de estresse, rico em voláteis | 1,900 | 1,800 | 1,796 |
| Kepler-11 c | idem | 2,900 | 2,870 | 0,676 |
| Kepler-11 d | idem | 7,300 | 3,120 | 1,325 |
| Kepler-11 e | idem | 8,000 | 4,190 | 0,600 |
| Kepler-11 f | idem | 2,000 | 2,490 | 0,714 |
| Kepler-11 g | idem | 8,000 | 3,330 | 1,194 |
| τ Ceti e | sinal desfavorecido | 3,930 | 1,810 | 3,654 |
| Terra | referência do Sistema Solar | 1,000 | 1,000 | — |
| Vênus | idem | 0,815 | 0,950 | — |
| Marte | idem | 0,107 | 0,532 | — |
| Mercúrio | idem | 0,055 | 0,383 | — |
| Ganimedes | idem | 0,025 | 0,413 | — |

As coordenadas do Sistema Solar foram "vector-recovered from the retained mass–radius figure", isto é, lidas de um gráfico.

(a.1) Incertezas e órbitas dos planetas principais:

| Objeto | Mp (M⊕) | Rp (R⊕) | a (UA) | P (d) | Status | Abundâncias | Fonte |
|---|---|---|---|---|---|---|---|
| Kepler-442b | 2,360 ± 0,500 | 1,340 ± 0,040 | 0,40900 | 112,30530 | M inferida; R por trânsito | solar escalonada | Torres et al. 2015 |
| HD 219134 c | 4,230 ± 0,200 | 1,455 ± 0,046 | 0,06530 | 6,76500 | M e R medidas, revisadas | da estrela | Li et al. 2025 |
| HD 219134 b | 4,590 ± 0,160 | 1,542 ± 0,054 | 0,03876 | 3,09293 | M e R medidas, revisadas | da estrela | Li et al. 2025 |
| 55 Cancri e | 7,990 ± 0,400 | 1,875 ± 0,029 | 0,01544 | 0,73655 | M e R medidas | da estrela | NASA Exoplanet Archive |
| LHS 1140 b | 5,600 ± 0,190 | 1,730 ± 0,025 | 0,09460 | 24,73723 | M e R medidas | solar escalonada | Cadieux et al. 2024 |
| Proxima Centauri b | 1,055 ± 0,055 | 1,020 ± 0,050 | 0,04848 | 11,18465 | M sen i; R inferido | solar escalonada | NASA Exoplanet Archive |
| TRAPPIST-1g | 1,321 ± 0,038 | 1,129 (+0,015/−0,013) | 0,04683 | 12,35245 | M por TTV; R por trânsito | solar escalonada | Agol et al. 2021 |
| TRAPPIST-1f | 1,039 ± 0,031 | 1,045 ± 0,013 | 0,03849 | 9,20669 | M por TTV; R por trânsito | solar escalonada | Agol et al. 2021 |
| TRAPPIST-1e | 0,692 ± 0,022 | 0,920 ± 0,013 | 0,02925 | 6,09962 | M por TTV; R por trânsito | solar escalonada | Agol et al. 2021 |

Nota da tabela: "'Scaled-solar imputation' preserves the adopted absolute metallicity while holding relative Fe/Mg/Si ratios at solar values; it is not a direct mantle-composition measurement."

(a.2) Abundâncias das estrelas:

- 55 Cancri A: [Fe/H] +0,37; [Mg/H] +0,43; [Si/H] +0,38.
- HD 219134: +0,09; +0,24; +0,17.
- τ Ceti, só para comparação: −0,48; −0,22; −0,34.
- Os valores são "read from the supplied export, not newly measured here". O artigo não diz explicitamente de que catálogo vem a exportação; o Hypatia é citado entre as fontes da base de dados.

(a.3) Âncoras estruturais de L0 (massa da fonte em M⊕, raio do núcleo da fonte em km); a densidade pareada do núcleo é 11,248 g/cm³ em todos:

- Kepler-442b: 2,360 e 5.126.
- HD 219134 c: 4,360 e 6.010.
- HD 219134 b: 4,740 e 6.180.
- 55 Cancri e: 7,990 e 7.580.
- LHS 1140 b: 5,600 e 6.837.
- Proxima b: 1,055 e 3.920.
- TRAPPIST-1g: 1,148 e 4.031.
- TRAPPIST-1f: 0,934 e 3.764.
- TRAPPIST-1e: 0,692 e 3.406.
- As linhas remetem a uma planilha "GENERALIZED.xlsx", que não acompanha o artigo.

(b) Planetas fora da amostra principal, com log E0 e Rmp/Rp:

- τ Ceti f: −5,052 e 6,95.
- Kepler-11 b: −2,379 e 2,49.
- Kepler-11 c: −1,753 e 1,96.
- Kepler-11 d: −2,837 e 2,97.
- Kepler-11 e: −2,366 e 2,48.
- Kepler-11 f: −1,730 e 1,94; o controle de ferro deu "Infeasible".
- Kepler-11 g: −3,721 e 4,17.
- τ Ceti e: −4,263 e 5,14.
- τ Ceti e e f ficam "Outside 3-phase basis"; nos de Kepler-11, a proveniência está incompleta.

(b.1) Interpretações:

- τ Ceti f: "Conditional low-exposure endmember; planetary signal remains controversial".
- Kepler-11: "rocky core–mantle model is outside the primary domain".
- τ Ceti e: "Historical pipeline null-control only".

(b.2) Alturas equivalentes dos limites genéricos de ξ = 1,01 a 2,00, em km:

- Kepler-442b: 85–8.537.
- HD 219134 c: 93–9.270.
- HD 219134 b: 98–9.824.
- 55 Cancri e: 119–11.946.
- LHS 1140 b: 110–11.022.
- Proxima b: 65–6.498; o caso LEE–200 dá 200 km, ξ = 1,0308.
- TRAPPIST-1g: 72–7.193.
- TRAPPIST-1f: 67–6.658.
- TRAPPIST-1e: 59–5.861.
- Nota: "they are not atmosphere predictions".

(b.3) Reconciliação entre a fonte e o valor adotado:

- HD 219134 c: M de 4,360 para 4,230; R de 1,511 para 1,455; B de 46,28 para 49,97 µT; log E de −2,958 para −3,025.
- HD 219134 b: M de 4,740 para 4,590; R de 1,602 para 1,542; B de 43,01 para 46,39; log E de −2,442 para −2,507.
- TRAPPIST-1g: M de 1,148 para 1,321; B de 25,67 para 30,46; log E de −0,459 para −0,607.
- TRAPPIST-1f: M de 0,934 para 1,039; B de 25,15 para 28,67; log E de −0,271 para −0,384.
- τ Ceti f: B de 26,89 para 17,85; log E de −5,408 para −5,052.
- Kepler-11 f: B de 32,18 para 2,08; log E de −4,110 para −1,730. O raio de exposição da fonte era 1,00 R⊕ e foi corrigido para 2,49 R⊕.
- τ Ceti e: B de 11,24 para 17,85; log E de −3,862 para −4,263.

(b.4) Checagens empíricas do Sistema Solar:

- Terra: "Active global dynamo; strong dipole-dominated field"; serve de normalização e âncora positiva.
- Vênus: "No detected internally generated global field; induced magnetosphere"; leitura do autor: "A large core does not imply a present dynamo; thermal history is essential".
- Marte: "No present global dynamo; strong remanent crustal magnetization"; leitura do autor: "The model estimates active-dynamo capacity, not present dynamo state".
- Mercúrio: "Weak active intrinsic global field"; leitura do autor: "Core size alone is insufficient".
- Ganimedes: "Active intrinsic field"; está imersa na magnetosfera de Júpiter e por isso não é análogo de equilíbrio com vento livre.

**Tabela 4 (pp. 30–34): composição e contabilidade do ferro**

Por receita (Tabela 4c, p. 33): q_Fe^cat, CMF, XFe,c, f_Fe^core, α_Fe^BSP, Rlith, classe e se a base completa tem as quatro coordenadas não negativas.

- 55 Cancri A, q = 0,200: CMF 0,258; XFe,c 0,938; f 0,877; α 0,123; Rlith 0,892; peridotito; base completa: não.
- 55 Cancri A, q = 0,494: 0,192; 0,919; 0,651; 0,349; 1,118; peridotito; sim.
- 55 Cancri A, q = 0,800: 0,101; 0,853; 0,327; 0,673; 1,440; peridotito; sim.
- HD 219134, q = 0,200: 0,226; 0,938; 0,869; 0,131; 0,917; peridotito; não.
- HD 219134, q = 0,494: 0,166; 0,918; 0,634; 0,366; 1,117; peridotito; sim.
- HD 219134, q = 0,800: 0,086; 0,846; 0,309; 0,691; 1,391; peridotito; sim.
- Padrão solar compartilhado, q = 0,200: 0,270; 0,939; 0,880; 0,120; 0,808; piroxenito; não.
- Padrão solar compartilhado, q = 0,494: 0,202; 0,920; 0,657; 0,343; 1,035; peridotito; sim.
- Padrão solar compartilhado, q = 0,800: 0,108; 0,855; 0,334; 0,666; 1,364; peridotito; sim.
- Nota: "XFe,c is Fe mass divided by total core mass, whereas f_Fe^core is core Fe divided by the planet's total Fe". "The shared solar pattern supplies six primary rows, not six independent measured chemistries. Values at 0.2 and 0.8 are selected sensitivities, not uncertainty bounds."

L0 (Tabela 4b, p. 32): ρp, CMF, f_Fe^core bruto, controle do ferro, Mg/Si, Rlith, classe, Ol/Opx/Cpx.

- Kepler-442b: 5,407; 0,463; 1,079; inviável; 1,023; 1,032; peridotito; 0,241/0,653/0,106.
- HD 219134 c: 7,571; 0,501; 1,338; inviável; 1,202; 1,114; peridotito; 0,503/0,415/0,082.
- HD 219134 b: 6,902; 0,471; 1,258; inviável; 1,202; 1,114; peridotito; 0,503/0,415/0,082.
- 55 Cancri e: 6,682; 0,517; 1,261; inviável; 1,249; 1,196; peridotito; 0,549/0,352/0,099.
- LHS 1140 b: 5,963; 0,495; 1,152; inviável; 1,023; 1,032; peridotito; 0,241/0,653/0,106.
- Proxima b: 5,481; 0,467; 1,089; inviável; 1,023; 1,032; peridotito; 0,241/0,653/0,106.
- TRAPPIST-1g: 5,061; 0,400; 0,932, com α = 0,068; válido; 1,023; 1,032; peridotito; 0,241/0,653/0,106.
- TRAPPIST-1f: 5,019; 0,408; 0,949, com α = 0,051; válido; 1,023; 1,032; peridotito; 0,241/0,653/0,106.
- TRAPPIST-1e: 4,899; 0,432; 1,007; inviável; 1,023; 1,032; peridotito; 0,241/0,653/0,106.
- Mg/Si molar: 1,023 para o padrão solar; 1,202 para HD 219134; 1,249 para 55 Cnc em L0 (mistura A/B) e 1,148 em C1 (só A).
- Nota: "Ol/Opx/Cpx values are chemical coordinates rather than pressure–temperature phase-equilibrium modes."

(d.1) Interpretação por planeta, no contexto de L0 (p. 33–34; repetida na Tabela 6f):

- Kepler-442b: "Robust across the full grid; inferred mass and imputed refractory ratios remain limiting".
- HD 219134 c: "remains strong even at ξatm = 2".
- HD 219134 b: "Robust through ξatm = 1.5; extended-boundary clearance becomes scenario dependent".
- 55 Cancri e: "Large conditional margin for compact boundaries; irradiation and atmospheric state are outside this metric".
- LHS 1140 b: "Favorable only within the maximum-rocky active-dynamo endmember".
- Proxima b: "Near the threshold at ξatm = 1.1 and non-robust for extended boundaries; wind forcing dominates".
- TRAPPIST-1g: "deterministic clearance is lost by ξatm = 1.5".
- TRAPPIST-1f: "marginal at ξatm = 1.1 and lost by ξatm = 1.25".
- TRAPPIST-1e: "The deterministic baseline fails at ξatm ≥ 1.05; broad scenarios retain substantial but non-robust clearance fractions".

**Tabela 5 (pp. 35–38): geometria do núcleo, campos e equilíbrio de pressão (ηB = 1)**

Ordem das colunas: L0/A0 | L0/F1 | P/A0 | C1/A0 | C1/F1. A pressão externa nominal é a mesma nas cinco. Valores marcados com "d" no PDF são derivações algébricas a partir de valores impressos e arredondados.

- Kepler-442b:
  - Rc (km): 5.126 | 5.126 | 5.174 | 3.925 | 3.925.
  - Pmag (Pa): 5,46e−4 | 3,73e−4 | 5,85e−4 | 7,71e−5 | 7,51e−5.
  - log E0: −4,358 | −4,192 | −4,388 | −3,508 | −3,497.
  - Rmp/Rp: 5,33 | 5,00 | 5,39 | 3,84 | 3,83.
  - Pext,0: 2,39 × 10^−8 Pa.
- HD 219134 c:
  - Rc: 5.950 | 5.950 | 6.452 | 4.464 | 4.464.
  - Pmag: 9,93e−4 | 5,56e−4 | 1,80e−3 | 1,21e−4 | 9,91e−5.
  - log E0: −3,025 | −2,773 | −3,283 | −2,110 | −2,024.
  - Rmp/Rp: 3,19 | 2,90 | 3,53 | 2,25 | 2,17.
  - Pext,0: 9,37 × 10^−7 Pa.
- HD 219134 b:
  - Rc: 6.114 | 6.114 | 6.495 | 4.587 | 4.587.
  - Pmag: 8,56e−4 | 4,62e−4 | 1,33e−3 | 1,04e−4 | 8,24e−5.
  - log E0: −2,507 | −2,239 | −2,700 | −1,592 | −1,490.
  - Rmp/Rp: 2,62 | 2,36 | 2,82 | 1,84 | 1,77.
  - Pext,0: 2,66 × 10^−6 Pa.
- 55 Cancri e:
  - CMF de P = 0,520, contra 0,517 em L0.
  - Rc: 7.580 | 7.580 | 8.078 | 5.793 | 5.793.
  - Pmag: 1,28e−3 | 5,19e−4 | 2,04e−3 | 1,78e−4 | 1,03e−4.
  - log E0: −2,184 | −1,792 | −2,387 | −1,328 | −1,091.
  - Rmp/Rp: 2,31 | 1,99 | 2,50 | 1,66 | 1,52.
  - Pext,0: 8,38 × 10^−6 Pa.
- LHS 1140 b:
  - Rc: 6.837 | 6.837 | 7.055 | 5.235 | 5.235.
  - Pmag: 9,74e−4 | 4,53e−4 | 1,23e−3 | 1,38e−4 | 9,13e−5.
  - log E0: −1,941 | −1,609 | −2,041 | −1,091 | −0,913.
  - Rmp/Rp: 2,11 | 1,85 | 2,19 | 1,52 | 1,42.
  - Pext,0: 1,12 × 10^−5 Pa.
- Proxima b:
  - Rc: 3.920 | 3.920 | 3.968 | 3.001 | 3.001.
  - Pmag: 3,93e−4 | 3,83e−4 | 4,29e−4 | 5,54e−5 | 7,72e−5.
  - log E0: −0,965 | −0,954 | −1,003 | −0,114 | −0,258.
  - Rmp/Rp: 1,45 | 1,44 | 1,47 | 1,04 | 1,10.
  - Pext,0: 4,26 × 10^−5 Pa.
- TRAPPIST-1g:
  - Rc: 4.224 | 4.224 | 4.061 | 3.235 | 3.235.
  - Pmag: 3,69e−4 | 3,26e−4 | 2,77e−4 | 5,22e−5 | 6,58e−5.
  - log E0: −0,607 | −0,553 | −0,482 | 0,243 | 0,142.
  - Rmp/Rp: 1,26 | 1,24 | 1,20 | 0,91 | 0,95.
  - Pext,0: 9,12 × 10^−5 Pa.
- TRAPPIST-1f:
  - Rc: 3.900 | 3.900 | 3.772 | 2.986 | 2.986.
  - Pmag: 3,27e−4 | 3,21e−4 | 2,56e−4 | 4,62e−5 | 6,48e−5.
  - log E0: −0,384 | −0,376 | −0,278 | 0,466 | 0,319.
  - Rmp/Rp: 1,16 | 1,16 | 1,11 | 0,84 | 0,88.
  - Pext,0: 1,35 × 10^−4 Pa.
- TRAPPIST-1e:
  - Rc: 3.406 | 3.406 | 3.360 | 2.608 | 2.608.
  - Pmag: 2,60e−4 | 3,06e−4 | 2,35e−4 | 3,67e−5 | 6,17e−5.
  - log E0: −0,046 | −0,117 | −0,002 | 0,805 | 0,579.
  - Rmp/Rp: 1,02 | 1,05 | 1,00 | 0,73 | 0,80.
  - Pext,0: 2,34 × 10^−4 Pa.
- Leitura: no modelo que conserva o ferro, a distância nominal da magnetopausa de TRAPPIST-1g, f e e fica abaixo de 1 raio planetário (0,91; 0,84; 0,73 em A0). Ou seja, nominalmente o vento chegaria à superfície. São valores derivados ("d").
- Notas: "lower C1 fields are conditional recipe results, not measurements". "The numerical reference is Rc,ref = 3850 km; it is not a new Earth or PREM calibration."

(b) Intervalos de cenário L0/A0: log E [16, 84]; Rmp/Rp [16, 84]; fração de sorteios com a magnetopausa acima da superfície.

- Kepler-442b: [−5,13, −3,47]; [3,79, 7,16]; 1,000.
- HD 219134 c: [−3,80, −2,20]; [2,33, 4,29]; 1,000.
- HD 219134 b: [−3,26, −1,68]; [1,90, 3,49]; 1,000.
- 55 Cancri e: [−2,93, −1,36]; [1,68, 3,08]; 0,999.
- LHS 1140 b: [−2,70, −1,13]; [1,54, 2,81]; 0,997.
- Proxima b: [−1,54, 0,63]; [0,79, 1,80]; 0,654.
- TRAPPIST-1g: [−2,02, −0,43]; [1,18, 2,17]; 0,945.
- TRAPPIST-1f: [−1,98, −0,39]; [1,16, 2,13]; 0,937.
- TRAPPIST-1e: [−1,87, −0,28]; [1,11, 2,05]; 0,916.
- Nota (p. 37): a última coluna "is not a probability of atmospheric survival or habitability".

(c) Sensibilidade L0/A0: a entrada dominante é sempre a pressão externa. Largura de um fator por vez (dex) e |ρs| de Spearman:

- Kepler-442b: 0,227 e 0,738.
- HD 219134 c: 0,227 e 0,768.
- HD 219134 b: 0,226 e 0,773.
- 55 Cancri e: 0,227 e 0,773.
- LHS 1140 b: 0,226 e 0,768.
- Proxima b: 0,341 e 0,874.
- TRAPPIST-1g: 0,226 e 0,776.
- TRAPPIST-1f: 0,226 e 0,772.
- TRAPPIST-1e: 0,228 e 0,776.

**Tabela 6 (pp. 39–47): liberação por limite atmosférico**

(a) Grade de seis limites, fsh para ξ = 1,01 | 1,05 | 1,10 | 1,25 | 1,50 | 2,00:

| Planeta | L0/A0 | C1/A0 |
|---|---|---|
| Kepler-442b | 1,0000 · 1,0000 · 1,0000 · 1,0000 · 1,0000 · 0,99930 | 1,0000 · 1,0000 · 1,0000 · 1,0000 · 1,0000 · 0,99300 |
| HD 219134 c | 1,0000 · 0,9998 · 0,9998 · 0,9994 · 0,9964 · 0,93965 | 1,0000 · 1,0000 · 1,0000 · 0,9942 · 0,9278 · 0,65218 |
| HD 219134 b | 0,9996 · 0,9992 · 0,9988 · 0,9959 · 0,9706 · 0,79615 | 0,9961 · 0,9905 · 0,9766 · 0,9177 · 0,7593 · 0,39494 |
| 55 Cancri e | 0,9984 · 0,9976 · 0,9962 · 0,9860 · 0,9211 · 0,66130 | 0,9736 · 0,9598 · 0,9365 · 0,8380 · 0,6331 · 0,26390 |
| LHS 1140 b | 0,9960 · 0,9940 · 0,9905 · 0,9627 · 0,8617 · 0,55115 | 0,9354 · 0,9112 · 0,8769 · 0,7564 · 0,5175 · 0,17260 |
| Proxima b | 0,6457 · 0,6124 · 0,5707 · 0,4612 · 0,3015 · 0,09670 | 0,3735 · 0,3380 · 0,2980 · 0,1915 · 0,0720 · 0,00135 |
| TRAPPIST-1g | 0,9408 · 0,9221 · 0,8929 · 0,7873 · 0,5784 · 0,23425 | 0,6903 · 0,6381 · 0,5777 · 0,4083 · 0,1948 · 0,01385 |
| TRAPPIST-1f | 0,9316 · 0,9117 · 0,8822 · 0,7732 · 0,5649 · 0,21905 | 0,6727 · 0,6230 · 0,5628 · 0,3958 · 0,1804 · 0,00925 |
| TRAPPIST-1e | 0,9113 · 0,8865 · 0,8517 · 0,7257 · 0,5089 · 0,18280 | 0,6139 · 0,5661 · 0,5059 · 0,3428 · 0,1444 · 0,00355 |

Outras colunas a 2,00, na ordem P2/A0 | P3/A0 | L0/F1 | C1/F1:

- Kepler-442b: 0,9995 | 1,0000 | 0,99960 | 0,99495.
- HD 219134 c: 0,9733 | 0,9915 | 0,88850 | 0,60847.
- HD 219134 b: 0,8596 | 0,8871 | 0,69145 | 0,34538.
- 55 Cancri e: 0,7471 | 0,7745 | 0,47985 | 0,16940.
- LHS 1140 b: 0,5995 | 0,6221 | 0,39020 | 0,11330.
- Proxima b: 0,1057 | 0,1022 | 0,09285 | 0,00505.
- TRAPPIST-1g: 0,1893 | 0,1858 | 0,21155 | 0,02585.
- TRAPPIST-1f: 0,1822 | 0,1784 | 0,21400 | 0,02535.
- TRAPPIST-1e: 0,1660 | 0,1628 | 0,20640 | 0,02340.

P2/A0 a 1,10:

- Kepler-442b: 1,0000.
- HD 219134 c: 0,9999.
- HD 219134 b: 0,9995.
- 55 Cancri e: 0,9983.
- LHS 1140 b: 0,9937.
- Proxima b: 0,5838.
- TRAPPIST-1g: 0,8567.
- TRAPPIST-1f: 0,8514.
- TRAPPIST-1e: 0,8362.

Os valores de F1 fora de 2 Rp estão em "Data S13", ausente; nenhum Monte Carlo foi refeito para preencher as células.

(b) Contagens a ξ = 2. Liberados/válidos, na ordem L0/A0 | C1/A0 | L0/F1 | C1/F1:

- Kepler-442b: 19.986/20.000 | 19.860/20.000 | 19.992/20.000 | 19.899/20.000.
- HD 219134 c: 18.793/20.000 | 13.041/19.996 | 17.770/20.000 | 12.167/19.996.
- HD 219134 b: 15.923/20.000 | 7.898/19.998 | 13.829/20.000 | 6.907/19.998.
- 55 Cancri e: 13.226 | 5.278 | 9.597 | 3.388 (sobre 20.000).
- LHS 1140 b: 11.023 | 3.452 | 7.804 | 2.266.
- Proxima b: 1.934 | 27 | 1.857 | 101.
- TRAPPIST-1g: 4.685 | 277 | 4.231 | 517.
- TRAPPIST-1f: 4.381 | 185 | 4.280 | 507.
- TRAPPIST-1e: 3.656 | 71 | 4.128 | 468.

Intervalos de Clopper–Pearson de 95%, na mesma ordem:

- Kepler-442b: [0,99883, 0,99962] | [0,99174, 0,99411] | [0,99921, 0,99983] | [0,99387, 0,99588].
- HD 219134 c: [0,93626, 0,94291] | [0,64553, 0,65878] | [0,88406, 0,89283] | [0,60167, 0,61525].
- HD 219134 b: [0,79050, 0,80171] | [0,38816, 0,40175] | [0,68500, 0,69785] | [0,33879, 0,35202].
- 55 Cancri e: [0,65469, 0,66786] | [0,25780, 0,27007] | [0,47290, 0,48680] | [0,16422, 0,17467].
- LHS 1140 b: [0,54422, 0,55806] | [0,16739, 0,17791] | [0,38343, 0,39700] | [0,10894, 0,11777].
- Proxima b: [0,09264, 0,10088] | [0,00089, 0,00196] | [0,08886, 0,09696] | [0,00412, 0,00613].
- TRAPPIST-1g: [0,22839, 0,24018] | [0,01228, 0,01557] | [0,20591, 0,21728] | [0,02369, 0,02814].
- TRAPPIST-1f: [0,21333, 0,22485] | [0,00797, 0,01068] | [0,20833, 0,21975] | [0,02322, 0,02762].
- TRAPPIST-1e: [0,17746, 0,18823] | [0,00277, 0,00448] | [0,20081, 0,21208] | [0,02135, 0,02559].

Mediana de f̃open a ξ = 2 (L0 | C1):

- Kepler-442b: 0,215 | 0,309.
- HD 219134 c: 0,383 | 0,527.
- HD 219134 b: 0,462 | 0,607.
- 55 Cancri e: 0,514 | 0,648.
- LHS 1140 b: 0,549 | 0,683.
- Proxima b: 0,685 | 0,884.
- TRAPPIST-1g: 0,643 | 0,831.
- TRAPPIST-1f: 0,655 | 0,840.
- TRAPPIST-1e: 0,668 | 0,891.

Dipolo reduzido, C1/F1 a ξ = 2:

- ηB = 0,3: Kepler-442b 0,78780; HD 219134 c 0,13928; HD 219134 b 0,02125; os demais 0,00000.
- ηB = 0,1: Kepler-442b 0,34085; os demais 0,00000.

Notas da Tabela 6b:

- "CP intervals quantify finite Monte Carlo error only."
- Contagens discordantes pareadas estão em "absent Data S14"; "no paired significance test is performed".

(c) Margens compactas a ξ = 1,10. Ssh,0 na ordem L0/A0 | P2 | P3 | C1/A0 | L0/F1 | C1/F1; depois os percentis 16/50/84 de L0/A0, Pcrit (L0/A0 → C1/A0), θpc mediano, f̃open, fração não liberada e liberados:

- Kepler-442b: 4,84 | 4,90 | 4,90 | 3,49 | 4,54 | 3,48; percentis 3,45/4,74/6,51; Pcrit 3,08e−4 → 4,35e−5 Pa; θpc 27,3°; f̃open 0,112; não liberada 0,000; 20.000/20.000.
- HD 219134 c: 2,90 | 3,20 | 3,20 | 2,04 | 2,64 | 1,98; percentis 2,12/2,87/3,90; Pcrit 5,61e−4 → 6,82e−5; θpc 36,2°; f̃open 0,193; 0,000; 19.995.
- HD 219134 b: 2,38 | 2,56 | 2,56 | 1,67 | 2,15 | 1,61; percentis 1,73/2,35/3,18; Pcrit 4,83e−4 → 5,87e−5; θpc 40,7°; f̃open 0,241; 0,001; 19.976.
- 55 Cancri e: 2,10 | 2,27 | 2,27 | 1,51 | 1,81 | 1,38; percentis 1,53/2,07/2,80; Pcrit 7,23e−4 → 1,01e−4; θpc 43,9°; f̃open 0,280; 0,004; 19.924.
- LHS 1140 b: 1,91 | 1,99 | 1,99 | 1,38 | 1,69 | 1,29; percentis 1,40/1,89/2,56; Pcrit 5,50e−4 → 7,77e−5; θpc 46,5°; f̃open 0,312; 0,010; 19.809.
- Proxima b: 1,32 | 1,34 | 1,34 | 0,95 | 1,31 | 1,00; percentis 0,71/1,09/1,64; Pcrit 2,22e−4 → 3,13e−5; θpc 58,0°; f̃open 0,470; 0,429; 11.415.
- TRAPPIST-1g: 1,15 | 1,09 | 1,09 | 0,83 | 1,12 | 0,86; percentis 1,07/1,45/1,97; Pcrit 2,08e−4 → 2,94e−5; θpc 54,3°; f̃open 0,416; 0,107; 17.857.
- TRAPPIST-1f: 1,05 | 1,01 | 1,01 | 0,76 | 1,05 | 0,80; percentis 1,06/1,44/1,94; Pcrit 1,85e−4 → 2,61e−5; θpc 54,7°; f̃open 0,422; 0,118; 17.645.
- TRAPPIST-1e: 0,93 | 0,91 | 0,91 | 0,67 | 0,95 | 0,73; percentis 1,01/1,37/1,86; Pcrit 1,47e−4 → 2,07e−5; θpc 55,8°; f̃open 0,437; 0,148; 17.033.
- Nota: "The old L0 heading Nvalid meant Nclear (1.10); it has been corrected here." e "A fraction of 1.0000 or 0.0000 records no exceptions in a finite sample, not physical certainty."

(d) Proxima b com LEE–200: ξ nominal 1,0308; hatm = 200 km; Ssh,0 = 1,405; Ssh,50 = 1,162; fsh = 0,629; não liberação 0,371. "not a measurement or the outer hot-O/H corona".

(e) Planetas fora da amostra principal a 1,10, com Ssh,0, Ssh,50, fsh e não liberação:

- τ Ceti f: 6,32; 6,08; 0,998; 0,002.
- Kepler-11 b: 2,27; 2,23; 0,998; 0,002.
- Kepler-11 c: 1,78; 1,76; 0,972; 0,028.
- Kepler-11 d: 2,70; 2,66; 1,000; 0,000.
- Kepler-11 e: 2,25; 2,23; 0,997; 0,003.
- Kepler-11 f: 1,77; 1,69; 0,920; 0,080.
- Kepler-11 g: 3,79; 3,70; 1,000; 0,000.
- τ Ceti e: 4,67; 4,63; 1,000; 0,000.

(g) Exibição compacta herdada: fsh a 1,05, 1,10 e 1,50:

- Kepler-442b: 1,000; 1,000; 1,000.
- HD 219134 c: 1,000; 1,000; 0,996.
- HD 219134 b: 0,999; 0,999; 0,971.
- 55 Cancri e: 0,998; 0,996; 0,921.
- LHS 1140 b: 0,994; 0,990; 0,862.
- Proxima b: 0,612; 0,571; 0,301.
- TRAPPIST-1g: 0,922; 0,893; 0,578.
- TRAPPIST-1f: 0,912; 0,882; 0,565.
- TRAPPIST-1e: 0,886; 0,852; 0,509.

Notas gerais das tabelas: "All quantities are conditional model outputs. A missing cell denotes information absent from this compact compilation or an undefined diagnostic; it never denotes zero."

### 2.10 Apuração complementar (CONTEXTO, fora do artigo)

Fonte: consulta à tabela de parâmetros compostos (pscomppars) do NASA Exoplanet Archive, feita em 25 de dezembro de 2026. As distâncias em anos-luz são contas da reportagem (1 pc = 3,26156 anos-luz).

- 55 Cnc e: estrela G8 V, 5.172 K, a 12,5855 pc (cerca de 41 anos-luz); período de 0,7365474 dia (cerca de 17,7 horas); a = 0,01544 UA; 1,875 R⊕; 7,99 M⊕; temperatura de equilíbrio de 1.958 K; descoberto em 2004 (McDonald Observatory).
- HD 219134 b: estrela K3 V, 4.798 K, a 6,53127 pc (cerca de 21 anos-luz); período de 3,092926 dias; a = 0,03754 UA; 1,554 R⊕; 4,608 M⊕; Teq 930,1 K; descoberto em 2015.
- HD 219134 c: período de 6,76458 dias; a = 0,06322 UA; 1,465 R⊕; 4,244 M⊕; Teq 715,9 K; descoberto em 2015.
- Kepler-442 b: estrela de 4.402 K, sem tipo espectral no catálogo, a 365,965 pc (cerca de 1.190 anos-luz); período de 112,3053 dias; a = 0,409 UA; 1,34 R⊕; 2,36 M⊕; Teq 241 K; 2015 (Kepler).
- LHS 1140 b: estrela M4,5 V, 3.096 K, a 14,9861 pc (cerca de 49 anos-luz); período de 24,73723 dias; 1,73 R⊕; 5,60 M⊕; Teq 226 K; 2017 (MEarth Project).
- Proxima Cen b: estrela M5,5 V, 2.900 K, a 1,30119 pc (cerca de 4,2 anos-luz); período de 11,18465 dias; 1,02 R⊕; 1,055 M⊕; Teq 218 K; 2016 (ESO).
- TRAPPIST-1 e, f e g: estrela M8,0 V, 2.566 K, a 12,4299 pc (cerca de 40,5 anos-luz).
  - e: P = 6,101013 dias; 0,92 R⊕; 0,692 M⊕; Teq 249,7 K.
  - f: P = 9,20754 dias; 1,045 R⊕; 1,039 M⊕; Teq 217,7 K.
  - g: P = 12,352446 dias; 1,129 R⊕; 1,321 M⊕; Teq 197,3 K.
  - Os três foram descobertos em 2017.
- Diferenças em relação à Tabela 3 do artigo; na reportagem, valem os números do artigo:
  - HD 219134 b: o artigo usa a = 0,03876 UA, 4,59 M⊕ e 1,542 R⊕.
  - HD 219134 c: o artigo usa a = 0,06530 UA, P = 6,76500 dias, 4,23 M⊕ e 1,455 R⊕.
  - Períodos de TRAPPIST-1: o artigo usa 6,09962 dias para e e 9,20669 para f.

### 2.11 Contas da reportagem (refazer e marcar "pelas contas da reportagem")

**Quedas absolutas da liberação a 2 Rp, L0/A0 → C1/A0 (Tabela 1c)**

- HD 219134 b: 40,1 pontos percentuais, a maior, como diz o autor.
- 55 Cancri e: 39,7.
- LHS 1140 b: 37,9.
- HD 219134 c: 28,7.
- TRAPPIST-1g: 22,0.
- TRAPPIST-1f: 21,0.
- TRAPPIST-1e: 17,9.
- Proxima b: 9,5.
- Kepler-442b: 0,63.

**Campos e pressões**

- Campo de 55 Cancri e: de 56,74 para 21,17 µT, cerca de 37% do valor anterior (fator de 2,7).
- Pressão externa nominal em múltiplos da referência terrestre (2,0 × 10^−9 Pa):
  - Kepler-442b: cerca de 12 vezes.
  - HD 219134 c: cerca de 470.
  - HD 219134 b: cerca de 1.330.
  - 55 Cancri e: cerca de 4.190.
  - LHS 1140 b: cerca de 5.600.
  - Proxima b: cerca de 21.300.
  - TRAPPIST-1g: cerca de 45.600.
  - TRAPPIST-1f: cerca de 67.500.
  - TRAPPIST-1e: cerca de 117.000.
  - Todos esses valores coincidem com W⋆/a² da Eq. 24; 55 Cancri foi tratada como estrela G (W⋆ = 1) e Kepler-442 como K (W⋆ = 2).

**Lei da raiz sexta**

- Pressão 10 vezes maior aproxima a magnetopausa a cerca de 68% da distância anterior (10^(−1/6) ≈ 0,68).
- Pressão 100 vezes maior: cerca de 46%.
- Dobrar a distância exige pressão 64 vezes menor (2^6); o autor usa esse 64 para o raio do limite.

**Dipolo reduzido**

- A margem cai para cerca de 67% com ηB = 0,3 e para cerca de 46% com ηB = 0,1 (ηB^(1/3)).

**Erro de entrada de Kepler-11 f**

- (2,49)^6 ≈ 238, o fator citado pelo autor.

**Raio de referência e Terra**

- 3.850 km é cerca de 11% maior que o raio do núcleo terrestre real, de cerca de 3.480 km (CONTEXTO; ver seção 9).
- As frações de núcleo de C1 (0,17–0,20) ficam abaixo da terrestre, de cerca de 0,32 (CONTEXTO). As de L0 (0,40–0,52) ficavam acima.

---

## 3. Citações possíveis (original, com página)

1. "A rocky planet's ability to hold the stellar wind away from its atmosphere depends partly on the size of its metallic core." (p. 1)
2. "Assuming an active dynamo, I tested how core size affects whether a rocky planet's magnetic field holds the stellar wind outside its atmosphere." (p. 1)
3. "These are first-order estimates, meant as a starting point for fuller modeling of planetary interiors (e.g., models based on the Preliminary Reference Earth Model, PREM) and magnetospheres (e.g., the Space Weather Modeling Framework, SWMF)." (p. 1)
4. "Clearing this modeling boundary really only shows what exoplanet to examine further, because this modeling does not show significant chance of atmospheric survival through geological time or planetary habitability, which also depend on many other factors, such as geology, escape velocity, and volatile supply." (p. 1). Não cortar a segunda metade; "such as" introduz exemplos.
5. "Habitability is an interacting stellar and geophysical process, including exchange among the atmosphere, crust, mantle, and core, rather than as the product of any single observed or modeled parameter" (p. 2)
6. "a strong magnetic field also does not always protect a planet's atmosphere or surface more effectively, nor increase its habitability" (p. 2)
7. "Planets without an internally generated dynamo can also form induced magnetic barriers that block or slow the solar wind" (p. 2)
8. "This is a first-order attempt to determine if the atmosphere is retained, but doesn't consider magnetic reconnection, particle precipitation, or atmospheric escape" (pp. 2–3)
9. "And I anchor this modeling via Solar System planets, because that magnetic work I am more familiar with geophysically, as is the community, and also we have overwhelmingly more data from our near-space neighbors." (p. 4)
10. "These modeled exoplanets from this system are more speculative, but I still included them in the modeling work." (p. 4, sobre τ Ceti)
11. "Incomplete uncertainty inputs and unavailable original code and draw arrays limit reproducibility, and physical validation and present planetary states remain outside its scope." (p. 8)
12. "Observational confidence, dynamo likelihood, and habitability require separate evidence" (p. 8)
13. "no data were generated by AI. I take full responsibility for the originality, scientific process, and content of this work." (p. 8)
14. "More broadly, I expect AI-assisted computation and coding to be of considerable interest to the geophysical and planetary science communities." (p. 8)
15. "Violating 0 ≤ f_Fe^core ≤ 1 rules out the L0 iron allocation on the assumed mass basis. It does not identify which input failed." (p. 10)
16. "Even an active dynamo can yield a weak dipole" (p. 11)
17. "Venus and Mars illustrate why core size alone cannot establish present activity" (p. 11)
18. "A basal magma ocean could also generate a field comparable to the core field" (p. 11)
19. "Assigning f_open = 1 would confuse a failed geometric test with a fully open field." (p. 11)
20. "A planet can sustain an induced obstacle even without an intrinsic dipole. An intrinsic field can intercept more wind power and channel ions out along polar field lines" (p. 11)
21. "In C1, chemistry affects clearance only through core geometry." (p. 12)
22. "A peridotitic mantle and a large standoff distance establish neither condition." (p. 12). "Neither condition" se refere à água líquida na superfície e à fotossíntese oxigênica líquida positiva da zona habitável fotossintética de Hall et al. (2023).
23. "Kepler-442b retained the highest fraction, 0.99300, conditional on its inferred mass and an active dipole." (p. 12)
24. "For Proxima b and TRAPPIST-1, the most useful next step is to pair stellar wind models with atmospheric radii calculated for each planet." (p. 12)
25. "Geometric clearance alone cannot establish atmospheric survival, surface radiation dose, or habitability." (p. 12)
26. "It is not a probability of atmospheric survival or habitability." (nota da Tabela 5b, p. 37)

---

## 4. Ressalvas e limitações declaradas pela fonte

**Natureza do trabalho**

- É modelagem de primeira ordem ("first-order estimates", p. 1), sem observação nova.
- Supõe dínamo ativo em todos os planetas. As amplitudes "presuppose a working dynamo" (p. 11) e descrevem capacidade de dipolo "conditional on dynamo operation" (p. 8).
- Os casos de dínamo desligado dão liberação zero por construção.

**Fora do modelo**

- Reconexão magnética, precipitação de partículas e escape atmosférico (pp. 2–3).
- Orientação e inclinação do campo, multipolos, regime de Alfvén, variabilidade orbital e do vento, correntes da magnetopausa e coeficientes geométricos (pp. 6, 8).
- Equação de estado autoconsistente, camadas de voláteis, ferro férrico, elementos leves no núcleo e evolução térmica (p. 7).
- Fluxo absoluto, eficiência, história de resfriamento, vida útil e geometria do campo dependente da rotação ficam sem restrição (p. 8).
- Química da estrela, mineralogia, rotação, estado do dínamo e controles do Sistema Solar não são sorteados (p. 8).
- Em 55 Cancri e, o cálculo ignora a troca entre magma e atmosfera (p. 11).

**Limites atmosféricos**

- São cenários discretos e genéricos, "Not predictions of atmospheric extent" (Tabela 2, p. 22), porque os modelos publicados não dão um limite uniforme para a amostra (p. 8).
- Exobase, ionopausa e termosfera "retain distinct meanings" (p. 8).
- A exobase de 200 km de Proxima b vale para uma única atmosfera tipo Vênus de 1 bar; não é medida e não inclui a coroa quente (pp. 6, 8, 11).

**Vento estelar**

- É um proxy estático que representa tensões dinâmica, térmica e magnética, com diluição pelo inverso do quadrado da distância e pesos por classe de estrela adotados (p. 8).

**Interior**

- Interior de duas camadas, com o raio do núcleo reescalado a densidade fixa, "a simplification of rocky-planet interior modeling" (p. 7).
- Os ramos químicos usam abundâncias estelares normalizadas por Si como proxy, só repartem Fe e Ni para o núcleo e atribuem o oxigênio estequiometricamente, independente do oxigênio estelar (p. 7).
- Composições solares escalonadas são "assigned scenarios" (p. 7), e seis dos nove planetas compartilham a mesma composição (Tabela 4).
- As classes de litologia descrevem composição "without assuming equilibrium" (p. 7); as coordenadas Ol/Opx/Cpx não são modos de equilíbrio de fase (Tabela 4b).
- Os raios do núcleo de C1 continuam dependentes das densidades adotadas (p. 10).
- Violar o orçamento de ferro "does not identify which input failed" (p. 10).

**Leis de campo**

- A0 e F1 são casos "unweighted, nonexhaustive", "without independent Earth or PREM calibration" (p. 8).
- F1 é "not a correction" (Tabela 2).
- O raio de referência de 3.850 km "is not a new Earth or PREM calibration" (Tabela 5, p. 36).

**Amostra**

- A massa de Kepler-442b é inferida.
- Proxima b tem só massa mínima e raio inferido.
- LHS 1140 b admite interiores ricos em voláteis.
- Os sinais de τ Ceti são disputados.
- Kepler-11 fica fora do domínio do modelo.
- Covariâncias observacionais e entre planetas da mesma estrela são desconhecidas (p. 8).

**Estatística**

- Percentis e sensibilidades "characterize prescribed inputs".
- Intervalos binomiais quantificam só o erro de amostragem de Monte Carlo (p. 8), não confiança observacional (Tabela 6b).
- "Model and prior uncertainty can be much larger" (Tabela 6, nota).
- Não há teste de significância pareado (Tabela 6b).
- As medianas de calota com poucos sorteios liberados (185 e 277 em TRAPPIST-1f e g) não representam a distribuição inteira (p. 9; Tabela 6).

**Reprodutibilidade**

- Código original e vetores de sorteios indisponíveis "limit reproducibility" (p. 8).
- Data S1–S20, vetores, código e planilhas "are not present here". Os scripts atuais regeneram a apresentação a partir de valores impressos, derivados e "vector-extracted" (Tabela 2, p. 24).
- As coordenadas do Sistema Solar foram lidas de um gráfico (Tabela 3).
- Várias células remetem a dados ausentes (Data S6, S13, S14, S16, S17).

**Interpretação**

- "Observational confidence, dynamo likelihood, and habitability require separate evidence" (p. 8).
- A liberação geométrica não estabelece sobrevivência da atmosfera, dose de radiação na superfície nem habitabilidade (p. 12).
- Um campo forte pode até aumentar o escape polar (p. 2; p. 11).
- A litologia não entra no cálculo da proteção (p. 12).

---

## 5. Mapa de contexto

**Antecedente direto**

- Zuluaga et al. 2013 ("The Influence of Thermal Evolution in the Magnetic Protection of Terrestrial Planets", ApJ) comparou a magnetopausa com a exobase e acompanhou como a evolução térmica muda a proteção magnética. Hart diz que estende esse tipo de comparação e o teste de exobase da seção 6.1 desse trabalho (pp. 3, 11, 12).

**Leis de escala do dínamo**

- Olson & Christensen 2006: momento de dipolo e raiz cúbica do fluxo de empuxo.
- Christensen & Aubert 2006: escala de dínamos convectivos em cascas esféricas.
- Christensen et al. 2009 (Nature): fluxo de energia determina a intensidade do campo de planetas e estrelas.
- Christensen 2010: revisão das leis de escala.
- Stevenson 2003: revisão dos campos magnéticos planetários.
- Driscoll & Olson 2011: dínamos ótimos em exoplanetas terrestres.
- Gaidos et al. 2010: limites termodinâmicos de dínamos em exoplanetas rochosos.
- López-Morales et al. 2011: campos de exoterras e anãs M.
- Driscoll & Barnes 2015: aquecimento de maré e evolução magnética em torno de anãs M.
- McIntyre et al. 2019: magnetismo como parâmetro de habitabilidade.
- Rodríguez-Mozos & Moya 2022 e 2025 (SEPHI 2.0).
- Lherm et al. 2026: dínamo em oceano de magma basal de super-Terras.
- Brain et al. 2024: revisão de campos de exoplanetas, Reviews in Mineralogy & Geochemistry.
- Laneuville et al. 2020: campos de planetas rochosos.

**Campo e escape**

- Gunell et al. 2018 (A&A), "Why an Intrinsic Magnetic Field Does Not Protect a Planet against Atmospheric Escape".
- Blackman & Tarduno 2018.
- Ramstad & Barabash 2021, com lições das medições de íons em Marte, Vênus e Terra.
- Garcia-Sage et al. 2017 (Proxima b).
- Dong et al. 2018 (escape em TRAPPIST-1, PNAS).
- Lee et al. 2021 (exosfera de Proxima b com atmosfera tipo Vênus).
- Van Looveren et al. 2024 (sobrevivência de atmosferas secundárias em TRAPPIST-1).
- Kubyshkina et al. 2018, 2019 e 2026.
- Segura et al. 2026 (preprint arXiv:2607.27531).

**Vento de anãs M**

- Vidotto et al. 2013 e 2019 (auroras em planetas de anãs M).
- Garraffo et al. 2016 e 2022 (Proxima b) e 2017 (TRAPPIST-1).
- Nichols & Milan 2016 (potência de rádio auroral).
- Saur et al. 2013 (interação sub-alfvênica).
- Presa et al. 2026; Elekes & Vidotto 2026; Strugarek et al. 2025 (detecção de campos de exoplanetas, preprint arXiv:2507.02010).

**Composição a partir da estrela**

- Hinkel et al. 2014 (catálogo Hypatia) e 2016.
- Unterborn et al. 2016.
- Dorn et al. 2017 (interiores de HD 219134 b, 55 Cnc e e outros com abundâncias estelares).
- Hinkel & Unterborn 2018.
- Putirka & Rarick 2019 (American Mineralogist), levantamento de mais de 4.000 estrelas do Hypatia que define a razão (FeO + MgO)/SiO2 usada.
- Baumeister et al. 2025.
- Suissa et al. 2018 (HARDCORE).

**Relação massa–raio**

- Seager et al. 2007; Sotin et al. 2010; Zeng & Sasselov 2013; Van Hoolst et al. 2019.

**Habitabilidade**

- Kasting et al. 1993; Kopparapu et al. 2013a, 2013b (errata) e 2014 (zonas habitáveis).
- Kopparapu et al. 2020; Barnes et al. 2015; Hill et al. 2023 (catálogo de planetas de zona habitável); Jiang et al. 2024.
- Gillmann et al. 2024; Spohn et al. 2026.
- Walker et al. 1981 (realimentação do intemperismo).
- Foley & Smye 2018 (tampa estagnada); Kite & Ford 2018 (mundos-oceano).
- Hall et al. 2023 (zona habitável fotossintética).
- Luger & Barnes 2015 (perda de água em anãs M); Ribas et al. 2016 (Proxima b).

**Dados dos planetas**

- Akeson et al. 2013 (NASA Exoplanet Archive).
- Torres et al. 2015 (validação de Kepler-442b).
- Anglada-Escudé et al. 2016 (Proxima b, Nature).
- Agol et al. 2021 (TRAPPIST-1).
- Li et al. 2025 (asterossismologia de HD 219134).
- Cadieux et al. 2024 ("LHS 1140 b Is Either a Temperate Mini-Neptune or a Water World") e Damiano et al. 2024 ("LHS 1140 b Is a Potentially Habitable Water World").
- Lissauer et al. 2013 (Kepler-11, baixas densidades).
- Feng et al. 2017 (quatro candidatos em τ Ceti) e Figueira et al. 2025 (ESPRESSO a 10 cm/s).
- Kivelson et al. 2002 (momentos magnéticos de Ganimedes).

**Observações de campos**

- Revilla et al. 2026 (Science): restrição de campo de exoplaneta por interação estrela–planeta em GJ 436.
- Brown et al. 2026 (campo de GJ 729).

**Implicações e próximos passos segundo a fonte**

- Usar estes resultados como triagem de "what exoplanet to examine further".
- Avançar para modelos mais completos de interior (baseados no PREM) e de magnetosfera (SWMF).
- Para Proxima b e TRAPPIST-1, combinar modelos de vento estelar com raios atmosféricos calculados para cada planeta.
- Observar os sistemas ao longo de vários ciclos estelares.
- Validação física e estados atuais dos planetas ficam fora do escopo.

**Coerência com o Space Today**

- Matérias anteriores tocaram 55 Cancri e e LHS 1140 b (17/12, exoplanetas rochosos quentes), TRAPPIST-1 (11/12 e 14/12), Proxima b (22/12), interiores rochosos (12/12), abundâncias estelares (13/12), vento solar em Marte (05/12) e magnetosfera da Terra primitiva (21/12).
- Grafias a manter: "55 Cancri e", "LHS 1140 b", "Proxima b", "TRAPPIST-1e".
- A matéria de 22/12 dá a Proxima b "massa mínima de 1,3 Terra"; este artigo usa 1,055 massa terrestre.

---

## 6. Lacunas para o leitor leigo

**Núcleo, manto e crosta**

- FONTE: o modelo trata o planeta em duas camadas, núcleo metálico de ferro e níquel e manto silicático (pp. 4, 7).
- CONTEXTO: planetas rochosos se diferenciam porque o ferro, mais denso, afunda durante a formação. Na Terra, o núcleo (externo líquido e interno sólido) tem raio de cerca de 3.480 km e cerca de um terço da massa do planeta (fração de massa do núcleo de cerca de 0,32). O manto, de rocha silicática, vai até a crosta.

**Fração de massa do núcleo (CMF)**

- FONTE: a CMF de L0 vinha de uma geometria herdada; a de C1 é calculada pelo ferro e níquel disponíveis (Eq. 13). Em C1 ela fica em 0,166–0,202, contra 0,400–0,517 em L0.
- CONTEXTO: Mercúrio tem núcleo proporcionalmente enorme, com raio de cerca de 85% do raio do planeta.

**Por que a química da estrela informa o planeta**

- FONTE: Fe, Mg e Si estelares dão "the initial constraints on rocky-planet compositions" (p. 2), com limites dados pelas diferenças entre medições e pela formação dos planetas.
- CONTEXTO: planetas se formam do mesmo disco de gás e poeira da estrela, então as proporções de elementos refratários (que se condensam a alta temperatura, como Fe, Mg e Si) tendem a se parecer. A notação [Fe/H] = +0,37 indica, em escala logarítmica, ferro relativo ao hidrogênio acima do solar, cerca de 2,3 vezes (10^0,37), pelas contas da reportagem.

**Orçamento de ferro**

- FONTE: f_Fe^core é a fração do ferro do planeta que está no núcleo e não pode passar de 1. Em L0 ela passava de 1 em sete planetas.
- CONTEXTO: é uma conta de conservação de massa. Não se pode pôr no núcleo mais ferro do que o planeta tem.

**Parâmetro q_Fe^cat**

- FONTE: razão de concentração do cátion ferro que fica no manto; vale 0,494 em C1, 0,2 em C2 e 0,8 em C3 (pp. 4, 7).
- Leitura: q baixo significa que mais ferro vai para o núcleo, que fica maior (CMF de 0,226 a 0,270 em C2); q alto significa núcleo menor (0,086 a 0,108 em C3).
- Não é a porcentagem do ferro no núcleo. Essa porcentagem é f_Fe^core: 87–88% em C2, 63–66% em C1 e 31–33% em C3 (Tabela 4).

**Peridotito e piroxenito**

- FONTE: classes pela razão (FeO + MgO)/SiO2 de Putirka & Rarick (2019), com os limites 0,62, 0,85 e 1,8.
- CONTEXTO: peridotito é rocha ultramáfica dominada por olivina, com piroxênios. Piroxenito é dominado por piroxênios. É conhecimento consolidado de geologia que o manto superior da Terra é predominantemente peridotítico; o artigo não diz isso, e a orientação da apuração é confirmar em fonte antes de usar.
- FONTE: em C1, os nove mantos caem no campo do peridotito, mas seis compartilham a mesma composição solar presumida.

**Dínamo planetário**

- FONTE: o modelo supõe núcleo condutor em convecção, dínamo ativo e componente de dipolo (p. 3). A potência convectiva controla a intensidade, e a rotação, a estrutura (p. 2).
- CONTEXTO: no núcleo externo líquido da Terra, ferro em convecção, sob o efeito da rotação, gera e mantém o campo magnético (geodínamo). O campo terrestre é aproximadamente um dipolo, como o de um ímã de barra inclinado em relação ao eixo de rotação.

**Momento magnético e lei de escala**

- FONTE: A0 faz o momento crescer com o raio do núcleo elevado a 11/3; F1, com o cubo. As duas se cruzam em 3.850 km.
- Explicação: o momento magnético mede a "força" do ímã planetário. O campo na superfície cai com o cubo da distância ao centro, por isso planetas maiores têm, para o mesmo momento, campo de superfície menor (Bsurf ∝ Rp^−3).

**Microtesla (µT)**

- FONTE: o artigo normaliza o campo equatorial de superfície em 31,2 µT.
- CONTEXTO: o campo da Terra na superfície vai de cerca de 25 µT perto do equador a cerca de 65 µT perto dos polos. Um ímã de geladeira produz da ordem de milhares de microteslas junto à superfície.

**Vento estelar**

- FONTE: proxy estático de 2,0 × 10^−9 Pa a 1 UA com peso por tipo de estrela (Eq. 24).
- CONTEXTO: o vento solar é um fluxo contínuo de plasma (prótons e elétrons) que sai da coroa a centenas de quilômetros por segundo. A pressão dinâmica perto da Terra é tipicamente de 1 a 3 nanopascals. Anãs M ativas podem ter ventos e erupções muito mais intensos sobre planetas próximos.

**Magnetosfera e magnetopausa**

- FONTE: a magnetopausa diurna fica onde a pressão magnética do planeta equilibra a pressão externa; Rmp/Rp = E^(−1/6) (Eq. 27).
- CONTEXTO: a magnetosfera é a região dominada pelo campo do planeta. Do lado voltado para o Sol, a magnetopausa da Terra fica tipicamente a cerca de 10 raios terrestres. A dependência com a raiz sexta da pressão vem do equilíbrio de Chapman–Ferraro: a pressão magnética de um dipolo cai com a sexta potência da distância.

**Exobase e "limite atmosférico"**

- FONTE: o artigo usa raios de interação genéricos de 1,01 a 2,00 raios planetários e, para Proxima b, uma exobase modelada de 200 km (Lee et al. 2021).
- CONTEXTO: a exobase é a altitude acima da qual as moléculas quase não colidem e podem escapar. Na Terra, fica da ordem de 500 km de altitude e varia com a atividade solar.

**Liberação ("clearance")**

- FONTE: fração dos sorteios em que a magnetopausa fica além do limite atmosférico adotado (Eq. 38). Não é probabilidade de sobrevivência da atmosfera nem de habitabilidade (Tabela 5b; Tabela 6).

**Método de Monte Carlo**

- FONTE: 20.000 sorteios por planeta, variando massa, raio, CMF, fluxo de calor e pressão do vento; gerador PCG64, semente 20260811.
- CONTEXTO: a técnica repete o cálculo milhares de vezes com entradas sorteadas dentro das incertezas para ver a distribuição dos resultados. O nome remete ao cassino de Mônaco; foi desenvolvida nos anos 1940, em Los Alamos, por Stanislaw Ulam, John von Neumann e Nicholas Metropolis, entre outros.
- Percentil 16 e 84: a faixa central de cerca de 68% dos resultados, equivalente a ±1 desvio-padrão numa distribuição normal. A semente fixa permite repetir exatamente a mesma sequência pseudoaleatória.

**Intervalo de Clopper–Pearson**

- FONTE: mede só o erro de amostragem de Monte Carlo.
- CONTEXTO: intervalo de confiança "exato" para uma proporção binomial, proposto em 1934.

**Correlação de Spearman**

- FONTE: usada para ordenar as entradas por influência; a pressão do vento domina.
- CONTEXTO: mede se duas grandezas sobem ou descem juntas pela ordem dos valores; varia de −1 a 1.

**Super-Terra, anã vermelha e anã ultrafria**

- FONTE: 55 Cancri e e LHS 1140 b são "the two largest super-Earths in the sample" (p. 1). O artigo usa as classes G, K, M e "ultracool M".
- CONTEXTO: super-Terra é um planeta com massa entre a da Terra e cerca de 10 massas terrestres; as definições variam. Anãs vermelhas (tipo M) são as estrelas mais comuns da galáxia, cerca de três quartos das estrelas. TRAPPIST-1 é uma anã ultrafria M8, com cerca de 2.566 K no catálogo da NASA.

**Zona habitável**

- FONTE: o artigo cita zona habitável e temperatura de equilíbrio como métricas de primeira ordem (p. 1) e Hill et al. 2023, mas não diz quais destes planetas estão na zona habitável. Não afirmar por conta própria.

**Vênus, Marte, Mercúrio e Ganimedes**

- FONTE: Terra e Ganimedes têm dínamo; Mercúrio tem campo fraco apesar do núcleo grande; Vênus e Marte não têm dínamo global hoje; Marte tem forte magnetização remanescente na crosta; Vênus tem magnetosfera induzida (p. 9; Tabela 3b.4).
- CONTEXTO: a magnetização da crosta marciana foi mapeada pela sonda Mars Global Surveyor no fim dos anos 1990. O campo de Mercúrio na superfície é da ordem de 1% do terrestre. Ganimedes é a única lua conhecida com campo magnético próprio, descoberto pela sonda Galileo em 1996.

**Observação de campos de exoplanetas**

- FONTE: estimativas indiretas exigem modelo de plasma e geometria (p. 12). O artigo cita restrição de campo por interação estrela–planeta em GJ 436 (Revilla et al. 2026).
- CONTEXTO: não há medição direta e consolidada de campo magnético de exoplaneta rochoso; as buscas exploram emissão de rádio auroral e interações estrela–planeta.

**PREM e SWMF**

- FONTE: citados no resumo como exemplos de modelagem mais completa.
- CONTEXTO: o PREM (Preliminary Reference Earth Model) é o modelo de referência da estrutura interna da Terra, publicado por Dziewonski e Anderson em 1981. O SWMF (Space Weather Modeling Framework) é um conjunto de modelos acoplados de clima espacial desenvolvido na Universidade de Michigan.

**ESPRESSO**

- FONTE: espectrógrafo cujas observações não sustentam o sinal de 162 dias de τ Ceti (p. 4).
- CONTEXTO: instrumento do Very Large Telescope, do ESO, no Paranal (Chile).

**Uso de IA declarado**

- FONTE: seção 2.10 e agradecimentos.
- CONTEXTO: a AAS tem diretrizes para uso de IA e grandes modelos de linguagem na preparação de manuscritos; o artigo cita a versão de 2026, que não foi consultada aqui.

---

## 7. Analogias e cenas de abertura

### Analogias

1. Duas mãos espalmadas que se empurram. A palma do planeta é o campo magnético; a do outro lado, o vento estelar. A magnetopausa é o ponto onde as palmas param. Como a força do ímã planetário cai muito depressa com a distância (a pressão magnética cai com a sexta potência), mesmo um empurrão do vento 64 vezes mais forte só faz a palma do planeta recuar pela metade. Essa é a raiz sexta: a pressão do vento precisa mudar muito para mover a magnetopausa um pouco. Como as pressões adotadas variam por duas ordens de grandeza (três em Proxima b), é ainda assim a entrada que mais pesa na incerteza.
2. O extrato bancário do ferro. Na versão de partida, sete dos nove planetas "gastavam" no núcleo mais ferro do que tinham na conta (razão acima de 1, como um saque a descoberto). O modelo C1 fecha o balanço: quanto ferro existe, quanto fica oxidado no manto e quanto sobra para o núcleo. O resultado é um núcleo menor, de 17% a 20% da massa.
3. Motor grande não é carro andando. O tamanho do núcleo é como a cilindrada de um motor: define o potencial, não se o motor está ligado. Vênus e Marte têm motores consideráveis, desligados hoje, como o próprio autor lembra.
4. Previsão por conjunto. Como meteorologistas que rodam o mesmo modelo dezenas de vezes com pequenas variações para dar a "chance de chuva", Hart rodou 20.000 versões de cada planeta. A diferença é que aqui a fração resultante mede o quanto o resultado resiste às incertezas do modelo, não a probabilidade de algo acontecer.
5. Linhas de chegada. Os seis limites atmosféricos (1%, 5%, 10%, 25%, 50% e 100% acima da superfície) são como linhas de chegada cada vez mais distantes que a magnetopausa precisa ultrapassar. A de dois raios planetários equivale, para a Terra, a uma atmosfera de 6.371 km de espessura (pelas contas da reportagem): é um teste de estresse, não uma previsão.

### Cenas de abertura

1. Auroras sobre a Terra durante uma tempestade solar. O escudo magnético desvia o vento solar a cerca de 10 raios terrestres do lado diurno. Depois, a câmera vai para TRAPPIST-1e, a cerca de 40 anos-luz. Ali, a pressão nominal que o modelo adota é cerca de 117 mil vezes a de referência na Terra, pelas contas da reportagem, e os sorteios vão de mil a cem mil vezes. Fica a pergunta: um escudo assim aguentaria ali?
2. A conta que não fecha. Roger M. Hart, do Departamento de Física e Engenharia do Community College of Rhode Island, refaz os números de uma versão anterior do próprio modelo e descobre que, em sete de nove planetas, o núcleo calculado exigia mais ferro do que o planeta inteiro teria. Atenção: o artigo não narra essa cena. Ele só registra que L0 é "original draft geometry" e "Historical numerical baseline; chemistry not repaired", e que só TRAPPIST-1f e g respeitavam o orçamento. Não descrever o momento da descoberta nem chamar Hart de professor (ver a seção 9).
3. Marte, o planeta que perdeu o dínamo. A crosta marciana guarda a magnetização de um campo extinto (CONTEXTO: mapeada pela Mars Global Surveyor). Isso lembra que o estudo supõe, de saída, que cada exoplaneta tenha o dínamo funcionando, coisa que ninguém sabe.

---

## 8. Inventário visual

Todas as figuras são vetoriais. Foram renderizadas a 300 dpi a partir do PDF e isoladas da página inteiras, com todos os painéis, legendas internas e a lista numerada da primeira figura. A legenda impressa ficou de fora. Licença CC BY-NC-ND 4.0: sem separar painéis nem retocar.

**fig01 — Figure 1 (p. 17)**

Legenda original: "Figure 1. Composition and Fe accounting. (a) L0 masses and radii with density guides and object IDs. Coincident τ Ceti controls share a label. (b) Raw L0 core Fe versus Rlith, including values above the closed-reservoir bound with unverified oxygen normalization. (c) Mg/Si versus Rlith, showing the 55 Cancri A/B-to-A correction and six coincident scaled-solar cases. (d) Vector-recovered CMF curves at q_Fe^cat = 0.494 (C1) and 0.2/0.8 (C2/C3), with q_Ni^cat = 0.08, dry oxides, and no core light elements. Gray symbols show Rlith (right axis, threshold 0.85). Throughout, circles, squares, triangles, and diamonds denote L0, P, C1, and C2/C3. Filled and open symbols denote A0 and F1. Color identifies the cohort in panels (a)–(c). In (d), blue line styles distinguish the abundance sources."

Painel a painel:

- (a) Mp/M⊕ (log, 10^−1,5 a 10^1,3) contra Rp/R⊕ (0,3 a 4,5). Curvas pontilhadas de densidade 1, 3, 5,513 e 8 g/cm³. Cores: azul para os principais, verde para Kepler-11, amarelo para RV controverso, laranja para sinal desfavorecido (τ Ceti e e f sobrepostos, rótulo "10,17") e rosa para o Sistema Solar.
- (b) Rlith contra f_Fe^core bruto, com linha vertical tracejada em 1,0. À direita dela ficam Kepler-442b, HD 219134 b e c, 55 Cancri e, LHS 1140 b, Proxima b, TRAPPIST-1e e Kepler-11 f (15). À esquerda ficam TRAPPIST-1f e g, os demais Kepler-11 e τ Ceti.
- (c) Rlith contra Mg/Si molar. Linhas em 0,62 (quartzo–piroxenito), 0,85 (piroxenito) e 1,8 (peridotito); acima, "Mw-peridotite". Seta de 55 Cancri e entre L0 e C1. Os seis planetas de composição solar coincidem ("1,5–9"). τ Ceti fica em cerca de 1,86.
- (d) CMF contra q_Fe^cat para 55CncA (linha cheia), HD219134 (tracejada) e solar escalonada (pontilhada). Linha vertical em 0,494; losangos em 0,2 e 0,8; triângulos em 0,494. Os símbolos cinza dão Rlith no eixo da direita (0,6–1,6), com a linha de 0,85; em q = 0,2, o caso solar cai abaixo de 0,85.
- Embaixo, a lista de 1 a 22.

Leitura: quanto mais ferro fica no manto, menor o núcleo. A versão de partida punha no núcleo mais ferro do que existia.

**fig02 — Figure 2 (p. 18)**

Legenda original: "Figure 2. Magnetic capacity at ηB = 1. (a) L0, P, and C1 core fractions. Pairing can change Rc at similar CMF. P1–P3 share nominal geometry but differ in sampling. (b) Conditional dipole moment versus Rc, including Solar System cases. The top axis shows Rc/3850 with Rc in km. A0 (solid) and F1 (dashed) have slopes 11/3 and 3 in logarithmic coordinates and intersect at 3850 km. (c) Equatorial fields for L0 and C1 under both laws and for P/A0."

Painel a painel:

- (a) CMF (0,1 a 0,7) dos objetos 1 a 9. Círculos (L0/A0) e quadrados (P/A0) entre 0,40 e 0,52; triângulos (C1/A0) entre 0,17 e 0,20.
- (b) ℳ/ℳ⊕ (log, 10^−2 a cerca de 30) contra Rc (km, log, 1.000 a 8.000). O eixo superior mostra r = Rc/3850. A reta cheia (A0) e a tracejada (F1) se cruzam em r = 1. Os pontos do Sistema Solar (18 Terra, 19 Vênus, 20 Marte, 21 Mercúrio, 22 Ganimedes) ficam sobre a reta do modelo: são capacidades condicionais, não momentos medidos. A Terra está em r = 1 por construção.
- (c) Bsurf (µT, 0 a cerca de 90) para os nove planetas. Círculos para L0, quadrados para P, triângulos para C1; cheios para A0, vazados para F1. Os campos de C1 ficam entre cerca de 10 e 21 µT; os de P/A0 chegam a cerca de 72 µT em 55 Cancri e.

Leitura: núcleos menores dão campos de 2 a 3 vezes mais fracos. A lei F1 favorece os núcleos pequenos (TRAPPIST-1, Proxima b).

**fig03 — Figure 3 (p. 19)**

Legenda original: "Figure 3. Pressure and source audit at ηB = 1. (a) L0/A0 magnetic versus external pressure with constant-E guides. At fixed external pressure, arrows run from L0/A0 to C1/A0 (solid) and C1/F1 (dashed). (b) Primary cases and τ Ceti f. Thick bars span L0/A0 percentiles 16–84, thin bars isolate pressure, ticks and triangles mark nominal L0/A0 and C1, and the upper axis gives Rmp/Rp. (c) Corrected minus source log E for 17 rows. The small shift for 55 Cancri e is resolved in the original vector data."

Painel a painel:

- (a) Pext,0 (Pa, log, de cerca de 5 × 10^−10 a 10^−3) contra Pmag (Pa, log, de cerca de 4 × 10^−7 a 4 × 10^−3). Diagonais pontilhadas de E = 1, 0,1, 0,01 e 0,001. As setas apontam para a esquerda, de L0 para C1. Pontos verdes para Kepler-11 (15 em destaque), laranja para τ Ceti e e amarelo para τ Ceti f (10), perto de 10^−9 Pa.
- (b) log10 E (−6 a cerca de 1) para os objetos 1 a 10. Barra grossa: faixa 16–84 do Monte Carlo; fina: só a pressão; traço preto: L0 nominal; triângulos: C1 (cheio A0, vazado F1). Eixo superior: Rmp/Rp de 10 a 0,7, com linha vertical em zero (Rmp = Rp). Os triângulos de TRAPPIST-1 (7–9) passam para a direita de zero.
- (c) Δlog10 E (dex, −0,5 a 2,5), correção menos fonte, para 17 linhas. Kepler-11 f tem cerca de +2,38; τ Ceti f, cerca de +0,36; τ Ceti e, cerca de −0,40; TRAPPIST-1g e f e HD 219134 b e c têm pequenos negativos. A anotação diz que 55 Cancri e tem deslocamento pequeno, não nulo. Os valores lidos do gráfico batem com a Tabela 3b.3.

Leitura: a troca de núcleo reduz a pressão magnética em quase uma ordem de grandeza. Os planetas de TRAPPIST-1 e Proxima b ficam perto do equilíbrio.

**fig04 — Figure 4 (p. 20)**

Legenda original: "Figure 4. Clearance at ηB = 1. (a) L0/A0 medians, 16th–84th percentiles, and nominal L0/A0 and C1 values at ξatm = 1.10. (b) L0/A0 and C1/A0 fractions for six boundaries share a color scale and use separate validity masks. (c) The ideal dipole cap relation has real values for Ssh ≥ 1. Open area and colatitude are reported only for Ssh > 1. Nominal points use ξatm = 1.10. Negative markers flag undefined caps. (d) Lines connect discrete A0 cases for Proxima b and TRAPPIST-1g/f/e. LEE–200 marks the modeled exobase."

Painel a painel:

- (a) Ssh (0 a 7) para os objetos 1 a 9, com linha tracejada em 1. Barras azul-claras para a faixa 16–84, círculo para a mediana, traço preto para L0 nominal e triângulos para C1. Kepler-442b vai de cerca de 3,5 a 6,5.
- (b) Dois mapas de cor, L0/A0 e C1/A0: objetos 1–9 nas linhas e ξ de 1,01 a 2,00 nas colunas. Escala do azul-escuro (0) ao amarelo (1). Proxima b (6) é a linha mais escura.
- (c) fopen determinística (0 a 1) contra Ssh a 1,10, com eixo superior de colatitude da calota (90°, 60°, 45°, 30°). Curva descendente com os pontos numerados. Abaixo de zero ficam os marcadores de casos não liberados (indefinidos).
- (d) fsh (log, 10^−3 a 1) contra ξ (1,0 a 2,0) para Proxima b, TRAPPIST-1g, f e e. Círculos para L0, triângulos para C1. Nota "LEE-200: compact Proxima L0 point".

Leitura: liberar limites cada vez mais altos fica rapidamente difícil para Proxima b e TRAPPIST-1, sobretudo com o núcleo que conserva o ferro. As calotas abertas crescem quando a margem se aproxima de 1.

**fig05 — Figure 5 (p. 21)**

Legenda original: "Figure 5. Clearance at Ratm = 2Rp. (a) L0 and C1 under both laws and P2/P3 under A0 share draws within planets and use separate validity masks. Exact Clopper–Pearson 95% intervals show sampling error where counts are available. P2/P3 show fractions only (larger squares for P3). (b) Unweighted C1/F1 cases at ηB = 1, 0.3, and 0.1 from top to bottom. The symmetric-log scale includes sampled zeros. The dipole-off case is omitted."

Painel a painel:

- (a) fsh (log, 10^−3 a 1; "bars: MC-only CP 95%") para os nove planetas. Círculos para L0, quadrados para P2/P3 (o maior é P3), triângulos para C1; cheios para A0, vazados para F1. Proxima b C1/A0 fica perto de 10^−3, com barra visível.
- (b) fsh em escala simétrico-logarítmica (linear perto de zero; 0, 0,001, 0,01, 0,1, 1) para C1/F1 com ηB = 1, 0,3 e 0,1 (triângulos grande, médio e pequeno, de cima para baixo). A anotação diz "ηB = 0: identically 0". Os triângulos pequenos ficam todos em zero, exceto o de Kepler-442b.
- Nota interna da figura: "Same object draws are paired; branches and laws are never pooled. P3 uses the larger square."

Leitura: a 2 Rp, conservar o ferro derruba a liberação de todos. A lei F1 pune os núcleos grandes e ajuda os pequenos. Dipolo a 10% deixa só Kepler-442b com sorteios liberados.

Não usar a imagem de destaque do post do Astrobiology.com: é uma cópia reduzida (1281 × 714) da quarta figura do artigo.

---

## 9. Dúvidas de apuração e alertas para a redação

1. **Raio de referência de 3.850 km.** O artigo o rotula Rc,⊕ e o usa para normalizar as leis, mas o descreve só como "Source-model core-radius normalization" e diz que "it is not a new Earth or PREM calibration".
   - CONTEXTO, alta confiança: o raio do núcleo externo da Terra é de cerca de 3.480 km, uns 11% menor.
   - A reportagem não deve dizer que 3.850 km é o raio do núcleo terrestre. Se mencionar a diferença, atribua a conta à reportagem e trate-a como observação, não como erro demonstrado: pode ser normalização herdada de outro modelo.
2. **Pontos do Sistema Solar na figura do momento magnético.** Estão sobre a reta do modelo; são capacidades condicionais, não momentos medidos. Vênus e Marte não têm dínamo hoje, e o campo de Mercúrio é fraco (Tabela 3b.4). Não ler a figura como "o modelo reproduz os campos medidos".
3. **O "antes" é a versão anterior do próprio trabalho.** L0 é "Original draft geometry and CMF", "Historical numerical baseline; chemistry not repaired". A etapa 1 do pipeline cita um "historical poster". A comparação central é, portanto, entre a geometria de uma versão anterior do próprio autor e a versão corrigida. Que essa versão anterior tenha sido um pôster é indício, não confirmado.
4. **Magnetopausa nominal abaixo da superfície.** No modelo C1/A0, a distância nominal de TRAPPIST-1g, f e e fica abaixo de 1 raio planetário (0,91; 0,84; 0,73), e a de Proxima b em 1,04 (Tabela 5a, valores derivados). Mesmo assim, nesses três planetas, a fração de sorteios que libera o limite vai de 0,355% (TRAPPIST-1e a 2,00 raios) a 69,03% (TRAPPIST-1g a 1,01 raio), conforme o caso (Tabela 6a). Explicar que nominal e sorteio diferem (seção 4.3 do artigo) e que, para TRAPPIST-1e, a pressão nominal fica acima do teto sorteado.
5. **Dipolo a 30%.** A ficha e o texto do artigo citam Kepler-442b (0,78780) e HD 219134 c (0,13928). A Tabela 6b mostra também HD 219134 b (0,02125). Os demais são zero.
6. **Datas.** O cabeçalho do PDF diz 18 de dezembro; o envio ao arXiv foi em 16 de dezembro (20h31min49 UTC). Use "enviado ao arXiv em 16 de dezembro de 2026".
7. **Erros de digitação da fonte** (não reproduzir): ", and" solto e "fixed, changed" no resumo; "from from", "modeles", "habitablity", "heterogenety", "effect" no lugar de "affect" (pp. 1–4).
8. **Nome da ferramenta de IA.** A seção 2.10 diz "ChatGPT (GPT-6)"; os agradecimentos, "OpenAI ChatGPT (GPT-6 Pro; accessed 2026 November)". As descrições do uso também diferem um pouco. Relatar de forma neutra e atribuída.
9. **Dados ausentes.** O artigo remete a Data S1–S20 e à planilha "GENERALIZED.xlsx", que não acompanham o PDF. Não há material suplementar no registro do arXiv. Várias células de tabela são derivadas ("d") ou extraídas de gráficos.
10. **τ Ceti e e f com valores idênticos.** Os dois têm 3,930 M⊕ e 1,810 R⊕ na Tabela 3, e a primeira figura diz que os dois controles coincidem. O valor de 3,93 é massa mínima por velocidade radial (o artigo fala em "3.93M⊕, 162-day signal"), usada como massa.
    - Lembro que Feng et al. 2017 deram cerca de 3,93 massas terrestres mínimas aos dois candidatos (e, de 162 dias, e f, de 636 dias), mas isso não foi conferido aqui: "não confirmado".
    - O raio de τ Ceti f é inferido (p. 9). Não chamar esses planetas de confirmados.
11. **Kepler-11 g.** A Tabela 3 dá 8,000 M⊕. Não foi possível confirmar aqui se Lissauer et al. 2013 publicaram massa para g ou só limite superior ("não confirmado"). Como Kepler-11 é só controle, evitar citar a massa de g.
12. **Pesos do vento por tipo de estrela** (1, 2, 50, 100). São escolhas adotadas pelo autor, sem derivação apresentada. A grande margem de Kepler-442b vem justamente da menor pressão externa adotada (órbita de 0,409 UA em torno de estrela K), não de um campo excepcional; o campo de C1 é 13,92 µT.
13. **Atribuição.** Autor único: "escreve Hart", "segundo o autor". Afiliação não é formação: não chamar de físico, geofísico nem professor.
14. **Linguagem.** "Clearance" é a fração de sorteios com a magnetopausa além do limite adotado, não probabilidade nem proteção garantida. Nada de "o planeta tem campo de X µT" ou "está protegido"; escreva "o modelo calcula", "se houver dínamo ativo".
15. **Litologia.** "Os nove mantos são peridotíticos" vale para C1, e seis deles têm a mesma composição solar presumida. Em C2, esses seis passam a piroxenito. A litologia não entra no cálculo da proteção.
16. **Zona habitável e vida.** O artigo não diz quais planetas estão na zona habitável. A temperatura de equilíbrio de 55 Cancri e no catálogo é 1.958 K (CONTEXTO). Não sugerir habitabilidade.
17. **Diferenças em relação ao NASA Exoplanet Archive** (HD 219134 b e c; períodos de TRAPPIST-1e e f). Usar os valores do artigo; os do catálogo servem só como contexto, citados como tal.
18. **Afirmações de CONTEXTO que exigem cuidado:**
    - Que o manto superior da Terra é peridotítico: conhecimento consolidado, mas a orientação da apuração pede confirmação em fonte antes de usar.
    - A constelação de HD 219134 (Cassiopeia, de memória): não confirmado; não usar sem conferir.
    - A distância de Kepler-11: não confirmada; não usar.
19. **Licença.** CC BY-NC-ND 4.0. As figuras entram inteiras, sem separar painéis nem retocar. A cláusula NC (não comercial) pode restringir uso comercial e fica como pendência para o editor.
