# VERIFICAÇÃO — matéria 01 (cotonetes no lado de fora da Estação Espacial) · edição de 7 de dezembro de 2026

Checagem feita em 8 de dezembro de 2026 contra o post do Astrobiology.com de 7 de dezembro de 2026 (texto e HTML), o texto da NASA "Astronauts Set to Swab the Exterior of Station for Microbial Life" (21/1/2025, atualizado em 28/1/2025), os blogs e relatórios diários da estação (outubro de 2023, junho de 2024, janeiro de 2025, agosto e setembro de 2026), as páginas da NASA "Out of This World Discoveries" (16/1/2026), Crew-9 (6/3/2025), "Spacewalk Research and Technology" (15/5/2025), "Monitoring Microorganisms" (18/1/2024), "Station Science 101: Microbiology" (18/10/2023), "Our Relationship to Microbes" (23/7/2022), Crew-7 (25/7/2023), a transcrição do podcast "Houston We Have a Podcast" n.º 287 (gravado em 16/2/2023), os posts do Astrobiology.com de 9/10/2023 e 30/1/2025 e as sete imagens. Todas as fontes são páginas da web sem paginação: "p. 1" indica a página única do documento citado, sempre identificado pelo nome e pela data.

## 1. Quanto foi conferido

- materia.md: cerca de 310 afirmações (números, horários, datas, nomes, cargos, módulos, sequência de tentativas, falas atribuídas, citações entre aspas, comparações e contas).
- figuras.json: cerca de 40 (sete legendas, textos alternativos, rótulos, legendas originais e créditos), com cada imagem aberta e comparada pixel a pixel com o arquivo de origem.
- editorial.json: cerca de 70 (título, linha fina, chamada para redes, tags e os títulos, datas, endereços e papéis das fontes).
- fonte.json: cerca de 15 (autoria, datas, veículo, licença, endereços e citação completa).
- Total aproximado: 435 afirmações.
- Saldo: 5 erros ou imprecisões corrigidos (um deles repetido em três campos: matéria, linha fina e chamada), 3 suavizações, 2 acréscimos (um de completude e um de contexto externo), 5 ajustes de metadados e formato.
- Validadores, depois das correções: `validar.py materia` APROVADO (5.527 palavras, 43 parágrafos, 7 figuras, 0 erro, 0 aviso); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO (7 figuras); `validar.py fonte` APROVADO. A estimativa de palavras de editorial.json foi regravada para 5527.

## 2. Correções (como estava → como ficou)

Os números de parágrafo seguem a versão final (43 parágrafos de texto, sem contar os marcadores de figura).

### Erros e imprecisões

1. Parágrafos 33 e 34 (antes um parágrafo só). Estava: "Por ora, existem amostras colhidas em duas ocasiões e uma primeira leva já sequenciada, sem conclusões tornadas públicas." Ficou: "O servidor de relatórios técnicos da NASA registra uma apresentação preliminar da equipe de Regberg num congresso de astrobiologia, em maio de 2026, mas a reportagem não conseguiu abrir o documento e não reproduz o que ele diria. Por ora, nos textos de divulgação da agência, existem amostras colhidas em duas ocasiões e uma primeira leva já sequenciada, sem resultado detalhado." Motivo: a afirmação absoluta não se sustenta; a busca mostrou o registro NTRS 20260004204, de uma apresentação de Aaron Regberg e colegas no congresso AbSciCon em 21 de maio de 2026, com interpretação preliminar. As fontes baixadas não trazem resultado ("Out of This World Discoveries", 16/1/2026, p. 1: só "underwent DNA extraction and sequencing"), e a ficha da edição proíbe usar resultado fora delas; por isso o texto registra a existência da apresentação sem reproduzir o conteúdo (ver pendência 1).
2. editorial.json, linha fina. Estava: "…; os resultados ainda não foram divulgados". Ficou: "…; as páginas de divulgação da NASA ainda não trazem resultados". Motivo: o mesmo do item 1.
3. editorial.json, chamada para redes. Estava: "🔬 Os resultados ainda não foram divulgados." Ficou: "🔬 As páginas de divulgação da NASA ainda não trazem resultados." Motivo: o mesmo do item 1.
4. Parágrafos 30 e 31 (antes um parágrafo só). Estava: "Com a dupla atrasada, o Controle da Missão adiou a instalação dos pinos-guia restantes e dos cabos que faltavam." Ficou: "O Controle da Missão adiou a instalação dos pinos-guia restantes do novo radiador, para que os engenheiros planejassem o fim do serviço numa saída futura, e, com a dupla atrasada em relação ao cronograma, transferiu também os cabos que faltavam e outras tarefas não críticas." Motivo: relação de causa trocada. Blog da estação de 1º/9/2026, p. 1: os pinos-guia foram adiados "so engineers can develop a plan to finish the work during a future spacewalk"; o atraso ("As the crew fell behind the timeline") explica só a transferência dos cabos e das tarefas não críticas.
5. Parágrafo 17. Estava: "Se ele aparecer num controle, a contaminação terá vindo do próprio kit ou do caminho até a estação." Ficou: "Se ele aparecer num controle, explicou Regberg, a equipe saberá que foi introduzido por acidente, e não colhido no casco." Motivo: o sétimo cotonete-controle é aberto no espaço, ao lado do astronauta; DNA encontrado nele não viria necessariamente do kit ou do transporte. A frase nova segue a fala do podcast (p. 1): "if we find something in that sample, we know it's something that we accidentally introduced".
6. Parágrafo 5. Estava: "A frase é fruto de uma correção. […] para corrigir a informação sobre higienização. O Astrobiology.com chegou a publicar a versão antiga em 30 de janeiro de 2025; a compilação de dezembro de 2026 traz a frase corrigida." Ficou: "A frase é fruto de uma revisão. […] “para atualizar a informação sobre higienização”. A versão antiga sobrevive numa cópia que o Astrobiology.com publicou em 30 de janeiro de 2025; a compilação de dezembro de 2026 traz a frase revista." Motivo: a nota da NASA (texto de 21/1/2025, p. 1) diz "updated Jan. 28, 2025, to update information about sanitization", e a versão antiga só é conhecida pela cópia do Astrobiology.com (30/1/2025, p. 1).
7. Parágrafo 1. Estava: "com a cabeça maior, para caber entre os dedos rígidos de uma luva pressurizada." Ficou: "com a cabeça um pouco maior que a dos cotonetes de nariz dos testes de covid, para ser manejado com menos esforço pelas luvas desajeitadas de um traje pressurizado." Motivo: paráfrase imprecisa e comparação sem termo. Podcast (p. 1): "That's a little bigger than the stuff they put up your nose for COVID. — Yeah, […] it's easier for the astronauts to work with in the spacesuit gloves because those are kind of clunky".

### Suavização

8. Parágrafo 16. Estava: "com só 15 minutos, os astronautas colheriam seis amostras em volta da câmara." Ficou: "se houvesse só 15 minutos, talvez os astronautas se limitassem a seis amostras em volta da câmara." Motivo: Regberg falou em hipótese, podcast p. 1: "if we only have 15 minutes maybe we'll just collect six samples right around the airlock".
9. Parágrafo 23. Estava: "o esforço é barrar patógenos em potencial." Ficou: "o esforço é limitar a chegada de patógenos em potencial." Motivo: "Station Science 101" (18/10/2023, p. 1): "we do a lot to limit potential pathogens from making their way to the station".
10. Parágrafo 36. Estava: "Ninguém vai levar pilhas de placas de Petri até Marte". Ficou: "Dificilmente alguém levará pilhas de placas de Petri até Marte". Motivo: podcast p. 1: "It's unlikely that we're going to fly a bunch of, you know, petri dishes".

### Completude

11. Parágrafo 3. Estava: "Acrescenta quadros do vídeo e uma foto de 1º de setembro de 2026". Ficou: "Acrescenta quadros do vídeo, uma foto de laboratório do estojo de coleta e uma foto de 1º de setembro de 2026". Motivo: o post (p. 1) traz também a foto da demonstração do estojo (fig05); a descrição da colagem ficava incompleta.

### Contexto externo acrescentado

12. Parágrafo 33: a existência da apresentação preliminar de maio de 2026 no servidor de relatórios técnicos da NASA (item 1). Confirmada por busca na web (registro e arquivo PDF de 21/5/2026); o documento não foi aberto e o conteúdo não entrou no texto.

### Metadados

13. editorial.json, fontes. Estava: "NASA to Discuss Upcoming Spacewalks for Station Repairs, Upgrades (NASA, 10 de junho de 2024)". Ficou: "(NASA, 7 de junho de 2024, atualizado em 10 de junho de 2024)". Motivo: a página traz "Jun 07, 2024" e a nota "This advisory was updated on June 10, 2024".
14. editorial.json, fontes, papel do texto da NASA. Estava: "nota sobre a correção a respeito da higienização". Ficou: "nota sobre a atualização a respeito da higienização". Motivo: o mesmo do item 6.
15. editorial.json, fontes: acrescentado o registro NTRS 20260004204 (21/5/2026), com o papel "só a existência de uma apresentação preliminar da equipe, confirmada por busca; o servidor não abriu para a reportagem e o conteúdo não foi usado".
16. editorial.json: estimativa_palavras de 5424 para 5527 (número do validador).
17. Formato: as correções levaram dois parágrafos a passar de 160 palavras (163 e 172); foram divididos (parágrafos 30 e 31; 33 e 34). O texto passou de 41 para 43 parágrafos.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado, conferido por conhecimento de referência; quando indicado, por busca ou resolução de DOI):

- Destiny e Quest instalados em 2001 (fevereiro e julho, missões STS-98 e STS-104); Nauka lançado em 2021; Harmony levado em 2007; Alpha Magnetic Spectrometer instalado em 2011; ônibus espacial aposentado em 2011.
- Cargueiro CRS-19 (NG-19) da Northrop Grumman lançado em agosto de 2023 (1º de agosto no horário da costa leste, 2 de agosto em UTC), confirmado por busca na web em páginas da NASA e da Northrop Grumman.
- Wilmore e Williams chegaram à estação em junho de 2024 no voo de teste da Starliner, previsto para cerca de oito dias, e voltaram em 18 de março de 2025 na Dragon da Crew-9.
- Jessica Meir e Christina Koch fizeram em 18 de outubro de 2019 a primeira caminhada espacial só de mulheres.
- Recorde de frio na Terra: 89,2 graus negativos, na base de Vostok, Antártida (1983).
- Moeda de cinco centavos dos EUA com cerca de 21 mm de diâmetro.
- Bactérias medem em geral de 0,5 a alguns micrômetros; o filtro de 0,2 micrômetro é o padrão de filtração esterilizante.
- Identificação de bactérias e arqueias pelo gene 16S e de fungos pela região ITS (a própria NASA cita trabalho com "16S rDNA Nanopore Sequencing" na página "Station Science 101").
- Estimativa de células bacterianas na mesma ordem das humanas (Sender, Fuchs e Milo, 2016, PLoS Biology; DOI 10.1371/journal.pbio.1002533 resolve). A página "Monitoring Microorganisms" da NASA ainda usa a cifra antiga de "10 vezes"; a matéria não a repete.
- Tratado do Espaço Exterior de 1967, artigo IX (evitar contaminação nociva); diretrizes do COSPAR.
- Quarentena das tripulações das Apollo 11, 12 e 14 e abandono da prática depois disso; esterilização por calor das sondas Viking, que pousaram em Marte em 1976.
- Tanpopo: agregados de Deinococcus radiodurans sobreviveram a três anos do lado de fora da estação (Kawaguchi et al., 2020, Frontiers in Microbiology; DOI 10.3389/fmicb.2020.02050 resolve; artigo não lido). EXPOSE, plataforma europeia de exposição de organismos do lado de fora da estação.
- Thermus aquaticus, com ótimo de crescimento perto de 70 graus Celsius, e a enzima que tornou prática a PCR.
- Pressão na superfície de Marte de cerca de 0,6% da terrestre; órbita da estação de cerca de 90 minutos; velocidade de cerca de 28 mil km/h.
- Horário de Brasília em UTC−3 (sem horário de verão desde 2019), usado nas conversões.

Confiança média:

- Espessura de um fio de cabelo de 50 a 100 micrômetros (faixa típica; há fios mais finos e mais grossos). A conta de 250 a 500 vezes depende dessa faixa.
- "Estrutura do tamanho de um campo de futebol": comparação usual da NASA, que se refere ao campo de futebol americano (cerca de 109 m com as áreas finais); serve também para o campo de futebol comum, de tamanho próximo.
- "Tanpopo, da agência espacial do Japão": o experimento ficou na plataforma externa do módulo japonês Kibo, sob a JAXA, mas foi conduzido por pesquisadores de universidades japonesas.
- Existência da apresentação preliminar de 21 de maio de 2026 no registro NTRS 20260004204: vista só em resultados de busca (o servidor não abriu).

## 4. Pendências para o editor humano

1. Resultados preliminares (contexto confirmado só por resumo de busca). O registro NTRS 20260004204 aponta uma apresentação de Aaron Regberg e colegas no AbSciCon em 21 de maio de 2026 ("2026_05_21_AbSciCon_Regberg2.pdf"). Segundo os resumos da busca, sem leitura direta: DNA de bactérias, arqueias, fungos e vírus nas amostras da caminhada de janeiro de 2025 (os resumos falam em sete amostras); interpretação preliminar de que a câmara de descompressão e os trajes são as maiores fontes de DNA contaminante; as saídas de ventilação não pareceriam vazar DNA detectável; quase todo o DNA seria de organismos já conhecidos de dentro da estação; uma segunda caminhada com coleta, prevista para 8 de janeiro e depois 18 de março de 2026, não aconteceu nessas datas. A ficha manda não usar resultado fora das fontes baixadas; o servidor ntrs.nasa.gov foi recusado na apuração e não houve nova tentativa. Recomendação: abrir o PDF antes da publicação e decidir se os parágrafos 33 e 34, a linha fina e a chamada devem trazer esses dados, com a ressalva de que são preliminares e sem revisão por pares.
2. Inconsistência de contagem: o estojo tem oito recipientes, seis para amostras e dois controles (legenda NASA JSC2023E026246); os resumos da apresentação de 2026 falam em "sete amostras" devolvidas. Não esclarecido.
3. Inconsistências da fonte: (a) o Astrobiology.com anunciou no X, em 30/1/2025, que Suni Williams faria a coleta, enquanto três páginas da NASA (Crew-9, 6/3/2025; "Spacewalk Research and Technology", 15/5/2025, legenda; "Out of This World Discoveries", 16/1/2026) atribuem a coleta a Butch Wilmore; a matéria segue a NASA e registra a divergência no parágrafo 12. (b) A página da NASA de 15/5/2025 dá a data como "January 20, 2025"; todas as outras dizem 30. (c) A abertura do post de 2026 fala em caminhadas de 2025 no plural; só uma coleta em 2025 está documentada. (d) A legenda de foto do blog de 29/1/2025 diz que Williams prepararia trajes para ela e Nick Hague; não usada.
4. A versão antiga do texto da NASA ("thoroughly sterilized") só foi vista na cópia do Astrobiology.com de 30/1/2025; a página da NASA de 21/1/2025 na versão original não foi vista.
5. Inferências da redação, sinalizadas no texto: no parágrafo 8, a leitura de que sair logo depois do vazamento "poderia embaralhar as amostras" (a NASA fala só em "contamination concerns"); no parágrafo 28, a identificação da coleta de 1º/9/2026 com a "outra rodada" anunciada em janeiro de 2026; nos parágrafos 11 e 29, os horários de início calculados pela duração; no parágrafo 1, a cena de Wilmore com cabo, estojo e haste, reconstituída a partir dos quadros da transmissão e da descrição do kit feita em 2023; nas legendas de fig02 a fig04, a data de janeiro de 2025 dada pelo contexto do post.
6. O podcast com Regberg é de fevereiro de 2023 e descreve o plano, não o que foi feito em 2025; a matéria marca essas passagens como "roteiro de 2023". Não foi confirmado que o estojo voou de fato no CRS-19 (o texto diz "iria").
7. O número da caminhada de 30/1/2025 (92ª americana) aparece só no título do vídeo da NASA incorporado ao post; é coerente com a sequência (caminhada 90 em 24/6/2024, 274ª de montagem em 30/1/2025, 99ª americana em 1º/9/2026), mas não há página de texto da NASA que o diga.
8. Datas de retorno à Terra das amostras de 2025 e de 2026: não informadas nas fontes.
9. Licença e direitos das figuras: todas da NASA, domínio público. fig02 a fig05 foram obtidas no post do Astrobiology.com, que as credita à NASA; a fig05 corresponde, pela legenda, à imagem NASA JSC2023E026245, mas a identidade não foi conferida imagem a imagem (os metadados do arquivo indicam iPad e dezembro de 2022). A fig06 é creditada a NASA/Jessica Meir. Uso de imagens da NASA não pode sugerir endosso da agência.
10. Endereços que não abriram: ntrs.nasa.gov (recusado; não houve insistência); páginas do Astrobiology.com que passaram a responder 403 na apuração (busca, etiqueta, categoria e o post "EVA Swab Tool…", de 1º/6/2024); a página do experimento no Research Explorer da NASA (montada por JavaScript); assets.science.nasa.gov não está liberado.
11. Versão conferida: post do Astrobiology.com de 7/12/2026 baixado em 8/12/2026 (publicado às 18h40 UTC e modificado às 19h19 UTC, segundo os metadados); texto da NASA na versão atualizada em 28/1/2025; página do podcast com última atualização em 4/10/2023. Se o post ou as páginas da NASA forem alterados, a checagem precisa ser refeita.
12. Crédito da fig05 sem ano ("Crédito: NASA, via Astrobiology.com · domínio público"), como manda a lista de fotos da edição, porque a foto não traz data; por isso a conferência automática da edição dá um aviso de formato. Se o editor confirmar que a imagem é a NASA JSC2023E026245 (ver pendência 9), o crédito pode passar a "Crédito: NASA (ano), JSC2023E026245, via Astrobiology.com · domínio público"; o ano precisa ser confirmado, porque o identificador sugere 2023 e os metadados do arquivo indicam dezembro de 2022.

## 5. Contas refeitas

- Altitude: 260 milhas × 1,609344 = 418,4 km ("cerca de 418 quilômetros"); 264 milhas × 1,609344 = 424,9 km ("perto de 425"); faixa de 418 a 425 km resumida como "cerca de 420 quilômetros". Correto.
- Início previsto em 30/1/2025: 8h EST (UTC−5) = 13h UTC = 10h em Brasília (UTC−3). Correto.
- Término em 30/1/2025: 13h09 EST = 18h09 UTC = 15h09 em Brasília. Correto.
- Início real calculado: 13h09 − 5h26 = 7h43, antes das 8h previstas. Correto.
- Duração planejada × real: cerca de 6h30 previstas contra 5h26 realizadas, saída mais curta. Correto.
- Nota da NASA de 28/1/2025 e caminhada de 30/1/2025: 2 dias. Correto.
- Recorde: 62h06 de Williams contra 60h21 de Whitson, diferença de 1h45. Coerente com "superou".
- Início previsto em 1º/9/2026: 8h30 EDT (UTC−4) = 12h30 UTC = 9h30 em Brasília. Correto.
- Término em 1º/9/2026: 15h29 EDT = 19h29 UTC = 16h29 em Brasília. Correto.
- Início real calculado: 15h29 − 6h49 = 8h40, 10 minutos depois das 8h30. Correto.
- Contagem de caminhadas de montagem: 284 − 274 = 10 ("dez a mais"). Correto.
- Intervalo entre coletas: 30/1/2025 a 1º/9/2026 = 19 meses e 2 dias ("19 meses depois"). Correto.
- Estojo: "a foot by six inches" = 30,48 cm × 15,24 cm ("algo como 30 por 15 centímetros"). Correto.
- Cabeça do cotonete: moeda de 5 centavos com 21,21 mm ("pouco mais de 2 centímetros"). Correto.
- Filtro: 0,2 µm = 0,0002 mm = 0,2 milésimo de milímetro. Correto.
- Fio de cabelo: 50 µm ÷ 0,2 µm = 250; 100 µm ÷ 0,2 µm = 500 ("de 250 a 500 vezes mais estreitos"). Correto, dentro da faixa adotada.
- Congelador: −80 °C contra o recorde de −89,2 °C, diferença de 9,2 graus ("se aproxima"). Aceitável.
- Estojo: 6 amostras + 2 controles = 8 recipientes. Correto.
- Voltas em 2025: 5.800 ÷ 365 = 15,9 por dia ("perto de 16 por dia"). Correto.
- Presença contínua: de 2/11/2000 a dezembro de 2026 = 26 anos ("há mais de 25 anos"). Correto.
- Velocidade: cerca de 17.500 milhas por hora × 1,609 = cerca de 28.160 km/h ("perto de 28 mil quilômetros por hora"). Correto.
- Pressão em Marte: cerca de 610 Pa ÷ 101.325 Pa = 0,60% ("perto de 0,6%"). Correto.
- Bactérias × células humanas: cerca de 38 trilhões contra cerca de 30 trilhões (Sender et al., 2016), mesma ordem de grandeza, "algumas dezenas de trilhões". Correto.
- Ranking de Meir: sete caminhadas, atrás de Whitson (10) e Williams (9) = terceira. Correto.

## 6. Figuras

Os sete arquivos de imagens/ foram comparados pixel a pixel com os de origem listados pela coordenação (diferença média zero nos três canais; mesmas dimensões) e abertos um a um. Nenhuma legenda cita outra figura por número. Créditos conferidos com a lista de fotos da edição.

- fig01 (foto iss072e595522, 2.400 × 1.600 px): mostra o astronauta na horizontal junto ao casco, o braço com a palavra "Canada" e um painel solar acobreado. Legenda e texto alternativo conferem com a legenda original ("on Jan. 30, 2025, during a five-hour and 26-minute spacewalk") e com o uso da foto na página de 16/1/2026. Marcador depois do parágrafo 3 e antes do parágrafo 4, que descreve a foto. Posição correta.
- fig02 (quadro da transmissão, 1.000 × 551 px): tarja "EV2 HELMET CAMERA / BUTCH WILMORE / NASA ASTRONAUT", luvas, haste metálica e painéis com a etiqueta LOCK. Legenda confere; a data é dada como contexto do post, como pede a lista de fotos. Marcador antes do parágrafo 11, que descreve o quadro. Posição correta.
- fig03 (quadro da transmissão, 1.000 × 551 px): mãos enluvadas com o cabo encaixado num recipiente cilíndrico junto ao casco. Legenda confere. Marcador antes do parágrafo 14, que descreve o quadro e o recipiente. Posição correta.
- fig04 (quadro da transmissão, 1.000 × 559 px): ponta branca da haste numa fresta sob um painel com a etiqueta LOCK (há também uma etiqueta "S/N 4012", não identificada nas fontes e não citada). Legenda confere. Marcador antes do parágrafo 16, que descreve o quadro. Posição correta.
- fig05 (foto de laboratório, 1.000 × 750 px): técnico de jaleco, touca, máscara e luvas puxa o cotonete com o cabo longo de um recipiente embutido numa caixa metálica, sobre plástico rosa. Legenda confere com a original. Marcador antes do parágrafo 19, que descreve a demonstração. Posição correta.
- fig06 (foto iss075e0085867, 1.000 × 667 px): astronauta de traje com listras vermelhas nas pernas, visor abaixado, entre equipamentos da estação, com a Terra e nuvens ao fundo. Legenda confere com a original (6 horas e 49 minutos, comandante Meir fora do quadro, coleta de micro-organismos); "autora da foto" vem do crédito NASA/Jessica Meir. Marcador antes do parágrafo 29, que descreve a foto. Posição correta.
- fig07 (foto do blog de 1º/9/2026, 1.592 × 896 px): astronauta inclinado junto ao casco, ao lado de uma grande tampa circular. Legenda confere com o texto alternativo publicado pela NASA ("prepares to enter the Quest airlock"). Marcador depois do parágrafo 32, que descreve a foto. Posição correta.

Nenhuma legenda, crédito ou marcador precisou de alteração.

## 7. Rodadas finais

Auditoria de fechamento feita em 8 de dezembro de 2026, depois da revisão de texto e da produção da postagem curta e do kit, com a fonte e o material da apuração ao lado.

- Referência das seções anteriores: os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.527 palavras, 43 parágrafos, 7 figuras). A revisão de texto não juntou nem dividiu parágrafos e não moveu marcadores de figura, de modo que a numeração continua valendo para a versão final; as contagens de palavras mudaram (ver "Estado final").

### Revisão de texto

- O que mudou: a comparação parágrafo a parágrafo entre a versão conferida e a final mostra ajustes de redação em 41 dos 43 parágrafos (só os parágrafos 14 e 17 ficaram intactos) e 96 palavras a mais (de 5.527 para 5.623). Nenhum número, unidade, data, nome próprio ou trecho entre aspas foi alterado; as mudanças são troca de verbos, ordem das frases e explicações acrescentadas para o leigo, como "ambientes análogos, lugares que reproduzem condições de missões espaciais" (parágrafo 18), ITS como "espaçador interno transcrito" (21), "micro-organismos viáveis (vivos e aptos a crescer)" (35), as traduções de *Microbial Tracking*, *Alpha Magnetic Spectrometer* e *Genes in Space 3* (22, 30 e 38) e "estibordo, o lado direito da estação" (29).
- Conferência contra a fonte dos trechos alterados que têm número, nome, data, citação, causa ou grau de certeza: altitude de "uns 420 quilômetros" e "260 milhas, ou 418 quilômetros" (1 e 11); "na primeira versão [...] naves e trajes eram esterilizados" e a mudança do texto em 28 de janeiro (5; cópia do Astrobiology.com de 30/1/2025 e nota do editor da NASA); "para a órbita baixa da Terra, isso não é problema" e a proposta "apresentada" em 2019 (6 e 7; podcast: "that's totally fine for low-Earth orbit", "we submitted this proposal [...] in 2019"); vazamento no traje de Dyson e caminhada de 31 minutos (9); missão "planejada para durar uns oito dias" e "aproximadamente seis horas e meia" (10); início calculado "por volta das 7h43" (11); "Nem todos os registros batem" e a data de 20 de janeiro na página de maio de 2025 (12); tampas dos respiros "provavelmente contra micrometeoritos", saídas de hidrogênio "possivelmente" e a câmara comparada a "um grande respiradouro" (15; podcast: "I think to protect them from micrometeorite damage", "one idea", "you can kind of think of it like a big vent"); limpeza no prédio de curadoria e cabine de biossegurança (18); genes do metabolismo, "por exemplo se respiram oxigênio ou compostos de ferro" (21); células bacterianas "na mesma ordem de grandeza" das humanas (23); resfriamento por sublimação (24; "Spacewalk Research and Technology", 15/5/2025); definição de proteção planetária, "nada trazido de fora ameace a Terra" (25; podcast: "anything scary or dangerous back"); quarentena das Apollo "lembrada por Regberg" (27); "O anúncio não mencionava os micróbios" (28; blog de 31/8/2026, sem menção à coleta); retrorrefletor, câmera, cabos e radiador (30); pinos-guia adiados para planejamento e cabos e tarefas não críticas adiados pelo atraso (31; blog de 1º/9/2026: a relação de causa corrigida no item 4 da seção 2 continua certa); "dez saídas depois" e Meir em terceiro lugar entre as mulheres da NASA (32); "Da primeira rodada [...] apenas" extração e sequenciamento (33); BioRisk-MSV, TEST e as duas hipóteses para o DNA na poeira (35; "Monitoring Microorganisms", 18/1/2024); MinION, Kate Rubins e o primeiro sequenciamento de DNA no espaço em 2016, e a primeira identificação de bactérias desconhecidas fora da Terra (38; "Our Relationship to Microbes", 2022, e "Station Science 101", 18/10/2023); pressão de Marte "perto de 0,6% da que se mede ao nível do mar na Terra" (39); "mais de 5.800 voltas [...] o que dá quase 16 por dia" (42; 5.800 ÷ 365 = 15,9, conta da reportagem que a frase apresenta como conta).
- As correções e suavizações da checagem sobreviveram à revisão: itens 1, 4, 5, 6, 7, 8, 9, 10 e 11 da seção 2 continuam no texto com o sentido conferido.
- Resultado: nenhuma frase mudou de sentido; nenhuma correção na reportagem nesta rodada.

### Postagem curta e kit

Conferidos contra a reportagem e a fonte: cada número (5 horas e 26 minutos; 62 horas e 6 minutos contra 60 horas e 21 minutos, "mais de dois dias e meio"; 6 horas e 49 minutos; 31 minutos; oito recipientes, seis amostras e dois controles; 0,2 micrômetro; 80 graus negativos e 89,2 graus negativos; 19 meses entre as coletas), cada nome e data, a citação da NASA (tradução fiel de "We can't sanitize everything [...]") e o trecho "podem ajudar a determinar se são necessárias mudanças nas naves tripuladas, incluindo os trajes espaciais"; título SEO, alternativos, linha fina, meta-descrição, manchete, chamada e parágrafos do meta-texto, hashtags e briefing (posições: imagem 1 antes do parágrafo 1, imagem 2 antes do 11, imagem 3 antes do 16, de acordo com os marcadores da postagem). Palavra-chave "micróbios no espaço" presente no lide; as quatro secundárias aparecem no texto; aspas curvas; sem linha da revista (não há artigo); "Saiba mais" igual a url_principal de fonte.json; nenhuma promessa de resultado (o lide, a linha fina e a meta-descrição falam em resultados ausentes da divulgação). Correções:

1. post-blog.md, parágrafo 3. Estava: "a transmissão de uma caminhada daquele mês e uma foto de setembro de 2026". Ficou: "a transmissão de uma caminhada daquele mês e fotos, uma delas de setembro de 2026". Motivo: a compilação traz também quadros da transmissão e a foto de laboratório do estojo; mesma correção de completude do item 11 da seção 2.
2. post-blog.md, parágrafo 16. Estava: "A órbita baixa não é Marte". Ficou: "A órbita da estação não é Marte". Motivo: termo técnico sem explicação na postagem.
3. post-blog.md, parágrafo 17. Estava: "As páginas da NASA ainda não dizem o que os cotonetes encontraram: não trazem [...] nem informam". Ficou: "A divulgação da NASA ainda não diz o que os cotonetes encontraram: não traz [...] nem informa". Motivo: o servidor de relatórios técnicos da NASA registra uma apresentação preliminar de maio de 2026 (item 1 da seção 2 e pendência 1); a afirmação sobre todas as páginas da agência não se sustentava, e a frase agora segue o lide da postagem e a reportagem (textos de divulgação).
4. kit.json, seo.contagem_palavras: de 830 para 832 (número do validador depois das correções 1 e 2).
5. editorial.json, fontes: apóstrofos retos trocados por curvos em seis títulos originais e em "O’Hara"; figuras.json: aspas retas trocadas por curvas no rótulo da fig01 e apóstrofo curvo em "spacesuit’s" na legenda original da fig06, como no post.

Metadados: tags_blog e tags_maiusculas idênticas, 30 itens em maiúsculas, sem repetição; estimativa_palavras (5623) e seo.contagem_palavras/contagem_paragrafos (832 e 18) iguais aos números do validador; veiculo_curto ("NASA · texto institucional") e licenca_curta ("NASA, domínio público") presentes e publicáveis, e fonte.json conforme a ficha da edição; créditos das figuras com autor, ano, veículo e licença, exceto o ano da fig05, mantido sem data como manda a lista de fotos (pendência 12); nenhuma legenda cita figura pelo número; nenhum caminho de máquina nem anotação de trabalho nos arquivos da matéria (os PNG não têm blocos de metadados de texto).

### Alterações finais

Nada ficou sem conferência: as cinco correções acima foram relidas contra a fonte depois de feitas, e os validadores rodaram de novo depois da última alteração. Esta seção e a pendência 12 foram os últimos acréscimos.

Estado final: reportagem com 5.623 palavras, 43 parágrafos e 7 figuras; postagem com 832 palavras em 18 parágrafos no corpo e 840 contando tudo (corpo, intertítulo e "Saiba mais"; sem linha da revista); validadores fonte, figuras, materia, editorial, kit e post APROVADOS (0 erro, 0 aviso).
