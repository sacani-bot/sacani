# VERIFICAÇÃO — matéria 01 (relato de Dale Andersen: trégua entre duas tempestades na pista Ultima) · edição de 21 de dezembro de 2026

Checagem feita em 22 de dezembro de 2026 contra o post do Astrobiology.com de 21 de dezembro de 2026 (texto e HTML, publicado às 17:16:16 UTC e modificado às 17:18:37 UTC), as quatro imagens do post vistas uma a uma, os relatos anteriores da temporada (16 de outubro a 19 de dezembro de 2026), o artigo de Herman, Wenta e Cheng (2021) e, para coerência, as matérias de 5, 14, 15 e 19 de dezembro; "p. 1" é o post inteiro, que tem uma página só, e os relatos anteriores são citados pela data. Os parágrafos (§) são contados pelo texto da matéria, sem os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 280 afirmações (números, unidades, datas, dias da semana, horários, nomes, instituições, atribuições, citações entre aspas, relações de causa e efeito e descrições de imagem), nos 43 parágrafos.
- figuras.json: cerca de 30 afirmações (quatro legendas, textos alternativos, legendas originais e créditos), com as quatro imagens abertas.
- editorial.json e fonte.json: cerca de 25 afirmações (título, linha fina, chamada, lista de fontes, autoria, veículo, licença, número de figuras).
- Total aproximado: 335 afirmações.
- Saldo: 12 erros ou imprecisões corrigidos (11 na matéria, 1 nas legendas), 3 suavizações, 1 acréscimo de completude, nenhum contexto externo novo, 2 correções de metadados. Nenhum número da fonte estava trocado; os erros estavam na descrição dos cartões (o que cada quadro diz, onde termina cada rodapé), na localização da pista e numa atribuição de temperatura.
- Validadores, depois das correções: materia APROVADO (5.522 palavras, 43 parágrafos, 4 figuras no texto, nenhum parágrafo acima de 160 palavras); editorial APROVADO (estimativa_palavras regravada para 5522); figuras APROVADO (4 figuras).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §8. Estava: "A pista fica no Oásis de Schirmacher, faixa de rocha livre de gelo [...], em aproximadamente 70,823° de latitude sul e 11,641° de longitude leste, segundo a prévia". Ficou: "A pista fica na região do Oásis de Schirmacher, faixa de rocha livre de gelo [...], e a base aérea está em aproximadamente 70,823° [...], segundo a prévia"; e "Suas vizinhas são duas estações científicas do oásis". Motivo: a prévia de 16 de outubro dá as coordenadas da "Ultima Airbase" e situa no oásis as estações vizinhas ("the nearby research stations at Schirmacher Oasis"); uma pista de gelo não fica sobre rocha livre de gelo. Formulação alinhada às matérias de 15 e 19 de dezembro.
2. §10. Estava: "Cada ponto mostra a posição prevista do centro de uma tempestade a cada 12 horas". Ficou: "Cada ponto colorido mostra a posição prevista [...]". Motivo: no mapa, os pontos pretos sobre a linha cheia ("path so far") marcam posições já percorridas (sábado 18h, domingo 6h, 12h e 18h, segunda 0h); só os pontos coloridos são "Forecast position every 12 hours" (p. 1, cartão "Storm Tracker").
3. §16. Estava: "na caixa vermelha do canto direito". Ficou: "na caixa de contorno vermelho, à direita". Motivo: a caixa "Storm 2 closest to the runway" é branca com borda vermelha e fica no lado direito do mapa, à meia altura, não no canto (p. 1, cartão "Storm Tracker").
4. §17. Estava: "Todos os quadros dos cartões falam em vento de leste." Ficou: "Os três quadros do mapa e o quadro do momento, no cartão de atualização, falam em vento de leste." Motivo: no cartão "Antarctic Storm Update", os quadros "Today: the lull" e "Tuesday: storm 2" não dão a direção do vento; só "Right now" diz "East wind" (p. 1).
5. §18. Estava: "O rodapé termina com a ressalva de que 'não é um produto oficial'". Ficou: "Na mesma frase, o rodapé traz a ressalva [...]". Motivo: depois de "it is not an official product" o rodapé do mapa ainda traz "Runway winds: multi-model forecast checked against Novolazarevskaya station reports" (p. 1).
6. §24. Estava: "tinha nos dois cartões vento de leste de 84 a 100 km/h". Ficou: "tinha nos dois cartões vento de 84 a 100 km/h, de leste segundo o mapa". Motivo: a direção só aparece no quadro "Tuesday: storm 2 peak" do mapa; o quadro de terça do cartão de atualização não a dá (p. 1).
7. §25. Estava: "O cartão de atualização não traz números para esse dia, só a frase de que o vento diminui devagar na quarta e o gráfico". Ficou: "não traz números de vento para esse dia, só a previsão de 4 a 10 cm de neve nova, a frase [...] e o gráfico". Motivo: o quadro "New snow" do cartão de atualização dá "Wednesday 4 to 10 cm (2 to 4 in)" (p. 1).
8. §25. Estava: "as curvas sobem da trégua até o pico e depois descem devagar até o fim do gráfico". Ficou: "depois descem, mais devagar ao longo da quarta, até o fim do gráfico". Motivo: no gráfico, a queda do pico de terça até a madrugada de quarta é mais rápida que a da quarta; leitura qualitativa da imagem (p. 1, cartão de atualização).
9. §29. Estava: "O cartão termina com uma frase sobre isso". Ficou: "Perto do fim, logo acima do rodapé, o cartão traz uma frase sobre isso". Motivo: abaixo da frase em itálico vem o rodapé "Forecast, not observation. Sources: [...] Prepared 0810 UTC" (p. 1).
10. §29. Estava: "Em 25 de outubro, segundo o relato daquele dia, uma tempestade deixou de 70% a 80% da pista sob uns 30 cm de neve". Ficou: "Segundo o relato de 25 de outubro, uma tempestade tinha deixado [...]". Motivo: o relato de 25 de outubro, como o dossiê da edição de 15 de dezembro o registra, conta a tempestade e a limpeza já feitas; a data da tempestade não é dada.
11. §38. Estava: "Fica congelado o ano inteiro sob vários metros de gelo, tem temperatura média anual de cerca de −10 °C". Ficou: "Com temperaturas médias anuais de cerca de −10 °C, fica congelado o ano inteiro sob vários metros de gelo". Motivo: o texto do Observatório da Terra da NASA (republicado em 12 de março de 2026) diz "With mean annual temperatures of about minus 10 degrees Celsius [...], Lake Untersee remains frozen year-round"; o número é a causa do congelamento, não a temperatura da água do lago, que é líquida sob o gelo. A frase segue agora a estrutura da fonte.
12. figuras.json, fig02. Estava: "e cada ponto é a posição prevista do centro de uma tempestade a cada 12 horas". Ficou: "e cada ponto colorido é a posição prevista [...]". Motivo: o mesmo do item 2.

### Suavização

13. §14. Estava: "Às 8h30 UTC de segunda, sua pressão central era de 964 hPa." Ficou: "Para as 8h30 UTC de segunda, o mapa lhe dava pressão central de 964 hPa." Motivo: o "now 964 hPa" está num cartão que se declara "Forecast, not observation" e cujas posições vêm de uma rodada do modelo de 20,5 horas antes; não é medição (p. 1).
14. §16. Estava: "Na terça, com 949 hPa no meio do ciclone, o desnível entre ele e o ar sobre o continente seria maior." Ficou: "Pela leitura da reportagem, na terça, [...]". Motivo: o cartão só diz "The strongest winds come earlier, on Tuesday, when the storm is at its deepest"; a explicação pelo gradiente é da redação (física correta, mas não está na fonte).
15. §32. Estava: "É a imagem a que Andersen se referia ao dizer que a equipe tinha sumido da vista da câmera". Ficou: "No post, é esse o quadro que acompanha a mensagem em que Andersen diz que a equipe tinha sumido da vista da câmera". Motivo: o post põe o quadro logo depois da mensagem de 20 de dezembro, com legenda própria, mas Andersen não diz a que quadro se refere (p. 1).

### Completude

16. §10. Acrescentado: "e que o ponto claro indica tempestade fraca e o escuro, muito forte". Motivo: dado da legenda do mapa que faltava ("Pale dot = weak storm, dark dot = very strong", p. 1). O resto do inventário do dossiê (seções 2.2 a 2.8) está na matéria: as cinco frases da mensagem de 21 de dezembro, as três de 20 de dezembro, todas as pressões previstas, as distâncias, os três quadros do mapa, os três quadros, a neve, as datas de voo e as fontes do cartão de atualização, a frase final do cartão e as legendas das duas webcams.

### Contexto externo acrescentado

Nenhum.

### Metadados

17. editorial.json, fontes, entrada "Space Today (5 de dezembro de 2026)". Estava: "registra os boletins de 11, 16 e 28 de novembro de 2026 (tempestade na base, barraca arrancada pelo vento, ventos no lago com ar calmo na base)". Ficou: "registra os boletins de 11, 15, 16 e 28 de novembro de 2026 (tempestade na base com noite calma no lago, barraca arrancada pelo vento de sul, ventos no lago com ar calmo na base)". Motivo: a matéria (§36) usa o boletim de 15 de novembro (barraca arrancada, rajada estimada em perto de 50 m/s) e a explicação de 16 de novembro (vento de sul), como registra a errata (seção 9) do dossiê de 5 de dezembro.
18. editorial.json. Estava: "estimativa_palavras": 5449. Ficou: 5522, número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (conhecimento consolidado; vários itens também aparecem nas matérias de 15 e 19 de dezembro, já checadas):
- UTC como escala de referência da aviação e da meteorologia; horário de Brasília igual a UTC−3 (sem horário de verão desde 2019).
- Solstício de dezembro em 21 de dezembro de 2026, início astronômico do verão austral, dia mais longo do ano no hemisfério Sul (o dossiê registra resumos de busca que dão cerca de 20h50 UTC; a matéria usa só a data).
- Terra da Rainha Maud: setor da Antártida Oriental voltado para o Atlântico Sul, reivindicado pela Noruega desde 1939; Tratado da Antártida assinado em 1959, em vigor desde 1961, com as reivindicações congeladas.
- Novolazarevskaya aberta em 1961; Troll é estação norueguesa; Instituto SETI é organização americana sem fins lucrativos.
- Física de baixas pressões: convergência e ascensão do ar, giro horário no hemisfério Sul, energia de contraste de massas de ar nos ciclones extratropicais e de oceano quente nos furacões, cavado circumpolar antártico (o dossiê registra resumo de busca), "enchimento" da baixa, vento de leste ao sul do centro, gradiente de pressão como motor do vento.
- Hectopascal igual a 100 pascais e ao milibar; atmosfera-padrão de 1.013,25 hPa ao nível do mar; isóbaras.
- Modelo numérico de previsão, grade, rodada, caos atmosférico e incerteza que cresce com o prazo; mesoescala como faixa intermediária entre nuvem isolada e sistemas de escala continental.
- Estações antárticas transmitem observações de rotina à rede da Organização Meteorológica Mundial.
- Vento sustentado (média de 10 minutos na Organização Meteorológica Mundial; 1 ou 2 minutos em serviços dos Estados Unidos) e rajada (pico de poucos segundos); escala de Beaufort (força 9, 75 a 88 km/h; força 10, 89 a 102 km/h; força 12 a partir de 118 km/h).
- Nevasca no uso do serviço meteorológico dos Estados Unidos (56 km/h ou mais, visibilidade abaixo de 400 m, pelo menos três horas); neve arrastada e neve soprada na convenção da Organização Meteorológica Mundial; branco total (o dossiê registra resumo de busca do glossário da Sociedade Meteorológica Americana).
- Formação de montes de neve atrás de obstáculos; pouso contra o vento; limites de vento das aeronaves; necessidade de limpar a pista.
- Força do vento proporcional ao quadrado da velocidade.
- Costa antártica com temperaturas de verão perto de 0 °C, mais altas que as do planalto.
- Ônibus urbano de uns 12 m; quadra oficial de basquete de 28 m.
- Programa Artemis, da NASA; cianobactérias fazem fotossíntese; testemunho de sedimento.

Confiança média:
- Weatherport como "abrigo de tecido": apoiado no relato de 28 de outubro tal como registrado na matéria de 19 de dezembro (estrutura de tecido sobre armação metálica), não relido nesta checagem.
- "Na costa antártica, com as baixas passando ao largo, sobre o oceano, predominam por isso os ventos de leste" (§17): simplificação correta do mecanismo principal; outros fatores (ventos catabáticos, relevo) também contam.
- "Modelos globais, de grade mais grossa, tendem a errar de modo sistemático num ponto específico" (§21): conhecimento geral de previsão, sem fonte aberta.
- "O '24 km' do rótulo indica o espaçamento da grade" (§19): leitura usual da designação; os resumos de busca registrados no dossiê (páginas do AMPS no NCAR, não abertas) citam uma grade de 24 km.
- A explicação, no §16, de por que o vento de terça seria mais forte que o de quarta: física correta, agora marcada como leitura da reportagem.

Nenhum caso duvidoso exigiu busca nova na web nesta checagem; os itens marcados acima como resumo de busca vêm do dossiê da matéria.

## 4. Pendências para o editor humano

1. Autoria dos cartões de previsão: não declarada no post. Os metadados dos dois PNG dizem só que foram gerados com Matplotlib 3.11.2, e os nomes dos arquivos têm versão (v1.0, v1.2). A matéria não os atribui a ninguém. Em novembro, o site publicou previsões feitas por modelos de inteligência artificial (registro do dossiê da edição de 5 de dezembro), mas nada indica nem desmente que estes cartões tenham a mesma origem; a matéria não toca no assunto. Se o editor quiser a autoria, a pergunta vai a Keith Cowing.
2. Direitos das imagens: nenhuma licença declarada. Webcam da Ultima Antarctic Logistics e cartões de autoria não informada, reproduzidos como reportagem com crédito; decisão editorial.
3. Inconsistências da fonte, atribuídas e não resolvidas na matéria: visibilidade de "about 30+ meters" no texto de Andersen (sem hora) contra "several hundred meters" no cartão das 8h UTC; 49 km/h ao lado de 31 mph no mesmo cartão; "about 590 km (360 miles)" e "about 600 km (370 miles)" no mapa; tempestade 1 "fading" com "now 968 hPa", mas rótulo "Wed 0000 964 hPa" ao lado dela (a matéria não cita o rótulo); cabeçalho "0800 UTC" contra "Prepared 0810 UTC" e nome de arquivo "0810UTC"; segunda-feira com "drifting snow" no mapa e sem isso no cartão de atualização; nomes de arquivo das webcams trocados em relação aos carimbos (Dale20dec2026.jpg tem carimbo de 21 de dezembro; Dale21Dec2026.png, de 20 de dezembro, e o texto alternativo desta diz 21); o boletim de 28 de novembro fala na base "a 80 km" do lago, e a distância em linha reta pelas coordenadas da prévia é de uns 88 km (a matéria só cita a frase).
4. Fusos não informados: o dos carimbos das webcams e o da "meia-noite" de Andersen. A matéria não converte.
5. Leituras de imagem, sem número escrito na fonte: a trajetória da tempestade 1 (vinda do noroeste, com marcas de sábado 18h e domingo 6h e 18h, tocando a costa e dobrando para oeste); o desenho das curvas do gráfico de vento (só qualitativo, sem valores); a comparação a olho entre o quadro da webcam de 21 de dezembro e o de 15 de dezembro (mais neve ao pé das paredes); "o que a webcam registrou naquele dia ficou muito perto disso" (branco total) no §31.
6. Estágio da informação: tudo o que a matéria diz de terça, 22 de dezembro, em diante é previsão dos cartões ou de Andersen; hoje é o dia previsto do pico e não há relato posterior baixado. As datas de voo (27 e 28 de dezembro) são estimativas do cartão, não voo marcado. A matéria pode envelhecer rápido.
7. Inferências da redação que ficaram no texto: a explicação pelo gradiente de pressão (§16, agora marcada); "a imagem de destaque do post mostra a base nesse intervalo" (§3), que supõe o carimbo 14:51:05 dentro da trégua; "As mensagens de 20 e 21 de dezembro, ao menos, chegaram ao editor" (§41); a atribuição a Cowing, no §41, da frase da prévia sobre o programa Artemis (o parágrafo está na voz do editor, "Join us as we follow Dale", mas não é assinado).
8. Relatos usados só pelo que dossiês anteriores registram, sem releitura nesta produção: 25 de outubro (dossiê de 15 de dezembro); 11, 15, 16 e 28 de novembro (errata do dossiê de 5 de dezembro). O boletim de 28 de novembro trazia nota de que a análise e a previsão eram de um modelo de inteligência artificial; a matéria atribui os números daquele dia "ao boletim", não a Andersen.
9. AMPS: o artigo de 2021 fala em resolução de 8 km e o cartão em "AMPS 24 km model"; os resumos de busca do dossiê sugerem grades aninhadas de 24 e 8 km, mas a matéria, por instrução da ficha, não explica a diferença. As siglas dos seis modelos globais ficam sem desdobrar, também por instrução da ficha.
10. Pista Ultima e pista de Novo: os textos não esclarecem se são a mesma; a matéria registra a dúvida.
11. Endereços não abertos: nenhuma página do astrobiology.com foi aberta nesta checagem (instrução da coordenação; o post e os relatos já estavam baixados); forecastantarctica.com e as páginas do AMPS no NCAR não foram tentados; o artigo sobre rios atmosféricos em link.springer.com devolveu verificação antirrobô à coordenação e não foi tentado de novo.
12. Versão conferida: post publicado em 21 de dezembro de 2026 às 17:16:16 UTC e modificado às 17:18:37 UTC, baixado em 22 de dezembro. Se o site acrescentar atualizações ao post, a matéria precisa de nova conferência.
13. Coerência com a matéria irmã (edição de 19 de dezembro, 07-relatorio-antartida-natal): nomes, números da previsão de 19 de dezembro, conversões e tratamento de previsão como previsão conferem; nenhuma contradição. Diferença só de arredondamento: a irmã dá o Sol a "4° ou 5°" no ponto mais baixo, esta matéria, "uns 4°" (a conta dá 4,3°, sem refração).

## 5. Contas refeitas

- Publicação: 17h16 UTC − 3 h = 14h16 em Brasília. Pico de terça: 6h a 15h UTC − 3 h = 3h a 12h em Brasília.
- Calendário de 2026: 19 de dezembro sábado, 20 domingo, 21 segunda, 22 terça, 23 quarta, 25 sexta, 26 sábado, 27 domingo, 28 segunda. Confere com todos os dias da semana da matéria.
- Visibilidade: 5 a 10 m é menos que um ônibus de 12 m; 30 m é mais que os 28 m de uma quadra oficial de basquete. Confere.
- 1 hPa = 100 Pa; 100 Pa ÷ (1.000 kg/m³ × 9,81 m/s²) = 0,0102 m, cerca de 1 cm de água. 101.325 Pa ÷ 9.810 = 10,3 m de água. Confere com "cerca de 1 cm" e "uns 10 m".
- 1.013,25 − 949 = 64,25 hPa, "uns 64 hPa"; 6.425 Pa ÷ 9.810 = 0,655 m, "uns 65 cm". Confere.
- 964 − 949 = 15 hPa; das 8h30 de segunda à 0h de terça são 15,5 horas. Confere com "15 hPa em cerca de 15 horas e meia".
- Da rodada (12h UTC de 20 de dezembro) à emissão do mapa (8h30 UTC de 21 de dezembro): 20,5 horas. Confere.
- Da rodada às 15h UTC de quarta, 23: 75 horas = 3,125 dias; 3,125 × 60 km = 187,5 km, "perto de 190 km". Confere.
- (100 ÷ 51)² = 3,84, "quase quatro vezes". Confere.
- Beaufort: 84 a 100 km/h ficam entre a força 9 (75 a 88) e a 10 (89 a 102); 138 km/h passa dos 118 km/h da força 12. Confere.
- Revisão da previsão (19 → 21 de dezembro): terça de 72–97 para 84–100 km/h; teto das rajadas de 129 para 138 km/h; segunda de 48–64 para 35–51 km/h; pressão mínima de cerca de 948 para 949 hPa; −4 °C dentro da faixa de −7 a −2 °C. Confere.
- Conversões do original (para a seção 4): 49 km/h = 30,4 mph; 31 mph = 49,9 km/h; 590 km = 366,6 milhas; 600 km = 372,8 milhas; 138 km/h = 85,7 mph (o cartão dá 86). A matéria usa só os quilômetros.
- 30 pés × 0,3048 = 9,14 m, "uns 9 por 9 m". Confere.
- 50 m/s × 3,6 = 180 km/h. Confere.
- Altura do Sol no solstício a 70,823° S (declinação de 23,44°, sem refração): máxima 90 − (70,823 − 23,44) = 42,6°, "uns 43°"; mínima 23,44 − (90 − 70,823) = 4,3°, "uns 4°". Confere.
- Distância da base (70,823° S, 11,641° L) à Cidade do Cabo (33,92° S, 18,42° L), por arco de círculo máximo: cerca de 4.120 km, quase toda no sentido norte. Confere com "pouco mais de 4.000 km ao norte".
- Distância da base ao lago (71,342° S, 13,473° L): cerca de 88 km em linha reta (só para a seção 4; a matéria cita os "80 km" do boletim de 28 de novembro entre aspas).
- Tempo no lago: de 5 de novembro a 15 de dezembro são 40 dias, 5,7 semanas, "quase seis semanas". Confere.
- Mensagens de Andersen: cerca de 141 palavras, "umas 150". Confere.

## 6. Figuras

- fig01 (Dale20dec2026.jpg, imagem de destaque, 1.280 × 720 px). A imagem mostra o carimbo "21-12-2026 14:51:05", a marca "RW camp", contêineres vermelhos de janelas brancas, um com a letra "A" na porta, neve acumulada junto às paredes, cabos, mastro com fios à direita e construções ao longe, sob céu cinzento. Legenda original do post: "Weather conditions at Ultima Logistics on 21 December 2026". A legenda em português confere com a imagem e com a original, cita o carimbo sem afirmar fuso e não diz que ali é o alojamento da equipe. Crédito no formato da ficha. Marcador depois do §3 (visibilidade de segunda e anúncio da imagem de destaque) e antes do §4, que descreve o quadro: posição correta.
- fig02 (cartão "Storm Tracker", 1.000 × 1.123 px). Conferidos na imagem: emissão às 8h30 UTC de 21 de dezembro, estrela amarela, anéis de 250, 500 e 1.000 km, pressões, a caixa "about 590 km (360 miles)", a mancha de área provável, os três quadros de vento e o rodapé com "not an official product". Corrigido "cada ponto" para "cada ponto colorido" (item 12). O resto da legenda confere. Crédito no formato da ficha. Marcador depois do §10, que descreve o mapa: posição correta.
- fig03 (cartão "Antarctic Storm Update", 1.000 × 1.325 px). Conferidos na imagem: cabeçalho de 8h UTC, 49 km/h, neve soprada, −4 °C, trégua de 35 a 51 km/h, terça de 84 a 100 km/h com rajadas até 138 km/h, gráfico com linha azul (vento sustentado) e laranja (rajadas) e faixas sombreadas ("forecast range"), neve de até 5 cm, 12 a 25 cm e 4 a 10 cm, melhora em 26 e 27 de dezembro, voo em 27 (mais confiável, 28) e o aviso "Forecast, not observation". A legenda confere. Crédito no formato da ficha. Marcador depois do §22, que apresenta o cartão: posição correta.
- fig04 (Dale21Dec2026.png, imagem do corpo do post, 987 × 555 px). A imagem mostra o carimbo "20-12-2026 12:21:03", a marca "RW camp", cinza quase uniforme, um cabo escuro quase vertical, outro horizontal e o mastro com fios à direita; nenhuma construção. Legenda original visível: "Weather conditions at Ultima Logistics on 20 December 2026" (o texto alternativo diz 21, e figuras.json registra isso). A legenda em português usa 20 de dezembro, como a legenda visível e o carimbo, e cita fielmente a frase de Andersen. Crédito no formato da ficha. Marcador depois do §31 (branco total) e antes do §32, que descreve o quadro de domingo: posição correta.
- Nenhuma legenda cita outra figura por número. As quatro imagens estão na largura original, sem recorte nem retoque, e são as quatro únicas do post.

## 7. Rodadas finais

Auditoria final feita em 22 de dezembro de 2026. Os números de parágrafo (§) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.522 palavras, 43 parágrafos, 4 figuras). A revisão de texto veio depois e não mudou o número de parágrafos: a contagem de §, sem os marcadores de figura, continua a mesma; só as palavras passaram a 5.553.

### O que a revisão de texto mudou e a conferência dessas frases

A revisão mexeu em frases de 30 dos 43 parágrafos, quase sempre para dividir períodos longos, trocar a ordem de orações ou o verbo de atribuição. Cada trecho alterado com número, unidade, nome, data, citação, causa ou grau de certeza foi conferido de novo contra o post de 21 de dezembro, os dois cartões (imagens abertas), o relato de 19 de dezembro, o de 15 de dezembro e o artigo de 2021 sobre o AMPS:

- §2: horário de publicação passou a "14h16 de Brasília, ou 17h16 UTC", e a definição de UTC virou frase própria; confere (17:16:16 UTC no post). "A pesquisa de Andersen é coordenada pelo Centro Carl Sagan do Instituto SETI": confere com a prévia.
- §3: as comparações de visibilidade (ônibus de uns 12 m, quadra de 28 m) foram reescritas sem mudar os números; a frase sobre a imagem de destaque virou frase própria, com a mesma inferência já listada na pendência 7.
- §4 a §9: "não identifica", "não conta", "Logo depois vem o motivo da pressa", travessia do dia 15 dividida em duas frases com a definição de luz chapada (o relato de 15 de dezembro diz "blowing snow, flat light and little surface definition"), coordenadas e operadora da base reordenadas com a atribuição à prévia mantida, e "O post não diz quem os preparou nem de que modo foram feitos" (antes, "nem como chegaram à equipe"); a frase seguinte, sobre os metadados do Matplotlib, continua coerente. Nada mudou de sentido.
- §12 a §14: hectopascal "corresponde, número a número, ao antigo milibar"; "aproximadamente 1 cm" de água por hPa (conta: 1,02 cm); mergulho com "uma atmosfera a cada 10 m"; "o cartão lhe dava pressão central de 964 hPa" (mantém a suavização da checagem); "15 hPa em 15 horas e meia" perdeu o "cerca de", e a conta é exata (8h30 de segunda à 0h de terça). Confere.
- §16 a §22: "a uns 590 km" e a citação dos "cerca de 600 km" separadas em duas frases; "Só que o vento chegaria ao auge antes"; a explicação do gradiente continua marcada como leitura da reportagem; "A vantagem acaba num certo ponto, porque cada aeronave tem limites de vento" (conhecimento geral, sem número); rodapé "não é um produto oficial" na mesma frase da área provável, como no cartão; "O cartão atribui as posições das tempestades ao AMPS"; "O sistema roda, segundo os autores, no NCAR" (o artigo diz "run at the Mesoscale and Microscale Meteorology (MMM) Division of the National Center for Atmospheric Research"); "junta médica" no lugar de "seis especialistas" (analogia); "Na publicação, ele vem depois do mapa" (ordem das imagens no post confere). Confere.
- §23 a §25: "área sombreada que o cartão chama de faixa prevista" ("Shaded bands show the forecast range"); a frase da terça foi dividida, com "só o mapa indicava a direção, de leste" (o quadro de terça do cartão de atualização não dá a direção, como já corrigido na checagem); "que classifica o vento médio" saiu da frase da escala de Beaufort, mas a ressalva "a escala vale para o vento médio" continua duas frases adiante; a frase da quarta foi dividida sem perder os 4 a 10 cm de neve. Confere.
- §28, §30, §31: "nada na publicação indica que um voo tenha sido marcado"; "até perto de 48 km/h" ("to about 30 mph (48 km/h)"); a frase sobre o branco total previsto para domingo foi movida para o início do §31 ("Sunday: [...] heavy snow, and whiteout", no relato de 19 de dezembro), e o fecho do parágrafo passou a "o que a webcam registrou no domingo ficou muito perto do branco total" (mesma leitura de imagem já listada na pendência 5). Confere.
- §32, §33, §35: frase do quadro de domingo dividida, sem mudança; "a previsão mudou em pontos importantes", "a tempestade 2, que no sábado seria 'tão forte quanto a primeira'" e "Os números novos revisam os de sábado sem desmenti-los" mantêm o enquadramento de revisão de previsão pedido pela coordenação; os números (72 a 97 para 84 a 100 km/h; rajadas de 129 para 138 km/h; 48 a 64 para 35 a 51 km/h; 948 para 949 hPa) conferem. "No fim daquele sábado" para o boletim de Novolazarevskaya das 18h UTC: o relato é de "19 December, evening", e Troll registrou a rajada "this evening"; confere.
- §38: "em torno de −10 °C" (antes "cerca de"); confere com "about minus 10 degrees Celsius".
- §42: a frase longa sobre o que vem depois foi dividida, e saiu a menção ao pico entre 6h e 15h UTC (que continua no §24); "Antes de qualquer pouso, a pista ainda teria de ser limpa, e só então a equipe seguiria para a Cidade do Cabo"; confere com o cartão e com as contas da seção 5.
- §43: "a rotina de uma expedição científica se resume a escolher a hora de atravessar a neve até o refeitório"; imagem de fecho, sem fato novo.

Resultado: nenhuma frase reescrita mudou de sentido nem de grau de certeza; nada foi corrigido na matéria nesta rodada. As frases citadas nas pendências 5 e 7 da seção 4 mudaram de redação na revisão, mas as inferências são as mesmas e continuam como pendência.

### Auditoria da postagem curta e do kit

Conferidos contra a matéria e a fonte todos os números, nomes, datas e citações de post-blog.md e de kit.json (título SEO, alternativos, linha fina, meta-descrição, chamada, manchete e parágrafos do meta-texto, palavra-chave e secundárias, briefing das três imagens). As duas citações de Andersen na postagem são traduções fiéis do post; não há aspas retas; a palavra-chave "tempestade na Antártida" e as quatro secundárias aparecem no texto; o link do "Saiba mais" é igual a url_principal de fonte.json; sem artigo, não há linha da revista nem "segundo um novo estudo". Corrigido:

1. post-blog.md, lide. Estava: "mas a previsão indicava rajadas de até 138 km/h para a terça". Ficou: "mas os cartões de previsão publicados com o relato indicavam rajadas [...]". Motivo: atribuição da previsão aos cartões, como pede a coordenação.
2. post-blog.md, 7º parágrafo. Estava: "A pista fica no Oásis de Schirmacher, faixa de rocha sem gelo". Ficou: "A pista fica na região do Oásis de Schirmacher [...]". Motivo: o mesmo erro corrigido na matéria (item 1 da seção 2); uma pista de gelo não fica sobre rocha livre de gelo.
3. post-blog.md, 10º parágrafo. Estava: "A tempestade 2 vinha do norte se aprofundando depressa, com 964 hPa na hora do mapa". Ficou: "Segundo o mapa, a tempestade 2 [...], com 964 hPa às 8h30". Motivo: o "now 964 hPa" é saída de modelo num cartão que se declara previsão, não medição (mesma suavização do item 13 da seção 2). No mesmo parágrafo, "uma camada de água de 65 cm" passou a "de uns 65 cm" (a conta dá 65,5 cm).
4. post-blog.md, 11º parágrafo. Estava: "como um vale de encostas íngremes, para onde o ar desce mais depressa". Ficou: "para onde o ar corre mais depressa". Motivo: na baixa, o ar converge e sobe; "desce" contradizia a explicação da matéria (§11 e §12).
5. post-blog.md, 15º parágrafo. Estava: "As posições das tempestades vêm do AMPS". Ficou: "O mapa atribui as posições das tempestades ao AMPS". Motivo: é informação do rodapé do cartão, não fato verificado.
6. post-blog.md, 17º parágrafo. Estava: "e o post não diz quem preparou os cartões nem se há voo marcado". Ficou: "e o post não diz se há voo marcado". Motivo: repetição do 8º parágrafo; a frase cortada liberou palavras para as correções acima sem passar do teto.
7. kit.json, meta-texto, 1º parágrafo. Estava: "para cerca de 30 metros". Ficou: "para 30 metros ou mais". Motivo: Andersen escreveu "about 30+ meters".
8. kit.json, meta-texto, 2º parágrafo. Estava: "pressão central de 949 hPa". Ficou: "pressão central de 949 hectopascais (quanto menor, mais forte)". Motivo: sigla e unidade sem explicação no texto de divulgação.
9. kit.json, seo.contagem_palavras: 827 → 834, número do validador depois das correções.
10. editorial.json, fontes: "Antarctica's Untersee" → "Antarctica’s Untersee" (apóstrofo curvo, como nos demais títulos).

Coerência dos metadados: tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas, sem repetição; estimativa_palavras (5553) e seo.contagem_palavras/contagem_paragrafos (834/18) iguais aos números do validador; veiculo_curto ("Astrobiology.com · relato de campo") e licenca_curta presentes e publicáveis; créditos das quatro figuras no formato da coordenação (autor ou "autoria não informada", ano, veículo e direitos); nenhuma legenda cita figura pelo número; nenhum caminho de máquina, endereço de e-mail ou anotação de trabalho nos arquivos da pasta da matéria.

### Alterado por último sem nova conferência

Nada. As correções acima foram conferidas contra a fonte no momento em que foram feitas, e os seis validadores rodaram depois delas. A matéria não foi alterada nesta rodada.

Estado final: reportagem com 5.553 palavras, 43 parágrafos e 4 figuras; corpo da postagem com 834 palavras em 18 parágrafos; total da postagem contando corpo, intertítulo (5 palavras), linha da revista (não há, por não haver artigo) e "Saiba mais" (3 palavras): 842 palavras, dentro do teto de 850; validadores (validar.py tudo --sem-artigo): fonte.json, figuras.json, materia.md, editorial.json, kit.json e post-blog.md APROVADOS, sem erros nem avisos.
