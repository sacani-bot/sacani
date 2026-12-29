# Dossiê: dois novos sistemas com exocometas em trânsito achados com o TESS

Fonte principal: Bell et al. (2026), "Two New Transiting Exocomet Systems from TESS: A Complete Survey of Extreme Debris Disks", arXiv:2612.25147v1, 18 páginas, 8 figuras, 1 tabela. As páginas citadas (p.) são as do PDF. Marcas usadas: FONTE (está no artigo), CONTEXTO (conhecimento externo consolidado), LEITURA (conta ou inferência da redação).

**Estágio de publicação.** Registro do arXiv: enviado em 15 de dezembro de 2026; campo Comments: "18 pages, 4 figures, submitted to ApJ Letters". O PDF traz "Draft version December 16, 2026". É, portanto, preprint submetido à revista *The Astrophysical Journal Letters*, sem indicação de aceite nem de revisão por pares concluída. Linha sugerida: "O estudo está disponível como preprint no repositório arXiv. Segundo o registro, foi submetido à revista *The Astrophysical Journal Letters* e ainda não passou por revisão por pares." As "4 figuras" do registro são as do corpo; há mais 4 no apêndice, 8 ao todo. Licença: CC BY-NC-ND 4.0.

## 1. Fato central

Uma equipe liderada por Aislyn Bell (Universidade Johns Hopkins) vasculhou dados de arquivo do satélite TESS de 25 estrelas cercadas por discos de detritos extremos e encontrou cometas passando diante de duas delas, WISE J045959.96-084136.7 (76 trânsitos) e TYC 8830-410-1 (3 trânsitos de cometa e 29 de detritos indefinidos). Pela contagem dos autores, isso dobra, de dois para quatro, o número de sistemas com exocometas vistos por trânsito e permite comparar populações de cometas de estrelas diferentes.

Natureza do trabalho: reanálise de dados públicos de arquivo (observação fotométrica), com modelos para converter o escurecimento em tamanho e órbita. Os cometas não foram fotografados.

## 2. Inventário de dados

### Autoria (p. 1)
- Aislyn Bell e Meredith A. MacGregor: William H. Miller III Department of Physics & Astronomy, Johns Hopkins University, Baltimore.
- Ward S. Howard: Department of Astrophysical & Planetary Sciences, University of Colorado, Boulder; NASA Hubble Fellowship Program Sagan Fellow.
- Adalyn Gibson, Darryl Z. Seligman e Adina D. Feinstein: Department of Physics and Astronomy, Michigan State University. Feinstein é "Schmidt FirstLight Fellow". (Gibson é a primeira autora do estudo de 2025 sobre RZ Psc.)
- Tobin M. Wainer: Space Telescope Science Institute, Baltimore.
- Financiamento (p. 11): NASA (19-ICAR19 2-0041); NASA Hubble Fellowship HST-HF2-51531; TESS Cycle 7 Guest Investigator Program (80NSSC25K0115); JWST GO 5959.

### Resumo (p. 1)
- "76 distinct exocomet transits" em J045959.96-084136.7, em três setores do TESS, com profundidades de absorção de 1 a 17% e taxa de 0,71 cometa por dia.
- TYC 8830-410-1: 3 trânsitos de exocometa e 29 eventos indefinidos de detritos em trânsito; 0,038 por dia para exocometas e 0,4 trânsito por dia no total.
- J045959: lei de potência quebrada, γ = 0,12 ± 0,52 abaixo de 1,88 km; γ = 4,7 ± 2,4 acima.
- TYC-8830: γ = 0,28 ± 1,98 abaixo de 3,37 km; γ = 4,1 ± 6,1 acima.
- Os dois sistemas mostram variedade de formas de trânsito maior que a identificada antes para exocometas.
- Discos de detritos extremos são, por hipótese, sistemas numa fase transitória de atividade dinâmica aumentada, capaz de perturbar planetesimais.

### Introdução (p. 1-2)
- Discos de detritos: planetesimais (asteroides e cometas) num "anel de nascimento" ("birth ring") colidem e se moem em grãos de poeira, na cascata colisional (Augereau & Beust 2006; Strubbe & Chiang 2006).
- Discos de detritos extremos (EDDs, na sigla em inglês): aumentos irregulares do brilho infravermelho e luminosidade fracional da poeira f ≥ 10⁻² (Meng et al. 2014, 2015; Su et al. 2019, 2020; Rieke et al. 2021; Moór et al. 2021, 2022). Colisões violentas entre planetesimais e planetas são uma explicação plausível para a variação (Su et al. 2026).
- Vários exibem quedas irregulares de brilho no visível, atribuídas a grandes aglomerados de poeira ou fragmentos (Gaidos et al. 2019; Powell et al. 2021; Melis et al. 2021).
- As colisões poderiam aumentar a excentricidade das órbitas dos cometas e reduzir a distância mínima à estrela (p. 1).
- Exocometas: análogos dos cometas do Sistema Solar, que se acredita terem se formado além da linha do gelo de água e sido espalhados para dentro. Às vezes seguem trajetórias rasantes à estrela e evaporam: "falling evaporating bodies" (FEBs) (p. 1).
- A maioria dos sistemas com exocometas foi detectada por espectroscopia, em geral nas linhas H e K do cálcio ionizado (Ca II) e no dubleto do sódio (Na I) (Montgomery & Welsh 2012; Rebollido et al. 2020, 2023) (p. 1-2).
- Por fotometria de trânsito, "a few systems (namely β Pic and RZ Psc)" (Zieba et al. 2019; Lecavelier des Etangs et al. 2022; Heller 2024; Gibson et al. 2025) (p. 2).
- Forma do trânsito: a poeira opticamente espessa da coma causa a queda brusca; a poeira opticamente fina da cauda, o retorno gradual (p. 2).
- Beta Pictoris: 30 exocometas em trânsito; estrela A6V, ~23 milhões de anos (Mamajek & Bell 2014); raios de 1,5 a 6,7 km. Heller (2024): densidade orbital δ ∝ a^β, com 0,026 UA < a < 2,5 UA e β = −0,15 (+0,05/−0,10); sugere origem muito recente, pois cometas a menos de 1 UA devem ter vida curta. Simulações de Torres et al. (2026): fase ativa, porém transitória, movida pelos planetas gigantes e pelo disco maciço (p. 2).
- RZ Psc: estrela K0V parecida com o Sol, 30-50 milhões de anos (Su et al. 2023); 24 exocometas, de 1 a 7 km (Gibson et al. 2025); também tem disco extremo, que pode alimentar os trânsitos (p. 2).
- J045959 foi notada antes como "runaway dipper", por escurecimentos frequentes no Setor 5 do TESS e em curvas do ASAS-SN, sem modelagem dos eventos (Tajiri et al. 2020). Em TYC-8830, escurecimentos já eram conhecidos, mas a assimetria de alguns passou despercebida e tudo foi atribuído a poeira (Melis et al. 2021) (p. 2).

### Observações e curvas de luz (p. 2-4)
- 25 sistemas com discos extremos (Tabela 1), de Moór et al. (2021, 2024), mais HD 172555 e Eta Crv (Lisse et al. 2009, 2012). Todos observados em pelo menos um setor do TESS.
- Na coluna "Comets?" da Tabela 1 há três "Y": RZ Psc, WISE J045959.96-084136.7 e TYC 8830-410-1. **RZ Psc, já conhecida, está entre as 25.** Beta Pictoris não está na lista.
- Curvas de luz do Quick-Look Pipeline (QLP; Huang et al. 2020), extraídas de imagens de campo completo, públicas no arquivo MAST. Pontos com fluxo normalizado acima de ~1,02 foram descartados para remover erupções estelares e anomalias instrumentais (p. 2).
- J045959 = TIC 43488669 (p. 2, 4): AR 04 59 59.99, Dec −08 41 36.44; idade 100-400 milhões de anos (p. 3). Setor 5: 15/11/2018 07:47:48 a 11/12/2018 21:35:39 UTC, um ponto a cada 30 min. Setor 32: o texto diz 19/03/2020 14:21:20 a 15/04/2020 08:57:19 UTC (**ver inconsistência 1**), a cada 10 min. Setor 98: 08/11/2025 23:49:20 a 05/01/2026 09:33:18 UTC, a cada 200 s; setor estendido, 55,94 dias, contra ~26 dias do setor típico. Total: 106,18 dias.
- TYC-8830 = TIC 220496487 (p. 4): AR 23 01 12.63, Dec −58 58 21.74; tipo G9V; 600 milhões de anos (p. 3). Observada nos setores 1, 28, 68, 95, 102, 103 e 104; os quatro últimos foram excluídos por luz espalhada no início e no fim das órbitas e por falta de incertezas nas curvas do QLP. Setor 1: 25/07/2018 19:00:27 a 22/08/2018 16:14:51 UTC (30 min). Setor 28: 31/07/2020 08:15:15 a 25/08/2020 14:17:14 UTC (10 min). Setor 68: 29/07/2023 02:30:32 a 25/08/2023 15:16:31 UTC (200 s). Total: 78,86 dias.
- Dados: doi 10.17909/sedq-sq32 (p. 3, 11).

### Identificação (p. 4)
- Candidatos achados por inspeção visual das curvas em busca de trânsitos assimétricos.
- Controle: comparação com estrelas de referência de magnitude parecida, no mesmo setor e no mesmo pixel; sinal simultâneo na referência = falso positivo.
- HD 172555 foi eliminada: só tinha falsos positivos, que também apareciam em três estrelas de referência (TIC 464375439, 464407479 e 464420341), a 22,47, 24,41 e 23,69 segundos de arco. A estrela tem FEBs conhecidos por espectroscopia (Kiefer et al. 2014a).
- Variação própria da estrela: os trânsitos foram mascarados e o restante modelado com processo gaussiano (GP), na arquitetura de Wainer et al. (2026).
- Resultado: 76 trânsitos em J045959 (0,71 por dia), "the highest rate detected from any exocomet system thus far"; 32 em TYC-8830 (0,4 por dia), a mesma taxa de RZ Psc.
- Profundidades de ~1 a 17%, faixa compatível com a de RZ Psc, mas com raios diferentes porque as estrelas são diferentes.
- J045959 não tem tipo espectral medido; os autores inferem K6V a partir de log g 4,77 ± 0,09, temperatura 5190 ± 120 K e raio estelar 0,64 ± 0,04 (catálogo TICv8). Estrela menor permite detectar cometas menores: raios de ~0,1 a 6 km.

### Modelo do trânsito (p. 5)
- Entrada: função gaussiana; saída: decaimento exponencial (Eq. 1), forma sugerida por Zieba et al. (2019).
- Trânsitos múltiplos: soma de equações, quando há mínimos secundários dentro de um evento.

### Cometa ou poeira? (p. 5-7)
- As mesmas colisões que desviam cometas devem produzir as nuvens de poeira das estrelas "dipper".
- Trânsitos de exocometa: assimétricos para a direita, rasos (<20% em estrelas de K a A) e com menos de um dia (p. 6).
- Eventos rasos e simétricos de TYC-8830: profundidade ≤ 10% e poucas horas de duração.
- Kálmán et al. (2024) simularam três tipos de cauda: a tradicional dá a barbatana de tubarão; cauda larga em leque (como a do 29P/Schwassmann–Wachmann) e cometa sem cauda (como o 17P/Holmes) dão trânsitos gaussianos, rasos e curtos. Logo, simetria não exclui cometa.
- Critério de informação de Akaike (AIC): compara o ajuste assimétrico e o gaussiano. ΔAIC > 0 favorece cometa; < 0, gaussiana. Resultado: 3 eventos "unambiguously exocomets" e 29 que não podem ser confirmados como nada mais específico que detrito em trânsito. Um dos 29 parecia assimétrico a olho, mas o AIC não sustentou.

### Tamanhos (p. 7)
- Profundidade e duração convertidas em raio pelas Eqs. A1-A3, com massas e raios estelares do TICv8 e **supondo** que a taxa de perda de massa medida em RZ Psc valha para os novos sistemas.
- J045959: raios de 0,1 a 5,6 km.
- TYC-8830: a ambiguidade impede uma distribuição só de exocometas; foi feita a de todos os detritos.
- C = A × R^−α (número cumulativo); γ = 2α − 1. Índices com mais casas: J045959, 0,12 ± 0,52 e 4,68 ± 2,42; TYC-8830, 0,28 ± 1,98 e 4,1 ± 6,12.

### Comparação de tamanhos (p. 7-8)
- Instabilidade de fluxo ("streaming instability") é a teoria favorita para formar planetesimais; distribuições de tamanho podem ajudar a restringi-la.
- Quebras: RZ Psc 2,5 km; J045959 1,88 km; TYC-8830 3,37 km. Beta Pictoris: uma só lei, γ = 3,6 ± 0,8, com pouca sensibilidade a cometas pequenos por ser estrela do tipo A.
- Teoria: cascatas de pilhas de entulho soltas dão 3,0 < γ < 3,3; colisões de corpos sólidos, 3,6 < γ < 4 (Dohnanyi 1969; Pan & Sari 2005; Pan & Schlichting 2012). Os valores medidos são "consistent with a wide range of collisional environments"; os centrais sugeririam corpos sólidos "if future observations reduce the uncertainties".
- Objetos próximos da Terra (NEOs): raios de 0,0415 a 18,8 km (base do JPL); cometas entre eles, de 0,6 a 13 km. Os corpos dos dois sistemas são comparáveis ao limite inferior desses cometas, sem chegar ao superior.
- Idades: Sistema Solar ~4 bilhões de anos (assim no texto), contra menos de 1 bilhão. Hipótese de a quebra crescer com o tempo (Pan & Sari 2005): J045959 (100-400 milhões, 1,88 km) e TYC-8830 (600 milhões, 3,37 km) seguem a ordem; RZ Psc (30-50 milhões, 2,5 km) não. Causas possíveis: viés de observação (estrela maior esconde cometas pequenos) ou idades mal determinadas.
- Interestelares: 3I/ATLAS, raio 1,3 ± 0,2 km (Hui et al. 2026; Jewitt et al. 2025); 1I/'Oumuamua e 2I/Borisov, ≤ 0,5 km. "Seem consistent with exocomets", mas são necessárias mais detecções para determinar natureza e origem.

### Órbitas em J045959 (p. 8-10)
- O raio cresce com o semieixo maior: índice γ = −0,11 ± 0,58, dadas as suposições A1-A3.
- Teste de Anderson-Darling para duas amostras, divididas no semieixo mediano de ~0,2 UA e sem os eventos abaixo do limite de completude: p ≤ 0,001.
- Taxa no tempo: 26 cometas com profundidade ≥ 0,02 nos setores 5 e 32 e 23 no setor 98, separados por cinco anos. 10.000 simulações de Monte Carlo: sem diferença observada (o acaso reproduz a diferença em 50% das vezes). Só uma mudança de 2,3 vezes (limiar de 5% de falso positivo) ou 3,8 vezes (99,7%) seria detectável.
- Interpretação preferida: **efeito de linha de visada** ao observar enxames de cometas pequenos. "It is possible that each individual comet with an approximate size is comprised of multiple transiting exocomets". O volume do toro (Eq. 4, V ≃ 2π² a R²eff) é ~10² vezes maior a 1 UA que a 0,01 UA.
- Famílias dinâmicas: comparação com o Cinturão de Kuiper ("frios" e "quentes") e as famílias de asteroides; em Beta Pictoris, famílias vistas por espectroscopia (Kiefer et al. 2014b).

### Formas fora do padrão (p. 10, 15)
- Total de exocometas individuais detectados (por trânsito): de 54 para 133.
- Aumento de brilho antes da queda, no nível de ~1% nos dois sistemas (~1-2% no Apêndice C). "If the flux increases are real", a melhor explicação é o espalhamento da luz para a frente pela poeira da coma. Nos modelos de Kálmán et al. (2024) o efeito é menos pronunciado que nos dados; depende da composição e do tamanho dos grãos. A legenda da p. 5 admite outra causa: subtração incompleta da variação estelar.
- "Reverse shark fin": queda gradual e retorno brusco; origem incerta; eventos **excluídos da análise**.

### Frequência (p. 10)
- 12 (+8,0/−5,08)% dos discos extremos com ao menos um trânsito de exocometa (binomial).
- Se todos tiverem disco e cometas nessas condições ("disk fraction of unity"), a taxa se aproxima da probabilidade geométrica de trânsito.
- Previsão do código de Gibson et al. (2025), adaptado ao TESS: 21 ± 6 detecções individuais na amostra (exposições de 10 min, limiar de 3σ, 30% de incerteza).

### Conclusões (p. 10-11)
- Repetem os números do resumo e os raios de ~0,1 a 5,6 km. Próximos instrumentos: TESS, Roman e Argus Array.

### Apêndices (p. 15-18)
- A: raios compatíveis com métodos alternativos em ~0,5 km. AD ≃ 5×10⁻⁵ (Ṁ/10⁵ kg/s)(q/1 UA)^−1/2 (M/M☉); q = 4GMΔt²/(π²R²); Ṁ ≃ 3,5×10¹⁰ kg/s (R/30 km)². Excentricidade suposta zero, suposição que os autores chamam de "oversimplified": "In reality, most transiting exocomets are likely on highly eccentric orbits".
- B: GP com núcleo exponencial-seno-quadrado (rotação periódica), Matérn-3/2 (variação não periódica) e termo de ruído.
- C: categorias: barbatana clássica, aumento de fluxo, barbatana invertida, múltiplos componentes e gaussianos.
- Software: astropy, matplotlib, numpy, scipy, lightkurve.

### Inconsistências internas da fonte (registradas, não resolvidas)
1. **Data do Setor 32.** O texto (p. 4) diz março-abril de 2020; o eixo de tempo das figuras das p. 5 e 16 (≈2174 a 2200) corresponde a 20 de novembro a 16 de dezembro de 2020 (LEITURA, com a origem usual do TESS, BJD − 2457000), e o próprio artigo fala em cinco anos entre o Setor 32 e o 98. Sugestão: escrever só "2020" ou "cinco anos depois".
2. **Órbita dos cometas pequenos.** A conclusão 3 (p. 11) diz que os de raio pequeno "preferentially orbit > 0.2 AU"; o texto e o gráfico da p. 9 mostram o contrário: os menores ficam mais perto. Seguir o gráfico.
3. **Taxa de TYC-8830:** 0,038 (resumo e conclusão) e 0,03 (p. 7). 3 ÷ 78,86 = 0,038 (LEITURA).
4. **Profundidade máxima:** 17% no texto; no gráfico do Setor 98 (p. 5) há pontos perto de 0,81, queda de uns 19% (LEITURA aproximada). Usar 1 a 17%.
5. **Raio mínimo:** 0,1 km no texto; os gráficos das p. 7 e 9 começam por volta de 0,3 km. O máximo é 5,6 km no texto e 4,48 km no gráfico da p. 9.
6. **J045959:** "K6V" com 5190 K. CONTEXTO: uma K6 típica tem perto de 4.200 K; 5190 K é de uma K0-K1. O raio aparece em massas solares (M⊙), lapso de unidade. Dizer "estrela do tipo K, menor que o Sol; tipo inferido, não medido".
7. "TESS magnitude ≥13.5" (p. 2): o sentido deve ser o oposto (estrelas mais brilhantes que 13,5). Não usar.
8. "Young, by definition" (p. 10), mas a Tabela 1 tem alvos de 1, 5 e 5,5 bilhões de anos.
9. O raio de 1,3 km do 3I/ATLAS não é "comparable to the largest" exocometas (5,6 a 7 km); está no meio da faixa.
10. γ = −0,11 numa relação crescente: o valor negativo vem da conversão γ = 2α − 1 (LEITURA: a reta do gráfico sobe com expoente de cerca de 0,45). Não escrever que o índice negativo indica queda. Melhor não citar o número ou explicar.
11. A previsão de 21 ± 6 detecções é bem menor que as 79 novas; os autores a leem só como apoio à expectativa de dezenas.
12. "22% menor" e "48% menor" (p. 4): não fecham por área simples. Não usar.

## 3. Citações possíveis (original)
1. "We identify 76 distinct exocomet transits in J045959.96-084136.7 across three sectors of TESS data" (p. 1)
2. "Both systems exhibit a broader range of transit morphologies than previously identified for exocomets." (p. 1)
3. "This implies a transit rate of 0.71 transits day−1 for J045959, the highest rate detected from any exocomet system thus far." (p. 4)
4. "we cannot definitively determine whether or not these events are exocomets, dust dippers, disintegrating rocks, or some other type of transiting debris." (p. 6)
5. "Our central values would suggest solid-body collisions if future observations reduce the uncertainties." (p. 8)
6. "It is possible that each individual comet with an approximate size is comprised of multiple transiting exocomets all contributing to the absorption." (p. 9)
7. "The origin of transits with this morphology is unclear, so these events are excluded from our analysis." (p. 10)
8. "With only four systems of transiting exocomets detected thus far, and limited searches conducted, the true occurrence rate of transiting exocomets is unclear." (p. 10)
9. "Transiting exocomet surveys are a burgeoning area of study in astrophysics." (p. 11)
10. "In planet formation, the transition from pebbles to km-sized planetesimals like comets remains poorly constrained." (p. 11)
11. "In reality, most transiting exocomets are likely on highly eccentric orbits, but the true orbital eccentricity of any exocomet cannot be estimated with the available data." (p. 15)

Não há entrevista: o post do Universe Today não traz fala de autores. Todas as citações são do artigo.

## 4. Ressalvas e limitações

Declaradas pela fonte:
- Raios dependem de modelo: órbita circular (suposição "simplificada demais"), perda de massa emprestada de RZ Psc, parâmetros estelares de catálogo.
- Incertezas dos índices permitem quase qualquer regime de colisão.
- 29 dos 32 eventos de TYC-8830 não têm natureza definida.
- Um "cometa" pode ser um enxame de vários.
- O aumento de brilho pode ser resíduo do tratamento dos dados; as formas invertidas não têm explicação.
- Quatro sistemas e buscas limitadas não permitem conhecer a frequência geral.
- Amostra escolhida para favorecer detecções; os 12% valem só para discos extremos.

LEITURA (não está na fonte; usar com atribuição à reportagem ou só como cautela):
- "Distinct transits" são passagens distintas; o artigo não discute se algum corpo voltou a passar. Preferir "76 trânsitos" a "76 cometas diferentes".
- Das 25 estrelas, uma (RZ Psc) já era conhecida: são 2 achados em 24 alvos restantes, e os 12% são 3 em 25.
- As Eqs. A1-A3 já embutem parte da relação raio-órbita: com a mesma profundidade, trânsito mais longo dá órbita maior e raio maior (R ∝ a^1/4). O artigo só diz "given the assumptions".
- p ≤ 0,001 quer dizer que, se os dois grupos viessem da mesma população, uma diferença assim surgiria em menos de 0,1% dos casos; a frase do artigo ("less than a 0.1% chance that...") inverte isso.
- Na maior parte dos exemplos ampliados, os dados voltam ao normal mais depressa que a curva do modelo.

## 5. Mapa de contexto

FONTE:
- Lecavelier des Etangs et al. (1999) e Lecavelier des Etangs (1999): previsão da forma dos trânsitos de cometas; Zieba et al. (2019): trânsitos em Beta Pictoris; Lecavelier des Etangs et al. (2022): 30 exocometas e tamanhos; Heller (2024): órbitas; Gibson et al. (2025): 24 exocometas em RZ Psc; Tajiri et al. (2020) e Melis et al. (2021): escurecimentos nas duas estrelas; Kálmán et al. (2024): curvas sintéticas.
- Implicações: distribuição de tamanhos por tipo e idade da estrela; formação de planetesimais, da pedrinha ao quilômetro; entrega de água e moléculas orgânicas à zona dos planetas rochosos (Anslow et al. 2026).
- Próximos passos: mais fotometria de discos extremos com TESS, Roman e Argus Array; idades melhores; estudo das órbitas em J045959.

CONTEXTO:
- Exocometas em Beta Pictoris são inferidos por espectros desde 1987 (já citado na nossa matéria de 28 de dezembro de 2026). Em 2014, um estudo com o HARPS analisou 493 exocometas da estrela e achou duas famílias (comunicado eso1432 do ESO, 22 de outubro de 2014; distância de cerca de 63 anos-luz). Por isso "dobrou" vale **só para sistemas vistos por trânsito**, e 133 é o total de exocometas **em trânsito**.
- "Dobrou" é a contagem dos autores. Há na literatura trânsitos atribuídos a exocometas em dados do Kepler, como os de KIC 3542116 e KIC 11084727 (Rappaport et al. 2018), que o artigo não menciona; o texto da p. 2 fala em sistemas "studied in depth". Atribuir sempre: "pela contagem dos autores".
- TESS: satélite da NASA lançado em 18 de abril de 2018 para procurar planetas por trânsito; observa o céu em setores de cerca de 27 dias.
- 1I/'Oumuamua (2017), 2I/Borisov (2019) e 3I/ATLAS (2025): os três objetos interestelares conhecidos citados no artigo.
- As constelações citadas no post (Erídano para J045959, Tucano para TYC-8830) são compatíveis com as coordenadas da Tabela 1, mas não constam do artigo. As distâncias das duas estrelas não estão no artigo: não confirmado; não citar.

Sobre o post do Universe Today: não usar os apelidos inventados para as estrelas. Ele fala em "surprising even to them", afirmação que o artigo não faz. O nome do ilustrador é L. Calçada.

Matérias vizinhas já publicadas: a de Beta Pictoris (28/12/2026) abre com a estrela no céu do hemisfério Sul; a de cometas em sistemas compactos (7/12/2026) abre com cem mil cometas além de Netuno. Evitar as duas aberturas.

## 6. Lacunas para o leitor leigo
- **Trânsito.** CONTEXTO: quando um corpo passa entre nós e uma estrela, bloqueia parte da luz. O brilho cai e volta. Só acontece se a órbita estiver alinhada com a linha de visada, e por isso a maioria dos sistemas escapa.
- **Barbatana de tubarão.** FONTE: a coma, densa, entra primeiro e derruba o brilho depressa; a cauda, rarefeita, sai aos poucos e o brilho volta devagar. CONTEXTO: um planeta, disco opaco, dá um mergulho simétrico de fundo quase plano.
- **Por que um corpo de poucos quilômetros escurece uma estrela em vários por cento.** CONTEXTO: o núcleo é pequeno demais para isso; quem bloqueia a luz é a nuvem de poeira liberada, incomparavelmente maior. O tamanho do núcleo é deduzido da quantidade de poeira.
- **Coma, núcleo e cauda.** CONTEXTO: o núcleo é um bloco de gelo, rocha e poeira; aquecido, solta gás e poeira que formam a coma ao redor e a cauda, empurrada pela luz e pelo vento da estrela.
- **Disco de detritos e disco extremo.** FONTE: poeira de colisões entre asteroides e cometas; no extremo, a poeira devolve ao menos 1% da luz da estrela (f ≥ 10⁻²) e o infravermelho varia de modo irregular. CONTEXTO: a poeira absorve luz e a reemite como calor, no infravermelho.
- **Cascata colisional.** CONTEXTO: corpos grandes se quebram em menores, que se quebram em menores ainda, até virar poeira. O resultado é uma proporção previsível entre grandes e pequenos.
- **Lei de potência quebrada.** CONTEXTO: regra em que o número de corpos cai de forma regular com o tamanho; "quebrada" quando a queda muda de ritmo num certo tamanho. FONTE: aqui, a mudança ocorre em 1,88 km e 3,37 km de raio.
- **Pilha de entulho e corpo sólido.** CONTEXTO: muitos corpos pequenos são aglomerados soltos unidos por gravidade fraca; outros são blocos coesos. Quebram-se de modos diferentes, e isso muda a proporção de tamanhos.
- **Variação da estrela e processo gaussiano.** CONTEXTO: manchas e rotação mudam o brilho. O processo gaussiano é um método estatístico que aprende o ritmo da estrela nos trechos sem trânsito e estima como ela brilharia nos demais.
- **Critério de Akaike.** FONTE: nota comparativa entre dois modelos que leva em conta o número de parâmetros; ganha o de valor menor.
- **Semieixo maior e duração.** FONTE: supondo órbita circular, a duração do trânsito dá a distância. CONTEXTO: quanto mais longe da estrela, mais lento o corpo e mais demorada a passagem.
- **Unidade astronômica.** CONTEXTO: distância média entre a Terra e o Sol, cerca de 150 milhões de km; 0,2 UA são 30 milhões de km, mais perto que Mercúrio (0,39 UA).
- **Espalhamento para a frente.** CONTEXTO: grãos de poeira desviam a luz sobretudo para a frente, como o para-brisa sujo que brilha contra o Sol; antes de tapar a estrela, a nuvem pode mandar luz extra na nossa direção.
- **Espectroscopia de exocometas.** CONTEXTO: o gás do cometa absorve cores específicas da luz da estrela; as linhas aparecem e somem, deslocadas pelo movimento.

## 7. Analogias e cenas de abertura
Analogias:
1. Um caminhão de terra numa estrada: a cabine e a carga tapam a paisagem de uma vez; a poeira que ele levanta se desfaz aos poucos. É a barbatana de tubarão.
2. Contar pedras depois de uma britadeira: a proporção entre blocos, cascalho e areia diz como a rocha se quebrou, mesmo sem ver a quebra.
3. Uma revoada vista ao longe: vários pássaros alinhados parecem uma mancha só, e quanto mais fundo o campo de visão, mais aves se somam. É o efeito de linha de visada.

Cenas de abertura:
1. O gráfico de uma estrela que parece falhar: mais de dois mergulhos a cada três dias, em média (0,71 por dia), cada um a sombra da poeira de um corpo de poucos quilômetros.
2. Um satélite feito para achar planetas grava, sem que ninguém tivesse pedido, a passagem de cometas; anos depois, alguém confere as curvas a olho, uma a uma.
3. O caminhão de poeira na estrada: a forma da sombra entrega o que passou.

## 8. Inventário visual
Oito figuras no artigo (todas extraídas inteiras; CC BY-NC-ND 4.0, sem recorte de painéis nem tradução) e uma ilustração do ESO (CC BY 4.0).
- **fig01** (Figure 1, p. 5): "Figure 1. Left Column: Quick-Look Pipeline (QLP; C. X. Huang et al. (2020)) generated light curves of TESS Sectors 5, 32, and 98 for J045959. Stellar variability has been subtracted using the GP architecture in T. M. Wainer et al. (2026) (see Appendix B). Right Column: Examples of exocomet transits modeled in J045959. Both exocomets demonstrate the characteristic ’shark fin’ morphology with a steep ingress and exponential decay back to baseline in egress. The top panel shows an increase in flux right before ingress, which may be the result of incomplete subtraction of stellar variability or forward scattering of dust in the coma (See Section 4.3 for more details). The exocomet model, over-plotted in cyan, describes both events well."
- **fig02** (Figure 2, p. 6): "Figure 2. Left Column: QLP generated light curves of TESS Sectors 1, 28, and 68 for TYC-8830. Stellar variability has been subtracted using the GP architecture of T. M. Wainer et al. (2026) (Appendix B). Right Column: The top panel shows an example of a multi-component exocomet transit modeled in TYC-8830. The transit shows the typical asymmetric transit morphology. The bottom panel shows a short duration, shallow, Gaussian transit observed in TYC-8830 that may be the result of an exocomet, dust dipper, or other transiting debris (see Section 3.3)."
- **fig03** (Figure 3, p. 7): "Figure 3. Size distributions for J045959 and TYC-8830, plotted with the other transiting exocomet systems, the solar system, 3I/ATLAS, and 2I/Borisov (1I/Oumuamua’s estimated radius is smaller than our x-axis lower limit). For J045959 we report a broken power law index of γR<break = 0.12 ± 0.52 below the break point at 1.88 km and γR>break = 4.68 ± 2.42 above the break point. For TYC-8830 we report a power-law index of γR<break = 0.28 ± 1.98 below the break point of 3.37 km and γR>break = 4.1 ± 6.12 above the break point. The distribution for TYC-8830 contains both exocomets and other indeterminate transiting debris."
- **fig04** (Figure 4, p. 9): "Figure 4. Exocomets in J045959 plotted as a function of comet radius and semi-major axis. Comet radius appears to increase as semi-major axis increases. The purple dashed line is our best-fit power law to the data from scipy.optimize.curve_fit, which yields a power law index of γ = −0.11 ± 0.58."
- **fig05** (Figure 5, p. 16): "Figure 5. GP fit for Sector 32 of J045959. Top panel: The normalized QLP light curve of J045959 Sector 32 before removing stellar variability with a GP. The median GP value is shown with the solid blue line, and the 1σ uncertainties are shaded in blue. The uncertainties are large in regions where exocomet candidates and variability of uncertain origins were masked prior to performing the GP fit. Bottom panel: The normalized QLP light curve of J045959 Sector 32 after removing stellar variability. The exocomet transits are readily identifiable from the detrended baseline."
- **fig06** (Figure 6, p. 17): "Figure 6. GP fit for Sector 28 of TYC-8830. Top panel: The normalized QLP light curve of TYC-8830 Sector 28 before removing stellar variability with a GP. The median GP value is shown with the solid blue line, and the 1σ uncertainties are shaded in blue. The uncertainties are large in regions where exocomet candidates and transiting debris were masked out prior to preforming the GP fit. Bottom panel: The normalized QLP light curve of TYC-8830 Sector 28 after removing stellar variability. The exocomet and other debris transits are distinct from the detrended baseline."
- **fig07** (Figure 7, p. 17): "Figure 7. From left to right: A classic shark-fin exocomet transit, a classic shark-fin transit with a flux increase before ingress, and a reverse shark-fin transit."
- **fig08** (Figure 8, p. 18): "Figure 8. Left: A 2-component exocomet transit. Right: a 2-component Gaussian debris transit."
- **fig09** (Ilustração (ESO, eso1432a), página eso1432a do ESO): "Artist’s impression of exocomets around Beta Pictoris. This artist’s impression shows exocomets orbiting the star Beta Pictoris. Astronomers analysing observations of nearly 500 individual comets made with the HARPS instrument at ESO’s La Silla Observatory have discovered two families of exocomets around this nearby young star. The first consists of old exocomets that have made multiple passages near the star. The second family, shown in this illustration, consists of younger exocomets on the same orbit, which probably came from the recent breakup of one or more larger objects."

Observações de leitura (LEITURA, pelo eixo de tempo): os três exemplos de fig07 são do Setor 98, portanto de J045959; em fig08, o par da esquerda é do Setor 32 de J045959 e o da direita, do Setor 28 de TYC-8830. O painel superior direito de fig02 mostra o mesmo evento que aparece por volta do dia 2078,5 em fig06.

## 9. Imagens acrescentadas
Total da matéria: 11 imagens (8 figuras do artigo, 1 ilustração do post em versão maior do ESO, 2 de acervo).
- **fig09** (já presente): é a imagem do post do Universe Today, na versão maior e sem corte do ESO. Origem: https://www.eso.org/public/images/eso1432a/. Licença: CC BY 4.0. Rende mais ao lado da explicação do que é um exocometa ou da passagem sobre Beta Pictoris. A cópia do post, menor e cortada, não entrou por repetir esta.
- **fig10**: ilustração do satélite TESS. Origem: https://science.nasa.gov/mission/tess/. Crédito: NASA's Goddard Space Flight Center; a NASA não informa a data. Licença: uso livre segundo as diretrizes de mídia da NASA (https://www.nasa.gov/nasa-brand-center/images-and-media/). Rende mais ao lado da apresentação do satélite e do método do trânsito.
- **fig11**: mosaico do céu inteiro com 96 setores do TESS, até setembro de 2025. Origem: https://science.nasa.gov/missions/tess/nasas-planet-hunting-tess-reveals-dazzling-night-sky/ (13 de maio de 2026). Crédito: NASA/MIT/TESS e Veselin Kostov (University of Maryland College Park). Licença: a mesma da fig10. Rende mais ao lado da explicação dos setores ou da busca nos 25 discos. Os pontos são planetas e candidatos, não exocometas, e o Setor 98, um dos usados no estudo, não faz parte dos 96 do mosaico.
