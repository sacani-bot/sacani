# VERIFICAÇÃO — matéria 03 (OSIRIS-APEX observa a Terra como exoplaneta) · edição de 17 de dezembro de 2026

Checagem feita em 18 de dezembro de 2026 contra o PDF do artigo de Simon et al. na *Nature* (8 páginas, DOI 10.1038/s41586-026-11395-6), a página do artigo na *Nature*, o comunicado da Universidade do Arizona republicado pelo Astrobiology.com em 17 de dezembro de 2026 e o texto da NASA de 16 de dezembro de 2026; "p. N" é a página do PDF (1 a 5 = corpo do artigo, 6 = Methods e informações finais, 7 = Extended Data Fig. 1, 8 = Extended Data Fig. 2). Os parágrafos são contados na versão final da matéria, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 230 afirmações conferidas (números, unidades, datas, nomes, instituições, instrumentos, citações entre aspas, relações de causa e efeito). Todos os números da campanha (datas, fases, distâncias, frações de preenchimento), dos instrumentos e dos resultados batem com o artigo.
- figuras.json: 6 legendas, 6 textos alternativos e 6 créditos comparados com as legendas originais e com as imagens (cerca de 45 afirmações).
- editorial.json e fonte.json: cerca de 40 itens (título, linha fina, chamada, fontes, autores, afiliações, datas, licença, financiamento, dados).
- Total: cerca de 315 afirmações.
- Saldo: 18 erros ou imprecisões corrigidos (15 no texto e 3 nas legendas), 3 suavizações, 13 acréscimos de completude, nenhum contexto externo novo e 1 ajuste de metadados. Nenhum número da fonte estava trocado; os erros eram de formulação, de atribuição e de física.
- Validadores (validar.py materia, editorial, figuras e fonte): APROVADO, 0 erro e 0 aviso. Matéria final: 5.858 palavras, 44 parágrafos, 6 figuras no texto.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 2. Estava: "Lidera o grupo Amy A. Simon". Ficou: "A primeira autora, responsável pela correspondência, é Amy A. Simon". Motivo: o artigo a apresenta como primeira autora e autora correspondente, sem dizer que lidera o grupo (p. 1).
2. Parágrafo 6. Estava: "como o reflexo do Sol num oceano" (sobre exoplanetas). Ficou: "como o reflexo da luz da estrela num oceano". Motivo: o trecho fala de planetas de outras estrelas; o artigo diz apenas "an ocean glint" (p. 1).
3. Parágrafo 7. Estava: "Acima de 90°, o planeta fica quase entre o observador e o Sol". Ficou: "Acima de 90°, o planeta vai se colocando entre o observador e o Sol". Motivo: a 91° a Terra ainda tem 49% do disco iluminado; "quase entre" só vale perto de 180° (conta na seção 5).
4. Parágrafo 8. Estava: "Esses ângulos interessam ao Habitable Worlds Observatory". Ficou: "Geometrias assim, de esguelha, interessam ao Habitable Worlds Observatory, [...] que, segundo o texto da agência, veria exoplanetas em muitos ângulos, inclusive alguns parecidos com a visão que a OSIRIS-APEX teve da Terra". Motivo: os ângulos da APEX (91° a 115°) ficam fora das faixas que o mesmo parágrafo atribui ao observatório (30° a 60° e 120° a 150°, p. 1); a ligação correta está no texto da NASA.
5. Parágrafo 9. Estava: "Em 24 de setembro de 2023, soltou sobre o deserto de Utah a cápsula com pouco mais de 120 gramas de material". Ficou: "Sua cápsula pousou no deserto de Utah em 24 de setembro de 2023, com pouco mais de 120 gramas de material". Motivo: a cápsula foi solta da nave ainda longe da Terra e pousou em Utah; a nova redação é a mesma das matérias de 12 e 15 de dezembro.
6. Parágrafo 11. Estava: "O plano previa dados sobre pelo menos duas longitudes [...] e registros a cada duas horas para captar curvas completas de uma rotação de 24 horas". Ficou: "Foram colhidos dados sobre pelo menos duas longitudes [...] para captar, em vários desses ângulos, curvas completas de uma rotação de 24 horas". Motivo: o artigo relata dados obtidos, não um plano, e restringe as curvas de 24 horas a "several phase angles" (p. 2).
7. Parágrafo 11. Estava: "Depois da passagem, em 24 de setembro, dois anos exatos após a chegada da cápsula de Bennu, calibrações...". Ficou: "Em 24 de setembro, já depois da passagem e dois anos exatos após a chegada da cápsula de Bennu, calibrações...". Motivo: a frase antiga dava a entender que a passagem foi em 24 de setembro; o artigo só data as calibrações (p. 2), e páginas da NASA dão a passagem em 23 de setembro de 2025 (ver pendência 6).
8. Parágrafo 12. Estava: "como um único pixel com milhares de canais". Ficou: "como um único pixel que registra, em vez de uma cor, um espectro inteiro". Motivo: com resolução de 2 a 5 nm em 3.900 nm de faixa (p. 2), há entre cerca de 780 e 1.950 elementos espectrais, não "milhares" (conta na seção 5).
9. Parágrafo 17. Estava: "radiância, a energia que chega por unidade de área". Ficou: "radiância, a potência luminosa que chega por unidade de área". Motivo: a unidade é o watt (energia por segundo) por cm² por µm por esterradiano (p. 6).
10. Parágrafo 18. Estava: "comprimentos de onda característicos, ligados à maneira como vibra e gira". Ficou: "ligados à estrutura de seus elétrons e à maneira como vibra e gira". Motivo: duas das feições citadas, a banda A do oxigênio e a absorção larga do ozônio no visível, vêm de transições eletrônicas, não só de vibração e rotação.
11. Parágrafo 28. Estava: "a razão fica aproximadamente constante". Ficou: "a razão normalizada fica aproximadamente constante de um comprimento de onda para outro", com o acréscimo de que "o ganho com a fase só é evidente fora das bandas de absorção". Motivo: o artigo diz "approximately constant with wavelength" e que a tendência é evidente "only at wavelengths outside the gaseous absorption bands" (p. 3); a frase antiga podia ser lida como constância entre as fases.
12. Parágrafos 30 e 39 (atribuição). Estava, entre aspas, o texto narrativo do comunicado: "o ângulo de iluminação ideal para detectar reflexos de oceanos a distância, como as ondas espelham melhor o Sol no pôr do sol", "pontinhos de luz refletida" e "como pequenos vislumbres de oceanos espiando por entre as nuvens". Ficou: as três passagens parafraseadas, sem aspas e com a atribuição "o comunicado descreve" ou "lembra o comunicado". Motivo: pela ficha da matéria, do comunicado só as falas de pessoas vão entre aspas.
13. Parágrafo 37. Estava: "chama o novo trabalho de 'ciência do Pálido Ponto Azul'". Ficou: "chama a ideia de 'ciência do Pálido Ponto Azul'". Motivo: o comunicado diz "Robinson calls the notion 'Pale Blue Dot science'", isto é, a ideia de estudar a Terra como exoplaneta, não o artigo.
14. Parágrafo 42. Estava: "avaliado por Michael Sterzik e por revisores anônimos". Ficou: "avaliado por Michael Sterzik e por revisão anônima". Motivo: a revista escreve "the other, anonymous, reviewer(s)", que pode ser uma pessoa só (p. 6 e página do artigo).
15. Parágrafo 44. Estava: "cabiam o oxigênio do ar, o vapor das nuvens e o calor do próprio planeta". Ficou: "cabiam o oxigênio e o vapor d'água do ar e o calor do próprio planeta". Motivo: o vapor d'água medido é gás da atmosfera; as nuvens são gotículas e gelo.
16. Legenda fig02. Estava: "medidas das sondas EPOXI, Galileo e DSCOVR e da luz cinérea da Lua". Ficou: "medidas das sondas EPOXI e Galileo, do satélite DSCOVR e da luz cinérea medida do solo (projeto Earthshine); a curva contínua é o ajuste feito só com os dados da APEX, e a tracejada, um modelo publicado antes". Motivo: o DSCOVR é um satélite, e a legenda original explica as duas curvas pretas (p. 2).
17. Legenda fig03. Estava: "acima de 1.500 nanômetros, a ordem se inverte". Ficou: "acima de 1.500 nanômetros, a queda some ou se inverte"; acrescentadas as longitudes dos painéis (perto de 160° leste em cima, perto de 240° leste embaixo). Motivo: a legenda original diz "levels off or increases" (p. 3).
18. Legenda fig04. Estava: "em d, a mesma face da Terra em dados do satélite NOAA-20 (imageador VIIRS); em e, nuvens e gelo (rosa) na reanálise climática ERA5, do serviço Copernicus". Ficou: "em d, [...] colhidos em fase baixa perto da mesma hora e projetados na geometria vista pela sonda; em e, nuvens médias e altas e a coluna total de gelo (rosa) às 17h UTC, na reanálise climática ERA5, distribuída pelo serviço Copernicus"; acrescentado que a MapCam registrou "três minutos depois". Motivo: fidelidade à legenda original, em que o rosa é só a coluna total de gelo (p. 4).

### Suavização

19. Parágrafo 10. Estava: "Essas assistências gravitacionais são quase as únicas ocasiões em que uma sonda de espaço profundo vê a Terra de longe. Satélites de observação ficam perto demais, presos a geometrias fixas". Ficou: "costumam ser as raras ocasiões [...] em geral presos a geometrias fixas". Motivo: o artigo diz que os períodos de observação "are often limited to" assistências gravitacionais e que os satélites "typically have fixed geometries" (p. 1); a NASA, "typically come during borrowed time on gravity assists".
20. Parágrafo 22. Estava: "muito mais de perto que a lambertiana". Ficou: "mais de perto que a lambertiana". Motivo: o artigo diz "more closely than" (p. 3).
21. Parágrafo 22. Estava: "porque nuvens e aerossóis jogam luz para a frente". Ficou: "porque espalha mais luz para a frente, efeito que os modelos atribuem a aerossóis, nuvens e reflexos no oceano". Motivo: o artigo não atribui a causa só a nuvens e aerossóis; os modelos citados incluem "aerosol scattering, ocean glints and clouds" (p. 3).

### Completude

22. Parágrafo 5: acrescentado que a Terra "raramente é observada como objeto distante" e que observações espectrais amplas dela em fases altas "não estavam disponíveis", embora sejam essenciais para interpretar exoplanetas (resumo, p. 1). O parágrafo passou de 160 palavras e foi dividido em dois (parágrafos 5 e 6).
23. Parágrafo 13: as câmeras da OCAMS têm, cada uma, distância focal e resolução próprias (p. 2).
24. Parágrafo 17: a calibração relativa, de um comprimento de onda para outro, e a precisão no tempo do OVIRS são muito altas (p. 6).
25. Parágrafo 22: médias de uma rotação inteira mostradas para 91° e 106°, "segundo o texto" (p. 3; ver pendência 2).
26. Parágrafo 27: variações espectrais são diagnósticas do tamanho, da forma e, possivelmente, da composição dos aerossóis (p. 1).
27. Parágrafo 28: a tendência só é evidente fora das bandas de absorção dos gases (p. 3), junto com o item 11.
28. Parágrafo 30: em Titã, reflexos em lagos de etano ou metano líquidos foram vistos em "janelas" do infravermelho, mas não deixam marca na curva de fase dominada pela névoa, ao contrário de nuvens isoladas (p. 1).
29. Parágrafo 36: identificar oceanos num exoplaneta exige um modelo de curva de fase com o maior número possível de fatores de superfície e atmosfera (p. 1).
30. Parágrafo 40: a superfície da Terra muda com as estações na vegetação, na extensão do gelo marinho e na cobertura de nuvens (comunicado).
31. Parágrafo 41: Simon e Kaplan também tiveram apoio da GSFC Sellers Exoplanet Environments Collaboration (p. 6).
32. Parágrafo 42: contribuições dos autores: Simon, Robinson e Mayorga escreveram o artigo; Simon, Kaplan, Golish e Garcia processaram e calibraram os dados (p. 6).
33. Parágrafo 43: mais ângulos de fase melhoram o modelo da curva, e a cobertura de rotações resolve a variação no disco (p. 4). A frase foi posta no início do parágrafo para que "Esses modelos" continue a se referir aos modelos unificados de reflexão.
34. Legenda fig01: cada curva do painel de cima é a média de 179 espectros (p. 2).

### Contexto externo acrescentado

Nenhum. Os acréscimos vêm do artigo, do comunicado ou do texto da NASA.

### Metadados

35. editorial.json: "estimativa_palavras" passou de 5483 para 5858, o número do validador. fonte.json e os demais campos de editorial.json conferem com a fonte e ficaram como estavam.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado, conferido por conhecimento de referência; os itens marcados com "busca" também foram confirmados por pesquisa na web):

- 17h28 UTC = 14h28 em Brasília (UTC−3; o Brasil não tem horário de verão desde 2019) (parágrafo 1).
- OSIRIS-REx: lançada em 2016, tocou Bennu em outubro de 2020, cápsula pousada em Utah em 24 de setembro de 2023, pouco mais de 120 gramas; sigla Origins, Spectral Interpretation, Resource Identification, Security, Regolith Explorer (parágrafo 9; mesmos dados das matérias de 12 e 15 de dezembro).
- Apophis passa a cerca de 32 mil km da superfície da Terra em 13 de abril de 2029 (parágrafo 9; busca: páginas da ESA e da NASA).
- Arco-íris primário a cerca de 42° do ponto oposto ao Sol; definição de zona habitável (parágrafo 8).
- Assistência gravitacional como "estilingue", sem gasto de combustível (parágrafo 10).
- Visão humana de cerca de 400 a 700 nm; tamanho aparente da Lua cheia de cerca de 0,5° (parágrafo 12).
- Banda A do oxigênio perto de 760 nm (visível na Fig. 1b); oxigênio, ozônio e metano estudados há décadas como bioassinaturas (parágrafo 18).
- Temperatura média da Terra perto de 15 °C e pico de emissão por volta de 10 µm pela lei de Wien (parágrafo 19).
- Primeiros nomes de Henyey e Greenstein (Louis e Jesse) e tema do artigo de 1941 (parágrafo 21; o artigo cita a referência com iniciais).
- DSCOVR, da NOAA e da NASA, a 1,5 milhão de km; Galileo a caminho de Júpiter; EPOXI como missão estendida da Deep Impact (parágrafo 21).
- Leonardo da Vinci explicou a luz cinérea no início do século XVI (parágrafo 24).
- O meridiano de 160° leste cruza o oeste do Pacífico (parágrafo 27).
- NOAA-20 como satélite meteorológico americano de órbita polar; ERA5 como reanálise horária do Centro Europeu de Previsões Meteorológicas de Médio Prazo, distribuída pelo Copernicus (parágrafo 33; legenda fig04).
- Física do reflexo: a água reflete mais em incidência rasante e absorve fortemente no infravermelho (parágrafo 30).
- VPL sediado na Universidade de Washington e PSG mantido pelo Goddard (parágrafo 34; os endereços vpl.uw.edu e psg.gsfc.nasa.gov estão no próprio artigo, p. 6).
- Equinócio de outono boreal = primavera no hemisfério sul (parágrafo 36).
- Sagan e colegas, *Nature*, 1993, com dados da primeira passagem da Galileo, em dezembro de 1990 (parágrafo 37; não citado pelo artigo).
- Pálido Ponto Azul: Voyager 1, 14 de fevereiro de 1990, cerca de 6 bilhões de km, a Terra menor que um pixel (parágrafo 37; o texto da NASA confirma "Valentine's Day 1990").
- Deep Impact lançou um projétil contra o cometa Tempel 1 em 2005 (parágrafo 38).
- Levantamento decenal Astro2020, divulgado em 2021, com telescópio de cerca de 6 m para procurar sinais de vida em cerca de 25 planetas de zonas habitáveis (parágrafo 39; busca: apresentações da NASA e plano de tecnologia do HWO; a lista de referências do artigo dá a edição em livro de 2023).
- New Frontiers como programa de missões de porte médio (parágrafo 41).

Confiança média (inferência da redação, sinalizada no texto):

- "Um raciocínio físico simples, que o artigo não detalha": onde o vapor absorve com força, pouca luz chega à superfície e volta, e o oceano pesa pouco no sinal (parágrafo 28).
- Coincidência entre os percentuais de preenchimento e a razão entre a área do disco terrestre inteiro e a do campo, e as larguras do campo em km (parágrafo 16); conta refeita e confirmada na seção 5, mas o artigo não dá a fórmula.
- Analogias do tubo de papelão, da poeira num raio de sol, do vidro da janela e da "bola de papel fosco do mesmo tamanho" (parágrafos 15, 20, 22 e 30).

## 4. Pendências para o editor humano

1. Valores lidos em gráficos, não escritos no texto da fonte, apresentados como leitura da reportagem: refletância a 95° perto de 0,08 em 400 nm, quase zero entre 2.700 e 2.800 nm e cerca de 0,15 perto de 4.100 nm (parágrafo 19; Fig. 1b); pontos do OVIRS entre cerca de 0,05 e 0,08 e a curva lambertiana abaixo deles no fim da faixa (parágrafo 22; Fig. 2a); o PSG acima da medida entre 1.500 e 1.700 nm e acima de 2.200 nm, e o modelo de Roccetti um pouco abaixo na primeira faixa (parágrafo 35; Fig. 3c). Conferi as três leituras na imagem e elas estão razoáveis; a curva da Fig. 1b fica perto de zero numa faixa mais larga, de cerca de 2.500 a 2.900 nm.
2. Inconsistências da própria fonte (registradas, não resolvidas): a fase máxima é 115° no texto e na Extended Data Fig. 1, mas "116°" na legenda da Fig. 3a; o texto cita médias de rotação "for 91° and 106°", enquanto as observações são de 105° (a matéria diz "91° e 106° segundo o texto"); "n = 179" na legenda da Fig. 1 e "approximately 180" no texto; o eixo da Fig. 3b começa em 90, não em 91; o artigo diz que incluir o OVIRS "decreases" g para −0,30, número maior que −0,33 (a matéria escreve "passou a −0,30", sem verbo de sentido); as referências 25 e 29 têm o mesmo DOI; a referência 21 (calibração no infravermelho) parece trocada com a 22 (OVIRS e OCAMS em Bennu).
3. Estágio de publicação: artigo revisado por pares, publicado on-line em 16 de dezembro de 2026 (página da *Nature*: "Published: 16 December 2026", "Version of record: 16 December 2026"). A camada de texto do PDF traz "Published online: xx xx xxxx", e ainda não há volume nem paginação definitiva. Versão conferida: PDF de 8 páginas baixado em 18 de dezembro de 2026.
4. Licença e direitos: CC BY 4.0 e obra do governo dos EUA (p. 5). Os painéis d e e da Fig. 4 trazem dados de terceiros (NOAA-20/VIIRS e reanálise ERA5 do Copernicus) sem linha de crédito própria no artigo. Pela nota de licença, eles ficam sob a CC BY do artigo; a legenda cita a origem. Vale o editor decidir se acrescenta a menção usual do Copernicus.
5. Distância inicial: o comunicado e a NASA dão "about 10 million miles" (cerca de 16,1 milhões de km); o artigo dá "around 17 million kilometres" e 16.886.447 km. A matéria mostra os dois números e diz de onde vem cada um.
6. A data da passagem pela Terra não está no artigo nem no comunicado. Páginas da NASA (vistas só pelo resumo da busca) dão 23 de setembro de 2025, a cerca de 3.438 km. A matéria não dá a data, só evita sugerir 24 de setembro.
7. Contexto confirmado só por resumo de busca: Apophis a cerca de 32 mil km em 13 de abril de 2029 e os números do Astro2020 (6 m, cerca de 25 planetas). São fatos consolidados, mas as páginas não foram abertas.
8. Versões de falas e cargos: a fala de Simon sobre o campo de visão existe em duas versões, "small fraction" e "pleasantly surprised" no comunicado, "a percent" e "surprised" na NASA; a matéria usa a do comunicado, com essa atribuição. Robinson aparece como "associate professor" no comunicado e "planetary scientist" na NASA (a matéria segue o comunicado). DellaGiustina desenhou as observações "with co-authors" (comunicado) ou "with Mayorga" (NASA); a matéria segue o comunicado.
9. Inferências da redação a validar: o enquadramento em "três achados" (o resumo tem três resultados, mas a numeração é da reportagem); a explicação do vapor d'água (parágrafo 28); a frase de abertura "Era o Sol refletido na água" (o artigo diz "from ocean reflections"); a duração de 28 dias, que é o intervalo entre as datas (contando o primeiro e o último dia, são 29 dias de calendário).
10. Endereços não abertos: o Astrobiology.com não foi acessado nesta etapa (o site bloqueou a sessão; usado o texto salvo do post). O comunicado original no site da Universidade do Arizona e o relatório de revisão por pares (Peer Review File) não foram consultados.
11. Ordem das figuras: figuras.json está na ordem do PDF, mas no texto a Extended Data Fig. 1 (fig05) aparece antes da Fig. 1 (fig01), e a Extended Data Fig. 2 (fig06) antes da Fig. 3 (fig03), porque cada marcador acompanha o assunto. Se a montagem exigir a ordem do PDF também no texto, o editor decide.

## 5. Contas refeitas

- Horário: 17h28 UTC − 3 h = 14h28 em Brasília (UTC−3). Confere.
- Duração da campanha: de 21 de agosto a 31 de agosto são 10 dias, mais 18 de setembro = 28 dias de intervalo (29 dias de calendário contando os dois extremos). "Quatro semanas" = 28 dias. Confere.
- 21 → 26 de agosto = 5 dias ("cinco dias depois"). Confere.
- Milhas: 10.000.000 mi × 1,609344 km/mi = 16.093.440 km ≈ 16,1 milhões de km. Confere. No sentido inverso, 16.886.447 km ÷ 1,609344 = 10,49 milhões de milhas.
- Ângulo do campo: 4 mrad × (180/π) = 0,004 × 57,2958° = 0,229° ≈ 0,23°. A Lua cheia tem cerca de 0,5°, cuja metade é cerca de 0,25° > 0,23°: "menos da metade" confere.
- Distância em relação à Lua (média de 384.400 km): 16.886.447 ÷ 384.400 = 43,93 ("quase 44 vezes"); 2.783.182 ÷ 384.400 = 7,24 ("pouco mais de sete vezes"). Confere.
- Fração de preenchimento = (diâmetro angular da Terra ÷ 4 mrad)², com diâmetro médio de 12.742 km: 12.742 ÷ 16.886.447 = 0,7546 mrad → (0,7546/4)² = 3,56% (artigo: 3,6%); 12.742 ÷ 14.767.174 = 0,8629 mrad → 4,65% (4,6%); 12.742 ÷ 11.755.406 = 1,0839 mrad → 7,34% (7,3%); 12.742 ÷ 8.341.977 = 1,5275 mrad → 14,58% (14,6%); 12.742 ÷ 5.998.472 = 2,1242 mrad → 28,20% (28,2%); 12.742 ÷ 2.783.182 = 4,578 mrad > 4 mrad → a Terra transborda o campo. Confere.
- Largura do campo: 0,004 × 16.886.447 km = 67.546 km ≈ 67.500 km; 67.546 ÷ 12.742 = 5,30 diâmetros terrestres ("mais de cinco"); 0,004 × 2.783.182 km = 11.133 km ≈ 11.100 km, menor que os 12.742 km da Terra. Confere.
- Fração iluminada do disco, (1 + cos α)/2: 91° → 0,491; 95° → 0,456; 100° → 0,413; 105° → 0,371; 110° → 0,329; 115° → 0,289. Tudo abaixo de metade, portanto "sempre em crescente" confere; a 90°, metade ("quarto crescente") confere.
- Lei de Wien: 2.897,8 µm·K ÷ 288 K (15 °C) = 10,06 µm ≈ 10 µm, além dos 4,3 µm do OVIRS. Confere.
- Elementos espectrais do OVIRS: faixa de 4.300 − 400 = 3.900 nm; 3.900 ÷ 5 nm = 780 e 3.900 ÷ 2 nm = 1.950. Logo, não são "milhares de canais" (corrigido).
- Banda x da MapCam: (815 + 893) ÷ 2 = 854 nm ≈ "850 nm" do artigo ("centrada em 850 nanômetros"). Confere.
- "Não chegava a ocupar um vigésimo do campo": 1/20 = 5%; preenchimento de 3,6% (21 de agosto) e 4,6% (26 de agosto, data do espectro de 95° com as bandas de gases). Confere.
- "Dois anos exatos": de 24 de setembro de 2023 a 24 de setembro de 2025. Confere.
- Arco-íris: o arco primário fica a cerca de 42° do ponto antissolar, o que cai dentro da faixa de fases médias de 30° a 60° citada para o observatório. Confere.

## 6. Figuras

- fig01 (Fig. 1, p. 2): a legenda confere com o original e com a imagem (seis curvas de radiância de 91° a 115°, com a de 115° bem acima; refletância a 95° com ozônio, oxigênio, vapor d'água, gás carbônico, metano, óxido nitroso e faixa de emissão térmica). Acrescentado "cada curva a média de 179 espectros". Marcador depois do parágrafo 18 (bandas de absorção) e antes do 19 (emissão térmica e leitura do gráfico): posição correta.
- fig02 (Fig. 2, p. 2): curvas H–G (preta, faixa cinza de 1σ) e lambertiana (vermelha), pontos do OVIRS entre 91° e 116°, médias de rotação e o ponto aproximado perto de 3° conferidos. Corrigido o DSCOVR, que é satélite, e acrescentada a explicação das curvas contínua e tracejada do painel b. Marcador depois do parágrafo 22 (Henyey–Greenstein contra lambertiana) e antes do 23 (albedo aparente): correto.
- fig03 (Fig. 3, p. 3): painéis a, b (mapa de cores de 0,6 a 1,4, com tons quentes na fileira de 115° entre 1.500 e 1.750 nm e entre 2.050 e 2.300 nm) e c (OVIRS a 110° com VPL 3D, Roccetti e PSG) conferidos. Corrigido "a ordem se inverte" e acrescentadas as longitudes. Marcador depois do parágrafo 28 (mapa de cores): correto. O painel c é discutido mais adiante, nos parágrafos 34 e 35; mantive o marcador junto do assunto principal.
- fig04 (Fig. 4, p. 4): elipse e seta "Ocean glint" na PolyCam, composições da MapCam com setas, NOAA-20/VIIRS e ERA5 com o gelo em rosa conferidos. Legenda ajustada ao original (coluna total de gelo, fase baixa projetada na geometria da sonda, três minutos de intervalo da MapCam). Origem dos dados de terceiros citada na legenda e crédito do artigo mantido. Marcador depois do parágrafo 32 (PolyCam e MapCam) e antes do 33 (VIIRS e ERA5): correto.
- fig05 (Extended Data Fig. 1, p. 7): as seis datas, fases, distâncias e frações (3,6%; 4,6%; 7,3%; 14,6%; 28,2%; "overfilled") batem com a imagem e com o texto da matéria, assim como o círculo tracejado da incerteza de apontamento. Legenda sem alteração. Marcador depois do parágrafo 14 (preenchimento do campo): correto.
- fig06 (Extended Data Fig. 2, p. 8): Terra quase cheia na MapCam, coluna de círculos amarelos, dois círculos brancos de 4 mrad e Austrália embaixo à esquerda conferidos. Legenda sem alteração. Marcador depois do parágrafo 26 (ponto perto de 3° da calibração de 24 de setembro): correto.
- Créditos: as seis figuras têm "Crédito: Simon et al. (2026), Nature, DOI 10.1038/s41586-026-11395-6 · CC BY 4.0", como pede a ficha. Nenhuma legenda cita outra figura pelo número do artigo. A página on-line tem só as duas figuras de dados estendidos que estão no PDF.
