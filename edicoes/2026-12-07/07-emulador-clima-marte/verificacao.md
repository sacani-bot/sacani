# VERIFICAÇÃO — matéria 07 (Mars 2.0, emulador do clima de Marte) · edição de 7 de dezembro de 2026

Checagem feita em 8 de dezembro de 2026 contra o PDF da versão 1 do artigo no arXiv (arXiv:2612.00007v1, 15 páginas, com tabela e figuras conferidas na imagem da página), a página do arXiv, o post do Astrobiology.com de 7 de dezembro, os resumos de Forget et al. (2013) e Wordsworth et al. (2013) no arXiv e buscas pontuais na web; "p. N" é a página N desse PDF, e "§N" é o N-ésimo parágrafo de texto da matéria, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 340 afirmações (perto de 280 valores numéricos, 19 trechos entre aspas e cerca de 40 nomes, instituições, datas, instrumentos e relações de causa e efeito).
- figuras.json: cerca de 35 afirmações (três legendas, três textos alternativos, três créditos, rótulos e páginas).
- editorial.json: cerca de 15 afirmações (título, linha fina, chamada para redes, fontes).
- fonte.json: cerca de 15 campos (autores, afiliações, veículo, identificadores, licença).
- Saldo: 7 erros ou imprecisões corrigidos no texto, 2 suavizações, 7 acréscimos de completude, 1 ajuste de atribuição de conta, 3 legendas corrigidas ou completadas e 1 metadado atualizado. Nenhuma citação entre aspas estava infiel; nenhum número central do artigo estava trocado.
- Validadores ao fim da checagem: `validar.py materia` APROVADO (5.715 palavras, 43 parágrafos, 3 figuras no texto, 0 erro, 0 aviso); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO (3 figuras); `validar.py fonte` APROVADO. Nenhum parágrafo passa de 160 palavras.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §24. Estava: "aproximadamente entre 228 e 235 kelvins [...] Isso dá algo entre 45 e 38 graus Celsius negativos". Ficou: "aproximadamente entre 226 e 236 kelvins [...] Isso dá algo entre 47 e 37 graus Celsius negativos". Motivo: medida no gráfico (escala de 3 K entre as marcas 228, 231 e 234), a curva preta do modelo desce a cerca de 227 K em 37,75° e a cerca de 226 K em 42°, e os picos chegam a cerca de 236 K; a faixa anterior cobria só as colunas da esquerda. Fonte: Figure 1, p. 4.
2. §22. Estava: "Calculada canal a canal e normalizada pela gêmea, vira o índice Rspec". Ficou: "Calculada canal a canal, promediada nos dez canais e só então normalizada pela gêmea, vira o índice Rspec". Motivo: o artigo diz que a distância espectral é "averaged across the ten channels before normalization"; a redação anterior sugeria normalização canal a canal. Fonte: p. 3.
3. §22. Estava: "logaritmo da razão entre as potências". Ficou: "logaritmo decimal da razão entre as potências". Motivo: a definição usa "log10". Fonte: p. 3.
4. §8. Estava: "varia de forma caótica, como mostraram Jacques Laskar e colegas em 2004". Ficou: "varia de forma caótica, como se sabe desde 1993 e detalhou um estudo de 2004 de Jacques Laskar e colegas". Motivo: o caráter caótico da obliquidade marciana foi demonstrado em 1993 (Laskar e Robutel, na Nature; Touma e Wisdom, em paralelo); o estudo de 2004, citado pelo artigo como referência [5], detalha essa difusão caótica. Fonte: referência [5], p. 6; contexto externo.
5. §15. Estava: "Sigma 1,00 é a superfície". Ficou: "Sigma de cerca de 1,00 fica junto à superfície". Motivo: o artigo dá "σ ≈ 1.00 [...] near-surface". Fonte: p. 2.
6. §28. Estava: "A fase do ciclo resistiu melhor, com o pico dentro de 3 graus de longitude solar". Ficou: "com erro de no máximo 3 graus de longitude solar". Motivo: o artigo fala em erro de fase ("phase error stays within 3°"). Fonte: p. 3–4.
7. §33. Estava: "atravessar as duas lacunas, alimentada só pela radiação solar sintetizada". Ficou: "atravessar as duas lacunas, sem nenhum dado observado, apenas com a radiação solar sintetizada como forçamento". Motivo: o artigo diz que o modelo "receives synthesized incoming solar radiation as forcing"; a rede também usa a própria previsão e a topografia, de modo que "só" era impreciso. Fonte: p. 3.
8. §41. Estava: "O desafio maior pode estar na química do ar". Ficou: "na composição do ar". Motivo: o artigo fala em "atmospheric compositions", não em química. Fonte: p. 5.

### Suavização

9. §11. Estava: "O número não indica versão anterior, e o artigo não menciona nenhum Mars 1.0". Ficou: "Pela explicação dos autores, o número vem dessa homenagem, e o artigo não menciona nenhum Mars 1.0". Motivo: o artigo só diz que o nome homenageia o Earth-2; afirmar categoricamente que não houve versão anterior ia além da fonte. Fonte: p. 2.
10. §38. Estava: "Houve episódios assim em 2001, em 2007 e em 2018". Ficou: "Nas últimas décadas, houve episódios assim em 2001, em 2007 e em 2018, entre outros". Motivo: a lista não é exaustiva (houve tempestades globais na década de 1970, por exemplo). Contexto externo.

### Completude

11. §23. Acrescentado: "com 1,10 a 1,28 em 25° e 1,25 a 1,35 em 33,5°" (Rspec por obliquidade dentro do domínio). Fonte: Table 1, p. 4.
12. §12. Acrescentado: "e esse modelo já sustentou na Terra simulações estáveis de um ano inteiro" (o DLWP-HEALPix "demonstrates stable, physically realistic year-long rollouts"). Fonte: p. 1.
13. §14. Acrescentado: "Comparação parecida, lembram os autores, já é usada com emuladores do clima da Terra". Fonte: p. 3 (referência [15]).
14. §18. Acrescentado: "que segue o de emuladores da Terra" (o currículo multipasso). Fonte: p. 2.
15. §31. Acrescentado: "com o mesmo calendário de taxa de aprendizado do fim do pré-treino" ("same post-ramp learning-rate schedule"). Fonte: p. 2.
16. §28. Estava: "reconhece que não há intervalos de confiança formais para todos os experimentos". Ficou: "reconhece que os resultados trazem faixas entre sementes, mas não intervalos de confiança formais nem testes de significância estatística para todos os experimentos". Fonte: lista de verificação, item 7, p. 11.
17. §40. Estava: "Creative Commons no das bases da OpenMARS e Apache 2.0 no do PhysicsNeMo". Ficou: "a licença Creative Commons CC BY-NC-ND 4.0 no das bases padrão da OpenMARS dos anos marcianos 24 a 32 e Apache 2.0 no da implementação do DLWP-HEALPix no PhysicsNeMo". Fonte: lista de verificação, item 12, p. 13.

### Contexto externo acrescentado

18. Nenhum fato externo novo entrou no texto além da data de 1993 do item 4, que corrige uma atribuição (ver seção 3).

### Metadados

19. §29. Estava: "e por isso o planeta recebe, no ponto mais próximo do Sol, cerca de 45% mais luz que no mais distante, contra cerca de 7% na Terra". Ficou: "e por isso, pelas contas da reportagem, o planeta recebe [...]". Motivo: as porcentagens são conta da redação, não estão na fonte (ver seção 5).
20. §12. "numa conta simples da reportagem" passou a "pelas contas da reportagem" (mesmo sentido; ajuste para manter o parágrafo abaixo de 160 palavras).
21. figuras.json, fig01 (Figure 1). Acrescentado "(laranja na temperatura, azul no vento)", como na legenda original. Fonte: p. 4.
22. figuras.json, fig02 (Table 1). Estava: "12 partidas por semente de treino [...] células com a faixa das medianas por semente". Ficou: "12 pontos de partida por semente de treino [...] células com a faixa das medianas por semente, calculadas ao longo de cinco anos marcianos e só nas simulações estáveis". Motivo: "partidas" era ambíguo, e a legenda omitia duas condições da legenda original. Fonte: p. 4.
23. figuras.json, fig03 (Figure 2). Acrescentado que o traço grosso é a "média móvel de um décimo de ano marciano", que o emulador "não reproduz a variação de um ano para outro causada pela poeira" e que MY28 é o "ano marciano 28 (MY28), de 2007". Fonte: p. 5; o ano de 2007 é contexto externo de alta confiança.
24. editorial.json: "estimativa_palavras" de 5.594 para 5.715, o número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado, conferido pela checagem; onde indicado, confirmado em fonte primária):

1. Sonda Mariner 9 fotografou as redes de vales em 1971 e 1972 (§1); vales concentrados nas terras altas do sul (§1, §43).
2. Períodos Noachiano, Hesperiano e Amazoniano, datados pela contagem de crateras (§5).
3. Perseverance pousou em fevereiro de 2021 na cratera Jezero, junto a um delta; Curiosity chegou em 2012 à cratera Gale, onde achou rochas de fundo de lago (§5, §43).
4. Distância de Marte ao Sol, cerca de 1,52 vez a da Terra, e luz recebida, cerca de 43% (§7; conta na seção 5).
5. Conclusões de Forget et al. (2013) e Wordsworth et al. (2013), ambos na Icarus (§7): conferidas nos resumos originais no arXiv ("a CO2 atmosphere could not have raised the annual mean temperature above 0°C anywhere on the planet"; "conditions are too cold to allow long-term surface liquid water").
6. Obliquidade da Terra, cerca de 23,4°, entre 22,1° e 24,5°, em ciclos de cerca de 41 mil anos, estabilizada pela Lua; obliquidade atual de Marte, cerca de 25,2°; Milutin Milanković, sérvio (§8).
7. Ano marciano de cerca de 687 dias terrestres, ou 668,6 sóis; sol de 24 h 39 min (§9).
8. Generic PCM como versão genérica do modelo do Laboratoire de Météorologie Dynamique, de Paris, também usada para exoplanetas (§9).
9. Referência [12] (Lam et al., 2023) é o GraphCast, do Google DeepMind; o AIFS é o sistema de previsão por IA do ECMWF (§10); o ERA5 é a reanálise do ECMWF (§30).
10. NVIDIA sediada em Santa Clara; Earth-2 como plataforma de simulação do tempo e do clima com IA (§2, §11).
11. Efeito borboleta associado a Edward Lorenz (§14).
12. HEALPix criada para mapas da radiação cósmica de fundo e usada pelo Planck, da ESA; 12 regiões-base (§16).
13. U-Net criada para segmentar imagens biomédicas (§17; o título da referência [27], p. 7, confirma).
14. TES a bordo da Mars Global Surveyor e MCS a bordo da Mars Reconnaissance Orbiter, ambas da NASA (§30).
15. Numeração dos anos marcianos proposta por Clancy e colegas em 2000, com início em abril de 1955; anos 27 a 32 entre março de 2004 e junho de 2015 (§32; conta na seção 5).
16. Conjunção solar: Marte passa por trás do Sol visto da Terra (§33).
17. Tempestades globais de poeira de 2001, 2007 e 2018; a de 2007 reduziu a energia dos robôs Spirit e Opportunity; a de 2018 encerrou a missão do Opportunity (§38, §36, legenda da fig03).
18. GPU A100 lançada pela NVIDIA em 2020 para centros de dados (§39).
19. NERSC como centro de supercomputação do Departamento de Energia dos EUA (§40; o próprio agradecimento, p. 6, diz "a Department of Energy User Facility").
20. Absorção induzida por colisão entre H₂ e CO₂ e os trabalhos de Ramirez et al. (2014) e Wordsworth et al. (2017), ambos na lista de referências do artigo (§41).
21. Temperatura média da Terra de cerca de 15 °C; congelamento da água a 273 K (§24).
22. NeurIPS como um dos principais encontros de aprendizado de máquina; workshops com avaliação mais leve (§2; conforme a ficha de apuração).
23. Áreas do Paraná (cerca de 199 mil km²) e de São Paulo (cerca de 248 mil km²) (§12).

Confiança média (confirmada só por resumo de busca na web ou por título de referência):

24. Demonstração da obliquidade caótica de Marte em 1993, por Laskar e Robutel e por Touma e Wisdom (§8): confirmada por resultados de busca (Nature 361, 1993; tese de Touma no MIT), sem leitura do texto integral.
25. OpenMARS produzida na Open University, no Reino Unido, apoiada em dados do TES e do MCS (§30): confirmada pelo repositório de dados da Open University e por resumo de busca; o próprio artigo nomeia TES e MCS (p. 3).
26. Área do Espírito Santo, cerca de 46.074 km², segundo o IBGE (§16): confirmada por resumo de busca.
27. O trabalho de 2026 de K. R. Karpenko e colegas (referência [4]) descrito apenas pelo título (§6); artigo não lido.

## 4. Pendências para o editor humano

1. Valores lidos em gráficos, não escritos no texto da fonte: temperatura média global do Marte primitivo simulado entre cerca de 226 e 236 K e vento zonal entre cerca de −0,5 e 1,3 m/s (Figure 1, §24); temperatura média global da OpenMARS entre cerca de 196 e 214 K e viés da temperatura perto de −1 K (Figure 2, §37). As conversões para Celsius e a comparação "uns 20 a 30 graus abaixo" (§37) derivam dessas leituras.
2. Resolvida na auditoria final: o dossiê (seção 2, leitura da Figure 1) registrava a faixa antiga de 228 a 235 K e passou a registrar 226 a 236 K, a faixa remedida na checagem.
3. Licença e direitos das figuras: a versão do arXiv está sob a licença não exclusiva de distribuição do arXiv, que não é licença aberta; as duas figuras e a tabela entram com o crédito "reprodução para fins jornalísticos". A Figure 2 plota dados da OpenMARS, cujas bases estão sob CC BY-NC-ND 4.0 (p. 13). A tabela entra como imagem por decisão da ficha de apuração.
4. Estágio de publicação que pode mudar: trabalho aceito no workshop Sim2Science da NeurIPS 2026, versão 1 do arXiv datada de 14 de outubro de 2026, embora o número 2612 indique divulgação em dezembro. Pode haver nova versão no arXiv até o workshop.
5. Inferências da redação mantidas no texto, todas sinalizadas ou plausíveis, mas não escritas pela fonte: "canais internos que diminuem de 256 para 128 e 64 nas escalas mais grosseiras" (§17, leitura de "inverted channel layout"); "prevê só a mudança em relação ao passo anterior" (§17, leitura de "normalized residuals"); "marca de um erro sistemático" e "diferença de 0,7% que separa a gêmea do modelo original" (§27, leitura de "0.7% twin reference"); os "dois pontos" da leitura do método (§40); "o salto está nas outras diferenças" (§29).
6. Contas da reportagem que dependem de suposições não declaradas no artigo: que a configuração do Marte primitivo usa a distância média atual ao Sol e o ano de 668,6 sóis (§7, §28); que a grade de 32 × 32 tem 32 intervalos de latitude (§12); o total de dados de pré-treino por trás dos 8% não está escrito no artigo.
7. A identidade entre o K. R. Karpenko da referência [4] e o primeiro autor, Kartik Karpenko, não está confirmada; a matéria não a afirma.
8. Inconsistência aparente na fonte, sem explicação no artigo: a lacuna de 180 sóis atribuída a uma conjunção solar é bem mais longa que o apagão típico de uma conjunção (cerca de duas semanas). O número foi mantido como está.
9. Endereços que não abriram: segundo o dossiê, a consulta aos metadados do DOI 10.1029/2025JE009478 (referência [4]) não abriu.
10. Contexto confirmado só por resumo de busca: itens 24 a 26 da seção 3.
11. Versão conferida: arXiv:2612.00007v1, PDF de 15 páginas (texto nas p. 1–5, referências nas p. 6–8, lista de verificação da NeurIPS nas p. 9–15).
12. Acréscimos da revisão de texto, feita depois da checagem, que não estão na fonte e foram conferidos só na auditoria final, como conhecimento geral: a razão da datação por crateras ("uma superfície mais velha acumula mais impactos", §5 da versão final); o que acontece dentro de uma caixa do modelo climático "entra no cálculo só de forma aproximada, por médias e estimativas" (§13 final; frase reescrita pela auditoria); o ano de validação "usado para acompanhar o aprendizado" (§14 final; o artigo não diz para que serviu esse ano no pré-treino, e a glosa segue a prática usual); e as glosas de jargão de aprendizado de máquina dos §2, §3, §10, §19, §22 e §23 finais.
13. Postagem curta: "Pelas contas da reportagem", o ciclo completo de obliquidade caberia em menos de 20 dias de uma A100, contra 58 anos do modelo num núcleo. É conta da redação (seção 5, item 23), com 19,9 dias, perto do limite de 20.
14. Fora da convenção, dentro do validador: os parágrafos 14 e 16 do corpo da postagem têm 53 palavras (a convenção é de 40 a 50; o limite do validador, 60), e o terceiro parágrafo do meta-texto do kit tem 45 palavras (convenção de 20 a 40; limite de 48).

## 5. Contas refeitas

1. Luz em Marte: distância média de 1,524 UA; 1 ÷ 1,524² = 0,4305, ou cerca de 43% (§7).
2. Topo da atmosfera do Marte primitivo: 1.361 W/m² × 0,75 × 0,4305 = 439 W/m², cerca de 440; 439 ÷ 1.361 = 0,32, cerca de um terço (§7).
3. Aceleração: 8 h × 3.600 s = 28.800 s; 28.800 ÷ 27 = 1.067, coerente com "cerca de 1.070 vezes" (§39).
4. Caixas de ar: 32 × 32 × 15 = 15.360 (§12).
5. Tamanho de uma caixa no equador: circunferência equatorial 2π × 3.396 km = 21.339 km; ÷ 32 = 667 km; meio meridiano π × 3.390 km = 10.648 km; ÷ 32 = 333 km; área 667 × 333 ≈ 222 mil km², entre o Paraná (cerca de 199 mil km²) e São Paulo (cerca de 248 mil km²) (§12).
6. Pixels HEALPix: 12 × 16² = 3.072; superfície de Marte 4π × 3.389,5² = 144,4 milhões de km²; ÷ 3.072 = 47,0 mil km², pouco mais que o Espírito Santo, 46,1 mil km² (§16).
7. Ano marciano em sóis e passos: 668,6 sóis × 4 passos por sol = 2.674 passos; × 5 anos = 13.372, "mais de 13 mil" (§20).
8. Horizonte do currículo: 12 passos × 1/4 de sol = 3 sóis (§18).
9. Faixa espectral: 1 ÷ 0,3 = 3,33 anos marcianos, "pouco mais de três anos"; 668,6 ÷ 6 = 111 sóis (§22).
10. Interpolação: (25 + 33,5) ÷ 2 = 29,25 (§25); RAUC de 1,22 a 1,27 equivale a área de 22% a 27% maior que a da gêmea (§25).
11. Extrapolação: 37,75 − 33,5 = 4,25; 42 − 33,5 = 8,5; 33,5 − 25 = 8,5 (§26).
12. Amortecimento contra a gêmea: 6% ÷ 0,7% = 8,6; 9% ÷ 0,7% = 12,9; "cerca de dez vezes" (§27).
13. Estabilidade: 36 + 35 + 35 + 36 + 32 = 174; 5 × 36 = 180; 32 ÷ 36 = 88,9%, "cerca de 89%" (§28).
14. Fase: 3° ÷ 360° × 668,6 sóis = 5,6 sóis, "menos de seis sóis" (órbita circular) (§28); 0,4° ÷ 360° × 668,6 = 0,74 sol, "menos de um sol, em média" (§35).
15. Pressão: 1.000 mbar ÷ 6 mbar = 167, "umas 170 vezes" (§29).
16. Insolação no periélio e no afélio: ((1 + 0,093) ÷ (1 − 0,093))² = (1,2051)² = 1,452, cerca de 45% a mais; Terra, ((1 + 0,0167) ÷ (1 − 0,0167))² = 1,069, cerca de 7% (§29).
17. Dados de ajuste: 1,68 ano marciano × 686,98 dias ÷ 365,25 = 3,16 anos terrestres, "pouco mais de três" (§31); conferência interna: 4.505 amostras ÷ 4 ÷ 668,6 = 1,68 ano marciano.
18. Menor subconjunto: 4.505 ÷ 2⁵ = 140,8, ou 141 amostras; 141 ÷ 4 = 35,25 sóis × 1,0275 dia = 36,2 dias, "pouco mais de um mês" (§32).
19. Lacuna: 720 sóis × 1,0275 = 739,8 dias = 2,03 anos, "pouco mais de dois anos terrestres" (§33).
20. Registro de teste: 5,97 anos marcianos × 1,8808 = 11,2 anos terrestres, "cerca de 11" (§34).
21. Anos marcianos 27 a 32: o ano 1 começa em 11 de abril de 1955; somando 26 × 686,97 dias chega-se a 5 de março de 2004 (início do ano 27), e somando 32 × 686,97 dias, a 18 de junho de 2015 (início do ano 33) (§32).
22. Distância espectral em fatores: 10^0,71 = 5,1 e 10^0,34 = 2,2, "cerca de cinco vezes" e "pouco mais de duas vezes", em média geométrica (§35).
23. Ciclo de obliquidade: 120.000 anos terrestres ÷ 1,8808 = 63.802 anos marcianos; × 27 s = 1.722.654 s = 19,9 dias de A100; × 8 h = 510.416 h = 58,2 anos de um núcleo (§39).
24. Temperaturas: 226 K − 273,15 = −47,2 °C; 236 K − 273,15 = −37,2 °C; 15 − (−37) = 52, "mais de 50 graus" abaixo da Terra (§24); 196 K = −77,2 °C e 214 K = −59,2 °C (§37).
25. Leituras de gráfico (por medida de pixels contra as marcas dos eixos): Figure 1, 23,3 pixels por kelvin entre as marcas de 228, 231 e 234 K, curvas entre 226,2 e 236,1 K; vento entre −0,44 e 1,30 m/s. Figure 2, 10,55 pixels por kelvin entre as marcas de 195 e 215 K, curva preta entre 196,4 e 214,2 K; viés tracejado entre cerca de −0,5 e −1,6 K.

## 6. Figuras

1. fig01 (Figure 1, p. 4): a imagem é o recorte integral da figura, com legenda de cores, cinco colunas (25°, 29,25°, 33,5°, 37,75° e 42°) e duas fileiras (temperatura da superfície em K; vento zonal junto ao solo em m/s). A legenda em português confere com a original e com a imagem; acrescentada a correspondência de cores (laranja na temperatura, azul no vento). O amortecimento descrito ("a curva laranja oscila menos que a preta" nas duas colunas da direita) é visível. Marcador [[FIGURA:fig01]] logo depois do §24, que descreve o painel: posição correta.
2. fig02 (Table 1, p. 4): recorte da tabela sem retoque; os valores da imagem conferem com o texto da p. 3 e com a matéria (§23, §25 a §28). Legenda corrigida ("pontos de partida") e completada com as condições da legenda original (medianas em cinco anos marcianos, só simulações estáveis). Texto alternativo correto (cinco linhas, seis colunas). Marcador [[FIGURA:fig02]] depois do §28, fecho do bloco que discute os números da tabela (§25 a §28): posição correta.
3. fig03 (Figure 2, p. 5): recorte integral, com as duas fileiras, as faixas cinzentas das lacunas, as escalas de erro à direita e a anotação "MY28 global dust storm". Legenda completada com a média móvel de um décimo de ano marciano, a variabilidade de ano para ano guiada pela poeira e a explicação de MY28. Marcador [[FIGURA:fig03]] entre o §36, que introduz o gráfico de quase seis anos, e o §37, que o descreve: posição correta.
4. Créditos das três figuras no formato da ficha de apuração: "Crédito: Karpenko et al. (2026), workshop Sim2Science da NeurIPS 2026 (aceito), arXiv:2612.00007 · reprodução para fins jornalísticos". Nenhuma legenda cita outra figura pelo número do artigo.

## 7. Rodadas finais

Auditoria final feita em 8 de dezembro de 2026, de novo contra o PDF da versão 1 do arXiv (arXiv:2612.00007v1).

Numeração. Os números de parágrafo (§) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.715 palavras, 43 parágrafos). A revisão de texto veio depois, dividiu três parágrafos e moveu frases, e a versão final tem 46 parágrafos. Correspondência: os §1 a §9 da checagem continuam §1 a §9; os §10 a §12 viraram os §10 a §13 (a frase do tropeço do aprendiz passou para o §11, o nome Mars 2.0 para o §12, os dados de treino e as caixas de ar para o §13); os §13 a §16 viraram os §14 a §17; o §17 virou os §18 e §19; os §18 a §30 viraram os §20 a §32; o §31 virou os §33 e §34 (a frase da numeração dos anos marcianos, de Clancy e colegas, saiu do §32 e foi para o §34); os §32 a §43 viraram os §35 a §46.

O que a revisão de texto mudou. Reescreveu frases em quase todos os parágrafos (cerca de 60 trechos), partiu frases longas, trocou verbos de atribuição ("escrevem os autores" por "admite o grupo", "explica o artigo", "afirmam os pesquisadores", "adverte o artigo", "anotam os pesquisadores no fecho do trabalho") e acrescentou cerca de 250 palavras, quase todas glosas de termos técnicos (aprendizado de máquina, aprendizado profundo, emulador, modelo autorregressivo, reanálise, validação, convolução dilatada, ConvNeXt, função de ativação, desvio padrão, raiz do erro quadrático médio, RAUC, "verdade", excentricidade) e duas frases de contexto geral (datação por crateras, §5; o que acontece dentro de uma caixa do modelo, §13). Também tirou "cerca de" de alguns valores de contexto (23,4°, 41 mil anos, 687 dias, 111 sóis, 25,2°, 7%) e trocou "0,36" e "0,90" da amplitude por "36%" e "90%".

Conferência dessas frases contra a fonte. As 19 citações entre aspas da versão checada continuam idênticas, e a única nova é a palavra "verdade", que traduz "truth" (p. 3). Nenhum número mudou de valor. Os trechos alterados com número, unidade, nome, data, citação, relação de causa ou grau de certeza foram conferidos um a um com o PDF; as oito correções e as duas suavizações da checagem (seção 2) seguem no texto. Mudaram de sentido, e foram corrigidos, dois trechos:

1. §7 final. Estava: "recebe hoje 43% da luz que chega ao nosso planeta". Ficou: "recebe hoje cerca de 43% da luz". Motivo: é conta da redação com a distância média (seção 5, item 1), e a revisão tinha tirado a aproximação que a checagem deixou.
2. §13 final, frase nova da revisão. Estava: "Tudo o que acontece dentro de uma delas, de uma brisa de encosta a uma nuvem isolada, entra no cálculo apenas como média". Ficou: "entra no cálculo só de forma aproximada, por médias e estimativas". Motivo: num modelo climático, o que é menor que a caixa é representado por parametrizações, estimativas feitas a partir das médias, e não só pela média.

Os demais trechos mantêm o sentido da versão checada: "menos de 20 dias" de uma A100 para um ciclo de obliquidade confere com a conta de 19,9 dias (seção 5, item 23); "mais de 11 anos terrestres" confere com 11,2; "quase 89%" confere com 32 de 36; "parou de cair a partir de aproximadamente 0,4 ano marciano" traduz "decreases and levels off beyond roughly 0.4 Mars years" (p. 4); "O artigo calcula uma aceleração na casa de 1.070 vezes" confere com "a ∼1070× wall-clock speedup" (p. 4).

Auditoria da postagem curta e do kit. Todos os números, nomes, datas e citações de post-blog.md e de kit.json foram conferidos com a matéria e o PDF; as duas citações da postagem são fiéis e curtas, as aspas são curvas, a linha da revista segue a ficha de apuração, e o "Saiba mais" aponta para o DOI do arXiv que está em fonte.json. Correções:

3. Postagem, parágrafo 14. Estava: "pouco mais de três anos terrestres e 8% dos dados do primeiro treino". Ficou: "pouco mais de três anos terrestres, o equivalente a 8% do primeiro treino". Motivo: a frase podia ser lida como se o ajuste usasse parte dos dados do treino original; o artigo fala em reanálise "equivalent to 8% of the pretraining data" (p. 1).
4. Postagem, parágrafo 16. Estava: "Nesse ritmo, um ciclo completo de inclinação do eixo [...] caberia em menos de 20 dias". Ficou: "Pelas nossas contas, um ciclo completo [...]". Motivo: a projeção é conta da redação, não está no artigo.
5. Postagem, parágrafo 17. Estava: "Como o clima real do Marte antigo é desconhecido". Ficou: "Como a atmosfera real do Marte antigo é desconhecida". Motivo: o artigo diz "the actual atmosphere of early Mars is unknown" (p. 5), e a frase introduz a citação.
6. Postagem, fecho. Estava: "Os próximos passos levam a rede a ciclos inteiros de inclinação e a atmosferas com outros gases, como o hidrogênio". Ficou: "O próximo passo é um ciclo inteiro de inclinação, e atmosferas com outros gases, como o hidrogênio, talvez venham depois". Motivo: o ciclo de obliquidade é trabalho futuro declarado, mas outras composições atmosféricas aparecem no artigo só como desafio possível ("may be harder still", "could help", p. 5), não como plano.
7. kit.json, segundo parágrafo do meta-texto. Estava: "encolhe em 6% a 9% o ciclo anual da temperatura da superfície". Ficou: "encolhe em 6% a 9% a amplitude do ciclo anual". Motivo: a porcentagem se refere à amplitude (Table 1, p. 4).
8. kit.json, terceiro parágrafo do meta-texto. Estava: "ajustada com 8% dos dados do treino original". Ficou: "ajustada com uma reconstrução do tempo marciano baseada em sondas, num volume de 8% do treino original". Motivo: o mesmo do item 3.
9. Contagens gravadas: estimativa_palavras (editorial.json) de 5.958 para 5.965 e seo.contagem_palavras (kit.json) de 823 para 824, os números do validador depois das correções.

Título SEO, alternativos, linha fina, meta-descrição, manchete, chamada e briefing não pedem correção: nenhum apresenta simulação como observação, e o terceiro parágrafo do meta-texto avisa que é simulação. A palavra-chave "clima de Marte" e as quatro secundárias aparecem na postagem.

Metadados. tags_blog (editorial.json) e tags_maiusculas (kit.json) são a mesma lista de 30 itens em maiúsculas; veiculo_curto e licenca_curta estão em fonte.json e podem ser publicados; os três créditos de figura trazem autores, ano, workshop e estágio (aceito), identificador do arXiv e "reprodução para fins jornalísticos"; nenhuma legenda cita figura pelo número do artigo; nenhum arquivo da pasta traz caminho de máquina ou anotação de trabalho. O dossiê passou a registrar a faixa de 226 a 236 K da Figure 1 (pendência 2, resolvida).

Alterado por último sem nova conferência independente: só as correções desta auditoria (itens 1 a 9 acima), conferidas contra o PDF no momento da edição, sem segunda leitura. Depois delas, só se rodaram os validadores.

Estado final: reportagem com 5.965 palavras, 46 parágrafos e 3 figuras; corpo da postagem com 824 palavras em 18 parágrafos; postagem contando tudo (corpo, intertítulo, linha da revista e "Saiba mais") com 848 palavras; validadores fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso.

- Revisão final da edição: kit.json, chamada do meta-texto, passou a dizer que as oito horas do modelo valem "num único núcleo de processador" (p. 4, seção 4.3: "∼8 hours on one AMD EPYC CPU core"); post-blog.md, lide, passou a dizer "um modelo climático do Marte antigo" e "que o modelo calcula em umas oito horas num núcleo de processador", pela mesma base; post-blog.md, parágrafo 16, trocou "Pelas nossas contas" por "Pelas contas da reportagem" (conta da redação em terceira pessoa) e "um expediente de trabalho" por "um expediente inteiro", para manter o total contando tudo em 850; materia.md, §24 final, passou a "pouco mais de três anos marcianos" (1 ÷ 0,3 = 3,33 anos marcianos, seção 5, item 9); materia.md, §30 final, passou a "num ano de 668,6 sóis", o valor do §9 final e da seção 5, item 14; contagens regravadas: estimativa_palavras (editorial.json) de 5.965 para 5.966 e seo.contagem_palavras (kit.json) de 824 para 826; a pendência 13 da seção 4 passou a citar a forma nova.
- Estado final: reportagem com 5.966 palavras, 46 parágrafos e 3 figuras; corpo da postagem com 826 palavras em 18 parágrafos; postagem contando tudo (corpo, intertítulo, linha da revista e "Saiba mais") com 850 palavras; validadores fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso.
- Revisão final da edição (conferência entre as matérias): fonte.json, veiculo_curto, passou a separar o arXiv com " · arXiv", o padrão das outras matérias aceitas da edição, e os créditos das figuras em figuras.json seguem com ", arXiv:2612.00007", o formato de crédito; editorial.json, papel da fonte principal, deixou de dizer "origem de todos os dados" e passou a separar os dados do estudo, as citações, as duas figuras e a tabela (do PDF) do contexto histórico e de referência (seção 3, com conhecimento consolidado, buscas na web e fontes de contexto) e das contas da redação (seção 5); materia.md, §19 final, passou a explicar a sigla, "do tipo GELU, sigla inglesa de unidade linear de erro gaussiano, com teto" (p. 2: "capped GELU activations [29]"; referência 29, Hendrycks e Gimpel, "Gaussian error linear units (GELUs)"), e o parágrafo foi de 95 para 103 palavras; contagem regravada: estimativa_palavras (editorial.json) de 5.966 para 5.974.
- Estado final: reportagem com 5.974 palavras, 46 parágrafos e 3 figuras; corpo da postagem com 826 palavras em 18 parágrafos; postagem contando tudo (corpo, intertítulo, linha da revista e "Saiba mais") com 850 palavras; validadores fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso.
