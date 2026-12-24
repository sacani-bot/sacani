# VERIFICAÇÃO — matéria 02 (Voyager 1 volta a mandar dados científicos) · edição de 23 de dezembro de 2026

Checagem feita em 24 de dezembro de 2026 contra o texto "NASA’s Voyager 1 Returns Science Data to Earth Again" (blog da missão Voyager, NASA Science, 22/12/2026, versão modificada em 23/12/2026 às 12h25 de Washington), sua republicação no Astrobiology.com (23/12/2026, corpo idêntico) e os textos complementares da NASA reunidos na apuração (blogs da Voyager de 22/4/2024, 22/5/2024, 17/4/2026, 4/8/2026, 29/10/2026, 18/11/2026 e 10/12/2026; comunicado de 19/11/2026; páginas "Voyager 1", "Spacecraft", "Interstellar Mission" e "What Is a Light-Day"; texto de 2/11/2020 sobre a antena DSS-43; Photojournal PIA22835). O texto da NASA tem uma página só: "p. 1, §N" indica o parágrafo N dele, contado a partir do primeiro parágrafo depois da legenda da imagem (§1 a §8); os demais textos são citados pela data. "P N" indica o parágrafo N da matéria, contado sem os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 270 afirmações conferidas (números, unidades, datas, dias da semana, nomes, cargos, instrumentos, atribuições, relações de causa e citações entre aspas), em 46 parágrafos.
- figuras.json: cerca de 40 afirmações (5 legendas, 5 textos alternativos, 5 créditos), comparadas com as legendas originais e com as imagens.
- editorial.json: cerca de 12 afirmações (título, linha fina, chamada para redes, nível técnico, lista de fontes).
- fonte.json: cerca de 18 campos, conferidos contra a ficha de apuração e a página da NASA.
- Total aproximado: 340 afirmações.
- Saldo: 7 erros ou imprecisões corrigidos; 4 suavizações no texto e 1 na linha fina; 2 acréscimos de completude; nenhum contexto externo novo acrescentado; 2 ajustes em figuras.json; 1 parágrafo dividido (passou de 160 palavras depois das correções).
- Validadores, depois das correções: `materia` APROVADO (5.526 palavras, 46 parágrafos, 5 figuras, 0 erro, 0 aviso); `editorial` APROVADO (estimativa_palavras regravada: 5.526); `figuras` APROVADO; `fonte` APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. P45. Estava: "A *Voyager 1* segue na direção da estrela AC +79 3888, também chamada Gliese 445, a mais de 17 anos-luz, na constelação da Ursa Menor, e deve passar a cerca de 1,7 ano-luz dela daqui a 40 mil anos". Ficou: "A *Voyager 1* segue na direção da estrela AC +79 3888, também chamada Gliese 445, a mais de 17 anos-luz da Terra, e deve passar a cerca de 1,7 ano-luz dela daqui a 40 mil anos, segundo uma página da NASA". Motivo: a constelação vem da página "What Is a Light-Day" da NASA, mas os catálogos situam Gliese 445 em Camelopardalis (Girafa), não na Ursa Menor; na dúvida entre fontes, a constelação foi retirada e o resto foi atribuído à página. Fonte: página "What Is a Light-Day" (não está no texto de 22/12).
2. P24. Estava: "embora as oscilações captadas sejam elétricas, num vácuo quase perfeito onde som nenhum se propaga." Ficou: "embora o que o instrumento capta sejam oscilações elétricas do plasma, e não ondas de pressão no ar que um ouvido pudesse perceber." Motivo: afirmação absoluta e fisicamente errada; o plasma do espaço tem velocidade do som (a própria matéria, no P38, descreve o vento solar caindo para menos que a velocidade do som no choque de terminação). Fonte: página "Interstellar Mission"; física básica.
3. P46. Estava: "depois de 35 dias escutando uma linha aberta e muda". Ficou: "depois de 24 dias escutando uma linha aberta e muda e outros 11 recebendo só notícias da saúde da nave". Motivo: a telemetria voltou em 8 de dezembro; a linha só ficou muda por 24 dias. Fonte: p. 1, §2.
4. P44. Estava: "Nas primeiras semanas de 2027, o resultado do teste de sincronia dirá se o relógio precisa ser reajustado, e a equipe pretende corrigir o horário da sequência de apontamento." Ficou: "O teste de sincronia já enviado dirá se o relógio precisa ser reajustado, e as duas correções, a do relógio, se for necessária, e a do horário da sequência de apontamento, estão previstas para as primeiras semanas de 2027." Motivo: a fala de Badaruddin data as correções, não o resultado do teste. Fonte: p. 1, §5.
5. P9. Estava: "é definido pelo texto de 22 de dezembro como o computador que empacota os dados da nave para a transmissão, tanto os científicos quanto os de engenharia." Ficou: "é definido pelo texto de 22 de dezembro como o computador que empacota os dados da nave para a transmissão; o boletim de 10 de dezembro especifica que são tanto os científicos quanto os de engenharia." Motivo: atribuição; o texto de 22/12 diz só "the spacecraft’s data". Fonte: p. 1, §2; blog de 10/12/2026.
6. P24. Estava: "o plasma, o gás eletricamente carregado que preenche o espaço". Ficou: "o plasma, o gás ionizado, feito de partículas eletricamente carregadas, que preenche o espaço". Motivo: o plasma, no conjunto, é praticamente neutro; carregadas são as partículas. Fonte: contexto consolidado.
7. P29. Estava: "Menos de quatro semanas depois veio a pane dos dados." (logo depois da fala de 29 de outubro, o que levava o leitor a contar a partir dessa data). Ficou: "Menos de quatro semanas depois da volta do sinal, veio a pane dos dados." Motivo: precisão da referência; de 20/10 a 14/11 são 25 dias; de 29/10 a 14/11, 16. Fonte: blogs de 29/10 e 18/11/2026.

### Suavização

8. P1. Estava: "ao fim de um conserto que dependeu, em parte, de registros deixados por engenheiros 45 anos antes." Ficou: "ao fim de um conserto guiado, em parte, por registros deixados por engenheiros 45 anos antes." Motivo: a NASA diz "helped guide the fix", não que o conserto dependeu dos registros. Fonte: p. 1, §2.
9. P8. Estava: "Tudo indicava uma nave inteira, com o defeito concentrado num único computador." Ficou: "O quadro sugeria uma nave inteira, com o defeito concentrado num único computador." Motivo: o blog de 18/11 diz "suggests". Fonte: blog de 18/11/2026.
10. P25. Estava: "Um pequeno motor do LECP, que consome 0,5 watt, segue ligado". Ficou: "ficou ligado". Motivo: a informação é de 17/4/2026; nenhum texto posterior confirma a situação atual. Fonte: blog de 17/4/2026.
11. P45. Estava: "perder as duas naves para problemas de engenharia" e "Cada ano leva embora 4 watts." Ficou: "perder as duas naves por problemas de engenharia" e "Cada ano leva embora cerca de 4 watts." Motivo: anglicismo e valor aproximado na fonte ("about 4 watts"). Fonte: blog de 18/11/2026; comunicado de 19/11/2026.

### Completude

12. P20. Acrescentado: "No boletim de 10 de dezembro, a equipe já dizia planejar a leitura completa da memória do FDS, para avaliar melhor o que tinha desconfigurado os vetores de estado." Motivo: dado concreto da cronologia, ligado às leituras de memória do texto de 22/12; os dois computadores continuam sem nome, como manda a fonte. Fonte: blog de 10/12/2026; p. 1, §3.
13. P10. Estava: "O terceiro, o CCS, que o boletim chama de *computer command subsystem*, cuida do sequenciamento e do controle, segundo a página técnica da missão." Ficou: "O terceiro, o computador de comando, ou CCS, que o boletim chama de *computer command subsystem* (a página técnica da missão usa *command computer subsystem*), cuida do sequenciamento e do controle, segundo essa página." Motivo: dar ao leitor o nome em português e registrar a grafia divergente da NASA. Fonte: p. 1, §3; página "Spacecraft". Com esse acréscimo o parágrafo passou de 160 palavras e foi dividido em dois (P9 e P10).

### Contexto externo acrescentado

14. Nenhum fato novo. A reformulação do P24 (item 2) usa apenas física básica: o instrumento mede oscilações elétricas, não ondas de pressão.

### Metadados

15. editorial.json, linha fina. Estava: "Registros de um episódio de 1981 guiaram o conserto; …". Ficou: "Registros de um episódio de 1981 ajudaram a guiar o conserto; …". Motivo: mesma razão do item 8. Fonte: p. 1, §2.
16. editorial.json, estimativa_palavras: 5.438 → 5.526 (número do validador).
17. figuras.json, fig02, legenda: direção das antenas corrigida (ver seção 6).
18. figuras.json, fig05, texto alternativo: posição do Sol corrigida (ver seção 6).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado; conferido em referência ou por conta):
- P5: velocidade da luz de 299.792,458 km/s (valor exato, por definição do metro).
- P7: portadora como onda de frequência fixa, modulação de fase, frequência ou amplitude, tom puro sem modulação (princípio de radiocomunicação).
- P13: telemetria com leituras como temperaturas e tensões elétricas.
- P16: câmaras de vácuo térmico reproduzem o vácuo e os extremos de temperatura do espaço.
- P24: audição humana de cerca de 20 Hz a 20 kHz.
- P26: meia-vida do plutônio-238 de cerca de 88 anos (87,7 anos); desgaste dos termopares; painéis solares inviáveis tão longe do Sol.
- P32: antena de alto ganho concentra o sinal num feixe estreito; diâmetro aparente da Lua cheia de cerca de meio grau.
- P38: vento solar feito sobretudo de prótons e elétrons.
- P40: frequência natural do plasma proporcional à raiz quadrada da densidade de elétrons.
- P41: Pioneer 11 silenciou em 1995 e Pioneer 10 em 2003. Confirmado em páginas da NASA abertas nesta checagem: "Pioneer 10 Sends Last Signal" (último sinal recebido em 23/1/2003; a mesma página diz que a missão da Pioneer 11 terminou em 30/9/1995) e página da missão Pioneer 11 (último contato em 30/9/1995).
- P46: "uma máquina mais velha que a maior parte da humanidade viva hoje": a idade mediana da população mundial é de cerca de 31 anos.

Confiança média (inferência ou enquadramento da redação, compatível com as fontes):
- P9: a divisão de tarefas entre os três computadores faz com que a falha de um não derrube necessariamente os outros (compatível com o blog de 18/11, que mostra o AACS funcionando enquanto o FDS falhava).
- P31: se o relógio do CCS discordar do relógio do FDS, comandos de apontamento podem sair fora de hora (leitura da redação a partir da fala de Badaruddin e da página "Spacecraft").
- P22: 1,7 megabyte é menos do que uma foto comum de celular (ordem de grandeza).
- P43: heliosfera como escudo "parcial" contra a radiação cósmica e interesse do tema para a habitabilidade em outros sistemas (o texto de 22/12 diz só que a heliosfera "deflects cosmic radiation"; a ligação com a vida é enquadramento da redação).

## 4. Pendências para o editor humano

1. Constelação de Gliese 445: a página "What Is a Light-Day" da NASA diz Ursa Menor; os catálogos (por exemplo, a Wikipedia) dão Camelopardalis. A confirmação de Camelopardalis veio só de resumo de busca; a constelação foi retirada da matéria. A distância de máxima aproximação também varia entre textos da NASA (1,7 ano-luz na página usada; 1,6 em outros, segundo resumo de busca) e a distância da estrela aparece como 17,6 anos-luz no Photojournal PIA17461. A matéria usa os valores da página, com atribuição.
2. Estágio da fonte: o boletim foi modificado em 23/12/2026; a análise das memórias está prevista para "a semana seguinte" e o teste de sincronia já foi enviado. Um boletim novo pode mudar o quadro (saúde dos computadores, necessidade de reajustar o relógio, causa da pane). Versão conferida: a de 23/12/2026, 12h25 de Washington, lida em 24/12/2026.
3. Inferências da redação a revisar: P9 (independência dos computadores), P31 (efeito do relógio no apontamento), P43 (heliosfera e habitabilidade). Nenhuma é atribuída à NASA.
4. Instrumentos: a matéria diz que a Voyager 1 tem hoje dois instrumentos em operação (fala de 17/4/2026) e que o texto de 22/12 não diz quais mandaram os dados. É provável que tenham sido o magnetômetro e o de ondas de plasma, mas isso não foi afirmado.
5. Inconsistências da própria NASA, evitadas na matéria: nome do CCS ("computer command subsystem" × "command computer subsystem", registrado no P10); início da Missão Interestelar (1º/1/1990 × "1989"; a matéria diz "na virada de 1989 para 1990"); instrumento de plasma (parou em 1980 × "off" em 2007; a matéria diz que deixou de funcionar em 1980); par "16 billion miles (24 billion kilometers)" do blog de 29/10 (não usado); "seven have been shut off" (blog de 17/4) e "four still-functioning instruments" (página da Voyager 1), não usados.
6. Distâncias de Júpiter (280 mil km) e Saturno (126 mil km): a página da NASA não diz se são medidas do centro do planeta ou do topo das nuvens (os valores correspondem ao topo das nuvens). "Começou a estudar Júpiter em abril de 1978" é formulação da página da NASA; as fotos da fase de encontro começaram em janeiro de 1979.
7. "Observatório do Sistema de Heliofísica" (P4) vem de textos da NASA de 2018 e 2020; a matéria usa o presente.
8. Licença e direitos das figuras: todas NASA/JPL-Caltech, uso livre com crédito, sem sugerir endosso. A concepção artística (fig01) não tem ano de criação confirmado (crédito sem ano, como manda a ficha). O diagrama (fig02) tem só 640 px de largura.
9. Endereços: nada foi recusado pelo proxy. O astrobiology.com não foi aberto, por instrução (o post já estava baixado); photojournal.jpl.nasa.gov e voyager.jpl.nasa.gov não estão liberados e não foram tentados (a versão rotulada do PIA22835 fica lá).
10. Valores lidos em gráficos: nenhum.
11. Contas da reportagem (seção 5) estão identificadas como tais no texto; a comparação "cerca de cinco e seis meses" do episódio de 2023-2024 usa 20/4/2024 para a telemetria e, para a ciência, os comandos de 17/5/2024 mais cerca de dois dias de ida e volta (a NASA não dá o dia exato da chegada dos dados).
12. Título, chamada para redes e meta-descrição (acrescentado na auditoria final): "depois de 35 dias de pane" e "após mais de um mês de pane" viraram "35 dias depois de parar" e "mais de um mês depois de parar", porque o defeito foi corrigido em 8/12 (24 dias) e os 11 dias seguintes foram de modo só de telemetria, por cautela. Se o editor preferir "pane", ela só vale para os 35 dias entendida como o episódio inteiro, não como o tempo com defeito.
13. Episódio "parecido": o texto de 22/12 chama assim o de 1981 (o mesmo desajuste dos vetores de estado, segundo o blog de 10/12) e o blog de 18/11 chama assim o de 2023 (chip de memória do FDS). A matéria não diz qual dos dois é o mais parecido com o atual.

## 5. Contas refeitas

- Intervalos de 2026: de 14/11 a 8/12 são 16 + 8 = 24 dias; de 14/11 a 19/12, 16 + 19 = 35 dias; de 8/12 a 17/12, 9 dias; de 17/12 a 19/12, 2 dias (um dia de ida e um de volta, como diz p. 1, §7); 24 + 11 = 35. Confere.
- Dias da semana (calendário gregoriano, conferidos por programa): 14/11/2026, sábado; 18/11, quarta; 19/11, quinta; 8/12, terça; 17/12, quinta; 19/12, sábado; 22/12, terça. Confere com a matéria.
- Idade da nave: de 5/9/1977 a 5/12/2026 são 49 anos e 3 meses; até 22/12/2026, mais 17 dias: 49 anos, 3 meses e 17 dias. Confere.
- Dia-luz: 299.792,458 km/s × 86.400 s = 25.902.068.371 km, cerca de 25,9 bilhões de km (NASA: 25,9 bilhões). Dividido por 149.597.870,7 km (1 UA) dá 173,1 UA ("perto de 173 vezes"). Confere.
- Horário do marco: 2h16 no horário do Pacífico (UTC−8 em novembro) = 10h16 UTC = 7h16 em Brasília (UTC−3, sem horário de verão). Confere.
- De 14/11 a 18/11: 4 dias. Confere.
- Câmara de 25 pés: 25 × 0,3048 m = 7,62 m ("cerca de 7,6 metros"). Confere.
- Foto de 27/4/1977: até 20/8/1977, 3 meses e 24 dias; até 5/9/1977, 4 meses e 9 dias ("cerca de quatro meses antes dos lançamentos"). Confere.
- Episódio de 2023-2024: de 14/11/2023 a 20/4/2024 são 16 + 31 + 31 + 29 + 31 + 20 = 158 dias (2024 é bissexto), cerca de 5,2 meses; até cerca de 19/5/2024 (comandos de 17/5 mais cerca de 45 horas de ida e volta), 187 dias, cerca de 6,1 meses ("cerca de cinco e seis meses"). Confere.
- Taxa nominal: 160 bits/s × 86.400 s = 13.824.000 bits; ÷ 8 = 1.728.000 bytes, cerca de 1,7 MB. Confere.
- Geradores: 3 × 158 W = 474 W. Confere.
- 2026 − 45 = 1981. Confere com o blog de 10/12.
- Terra vista da nave: separação máxima em relação ao Sol = arcsen(1 / 173,1) ≈ 0,331°, cerca de um terço de grau, menos que o meio grau da Lua cheia. Confere.
- Velocidade: 38.000 mph × 1,609344 = 61.155 km/h (confere com a NASA); 61.155 ÷ 3.600 = 16,99 km/s ("uns 17 quilômetros por segundo"); 61.155 × 24 = 1.467.720 km por dia ("perto de 1,47 milhão"); 1.467.720 ÷ 384.400 = 3,82 ("quase quatro vezes" a distância Terra-Lua); 384.400 ÷ 61.155 = 6,286 h = 6 h 17 min. Confere.
- Luz × sonda: 299.792,458 ÷ 16,99 = cerca de 17.650 ("mais de 17 mil vezes"). Confere.
- Atraso que cresce por ano: 16,99 km/s × 31.557.600 s = cerca de 536 milhões de km; ÷ 299.792,458 km/s = cerca de 1.788 s, cerca de 29,8 minutos ("perto de meia hora mais longa a cada ano"). Confere.
- Ano-luz: 299.792,458 km/s × 31.557.600 s = 9,46 trilhões de km. Confere com o comunicado de 19/11.
- Faixa do subsistema de ondas de plasma (10 Hz a 56 kHz) contém a faixa audível (20 Hz a 20 kHz) e a ultrapassa nas duas pontas. Confere.
- 50 anos de lançamento: 20/8/2027 (*Voyager 2*) e 5/9/2027 (*Voyager 1*), "agosto e setembro de 2027". Confere.
- Outubro: de 20/10 a 14/11 são 11 + 14 = 25 dias ("menos de quatro semanas depois da volta do sinal"). Confere.
- Pioneer 10: 2026 − 2003 = 23 anos ("mais de duas décadas"). Confere.

## 6. Figuras

- fig01 (marcador depois do P4, que apresenta a nave e o lançamento; imagem de abertura): concepção artística, legenda original "This artist’s concept depicts one of the twin Voyager probes speeding away". A legenda em português diz que é ilustração e descreve o que a imagem mostra (silhueta, antena parabólica, haste treliçada do magnetômetro, cilindro dos geradores). Crédito sem ano, como manda a ficha. Sem alteração.
- fig02 (marcador depois do P22, logo antes do P23, que descreve o diagrama): rótulos conferidos na imagem: "HIGH-GAIN ANTENNA (3.7-meter diameter)", "MAGNETOMETER BOOM", "RADIOISOTOPE THERMOELECTRIC GENERATOR (3)", "PLANETARY RADIO ASTRONOMY AND PLASMA WAVE ANTENNA (2)", "‘BUS’ HOUSING ELECTRONICS". Corrigido: a legenda dizia que as duas antenas longas "para baixo se estendem"; no desenho, uma desce e a outra vai para baixo e para a esquerda, formando o V descrito pela página "Spacecraft". O rótulo "PLASMA" do desenho é o antigo instrumento de ciência de plasma, não o de ondas de plasma; a legenda não o menciona, o que evita confusão. O P23 ("a longa haste treliçada do magnetômetro sai para a esquerda", antenas "em forma de V") confere com a imagem.
- fig03 (marcador depois do P18, que trata de 20 de abril de 2024): foto de 20/4/2024 do episódio anterior; a legenda deixa isso claro e não nomeia ninguém. O texto alternativo ("cerca de uma dúzia de pessoas"; contei 11) confere. Sem alteração.
- fig04 (marcador depois do P16, que descreve a foto de 1977): foto de 27/4/1977 na câmara de vácuo térmico do simulador de 25 pés do JPL; a legenda não diz qual Voyager e descreve corretamente o gancho, os três técnicos de branco e a antena branca ao fundo. Sem alteração.
- fig05 (marcador depois do P40, que trata das travessias da heliopausa em 2012 e 2018): ilustração de 2018; a legenda não identifica as sondas nem tira distâncias do desenho. Corrigido no texto alternativo: o Sol e as órbitas dos planetas não estão "no centro" da bolha, e sim dentro de uma esfera azul perto da ponta arredondada.
- Nenhuma legenda cita outra figura por número. Os créditos seguem o formato da ficha.

## 7. Rodadas finais

Auditoria final feita em 24 de dezembro de 2026, depois da revisão de texto, sobre a matéria, a postagem curta, o kit e os metadados.

- Numeração e contagens: os números de parágrafo (P N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.526 palavras, 46 parágrafos, 5 figuras). A revisão de texto não juntou nem dividiu parágrafos e não mudou a posição das figuras, então a numeração das seções anteriores vale para a versão final; só as contagens mudaram (ver "Estado final").
- O que a revisão de texto mudou: reescreveu frases nos 46 parágrafos (vocabulário, ordem das orações e ritmo; "cerca de" alternado com "uns", "perto de", "por volta de"; anglicismos trocados, como software por programa de bordo, hardware por equipamento e circuitos, timer por temporizador), deslocou duas frases (a explicação da leitura de memória, dentro do P20, e as saudações de Carter e Waldheim, do P43 para o P42) e acrescentou três trechos curtos: as bandas S e X como faixas de rádio na região das micro-ondas (P22), a observação de que o CCS é o computador cujo relógio passa pelo teste de sincronia (P10) e o contraste entre telescópios, que observam de longe, e as sondas, que medem no local (P43). A matéria passou de 5.526 para 5.608 palavras.
- Conferência das frases alteradas: cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi relido ao lado do texto de 22/12 e dos textos complementares (blogs de 22/4 e 22/5/2024, 17/4, 29/10, 18/11 e 10/12/2026; comunicado de 19/11/2026; páginas "Spacecraft", "Voyager 1" e "What Is a Light-Day"; texto de 2020 sobre a DSS-43). As citações entre aspas não mudaram. Conferem, entre outros: datas e dias da semana (P1, P2, P12, P33); "consideram provável" e "preveem" para "expect" (P3, P30); "se afasta em velocidade constante, por um caminho conhecido, e não tem como acelerar nem frear" (P6; "consistent speed", "no way to change its speed"); "restrito a uma única máquina de bordo", sob "o quadro sugeria" (P8); a definição do FDS, com a atribuição ao boletim de 10/12 (P9); a descrição do CCS (P10, página "Spacecraft"); "cujo desajuste provocou o erro" (P11); a troca dos propulsores programada para quando os computadores detectam algo errado (P28, blog de 29/10); "A NASA não informa a taxa usada agora" (P22: nenhum texto da apuração dá a taxa atual; a página técnica dá 160 bits/s "normally"); as bandas S e X em micro-ondas (P22: a página técnica dá cerca de 2,3 GHz e 8,4 GHz); 27/2/2026 e "perto de 49 anos de funcionamento praticamente ininterrupto" (P25, blog de 17/4/2026); "terceira e quarta naves a visitar Júpiter e Saturno" (P35, formulação do comunicado de 19/11); "mensagens gravadas" de Carter e Waldheim (P42, "recorded greetings"); "a equipe prevê perder um dia as duas naves" (P45, "the mission expects").
- Três frases tinham mudado de sentido e foram corrigidas nesta rodada:
  1. P16. A revisão escreveu "panes como a de 2023, a mais parecida com a atual". O superlativo não tem base: o texto de 22/12 chama de "similar episode" o de 1981, cujos registros descreviam justamente vetores de estado desconfigurados; o de 2023 teve outra causa (chip de memória), e o blog de 18/11 só o chama de "similar scenario". Ficou: "panes como a de 2023, a mais recente antes da atual."
  2. P19. A revisão trocou "no episódio anterior" por "em 2023 e 2024", e o "respectivamente" passou a sugerir cinco meses em 2023 e seis em 2024. Ficou: "contra uns cinco e seis meses, respectivamente, na pane anterior."
  3. P31. A revisão trocou "comandos de apontamento podem sair fora de hora" por "a consequência provável é que comandos de apontamento saiam fora de hora", o que subia o grau de certeza de uma inferência da redação (seção 3, confiança média). Ficou: "comandos de apontamento podem sair fora de hora."
- Auditoria da postagem e do kit: números, nomes, datas e a fala de Badaruddin (fiel, em aspas curvas, atribuída como "disse Badaruddin no texto da NASA") conferem com a matéria e com a fonte; a postagem não diz a causa do desajuste nem quais instrumentos mandaram os dados; não há linha da revista (fonte institucional, sem artigo); o "Saiba mais" é igual a url_principal de fonte.json; a palavra-chave "Voyager 1" e as quatro secundárias estão na postagem e na matéria; DSN, JPL, FDS e CCS vêm explicados; nenhuma aspa reta. Corrigido:
  - post-blog.md, P12: "os engenheiros esperam que o relógio do CCS esteja fora de sincronia" → "os engenheiros preveem…" ("esperam" podia ser lido como torcida, e a fonte diz "expect").
  - kit.json, meta-texto, parágrafo 2: "guiada por registros de um episódio parecido de 1981" → "com a ajuda de registros de um episódio parecido de 1981" (a NASA diz "helped guide the fix").
  - kit.json, meta-texto, parágrafo 3: "testar o relógio do computador de comando" → "conferir o relógio…" (o teste já foi enviado; falta o resultado).
  - kit.json, meta-descrição: "após mais de um mês de pane" → "mais de um mês depois de parar".
  - editorial.json, título: "Voyager 1 volta a enviar dados científicos à Terra depois de 35 dias de pane" → "Voyager 1 volta a enviar dados científicos à Terra 35 dias depois de parar"; chamada para redes: "após 35 dias de pane" → "35 dias depois de parar". Motivo: o defeito foi corrigido em 8/12 (24 dias); nos 11 dias seguintes a nave ficou, por cautela, no modo só de telemetria (a mesma razão da correção 3 da seção 2). Ver pendência 12.
- Metadados: tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas; estimativa_palavras regravada (5.608 → 5.603); seo.contagem_palavras (826) e seo.contagem_paragrafos (18) iguais aos números do validador; veiculo_curto e licenca_curta presentes e publicáveis; créditos das cinco figuras no formato da ficha (fig01 e fig02 sem ano, como a ficha permite); nenhuma legenda cita figura pelo número; nenhum caminho de máquina nem anotação de trabalho nos arquivos da pasta (imagens com até 2.000 px de largura, sem metadados de texto); fontes de editorial.json com os endereços conferidos contra as páginas baixadas.
- Alterado por último: as três frases da matéria (P16, P19, P31), a frase da postagem, os dois parágrafos do meta-texto, a meta-descrição, o título e a chamada para redes e a estimativa_palavras. Foram conferidos contra a fonte nesta auditoria, mas não passaram por nova revisão de texto.

Estado final: reportagem com 5.603 palavras, 46 parágrafos e 5 figuras; corpo da postagem com 826 palavras e 18 parágrafos; total da postagem, contando corpo, intertítulo (4 palavras) e "Saiba mais" (3), 833 palavras, sem linha da revista; validadores fonte, figuras, materia, editorial, kit e post (com --sem-artigo): os seis APROVADOS, 0 erro e 0 aviso.
