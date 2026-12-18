# VERIFICAÇÃO — matéria 04 (as cores do lago Magadi vistas pelo Landsat) · edição de 16 de dezembro de 2026

Checagem feita em 18 de dezembro de 2026 contra o texto integral de "Many Shades of Lake Magadi" (NASA Earth Observatory, Imagem do Dia de 15 de dezembro de 2026, com metadados, links e lista de referências), a postagem do Astrobiology.com de 16 de dezembro de 2026, as duas imagens originais em 2400 × 2400 pixels e as páginas complementares abertas na apuração (Puzzler de dezembro, páginas do Landsat 8, do Landsat 9 e do OLI, "The Allure of Searles Lake Salts", "A Network of Dried Lakes", "Jez like Mars", o artigo de Wood et al. 2016 e registros do PubMed); "p. 1" é a página única da NASA na web, e "§1" a "§4" são os quatro parágrafos do texto original; nas correções, "§N" da matéria é o parágrafo de texto número N, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 240 afirmações conferidas (números, unidades, datas, nomes, instituições, instrumentos, atribuições, relações de causa e efeito, leituras das imagens e as 12 citações diretas de fontes).
- figuras.json: 2 legendas, 2 créditos, 2 textos alternativos e os rótulos originais comparados com o texto alternativo publicado pela NASA e com as próprias imagens (cerca de 30 afirmações).
- editorial.json e fonte.json: título, linha fina, chamada, tags, fontes, autoria, veículo, datas, endereços e licença (cerca de 45 afirmações).
- Total aproximado: 315 afirmações.
- Saldo: 10 erros ou imprecisões corrigidos, 5 suavizações, 2 acréscimos de completude, 1 contexto externo acrescentado (a disputa de 2026 em torno da mineradora), 4 correções de metadados.
- As 12 citações diretas foram comparadas com o original em inglês; todas são traduções fiéis e mantêm as condições ("podem sustentar", "em parte porque", "provavelmente").
- Os arquivos de imagem entregues são idênticos, pixel a pixel, aos JPEG em alta resolução da NASA.
- Validadores, depois das correções: materia APROVADO (5.664 palavras, 45 parágrafos, 2 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO; fonte APROVADO. O campo estimativa_palavras de editorial.json foi regravado com 5.664.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §4. Estava: "republicou o texto da NASA na íntegra". Ficou: "reproduziu, palavra por palavra, o corpo do texto da NASA, sem a nota do editor nem a lista de referências". Motivo: a postagem do Astrobiology.com traz os quatro parágrafos do texto (quebrados em nove) e a linha de créditos, mas não a nota sobre o Puzzler nem as "References & Resources" que estão na p. 1.
2. §4. Estava: "A postagem entrou na categoria do site reservada a extremófilos e ambientes extremos". Ficou: "A postagem foi arquivada em dez categorias do site, entre elas a de extremófilos e ambientes extremos e a de estudos de análogos". Motivo: os metadados da postagem listam dez categorias, entre elas "Analog Studies" e "Extremeophiles and Extreme Environments" (grafia do site).
3. §8. Estava: "A alcalinidade se mede com o pH". Ficou: "O grau de acidez ou de basicidade da água se mede com o pH". Motivo: alcalinidade é outra grandeza, a capacidade da água de neutralizar ácido, expressa em concentração (é a que aparece no §31, "mais de 300 milimols por litro", de Wood et al.); o pH mede a acidez ou basicidade. Conceito consolidado de química.
4. §9. Estava: "Nuvens brancas, com suas sombras escuras, salpicam o leste e o sudeste da cena." Ficou: "salpicam a cena, sobretudo no leste e no sudeste." Motivo: na imagem de 19 de novembro também há nuvens no noroeste, no alto e na borda inferior da cena (conferido na imagem).
5. §21. Estava: "em nove bandas espectrais com resolução de 30 metros e uma banda pancromática, em preto e branco, com 15 metros". Ficou: "em nove bandas espectrais, oito delas com resolução de 30 metros e uma pancromática, em preto e branco, com 15 metros". Motivo: o OLI tem nove bandas no total, contando a pancromática (banda 8); a página do OLI diz "OLI incorporates nine spectral bands" e descreve a banda 8 pancromática, e a página do Landsat 8 dá 11 bandas ao satélite (as 9 do OLI e as 2 do TIRS). A frase de requisitos da mesma página do OLI ("nine spectral bands with 30-meter spatial resolution and one panchromatic band") é inconsistente com o resto (ver pendência 3).
6. §26 e §27 (antes, um parágrafo só). Estava: "A NASA não nomeia a empresa, que opera com o nome de Tata Chemicals Magadi, ligada ao grupo indiano Tata." Ficou: parágrafo novo que nomeia a Tata Chemicals Magadi (citada nos agradecimentos de Wood et al. 2016 pela assistência técnica) e informa que, segundo a imprensa do Quênia e da Índia, o governo queniano suspendeu as operações no fim de julho de 2026 e em setembro ordenou a saída da empresa, que a suspensão seguia em vigor no fim de outubro e que o texto da NASA descreve a dragagem no presente sem mencionar o conflito. Motivo: o presente "opera" estava desatualizado; títulos e resumos de várias reportagens de julho a outubro de 2026 registram a suspensão e a ordem de saída (ver pendência 1). O parágrafo antigo passou de 160 palavras com o acréscimo e foi dividido.
7. §34. Estava: "A equipe considera o resultado o maior desempenho metabólico já registrado num peixe." Ficou: "Na lagoa, a 33 °C, o consumo foi quatro vezes menor. Somando essas medidas às de laboratório, com peixes nadando a 25, 32 e 39 °C, a equipe concluiu que a população das fontes do sudoeste tem o maior desempenho metabólico já registrado num peixe." Motivo: no artigo, a conclusão se apoia no conjunto das medidas de campo e de laboratório ("Routine rates of O2 consumption measured on site, together with MO2 and swimming performance at 25, 32, and 39 °C in the laboratory, showed..."), não só no consumo de rotina de 87,7; a lagoa teve 22,2 micromols por grama por hora a 33 °C ("4-fold lower"). O parágrafo passou de 160 palavras e foi dividido em §34 e §35.
8. §36. Estava: "A espécie já consta da lista da União Internacional para a Conservação da Natureza (UICN) como ameaçada, na categoria vulnerável, e os autores a apontam como organismo-sentinela para os efeitos do aquecimento global." Ficou: "Quando o artigo saiu, a espécie constava da lista vermelha [...] na categoria vulnerável, e os autores apontaram a população das fontes do sudoeste como organismo-sentinela para estudar os efeitos das mudanças climáticas." Motivo: o artigo de 2016 cita a avaliação da UICN de 2006 ("Already classified by IUCN as 'threatened (vulnerable)'"), que pode ter mudado (ver pendência 2); e quem o artigo chama de sentinela é a população das fontes do sudoeste ("The SWHS tilapia represents a bellwether organism for global warming"; "a bellwether organism for studying the impacts of climate change").
9. §41. Estava: "o motor provável, segundo o grupo, é a maior solubilidade dos fosfatos de cálcio em soluções moderadamente alcalinas e ricas em carbonato." Ficou: "é que, em soluções moderadamente alcalinas e ricas em carbonato ou bicarbonato, os minerais de fosfato de cálcio se dissolvem mais que o carbonato de cálcio." Motivo: o resumo de Postberg et al. (2023) é comparativo: "the higher solubility of calcium phosphate minerals compared with calcium carbonate in moderately alkaline solutions rich in carbonate or bicarbonate ions".
10. §42. Estava: "A química de Salda difere da do Magadi, porque lá domina a hidromagnesita, um carbonato de magnésio hidratado." Ficou: "A mineralogia de Salda difere da do Magadi, porque as areias brancas da margem do lago turco são dominadas pela hidromagnesita, um carbonato de magnésio hidratado, e não por carbonatos de sódio como a trona." Motivo: "Jez like Mars" diz que a hidromagnesita domina as areias e cascalhos da margem branca ("The white shoreline around Lake Salda is comprised of sands and gravels that are dominated by hydromagnesite"), não o lago inteiro.

### Suavização

11. §28. Estava: "Os bandos crescem quando ela domina os micro-organismos fotossintetizantes da água." Ficou: "O tamanho dos bandos tende a acompanhar a abundância dela na água." Motivo: a relação vem de resumos de busca de artigos sobre os lagos de soda que a apuração não leu; a afirmação causal ficou mais forte que o respaldo.
12. §30. Estava: "O apelido tem origem conhecida. É o título de um artigo [...]". Ficou: "O apelido aparece no título de um artigo [...]". Motivo: a NASA atribui o apelido de forma vaga ("Described by some scientists as") e liga ao artigo de 2016 (p. 1, §4); não há como garantir que a expressão nasceu ali.
13. §40. Estava: "o fosfato pode se acumular até cerca de 0,1 molal [...] com entrada de rios e evaporação, e passar de 1 molal quando o lago seca sem reposição." Ficou: "o fosfato pode, em princípio, se acumular até cerca de 0,1 molal [...] num equilíbrio entre a entrada de riachos e a evaporação, e passar de 1 molal quando a água evapora sem reposição." Motivo: o resumo de Toner e Catling (2020) traz a condição "In principle" e fala em "steady-state conditions of evaporation and stream inflow" e em concentrações acima de 1 molal "during evaporation in the absence of inflows", não em lago seco.
14. §41. Estava: "O oceano sob o gelo da lua já era conhecido por conter íons de sódio, potássio, cloreto, bicarbonato e carbonato, com pH alcalino." Ficou: "Análises anteriores de grãos ricos em sal, feitas pelo mesmo instrumento, já tinham permitido inferir que o oceano [...] contém íons [...] e tem pH alcalino." Motivo: o resumo diz que a análise dos grãos "enabled inference of major solutes", ou seja, inferência, não conhecimento direto.
15. §43. Estava: "Elas registram [...] a resposta de comunidades microbianas a mudanças de água e sal em poucas semanas". Ficou: "Elas registram [...] como a cor de um lago habitado por micróbios muda com a água e o sal em poucas semanas". Motivo: o texto da NASA não diz o que aconteceu com os halófilos entre as duas datas (o próprio §24 da matéria registra isso); a mudança de cor de dezembro pode vir em boa parte do recuo da água e da exposição da crosta (p. 1, §3).

### Completude

16. §38. Acrescentado que a segunda parte da história sobre Searles e Bennu se chama "A Network of Dried Lakes" e que a NASA a inclui na lista de referências do texto sobre o Magadi. Motivo: p. 1, "References & Resources"; é o único elo explícito entre o texto do Magadi e a discussão de evaporitos em outros mundos.
17. §40. Acrescentado que, na natureza, o fosfato fica "em concentrações da ordem de milionésimos de mol por litro". Motivo: o resumo de Toner e Catling diz "phosphate is generally limited to micromolar levels in the environment", o que dá escala aos 0,1 molal e ao 1 molal citados em seguida.

### Contexto externo acrescentado

18. §27. A disputa de 2026 entre o governo do Quênia e a Tata Chemicals Magadi (suspensão no fim de julho, ordem de saída em setembro, suspensão em vigor no fim de outubro) e a menção à empresa nos agradecimentos de Wood et al. (2016). Confiança média para a disputa (vários veículos, mas só títulos e resumos de busca; ver pendência 1) e alta para os agradecimentos (texto do artigo aberto na apuração).

### Metadados

19. editorial.json, titulo. Estava: "[...] trocar o vermelho de micróbios do sal pelo branco da trona". Ficou: "[...] trocar o vermelho de micróbios do sal pelo rosa e branco da trona" (108 caracteres). Motivo: a NASA descreve o leito em 13 de dezembro como "light pink to white", e a imagem mostra grandes áreas rosa-salmão.
20. editorial.json, fontes. Acrescentada a entrada da cobertura da imprensa do Quênia e da Índia sobre a suspensão da Tata Chemicals Magadi, com a ressalva de que as páginas não foram abertas; no papel do artigo de Wood et al. (2016), acrescentada a menção aos agradecimentos.
21. editorial.json, estimativa_palavras. Estava: 5423. Ficou: 5664, o número do validador depois das correções.
22. figuras.json, fig01, alt. Estava: "nuvens brancas e suas sombras aparecem a leste". Ficou: "aparecem sobretudo a leste". Motivo: há nuvens também no noroeste e no alto da cena.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, confirmado em página primária lida na apuração:

- Landsat 8: lançamento em 11 de fevereiro de 2013, de Vandenberg, num Atlas V da United Launch Alliance, como Landsat Data Continuity Mission; órbita quase polar e heliossíncrona, inclinação de 98,2 graus, período de 99 minutos (cerca de 14,5 órbitas por dia), passagem pelo equador nominalmente às 10h12, hora local; revisita de 16 dias; primeira missão lançada depois da política de dados gratuitos e abertos de 2008; divisão de tarefas entre NASA e USGS; OLI construído pela Ball Aerospace em Boulder, no Colorado (página da missão Landsat 8 na NASA Science).
- Landsat 9: lançamento em 27 de setembro de 2021; satélite construído pela Northrop Grumman; ocupa a órbita do antigo Landsat 7; com o Landsat 8, observa o mesmo ponto a cada 8 dias; OLI com dados de 14 bits, contra 12 bits no Landsat 8, o que melhora a distinção entre superfícies muito claras e muito escuras; "mais de cinco décadas" de registro contínuo (página da missão Landsat 9).
- OLI: visível, infravermelho próximo e infravermelho de ondas curtas; pixels de 30 metros e banda pancromática de 15 metros; faixa de 185 km a 705 km de altitude; desenho "push-broom" com mais de 7.000 detectores por banda, no lugar dos espelhos de varredura; menos peças móveis, mais sensibilidade e confiabilidade; melhora de cerca de 25% na sensibilidade com os 14 bits (página do OLI).
- O Puzzler de dezembro: publicação em 8 de dezembro de 2026, regras, "bragging rights", resposta de 15 de dezembro e a frase "This Landsat 8 image shows Lake Magadi [...]" (página do Puzzler).
- Coordenadas de cerca de 1,9° S e 36,2° L: link "View this area in EO Explorer" da p. 1 (lat −1,911; lng 36,247).
- Categoria, etiquetas, autor e data da postagem do Astrobiology.com (metadados da página baixada).
- Todos os dados da tilápia-de-magadi nos §31 a §36: Wood et al. (2016), Scientific Reports 6, 26990, publicado em 3 de junho de 2016 (texto do artigo).
- Searles, Bennu, McCoy, Davila, Ceres, Encélado, Titã, cor natural e falsa cor com as bandas 7-2-1 do MODIS: "The Allure of Searles Lake Salts" (3 de fevereiro de 2025) e "A Network of Dried Lakes" (4 de fevereiro de 2025), ambos de Adam Voiland com imagens de Lauren Dauphin.
- Lago Salda, cratera Jezero de 45 km, fala de Brad Garczynski: "Jez like Mars" (30 de julho de 2020).
- Toner e Catling (2020), PNAS 117(2), 883–888, e Postberg et al. (2023), Nature 618, 489–493: resumos do PubMed.
- Natronococcus amylolyticus, descrita em 1995 a partir de uma linhagem isolada do lago Magadi; artigos de 2019 (bactérias) e 2020 (fungos) sobre micro-organismos haloalcalifílicos do lago: registros e resumos do PubMed (resumo conferido nesta checagem).
- Referências listadas pela NASA (Collins et al. 2025; Jones et al. 1977): só títulos, revistas e anos, como na p. 1.

Confiança alta, conhecimento consolidado (sem página lida nesta produção):

- Landsat 1 lançado como ERTS-1 em 23 de julho de 1972.
- Rift da África Oriental: separação das placas Somali e Núbia a poucos milímetros por ano, grábens e escarpas, rift Gregory no Quênia, lago Natron logo ao sul do Magadi, na Tanzânia.
- Lago sem saída, em que a água vai embora por evaporação e os sais ficam; água do mar com cerca de 35 gramas de sais por quilo; carbonatos e bicarbonatos como tampão e o nome "lagos de soda"; escala logarítmica do pH.
- Chuvas longas de março a maio e chuvas curtas (vuli) de outubro a dezembro no Quênia (o nome vuli e o período de outubro a dezembro estão também no endereço do mapa da ReliefWeb ligado pela NASA).
- Etimologia de halófilo; estratégias osmóticas dos halófilos; carotenoides, bacterioruberina e bacteriorrodopsina de arqueias halófilas, *Halobacterium salinarum*, *Dunaliella salina* e *Salinibacter ruber*; arqueias reconhecidas por Carl Woese e George Fox em 1977.
- Braço norte rosado do Grande Lago Salgado separado por aterro ferroviário; salinas da baía de San Francisco do verde ao vermelho.
- Fórmula da trona, Na₃(CO₃)(HCO₃)·2H₂O, sua calcinação em barrilha (Na₂CO₃) com liberação de água e gás carbônico, e usos da barrilha; Formação Green River, no Wyoming, como maior depósito de trona do mundo.
- Cor dos flamingos vinda de carotenoides da dieta; *Phoeniconaias minor*; lago Natron como principal local de reprodução do flamingo-pequeno na África Oriental.
- Cianobactérias e a fotossíntese que libera oxigênio; Grande Evento de Oxidação há cerca de 2,4 bilhões de anos.
- Pouso do Perseverance em Jezero em 18 de fevereiro de 2021; hidromagnesita como carbonato de magnésio hidratado.

Confiança média:

- Identificação do link de "pigmented compounds" (DOI 10.1007/0-306-48053-0_6) como capítulo do livro "Halophilic Microorganisms and their Environments", de Aharon Oren (Kluwer, 2002, série Cellular Origin, Life in Extreme Habitats and Astrobiology): o prefixo do DOI é o do livro, confirmado por busca na web; o título do capítulo não foi confirmado.
- Dieta do flamingo-pequeno baseada quase toda em *Arthrospira fusiformis* (também chamada *Limnospira fusiformis*), e bandos que acompanham a abundância dela: resumos de busca de artigos não lidos.
- Disputa de 2026 em torno da Tata Chemicals Magadi: títulos e resumos de busca de vários veículos (ver pendência 1).

## 4. Pendências para o editor humano

1. Tata Chemicals Magadi (§27): a suspensão das operações no fim de julho de 2026, a ordem de saída de setembro e a suspensão ainda em vigor no fim de outubro foram confirmadas só por títulos e resumos de busca (allAfrica, Business Today, The Standard, Nation, ABC News, Business Daily, Outlook Business e um comunicado da empresa); as páginas não foram abertas. A reportagem não achou notícia de retomada, mas o desfecho depois de outubro é desconhecido. Há uma possível inconsistência da fonte: o texto da NASA de 15 de dezembro diz que a trona "is now collected using dredging barges", no presente. Convém conferir a situação antes de publicar.
2. UICN (§36): o artigo de 2016 cita a avaliação de 2006 (vulnerável). Um resumo de busca da base FishBase, citando a Lista Vermelha da UICN, indica a espécie como "em perigo" (EN), em avaliação de 16 de junho de 2022. A matéria ficou no tempo do artigo; se o editor confirmar no site da UICN, pode acrescentar a classificação atual.
3. Bandas do OLI (§21): a página do OLI na NASA se contradiz (uma frase fala em nove bandas de 30 metros mais uma pancromática; o resto da página e a página do Landsat 8 dão nove bandas ao todo, contando a pancromática). A matéria segue a contagem de nove bandas no total, que é a correta segundo a própria NASA e o USGS.
4. Leituras das imagens feitas pela reportagem, sem respaldo nas legendas: faixas paralelas de norte a sul identificadas como falhas e escarpas (§5, §6); manchas acinzentadas e formas retangulares na margem leste compatíveis com a usina e os tanques (§26); trechos escuros na margem oeste e no sul e manchas avermelhadas arredondadas perto da margem leste em dezembro (§24); nuvens brancas e vegetação verde sugerindo tons próximos dos naturais (§18). Nenhum valor numérico foi lido em gráfico.
5. Inferências da redação: 24 dias equivalem a três ciclos de 8 dias da dupla Landsat (§20); a frase "Sustained in part by mineral-rich geothermal springs, trona [...]" é gramaticalmente ambígua, e a matéria a apresenta como leitura provável (§26); a página do Puzzler fala em "This Landsat 8 image", sem dizer de que data, e a matéria não afirma que é a de 19 de novembro (§45).
6. "O único vertebrado que vive no lago" (§30): os flamingos também são vertebrados; a matéria explica que eles vão ao lago para comer. Em Wood et al. (2016), as populações estudadas vivem em fontes termais e lagoas da margem, não na salmoura aberta.
7. Endereços que não abriram ou não foram abertos: o capítulo da Springer ligado em "pigmented compounds" (o link redireciona para um serviço de login recusado pelo proxy) e o serviço de metadados de DOI (api.crossref.org, recusado pelo proxy); astrobiology.com não foi aberto nesta produção (a postagem já estava baixada); não foram abertos os links da NASA para Nature Kenya, Saltwork Consultants, USGS (barrilha), Lobnitz, Instagram, ScienceDirect, ReliefWeb e EBSCO, nem os artigos de Collins et al. (2025) e Jones et al. (1977), usados só pelo título.
8. Licença e direitos das figuras: as duas imagens são do NASA Earth Observatory (Lauren Dauphin), com dados Landsat do USGS; as diretrizes de uso da NASA as tratam como não sujeitas a direitos autorais nos EUA, pedem a NASA como fonte e proíbem sugerir endosso. O crédito usado segue a ficha da edição.
9. Erros notados em páginas complementares da NASA, não reproduzidos na matéria: "The Allure of Searles Lake Salts" diz que a OSIRIS-REx tocou Bennu em setembro de 2020 (a coleta foi em 20 de outubro de 2020); a página do Landsat 8 diz "In 2013, Landsat 8 surpassed this 10-year milestone" (seria 2023).
10. Versão conferida: página da NASA publicada em 15 de dezembro de 2026 às 00h01 (horário de Nova York) e modificada às 09h12 do mesmo dia; Puzzler modificado em 15 de dezembro às 10h26; postagem do Astrobiology.com publicada em 16 de dezembro de 2026 às 18h18 (UTC). Atualizações posteriores dessas páginas não foram vistas.

## 5. Contas refeitas

- Intervalo entre as imagens: de 19 a 30 de novembro são 11 dias, mais 13 dias de dezembro, total de 24 dias (§1, §20). Correto.
- Ciclos da dupla Landsat: 24 ÷ 8 = 3. A sequência é coerente com a alternância na mesma faixa: Landsat 8 em 19/11, Landsat 9 em 27/11, Landsat 8 em 5/12, Landsat 9 em 13/12 (§20). Correto.
- Órbitas por dia: 1.440 minutos ÷ 99 minutos = 14,55, "umas 14,5" (§20). Correto.
- Área do pixel: 30 m × 30 m = 900 m²; campo de 105 m × 68 m = 7.140 m²; 900 ÷ 7.140 = 0,126, cerca de um oitavo (0,125) (§21). Correto.
- Níveis de brilho: 2¹² = 4.096 e 2¹⁴ = 16.384 (§23). Correto.
- Prédio de sal: 40 m ÷ 3 m por andar = 13,3, "uns 13 andares" (§25). Correto.
- 40 metros em pés: 40 ÷ 0,3048 = 131,2 pés; a NASA arredonda para 130 (§25, citação). Correto.
- 40 °C em Fahrenheit: 40 × 1,8 + 32 = 104 °F, como na NASA (não usado na matéria). Correto.
- pH 10 contra pH 7: 10^(10 − 7) = 10³ = 1.000 vezes menos íons de hidrogênio (§8). Correto.
- Coordenadas: latitude −1,911 → 1,9° S; longitude 36,247 → 36,2° L (§5). Correto.
- "Mais de meio século" de Landsat: 2026 − 1972 = 54 anos (§19). Correto.
- "Três anos depois": 2023 − 2020 = 3 (§41). Correto.
- Margem térmica da população das fontes do sudoeste: CTmax de 45,6 °C − máxima diária de 43 °C = 2,6 °C, "menos de 3 °C" (§36). Correto.
- Consumo de oxigênio, peixe contra camundongo-pigmeu: 87,7 − 87,1 = 0,6, diferença de 0,7%, "praticamente o mesmo" (o artigo diz "identical") (§34). Correto.
- Consumo nas fontes contra a lagoa: 87,7 ÷ 22,2 = 3,95, "quatro vezes menor" na lagoa (§34, acréscimo). Correto.
- Escala do fosfato: 0,1 molal contra micromolar (10⁻⁶ mol por litro) dá um fator da ordem de 10⁵ em água diluída; a matéria não escreve a razão, só as duas grandezas (§40).
- Agulhas de trona de Bennu: menos de 1 micrômetro de largura contra cerca de 100 micrômetros de um fio de cabelo (comparação da própria NASA em "The Allure of Searles Lake Salts") (§38). Correto.

## 6. Figuras

- fig01 (imagens/fig01.png, 2400 × 2400): idêntica, pixel a pixel, ao arquivo lakemagadi_oli_20261119_lrg.jpg da NASA. A legenda confere com o texto alternativo publicado ("Much of the water in a V-shaped lake appears bright red. Linear structures divide the northern parts of the lake into segments that appear dark blue, pink, or bright green.") e com o §2 do texto (OLI do Landsat 8, estação curta de chuvas, vermelho ligado à salinidade certa para halófilos). Não cita outra figura por número. Crédito conforme a ficha ("NASA Earth Observatory/Lauren Dauphin, com dados Landsat do USGS (2026) · domínio público"). Texto alternativo corrigido para "nuvens [...] sobretudo a leste" (item 22). Marcador depois do §9, que descreve a cena de 19 de novembro: posição correta.
- fig02 (imagens/fig02.png, 2400 × 2400): idêntica, pixel a pixel, ao arquivo lakemagadi_oli2_20261213_lrg.jpg da NASA. A legenda confere com o texto alternativo ("Portions of the lakebed of a V-shaped lake appear light pink to white, while segments along the edges are shades of green.") e com o §3 do texto (mais seco, crosta de até 40 metros, sobretudo trona, refinada em barrilha). O nome OLI-2 é o que a NASA usa em outras páginas e na etiqueta da própria p. 1; o texto corrido diz só OLI, ressalva que a matéria faz no §23. Crédito conforme a ficha. Marcador depois do §24, que descreve a cena de 13 de dezembro: posição correta.
- Não usados, por instrução da ficha: o mapa de localização (300 × 150 pixels) e a imagem de destaque do Astrobiology.com; nenhuma imagem gerada por inteligência artificial.
