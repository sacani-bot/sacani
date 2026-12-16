# VERIFICAÇÃO — matéria 01 (a desmontagem do acampamento do lago Untersee) · edição de 14 de dezembro de 2026

Checagem adversarial feita em 16 de dezembro de 2026, por quem não escreveu a matéria, contra o post do Astrobiology.com de 14 de dezembro de 2026 (texto, código da página e as seis imagens, abertas uma a uma, com os dados de câmera), os relatos de campo anteriores da temporada (16 de outubro a 7 de dezembro), o relato seguinte (15 de dezembro), os relatos de 19 de fevereiro e 12 de março de 2026, o texto do NASA Earth Observatory "A Most Unusual Lake" (versão corrigida em 9 de abril de 2026), o registro do PubMed do artigo de 2011 na *Geobiology* e a reportagem do Space Today de 5 de dezembro. "p. 1" é a página única do post de 14 de dezembro; os outros relatos são citados pela data (por exemplo, "relato de 16/11"). Os parágrafos são numerados na ordem da matéria, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 320 afirmações conferidas (números, unidades, datas, dias da semana, horários, nomes, instituições, atribuições, citações entre aspas, relações de causa e descrições de foto), em 42 parágrafos.
- figuras.json: cerca de 60 afirmações (seis legendas, seis textos alternativos, créditos, rótulos e legendas originais), cada legenda comparada com a imagem aberta.
- editorial.json e fonte.json: cerca de 30 afirmações (título, linha fina, chamada, endereços e papéis das fontes; os endereços dos relatos de 7 de dezembro e de 19 de fevereiro foram conferidos com o endereço canônico das cópias baixadas).
- Saldo: 1 erro factual (ano do prêmio Finn Ronne), 1 erro de descrição de foto (os veículos de esteira), 11 imprecisões corrigidas, 6 suavizações, 6 acréscimos de completude nas legendas (data informada pelo site) e 2 ajustes de metadados. Nenhum contexto externo novo foi acrescentado ao texto.
- Validadores ao fim: `validar.py materia` APROVADO (5.515 palavras, 42 parágrafos, 6 figuras, todos os parágrafos entre 60 e 160 palavras); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO; `validar.py fonte` APROVADO. `estimativa_palavras` regravada em 5515.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 9. Estava: "Em 2026 recebeu o Finn Ronne Memorial Award, prêmio do Explorers Club". Ficou: "Em 2025 recebeu o Finn Ronne Memorial Award, prêmio do Explorers Club". Motivo: a prévia de 16/10/2026 diz "earlier this year", mas o próprio link dela aponta para um texto do Astrobiology.com de abril de 2025; a busca confirmou que o Instituto SETI anunciou o prêmio em fevereiro de 2025 e que ele foi entregue no 121.º jantar anual do clube, em 26 de abril de 2025. A frase da prévia foi herdada do texto do ano anterior. Fonte: relato de 16/10; Instituto SETI e Astrobiology.com (2025). O mesmo erro foi corrigido nas duas menções do dossiê desta matéria.
2. Parágrafo 14. Estava: "e a da esquerda leva na frente um braço e uma lâmina". Ficou: "a da esquerda tem um braço articulado ao lado da cabine, e a da direita, uma lâmina na frente". Motivo: na foto ampliada, a máquina da esquerda tem na frente só uma armação de engate, e o braço fica ao lado da cabine; a lâmina está na da direita. Fonte: p. 1, foto IMG_1533 (fig04).
3. Parágrafo 5. Estava: "três pessoas [...] seguram de braços erguidos o esqueleto de uma barraca já sem cobertura". Ficou: "três pessoas [...] trabalham no esqueleto de uma barraca já sem cobertura, duas delas com os braços erguidos até os arcos". Motivo: na foto, a pessoa da direita está com as mãos à altura do peito, fora dos arcos. Fonte: p. 1, fig02.
4. Parágrafo 6. Estava: "a lona cinzenta que o cobria está dobrada no piso". Ficou: "a lona cinzenta que a cobria está largada no piso, meio dobrada". Motivo: concordância com "armação" e descrição fiel da foto, em que a lona está amontoada, não dobrada. Fonte: p. 1, fig02.
5. Parágrafo 6. Estava: "A equipe guarda uma delas, nova, na base aérea". Ficou: "A equipe tem uma delas, nova, como depósito na base aérea". Motivo: o relato fala de uma cabana WeatherPort nova que serve de depósito da equipe na base, não de uma WeatherPort guardada. Fonte: relato de 28/10.
6. Parágrafo 7. Estava: "duas figuras ajoelhadas lidam com um volume cinzento dobrado". Ficou: "duas figuras agachadas lidam com um volume cinzento enrolado". Motivo: na foto ampliada, uma pessoa está sentada sobre os calcanhares e a outra agachada, e o material está enrolado. Fonte: p. 1, fig03.
7. Parágrafo 13. Estava: "Em 3 de novembro, as cinco motos de neve e seus trenós ainda eram resgatados de grandes montes de neve." Ficou: "Em 3 de novembro, a equipe terminou de desenterrar as cinco motos de neve, soterradas em grandes montes de neve, e parte dos trenós." Motivo: três motos saíram no dia 2, as duas últimas no dia 3, com dois dos trenós. Fonte: relato de 3/11.
8. Parágrafo 24. Estava: "cinco pessoas dobram juntas uma grande lona vermelha sobre o gelo". Ficou: "cinco pessoas cercam uma grande lona vermelha estendida no gelo, quatro delas abaixadas para dobrá-la". Motivo: na foto, uma das cinco está de pé, sem mexer na lona. Fonte: p. 1, fig05 (metade esquerda).
9. Parágrafo 25. Estava: "uma pequena estação meteorológica instalada ao lado das barracas". Ficou: "instalada ao lado do acampamento". Motivo: Andersen escreve "next to the camp". Fonte: relato de 10/11.
10. Parágrafo 26. Estava: "a 2 ou 3 km pelo caminho e a uns 1,5 km em linha reta". Ficou: "Andersen falou primeiro em 2 a 3 km e depois corrigiu para cerca de 1,5 km em linha reta, lembrando que a barraca fizera um caminho mais tortuoso morena acima." Motivo: o texto atribuía a Andersen uma divisão entre caminho e linha reta que ele não faz; ele dá primeiro 2 a 3 km e, na legenda da foto, corrige para 1,5 km "as the snow petrel flies". Fonte: relato de 16/11.
11. Parágrafo 33. Estava: "três pessoas estão de pé na plataforma". Ficou: "três pessoas trabalham na plataforma". Motivo: uma das três está curvada. Fonte: p. 1, fig06 (metade esquerda).
12. Parágrafo 3. Estava: "As duas mensagens marcam a partida para 'amanhã de manhã', e a primeira não traz data nem hora". Ficou: "As duas mensagens apontam para 'amanhã de manhã', a primeira como prazo para as últimas barracas e para o início da travessia, a segunda como hora da partida. Como a primeira não traz data nem hora, [...]". Motivo: na primeira mensagem, "by tomorrow morning" se refere às barracas no chão; a travessia vem em seguida, sem hora. Fonte: p. 1.
13. Parágrafo 21. Estava: "A primeira do ano ocorreu no início de 2026 e terminou com a volta à base aérea em 19 de fevereiro." Ficou: "A primeira do ano ocorreu no início de 2026, e o trabalho no lago terminou com a volta à base aérea em 19 de fevereiro." Motivo: a prévia dá a temporada como "January – March 2026", e em fevereiro a equipe ainda ficou alguns dias na base; o que terminou em 19 de fevereiro foi o trabalho no lago. Fonte: relatos de 16/10 e de 19/02.

### Suavização

14. Parágrafo 1. Estava: "As placas que ela solta formavam até pouco antes o piso de uma barraca." Ficou: "Ao que parece, as placas formavam até pouco antes o piso de uma barraca." Motivo: a foto não tem legenda que diga de onde vêm as placas nem que a pessoa as esteja soltando. Fonte: p. 1, fig01.
15. Parágrafo 6. Estava: "quatro arcos de alumínio". Ficou: "quatro arcos metálicos". Motivo: o material não aparece em nenhuma fonte; a foto só mostra metal prateado. Fonte: p. 1, fig02.
16. Parágrafo 19. Estava: "Os de Untersee estão vivos e moles". Ficou: "estão vivos e são delicados". Motivo: Andersen escreve "delicate, laminated, and non-lithifying"; "moles" vai além do texto. Fonte: relato de 7/12.
17. Parágrafo 20. Estava: "Para a NASA, a bacia sul [...] já foi tratada como modelo [...] do oceano de Encélado, onde a vida, se existir, dependeria da química por falta de luz, segundo Andersen." Ficou: "Segundo o texto da NASA, a bacia sul [...] já foi tratada como modelo [...] do oceano de Encélado, lugar onde a vida, se existir, provavelmente dependeria da química, e não da luz do Sol, nas palavras de Andersen." Motivo: a NASA relata o uso como análogo, sem tomá-lo como posição própria, e a fala de Andersen tem "would likely". Fonte: NASA Earth Observatory, versão de 9/4/2026.
18. Parágrafo 39. Estava: "com médias entre 21 e 23 km/h." Ficou: "com médias entre 21 e 23 km/h pelas mesmas contas, supondo os mesmos 125 km." Motivo: só o relato de 15/12 dá a distância; as médias das outras travessias são cálculo da reportagem. Fonte: relatos de 5/11, 19/02 e 15/12.
19. Parágrafo 40. Estava: "O dia 16 prometia mau tempo". Ficou: "O dia 16 podia ser de mau tempo". Motivo: Andersen escreve "tomorrow may be a 'bad weather day'". Fonte: relato de 15/12.

### Completude

20. figuras.json, fig02 a fig06. Estava: só a legenda da fig01 trazia a data informada pelo site. Ficou: as legendas das fig02 a fig06 ganharam a frase "Segundo o Astrobiology.com, as fotos da desmontagem são de domingo, 13 de dezembro de 2026."; a da fig06 diz ainda que a foto da direita, com o acampamento inteiro, não traz data própria. Motivo: a ficha da edição pede que cada legenda traga a data informada. Fonte: p. 1.
21. Texto: nenhum dado concreto do post de 14 de dezembro ficou de fora. As três frases de Andersen, a atualização de Cowing (horário, canal e texto), a nota de Cowing, a frase das fotos, o título, o texto alternativo da foto principal, o endereço com "7-december-2026", o "EDT" e o horário de publicação estão na matéria. Só ficaram fora metadados sem interesse para o leitor: horário de modificação da página, modelo da câmera e etiquetas.

### Contexto externo acrescentado

22. Nenhum.

### Metadados

23. editorial.json: `estimativa_palavras` de 5440 para 5515, o número do validador.
24. dossie.md, duas menções do prêmio Finn Ronne: "em 2026" passou a "em 2025", com a explicação (ver item 1).
25. figuras.json, fig03: texto alternativo de "outras duas ajoelhadas adiante" para "outras duas agachadas adiante", e legenda corrigida (ver seção 6).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado, conferido pelo checador ou na apuração com fonte primária):

- Instituto SETI: organização privada sem fins lucrativos da Califórnia, fundada em 1984. Explorers Club sediado em Nova York. Finn Ronne Memorial Award de 2025 (busca na web: página de arquivo do Instituto SETI e texto do Astrobiology.com de 28 de abril de 2025).
- Terra da Rainha Maud reivindicada pela Noruega em 1939, com pretensões congeladas pelo Tratado da Antártida; Estação Comandante Ferraz perto de 62° S, na ilha Rei George.
- Protocolo ao Tratado da Antártida sobre Proteção ao Meio Ambiente: assinado em Madri em 1991, em vigor desde 1998, com anexo sobre gestão e remoção de resíduos e limpeza de locais de trabalho.
- Apollo 17: decolagem do módulo lunar do vale de Taurus-Littrow em 14 de dezembro de 1972, deixando o estágio de descida e o jipe lunar; última missão tripulada a pousar na Lua.
- Carbono-14 com meia-vida de cerca de 5.730 anos; datação por luminescência mede há quanto tempo grãos minerais deixaram de receber luz.
- Starlink: milhares de satélites da SpaceX em órbita baixa; chegada à Antártida em 2022, na estação McMurdo, com satélites em órbita polar e enlaces a laser (documentação da Starlink e Space.com, lidas na apuração). Satélites geoestacionários a cerca de 35.786 km.
- Iridium: 66 satélites ativos em órbitas polares, a cerca de 780 km; Estação Espacial Internacional a cerca de 400 km.
- Garmin Messenger: funciona pela internet e, com um comunicador inReach, pela rede Iridium, trocando de rede sozinho (manual da Garmin, lido na apuração).
- Heimplanet, fabricante alemã de barracas de armação inflável (blog da empresa, lido na apuração); Prinoth, fabricante italiana de veículos para neve; Il-76, quadrimotor a jato de carga de projeto soviético, e a versão TD-90VD, modernizada.
- Horário de verão dos EUA encerrado em 1.º de novembro de 2026; Brasília em UTC−3 em dezembro, sem horário de verão.
- Estromatólitos fósseis de Pilbara com cerca de 3,5 bilhões de anos (o relato de 7/12 fala em cerca de 3,5 bilhões de anos e cita Pilbara); lagos em Marte há mais de 3 bilhões de anos; oceanos sob o gelo em Europa e Encélado.
- Explicações de princípio: esteiras e pressão sobre o chão, rádio HF e ionosfera, luz chapada, nevasca de solo, sublimação, pista de gelo azul, contêiner marítimo como depósito em bases polares.

Confiança média (mantido por vir da reportagem de 5 de dezembro, já checada, ou de resumo de busca):

- Andersen lidera expedições a Untersee desde 2008 (reportagem de 5/12; coerente com a NASA, que dá 2008 como ano da descoberta dos cones, e com o recorde de vento medido "entre 2008 e 2013", relato de 9/11).
- Dimensões do lago: cerca de 6,5 km por 2,5 km, área em torno de 11 km², profundidade máxima de 169 m, superfície a cerca de 560 m de altitude (reportagem de 5/12 e verbete consultado na apuração; a NASA dá "quase 170 m", e a nota de IA do relato de 26/11 dá "cerca de 560 m").
- pH em torno de 10 e água pouco acima de 0 °C (reportagem de 5/12, a partir do artigo de 2011); renovação do gelo por baixo (literatura citada em 5/12).
- Nome dado pela expedição alemã de 1938–1939 (reportagem de 5/12).
- Lagoa Rodrigo de Freitas com cerca de 2,2 km² de espelho d'água (comparação herdada da reportagem de 5/12).
- Boa parte dos voos para a Terra da Rainha Maud parte da Cidade do Cabo (Polar Journal e Flightradar24, lidos na apuração).

## 4. Pendências para o editor humano

1. Prêmio Finn Ronne: a matéria 04 da edição de 15 de dezembro (travessia de volta à pista Ultima) e o dossiê dela repetem "Em 2026, recebeu [...] o Finn Ronne Memorial Award". Esta checagem não mexe em outra matéria; a coordenação precisa corrigir lá para 2025, para as duas reportagens não se contradizerem.
2. O ano de 2025 do prêmio foi confirmado por resumo de busca (Instituto SETI e Astrobiology.com de abril de 2025), não pela leitura integral das páginas.
3. Inconsistências da própria fonte, registradas no texto: o endereço do post traz "7-december-2026"; a atualização está marcada "4:01 pm EDT", quando em dezembro vigora o horário padrão (EST), usado pelo próprio código da página. A matéria não converte o 16h01 para Brasília.
4. Datas das fotos: o post data todas de domingo, 13 de dezembro, mas os dados de câmera dão 12/12 (IMG_1443 e IMG_1469), 13/12 (destaque) e 14/12 (IMG_1533); a foto da direita da segunda captura de tela, com o acampamento inteiro, não tem data. A matéria cita os dados de câmera com cautela.
5. Inferências da redação, todas sinalizadas no texto: identificação das estruturas como WeatherPorts e Heimplanet (nenhuma legenda confirma marca ou função); placas da foto principal como piso de barraca; ordem da desmontagem (lona, arcos, placas); dono e modelo dos veículos de esteira; contêiner azul como o mesmo levado ao lago em novembro; cinco pessoas na foto mais o fotógrafo como a equipe de seis; desligamento do Starlink porque a antena foi embalada.
6. Endereços que não abriram: a página da seção "Dale Andersen's Field Reports" e o feed dela (HTTP 403) e a nota de 2024 sobre as barracas de Star Trek (HTTP 429), em 16 de dezembro. Não se sabe se houve relatos entre 8 e 13 de dezembro; a matéria diz isso.
7. Distâncias diferentes para o par pista–lago: 125 km de travessia (relato de 15/12), 80 km (relato de 28/11), cerca de 90 km (nota de IA de 26/11) e cerca de 88 km em linha reta (cálculo da reportagem com as coordenadas publicadas). A matéria explica que 125 km é o caminho percorrido.
8. O relato de 28 de novembro traz nota de que a análise e a previsão foram preparadas com o Claude, modelo de IA da Anthropic. Os números que a matéria usa dele (vento, rajada, umidade, 80 km) são medições da estação do acampamento ou dados do boletim, atribuídos a Andersen.
9. Diferenças entre fontes sobre o lago, explicitadas no texto: cones de até meio metro (Andersen) ou até 70 cm (NASA, versão corrigida); descoberta em 2008 (NASA) ou descrição em 2011 (*Geobiology*); gelo de cerca de 3 m (Andersen) ou de 2 a 4 m (NASA). Temporada anterior: "January – March" (prévia) ou "January-February" (nota de Cowing).
10. Licença das figuras: as seis fotos são de Dale T. Andersen, com direitos reservados, usadas como reprodução jornalística com crédito (formato da ficha da edição). Não há licença aberta declarada; vale confirmar a permissão de uso se ainda não houver acordo com o autor ou com o site.
11. Estágio do material: relato de campo, sem artigo científico. Nenhum resultado científico da temporada foi anunciado (testemunhos de sedimento, mergulhos do robô submarino). Quando houver, a matéria fica desatualizada nesse ponto.
12. Versão conferida: post de 14 de dezembro na versão modificada às 22h03min29 UTC daquele dia, baixada em 16 de dezembro; relato de 15 de dezembro baixado em 16 de dezembro. O site é atualizado com frequência ("This report may be updated").

## 5. Contas refeitas

- Cidade do Cabo ao lago: 71,342 − 33,906 = 37,4 graus de latitude (Andersen diz "thirty-seven"); distância de grande círculo entre a orla da Cidade do Cabo (33,91° S, 18,42° L) e o lago (71,342° S, 13,473° L) = cerca de 4.170 km → "pouco mais de 4.100 km" confere.
- Ferraz ao lago: 71,34 − 62,08 = 9,26 graus × 111,2 km por grau = cerca de 1.030 km → "nove graus", "uns mil quilômetros" confere.
- Pista Ultima (70,823° S, 11,641° L) ao lago (71,342° S, 13,473° L): grande círculo = 87,7 km → "uns 88 km" confere.
- Velocidades médias: 125 ÷ 6 = 20,8 km/h; 125 ÷ 5,5 = 22,7 km/h; 125 ÷ 5,75 = 21,7 km/h → "cerca de 21 km/h" e "entre 21 e 23 km/h" conferem. Rodovia: 125 km a 100 km/h = 1 h 15 min → "pouco mais de uma hora" confere.
- Rajadas e ventos: 62 mph × 1,609 = 99,8 km/h ("praticamente 100 km/h"); 38 mph = 61,2 km/h e 42 mph = 67,6 km/h ("de 61 a 68 km/h"); 72 mph = 115,9 km/h ("116 km/h"); 50 m/s × 3,6 = 180 km/h. Conferem.
- Cabana da base: 30 × 30 × 13 pés × 0,3048 = 9,1 × 9,1 × 4,0 m → "cerca de 9 por 9 metros e 4 de altura" confere.
- Água: 3 caixas × 20 L = 60 L; 60 ÷ 6 pessoas = 10 L por pessoa; ÷ 3 dias = 3,3 L; ÷ 4 dias = 2,5 L → "entre 2,5 e 3,3 litros por pessoa por dia" confere (com 5 galões americanos = 18,9 L, seriam 2,4 a 3,2 L; a matéria usa os 20 L do relato).
- Milhas do telescópio: 1.000.000 × 1,609 = 1,61 milhão de km → "cerca de 1,6 milhão de quilômetros" confere.
- Datas: 5/11 a 14/12 = 39 dias; 5/11 a 15/12 = 40 dias; seis semanas = 42 dias; 26/10 a 18/12 = 53 dias; 40 ÷ 53 = 75% → "cerca de três quartos" confere; 7/12 + 5 = 12/12 ("Cinco dias depois") confere; 2026 − 1972 = 54 anos confere.
- Dias da semana (calendário de 2026): 26/10 segunda-feira, 1.º/11 domingo, 15/11 domingo, 13/12 domingo, 15/12 terça-feira, 18/12 sexta-feira. Conferem.
- Horário de publicação: 18:24:44 UTC = 13h24 no horário padrão da Costa Leste (UTC−5) = 15h24 em Brasília (UTC−3). Confere.
- Voo de 26/10: decolagem às 10h28 locais (UTC+2) = 08h28 UTC; pouso por volta de 13h30 UTC → cerca de 5 horas de voo, coerente com as "seis horas" anunciadas em 20 e 25/10.
- Comparações do cotidiano: gelo de 3 m ≈ pé-direito de uma sala; lago de 11 km² ÷ Lagoa Rodrigo de Freitas (cerca de 2,2 km²) = 5; 169 m ≈ prédio de 50 andares a cerca de 3,4 m por andar; Iridium a 780 km ÷ estação espacial a cerca de 400 a 420 km = 1,9 ("quase o dobro"). Conferem.
- Texto de origem: 109 palavras contando a nota de Cowing → "cerca de cem palavras" confere.

## 6. Figuras

Cada imagem foi aberta e, quando preciso, ampliada. O post não tem legenda individual para as cinco imagens do corpo; a da fig01 vem do texto alternativo publicado. Os créditos seguem o formato da ficha ("Crédito: Dale T. Andersen (2026), via Astrobiology.com · direitos reservados, reprodução jornalística com crédito"), e nenhuma legenda cita outra figura pelo número.

- fig01 (imagem de destaque, Dale14dec2026-1.jpg): legenda confere com a foto (pessoa de casaco vermelho ajoelhada sobre placas de madeira, parafusadeira amarela, botijões, quadriciclo, contêiner azul, barracas). Sem mudança. Marcador logo depois do parágrafo 1, que descreve a cena: posição correta.
- fig02 (IMG_1443): legenda confere (três pessoas, armação de quatro arcos sem cobertura, lona no piso, tambor amarelo, encosta de pedras); ganhou a data informada. No texto, a descrição dos braços erguidos foi corrigida (item 3). Marcador depois do parágrafo 5, que a apresenta, e antes do 6, que a detalha: posição correta.
- fig03 (IMG_1469): legenda corrigida ("ajoelhadas" passou a "agachadas", "dobrado" a "enrolado", o trenó azul passou para "à direita" e só a caixa de madeira ficou "em primeiro plano"); texto alternativo ajustado; ganhou a data informada. Marcador depois do parágrafo 7, que a descreve: posição correta.
- fig04 (IMG_1533): legenda confere (dois veículos de esteira, picos encobertos por nuvens, tambores amarelos e vermelhos, caixas, ponta de barraca vermelha); ganhou a data informada. No texto, a descrição do braço e da lâmina foi corrigida (item 2). Marcador entre o parágrafo 13 (veículo de esteiras Prinoth Everest) e o 14, que descreve a foto: posição correta.
- fig05 (captura de tela de 14/12, 11h23min05): legenda corrigida na metade esquerda (cinco pessoas em volta da lona, quatro abaixadas para dobrá-la); metade direita confere (quatro pessoas na armação, moto de neve, barraca vermelha com pedras e cordas); ganhou a data informada. Marcador entre o parágrafo 24 (lona vermelha) e o 25 (metade direita): posição correta.
- fig06 (captura de tela de 14/12, 11h24min18): legenda confere (à esquerda, três pessoas na plataforma, tambores presos com cinta, barraca laranja de tubos pretos; à direita, acampamento inteiro visto da margem pedregosa, contêiner azul, frente de geleira, rastros de veículos); ganhou a data informada e a ressalva de que a foto da direita não tem data própria. Marcador depois do parágrafo 33, que a descreve: posição correta.

## 7. Rodadas finais

Auditoria de fechamento feita em 16 de dezembro de 2026, por quem não escreveu nem checou a matéria.

- Números de parágrafo e contagens das seções 1 a 6: são os da versão conferida na checagem (5.515 palavras, 42 parágrafos, 6 figuras). A revisão de texto e esta auditoria não mudaram a ordem nem o número de parágrafos, e os marcadores de figura continuam nos mesmos pontos, de modo que a numeração acima segue valendo; só a contagem de palavras mudou (ver "Estado final").
- O que a revisão de texto mudou: 37 dos 42 parágrafos (ficaram iguais os parágrafos 8, 23, 25, 33 e 38), com a reportagem passando de 5.515 para 5.561 palavras; cinco legendas e dois textos alternativos de figuras.json (pontuação, "veículos de neve com esteiras" para "veículos de esteiras", "publicada no post" para "publicada pelo site"); título e linha fina de editorial.json. Foram quebras de frase, troca de verbos e de conectivos e pequenas explicações novas: a sigla SETI ("busca por inteligência extraterrestre"), o UTC ("tempo universal coordenado, padrão usado na aviação"), o *firmware* ("o programa embutido no próprio aparelho") e "Em alemão" antes da origem dos nomes Untersee e Obersee.
- Conferência dessas frases contra a fonte: cada trecho reescrito com número, unidade, nome, data, citação, causa ou grau de certeza foi comparado com o post de 14 de dezembro e com os relatos de 20/10, 26/10, 28/10, 5/11, 6/11, 16/11, 26/11, 28/11, 5/12, 7/12 (post de 8/12), 15/12 e 19/2, além do texto do NASA Earth Observatory. Conferem, entre outros: "umas cem palavras" (109); registros de câmera de 12, 13 e 14 de dezembro; o boletim de 20 de outubro (título "20 Oct 2026", publicado no dia 21); pouso por volta das 13h30 UTC; cabana de uns 9 × 9 × 4 m onde cabe todo o equipamento, "veículos incluídos" ("including the snowmobiles and the ATV"); "as outras duas barracas da marca" ("the other two Heimplanets"); a escora inflável gasta por "uma pedra posta sobre a saia" ("a large rock weighting the skirt"); três caixas de 20 L; borda de 45 cm acima da água; umidade de 22% a 32% medida no acampamento e base Ultima "a 80 km"; primeira descida de Jess Todd sob gelo antártico ("her first dive beneath Antarctic ice"); cones de "algo como meio metro" ("some up to half a meter tall") ao lado dos 70 cm da NASA; bacia sul como modelo do oceano de Encélado, atribuída ao NASA Earth Observatory, e a vida que "provavelmente dependeria da química em vez da luz do Sol", atribuída a Andersen ("would likely rely on chemistry rather than sunlight"); Dia de Ação de Graças em 26 de novembro de 2026 (quarta quinta-feira do mês); trenós e contêiner descarregados na base para guardar material do trabalho do ano que vem ("to store items for next year’s work"); o novo fecho do parágrafo 37, "Uma semana depois daquela noite" (de 7 a 14 de dezembro). Uma frase mudou de sentido e foi corrigida: parágrafo 37, "o primeiro servidor de internet atualizado da Antártida" (podia ser lido como o primeiro servidor instalado no continente) passou a "o primeiro servidor de internet atualizado a partir da Antártida". Fonte: relato de 19/2 ("the first webserver (located in my old condo) updated from Antarctica").
- Auditoria da postagem e do kit. Cada número, nome, data e citação de post-blog.md e de kit.json foi comparado com a matéria e com a fonte. As citações são fiéis e curtas, as aspas são curvas, o "Saiba mais" leva o mesmo endereço de fonte.json, a palavra-chave "lago Untersee" e as quatro secundárias aparecem no texto, e não há linha da revista (relato de campo, sem artigo). Correções:
  1. post-blog.md, parágrafo 2: "Untersee serve de modelo para lagos antigos de Marte e oceanos sob a crosta" passou a "Untersee é estudado como possível modelo de lagos antigos de Marte e de oceanos sob a crosta". Motivo: as fontes falam em análogo "possível" ou "valioso", e a matéria ressalva que "parecido não quer dizer igual".
  2. post-blog.md, parágrafo 10: "Seis fotos de Andersen" passou a "Seis imagens de Andersen". Motivo: duas das seis imagens são capturas de tela com duas fotos cada.
  3. post-blog.md, parágrafo 10: "três pessoas mexem nos arcos de uma barraca" passou a "três pessoas trabalham na armação de uma barraca". Motivo: na foto, só duas das três estão com as mãos nos arcos (correção 3 da checagem).
  4. post-blog.md, parágrafo 12: "achada a 1,5 km" passou a "achada a uns 1,5 km". Motivo: Andersen dá a distância como aproximada ("more like 1.5 km").
  5. kit.json, segundo título alternativo: aspas simples retas passaram a curvas (‘mudança que leva o endereço junto’).
  6. kit.json, primeiro parágrafo do meta-texto: "acampamento-base montado sobre o gelo desde 5 de novembro" passou a "mantido sobre o gelo desde 5 de novembro". Motivo: a equipe chegou em 5 de novembro, e a montagem levou alguns dias (relatos de 5 e 6/11).
  7. Metadados: `seo.contagem_palavras` de 825 para 829; `estimativa_palavras` de 5561 para 5563, os números do validador.
- Coerência dos metadados: `tags_blog` e `tags_maiusculas` idênticas, 30 itens em maiúsculas, sem repetição; `veiculo_curto` e `licenca_curta` presentes e publicáveis em fonte.json; os seis créditos seguem o formato da ficha (autor, ano, veículo e direitos); nenhuma legenda cita figura pelo número; nenhum caminho de máquina, endereço de e-mail ou anotação de trabalho nos arquivos da pasta da matéria. Título SEO com 70 caracteres, alternativos com 68 e 67, meta-descrição com 145.
- Alterado por último sem nova conferência por terceiros: as sete correções acima e a do parágrafo 37 foram conferidas contra a fonte nesta auditoria e revalidadas, mas não passaram por outro checador.

Estado final: reportagem com 5.563 palavras, 42 parágrafos e 6 figuras; corpo da postagem com 829 palavras em 18 parágrafos; total da postagem contando tudo o que o editor cola, 839 palavras (corpo 829, intertítulo 7, "Saiba mais" 3, sem linha da revista); os seis validadores (`fonte`, `figuras`, `materia`, `editorial`, `kit` e `post --sem-artigo`) APROVADOS, com 0 erro e 0 aviso.
