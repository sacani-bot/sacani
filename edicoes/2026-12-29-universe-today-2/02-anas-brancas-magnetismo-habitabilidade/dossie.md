# Dossiê — Zonas habitáveis em torno de anãs brancas magnetizadas

Fonte principal: X. Wang, C. Yu, B. Ma, D.-C. Chen e J. Guo, "Planetary Habitable Zones around Magnetized White Dwarfs", The Astrophysical Journal 1013:224 (13 páginas), 2026. DOI 10.3847/1538-4357/aec689. Publicado, com revisão por pares. CC BY 4.0. As páginas abaixo são as do PDF.

## 1. Fato central

Cinco pesquisadores de instituições da China calcularam, em artigo publicado em 17 de dezembro de 2026, que o movimento de um planeta rochoso muito próximo dentro do campo de uma anã branca fortemente magnetizada pode gerar corrente elétrica e calor suficientes, no melhor caso possível, para manter por bilhões de anos temperaturas compatíveis com água líquida, mesmo depois que a luz da estrela já não basta.

Natureza do trabalho: **modelo teórico e numérico**. Nenhum planeta foi observado nessa situação. O cálculo dos mapas é um **limite superior** (todo o calor gerado do lado do planeta é contado como calor da superfície, f_dep = 1).

## 2. Inventário de dados (FONTE)

### Registro (p. 1, 12 e 13)
- Autores: Xueyuan Wang, Cong Yu (autor de contato), Bo Ma, Di-Chang Chen, Jianheng Guo.
- Recebido em 15/6/2026; revisado em 22/11/2026; aceito em 23/11/2026; publicado em 17/12/2026; número de 20/12/2026.
- Afiliações: Escola de Física e Astronomia da Universidade Sun Yat-sen (Zhuhai); Centro de Ciência do CSST para a Grande Baía Guangdong-Hong Kong-Macau; Laboratório Estatal de Ciências Lunares e Planetárias da Universidade de Ciência e Tecnologia de Macau; Centro Internacional de Supernovas, Yunnan (Kunming); Observatórios de Yunnan (Academia Chinesa de Ciências); Universidade da Academia Chinesa de Ciências (Pequim); Laboratório-Chave de Estrutura e Evolução de Objetos Celestes (Kunming).
- Financiamento: Programa Nacional SKA da China, Fundação Nacional de Ciências Naturais da China, projeto espacial tripulado chinês (CMS-CSST), ICESUN, fundos de Macau. X. Wang declara uso do ChatGPT para edição do inglês, organização do manuscrito e depuração de código (p. 12-13).

### Resumo (p. 1)
- Anãs brancas têm restos de material planetário: corpos rochosos podem sobreviver à fase final da estrela e migrar para órbitas muito próximas.
- A queda da luminosidade dificulta manter um planeta habitável por muito tempo só com a luz.
- Conclusão: a indução pode fornecer fluxo de energia quase constante em certas distâncias e rotações, compensando **em parte** a queda da luz nos tempos tardios. Resultado: uma região temperada externa persistente e, em alguns casos, uma zona interna estreita que surge depois de muito resfriamento.

### 1. Introdução (p. 1-2)
- Anãs brancas são o estágio final mais comum da evolução estelar (Fontaine et al. 2001); esfriam por bilhões de anos.
- Evidências de planetas e corpos menores: atmosferas poluídas por metais, discos de detritos, planetesimais em desintegração e ao menos um planeta gigante intacto em trânsito (Vanderburg et al. 2015, 2020; Koester et al. 2014; D.-C. Chen et al. 2019).
- Zona habitável (ZH) por radiação: tipicamente a cerca de 10⁻² ua (Agol 2011), e migra depressa para dentro conforme a estrela esfria.
- Planeta do tamanho da Terra e anã branca têm raios comparáveis: espectroscopia de trânsito muito favorável; bioassinaturas atmosféricas seriam detectáveis em poucas horas de observação do JWST (Loeb e Maoz 2013).
- Outras fontes de calor já propostas: marés (Heller e Barnes 2013; Becker et al. 2023) e resfriamento retardado pela difusão e destilação de ²²Ne em anãs brancas massivas (Camisassa et al. 2016; Salaris et al. 2021; Vanderburg et al. 2025).
- Cerca de 10% a 20% das anãs brancas têm campo magnético detectável (Ferrario et al. 2015, 2020; Bagnulo e Landstreet 2021) (p. 1-2).
- Intensidade na superfície: 10⁵ a 10⁹ gauss. Decaimento ôhmico em ≳10⁹ a 10¹² anos, "far exceeding typical white dwarf cooling ages" (p. 2).
- Mecanismo: corpo condutor em movimento no campo desenvolve força eletromotriz, conduz correntes alinhadas ao campo e dissipa energia no planeta ou nos pés magnéticos da estrela (Goldreich e Lynden-Bell 1969). Criado para explicar a interação Júpiter-Io; depois estendido a sistemas estrela-planeta.
- Indícios observacionais citados: emissão de rádio de baixa frequência (Vedantham et al. 2020) e emissão persistente de Hα em anãs brancas magnéticas como GD 356 (Li et al. 1998).
- Bromley e Kenyon (2019): indução em corpos sólidos em torno de anãs brancas magnéticas gera dissipação e perda de energia orbital; não trataram de habitabilidade da superfície.
- Kislyakova et al. (2023): campos variáveis no tempo podem derreter em parte corpos rochosos do tamanho da Lua e gerar vulcanismo; também sem tratar da superfície habitável.
- Períodos de rotação observados: de horas a dias (Hermes et al. 2017).
- A condutividade interna conta: planetas ricos em metal, com núcleo de ferro derretido, conduzem muito; interiores secos de silicato, pouco; mundos com água ou oceano, intermediários. Comparação Io/Europa (p. 2); magnetômetro da Galileo indicou oceano condutor em Europa (Khurana et al. 1998; Zimmer et al. 2000).

### 2.1 Luz da anã branca (p. 2-3)
- Temperatura de equilíbrio: σT⁴ = (1−A)L⋆/16πa², com albedo de Bond terrestre A = 0,3.
- Sequências de resfriamento de Salaris et al. (2021), núcleo de carbono e oxigênio, até idade total de 15,95 bilhões de anos.
- Estrela adotada: 0,61 massa solar, atmosfera de hidrogênio, metalicidades da progenitora Z = 0,01 e 0,02 (curvas quase idênticas; a conclusão vale só para esse intervalo).

### 2.2 Indução unipolar (p. 3-6)
- Circuito de corrente contínua ligando planeta e estrela por "asas de Alfvén".
- Resistência total = planeta + pés magnéticos da estrela + tubo de fluxo (este desprezado: ≈1,2 × 10⁻⁸/f_tube Ω para a = 0,02 ua).
- Planeta em camadas: núcleo metálico (até ~0,6 do raio; ~10⁵ S/m), manto e crosta de silicato (0,399 do raio; ~10⁻⁴ S/m), oceano (0,001 do raio; 2 S/m, dentro da faixa 1-5 S/m), atmosfera (10⁻⁸ S/m).
- Atmosfera efetiva: 0,15 raio do planeta (cerca de 960 km para um planeta do tamanho da Terra), resistência ≈1,50 Ω. Ou seja, **quase toda a dissipação do lado do planeta ocorre na atmosfera**, não na rocha (p. 4-6). Os autores tratam espessura e condutividade como parâmetros efetivos, não propriedades estabelecidas.
- Resistência dos pés magnéticos da estrela: 0,3 Ω (valor de referência; "highly uncertain"). Teste de aumento com o resfriamento de 10⁴ K a 3.000 K por fatores de 1, 3, 10 e 100. A resistência constante é "an optimistic limiting case" (p. 4).
- Campo dipolar: B(a) = B₀(R⋆/a)³ (cai com o cubo da distância).
- Tensão induzida: ℰ = 2R_p·B(a)·a·|Ω_orb − Ω_spin|. Rotação sincronizada com a órbita: tensão zero, aquecimento zero (p. 5).
- Potência cresce com o quadrado do campo local e com o quadrado da diferença de velocidade angular (eq. 15, p. 6).
- f_dep, entre 0 e 1: fração do calor ôhmico que chega ao balanço da superfície. Os mapas usam 1: "This choice sets an upper limit on temperature and HZ changes" (p. 6).

### Tabela 1, sistema de referência (p. 5)
| Grandeza | Valor |
|---|---|
| Campo na superfície da estrela | 100 MG (100 milhões de gauss) |
| Período de rotação da estrela | 12 h |
| Raio da órbita | 0,02 ua |
| Raio e massa do planeta | 1 raio e 1 massa da Terra |
| Densidade do plasma | 1,00 × 10² cm⁻³ |
| Resistência do planeta | 1,50 Ω (atmosfera 1,49887; oceano 5,00 × 10⁻¹¹; manto 3,99 × 10⁻⁴; núcleo 6,00 × 10⁻¹³) |
| Resistência da estrela / total / crítica | 0,30 / 1,80 / 0,43 Ω |
| Velocidade orbital / relativa | 1,64 × 10⁵ / 2,71 × 10⁵ m/s |
| Velocidade de Alfvén (relativística) | 2,68 × 10⁸ m/s |
| Número de Mach magnético | 1,01 × 10⁻³ |
| Ida e volta de Alfvén / travessia | 22,3 s / 47,1 s (razão 0,47) |
| Densidade crítica | 1,84 × 10³ cm⁻³ |
| Tensão induzida | 9,53 × 10⁸ V |
| Potência ôhmica no planeta / total | 4,20 × 10¹⁷ / 5,04 × 10¹⁷ W |
| Limite máximo de Poynting | 4,19 × 10¹⁸ W |

### 2.3 Limites físicos (p. 6-7)
- Quatro exigências: movimento sub-Alfvénico; sinal de Alfvén de ida e volta mais rápido que a travessia de um diâmetro planetário; resistência total acima da crítica; potência abaixo do limite de Poynting.
- Sem a contribuição da atmosfera, a resistência cairia para cerca de 0,30 Ω, abaixo da crítica (0,433 Ω), e o circuito estável não se sustentaria. É preciso atmosfera com ≳0,133 Ω (p. 6-7). **A atmosfera resistiva é condição do modelo.**
- "The present table verifies the condition only for the fiducial system" (p. 7).

### 3. Habitabilidade com indução (p. 7-9)
- Limites: 273 K (externo) e 373 K (interno). "The 273–373 K interval is a thermal proxy, not a prediction of surface liquid water" (p. 7).
- No modelo de base, campo, rotação e resistências são constantes; a indução não depende da idade.
- Limite de Roche: 1,31 raio solar ≈ 6,1 × 10⁻³ ua, para estrela com raio ≈0,013 raio solar e densidade média ≈3,9 × 10⁵ g/cm³ e planeta com ≈5,5 g/cm³. Regiões nominais dentro disso não valem como órbitas viáveis.
- Aos ~10⁸ anos a luz domina e excede a faixa habitável em todo o domínio mostrado; entre 10⁹ e 10¹⁰ anos surgem as zonas externa (larga, evolução lenta) e interna (estreita, tardia) (p. 8).

### 4. Resultados (p. 9-10)
- Rotação (campo de 100 MG; 7,2, 9,6 e 14,4 h): estrela mais rápida leva o raio de sincronia para dentro e mantém regiões temperadas mais largas, com migração bem mais lenta da ZH. Período maior aproxima as zonas externa e interna.
- Campo (12 h; 30, 50 e 100 MG): campo mais forte sustenta condições temperadas em órbitas maiores; mais fraco, faixa mais próxima e estreita.
- Mapa em forma de asa (período de ~7 a 27,5 h, distância até 3 × 10⁻² ua, campo de 100 MG). Ramo esquerdo: órbitas próximas, onde a estrela precisa girar devagar o bastante para não superaquecer o planeta. Ramo direito: órbitas maiores, onde a estrela precisa girar depressa. Entre e fora dos ramos: calor demais ou de menos.
- Planetas que migram (partida em 0,011, 0,015 e 0,020 ua; 1 massa da Terra; órbita circular): o torque magnético empurra o planeta para fora quando a estrela gira mais depressa que a órbita (p. 10).

| Partida | Só luz | Com aquecimento, dentro do limite de validade | Extrapolando além do limite |
|---|---|---|---|
| 0,011 ua | 0,67 bilhão de anos | 2,98 | 7,15 |
| 0,015 ua | 0,63 | 2,63 | 6,85 |
| 0,020 ua | 0,56 | 1,64 | 5,97 |

(Rótulos do quadro interno da Figura 7, p. 11.) O texto resume: duração **2,9 a 4,4 vezes** a da luz sozinha (p. 10), com f_dep = 1 e resistência estelar constante.
- Lido no gráfico (aproximado): o limite de comunicação fica perto de 0,0245 ua, cruzado entre cerca de 2,5 e 5 bilhões de anos; os planetas terminam entre 0,033 e 0,035 ua.

### 5. Discussão (p. 10-12)
- Resistência dos pés magnéticos: aumento modesto (≲10 vezes) ainda permite intervalos de vários bilhões de anos; aumento maior reduz ou desloca bastante (p. 11).
- Efeito observável: de ~200 K para ~320 K no exemplo (limite superior). O excesso térmico poderia aumentar a profundidade do eclipse secundário no infravermelho médio, acessível ao JWST (p. 11).
- Altura de escala da atmosfera: de ≈5,8 para 9,3 km, expansão de 60%, para composição terrestre (μ ≈ 29); facilitaria a espectroscopia de transmissão (p. 11).
- Possível emissão de rádio de baixa frequência pela instabilidade maser de cíclotron de elétrons, alimentada pelo fluxo de Poynting, canal separado do calor no planeta (p. 11).
- Verificação tridimensional: resistência do planeta 0,4 da unidimensional (0,6 Ω); a potência seria ~1,6 vez a unidimensional. Resolvido com volumes finitos e a função spsolve do SciPy (p. 12).

### 6. Conclusões (p. 12)
Quatro pontos: fonte duradoura no limite de deposição eficiente; ZH externa migra mais devagar e pode surgir a interna; dependência forte de campo e rotação; mapa em asa, equilíbrio entre excesso perto e falta longe.

## 3. Citações possíveis (original)

1. "White dwarfs are known to host remnant planetary material, indicating that rocky objects can survive post-main-sequence evolution and migrate into very close orbits." (p. 1)
2. "By contrast, the role of white dwarf magnetism in planetary energy budgets has not yet been incorporated into habitability studies." (p. 1)
3. "Planets migrating into close orbits will inevitably cross strong magnetic fields." (p. 2)
4. "This choice sets an upper limit on temperature and HZ changes." (p. 6)
5. "The 273–373 K interval is a thermal proxy, not a prediction of surface liquid water" (p. 7; a frase continua com a exigência das condições físicas da seção 2.3)
6. "Only specific combinations of orbital radius and stellar spin rate yield induction heating of the appropriate magnitude to balance stellar cooling and maintain habitable surface temperatures over Gyr timescales." (p. 10)
7. "This demonstrates that magnetic induction heating can extend temperate windows around white dwarfs even when orbital migration is included." (p. 10)
8. "Consequently, the innermost temperature-based temperate regions may not correspond to surviving planets." (p. 12)
9. "Overall, our results suggest that magnetic unipolar induction may represent an important and previously overlooked mechanism capable of reshaping white dwarf HZs and sustaining temperate conditions long after stellar irradiation alone would become insufficient." (p. 12)
10. "Future work incorporating coupled interior evolution, three-dimensional planetary current transport, conductivity feedback, atmospheric escape, and more realistic magnetic topologies will further clarify the role of magnetic star–planet interactions in the long-term evolution of planetary habitability around compact stars." (p. 12)

São frases do artigo, não falas. Não há entrevista no post.

## 4. Ressalvas declaradas pela fonte

- f_dep = 1 é limite superior; o modelo não calcula quanto do calor da atmosfera chega à superfície (p. 5-6, 12).
- 273 a 373 K é critério térmico, não previsão de água (p. 7).
- Resistência estelar muito incerta; mantê-la constante é otimista (p. 4).
- Resistência planetária tratada em uma dimensão; o teste 3D muda a potência por um fator de ordem um (p. 12).
- Camadas com condutividade fixa: sem acoplar aquecimento a derretimento, mudança de condutividade, transporte ou escape atmosférico (p. 12).
- Zona mais interna pode não corresponder a planetas que sobrevivam às marés (p. 12).
- Campo só dipolar; há anãs brancas com campos multipolares. Planeta sem campo próprio (p. 12).
- Densidade do plasma e deslizamento do tubo de fluxo incertos; marés e interações entre planetas podem alterar a órbita (p. 12).
- O torque também atuaria sobre a rotação da estrela "em princípio" (p. 10), mas a rotação é mantida fixa.

## 5. Mapa de contexto

- FONTE, linhagem do mecanismo: Drell et al. (1965); Goldreich e Lynden-Bell (1969, Júpiter-Io); Neubauer (1980, 1998); Li et al. (1998, anãs brancas); Willes e Wu (2004); Laine et al. (2008); Lai (2012); Laine e Lin (2012).
- FONTE, habitabilidade em anãs brancas: Agol (2011); Barnes e Heller (2013); Loeb e Maoz (2013); Kozakis et al. (2018); Becker et al. (2023); Vanderburg et al. (2025).
- FONTE, novidade alegada: incluir o magnetismo no balanço de energia da superfície ao longo do resfriamento.
- FONTE, próximos passos: ver citação 10.
- CONTEXTO, consulta ao NASA Exoplanet Archive em 29/12/2026 (tabela pscomppars): 6.488 planetas confirmados. O "quase 4.900" do post está desatualizado.
- CONTEXTO, mesmo arquivo: WD 1856+534 b, gigante descoberto por trânsito (2020), órbita de 0,0204 ua, estrela de 0,518 massa solar e 4.710 K. Orbita quase à mesma distância adotada no sistema de referência (0,02 ua), mas é gigante, não rochoso, e nada aqui indica que sua estrela seja fortemente magnética.
- CONTEXTO, mesmo arquivo: KMT-2020-BLG-0414L b, 1,87 massa da Terra, a 2,07 ua (microlente): rochoso provável, mas cerca de cem vezes mais longe que o cenário do estudo. O sistema tem ainda KMT-2020-BLG-0414L c, de massa muito maior (8.581 massas da Terra). Também constam MOA-2010-BLG-477L b, WD 0806-661 b (2.500 ua), UCAC4 328-061594 b (19.000 ua) e PSR B1620-26 b, este em órbita de um par pulsar e anã branca. Recomendação: não dar um total de "planetas em anãs brancas".
- CONTEXTO, ESO (26/2/2024, eso2403): a anã branca magnética WD 0816-310 traz na superfície uma "cicatriz" de metais, resto de material planetário canalizado pelo campo para os polos. Observação com o VLT. Liga, num objeto real, magnetismo e restos de planetas.

## 6. Lacunas para o leitor leigo

- **Anã branca.** CONTEXTO: núcleo exposto de uma estrela de massa baixa ou média, como o Sol, depois que ela vira gigante vermelha e perde as camadas externas. Não faz mais fusão; brilha pelo calor guardado e esfria. Tem cerca de metade da massa do Sol num corpo do tamanho da Terra. FONTE: a do modelo tem 0,61 massa solar e 0,013 raio solar (cerca de 9 mil km de raio, conta da redação).
- **Zona habitável.** CONTEXTO: faixa de distâncias em que a temperatura permitiria água líquida na superfície. Não quer dizer que haja água, ar ou vida. FONTE: aqui, só 273 a 373 K.
- **Indução.** CONTEXTO: condutor que se move num campo magnético ganha tensão elétrica; é o princípio do gerador e do dínamo. FONTE: planeta é o condutor; o circuito se fecha pela estrela.
- **Dissipação ôhmica.** CONTEXTO: corrente que atravessa material resistente vira calor, como no chuveiro elétrico (efeito Joule). FONTE: no modelo, a resistência está quase toda na atmosfera do planeta.
- **Movimento relativo e sincronia.** CONTEXTO: o campo gira com a estrela; o que importa é a diferença entre essa rotação e a órbita. FONTE: se são iguais, não há corrente. Para 12 h de rotação, a órbita síncrona fica perto de 0,0105 ua (vale da Figura 4; a conta pela lei de Kepler confirma).
- **Gauss.** CONTEXTO: 10 mil gauss são 1 tesla. O campo na superfície da Terra é da ordem de 0,25 a 0,65 gauss; ressonância magnética hospitalar usa em geral 1,5 a 3 teslas. 100 milhões de gauss são 10 mil teslas.
- **Unidade astronômica.** CONTEXTO: distância média Terra-Sol, cerca de 150 milhões de km.
- **Io e Júpiter.** FONTE: o mecanismo nasceu para explicar o par. CONTEXTO: a corrente ligada a Io produz marcas luminosas nas auroras de Júpiter. O vulcanismo de Io é atribuído sobretudo ao calor de marés.
- **Limite de Roche.** CONTEXTO: distância abaixo da qual a maré da estrela despedaça um corpo mantido só pela própria gravidade.
- **Asas e velocidade de Alfvén.** CONTEXTO: perturbações correm pelas linhas do campo como ondas numa corda esticada. FONTE: a "conversa" planeta-estrela precisa ir e voltar antes que o planeta avance um diâmetro.
- **Eclipse secundário e altura de escala.** CONTEXTO: o primeiro é a perda de brilho quando o planeta passa atrás da estrela, que revela o calor do planeta; a segunda mede quão "inchada" é a atmosfera.

### Contas da redação (marcar como tal no texto)
- 0,02 ua = cerca de 3 milhões de km, quase 8 vezes a distância Terra-Lua. Órbita completa em cerca de 32 horas (pela velocidade da Tabela 1).
- 0,011 a 0,020 ua = 1,6 a 3 milhões de km. Limite de Roche = cerca de 910 mil km, 2,4 vezes a distância Terra-Lua.
- Campo que chega ao planeta a 0,02 ua: cerca de 2,8 gauss, algumas vezes o da superfície da Terra. O valor enorme está na estrela, não no planeta.
- Calor no sistema de referência: 4,20 × 10¹⁷ W sobre todo o planeta, cerca de 820 W/m². Sozinho, equivale a cerca de 347 K (74 °C).
- Corrente do circuito: cerca de 530 milhões de ampères (9,53 × 10⁸ V / 1,80 Ω).
- Comparação: a humanidade consome da ordem de 2 × 10¹³ W de energia primária; a potência no planeta é umas 20 mil vezes maior.
- Vista de 0,02 ua, a anã branca teria cerca de 0,35 grau, uns dois terços do diâmetro aparente do Sol na Terra.

## 7. Analogias e cenas de abertura

Analogias:
1. Chuveiro elétrico: corrente, resistência, calor. No modelo, a "resistência" é o ar do planeta.
2. Dínamo de bicicleta: só gera eletricidade quando uma parte se move em relação à outra; planeta sincronizado é a roda parada.
3. Fogão de indução: o calor surge no metal da panela pelas correntes, não por radiação quente. (Limite: no fogão o campo varia no tempo; aqui o planeta se move num campo suposto estático.)

Cenas:
1. O céu de um planeta rochoso a 3 milhões de km de uma brasa estelar do tamanho de um mundo, que se apaga, enquanto o ar continua morno por causa de uma corrente invisível.
2. O futuro do Sol: em bilhões de anos ele próprio será uma anã branca; o que esquentaria um mundo que restasse perto dela? (Não afirmar que terá campo forte.)
3. Júpiter e Io: um circuito elétrico real no Sistema Solar, ponto de partida da conta feita para estrelas mortas.

## 8. Inventário visual

As legendas originais integrais estão em figuras.json. Oito figuras no artigo, todas extraídas, e uma do post.

| Arquivo | Original | Página | Conteúdo |
|---|---|---|---|
| fig01 | Figure 1 | 3 | Fluxograma do cálculo |
| fig02 | Figure 2 | 3 | Queda da luminosidade da anã branca |
| fig03 | Figure 3 | 8 | Quatro mapas de temperatura: só luz; 30, 50 e 100 MG |
| fig04 | Figure 4 | 8 | Fluxo da luz e da indução contra distância |
| fig05 | Figure 5 | 9 | Efeito da rotação (a) e do campo (b) |
| fig06 | Figure 6 | 10 | Mapa em asa: distância e rotação |
| fig07 | Figure 7 | 11 | Planetas que migram: temperatura, órbita e durações |
| fig08 | Figure 8 | 11 | Teste da resistência da estrela |
| fig09 | Post do Universe Today | — | Ilustração do ESO/L. Calçada |

## 9. Alertas e dúvidas de apuração

1. **Duração e idade do Universo.** Mapas chegam a mais de 14 bilhões de anos e a sequência vai a 15,95 bilhões; o Universo tem cerca de 13,8 bilhões (CONTEXTO). São extrapolações do modelo.
2. **Órbita fixa contra órbita que migra.** Os mapas das Figuras 3, 5, 6 e 8 mantêm o planeta parado na distância. Quando a migração entra, a fase temperada dentro da validade do modelo é de 1,64 a 2,98 bilhões de anos. Prefira esses números, e não use 5,97 a 7,15 sem dizer que são extrapolação.
3. **A fase temperada muda de época.** Com indução, ela começa mais tarde, porque antes o planeta é quente demais; não é só um prolongamento (Figura 7).
4. **Tensão interna.** A conclusão diz ter verificado que "the systems considered in this work" ficam no regime válido (p. 12), mas a p. 7 diz que a tabela só verifica o sistema de referência, e as Figuras 6 e 7 mostram trechos fora do limite. Não repetir a frase da conclusão sem isso.
5. **Aritmética.** O texto dá ~320 K para 200 K somados a um fluxo de 300 K; a fórmula dá cerca de 314 K. Citar como "cerca de 320 K, segundo o artigo". Já 2,98/0,67 dá 4,45, e o artigo escreve 4,4.
6. **Legenda da Figura 7.** Fala em eixo direito no painel inferior, mas o eixo está à esquerda. A Tabela 1 traz "100.00 1", aparente erro tipográfico de 100 MG.
7. **Onde o calor surge.** No modelo, quase todo na atmosfera. Evite dizer que a rocha é aquecida por dentro; use "correntes elétricas no planeta, sobretudo na atmosfera".
8. **Campo de 100 MG é caso de campo alto** ("high-field benchmark", p. 7), não anã branca típica. A faixa observada vai de 0,1 milhão a 1 bilhão de gauss, e só 10% a 20% têm campo detectável.
9. **Io.** O artigo associa correntes e "extreme volcanism" (p. 2); o vulcanismo de Io é atribuído sobretudo às marés (CONTEXTO).
10. **Erros do post.** "Aquecimento por radiação" do campo (são correntes elétricas); "quase 4.900" exoplanetas (6.488 em 29/12/2026); a explicação da fase gigante; "formada pela fusão de carbono e oxigênio" (carbono e oxigênio são o produto da fusão do hélio). O post resume o "ponto ideal" como planeta próximo e estrela lenta, mas o artigo mostra dois ramos, e o outro é de estrela rápida com planeta mais distante.
11. **Ilustração do post.** A página de origem no ESO não foi localizada na busca do acervo; vale o crédito do post (ESO/L. Calçada). Só há a versão de 750 por 750 pixels.

## 9. Imagens acrescentadas

| Arquivo | Origem | Licença | Rende mais ao lado de |
|---|---|---|---|
| fig10 | ESO, eso2403a (26/2/2024), https://www.eso.org/public/images/eso2403a/ | CC BY 4.0 | Magnetismo das anãs brancas e restos de planetas: um objeto real em que os dois se encontram |
| fig11 | ESO, eso2613a (27/10/2026), https://www.eso.org/public/images/eso2613a/ | CC BY 4.0 | Sobrevivência de corpos rochosos à morte da estrela e órbitas próximas |

- As duas são ilustrações. Nenhum dos dois sistemas foi analisado no artigo, e nenhum é exemplo observado do aquecimento por indução.
- fig09 (ilustração do post, 750 por 750 pixels) serve à explicação do campo magnético. A página de origem no ESO não foi localizada: a identificação como anã branca é do Universe Today, não confirmada no ESO, e a legenda diz isso.
