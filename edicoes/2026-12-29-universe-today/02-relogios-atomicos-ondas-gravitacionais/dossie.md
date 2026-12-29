# Dossiê — Relógios atômicos em satélites para detectar ondas gravitacionais

Fonte principal (AR): Ganapathy, Singh, Singamsetty e Kolkowitz, "Gravitational-wave astronomy with a space-based optical clock network", arXiv:2606.01516v2 (26/8/2026; a primeira página traz "Dated: August 28, 2026"), 21 páginas, 20 figuras, 3 tabelas, 83 referências, CC BY-NC-SA 4.0. Publicado na Physical Review D em 9/12/2026 (DOI 10.1103/xr78-l2zs). **O texto da revista não foi lido**; as páginas citadas são as do arXiv. A v1 é de 1/6/2026.
Fonte secundária (UCB): comunicado da UC Berkeley, 9/12/2026. Pauta (UT): post de Andy Tomaswick no Universe Today, 14/12/2026. As falas de Ganapathy e Kolkowitz foram dadas **ao comunicado da UC Berkeley**, não ao Universe Today.

Natureza do trabalho: **proposta teórica e análise de sinais simulados**. Nenhum satélite foi construído, nenhuma onda foi detectada.

## 1. Fato central em uma frase

Quatro físicos da Universidade da Califórnia em Berkeley publicaram em 9 de dezembro de 2026, na Physical Review D, um estudo teórico com sinais simulados que mostra como pares de satélites com relógios atômicos ópticos, a 10 milhões de quilômetros um do outro, poderiam medir ondas gravitacionais na faixa entre 0,01 e 1 hertz, mal coberta pela LISA e pelos detectores terrestres, e localizar no céu pares de buracos negros de massa intermediária.

## 2. Inventário de dados

### Resumo e introdução (AR, p. 1-2)
- Primeira detecção da fusão de um par de buracos negros: "a decade ago". A rede internacional concluiu há pouco a quarta campanha de observação (O4); o número de eventos detectados é de "nearly 400" (p. 1; inclui candidatos públicos, refs. 2-4, base consultada em 29/5/2026).
- Esses dados também "hinted at the existence of elusive intermediate-mass black holes" (ref. 9, Abbott et al. 2022).
- Detectores terrestres são limitados, nas frequências baixas, por ruído sísmico e técnico. Propostas de terceira geração: Cosmic Explorer e Einstein Telescope.
- LISA abrirá a faixa dos mili-hertz: buracos negros supermassivos, estrutura da Via Láctea, fundo estocástico. A sensibilidade dela cai bruscamente acima de 10 mHz, o que deixa a região de deci-hertz a hertz em grande parte inexplorada.
- Interesse da faixa: pares de buracos negros de massa intermediária (IMBH) e a fase inicial da espiral de estrelas de nêutrons, útil para localizar a quilonova que se segue.
- Outros conceitos para a mesma lacuna: DECIGO e BBO. Outra família de sensores atômicos: interferômetros de átomos, terrestres e espaciais.
- Novidade declarada: trabalhos anteriores se apoiavam em limites de sensibilidade (projeção quântica e informação de Fisher); este constrói protocolos concretos de medição e extrai os parâmetros da fonte a partir de dados simulados (p. 1).
- Princípio: a onda modula o tempo de chegada da luz ao longo do enlace. Resposta Doppler de um só sentido formalizada por Estabrook e Wahlquist (1975) e usada por Hellings e Downs (1983) nas redes de pulsares; colaborações como a NANOGrav publicaram evidência forte de um fundo em nano-hertz (2023).
- Transição do relógio: 1S0–3P0 do estrôncio-87 (87Sr).

### II. Comparação diferencial de relógios (p. 2-3)
- Dois conjuntos de átomos distantes são sondados com o mesmo laser. O laser do receptor é travado em fase ao do transmissor; ambos têm uma cavidade ultraestável como referência. As medições dos dois lados são defasadas pelo tempo de viagem da luz, para que o ruído do laser seja comum e se cancele.
- Assim se supera o limite dado pela coerência do laser, principal restrição da instabilidade dos melhores relógios ópticos.
- Relógio óptico de rede plenamente operacional no espaço continua uma meta em aberto; houve avanços com um subsistema compacto de 87Sr na Estação Espacial Chinesa (refs. 43-45).
- Lasers da rede e do relógio são referenciados a uma massa em queda livre. LISA Pathfinder: ruído de aceleração residual abaixo de 2 × 10^-15 m s^-2/√Hz, melhor que o exigido para a faixa de mili a deci-hertz.
- Sequências de pulsos: Ramsey cobre meio ciclo; eco de spin, um ciclo; desacoplamento dinâmico com Np pulsos π, (Np+1)/2 ciclos. Funcionam como filtro estreito e sintonizável. A leitura final é por fluorescência.
- Cada satélite precisa de várias medições escalonadas e sobrepostas: vários relógios, vários conjuntos numa mesma rede ou relógios de carregamento contínuo.
- Vida natural da transição: cerca de 160 s, limite da ordem de grandeza do tempo de medição com a técnica de conversão de apagamento. Operação sem tempo morto é essencial.

### III. Resposta do detector (p. 3-6)
- Enlace de L = 1 × 10^10 m. A 1 mHz a antena é simétrica; a 100 mHz surge a assimetria entre os dois sentidos, "a unique signature of one-way tracking links"; ela se perde nas medições de ida e volta, como as do LIGO.
- Quando luz e onda estão quase alinhadas, o fóton "surfs" a onda e a resposta cresce. No alinhamento exato é zero, porque a onda é transversal.
- Resposta suprimida para f < c/L; comparação com L = 3 × 10^9 m e 1 × 10^9 m. (Conta da redação: 10^10 m são 33 segundos-luz; c/L = 0,03 Hz.)

### IV. Ruídos (p. 6-10)
- Ruído de projeção quântica: variância 1/(N T²). Adota **N = 10^7 átomos** por conjunto. Em redes 1D, tantos átomos deslocam a frequência por colisões; redes 3D isolariam os átomos. Não se supõe ganho por compressão de spin (*spin squeezing*).
- **Tabela I (p. 7), cenários I / II / III (do mais ao menos otimista)**: potência emitida 1 W / 1 W / 100 mW; raio do telescópio 1 m / 0,56 m / 0,5 m; potência recebida 200 nW / 20 nW / 1,2 nW; largura de linha do laser 10 / 20 / 30 mHz; eficiência total 0,7 / 0,5 / 0,3; largura de banda 70 / 26 / 6,2 kHz; frequência de Rabi 10 / 10 / 5 Hz; supressão do ruído 0,031 / 0,050 / 0,073; ruído de fase 20 / 75 / 278 µrad; limitado pelo ruído quântico abaixo de 1,8 Hz / 0,14 Hz / 15 mHz (N = 10^7, Tmax = 100 s).
- Potência recebida "optimistic" ante a da LISA (~100 pW). Exige telescópios maiores e apontamento mais fino; encurtar a distância ajuda (potência ∝ 1/L²), mas sacrifica as frequências baixas.
- Aceleração, a 10 mHz: ≈ 9 × 10^-23 Hz^-1/2, mais de duas ordens de grandeza abaixo do piso quântico; folga até para piora de dez vezes. O modelo vem de duas massas na mesma nave (LISA Pathfinder), por isso é "an optimistic envelope".
- Estabilidade do ambiente para manter as variações abaixo de 10^-22, na faixa do sinal: temperatura da ordem de 0,1 mK a 77 K; campo magnético ~0,1 pT (efeito linear, cancelável alternando duas transições) e 10 pT (efeito quadrático, com campo de 1 G); frequência do laser da rede ~300 Hz, com rede de 813 nm e profundidade de ~10 Er; intensidade, uma parte em 10^4; **caminho óptico estável a ≈ 0,5 pm a 10 mHz**, comparável à metrologia da LISA e "one of the principal technological requirements" (p. 9).
- Desvios constantes não atrapalham: só importa o que varia na faixa do sinal (p. 8).
- Sensibilidade (Fig. 9, p. 9): N = 10^7, caso I, Tmax de 100 s ou 160 s; vale só com o detector sintonizado na frequência do sinal. **Leitura aproximada do gráfico**: a LISA é mais sensível abaixo de ~0,03-0,05 Hz, e os relógios acima disso; o melhor ponto dos relógios fica em torno de 2 × 10^-20 Hz^-1/2.

### V. Protocolo (p. 10-13)
- Modo **dirigido**: a frequência é conhecida de antemão, com informação da LISA. A 10 mHz, sequência de 100 s. Bastam dois relógios escalonados para fase e amplitude; mais relógios melhoram o sinal.
- **Tabela II (p. 11), fonte simulada**: massa de chirp 1000 massas solares; 10 mHz; desvio para o vermelho 0,01; distância 43 Mpc (conta da redação: cerca de 140 milhões de anos-luz); amplitude 1,3 × 10^-20; θ 45,8°; ϕ 11,45°; inclinação 60°; polarização 60°.
- Incertezas caem com a raiz do tempo e, aproximadamente, com a raiz do número de relógios. Leituras aproximadas (Figs. 11 e 12): com 5 relógios e 13,8 h, fase ~13 mrad e amplitude ~1,5%.
- Viés pela mudança de frequência: cresce linearmente com o tempo e não diminui com mais relógios; iguala o erro estatístico em ~19 h.
- Par de 1000 massas solares (massa de chirp): a 10 mHz está a **~16 dias** da fusão; a 100 mHz, a **~0,8 hora**. O caso foi escolhido por permitir demonstrar o protocolo, "not one where the detector is most competitive" (p. 12).
- O tempo de medição tem de ser atualizado para seguir o sinal; usar T = 1/f(t) funciona tão bem quanto o cálculo numérico.
- Erros no modelo externo (10^-5 na massa de chirp, 10 s no tempo): ≈ 4 mrad em 14 h, um quarto da incerteza estatística (≈ 18 mrad); não limitam a medida.
- Modo de **busca**, sem informação prévia: tempo fixo, filtro estreito em torno de 1/T. **Tabela III (p. 13)**, tempo coerente e sinal-ruído relativo ao modo dirigido de 14 h: a 10 mHz, 1000 → 5,0 h e 0,60; 1500 → 3,5 h e 0,50; 2000 → 2,8 h e 0,45; a 20 mHz, 1,4 h e 0,32; 1,0 h e 0,27; 0,8 h e 0,24. "deliberately rudimentary search strategy".

### VI. Estimativa dos parâmetros (p. 13-15)
- Rede: **3 pares de satélites (seis naves)**, órbita heliocêntrica a 4 UA, pares a 0°, 30° e 60°; dois enlaces de 10^10 m por par, seis detectores; 5 relógios escalonados por detector; N = 10^7 e caso I. O raio de 4 UA foi escolhido para simplificar a análise (geometria quase constante durante a medida).
- 27 h de dados: os valores verdadeiros caem dentro das regiões estimadas. Há degenerescência espelhada na declinação, porque os detectores estão no mesmo plano.
- Localização para 1500 massas solares e z = 0,1, com 1,35 h, 8,1 h e 27 h: as posições alternativas vão sendo eliminadas, mas não todas. Para 1000 massas solares, z = 0,1 tem incerteza maior que z = 0,01.
- Amplitudes avaliadas: 10^-21 a 10^-20 (z ≈ 0,1 a 0,01), só como referência. O artigo **não** fornece área no céu em graus quadrados nem taxa de eventos.
- Programas: dynesty (amostragem aninhada) e bilby (p. 18).

### VII. Conclusões, agradecimentos e apêndices (p. 15-18)
- Faixa: 0,01-1 Hz. Os protocolos valem para outros relógios ópticos; relógios nucleares são "extremely promising platform".
- O desempenho suposto "goes beyond what current space-qualified systems can achieve". Faltam miniaturização, eficiência energética e confiabilidade em microgravidade.
- Usos extras: testes da relatividade geral e sensibilidade à matéria escura.
- Financiamento: bolsa Packard; fundações Sloan, Simons, Templeton, Gordon and Betty Moore; NASA; NSF. Os autores declaram uso de grandes modelos de linguagem na redação, no código e em verificações, com revisão própria (p. 16).
- Apêndice A: ruído do laser; o eco de spin tem três vezes a variância de Ramsey, e pulsos lentos suprimem o ruído. Apêndice B: construção estatística.

### Comunicado da UC Berkeley
- Melhores relógios ópticos: precisão de 19 dígitos; os de micro-ondas, 16 casas.
- Laboratório hoje: dezenas de milhares de átomos em rede **1D**; a proposta pede ~10 milhões em 3D.
- Alvo citado: fusões de buracos negros de até 1.000-2.000 massas solares.
- Autores admitem processo que "could take decades". Kolkowitz é professor associado de física; Ganapathy é pós-doutorando, veio da colaboração LIGO e ajudou a desenvolver a técnica de luz comprimida.
- Ideia original: artigo de 2016 na Physical Review D (Kolkowitz, Pikovski, Langellier, Lukin, Walsworth e Ye; vol. 94, 124043), com dois satélites e faixa de ~3 mHz a 10 Hz, segundo o resumo no arXiv (1606.01859).

## 3. Citações possíveis

Do artigo:
1. "Their highly tunable character enables sensitive measurements across a broad frequency band extending from the mHz up to and possibly even above the Hz regime." (p. 1)
2. "LISA's sensitivity, however, drops sharply above 10 mHz, leaving the decihertz-Hz region of the gravitational band largely unexplored." (p. 1)
3. "Our ability to make precise timing and frequency measurements fundamentally determines our sensitivity to gravitational waves." (p. 2)
4. "While fully operational spaceborne optical lattice clocks remain an open developmental goal, significant milestones toward their realization have been achieved recently" (p. 2; a frase segue)
5. "This occurs because the photon effectively 'surfs' the wave" (p. 6; a frase segue)
6. "The benchmark is chosen as a regime where the protocol can be demonstrated end to end, not one where the detector is most competitive." (p. 12)
7. "We stress that this is a deliberately rudimentary search strategy, intended only to establish that the instrument retains sensitivity without a prior." (p. 13)
8. "The clock and laser performance assumed here, especially in our most optimistic scenarios, goes beyond what current space-qualified systems can achieve." (p. 16)
9. "Deploying optical lattice clocks in space will require significant advances in miniaturization, power efficiency, and long-term reliability in microgravity." (p. 16)

Do comunicado da UC Berkeley (atribuir a ele):
10. Kolkowitz: "The beauty of this scheme is that you have these two satellites, you compare the laser light to the atoms in one satellite, then you send that light across this very long baseline — it's just empty space — to this other satellite, and you compare that same light to the atoms over there"
11. Kolkowitz: "the big elephant in the room is that the experiment is the size of several elephants. The issue is that we need to put this thing on a satellite."
12. Ganapathy: "If we could actually start seeing those signals in the decihertz frequency range, we could tell telescopes where to point three weeks in advance"
13. Ganapathy: "But right now, all the numbers are just a proof of concept. A lot of details still have to be explored."
14. Ganapathy: "This is really like LIGO in the '80s and '90s" (a frase segue)

## 4. Ressalvas e limitações declaradas

- Análise "preliminary", com dados simulados e modelo de ruído "optimistic" (caso I, N = 10^7).
- O modo principal depende de sinal fornecido de fora, "as would be the case for a source already detected by LISA" (p. 16).
- Busca independente apenas esboçada; sem limiares de detecção nem taxa de alarmes falsos.
- Só sinais de mudança lenta. Massas maiores mudam rápido demais para acumular medidas a partir de 10 mHz.
- Geometria tratada como constante; movimento orbital fica para trabalhos futuros.
- O viés da mudança de frequência está nos dados e provavelmente explica parte dos desvios entre a posição verdadeira e os picos das distribuições (p. 15).
- Ruído do laser em sequências com muitos pulsos ainda não estudado a fundo (p. 10).
- Ruído de aceleração extrapolado de massas numa mesma nave.

## 5. Mapa de contexto

- FONTE: 1975, resposta Doppler (Estabrook e Wahlquist); 1983, Hellings e Downs; 2015-2016, primeira detecção (Abbott et al. 2016); propostas com relógios de Vutha (2015) e Kolkowitz et al. (2016); limites de localização de Graham e Jung (2018); LISA Pathfinder (Armano et al. 2016 e 2018); lacuna do deci-hertz (Sedda et al. 2020); evidência do fundo em nano-hertz (2023); avanços recentes em relógios de rede de estrôncio (Aeppli et al. 2024); relógio nuclear (Zhang et al. 2024).
- CONTEXTO, conferido na ESA (ficha da LISA) e na NASA: a LISA terá três naves em triângulo, com ~2,5 milhões de km de lado, em **órbita ao redor do Sol**, atrás da Terra, a ~50 milhões de km dela. Lançamento previsto para ~2035 (ESA) ou meados da década de 2030 (NASA). Missão adotada em 25 de janeiro de 2024; vida útil de quatro anos, extensível por seis. LISA Pathfinder: lançada no fim de 2015 e operada até meados de 2017.
- CONTEXTO, conferido nos resumos do arXiv: GW190521 (21/5/2019; arXiv:2009.01075; Phys. Rev. Lett. 125, 101102) deixou remanescente de 142 (+28/−16) massas solares, "which can be considered an intermediate mass black hole". GW231123 (23/11/2023; arXiv:2507.08219; ApJL 993, L25): fusão de 137 (+23/−18) e 101 (+22/−50) massas solares, massa total de 190 a 265. Catálogo GWTC-4.0 (arXiv:2508.18082): 218 candidatos até janeiro de 2024.
- CONTEXTO consolidado: primeira detecção, GW150914, em 14/9/2015; estrelas de nêutrons GW170817, em 17/8/2017, com luz observada em várias faixas.
- Próximos passos (FONTE): incluir movimento orbital e sinais de mudança rápida, desenhar a busca, otimizar a rede, amadurecer a tecnologia.

## 6. Lacunas para o leitor leigo

- **Onda gravitacional.** CONTEXTO: ondulação do espaço-tempo produzida por massas aceleradas; viaja à velocidade da luz e estica e comprime distâncias na direção perpendicular ao seu percurso. FONTE: amplitude simulada de 1,3 × 10^-20. Conta da redação: em 10 milhões de km, isso equivale a cerca de 1,3 × 10^-10 m, a escala de um átomo.
- **Frequência e deci-hertz.** CONTEXTO: hertz é ciclos por segundo; 0,1 Hz é uma oscilação a cada dez segundos; 10 mHz, uma a cada cem. Pares mais pesados se fundem em frequências mais baixas.
- **Relógio óptico de rede.** CONTEXTO: um laser é ajustado até coincidir com a cor exata que faz o átomo mudar de estado; essa cor é o pêndulo. No estrôncio, a luz é vermelha (~698 nm, ~429 trilhões de oscilações por segundo). A rede óptica são ondas estacionárias de luz que prendem os átomos.
- **Efeito Doppler.** CONTEXTO: mudança da frequência percebida quando a distância entre emissor e receptor varia. FONTE: a onda gravitacional imprime um desvio fracionário na frequência do laser durante a travessia.
- **Interferômetro contra relógio.** CONTEXTO: o LIGO compara luz que percorre dois braços, ida e volta. FONTE: aqui a luz vai num só sentido, e os átomos de cada ponta servem de referência.
- **Eco de spin e desacoplamento dinâmico.** FONTE: pulsos π invertem o sinal da fase acumulada, para que metades sucessivas da onda se somem.
- **Ruído de projeção quântica.** CONTEXTO: ao ser medido, cada átomo aparece num estado ou no outro; com muitos átomos a média fica mais precisa, como em muitos lances de moeda. O erro cai com a raiz do número de átomos.
- **Massa de chirp.** CONTEXTO: combinação das duas massas que governa o ritmo da espiral; não é a massa total. Em massas iguais, cada buraco negro tem ~1,15 vez a massa de chirp (1000 → dois de ~1.150). Nunca escrever "buraco negro de 1.000 massas solares" para a fonte simulada.
- **Buraco negro de massa intermediária.** CONTEXTO: de cerca de cem a cem mil massas solares, entre os estelares e os supermassivos; possível degrau no crescimento destes, o que não está demonstrado.
- **Massa em queda livre.** CONTEXTO: corpo dentro da nave que só sente a gravidade; a nave o acompanha, compensando empurrões como a pressão da luz solar.
- **Desvio para o vermelho.** CONTEXTO: medida do alongamento da luz pela expansão do Universo, usada como indicador de distância. FONTE: z = 0,01 corresponde a 43 Mpc.
- **Localização e imagem espelhada.** FONTE: com todos os detectores num plano, a rede não distingue uma posição acima dele da simétrica abaixo.

## 7. Analogias e cenas de abertura

Analogias:
1. Diapasões gêmeos: o mesmo tom é comparado a um diapasão na partida e a outro na chegada; se desafina no caminho, algo mexeu no espaço percorrido.
2. Rádio sintonizável: a sequência de pulsos é o botão que escolhe a estação. Limite: para girá-lo ao ponto certo é preciso saber a frequência.
3. Orquestra: LIGO ouve os agudos, LISA os graves, e os relógios buscariam as notas do meio.

Cenas:
1. Um pulso de laser parte de um satélite e leva 33 segundos para alcançar o vizinho, 10 milhões de km adiante; no caminho, uma onda gravitacional passa por ele (cenário hipotético, dizer que é).
2. O laboratório escuro em Berkeley, cabos pendurados e brilho azul, e a brincadeira dos elefantes.
3. Dois buracos negros dezesseis dias antes da fusão, na frequência de uma volta de onda a cada cem segundos (a órbita dura o dobro: 200 s, em órbita circular).

## 8. Inventário visual

O artigo tem 20 figuras, todas extraídas: fig01 a fig20, na ordem do artigo; fig19 e fig20 são do Apêndice A. As fig21 a fig25 são imagens de apoio do comunicado e do post. A fig23 repete, em cores, o esquema da fig15: convém deixá-las afastadas no texto e não tratar a segunda como dado novo.

- **fig01** — Figure 1, p. 2. Legenda original: “FIG. 1. Differential clock comparisons across separated satellites for measuring gravitational waves. Each satellite houses a set of optical lattice clocks, kept in free fall by referencing them to a drag-free mass. The clock laser on the receiving satellite is phase-locked to the laser on the transmitting satellite for common-mode noise rejection. The lasers are additionally referenced to ultra-stable optical cavities in order to minimize excess laser noise across the optical link.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig02** — Figure 2, p. 3. Legenda original: “FIG. 2. Interrogation sequences for sensing an oscillating signal. Each sequence begins and ends with a π/2 pulse, which respectively creates and reads out a superposition of the two clock states, while intervening π pulses reverse the sign of the accumulated phase. Shading indicates the sensitivity function, with positive (red) and negative (blue) regions. Ramsey, spin-echo, and dynamical-decoupling sequences with Np π pulses span half a cycle, one cycle, and (Np + 1)/2 cycles, respectively.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig03** — Figure 3, p. 4. Legenda original: “FIG. 3. Coordinate system to establish the geometry of a gravitational wave source (a merging compact binary in this case). θ and ϕ correspond to the sky-location of the source, which fix the gravitational wave-vector k̂, and the detector polarization basis (ex, ey). The source’s ‘natural’ basis (e′x, e′y) is set by the binary’s angular momentum, L̂, and is rotated from the detector’s basis by a polarization angle ψ.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig04** — Figure 4, p. 5. Legenda original: “FIG. 4. Antenna pattern for a one-way link of length L = 1 × 10^10 m, calculated using Eq. (11). At f = 1 mHz, we are in the long-wavelength limit (fL/c ≪ 1), where the transfer function is decoupled from the geometric response to transverse waves, leading to a symmetric antenna pattern. For f = 100 mHz, the asymmetry due to the transfer function becomes apparent. [Painéis: (a) f = 1 mHz; (b) f = 100 mHz]” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig05** — Figure 5, p. 6. Legenda original: “FIG. 5. Detector response for θ = π/2. The strong asymmetry between the co-propagating (forward) and counter-propagating (backward) directions is driven by the transfer function. The maximum response occurs when the photon and gravitational wave are nearly aligned (k̂ · n̂ ≈ 1), demonstrating coherent phase accumulation. A strict null exists exactly at k̂ = n̂ due to the transverse nature of the metric perturbation.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig06** — Figure 6, p. 6. Legenda original: “FIG. 6. Sky and polarization averaged frequency response of a one-way optical link. The choice of detector baseline length sets a lower limit on frequency band as the detector has a suppressed response for f < c/L, while the sensitivity at high frequencies is constant.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig07** — Figure 7, p. 7. Legenda original: “FIG. 7. Laser noise suppression from finite Rabi frequency pulses for Ω ≪ B. The x-axis has the Rabi frequency Ω normalized to the laser noise bandwidth B, which is set to 70 kHz. The total sequence time T is 100 s.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig08** — Figure 8, p. 8. Legenda original: “FIG. 8. Power spectral density of acceleration noise modeled on LISA Pathfinder data [48]. The upper subplot shows the PSD in units of acceleration, where we see a Brownian noise floor with an excess 1/f^2 component at low frequencies. The lower subplot is in units of the measured Doppler signal.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig09** — Figure 9, p. 9. Legenda original: “FIG. 9. Strain sensitivity for a clock-based gravitational wave detector for a detector with L = 10^10 m. The strain sensitivity of LISA [17] is plotted alongside for comparison. Tmax is the maximum allowed interrogation time for a clock pulse sequence, set by atomic coherence time. Topt is the optimal interrogation time for a given signal frequency. Dashed traces show the residual laser noise contribution alone, using Case I of Table I. Note that this curve is a locus of noise performance over tuning [73–75]. A signal whose frequency is not known in advance is instead searched for as described in Section V C.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig10** — Figure 10, p. 10. Legenda original: “FIG. 10. Phase/Amplitude Estimation Protocol. Spin-echo sequences with multiple atomic ensembles (clocks) in a single detector are used measure gravitational wave signals with a known frequency. The resulting measurements are then plotted as a function of measurement start-time in order to extract the phase and amplitude of the detected GW signal using Eq. (32). Note that this protocol could be extended to general dynamical decoupling sequences, with the use of an appropriate sign between consecutive measurements in order to average the signal over long times.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig11** — Figure 11, p. 11. Legenda original: “FIG. 11. Phase and amplitude estimation uncertainty as a function of averaging time for a binary-black hole inspiral signal with source parameters detailed in Table II. The detector uses 5 staggered clocks, with N = 10^7 atoms and laser noise corresponding to Case I in Table I. The purple dashed traces show the systematic bias from the signal chirp, which grows linearly with averaging time.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig12** — Figure 12, p. 11. Legenda original: “FIG. 12. Phase and amplitude estimation uncertainty as a function of the number of staggered clocks for a binary-black hole inspiral signal with source parameters detailed in Table II, for an averaging time of 13.8 hours. The detector has N = 10^7 atoms and laser noise corresponding to Case I in Table I. The purple dashed traces show the systematic bias from the signal chirp, which is set by the averaging time and is therefore independent of the number of clocks.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig13** — Figure 13, p. 11. Legenda original: “FIG. 13. Frequency evolution of gravitational waves from compact binary inspirals for various chirp masses, with f = 10 mHz at t = 0.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig14** — Figure 14, p. 12. Legenda original: “FIG. 14. Effect of signal chirp on an averaged frequency measurement” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig15** — Figure 15, p. 13. Legenda original: “FIG. 15. Example clock-detector network, with 6 one-way optical links across 3 satellite pairs. Each link has length 10^10 m. The constellation is in a heliocentric orbit at 4 AU, a radius at which the geometric response of the network is effectively constant over measurement averaging times considered in this work.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig16** — Figure 16, p. 14. Legenda original: “FIG. 16. Posterior distributions for simulated binary inspiral signal at f = 10 mHz, as measured by a clock network, with data averaged over 27 hours. The source parameters, given in Table II, are marked on the plot in red and clearly lie within the estimated posterior distributions.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig17** — Figure 17, p. 15. Legenda original: “FIG. 17. Evolution of sky localization for an binary inspiral at f = 10 mHz with Mc = 1500M⊙ at z = 0.1 as the averaging time is increased.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig18** — Figure 18, p. 15. Legenda original: “FIG. 18. Sky localization posteriors for a binary inspiral at f = 10 mHz with Mc = 1000M⊙ at z = 0.1 and z = 0.01, with signals averaged over 27 hours.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig19** — Figure 19, p. 17. Legenda original: “FIG. 19. Filter function, |H̃(f)|², for 100 second Ramsey (top) and spin-echo (bottom) sequences with finite Rabi pulses with frequency Ω. The finite Rabi frequency modifies the idealized sinc² response, with both configurations exhibiting characteristic high-frequency roll-off at f ≫ Ω/2π.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig20** — Figure 20, p. 18. Legenda original: “FIG. 20. Laser noise suppression from finite Rabi frequency pulses for Ramsey and spin-echo sequences with finite Rabi pulses, normalized to the instantaneous pulse case described in Eqs. (A2) and (A4). The x-axis shows the Rabi frequency Ω normalized to the laser noise bandwidth B, which is set to 84 kHz. The total sequence time T is 100 s.” Crédito a usar: Crédito: Ganapathy et al. (2026), arXiv:2606.01516 · CC BY-NC-SA 4.0
- **fig21** — Imagem do comunicado 1 (UC Berkeley), página da web. Legenda original: “Pairs of satellites equipped with optical clocks could detect the stretching of spacetime caused by cataclysmic cosmic events like the merger of black holes. They would work by continuously sending laser pulses to one another (red) and comparing these with the precise frequency of an atomic transition in trapped neutral atoms. Dhruva Ganapathy/UC Berkeley” Crédito a usar: Crédito: Dhruva Ganapathy/UC Berkeley (2026) · direitos reservados, reprodução jornalística com crédito
- **fig22** — Foto do comunicado 1 (UC Berkeley), página da web. Legenda original: “Shimon Kolkowitz, right, with postdocs Dhruva Ganapathy (center) and Shuo Ma in a laboratory where they build extremely precise optical clocks using laser-trapped atoms. Charlotte Buchen Khadra/UC Berkeley” Crédito a usar: Crédito: Charlotte Buchen Khadra/UC Berkeley (2026) · direitos reservados, reprodução jornalística com crédito
- **fig23** — Imagem do comunicado 2 (UC Berkeley), página da web. Legenda original: “One configuration investigated by the UC Berkeley team involved three satellite pairs in orbit around the sun at a distance four times the Earth-sun distance (4 AU). Dhruva Ganapathy/UC Berkeley” Crédito a usar: Crédito: Dhruva Ganapathy/UC Berkeley (2026) · direitos reservados, reprodução jornalística com crédito
- **fig24** — Foto do comunicado 2 (UC Berkeley), página da web. Legenda original: “Kolkowitz with a student in his lab, where he employs lasers to build the world’s most precise atomic clocks. Charlotte Buchen Khadra/UC Berkeley” Crédito a usar: Crédito: Charlotte Buchen Khadra/UC Berkeley (2026) · direitos reservados, reprodução jornalística com crédito
- **fig25** — Imagem do post do Universe Today, página da web. Legenda original: “Strontium optical lattice clock. Credit - NIST” Crédito a usar: Crédito: Ye group and Baxley/JILA/NIST · domínio público, via Universe Today

## 9. Dúvidas de apuração e alertas para a redação

1. Inconsistência do artigo: o texto (p. 12) dá incerteza de fase ≈ 18 mrad em 14 h; as Figs. 11 e 12 mostram ~13 mrad com 5 relógios em 13,8 h. Preferir não citar esse número.
2. A largura de banda B é de 70 kHz na Fig. 7 e na Tabela I e de 84 kHz na Fig. 20.
3. "Modest cost" é a avaliação dos autores para a busca independente; a Tabela III mostra sinal-ruído entre 60% e 24% do obtido no modo dirigido de 14 h. Citar os dois.
4. O exemplo simulado, a 10 mHz, fica onde a LISA é mais sensível. Não dizer que os relógios superam a LISA em toda a faixa.
5. O comunicado diz que a LISA ficará em "Earth orbit": errado. Usar órbita solar, atrás da Terra.
6. O comunicado diz que nenhum buraco negro intermediário "has so far been observed": atribuir a ele, ou limitar às massas de mil a duas mil massas solares. O artigo fala em indícios, e GW190521 deixou remanescente considerado de massa intermediária.
7. Outros trechos do comunicado a evitar: LISA sensível a buracos negros "up to 10,000 times the mass of the sun" (a ESA inclui os supermassivos); "10 followed by 21 zeros" (um sextilhão é 1 seguido de 21 zeros); relógios comuns com "microwave lasers and trapped ions" (o padrão de césio usa micro-ondas e átomos neutros); "only merge close to a hertz, the range of LIGO" (o LIGO opera a partir de ~10 Hz).
8. "Três semanas de antecedência" é fala de Ganapathy no contexto dos alertas a telescópios; o artigo não traz esse número. Não misturar com os ~16 dias, que valem para massa de chirp de 1000 massas solares a 10 mHz.
9. Alerta a telescópios interessa sobretudo a estrelas de nêutrons; fusões de buracos negros podem ser invisíveis. O artigo não simula estrelas de nêutrons.
10. O post chama a LISA de telescópio, fala em raios X e luz de fusões de buracos negros. Não reproduzir.
11. Números do artigo são da v2 do arXiv; a versão da revista pode ter diferenças.
12. Direitos: figuras do artigo com cláusula NC e SA (uso não comercial, obra derivada sob a mesma licença): entram inteiras. Imagens de UC Berkeley são de direitos reservados. A foto do relógio (Ye group e Baxley/JILA, via NIST) consta como domínio público no Wikimedia Commons; a página do NIST não abriu.
13. Endereços: https://doi.org/10.1103/xr78-l2zs ; https://news.berkeley.edu/2026/12/09/the-time-is-ripe-for-a-new-type-of-gravitational-wave-detector-space-based-atomic-clocks/ ; https://www.esa.int/Science_Exploration/Space_Science/LISA_factsheet ; https://science.nasa.gov/mission/lisa/ ; https://arxiv.org/abs/1606.01859 ; https://arxiv.org/abs/2009.01075 ; https://arxiv.org/abs/2507.08219

## 9. Imagens acrescentadas

Total: 27 imagens (20 do artigo, 4 do comunicado da UC Berkeley, 1 do post do Universe Today e 2 de acervo). As de acervo são fotos reais de equipamentos da LISA; não mostram nada da proposta dos relógios, que não foi construída.

- **fig26**: protótipo do telescópio da LISA. Origem: https://science.nasa.gov/missions/lisa/nasa-partners-advance-lisa-prototype-hardware/ . Crédito: NASA/Dennis Henry (2024). Licença: domínio público, conforme as regras de uso de imagens da NASA. Rende mais ao lado do trecho que explica a LISA e o modo dirigido, em que ela forneceria o sinal a ser seguido.
- **fig27**: protótipo do módulo de laser da LISA. Origem: a mesma página. Crédito: NASA/Sophia Roberts (2025). Licença: domínio público, idem. Rende mais ao lado do trecho sobre o que falta para levar lasers e relógios ao espaço, ou da comparação entre os dois métodos.
- **fig25** (do post, já presente): crédito completado com o ano, 2012, e endereço da página no Wikimedia Commons, que declara domínio público. Rende mais ao lado da explicação do relógio de rede óptica. Versão usada: 1.500 × 1.000 pixels, reduzida a partir do arquivo do Commons (original de 3.000 × 2.000).
- **Fora**: a ilustração oficial da LISA (crédito ESA), porque a página da NASA que a traz não informa a licença e a página de origem na ESA não foi localizada.
