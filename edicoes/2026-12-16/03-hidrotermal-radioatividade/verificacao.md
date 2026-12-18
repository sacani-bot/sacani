# VERIFICAÇÃO — matéria 03 (sistemas hidrotermais aquecidos pela radioatividade) · edição de 16 de dezembro de 2026

Checagem feita em 18 de dezembro de 2026 contra a coluna "Hydrothermal systems heated by…radioactivity?" (Stanley Mordensky, Yellowstone Caldera Chronicles, USGS, 14 de dezembro de 2026), a cópia republicada pelo Astrobiology.com (16 de dezembro de 2026), as duas imagens originais do USGS e as páginas complementares do dossiê; "p. 1" é a página única da coluna no site do USGS (§ indica o parágrafo da coluna, de 1 a 7, contado a partir do texto que começa em "In 1862"; "lide" é o resumo de abertura), e as demais fontes aparecem pela sigla do dossiê ([R] rádio em Yellowstone, 2024; [H] fonte de calor, 2018; [P] idade do ponto quente, 2021; [E] magma sob Yellowstone, 2025; [B] EarthWord batólito, 2015; [Y] página do observatório; [O] Ojha et al., Nature Communications, 2021; [N] blog da NASA sobre a Mars Odyssey, 8 de dezembro de 2026; [K] KamLAND, Nature Geoscience, 2011). Na matéria, "§N" é o N-ésimo parágrafo de texto de materia.md, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 205 afirmações checáveis (números, unidades, datas, nomes, instituições, atribuições, relações de causa, citações e comparações), nos 45 parágrafos.
- figuras.json: 16 itens (duas legendas, dois textos alternativos, dois créditos, rótulos, arquivos e posições dos marcadores), com as duas imagens abertas e comparadas.
- editorial.json: 12 itens (título, linha fina, chamada para redes, tags e lista de fontes).
- fonte.json: 10 itens (título, autoria, veículo, datas, endereços, licença e citação).
- Total aproximado: 243 afirmações.
- Saldo: 11 erros ou imprecisões corrigidos, 4 suavizações, 2 acréscimos de completude, 2 trechos de contexto externo acrescentados (um deles como parágrafo novo, o §19) e 2 ajustes de metadados. Nenhum erro encontrado em figuras.json e fonte.json.
- Validadores, depois das correções: `materia` APROVADO (5.760 palavras, 45 parágrafos, 2 figuras no texto, 0 erro, 0 aviso); `editorial` APROVADO; `figuras` APROVADO (2 figuras); `fonte` APROVADO. A estimativa de palavras de editorial.json foi regravada com o número do validador (5.760).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §30. Estava: "O elemento havia sido isolado poucos anos antes por Marie Curie, que em 1898, com Pierre Curie, processou uma grande quantidade de pechblenda, minério rico em urânio, e chegou a um elemento 300 vezes mais radioativo que o urânio." Ficou: "O elemento havia sido descoberto poucos anos antes, em 1898, por Marie e Pierre Curie, que reuniram uma grande quantidade de pechblenda, minério rico em urânio. Depois de árduas separações químicas, Marie Curie isolou o rádio, que, grama por grama, é milhões de vezes mais radioativo que o urânio." Motivo: o número "300 vezes" vem da coluna de 2024 ([R], 2º parágrafo), mas não corresponde à atividade do elemento: 1 grama de rádio-226 tem atividade de 1 curie (definição da unidade), e 1 grama de urânio-238 tem cerca de 3,4 × 10⁻⁷ curie, razão de cerca de 3 milhões (conta na seção 5; conferido por busca). Também foi desfeita a ordem trocada: em 1898 o casal obteve a pechblenda e anunciou o novo elemento; o isolamento veio depois.
2. §15. Estava: "a sonda InSight, da NASA, registrou tremores no planeta vermelho entre 2018 e 2022." Ficou: "a sonda InSight, da NASA, que operou na superfície do planeta vermelho de 2018 a 2022, registrou ali tremores a partir de 2019." Motivo: a InSight pousou em novembro de 2018, mas o primeiro tremor provável foi registrado em 6 de abril de 2019 (contexto externo, conferido por busca em páginas da NASA e do JPL).
3. §10. Estava: "fica em torno de 160 watts por metro quadrado, perto de 2 mil vezes mais." Ficou: "de 1.700 a 1.900 vezes mais." Motivo: refeita a conta, 160 dividido por 0,084 a 0,096 watt por metro quadrado dá de 1.667 a 1.905 (seção 5); "perto de 2 mil" exagerava o extremo inferior.
4. §26. Estava: "Em outras partes do Intermountain West, longe da caldeira, a geologia favorece…" Ficou: "fora da área de Yellowstone". Motivo: "longe da caldeira" não está na fonte e colide com o fecho da coluna, que diz que os sistemas radiogênicos ficam "right nearby in Idaho" (p. 1, § 5 e § 7).
5. §25. Estava: "de 'bathos', profundo". Ficou: "de 'bathos', profundidade". Motivo: em grego, bathos é o substantivo (profundidade); o adjetivo "profundo" é bathys. O verbete do USGS ([B]) diz apenas que "bath-" vem do grego para "deep".
6. §1. Estava: "mais de 511 mil metros quadrados". Ficou: "mais de 510 mil metros quadrados". Motivo: 5,5 milhões de pés quadrados são 510.967 m² (p. 1, § 5; seção 5); como a coluna diz "over 5.5 million", "mais de 511 mil" passava do valor convertido. Em §32, que diz "cerca de 511 mil", a conversão está correta e foi mantida.
7. §12. Estava: "Em ambos os casos, as partículas emitidas se chocam com os átomos da rocha vizinha". Ficou: "as partículas com carga elétrica emitidas". Motivo: no decaimento beta também sai um antineutrino, que atravessa a rocha sem depositar energia, como a própria matéria explica no §14; a frase anterior contradizia esse parágrafo.
8. §14. Estava: "O potássio-40, cujos antineutrinos escapam à detecção". Ficou: "cujos antineutrinos ficam abaixo do limite de detecção desses aparelhos". Motivo: fidelidade ao resumo de [K] ("below the limits of detection in our experiments"); não é uma impossibilidade geral de detecção.
9. §45. Estava: "mantém vivas, há 300 milhões de anos, as fontes de Paralana". Ficou: "mantém ativo, há cerca de 300 milhões de anos, o sistema que ainda hoje alimenta as fontes de Paralana". Motivo: [O] diz que a atividade hidrotermal do sistema Mt. Gee–Mt. Painter dura cerca de 300 milhões de anos e "persiste até hoje" nas fontes de Paralana; a idade é do sistema, não das fontes atuais.
10. §37. Estava: "pouco menos que dois chuveiros elétricos ligados juntos". Ficou: "pouco menos que dois chuveiros elétricos de 5.500 watts ligados juntos". Motivo: chuveiros vão de cerca de 5.500 a 7.500 watts; a comparação só vale com a potência menor (seção 5).
11. §36. Estava: "A publicação o descreve como um sistema paleozoico". Ficou: "O artigo da Nature Communications o descreve". Motivo: o parágrafo anterior fala da coluna e do artigo; "a publicação" deixava ambíguo de quem é a descrição, que é de [O].

### Suavização

12. §14. Estava: "tem confirmação independente". Ficou: "tem respaldo independente". Motivo: a estimativa de [K] para urânio e tório tem margem de erro larga (cerca de 20 terawatts, com incerteza de quase 9 terawatts para mais ou para menos); o resumo diz "indicate", não "confirm".
13. §45. Estava: "Kelvin errou por desconhecer a radioatividade". Ficou: "Kelvin errou, entre outros motivos, por desconhecer a radioatividade". Motivo: a historiografia da geofísica atribui o erro também à premissa de uma Terra rígida que só perde calor por condução (crítica de John Perry, 1895; ver item 18).
14. §35. Estava: "estima que sistemas assim podem durar de 100 milhões a 1 bilhão de anos". Ficou: "afirma que, dependendo da concentração dos elementos radioativos, sistemas assim podem durar…". Motivo: a frase de [O] traz a condição "depending on their concentration", que tinha sido suprimida; e o artigo afirma o dado citando trabalho anterior, sem estimá-lo.
15. §18. Estava: "Só uma fração mínima escapa por outras vias. Segundo a coluna, apenas cerca de 1%…" Ficou: "Só uma fração mínima escapa por outras vias, segundo a coluna: apenas cerca de 1%…". Motivo: a primeira frase afirmava como fato da reportagem um número que é da coluna e que diverge da literatura (item 19).

### Completude

16. §2. Acrescentado ao fim: "o dos sistemas de circulação rasa aquecidos pelo calor natural do decaimento radioativo." Motivo: o lide da coluna (p. 1) define o terceiro tipo como "shallowly circulating systems warmed by natural heat produced through radioactive decay"; o detalhe da circulação rasa não aparecia na matéria.
17. §43. Estava: "Ela se limita a dizer que o calor que sustenta o planeta há bilhões de anos é o mesmo que, 'no fundo, torna a vida possível'." Ficou: "Ela fecha dizendo que esses circuitos de água quente são uma demonstração excepcional da natureza complexa dos sistemas da Terra, inclusive do calor que sustenta o planeta há bilhões de anos e que, 'no fundo, torna a vida possível'." Motivo: a frase final da coluna (p. 1, § 7) estava incompleta.

### Contexto externo acrescentado

18. §7. Acrescentado: "Não era a única peça ausente. Em 1895, o engenheiro John Perry, que tinha sido assistente de Kelvin, argumentou na revista Nature que um interior capaz de levar calor por convecção, e não só por condução, também permitiria uma Terra bem mais velha." Motivo: o texto apresentava a radioatividade como explicação única do erro de Kelvin; a crítica de Perry é registrada por England, Molnar e Richter (GSA Today 17(1), 2007, DOI 10.1130/GSAT01701A.1, que resolve para o PDF da revista) e liga a história à convecção do manto, tema da própria coluna (p. 1, § 3). Conferido por busca.
19. §19 (parágrafo novo, depois do §18). Acrescentado: ressalva ao 1% da coluna, com a estimativa de Carol e Seth Stein (Journal of Geophysical Research 99(B2), 3081–3095, 1994, DOI 10.1029/93JB02222) de cerca de 11 terawatts retirados pela circulação hidrotermal na crosta oceânica jovem, um terço do calor oceânico e perto de um quarto do total, tratados pelos autores como limite superior, e a observação de que esse calor é o mesmo que a convecção do manto leva às placas novas. Motivo: a coluna (p. 1, § 3) diz que só cerca de 1% do calor se perde por "hydrothermal circulation or volcanism"; sem ressalva, a matéria repetia um número que diverge muito da estimativa clássica para a crosta oceânica. O argumento central da coluna (a convecção domina) foi preservado.

### Metadados

20. editorial.json: estimativa_palavras de 5.495 para 5.760 (número do validador).
21. editorial.json: acrescentadas à lista de fontes as duas referências usadas nos itens 18 e 19 (Stein e Stein, 1994; England, Molnar e Richter, 2007), com o papel de cada uma.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, conferido em página aberta nesta produção:
- Observatório como consórcio de nove agências estaduais e federais, com braço do USGS responsável pelo Intermountain West ([Y]); liderança do USGS informada pela ficha da coordenação.
- Afiliação de Mordensky ao Centro de Ciências de Geologia, Minerais, Energia e Geofísica do USGS (rodapé da p. 1).
- Caldeira de 631 mil anos, placa norte-americana a cerca de 2,5 cm por ano para sudoeste, plumas a quase 3.000 km de profundidade ([H]).
- Trilha do ponto quente desde o sistema de McDermitt (17 milhões de anos, norte de Nevada e sul do Oregon), "antigas Yellowstones", terreno Siletzia (50 a 55 milhões de anos), ideia antiga de início há 17 milhões de anos, autoria de Michael Poland e Vic Camp ([P]).
- Magnetotelúrica, dados de 2017 e 2021, quatro reservatórios de magma riolítico entre cerca de 4 e 11 km, papa de cristais insuficiente para erupção, publicação na Nature, autoria de Ninfa Bennington ([E]).
- Definição de batólito, área mínima de 100 km², profundidade desconhecida, feldspato e quartzo, Half Dome no Batólito de Sierra Nevada ([B]).
- Schlundt (Universidade do Missouri, recrutado pelo USGS, viagens de 1906 a 1908), Sturchio (Universidade de Delaware, 1993, radônio, concentrações de 5 a mais de 50 vezes acima do real), Curie e pechblenda em 1898, meias-vidas dos quatro isótopos do rádio, tempos de subida dos fluidos (centenas a milhares de anos nas feições de cloreto neutro; dezenas de anos em Mud Volcano), autoria de Andrew Miller e Ken Sims ([R]).
- Dados de [O]: título, data (19 de março de 2021), autores e instituições (conferidos nos metadados da página), 100 milhões a 1 bilhão de anos, Mt. Gee–Mt. Painter (norte da região de Flinders, Austrália Meridional; granitos do Mesoproterozoico com 2 a 3 vezes mais urânio e tório; 9,9 microwatts por metro cúbico; cerca de 85 miliwatts por metro quadrado, mais de 70 da crosta e 10 a 15 do manto; Paralana a mais de 65 °C), Eridania (mar coberto de gelo com mais de 1 milhão de km², cerca de três vezes o Cáspio; mais de 400 m de argila; maior abundância de tório e potássio entre os terrenos noachianos; mapas do espectrômetro de raios gama da Mars Odyssey), radiólise e H₂, Terra primitiva, Noachiano de 4,1 a 3,7 bilhões de anos.
- Fim da missão Mars Odyssey: anúncio de 8 de dezembro de 2026, roda de reação com falha no início de novembro, duas rodas funcionando quando são necessárias três, hidrazina no fim, comando de encerramento em 7 de dezembro ([N]).
- KamLAND e Borexino, fluxo total de 44,2 ± 1,0 TW, potássio-40 com cerca de 4 TW, "cerca de metade" do calor vindo do decaimento ([K], resumo na página da Nature Geoscience).

Confiança alta, conhecimento consolidado (conferido por busca quando marcado):
- Becquerel (1896); Pierre Curie e Albert Laborde (1903, calor do rádio); Kelvin como William Thomson.
- Meias-vidas: urânio-238 (cerca de 4,5 bilhões de anos), urânio-235 (cerca de 700 milhões), tório-232 (cerca de 14 bilhões), potássio-40 (cerca de 1,25 bilhão), rádio-226 (cerca de 1.600 anos).
- Decaimentos alfa e beta; antineutrinos; elementos incompatíveis; definição de granito; crosta oceânica basáltica mais pobre em urânio, tório e potássio.
- Espessura usual da crosta (5 a 10 km na oceânica, 30 a 70 km na continental); superfície da Terra de cerca de 510 milhões de km²; raio de Marte de cerca de 3.390 km; núcleo com cerca de um terço da massa da Terra.
- Gradiente geotérmico típico de 25 a 30 °C por km na crosta continental.
- Itaipu com 14.000 MW instalados; zona de subducção da placa de Nazca sob os Andes.
- Luz solar absorvida pela superfície de cerca de 160 W/m² na média global (busca: NASA Earth Observatory, cerca de 48% de 340 W/m², e balanço da Universidade de Wisconsin, 157 W/m²).
- InSight: operação de 2018 a 2022, primeiro tremor em 6 de abril de 2019 (busca, NASA e JPL).
- Atividade do rádio milhões de vezes maior que a do urânio por grama (busca e conta da seção 5).
- Crítica de John Perry a Kelvin em 1895 (busca; GSA Today, 2007).
- Estimativa de Stein e Stein (1994) para o fluxo hidrotermal oceânico (busca; resumo).

Confiança média (inferência da redação ou valor aproximado, mantido por ser plausível e não alterar dado da fonte):
- Madrugadas de inverno abaixo de zero em Boise; água "bombeada de poços"; imagem da água a 67 °C como café que esfriou um pouco.
- Comparação do movimento da placa com o crescimento das unhas (unhas crescem cerca de 3 mm por mês, perto de 3,6 cm por ano; "mais ou menos" o mesmo ritmo).
- Primeiros dinossauros no Triássico, dezenas de milhões de anos depois de 300 milhões de anos atrás (cerca de 230 a 240 milhões de anos).
- Fim do Mesoproterozoico há cerca de 1 bilhão de anos.
- Origem do calor primordial em colisões e no afundamento do ferro.
- Medidas usadas nas comparações: campo de futebol de 105 m por 68 m, piscina olímpica de 2,5 milhões de litros, lâmpada de LED de 9 W, chuveiro de 5.500 W.
- Gêiseres de Yellowstone que entram em erupção várias vezes por dia (vale para alguns, como o Old Faithful).

## 4. Pendências para o editor humano

1. Créditos das imagens: as páginas de mídia do USGS com o crédito individual das duas figuras responderam 403 (informação da coordenação); o domínio público vem da política do USGS para material do órgão. Crédito individual não confirmado.
2. Valor lido em gráfico: "mais de 300 quilômetros de norte a sul" para a área azul do Batólito de Idaho (§27) é leitura da reportagem na escala do mapa. Refeita nesta checagem: cerca de 390 km para toda a área azul contínua e cerca de 310 km só para o corpo central (seção 5). Está apresentada no texto como leitura da reportagem.
3. Contexto confirmado só por resumo de busca: a crítica de Perry (§7) e a estimativa de Stein e Stein (§19). Os DOIs resolvem, mas os textos completos não foram lidos. Se o editor preferir não discutir o 1% da coluna, o §19 pode sair inteiro sem quebrar a sequência (a matéria continua acima de 4.000 palavras).
4. Valor de [K]: o número de urânio e tório (cerca de 20 TW) aparece na página da Nature Geoscience como fórmula que não foi lida no arquivo baixado; o valor vem do resumo de busca do dossiê e do conhecimento consolidado (20,0 TW, com incerteza de cerca de 9 TW). O fluxo total de 44,2 ± 1,0 TW e os 4 TW do potássio-40 foram lidos no resumo.
5. Inconsistências da fonte e de páginas do próprio USGS: (a) erro de digitação na coluna (p. 1, § 4), "that those depths" por "at those depths", traduzido pelo sentido ("naquelas profundidades", §24); (b) "dois terços do volume" (p. 1, § 3) é, na verdade, a fração da massa; tratado no §16; (c) 3,5 km para o corpo magmático (p. 1, § 3) contra 4 a 11 km para os reservatórios de [E]; tratado no §22; (d) "300 vezes" de [R] para o rádio, corrigido (item 1 da seção 2); (e) trilha do ponto quente com caldeira mais antiga de 16 milhões de anos em [H] e sistema de McDermitt com 17 milhões em [P]; a matéria usa [P]; (f) o 1% da coluna diverge da estimativa clássica para a circulação hidrotermal oceânica (item 19).
6. Boise: o artigo do Geothermal Resources Council linkado pela coluna não abriu (host recusado pela rede da sessão). Os números de área, vazão e temperatura e a atribuição do calor ao batólito são da coluna; não se sabe que fração do calor do sistema é radiogênica nem se os números incluem todos os sistemas geotérmicos da cidade.
7. Estágio de publicação: não há artigo científico. A coluna é texto de divulgação de 14 de dezembro de 2026; o site do USGS pode ser editado depois. Versão conferida: a página baixada pela coordenação e relida nesta checagem em 18 de dezembro de 2026; a cópia do Astrobiology.com foi conferida pelo arquivo baixado (o site bloqueou a sessão por excesso de pedidos e não foi aberto).
8. Inferências da redação que o editor pode querer rever: "Esse calor não sai de uma câmara de magma" (§1, dedução a partir da coluna); "Os dois terços correspondem à fração da massa" (§16, a coluna não diz o que quis dizer); "Testar a hipótese exigiria dados bem mais detalhados…" (§44); comparações do cotidiano listadas na seção 3.
9. Cargo de Michael Poland: a matéria diz que ele era cientista-chefe do observatório "na época" (2021); a situação atual não foi conferida.
10. Liderança do USGS no consórcio: a página [Y] fala em "consortium of nine state and federal agencies" e em "USGS arm"; "liderado pelo USGS" vem da ficha da coordenação.
11. Licença: texto e imagens do USGS em domínio público; [O] é CC BY 4.0, mas nenhuma figura dele foi usada.

## 5. Contas refeitas

- Kelvin contra a idade da Terra: 4.540 ÷ 400 = 11,35 ("mais de 11 vezes"); 4.540 ÷ 20 = 227 (§6). Confere.
- Relógio de 24 horas: 20 ÷ 4.540 × 1.440 minutos = 6,34 minutos ("pouco mais de seis minutos") (§6). Confere.
- Fluxo de calor contra consumo humano: 43 ÷ 20 = 2,15; 49 ÷ 18 = 2,72; pontos médios 46 ÷ 19 = 2,42 (§9). Confere.
- Itaipu: 1 TW = 1.000.000 MW; 1.000.000 ÷ 14.000 = 71,4 ("mais de 70") (§9). Confere.
- Fluxo por área: 43 × 10¹² W ÷ 5,1 × 10¹⁴ m² = 0,0843 W/m²; 49 × 10¹² ÷ 5,1 × 10¹⁴ = 0,0961 W/m² ("84 a 96 miliwatts") (§10). Confere.
- Lâmpada: 9 W ÷ 100 m² = 0,09 W/m², dentro da faixa (§10). Confere.
- Sol contra calor interno: 160 ÷ 0,096 = 1.667; 160 ÷ 0,084 = 1.905 → "de 1.700 a 1.900 vezes" (§10). Corrigido.
- Calor primordial: metade de 43 a 49 = 21,5 a 24,5 TW; núcleo + manto = 5 + 7 = 12 a 15 + 15 = 30 TW (§11). Confere.
- KamLAND: 20 + 4 = 24 TW; 24 ÷ 44,2 = 54% ("cerca de metade") (§14). Confere.
- Crosta contra raio: 70 ÷ 6.378 = 1,10% ("pouco mais de 1%") (§8). Confere.
- Volume do núcleo: raio do núcleo = 6.378 − 2.900 = 3.478 km; (3.478 ÷ 6.378)³ = 0,5453³ = 0,162 ("cerca de 16%"); resto = 84% ("mais de 80%" para o manto, descontada a crosta, de menos de 1% do volume) (§16). Confere.
- Massa do manto: cerca de 4,0 × 10²⁴ kg ÷ 5,97 × 10²⁴ kg = 0,67 ("dois terços") (§16, contexto). Confere.
- Raio de Marte: 3.390 ÷ 6.371 = 0,53 ("pouco mais da metade") (§15). Confere.
- 1% do fluxo: 0,01 × 43 a 49 TW = 430 a 490 GW; 430 ÷ 14 = 30,7; 490 ÷ 14 = 35 ("30 a 35 usinas") (§18). Confere.
- Stein e Stein: 11 ÷ 32 = 34% do calor oceânico ("um terço"); 11 ÷ 44,2 = 25% e 11 ÷ 49 = 22% do total ("perto de um quarto") (§19).
- Gradiente: 7 km × 25 °C/km = 175 °C; 7 × 30 = 210 °C (§20). Confere.
- Conversões da coluna: 4,5 milhas × 1,609 = 7,24 km (">7 km"); 2,2 milhas × 1,609 = 3,54 km ("3,5 km"); 153 °F → (153 − 32) × 5 ÷ 9 = 67,2 °C ("67 °C"). Conferem.
- Área de Boise: 5.500.000 pés² × 0,09290304 = 510.967 m² ("cerca de 511 mil"; "mais de 510 mil" no §1) = 51,1 hectares; campo de 105 × 68 = 7.140 m²; 510.967 ÷ 7.140 = 71,6 ("uns 72 campos") (§1 e §32). Confere, com o ajuste do §1.
- Vazão de Boise: 750 galões americanos × 3,785 L = 2.839 L/min ("cerca de 2.840"); 2.839 ÷ 60 = 47,3 L/s ("47 litros por segundo"); 2.839 × 1.440 = 4.088.000 L/dia ("4,1 milhões"); 2.500.000 ÷ 2.839 = 880,6 min = 14,7 h ("a cada 15 horas, aproximadamente") (§33). Confere.
- Urânio-238 em 700 milhões de anos: 2^(−0,7 ÷ 4,468) = 2^(−0,157) = 0,897; perda de 10,3% ("cerca de 10%") (§35). Confere.
- Rocha de Mt. Gee–Mt. Painter: 1 km³ = 10⁹ m³; 10⁹ × 9,9 × 10⁻⁶ W/m³ = 9.900 W ("9,9 quilowatts"); 2 × 5.500 W = 11.000 W ("pouco menos que dois chuveiros de 5.500 W") (§37). Confere, com a potência explicitada.
- Idades: 300 ÷ 50 = 6 ("seis vezes mais velho") (§38); 2026 − 1862 = 164 ("mais de 160 anos") (§45). Conferem.
- Eridania: 1.000.000 km² ÷ 371.000 km² (Cáspio) = 2,7 ("cerca de três vezes", como diz [O]); 400 m ÷ 0,05 mm/ano = 8 milhões de anos e 400 m ÷ 0,01 mm/ano = 40 milhões de anos ("dezenas de milhões", como diz [O]) (§40).
- Rádio contra urânio: 1 g de rádio-226 = 1 curie = 3,7 × 10¹⁰ Bq; 1 g de urânio-238 = 1,24 × 10⁴ Bq (3,4 × 10⁻⁷ curie); 3,7 × 10¹⁰ ÷ 1,24 × 10⁴ = 2,98 milhões ("milhões de vezes") (§30). Corrigido.
- Mapa de Idaho (fig02, 2.550 × 3.300 px): barra de 0 a 100 milhas com 601 px; 1 px = 160,9 km ÷ 601 = 0,268 km; área azul contínua com 1.466 px de norte a sul = 392 km; só o corpo central, cerca de 1.150 px = 308 km ("mais de 300 quilômetros") (§27). Confere como leitura aproximada.
- Placa contra unhas: 2,5 cm por ano = 2,1 mm por mês, contra cerca de 3 mm por mês das unhas ("mais ou menos o ritmo") (§17).

## 6. Figuras

- fig01 (cortes da estrutura interna da Terra; arquivo de 1.239 × 864 px, idêntico em dimensões ao original do USGS). A legenda em português segue a legenda original (esquerda em escala, crosta muito fina; direita fora de escala, três camadas principais) e acrescenta rótulos que estão na própria imagem: litosfera, astenosfera, manto, núcleo externo líquido a partir de 2.900 km, núcleo interno sólido a partir de 5.100 km e centro a 6.378 km (valor do raio equatorial, como está no desenho). O rótulo "Crust 0-100 km thick" não entrou na legenda e é discutido com ressalva no §8. A frase final da legenda (metade do calor herdada, metade radioativa) está em p. 1, § 2. Texto alternativo conferido. Crédito no formato da ficha ("Crédito: USGS (2026) · domínio público"). Marcador depois do §7 (Kelvin e a radioatividade) e imediatamente antes do §8, que descreve a ilustração; é a mesma posição da coluna, onde a imagem vem depois do parágrafo sobre Kelvin. Mantido. Sem alteração.
- fig02 (mapa "Volcanic Rocks of Idaho"; arquivo de 2.550 × 3.300 px, mesmas dimensões do original). Legenda conferida com a imagem: azul para as rochas do Batólito de Idaho (grande área central e manchas no norte), vermelho para as rochas do ponto quente de Yellowstone (faixa do sul do estado), verde para as rochas vulcânicas de Challis (centro-leste), laranja para os basaltos do rio Columbia (oeste); escala de 0 a 100 milhas e rosa dos ventos; o mapa não marca cidades. A legenda diz que o mapa é baseado no Mapa Geológico de Idaho, como pede a ficha. Texto alternativo conferido. Crédito no formato da ficha ("Crédito: USGS (2026), com base no Mapa Geológico de Idaho · domínio público"). Marcador depois do §26 (Batólito de Idaho) e imediatamente antes do §27, que descreve o mapa; na coluna, a imagem vem depois do parágrafo sobre crosta continental e granito. Mantido. Sem alteração.
- Nenhuma legenda cita outra figura pelo número; nenhuma imagem do Astrobiology.com, de outra fonte ou gerada por inteligência artificial foi usada.
