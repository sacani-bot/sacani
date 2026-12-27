#!/usr/bin/env python3
"""Gera texto_pt.json e traducao.md a partir de texto_en.json e das traduções abaixo."""
import copy, json, pathlib

AQUI = pathlib.Path(__file__).resolve().parent
en = json.loads((AQUI / "texto_en.json").read_text(encoding="utf-8"))

T = {
"p1_b01": "MR–11",
"p1_b02": "ADMINISTRAÇÃO NACIONAL DE AERONÁUTICA E ESPAÇO",
"p1_b03": "relatório de missão",
"p1_b04": "APOLLO 16: EXPEDIÇÃO A DESCARTES",
"p1_b05": "Young observa uma grande rocha. Uma amostra de solo, retirada de um buraco que se estende por baixo dela, pode ser material que ficou abrigado, sem sofrer alterações da radiação solar e do bombardeio de meteoroides, por bilhões de anos.",
"p1_b06": "1",
"p2_b01": "2",
"p3_b01": "Em 27 de abril de 1972, os astronautas da Apollo 16, John W. Young, Charles M. Duke, Jr. e Thomas K. Mattingly II, pousaram nas águas do oceano Pacífico e encerraram uma das missões mais produtivas do programa Apollo.",
"p3_b02": "Entre seus muitos feitos estão os maiores tempos já passados na Lua (71 horas e 2 minutos) e em atividades extraveiculares (EVA) na superfície (20 horas e 14 minutos, somadas as três EVAs), e a maior quantidade de amostras de rocha e solo lunares já trazida à Terra (cerca de 95 quilos, ou 213 libras).",
"p3_b03": "A natureza das planícies Cayley, na região de Descartes, onde pousaram os astronautas da Apollo 16 Young e Duke, foi a grande surpresa desta missão. Fotografias orbitais e outras informações indicavam que a área era de lisa a ondulada, características que sugerem um antigo derrame de rocha vulcânica fluida. Se fosse assim, os astronautas encontrariam rochas ígneas (cristalizadas a partir de derrames vulcânicos) em abundância. Em vez disso, Young e Duke acharam sobretudo brechas, compostas de fragmentos de rocha soldados uns aos outros por calor intenso. Esse calor pode ter sido gerado por impactos de meteoritos ou de rochas lunares arremessadas de outras áreas por quedas de meteoritos ou erupções vulcânicas.",
"p3_b04": "Os astronautas da Apollo 16 registraram as forças magnéticas mais intensas já descobertas na Lua. Nas proximidades da cratera North Ray, o magnetômetro portátil marcou um máximo de 313 gamas, mais que o dobro dos máximos locais observados em outros locais de pouso das Apollo. Essa informação, somada a outras leituras magnéticas inesperadamente altas dos instrumentos da Apollo 16 e a medições de expedições anteriores, indica que a Lua pode ter tido um campo magnético de mais de 2.000 gamas há cerca de 3 a 4,6 bilhões de anos. (Para comparação, o campo magnético da Terra varia de 30.000 a 50.000 gamas.) Isso implica uma história lunar com rotação mais rápida, núcleo mais quente ou ambos, em comparação com o que sustentam as teorias.",
"p3_b05": "Mattingly, em observação da órbita lunar, avistou o que pareciam ser os restos resfriados de um derrame de lava que descia pela parede oeste da cratera Lobachevsky, na face oculta da Lua. Pode ser mais um indício de vulcanismo no passado lunar. Na Apollo 15, Worden viu da órbita lunar montes cônicos escuros, que identificou como cones de cinzas, como os que se formam na Terra pelo acúmulo de detritos vulcânicos em torno de uma chaminé. Os cones ficam na região lunar de Littrow, que os astronautas da Apollo 17 vão explorar.",
"p3_b06": "Assim, cada missão Apollo traz novas surpresas e novas informações sobre a Lua, informações relevantes para o estudo das origens da Terra e do Sistema Solar. O vasto tesouro de dados lunares da Apollo contribuiu mais para o conhecimento humano da Lua e da Terra do que séculos de teorias e de observações feitas da Terra. Ele revolucionou a ideia que o ser humano fazia da Lua.",
"p3_b07": "Duke trabalha na borda da cratera Plum, de 10 metros (cerca de 33 pés) de profundidade. O jipe lunar (LRV) aparece ao fundo.",
"p3_b08": "3",
"p4_b01": "4",
"p5_b01": "Mas a Lua se mostrou um corpo mais complexo do que se acreditava. Por isso, uma avaliação adequada da Lua, que por sua vez ampliará a compreensão do nosso próprio planeta, exige esforço científico por muitos anos ainda.",
"p5_b02": "Mais de 250 equipes de cientistas dos Estados Unidos, de outros 18 países e da Organização Europeia de Pesquisa Espacial participaram da análise das amostras lunares trazidas à Terra pelos exploradores da Apollo.",
"p5_b03": "Acredita-se que a área de terras altas de Descartes seja formada basicamente por material primitivo da crosta lunar, que subiu em estado de fusão do interior da Lua. Logo depois, esse material esfriou, solidificou-se e foi rapidamente modificado por impactos de outros materiais. Os cientistas esperam que o conhecimento sobre essa porção da superfície lunar possa lançar nova luz sobre a evolução da crosta, dos continentes e das bacias oceânicas da Terra.",
"p5_b04": "A região de Descartes também parece ser representativa de cerca de três quartos da superfície da Lua. Isso inclui grande parte da face visível e quase toda a face oculta. Os cientistas acreditam que as informações de Descartes possam ser extrapoladas para revelar muito sobre essas áreas inexploradas.",
"p5_b05": "Outro ponto é que o local de pouso da Apollo 16 fica mais de dois quilômetros (cerca de 7.000 pés, ou 1¼ milha) acima da elevação média dos mares lunares. Por isso, os cientistas aguardam com expectativa a chance de correlacionar as informações dessa área com dados de locais de pouso das Apollo em terreno mais baixo.",
"p5_b06": "Os objetivos básicos da Apollo 16 eram coletar amostras e explorar os materiais e as feições da superfície das montanhas Descartes e das planícies Cayley, vizinhas a elas; instalar e ativar experimentos que continuarão a enviar dados lunares à Terra depois que os astronautas da Apollo 16 partirem; e realizar experimentos e fotografias em voo. Na maior parte, esses objetivos são semelhantes aos das missões anteriores. Mas problemas de equipamento durante a Apollo 16 serviram de lembrete de que missões à Lua nunca são rotina e de que perigos inesperados podem ocorrer. No início do voo, por exemplo, causou preocupação a tinta térmica que se descascava no módulo lunar Orion, no qual os astronautas pousariam na Lua. A investigação feita no espaço e na Terra, porém, determinou que o descascamento não representava perigo.",
"p5_b07": "Em 20 de abril, no entanto, depois que o Orion se separou do módulo de comando e serviço Casper, em preparação para o pouso na Lua, Mattingly informou do Casper: “Eu gostaria de falar sobre um problema na malha de servocontrole do TVC (controle do vetor de empuxo)”. O problema causou um adiamento de aproximadamente seis horas no pouso, enquanto Mattingly e os engenheiros na Terra lutavam com ele, e por algum tempo lançou sérias dúvidas sobre se haveria pouso.",
"p5_b08": "Duke coleta amostras lunares.",
"p5_b09": "O TVC controla a direção em que disparam as tubeiras do foguete do módulo de serviço. A malha de servocontrole leva eletronicamente as instruções do piloto para posicionar essas tubeiras e informa de volta que o trabalho foi feito. O mostrador da malha, porém, indicou a Mattingly que um defeito no sistema de servocontrole de reserva causaria oscilações indesejadas. (Em geral, toda espaçonave Apollo tem sistemas duplicados para assegurar uma operação confiável, e o funcionamento correto de ambos é desejável por segurança.)",
"p5_b10": "Ao verificar resultados de testes anteriores da Apollo e investigar o defeito com modelos em terra, os engenheiros determinaram que o sistema de reserva estava operacional e que o pouso lunar podia prosseguir. Ainda assim prevaleceu a cautela, o que resultou nas decisões de limitar os acionamentos do motor principal do Casper e de encurtar a missão Apollo 16 em cerca de um dia.",
"p5_b11": "Em 27 de abril, quando a Apollo 16 seguia por inércia pelo espaço rumo à Terra, uma luz de alarme intermitente acendeu no sistema de navegação e guiagem da espaçonave. A causa exata dessa anomalia não foi determinada durante o voo. Por isso, os controladores de voo desenvolveram procedimentos e os transmitiram por voz à tripulação para garantir uma reentrada segura.",
"p5_b12": "Os três paraquedas principais se inflaram acima da espaçonave na descida para o oceano Pacífico, 215 milhas (cerca de 346 km) a sudeste da ilha Christmas e a apenas três quintos de milha náutica (cerca de 1,1 km) do alvo. Mas, assim que tocou a água, a Apollo 16 virou. Ela foi endireitada por bolsas infláveis controladas pelos astronautas de dentro da espaçonave. Os astronautas da Apollo 16 e sua espaçonave foram levados para bordo do navio de resgate, o USS Ticonderoga.",
"p5_b13": "Do total de 33 experimentos principais da Apollo 16, apenas um não foi realizado: o de fluxo de calor. A volta da Apollo 16 à Terra um dia antes e a limitação ao acionamento do motor do Casper para mudanças de trajetória em órbita lunar exigiram reprogramar as atividades previstas para o último dia, a fim de assegurar o máximo cumprimento de todos os objetivos dos experimentos.",
"p5_b14": "Dois exercícios com sismômetros não foram concluídos de modo satisfatório. A perda do sinal de rastreamento do S-IVB, o terceiro estágio do foguete lançador Saturn V da Apollo 16, impediu uma das manobras do estágio posteriores à separação. Ele atingiu a Lua 37 minutos depois da hora planejada. O impacto do S-IVB foi registrado pelos sismômetros passivos instalados na Lua pelos astronautas das Apollo 12, 14 e 15.",
"p5_b15": "Um segundo exercício com sismômetros se perdeu quando foi cancelado o impacto planejado do Orion, o estágio de subida do módulo lunar. O Orion deveria ser separado, retirado de órbita e lançado contra um ponto escolhido da Lua depois de levar Young e Duke da Lua de volta ao Casper. O impacto do estágio de subida não pôde ser realizado porque um disjuntor que fornece tensão a um pré-amplificador ou não fez contato elétrico ou foi deixado aberto inadvertidamente. Isso resultou na perda do controle de atitude (orientação) do Orion, já sem tripulação. Em consequência, a manobra planejada para tirá-lo de órbita não pôde ser feita. A expectativa é que o Orion permaneça em",
"p5_b16": "5",
"p6_b01": "órbita lunar por quase um ano antes de se chocar com a Lua.",
"p6_b02": "A perda do experimento de fluxo de calor ocorreu quando o pé do astronauta Young se enroscou no cabo que ligava o experimento à estação central do ALSEP (sigla em inglês de Pacote de Experimentos da Superfície Lunar da Apollo) e o rompeu. A estação transmite por rádio à Terra os dados dos experimentos. Engenheiros e cientistas em terra desenvolveram um modo de reparar o dano, mas o tempo e o esforço exigidos poderiam ter forçado o encurtamento da terceira EVA; e o reparo, se não fosse feito com perfeição, poderia ter danificado a estação central do ALSEP. Por isso, decidiu-se abrir mão da tentativa de consertar o cabo.",
"p6_b03": "As medições de fluxo de calor feitas na área Hadley-Apeninos pelos astronautas da Apollo 15 superaram as estimativas mais altas calculadas por cientistas que especulavam sobre a possível quantidade de elementos radioativos na Lua. Os cientistas precisam verificar outro local para ajudar a determinar se a área da Apollo 15 é um ponto quente local, não representativo da Lua, ou se a Lua é muito mais quente do que hoje se acredita. Outro experimento de fluxo de calor está planejado para a Apollo 17, marcada para dezembro de 1972.",
"p6_b04": "O Orion e o jipe lunar (LRV) que os astronautas usaram para explorar a área em torno do local de pouso. Young está atrás do jipe.",
"p6_b05": "Ao percorrer as colinas, os vales e as crateras em volta do local de pouso, os astronautas Young e Duke coletaram uma grande variedade de rochas e solo lunares. Os cientistas esperam que parte desse material venha do embasamento rochoso da área de Descartes.",
"p6_b06": "Na Lua, os astronautas instalaram uma estação científica de energia nuclear, que informará sobre perturbações sísmicas (impactos de meteoritos e sismos lunares) e magnetismo muito depois da partida deles. Com a estação da Apollo 16, os cientistas têm na superfície lunar",
"p6_b07": "6",
"p7_b01": "uma rede que forma um vasto triângulo, cujas informações podem ajudar a responder a muitas perguntas sobre o interior da Lua. (As estações das Apollo 12 e 14 ficam relativamente próximas uma da outra e são consideradas um só ponto do triângulo. A estação da Apollo 15 é o terceiro ponto. A estação da Apollo 11 não funciona mais.)",
"p7_b02": "O foguete do Orion é acionado na Lua. (Imagem transmitida pela câmera de TV que os astronautas da Apollo 16 deixaram na Lua.)",
"p7_b03": "Young e Duke também fizeram o primeiro uso da Lua como observatório astronômico. Eles instalaram dois instrumentos para varrer o céu lunar. Um deles é uma",
"p7_b04": "Em 23 de maio de 1972, três dispositivos de lançamento semelhantes a morteiros, que Young e Duke haviam instalado e armado na Lua, foram disparados por comando da Terra. As análises das ondas de choque que atravessaram o interior da Lua quando os explosivos atingiram a superfície indicaram que a camada externa de detritos da Lua, chamada regolito, é mais profunda em Descartes do que em qualquer outro local de pouso das Apollo. A profundidade do regolito pode indicar a idade do embasamento rochoso original que ele recobre, porque mostra por quanto tempo a região foi bombardeada por meteoritos e outros detritos. Essa grande profundidade (estimada em até 100 metros, ou cerca de 300 pés), porém, também reduziu muito as chances de os astronautas encontrarem amostras do embasamento de Descartes, resfriado a partir de lava antiga.",
"p7_b05": "7",
"p8_b01": "câmera-espectrógrafo de ultravioleta distante, que fotografou a emissão ou a absorção de energia por átomos de hidrogênio. Ela delineou a nuvem de hidrogênio que envolve a Terra e indicou a distribuição e o movimento de nuvens de gás interplanetárias, interestelares e intergalácticas. O outro, um detector de raios cósmicos, forneceu novas informações sobre as fontes de partículas de alta energia que chegam velozes do Sol e de outras estrelas. As informações desses experimentos, que os astronautas trouxeram à Terra, ajudarão a revelar novos segredos sobre a estrutura e a evolução do Universo. São dados que a atmosfera e o poderoso campo magnético da Terra negam aos observatórios terrestres.",
"p8_b02": "Em 24 de abril, a tripulação ejetou um subsatélite científico do módulo de serviço do Casper. (O módulo de serviço é descartado no espaço antes da entrada na atmosfera.) Por causa da decisão de limitar os acionamentos do motor principal do Casper, não foi realizada a manobra de ajuste de órbita que daria ao subsatélite um ano de vida útil. Em consequência, o subsatélite ficou em uma órbita que lhe deu vida relativamente curta, e acredita-se que tenha atingido a face oculta da Lua em 29 de maio de 1972.",
"p8_b03": "Durante a viagem do Casper de volta para casa, Mattingly, em outra EVA, foi do módulo de comando ao módulo de serviço para recuperar os cassetes de filme das câmeras ali instaladas. Enquanto estava fora da nave, Mattingly também expôs ao ambiente espacial, por dez minutos, um pequeno recipiente com vários microrganismos. Os pesquisadores pretendem medir os efeitos do vácuo, da ausência de peso e da irradiação ultravioleta solar sobre esses micróbios. As informações podem lançar nova luz sobre os processos fundamentais da vida.",
"p8_b04": "Não eram propriamente um experimento, mas foram vitais para futuros voos espaciais as refeições e bebidas enriquecidas com potássio fornecidas aos astronautas da Apollo 16 antes, durante e depois da missão, para prevenir a arritmia cardíaca (batimento irregular do coração) que os astronautas da Apollo 15 tiveram de forma intermitente. O potássio é um elemento metálico. Na forma de íons (átomos eletricamente carregados) nas células do corpo, ele influencia a sensibilidade celular. Níveis baixos de potássio reduzem os estímulos normais das células que desencadeiam atividades como o batimento do coração.",
"p8_b05": "Normalmente, os rins descartam pela urina todo o potássio de que o corpo não precisa. Mas a ausência de peso, a gravidade reduzida e o esforço de trabalhar na Lua induzem uma série complicada de reflexos que envolvem coração, cérebro, glândulas suprarrenais e rins e resultam em perda excessiva de potássio.",
"p8_b06": "Embora os astronautas tenham reclamado da bebida de laranja enriquecida com potássio que eram obrigados a tomar, eles não tiveram arritmia cardíaca. E os dados médicos sobre o potássio e outras substâncias químicas cruciais do corpo que o programa Apollo vem fornecendo contribuem para o avanço do conhecimento médico, do qual milhões de pessoas na Terra acabarão por colher os benefícios.",
"p8_b07": "ALGUNS DOS PRINCIPAIS EVENTOS DA APOLLO 16*",
"p8_b08": "",
"p8_b09": "*Duração da missão: 11 dias, 1 hora e 51 minutos",
"p8_b10": "8",
"p8_b11": "*IMPRENSA OFICIAL DO GOVERNO DOS ESTADOS UNIDOS: 1972 O - 470-829",
}
CAB = ["EVENTO", "ABRIL DE 1972", "EST"]
LIN = [
["Decolagem do Centro Espacial Kennedy, Flórida", "16", "12h45"],
["Injeção translunar", "16", "15h28"],
["Inserção em órbita lunar", "19", "15h23"],
["Pouso do módulo lunar (LM)", "20", "21h23"],
["Início da atividade extraveicular (EVA) 1 (7 h 11 min)", "21", "11h47"],
["Início da EVA 2 (7 h 23 min)", "22", "11h33"],
["Início da EVA 3 (5 h 40 min)", "23", "10h25"],
["Subida do LM a partir da Lua", "23", "20h25"],
["Injeção transterrestre", "24", "21h15"],
["EVA do módulo de comando e serviço (recuperação de filmes) (1 h 24 min)", "25", "15h43"],
["Pouso na Terra", "27", "14h45"],
]

S16 = "NASA SP-4029, Apollo by the Numbers, resumo da Apollo 16: https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_16a_Summary.htm"
L16 = "NASA SP-4029, cronologia da Apollo 16: https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_16i_Timeline.htm"
S17 = "NASA SP-4029, resumo da Apollo 17: https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_17a_Summary.htm"
MR = "NASA, Apollo 16 Mission Report (relatório técnico da missão, 1972): https://ntrs.nasa.gov/citations/19720026127"
# (bloco, nota, fonte ou None)
N = [
("p1_b04", "O original traz “APOLLO 16 - - EXPEDITION TO DESCARTES”; os dois hifens viraram dois-pontos.", None),
("p3_b02", "Recordes válidos só até a data do folheto. A Apollo 17, em dezembro de 1972, superou os três: 74 h 59 min 40 s na superfície, 22 h 03 min 57 s em EVAs e 110,52 kg de amostras.", S17),
("p3_b02", "Os números do folheto não batem exatamente entre si: 213 libras são 96,6 kg, e 95 kg são 209 libras. O total oficial posterior é de 95,71 kg (211 libras).", S16),
("p3_b03", "A surpresa se confirmou. Um artigo de 1973 na revista Science descreve as planícies Cayley no local de pouso como brechas grosseiramente estratificadas até pelo menos 200 metros de profundidade, e a maioria das rochas como brechas de impacto.", "https://ntrs.nasa.gov/citations/19730031518"),
("p3_b04", "Gama é a unidade da época; 1 gama equivale a 1 nanotesla (nT).", None),
("p3_b04", "O relatório técnico da missão registra 310 ±15 gamas na estação 13, valor compatível com os 313 do folheto.", MR),
("p3_b04", "Estudos posteriores de paleomagnetismo indicam um campo antigo bem maior que o do folheto: cerca de 20 a 110 microteslas (20.000 a 110.000 gamas) entre pelo menos 4,25 e 3,56 bilhões de anos atrás. A origem e a duração desse dínamo ainda são discutidas.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5550224"),
("p3_b05", "A Apollo 17 pousou em Taurus-Littrow em dezembro de 1972. A cratera Shorty, escolhida para visita a partir de fotos orbitais da Apollo 15, é de impacto; o solo alaranjado achado ali é vidro vulcânico, atribuído a uma antiga fonte de lava. A fonte consultada não trata diretamente dos montes que Worden descreveu.", "https://en.wikipedia.org/wiki/Shorty_(crater)"),
("p3_b06", "“Man's knowledge” e “man's concept” foram vertidos por “conhecimento humano” e “ser humano”. O verbo “revolucionou” traduz “has revolutionized”, que está no original.", None),
("p3_b07", "LRV é a sigla em inglês de Lunar Roving Vehicle, o jipe lunar. Na página impressa ele aparece na metade esquerda da foto, na página 2.", None),
("p5_b02", "A Organização Europeia de Pesquisa Espacial (ESRO, na sigla em inglês) é uma das antecessoras da atual Agência Espacial Europeia (ESA).", None),
("p5_b07", "O parêntese dentro da fala explica a sigla e está no original (“Thrust Vector Control”); foi acrescentado pelo folheto, ao que tudo indica, e não dito no rádio. O relatório técnico dá atraso de cerca de 5 h 45 min no pouso; o folheto arredonda para seis horas.", MR),
("p5_b09", "O folheto fala em “rocket nozzles”, no plural, e o plural foi mantido. O motor principal do módulo de serviço tem uma única tubeira.", None),
("p5_b12", "A ilha Christmas do texto é o atol do Pacífico hoje chamado Kiritimati, em Kiribati. O folheto não diz se as 215 milhas são terrestres ou náuticas; a conversão supõe milhas terrestres (346 km). Se fossem náuticas, seriam 398 km.", None),
("p5_b12", "A distância ao alvo foi revista: o relatório técnico fala em cerca de 3 milhas, e o SP-4029, em cerca de 3,0 milhas náuticas (5,6 km), contra os três quintos de milha náutica do folheto.", MR + " ; " + S16),
("p5_b14", "O SP-4029 separa duas falhas: defeitos nos sistemas do foguete impediram o ajuste planejado da trajetória, e a pane de um transponder cortou os dados do estágio e impediu determinar a hora exata do impacto.", S16),
("p6_b01", "Previsão da época. O estágio de subida caiu em data e local desconhecidos; segundo o SP-4029, análise posterior indicou queda antes do início da Apollo 17, em dezembro de 1972, sem dados que a comprovem.", S16),
("p6_b02", "O folheto escreve “Experiment Package”; o nome usual é Apollo Lunar Surface Experiments Package.", None),
("p6_b03", "A Apollo 17 fez a medição. Na análise revista de Langseth e colegas (1976), o fluxo de calor ficou em 21 miliwatts por metro quadrado no local da Apollo 15 e 16 no da Apollo 17, abaixo dos cerca de 31 e 22 divulgados antes.", "https://ntrs.nasa.gov/citations/19770051977 ; valores anteriores: https://ntrs.nasa.gov/citations/19780005001"),
("p6_b06", "A estação da Apollo 16 foi desligada por comando da Terra em 30 de setembro de 1977.", L16),
("p7_b04", "O relatório técnico descreve um só conjunto de morteiro com quatro granadas. Três foram lançadas em 23 de maio; a quarta não foi disparada porque o sensor de inclinação do conjunto saiu da escala.", MR),
("p7_b04", "A profundidade do regolito foi revista para muito menos: o relatório técnico da missão dá cerca de 12 metros, e o artigo de 1973 na Science, de 10 a 15 metros, em vez dos até 100 metros do folheto. O argumento do folheto sobre a idade do terreno e a dificuldade de alcançar a rocha de base parte da estimativa antiga.", MR + " ; https://ntrs.nasa.gov/citations/19730031518"),
("p7_b04", "A ideia de um embasamento “resfriado a partir de lava antiga” reflete a hipótese vulcânica anterior ao voo; as amostras apontaram para brechas de impacto.", "https://ntrs.nasa.gov/citations/19730031518"),
("p8_b02", "O relatório técnico confirma a data de 29 de maio de 1972 e calcula o impacto a 110 graus de longitude leste, na face oculta.", MR),
("p8_b06", "O relatório técnico atribui a ausência de arritmias em parte ao potássio e também a um melhor ciclo de trabalho e descanso.", MR),
("p8_b08", "Horários em EST, hora padrão do leste dos Estados Unidos (UTC−5). Para Brasília (UTC−3), some 2 horas. O original usa o relógio de 12 horas (am/pm); a tradução usa o de 24.", None),
("p8_b08", "Decolagem: o folheto imprime 12:45 pm, mas a NASA registra 12h54 EST. É erro do folheto, com algarismos invertidos; com 12h54, a duração de 11 dias, 1 hora e 51 minutos fecha. A tabela mantém o impresso.", "https://www.nasa.gov/mission/apollo-16/"),
("p8_b08", "EVA de Mattingly: o folheto imprime 3:43 pm, mas a cronologia da NASA dá o início às 20:33:46 GMT, ou 15h33 EST. A tabela mantém o impresso.", L16),
("p8_b11", "No original, “U. S. GOVERNMENT PRINTING OFFICE”, a gráfica oficial do governo americano. O código foi mantido.", None),
]

pt = copy.deepcopy(en)
pt["titulo"] = "Relatório de Missão MR-11: Apollo 16, Expedição a Descartes"
pt["idioma"] = "pt-BR"
pt["traduzido_de"] = "texto_en.json"
pt["convencoes"] = {
    "texto": "Tradução integral do folheto de 1972. A ciência, os recordes e os horários estão como impressos; correções e atualizações ficam em notas_tradutor.",
    "ordem": en["convencoes"]["ordem"],
    "continua_na_proxima": en["convencoes"]["continua_na_proxima"],
    "tabela": en["convencoes"]["tabela"],
    "notas_tradutor": "Lista em cada página, com bloco (id), nota e fonte (null quando dispensa fonte). Texto da tradução, não do folheto.",
    "unidades": "Medidas como no original; o equivalente métrico entre parênteses foi acrescentado onde o folheto só traz milhas.",
}
usados = set()
for p in pt["paginas"]:
    for b in p["blocos"]:
        b["texto"] = T[b["id"]]; usados.add(b["id"])
        if b["tipo"] == "tabela":
            assert len(LIN) == len(b["linhas"])
            b["cabecalho"], b["linhas"] = CAB, LIN
    ids = {b["id"] for b in p["blocos"]}
    p["notas_tradutor"] = [{"bloco": i, "nota": n, "fonte": f} for i, n, f in N if i in ids]
assert usados == set(T)
assert sum(len(p["notas_tradutor"]) for p in pt["paginas"]) == len(N)
(AQUI / "texto_pt.json").write_text(json.dumps(pt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# ---- markdown
def marca(i):
    ns = [k + 1 for k, x in enumerate(N) if x[0] == i]
    return "".join(f"[^{n}]" for n in ns)
esc = lambda s: "\\" + s if s.startswith("*") else s
md = ["# Apollo 16: Expedição a Descartes", "",
      "Tradução integral do folheto *Mission Report MR-11, Apollo 16 - - Expedition to Descartes* (NASA, 1972). "
      "O texto reflete o que se sabia em 1972. As notas numeradas são da tradução e trazem as correções e atualizações.", ""]
SO_FOTO = {2: "Só foto: metade esquerda da imagem de Duke na cratera Plum. A legenda está na página 3.",
           4: "Só foto: Duke coleta amostras. A legenda está na página 5."}
for p in pt["paginas"]:
    md += [f"## Página {p['pagina']}", ""]
    if p["pagina"] in SO_FOTO: md += [f"*[{SO_FOTO[p['pagina']]}]*", ""]
    for b in p["blocos"]:
        t, m = b["texto"], marca(b["id"])
        if b["tipo"] == "rodape":
            if len(t) > 2: md += [f"<small>{esc(t)}</small>{m}", ""]
        elif b["tipo"] == "titulo": md += [f"**{t.replace('*', chr(92)+'*')}**{m}", ""]
        elif b["tipo"] == "legenda": md += [f"*Legenda: {t}*{m}", ""]
        elif b["tipo"] == "quadro": md += [f"> **Quadro.** {t}{m}", ""]
        elif b["tipo"] == "tabela":
            md += ["| " + " | ".join(b["cabecalho"]) + " |", "|---|---|---|"]
            md += ["| " + " | ".join(l) + " |" for l in b["linhas"]] + ["", f"Notas sobre a tabela:{m}", ""]
        else:
            a = "[…] " if b.get("continuacao_de") else ""
            z = " […]" if b["continua_na_proxima"] else ""
            md += [a + esc(t) + z + m, ""]
md += ["## Notas da tradução", ""]
for k, (i, n, f) in enumerate(N):
    md += [f"[^{k+1}]: {n}" + (f" Fonte: {f}" if f else ""), ""]
(AQUI / "traducao.md").write_text("\n".join(md).rstrip() + "\n", encoding="utf-8")
print(len(T), "blocos,", len(N), "notas")
