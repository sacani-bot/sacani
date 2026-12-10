# VERIFICAÇÃO — matéria 03 (formação de planetas em discos compactos de anãs M) · edição de 9 de dezembro de 2026

Checagem feita em 10 de dezembro de 2026 contra o PDF do artigo de Sanchez, van der Marel, Lambrechts e Mulders (arXiv:2612.07419v1, enviado em 4 de dezembro de 2026, manuscrito A&A aa61389-26, 16 páginas, 12 figuras e 1 tabela), o texto do post do Astrobiology.com de 9 de dezembro de 2026 e as doze imagens extraídas do PDF; tabelas, eixos e legendas foram conferidos nas páginas renderizadas do PDF. "p. N" indica a página N do PDF do arXiv.

## 1. Quanto foi conferido

- materia.md: cerca de 290 afirmações (números, unidades, intervalos, datas, nomes, afiliações, instrumentos, missões, relações de causa e efeito, 16 trechos entre aspas, comparações e contas da reportagem).
- figuras.json: cerca de 70 (doze legendas, textos alternativos, rótulos, páginas, legendas originais e créditos), com cada imagem aberta e comparada com a legenda original e com o que mostra.
- editorial.json: cerca de 45 (título, linha fina, chamada para redes, 30 tags, títulos, endereços e papéis das fontes).
- fonte.json: cerca de 20 (autoria, afiliações, veículo, estágio, identificadores, licença, número de páginas e de figuras, citação completa).
- Total aproximado: 425 afirmações.
- Saldo: 9 erros ou imprecisões corrigidos, 2 suavizações, 6 acréscimos de completude, nenhum contexto externo novo, 5 ajustes de metadados (quatro legendas e a estimativa de palavras). Três parágrafos que passaram de 160 palavras com os acréscimos foram divididos (de 44 para 46 parágrafos de texto).
- Validadores, depois das correções: `validar.py materia` APROVADO (5.880 palavras, 46 parágrafos, 12 figuras, 0 erro, 0 aviso); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO (12 figuras); `validar.py fonte` APROVADO. A estimativa de palavras de editorial.json foi regravada de 5674 para 5880.

## 2. Correções (como estava → como ficou)

Os números de parágrafo seguem a versão final (46 parágrafos de texto, sem contar os marcadores de figura).

### Erros e imprecisões

1. Parágrafo 3. Estava: "discos com menos de 30 massas terrestres em seixos [...] e com mais de 5 massas de Júpiter em gás reproduziram traços centrais". Ficou: "e com 5 a 10 massas de Júpiter em gás reproduziram". Motivo: o resumo diz "gas masses above 5 MJup" (p. 1), mas o disco de 5 massas de Júpiter está entre os cenários aprovados; as conclusões dizem "massive gas disks of 5–10 MJup" (p. 13).
2. Parágrafo 4. Estava: "abaixo de 0,08, o astro já não sustenta a fusão de hidrogênio e vira uma anã marrom". Ficou: "e é uma anã marrom". Motivo: o astro abaixo do limite nasce anã marrom; "vira" sugere transformação de uma estrela.
3. Parágrafo 8. Estava: "Quase 60% dos discos entre 8 e 30 au não exibem anéis nem lacunas". Ficou: "não exibem subestruturas visíveis, como anéis e lacunas". Motivo: a fonte fala em "no visible substructures" (p. 1), categoria que inclui também espirais e outras formas.
4. Parágrafo 14. Estava: "Dois arranjos testaram embriões mais espalhados, 32 até 5 au e 38 até 10 au, [...] separados por 10 a 15, 10 a 20 e 10 a 30 raios de Hill." Ficou: "[...]; nos três arranjos, os vizinhos ficam separados por 10 a 15, 10 a 20 e 10 a 30 raios de Hill, respectivamente." Motivo: a frase atribuía três espaçamentos a dois arranjos; os três valores são das três amostras, a de referência e as duas espalhadas (p. 3).
5. Parágrafo 20. Estava: "com frequência em cadeias ressonantes" e "corpos que chegam a 1,5 ou 2 massas terrestres". Ficou: "em cadeias ressonantes ou perto delas" e "corpos que chegam a algo entre 1,5 e 2 massas terrestres". Motivo: "often locked in or near resonant chains" e "Bodies that grow to between 1.5–2 M⊕" (p. 4–5).
6. Parágrafo 26. Estava: "Acumulam de nada a 15% da massa em gás [...], e por isso 'podem representar alvos interessantes [...]'". Ficou: "e os que chegam a frações tão altas de atmosfera 'podem representar alvos interessantes [...]'". Motivo: a citação suprimia a condição; o original é "planets reaching such high atmospheric mass fractions may represent interesting targets" (p. 7).
7. Parágrafo 31. Estava: "aliases, falsos períodos criados pelo espaçamento irregular das medições". Ficou: "falsos períodos que surgem do ritmo em que as medições são feitas". Motivo: os *aliases* nascem da cadência regular das observações (noites, estações), não de irregularidade; a fonte só cita o efeito (p. 8).
8. Parágrafo 36. Estava: "planetas com mais de 66 massas terrestres se formam exclusivamente além de 1 au". Ficou: "segundo o artigo, planetas com mais de 66 massas terrestres terminam exclusivamente além de 1 au". Motivo: a própria matéria (parágrafos 7 e 21) e o artigo (p. 2, p. 5) descrevem gigantes que crescem perto da estrela e depois migram para fora; o que fica além de 1 au é a posição final (p. 10).
9. Parágrafos 37 e 38 (antes um parágrafo só). Estava: "A compilação de 2014 dá uns 4 e a de 2025, uns 3, [...] e o valor simulado fica dentro das incertezas da primeira e acima do limite superior da segunda." Ficou: "A compilação de 2014 dá uns 4 e a estimativa de 2025, uns 3, segundo a leitura do gráfico." e "Para os autores, a simulação é compatível com a compilação de 2014 dentro das incertezas, embora a média simulada seja um pouco maior, e fica acima do limite superior da estimativa de 2025." Motivo: na Fig. 9 a média simulada (cerca de 0,07) fica acima da faixa cinzenta de Clanton e Gaudi (que vai até cerca de 0,063); o acordo é entre as faixas de incerteza, como diz o texto, "consistent [...] within the reported uncertainties, although the mean simulated occurrence rate is somewhat higher" (p. 10). Mignon et al. (2025) é estimativa do HARPS, não compilação (p. 10).

### Suavização

10. Parágrafo 9. Estava: "A teoria da acreção de seixos, proposta por Chris Ormel e Hubert Klahr em 2010". Ficou: "formulada em 2010 por Chris Ormel e Hubert Klahr, entre outros". Motivo: contexto externo; a ideia surgiu em trabalhos paralelos de 2010 (Johansen e Lacerda, além de Ormel e Klahr), e a autoria única era absoluta demais.
11. Parágrafo 40. Estava: "mostrou que a posição e a evolução dessa borda definem o período do planeta mais interno". Ficou: "têm papel-chave em definir o período do planeta mais interno". Motivo: "play a key role in setting" (p. 15).

### Completude

12. Parágrafo 21. Acrescentado ao fim: "embora devam enriquecer o envelope do gigante". Fonte: "they are expected to contribute to the enrichment of the planetary envelope" (p. 5).
13. Parágrafo 25. Acrescentado: "mas mesmo 6 massas terrestres de seixos geram massas variadas". Fonte: "even a relatively low initial pebble reservoir of 6 M⊕ within 30 au can produce a broad range of planetary masses" (p. 6).
14. Parágrafo 27. Estava: "tem 70% a 90% de rocha e média de 20% de água". Ficou: "tem 70% a 90% de rocha e 10% a 30% de água, média de 20%". Fonte: p. 7 e Fig. 5.
15. Parágrafo 34. Acrescentado: "A amostra do CARMENES nessa faixa de estrelas, de onze planetas, todos abaixo de 3 massas terrestres, era pequena demais para uma comparação desse tipo e ficou de fora." Fonte: p. 10. O parágrafo de origem passou de 160 palavras e foi dividido (parágrafos 33 e 34).
16. Parágrafo 38. Acrescentados: "só um pouco mais alto entre 1 e 5 au" (resultado com as 90 simulações) e "A diferença em relação à estimativa mais baixa, ponderam, pode indicar que são necessárias outras condições de ambiente ou outras eficiências de formação para reduzir a ocorrência de gigantes frios." Fonte: p. 10–11.
17. Parágrafos 41 e 42 (antes um parágrafo só). Acrescentados: "Ficam de fora ainda os torques de poeira e os térmicos, que devem pesar sobretudo em embriões de até meia massa terrestre, nas primeiras fases do crescimento." e "As integrações param nos 50 milhões de anos, e efeitos que agem ao longo de bilhões de anos, como as marés e as interações magnéticas entre estrela e planeta, ficam de fora, embora os autores não esperem grandes mudanças nas distâncias finais." Fonte: p. 12. O parágrafo foi dividido para não passar de 160 palavras.

### Contexto externo acrescentado

Nenhum.

### Metadados

18. figuras.json, fig01. Estava: "massas médias de poeira medidas em discos jovens das classes I, II e III". Ficou: "medidas em discos das classes I (tratada como limite superior), II e III". Motivo: a legenda original diz "interpreted here as upper limits" (p. 4), e discos de classe III não são "jovens" no sentido usual.
19. figuras.json, fig04. Estava: "Planetas de 1 a 3 massas terrestres lideram na maioria dos cenários." Ficou: "lideram, sozinhos ou empatados, em seis dos nove cenários." Motivo: na Fig. 4 eles empatam com as subterras em 15 massas terrestres de seixos e em embriões até 10 au, e perdem nos cenários de 30 massas terrestres de seixos, de 1% de gás e de embriões até 5 au (leitura do gráfico, p. 7).
20. figuras.json, fig07. Estava: "A mesma comparação da figura anterior, agora com a amostra reduzida". Ficou: "Média de planetas por estrela em três faixas de massa (0,5 a 3, 3 a 10 e 10 a 100 massas terrestres), agora com a amostra reduzida". Motivo: legenda autossuficiente, sem depender da ordem das figuras.
21. figuras.json, fig11. Estava: "os gigantes frios [...] aparecem isolados entre 1 e 5 unidades astronômicas". Ficou: "ficam por volta de 1 a 5 unidades astronômicas, em geral sem companheiros". Motivo: na Fig. A.2 um gigante tem uma superterra interna e outro leva uma subterra externa, e um deles aparece perto de 0,8 au (ver pendência 3).
22. editorial.json: "estimativa_palavras" de 5674 para 5880, o número do validador.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado, conferido pela redação):

- Anãs M são cerca de 70% das estrelas da Via Láctea (estimativas usuais de 70% a 75%) e vivem muito mais que o Sol (parágrafo 4).
- Limite de cerca de 0,08 massa solar para a fusão de hidrogênio; abaixo dele, anã marrom (parágrafo 4; a fonte usa 0,08 como piso das anãs M, p. 1).
- TRAPPIST-1: cerca de 0,09 massa solar, sete planetas do tamanho da Terra anunciados em 2017, o mais externo a cerca de 0,062 au, e cadeia ressonante (parágrafos 4 e 20).
- Unidade astronômica de 149,6 milhões de quilômetros; Proxima Centauri com cerca de 0,12 massa solar (parágrafo 4).
- Massas de Netuno (17,1), Saturno (95,2) e Júpiter (317,8) em massas terrestres (parágrafo 5).
- Laughlin, Bodenheimer e Adams (2004), "Core-Accretion Model Predicts Few Jovian-Mass Planets Orbiting Red Dwarfs": confirmado por busca, que devolveu o registro do arXiv (astro-ph/0407309) e o resumo com a explicação de disco pouco massivo e crescimento lento (parágrafo 6).
- ALMA com dezenas de antenas (66) no deserto do Atacama (parágrafo 8).
- Seixos de milímetros a centímetros e o vento contrário do gás que gira mais devagar que a órbita livre (parágrafo 9).
- Ormel e Klahr (2010) e Lambrechts e Johansen (2012) na origem da acreção de seixos: confirmado por busca (registros e descrições de terceiros), com a ressalva de autoria múltipla incorporada no texto (parágrafo 9).
- Parâmetro alfa de Shakura e Sunyaev (1973) (parágrafo 13).
- Linha de gelo perto de 2,7 au no Sistema Solar primitivo; Mercúrio a 0,387 au, Saturno a 9,5 au, Netuno a 30 au e Plutão a 39,5 au em média (parágrafos 1, 10 e 14).
- Raio de Hill, esteira em espiral e migração dos tipos I e II, explicados em linguagem geral (parágrafos 14 e 16).
- CARMENES instalado no telescópio de 3,5 metros do Observatório de Calar Alto, na Espanha; princípio da velocidade radial (parágrafo 28).
- Kepler lançado em 2009, K2 de 2014 a 2018, TESS lançado em 2018 (parágrafo 32).
- HARPS, do Observatório Europeu do Sul, no Chile; OGLE, polonês; MOA, do Japão e da Nova Zelândia; princípio da microlente gravitacional (parágrafo 36).
- Vale de raios entre 1,5 e 2 raios terrestres revelado pelo Kepler em estrelas como o Sol; definição do deserto de Netunos (parágrafo 35).
- Zona habitável a poucos centésimos de au numa estrela de 0,1 massa solar (parágrafo 44; ver conta na seção 5).

Confiança média:

- Telescópio Espacial Nancy Grace Roman lançado em 30 de agosto de 2026 e com primeiras imagens divulgadas em 7 de dezembro de 2026, ainda em comissionamento (parágrafo 45): vem da apuração do comunicado da NASA (RELEASE 26-101) feita para a edição de 7 de dezembro de 2026 do Space Today; não foi reaberto nesta checagem.

## 4. Pendências para o editor humano

1. Valores lidos em gráficos, e não escritos no texto da fonte, todos sinalizados na matéria como leitura da reportagem: curvas de massa de seixos que cruzam as médias das classes II e III em até três milhões de anos (parágrafo 11, Fig. 1); massas sólidas finais de 7 a 12, 9 a 14 e 5 a 9 massas terrestres (parágrafo 24, Fig. 3); planetas de massa terrestre em 9 de 10 simulações, netunos em 10 de 10 no disco de 1% de gás e nenhuma subterra com 30 massas terrestres de seixos (parágrafo 25, Fig. 4); cerca de 0,6 planeta por estrela nas duas curvas e 1,9 contra 0,7 (parágrafo 30, Fig. 7); metade contra um terço, 12% contra 32% (parágrafo 34, Fig. 8); 7, 4 e 3 gigantes por 100 estrelas (parágrafo 37, Fig. 9). Também são leituras as frases das legendas fig04 ("seis dos nove cenários"), fig10 (planetas laranja como os mais externos em todos os sistemas do disco mais leve) e fig11 ("em geral sem companheiros").
2. Inconsistência da fonte: o texto diz que a ocorrência simulada abaixo de 3 massas terrestres em 1 a 10 dias é "almost a factor of two higher" que a observada (p. 8), mas a Fig. 7 mostra cerca de 1,9 contra 0,72, razão de cerca de 2,6. A matéria dá a leitura do gráfico e não repete o "quase o dobro".
3. Inconsistência da fonte: "No giant planets form within 1 au in our simulations" (p. 10), mas a Fig. A.2 (painel de 6 massas terrestres de seixos, p. 16) e o painel inferior da Fig. 9 (p. 11) mostram um gigante simulado perto de 0,8 au, com período de cerca de 860 dias, na faixa de 100 a 1.000 dias em que a Fig. 9 dá ocorrência simulada zero. A matéria mantém a frase dos autores entre aspas e usa "por volta de 1 a 5 au".
4. Inconsistência da fonte: parâmetro αg do disco de 5 massas de Júpiter vale 5 × 10⁻³ na Tabela 1 (p. 4) e 5 × 10⁻⁴ no texto (p. 3). A matéria não dá os valores.
5. Inconsistência da fonte sobre o gás que reproduz as observações: "above 5 MJup" (resumo, p. 1), "5–10 MJup" (conclusões, p. 13) e "> 1 MJup [...] (set by αg < 10⁻³)" (discussão, p. 11). A matéria adota 5 a 10.
6. Inconsistência da fonte sobre o alcance dos gigantes comparados: "out to 5 au" (resumo e Fig. 9) e "at 1—10 au" (conclusões, p. 13). A matéria usa 5 au.
7. Inconsistência da fonte: o texto atribui sub-Saturnos ao cenário de embriões até 5 au (p. 6), mas a Fig. 4 e a Fig. A.3 mostram o sub-Saturno no cenário de 10 au. A matéria cita só os gigantes frios no cenário de 5 au.
8. Inconsistência da fonte: a discussão aponta excesso de planetas acima de 10 massas terrestres em 1 a 10 dias (p. 12), enquanto outras passagens falam em bom acordo com o CARMENES acima de 3 massas terrestres (p. 10 e 13). A matéria registra o excesso como afirmação da discussão.
9. Inconsistências menores da fonte, sem efeito no texto: a Fig. 5 usa 60 massas terrestres como divisa (o texto usa 66; a legenda fig05 avisa) e 97% a 99% de gás nos gigantes (o texto diz cerca de 98%); a Fig. 1 fala em médias e o texto em medianas, e a classe I aparece como "FGKM" na legenda e como Perseus no texto; percentis "16th and 86th" (p. 8), provavelmente 84; remissões internas à seção 3.3 que deveriam apontar a seção 4.
10. Estágio de publicação: aceito para publicação na Astronomy & Astrophysics (registro do arXiv e "Received 10 June 2026 / Accepted 1 December 2026" no PDF), ainda sem volume, páginas nem DOI da revista. A versão conferida é a v1 do arXiv, de 4 de dezembro de 2026 (cabeçalho do manuscrito datado de 7 de dezembro de 2026). Números e redação podem mudar na versão final da revista.
11. Licença e direitos: as figuras saem da versão do arXiv sob CC BY 4.0, com o crédito "Sanchez et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.07419 · CC BY 4.0". Se a versão da revista sair com outra licença, o crédito continua válido para as figuras do arXiv.
12. Inferências da redação, não ditas pela fonte: o disco "caberia dentro da órbita de Plutão" (raio abaixo de 40 au contra os 39,5 au médios de Plutão) e os planetas "mais perto dela do que Mercúrio está do Sol" (parágrafo 1); a leitura do termo "superterra" do título (parágrafo 18); "a poucos centésimos de au" para a zona habitável (parágrafo 44); o destino que "se decide cedo, por volta do primeiro milhão de anos" (parágrafo 46), síntese das escalas de tempo do artigo.
13. Contexto confirmado só por resumo de busca: Laughlin, Bodenheimer e Adams (2004) e Ormel e Klahr (2010) (seção 3). O artigo de 2004 não foi aberto na íntegra.
14. Datas do Roman: vêm da apuração da edição de 7 de dezembro de 2026; o comunicado da NASA não foi reaberto nesta checagem.
15. Citações: os 16 trechos entre aspas são traduções da reportagem para trechos escritos do artigo, não declarações à imprensa; todas foram localizadas no PDF.
16. Endereços: nenhum endereço novo foi baixado nesta checagem; nenhum foi recusado.

## 5. Contas refeitas

- Fluxo de referência: 1 ÷ (5 × 10⁻⁵ massa terrestre por ano) = 20.000 anos para juntar uma massa terrestre de seixos. Confere ("uma Terra de seixos a cada 20 mil anos", parágrafo 10).
- Maior estoque de seixos: 30 ÷ 317,8 = 0,094 massa de Júpiter. Confere ("cerca de um décimo").
- Raios de 39, 33, 32 e 30 au contra Netuno (30,1 au) e Plutão (39,5 au em média). Confere ("da órbita de Netuno à de Plutão").
- Gás do disco mais rico: 10% de 0,1 massa solar = 0,01 massa solar = 0,01 × 332.946 = 3.329 massas terrestres (ou 10 × 317,8 = 3.178, usando as 10 massas de Júpiter do texto). Confere ("mais de 3 mil"). Razão para os seixos: 3.178 ÷ 30 = 106. Confere ("cem vezes").
- Turbulência: 10⁻³ ÷ 10⁻⁴ = 10. Confere ("dez vezes menos").
- Massa da Lua: 0,0123 massa terrestre. Confere ("pouco mais de 1%").
- Linha de gelo a 0,3 au contra Mercúrio a 0,387 au. Confere ("mais perto dela que Mercúrio do Sol").
- Limite de migração para fora: q = 0,002 × 0,1 massa solar = 2 × 10⁻⁴ massa solar = 2 × 10⁻⁴ × 332.946 = 66,6 massas terrestres; 66,6 ÷ 95,2 = 0,70 de Saturno. Confere ("uns dois terços de Saturno").
- Borda interna: 0,02 × 149,6 milhões de km = 2,99 milhões de km; 2,99 milhões ÷ 384.400 km = 7,8 distâncias Terra-Lua. Confere ("cerca de 3 milhões de quilômetros", "quase oito vezes").
- Período a 0,02 au: P = √(a³ ÷ M) anos = √(8 × 10⁻⁶ ÷ 0,1) = 0,00894 ano = 3,27 dias. Confere ("cerca de três dias").
- 0,2 au ÷ 0,387 au = 0,52. Confere ("metade da distância entre Mercúrio e o Sol").
- Períodos dos gigantes: a 1 au, √(1 ÷ 0,1) = 3,16 anos; a 5 au, √(125 ÷ 0,1) = 35,4 anos. Confere ("de três a 35 anos").
- Faixa de 1.000 a 10.000 dias: 1.000 dias = 2,738 anos, a = (0,1 × 2,738²)^(1/3) = 0,91 au; 10.000 dias = 27,38 anos, a = (0,1 × 27,38²)^(1/3) = 4,22 au. Confere ("cerca de 0,9 a 4,2 au").
- Limites da Fig. 6: 1 dia → 0,0091 au; 10 dias → 0,042 au; 100 dias → 0,196 au. Conferem com a legenda original (0,01; 0,042; 0,2).
- Ruído fotométrico: 2.000 partes por milhão = 2.000 ÷ 1.000.000 = 0,2%. Confere.
- Probabilidade geométrica proporcional a R⋆ ÷ a: 0,2 ÷ 0,02 = 10. Confere ("dez vezes mais propenso").
- Embriões até 10 au contra Saturno a 9,5 au. Confere ("pouco além da órbita de Saturno").
- Contagem de simulações: 8 cenários × 10 = 80; mais 10 com 6 massas terrestres = 90; 9 cenários − 2 descartados = 7 cenários × 10 = 70 sistemas. Confere.
- Gigantes na amostra reduzida: 5 pontos pretos nas Figs. A.2 e A.3 fora dos cenários descartados (3 com 6 massas terrestres de seixos, 1 com 15, 1 com embriões até 5 au); 5 ÷ 70 = 0,071. Confere com o valor de cerca de 0,07 lido na Fig. 9.
- Amostra de trânsitos: 25 planetas; frações observadas de 16%, 32%, 32%, 12% e 8% correspondem a 4, 8, 8, 3 e 2 planetas. Consistente.
- Fig. 7: 1,9 ÷ 0,72 = 2,6 (ver pendência 2).
- Gigante perto de 0,82 au: P = √(0,82³ ÷ 0,1) anos = 2,35 anos ≈ 860 dias (ver pendência 3).
- Zona habitável: luminosidade de uma anã de 0,1 massa solar da ordem de 0,001 da solar; distância equivalente à da Terra ≈ √0,001 = 0,03 au. Confere ("a poucos centésimos de au").

## 6. Figuras

Cada imagem foi aberta e comparada com a legenda original do PDF e com o que mostra; todos os créditos seguem o formato da ficha ("Crédito: Sanchez et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.07419 · CC BY 4.0"), e nenhuma legenda cita outra figura pelo número do artigo.

- fig01 (Fig. 1, p. 4): legenda correta (seixos de 10 a 30 massas terrestres, salto na linha de gelo, médias de 33, 3,4 e 0,3 massas terrestres); ajustada a menção às classes (item 18). Marcador depois do parágrafo 11, que trata dos estoques de seixos e das classes de disco. Posição correta.
- fig02 (Fig. 2, p. 5): legenda correta (quatro sistemas, borda a 0,02 au, gigante que volta para fora). Marcador depois do parágrafo 19 (queda nos primeiros 300 mil anos), antes dos caminhos descritos nos parágrafos 20 e 21. Posição correta.
- fig03 (Fig. 3, p. 6): legenda correta; as faixas de 7 a 12, 9 a 14 e 5 a 9 massas terrestres e os tempos conferem com a leitura do parágrafo 24. Marcador depois do parágrafo 24. Posição correta.
- fig04 (Fig. 4, p. 7): cores e faixas corretas; ajustada a frase final (item 19). Marcador depois do parágrafo 25 (ocorrência nas simulações). Posição correta.
- fig05 (Fig. 5, p. 7): porcentagens conferem com a figura; a legenda registra a divisa de 60 massas terrestres do desenho. Marcador depois do parágrafo 27 (composição). Posição correta.
- fig06 (Fig. 6, p. 9): legenda correta (cenários de 30 massas terrestres de seixos e de 1% de gás contra o CARMENES). Marcador depois do parágrafo 29. Posição correta.
- fig07 (Fig. 7, p. 9): legenda correta quanto ao conteúdo; reescrita a abertura (item 20). Marcador depois do parágrafo 30. Posição correta.
- fig08 (Fig. 8, p. 10): legenda correta (25 planetas de TESS, Kepler e K2; cerca de 24 símbolos cheios visíveis, com sobreposição provável; linha de 66 massas terrestres). É a figura usada pelo Astrobiology.com. Marcador depois do parágrafo 34, antes do parágrafo 35, que comenta o mesmo gráfico. Posição correta.
- fig09 (Fig. 9, p. 11): legenda correta; "as simulações não formam gigantes com períodos abaixo de mil dias" vale para o painel de ocorrência (ver pendência 3 sobre o painel inferior). Marcador depois do parágrafo 38. Posição correta.
- fig10 (Fig. A.1, p. 15): legenda correta (30 sistemas, 10%, 5% e 1% da massa da estrela; no disco mais leve, os planetas de 10 a 30 massas terrestres são os mais externos nos dez sistemas). Marcador depois do parágrafo 23 (efeito da massa de gás). Posição correta.
- fig11 (Fig. A.2, p. 16): ajustada a frase sobre os gigantes (item 21). Marcador depois do parágrafo 39, que resume as arquiteturas desta figura. Posição correta.
- fig12 (Fig. A.3, p. 16): legenda correta (um único gigante no cenário de 5 au; predomínio de planetas pequenos com embriões até 10 au; o ponto roxo do texto alternativo está no painel de 10 au). Marcador depois do parágrafo 40 (embriões até 10 au e espaçamento). Posição correta.
