# VERIFICAÇÃO — matéria 02 (metalicidade da estrela e zona habitável) · edição de 6 de dezembro de 2026

Checagem feita em 6 de dezembro de 2026 contra o PDF integral da versão arXiv:2612.02692v1 (17 páginas, com as 19 figuras abertas e os eixos calibrados), o registro do arXiv, o dossiê da matéria e, para o contexto externo, os resumos de Kasting et al. (1993, PubMed), Kopparapu et al. (2013, arXiv) e Campante et al. (2015, arXiv); "p. N" é a página N desse PDF de 17 páginas.

## 1. Quanto foi conferido

- materia.md: cerca de 450 afirmações conferidas (333 números, 21 citações entre aspas, nomes, instituições, datas, relações de causa e efeito e leituras de gráfico), parágrafo por parágrafo, nos 45 parágrafos.
- figuras.json: cerca de 140 afirmações (19 legendas, 19 textos alternativos, 19 créditos, rótulos e páginas), cada legenda comparada com a imagem e com a legenda original.
- editorial.json e fonte.json: cerca de 35 afirmações (título, linha fina, chamada, autoria, afiliações, estágio, identificadores, licença, contagem de figuras).
- Saldo: 9 erros ou imprecisões corrigidos (8 na matéria, 1 em legenda), 5 suavizações, 5 acréscimos de completude, 2 acréscimos de contexto externo, 2 ajustes de metadados. Nenhuma citação entre aspas estava infiel; nenhum nome, afiliação, data editorial ou identificador estava errado.
- Formato: depois dos acréscimos, quatro parágrafos (6, 9, 33 e 35) passaram de 160 palavras e foram enxugados em vez de divididos; a matéria continua com 45 parágrafos, todos entre 55 e 160 palavras.
- Validadores: materia APROVADO (6.428 palavras, 45 parágrafos, 19 figuras no texto, 0 erro, 0 aviso); editorial APROVADO (0 erro, 0 aviso; estimativa_palavras regravada com 6428); figuras APROVADO (19 figuras, 0 erro, 0 aviso).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 6. Estava: "a estrela passa a longa fase estável perto de 1,7 vez mais brilhante que o Sol de hoje. Sua superfície fica pouco acima de 7.000 kelvins (K, escala que parte do zero absoluto), em valores lidos no gráfico pela reportagem." Ficou: "a estrela passa o primeiro bilhão de anos da fase estável entre 1,8 e 2 vezes mais brilhante que o Sol de hoje. Sua superfície fica por volta de 7.200 kelvins (K, escala que parte do zero absoluto)." e, no fim do parágrafo, "Fora os do Sol, esses valores são leituras aproximadas do gráfico, feitas pela reportagem." Motivo: com os eixos da Fig. 1 calibrados, a trilha de Z = 0,0001 tem log(L/L☉) ≈ 0,25 aos 100 milhões de anos (1,78 vez) e ≈ 0,30 com 1 bilhão de anos (2,0 vezes), com patamar de temperatura por volta de 7.200 K; o valor de 2,0 é o que fecha com as distâncias lidas na Fig. 7. A ressalva de leitura passou a cobrir também as idades de saída da sequência principal (5 e 10 bilhões de anos), que antes ficavam sem aviso. Fonte: p. 3 (Fig. 1) e p. 6 (Fig. 7).
2. Parágrafo 8. Estava: "Como as estrelas pobres em metais são mais quentes e vivem menos, nenhuma curva atravessa a grade inteira." Ficou: "Somados os dois filtros, nenhuma curva atravessa a grade inteira de massas, e a faixa coberta encolhe nas estrelas pobres em metais, que são mais quentes e vivem menos." Motivo: o artigo dá dois motivos para nenhuma curva cobrir de 0,1 a 2 massas solares (fase evolutiva e faixa de validade da fórmula), e isso vale também para as curvas solares e ricas em metais; a versão anterior atribuía tudo à baixa metalicidade. Fonte: p. 7 (Seção 3.2) e p. 11 (Seção 4.3).
3. Parágrafo 9. Estava: "Para o Sistema Solar, a zona conservadora ficou entre 0,95 e 1,37 unidade astronômica (UA), a distância média entre a Terra e o Sol. Em 2013, Ravi Kopparapu e colaboradores refizeram a conta com dados novos de absorção dos gases e obtiveram de 0,99 a 1,7 UA." Ficou: "Para o Sistema Solar, a zona conservadora ficou entre 0,95 e 1,37 unidade astronômica (UA), a distância média entre a Terra e o Sol, com a borda externa dada pela formação de nuvens de CO₂. Em 2013, Ravi Kopparapu e colaboradores refizeram a conta com novos dados de absorção e obtiveram de 0,99 a 1,7 UA, com a borda externa pela estufa máxima, que em 1993 caía em 1,67 UA." Motivo: os números estavam certos, mas a comparação sugeria que a borda externa saltou de 1,37 para 1,7 UA por causa dos dados novos; os 1,37 UA usam outro critério (formação de nuvens de CO₂) e, pelo critério da estufa máxima, o modelo de 1993 já dava 1,67 UA. Para manter o parágrafo dentro do limite, a frase "O critério é de temperatura, para um planeta idealizado, e nada garante sobre água ou vida" virou "É um critério de temperatura, que nada garante sobre vida". Fonte: contexto externo (resumo de Kasting et al. 1993 no PubMed; resumo de Kopparapu et al. 2013 no arXiv); o artigo só cita os dois trabalhos (p. 1 e 4).
4. Parágrafo 16. Estava: "Entre −0,2 e +0,5 a variação fica sempre em torno de 10% ou menos, e abaixo de −0,2 cresce conforme os metais rareiam." Ficou: "Entre −0,2 e +0,5 a variação fica sempre em torno de 10% ou menos, segundo o texto, embora no gráfico as curvas mais ricas desçam a cerca de 11% a 13% nas estrelas mais quentes, em leitura da reportagem. Abaixo de −0,2, a variação cresce conforme os metais rareiam." Motivo: na Fig. 8, as curvas de [Fe/H] = +0,4 e +0,5 ficam entre −0,11 e −0,13 acima de cerca de 6.000 K, um pouco além do "∼10%" e do "≤ 10%" do texto. Fonte: p. 7 (Fig. 8), p. 8 e p. 15.
5. Parágrafo 17. Estava: "O Sol sem ferro do começo deste texto é um experimento mental." Ficou: "O Sol empobrecido do começo deste texto é um experimento mental." Motivo: a abertura reduz os elementos pesados cerca de cem vezes ([Fe/H] perto de −2), não os elimina. Fonte: p. 14.
6. Parágrafo 23. Estava: "a atmosfera inteira variou alguns kelvins no mesmo sentido." Ficou: "a atmosfera inteira ficou alguns kelvins mais quente sob as estrelas mais quentes e mais fria sob as mais frias." Motivo: "no mesmo sentido" era ambíguo, porque no primeiro ensaio as camadas altas esfriam e a superfície esquenta sob a estrela mais quente; o artigo diz que, no segundo ensaio, toda a atmosfera fica alguns kelvins mais quente (mais fria) para temperatura efetiva maior (menor). Fonte: p. 7.
7. Parágrafo 31. Estava: "Estendida a soma até 0,05 µm, o menor comprimento de onda da grade original da biblioteca, o desvio some." Ficou: "Estendida a soma até 0,05 µm, o menor comprimento de onda da grade original da biblioteca, esse déficit maior desaparece, e restam diferenças de poucos por cento, em leitura do mapa feita pela reportagem." Motivo: o artigo diz que o comportamento (déficit crescente com a massa, de 10% a 12%) "is absent" no painel inferior da Fig. 12; o mapa continua a mostrar diferenças de alguns por cento, com algumas células perto de −0,08 a −0,10 nas massas muito baixas. Fonte: p. 11 (texto e Fig. 12).
8. Parágrafo 35. Estava: "A diferença entre esses dois limites, 0,8 UA, equivale a 1,6 vez o valor solar." Ficou: "Os 0,8 UA dessa faixa equivalem a 1,6 vez o valor solar do texto, ou a cerca de 1,3 vez os 0,6 UA que resultam das leituras do gráfico citadas antes." Motivo: o parágrafo 15 dá, pela Fig. 7, a faixa solar de 0,88 a 1,49 UA (cerca de 0,6 UA), o que contradizia sem aviso os "≈ 0,5 AU" do texto do artigo. Fonte: p. 14 e p. 6 (Fig. 7).
9. figuras.json, fig08 (legenda_pt). Estava: "O deslocamento chega a cerca de 75% nas estrelas mais pobres em metais e não passa de cerca de 10% para [Fe/H] entre −0,2 e +0,5." Ficou: "O deslocamento chega a cerca de 75% nas estrelas mais pobres em metais e fica em torno de 10%, com no máximo cerca de 13% nas estrelas mais quentes, para [Fe/H] entre −0,2 e +0,5." Motivo: mesma leitura do item 4. Fonte: p. 7 (Fig. 8).

### Suavização

10. Parágrafo 2. Estava: "A versão de 17 páginas ali disponível é a prova do artigo, sem volume nem páginas definidos, e ainda pode ser corrigida." Ficou: "A versão de 17 páginas ali disponível traz o cabeçalho de provas da revista, ainda sem volume nem páginas definidos, e pode receber correções até a publicação." Motivo: o que se pode afirmar é o cabeçalho "A&A proofs: manuscript no. aa62406-26"; não há como confirmar que o arquivo seja a prova tipográfica final da revista. Fonte: cabeçalho das páginas pares, p. 2 a 16.
11. Parágrafo 3. Estava: "e nas ricas, no máximo 10% mais próxima." Ficou: "e nas ricas, segundo o texto do artigo, no máximo 10% mais próxima." Motivo: ver item 4; o número é do texto, e o gráfico mostra um pouco mais. Fonte: p. 15.
12. Parágrafo 17. Estava: "As estrelas muito pobres em metais que ainda brilham de forma estável têm massa menor que a do Sol." Ficou: "Na Via Láctea, as estrelas muito pobres em metais que ainda brilham de forma estável têm massa menor que a do Sol." Motivo: afirmação de contexto externo escrita de forma absoluta; ficou restrita à população da Galáxia, a que o parágrafo se refere.
13. Parágrafo 28. Estava: "Para avaliar o tamanho da omissão, a equipe recalculou [...]. A borda interna foi parar ainda mais longe." Ficou: "Para testar o efeito da omissão, a equipe recalculou [...]. A borda interna foi parar ainda mais longe, sem que o artigo informe quanto." Motivo: o artigo não dá o tamanho do deslocamento adicional. Fonte: p. 10.
14. Parágrafo 32. Estava: "As fórmulas calibradas para o Sol continuam servindo a estrelas de outras composições, desde que a luminosidade e a temperatura usadas sejam as da estrela real." Ficou: "A fórmula calibrada para o Sol continua servindo a estrelas de outras composições, ao menos na borda interna, a única testada com o modelo de clima, desde que a luminosidade e a temperatura usadas sejam as da estrela real." Motivo: o modelo climático só avaliou a borda interna ("we focus on the inner edge"); para a borda externa, a fórmula solar foi usada sem teste. Fonte: p. 8 (Seção 4) e p. 15.

### Completude

15. Parágrafo 12. Estava: "Um terceiro, de 2014, ficou entre 0,7 e 1,1 M☉, e um quarto". Ficou: "Um terceiro, de 2014, ficou entre 0,7 e 1,1 M☉ e metalicidades de 0,005 a 0,04, e um quarto". Motivo: dado concreto da comparação com a literatura que faltava. Fonte: p. 11–12.
16. Parágrafo 19. Estava: "supõe-se um perfil de temperatura da atmosfera, fixa-se a temperatura da superfície". Ficou: "supõe-se um perfil de temperatura da atmosfera, com a troposfera seguindo uma curva adiabática úmida e a estratosfera a temperatura constante, fixa-se a temperatura da superfície". Motivo: descrição da modelagem inversa estava incompleta. Fonte: p. 4.
17. Parágrafo 30. Acrescentado, depois da frase sobre as nuvens: "Como os planetas travados mais afastados giram ainda mais devagar, esse efeito estabilizador se reforça com a distância." Motivo: mecanismo descrito no artigo e ausente da matéria. Fonte: p. 13.
18. Parágrafo 33. Estava: "Modelos tridimensionais da literatura acrescentam uma nuance. [...] o que a traz de 5% a 9% para mais perto". Ficou: "Modelos tridimensionais de Eric Wolf e colegas, de 2017, e da equipe de Kopparapu, de 2016, acrescentam uma nuance. [...] o que a traz de cerca de 5% a 9% para mais perto". Motivo: faltava dizer quais modelos o artigo comparou; o "cerca de" acompanha a conta, que dá de 4,7% a 8,7%. Fonte: p. 12–13 (texto e legenda interna da Fig. 13).
19. Parágrafo 44. Estava: "O artigo cita mais de 4.820 sistemas planetários confirmados e mais de 6.300 exoplanetas." Ficou: "O artigo cita, com base no arquivo de exoplanetas da Nasa, mais de 4.820 sistemas planetários confirmados e mais de 6.300 exoplanetas." Motivo: a fonte da contagem está na nota de rodapé 1. Fonte: p. 1.

### Contexto externo acrescentado

20. Parágrafo 9. Critério da borda externa no trabalho de 1993 (formação de nuvens de CO₂) e valor de 1,67 UA para a estufa máxima no modelo de 1993 (ver item 3). Confirmados no resumo de Kasting, Whitmire e Reynolds (1993) no PubMed ("The outer edge of the HZ is determined by the formation of CO2 clouds [...] Conservative estimates for these distances in our own Solar System are 0.95 and 1.37 AU") e no resumo de Kopparapu et al. (2013) no arXiv ("A conservative estimate for the width of the HZ from this model in our Solar system is 0.95-1.67 AU"; "0.99 AU and 1.70 AU").
21. Parágrafo 33. Prenome "Eric" de E. T. Wolf, primeiro autor de Wolf et al. (2017), citado no artigo só pelo sobrenome. Conhecimento consolidado.

### Metadados

22. editorial.json, fontes: acrescentadas as três referências consultadas na checagem do contexto externo (Kasting et al. 1993, no PubMed; Kopparapu et al. 2013 e Campante et al. 2015, no arXiv).
23. editorial.json, estimativa_palavras: estava 6229; ficou 6428, número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (conhecimento consolidado; quando indicado, conferido em documento primário):

- O arXiv é mantido pela Universidade Cornell (par. 2).
- "Metal" é todo elemento mais pesado que o hélio; [Fe/H] é escala logarítmica, comparada à magnitude dos terremotos (par. 4).
- Composições de [Fe/H] perto de −2 são típicas de estrelas antigas do halo, de aglomerados globulares e de galáxias anãs, formadas de gás pouco enriquecido (par. 4).
- Átomos pesados absorvem fótons com eficiência mesmo em minoria (imagem da neblina) (par. 5).
- PARSEC foi desenvolvido em Pádua e Trieste (par. 6).
- Prenomes de Su-Shu Huang e Michael Hart; Kasting e dois colegas em 1993 (par. 9).
- Kasting et al. (1993): 0,95 a 1,37 UA, conferido no resumo do PubMed; Kopparapu et al. (2013): 0,99 a 1,70 UA, conferido no resumo do arXiv (par. 9).
- A armadilha fria mantém seca a estratosfera; a luz ultravioleta quebra as moléculas de água (par. 10).
- O espalhamento Rayleigh deixa azul o céu (par. 11).
- Lei do inverso do quadrado e imagem da lâmpada (par. 13).
- A estrela jovem emite menos energia, por isso a zona aos 1 bilhão de anos fica mais perto que a do Sol atual (par. 15; coerente com a Fig. 1).
- 1 bar é quase a pressão ao nível do mar (par. 19).
- DACE é um banco de dados da Universidade de Genebra (o endereço citado no artigo é do domínio da universidade) (par. 20).
- Luz visível de 0,4 a 0,7 µm; faixa de 0,25 a 500 µm vai do ultravioleta próximo ao infravermelho distante (par. 20).
- Tipos espectrais F, G, K e M em ordem de temperatura; o Sol é do tipo G; anãs vermelhas são do tipo M (par. 22).
- Oxigênio e magnésio são elementos alfa (par. 24).
- As linhas de absorção de metais se concentram na luz de onda curta (par. 26).
- Na Terra, o ozônio é o principal absorvedor de ultravioleta, e ele não faz parte da atmosfera do modelo (par. 28).
- A Lua está travada pela maré da Terra (par. 30).
- Distâncias de Mercúrio (0,39 UA), Vênus (0,72 UA) e Marte (1,52 UA) (par. 15, 35 e 40; Vênus, Terra e Marte também aparecem na Fig. 7).
- Anãs M são cerca de três quartos das estrelas da Via Láctea; Proxima b orbita a estrela mais próxima do Sol; TRAPPIST-1 é uma anã vermelha com sete planetas de tamanho próximo ao da Terra (par. 42).
- Galáxias anãs ultrafracas são as menos luminosas conhecidas (par. 43).
- 51 Pegasi b, anunciado em 1995 por Michel Mayor e Didier Queloz, foi o primeiro planeta em torno de uma estrela como o Sol (par. 44; o artigo cita só "first extrasolar planet around 51 Pegasi").
- Kepler-444: idade de cerca de 11 bilhões de anos (11,2 ± 1,0) e cinco planetas menores que a Terra, achados pelo telescópio Kepler; conferido no resumo de Campante et al. (2015) no arXiv (par. 44).
- Galileu passou os últimos anos de vida em Arcetri (par. 45).
- Prenome Eric de E. T. Wolf (par. 33).

Confiança média (consolidado na área, mas não conferido em documento primário nesta checagem):

- Gigantes gasosos mais frequentes em estrelas ricas em metais "desde o fim dos anos 1990" e dependência bem mais fraca para planetas pequenos (par. 44). O resumo de Campante et al. (2015) confirma a tendência ("gas-giant hosts [...] tend to be metal-rich"; hospedeiras de planetas pequenos "more diverse"), mas não a data.
- Kepler-444 com [Fe/H] perto de −0,55 e planetas todos perto demais da estrela para a zona habitável (par. 44): o valor de metalicidade veio de resumo de busca; o resumo de Campante et al. só diz "metal-poor" e "compact system".
- Anãs M como alvos mais favoráveis para estudar planetas rochosos temperados; teto usual das anãs M perto de 0,6 massa solar, com 0,65 e 0,75 já na faixa das anãs K (par. 42).
- Estrelas de 1 massa solar nascidas no início da história da Galáxia já deixaram a sequência principal; na Via Láctea, as muito pobres em metais ainda estáveis têm massa menor que a do Sol (par. 17).

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: a metalicidade de Kepler-444 ([Fe/H] perto de −0,55, par. 44) veio de um resumo de busca que cita uma enciclopédia; a data "fim dos anos 1990" para a correlação entre gigantes e metalicidade (par. 44) não foi conferida.
2. Valores lidos em gráficos (não impressos no texto do artigo, todos sinalizados na matéria como leitura da reportagem): par. 6 (1,8 a 2 vezes a luminosidade solar; cerca de 7.200 K; saída da sequência principal por volta de 5 e depois de 10 bilhões de anos, Fig. 1); par. 14 (borda interna de 0,03 a 0,04 UA em 0,1 massa solar e pouco acima de 4 UA, cerca de 4,2 UA, em 2 massas solares, Fig. 6); par. 15 (0,88 e 1,49 UA; 1,34 e 2,16 UA; 0,79 e 1,36 UA, Fig. 7; a releitura com eixos calibrados deu 0,88 e 1,50; 1,35 e 2,17; 0,79 e 1,37, dentro da margem de 0,01 a 0,02 UA declarada); par. 16 (máximo de 74% a 75% perto de 3.900 K; 52% a 54% acima de 4.800 K; 11% a 13% nas curvas ricas, Fig. 8); par. 17 (53% e 45%, Figs. 7 e 8); par. 31 (diferenças residuais de poucos por cento, Fig. 12); par. 35 (11 e 5 bilhões de anos, Fig. 14; largura solar de cerca de 0,6 UA, Fig. 7); par. 37 (perto de 100% por volta de 7.100 K, Fig. A.3; o pico de cerca de 0,98 pertence a uma curva de metalicidade baixa intermediária, não à de −2,2); par. 38 (acima de 1,3 perto de 6.700 K, Fig. A.4); legendas fig08, fig18 e fig19.
3. Inconsistências da fonte (registradas, não resolvidas, nenhuma reproduzida como fato na matéria): 14 metalicidades no texto contra 15 nas figuras (p. 2, 12 e figuras); faixa de busca do vapor até 10⁻¹ contra resultado de 0,25 (p. 6); última frase da Seção 2.4.3 diz que estrelas mais quentes pedem mais vapor, ao contrário da Fig. 4 e da frase anterior (p. 6–7); "for [Fe/H] < 0" repetido com sinais opostos (p. 8); "−0.02 ≲ ∆L/L ≲ −0.02" com limites iguais (p. 11); título do painel superior da Fig. 12 diz 0,2 µm, o texto diz 0,25 µm (p. 11); "269 K ≤ Teq ≤ 169 K" (p. 12); a Seção 5.1 diz que a relação vai para fluxos maiores em [Fe/H] < −0,5, enquanto as Seções 4.2 e 5.2 e as Figs. 11 e 13 mostram fluxos menores (p. 10, 12 e 13); largura "almost 2 times wider" contra 1,6 vez pelos números do próprio texto e cerca de 1,3 vez pela Fig. 7 (p. 14); massa crítica de 1 massa solar repetida para [Fe/H] ≈ −1 e ≈ −2 (p. 14); massa da Terra escrita como 5,972 × 10²⁷ kg, quando o valor que reproduz o coeficiente de 0,51 UA é 5,972 × 10²⁴ kg (p. 14); duração da pré-sequência principal de "hundreds of Gyr" para 0,1 massa solar, incompatível com a Fig. 2 (p. 3); limiares de 4.100 K e 4.200 K, 5.000 K e 4.500 K para o mesmo fenômeno (p. 8, 10, 11 e 13); "≤ 10%" no texto contra cerca de 13% na Fig. 8 (p. 7 e 15); luminosidade solar de 3,85 × 10³³ erg/s dita calculada da irradiância, que dá 3,82 × 10³³ (p. 2); 5.772 K na Tabela 1 contra 5.780 K na Eq. 2 (p. 2 e 4).
4. Inconsistência possível entre figuras (leitura, não resolvida): na Fig. 1, a trilha de 1 massa solar e Z = 0,0001 aparece entre 7.200 K e 7.300 K com 1 bilhão de anos, no limite ou pouco acima da validade da fórmula de Kopparapu (7.200 K), mas as Figs. 7 e 12 incluem esse modelo. A matéria escreve "por volta de 7.200 kelvins" como leitura aproximada.
5. Convenção do CO₂: o artigo iguala 5,2 × 10⁻⁴ bar a 330 ppm (p. 4). Em fração de volume sobre 1 bar daria cerca de 520 ppm; 330 ppm em volume equivalem a cerca de 519 ppm em massa (330 × 44/28), o que sugere convenção de massa herdada de Kopparapu et al. (2013). A matéria reproduz a fonte sem comentar.
6. Estágio de publicação: aceito pela Astronomy & Astrophysics em 25 de novembro de 2026 (recebido em 4 de agosto), sem volume, página nem DOI da revista; a matéria não diz "publicado". O PDF tem cabeçalho de provas e a data de 3 de dezembro de 2026 impressa no cabeçalho; texto, números e figuras podem mudar até a versão final. Conferir o DOI da revista quando sair e, se houver nova versão no arXiv, refazer a checagem.
7. Licença e direitos das figuras: CC BY 4.0, segundo o registro do arXiv da versão v1; as 19 imagens foram recortadas dessa versão e levam o crédito padronizado. A versão final da revista pode ter licença ou figuras diferentes. Na Fig. 7 original, o rótulo do eixo horizontal encosta na borda (característica do arquivo dos autores). O registro do arXiv diz "15 figures"; o PDF tem 15 figuras no corpo e 4 no apêndice.
8. Inferências da redação (sinalizadas como tal na matéria): a leitura de que a Fig. 8 compara estrelas de mesma massa (par. 17); o máximo de 75% "nas menores anãs vermelhas da grade, pouco acima de um décimo da massa do Sol" (par. 16); "o efeito máximo é só algumas vezes maior que o ruído do método" (par. 25); a consequência prática para quem classifica exoplanetas (par. 32); a imagem do Sol empobrecido como experimento mental (par. 1 e 17); a menção ao ozônio (par. 28).
9. Endereços: a ferramenta de leitura de páginas não alcançou arxiv.org nesta checagem, mas as mesmas páginas (resumos de Kopparapu et al. 2013 e de Campante et al. 2015) abriram por acesso direto; o resumo de Kasting et al. (1993) foi lido no PubMed. O texto integral desses três trabalhos não foi consultado. Nenhum endereço citado na matéria ficou sem conferência.
10. Versão conferida: arXiv:2612.02692v1, enviada em 1º de dezembro de 2026, PDF de 17 páginas.

## 5. Contas refeitas

- Teor de metais em relação à referência solar adotada (Z = 0,017): 0,017 ÷ 0,0001 = 170 vezes menos; 0,06 ÷ 0,017 = 3,53, "cerca de 3,5 vezes" mais. Em [Fe/H]: log₁₀(0,0001 ÷ 0,017) = −2,23 e log₁₀(0,06 ÷ 0,017) = +0,55, coerentes com −2,2 e +0,5.
- [Fe/H] = −0,3: 10^(−0,3) = 0,50, "pelo menos metade dos metais do Sol". [Fe/H] = −2: 10^(−2) = 1/100, "cem vezes menos".
- Raio solar: 6,96 × 10¹⁰ cm = 6,96 × 10⁸ m = 696 mil km.
- Luminosidade solar: 3,85 × 10³³ erg/s × 10⁻⁷ J/erg = 3,85 × 10²⁶ W.
- Constante solar: 1,36 × 10⁶ erg s⁻¹ cm⁻² = 1,36 × 10⁶ × 10⁻⁷ J ÷ 10⁻⁴ m² = 1.360 W/m².
- Luminosidade solar a partir da irradiância: 4π × (1,496 × 10¹³ cm)² × 1,36 × 10⁶ = 3,82 × 10³³ erg/s (o artigo dá 3,85 × 10³³).
- 340 K em Celsius: 340 − 273,15 = 66,85 °C, "uns 67 °C".
- Grade de massas: de 0,10 a 0,20 em passos de 0,02 são 6 valores; de 0,25 a 2,00 em passos de 0,05 são (2,00 − 0,25) ÷ 0,05 + 1 = 36; total de 42.
- Fig. 1 (leitura): log(L/L☉) ≈ 0,25 → 10^0,25 = 1,78; log(L/L☉) ≈ 0,30 → 10^0,30 = 2,0; "entre 1,8 e 2 vezes".
- Mercúrio contra a borda interna de 0,1 massa solar: 0,387 ÷ 0,035 ≈ 11, "umas dez vezes menos".
- Fig. 7 (leitura): borda interna 1,348 ÷ 0,877 = 1,54 (cerca de 53% a 54% mais longe); borda externa 2,175 ÷ 1,498 = 1,45 (45%).
- Lâmpada ao dobro da distância: fluxo ∝ 1/d², 1 ÷ 2² = 1/4.
- Afastar a zona em 75% com o mesmo fluxo: d ∝ √L, então L ∝ d², 1,75² = 3,06, "umas três vezes mais luminosa".
- Dispersão em distância e em fluxo: S ∝ 1/d², logo ΔS/S ≈ 2 × Δd/d; 1% em distância vira 2% em fluxo.
- Luminosidade 10% menor: √0,90 = 0,949, distância cerca de 5% menor ("uns 5%").
- Modelos 3-D com fluxo 10% a 20% maior: 1/√1,10 = 0,953 (4,7% mais perto) e 1/√1,20 = 0,913 (8,7% mais perto), "de cerca de 5% a 9%".
- Coeficiente adiabático: κ = Rg × Γ ÷ (µ × g) = 8,314 × 0,0065 ÷ (0,01802 × 9,81) = 0,306, "0,31".
- Temperatura interna de 35 K: σT⁴ = 5,67 × 10⁻⁸ × 35⁴ = 0,085 W/m², da ordem do fluxo de calor médio do interior da Terra.
- CO₂: 5,2 × 10⁻⁴ bar ÷ 1 bar = 520 ppm em volume; 330 ppm × 44 ÷ 28 = 519 ppm em massa.
- Vapor: 0,026 de razão de mistura = 2,6% das moléculas.
- Evolução da zona: de 500 milhões a 4 bilhões de anos são 3,5 bilhões; 25% menos tempo = 3,5 × 0,75 = 2,625, "algo como 2,6 bilhões de anos".
- Largura da zona: 2,1 − 1,3 = 0,8 UA; 0,8 ÷ 0,5 = 1,6; pela Fig. 7, 1,498 − 0,877 = 0,62 UA e 0,8 ÷ 0,62 ≈ 1,3.
- Variação relativa: +1,0 equivale a 1 + 1,0 = 2 vezes a distância solar ("o dobro"); +1,3 equivale a 2,3 vezes ("mais de duas vezes").
- Tempo de travamento: τ ∝ d⁶; dobrar a distância dá 2⁶ = 64.
- Raio de travamento em 0,1 massa solar: 0,51 × 0,1^(1/3) = 0,51 × 0,464 = 0,237, "0,24 UA".
- Coeficiente de 0,51 UA da Eq. 8 refeito pela Eq. 7 (Q = 100; τ = 4 bilhões de anos = 1,262 × 10¹⁷ s; R = 6,378 × 10⁶ m; ω = 7,2722 × 10⁻⁵ rad/s; M★ = 1,989 × 10³⁰ kg): com a massa da Terra de 5,972 × 10²⁴ kg, d = [τ G R³ M★² ÷ (Q ω Mp)]^(1/6) = 7,64 × 10¹⁰ m = 0,511 UA; com 5,972 × 10²⁷ kg, o resultado não bate.
- Pressão: 1 atm = 1,013 bar, "quase a pressão do ar ao nível do mar".

## 6. Figuras

Todas as 19 imagens foram abertas e comparadas com a legenda original e com a legenda em português. Nenhuma legenda cita outra figura pelo número do artigo; os 19 créditos seguem o formato "Crédito: Ciabattini et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.02692 · CC BY 4.0"; rótulos e páginas conferem com o PDF.

- fig01 (Fig. 1, p. 3): legenda fiel (três painéis, idade de 1 milhão a cerca de 14 bilhões de anos, 15 metalicidades na barra, estrela vermelha do Sol atual). Marcador depois do par. 5, junto do par. 6, que descreve a figura. Mantido.
- fig02 (Fig. 2, p. 3): legenda fiel. Marcador junto do par. 8 (identificação da sequência principal). Mantido.
- fig03 (Fig. 3, p. 4): legenda fiel; o perfil amarelo é o de maior razão de mistura (topo da barra) e a faixa convectiva começa perto de 0,3 bar. Marcador junto do par. 21. Mantido.
- fig04 (Fig. 4, p. 5): legenda fiel (0,25 a 2.600 K; cerca de 0,01 na ponta quente, onde a curva termina perto de 7.100 K). Marcador junto do par. 22. Mantido.
- fig05 (Fig. 5, p. 5): legenda fiel (quatro temperaturas, razão 0,026, linhas cheias e tracejadas, quadro de 280 a 350 K). Marcador junto do par. 23. Mantido.
- fig06 (Fig. 6, p. 6): legenda fiel. Marcador junto do par. 14. Mantido.
- fig07 (Fig. 7, p. 6): legenda fiel; eixos conferidos (Terra lida em 1,000 UA e Marte em 1,52 UA). Marcador depois do par. 1, cuja cena é a desta figura. Mantido.
- fig08 (Fig. 8, p. 7): legenda corrigida (item 9). Marcador junto do par. 16. Mantido.
- fig09 (Fig. 9, p. 8): legenda fiel (pontos de −2,2 até cerca de 1,03; linha cinza da igualdade). Marcador junto do par. 25. Mantido.
- fig10 (Fig. 10, p. 9): legenda fiel. Marcador depois do par. 26, que trata dos espectros. Mantido.
- fig11 (Fig. 11, p. 10): legenda fiel (fluxo decrescente para a direita, temperatura no eixo vertical, linha cinza do travamento). Marcador depois do par. 29. Mantido.
- fig12 (Fig. 12, p. 11): legenda fiel; ela evita o número do título do painel superior (0,2 µm, divergente do texto). Marcador depois do par. 31. Mantido.
- fig13 (Fig. 13, p. 12): legenda fiel. Marcador depois do par. 33. Mantido.
- fig14 (Fig. 14, p. 13): legenda fiel. Marcador entre os par. 34 e 35, que tratam da figura. Mantido.
- fig15 (Fig. 15, p. 14): legenda fiel (órbitas à esquerda da linha pontilhada travadas após 4 bilhões de anos). Marcador depois do par. 40, junto do par. 41 (massas M1 e M2). Mantido.
- fig16 (Fig. A.1, p. 17): legenda fiel (curvas terminam perto de 1 a 1,25 massa solar). Marcador junto do par. 36. Mantido.
- fig17 (Fig. A.2, p. 17): legenda fiel (curvas terminam perto de 0,8 a 1 massa solar). Marcador depois do par. 36, que trata também dos 10 bilhões de anos. Mantido.
- fig18 (Fig. A.3, p. 17): legenda fiel ("perto de 100%" confere com o pico de cerca de 0,98). Marcador depois do par. 37. Mantido.
- fig19 (Fig. A.4, p. 17): legenda fiel (curva mais pobre chega a cerca de 1,35). Marcador depois do par. 38. Mantido.

Nenhum marcador precisou ser movido.
