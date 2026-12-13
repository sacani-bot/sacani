# VERIFICAÇÃO — matéria 05 (fósforo em Bennu: polifosfatos, trifosfato e fosfoésteres) · edição de 12 de dezembro de 2026

Checagem feita em 13 de dezembro de 2026 contra os PDFs completos dos dois artigos (Naraoka et al., *Nature Astronomy*, DOI 10.1038/s41550-026-03037-8; Hirakawa et al., *Nature* 660, 59–64, DOI 10.1038/s41586-026-11329-2), suas tabelas e figuras de dados estendidos, as páginas das revistas e o comunicado da NASA de 11 de dezembro de 2026; "A p. N" é a página N do PDF do artigo da *Nature Astronomy*, "B p. N" é a página N do PDF do artigo da *Nature* (B p. 1 a 6 correspondem às páginas 59 a 64 da revista), "NASA" é o comunicado, e "§N" é o N-ésimo parágrafo de texto da matéria corrigida, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 390 afirmações checadas (números, unidades, incertezas, datas, nomes, instrumentos, instituições, atribuições, relações de causa, 22 citações entre aspas e todas as contas da reportagem).
- figuras.json: 27 legendas (cerca de 140 afirmações) comparadas com a legenda original e com a imagem, mais 27 créditos e a posição de cada marcador.
- editorial.json: cerca de 15 afirmações (título, linha fina, chamada, fontes, tags).
- fonte.json: cerca de 25 itens (autores, afiliações, veículo, DOI, datas, licença, citação).
- Total: cerca de 600 afirmações.
- Saldo: 16 erros ou imprecisões corrigidos (11 no texto, 5 em legendas), 1 suavização, 6 acréscimos de completude, nenhum contexto externo novo, 1 correção de metadado.
- Validadores, depois das correções: materia APROVADO (5.995 palavras, 49 parágrafos, 27 figuras no texto); editorial APROVADO; figuras APROVADO (27 figuras); fonte APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §42 (antes parte do parágrafo "O que decide entre as rotas"). Estava: "A schreibersita se oxida em 1 a 10 mil anos [...] Com meia-vida de um ano, mil anos somam mil meias-vidas, e, pelas contas da reportagem, depois de só 20 delas já sobra menos de um milionésimo da quantidade inicial." Ficou: "A schreibersita se oxida na água em algo entre 1 e 10 mil anos [...] tempos desprezíveis diante da duração da alteração aquosa", e a conta passou para §41: "Com meia-vida de um ano, pelas contas da reportagem, bastam 20 anos de molho, ou 20 meias-vidas, para sobrar menos de um milionésimo da quantidade inicial." Motivo: o artigo diz "about 1–10⁴ years", isto é, de 1 a 10.000 anos; o texto lia "1 a 10 mil" como mil a dez mil anos e montava a conta sobre "mil anos". O parágrafo foi dividido para não passar de 160 palavras. Fonte: B p. 4.
2. §19. Estava: "o sódio liderou em todos os extratos, seguido do magnésio e do amônio." Ficou: "o sódio liderou em todos os extratos. O texto do artigo põe o magnésio em segundo e o amônio em terceiro, mas a tabela só mostra essa ordem nas porções mosqueadas menores e no grão; nos dois pós homogeneizados, o amônio supera o magnésio." Motivo: na Tabela 1, o pó mosqueado tem 9,82 µmol/g de amônio e 9,67 de magnésio na água fria e 17,66 e 6,84 na quente; o agregado, 7,10 e 4,28 e 15,65 e 11,24. A ordem das colunas foi confirmada refazendo os pontos do gráfico de cátions. Fonte: A p. 3 a 4 (texto e Tabela 1) e A p. 6.
3. §15. Estava: "No agregado, restaram 0,02 micromol de fosfato por grama e nenhum polifosfato." Ficou: "No agregado, restaram 0,02 micromol de fosfato por grama; o texto do artigo diz que não houve polifosfato, mas a tabela registra traços de difosfato." Motivo: a Tabela 1 marca "tr." (traço detectado por IC/HRMS) para difosfato no extrato quente do agregado, e o cromatograma de massas mostra um pico pequeno nessa massa. Fonte: A p. 4 (texto e Tabela 1) e A p. 15.
4. §4. Estava: "a mesma que alterna açúcares e fosfatos nos corrimãos da escada em espiral do DNA e do RNA." Ficou: "a mesma que alterna açúcares e fosfatos no esqueleto do DNA, os corrimãos de sua escada em espiral, e no do RNA." Motivo: o RNA costuma ter fita simples; a imagem da escada em espiral vale para o DNA. O comunicado fala em "structural spines of DNA and RNA". Fonte: NASA.
5. §5. Estava: "fosfatos de amônio e de magnésio, como a estruvita". Ficou: "fosfatos de amônio e fosfatos de amônio e magnésio, como a estruvita". Motivo: o artigo fala em fosfatos de amônio e de amônio-magnésio ("NH4,Mg phosphates"), não em fosfatos de magnésio. Fonte: A p. 2.
6. §8. Estava: "Esses veios chamaram a atenção dos dois primeiros autores." Ficou: "dos primeiros autores dos dois artigos." Motivo: Naraoka e Hirakawa são os primeiros autores de artigos diferentes (Hirakawa é o terceiro no artigo da *Nature Astronomy*). Fonte: A p. 1; B p. 1; NASA ("the lead authors of the two new papers").
7. §12. Estava: "coincidiram com os de padrões comerciais". Ficou: "coincidiram com os de padrões de laboratório". Motivo: os padrões de polifosfato do artigo A foram cedidos pela Yoneyama Chemical ("a kind offer of polyphosphate standards"); o artigo não diz que foram comprados. Fonte: A p. 7 e 8.
8. §21. Estava: "dez partes de ureia para uma de fosfato". Ficou: "dez mols de ureia para um de fosfato". Motivo: a proporção é molar ("phosphate/urea = 1/10 by mol"). Fonte: A p. 4.
9. §35. Estava: "O único pico, perto de 50 minutos e em m/z 139,0166, surgiu depois da injeção de Bennu." Ficou: "O pico mais nítido, perto de 50 minutos e em m/z 139,0166, só surgiu depois da injeção de Bennu." Motivo: no mesmo traço há um pico estreito isolado perto de 8 minutos já antes da injeção; o artigo só diz que o pico de 50 minutos é artefato. Fonte: B p. 15.
10. §39. Estava: "O grupo sugere que a estadia na Terra removeu seus evaporitos ou que regiões frágeis ricas em carbonato se perderam na queda". Ficou: "O grupo sugere que processos na Terra podem ter removido seus fosfatos solúveis, como já se propôs para a falta de evaporitos nesse meteorito, ou que regiões frágeis ricas em carbonato se perderam na entrada na atmosfera ou no impacto". Motivo: o artigo atribui a falta de evaporitos no Orgueil a um estudo anterior, apresenta a modificação terrestre como explicação possível ("may also have removed soluble phosphate compounds") e cita entrada atmosférica ou impacto. Fonte: B p. 3.
11. §20. Estava: "os cerca de 20 °C a 40 °C [...], a faixa de um banho morno." Ficou: "temperaturas que vão das de uma sala às de um banho morno." Motivo: 20 °C é temperatura ambiente, não de banho morno; a comparação valia só para o topo da faixa. Fonte: A p. 4.
12. Legenda fig10. Estava: "Na mosqueada, fosfato e polifosfatos se destacam na água fria; na agregada, dominam sulfato e tiossulfato, e o fosfato é mínimo. Na água quente, sulfato e tiossulfato crescem nas duas amostras." Ficou: "Na água fria, a mosqueada mostra, além do cloreto, picos de fosfato e de polifosfatos; na agregada, domina o sulfato, e o fosfato é mínimo. Na água quente, o tiossulfato dispara nas duas amostras, e o sulfato cresce na mosqueada." Motivo: no cromatograma, o maior pico da mosqueada na água fria é o cloreto; no agregado, o tiossulfato é menor que o cloreto; e o sulfato do agregado não cresce na água quente (22,96 e 22,31 µmol/g). Fonte: A p. 4 (Tabela 1) e A p. 14.
13. Legenda fig24. Estava: "o único pico, perto de 50 minutos e depois da injeção de Bennu". Ficou: "o pico nítido perto de 50 minutos, que só surge depois da injeção de Bennu". Motivo: o mesmo do item 9. Fonte: B p. 15.
14. Legenda fig26. Estava: "soluções com metanol e fosfatos nas concentrações medidas em Bennu". Ficou: "soluções com fosfatos nas concentrações dos extratos de Bennu e metanol na abundância do meteorito Murchison, já que o álcool não foi detectado em Bennu". Motivo: o metanol nunca foi medido em Bennu; a concentração do teste veio do Murchison. Fonte: B p. 8 (métodos).
15. Legenda fig16. Estava: "de dezenas a poucas centenas de picomols por grama". Ficou: "de alguns a poucas centenas de picomols por grama". Motivo: há valores de Bennu abaixo de 10 pmol/g (fosfonato de etila, 9,68; fosfonato de propila, 6,34 e 4,84). Fonte: B p. 19.
16. Legenda fig27. Estava: "sem aditivos, o rendimento fica abaixo de um décimo de milionésimo". Ficou: "sem aditivos, essa razão fica abaixo de um décimo de milionésimo". Motivo: o eixo mostra a razão molar entre fosfato de metila e fosfato inorgânico, não um rendimento. Fonte: B p. 18.

### Suavização

17. §12. Estava: "As massas e os tempos de retenção coincidiram". Ficou: "As massas e, segundo os autores, os tempos de retenção coincidiram". Motivo: o texto diz "matched well", mas nos cromatogramas de massas os picos das amostras saem de menos de 1 a cerca de 3,5 minutos antes ou depois dos padrões (por exemplo, fosfato perto de 34,1 minutos na amostra e 35,6 no padrão; tetrafosfato perto de 56,8 e 53,3). A conclusão é dos autores e foi atribuída a eles. Fonte: A p. 3 e A p. 12.

### Completude

18. §2. Acrescentado: "O primeiro chegou à revista em 23 de fevereiro e foi aceito em 2 de novembro; o segundo, recebido em 13 de fevereiro, foi aceito em 19 de outubro." Fonte: A p. 1; B p. 1.
19. §7. Acrescentada a identidade dos dois fosfetos: "uma liga de ferro, níquel e fósforo, talvez schreibersita, e um fosfeto com cerca de 22% de cromo em massa, talvez andreyivanovita". Fonte: A p. 2.
20. §11. Acrescentado: "Nas duas porções maiores, a água tirou 66,30 e 82,00 micromols de fosfato por grama, 21,21 e 33,67 de difosfato e 2,26 e 3,06 de trifosfato." Fonte: A p. 4 (Tabela 1).
21. §42. Acrescentado: "Experimentos anteriores já produziam mais fosfonatos que fosfoésteres, observam os autores, o que combina com a fartura de fosfonatos no Murchison e com sua presença em Bennu." Fonte: B p. 4.
22. §25 (parágrafo novo, separado de §24). Acrescentado, em discurso indireto: "Segundo o comunicado, Naraoka vê no achado um reforço a ideias anteriores sobre como o trifosfato pode ter se formado na Terra antes do surgimento da vida, oferecendo às primeiras formas de vida, ainda simples, um jeito de guardar e usar energia." Fonte: NASA.
23. §46 (parágrafo novo, separado de §47). Acrescentado, em discurso indireto: "Para Hirakawa, conta o comunicado, o resultado é um passo importante: uma coisa é encontrar fósforo e compostos orgânicos simples numa amostra de asteroide; outra é achar sinais dessas moléculas ligadas entre si, como na Terra acontece por processos biológicos." Fonte: NASA. Não foi usada a palavra "prova", que o comunicado atribui a Hirakawa; o artigo fala em "evidence".

### Contexto externo acrescentado

Nenhum.

### Metadados

24. editorial.json, estimativa_palavras. Estava: 5686. Ficou: 5995 (contagem do validador depois das correções).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta:

- OSIRIS-REx lançada em 2016 (8 de setembro), contato com Bennu em outubro de 2020 (dia 20) e "pouco mais de 120 gramas" trazidos (121,6 g, segundo a NASA em fevereiro de 2024). Conferido por busca (resultados com o blog da missão na NASA e reportagens de 2024).
- Hayabusa2 trouxe as amostras de Ryugu em 2020 (cápsula pousou na Austrália em 6 de dezembro). Conferido por busca (JAXA e reportagens).
- Murchison caiu na Austrália em 1969 (28 de setembro); Orgueil caiu na França em 1864 (14 de maio). Conferido por busca.
- Carta de Charles Darwin de 1871 (a Joseph Hooker, 1º de fevereiro) com a "pequena lagoa morna", amônia e sais de fósforo. Conhecimento consolidado; o próprio artigo da *Nature* cita trabalho de 2016 com a lagoa no título. A busca não retornou a fonte primária.
- Explicações didáticas: fosfato como um fósforo cercado por quatro oxigênios; ribose como açúcar de cinco carbonos; fosfeto como mineral de fósforo sem oxigênio; princípio da cromatografia de íons, da espectrometria por ressonância ciclotrônica (íons girando num ímã) e da cromatografia por afinidade com a água (coluna HILIC); classes ISO de sala limpa; PTFE como plástico antiaderente; deutério como hidrogênio pesado; hidrólise. Conhecimento técnico consolidado.
- Referências das comparações do cotidiano: pH da água do mar atual perto de 8,1; força iônica da água do mar perto de 0,7 mol/kg; campo magnético na superfície da Terra perto de 50 microteslas; areia fina de 0,125 a 0,25 mm; grão de arroz de 20 a 30 mg; gota de cerca de 50 microlitros; piscina olímpica de 2.500 m³; colher de sopa de açúcar de 12 a 15 g.

Confiança média:

- "Algo como 240 mil vezes o campo magnético na superfície da Terra" (§16): o campo terrestre varia de cerca de 25 a 65 microteslas; a comparação vale como ordem de grandeza e já está marcada como cálculo da reportagem.
- "Algo como 1/700 da massa de um átomo de hidrogênio" (§12): vale para a definição de poder de resolução na largura a meia altura em m/z 200, a dada pelo artigo.

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: datas e massa da OSIRIS-REx, retorno da Hayabusa2 em 2020 e quedas do Murchison e do Orgueil. A data da carta de Darwin está confirmada por conhecimento consolidado, não por fonte primária aberta nesta checagem.
2. Valores lidos em gráfico, já marcados no texto como leitura da reportagem: razão fosfato/difosfato perto de 2.700 com metade da água no modelo de evaporação (§23); razões de cerca de 7 × 10⁻⁸ e 2 × 10⁻⁵ no experimento de síntese e o "quase 300 vezes" (§44). Os finais 11,8 e 22,7 e as forças iônicas de 3,2 e 2,8 estão escritos na figura.
3. Inconsistências da própria fonte (artigo A): ordem dos cátions no texto contra a Tabela 1 (§19); agregado na água quente, "no polyphosphates" no texto contra "tr." de difosfato na tabela (§15); o texto dá 0,28 µmol/g de fosfato solúvel no agregado (soma das duas extrações), e a matéria usa 0,26 (só água fria, Tabela 1); a legenda do gráfico de cátions fala em NH₄⁺/Na⁺, mas o eixo é NH₄⁺/Mg²⁺ (a legenda em português segue o eixo e avisa); tempos de retenção das amostras deslocados em relação aos padrões no cromatograma de massas, embora o texto diga "matched well"; código "OREX-00073-117" (falta um 8) na legenda dos cromatogramas de íons; fração agregada da FT-ICR/MS chamada OREX-800107-107 no texto e OREX-800107-106 nos métodos; dados "will be available" no AstroMat.
4. Inconsistências da própria fonte (artigo B): origem do agregado (OREX-800107-0 no artigo A; OREX-800013-0 na legenda da figura de abertura do B); massa do agregado (19,6 mg no A; 19,2 mg no B); Orgueil do teste de controle com 10 mg no esquema e 10,5 mg nos métodos; legenda do teste do fundo instrumental com esquerda e direita trocadas (os valores de m/z mostram fosfatos à esquerda).
5. Inconsistências do comunicado: escreve uma vez "adenine triphosphate" (o certo é trifosfato de adenosina); diz que a equipe de Naraoka fez "extensive lab experiments" (os experimentos de síntese são do artigo B; a matéria não repete); diz que o achado "prova" a formação sem vida (a matéria evita a palavra). A situação da sonda MMX ("está a caminho de Fobos") é atribuída ao comunicado e não foi conferida de forma independente.
6. Estágio de publicação: o artigo da *Nature Astronomy* saiu on-line em 11 de dezembro de 2026, ainda sem volume nem paginação final; a camada de texto do PDF traz "Published online: xx xx xxxx", mas a página renderizada e os metadados da revista dão 11 de dezembro. O da *Nature* saiu on-line em 2 de dezembro; a edição impressa (volume 660) é de 3 de dezembro. Volume e páginas da *Nature Astronomy* podem mudar o crédito.
7. Licença e direitos das figuras: os dois artigos são CC BY 4.0. Na figura de abertura do artigo da *Nature* (fig14), as três fotos foram adaptadas pelos autores de imagens da NASA, o que o crédito já registra; as imagens da NASA (fig01 e fig02) são de uso livre com crédito, conforme a ficha.
8. Inferências da redação, marcadas como tal ou sustentadas pela fonte, que o editor pode querer revisar: os dois artigos "não confirmam um ao outro de forma independente" (§2); a primeira detecção de fosfoésteres extraterrestres "saiu no mesmo trabalho, em Bennu e no Murchison" (§38); "o que brilhava era solúvel em água à temperatura ambiente" (§9); a marca de massa do metanol com deutério (§36); "essas rotas só funcionariam no começo" (§42, apoiada em "early-stage reactions", B p. 4); as analogias (corrida, trem, salina, chá, gêmeos).
9. Fala de Glavin sobre os 3 milhões de anos de salmoura: só está no comunicado; os artigos falam em "até milhões de anos" de alteração aquosa citando outro estudo.
10. O dossiê da matéria, que fica na mesma pasta, ainda traz "nenhum polifosfato" no agregado na água quente e "1 a 10 mil anos" para a schreibersita. A matéria foi corrigida; o dossiê não fazia parte desta etapa.
11. Endereços que não abriram: nenhum. A checagem não abriu endereços novos além das buscas e trabalhou com as cópias das fontes baixadas pela apuração.
12. Versão conferida: PDFs e páginas das revistas baixados em 13 de dezembro de 2026; comunicado da NASA na versão de 11 de dezembro de 2026.
13. Item 10 resolvido nas rodadas finais: o dossiê foi corrigido nos três pontos (traço de difosfato no agregado na água quente, ordem dos cátions conforme a Tabela 1 e oxidação da schreibersita em 1 a 10.000 anos). Ver seção 7.
14. Explicações didáticas acrescentadas pela revisão de texto, depois da checagem, de conhecimento consolidado e sem fonte primária aberta: regolito como o manto de poeira e cascalho da superfície; fumarola como abertura por onde escapam gases do subsolo; apatita como da família de fosfatos de cálcio de ossos e dentes; fosfolipídios como as gorduras das membranas; tampão como mistura que resiste a mudanças de acidez; gelos interestelares que recobrem grãos de poeira nas nuvens entre as estrelas; Ceres como planeta anão do cinturão de asteroides. O nome por extenso da OSIRIS-REx e o da MMX (Exploração das Luas Marcianas) vêm do comunicado.

## 5. Contas refeitas

- Partícula da bandeja: 399 mg, "pouco menos de meio grama" (500 mg). Certo.
- Amostra de 7 mg contra um grão de arroz de 20 a 30 mg: "menos que um grão de arroz". Certo.
- Grão de 200 × 100 × 100 µm: areia fina vai de 125 a 250 µm. Certo.
- Massa do grão: elipsoide com semieixos de 100, 50 e 50 µm dá V = 4/3 × π × 100 × 50 × 50 = 1,047 × 10⁶ µm³ = 1,047 × 10⁻⁶ cm³; vezes 1,9 g/cm³ = 1,99 × 10⁻⁶ g = 2,0 µg. Certo.
- Fosfatos solúveis do grão: 1.215 × 94,98 + 610 × 173,94 + 136 × 252,92 = 115,4 + 106,1 + 34,4 = 255,9 mg/g, cerca de 25%. Certo.
- Orbitrap: 200 ÷ 140.000 = 0,00143 unidade de massa; 0,00143 ÷ 1,008 (massa do hidrogênio) = 1/705, "algo como 1/700". Certo.
- Fosfato na água fria: 10,05 ÷ 0,26 = 38,7, "quase 40 vezes". Certo.
- Aquecimento: 20 h ÷ 14 h de meia-vida = 1,43, "quase uma meia-vida e meia". Certo.
- Ímã de 12 T contra 50 µT: 12 ÷ 0,00005 = 240.000. Certo como ordem de grandeza (25 a 65 µT dariam de 185 mil a 480 mil).
- Fósforo solúvel do pó mosqueado: (10,05 + 2 × 2,16 + 3 × 0,18 + 8,98) µmol/g = 23,89 µmol/g; vezes 30,97 g/mol = 740 µg/g = 740 ppm. Confere com o artigo.
- Fração solúvel: 740 ÷ 1.567 = 47% e 740 ÷ 1.052 = 70%; o artigo arredonda para "50–70%". Certo.
- Modelo de evaporação: 24 mmol/L × 30,97 g/mol = 743 mg/L, "os 740 miligramas por litro". Certo.
- Força iônica contra a da água do mar (cerca de 0,7): 3,2 ÷ 0,7 = 4,6 e 2,8 ÷ 0,7 = 4,0, "de quatro a cinco vezes". Certo.
- pH 8,23 contra cerca de 8,1 da água do mar: "um pouco mais básico". Certo.
- Gráfico de cátions, conferência da ordem das colunas da Tabela 1: grão, (230 + 844) ÷ 2.485 = 0,432 e 230 ÷ 844 = 0,27; pó mosqueado, (9,82 + 9,67) ÷ 65,93 = 0,296 e 9,82 ÷ 9,67 = 1,02; agregado, (7,10 + 4,28) ÷ 99,51 = 0,114 e 7,10 ÷ 4,28 = 1,66. Batem com os pontos do gráfico, logo as colunas são amônio, sódio e magnésio, nessa ordem.
- Polifosfato no grão: fósforo em cadeias = 2 × 610 + 3 × 136 = 1.628; total = 1.215 + 1.628 = 2.843; fração = 0,57, como no gráfico.
- Razões do gráfico de difosfato e trifosfato: grão, 610 ÷ 1.215 = 0,50 e 136 ÷ 1.215 = 0,11, o ponto extremo. Certo.
- Hexafosfato contra fosfato no programa longo: 2,49 × 10⁷ ÷ 1,24 × 10² = 2,0 × 10⁵, "cerca de 200 mil vezes" (legenda fig09). Certo.
- Femtomol: 10⁻¹⁵ × 6,022 × 10²³ = 6,0 × 10⁸, "uns 600 milhões de moléculas"; vezes 112,0 g/mol (CH₅O₄P) = 1,12 × 10⁻¹³ g, "pouco mais de um décimo de trilionésimo de grama". Certo.
- 200 µL em gotas de cerca de 50 µL: "umas quatro gotas". Certo.
- 200 pmol/g de fosfato de metila: 200 × 10⁻¹² × 112 = 2,24 × 10⁻⁸ g/g, "cerca de 22 partes por bilhão". Em 20 mg: 200 × 0,020 = 4 pmol; 4 × 10⁻¹² × 112 = 4,5 × 10⁻¹⁰ g = 0,45 ng, "menos de meio nanograma". Piscina de 2.500 t: 2,5 × 10⁹ g × 2,24 × 10⁻⁸ = 56 g, "uns 55 gramas", cerca de quatro colheres de sopa de 14 g. Certo.
- Bennu contra Murchison: 219 ÷ 15,9 = 13,8, "cerca de 14 vezes". Certo.
- Meias-vidas: 2⁻²⁰ = 9,5 × 10⁻⁷, "menos de um milionésimo". Com meia-vida de um ano, 20 meias-vidas são 20 anos. Certo. Refeita no lugar da conta antiga ("mil anos somam mil meias-vidas"), que se apoiava na leitura errada do tempo de oxidação da schreibersita.
- Ureia: 171 nmol/g × 60,06 g/mol = 10,3 µg/g, "o mesmo que as 10 partes por milhão". Certo.
- Experimento de síntese: 2 × 10⁻⁵ ÷ 7 × 10⁻⁸ = 286, "quase 300 vezes" (valores lidos no gráfico). Certo.
- Barras de Bennu no mesmo gráfico, refeitas com as tabelas: agregado, 128 pmol/g ÷ 0,26 µmol/g = 4,9 × 10⁻⁴ e 97,4 ÷ 0,02 = 4,9 × 10⁻³; mosqueado, 219 ÷ 10,05 = 2,2 × 10⁻⁵ e 234 ÷ 8,98 = 2,6 × 10⁻⁵. Batem com as barras vermelhas.
- Autores em comum: Naraoka, Hirakawa, Takano, Koga, Furukawa, Oba, Glavin, Dworkin, Connolly e Lauretta = 10. Certo.

## 6. Figuras

Todas as 27 imagens foram abertas e comparadas com a legenda original e com a legenda em português. Os créditos seguem o formato da ficha: NASA para fig01 e fig02; Naraoka et al. (2026), *Nature Astronomy*, CC BY 4.0, para fig03 a fig13; Hirakawa et al. (2026), *Nature* 660, 59–64, CC BY 4.0, para fig14 a fig27, com menção às fotos da NASA adaptadas em fig14. Nenhuma legenda cita figura pelo número do artigo.

- fig01 (recipiente da NASA): confere; a partícula mosqueada está no alto, à direita. Marcador depois de §1 (cena de abertura).
- fig02 (gráfico explicativo do ATP): confere; diz que é gráfico explicativo e que o ATP não foi encontrado. Depois de §4 (as duas ligações do ATP).
- fig07 (fotos das amostras): confere; a partícula está circulada na bandeja, e o frasco e a tomografia são do agregado. Depois de §7 (tipos de partícula).
- fig03 (microscopia de fluorescência): confere. Depois de §9.
- fig04 (cromatogramas de íons das três frações): confere. Depois de §10.
- fig08 (cromatogramas de massas e padrões): confere; trimetafosfato ausente nas amostras. Depois de §12.
- fig09 (programa longo, pentafosfato): confere, inclusive a razão de 200 mil. Depois de §13.
- fig10 (água fria e quente, mosqueada e agregada): corrigida (item 12). Depois de §14.
- fig11 (cromatogramas de massas das extrações): confere. Depois de §15.
- fig05 (FT-ICR/MS, até o heptafosfato): confere. Depois de §17.
- fig06 (polifosfato e cátions): confere; a legenda segue o eixo NH₄⁺/Mg²⁺ e avisa da divergência com a legenda original. Depois de §19.
- fig13 (difosfato e trifosfato): confere; o grão fica no extremo. Depois de §22 (razão entre trifosfato e difosfato).
- fig12 (modelo de evaporação): confere; 3,2 e 2,8 M e razões finais de 11,8 e 22,7 escritos na figura. Depois de §23.
- fig14 (asteroide, amostras e moléculas): confere. Depois de §27 (fosfonato contra fosfoéster).
- fig18 (frascos das amostras): confere. Depois de §28.
- fig19 (passo a passo da extração): confere. Depois de §29.
- fig15 (identificação na amostra mosqueada): confere. Depois de §30.
- fig20 (identificação na amostra agregada): confere. Depois de §31.
- fig21 (fragmentação do fosfato de etila): confere (0,03, 0,6 e 0,02). Depois de §32.
- fig22 (LC-HRMS e Orgueil): confere; o Orgueil não mostra pico no tempo dos padrões. Depois de §33.
- fig23 (isômeros): confere. Depois de §34.
- fig24 (fundo instrumental): corrigida (item 13). Depois de §35.
- fig26 (testes de contaminação): corrigida (item 14). Depois de §36.
- fig16 (concentrações): corrigida (item 15); valores conferidos com a tabela de dados estendidos (B p. 19). Depois de §37.
- fig25 (Murchison): confere. Depois de §38.
- fig17 (esquema da formação por evaporação): confere. Depois de §43 (evaporação como mecanismo).
- fig27 (experimento de síntese): corrigida (item 16). Depois de §44.

Nenhum marcador precisou mudar de lugar.

## 7. Rodadas finais

Auditoria final feita em 13 de dezembro de 2026, depois da revisão de texto e da redação da postagem curta e do kit, com os mesmos PDFs, páginas das revistas e comunicado das seções anteriores.

**Numeração.** Os números de parágrafo (§N), as contagens e as posições de figura das seções 1 a 6 são os da versão conferida na checagem (5.995 palavras, 49 parágrafos). A revisão de texto dividiu o §39 em dois (o fosfato solúvel nos três materiais e, em parágrafo próprio, o caso do Orgueil). Na versão final, os §1 a §39 mantêm o número, e os §40 a §49 da checagem passam a §41 a §50; as posições de figura seguem o mesmo deslocamento (fig17, por exemplo, fica depois do §44 final, e fig27, depois do §45).

**O que a revisão de texto mudou.** Mexeu em 41 dos 50 parágrafos finais e acrescentou 400 palavras (de 5.995 para 6.395). As mudanças foram de quatro tipos: explicações didáticas (sigla da OSIRIS-REx, regolito, fumarola, nanômetro, pós homogeneizados, meia-vida, alteração aquosa, tampão, salina, fosfolipídios, gelos interestelares, branco, fundo instrumental, milimolar, nanomol, Ceres, nome da MMX); troca de ordem de frases (o cargo de Naraoka na JAXA, o contraste com Ryugu, o caso do Orgueil); variação das atribuições ("lembra o artigo", "Naraoka e colegas", "Hirakawa e colegas", "na leitura do grupo", "ressalta a NASA"); e números reescritos (30 quilojoules "a cada 602 sextilhões de ligações, o mol dos químicos"; "entre um ano e 10 mil anos" para a schreibersita; "um quarto" em vez de 25%; as razões 7 × 10⁻⁸ e 2 × 10⁻⁵ traduzidas como sete moléculas para cada 100 milhões e duas para cada 100 mil; "quase 14 vezes" em vez de "cerca de 14").

**Conferência dessas frases contra a fonte.** Todos os trechos alterados com número, unidade, nome, data, citação, relação de causa ou grau de certeza foram relidos contra os artigos e o comunicado. Conferem: a energia do fosfoanidrido, cerca de 30 kJ/mol (A p. 1; 6,022 × 10²³ = 602 sextilhões); "pouco documentada" para a formação abiótica de polifosfatos ("rarely documented", A p. 1); amostras de Bennu e Ryugu quase sem contato com a atmosfera (A p. 2); pós homogeneizados (A p. 2; B p. 1, "homogenized into powders"); filtro de excitação de 425/40 nm e Q Exactive Plus em Kyushu (A p. 6); contraste de Bennu, rico em amônio e alcalino, com Ryugu, rico em enxofre e pobre em amônio (A p. 4); trimetafosfato mais concentrado depois de aquecimento a 100 °C e fluido com fosfatos que se afastou dos fosfetos (A p. 4); Encélado e energia para fosforilação e síntese de nucleotídeos, com "poderiam" e "talvez" fiéis a "could possibly" e "would provide" (A p. 6); abundância de fosfato solúvel que acompanha a de organofosforados em cada amostra, Murchison com mais de 1.000 pmol/g de fosfonatos, Orgueil parecido com Bennu e o cenário a ser testado com condritos CI e Ryugu (B p. 3); água ultrapura antes e depois das amostras no fundo instrumental (B p. 2); schreibersita de 1 a 10⁴ anos e metanol como principal volátil interestelar e dos cometas (B p. 4); padrões comprados (B p. 7); citação dos "ambientes evaporíticos ricos em carbonato", atribuída ao artigo da *Nature* (B p. 5); "chá de Bennu" como nome dado pelos pesquisadores, amostra dividida entre cientistas de dezenas de laboratórios, Naraoka sobre o trifosfato na Terra antes da vida, Glavin "foi" líder global da equipe orgânica ("served as") e a NASA em busca de amostras da superfície de Marte (NASA). Três trechos foram corrigidos:
- §5. Estava: "mas não nos pontos mais frios, de 94 °C a 104 °C". Ficou: "mas não a temperaturas mais baixas, de 94 °C a 104 °C". Motivo: o artigo diz "No polyphosphates were detected at lower temperatures (94–104 °C)", sem dizer que eram pontos da mesma fumarola. Fonte: A p. 1.
- §23. Estava: "foi perdendo água até a massa cair de 1.000 para 25 gramas". Ficou: "até a massa de água cair de 1.000 para 25 gramas". Motivo: o que cai é a massa de água da salmoura simulada ("reducing the water mass from 1,000 g to 25 g"), não a massa total. Fonte: A p. 7.
- §23. "Geochemist's Workbench" passou a "Geochemist’s Workbench" (apóstrofo curvo).

**Postagem curta e kit.** Conferidos número a número contra a matéria e a fonte: 20 miligramas (pó mosqueado de 20,1 mg, com trifosfato e fosfoésteres), 4,5 bilhões de anos, 24 de setembro de 2023, outubro de 2020, 14 dos 20 aminoácidos, cinco nucleobases, 14 e 11 autores, 11 e 2 de dezembro, 200 microlitros, cadeias de dois a sete fosfatos, um quarto da massa do grão, quase 40 vezes, menos de 100 °C, 30 a 200 picomols por grama, 55 gramas na piscina olímpica, uns 10 picomols no Murchison, quase 14 vezes, uma semana a 100 °C, 3 milhões de anos, dez autores em comum; citações fiéis e com aspas curvas; estágio de publicação certo (os dois artigos publicados); "Saiba mais" igual ao url_principal de fonte.json; palavra-chave "asteroide Bennu" e as quatro secundárias presentes no corpo; nenhuma promessa de vida nem de ATP encontrado. Na postagem, nada precisou mudar. No kit, três correções: a chamada e a manchete diziam "a cadeia de fósforo" do ATP e passaram a "a cadeia de fosfatos" (o trifosfato é uma cadeia de três fosfatos); o terceiro parágrafo do meta-texto dizia "as quantidades são minúsculas" e passou a "as quantidades de fosfoésteres são minúsculas" (no grão claro, os fosfatos solúveis chegam a um quarto da massa). Em figuras.json, as aspas retas das descrições alternativas de fig02, fig05, fig12, fig13 e fig15 viraram aspas curvas. No dossiê, os três pontos da pendência 10 foram corrigidos.

**Metadados.** tags_blog e tags_maiusculas idênticas, 30 itens em maiúsculas; estimativa_palavras atualizada de 6.395 para 6.397, a contagem do validador depois das correções; seo.contagem_palavras (822) e seo.contagem_paragrafos (18) iguais aos do validador; veiculo_curto e licenca_curta presentes; créditos das 27 figuras com autor, ano, veículo e licença; nenhuma legenda cita figura pelo número do artigo; nenhum caminho de máquina nem anotação de trabalho nos arquivos da pasta.

**Alterado por último sem nova conferência.** Nada. As três correções da matéria, as do kit, as das descrições alternativas e as do dossiê foram conferidas contra a fonte antes de entrar.

Estado final: reportagem com 6.397 palavras, 50 parágrafos e 27 figuras; corpo da postagem com 822 palavras e 18 parágrafos, 844 palavras contando o intertítulo (4), a linha da revista (15) e o "Saiba mais" (3); os seis validadores (fonte, figuras, materia, editorial, kit e post) APROVADOS, sem erro nem aviso.
