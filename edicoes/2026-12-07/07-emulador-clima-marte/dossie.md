# Dossiê — Mars 2.0: um emulador de clima marciano posto à prova no passado e no presente

Fonte principal: Karpenko, K., Kashinath, K., Kurth, T., & Head, J. W., III (2026). "Evaluating Mars 2.0 Across Past and Present Climates: Interpolation, Extrapolation, and Reanalysis". Aceito no NeurIPS 2026 Workshop on Sim2Science: ML with Imperfect Scientific Models. arXiv:2612.00007v1 [cs.LG]. DOI do arXiv: 10.48550/arXiv.2612.00007. PDF de 15 páginas (páginas 1 a 5: texto; 6 a 8: referências; 9 a 15: lista de verificação da NeurIPS). 2 figuras e 1 tabela.

Fonte da pauta: post do Astrobiology.com de 7 de dezembro de 2026 (autor do blog: Keith Cowing), que reproduz o resumo do arXiv, os comentários ("Accepted at NeurIPS 2026 Workshop on Sim2Science: ML with Imperfect Scientific Models. 2 figures, 1 table"), as áreas (cs.LG; astro-ph.EP; astro-ph.IM; physics.ao-ph) e o histórico ("[v1] Wed, 14 Oct 2026 16:57:33 UTC (1,290 KB)"). Etiquetas do post: AI, Deep Learning, Generic Planetary Climate Model, Mars, Mars 2.0, OpenMARS. A imagem de destaque do post (1280 × 719 px) é cópia reduzida da Figure 2 do artigo, com a legenda original dela.

Convenção deste dossiê: os números estão copiados como no artigo (ponto decimal, símbolos originais). Na matéria, use vírgula decimal (29,25°, 33,7 milhões, 0,4°).

---

## 1. Fato central em uma frase

Num trabalho aceito no workshop Sim2Science da conferência NeurIPS 2026 e disponível no arXiv (versão 1 datada de 14 de outubro de 2026), Kartik Karpenko (Los Altos High School, Califórnia), Karthik Kashinath e Thorsten Kurth (NVIDIA) e James W. Head III (Brown University) testaram o Mars 2.0, uma rede neural de aprendizado profundo (U-Net em malha HEALPix, 33.7 M de parâmetros) treinada para imitar o Generic Planetary Climate Model numa configuração de Marte primitivo, em quatro situações — dentro do domínio de treino, interpolação para uma obliquidade não vista, extrapolação além da faixa de treino e transferência para o Marte atual com ajuste fino na reanálise OpenMARS — e mostraram que o emulador erra pouco mais que a própria variabilidade interna do modelo físico, tem como principal falha fora do treino um amortecimento de 6–9% do ciclo sazonal da temperatura da superfície, simula um ano marciano em 27 segundos (cerca de 1070 vezes mais rápido que o modelo físico) e, ajustado com dados equivalentes a 8% do pré-treino, reproduz por quase seis anos marcianos o ciclo anual da temperatura da superfície do Marte atual com 1% de erro na amplitude e 0.4° na fase; isso importa porque decidir se o Marte de 3,7 bilhões de anos atrás era "quente e úmido" ou "frio e gelado" exige varrer um espaço enorme de parâmetros que os modelos físicos, lentos demais, não conseguem cobrir.

Atenção: o emulador não descobre nada sobre o clima real do Marte antigo. Ele testa se uma rede treinada em simulações generaliza para outras simulações (e, no caso atual, para dados assimilados de observações). Os próprios autores escrevem que a análise se limita a estados climáticos simulados (p. 5).

---

## 2. Inventário de dados (na ordem do artigo)

### Cabeçalho e metadados (p. 1)

- Título: "Evaluating Mars 2.0 Across Past and Present Climates: Interpolation, Extrapolation, and Reanalysis" (p. 1).
- Autores e afiliações (p. 1): Kartik Karpenko (1: Los Altos High School, Los Altos, CA, USA); Karthik Kashinath (2: NVIDIA Corporation, Santa Clara, CA, USA); Thorsten Kurth (2: NVIDIA Corporation, Santa Clara, CA, USA); James W. Head III (3: Brown University, Providence, RI, USA). O PDF não informa série escolar, idade, cargo nem autor correspondente.
- Carimbo lateral (p. 1): "arXiv:2612.00007v1 [cs.LG] 14 Oct 2026".
- Rodapé da p. 1: "40th Conference on Neural Information Processing Systems (NeurIPS 2026). Workshop: Sim2Science: ML with Imperfect Scientific Models."
- Licença da versão do arXiv (página abs): licença não exclusiva de distribuição do arXiv, http://arxiv.org/licenses/nonexclusive-distrib/1.0/ (não é Creative Commons).
- Metadado do PDF (campo Author): "Kartik Karpenko; Karthik Kashinath; Thorsten Kurth; James W. Head III au2" — o "au2" é resíduo técnico do arquivo, não faz parte do nome.

### Resumo (p. 1)

- Emuladores de aprendizado profundo de atmosferas planetárias costumam ser avaliados em condições parecidas com as do treino; a generalização para outros regimes climáticos é "largely untested" (p. 1).
- Marte primitivo é bom caso de teste: a obliquidade variou "by tens of degrees" e produziu regimes climáticos distintos, reproduzíveis com um modelo climático global (p. 1).
- Mars 2.0 = "a HEALPix U-Net surrogate of the Generic Planetary Climate Model in an early-Mars configuration" (p. 1).
- Quatro casos de teste: in-domain; interpolação para uma obliquidade retida; extrapolação além da faixa de treino; transferência para o Marte atual por ajuste fino (fine-tuning) na reanálise OpenMARS (p. 1).
- Dentro do domínio, o erro do rollout autorregressivo é comparável ao nível de variabilidade interna do próprio GCM (p. 1).
- Generaliza bem ao interpolar e extrapolar; o amortecimento sazonal da temperatura da superfície ("surface-temperature seasonal damping") é o principal erro fora da distribuição (p. 1).
- Ajuste fino com reanálise equivalente a 8% dos dados de pré-treino produz rollouts estáveis por quase seis anos marcianos de teste e reproduz o ciclo anual da temperatura da superfície com 1% na amplitude e 0.4° na fase (p. 1).

### 1. Introdução (p. 1–2)

- Marte preserva "thousands of dried-up valley networks and lakes", talvez a evidência mais robusta de um clima profundamente diferente no Noachiano Tardio–Hesperiano Inicial, cerca de 3.7 Ga (bilhões de anos atrás) [1, 2] (p. 1).
- Se o clima era predominantemente "warm and wet" ou "cold and icy" continua em aberto [3], em parte porque os dois cenários extremos produzem redes de vales quase idênticas [4] (p. 1).
- Discriminar os cenários exige explorar um grande espaço de parâmetros: pressões atmosféricas, composições de gases de efeito estufa e parâmetros orbitais, dos quais o mais influente é a obliquidade (p. 1).
- A obliquidade varia numa escala de tempo de Milankovitch de 10^5 anos terrestres, com amplitudes de 10–20° [5], e influencia fortemente o ciclo sazonal e a distribuição do gelo de superfície [6, 7] (p. 1).
- GCMs tridimensionais de Marte primitivo modelam esses efeitos [8, 9], mas são caros demais para varreduras amplas de parâmetros (p. 1).
- Modelos autorregressivos treinados em reanálise terrestre rivalizam com a previsão numérica do tempo em médio prazo [10–13]; modelos recentes fazem rollouts estáveis de escala climática com custo computacional ordens de grandeza menor [14–17] (p. 1).
- A U-Net HEALPix de Karlbauer et al. [18] é computacionalmente eficiente, parte da arquitetura em esfera cúbica (cubed sphere) de Weyn et al. [19], usa a malha HEALPix de áreas iguais [20] e faz rollouts de um ano estáveis e fisicamente realistas; a arquitetura foi aplicada recentemente ao Marte atual [21] (p. 1).
- Na Terra é difícil testar emuladores em climas muito diferentes porque esses climas estão no futuro ou num passado mal observado [22] (p. 1).
- Em Marte primitivo dá para rodar o mesmo GCM em várias obliquidades ("axial tilts of the planet") e testar interpolação e extrapolação sob forçamento orbital variável; o emulador também é validado contra reanálise do Marte atual, "a substantially different climate regime" (p. 2).
- O nome: "We call our emulator Mars 2.0, in homage to NVIDIA's Earth-2 [23]" (p. 2). Não há menção a um "Mars 1.0" em nenhuma parte do PDF.
- Contribuições declaradas (p. 2): protocolo de avaliação consistente em quatro casos (Seção 3); resultados de interpolação e extrapolação em cinco obliquidades e identificação do amortecimento sazonal da temperatura da superfície como principal erro fora da distribuição (Seção 4.1); estudo de transferência para o Marte atual mostrando que rollouts plurianuais estáveis e precisos exigem pouco dado de ajuste fino (Seção 4.2).

### 2. Mars 2.0 (p. 2)

Simulador e dados:
- Dados de treino gerados com o Generic Planetary Climate Model em configuração de Marte primitivo [8, 9, 24, 25] (p. 2).
- Atmosfera de CO2 de 1 bar; Sol jovem fraco com luminosidade de 75% do valor atual; grade de 32 × 32 longitude–latitude com 15 níveis híbridos (p. 2).
- Cinco obliquidades: {25, 29.25, 33.5, 37.75, 42}°, cada uma por 22 anos marcianos, com os demais parâmetros orbitais, propriedades de superfície e opções de física fixos (p. 2). Escolhidas para cobrir a faixa de obliquidades relevante para Marte primitivo (p. 2).
- Divisão dos 22 anos: 5 anos de aquecimento (spin-up), 10 de treino, 1 de validação, 6 de teste (p. 2).
- O emulador usa treino e validação só em 25° e 33.5°; as outras três obliquidades ficam retidas para teste (p. 2).
- Simulação gêmea: em cada obliquidade, uma gêmea se ramifica do fim do ano 15 com estado atmosférico perturbado; após um ano de descorrelação, os seis anos restantes formam a realização de referência (p. 2).
- Todos os campos espaciais gravados a cada quarto de sol (p. 2).

Estado e forçamento:
- Dez canais prognósticos: vento zonal u, vento meridional v e temperatura T, cada um em três níveis sigma (σ ≈ 1.00, 0.94 e 0.31: perto da superfície, atmosfera baixa e média), mais a temperatura da superfície Tsurf (p. 2).
- Dois forçamentos: radiação solar incidente (variável no tempo) e topografia (estática) (p. 2).
- O efeito da obliquidade entra implicitamente no campo de radiação solar incidente (p. 2).

Arquitetura:
- Arquitetura DLWP-HEALPix de Karlbauer et al. [18], implementada no código NVIDIA PhysicsNeMo [26] (p. 2).
- U-Net [27] em malha HEALPix com Nside = 16 (3072 pixels de áreas iguais), preenchimento ciente das faces ("face-aware padding"), disposição invertida de canais (256, 128, 64) com dilatações (1, 2, 4), blocos residuais estilo ConvNeXt [28] e ativações GELU limitadas ("capped") [29] (p. 2).
- Prevê resíduos normalizados, não campos completos; 33.7 M de parâmetros (p. 2).

Treinamento:
- Passos de seis horas marcianas (p. 2).
- Perda: erro quadrático médio, níveis atmosféricos ponderados pela massa, peso igual para os passos do rollout (p. 2).
- 150 épocas, otimizador AdamW, precisão bf16, lote de 8 (p. 2).
- Currículo multipasso: dois passos futuros nas primeiras 55 épocas; depois, mais um passo a cada duas épocas até doze passos futuros, mantidos até o fim; segue o currículo de emuladores terrestres [12, 13] (p. 2).
- Taxa de aprendizado: aquecimento de 10^−7 a 10^−3 em cinco épocas; quedas para 2 × 10^−4, 4 × 10^−5 e 8 × 10^−6 nas épocas 55, 116 e 136 (p. 2).
- Média dos pesos de cinco checkpoints das épocas 72–84; depois, ajuste fino do modelo médio por mais dez épocas com ruído gaussiano somado às entradas prognósticas a 20× o RMSE de um passo de cada canal, para melhorar a estabilidade expondo o modelo a perturbações parecidas com as do rollout (p. 2).
- Procedimento repetido para três sementes aleatórias (p. 2).
- Transferência: um dos três modelos pré-treinados é ajustado na OpenMARS [30] com doze passos futuros fixos e o mesmo cronograma de taxa de aprendizado pós-rampa (p. 2).

### 3. Protocolo de avaliação (p. 3)

- Quatro casos: in-domain em anos de teste do GCM nas obliquidades de treino {25, 33.5}°; interpolação em 29.25°; extrapolação em 37.75° e 42°; transferência para o Marte atual em anos retidos da reanálise OpenMARS (p. 3).
- Em cada caso: 12 condições iniciais distribuídas uniformemente no primeiro ano de teste, rodadas de forma autorregressiva e comparadas à "verdade" (p. 3).
- Nível de referência: duas simulações do GCM com estados iniciais ligeiramente diferentes divergem no tempo do dia a dia, mas mantêm o mesmo clima; essa variabilidade interna define o erro razoável a exigir do emulador (p. 3).
- Equação (1): Rm(q) = m(Mq, Gq) / m(Gq, G′q), com q = obliquidade, Gq = rodada de teste do GCM, G′q = gêmea, Mq = rollout do Mars 2.0; R≈1 significa que o emulador difere do GCM tanto quanto a realização perturbada do GCM (p. 3). Comparação parecida é usada em emuladores climáticos terrestres [15] (p. 3).
- O denominador é calculado separadamente em cada obliquidade (p. 3).
- Não há gêmea para o Marte atual; R não é definido na transferência, cujas métricas são relatadas sem normalização (p. 3).
- Métricas: crescimento do erro com o tempo de antecedência [11, 12]; ciclo sazonal e espectro de potência temporal [15, 17]; estabilidade de longo prazo [14, 17] (p. 3).
- Crescimento do erro = área sob a curva (AUC) do RMSE padronizado contra o tempo de antecedência, somada nos dez canais e integrada até cinco anos marcianos (p. 3).
- Ciclo sazonal = erros de amplitude e fase do harmônico anual da Tsurf média global (p. 3).
- Distância espectral = média do valor absoluto do log10 da razão de potências entre emulador e verdade, entre 0.3 e 6 ciclos por ano marciano; calculada por canal e promediada nos dez canais antes da normalização (p. 3).
- Estabilidade = fração de rollouts que chegam ao fim do registro; rollout encerrado quando o RMSE de qualquer canal passa de 5σ (σ por canal, dos dados de treino) por três passos seguidos, ou se o estado fica não finito (p. 3).
- AUC e distância espectral normalizadas pela gêmea: RAUC e Rspec (p. 3).
- Erros de amplitude e fase da Tsurf relatados diretamente, em porcentagem com sinal e graus de longitude solar (p. 3).
- Marte primitivo: métricas de precisão em cinco anos marcianos, só nos rollouts estáveis; estabilidade relatada à parte (p. 3). Marte atual: métricas só onde há dados da OpenMARS (p. 3).
- Lacunas de observação: os anos de teste da OpenMARS, MY27–32, têm duas lacunas: 720 sóis entre o fim do registro do Thermal Emission Spectrometer e o início do registro do Mars Climate Sounder, e 180 sóis numa conjunção solar (p. 3).
- Cada rollout atravessa as duas lacunas recebendo radiação solar sintetizada como forçamento; não se calculam métricas nas lacunas; quando o registro volta, confere-se se o rollout está dentro de 5σ da verdade, ou ele é encerrado (p. 3).

### 4.1 Obliquidade: dentro do domínio, interpolação, extrapolação (p. 3–4; Tabela 1, p. 4)

- In-domain, o erro do Mars 2.0 é comparável à variabilidade interna do GCM: RAUC 0.99–1.03 em 25° e 1.06–1.10 em 33.5°; Rspec 1.10–1.35 (p. 3).
- Interpolação (29.25°): RAUC sobe para 1.22–1.27; Rspec fica na faixa in-domain; erro de amplitude da Tsurf de +2 a +5%, a poucos pontos percentuais dos +1 a +3% in-domain (p. 3).
- Extrapolação: RAUC chega a "only 1.27–1.31" em 42°; a amplitude anual da Tsurf é amortecida em 6–9% em 37.75° e 42° (p. 3).
- O amortecimento é "the clearest sign of extrapolation error": tem o mesmo sinal em todas as sementes e rollouts estáveis e é cerca de uma ordem de grandeza maior que a referência gêmea de 0.7% (p. 3).
- Rspec piora com a extrapolação: de 1.10–1.35 in-domain para 1.58–1.82 em 42° (p. 3).
- Erro de fase da Tsurf dentro de 3° de longitude solar nas cinco obliquidades (p. 4).
- Estabilidade: 174 de 180 rollouts (cinco obliquidades × três sementes) estáveis até o fim do registro de teste de seis anos (p. 4).

Tabela 1 (p. 4) — "Results at each obliquity, from 12 rollout starts per seed for three seeds" — faixa das medianas por semente em cinco anos marcianos, só rollouts estáveis:

| obliquidade | caso | estáveis | RAUC | Rspec | erro de amplitude da Tsurf (%) |
|---|---|---|---|---|---|
| 25° | in-domain | 36/36 | 0.99–1.03 | 1.10–1.28 | +1 to +3 |
| 33.5° | in-domain | 35/36 | 1.06–1.10 | 1.25–1.35 | +1 to +3 |
| 29.25° | interpolation | 35/36 | 1.22–1.27 | 1.14–1.29 | +2 to +5 |
| 37.75° | extrapolation | 36/36 | 1.24–1.27 | 1.45–1.54 | −8 to −6 |
| 42° | extrapolation | 32/36 | 1.27–1.31 | 1.58–1.82 | −9 to −7 |

Conferências de consistência (feitas pela redação): 36 + 35 + 35 + 36 + 32 = 174 de 5 × 36 = 180, como diz o texto; a faixa Rspec in-domain do texto (1.10–1.35) é a união das linhas de 25° e 33.5°; o amortecimento "6–9%" do texto corresponde às colunas −8 a −6 e −9 a −7. Não há contradição entre texto e tabela.

Figure 1 (p. 4), leitura do gráfico (valores lidos no eixo, aproximados, não estão no texto): a Tsurf média global do Marte primitivo oscila entre cerca de 226 K e 236 K (faixa remedida na checagem, com todas as colunas; a primeira leitura, de 228 a 235 K, cobria só as da esquerda); o vento zonal médio junto ao solo, entre cerca de −0.5 e 1.3 m/s.

### 4.2 Transferência para o Marte atual (p. 4–5)

- Diferenças entre o Marte atual e o primitivo (o clima de treino): pressão de superfície (cerca de 6 mbar contra 1 bar), excentricidade orbital (0.093 contra a configuração circular do Marte primitivo) e estrutura térmica guiada pela poeira (p. 4).
- A OpenMARS é reamostrada no formato de treino, casando níveis verticais por σ = p/ps; a radiação solar incidente é calculada a partir dos elementos orbitais de Marte; as estatísticas de normalização são recalculadas nos subconjuntos de dados atuais usados no treino (p. 4).
- Ajuste fino em MY24–25: 1.68 ano marciano, 4505 amostras de quarto de sol, 8% dos dados de pré-treino do Marte primitivo; e em cinco subconjuntos menores, cada um com metade do anterior, até 141 amostras (0.05 ano marciano, 0.26%) (p. 4).
- Um modelo por subconjunto; MY26 para validação; MY27–32 para teste; o modelo pré-treinado sem ajuste também é avaliado (p. 4).
- Com 0.05 ano marciano (0.26%), a maioria dos rollouts deriva durante a lacuna de 720 sóis e é encerrada quando as observações voltam (p. 4).
- Com 0.11 ano marciano (0.53%) ou mais, todos os rollouts ficam estáveis até o fim do registro de teste de 5.97 anos, com uma exceção: o modelo de 0.21 ano, que desenvolve grande diferença entre perda de treino e de validação, sinal de sobreajuste (overfitting) (p. 4).
- Com estabilidade garantida, a precisão continua melhorando com mais dados; o erro de validação cai e se estabiliza além de cerca de 0.4 ano marciano, com saturação parecida nos anos retidos (p. 4).
- Amplitude anual da Tsurf: 0.36 do valor da OpenMARS com 0.11 ano marciano; 0.90 com 0.42 (p. 4).
- Com 1.68 ano marciano: ciclo anual da Tsurf da OpenMARS reproduzido com 1% na amplitude e 0.4° na fase; distância espectral cai de 0.71 (sem ajuste) para 0.34 num trecho de teste sem tempestade (p. 4).
- Os rollouts ajustados repetem um ano climatológico "essentially identical", porque a única entrada que varia de ano para ano é a radiação solar, que quase não muda (p. 5).
- A variabilidade interanual do Marte atual é guiada pela poeira [31], e o modelo não representa poeira atmosférica; a tempestade global de poeira de MY28 passa "missed entirely" (Figure 2) (p. 5).
- Distância espectral: 0.33–0.36 em anos sem tempestade global; 0.46–0.50 no trecho com uma (p. 5).
- As maiores discrepâncias em u coincidem com períodos empoeirados; o erro da Tsurf é um viés menor, quase constante, presente em todos os anos (p. 5).
- O modelo preenche as duas lacunas "in a visually plausible way" e retoma perto do nível certo e na mesma inclinação sazonal das observações seguintes (p. 5).

Figure 2 (p. 5), leitura do gráfico (aproximada, não está no texto): a Tsurf média global da OpenMARS oscila entre cerca de 196 K e 214 K; o viés tracejado da Tsurf fica levemente negativo, perto de −1 K (o texto só diz "smaller, nearly constant bias"); a primeira lacuna vai de cerca de 0.28 a 1.35 ano desde o início do rollout e a segunda de cerca de 2.78 a 3.05; a anotação "MY28 global dust storm" aponta um pico de u perto de 1.7 ano.

### 4.3 Desempenho de treino e inferência (p. 5)

- Treino do Marte primitivo: ∼30 horas de relógio em quatro GPUs A100 de 40 GB; ajuste fino: ∼1–4 horas (p. 5).
- Mars 2.0 simula um ano marciano em 27 segundos numa única GPU A100, contra ∼8 horas num núcleo de CPU AMD EPYC para o GCM: aceleração de ∼1070× em tempo de relógio (p. 5). Conferência: 8 h = 28 800 s; 28 800 / 27 ≈ 1067, coerente com ∼1070×. Observação da redação: a comparação é entre uma GPU inteira e um único núcleo de CPU.

### 5. Conclusões e trabalhos futuros (p. 5)

- Bom desempenho nos quatro casos: in-domain, erro comparável ao que separa duas realizações do GCM; estável e com erro "modestly higher" ao interpolar ou extrapolar a obliquidade; após ajuste fino com 8% dos dados de pré-treino, ciclo anual da Tsurf com 1% na amplitude e 0.4° na fase em quase seis anos retidos (p. 5).
- Os autores concluem que o Mars 2.0 é eficiente em dados ("data-efficient"), pois precisa de pouco dado de ajuste para se adaptar a um regime climático muito diferente (p. 5).
- Limitações e futuro: ver seções 4 e 5 abaixo. Trabalhos futuros: emular Marte primitivo ao longo de um ciclo completo de obliquidade, cerca de 120 mil anos terrestres [5], com forçamento orbital variando continuamente; tornar o Mars 2.0 probabilístico com conjuntos (ensembles) de previsões; a generalização para outras composições atmosféricas pode ser mais difícil, porque gases como H2 alteram a física radiativa [35–37]; estender o emulador a essas condições pode ajudar a restringir os mecanismos de aquecimento que permitiram água líquida transitória em Marte primitivo (p. 5).

### Agradecimentos (p. 6)

- Recursos do National Energy Research Scientific Computing Center (NERSC), instalação do Departamento de Energia dos EUA, prêmio NERSC ASCR-ERCAP0036719 (p. 6).

### Lista de verificação da NeurIPS (p. 9–15) — dados úteis

- Afirmações limitadas a uma configuração de GCM de Marte primitivo, com a obliquidade variada nos casos testados, e à transferência para a reanálise OpenMARS (item 1, p. 9).
- Código de treino e avaliação não divulgado com a submissão (item 5, p. 11: resposta [No]).
- Sem intervalos de confiança formais nem testes de significância para todos os experimentos; resultados dão faixas entre três sementes e contagens de estabilidade (item 7, p. 11: resposta [No]).
- Recursos computacionais: relata tempos e hardware, mas não pico de memória, armazenamento nem o total de computação do projeto (item 8, p. 12: resposta [No]).
- Licenças dos insumos (item 12, p. 13): Generic Planetary Climate Model sob CeCILL v2; bases padrão OpenMARS MY24–32 sob CC BY-NC-ND 4.0; implementação DLWP-HEALPix no NVIDIA PhysicsNeMo sob Apache-2.0.
- Nenhum novo ativo (modelo, dados) divulgado (item 13, p. 14).
- Nenhum uso de LLM como componente do método (item 16, p. 15).

---

## 3. Citações possíveis (no original, com página)

Todas são frases do texto assinado pelos quatro autores; atribua aos autores ou "ao artigo", nunca a um deles em particular, e nunca como entrevista.

1. "Deep-learning emulators of planetary atmospheres are usually evaluated under conditions similar to those used for training, but their generalization to different climate regimes is largely untested." (p. 1)
2. "Early Mars provides a useful test case, as its obliquity varied by tens of degrees and produced distinct climate regimes that can be reproduced with a global climate model." (p. 1)
3. "Mars preserves thousands of dried-up valley networks and lakes, serving as perhaps the most robust evidence for a profoundly different climate in the Late Noachian–Early Hesperian, roughly 3.7 Ga" (p. 1)
4. "Whether that climate was predominantly 'warm and wet' or 'cold and icy' remains open" (p. 1)
5. "[Three-dimensional global climate models (GCMs) of early Mars] are too computationally intensive to use for broad parameter sweeps." (p. 1)
6. "On Earth, such tests are difficult because substantially different climates lie primarily in the future or the poorly observed past." (p. 1)
7. "We call our emulator Mars 2.0, in homage to NVIDIA's Earth-2" (p. 2)
8. "Two GCM simulations initialized from slightly different atmospheric states will diverge in their day-to-day weather but will retain the same climate." (p. 3)
9. "That damping is the clearest sign of extrapolation error." (p. 3)
10. "Interannual variability on present-day Mars is dust-driven, and our model does not represent atmospheric dust." (p. 5)
11. "Therefore, the MY28 global dust storm is missed entirely" (p. 5)
12. "The model also fills both gaps in a visually plausible way" (p. 5)
13. "Mars 2.0 simulates one Martian year in 27 seconds on a single A100 GPU" (p. 5)
14. "These results show that Mars 2.0 is data-efficient, as it requires little fine-tuning data to adapt to a very different climate regime." (p. 5)
15. "Because the actual atmosphere of early Mars is unknown, our analysis is limited to assessing generalization across simulated climate states." (p. 5)
16. "prognostic dust-storm simulation is challenging even in physics-based Mars GCMs" (p. 5)
17. "Generalization across different atmospheric compositions may be harder still, because gases such as H2 alter the radiative physics" (p. 5)
18. "Extending the emulator to these conditions could help constrain the warming mechanisms that enabled transient liquid water on early Mars." (p. 5)

---

## 4. Ressalvas e limitações declaradas pela própria fonte

- O clima real de Marte primitivo é desconhecido; a análise só avalia a generalização entre estados climáticos simulados (p. 5; lista de verificação, item 2, p. 9).
- As afirmações se limitam a uma única configuração de GCM de Marte primitivo, em que só a obliquidade varia; os demais parâmetros orbitais, propriedades de superfície e opções de física ficam fixos (p. 2; item 1, p. 9).
- Sem poeira como entrada explícita, o modelo não representa o forçamento das tempestades de poeira, o que limita a captura da variabilidade interanual e das tempestades globais (p. 5); os rollouts do Marte atual repetem um ano climatológico essencialmente idêntico e perdem por completo a tempestade global de MY28 (p. 5).
- Simular tempestades de poeira de forma prognóstica é difícil até em GCMs físicos de Marte, sobretudo a ocorrência e a evolução das tempestades globais [32–34] (p. 5).
- As simulações de Marte primitivo não têm poeira, então essa limitação não as afeta (p. 5).
- O principal erro fora da distribuição é o amortecimento de 6–9% do ciclo sazonal da Tsurf em 37.75° e 42°, sistemático (mesmo sinal em todas as sementes) e cerca de dez vezes maior que a referência gêmea de 0.7% (p. 3).
- A interpolação também aumenta o erro (RAUC 1.22–1.27) (p. 3); a estabilidade é menor em 42° (32/36) (p. 4).
- As métricas de precisão são calculadas só nos rollouts estáveis (p. 3; Tabela 1, p. 4).
- Para o Marte atual não há gêmea; R não é definido e as métricas não são normalizadas (p. 3).
- Com 0.05 ano marciano de ajuste, a maioria dos rollouts deriva; o modelo de 0.21 ano sofre sobreajuste (p. 4).
- A generalização para outras composições atmosféricas (por exemplo, com H2) pode ser mais difícil (p. 5).
- O modelo ainda é determinístico; a versão probabilística é trabalho futuro (p. 5).
- Sem intervalos de confiança formais; código de treino e avaliação não divulgado; relato incompleto de recursos computacionais (itens 5, 7 e 8 da lista de verificação, p. 11–12).
- Observações da redação (não declaradas como limitação pelo artigo): só um dos três modelos pré-treinados foi usado na transferência (p. 2); a malha do GCM é grosseira (32 × 32, 15 níveis) e o emulador acompanha só dez canais (u, v, T em três níveis e Tsurf), sem pressão de superfície, vapor d'água, gelo ou nuvens entre as variáveis prognósticas (p. 2); a aceleração de ∼1070× compara uma GPU com um núcleo de CPU (p. 5). O artigo não diz se o ciclo da água está ativo na configuração de Marte primitivo: não está na fonte.

---

## 5. Mapa de contexto

Antecedentes que o artigo cita (autor e ano pela lista de referências):
- Evidência geológica do clima antigo: Kite (2019), "Geologic constraints on early Mars climate", Space Science Reviews [1]; Wordsworth (2016), "The climate of early Mars", Annual Review of Earth and Planetary Sciences [2].
- Debate em aberto: editorial "Mars at war", Nature Geoscience (2018) [3].
- Redes de vales quase idênticas nos dois cenários: K. R. Karpenko, J. L. Fastook, J. W. Head, A. D. Howard, C. I. Fassett, J. L. Dickson et al. (2026), "Origin of Late Noachian–Early Hesperian valley networks on Mars: Insights from landform evolution and ice sheet modeling", Journal of Geophysical Research: Planets 131:e2025JE009478 [4]. Pelo título, trata da origem das redes de vales com modelos de evolução do relevo e de mantos de gelo; não é um emulador nem um "Mars 1.0". Se o K. R. Karpenko dessa referência é o mesmo Kartik Karpenko do artigo: não confirmado.
- Obliquidade caótica de Marte: Laskar et al. (2004), Icarus [5].
- Forçamento orbital dos ciclos de água e CO2: Mischna et al. (2003), JGR Planets [6]; geleiras formadas por precipitação em alta obliquidade: Forget et al. (2006), Science [7] (com James W. Head entre os autores).
- GCMs de Marte primitivo com atmosfera densa de CO2: Forget et al. (2013), Icarus [8]; Wordsworth et al. (2013), Icarus [9] (com James W. Head entre os autores); "warm and wet" versus "cold and icy" num modelo 3D: Wordsworth et al. (2015), JGR Planets [24] (com James W. Head); atmosfera densa de CO2 + H2: Turbet & Forget (2021), arXiv [25].
- Emuladores de tempo e clima terrestres: FourCastNet, Pathak et al. (2022), arXiv [10] (com Thorsten Kurth e Karthik Kashinath entre os autores); Bi et al. (2023), Nature [11]; Lam et al. (2023), Science [12]; AIFS do ECMWF, Lang et al. (2024), arXiv [13]; ACE, Watt-Meyer et al. (2023), arXiv [14] (com Karthik Kashinath); ACE2, Watt-Meyer et al. (2025), npj Climate and Atmospheric Science [15]; modelos neurais de circulação geral, Kochkov et al. (2024), Nature [16]; modelo de sistema terrestre de aprendizado profundo, Cresswell-Clay et al. (2025), AGU Advances [17].
- Arquitetura: DLWP-HEALPix, Karlbauer et al. (2024), JAMES [18] (com Thorsten Kurth); esfera cúbica, Weyn, Durran & Caruana (2020), JAMES [19]; HEALPix, Górski et al. (2005), ApJ [20]; U-Net, Ronneberger, Fischer & Brox (2015), MICCAI [27]; ConvNeXt, Liu et al. (2022), CVPR [28]; GELU, Hendrycks & Gimpel (2016), arXiv [29]; PhysicsNeMo (2023) [26].
- Aplicação ao Marte atual: Aircast-Mars, Singh et al. (2026), arXiv:2607.19370 [21].
- Benchmark de emuladores climáticos: ClimateBench v1.0, Watson-Parris et al. (2022), JAMES [22].
- NVIDIA Earth-2 (página da NVIDIA, acessada em 2026-08-19) [23].
- Reanálise marciana: OpenMARS, Holmes, Lewis & Patel (2020), Planetary and Space Science, "A global record of martian weather from 1999 to 2015" [30].
- Poeira: climatologia de oito anos da profundidade óptica da poeira, Montabone et al. (2015), Icarus [31]; esgotamento de fontes de poeira e variabilidade interanual no MarsWRF, Newman & Richardson (2015), Icarus [32]; simulação da tempestade global de 2018 no Mars GCM do NASA Ames, Bertrand et al. (2020), JGR Planets [33]; decaimento rápido das tempestades globais, Li et al. (2025), GRL [34].
- Aquecimento por H2: Ramirez et al. (2014), Nature Geoscience [35]; Wordsworth et al. (2017), GRL [36] (com J. Head); absorção induzida por colisão CO2+CH4 e CO2+H2, Turbet, Boulet & Karman (2020), Icarus [37].

Estado da área (pela fonte): emuladores autorregressivos já rivalizam com a previsão numérica em médio prazo e fazem rollouts climáticos estáveis com custo ordens de grandeza menor (p. 1); testar emuladores em climas muito diferentes é difícil na Terra (p. 1); a arquitetura HEALPix já foi aplicada ao Marte atual [21] (p. 1).

Implicações e próximos passos (pela fonte): varreduras amplas de parâmetros para discriminar cenários do clima antigo (p. 1); ciclo completo de obliquidade (∼120 mil anos terrestres) com forçamento contínuo; versão probabilística com conjuntos; outras composições atmosféricas (H2); ajudar a restringir os mecanismos de aquecimento que permitiram água líquida transitória (p. 5).

Coautores (pela lista de referências, sem confirmação de identidade além da coincidência de nomes): Thorsten Kurth e Karthik Kashinath assinam o FourCastNet [10]; Kashinath assina o ACE [14]; Kurth assina o DLWP-HEALPix [18]; James W. Head assina trabalhos clássicos de clima de Marte primitivo [7, 9, 24, 36].

---

## 6. Lacunas para o leitor leigo

- Emulador ou substituto ("surrogate"). FONTE: o Mars 2.0 é "a HEALPix U-Net surrogate of the Generic Planetary Climate Model" (p. 1); prevê o estado seguinte a partir do atual em passos de seis horas marcianas (p. 2). CONTEXTO: um emulador é um modelo estatístico, aqui uma rede neural, treinado com as saídas de um modelo físico para reproduzi-las muito mais depressa; ele não resolve as equações da física, aprende padrões nas saídas. Por isso vale só enquanto as situações se parecem com as que viu no treino, e é exatamente isso que o artigo testa.
- Modelo climático global (GCM) e Generic Planetary Climate Model. FONTE: GCM 3D de Marte primitivo, configuração com 1 bar de CO2, Sol a 75%, grade 32 × 32 e 15 níveis (p. 2); distribuído sob licença CeCILL v2 (p. 13). CONTEXTO: um GCM divide a atmosfera em caixas e resolve numericamente as equações de movimento, radiação e termodinâmica passo a passo. O Generic PCM é a versão genérica do modelo do Laboratoire de Météorologie Dynamique (LMD), em Paris, usado para Marte primitivo, exoplanetas e outros corpos; detalhes institucionais além disso: não confirmado.
- Aprendizado profundo, rede neural, U-Net e parâmetros. FONTE: U-Net com 33.7 M de parâmetros, blocos ConvNeXt, ativação GELU (p. 2). CONTEXTO: uma rede neural é uma cadeia de operações matemáticas com milhões de números ajustáveis (os parâmetros), calibrados durante o treino para reduzir o erro. A U-Net, criada em 2015 para segmentar imagens médicas, comprime a informação em escalas cada vez mais grosseiras e depois a reconstrói, com atalhos que levam detalhes finos direto à saída.
- HEALPix. FONTE: malha de áreas iguais [20]; Nside = 16 dá 3072 pixels (p. 2). CONTEXTO: HEALPix (Hierarchical Equal Area isoLatitude Pixelization) divide a esfera em 12 regiões-base, subdivididas em pixels de mesma área (12 × Nside²), e foi criada para mapas da radiação cósmica de fundo, usada nas missões WMAP e Planck. Evita o problema das grades de latitude e longitude, cujas células encolhem perto dos polos.
- Obliquidade e ciclos de Milankovitch. FONTE: obliquidade = "axial tilts of the planet" (p. 2); varia numa escala de 10^5 anos terrestres com amplitudes de 10–20° [5] (p. 1); ciclo completo de ∼120 mil anos terrestres (p. 5); cinco obliquidades simuladas, de 25° a 42° (p. 2). CONTEXTO: obliquidade é o ângulo entre o eixo de rotação e a perpendicular ao plano da órbita; quanto maior, mais intensas as estações e mais sol os polos recebem no verão. A obliquidade atual de Marte é de cerca de 25,2°; a da Terra varia entre cerca de 22,1° e 24,5° em ciclos de cerca de 41 mil anos, estabilizada pela Lua, enquanto a de Marte, sem lua grande, varia de forma caótica e muito mais ampla (Laskar et al. 2004). Ciclos de Milankovitch são as variações periódicas da órbita e do eixo (excentricidade, obliquidade, precessão) que modulam a insolação, nomeados em homenagem ao sérvio Milutin Milanković. O valor "mais provável" da obliquidade de Marte em 4 bilhões de anos segundo Laskar et al. (2004): não confirmado (lembrança de cerca de 42°; não usar sem checar).
- Noachiano e Hesperiano; Ga. FONTE: Late Noachian–Early Hesperian, "roughly 3.7 Ga" (p. 1). CONTEXTO: os períodos geológicos de Marte são, do mais antigo ao mais recente, Noachiano, Hesperiano e Amazoniano; a transição Noachiano–Hesperiano é situada por volta de 3,7 bilhões de anos atrás (as datas absolutas vêm da contagem de crateras e variam entre autores). Ga = giga-ano, bilhão de anos.
- Redes de vales e paleolagos; "quente e úmido" versus "frio e gelado". FONTE: milhares de redes de vales e lagos secos; debate em aberto; os dois cenários produzem redes quase idênticas [4] (p. 1). CONTEXTO: as redes de vales foram reveladas pela sonda Mariner 9 (1971–1972); a cratera Jezero, onde o rover Perseverance pousou em fevereiro de 2021, guarda um delta de antigo lago, e a cratera Gale, explorada pelo Curiosity, tem sedimentos lacustres. No cenário "quente e úmido", chuva e rios com clima ameno por longos períodos; no "frio e gelado", planeta congelado com mantos de gelo nas terras altas e episódios breves de degelo que escavariam os vales.
- Sol jovem fraco. FONTE: luminosidade de 75% da atual (p. 2). CONTEXTO: estrelas como o Sol ficam mais brilhantes com a idade; há cerca de 3,7–4 bilhões de anos o Sol emitia cerca de 25% a 30% menos energia. Isso torna difícil explicar água líquida em Marte primitivo (e na Terra primitiva) só com CO2: é o "paradoxo do Sol jovem fraco".
- Reanálise e OpenMARS. FONTE: OpenMARS [30], registro do tempo marciano de 1999 a 2015 (título da referência); anos MY24–32; registros do Thermal Emission Spectrometer e do Mars Climate Sounder (p. 3); bases MY24–32 sob CC BY-NC-ND 4.0 (p. 13). CONTEXTO: reanálise é a combinação de um modelo atmosférico com observações por assimilação de dados, gerando um retrato contínuo e fisicamente coerente do tempo passado (na Terra, o ERA5, do ECMWF, é o exemplo mais usado). O TES voou na Mars Global Surveyor e o MCS voa na Mars Reconnaissance Orbiter. A OpenMARS vem da Open University, no Reino Unido; o modelo usado nela (versão britânica do modelo do LMD): não confirmado.
- Rollout autorregressivo e estabilidade. FONTE: rollouts a partir de 12 condições iniciais, encerrados se o RMSE passa de 5σ por três passos ou se o estado fica não finito (p. 3); currículo de até doze passos futuros e treino com ruído para dar estabilidade (p. 2). CONTEXTO: o emulador usa a própria previsão como entrada do passo seguinte, milhares de vezes; pequenos erros se acumulam e podem levar a simulação a estados absurdos. Um ano marciano, com passos de seis horas marcianas (quarto de sol), exige cerca de 2.674 passos (cálculo da redação: 668,6 sóis × 4).
- Dentro e fora da distribuição de treino; interpolação e extrapolação. FONTE: treino em 25° e 33.5°; interpolação em 29.25°; extrapolação em 37.75° e 42° (p. 2–3). CONTEXTO: "dentro da distribuição" são situações parecidas com as do treino; interpolar é prever entre exemplos conhecidos; extrapolar é prever além deles, onde redes neurais costumam falhar mais.
- Variabilidade interna, rodada gêmea e caos. FONTE: duas simulações com estados iniciais ligeiramente diferentes divergem no tempo do dia a dia mas mantêm o clima; a gêmea define o erro de referência; R≈1 (p. 3). CONTEXTO: a atmosfera é um sistema caótico (o "efeito borboleta" de Edward Lorenz): diferenças mínimas crescem até tornar o tempo imprevisível depois de alguns dias, mas as estatísticas de longo prazo, o clima, se mantêm.
- Ajuste fino e pré-treino. FONTE: um modelo pré-treinado em Marte primitivo ajustado com 1.68 ano marciano da OpenMARS (8% do pré-treino), e com subconjuntos até 0.05 ano (p. 4). CONTEXTO: ajuste fino é continuar o treino de uma rede já treinada com um conjunto menor de dados de outra situação, aproveitando o que ela já aprendeu em vez de começar do zero.
- Sobreajuste. FONTE: o modelo de 0.21 ano desenvolve grande diferença entre perda de treino e de validação (p. 4). CONTEXTO: sobreajuste é quando a rede decora os dados de treino em vez de aprender padrões gerais e piora em dados novos.
- Sementes aleatórias. FONTE: treino repetido com três sementes (p. 2). CONTEXTO: a semente fixa os sorteios do treino (valores iniciais dos parâmetros, ordem dos dados); repetir com sementes diferentes mostra se o resultado depende da sorte.
- Ano marciano, sol, numeração MY e longitude solar. FONTE: anos MY24–32; lacunas em sóis; fase em graus de longitude solar (p. 3–4). CONTEXTO: o ano marciano dura cerca de 687 dias terrestres, ou cerca de 668,6 sóis; o sol (dia solar marciano) dura cerca de 24 h 39 min. A numeração MY começa no equinócio de primavera do norte de abril de 1955 (convenção de Clancy et al., 2000). A longitude solar (Ls) mede a posição de Marte na órbita em graus, com 0° no equinócio de primavera do norte; um erro de 0,4° em Ls equivale a menos de um sol (cálculo da redação, aproximado, porque a órbita é excêntrica).
- Harmônico anual, amplitude e fase. FONTE: amplitude e fase do harmônico anual da Tsurf média global (p. 3). CONTEXTO: decompor a série de temperatura numa soma de ondas e olhar a onda de período igual a um ano: a amplitude diz quão grande é a oscilação entre verão e inverno globais; a fase diz quando cai o pico.
- Espectro de potência e distância espectral. FONTE: média do valor absoluto do log10 da razão de potências entre 0.3 e 6 ciclos por ano marciano (p. 3). CONTEXTO: o espectro mostra quanta variação existe em cada ritmo (anual, semestral, de semanas); comparar espectros verifica se o emulador tem a "textura" certa de variações, e não só a média certa.
- Tempestades globais de poeira. FONTE: variabilidade interanual guiada pela poeira [31]; MY28 perdida pelo modelo (p. 5). CONTEXTO: em alguns anos, tempestades locais crescem até envolver o planeta inteiro, aquecem a atmosfera média e esfriam a superfície; houve tempestades globais em 2001 (MY25), 2007 (MY28) e 2018 (MY34), esta última fatal para o rover Opportunity. A de 2007 ameaçou a energia solar dos rovers Spirit e Opportunity.
- Conjunção solar. FONTE: lacuna de 180 sóis "at a solar conjunction" (p. 3). CONTEXTO: quando Marte passa por trás do Sol visto da Terra, a cada cerca de 26 meses, as comunicações com as sondas ficam suspensas por cerca de duas semanas. Por que a lacuna da OpenMARS dura 180 sóis: não está na fonte; não confirmado.
- Níveis sigma. FONTE: σ = p/ps, níveis ≈ 1.00, 0.94 e 0.31 (p. 2, 4). CONTEXTO: coordenada vertical que mede a pressão como fração da pressão na superfície; σ = 1 é o chão, σ = 0,31 é onde a pressão caiu a 31% da de superfície. Permite comparar planetas com pressões totais muito diferentes, como 1 bar e 6 mbar.
- Ventos zonal e meridional. FONTE: canais u e v (p. 2). CONTEXTO: zonal é a componente leste–oeste, meridional é a norte–sul.
- GPU A100. FONTE: treino em quatro A100 de 40 GB; ano marciano em 27 s numa A100 (p. 5). CONTEXTO: placa de processamento paralelo da NVIDIA para centros de dados, lançada em 2020, muito usada em aprendizado de máquina.
- NeurIPS e workshops; arXiv. FONTE: "40th Conference on Neural Information Processing Systems (NeurIPS 2026)" (p. 1). CONTEXTO: a NeurIPS é uma das maiores conferências de aprendizado de máquina; os workshops são sessões temáticas com avaliação mais leve que a dos artigos principais e que a de revistas. O arXiv é um repositório aberto de artigos, onde os textos aparecem antes ou independentemente da publicação formal.

---

## 7. Analogias e cenas de abertura

Analogias:
1. A gêmea perturbada como régua de humildade: duas Terras idênticas, separadas por um bater de asas, teriam tempos diferentes na semana seguinte e o mesmo clima no século. O emulador "vale" R≈1 quando erra tanto quanto uma dessas Terras erra ao prever a outra.
2. Interpolação e extrapolação como uma régua: ler entre duas marcas conhecidas (29,25°, entre 25° e 33,5°) é muito mais seguro que adivinhar além do fim da régua (37,75° e 42°); o amortecimento do ciclo sazonal é o emulador "puxando para o meio", como quem, inseguro, responde sempre algo próximo do que já viu.
3. Rollout autorregressivo como caminhar de olhos vendados contando passos: cada passo parte de onde o anterior terminou, e um desvio pequeno, repetido milhares de vezes, pode levar para longe. O treino com ruído funciona como ensinar o equilibrista com vento lateral, para que ele saiba se recompor. A aceleração de cerca de 1070 vezes equivale a trocar uma jornada de trabalho de oito horas por menos de meio minuto.

Cenas de abertura:
1. Do alto, a cratera Jezero e seu delta em leque, ou os vales ramificados das terras altas: canais escavados há cerca de 3,7 bilhões de anos, e a pergunta que eles não respondem sozinhos — chuva num mundo ameno ou degelo breve num mundo congelado?
2. Um Marte inclinado a 42°: polos que recebem verão intenso, gelo que migra, estações exageradas; e uma rede neural que nunca viu essa inclinação tentando adivinhar como seria o ano ali.
3. Uma única GPU numa sala de servidores fazendo passar um ano marciano inteiro, 668 sóis, em 27 segundos, enquanto um núcleo de processador precisa de uma noite inteira de oito horas para o mesmo ano; ou, em contraponto, 2007, quando a tempestade global de poeira escureceu o céu dos rovers Spirit e Opportunity, e o emulador, cego à poeira, seguiu repetindo seu ano tranquilo.

---

## 8. Inventário visual

O artigo tem 2 figuras e 1 tabela, todas nas páginas 4 e 5; nenhuma figura de apêndice, esquema ou resumo gráfico. Por instrução da ficha de apuração, a tabela também entra como imagem.

- fig01 — Figure 1 (p. 4). Legenda original: "Figure 1: Global-mean surface temperature (top) and near-surface zonal wind (bottom) over the five evaluated Mars years at all five obliquities: GCM truth (black), the perturbed GCM realization (gray), and the Mars 2.0 rollout (orange for Tsurf, blue for u). The damped Tsurf seasonal amplitude at 37.75° and 42° is visible in the top row."
- fig02 — Table 1 (p. 4). Legenda original: "Table 1: Results at each obliquity, from 12 rollout starts per seed for three seeds. Cells give the range of the per-seed medians over five Mars years, computed only on the stable rollouts. The stable column counts the rollouts that reach the end of the truth record."
- fig03 — Figure 2 (p. 5). Legenda original: "Figure 2: 5.97 Mars years (MY27–32) of global-mean surface temperature and near-surface zonal wind for the model fine-tuned on 1.68 Mars years (orange for Tsurf, blue for u) against OpenMARS (black). Heavy lines are running means over a tenth of a Mars year, the raw series is faded, dashed lines show model error, and observation gaps are in gray. The rollout repeats the climatological seasonal cycle without drift, but it cannot reproduce dust-driven interannual variability, and misses the MY28 global dust storm." É a mesma imagem usada (reduzida) como destaque no post do Astrobiology.com.

Crédito de todas: "Crédito: Karpenko et al. (2026), workshop Sim2Science da NeurIPS 2026 (aceito), arXiv:2612.00007 · reprodução para fins jornalísticos".

---

## 9. Dúvidas de apuração e alertas para a redação

1. Data: o carimbo do arXiv e o histórico dão 14 de outubro de 2026 para a versão 1, embora o número 2612 indique divulgação em dezembro de 2026. Escreva "versão datada de 14 de outubro de 2026 no arXiv" ou só "disponível no arXiv"; nunca "enviado em dezembro".
2. Estágio: aceito no workshop Sim2Science da NeurIPS 2026, não publicado em revista. Não escreva "publicado em revista" nem "revisado por pares como artigo de revista".
3. Primeiro autor: assina pela Los Altos High School, escola de ensino médio da Califórnia. O PDF não informa série nem idade; não as mencione.
4. "Mars 2.0": o nome é homenagem ao Earth-2 da NVIDIA (p. 2). Não existe "Mars 1.0" no artigo; não invente versão anterior. A referência [4] (K. R. Karpenko et al., 2026, JGR Planets) trata, pelo título, da origem das redes de vales com modelos de relevo e de mantos de gelo. A consulta aos metadados do DOI dessa referência não abriu; que o K. R. Karpenko de [4] seja a mesma pessoa que Kartik Karpenko: não confirmado.
5. Falas: não há entrevista nem comunicado; todas as citações são do texto do artigo, atribuíveis aos autores em conjunto.
6. Denominador dos 8%: o artigo não diz explicitamente qual é o total de dados de pré-treino. As contas fecham com 20 anos marcianos (10 anos de treino em cada uma das duas obliquidades de treino): 1.68/20 ≈ 8.4%; 141 amostras ≈ 0.26%. Inferência da redação; não escreva o total como dado da fonte.
7. Subconjuntos de ajuste: pela regra de metades, os tamanhos seriam 1.68, 0.84, 0.42, 0.21, 0.11 e 0.05 ano marciano; o texto cita explicitamente todos menos 0.84 (dedução da redação). A estabilidade do modelo sem ajuste fino não é relatada; só sua distância espectral (0.71).
8. Média de checkpoints: o treino vai a 150 épocas, mas a média usa os checkpoints das épocas 72–84; o artigo não explica a escolha. Registre como está, sem interpretar.
9. Lacuna de 180 sóis "at a solar conjunction": bem mais longa que o apagão típico de uma conjunção (cerca de duas semanas); o artigo não explica. Não "corrija" o número.
10. Aceleração de ∼1070×: compara uma GPU A100 com um único núcleo de CPU; o artigo não diz quanto o GCM levaria em vários núcleos. Valores de temperatura e vento lidos nos gráficos (seção 2) são aproximados e não estão no texto.
11. Direitos das imagens: a versão do arXiv está sob a licença não exclusiva de distribuição do arXiv, que não é licença aberta; as imagens entram com o crédito "reprodução para fins jornalísticos" e o caso vai às pendências. A tabela entra como imagem por decisão da ficha (a regra geral da casa é não incluir tabelas quando o artigo tem figuras). A Figure 2 plota dados da OpenMARS, cujas bases estão sob CC BY-NC-ND 4.0 (p. 13); a figura em si é dos autores — vale a atenção do editor.
12. O emulador não diz como era o clima real do Marte antigo. O debate "quente e úmido" versus "frio e gelado" segue em aberto, como o próprio artigo afirma (p. 1).
