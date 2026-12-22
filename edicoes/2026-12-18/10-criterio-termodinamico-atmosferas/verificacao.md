# VERIFICAÇÃO — matéria 10 (critério termodinâmico para a atmosfera de super-Terras e mini-Netunos) · edição de 18 de dezembro de 2026

Checagem feita em 22 de dezembro de 2026 contra o texto integral do preprint arXiv:2612.22729v2 (versão 2, de 17 de dezembro de 2026, 17 páginas), o registro do arXiv (datas, comentários e licença), a versão 1 (só para a frase do resumo copiada pelo post) e o post do Astrobiology.com; "p. N" é a página N do PDF da versão 2. Parágrafos citados como §N contam só os parágrafos de texto da matéria final (sem os marcadores de figura).

## 1. Quanto foi conferido

- materia.md: cerca de 290 afirmações conferidas (números, unidades, datas, nomes, atribuições, citações diretas, relações de causa e efeito e contas da reportagem).
- figuras.json: cerca de 75 afirmações (11 legendas, 11 textos alternativos, créditos, páginas e rótulos), com cada imagem aberta e comparada com a legenda original.
- editorial.json e fonte.json: cerca de 30 afirmações (título, linha fina, chamada, tags, fontes, veículo, datas, identificadores e licença).
- Total aproximado: 395 afirmações.
- Saldo: 5 erros ou imprecisões corrigidos (3 no texto, 2 nas figuras), 4 suavizações, 15 acréscimos de completude no texto e 3 legendas completadas, nenhum contexto externo novo acrescentado ao texto (3 confirmações de contexto viraram fontes em editorial.json), 2 correções de metadados.
- Nenhuma citação direta errada: as 12 citações entre aspas são traduções fiéis de frases da fonte.
- Validadores ao fim: materia APROVADO (6.510 palavras, 50 parágrafos, 11 figuras, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO (11 figuras); fonte APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §3. Estava: "Esse envelope pesa pouco, vários por cento da massa do planeta segundo o trabalho de Lopez e Fortney (2014)". Ficou: "vários por cento da massa do núcleo, segundo o trabalho de Lopez e Fortney (2014)". Motivo: no artigo, os "vários por cento" dos mini-Netunos são a fração X = Matm/Mcore, massa do envelope dividida pela do núcleo (p. 4; eixo da Figura 2, p. 5).
2. §33. Estava: "porque o parâmetro de aquecimento cresce com o inverso do quadrado da massa da atmosfera; a mesma luminosidade, dividida por cada vez menos gás, entrega cada vez mais energia por quilo". Ficou: "...com o inverso do quadrado da massa da atmosfera: com menos gás, a densidade na RCB cai, o calor atravessa a camada de cima com mais facilidade e o envelope irradia mais, e essa luminosidade maior ainda se divide por cada vez menos gás". Motivo: a luminosidade não é a mesma; pelo artigo L = ℓ/Matm (Eq. 24, p. 9; Eq. 4, p. 3, L inversamente proporcional à densidade na RCB). Com luminosidade constante, H cresceria só com 1/Matm, e não com 1/Matm² (legenda da Figura 8, p. 12).
3. §31. Estava: "quase todo o mapa aparece em azul-escuro, de perda quase total". Ficou: "quase todo o mapa aparece em tons de azul, de perda quase total". Motivo: no painel de 2 massas terrestres, abaixo de X ≈ 10⁻⁴, o mapa é azul-médio e azul-claro (fração retida entre 10⁻⁵ e 10⁻³), ainda dentro da hachura de perda (Figura 5, p. 11).
4. figuras.json, fig04, legenda. Estava: "a densidade do disco fica constante até 3 milhões de anos e então cai, de forma exponencial (linha cheia) ou mais suave, em curva sigmoide (tracejada)". Ficou: "na versão exponencial (linha cheia), fica constante até 3 milhões de anos e então despenca; na versão sigmoide (tracejada), começa a cair antes, desce de forma mais suave e passa pela metade do valor inicial aos 3 milhões de anos". Motivo: a forma sigmoide do artigo, S = [1 + e^((t − td)/τ)]⁻¹, vale 0,5 em td e começa a cair antes de 3 milhões de anos, como mostra o painel esquerdo da Figura 4 (p. 6).
5. figuras.json, fig03, texto alternativo. Estava: "quatro linhas que descem suavemente". Ficou: "cinco linhas". Motivo: a própria descrição enumera cinco linhas (amarela, preta tracejada, azul-clara, roxa e preta), e a Figura 3 (p. 5) tem cinco.

### Suavização

6. §22. Estava: "o autor afirma que os resultados não dependem desse ponto de partida". Ficou: "o autor afirma que os resultados são pouco sensíveis ao instante e ao raio de partida". Motivo: a fonte diz "insensitive to the starting time and radius" (p. 8). No mesmo parágrafo, "muda o resultado só modestamente" virou "muda o pico do envelope e a fração final só modestamente", como no artigo (p. 6).
7. §40. Estava: "O modelo de Inamdar chega aos mesmos alguns por cento partindo de 11%". Ficou: "O de Inamdar chega a um valor comparável partindo de 11%". Motivo: a fonte diz "a comparable few percent" (p. 14), não o mesmo valor.
8. §42. Estava: "o que bate com o mapa". Ficou: "o que coincide com a leitura aproximada do mapa". Motivo: a coincidência é leitura de gráfico (Figura 11, p. 15), não número escrito na fonte.
9. §42. Estava: "a medida de Van Eylen e colegas admite valores entre −0,13 e −0,07". Ficou: "a barra de incerteza da medida de Van Eylen e colegas vai de −0,13 a −0,07". Motivo: precisão; a faixa é a barra de incerteza informada (−0,09, +0,02/−0,04), não um intervalo de valores "admitidos".

### Completude

10. §17. Acrescentado: em janelas longas, quem fixa o limiar de perda é o teto do calor do núcleo; na janela de milhões de anos do modelo dependente do tempo, é o limite de luminosidade (p. 4).
11. §24 (parágrafo novo, depois do §23). Acrescentados: a condição para o envelope acompanhar o disco durante a dispersão (tempo de perda menor que o tempo de queda do disco; envelopes assim se perdem com ele), o atraso que a dispersão impõe à perda (cerca de τ no caso exponencial, τ/2 numa rampa linear) e o teste de robustez dos critérios de transição (dividir ou dobrar não muda a fração retida nos quatro primeiros dígitos, em quatro casos) (p. 7 e 8).
12. §30. Acrescentadas as verificações parciais: a forma fechada do estágio de energia concorda com a integração a poucos por cento (p. 8); o contorno de energia reproduz os do mapa em 1 e 2 massas terrestres até a resolução da grade; em 4 a 8 massas terrestres, a versão de massa fixa do estágio de taxa acerta o contorno de 90% a poucos por cento e perde precisão nas frações menores (p. 10).
13. §34 (o antigo parágrafo dos casos particulares foi dividido em §34 e §35). Acrescentados da Tabela 2: a fase de envelope fino de Ginzburg e colegas (2016), com coeficiente de 5% a 10% contra cerca de 5% no original; no vento de Owen e Wu (2016), só a taxa do vento limita a perda; Misener e Schlichting (2021) concordam com o novo tratamento quando a RCB está a menos de cerca de 1,5 raio do núcleo (p. 13).
14. §37. Acrescentado o coeficiente 0,05 da fração de envelope de Gupta e Schlichting que a fórmula de Ginzburg e colegas só reproduz com disco de cerca de 30 milhões de anos (p. 13).
15. §39 (parágrafo novo, depois da Figura 10). Acrescentados: o tempo característico de perda coincide com a fórmula de Misener e Schlichting a dezenas de por cento perto de cinco raios do núcleo; a razão de cerca de 28 sai da comparação com o raio de fim da perda deles; o envelope acumulado até a dispersão concorda a dezenas de por cento com a fórmula deles para 1 a 8 massas terrestres a 1.000 K; crescimento com a raiz quadrada do tempo (opacidade constante) contra o expoente 0,4 de Lee e Chiang (2015), que exigiria opacidade dependente da densidade (p. 14).
16. §40. Acrescentada a densidade do gás no plano do disco no caso de Rogers e colegas, 4,2 × 10⁻⁴ kg/m³ (p. 14). Parágrafo enxugado para ficar abaixo de 160 palavras.
17. §42. Acrescentado que o expoente de cerca de 0,25 da relação massa–raio de Seager e colegas (2007) e a contribuição do envelope ao raio observado mudam as inclinações só um pouco (p. 15).
18. §43 (o antigo parágrafo da inclinação foi dividido em §42 e §43). Acrescentados: o critério de fim de perda de Gupta e Schlichting (2019) também aparece na integração; na massa de transição, a razão entre o raio de Bondi e o da RCB fica entre 24 e 26, para períodos de 3 a 100 dias; a massa de transição cai mais devagar do que cairia com essa razão fixa (p. 13).
19. §44. Acrescentado que, nos envelopes mais finos, a espessura cai para um décimo do raio do núcleo ou menos (p. 15).
20. §45. Acrescentado que a equação de estado e a opacidade só entram nas funções de estrutura e luminosidade do envelope, trocáveis sem mexer nas equações de energia e de taxa (p. 16).
21. §46. Acrescentados: o ponto sônico sai da esfera de Hill quando o raio de Bondi passa de duas vezes o de Hill (p. 16); para o planeta de referência, o termo de Hill deslocaria B̃ em +1,2 (p. 3).
22. §47 (o antigo parágrafo do apêndice foi dividido em §46 e §47). Acrescentados: em 8 massas terrestres e 3,5 dias, o termo de Hill triplica a fração retida e o limite do raio sônico a reduz em 37%, ambos acima da transição; em 12,3 dias e núcleos de 2,5 a 3,5 massas terrestres, o termo de Hill muda a fração retida em 0,4% a 0,8%; os resultados desse teste abaixo de 1% de envelope ficam fora da validade do modelo (p. 16 e 17, Tabela 3).
23. figuras.json, fig01, legenda: acrescentados as janelas das linhas pontilhadas (1 milhão e 3 bilhões de anos), os envelopes de 1%, 3% e 10% (linhas cheias, tracejadas e pontilhadas) e a linha cinza de Béthune e Rafikov (2019), em que B = 0 a um quinto do raio de Bondi (p. 4).
24. figuras.json, fig02, legenda: acrescentado o significado do fundo (laranja, perda; azul, retenção; janela de 1 bilhão de anos) (p. 5).
25. figuras.json, fig05, legenda: acrescentados a ausência do limite de taxa nos painéis de 1 e 2 massas terrestres (abaixo da superfície do núcleo) e as linhas finas de 10%, 50% e 90% de retenção (p. 11).

### Contexto externo acrescentado

Nenhum contexto externo novo entrou no texto. Três itens que já estavam na matéria foram confirmados em documento e ganharam fonte em editorial.json (ver item 27).

### Metadados

26. editorial.json, estimativa_palavras. Estava: 5733. Ficou: 6510 (número do validador depois das correções).
27. editorial.json, fontes. Acrescentados os resumos do arXiv consultados nesta checagem: Petigura et al. (2017), California-Kepler Survey I (arXiv:1703.10400); Owen e Wu (2013), arXiv:1303.3899; Lopez e Fortney (2013), arXiv:1305.0269.
- fonte.json conferido sem mudanças: autor único, sem afiliação; veículo, versões e datas (v1 em 14/12/2026, 17h20 UTC; v2 em 17/12/2026, 8h02 UTC); categoria astro-ph.EP com physics.geo-ph; DOI 10.48550/arXiv.2612.22729; licença CC BY 4.0, lida no registro do arXiv; 17 páginas, 11 figuras.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, confirmado em documento nesta checagem:
- Fulton e colegas (2017): 2.025 planetas do Kepler com raios do California-Kepler Survey; déficit de fator 2 ou mais na faixa de 1,5 a 2,0 raios terrestres; órbitas de menos de 100 dias; regimes de menos de 1,5 e de 2,0 a 3,0 raios terrestres (§2). Fonte: resumo do arXiv:1703.10375. Prenome Benjamin conferido na lista de autores.
- California-Kepler Survey com espectros obtidos no Observatório W. M. Keck (§2). Fonte: resumo do arXiv:1703.10400.
- Van Eylen e colegas (2018): 117 planetas, parâmetros estelares por asterossismologia, incerteza mediana de 3,3% no raio; inclinação −0,09 (+0,02/−0,04); sinal negativo compatível com a fotoevaporação e não com a formação tardia de planetas rochosos num ambiente pobre em gás (§20). Fonte: resumo do arXiv:1710.05398. Prenome Vincent conferido na lista de autores.
- Fotoevaporação desenvolvida por Owen e Wu e por Lopez e Fortney em 2013 (§7). Fontes: resumos do arXiv:1303.3899 (raios X e ultravioleta extremo) e do arXiv:1305.0269 (fotoevaporação, "vale de ocorrência").
- Eugene N. Parker, jovem professor da Universidade de Chicago em meados dos anos 1950, teoria que previu o vento solar; a NASA batizou a sonda Parker Solar Probe com o nome dele (§13). Fonte: página da missão Parker Solar Probe em science.nasa.gov.

Confiança alta, conhecimento consolidado, não conferido em documento nesta checagem:
- Keck fica no Havaí (§2); Kepler é telescópio da NASA (§2); Netuno com cerca de 3,9 raios terrestres (§3; 24.622 km/6.371 km = 3,86).
- Daniel Bernoulli, matemático suíço, publicou a Hydrodynamica em 1738 (§8); o raio de Bondi lembra o astrofísico Hermann Bondi (§11); o raio de Hill, o astrônomo americano George William Hill (§11).
- Índice adiabático de 7/5 de gás diatômico e massa molecular média de 2,35 de uma mistura de hidrogênio molecular e hélio (§14, §23); definições didáticas de entalpia, equilíbrio hidrostático, adiabático e temperatura de equilíbrio (§8, §10).
- Constantes usadas nas contas: distância Terra–Lua (384.400 km), massa da Lua (7,34 × 10²² kg), massa da atmosfera terrestre (cerca de 5,1 × 10¹⁸ kg), idade do Sistema Solar (4,57 bilhões de anos), unidade astronômica (149,6 milhões de km), 1 atm = 1,013 bar.

Confiança média: nenhum item.

## 4. Pendências para o editor humano

1. Inconsistência da fonte: a densidade do disco é calibrada para que o planeta de 5 massas terrestres tenha X = 0,1 no fim do disco (p. 6 e 14), mas a integração faz o planeta de referência sair da dispersão com X = 0,14 (p. 16; pico da Figura 4 perto de 0,13 a 0,14). A matéria usa os dois números, cada um no seu papel (§1, §22 e §25), como o artigo; o artigo não explica a diferença.
2. Inconsistência menor da fonte: X final do planeta de referência é 3,4 × 10⁻³ na Seção 4.1 (7,9 dias, p. 6) e 3,5 × 10⁻³ na Tabela 3 (8,1 dias, p. 17); a matéria usa 0,34%, do caso de 7,9 dias.
3. Contextos diferentes na fonte: a razão de cerca de 28 entre o raio de Bondi e o da RCB vale para janelas da ordem de 10 milhões de anos (p. 1 e 14); a de 24 a 26 vale para a massa de transição com períodos de 3 a 100 dias (p. 13); Λ de 24 a 29 vem das escalas de Misener e Schlichting (p. 4). A matéria mantém cada valor no seu contexto (§18, §39, §43).
4. A Seção 2 diz que o termo de Hill muda a fração retida "only a few percent" para até 5 massas terrestres (p. 3), mas o apêndice mostra fator 3 em 8 massas terrestres a 3,5 dias (p. 17). A matéria dá os dois, com a ressalva de massa (§46, §47).
5. A fonte cita a "Eq. 18" de Misener e Schlichting (2021) para duas coisas diferentes (p. 14). A matéria não cita números de equação; não foi conferido no trabalho deles.
6. Valores lidos em gráfico (aproximados): 1,7 massa terrestre a 100 dias na Figura 11, que confere com a conta da reportagem (§42); contorno de 0,1% colado à linha do núcleo nu na Figura 3 (§21); cores dos mapas das Figuras 5 e 6 (§31); mínimo da curva de envelope abaixo do valor final na Figura 4 (legenda da fig04); descrições de cores, linhas e eixos nas legendas e textos alternativos.
7. Contas da reportagem (seção 5): todas assinaladas no texto como "pelas contas da reportagem". O raio de Bondi de cerca de 560 mil km usa a massa molecular de 2,35 e Mp ≈ Mcore, como no artigo.
8. Estágio de publicação: preprint sem revisão por pares, versão 2 de 17/12/2026; pode ganhar nova versão, ser submetido a revista ou mudar números. O campo Comments da v1 ("Submitted for community feedback") não indica revista.
9. Licença: CC BY 4.0 da versão do arXiv (registro do arXiv). As 11 figuras são do próprio artigo, com o crédito da ficha. Se o artigo sair numa revista, a licença da versão publicada pode ser outra.
10. Inferências da redação, sem respaldo direto na fonte: §49, "Amostras de planetas com raios precisos e idades estimadas para suas estrelas são o tipo de dado capaz de confrontar previsões assim"; §50, a imagem do vale como "cicatriz de uma corrida contra o relógio" (condicional); §2, os rótulos super-Terras e mini-Netunos aplicados aos regimes de Fulton e colegas; §35, "o único a reunir" os quatro itens, que é a leitura da Tabela 1 (p. 2), ela mesma baseada na leitura do autor.
11. Fulton e colegas falam em "2025 Kepler planets"; a amostra inclui candidatos a planeta (objetos de interesse do Kepler). A matéria diz "2.025 planetas encontrados pelo telescópio espacial Kepler", como o resumo.
12. Endereços: astrobiology.com não foi aberto (instrução da produção; usada a cópia local do post). Duas páginas da NASA tentadas na apuração voltaram "página não encontrada" e não foram usadas. Os resumos do arXiv de Petigura et al. (2017), Owen e Wu (2013) e Lopez e Fortney (2013) abriram nesta checagem.
13. Versão conferida: v2 (17 páginas, com o Apêndice A e a Tabela 3); a v1 foi lida só para confirmar que o resumo dela dizia "more than 99%" e o corpo, 99,9%.
14. A matéria ficou com 50 parágrafos, o máximo permitido: um novo acréscimo exige fundir ou enxugar parágrafos.
15. Postagem curta, parágrafo 11: "a um quinto da distância entre Mercúrio e o Sol" é comparação da redação com dado externo (órbita de Mercúrio, 0,387 UA; 0,0776/0,387 = 0,20, correto), que não está na matéria e não vem marcada como conta da reportagem; o teto de 850 palavras não deixa acrescentar a marca. Se preferir, troque por "a quase 12 milhões de quilômetros da estrela", como no §1 da matéria.
16. Postagem curta, último parágrafo: "O veredito virá da revisão por pares e de catálogos de planetas com raios precisos e estrelas de idade estimada, capazes de dizer se o vale de raios nasceu mesmo na juventude das estrelas" é inferência da redação, a mesma do §49 da matéria (item 10). A fonte só diz que, no modelo, a massa de transição é a mesma para idades de 1 a 10 bilhões de anos.
17. A postagem soma 848 palavras com intertítulo, linha da revista e "Saiba mais" (teto de 850): qualquer acréscimo exige corte equivalente.

## 5. Contas refeitas

- Distância do planeta de referência: a = (278,6/1.000)² UA = 0,0776 UA; 0,0776 × 149,6 milhões de km = 11,6 milhões de km, "cerca de 12 milhões" (§1). Período: a^1,5 = 0,02163 ano × 365,25 = 7,90 dias, confere com os 7,9 dias do artigo.
- 1.000 K − 273,15 = 726,85 °C, "cerca de 727 graus Celsius" (§10).
- Raio de Bondi: constante específica do gás R = 8,314/0,00235 = 3.538 J/(kg·K); RB = G·Mp/(R·T) = 6,674 × 10⁻¹¹ × (5 × 5,972 × 10²⁴)/(3.538 × 1.000) = 5,63 × 10⁸ m = 563 mil km, "cerca de 560 mil" (§11). 563.000/384.400 = 1,47, "quase uma vez e meia" a distância Terra–Lua. Raio do núcleo: 5^(1/4) × 6.371 km = 9.527 km; 563.000/9.527 = 59 raios do núcleo.
- Raio de Hill: rH = a·(Mp/3M☉)^(1/3) = 1,161 × 10¹⁰ m × (2,986 × 10²⁵/5,967 × 10³⁰)^(1/3) = 1,161 × 10¹⁰ × 0,0171 = 1,99 × 10⁸ m = 20,8 raios do núcleo, o "21" do artigo. RB/rH = 2,84, confere com o 2,8 da Tabela 3.
- Cada unidade a mais em RB/rRCB multiplica o tempo de perda por e = 2,718, "cerca de 2,7" (§13).
- Multiplicar tB0 por 10 muda Λ em ln 10 = 2,303, "2,3" (§14).
- ∇ad = (γ − 1)/γ = 0,4/1,4 = 2/7 = 0,2857; ∇ad·Λ = 0,2857 × 33,8 = 9,657; H* = 9,657 − 1 = 8,657, "8,66"; B̃* = 1 − 9,657 = −8,657, "−8,66" (§14, §15).
- Λ de 24 a 29: B̃* = 1 − 0,2857 × 24 = −5,9 e 1 − 0,2857 × 29 = −7,3; o artigo dá "≈ −7", e H* = −B̃*, "≈ 7" (§18).
- 7% de 5 massas terrestres: 0,07 × 5 = 0,35 massa terrestre (§16).
- De 24 a 28 em RB/rRCB: e⁴ = 54,6, "cerca de 55" (§18).
- Núcleo de 5 massas terrestres: 5^(1/4) = 1,495, "cerca de 1,5 raio terrestre" (§19).
- Inclinação estática: T ∝ a^(−1/2), a ∝ P^(2/3), Rv ∝ T^(1/3); expoente (−1/2) × (2/3) × (1/3) = −1/9 = −0,111 (§19, §20).
- Fração guardada pelo planeta de referência: 0,0034/0,14 = 0,0243, "cerca de 2,4%" (§26).
- Massa do envelope final: 0,0034 × 5 × 5,972 × 10²⁴ kg = 1,02 × 10²³ kg, "perto de 10²³"; /7,342 × 10²² (Lua) = 1,38, "cerca de 1,4 vez"; /5,15 × 10¹⁸ (atmosfera terrestre) = 19.700, "20 mil vezes" (§26).
- 20 milhões/4,57 bilhões de anos = 0,0044, "menos de meio por cento" da idade do Sistema Solar (§26).
- Trajetórias: 18 × 5 painéis = 90 (§31).
- Massa de transição a 100 dias: 3,9 × (100/7,9)^(−0,33) = 3,9 × e^(−0,33 × 2,538) = 3,9 × 0,433 = 1,69, "cerca de 1,7" (§42).
- Inclinação em raio: −0,33/4 = −0,0825, "cerca de −0,08" (§41).
- Barra de incerteza de Van Eylen e colegas: −0,09 + 0,02 = −0,07 e −0,09 − 0,04 = −0,13 (§42).
- Pressão: 10⁴ bar/1,01325 bar por atm = 9.869 atm, "perto de dez mil vezes a pressão atmosférica ao nível do mar" (§44).
- Vento não isotérmico: 2^(1/4) = 1,189, e RB ∝ 1/T sobe cerca de 19%, o "cerca de 20%" do artigo (§48).
- Comparação com Misener e Schlichting a 1% de envelope: (2,9 − 1,95)/1,95 = +49%; (4,9 − 4,7)/4,7 = +4,3%; (6,7 − 7,8)/7,8 = −14%; (8,7 − 11,3)/11,3 = −23%; confere com "4% a 1.000 K" e "até 50%" (§38).
- Tabela 3, termo de Hill em 5 massas terrestres: (5,7 − 5,5)/5,5 = +3,6%, (3,7 − 3,5)/3,5 = +5,7%, (1,4 − 1,3)/1,3 = +7,7%, dentro de "3% a 9%"; limite do raio sônico a 3,5 dias: (4,3 − 5,5)/5,5 = −22%; 8 massas terrestres a 3,5 dias: 1,1 × 10⁻²/3,6 × 10⁻³ = 3,1, "triplica"; (2,3 − 3,6)/3,6 = −36%, o "37%" do texto da fonte (diferença de arredondamento da tabela) (§46, §47).
- Netuno: 24.622 km/6.371 km = 3,86, "cerca de 3,9 raios terrestres" (§3).
- 0,1 UA = 15,0 milhões de km, "um décimo da distância média entre a Terra e o Sol" (§40).

## 6. Figuras

- fig01 (Figura 1, p. 4): imagem confere com a legenda original (área laranja de perda, azul de fim de perda, curva preta do limite de energia, tracejado em B̃ ≈ −8,66 e pontilhados em cerca de −9,0 e −6,4). Legenda completada (item 23). Marcador depois do §15, que fecha a discussão do mapa de regimes (§12 a §15): correto.
- fig02 (Figura 2, p. 5): confere; a curva amarela de 1 bilhão de anos cruza o limite de taxa perto de X = 0,07, o "≲ 7%" do texto. Legenda completada (item 24). Marcador depois do §17, que trata desse mapa (§16 e §17): correto.
- fig03 (Figura 3, p. 5): confere; o contorno de 0,1% fica junto da linha do núcleo nu. Texto alternativo corrigido (item 5). Marcador depois do §20, com o §21 logo abaixo comentando o gráfico: correto.
- fig04 (Figura 4, p. 6): painel direito confere com o texto (pico perto de 0,13 a 0,14 aos 3 milhões de anos, queda, mínimo abaixo do valor final, repique perto de 5 × 10⁻³ e patamar de 3,4 × 10⁻³ até cerca de 3.000 milhões de anos). Legenda corrigida na curva sigmoide (item 4). Marcador depois do §25, que narra essa evolução: correto.
- fig05 (Figura 5, p. 11): confere (barra de cores de 10⁻⁶ a 1, do azul-escuro ao verde-claro; hachura de perda analítica; limite de taxa só nos painéis de 4, 5 e 8 massas terrestres). Legenda completada (item 25). Marcador depois do §30, sobre a comparação analítica e numérica na grade: correto.
- fig06 (Figura 6, p. 11): confere (círculos de início coloridos pela previsão analítica, losangos de fim pelo resultado simulado, 18 trajetórias por painel). Marcador depois do §31, que trata das trajetórias: correto.
- fig07 (Figura 7, p. 12): confere (eixo vertical H de 0,1 a cerca de 3 × 10⁴; área branca de X > 0,3). Marcador depois do §32: correto.
- fig08 (Figura 8, p. 12): confere (eixo de 0,1 a 10⁸; ponto H* marcado no painel de 5 massas terrestres). Marcador depois do §33: correto.
- fig09 (Figura 9, p. 14): confere (curva roxa cruza 50% perto de 6 massas terrestres; a azul não chega a 50% até 10 massas terrestres, o que bate com "a energia potencial exata eleva essa massa"). Marcador depois do §37: correto.
- fig10 (Figura 10, p. 15): confere (cores por temperatura, faixa cinza abaixo de 0,01; a 1.000 K, as duas curvas cruzam 0,01 perto de 4,7 e 4,9 massas terrestres). Marcador depois do §38: correto.
- fig11 (Figura 11, p. 15): confere (barra de cores de 10⁻¹² a 0,1; contornos de 10⁻³ cheio, 10⁻⁴ tracejado e 0,01 pontilhado; contorno de 10⁻³ perto de 3,9 massas terrestres a 7,9 dias e de 1,7 a 100 dias). Marcador depois do §41: correto.
- Créditos das 11 figuras conferidos com o formato da ficha: "Crédito: Inamdar (2026), preprint no arXiv (sem revisão por pares), arXiv:2612.22729 · CC BY 4.0". Nenhuma legenda cita outra figura pelo número do artigo. A imagem de destaque do post, recorte da Figura 5, não foi usada.

## 7. Rodadas finais

Auditoria de fechamento feita em 22 de dezembro de 2026, depois da revisão de texto, da postagem curta e do kit, contra o texto integral da versão 2 do preprint.

- Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (6.510 palavras, 50 parágrafos). A revisão de texto não juntou, dividiu nem reordenou parágrafos, de modo que os §N continuam apontando para os mesmos parágrafos na versão final.
- O que a revisão de texto mudou: reescreveu frases em 49 dos 50 parágrafos (só o §9 ficou intacto) e acrescentou 133 palavras. Na maior parte, trocou ordem, verbos e conectores, e passou a assinalar as contas da reportagem de outras formas ("calcula a reportagem", "numa conta simples da reportagem", "a conta é da reportagem"). Acrescentou quatro explicações de conhecimento consolidado, todas corretas: o nome em inglês da RCB (*radiative-convective boundary*, como no artigo) no §10; o índice adiabático como razão entre os calores específicos a pressão e a volume constantes no §14; "num gráfico de raio contra período, em escalas logarítmicas" no §20; a equação de estado como relação entre pressão, densidade e temperatura no §44. No §13, os dados de Eugene N. Parker passaram a ser atribuídos à NASA, o que confere com a página da missão consultada na checagem ("as a young professor at the University of Chicago in the mid-1950s").
- Conferência dessas frases contra a fonte: o diff parágrafo a parágrafo foi lido inteiro, e cada trecho alterado com número, unidade, nome, data, citação, causa ou grau de certeza foi conferido com o PDF e com as contas da seção 5. As 14 passagens entre aspas são idênticas antes e depois da revisão. As novas aproximações batem com as contas: 11,6 milhões de km, "quase 12 milhões" (§1); 3,86, "quase 3,9 raios terrestres" (§3); 726,85 °C, "o equivalente a 727 graus Celsius" (§10); 1,47, "quase uma vez e meia" a distância Terra–Lua (§11); e = 2,718, "pouco mais de 2,7" (§13); e⁴ = 54,6, "quase 55" (§18); 1,495, "quase 1,5 raio terrestre" (§19); 1,38, "quase 1,4 vez a massa da Lua", e 19.700, "na casa de 20 mil vezes" a atmosfera terrestre (§26); 9.869 atm, "quase 10 mil vezes" a pressão ao nível do mar (§44). Duas reescritas mudaram o sentido e foram corrigidas:
  1. §16. Estava: "Com o limite de taxa e supondo que o núcleo libere todo o calor guardado, a perda só acontece...". Ficou: "No limite de taxa, e supondo que...". Motivo: a fonte diz "At the rate limit, loss requires X ≲ 7%" (p. 5); "com o limite de taxa" deixava ambíguo que o teto de 7% vale sobre a linha do limite de taxa.
  2. §34. Estava: "O tratamento de Misener e Schlichting (2021) coincide com o novo quando a RCB não passa de 1,5 raio do núcleo". Ficou: "concorda com o novo". Motivo: a Tabela 2 (p. 13) diz "agrees with ours"; "coincide" exagerava o grau de acordo.
- Correção de precisão no mesmo passe (não veio da revisão): §47. Estava: "Em 3,5 dias, a massa de transição vai de 5,27 [...] e a inclinação de −0,08 muda menos de 0,001". Ficou: "e a inclinação de −0,08, calculada entre 8 e 100 dias, muda menos de 0,001". Motivo: a frase dava a entender que a inclinação era a do período de 3,5 dias; o apêndice compara a inclinação entre 8 e 100 dias (p. 17).
- Auditoria da postagem curta: conferidos contra a matéria e a fonte todos os números, nomes, datas e citações (2.025 planetas, 1,5 a 2 raios terrestres e 2017; 14 e 17 de dezembro de 2026; 5 massas terrestres e 7,9 dias; 3 milhões e 300 mil anos; 1.000 K e 727 °C; 14%; 7,1 milhões de anos e dez vezes; 0,34% e 1,4 massa lunar; 20 milhões de anos, menos de 2% e 1 a 10 bilhões de anos; grade de 110 por 100, 1 a 8 massas terrestres e 99,9%; 8 a 100 dias, −0,08, −0,09 com +0,02 e −0,04, 2018; 1% e 7%). As duas citações são traduções fiéis do resumo ("loses its confining pressure"; "close to the observed"). Estágio de publicação, linha da revista e "Saiba mais" (DOI do arXiv indicado na ficha, que resolve para a página de url_principal de fonte.json) conferem. Nenhum "descobriu", "observou", "os autores" ou símbolo ⊕. Correções:
  1. Parágrafo 1. Estava: "Um só número [...] permite prever se um mundo...". Ficou: "pode prever". Motivo: é a proposta de um modelo teórico, não uma previsão já comprovada.
  2. Parágrafo 13. Estava: "o gás que sai é uns dez vezes o que ainda entra". Ficou: "umas dez vezes" (concordância).
  - Tentativa desfeita: trocar "escreveu Inamdar no artigo" por "escreve Inamdar" (forma da ficha) e "segundo um novo estudo" por "propõe um novo estudo" reprovou o validador da postagem, que exige essas duas fórmulas; ficaram como estavam.
- Auditoria do kit: título SEO, alternativos, linha fina, meta-descrição, manchete, chamada, parágrafos do meta-texto e briefing conferidos. Correções:
  1. seo.titulo. Estava: "Mini-Netunos: um só número prevê quem guarda a atmosfera, diz estudo". Ficou: "Mini-Netunos: modelo usa um só número para prever quem guarda a atmosfera". Motivo: deixar claro que é um modelo teórico, como no título da matéria.
  2. seo.alternativos[0]. Estava: "Super-Terras e mini-Netunos: uma 'corrida contra o relógio', diz estudo". Ficou: "Super-Terras ou mini-Netunos? Calor contra gravidade decide, propõe estudo". Motivo: aspas retas, e a expressão é da reportagem, não do artigo, mas aparecia como citação do estudo.
  3. seo.alternativos[1]. Estava: "'Extrato bancário' do gás divide super-Terras e mini-Netunos, diz estudo". Ficou: "Corrida contra o relógio separa super-Terras de mini-Netunos, sugere modelo". Motivo: aspas retas, e o "extrato bancário" é analogia da reportagem, mas aparecia como fala do estudo.
  - O restante confere: palavra-chave e secundárias aparecem no texto da postagem; posições do briefing (antes dos parágrafos 1, 9 e 16) coincidem com os marcadores de imagem; o "planeta simulado" que "perde quase todo o envelope" guarda 2,4% dele.
- Metadados: tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas e sem repetição. editorial.json, estimativa_palavras: estava 6643 (número da versão revisada), ficou 6648 (número do validador depois das correções desta rodada). seo.contagem_palavras (827) e seo.contagem_paragrafos (18) iguais aos do validador. fonte.json: veiculo_curto ("arXiv · preprint") e licenca_curta ("CC BY 4.0") presentes; nas observações, três pares de aspas retas viraram curvas. Os 11 créditos seguem o formato da ficha (autor, ano, preprint sem revisão por pares, identificador e CC BY 4.0); nenhuma legenda própria cita figura pelo número do artigo; nenhum caminho de máquina, e-mail ou anotação de trabalho em arquivo algum da pasta da matéria, imagens incluídas.
- Alterado por último e sem nova conferência independente: as correções desta seção (3 na matéria, 2 na postagem, 3 no kit, 1 em editorial.json e as aspas de fonte.json). Cada uma foi conferida com a fonte no momento da correção e passou pelos validadores, mas nenhuma outra pessoa as releu.
- Estado final: reportagem com 6.648 palavras, 50 parágrafos e 11 figuras; corpo da postagem com 827 palavras e 18 parágrafos; total da postagem com intertítulo (5), linha da revista (13) e "Saiba mais" (3) de 848 palavras, dentro do teto de 850; validar.py tudo: os seis validadores (fonte, figuras, materia, editorial, kit e post) APROVADOS, com 0 erro e 0 aviso.
- Revisão final da edição (22 de dezembro de 2026), achados confirmados pelos verificadores, aplicados uma vez cada (o do lide veio de quatro lentes):
  1. post-blog.md, parágrafo 1 (lide). Estava: "numa disputa de cerca de 20 milhões de anos". Ficou: "numa disputa de uns 20 milhões de anos". Motivo: o lide é uma frase só e tinha 51 palavras, acima do teto de 50 por frase; "uns" traduz o "about" de "loss ends within about 20 Myr" (p. 14).
  2. post-blog.md, parágrafo 10. Estava: "todo o calor do núcleo só basta se o envelope não passar de uns 7% da massa do núcleo". Ficou: "todo o calor de um núcleo de 5 massas terrestres só solta envelopes de até 7% da massa dele". Motivo: o teto de 7% vale para o planeta de 5 massas terrestres a 1.000 K, e o limiar sobe com a massa do núcleo e cai com a temperatura (resumo, p. 1; Seção 3, p. 4); a frase o apresentava como regra geral. A temperatura ficou de fora para não ser lida como a do núcleo; os 1.000 K do gás vêm no parágrafo 12.
  3. post-blog.md, parágrafo 11. Estava: "a um quinto da distância entre Mercúrio e o Sol". Ficou: "a quase 12 milhões de quilômetros dela". Motivo: era conta da redação com dado externo (órbita de Mercúrio), sem a marca de conta da reportagem; a fonte dá a ≈ 0,08 UA (p. 2), cerca de 12 milhões de km, como no §1 da matéria. Resolve a pendência 15 da seção 4.
  4. post-blog.md, parágrafo 16. Estava: "núcleos menores já guardam gás. [...] num gráfico de raio contra período". Ficou: "núcleos menores guardam gás. [...] num gráfico logarítmico de raio contra período". Motivo: o −0,08 sai de um ajuste em escala log-log ("a log–log fit", p. 15), como diz o §20 da matéria; em eixos comuns a inclinação não é constante.
  5. post-blog.md, parágrafo 17. Estava: "e abaixo disso a posição da fronteira é incerta". Ficou: "e a fronteira, traçada em 0,1%, tem posição incerta". Motivo: a fronteira da inclinação de −0,08 é o contorno de Xret = 10⁻³, abaixo do limite de validade X ≳ 0,01, onde a posição absoluta dos contornos é incerta (Seções 6.1 e 6.2, p. 15 e 16); a postagem não dizia isso, e o §44 da matéria diz.
  6. figuras.json e fonte.json: estavam com recuo de um espaço (e fonte.json sem quebra de linha no fim); ficaram com recuo de dois espaços e quebra de linha final (formatos.md §1), sem mudar nenhum valor.
  7. kit.json, seo.contagem_palavras: estava 827, ficou 823 (contagem do validador depois das trocas); seo.contagem_paragrafos segue 18 e editorial.json, estimativa_palavras, segue 6648 (a reportagem não mudou). A pendência 17 da seção 4 passa a valer para 844 palavras contando tudo.
  - Não aplicados: os dois achados recusados pelos verificadores (encurtar as legendas da fig01 e da fig05), porque o tamanho das legendas é decisão em aberto da SKILL e o texto proposto tirava informação fiel à fonte. Todos os achados confirmados foram aplicados. As páginas geradas (index.html e kit.html da matéria e a página única) ficam para a remontagem da coordenação.
- Estado final: reportagem com 6.648 palavras, 50 parágrafos e 11 figuras; corpo da postagem com 823 palavras e 18 parágrafos; total da postagem com intertítulo (5), linha da revista (13) e "Saiba mais" (3) de 844 palavras, dentro do teto de 850; validar.py tudo: os seis validadores (fonte, figuras, materia, editorial, kit e post) APROVADOS, com 0 erro e 0 aviso.
