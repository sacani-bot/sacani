# VERIFICAÇÃO — matéria 06 (DNA ambiental no Polo Norte, FIU) · edição de 26 de dezembro de 2026

Checagem feita em 27 de dezembro de 2026 contra o texto integral da FIU News ("FIU researcher takes second-ever eDNA sample at the North Pole", Clay Wear, 17 de dezembro de 2026), a republicação do Astrobiology.com (26 de dezembro de 2026), as duas imagens usadas (abertas e comparadas com as legendas) e as fontes de contexto lidas na apuração: Cardeñosa (2025) e Kawakami et al. (2023), ambos na Frontiers in Marine Science, a nota da NASA de 23 de setembro de 2026, o Earth Observatory de 7 de outubro de 2026, o indicador de gelo marinho da NASA, o resumo de Rantanen et al. (2022) na Crossref e a nota do APL da Johns Hopkins de 12 de setembro de 2023. A fonte principal é uma página da web: "p. 1, §N" quer dizer o parágrafo N dos 15 parágrafos do texto da FIU (idênticos aos do Astrobiology.com); nas fontes de contexto, a localização é dada pela seção.

## 1. Quanto foi conferido

- materia.md: cerca de 330 afirmações (números, unidades, datas, nomes, cargos, instituições, atribuições, relações de causa e efeito, as 5 falas diretas de Cardeñosa, a de Walt Meier, a de David Porter e os demais trechos entre aspas, 33 no total, além das contas da reportagem).
- figuras.json: cerca de 25 afirmações (legendas, textos alternativos, créditos, rótulos e legendas originais).
- editorial.json: cerca de 45 afirmações (título, linha fina, chamada, 30 tags e 10 fontes com datas e papéis).
- fonte.json: cerca de 25 campos (títulos, autoria, veículo, datas, endereços, estágio, licença).
- Saldo: 10 erros ou imprecisões corrigidos, 4 suavizações, 1 acréscimo de completude (e uma ressalva completada dentro de uma correção), nenhum contexto externo acrescentado, 1 correção de metadados. Nenhum número do texto da FIU estava trocado, e nenhuma fala estava infiel. Os problemas mais sérios estavam no contexto: "o inverno também encolheu" no lugar de "o gelo de inverno também encolheu" (Earth Observatory), a conclusão de Rantanen et al. sem a alternativa que os autores dão (evento improvável ou modelos que subestimam a amplificação) e a estabilidade recente do gelo de setembro atribuída inteira a Linette Boisvert.
- Validadores, depois das correções: materia APROVADO (5.628 palavras, 45 parágrafos, 2 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO; fonte APROVADO. estimativa_palavras regravada com 5628.

## 2. Correções (como estava → como ficou)

A numeração dos parágrafos é a final (nenhum parágrafo foi dividido; os marcadores de figura não contam).

Erros e imprecisões

1. Gelo de inverno (parágrafo 22). Estava: «O inverno também encolheu, e o máximo de março de 2026 empatou estatisticamente com o de 2025». Ficou: «O gelo de inverno também encolheu, e o máximo de março de 2026 empatou estatisticamente com o de 2025». Motivo: o Earth Observatory diz «Winter ice is also shrinking»; quem encolhe é o gelo, não a estação. Earth Observatory, seção "Lower Lows, Thinner Ice".
2. Rantanen et al. (parágrafo 23). Estava: «Segundo eles, uma diferença desse tamanho é uma ocorrência extremamente rara nas simulações dos modelos climáticos.» Ficou: «Segundo eles, uma razão desse tamanho é uma ocorrência extremamente rara nas simulações dos modelos climáticos, o que indica um evento muito improvável ou modelos que tendem a subestimar a amplificação do aquecimento no Ártico.» Motivo: o resumo fala da razão («the observed four-fold warming ratio over 1979–2021 is an extremely rare occasion in the climate model simulations»), não de uma diferença, e conclui que o resultado «is either an extremely unlikely event, or the climate models systematically tend to underestimate the amplification»; sem a segunda alternativa, a frase sugeria só um acaso. Resumo na Crossref.
3. Nuvens e platô do gelo (parágrafo 21). Estava: «Os mínimos de setembro andam relativamente estáveis na última década, em parte porque mais nuvens impediram que a radiação solar acelerasse o derretimento, segundo Linette Boisvert». Ficou: «Os mínimos de setembro andam relativamente estáveis nos últimos anos, em parte porque, na última década, mais nuvens impediram que a radiação solar acelerasse ainda mais o derretimento, segundo Linette Boisvert». Motivo: a nota da NASA atribui a Boisvert só o efeito das nuvens «over the last decade» («prevented solar radiation from further accelerating the melt») e diz, por conta própria, que isso «has contributed to relatively stable September sea ice extent in recent years»; o "further" (ainda mais) indica que o derretimento continuou. Nota da NASA de 23/9/2026.
4. Detecção do DNA, não do peixe (parágrafo 26). Estava: «A cada 1 °C a mais, as chances de detectar o peixe». Ficou: «A cada 1 °C a mais, as chances de detectar o DNA do peixe». Motivo: «the odds of detecting polar cod eDNA decreased by 50% (95% CI [24%, 67%])»; o modelo é sobre a detecção do eDNA. Kawakami et al., seção 3.4.
5. CITES (parágrafo 32). Estava: «um teste genético para flagrar no comércio ilegal tubarões protegidos pela CITES». Ficou: «um teste genético para flagrar no comércio ilegal espécies de tubarão listadas na CITES». Motivo: a referência é «Multiplex real-time PCR assay to detect illegal trade of CITES-listed shark species»; estar listada na CITES regula o comércio internacional, o que não equivale a proteção total. Cardeñosa (2025), lista de referências.
6. Custo das expedições (parágrafo 37). Estava: «A nota do laboratório explica a conta. Expedições tradicionais podem custar dezenas de milhares de dólares por dia, ou mais». Ficou: «A nota do laboratório explica a conta. Segundo Porter, expedições tradicionais podem custar dezenas de milhares de dólares por dia, ou mais». Motivo: na nota, a estimativa é de David Porter («Porter noted that traditional expeditions can cost upwards of tens of thousands of dollars per day»). Nota do APL, seção "A Novel Way to Fund Research".
7. Duas viagens ao Ártico (parágrafo 9). Estava: «foram ao Ártico em abril e junho de 2022. Na viagem, instalaram uma plataforma permanente». Ficou: «foram ao Ártico em abril e junho de 2022. Nessas viagens, instalaram uma plataforma permanente». Motivo: «In April and June of 2022, APL researchers traveled to the Arctic and set up a permanent eDNA analysis platform»; são duas idas, e a nota não diz em qual delas a plataforma foi instalada. Nota do APL.
8. Onde as câmeras falham (parágrafo 11). Estava: «especialmente útil para espécies esquivas ou pouco abundantes, difíceis de encontrar com câmeras submersas ou com levantamentos visuais». Ficou: «especialmente útil para espécies esquivas ou pouco abundantes, sobretudo em águas remotas ou turvas, onde câmeras submersas com isca e levantamentos visuais funcionam mal». Motivo: o artigo liga a limitação dos métodos tradicionais aos ambientes («especially in environments where traditional non-invasive survey methods are limited or ineffective such as Baited Remove [sic] Underwater Video Stations (BRUVS) or visual surveys»; «particularly valuable in remote or turbid habitats»), e as BRUVS são câmeras submersas com isca. Cardeñosa (2025), Introdução.
9. Descrição da foto (parágrafo 8). Estava: «e ao fundo uma figura humana minúscula anda pela neve». Ficou: «e ao fundo se vê uma figura humana minúscula sobre a neve». Motivo: na foto a figura distante, junto ao casco, tem poucos pixels; não dá para dizer que está andando. Foto da FIU (cópia do Astrobiology.com).
10. Distância de Bogotá ao polo (parágrafo 5). Estava: «perto de 9.500 quilômetros em linha reta ao longo de um meridiano». Ficou: «perto de 9.500 quilômetros medidos pela superfície ao longo de um meridiano». Motivo: 9.500 km é o arco sobre a superfície; em linha reta (pelo interior da Terra) seriam uns 8.640 km (seção 5). Conta da reportagem.

Suavização

11. Definição de eDNA (parágrafo 12). Estava: «o DNA ambiental foi definido originalmente, por Taberlet e colegas em 2012, como “uma mistura complexa […]”». Ficou: «o DNA ambiental foi definido originalmente, na formulação de Taberlet e colegas, de 2012, que eles citam, como “uma mistura complexa […]”». Motivo: Kawakami et al. escrevem «eDNA was originally defined as a complex mixture of genomic DNA from many different organisms found in environmental samples (Taberlet et al., 2012)», com Taberlet como referência, e logo depois dizem que o estudo do eDNA chamou atenção nos anos 1980; afirmar que Taberlet definiu o termo em 2012 contradizia a frase seguinte. Kawakami et al., Introdução.
12. "Casos extremos" (parágrafo 27). Estava: «A equipe japonesa considera esses casos extremos;». Ficou: «A equipe japonesa considera que casos como esse provavelmente são extremos;». Motivo: «However, these cases likely represent extremes»; no original, "these cases" são a dispersão de 648 km na Antártida e o DNA vindo de sedimentos e do gelo, não as meias-vidas, que na matéria vinham logo antes; e o verbo é "likely". Kawakami et al., seção 4.1.
13. qPCR (parágrafo 29). Estava: «que copia repetidamente um trecho de DNA exclusivo daquela espécie, dobrando a quantidade a cada ciclo». Ficou: «idealmente dobrando a quantidade a cada ciclo». Motivo: a duplicação exata só ocorre com eficiência de 100%; os testes do próprio Cardeñosa tiveram eficiências de 0,848 a 0,908. Cardeñosa (2025), Resultados.
14. Luz ultravioleta (parágrafo 36). Estava: «Sob a lâmpada, qualquer DNA contaminante que estivesse nas peças fica inutilizado». Ficou: «Sob a lâmpada, o DNA contaminante que estivesse nas peças fica, em grande parte, inutilizado». Motivo: afirmação absoluta sem base; a descontaminação por ultravioleta reduz o DNA contaminante, mas não garante eliminá-lo todo, e por isso os laboratórios a combinam com alvejante e controles (como no próprio artigo de 2025). Contexto de laboratório.

Completude

15. Etapa final (parágrafo 33). Estava: «A viagem ao Ártico se encaixa num projeto de outra escala. Antes dela, segundo a FIU, o laboratório de Cardeñosa já havia feito». Ficou: «A viagem ao Ártico se encaixa num projeto de outra escala. Segundo a FIU, foi a etapa final de uma linha de pesquisa bem mais longa. Antes dela, o laboratório de Cardeñosa já havia feito». Motivo: «This voyage was the final leg of a much longer line of research» não aparecia na matéria. p. 1, §6.

Contexto externo acrescentado

Nenhum.

Metadados

16. editorial.json, estimativa_palavras. Estava: 5563. Ficou: 5628. Motivo: contagem do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Não foi usada busca na web nesta etapa. O que segue foi mantido por ser conhecimento consolidado; o que vem das fontes de apoio (Frontiers, NASA, Crossref, APL) foi conferido nos textos baixados e está na seção 2 ou abaixo, com a origem.

Confiança alta

- Polo Norte geográfico como o ponto em que o eixo de rotação cruza a superfície, a 90 graus; polo norte magnético em outro lugar, deslocando-se com o tempo; Polo Norte sobre gelo marinho flutuante, com o leito a milhares de metros (cerca de 4 mil metros) (parágrafos 1 e 16).
- Fusos horários seguindo os meridianos, que convergem nos polos (parágrafo 17).
- Inclinação do eixo de cerca de 23,4 graus; no Polo Norte, Sol acima do horizonte do equinócio de março ao de setembro, cerca de seis meses (parágrafos 1 e 17).
- Colômbia perto do equador, com o clima variando mais com a altitude do que com o calendário; Bogotá a cerca de 4,6 a 4,7 graus norte (parágrafo 5).
- Ártico como oceano cercado por Rússia, Canadá, Estados Unidos, Noruega e Dinamarca (Groenlândia); Antártida como continente cercado por oceano; manto da Groenlândia como água doce sobre terra (parágrafos 6 e 18).
- Quebra-gelo de passageiros como navio de turismo polar de casco reforçado (parágrafo 3); Açores como arquipélago português (parágrafo 33); extremo sul da África perto dos 35 graus sul (Cabo das Agulhas, 34,8° S) (parágrafo 33).
- Área do Brasil de cerca de 8,5 milhões de km² (parágrafo 19); salinidade típica da água do mar perto de 35 (parágrafo 26).
- Como os seres vivos liberam DNA na água (parágrafo 10); trabalho pioneiro de Ficetola e colegas (2008) com DNA na água (parágrafo 12; o histórico vem de Kawakami et al.).
- Ultravioleta formando ligações anormais entre bases vizinhas do DNA (parágrafo 36); princípio do qPCR e do *metabarcoding* (parágrafo 29); GenBank mantido pelos Institutos Nacionais de Saúde dos Estados Unidos, pelo NCBI (parágrafo 30); identificação limitada a gênero ou família quando faltam sequências de referência (parágrafo 30, em forma condicional).
- Funções de controle negativo, bancada estéril, água de grau molecular, extração de DNA, temperatura, oxigênio dissolvido e clorofila (parágrafos 38 a 40); "linha de base" e "transecto" (parágrafos 24 e 33).
- Oscilação Ártica como variação da pressão atmosférica sobre a região (parágrafo 22).
- CITES como convenção sobre o comércio internacional de espécies ameaçadas (parágrafo 32); *dissertation* como tese de doutorado nos Estados Unidos (parágrafo 42).
- Astrobiologia e o sentido de *Sample Return* (parágrafo 43); oceanos sob o gelo de Europa e Encélado; jatos de vapor e grãos de gelo de Encélado vistos pela Cassini (missão da NASA com a ESA e a ASI; o texto diz "da NASA"); Europa Clipper lançada em outubro de 2024, com chegada a Júpiter prevista para 2030; nenhuma dessas naves leva instrumento capaz de ler DNA (parágrafos 43 e 44).
- Nome da Agência Japonesa de Ciência e Tecnologia Marinho-Terrestre (JAMSTEC), dado no artigo de Kawakami et al. em inglês (parágrafo 25).

Confiança média

- Banheira comum de 200 litros (parágrafo 3): as capacidades típicas variam de uns 150 a 300 litros; a comparação vale como ordem de grandeza.
- "O gelo do Ártico fica relativamente contido" por estar cercado de terra (parágrafo 18): inferência da reportagem a partir da frase da NASA de que o gelo antártico varia mais porque «it is not surrounded by land».

## 4. Pendências para o editor humano

1. "Só dois cientistas" e "segunda amostra da história": afirmação da FIU, sem fonte e sem o nome do outro cientista (p. 1, §1 e título). A matéria a atribui sempre à universidade. Uma busca da apuração apontou uma revista da Johns Hopkins (hub.jhu.edu, host não liberado, não lida) que contaria uma ida de pesquisadores do APL ao Polo Norte; a nota do APL de 2023, lida, só fala do Ártico em 2022, sem o polo. Não confirmado.
2. Identidade das pessoas da foto: a legenda da FIU («Courtesy photo provided by Diego Cardenosa») não as identifica nem diz onde a foto foi feita. A matéria e a legenda dizem só que uma delas é "provavelmente" Cardeñosa, pelo nome do arquivo na FIU.
3. A foto usada é a cópia do Astrobiology.com (1280 x 720 px); a versão da FIU, servida por res.cloudinary.com (host recusado pelo proxy), não foi baixada nem comparada pixel a pixel.
4. Alejandra Herrera, doutoranda da FIU, pode ser a "Maria Alejandra Herrera" agradecida no artigo de 2025 e a "MA Herrera" de Herrera et al. (2024); não confirmado, e a matéria não as junta.
5. Inferências da redação que ficaram: «Com ele viajou Alejandra Herrera» (parágrafo 7; a FIU diz que os dois chegaram aos 90 graus norte, e a fala dele usa "we were", mas não descreve a viagem dela); «O laboratório disponível a bordo, pelo que o contexto indica» (parágrafo 38; a FIU diz só "The lab"); o nome *Le Commandant Charcot*, lido na popa do navio da foto (parágrafo 8).
6. Cargo de Clay Wear: nem o texto nem a página de autor da FIU o informam.
7. Mês da viagem e data do desembarque em Miami: não informados (a FIU diz "earlier this year"; o "Sol que nunca se põe" só situa a viagem entre os equinócios de março e setembro).
8. Rantanen et al. (2022) foi conferido só pelo resumo e pelos metadados na Crossref; a página da revista (www.nature.com) respondeu com erro 503.
9. Meias-vidas (Collins et al., 2018) e dispersão de 648 km (Cowart et al., 2018) foram tiradas de Kawakami et al., não dos artigos originais; a matéria as atribui assim. O resumo do próprio Collins et al. fala em detecção por cerca de 48 horas no ambiente costeiro que estudaram.
10. A taxa de 12,2% por década vem de uma página de indicador da NASA atualizada em 15 de janeiro de 2026, que pode não incluir o mínimo de 2026 no cálculo.
11. Endereços que não abriram: res.cloudinary.com (recusado pelo proxy), phys.org (403 do próprio site), hub.jhu.edu (não liberado), www.arctictoday.com (recusado), www.nature.com (503). Nada de astrobiology.com foi aberto nesta etapa; o texto do post veio da cópia salva pela coordenação.
12. Direitos: texto da FIU com direitos reservados (reprodução jornalística com crédito); foto cedida por Cardeñosa à FIU, reproduzida com crédito, a partir da cópia do Astrobiology.com; imagem do gelo marinho da NASA, de uso livre com crédito.
13. Versão conferida: página da FIU de 17 de dezembro de 2026 (modificada às 10h08 do mesmo dia, sem fuso nos metadados) e republicação do Astrobiology.com de 26 de dezembro de 2026; se a FIU atualizar o texto, a matéria não acompanha.
14. A estabilidade recente do gelo de setembro foi ajustada (correção 3); se o editor preferir, a frase pode ser atribuída à NASA em vez de a Boisvert.
15. Postagem curta: com intertítulo e "Saiba mais", o total que o editor cola é de 844 palavras, a 6 do limite de 850 (o corpo tem 837); qualquer acréscimo pede um corte equivalente.

## 5. Contas refeitas

- Água filtrada: 44 filtragens × 50 litros = 2.200 litros (se cada uma teve 50 litros, como o texto dá a entender). Confere.
- Banheiras: 2.200 ÷ 200 = 11. Confere.
- Ritmo: 44 ÷ 18 = 2,44 filtragens por dia, "cerca de 2,4". Confere. Dezoito dias de coleta cabem em "quase três semanas" (21 dias) a bordo.
- Comparação de volumes: 50 ÷ 7,4 = 6,76, "cerca de sete vezes" a média de Kawakami; 50 ÷ 10 = 5 vezes o volume de 2025; 50 ÷ 2 = 25 e 50 ÷ 0,5 = 100, "de 25 a 100 vezes". Confere.
- Poros: 0,45 µm = 0,45 × 0,001 mm = 0,45 milésimo de milímetro. Confere.
- Bogotá ao polo: 90 − 4,6 = 85,4 graus; 85,4 × 111,1 km por grau = 9.488 km, "perto de 9.500 km" pela superfície (com 4,7 graus: 85,3 × 111,1 = 9.477 km). Em linha reta, pela corda: 2 × 6.371 km × sen(85,4° ÷ 2) = 2 × 6.371 × 0,678 = cerca de 8.640 km, daí a correção 10.
- Extremo sul da África ao polo: 34,8 + 90 = 124,8 graus, "cerca de 125 graus"; 124,8 × 111,1 = 13.865 km, "perto de 14 mil quilômetros". Confere.
- Gelo e Brasil: 4,6 ÷ 8,5 = 0,54, "pouco mais da metade". Confere. (Na nota da NASA, 1,78 milhão de milhas quadradas × 2,59 = 4,61 milhões de km², coerente com os 4,6 milhões usados.)
- Datas: de 17 a 26 de dezembro, 9 dias, "nove dias depois". Confere. De 2007 a 2026, inclusive, são 20 anos. Confere.
- Sol no polo: do equinócio de março (por volta de 20/3) ao de setembro (por volta de 22/9), cerca de 186 dias, "cerca de seis meses". Confere.
- Ordem no texto da FIU: Herrera aparece no §3, dois parágrafos depois do §1 ("dois parágrafos adiante", parágrafo 9 da matéria). Confere.

## 6. Figuras

- fig01 (foto cedida por Cardeñosa). Imagem aberta: duas pessoas de casaco polar laranja, com capuz de pele e calças pretas, seguram a bandeira da Colômbia sobre a neve; atrás, a popa escura, com faixa vermelha, de um navio de superestrutura branca onde se lê "LE COMMANDANT CHARCOT"; à esquerda, um canal de água aberta no gelo; ao fundo, uma figura humana minúscula e um objeto vermelho junto ao casco. A legenda_pt confere com a imagem, não dá os nomes como fato, não diz que a foto foi feita no Polo Norte e traz o crédito da ficha. As duas legendas originais (FIU e Astrobiology.com) conferem com as páginas. Texto alternativo confere. Marcador [[FIGURA:fig01]] entre o parágrafo 7 (Herrera e os primeiros colombianos a 90 graus norte) e o parágrafo 8 (a descrição da foto): posição correta, mantida. Única mudança ligada à figura: a descrição do parágrafo 8 (correção 9).
- fig02 (mínimo do gelo marinho, NASA Earth Observatory, imagem de contexto). Imagem aberta, 2000 x 1333 px: gelo em branco e azul-claro dentro do contorno amarelo da mediana de 1981 a 2010, quadradinho branco do buraco polar no meio do gelo e a Groenlândia em branco. A legenda_pt confere com a página da NASA (12 de setembro de 2026, cerca de 4,6 milhões de km², empate com 2008, 2010 e 2025 no 10º lugar, linha amarela e buraco polar) e se apresenta como contexto. Crédito e texto alternativo conferem. Marcador [[FIGURA:fig02]] entre o parágrafo 19 (o mínimo de 2026) e o parágrafo 20 (a descrição do mapa): posição correta, mantida.
- Nenhuma legenda cita figura pelo número; nenhuma imagem gerada por inteligência artificial. figuras.json não precisou de mudança.

## 7. Rodadas finais

Auditoria final feita em 27 de dezembro de 2026, depois da revisão de texto, com o texto da FIU, a republicação do Astrobiology.com e as fontes de contexto abertos ao lado.

Numeração e contagens. Os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.628 palavras, 45 parágrafos). A revisão de texto não dividiu nem juntou parágrafos, de modo que a numeração continua valendo; as contagens finais estão na linha "Estado final", abaixo.

O que a revisão de texto mudou. Comparada parágrafo por parágrafo com a cópia da versão checada, a revisão mexeu nos 45 parágrafos, quase sempre com ajustes pequenos: frases longas partidas em duas, troca de "o texto" por "o relato" ou "a universidade", "cerca de" trocado por "aproximadamente", "perto de", "quase" ou "uns", siglas explicadas como "na sigla em inglês" (APL, DMSP, IUCN, JAMSTEC, qPCR) e explicações novas para leigos (desvio padrão, mediana de 1981 a 2010, massas de água, coluna d'água, bases do DNA). A definição de DNA ambiental passou do parágrafo 10 para o 1, e a frase de Clay Wear sobre a infância de Cardeñosa subiu dentro do parágrafo 5. A matéria foi de 5.628 para 5.680 palavras.

Conferência das frases alteradas. Cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi conferido contra a fonte. Quatro tinham mudado de sentido e foram corrigidos:

1. Parágrafo 3. A revisão escreveu «Nada nela diz que as 44 filtragens tenham ocorrido a 90 graus norte, nem quantas foram feitas lá» (a checagem tinha «indica»). Lida ao pé da letra, a frase da FIU põe as 44 filtragens na cena do polo («Standing on sea ice at the geographic North Pole […] filtered 50 liters of water […] 44 times over 18 days», p. 1, §2); "não diz" ficou mais forte do que a fonte sustenta. Ficou: «A frase da FIU junta a cena do polo com o total da expedição, sem separar uma coisa da outra, e o texto não diz quantas das 44 filtragens foram feitas a 90 graus norte».
2. Parágrafo 22. «Registra ainda que cientistas projetam um Ártico praticamente sem gelo pelo menos uma vez antes de meados deste século» perdeu o "pode" do original. Ficou: «projetam que um Ártico praticamente sem gelo pode ocorrer pelo menos uma vez antes de meados deste século». Earth Observatory: «Scientists have projected an essentially ice-free Arctic could occur at least once before the middle of the 21st century».
3. Parágrafo 22. «A cobertura de inverno também encolheu» voltava a deixar ambíguo o ponto da correção 1 (o que encolhe é o gelo, não a estação). Ficou: «A cobertura de gelo no inverno também encolheu». Earth Observatory: «Winter ice is also shrinking».
4. Parágrafo 35. «A equipe se organizava para nunca ser surpreendida» punha um absoluto que a fonte não tem. Ficou: «A equipe se preparava de antemão». FIU: «sterilized their filter casings under UV light for hours ahead of time and kept their cold-weather layers staged by the door» (p. 1, §10).

O resto confere com a fonte. Entre os trechos conferidos e mantidos: parágrafo 1 (inventário esperado até o fim de 2027, §15); parágrafo 4 («Ainda não foi divulgada nenhuma espécie identificada», mais cauteloso que a versão checada); parágrafo 7 («ponto mais setentrional da Terra», §3); parágrafo 11 («Por isso, segundo ele, é especialmente útil…»; Cardeñosa, 2025: «making it especially suitable for cryptic or low-abundance species»); parágrafo 12 (Taberlet e Ficetola reordenados sem desfazer a correção 11: o texto não diz que Taberlet definiu o termo em 2012); parágrafo 14 («quase sete vezes»: 50 ÷ 7,4 = 6,76); parágrafo 16 («porque a bomba é baixada a partir do gelo», §2); parágrafo 19 («caíram, todos, nos 20 anos entre 2007 e 2026»); parágrafo 20 (mediana de 1981 a 2010, «30 anos»); parágrafo 21 («frota» do DMSP: «Defense Meteorological Satellite Program satellites beginning in 1987»); parágrafo 23 («acima das duas a três vezes geralmente citadas»; resumo de Rantanen et al.: «twice, more than twice, or even three times», «a higher ratio than generally reported»); parágrafo 25 (JAMSTEC, de 19 de setembro a 2 de novembro de 2020); parágrafo 26 (intervalo de confiança de 24% a 67%, 50% de detecção a 3,7 °C); parágrafo 27 («casos como esse provavelmente são extremos»; baía de clima temperado e corrente fraca, menos de 100 metros, Kawakami et al., seção 4.1); parágrafo 31 («aplicou-os a amostras de 10 litros»; «No species were detected in any replicates of filter 1, the northernmost sampling site»); parágrafo 32 (IUCN citada por Cardeñosa; «Sete anos antes, em 2018»: 2025 − 2018 = 7); parágrafo 33 («quase 14 mil quilômetros»: 13.865 km); parágrafo 41 («disse Cardeñosa», §14); parágrafos 42 a 44 (tese, etiquetas do Astrobiology.com, sondas sem instrumento para ler DNA). As falas diretas não foram tocadas pela revisão.

Auditoria da postagem e do kit. Cada número, nome, data e citação de post-blog.md e de kit.json foi conferido contra a matéria e a fonte: 50 litros, 44 filtragens, 18 dias, quase três semanas, 30 minutos, 2.200 litros e 11 banheiras (conta da reportagem), 7,4 litros e quase sete vezes, 4,6 milhões de km² em 12 de setembro de 2026, 12,2% por década em relação a 1981–2010, quase quatro vezes de 1979 a 2021, 17 e 26 de dezembro, fim de 2027, e as duas falas, fiéis. O "Saiba mais" é o url_principal de fonte.json; não há linha da revista, porque não há artigo; o estágio (notícia institucional, sem resultados) está certo; a palavra-chave e as quatro secundárias aparecem na postagem e na matéria; a ponte com Europa e Encélado aparece como da reportagem, não da FIU. Correções:

- post-blog.md, parágrafo 4: «…com casco reforçado, com Alejandra Herrera, doutoranda em biologia marinha na universidade» dava como fato que ela viajou no mesmo navio, o que a FIU não diz. Ficou: «…com casco reforçado. Segundo a FIU, Alejandra Herrera, doutoranda em biologia marinha na universidade, também chegou aos 90 graus norte» (§3).
- post-blog.md, parágrafo 5: «poucos colombianos pesquisaram no oceano Ártico» → «poucos cientistas colombianos pesquisaram no oceano Ártico» (§4: «only a small number of Colombian scientists»).
- post-blog.md, parágrafo 16: «Nenhuma espécie foi identificada ainda» → «Nenhuma espécie identificada foi divulgada ainda» (a FIU não diz que nada foi identificado; diz que a lista é esperada até o fim de 2027).
- post-blog.md, fecho: «quem deixou rastros sob o polo» → «quem deixou rastros no Ártico» (as 44 filtragens não foram todas a 90 graus norte, e o texto não diz quantas foram).
- kit.json, seo.titulo: aspas retas em 'foto de antes' → “foto de antes”.
- kit.json, seo.alternativos (2º): «Oceano Ártico: só dois cientistas colheram eDNA no Polo Norte, diz FIU» (sigla sem explicação) → «Só dois cientistas colheram DNA ambiental no Polo Norte, diz a FIU».
- kit.json, meta_texto, 2º parágrafo: «esterilizava os filtros com luz ultravioleta» → «esterilizava as carcaças dos filtros com luz ultravioleta» (§10: «filter casings»).
- kit.json, seo.contagem_palavras: 828 → 837 (contagem_paragrafos continua 18); editorial.json, estimativa_palavras: 5680 → 5686.
- figuras.json, legenda_original das duas figuras: aspas retas → curvas; na da NASA, «A map of the [sic] shows…», para marcar que o erro de digitação é do próprio site da NASA.

Metadados. tags_blog (editorial.json) e tags_maiusculas (kit.json) são idênticas: 30 itens, todos em maiúsculas. veiculo_curto («FIU · notícia institucional») e licenca_curta («Direitos reservados (FIU); foto cedida; imagem da NASA com crédito») estão presentes e são publicáveis. Os dois créditos de figura trazem autor, ano, veículo e licença; nenhuma legenda cita figura pelo número; nenhum arquivo da pasta traz caminho de máquina nem anotação de trabalho. As fontes de editorial.json, revistas depois da checagem, conferem (James Riordon e 23 de setembro de 2026 na nota da NASA; 7 de outubro de 2026 no Earth Observatory; atualização de 15 de janeiro de 2026 no indicador; título e data da nota do APL).

Alterado por último sem nova conferência independente: as correções desta rodada (quatro na matéria, quatro na postagem, três no kit e os ajustes de metadados) foram conferidas contra a fonte no momento da troca, mas não passaram por outra leitura depois disso.

Estado final: reportagem com 5.686 palavras, 45 parágrafos e 2 figuras; postagem com 837 palavras e 18 parágrafos no corpo, 844 palavras contando o intertítulo (4) e o "Saiba mais" (3), sem linha da revista (não há artigo); validadores fonte, figuras, matéria, editorial, kit e postagem (com --sem-artigo): os seis APROVADOS, 0 erro e 0 aviso.
