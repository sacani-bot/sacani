# Dossiê — AeSI, o interferômetro de um quilômetro na Lua

## Fontes e siglas

- **[U]** post do Universe Today, Andy Tomaswick, 23 dez. 2026 (pauta): https://www.universetoday.com/articles/nasa-moves-forward-on-phase-ii-design-for-a-kilometer-wide-super-telescope-on-the-moon
- **[N]** página da NASA sobre o estudo da Fase II, 18 dez. 2026: https://www.nasa.gov/directorates/stmd/niac/niac-studies/a-lunar-long-baseline-optical-imaging-interferometer-artemis-enabled-stellar-imager-aesi/
- **[S]** anúncio da NASA dos 11 selecionados, 18 dez. 2026: https://www.nasa.gov/directorates/stmd/niac/nasa-announces-new-awards-for-11-innovative-aerospace-concepts/
- **[R]** relatório final da Fase I, Carpenter e equipe, 128 páginas, 59 figuras, arXiv:2503.02105 (3 mar. 2025) e NTRS 20250002164. Lido inteiro. **p. = página do PDF** (não a impressa no rodapé). Sem revisão por pares.
- **[C24]** artigo de conferência (SPIE, 2024), Rau et al., arXiv:2408.04699, 6 p.
- **[V26]** revisão da área, Gioia Rau, arXiv:2607.07746 (jul. 2026), 21 p., a sair nos anais da SPIE. Atenção: Rau é da equipe do AeSI; não é avaliação independente.
- **[U24]** post anterior do Universe Today sobre a Fase I (set. 2024), de Laurence Tognetti, com entrevista de Gioia Rau: https://www.universetoday.com/168511/artemis-missions-could-put-the-most-powerful-imaging-telescope-on-the-moon/
- **[E1]** ESO, página do VLTI: https://www.eso.org/public/teles-instr/paranal-observatory/vlt/vlti/ · **[E2]** Antares, 2017: https://www.eso.org/public/news/eso1726/ · **[E3]** π1 Gruis, 2017: https://www.eso.org/public/news/eso1741/
- **[A]** NASA, atualização do Artemis, 23 out. 2026: https://www.nasa.gov/blogs/missions/2026/10/23/nasa-shares-artemis-acceleration-plans-for-moon-missions/
- **[D]** NASA e Departamento de Energia, reator lunar até 2030, jan. 2026: https://www.nasa.gov/news-release/nasa-department-of-energy-to-develop-lunar-surface-reactor-by-2030
- **[P]** NASA Langley, resultados do RAC, AGU, dez. 2025: https://ntrs.nasa.gov/citations/20250010853
- **[M]** MoonLITE, van Belle et al., 2024: https://arxiv.org/abs/2408.01392

## 1. Fato central

A NASA selecionou para a Fase II do programa NIAC, em anúncio de 18 de dezembro de 2026, o estudo liderado por Kenneth Carpenter (Goddard) de um interferômetro óptico e ultravioleta na Lua, o AeSI: 15 espelhos de cerca de um metro sobre carrinhos, espalhados por até um quilômetro, que trabalhariam juntos para fotografar a superfície de outras estrelas. É um **estudo de conceito**, de até US$ 750 mil em dois anos, não uma missão aprovada.

## 2. Inventário de dados

### 2.1 Fase II [N], [S]
- Publicada em 18 dez. 2026; investigador: Kenneth Carpenter, NASA Goddard Space Flight Center.
- Fase II do NIAC: "up to $750,000 each over two years"; 11 conceitos; todos já haviam concluído a Fase I. É teto; o valor exato deste estudo não consta. Depois da Fase II, "could advance" à fase final [S].
- Cinco objetivos [N]: (1) melhorar o projeto do instrumento e demonstrar a viabilidade "by building and demonstrating a prototype of the control system"; (2) refinar o combate à poeira e à luz espalhada; (3) otimizar a observação de dia e de noite e avaliar um lugar mais distante do polo sul que o da Fase I; (4) refinar o roteiro de tecnologia; (5) detalhar o papel do Artemis e a combinação de humanos e robôs.
- Coerência: "10-100+ seconds vs. the atmospheric limit of a few milli-seconds" [N].
- Fase I: "retired several first-order feasibility risks"; 15 elementos, "expandable to 30+" [N].
- [N] fala em lançar "the technical foundation" para, no futuro, ver superfície e clima dos exoplanetas mais próximos. **O AeSI em si não promete isso.**

### 2.2 O que o post acrescenta [U]
- Fase I concedida em 2024. Espelhos de cerca de um metro; 15 robôs, até 30.
- O autor avalia, sem citar fonte: "We'd be looking at the late 2030s at best"; "if it ever is". Nenhum documento da NASA lido traz data. Usar só como avaliação do autor do post, ou omitir.
- O post não traz fala de entrevista.

### 2.3 Resumo e introdução do relatório [R]
- Estudo de 9 meses (p. 9); começou em abr. 2024 [C24]. 27 autores no arXiv.
- Projeto de base: 15 espelhos primários em arranjo de 1 km de diâmetro (p. 9), expansível a 30 e a arranjos maiores.
- Meta de resolução: "100x that of the Hubble Space Telescope", de 1200 a 6600 Å, isto é, 120 a 660 nm (p. 13).
- Coerência na Lua: 10–100+ s; na Terra: ~1 ms (p. 10).
- Alvos: estrelas do tipo solar próximas (~4 pc) e supergigantes a mais de 2 kpc (p. 11). Em anos-luz: ~13 e mais de ~6.500 (conversão da redação).
- Stellar Imager (SI), 2003–2005 (p. 12): 30 espelhos em "mirrorsats", abertura típica de ~0,5 km, ajustável de 100 a 1.000 m; combinador a 5 km; 31 elementos em formação, perto do ponto L2 Sol-Terra.
- Bely et al. 1996: sem infraestrutura lunar, o voo livre era melhor (p. 10).
- Ideia anterior à Fase I: 6 elementos, cada um com um segundo rover para a linha de atraso. Passou a 15, sem os segundos rovers, graças ao arranjo elíptico (p. 13). A abertura virtual vai de 500 m a 1 km (p. 14).
- Detalhe em estrelas (p. 15): >80 elementos de resolução em Alfa Centauri A; >50 em Alfa Centauri B, Procyon A e Sirius A; ~20 em Epsilon Eridani, Tau Ceti e Beta Hydri.

### 2.4 Ciência [R], p. 17–32
- Objetivo primário: imagens de estrelas parecidas com o Sol, para entender o magnetismo e o dínamo.
- Camada do dínamo solar: os 200.000 km externos; ciclo irregular de 11 anos; observar uma só estrela não basta (p. 17).
- HD 166620, estrela K2, entrou em estado parecido com o mínimo de Maunder (p. 17–18; Luhn et al. 2022).
- Astrossismologia: observações de um mês; até hoje "impossible to detect large numbers of modes of l>3 in stars other than the Sun" (p. 22).
- Exoplanetas: manchas da estrela podem imitar ou esconder sinais da atmosfera do planeta (p. 24); nuvens de magnésio que escapam de Júpiteres ultraquentes (p. 25).
- Supergigantes: escurecimento de Betelgeuse em 2019 (p. 25; Montargès et al. 2021), possível nuvem de poeira.
- Resolução: 0,0516 milissegundo de arco para 1.000 m em 2500 Å (nota da p. 27).
- Supernova no Grupo Local: uma observável a cada 5 a 20 anos, taxa "quite uncertain" (p. 28).
- Núcleos ativos: simulação da Fig. 2.9 usou 30 espelhos em círculo de 500 m (p. 32).

### 2.5 Missão [R], p. 33–45
- Interferômetros ópticos existem na Terra desde os anos 1970 (Labeyrie 1975, p. 35).
- São 16 peças: 15 primários e 1 central (p. 35).
- Poeira: camada de levitação de ~30 cm; óptica a mais de um metro do chão (p. 36).
- Lugar: a ~2–10 km de uma base Artemis (em estudo); declive menor que 15°; espaço para 1–2 km (p. 39). Fase I supôs perto de Connecting Ridge (p. 40).
- Noites no polo sul: 9 a 14 dias em alguns pontos; 7 a 13 em outros, com sombras extras de 0,1 a 3 dias (p. 40).
- Central: ~2.700 kg; 4,5 m de altura × 4,3 × 4,3 m (p. 41). Starship cogitada para o transporte; New Glenn e SLS como alternativas (p. 107).
- A central não se move; falha de um carrinho não para o observatório (p. 42–43, 53).
- Projeto de base opera **de dia**, com energia solar (p. 43).

### 2.6 Instrumento [R], p. 46–71
- Meta: imagens de 30×30 elementos. Um telescópio único precisaria de abertura de meio quilômetro; "Neither current technology nor any foreseeable advancements enable us to build this" (p. 46).
- "AeSI trades collecting area for resolution" (p. 46).
- N telescópios dão N(N−1)/2 pares (p. 47): 15 dão 105; 30 dão 435 (conta da redação).
- Imagem 30×30 com 15 espelhos: "four reconfigurations" (p. 51).
- Caminhos ópticos estáveis em melhor que λ/10 (p. 48).
- Demonstração em laboratório com 75 aberturas, 5 filas de 15 (p. 48, 50). Combinadores de seis feixes já operam em CHARA e NPOI (p. 48).
- Alvo no zênite: círculo; fora dele: elipse, com a central no foco distante (p. 51). Cada apontamento dá cerca de uma hora de observação.
- Sete espelhos por carrinho (p. 54). Atraso muda até 2 m por hora, corrigido com 1 m de curso (p. 70).
- Erro de 4 nm no atraso reduz a visibilidade em 5% (p. 70).
- Após mover um carrinho: exposição de 100 s exige conhecer a distância a 0,25 mm; erro de 1 cm ainda permite 1 s; quatro estrelas brilhantes dão precisão melhor que um mícron (p. 61).
- 13 reflexões; só **6,6%** da luz ultravioleta chega ao detector; 3,5% da visível (p. 61–62).
- Sol espalhado: ~150 fótons/s, como uma estrela de magnitude 19,4; estimativa de ordem de grandeza (p. 65).
- Detector: pixels de 7 µm existem; o projeto supõe 2 µm (p. 67, 111).

### 2.7 Energia e comunicações [R], p. 91–99
- Temperatura na superfície: ~35 K a 400 K (p. 92), ou −238 °C a 127 °C.
- Vida suposta de 5 anos; noite mais longa de 15 dias (p. 93).
- Bateria da central: 1.806 kg, 220 kWh; de cada carrinho: 438 kg, 53,4 kWh (p. 93). Total das baterias: 8.376 kg (conta da redação).
- Regras atuais proíbem astronautas de manusear ou se aproximar de baterias desse tamanho (p. 93).
- Dados: 43 GB por dia (p. 97).

### 2.8 Avaliação e futuro [R], p. 101–119
- Itens em TRL 6 ou mais, menos a linha de atraso (p. 101).
- "compelling motivation that justifies ≥$1B" (p. 101). **Não é orçamento**: o relatório diz que falta um modelo de custo (p. 108).
- Alvos com mais de 10 elementos no disco, céu inteiro, a menos de 20 pc: 462 estrelas; >20: 143; >30: 63 (p. 102). Só no céu do sul: 229; hospedeiras de exoplanetas caem de 17 para 8; supergigantes, de 280 para 153 (p. 102–103).
- Reator de fissão: permitiria observar sem parar e dobraria a eficiência (p. 114).
- Maior desafio: "the low sensitivity in the UV due to the numerous reflections" (p. 113).

## 3. Citações possíveis

1. "AeSI trades collecting area for resolution" [R, p. 46]
2. "Neither current technology nor any foreseeable advancements enable us to build this." [R, p. 46; sobre um espelho único de meio quilômetro]
3. "Power is the primary challenge for operating instrumentation on the Moon" [R, p. 92]
4. "The biggest challenge facing the AeSI development is the low sensitivity in the UV due to the numerous reflections in the currently-designed optical train." [R, p. 113]
5. "we have not identified any fundamental flaws in the concept" [R, p. 115]
6. "The Baseline design presented in this report is only one solution and not an optimal solution." [R, p. 91]
7. "This study did not explicitly address contamination and dust mitigation strategies" [R, p. 107]
8. "A lunar interferometer has advantages over Earth-based facilities: longer coherence times (…) mean higher sensitivity" [N]
9. "the stability problem is transformed rather than eliminated" [V26, seção 4.1]
10. "The motivation behind this study is to assess whether we can build and operate, in collaboration with the human Artemis Program, a large, sparse aperture observatory (interferometer) on the lunar surface" [Gioia Rau, em entrevista ao Universe Today, U24, 2024]
11. "To be clear, it will probably still be a while before AeSI is built, if it ever is." [Andy Tomaswick, U; é o autor do post, não a equipe]

## 4. Ressalvas e limitações

Declaradas pela fonte:
- Poeira e contaminação não foram tratadas explicitamente na Fase I (p. 107); rover não foi estudado, e a massa dos carrinhos ficou sem estimativa (p. 89, 112); óptica de ponta a ponta incompleta (p. 110); mecanismos, detectores e controle térmico final fora do escopo (p. 110–111).
- Sem modelo de custo (p. 108). Local depende de base Artemis ainda não escolhida (p. 103).
- Do polo sul perde-se cerca de metade dos alvos (p. 104); o voo livre ainda leva vantagem na cobertura do céu (p. 116).
- Estrelas jovens com discos "are not considered viable targets" sem ganho grande de sensibilidade (p. 118). **O post e a página da NASA citam discos de formação de planetas; a matéria precisa dessa ressalva.** Lyman-alfa de atmosferas em fuga também fica fora do projeto atual.
- Trilhos em vez de carrinhos seguem em aberto (p. 42, 108).

Inconsistências internas (registrar, não resolver):
- **Bateria da central:** 1.806 kg (p. 93) contra 1.060 kg na tabela de massas que soma ~2.700 kg (p. 90). A massa total da central é "rough".
- **Observação à noite:** o texto diz noites curtas de 2–3 dias (p. 93); a Fig. 3.43 mostra 100% da carga até ~8 dias na central e ~6 no carrinho.
- **Rotação da Lua:** 3,36×10⁻⁶ rad/s e "half a degree" por hora (p. 61) não combinam entre si. Não citar o primeiro.
- **Estrelas:** 462 no texto e 460 na Tabela 4.1. Usar 462.
- **Refletividade no UV:** 0,85 no texto, 0,8 na tabela; o total de 6,6% corresponde a 0,85.
- **Reconfigurações:** "a couple of times" (p. 47) e "four" (p. 51).
- **Comparação com o Hubble:** 100 vezes [R]; ~200 vezes, segundo Rau [U24]. Usar 100, do relatório.
- **Linha de base:** meta principal pede ~0,5 km; o projeto chega a 1 km. [C24] ainda falava em 0,5 km e seis elementos.
- **Exposição na Terra:** ~1 ms (p. 10), "a few milliseconds" (p. 60 e [N]). Usar "poucos milésimos de segundo".

Problemas do post [U]:
- "millions of kilometers in the case of a system like VLBI": sem apoio; não usar.
- "kilometer-wide super telescope": é a largura do arranjo, não de um espelho.
- A "noite de duas semanas" vale longe dos polos; no polo sul varia de lugar para lugar.
- Reator: não é parte decidida do projeto; é alternativa em estudo.

## 5. Mapa de contexto

- **1970s:** Labeyrie combina luz de telescópios separados (1975) [R].
- **1996:** Bely et al. preferem o voo livre. **2003–2005:** NASA estuda o Stellar Imager. **2024:** Fase I. **Mar. 2025:** relatório. **Dez. 2026:** Fase II.
- **Na Terra, hoje.** CHARA (Califórnia): seis telescópios de 1 m, linhas de base de até 331 m, 0,20 milissegundo de arco no visível [V26]. VLTI (Chile): quatro telescópios de 8,2 m ou quatro móveis de 1,8 m, equivalente a até 200 m [E1]; precisão de um milésimo de milímetro no caminho da luz [E1].
- **Estrelas já resolvidas.** Antares, 2017, então a imagem mais detalhada de uma estrela além do Sol; diâmetro ~700 vezes o do Sol [E2]. π1 Gruis, 2017: células de ~120 milhões de km, contra ~1.500 km no Sol [E3]. São gigantes; estrelas como o Sol são muito menores no céu.
- **Telescópio que já funcionou na Lua.** LUT, na Chang'e-3: ~18 meses de desempenho estável, sem sinal de degradação por poeira, com a cobertura fechada ao nascer e ao pôr do Sol [V26].
- **Poeira, dado novo.** RAC pousou com o Blue Ghost em 2 mar. 2025; a apresentação conclui que "Proximal activities can strongly influence lunar dust accumulation" [P]. Relevante para carrinhos em movimento perto de uma base.
- **Passo menor.** MoonLITE: proposta com dois telescópios, a 100 m um do outro, levados por um pousador comercial [M]. Seleção: não confirmada. [V26] dá ~1 milissegundo de arco e [M] fala em resolução abaixo de um milissegundo; não citar número.
- **Custo sem referência.** "No astronomical space interferometer has ever flown" [V26, seção 7].
- **Artemis.** Artemis III: órbita baixa da Terra em 2027, sem pouso. Artemis IV: primeiro pouso, previsto para 2028 [A]. O relatório é anterior e ainda cita um experimento na superfície na Artemis III.
- **Energia.** NASA e Departamento de Energia: reator lunar até 2030 [D]. Situação em dez. 2026: não confirmada.
- **Próximos passos** segundo [N]: os cinco objetivos de 2.1. Nenhuma data de voo.

## 6. Lacunas para o leitor leigo

- **Interferometria.** FONTE: mede correlações da luz de telescópios separados e reconstrói a imagem por transformada de Fourier (p. 10, 47). CONTEXTO: a luz é onda; somadas, duas ondas se reforçam ou se cancelam, e o padrão de franjas guarda informação sobre a forma do alvo.
- **Resolução não é área coletora.** FONTE: troca-se área por resolução. CONTEXTO: a nitidez depende da distância entre os espelhos; a quantidade de luz, da área somada. Quinze espelhos de 1 m somam ~12 m²; um disco cheio de 1 km teria ~785 mil m² (conta da redação). Daí as exposições longas.
- **Milissegundo de arco.** CONTEXTO: um grau tem 3.600 segundos de arco; o milissegundo é a milésima parte de um deles. 0,05 milissegundo equivale a ver ~10 cm na Lua a partir da Terra (conta da redação, 384 mil km).
- **Tempo de coerência.** FONTE: milésimos de segundo na Terra, 10 a mais de 100 segundos na Lua, limitados pelo instrumento. CONTEXTO: é por quanto tempo se pode somar luz antes que as franjas borrem.
- **Linha de atraso.** FONTE: par de espelhos móveis que iguala o caminho da luz. CONTEXTO: a mesma frente de onda chega antes a um espelho que a outro; sem compensar, não há franja.
- **Por que elipse.** FONTE: com a central no foco, A+B=C (p. 51–52).
- **Ultravioleta.** FONTE: bloqueado pela atmosfera; mostra regiões magnéticas e cromosfera. CONTEXTO: o ozônio absorve boa parte dele.
- **Dínamo estelar.** CONTEXTO: o movimento de gás eletricamente condutor gera campo magnético; no Sol, produz manchas e erupções.
- **Astrossismologia.** FONTE: ondas sonoras no interior alteram brilho e velocidade da superfície. CONTEXTO: como sismos revelam o interior da Terra.
- **Formação em voo.** FONTE: ~31 naves no Stellar Imager. A Lua troca esse problema por poeira, noite, terreno e temperatura.
- **NIAC.** FONTE [S]: financia ideias iniciais, em fases. Selecionar não é aprovar missão.
- **TRL.** CONTEXTO: escala da NASA de 1 a 9 para a maturidade de uma tecnologia; 9 é a já provada em voo.

## 7. Analogias e aberturas

Analogias:
1. Duas pedras num lago: onde as ondas se cruzam, o desenho denuncia de onde vieram. O interferômetro lê esse desenho na luz.
2. Um mosaico com poucas peças: a imagem não sai pronta; mudar os carrinhos de lugar põe peças novas até a figura aparecer.
3. Corredores em raias de comprimentos diferentes que precisam cruzar a chegada juntos: a elipse acerta as raias, a linha de atraso acerta os centímetros finais.

Aberturas (cenas hipotéticas, a apresentar como tal):
1. Quinze carrinhos param sobre o solo cinzento, viram os espelhos para a mesma estrela e ficam imóveis por uma hora.
2. A olho nu e em quase todo telescópio, uma estrela é um ponto. A vontade de ver nela um lugar, com manchas e tempestades.
3. Antares em 2017: um disco alaranjado e borrado, o retrato mais detalhado de uma estrela além do Sol até então; e a pergunta de como fazer o mesmo com uma estrela do tamanho da nossa.

## 8. Inventário visual

Na matéria (as legendas originais integrais estão em `figuras.json`):

| Id | Rótulo | Página | Conteúdo |
|---|---|---|---|
| fig01 | imagem do post | 1 | concepção artística do conjunto |
| fig02 | Figure 1.1 | 11 | simulações de imagem, 125 a 500 m |
| fig03 | ESO paranal-3ats | – | telescópios móveis do VLTI |
| fig04 | ESO eso1741a | – | π1 Gruis pelo VLTI |
| fig05 | Figure 1.2 | 12 | Stellar Imager |
| fig06 | Figure 1.3 | 14 | antes e depois da Fase I |
| fig07 | Figure 3.2 | 34 | carrinho e central |
| fig08 | Figure 3.3 | 35 | arranjo elíptico |
| fig09 | Figure 3.11 | 52 | geometria dos caminhos |
| fig10 | Figure 3.12 | 54 | espelhos M1 a M7 |
| fig11 | Figure 3.4 | 36 | central e medidas |
| fig12 | Figure 3.6 | 41 | locais no polo sul |
| fig13 | Figure 3.43 | 95 | carga científica e noite lunar |
| fig14 | Figure 4.2 | 105 | alvos por latitude |
| fig15 | ESO eso2109a | – | Betelgeuse, 2019 e 2020 |

As outras figuras do relatório ficaram de fora por serem técnicas demais ou repetidas: 0-1 e 3.1 (ilustrações iguais às usadas), 2.1–2.9 (contexto científico; a 2.9 repete um quadro da 1.1), 3.5, 3.7–3.10, 3.13–3.42 (óptica, térmica, potência), 3.44–3.46 (comunicações), 4.1 e 4.3 (mesmo dado da 4.2). As legendas delas estão no relatório.

## 9. Imagens acrescentadas

Total: 15 imagens. Uma do post (fig01), 11 do relatório da Fase I e três de acervo (fig03, fig04, fig15), todas do ESO, sob CC BY 4.0.

| Id | Origem | Licença | Onde rende mais |
|---|---|---|---|
| fig03 | https://www.eso.org/public/images/paranal-3ats/ | CC BY 4.0 (ESO) | interferômetros que já funcionam na Terra; trilhos ou carrinhos |
| fig04 | https://www.eso.org/public/images/eso1741a/ | CC BY 4.0 (ESO) | o que já se conseguiu ver da superfície de outras estrelas (π1 Gruis, 2017) |
| fig15 | https://www.eso.org/public/images/eso2109a/ | CC BY 4.0 (ESO/M. Montargès et al.) | supergigantes como alvo; escurecimento de Betelgeuse em 2019 |

- fig04 trocou a imagem de Antares pela de π1 Gruis: a de Antares só existe com 600 pixels de largura. Antares pode seguir no texto (abertura 3 da seção 7), mas a figura ao lado é de π1 Gruis; não descrever uma pela outra.
- fig15 foi feita com um só telescópio (SPHERE, no VLT), não com o interferômetro. Não usar como exemplo de interferometria.
- fig05 foi recortada de novo, para tirar um resto de texto da página acima da figura.
- Ficaram de fora: o mosaico da cratera Shackleton (NASA/KARI/ASU, 985 pixels de largura; a fig12 já mostra o polo sul) e o CHARA, sem imagem com licença conferida. A Figure 3.5 do relatório, sobre a duração das noites, tem baixa definição e a barra final cortada no próprio original.
