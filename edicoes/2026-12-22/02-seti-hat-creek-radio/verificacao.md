# VERIFICAÇÃO — matéria 02 (ALPACA, a câmera de rádio de Arecibo em Hat Creek) · edição de 22 de dezembro de 2026

Checagem feita em 24 e 25 de dezembro de 2026 contra o comunicado original do Instituto SETI (página baixada de www.seti.org, com o quadro "At a Glance", as legendas das fotos, a legenda do vídeo e as dez legendas da galeria), a republicação do Astrobiology.com, o vídeo do mapa do hidrogênio (quadros conferidos um a um), as quatro imagens e as páginas de contexto listadas em editorial.json. "p. 1" é a página única do comunicado (citada pelo trecho: corpo, quadro, legenda ou galeria); no artigo do grupo do ATA (Sheikh, Hort et al., versão arXiv:2611.17376), "p. N" é a página do PDF.

## 1. Quanto foi conferido

- materia.md: cerca de 270 afirmações (números, unidades, datas, nomes, cargos, instituições, citações entre aspas, relações de causa e contas), parágrafo por parágrafo.
- figuras.json: cerca de 35 afirmações nas quatro legendas, nos textos alternativos e nos créditos, comparadas com as imagens e com as legendas originais.
- editorial.json: cerca de 40 afirmações (título, linha fina, chamada para redes e o papel de cada fonte).
- fonte.json: cerca de 20 campos (título, autoria, veículo, datas, endereços, licença).
- Total: cerca de 365 afirmações.
- Saldo: 11 erros ou imprecisões corrigidos (nenhum número central do comunicado estava errado; os erros estavam na leitura das figuras, em contexto externo e em formulações absolutas), 3 suavizações, 3 acréscimos de completude, 2 ajustes de metadados. Nenhuma citação direta precisou de correção: as dez falas entre aspas são traduções fiéis do comunicado, com as condições preservadas ("potenciais", "poderá", "nos próximos meses").
- Formato: três parágrafos que passaram de 160 palavras com os acréscimos foram divididos (agora 47 parágrafos, todos entre 77 e 157 palavras).
- Validadores, depois das correções: materia APROVADO (5.651 palavras, 47 parágrafos, 4 figuras, 0 erro, 0 aviso); editorial APROVADO (0 erro, 0 aviso; estimativa_palavras regravada com 5.651); figuras APROVADO (4 figuras, 0 erro, 0 aviso).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 27. Estava: "Os títulos dos painéis trazem a data de 3 de junho de 2026". Ficou: "O título do painel do modelo do céu traz a data de 3 de junho de 2026". Motivo: só o painel da esquerda tem data e hora no título; o da direita diz apenas "ALPACA beam map" (vídeo e imagem, p. 1).
2. Parágrafo 27. Estava: "As coordenadas do painel, 40,82° de latitude norte e 121,50° de longitude oeste, indicam o ponto de observação, o próprio observatório." Ficou: "As coordenadas do título, 40,82° de latitude norte e 121,50° de longitude oeste, são as do ponto de observação usado no modelo, na região do observatório." Motivo: o par de coordenadas é o do modelo do céu, arredondado; a fonte não diz que é a posição exata do instrumento (p. 1, título do painel).
3. Parágrafo 29. Estava: o prato de 305 metros separaria "detalhes de cerca de 2,4 minutos de arco, menos de um décimo do diâmetro aparente da Lua cheia". Ficou: mantida a conta de 2,4 minutos pela regra simples, com o acréscimo "É uma estimativa otimista. Como só uma parte do prato era iluminada de cada vez, o feixe real do telescópio nessa frequência ficava perto de 3,4 minutos de arco, ainda assim cerca de um nono do diâmetro aparente da Lua cheia." Motivo: a regra λ/D com o diâmetro inteiro subestima o feixe; Arecibo usava uma abertura efetiva de cerca de 225 metros, e o feixe medido em 1,4 GHz era de cerca de 3,4 minutos de arco (ver seção 3). Com o valor real, "menos de um décimo" deixa de valer. Fica também coerente com a matéria de 17/12 (07-nuvem-molecular-h2), que dá 4 minutos de arco para o levantamento GALFA-HI.
4. Parágrafo 18. Estava: "O comunicado não traz números de sensibilidade nem comparações com outros aparelhos". Ficou: "nem comparações numéricas com aparelhos identificados". Motivo: o comunicado faz comparações, só que qualitativas ("sensitivity comparable to that of much larger instruments", "higher radio frequencies than most other all-sky monitors", p. 1, corpo).
5. Parágrafo 34. Estava: "o telescópio espacial James Webb mediu a galáxia da rajada mais distante". Ficou: "mediu a distância da galáxia de origem da rajada mais distante". Motivo: a NASA relata que o Webb identificou a galáxia hospedeira e mediu o desvio para o vermelho, 2,148 (página da NASA de 8 de outubro de 2026).
6. Parágrafo 34. Estava: "É uma anã com intensa formação de estrelas, vista apenas 3 bilhões de anos depois do Big Bang". Ficou: "É uma galáxia anã em plena formação de estrelas, vista como era apenas 3 bilhões de anos depois do Big Bang". Motivo: a página diz "actively forming stars" e "corresponding to a time just 3 billion years after the big bang".
7. Parágrafo 35. Estava: "O artigo que descreveu o evento, publicado em 2020 na Nature". Ficou: "O artigo da equipe do STARE2, publicado em 2020 na Nature". Motivo: a mesma rajada de SGR 1935+2154 foi descrita em dois artigos da mesma edição da Nature (o do STARE2 e o da colaboração CHIME/FRB); a conclusão citada é do artigo do STARE2 (resumo de arXiv:2005.10828).
8. Parágrafo 44. Estava: "Os primeiros pulsares foram descobertos em 1967 por Jocelyn Bell Burnell e Antony Hewish, na Inglaterra." Ficou: "O primeiro pulsar foi descoberto em 1967 por Jocelyn Bell Burnell e Antony Hewish, na Universidade de Cambridge, na Inglaterra." Motivo: em 1967 foi achado o primeiro (os seguintes vieram depois); local precisado.
9. Parágrafo 13 e legenda da fig02. Estava: "com o chão coberto de neve" (matéria) e "com neve no chão" (legenda). Ficou: "com neve no terreno em volta" e "com neve no terreno". Motivo: na foto da direita da montagem, o chão em primeiro plano é asfalto molhado; a neve está no terreno ao fundo.
10. Parágrafo 28. Estava: "à custa de uma resolução angular mais fina". Ficou: "abrindo mão de uma resolução angular mais fina". Motivo: em português, "à custa de" ficou ambíguo (podia ser lido como "por meio de"); o original diz "at the expense of finer angular resolution" (p. 1, legenda do vídeo).
11. Parágrafo 20. Estava: "impede que o ar devolva calor às peças frias". Ficou: "impede que o ar leve calor às peças frias". Motivo: o vácuo evita que o ar conduza calor até as peças; "devolver" sugeria outro mecanismo.

### Suavização

12. Parágrafo 4. Estava: "passou por testes em maio, quando produziu mapas de rádio do plano da Via Láctea". Ficou: "passou por testes de engenharia em maio, fase em que, segundo o comunicado, produziu mapas de rádio do plano da Via Láctea". Motivo: o mapa divulgado tem data de 3 de junho de 2026 no título; a datação em maio é do comunicado e passa a ser atribuída (p. 1, corpo, e quadros do vídeo).
13. Parágrafo 19. Estava: "O dipolo é a antena mais simples que existe". Ficou: "O dipolo é um dos tipos mais simples de antena". Motivo: afirmação absoluta sem respaldo.
14. Parágrafo 6. Estava: "que a equipe chama de top hat (cartola, em inglês)". Ficou: "apelidada de top hat (cartola, em inglês) na legenda". Motivo: o apelido aparece entre aspas na legenda da galeria; não há fala da equipe (p. 1, galeria 7).

### Completude

15. Parágrafo 2. Acrescentado: o instituto como organização "multidisciplinar" e a missão declarada, "liderar a busca da humanidade por entender as origens e a prevalência da vida e da inteligência no universo". Motivo: dado do parágrafo institucional que faltava (p. 1, "About the SETI Institute"). Por causa do acréscimo, o antigo parágrafo 2 foi dividido em dois, e "A missão declarada" virou "O objetivo declarado" para não repetir a palavra.
16. Parágrafo 5. Acrescentado: "o que, segundo o instituto, lhe permite vigiar o céu de rádio continuamente à espera de eventos imprevisíveis". Motivo: o comunicado diz que o campo de visão "enables it to continuously monitor the radio sky for unpredictable astronomical events" (p. 1, corpo); a ideia de vigilância contínua não estava no texto.
17. Parágrafo 24. Acrescentado: "O mapa do hidrogênio divulgado pelo instituto, reproduzido mais adiante, é desenhado numa malha de pequenas células hexagonais, muito mais numerosas que esses 80 pixels, e o comunicado não explica como ele foi montado." Motivo: o texto comparava a imagem do ALPACA a "um mosaico de poucas pastilhas" (80 pixels, p. 1, corpo), mas o mapa da fig03 mostra uma malha fina de células; sem a ressalva, o leitor veria contradição entre texto e figura. O antigo parágrafo da matriz em fase foi dividido em dois.

### Contexto externo acrescentado

18. Parágrafo 29: feixe real de Arecibo em 1,4 GHz, perto de 3,4 minutos de arco, com abertura iluminada de cerca de 225 metros (ver item 3 e a seção 3).

### Metadados

19. editorial.json, linha fina. Estava: "Resfriado a 20 kelvins e sem prato, o ALPACA já mapeou a Via Láctea em testes…". Ficou: "Com antenas resfriadas a 20 kelvins e sem prato, o ALPACA já mapeou a Via Láctea em testes…". Motivo: são os 138 elementos de antena e os amplificadores que ficam a cerca de 20 kelvins, não o instrumento inteiro (p. 1, corpo e galeria 6).
20. editorial.json, estimativa_palavras: 5.511 → 5.651 (número do validador depois das correções).

Conferido e mantido como estava: fonte.json (título, autoria institucional, datas de 22 de dezembro de 2026, endereços e licença, todos de acordo com a ficha e com a página); o título e a chamada para redes (não sugerem detecção; "Nenhuma detecção foi anunciada ainda" está correto).

Erro da fonte registrado, conforme a ficha: o comunicado original (e a republicação) diz "capturing images of the sky using radio waves rather than invisible light"; o sentido é "luz visível", e a matéria escreve "em vez de luz visível" (parágrafo 26). Outros defeitos da fonte não reproduzidos: "ALAPCA" na legenda do vídeo e da galeria 1, "Farenheit" nas galerias 6 e 7, "to1.72" sem espaço, a frase repetida sobre o ruído do receptor e a legenda da montagem duplicada só na republicação.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (conhecimento consolidado ou página lida):
- Sede do Instituto SETI em Mountain View: endereço no rodapé do próprio site (339 Bernardo Ave, Mountain View).
- Prato de Arecibo encaixado numa depressão natural do terreno; cabine do receptor suspensa por cabos acima do prato: conhecimento consolidado.
- Arecibo: 305 metros, em operação desde 1963, maior radiotelescópio de antena única por mais de 50 anos, resultados científicos, colapso no começo de dezembro de 2020: APOD da NASA de 9 de dezembro de 2020 (lida).
- Cornell em Ithaca, Nova York; NSF como agência federal de fomento à pesquisa básica; NVIDIA como fabricante americana: conhecimento consolidado.
- Ondas de rádio como radiação eletromagnética de milímetros a quilômetros; banda L de 1 a 2 GHz (também no artigo do ATA, p. 4); A4 com 21 centímetros de largura; zero absoluto a −273,15 °C; ruído térmico crescente com a temperatura; papel do amplificador de baixo ruído; dipolo e polarização; princípio da matriz em fase; resolução angular proporcional a λ/D; Lua cheia com cerca de 31 minutos de arco: conhecimento consolidado.
- Hidrogênio neutro e spin-flip: previsão de Hendrik van de Hulst em 1944 e detecção por Harold Ewen e Edward Purcell em 1951 (Nature 168, 356), confirmadas por busca na web; vida média do estado excitado de cerca de 11 milhões de anos (o texto diz "da ordem de uma vez a cada 10 milhões de anos"), por busca e pela conta da seção 5.
- Cocconi e Morrison, 1959, na Nature, e a frequência de 1.420 MHz: artigo do ATA, p. 11 (lido).
- Projeto Ozma, de Frank Drake, em 1960, em Green Bank, observando Tau Ceti e Épsilon Eridani perto de 1.420 MHz: confirmado por busca (Wikipedia, arquivo do Instituto SETI, Astronomy.com).
- Buraco d'água entre 1.420 MHz e as linhas da hidroxila, por volta de 1.660 MHz (limite superior varia conforme o autor, 1.662 a 1.667 MHz): busca na web; artigo do ATA (p. 4) confirma a preferência histórica pela banda L por conter o buraco d'água.
- Primeira rajada rápida em dados de arquivo do radiotelescópio de Parkes, na Austrália: resumo de arXiv:0709.4301 (lido) e busca (boletim do ATNF, que cita o receptor multifeixe de Parkes num levantamento das Nuvens de Magalhães).
- Jansky como unidade de densidade de fluxo; Pequena Nuvem de Magalhães como galáxia satélite; MeerKAT na África do Sul: conhecimento consolidado.
- Pulsares como estrelas de nêutrons em rotação rápida, efeito farol; primeiro pulsar em 1967, Bell Burnell e Hewish, Cambridge: conhecimento consolidado.
- GPS e satélites de comunicação na banda L: conhecimento consolidado (o artigo do ATA, p. 4, confirma a interferência "notoriously bad (especially at L-band)" e cita constelações de satélites).
- O Sol como a fonte de rádio mais intensa do céu vista da Terra: conhecimento consolidado.
- Nenhuma tecnoassinatura confirmada até hoje: conhecimento consolidado.

Confiança média (confirmado só por resultado de busca, sem página lida na íntegra):
- Feixe de Arecibo em 1,4 GHz de cerca de 3,4 minutos de arco e abertura iluminada de cerca de 225 metros (média geométrica de 213 por 237 metros): resultados de busca que remetem à página de larguras de feixe do Observatório de Arecibo (NAIC) e a artigos dos levantamentos ALFALFA e ALFA ZOA no arXiv. Os resumos do arXiv baixados nesta checagem não trazem o número.
- Detecção da mesma rajada de SGR 1935+2154 pelo CHIME, publicada na mesma edição da Nature (usado só para precisar "o artigo da equipe do STARE2"; o CHIME não é citado no texto).

## 4. Pendências para o editor humano

1. Número de antenas do ATA: o comunicado diz 43; a página do ATA no site do próprio instituto e o artigo do grupo no The Astronomical Journal (novembro de 2026) dizem 42. A matéria registra a divergência (parágrafo 38) sem resolvê-la.
2. Data dos mapas do hidrogênio: o comunicado situa os testes em maio; o título do painel do modelo do céu dá 3 de junho de 2026 (vídeo de 07h39 a 13h39 UTC; imagem estática da galeria, 11h19 UTC). A matéria expõe a diferença (parágrafo 27).
3. Erro do comunicado original: "rather than invisible light" (sentido: luz visível). A matéria escreve "luz visível".
4. Direitos das figuras: as quatro imagens são do Instituto SETI, com "© 2026 SETI Institute. All rights reserved." no rodapé e nenhuma licença aberta. Entram como reprodução para fins jornalísticos, com crédito; decisão do editor.
5. Galeria da página: o comunicado traz um carrossel de dez imagens com legendas próprias, que a ficha não registrou e que a matéria usa como texto (criostato, top hat, 138 dipolos, 12 digitalizadores, 25 computadores com duas GPUs cada, fibras, calibração com o Sol, definição de comissionamento, Pollak e Jeffs). As figuras seguem a ficha (quatro imagens); o editor decide se acrescenta fotos da galeria (as mais informativas: criostato inteiro, matriz de dipolos, racks de computação, calibração com o Sol) ou troca o quadro do vídeo pela imagem estática de 5.400 px, que traz os anéis de altura.
6. Foto de abertura: segundo os dados do arquivo original, é de Utah, em janeiro de 2025, antes da mudança; o comunicado não diz onde nem quando foi feita. A legenda usa a informação dos metadados, com essa ressalva.
7. Leitura de imagem: "grande calota do céu em torno do zênite" (parágrafo 5) é leitura da reportagem nos anéis de altura da imagem estática da galeria (o disco mapeado vai do zênite até algo como 40 graus de altura); nenhum número foi publicado.
8. Leitura de imagem: a malha de células hexagonais do mapa do ALPACA, muito mais numerosa que os 80 pixels do comunicado (parágrafo 24). A reportagem não sabe como o mapa foi montado (feixes formados depois, interpolação ou outro método); o comunicado não explica.
9. Contexto confirmado só por resumo de busca: feixe real de Arecibo (3,4 minutos de arco) e abertura iluminada (225 metros); limites do buraco d'água; datas de van de Hulst, Ewen e Purcell; alvos do Projeto Ozma; o achado da rajada de Lorimer em dados de Parkes.
10. Coordenadas do modelo do céu: 40,82° N e 121,50° O, arredondadas, na região do observatório; a posição exata do ALPACA não está na fonte.
11. Inferências da redação, todas marcadas no texto: ver seis vezes mais céu equivaleria a cobrir uma região em um sexto do tempo (parágrafo 8); a falta de nitidez ajuda a explicar a parceria com o ATA (parágrafo 38); o acompanhamento com o ATA ajudaria a separar sinal cósmico de interferência humana (parágrafo 45); o interesse em rajadas próximas, lido à luz da recomendação do grupo do STARE2 (parágrafo 35); "uma dificuldade que interessa ao ALPACA", tirada do artigo do ATA (parágrafo 37). O mesmo artigo afirma que nenhum programa de céu inteiro e tempo integral existe hoje em rádio; foi escrito antes de o ALPACA entrar em operação em Hat Creek e não foi usado como confirmação nem desmentido da alegação de exclusividade.
12. Alegações de exclusividade e de desempenho ("o único monitor de céu inteiro na banda L com resfriamento criogênico", "o mais sensível em operação nessas frequências") são do instituto e de Joe Bright, sem dado de comparação; a matéria as atribui.
13. Capítulo de Green Bank: resultados de busca indicam que, entre 2021 e 2023, o ALPACA foi adaptado para o Telescópio de Green Bank, com descrições de 69 elementos de polarização dupla e 40 feixes; o comunicado não fala nisso, o host da Universidade Cornell não estava liberado e nada disso entrou na matéria.
14. Dia do colapso de Arecibo: a matéria diz "no começo de dezembro de 2020", como a página da NASA; o dia (1º de dezembro) só foi confirmado por busca e não foi usado.
15. Versão conferida: comunicado na versão da página baixada em 24 de dezembro de 2026 (metadados: publicado em 21 de dezembro, modificado em 22 de dezembro; vale a data impressa, 22 de dezembro). O artigo do ATA foi lido na versão do arXiv (enviada em 11 de novembro de 2026), não na versão publicada no The Astronomical Journal (3 de novembro de 2026); trechos podem diferir.
16. Endereços que não abriram ou não foram abertos: www.nature.com respondeu 503 a um pedido da coordenação (dispensável); o PDF do comunicado no calameo.com não foi aberto (o texto da página já é o comunicado); o site da Universidade Cornell não estava liberado.
17. Margem da postagem curta: o corpo tem 835 palavras (acima da faixa de 790 a 830 da convenção) e o total contando tudo é de 844, dentro do teto de 850. Qualquer acréscimo na postagem precisa ser compensado com corte (ver seção 7).

## 5. Contas refeitas

- 300 milhas × 1,609 km = 482,8 km → "cerca de 480 quilômetros" de San Francisco. Correto.
- 1.000 pés × 0,3048 m = 304,8 m → "305 metros". Correto.
- 20 pés × 0,3048 m = 6,096 m → "cerca de 6,1 metros". Correto.
- 20 K − 273,15 = −253,15 °C → "cerca de −253 °C"; em Fahrenheit, −253,15 × 9/5 + 32 = −423,67 °F, que o comunicado arredonda para −424 °F. Correto.
- 295 K − 273,15 = 21,85 °C → "22 °C"; 295 ÷ 20 = 14,75 → "cerca de 15 vezes". Correto.
- Comprimento de onda, λ = c ÷ f: 299.792.458 m/s ÷ 1,30 × 10⁹ Hz = 0,2306 m (23,1 cm); ÷ 1,72 × 10⁹ Hz = 0,1743 m (17,4 cm); ÷ 1,4204 × 10⁹ Hz = 0,2111 m (cerca de 21 cm, a largura de uma folha A4, 210 mm). Correto.
- 1.420,4 MHz está entre 1.300 e 1.720 MHz; o buraco d'água, de 1.420 a cerca de 1.662–1.667 MHz, também. "A banda do ALPACA cobre toda essa região": correto.
- 25 computadores × 2 GPUs = 50 GPUs, igual ao número do corpo do comunicado. Correto.
- Vídeo: 135 quadros ÷ 4,5 s = 30 quadros por segundo; quadro 1 = 07h39 UTC, quadro 68 = 10h39 UTC, quadro 135 = 13h39 UTC (conferidos), isto é, 6 horas em 134 intervalos, cerca de 2,7 minutos de céu por quadro. 6 h = 21.600 s; 21.600 ÷ 4,5 = 4.800 → "cerca de 4.800 vezes". Correto.
- Horário de verão do Pacífico em junho = UTC − 7: 07h39 − 7 h = 0h39; 13h39 − 7 h = 6h39. Correto.
- Arecibo pela regra simples: 0,211 m ÷ 305 m = 6,92 × 10⁻⁴ rad × 3.437,7 minutos de arco por radiano = 2,38 minutos de arco → "cerca de 2,4". Com a abertura iluminada: 0,211 ÷ 225 = 9,38 × 10⁻⁴ rad = 3,2 minutos de arco (× 1,02 de fator de iluminação ≈ 3,3), coerente com o feixe medido, de cerca de 3,4. Comparação com a Lua (cerca de 31 minutos de arco): 2,38 ÷ 31 = 0,077 (menos de um décimo); 3,4 ÷ 31 = 0,11 (cerca de um nono). Corrigido no texto.
- Concessão (2018) ao colapso (dezembro de 2020): de 2 anos (se a concessão foi em dezembro de 2018) a 2 anos e 11 meses (se foi em janeiro) → "dois a três anos". Correto.
- Colapso (dezembro de 2020) à chegada em Hat Creek (fevereiro de 2026): 5 anos e 2 meses → "pouco mais de cinco anos". Correto.
- Descoberta das rajadas (2007) a 2026: 19 anos → "quase duas décadas". Correto.
- 0,00001 = 1 ÷ 100.000 → "um cem-milésimo do céu". Correto.
- 12 milhas × 1,609 = 19,3 km → "uns 19 quilômetros" (estrela de nêutrons, página da NASA de 2025; pulsar de Vela, página da NASA de 2013). Correto.
- Sobreposição das faixas: STARE2, 1.281 a 1.468 MHz (187 MHz); ALPACA, 1.300 a 1.720 MHz; faixa comum, 1.300 a 1.468 MHz = 168 MHz, ou 90% da faixa do STARE2 → "se sobrepõe em boa parte". Correto.
- Seis vezes mais céu de uma vez → uma mesma área coberta em 1 ÷ 6 do tempo, com a mesma sensibilidade por feixe → "cerca de um sexto do tempo", conta marcada como da reportagem. Correto em princípio.
- Vida média do hidrogênio no estado excitado: coeficiente de emissão espontânea A = 2,87 × 10⁻¹⁵ s⁻¹; 1 ÷ A = 3,48 × 10¹⁴ s ÷ 3,156 × 10⁷ s por ano = 11 milhões de anos → "da ordem de uma vez a cada 10 milhões de anos". Correto como ordem de grandeza.

## 6. Figuras

- fig01 (foto de abertura, 1200 x 900 px): a imagem mostra a parte superior cilíndrica e branca do instrumento, com aros, rebites e uma alça, sob céu noturno com estrelas e nuvens, e a borda de uma estrutura à esquerda; legenda e texto alternativo conferem. A legenda traduz fielmente o texto que o comunicado põe sob a imagem, com o condicional em "sinais que indicariam vida inteligente", e não diz que a foto é de Hat Creek (data e lugar vêm dos metadados do arquivo, com a ressalva). Crédito conforme a ficha. Marcador depois do parágrafo 5 (monitor de céu inteiro), antes do parágrafo 6, que descreve a foto: posição correta.
- fig02 (montagem, 1200 x 450 px): à esquerda, o instrumento pendurado no guindaste diante de uma montanha (com o "Y" de Provo na encosta); à direita, uma empilhadeira retira do caminhão o cilindro envolto em plástico branco, com neve no terreno e antenas ao fundo, na borda direita. Única correção: "neve no chão" virou "neve no terreno" (o chão em primeiro plano é asfalto molhado). O restante confere com a legenda original. Marcador depois do parágrafo 13 (guindaste e descarregamento): posição correta.
- fig03 (último quadro do vídeo, 2430 x 1080 px): conferidos os rótulos "1420.4 MHz sky at 2026-06-03T13:39:00 UTC", "lat 40.82°, lon -121.50°", "log10 T [K]" (de −1 a 2), "ALPACA beam map" e "Mag (dB arb)" (de cerca de 12 a 14,5), e os azimutes de 0° a 315°. O plano da Via Láctea cruza os dois discos em diagonal, do canto inferior esquerdo ao superior direito; o mapa do ALPACA é mais borrado e desenhado em células hexagonais. A legenda (data do título do painel, seis horas de céu, troca de resolução por campo de visão, resultado inicial de engenharia) confere; nenhum valor das escalas foi lido além dos rótulos. Crédito conforme a ficha. Marcador depois do parágrafo 27 (o vídeo) e antes do parágrafo 28 (os dois painéis): posição correta.
- fig04 (equipe, 1200 x 900 px): quatro pessoas na neve, com antenas do ATA ao fundo e a base de uma antena à direita; a ordem da esquerda para a direita (Amit Vishwas, Alex Pollak, Mitchell Burnett, Rebecca Haymore) e as instituições conferem com a legenda original. Crédito conforme a ficha. Marcador depois do parágrafo 41 (plano de coordenação com o ATA) e antes do parágrafo 42, que descreve a foto: posição correta.
- Nenhuma legenda cita outra figura pelo número; os quatro créditos trazem autoria (Instituto SETI), ano (2026), origem (comunicado; fig03 como quadro de vídeo) e situação de direitos. As quatro imagens em imagens/ estão em RGB, sem metadados e na largura original.

## 7. Rodadas finais

Auditoria final feita em 25 de dezembro de 2026, depois da revisão de texto e da produção da postagem curta e do kit.

### Numeração e contagens

Os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.651 palavras, 47 parágrafos). A revisão de texto não dividiu, juntou nem moveu parágrafos: a versão final tem os mesmos 47 parágrafos, na mesma ordem, e os números citados nas seções anteriores continuam apontando para os mesmos trechos (por exemplo, "luz visível" no parágrafo 26, a data de 3 de junho no 27, o feixe de Arecibo no 29, as 43 antenas no 38). Mudou a contagem de palavras: 5.701 depois da revisão e 5.707 depois desta auditoria.

### O que a revisão de texto mudou e a conferência dessas frases

A comparação parágrafo a parágrafo entre a versão conferida e a revisada mostra mudanças de redação em 42 dos 47 parágrafos (só os parágrafos 14, 30, 35, 43 e 46 ficaram idênticos). São trocas de palavras ("cerca de" por "uns" ou "aproximadamente"; "segundo" por "conforme", "de acordo com" ou "informa"), novas formas de atribuir as contas ("numa conta simples da reportagem", "calcula a reportagem", "convertido pela reportagem"), reordenação de frases (parágrafo 2, dados institucionais; parágrafo 3, o acrônimo depois do novo endereço; parágrafo 13, a legenda oficial da montagem passou para o fim) e alguns acréscimos curtos de explicação ("foto astronômica do dia", "UTC", "a sexagésima parte de um grau", "na sigla em inglês").

Conferência: as dez citações entre aspas são idênticas, letra por letra, às da versão conferida; os 121 números do texto são os mesmos, nas mesmas quantidades; nomes, cargos e instituições não mudaram. Cada frase alterada que tem número, unidade, nome, data, citação, relação de causa ou grau de certeza foi comparada de novo com a fonte: corpo, quadro de resumo e legendas do comunicado (parágrafos 2 a 5, 8 a 13, 18, 27, 28, 41, 44 e 47), legendas da galeria (6, 19 a 22, 25 e 26: criostato, tampa, dipolos, lasers, fibras que saem "through the base of this section", 12 digitalizadores, 25 computadores, o Sol como calibrador, a definição de comissionamento), páginas da NASA (7, 10, 33, 34 e 44), o resumo de Lorimer et al. (31), o artigo do grupo do ATA (36, 37, 39, 40 e 45: definição de tecnoassinatura, "more energy-efficient in bit-rate … than higher-energy photons", "generally quite quiet", banda L preferida "because it contains the Water Hole", feixe sintetizado menor "by a factor of approximately 50", alimentadores, interferência) e as páginas do ATA, do HCRO e de Joe Bright (1, 38 a 40, 42 e 45). Nenhuma frase mudou de sentido. O grau de certeza ficou igual ou mais cauteloso (parágrafo 18, "O ALPACA seria, diz a nota"; parágrafo 45, "em tese ajudaria"); "justamente por conter o buraco d’água" (parágrafo 37) só enfatiza a causa que o artigo dá ("because").

Correções nesta rodada, em frases reescritas na revisão:

1. Parágrafo 20. Estava: "Pelas mesmas contas, uma peça a 20 kelvins está, na escala absoluta, quase 15 vezes mais fria…". Ficou: "Pela conta da reportagem, uma peça a 20 kelvins…". Motivo: a revisão trocou "pelas contas da reportagem" por "pelas mesmas contas", que remetia ao parágrafo anterior; a conta (295 ÷ 20 = 14,75) volta a ter atribuição explícita.
2. Parágrafo 29. Estava: "detalhes de uns 2,4 minutos de arco (a sexagésima parte de um grau), pelas contas da reportagem". Ficou: "detalhes de uns 2,4 minutos de arco, pelas contas da reportagem (cada minuto de arco é a sexagésima parte de um grau)". Motivo: o parêntese acrescentado na revisão, logo depois de "2,4 minutos de arco", podia ser lido como se os 2,4 minutos fossem a sexagésima parte de um grau.
3. Parágrafos 17 e 37. "buraco d'água" passou a "buraco d’água" (apóstrofo curvo).

### Postagem curta e kit

Conferidos contra a matéria e a fonte todos os números, nomes, cargos e datas da postagem e do kit (305 metros, 1963, mais de 50 anos, 2018, seis vezes mais céu, dezembro de 2020, fevereiro, março, abril, maio e outubro de 2026, 480 quilômetros, 138 elementos, 20 kelvins e −253 °C, 1,30 a 1,72 GHz, 50 GPUs, 80 pixels, 1.420,4 MHz e 21 centímetros, 1959, 2007, 43 e 42 antenas de 6 metros) e as duas citações, de Mitchell Burnett e de Bill Diamond, iguais às da matéria e fiéis ao comunicado. Sem artigo científico, não há linha da revista, e o lide não usa "segundo um novo estudo"; o "Saiba mais" é o url_principal de fonte.json; a palavra-chave (ALPACA) e as quatro secundárias aparecem na postagem; não há aspas retas no corpo; tags_blog e tags_maiusculas são idênticas (30 itens em maiúsculas); as posições do briefing conferem com os marcadores (antes dos parágrafos 1, 9 e 15), e os dipolos "em forma de cruz" do briefing 2 conferem com a foto da matriz na galeria. Correções:

1. post-blog.md, parágrafo 2. "Procurar esses sinais assim é como esperar estrelas cadentes…" → "Buscá-las assim é como esperar estrelas cadentes…". Motivo: corte para compensar os acréscimos abaixo; sentido mantido.
2. post-blog.md, parágrafo 3. "que capta ondas de rádio entre 1,30 e 1,72 gigahertz (GHz)" → "que capta ondas de rádio da banda L, entre 1,30 e 1,72 gigahertz". Motivo: "banda L" aparecia na postagem sem explicação; agora fica ligada à faixa de frequências. A sigla GHz, não usada adiante, saiu.
3. post-blog.md, parágrafo 10. "Perto de um celular, é um mosaico de poucas pastilhas…" → "Numa comparação nossa, perto de um celular, é um mosaico…". Motivo: a comparação com câmeras comuns tem de vir marcada como da redação (na matéria, "numa comparação livre da reportagem").
4. post-blog.md, parágrafo 13. "abrindo mão da resolução angular" → "abrindo mão de resolução angular mais fina". Motivo: a legenda do vídeo diz "at the expense of finer angular resolution"; a forma anterior sugeria que o instrumento não tem resolução alguma.
5. post-blog.md, parágrafo 14. "As rajadas rápidas de rádio são o alvo principal" → "estão entre os alvos principais". Motivo: o comunicado diz "Among its prime targets are FRBs".
6. kit.json, meta_texto.paragrafos (2º). "os primeiros mapas da Via Láctea feitos nos testes de engenharia" → "os primeiros mapas da Via Láctea feitos pelo ALPACA nos testes de engenharia". Motivo: sem o sujeito, a frase podia ser lida como os primeiros mapas da Via Láctea de todos os tempos.
7. kit.json, meta_texto.paragrafos (3º). "possíveis tecnoassinaturas com o Allen Telescope Array. Nenhum sinal foi detectado até agora" → "possíveis tecnoassinaturas, sinais de tecnologia extraterrestre, com o Allen Telescope Array. Nenhuma rajada nem tecnoassinatura foi anunciada até agora". Motivo: termo técnico sem explicação; e "nenhum sinal foi detectado" contradiz o comunicado, segundo o qual o ALPACA observou fontes de rádio brilhantes e o hidrogênio da Via Láctea nos testes. O que não houve foi rajada ou tecnoassinatura anunciada.
8. kit.json, seo.meta_descricao. "nada foi detectado ainda" → "nenhuma foi anunciada ainda" (mesmo motivo; 145 caracteres).
9. kit.json, seo.alternativos (1º). "Instituto SETI instala em Hat Creek câmera de rádio feita para Arecibo" → "Instituto SETI recebe em Hat Creek câmera de rádio feita para Arecibo". Motivo: segundo o comunicado, a instalação foi feita pelas equipes da BYU e de Cornell, com o pessoal do HCRO.
10. Contagens regravadas com os números do validador: kit.json, seo.contagem_palavras 829 → 835 (contagem_paragrafos continua 18); editorial.json, estimativa_palavras 5.701 → 5.707.

Mantido de propósito: o título SEO com 'órfã' entre aspas simples retas, como pede a convenção do kit para a analogia do título (aspas aceitas pelo blog); a chamada para redes de editorial.json ("Nenhuma detecção foi anunciada ainda", dita logo depois dos lampejos breves).

### Alterado por último sem nova conferência

Nada. As correções desta rodada foram conferidas contra a fonte nesta própria auditoria, e depois delas só foram regravadas as contagens. Pendência nova acrescentada à seção 4: item 17 (margem da postagem).

Estado final: reportagem com 5.707 palavras, 47 parágrafos e 4 figuras; corpo da postagem com 835 palavras em 18 parágrafos; total da postagem contando corpo, intertítulo (6 palavras), linha da revista (não há, por não haver artigo) e “Saiba mais” (3 palavras): 844 palavras, dentro do teto de 850; validadores (validar.py tudo --sem-artigo): fonte.json, figuras.json, materia.md, editorial.json, kit.json e post-blog.md APROVADOS, sem erros nem avisos.
