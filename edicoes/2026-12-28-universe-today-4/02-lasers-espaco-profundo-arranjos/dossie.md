# Dossiê — receptor de laser do espaço profundo com 128 telescópios pequenos

Fonte principal ("FONTE"): Mikos-Nuszkiewicz et al. (2025), arXiv:2512.05897, 13 páginas. Páginas citadas como (p. N). Fontes de apoio consultadas: NASA e ESA (seção 5B). Contas marcadas "CONTA" são da redação e devem ser atribuídas assim.

## 1. Fato central

Quatro pesquisadores da Universidade de Varsóvia mostraram, por simulação em computador e em um preprint enviado ao arXiv em 5 de dezembro de 2025, que um conjunto de 128 telescópios de 20 cm, com os feixes combinados em cascata e a fase corrigida por cliques de fótons isolados, poderia receber dados a laser de uma nave como a Psyche com taxa maior que a de um telescópio único de área equivalente **durante o dia e até 0,8 unidade astronômica (UA)**; à noite, o melhor é não combinar os feixes, e o conjunto apenas empata com o telescópio grande. Importa porque a luz do Sol é um dos grandes obstáculos da comunicação óptica e porque telescópios grandes encarecem mais depressa do que cresce a sua área.

**Três limites que a matéria não pode perder:**
1. É SIMULAÇÃO. Nenhum receptor foi construído nem testado; nenhum fóton da Psyche foi usado.
2. O ganho da combinação só aparece de DIA e a distâncias de até 0,8 UA; acima disso, a taxa se iguala à da detecção direta (p. 10).
3. À NOITE a combinação PIORA a taxa já na primeira etapa. O "desempenho comparável" ao do telescópio de 2,28 m vem da detecção direta em cada abertura (0 etapa), não da combinação (p. 10).

## 2. Inventário de dados

### Registro
- Título: "Deep-Space Optical Communication Receiver Based on Single Photon Coherent Beam Combination" (p. 1).
- Autores: Antoni Mikos-Nuszkiewicz, Karol Łukanowski, Konrad Banaszek, Marcin Jarzyna (p. 1).
- Afiliações: todos no Centre for Quantum Optical Technologies, Centre of New Technologies, University of Warsaw; Mikos-Nuszkiewicz e Banaszek também na Faculty of Physics, University of Warsaw (p. 1).
- arXiv:2512.05897v1 [physics.optics; também quant-ph], enviado em 5 dez. 2025, versão única; comentário: "13 pages, 7 figures". Sem revista nem aceite no registro: ainda sem revisão por pares registrada. Licença CC BY-NC-ND 4.0.
- O artigo não informa o cargo nem a titulação de cada autor.
- Financiamento (p. 11): projeto "Quantum Optical Technologies" (FENG.02.01-IP.05-0017/23), Foundation for Polish Science, com cofinanciamento da União Europeia; National Science Centre, Polônia, SONATA 19 (2023/51/D/ST7/02171); Ministério da Educação e Ciência da Polônia, "Pearls of Science" (PN/01/0204/2022).

### Resumo e I. Introdução (p. 1–2)
- Proposta: trocar uma abertura grande por um conjunto de menores, com saídas combinadas de modo coerente e estabilização de fase "based on photon counting events" (p. 1).
- Comprimento de onda menor e frequência maior permitem aumentos de "orders-of-magnitude" em banda e vazão (p. 1).
- Vantagens gerais do laser no espaço livre: menor tamanho, massa e potência; segurança; ausência de licença de espectro; feixe com divergência muito menor (p. 1). Desvantagens: apontamento, aquisição e rastreio exigentes; nuvens (p. 1).
- Enlaces já demonstrados, em órbita da Terra: SILEX, EDRS, LCRD, TBIRD. No espaço profundo, poucos; marco inicial: LLCD, entre a Lua e a Terra (p. 1).
- DSOC, a bordo da Psyche: enlace óptico mais distante até então. Demonstrações sustentaram "∼ 8 Mbit/s from distances approaching 3 AU, i.e., larger than the maximum Earth–Mars separation" (p. 1).
- Três saídas óbvias para receber mais fótons: mais potência no laser, abertura maior na nave ou telescópio maior no solo. Por causa das restrições da nave, a última é a mais prática (p. 1).
- O custo do telescópio cresce "significantly faster than its collecting area", sobretudo com óptica adaptativa (p. 1, ref. van Belle et al. 2004).
- Conjuntos com combinação coerente só haviam sido considerados com potência muito acima do regime faminto de fótons (p. 1, refs. 18–21).
- Benefícios possíveis: custo, escalabilidade, manutenção e, em alguns casos, melhor relação sinal-ruído. O feixe único coerente permitiria processamento avançado e futuras estratégias quânticas, como "quantum pulse gating" (p. 1).

### II. Combinação coerente (p. 2–4)
- Módulo básico: dois telescópios, dois feixes, divisor de feixe 50:50. Fase igual: toda a luz sai pela porta clara, intensidade 2I; porta escura sem sinal (p. 2).
- Fase diferente: parte da luz vaza pela porta escura, onde há um detector de fóton único. Os cliques alimentam um estimador (máximo a posteriori, bayesiano), que corrige a fase de um dos braços (p. 2).
- A detecção é probabilística: em cada intervalo ∆t pode haver ou não um clique (eq. 1, p. 2).
- Eficiência η = luz que sai pela porta clara / soma das intensidades de entrada (p. 2).
- Fatores limitantes: flutuação de fase, flutuação de intensidade, ruído de fundo, contagens escuras do detector (p. 2–3).
- Fase modelada como passeio aleatório gaussiano, variância σ² = 2D_p∆t (p. 2). Aberturas supostas separadas por mais que o parâmetro de Fried (p. 2).
- Intensidade: passeio aleatório lognormal, fraco, teoria de Rytov (p. 3). Alternativa não adotada: medir a intensidade desviando ∼1% da luz; os autores mantiveram divisor fixo 50:50 (p. 3).
- Ruído: "the Sun emits strongly across the entire optical spectrum". Fótons do fundo são supostos incoerentes e sem correlação com o sinal; dividem-se sempre meio a meio no divisor. **Só metade do ruído total coletado pelos dois telescópios sai pela porta clara**; a outra metade vai para a porta escura e pode enganar o estimador com cliques espúrios (p. 3).
- Radiância do céu noturno em 1550 nm: entre 4 × 10⁻⁵ e 10⁻⁴ W m⁻² sr⁻¹ µm⁻¹ (p. 3).
- O estimador não sabe o sinal da diferença de fase, só o valor absoluto; se erra o lado, a defasagem dobra, os cliques disparam e ele se corrige depressa (p. 3).
- Cascata: N = 2ⁿ feixes, n etapas; N → N/2 → N/4 … → 1 (p. 3). Se N não for potência de dois, usam-se divisores desbalanceados (p. 3–4).
- Exemplo do artigo: 95% de eficiência por par, 7 etapas: no máximo (95%)⁷ ≈ 70% (p. 4).
- Relação sinal-ruído: SNR_out = (2η)ⁿ SNR_0; em princípio quase dobra a cada etapa (eqs. 11 e 12, p. 4).

### III. Comunicação e método (p. 4–6)
- Modulação por posição de pulso (PPM): cada quadro tem M casas e um só pulso; a posição codifica log₂M bits (p. 4). É o formato usual por render muitos bits por fóton (p. 4).
- Apagamentos: nenhum fóton no quadro. Erros: clique em casa vazia, por ruído ou extinção imperfeita do laser (p. 4–5).
- Correção de erros SCPPM, recomendada pelo CCSDS para o espaço profundo (p. 5), em implementação própria.
- Equação do enlace: potência recebida cai com 1/R² (p. 5).
- Por quadro de tempo, a simulação sorteia cliques, estima a fase, corrige e passa à etapa seguinte (p. 5).
- A escala de tempo da combinação pode ser até 10³ vezes maior que a duração da casa PPM (p. 5).
- "k etapas": cliques nas portas escuras até a etapa k servem só para corrigir a fase; depois dela contam também como sinal. O k ótimo pode ser escolhido depois, no processamento, sem mudar o equipamento (p. 6).
- Compromisso: cada etapa corta o ruído pela metade, mas também atenua o sinal; com pouco ruído, combinar pode prejudicar (p. 6).

### IV-A. Eficiência (p. 6–7; Fig. 4)
- N = 2 e 16; D_p de 10⁻² a 0,2 rad²/ms; I_noise/I_0 de 10⁻² a 1; ∆t = 0,05 ms; I_0 = 5 fótons/ms; D_I = 0; 10⁴ passos.
- Regra 1: combinação de dois feixes acima de 90% de eficiência (p. 7; na conclusão, "at least 90%", p. 10).
- Regra 2: I_noise < I_0, o ruído mais fraco que o sinal de uma única abertura (p. 7, 10).
- Queda ("outage"): saída abaixo de 5% da potência inicial. Com D_p > 0,1 rad²/ms, quedas em cerca de 10% dos passos com dois feixes, e colapso da eficiência após quatro etapas com 16 (p. 7).

### IV-B. Tamanho e número (p. 7–8; Fig. 5)
- Parâmetro de Fried: "can reach over 20 cm for good atmospheric conditions"; abaixo dele evita-se a óptica adaptativa ou bastam métodos simples, como correção de inclinação (p. 7).
- d_eff = d_CBC √(η_tot N) (p. 7).
- Condições da Fig. 5: D_p = 0,05; fluxo de 344 fótons/(ms·m²), o da Psyche a 1 UA; ruído = 0,1·I_0; sem flutuação de intensidade (p. 7).
- Aberturas de 10 cm: ganho quase satura; servem para d* ∼ 1 m, quase impraticáveis acima de 1,5 m (p. 7).
- "To reach comparable output power as e.g. the d∗ = 2.28 m telescope at the Helmos Observatory, one needs almost 2⁷ = 128 apertures of 20 cm or nearly four times as many 14 cm ones" (p. 8).
- Outra possibilidade: quatro aberturas de 5 m em vez de uma de 10 m, ainda com óptica adaptativa (p. 8).
- Valores lidos no gráfico (APROXIMADOS), eficiência com 128 aberturas: 28 cm, ~74%; 20 cm, ~69%; 14 cm, ~59%; 10 cm, ~44%. Diâmetro efetivo com 128 × 20 cm: ~1,9 m.

### IV-C. Ruído (p. 8–9; Tabela I; Fig. 6)
- 64 feixes, PPM 128, extinção 10⁻³, casa de 8 × 10⁻⁶ ms, D_p = 0,05, D_I = 0, ∆t = 0,05 ms, I_0 = 30 fótons/ms, T = 10⁴.
- Sem ruído, a combinação "is not beneficial"; um telescópio único detecta todos os fótons (p. 9). Com pouco ruído a ordem já se inverte (p. 9).

### IV-D. Psyche–Helmos (p. 9–10; Tabela II; Fig. 7)
- PPM 128; extinção 10⁻³; λ = 1550 nm; potência média de 4 W; abertura da nave 0,22 m; casa de 8 × 10⁻⁶ ms (8 nanossegundos); perda não ligada à distância 18,07 dB; ruído diurno 3,1 × 10⁻² pW/m²; ruído noturno 3,1 × 10⁻⁵ pW/m² (mil vezes menor); N = 128; d = 20 cm; D_p = 0,05; D_I = 0,05; ∆t = 0,05 ms.
- Perda: "pessimistic scenario", 14,07 dB da ref. 4 mais margem de 4 dB da ref. 43 (p. 10). As referências divergem: ~21 dB, 7–14 dB e 14 dB (p. 9).
- Mensagem de 15120 bits, 2160 símbolos de 7 bits; sucesso = 25 mensagens seguidas sem erro (p. 9).
- Ruído total (Fig. 7): dia, 972,69 × 10³ fótons/s; noite, 972,69 fótons/s.
- 128 × 20 cm em lugar de 2,28 m, "resulting in a comparable reception area"; turbulência fraca (p. 10).
- Dia: "clear advantage over the single-aperture configuration up to 0.8 AU" (p. 10). Noite: melhor a detecção direta; uma etapa já reduz a taxa (p. 10).
- Diferença de ~10% entre limite teórico e simulação vem da eficiência finita do código (p. 10).
- Leituras aproximadas da Fig. 7a (dia): a 0,5 UA, ~5,5 Mb/s com etapa ótima contra ~4,8 com detecção direta; a 0,8 UA, ~4,3 contra ~4,1; a 1 UA, ambas ~3,2; a 1,5 UA, ambas ~1,5. Fig. 7b (noite): a 0,5 UA, ~5,7 (direta) contra ~5,5 (uma etapa); a 1 UA, ~3,8 contra ~3,7; a 3 UA, ambas abaixo de 0,5 Mb/s.

### V. Conclusões (p. 10–11)
- Conceito "can potentially provide a new approach". 128 × 20 cm é uma configuração "well-balanced" (p. 11).
- A vantagem "vanishes when the signal power approaches the background noise level" (p. 11).
- Outros usos: comunicação óptica coerente e distribuição quântica de chaves por satélite (p. 11).

### CONTAS da redação
- Área de um círculo de 2,28 m: 4,08 m². 128 círculos de 20 cm: 4,02 m² (diâmetro equivalente 2,26 m). Diferença de 1,5%. Confere.
- Hale (5,1 m): 20,4 m², cinco vezes a área do Aristarchos (disco cheio, sem descontar a obstrução do espelho secundário).
- 128 = 2⁷: sete etapas. Em 7 etapas, 90% por par daria 48% no fim; 95%, 70%.
- Ganho diurno lido na Fig. 7a: ~14% a 0,5 UA e ~4% a 0,8 UA. É um ganho modesto; "supercharge" (título do post) exagera.
- Fluxo a 1 UA na equação do enlace: 344 fótons/(ms·m²), confere com o artigo; por telescópio de 20 cm, ~11 fótons por milissegundo; a 3 UA, ~1,2.
- Ruído diurno por telescópio de 20 cm: ~7,6 fótons por milissegundo. O sinal de uma abertura se iguala a ele perto de 1,2 UA. Ajuda a entender por que a vantagem some.
- Teto do formato: 7 bits a cada 128 × 8 ns = 1,024 µs, ou 6,8 Mb/s antes da correção de erros.
- 0,8 UA ≈ 120 milhões de km; 3 UA ≈ 450 milhões de km. (UA = 149,6 milhões de km.) Para referência, Marte na máxima aproximação fica a ~0,37 UA e no máximo afastamento a ~2,7 UA.

### INCONSISTÊNCIAS E ARMADILHAS DA FONTE (registrar, não resolver)
1. **Curva de comparação.** A Fig. 7 não traz uma curva calculada para o telescópio de 2,28 m: a referência é a "0-stage", detecção direta nas 128 aberturas, que os autores tratam como "comparable to that of a single large telescope" pela área equivalente.
2. **Alcance da vantagem.** Texto e legenda dizem 0,8 UA; no gráfico a curva azul ainda aparece ligeiramente acima até ~0,9 UA. Usar 0,8 UA.
3. **128 aberturas "comparáveis" a 2,28 m.** Vale para a área. Depois da combinação completa, a própria Fig. 5 dá diâmetro efetivo de ~1,9 m, menor.
4. **Unidade da Fig. 6.** O eixo está em kbps (4,2 a 6,3), mas com os parâmetros da Tabela I a ordem de grandeza esperada é de Mb/s, como na Fig. 7. Não citar valores absolutos da Fig. 6.
5. **Texto trocado, p. 9:** "For larger SNR, however, the scheme provides a clear advantage"; a figura e o argumento indicam vantagem com ruído maior, ou seja, SNR MENOR. Não citar. Na p. 4, "repeated SNR reduction" também contradiz o contexto (é o ruído que se reduz).
6. **∆t:** 1 ms na p. 5 e 0,05 ms nas Tabelas I e II e nas p. 6–7.
7. **η_tot** designa duas coisas: eficiência da cascata (p. 7) e perda total do enlace (p. 5, Tabela II).
8. Eqs. 19 e 20 (p. 11) aparecem sem o sinal de menos no expoente, presente na eq. 1. A legenda da Fig. 5 diz que o número sobre os pontos indica etapas; o gráfico mostra o número de aberturas. A legenda da Fig. 4 fala em intensidade "total"; o símbolo I_0 é, no texto, a de cada feixe.
9. Limiar da regra 1: "must exceed 90%" (p. 7) e "at least 90%" (p. 10).

### ERROS OU EXAGEROS DO POST DO UNIVERSE TODAY
- Diz que à noite o sistema de 128 espelhos se iguala ao Aristarchos, sem contar que isso ocorre SEM combinar os feixes e que combinar piora.
- "From as far as 350 million kilometers away": não é o recorde. 350 milhões de km (218 milhões de milhas) é a distância da última sessão, em setembro de 2025. O recorde de recepção de dados é de 307 milhões de milhas (~494 milhões de km), em 3/12/2024 (NASA).
- Diz que o detector clica "every time a photon passes through"; o modelo é probabilístico.
- Atribui a Mikos-Nuszkiewicz o tratamento "Dr."; o artigo não traz titulação. Não usar.
- "Eliminating the need for expensive adaptive optics": o artigo diz que diâmetros abaixo do parâmetro de Fried evitam a óptica adaptativa OU permitem métodos mais simples, e cita 20 cm como valor de boas condições.
- O post não traz entrevista com os autores.

## 3. Citações possíveis

1. "the photon-starved regime becomes the norm" (p. 1)
2. "the cost of a telescope increases significantly faster than its collecting area" (p. 1)
3. "only half of the total noise collected by both telescopes leaves the CBC system through the bright port" (p. 3)
4. "even seemingly high per-stage efficiency can significantly reduce the final output intensity when applied across many stages" (p. 4)
5. "cascaded CBC is practical only when I_noise < I_0^in" (p. 7)
6. "in the regime of noiseless signal transmission CBC is not beneficial" (p. 9)
7. "a direct comparison is quite ambiguous" (p. 9)
8. "Under nighttime conditions depicted in Fig. 7(b) the optimal detection strategy is to simply detect the signal directly in each aperture" (p. 10)
9. "This advantage vanishes when the signal power approaches the background noise level." (p. 11)
10. "This is a promising result for the practical implementation, as it may offer greater scalability, easier maintenance, and potential economic benefits." (p. 11; refere-se ao desempenho noturno comparável)
11. "The above results are promising for the design of ground-based architectures for receiving messages from future deep-space missions, where the expected signals will be extremely weak." (p. 11)
12. "We leave this research direction for future work." (p. 6; sobre dar mais peso aos cliques das etapas finais)

## 4. Ressalvas e limitações declaradas pela fonte

- Comparação direta com a Psyche é "quite ambiguous": duas estações, ruído que pode diferir entre os locais e sem medidas confiáveis conhecidas pelos autores, PPM 16 e 32 e 2 W nos ensaios do Hale contra PPM 128 e 4 W nas previsões para o Aristarchos (p. 9).
- Perdas incertas entre referências; adotado cenário pessimista (p. 9–10).
- Turbulência fraca (p. 10). Fig. 4, 5 e 6 sem flutuação de intensidade.
- Combinação exige as duas regras; fora delas, a eficiência cai muito a cada etapa (p. 10).
- Erros de fase numa etapa se propagam às seguintes (p. 4).
- Aberturas pequenas demais tornam o conjunto ineficiente (p. 8).
- Divisores fixos 50:50, sem ajuste às oscilações de intensidade (p. 3).
- Uso simples dos cliques das portas escuras; decodificação ótima fica para depois (p. 6, 11).
- NÃO ESTÁ na fonte: protótipo, teste em laboratório ou em campo, orçamento, cálculo de custo do conjunto, cronograma, local, nem efeito das nuvens sobre o conjunto. "Mais barato" é possibilidade, não resultado.

## 5. Mapa de contexto

### 5A. O que a fonte cita
- Fried (1966): escala de coerência da turbulência [26]. van Belle, Meinel e Meinel (2004): custo contra abertura [17].
- Oppenhauser e Wittig (1990), SILEX [10]; Boroson et al. (2014), LLCD [14]; Israel et al. (2023), LCRD [12]; Schieler et al. (2023), TBIRD de 200 Gbps [13].
- Velasco et al. (2024) [15] e Wright (2025) [16], DSOC na Psyche; Rieländer et al. (2023), infraestrutura da ESA [43]; Ivanov et al. (2025), revisão da área [4].
- Mikos-Nuszkiewicz, Paczos, Banaszek e Jarzyna (2024), *Optics Express* 32(16), 28769: trabalho anterior do grupo, com o estimador bayesiano para dois feixes em cenário simplificado e sem ruído [25]. O NOVO agora: cascata de muitos feixes, ruído de fundo, flutuação de intensidade e simulação de comunicação completa.
- Combinação coerente com sinais fortes: Weyrauch et al. (2011), 7 km [19]; Yang et al. (2017) [18]; Larsson et al. (2022) [20]; Sacchi et al. (2024) [21].
- Próximos passos apontados: decodificação que pese os cliques por etapa; conjunto com óptica adaptativa para sinais mais fracos; outros protocolos (p. 6, 11).

### 5B. CONTEXTO confirmado em páginas oficiais
- NASA (nasa.gov/mission/deep-space-optical-communications-dsoc): Psyche lançada em 13/10/2023, em Falcon Heavy, do Complexo 39A do Kennedy. DSOC: demonstração concluída.
- Linha do tempo da mesma página: primeira luz a cerca de 16 milhões de km (quase 10 milhões de milhas), em novembro de 2023; 11/12/2023, vídeo em ultra-alta definição (o gato Taters) de 19 milhões de milhas (~31 milhões de km), a 267 Mb/s; 8/4/2024, 25 Mb/s a 140 milhões de milhas; 29/7/2024, comando enviado a 288 milhões de milhas (3,1 UA) **e verificação do sinal de descida em condições diurnas**. Logo, receber de dia não é inédito: a proposta é render mais nessas condições.
- NASA, outubro de 2024: em 24/6/2024, a ~390 milhões de km (240 milhões de milhas), taxa sustentada de 6,25 Mb/s e máxima de 8,3 Mb/s. (A linha do tempo da NASA dá 249 milhões de milhas, 2,7 UA, para a mesma data: divergência da própria agência.) Corresponde aos "~8 Mbit/s" citados no artigo.
- NASA, 18/9/2025: 65ª e última sessão, de 218 milhões de milhas (~350 milhões de km); recorde em 3/12/2024, 307 milhões de milhas (~494 milhões de km, ~3,3 UA); 13,6 terabits recebidos no total; laser de subida de 3 kW em Table Mountain; estação principal de recepção no telescópio de 200 polegadas (5,1 m) de Palomar.
- **Antecedente direto do tema, NASA, mesma nota:** em outro teste, o sinal da Psyche foi recebido em uma antena híbrida de rádio e óptica em Goldstone, com sete espelhos somando 3 pés (~0,9 m) de diâmetro; Palomar e um telescópio de 1 m em Table Mountain receberam o mesmo sinal, técnica chamada de *arraying*, comum em antenas de rádio. A nota não diz que os feixes de luz foram combinados de modo coerente: não afirmar isso.
- ESA, 10/7/2025: em 7/7/2025, primeiro enlace óptico da agência com o espaço profundo, com a DSOC a 1,8 UA (~265 milhões de km). Feixe-guia, sem dados, enviado do observatório de Kryoneri; recepção no telescópio Aristarchos, "2.3" m, a 2340 m de altitude, observatório de Helmos, a 37 km. Primeiro de quatro enlaces previstos para aquele verão. Receptor sensível a fóton único, instalado na traseira do telescópio.
- ESA, Andrea Di Mira: "Optical links promise data rates 10 to 100 times higher than current radiofrequency systems."
- As condições do artigo são semelhantes às do enlace com Helmos, mas o texto trata a estação como prevista e não usa dados dela.

## 6. Lacunas para o leitor leigo

- **Fóton e regime faminto.** FONTE: a luz recebida chega ao nível de fótons isolados. CONTEXTO: a luz é absorvida em pacotes; quando chegam poucos, o detector registra cliques separados, e não um brilho contínuo.
- **Por que o laser rende mais que o rádio.** FONTE: comprimento de onda menor, banda maior, divergência menor. CONTEXTO: um feixe se alarga em proporção ao comprimento de onda dividido pela abertura; 1,55 micrômetro é milhares de vezes menor que as ondas de rádio de centímetros usadas no espaço profundo.
- **Lei do inverso do quadrado.** FONTE: 1/R² na equação do enlace. CONTEXTO: dobrar a distância reduz o sinal a um quarto.
- **Coerência e interferência.** FONTE: ondas em fase saem pela porta clara. CONTEXTO: quando cristas coincidem, somam-se; quando crista encontra vale, cancelam-se. A energia não some: sai pela outra porta.
- **Por que o ruído cai à metade e o sinal não.** FONTE: a luz do Sol é incoerente com o sinal e divide-se sempre em partes iguais. CONTEXTO: sem relação de fase estável entre os dois braços, não há interferência que a direcione. O sinal, vindo do mesmo laser, tem essa relação e pode ser conduzido a uma só saída.
- **Turbulência e parâmetro de Fried.** FONTE: escala em que a frente de onda se mantém coerente; pode passar de 20 cm. CONTEXTO: bolsões de ar com temperaturas diferentes desviam a luz e fazem as estrelas cintilarem.
- **Óptica adaptativa.** FONTE: encarece depressa com a abertura. CONTEXTO: espelho deformável corrige as distorções do ar muitas vezes por segundo.
- **PPM.** FONTE: um pulso por quadro; com 128 casas, 7 bits. CONTEXTO: é como transmitir um número pela hora em que a lanterna acende.
- **Correção de erros.** FONTE: redundância permite reconstituir a mensagem. CONTEXTO: princípio semelhante ao de um QR code parcialmente riscado que ainda é lido.
- **Decibel.** CONTEXTO: escala logarítmica; 18,07 dB de perda equivale a sobrar cerca de 1,6% da luz (CONTA).
- **Unidade astronômica.** CONTEXTO: distância média Terra–Sol, 149,6 milhões de km.
- **Estimador bayesiano.** FONTE: usa o histórico de cliques. CONTEXTO: revisa a hipótese mais provável a cada novo indício, inclusive a ausência de clique.
- **Conjuntos de telescópios.** CONTEXTO: somar antenas é prática antiga na radioastronomia; com luz visível e infravermelha, a dificuldade é que as ondas são muito mais curtas e a fase precisa ser controlada a frações de micrômetro.

## 7. Analogias e aberturas

Analogias:
1. Torneio de mata-mata: 128 entram, sete rodadas, um sai. Limite: aqui ninguém é eliminado; os dois feixes se fundem, e o "perdedor" é parte do ruído.
2. Coro e plateia: vozes afinadas pelo mesmo diapasão somam-se; o burburinho da plateia, sem ritmo comum, espalha-se por igual entre duas portas.
3. Baldes na chuva: 128 baldes pequenos recolhem tanta água quanto uma piscina de mesma área; difícil é despejar tudo em um só sem derramar. À noite, vale mais contar as gotas em cada balde.

Cenas:
1. Meio-dia em um observatório: a cúpula aberta sob o Sol, procurando poucos fótons de um laser de 4 watts a mais de cem milhões de quilômetros (deixar claro que é cenário simulado).
2. A Grécia em julho de 2025: um feixe-guia sai de Kryoneri e a resposta chega a Helmos, 37 km adiante (fato, ESA).
3. O clique na porta escura: um detector que idealmente ficaria em silêncio e cujo ruído ensina o sistema a se corrigir.

## 8. Inventário visual

São sete figuras numeradas; não há figura de apêndice nem resumo gráfico. As duas tabelas (I, p. 8; II, p. 9) não entram. Licença CC BY-NC-ND 4.0: figuras inteiras, sem retoque nem tradução interna. A imagem do post do Universe Today é a mesma Figure 2.

- **Figure 1** (p. 2; fig01). Legenda original: Fig. 1. Binary coherent beam combination in the photon-starved regime. The optical signal is received by two separate apertures resulting in two light beams that are then interfered on a 50:50 beam splitter, whose dark port is monitored by a photodetector. To ensure maximum amount of light leaving the scheme through the bright port, discrete detected photocounts are used to reduce the phase difference between the input beams — which may result, for instance, from turbulent propagation in the atmosphere — through a feedback loop.

- **Figure 2** (p. 4; fig02). Legenda original: Fig. 2. Scheme of the proposed deep-space optical communication reception based on a pulse position modulation format (a) received by an exemplary array of 4 telescopes with coherently combined beams in the cascaded scheme (b).

- **Figure 3** (p. 6; fig03). Legenda original: Fig. 3. Schematic representation of k-stage CBC defined in Sec. III-C3, where despite performing full cascaded CBC, information decoding is optimized by the choice of a threshold stage k. Dark port clicks that happen after stage k of cascaded CBC are treated as a detection of the signal. In the depicted example, 8 beams are combined and (no)-detection events that happened in the given communication slot are annotated next to their respective detectors. If 1-stage CBC is assumed, the slot is counted as occupied by the signal because of the detection in a dark port in stage 2 and despite a lack of detection in the final detector. On the other hand, if 2-stage CBC is assumed, the slot is considered empty as no detections happened from stage 3 onwards. The choice of the optimal k for information decoding can be made in post-processing if one saves the information on individual slot-by-slot detector clicks.

- **Figure 4** (p. 7; fig04). Legenda original: Fig. 4. Single photon coherent beam combination efficiency for (a) 2 and (b) 16 input beams for I_0^in = 5 [photons/ms], D_I = 0, ∆t = 0.05 ms as a function of phase diffusion parameter D_p and the ratio of the the background noise and the total input intensity I_noise/I_0^in. (c), (d) Fraction of time steps for which final output intensity drops below 5% of total initial value for respective cases.

- **Figure 5** (p. 8; fig05). Legenda original: Fig. 5. (a) Diameter d_eff of an effective single large aperture that collects the same optical power as the output of a CBC scheme with a given total collection area represented by its equivalent diameter d_tot for different individual CBC apertures sizes d_CBC. Number of apertures N is indicated by the number of CBC stages n = log_2 N above respective points and lines are drawn only to guide the eye. (b) Efficiency η_tot of cascaded coherent beam combination as a function of the number of apertures for different diameters.

- **Figure 6** (p. 9; fig06). Legenda original: Fig. 6. Maximum communication rate for PPM and CBC of 64 beams with parameters listed in Table I as a function of the ratio between the background noise I_noise and the signal intensity I_0^in. The curves correspond to different choices of the threshold combination stage after which all photons detected in the dark ports of the subsequent stages are included in the message decoding. The blue line corresponds to the scenario with one large aperture with area equal to the total area of all 64 beams.

- **Figure 7** (p. 10; fig07). Legenda original: Fig. 7. SCPPM simulated bitrates for downlink transmission in (a) daytime and (b) nighttime conditions, depicted as a function of distance from the mission to the Earth-based receiver. Additionally, the total received signal photon fluxes and background noise are depicted. 0-stage indicates a direct detection of each individual beam at the receiving aperture's input. In daytime conditions, running the cascaded CBC scheme for an optimized number of stages is advantageous on distances up to 0.8 AU. In nighttime conditions, already one stage of CBC deteriorates the transmssion rate, indicating that direct detection at the input of each receiving aperture is optimal in conditions of negligible noise.

## 9. Imagens acrescentadas

Quatro fotografias de acervo da NASA; nenhuma mostra o receptor do estudo, que só existe em simulação. A imagem do post do Universe Today repete a Figure 2 (fig02) e ficou de fora.

- **fig08** (PIA24570). Origem: https://science.nasa.gov/photojournal/dsoc-flight-laser-transceiver-integrated-with-nasas-psyche-spacecraft/. Crédito: NASA/JPL-Caltech (2021). Licença: material da NASA, em geral sem direitos autorais nos Estados Unidos; uso informativo com crédito. Rende mais ao lado de: o terminal da nave e a potência de 4 W usada na simulação (seção 5B e IV-D).
- **fig09** (PIA25840). Origem: https://science.nasa.gov/photojournal/dsocs-downlink-detector-prototype/. Crédito: NASA/JPL-Caltech (2023). Licença: material da NASA, em geral sem direitos autorais nos Estados Unidos; uso informativo com crédito. Rende mais ao lado de: o clique do fóton, o regime faminto de fótons e a porta escura (seções II e 6).
- **fig10** (PIA26662). Origem: https://science.nasa.gov/photojournal/dsocs-table-mountain-facility-uplink-laser-infrared-vs-visible-light/. Crédito: NASA/JPL-Caltech (2025). Licença: material da NASA, em geral sem direitos autorais nos Estados Unidos; uso informativo com crédito. Rende mais ao lado de: a demonstração DSOC, encerrada em setembro de 2025, e a diferença entre dia e noite (seção 5B).
- **fig11** (PIA26148). Origem: https://science.nasa.gov/photojournal/dsns-experimental-hybrid-antenna-tracks-dsocs-laser-downlink/. Crédito: NASA/JPL-Caltech (2024). Licença: material da NASA, em geral sem direitos autorais nos Estados Unidos; uso informativo com crédito. Rende mais ao lado de: o antecedente de Goldstone, com sete espelhos pequenos, e a recepção de dia (seção 5B).
