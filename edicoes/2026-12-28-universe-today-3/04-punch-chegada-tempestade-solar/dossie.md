# DOSSIÊ — 04-punch-chegada-tempestade-solar

Fonte principal: DeForest, Russell, Van Kooten e mais 17 autores (2026), "Geometric tracking of a halo CME using full-circle wide-field views from PUNCH", arXiv:2611.20290v1, enviado em 15/11/2026; nota do arXiv: "Accepted to Space Weather, 2026-Nov-12". 43 páginas, 13 figuras, 1 tabela, sem apêndices. "p. N" é a página do PDF. O cabeçalho do PDF ainda diz "manuscript submitted to Space Weather"; vale o registro do arXiv: ACEITO.
Pauta: Andy Tomaswick, Universe Today, 19/12/2026 ("post").

## 1. Fato central

Uma equipe liderada por Craig DeForest (SwRI) refez, DEPOIS do fato, a conta da hora de chegada de uma única tempestade solar, a ejeção de massa coronal (CME) de 31/5/2025, usando imagens preliminares da missão PUNCH, marcação manual da frente da nuvem e um modelo geométrico de três parâmetros; segundo os autores, a estimativa refinada estabilizou a 30 ± 15 minutos da chegada real, oito horas antes do impacto, contra erro RMS de 5 horas das 11 previsões registradas de verdade antes do fato. Importa porque sugere que acompanhar a nuvem por quase todo o trajeto vale mais que sofisticar o modelo.

Natureza do trabalho: reanálise retrospectiva ("retroforecast"), prova de conceito, UM evento. Não houve previsão em tempo real.

## 2. Inventário de dados (ordem do artigo)

### Autores e pontos-chave (p. 1)
- 20 autores. Afiliações: SwRI Boulder; Michigan State University (Kieran A. Russell); SwRI San Antonio; NCAR/HAO (Gibson, Malanushenko); ISR/Boston College (Webb); UKRI/STFC/Rutherford Appleton Laboratory (Waltham); pesquisador independente, Nederland, Colorado (Alec R. DeForest).
- Russell trabalhou no projeto no verão (do hemisfério norte) de 2025 por um programa de pesquisa para estudantes de graduação, o Boulder Solar Alliance REU (agradecimentos, p. 35).
- PUNCH seguiu a CME do Sol à Terra em luz visível, até 47° de elongação solar.
- Modelo de três parâmetros; convergência a 30 ± 15 min, 8 h antes da chegada.

### Resumo e resumo em linguagem simples (p. 2)
- Parâmetros livres: ângulo de posição, ângulo em relação à linha Terra-Sol, velocidade.
- O modelo basta para o envelope geral da CME e NÃO basta para a complexidade de sua evolução.
- Ponto de inflexão nítido na curva "hora prevista x hora da previsão" marca a convergência.
- Primeira CME rápida dirigida à Terra acompanhada pela missão ("the mission's first fast Earth-directed CME").

### 1. Introdução (p. 3-6)
- CMEs rápidas são a principal causa dos eventos fortes de clima espacial na Terra (p. 3).
- As frentes são vistas por espalhamento Thomson da luz do Sol em elétrons livres (p. 3).
- Coronógrafos: OSO-7 (Koomen 1975), Skylab (MacQueen 1974); CME dirigida à Terra aparece como halo (Howard 1982); SOHO/LASCO vigia a coroa até 7,5° do Sol (p. 3).
- Dois problemas do campo estreito (p. 3): (1) ambiguidade entre largura angular e velocidade; (2) a CME dirigida ao observador deixa o campo cedo e obriga a extrapolar "roughly 80%" da trajetória.
- Kay et al. (2020): pequenos erros de arrasto ou largura geram incerteza de muitas horas (p. 3).
- Campo largo também permite ver CMEs fora das tempestades de partículas comuns perto do lançamento das mais fortes (p. 4).
- Antecessores: Helios (três fotômetros; Jackson & Leinert 1985), SMEI (Eyles 2003; quase céu inteiro, sinal/ruído limitado), STEREO/SECCHI (Howard 2008), SoloHI (2020), WISPR (2016); Paouris et al. (2025): triangulação com SoloHI até 75 raios solares (0,35 UA) (p. 4).
- PUNCH: um NFI e três WFI, "instrumento virtual"; campo circular de 90° centrado no Sol; LASCO tem cerca de 15° de diâmetro (p. 4).
- Campanha de aquisição de dados começou em maio de 2025; a CME veio poucos dias depois, pouco antes do início de 31/5 (p. 5).
- Travessia Sol-Terra em 30 horas (p. 5). Dados com cadência de 8-30 min e resolução de poucos minutos de arco (p. 5).
- Previsão simulada refeita a cada 30 min; Webb et al. (2009b), com o SMEI, a cada 90-180 min (p. 5).

### 2.1 Imagens (p. 6-9)
- Satélites ainda longe da separação nominal de 120° na órbita (p. 6). Só o nível 0 do processamento estava plenamente comissionado (p. 6-8).
- Mosaicos 2k x 2k pixels, agrupamento 2x2; filtros de mediana 3x3 e 5x5; pixel mais de 3 vezes acima da mediana vizinha é trocado (p. 8).
- NFI com luz parasita terrestre variável, reduzida por análise de componentes principais (p. 8).
- Sem polarização disponível: usadas imagens "clear" a cada 8 minutos (p. 8).
- Fundo estelar reduzido em mais de uma ordem de grandeza (p. 8); fator ~30 (p. 9).

### 2.2 A tempestade (p. 9-12)
- Erupção pouco a nordeste do meridiano central do Sol. Início da erupção (flare): 30/5/2025, 23h30 UT (20h30 de Brasília).
- Cruza o campo do C2 por volta de 0h UT de 31/5; às 5h UT já passava de 8° e saíra do C3 (p. 9).
- PUNCH a registrou por cerca de 24 h, a partir de 1h UT (p. 9).
- Além de 20°, a frente tem de 3% a 10% do brilho do fundo variável: difícil de ver em quadros parados (p. 9).
- Choque na Terra: 1º/6/2025, 5h40 UTC (2h40 de Brasília) (p. 10-11).
- Avançou por um vento já rápido, de polaridade para dentro (p. 10-11).
- Bz ao norte na bainha e depois ao sul na nuvem magnética, o que aumentou o efeito (p. 11).
- G3, com Kp máximo 7+; SYM-H mínimo -152 nT; Dst mínimo -119 nT (p. 11).
- Pico do vento após o choque: 1150 km/s. Velocidade média de propagação: 1360 km/s (p. 11).
- Compressão no choque: densidade 2,5; campo 1,7; temperatura 4,0. Comparação com 278 choques de Moreland et al. (2023): temperatura bem alta, densidade razoavelmente alta, campo típico (p. 11-12).
- Bainha comprimida: 6 h 50 min, das 5h40 às 12h30 UTC; densidade média 9,7/cm³, pico 19,0/cm³; é o que mais corresponde à "frente" vista (p. 12).
- ACE fica em L1, cerca de 0,01 UA antes da Terra (p. 11).

### 3.1 Marcação manual (p. 13-14)
- Rotoscopia (patente de Fleischer, 1917), hoje "point-and-click". Primeiro com o Silhouette FX, programa comercial de cinema e TV; abandonado por ser por assinatura (reprodutibilidade) e não permitir diferença de imagens em tempo real. Depois, ferramenta própria, rotoscope.py, pública no Zenodo.
- Quadros-chave (cerca de um a cada 10, p. 21), com interpolação por splines; 28 trajetórias (contagem na legenda interna da figura da p. 21).

### 3.2 Modelo (p. 14-19)
- "Ludicrous ice cream cone": cone com vértice no Sol e esfera tangente; inspirado em Xue et al. (2005) e Na et al. (2017).
- Expansão autossimilar e velocidade constante.
- Abaixo de 15° não se separam largura e velocidade; acima, a curvatura permite (p. 16).
- Ajuste livre levava a meia-abertura a 90°, julgada implausível; fixaram 60°. O catálogo DONKI traz 47° (p. 18-19).
- Início fixado 8 h ANTES da erupção: artifício para compensar a freada; número redondo baseado em desaceleração típica de ~30%, sem ajuste para este evento (p. 19).
- Velocidade média observada: 1300 km/s; ajustes às posições iniciais davam cerca de 1800 km/s (p. 19).

### 4.1 Frente (p. 21-23)
- Erros: ±0,5° e ±16 min. Velocidade angular até 15°: 1,4 a 2,2 graus/h, ou 1000 a 1600 km/s no plano do céu (p. 21-23).
- Duas erupções no sudeste, a segunda alcançou a primeira (p. 22).
- Origem extrapolada: 30/5, 21h16 UT, antes do início real, 23h30 (p. 23).
- A CME não é esférica nem lisa (p. 23).

### 4.2 Ajuste (Tabela 1, p. 24)
- t0 = 30/5/2025 15:30 (forçado); velocidade do nariz 1300 km/s (6,7 raios solares/h); θ = 18,6°; α0 = -7° (NNW); η = 60° (forçado); resíduo RMS de 3°.
- Expansão lateral muito acima da velocidade de Alfvén típica (~100 km/s): a frente é um conjunto de partes sem conexão causal "flying in loose formation" (p. 25).
- O modelo é "quite flawed" diante dos modelos geométricos usados hoje (p. 25).

### 4.3 Retroprevisão (p. 25-29)
- PUNCH não opera em baixa latência: passagem por antena a cada ~20 h, por escolha; os satélites suportariam mais de uma por hora (p. 27).
- Cada estimativa usa só dados anteriores a ela; peso gaussiano com meia-largura de 6 h, não otimizada (p. 27).
- Com início igual ao da erupção, os primeiros ajustes davam chegada em apenas 15 h (p. 27).
- Último valor do modelo direto: a 20 min (p. 26, 28).
- Refinamento: extrapolação linear das próprias previsões ("forecast-of-forecasts"), média das quatro últimas; 30 ± 15 min (p. 28-29).

### 4.4 Testes de sensibilidade (p. 29-31)
- η de 40° a 80° e t0 de 6 a 10 h antes: todo o conjunto refinado dentro de ±1,5 h, a partir de 8 h antes do impacto.
- Texto diz que η = 70° seria o melhor, dentro de 15 min (ver seção 9).

### 5. Conclusões (p. 31-34)
- CME Scoreboard: 11 entradas, erro RMS de 5 h; "an order of magnitude better" (p. 32).
- Resultado "both promising and (as a single retroforecast result) anecdotal" (p. 32).
- Em operação nominal haveria 3 a 6 passagens durante o evento, até umas seis chances de refinar a previsão (p. 33).
- Webb et al. (2009b): três CMEs do SMEI, melhor retroprevisão também a cerca de 30 min. A novidade aqui é a cadência (duas vezes por hora, contra uma a cada três horas) e o sinal de convergência (p. 33-34).

## 3. Citações possíveis (originais)

1. "That result is both promising and (as a single retroforecast result) anecdotal." (p. 32)
2. "It primarily indicates the importance of follow-up work to understand the limits of the method." (p. 32)
3. "Forecasting exactly when a CME will arrive has been difficult because existing instruments lose sight of the CME long before it reaches us." (p. 2)
4. "PUNCH itself is not operated for low latency operation" (p. 27)
5. "The purpose of the model is to be as simple as possible while also representing the shifting perspective of the leading edge in the wide-field PUNCH images" (p. 14)
6. "a set of causally disconnected plasma systems flying in loose formation" (p. 25)
7. "This is a good reminder that the arbitrary choice of η = 60° was not optimized for the event." (p. 30)
8. "One concern is that the parameters themselves could in principle make the model work from sheer luck." (p. 29)
9. "The enticingly strong outcome of the work is a proof of concept" (p. 34)
10. "the model, while reasonable, is quite flawed compared to contemporary geometric models used to forecast CME arrival times" (p. 25)
11. "even crude and direct morphological tracking [...] is sufficient to capture and forecast the propagation of a halo CME from Sun to Earth" (p. 32)

São frases do artigo, assinado por 20 pessoas: atribuir ao artigo ou aos autores, não a uma fala.

## 4. Ressalvas da própria fonte

- Um evento, depois do fato; ensaio com muitos eventos e previsões ao vivo são "necessary" (p. 34).
- Dados preliminares, sem calibração plena nem polarização.
- Marcação manual; erros difíceis de estimar.
- Dois parâmetros escolhidos à mão.
- Velocidade constante e forma esférica são sabidamente erradas.
- O exercício supõe latência que a PUNCH não tem.

## 5. Mapa de contexto

- FONTE, linha histórica: OSO-7 e Skylab (anos 1970) → halo reconhecido (1982) → Helios em campo largo (1985) → LASCO (1995) → SMEI (2003) → STEREO (2008) → Webb (2009) → SoloHI/WISPR → PUNCH. Os anos são os das publicações citadas.
- FONTE, próximos passos: dados melhores; modelo menos simplificado; captura automática da frente; estrutura interna; polarização para posição 3D (Gibson et al. 2026); teste com muitos eventos; previsões ao vivo com o QuickPUNCH no Scoreboard (p. 34).
- QuickPUNCH: o artigo técnico da missão (DeForest et al. 2026, arXiv:2509.15131) o descreve como dados de baixa latência ("Level Q") adequados a previsão. Resumos de busca indicam projeto ligado à NOAA que reduz a espera de dias ou semanas para horas; páginas não abertas. Não afirmar que já opera na rotina da NOAA.
- Matéria vizinha desta série (`04-vento-solar-3d-punch`): já conta lançamento, órbita, câmeras, polarização e a versão curta deste caso. Lá: "estabilizou sua previsão oito horas antes do impacto e errou por cerca de meia hora"; "erro típico de cinco horas". Manter os números. Não repetir abertura (disco preto e jatos), ouriço-do-mar, agrimensor, óculos polarizados, trevo e hélice.

## 6. Lacunas para o leitor leigo

- **CME.** CONTEXTO: nuvem de plasma magnetizado, com bilhões de toneladas, lançada pela coroa. Difere da erupção (flare), clarão cuja luz chega em cerca de oito minutos.
- **CME em halo.** FONTE: dirigida à Terra, aparece como anel em volta do Sol. CONTEXTO: como ver de frente uma argola de fumaça que cresce.
- **Coronógrafo.** CONTEXTO: instrumento que tapa o disco solar para revelar a coroa. FONTE: o LASCO C3 alcança menos de 8°.
- **Elongação.** CONTEXTO: ângulo entre um ponto e o Sol, visto da Terra; um punho com o braço esticado mede uns 10°.
- **Ambiguidade largura-velocidade.** FONTE: perto do Sol, nuvem larga e lenta e nuvem estreita e rápida crescem igual na imagem. A curva só as separa em ângulos grandes.
- **Aceleração aparente.** FONTE: a frente parece acelerar ao se aproximar, por perspectiva, embora esteja freando. CONTEXTO: como o carro que parece lento ao longe e dispara ao passar.
- **Arrasto.** FONTE: a CME rápida varre plasma mais lento e freia.
- **Choque e bainha.** CONTEXTO: onda abrupta à frente de algo mais rápido que as ondas do meio, como a proa de uma lancha. FONTE: a bainha comprimida é a parte mais visível.
- **Bz.** CONTEXTO: componente norte-sul do campo; ao sul, conecta-se ao campo da Terra e transfere energia. A hora de chegada não diz a intensidade.
- **Kp, Dst e escala G.** CONTEXTO: Kp vai de 0 a 9; na escala da NOAA, G3 corresponde a Kp 7 e G4 a Kp 8. Dst mede a queda do campo perto do equador; mais negativo, mais forte.
- **Erro RMS.** CONTEXTO: raiz da média dos quadrados dos erros; pesa mais os grandes. Não é o erro de cada previsão.
- **Extrapolação refinada.** FONTE: a equipe observou como as próprias previsões mudavam e prolongou a tendência até o ponto em que a hora prevista coincide com o presente.
- **L1.** CONTEXTO: ponto a cerca de 1,5 milhão de km da Terra; sondas ali avisam com dezenas de minutos, conforme a velocidade do vento.

## 7. Analogias e cenas

Analogias: (1) estimar a chegada de um carro vendo só o primeiro quinto da estrada ou quase toda ela; (2) o aplicativo de trânsito cujo horário de chegada é corrigido no caminho, com alguém que nota o padrão das correções; (3) animador que contorna um ator quadro a quadro.

Cenas: (1) madrugada de 1º de junho de 2025, 2h40 em Brasília, o choque alcança a Terra; (2) alguém clica, quadro a quadro, numa borda com 3% a 10% do brilho do fundo; (3) uma casquinha de sorvete com ponta no Sol e bola do tamanho do Sistema Solar interno.

## 8. Inventário visual

As legendas originais integrais estão em figuras.json (campo legenda_original).

| Arquivo | Rótulo | Página | Conteúdo |
|---|---|---|---|
| fig01 | Figure 1 | 6 | Seis quadros do SOHO/LASCO, 0h36 a 4h54 UT de 31/5 |
| fig02 | Figure 2 | 7 | Seis mosaicos da PUNCH, 2h40 a 22h40 UT |
| fig03 | Figure 3 | 9 | Raios X do GOES |
| fig04 | Figure 4 | 10 | Medidas in situ (OMNI, ACE) |
| fig05 | Figure 5 | 12 | Marcação da frente, original e diferença |
| fig06 | Figure 6 | 15 | Geometria do cone |
| fig07 | Figure 7 | 17 | Curvas teóricas |
| fig08 | Figure 8 | 20 | Contornos da frente |
| fig09 | Figure 9 | 21 | Elongação x tempo |
| fig10 | Figure 10 | 24 | Modelo x observação |
| fig11 | Figure 11 | 26 | Erro da retroprevisão (figura central) |
| fig12 | Figure 12 | 29 | Sensibilidade à largura |
| fig13 | Figure 13 | 30 | Sensibilidade ao início |
| fig14 | Imagem do post | — | Mosaico da PUNCH, 3/6/2025, 3h04; NÃO é a tempestade do estudo |

## 9. Alertas e dúvidas de apuração

### O número principal: texto e gráfico não batem
- O texto afirma que a previsão refinada fica "within 30 ± 15 min". Lida no gráfico da p. 26 (leitura aproximada, feita pela redação), ela oscila, da marca de 8 h em diante, entre praticamente zero e cerca de 55 min de atraso, com média perto de 40 min. Escrever "cerca de meia hora, segundo os autores", sem dizer que o erro nunca passou de 30 ou 45 min. A legenda da fig11 diz "a menos de uma hora", o que é seguro.
- O último valor do modelo direto é "20 minutos" no texto e na legenda; no gráfico, o último ponto está perto de 0,5 h (cerca de 30 min). Atribuir os 20 min aos autores.
- O texto da p. 30 diz que η = 70° fica dentro de 15 min a partir de 8 h antes; no gráfico da p. 29, a curva refinada de 70° fica entre 0,5 e 1,2 h de erro, e a de 50° parece a melhor. NÃO usar o número de 15 min.
- O último cálculo ocorre a cerca de 2,7 h do impacto (leitura do gráfico).

### Intensidade: G3 no artigo, G4 em outras fontes
- O artigo diz G3 (Kp 7+). Resumos de busca, sem abertura das páginas, indicam que o centro de previsão da NOAA emitiu aviso G4 para 1-2 de junho e publicou "G4 (Severe) conditions observed", com G4 às 8h04 UTC de 1º/6; o catálogo do CCMC traria Kp máximo 8,0. O Kp operacional da NOAA e o índice definitivo podem diferir, mas a causa da divergência não está confirmada. Portanto, não escrever que o aviso G4 "não se confirmou". Forma segura: "nível G3, segundo o artigo", com pendência ao editor.

### Hora de chegada
- Artigo: 5h40 UTC. O resumo de busca atribui ao Scoreboard 5h22 UTC, e a outra fonte 5h42. A diferença de 18 min é da ordem da precisão anunciada. Não confirmado em página aberta.

### Outras inconsistências internas
- Velocidade média: 1360 km/s (p. 11) e 1300 km/s (p. 19). Conta da redação para 1 UA em 30 h 10 min: cerca de 1378 km/s. Usar "cerca de 1.300 km/s".
- Erro de posição: ±0,5° no texto e dentro da figura; ±1° na legenda da mesma figura (p. 21).
- Figura da p. 17: a legenda descreve as colunas trocadas. No desenho, a esquerda (cores frias) varia a direção e a direita (cores quentes), a largura. A legenda_pt segue o desenho. Há uma pequena mancha cinza no painel superior direito, que já vem no PDF.
- Figura da p. 24: os rótulos dos eixos parecem trocados (N/S na horizontal).
- Figura da p. 12: a legenda dá 12h46 para a imagem da direita; o carimbo diz 12h48.
- Figura da p. 6: a legenda fala em menos de meia hora de progresso no primeiro quadro, de 0h36, 66 min após o início da erupção; os dois primeiros quadros distam 18 min, não uma hora.
- Cavidades de baixa densidade: três no texto (p. 11), "a low density central cavity" na legenda (p. 10).
- Direção: erupção a nordeste do meridiano central (p. 9); eixo do modelo a NNW (p. 24).
- Duração do acompanhamento: "roughly 24 hours" desde 1h UT (p. 9); saída completa do campo cerca de 27 h após a erupção (p. 20).

### Comparação com as 11 previsões
- As do Scoreboard foram feitas antes da chegada; a da PUNCH, depois, com a resposta conhecida e parâmetros escolhidos à mão. Dizer que não é em pé de igualdade. Os 5 h são RMS do conjunto, não de cada modelo. O artigo não lista as 11 nem a antecedência de cada uma. A página do Scoreboard não abriu.
- Meia hora de precisão não é inédita em retroprevisão: o próprio artigo cita Webb et al. (2009b).

### Correções ao post
- "Submetido": está aceito.
- M8.2 e região ativa 4100: não estão no artigo. Resumos de busca confirmam a região 4100 e se dividem entre M8.1 e M8.2. Forma segura: "classe M, a segunda mais alta", apoiada no gráfico da p. 9; número só com atribuição.
- "Quatro milhões de milhas por hora" (cerca de 6,4 milhões de km/h, ou 1.800 km/s) não está no artigo; coincide com a velocidade inicial dos ajustes (p. 19), não com a média.
- O aviso G4 da NOAA também não está no artigo.
- Os satélites não ficam "acima dos polos": ver a descrição da órbita na matéria vizinha.
- O post diz que o modelo "ignora" o arrasto; o artigo o compensa em parte, com o início fictício.

### Imagem do post
- O carimbo é 2025-06-03 03:04: 3 de junho, 3h04, e não 3 e 4 de junho. É posterior à tempestade do estudo; não pode ilustrá-la como se fosse ela.
- Não foi localizada como arquivo avulso no site da missão. O aspecto e a data são compatíveis com o vídeo das câmeras de campo largo divulgado pela NASA em 10/6/2025 (NASA/SwRI), que cobre do fim de maio ao início de junho; a página da NASA explica que o círculo tracejado é o campo do LASCO C3. Origem exata não confirmada.

### Endereços que não abriram
- CCMC (Scoreboard e DONKI), NOAA/SWPC e Zenodo: recusados pela rede da redação.

## 9. Imagens acrescentadas

Total: 16 (13 do artigo, 1 do post, 2 de acervo da NASA). As 13 do artigo foram extraídas de novo do PDF, com o mesmo recorte e resolução maior.

| Arquivo | Origem | Licença | Onde rende mais |
|---|---|---|---|
| fig14 | Post do Universe Today (NASA/SwRI) | Reprodução com crédito | Ao lado da qualidade dos dados preliminares. É de 3/6/2025: NÃO é a tempestade do estudo |
| fig15 | Quadro do vídeo do comunicado da NASA de 4/8/2026: https://science.nasa.gov/science-research/heliophysics/nasas-punch-sharpens-solar-storm-forecasting-in-first-test/ | Uso livre com crédito, normas da NASA; traz o emblema da missão no canto | Candidata a abertura: é a tempestade do estudo, com a frente marcada. Também ao lado da marcação manual |
| fig16 | Página da missão ACE: https://science.nasa.gov/mission/ace/ (a página não traz linha de crédito própria) | Ilustração oficial da NASA, uso livre com crédito | Ao lado da hora do choque e do aviso curto dado pelas sondas em L1 |

### Comunicado da NASA sobre este resultado (achado na busca de imagens)

A ficha diz que não há comunicado próprio. Há: "NASA's PUNCH Sharpens Solar Storm Forecasting in First Test", de Mara Johnson-Groh (NASA Goddard), 4/8/2026, no endereço da fig15. A página foi aberta e lida. O resultado foi apresentado naquela terça-feira na reunião científica do COSPAR, quando o artigo ainda estava em avaliação na Space Weather.

Falas de Craig DeForest, investigador principal da PUNCH (SwRI), no comunicado:
- "We thought PUNCH would be good at this, but it's a stunning result. To put it in perspective, this could be the space weather equivalent of going from a steam engine to a modern internal combustion engine."
- "We accomplished an order of magnitude better result than the state-of-the-art method with a really basic process, just informed by the fact that the coronal mass ejection could be tracked continuously across the solar system."

Cuidados: o comunicado diz "retroactively test" e "initial proof of concept test", mas também "predicted"; vale a ressalva de que foi depois do fato. Ele afirma que o modelo se estabilizou 12 horas após a partida e indicou chegada 8 horas depois; isso não fecha com a travessia de cerca de 30 horas do artigo. NÃO usar as 12 horas. A cadência de "four minutes" é a da missão; o estudo usou imagens a cada 8 minutos ou mais.
