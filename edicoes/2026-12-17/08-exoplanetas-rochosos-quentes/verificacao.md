# VERIFICAÇÃO — matéria 08 (geociência dos exoplanetas rochosos quentes) · edição de 17 de dezembro de 2026

Checagem feita em 18 de dezembro de 2026 contra o PDF publicado do artigo de revisão (Lustig-Yaeger et al., Space Science Reviews 222:89, 2026, 39 páginas, 9 figuras), suas figuras e lista de referências, e as imagens extraídas para a matéria; "p. N" é a página N desse PDF (numeração "Page N of 39"). "§N" é o N-ésimo parágrafo de texto da matéria na versão final, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 300 afirmações (216 números, 35 trechos entre aspas, nomes de pessoas, instituições, revistas, instrumentos, programas e planetas, atribuições e relações de causa e efeito).
- figuras.json: cerca de 60 afirmações nas 9 legendas, nos textos alternativos e nos créditos, cada uma comparada com a legenda original e com a imagem.
- editorial.json e fonte.json: cerca de 30 afirmações (título, linha fina, chamada, autoria, afiliações, datas, identificadores, licença, financiamento).
- Total aproximado: 390 afirmações conferidas.
- Saldo: 11 erros ou imprecisões corrigidos (um deles também na legenda da Figura 1), 10 suavizações, 13 acréscimos de completude, 2 acréscimos de contexto externo e 2 correções de metadados. Três parágrafos foram divididos depois dos acréscimos; a matéria passou de 43 para 46 parágrafos de texto e de 5.637 para 6.020 palavras.
- Validadores (validar.py): materia APROVADO (6.020 palavras, 46 parágrafos, 9 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO (9 figuras); fonte APROVADO. estimativa_palavras regravada em editorial.json com 6020.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §23 (Figura 4). Estava: "Uns poucos pontos caem no campo do riolito, para os mantos mais ricos em silício." Ficou: "Uns poucos pontos escapam para a direita, até os campos do dacito e do riolito, entre uns 70% e 75% de sílica pela mesma leitura; para os autores, os mantos mais ricos em silício poderiam, sim, gerar crostas secundárias de riolito." Motivo: na Figura 4 (p. 11), ampliada, só um ponto fica dentro do campo do riolito, e ele tem Mg/Si perto de 1,05 (não é dos mantos mais ricos em silício); os dois pontos rosados, de Mg/Si baixo, caem no campo do dacito, um deles na fronteira. A afirmação de que os mantos mais ricos em silício poderiam gerar riolito é do texto (p. 26).
2. §1. Estava: "o espectro de um basalto do derrame de lava de 1919 do vulcão Kīlauea, no Havaí, se encaixou bem." Ficou: "... se encaixou bem, quase tanto quanto o de uma rocha ultramáfica." Motivo: na legenda interna do gráfico (Figura 1, painel esquerdo, p. 4), o modelo ultramáfico tem 1,0σ e o basáltico 1,5σ; a frase original sugeria que o basalto era o melhor ajuste.
3. §11 e legenda da fig01 (figuras.json). Estava (legenda): "fica abaixo das curvas sem atmosfera". Ficou: "fica abaixo das curvas de rocha nua escura, o que deixa aberta a hipótese de ar com CO2; só uma rocha nua muito clara, que refletisse 57% da luz, passaria perto dele." Motivo: no painel direito da Figura 1 (p. 4), a curva "No atmosphere, Tday = 620 K, AB = 0.57" passa junto do ponto de 15 µm; o texto da matéria (§11) já dizia isso, a legenda não.
4. §20. Estava: "Fortin e colegas, em 2022, fundiram 30% de mantos derivados do Catálogo Hypatia". Ficou: "Fortin e colegas, em 2022, calcularam com o modelo rhyolite-MELTS, à pressão de 1 bar, a fusão de 30% de mantos derivados do Catálogo Hypatia". Motivo: p. 10, foi um cálculo com modelo termodinâmico, não um experimento de fusão (os experimentos de laboratório são os de Brugman e colegas, 2021).
5. §18. Estava: "um magma com a composição da crosta de Vênus produz riolito, o equivalente vulcânico do granito, mesmo a seco." Ficou: "num estudo de 2013, a cristalização fracionada de um magma com a composição da crosta de Vênus produziu riolito, o equivalente vulcânico do granito, mesmo a seco." Motivo: p. 8, o resultado é da cristalização fracionada desse magma, mostrada por Shellnutt (2013).
6. §34. Estava: "anunciado em janeiro de 2023 num estudo liderado pelo próprio Lustig-Yaeger." Ficou: "anunciado em janeiro de 2023 por uma equipe liderada pelo próprio Lustig-Yaeger e por Kevin Stevenson, também do Laboratório de Física Aplicada." Motivo: o anúncio da NASA e da ESA de 11 de janeiro de 2023 atribui a liderança aos dois; o artigo (Lustig-Yaeger et al. 2023, Nature Astronomy, referência na p. 34) saiu depois, em novembro de 2023.
7. §45. Estava: "observar mais alvos em outros filtros do MIRI, como o F1280W [...] e o F1800W". Ficou: "observar mais alvos, medir os já observados em outros filtros do MIRI, como o F1280W [...] e o F1800W [...], e combinar emissão e transmissão nos mesmos planetas." Motivo: p. 28 lista três itens distintos; os filtros extras são para alvos já observados.
8. §42. Estava: "os terrenos chamados tesserae emitem menos que as planícies". Ficou: "os terrenos chamados tesserae têm emissividade menor que a das planícies". Motivo: p. 25 fala de emissividade medida em 1 µm, não de emissão total.
9. §36. Estava: "talvez tenha uma atmosfera transitória". Ficou: "talvez tenha uma atmosfera liberada do interior e sujeita a fortes oscilações". Motivo: p. 21, "may possess an outgassed atmosphere with high variability".
10. §43 (citação). Estava: "Os mundos pequenos perto de suas estrelas têm sempre crostas ultramáficas?". Ficou: "... têm sistematicamente crostas ultramáficas?". Motivo: tradução fiel de "consistently" (p. 25).
11. §16. Estava: "dominam a superfície da maioria dos corpos rochosos conhecidos". Ficou: "dominam a superfície da maioria dos corpos rochosos do Sistema Solar". Motivo: p. 7, a fonte restringe ao Sistema Solar.

### Suavização

12. §1. Estava: "Não há vento que leve o calor para o lado escuro nem nuvem que faça sombra." Ficou: "Ao que tudo indica, não há vento [...]". Motivo: "sem ar" é afirmação observacional (p. 17); a Figura 1 sugere ausência de atmosfera (p. 4), não a prova.
13. §5. Estava: "giram quase todos em torno de anãs M". Ficou: "giram, em sua maioria, em torno de anãs M". Motivo: p. 2, "the majority of early JWST observations".
14. §13. Estava: "TRAPPIST-1 c (87%) e LHS 1478 b (68%) sugerem atmosferas tênues de CO₂". Ficou: "TRAPPIST-1 c (87%) e LHS 1478 b (68%), também pela leitura do gráfico, podem indicar atmosferas tênues de CO₂". Motivo: p. 5, "may suggest"; os percentuais foram lidos na Figura 2.
15. §16. Estava: "exige um agente que baixe a temperatura de fusão". Ficou: "costuma exigir um agente [...]". Motivo: p. 7, "usually requires".
16. §17. Estava: "O que separa as famílias é a fração de fusão" e "sinal de um manto terrestre mais quente". Ficou: "Uma variável decisiva para separar as famílias é a fração de fusão" e "o que se interpreta como sinal de um manto terrestre mais quente". Motivo: p. 7, "A major variable"; p. 8, "is thought to signify".
17. §18. Estava: "Fazer muita rocha félsica exige refundir basalto [...] ou uma cristalização fracionada". Ficou: "Há dois caminhos para fazer muita rocha félsica: refundir basalto [...] ou uma cristalização fracionada". Motivo: p. 8, "One way [...] Another way"; o mesmo parágrafo já mostra atalhos.
18. §24. Estava: "Por volta de 1 gigapascal, o basalto vira eclogito [...] e a base da crosta se desprende e afunda." Ficou: "Por volta de 1 gigapascal, conforme as temperaturas da crosta, o basalto pode virar eclogito [...] e a base da crosta tende a se desprender e afundar." Motivo: p. 12, "may occur at pressures around 1 GPa depending on the temperature structure".
19. §28. Estava: "parecem ter atmosferas liberadas por oceanos de magma", "Para os demais, a explicação mais simples é o viés" e "Um conceito proposto em 2017 por Kevin Zahnle e David Catling". Ficou: "talvez tenham atmosferas liberadas por oceanos de magma", "Para a falta de uma detecção definitiva, uma explicação possível é o viés" e "Um conceito formulado por Kevin Zahnle e David Catling num trabalho de 2017". Motivo: p. 14, "potentially have" e "One explanation"; a revisão cita o trabalho de 2017, sem dizer que o conceito nasceu nele.
20. §33. Estava: "porque a incerteza cai com a raiz quadrada do número de observações". Ficou: "porque, quando domina o ruído de fótons, a incerteza cai [...]". Motivo: p. 19, a condição "If photon noise dominates" tinha sido suprimida.
21. §42. Estava: "A missão DAVINCI, da NASA, levará". Ficou: "A futura missão DAVINCI, da NASA, levará". Motivo: p. 25, "upcoming"; a missão ainda não foi lançada.

### Completude

22. §6. Acrescentado: "A faixa vai, grosso modo, da temperatura de equilíbrio de Mercúrio à de início da fusão das rochas." (p. 2)
23. §16. Acrescentado: "Outros regimes tectônicos, sem placas como as da Terra, também poderiam enterrar crosta fundo o bastante, segundo trabalhos de Lourenço e colegas." (p. 7)
24. §18. Acrescentado o motivo da dúvida dos autores: "dada a escassez dessas rochas nos outros mundos do Sistema Solar". (p. 8)
25. §23. Acrescentado: "Com uma fração de fusão menor, diz a legenda, as crostas teriam mais álcalis e um pouco mais de sílica." (legenda da Figura 4, p. 11). O parágrafo original da Figura 4 foi dividido em dois (§22 e §23).
26. §27. Acrescentado: "para mundos com temperatura de equilíbrio entre 300 e 1.000 kelvins". (p. 14)
27. §31. Acrescentado: "Pela emissão térmica, as mais fáceis de pegar têm pressão na superfície da ordem de 1 a 10 bar ou mais e gases que absorvem com força na faixa observada." (p. 19)
28. §34. Acrescentado o subtipo da estrela: "anã M do subtipo M3". (legenda da Figura 8, p. 20)
29. §36. Acrescentado: "Atmosferas redutoras, ricas em metano e monóxido de carbono, são em geral menos prováveis, a menos que venham de vulcanismo intenso ou de processos biológicos." (p. 20)
30. §37. Acrescentado: "Buscas de sódio e de cálcio ionizado nos trânsitos de 55 Cancri e deram só sinais tentativos, e a linha do hélio nada mostrou." (p. 22)
31. §40. Acrescentado que a comparação de Hu e colegas inclui crostas ultramáficas, que se distinguem também pela diferença de albedo entre as bandas K (2,2 µm) e J (1,25 µm), e que os minerais hidratados de First e colegas são anfibólio e serpentina em rochas máficas, com a ressalva de que serpentina e argilas podem não resistir às temperaturas desses planetas. (p. 24). O parágrafo foi dividido em dois (§39 e §40).
32. §41. Acrescentado que o feixe térmico "se testa melhor com curvas de fase de emissão térmica" e que o GO 4008 é do segundo ciclo do Webb. (p. 25; título e ciclo na referência Zieba et al. 2023a, p. 38). O parágrafo foi dividido em dois (§41 e §42).
33. §42. Acrescentadas as missões VERITAS e EnVision, que a revisão espera que avancem a mineralogia de Vênus. (p. 25)
34. §45. Acrescentada a combinação de fotometria de emissão com espectroscopia de transmissão nos mesmos alvos (ver item 7). (p. 28)

### Contexto externo acrescentado

35. §34. Kevin Stevenson como colíder do anúncio de LHS 475 b, em janeiro de 2023 (comunicados da NASA e da ESA, "Webb confirms its first exoplanet").
36. §42. Agências das missões: VERITAS, da NASA; EnVision, da ESA (a revisão só dá os nomes).

### Metadados

37. figuras.json, fig01: legenda_pt corrigida (item 3).
38. editorial.json: estimativa_palavras de 5637 para 6020, número do validador.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado; conferido com conhecimento de referência e, quando indicado, com a própria lista de referências do artigo):

- §1: LHS 3844 b tem cerca de 1,3 raio terrestre e órbita de cerca de 11 horas; o travamento de maré tem apoio no trabalho de Lyu e colegas (2024), citado na revisão (p. 34); o Kīlauea fica no Havaí.
- §4: o Webb é parceria da NASA, da ESA e da agência espacial canadense e foi lançado em 25 de dezembro de 2021.
- §7: Kepler-10b foi anunciado em 2011 como o primeiro planeta rochoso do Kepler (título da referência Batalha et al. 2011, p. 29).
- §8, §14 e §44: os nomes dos planetas (GJ 1132 b, GJ 486 b, L 98-59 d; GJ 367 b, TOI-1685 b, TRAPPIST-1 b e c; K2-141 b, 55 Cancri e, TOI-561 b, HD 3167 b) não estão no texto corrido da revisão: foram identificados pelos títulos das referências citadas em cada frase (pp. 29–38). A explicação do efeito da fonte de luz do trânsito (manchas e regiões claras) é física consolidada.
- §10: o Spitzer, aposentado em 2020, foi o telescópio do estudo de 2019 sobre LHS 3844 b, liderado por Laura Kreidberg (referência na p. 33); o MIRI cobre cerca de 5 a 28 µm e tem o modo LRS.
- §11: a banda de 15 µm do CO₂ vem do modo de flexão da molécula.
- §15: espessuras da crosta terrestre (uns 7 km sob os oceanos, 35 a 40 km em média sob os continentes) e raio da Terra de 6.371 km; prenomes Bethany Ehlmann e Sara Seager.
- §17: prenome de Norman Bowen; o Arqueano terminou há 2,5 bilhões de anos.
- §19: 1 gigapascal equivale a cerca de 10 mil atmosferas (conta na seção 5).
- §25: Io é lua de Júpiter.
- §28: prenomes Kevin Zahnle e David Catling.
- §29: XUV é a soma de raios X e ultravioleta extremo.
- §32: TRAPPIST-1 fica a cerca de 40 anos-luz.
- §34: LHS 475 b foi o primeiro exoplaneta confirmado pelo Webb, anunciado em janeiro de 2023 (confirmado por busca nos comunicados da NASA e da ESA).
- §35: altura de escala da atmosfera terrestre de cerca de 8,5 km; massa molecular média do ar de cerca de 29.
- §36: 55 Cancri e completa a órbita em cerca de 18 horas.
- §45: os filtros F1280W e F1800W são centrados em 12,8 e 18 µm (o número do filtro indica o comprimento de onda).
- §46: os mares lunares e as planícies de Marte são basálticos.

Confiança média:

- §5: anãs M com menos de cerca de 60% da massa do Sol e perto de três quartos das estrelas da galáxia (estimativas correntes; os limites variam um pouco entre autores).
- §20: o Catálogo Hypatia reúne a química de "milhares de estrelas vizinhas" (o número cresce a cada versão).
- §42: a DAVINCI segue em desenvolvimento, com financiamento do Congresso dos EUA em 2026 e lançamento previsto para 2030 ou 2031, conforme a fonte consultada (confirmado só por resumo de busca; ver pendências).

## 4. Pendências para o editor humano

1. Figuras sem licença aberta: as Figuras 1, 2, 7 e 9 contêm material de terceiros "reproduzido com permissão" (Zieba et al. 2026 e August et al. 2025 na Fig. 1; Monaghan et al. 2026 na Fig. 2; Zieba et al. 2023 na Fig. 7; Yoneda et al. 2017, © AAS, na Fig. 9), que a licença CC BY 4.0 do artigo não cobre (declaração Open Access, p. 28). Estão creditadas como reprodução para fins jornalísticos; a decisão de publicar é editorial.
2. Figura 7, painel direito: as fotos de Vênus, da Terra e de Marte não têm crédito próprio na legenda da revisão (p. 18); a origem provável (imagens públicas da NASA) não foi confirmada.
3. Valores lidos em gráficos, apresentados na matéria como leitura aproximada: §10 (pontos do Webb de uns 560 a 1.050 ppm, Fig. 1); §11 (ponto de LHS 1478 b em cerca de 140 ppm; rocha nua escura entre 270 e 310 ppm, Fig. 1); §13 (63% a 85% do máximo nos mais quentes; TRAPPIST-1 c com 87% e LHS 1478 b com 68%, Fig. 2); §23 (planalto sul de Marte em uns 54% e basalto das dorsais em uns 50% de sílica; pontos entre uns 70% e 75%, Fig. 4); §29 (cerca de cinco dezenas de planetas; doses de XUV de dezenas a mais de 10 mil vezes a terrestre, Fig. 6). Os números da grade da Fig. 7 (§32 e §33) estão impressos na figura.
4. Inconsistência da fonte: o texto (p. 18) diz que 1.000 ppm de CO₂ a 1 bar seriam descartados a mais de 4σ, mas a casa correspondente da grade (Fig. 7) marca 3,1 e está dentro do contorno "Terra", descrito como permitido. A matéria registra o descompasso (§33); o editor pode conferir no artigo original de Zieba e colegas (Nature 620:746, 2023).
5. Inconsistência da fonte: o texto (p. 18) diz que a grade vai de 0,1 a 100 bar; a figura mostra linhas de 0,01 a 100 bar. A legenda da matéria segue a figura.
6. Inconsistência da fonte: a legenda da Fig. 4 diz que cada círculo é a composição do manto, mas o gráfico mostra as crostas da fusão de 30%; a legenda em português segue a leitura coerente (crosta derivada do manto de cada estrela).
7. Os sigmas da legenda interna da Fig. 1 (1,0 para o ultramáfico, 1,5 para o basalto, 8,9 para o granito) não são explicados na revisão; a matéria (§10) diz que "parecem medir" o afastamento de cada modelo, o que é inferência da redação. Confirmar no artigo de Zieba e colegas (Nature Astronomy, 2026).
8. Inferências da redação: a conversão da temperatura de irradiação (eixo da Fig. 2) em temperatura de equilíbrio (§13, "passa de uns 1.900 kelvins") supõe albedo zero e redistribuição completa; "também os mais castigados pela estrela" (§14) junta duas passagens da revisão (pp. 6 e 14–15); a cena de abertura (§1) e as comparações da balança, da bola de futebol, do estacionamento e da neve com fuligem são da reportagem.
9. 61 Virginis b (§37 e legenda da fig09): a massa de cerca de 5 massas terrestres segue a revisão; o planeta foi detectado por velocidade radial, de modo que esse valor é, ao que tudo indica, uma massa mínima. A matéria não traz essa ressalva.
10. Afiliações: Avi M. Mandell aparece no PDF no NASA Goddard Institute for Space Studies, em Nova York; Claire Marie Guimond tem afiliação impressa na ETH Zurich, mas e-mail de contato da Universidade de Oxford. A matéria segue as afiliações impressas.
11. Contexto confirmado só por resumo de busca: a situação da DAVINCI (financiamento em 2026; lançamento em 2030 ou 2031) e a coliderança de Kevin Stevenson no anúncio de LHS 475 b (comunicados da NASA e da ESA vistos só em resumo).
12. Estágio de publicação: a matéria trata da versão publicada (v. 222, artigo 89; recebido em 23 de julho e aceito em 23 de novembro de 2026). A revisão cita trabalhos ainda no prelo ou só em preprint (Ducrot et al. 2027; Pass et al. 2025; Guimond et al. 2024; Snellen et al. 2026), cujos resultados podem mudar; a referência "Lin e Daylan 2026" aparece sem título (p. 33).
13. Endereços: o site Astrobiology.com não foi aberto nesta etapa, por instrução (o post já estava baixado); nenhum endereço foi recusado.
14. Versão conferida: o PDF publicado pela revista. A versão do arXiv (2612.23114, depositada em 14 de dezembro de 2026) não foi comparada linha a linha.

## 5. Contas refeitas

- 1.000 K em Celsius: 1.000 − 273,15 = 726,85 °C, arredondado para "uns 730 graus Celsius" (§1).
- Trânsito de um planeta do tamanho da Terra diante do Sol: (6.371 km ÷ 695.700 km)² = (0,009158)² = 0,0000839, ou 0,0084%, "cerca de 0,008%"; diante de uma estrela com um quinto do raio solar: × (1 ÷ 0,2)² = × 25, ou 0,21%, "uns 0,2%" (§5).
- Balança do carro: 350 ppm de 1 tonelada = 350 × 10⁻⁶ × 1.000.000 g = 350 g, uma lata de refrigerante (§7); 5 a 10 ppm = 5 a 10 g, e 20 a 50 ppm = 20 a 50 g (§35).
- Gigapascal: 1 GPa = 1.000.000.000 Pa ÷ 101.325 Pa por atmosfera = 9.869 atmosferas, "umas 10 mil" (§19).
- Temperatura de equilíbrio de Mercúrio, para conferir a faixa de §6: com albedo zero, 279 K ÷ √0,387 = 279 ÷ 0,622 = 448 K, coerente com o piso de "uns 400 kelvins" da revisão.
- Temperatura de irradiação e de equilíbrio (Fig. 2): T_eq = T_irr ÷ √2 (albedo zero, redistribuição completa); 2.700 K ÷ 1,414 = 1.909 K, "passa de uns 1.900 kelvins" (§13).
- Doses de XUV (Fig. 6, eixo logarítmico): 10^1,5 = 32 vezes ("dezenas") e 10^4,05 = 11.220 vezes ("mais de 10 mil") (§29).
- 4,5 sigmas: probabilidade bilateral de 6,8 × 10⁻⁶, ou 1 em 147 mil, "da ordem de 1 em 150 mil" (§32); na convenção unilateral seria 1 em 294 mil.
- Retorno decrescente: incerteza proporcional a 1 ÷ √N; para cair à metade, √N tem de dobrar, ou seja, N × 4 (§33).
- Altura de escala: queda de pressão por um fator e = 2,718, "cerca de 2,7 vezes"; 8,5 km ÷ 6.371 km = 0,00133, "cerca de 0,13%"; numa bola de futebol de 22 cm de diâmetro (raio de 11 cm), 0,00133 × 110 mm = 0,15 mm, a espessura de uma folha de papel (§35).
- Massa molecular: 43 unidades dos modelos da Fig. 8 contra 28,97 do ar seco terrestre, "cerca de 29" (§35).
- 61 Virginis b: 0,05 UA × 149,6 milhões de km = 7,48 milhões de km, "uns 7,5 milhões"; Mercúrio a 0,387 UA: 0,387 ÷ 0,05 = 7,7, "quase oito vezes menos" (§37).
- Períodos: LHS 3844 b, 0,463 dia × 24 = 11,1 horas, "umas 11 horas" (§1); 55 Cancri e, 0,737 dia × 24 = 17,7 horas, "cerca de 18 horas" (§36).
- Casca de maçã: crosta de 7 a 40 km ÷ 6.371 km = 0,11% a 0,63% do raio; casca de 0,1 a 0,2 mm numa maçã de uns 4 cm de raio = 0,25% a 0,5%, comparação coerente (§15).
- Datas: depósito no arXiv em 14 de dezembro e post em 17 de dezembro, "três dias antes" (§4).

## 6. Figuras

- fig01 (Figura 1, p. 4): legenda conferida com a imagem; corrigida a frase do painel direito (item 3). Crédito com material de terceiros, como pede a ficha. Marcador depois de §11, que fecha a dupla de parágrafos sobre LHS 3844 b (§10) e LHS 1478 b (§11): posição correta.
- fig02 (Figura 2, p. 5): legenda confere com a imagem (cores por instrumento, valor 1 como máximo teórico, eixo de temperatura de irradiação); crédito com material de Monaghan e colegas. Marcador entre §12, que anuncia a reanálise, e §13, que descreve o gráfico: posição correta.
- fig03 (Figura 3, p. 10): vértices, quadrados, triângulos vazados (30%) e cheios (10%), pMELTS a 1 GPa e origem dos cálculos (Guimond et al. 2024) conferidos; crédito padrão CC BY 4.0. Marcador depois de §21, que descreve o diagrama: posição correta.
- fig04 (Figura 4, p. 11): campos, eixos, cor por Mg/Si, quadrado de Marte, losango das dorsais e pico do histograma perto de 55% conferidos; crédito padrão. Marcador depois de §23, que descreve o gráfico: posição correta.
- fig05 (Figura 5, p. 15): cores (trânsito roxo, eclipse laranja, curva de fase azul), prós e contras e programas batman e PLATON conferidos; o rótulo "clipse" é erro de digitação da figura original. Crédito padrão. Marcador depois de §27, que compara as três técnicas: posição correta.
- fig06 (Figura 6, p. 16): eixos, faixa azul, lados com e sem atmosfera, Marte sobre a linha e cor pela massa da estrela conferidos; dados de Pass e colegas (2025) e linha de Zahnle e Catling (2017) citados. Crédito padrão. Marcador entre §28, que apresenta a costa cósmica, e §29, que descreve o gráfico: posição correta.
- fig07 (Figura 7, p. 18): linhas de 0,01 a 100 bar, colunas de O₂ com CO₂ e contornos laranja, azul e vermelho conferidos; crédito com material de Zieba e colegas. Marcador entre §32 (TRAPPIST-1 c) e §33 (leitura da grade): posição correta.
- fig08 (Figura 8, p. 20): eixos, três modelos, pico do CO₂ em 4,3 µm e sinal de 5 a 10 ppm conferidos; crédito padrão. Marcador depois de §34, sobre LHS 475 b: posição correta.
- fig09 (Figura 9, p. 22): painéis de Mercúrio e 61 Vir b, distância em raios planetários, brilho logarítmico com escalas diferentes e processos de liberação conferidos; crédito com material de Yoneda e colegas (© AAS). Marcador depois de §37, sobre exosferas: posição correta.
- As nove figuras entram na ordem do PDF, inteiras, como pede a ficha; nenhuma legenda cita outra figura pelo número do artigo.
