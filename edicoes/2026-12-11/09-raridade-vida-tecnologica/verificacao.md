# VERIFICAÇÃO — matéria 09 (raridade da vida tecnológica no modelo de Carter) · edição de 11 de dezembro de 2026

Checagem adversarial feita em 12 de dezembro de 2026 contra o PDF integral do preprint (arXiv:2612.04955v1, 17 páginas), a página do resumo no arXiv e o post do Astrobiology.com de 11 de dezembro de 2026; "p. N" é a página N do PDF da versão v1, que coincide com o número impresso no rodapé.

## 1. Quanto foi conferido

- materia.md: cerca de 205 afirmações conferidas (números, unidades, datas, nomes, periódicos, atribuições, relações de causa e efeito e as 15 citações diretas), parágrafo a parágrafo, dos 45 parágrafos.
- figuras.json: cerca de 30 afirmações (3 legendas, 3 textos alternativos, rótulos, páginas, legendas originais e créditos), com cada imagem aberta e comparada ao PDF.
- editorial.json: cerca de 20 afirmações (título, linha fina, chamada, fontes e contagem de palavras).
- fonte.json: cerca de 20 campos (autoria, identificadores, datas, licença, categorias, código e origem das figuras); nenhum erro.
- Total: cerca de 275 afirmações.
- Saldo: 6 erros ou imprecisões corrigidos, 8 suavizações, 2 acréscimos de completude, nenhum contexto externo novo e 5 ajustes de metadados.
- Validadores depois das correções: materia APROVADO (5.602 palavras, 45 parágrafos, 3 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO; fonte APROVADO. O campo estimativa_palavras foi regravado com 5602.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 6. Estava: "Mesmo nesse caso, as taxas mais favoráveis dão 'pouco apoio' à ideia de que a vida tecnológica seja comum." Ficou: "Mesmo nesse caso, as taxas homogêneas mais favoráveis, iguais em todas as etapas, dão 'pouco apoio' [...]". Motivo: a citação suprimia a condição. O resumo diz "even best-case homogeneous rates provide little support for commonness"; as taxas mais favoráveis sem essa restrição dão tetos de 0,471 a 0,917, que o próprio autor declara inconclusivos (p. 1 e p. 10).
2. Parágrafo 37. Estava: "Na tabela, a coluna da faixa intermediária destoa de todas as outras. Basta subir um degrau, para k = 2 [...]". Ficou: "Na tabela, a coluna da faixa intermediária e, a partir de três etapas, a de k = 1 destoam das demais. Basta subir mais um degrau, para k = 2 [...]". Motivo: na Tabela 3 a coluna k = 1 vai de 0,269 a 0,816 para três a seis etapas, valores da mesma ordem da faixa intermediária, e o artigo estende o C2 de tempo total a k = 1 quando N ≥ 3 (p. 9 e p. 10).
3. Parágrafo 25. Estava: "[...] o teto sem extinções é de 3,26 × 10⁻¹¹. Com um recuo de um degrau por bilhão de anos, cai para 8,19 × 10⁻¹³ [...]". Ficou: "[...] o teto sem extinções é de 3,26 × 10⁻¹¹. O autor calculou então a probabilidade exata de uma cadeia com todas as etapas no ritmo máximo e recuos de um degrau por vez. Com um recuo por bilhão de anos, ela cai para 8,19 × 10⁻¹³ [...]". Motivo: os valores com recuos são "exact phase-type absorption probabilities" de uma cadeia com taxa de avanço constante e recuo constante ao degrau vizinho (legenda da Tabela 2, p. 8), e não o teto sobre a família; o texto os apresentava como continuação do teto.
4. Parágrafo 12. Estava: "esses trabalhos [...] sofrem de duas limitações persistentes". Ficou: "esbarram em uma de duas limitações persistentes, ou nas duas". Motivo: o artigo diz que a literatura é limitada "by either L1 [...] L2 [...] or both" (p. 1 e p. 2).
5. Parágrafo 44. Estava: "os termos mais incertos, os que tratam da fração de planetas com vida em que surgem inteligência e tecnologia". Ficou: "os que tratam das frações de planetas em que surgem vida, inteligência e tecnologia". Motivo: a cadeia do modelo começa na ausência de vida e inclui a abiogênese (p. 3), portanto toca também o termo da origem da vida.
6. Legenda da fig01. Estava: "menor a chance de a vida tecnológica surgir [...]; com seis etapas e k = −4, o teto cai a cerca de 10 elevado a −29". Ficou: "menor o teto da chance de a vida tecnológica surgir [...]; com seis etapas e k = −4, o teto cai a 3,43 × 10⁻²⁹". Motivo: o gráfico mostra limites superiores ("upper bounds", legenda da Figura 1, p. 7), e o valor da Tabela 1 é 3,43 × 10⁻²⁹, ou 10 elevado a −28,5, 3,4 vezes acima de 10⁻²⁹ (p. 6).

### Suavização

7. Parágrafo 9. Estava: "Desde a década passada, a ideia de Carter virou alvo de estatística formal." Ficou: "Desde a década passada, a ideia de Carter ganhou tratamentos bayesianos formais." Motivo: o próprio modelo de Carter (1983) já era probabilístico; o que o artigo situa a partir de 2012 são as análises bayesianas (p. 1 e p. 2).
8. Parágrafo 14. Estava: "O novo preprint transporta a mesma ferramenta para a biologia." Ficou: "O novo preprint se inspira nesses desenvolvimentos para atacar o problema biológico." Motivo: o artigo diz "inspired by recent theoretical developments in the quantification of cosmological fine-tuning" (p. 2), não que reaproveita a mesma ferramenta.
9. Parágrafo 17. Estava: "O próprio preprint lembra seu uso em genética de populações." Ficou: "Entre as referências do preprint há trabalhos sobre seu uso em genética de populações." Motivo: o texto do artigo só cita as referências 24 e 25, cujos títulos tratam de genética de populações (p. 3 e p. 17).
10. Parágrafo 23. Estava: "cada número de etapas vira uma reta [...]. A inclinação de cada reta é o próprio N." Ficou: "vira quase uma reta [...]. A inclinação de cada uma é, aproximadamente, o próprio N." Motivo: o artigo fala em "approximately linear trend of slope N for k ≤ −1" (p. 5).
11. Parágrafo 37. Estava: "A região em que a vida tecnológica teria chance razoável de surgir dentro da janela forma um corredor estreito [...]". Ficou: "A região em que o teto deixa de ser ínfimo forma um corredor estreito [...]". Motivo: um teto da ordem de 1 não indica chance razoável; o artigo diz que esses valores "neither certify rarity nor support commonness" (p. 10).
12. Parágrafo 38. Estava: "o artigo testa os melhores casos com taxas iguais em todas as etapas". Ficou: "o artigo testa casos com taxas iguais em todas as etapas, inclusive os mais favoráveis". Motivo: a paridade exata do tempo total (0,088 a 0,124) não é o melhor caso; o melhor caso homogêneo vem em seguida (0,135 a 0,310 e 0,345) (p. 10).
13. Parágrafo 39. Estava: "descartar o C2 de tempo total fica fora do alcance de qualquer limite probabilístico". Ficou: "fica fora do alcance dos limites puramente probabilísticos do método". Motivo: o artigo diz "remains outside purely probabilistic upper bounds" no seu quadro, sem generalizar para qualquer limite (p. 10).
14. Parágrafo 40. Estava: "Mills e seus colegas argumentaram, em 2025, que as etapas podem ter sido destravadas por mudanças no próprio planeta, como o aumento do oxigênio, em vez de dependerem apenas de eventos intrinsecamente improváveis." Ficou: "[...] destravadas por mudanças no próprio planeta, com a abertura sucessiva de novas janelas ambientais de habitabilidade, em vez de dependerem de eventos intrinsecamente improváveis." Motivo: o preprint de Díaz-Pachón fala só em "planetary and geochemical gating" (p. 11); o exemplo do oxigênio não está na fonte nem no resumo de Mills e colegas conferido no arXiv, que fala em "sequential opening of new global environmental windows of habitability" e numa alternativa "where there are no hard steps" (daí a retirada de "apenas").

### Completude

15. Parágrafo 26. Acrescentado: "Na conclusão, o autor resume que taxas fixas de catástrofe rebaixam as probabilidades de forma algébrica, segundo uma potência de µ. Pelas contas da reportagem, passar a taxa de 20 para 100 divide a probabilidade de seis etapas por cerca de 3.100, quase exatamente 5 elevado a 5." Motivo: o efeito "algebraically in µ" consta da conclusão (p. 10) e da prova do Teorema 4, com limite proporcional a 1/µ elevado a N−1 (p. 14); a conta usa a Tabela 2 (p. 8).
16. Parágrafo 32. Acrescentado: "Por isso o corolário vale para cadeias só de avanço ou com recuos bem mais raros que os avanços." Motivo: o artigo restringe o Corolário 1 a "pure-forward dynamics (or the weak-extinction regime µ ≪ λk)" (p. 8).

### Contexto externo acrescentado

Nenhum. A única informação externa nova entrou para substituir outra (item 14).

### Metadados

17. editorial.json, linha_fina. Estava: "preprint calcula chances ínfimas para etapas lentas ou rápidas". Ficou: "preprint calcula tetos ínfimos de probabilidade para etapas lentas ou rápidas". Motivo: o artigo calcula limites superiores, não as chances em si (p. 1 e p. 4).
18. editorial.json, chamada_redes. Estava: "a chance de ela surgir na janela habitável da Terra despenca". Ficou: "o teto da chance de ela surgir na janela habitável da Terra despenca". Motivo: o mesmo do item 17.
19. figuras.json, legenda da fig02. Estava: "O mesmo cálculo, agora com catástrofes que empurram a vida um degrau para trás. As linhas cheias repetem o cenário sem extinções [...]". Ficou: "Chance de a vida tecnológica surgir na janela habitável da Terra quando catástrofes podem empurrá-la um degrau para trás, com todas as etapas avançando no mesmo ritmo. As linhas cheias mostram o cenário sem extinções [...]". Motivo: a legenda dependia da figura anterior para fazer sentido; o gráfico usa taxa de avanço constante, como diz a legenda original (p. 9).
20. figuras.json, legenda da fig03. Estava: "O teto de probabilidade para ritmos evolutivos mais rápidos [...] A primeira coluna é a faixa [...] Nas colunas seguintes, as etapas ficam cada vez mais rápidas; em k = 2 [...]". Ficou: "Teto da probabilidade de completar N grandes transições evolutivas (de 1 a 6, nas linhas) dentro da janela habitável da Terra, para ritmos intermediários e rápidos. A primeira coluna de valores [...] Nas colunas seguintes, cada etapa tem um piso de velocidade cada vez mais alto: em k = 1, o teto vai de 0,02 a 0,82; em k = 2 [...]". Motivo: a primeira coluna da tabela é a de N; a faixa intermediária não é de ritmos "mais rápidos"; faltava a coluna k = 1 (Tabela 3, p. 9).
21. editorial.json: estimativa_palavras de 5483 para 5602 (número do validador); acrescentada às fontes a página do resumo de Mills e colegas no arXiv (arXiv:2408.10293), consultada para o item 14.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado; os marcados com busca foram confirmados nesta checagem):

1. Brandon Carter, físico teórico australiano (conhecimento consolidado).
2. A expressão "princípio antrópico" foi cunhada por Carter num simpósio em Cracóvia, em 1973, nas comemorações dos 500 anos de Copérnico, e publicada em 1974 (busca: catálogo dos anais do IAU Symposium 63, "Copernicus Symposium II", Cracóvia, 10 a 12 de setembro de 1973, Reidel, 1974; nota editorial de George Ellis na *General Relativity and Gravitation*, 2011). A referência 1 do artigo confirma o volume de 1974.
3. *Philosophical Transactions* publicada pela Royal Society desde 1665; arXiv mantido pela Universidade Cornell.
4. Sequência principal como fase de fusão de hidrogênio em hélio no núcleo; o Sol, com cerca de 4,6 bilhões de anos, perto da metade dessa fase; Terra com cerca de 4,54 bilhões de anos.
5. *Homo sapiens* com cerca de 300 mil anos (base dos 2,6 segundos do relógio).
6. Vocabulário bayesiano (prior, verossimilhança, posterior, fator de Bayes), prior uniforme e log-uniforme e a impossibilidade de um prior uniforme num intervalo infinito.
7. Distribuição exponencial sem memória, a mesma do decaimento radioativo; estado absorvente.
8. Agner Krarup Erlang, engenheiro e matemático dinamarquês, estudou o tráfego da companhia telefônica de Copenhague no início do século XX; Edwin Jaynes era físico; *Ars Conjectandi* (1713) é de Jacob Bernoulli.
9. Cerca de 10⁸⁰ átomos no Universo observável (estimativa usual, entre 10⁷⁸ e 10⁸²).
10. Mega-Sena: aposta simples de 6 números entre 60, com 50.063.860 combinações.
11. Extinção do fim do Permiano como a mais devastadora; a do fim do Cretáceo eliminou os dinossauros não avianos; nenhuma das duas eliminou eucariontes ou multicelulares.
12. Equação de Drake (1961), do radioastrônomo Frank Drake; busca de tecnoassinaturas. A matéria não liga o autor à equação (o PDF não a cita).
13. Definição de grandes transições evolutivas como saltos na organização ou na transmissão de informação, sem nomear Maynard Smith e Szathmáry, que o PDF não cita.

Confiança média:

14. "Algumas dessas transições parecem ter ocorrido uma única vez em toda a história da Terra" (vale para a eucariogênese e, até onde se sabe, para a origem da vida; a multicelularidade surgiu várias vezes, por isso o texto diz "algumas" e "parecem").
15. Resultado clássico do modelo dos passos difíceis: condicionadas ao sucesso, as etapas se espalham pelo prazo e a última cai não muito antes do fim da janela (literatura do modelo; a matéria não o atribui ao preprint).
16. Mills e colegas propõem a abertura sucessiva de janelas ambientais de habitabilidade como alternativa aos passos difíceis (confirmado no resumo da versão preprint, arXiv:2408.10293; a publicação na *Science Advances* em 2025 consta da referência 37 do PDF, mas não foi conferida no site da revista).
17. Ajuste fino: várias constantes parecem cair em faixas estreitas compatíveis com a vida (formulação com "parecem").
18. Tese de Snyder-Beattie "defendida" em Oxford em 2019: a referência 34 dá Universidade de Oxford, 2019; "defendida" é leitura da reportagem.

## 4. Pendências para o editor humano

1. Estágio de publicação: preprint v1, sem revisão por pares; números, teoremas e figuras podem mudar numa versão futura ou na versão de revista. A página do arXiv indicava o DOI 10.48550/arXiv.2612.04955 como "pending registration" no momento do download; na auditoria final, em 12 de dezembro de 2026, o link https://doi.org/10.48550/arXiv.2612.04955 já resolvia (redireciona para a página do resumo no arXiv).
2. Versão conferida: v1, enviada em 3 de dezembro de 2026.
3. Inconsistência da fonte (p. 5): o artigo diz que a esterilização cósmica foi estimada "with rate µx0 at least one in a billion years with 99.9% confidence", citando Tegmark e Bostrom (2005). O resumo do trabalho de Tegmark e Bostrom (versão arXiv astro-ph/0512204, conferido por busca) fala em limite superior de um evento por bilhão de anos, com 99,9% de confiança. A frase do preprint parece invertida ou ambígua; a matéria não reproduz o número.
4. Diferença de redação na fonte: o texto diz que em k = 2 o limite cai "below 2.38 × 10⁻¹¹" (p. 10 e p. 11), mas na Tabela 3 esse é o próprio valor máximo (N = 6). A matéria escreve "no máximo 2,38 × 10⁻¹¹".
5. Unidade das taxas de recuo: o artigo não escreve a unidade de µ; "cinco recuos por bilhão de anos" e "um tombo a cada 200 milhões de anos" são inferência da reportagem a partir da unidade de tempo adotada (bilhões de anos, p. 5). Vale também para a legenda da fig02.
6. Os valores com recuos (Tabela 2) são probabilidades exatas de uma cadeia específica, não supremos demonstrados sobre a família; a matéria agora os descreve assim (item 3 da seção 2).
7. Juízo do autor: chamar de "pequena demais" uma probabilidade de até 0,345 (cerca de uma em três) para sustentar a abundância é avaliação de Díaz-Pachón (p. 10); a matéria a atribui a ele entre aspas.
8. Licença e direitos das figuras: CC BY-NC-ND 4.0 (atribuição, uso não comercial, sem derivações). As duas figuras e a Tabela 3 entram inteiras, sem corte de painéis nem retoque, só isoladas da página; se a newsletter ou o blog tiverem receita (anúncios, assinatura paga, patrocínio), avaliar se o uso continua não comercial.
9. Inferências e contas da redação, sinalizadas no texto ("pelas contas da reportagem", "montado pela reportagem"): o relógio de 24 horas, a idade da janela (há 740 milhões de anos, daqui a 960 milhões), as comparações com a Mega-Sena e com os átomos do Universo, as razões entre valores das tabelas e o "quase exatamente 5 elevado a 5".
10. Marcos da janela: 3,8 e 5,5 bilhões de anos e a vida do Sol de 10 bilhões de anos são aproximações que o autor adota de outros estudos (p. 5). A data em que o ozônio passou a proteger a vida avançada (há cerca de 740 milhões de anos, no relógio da matéria) é a escolha do artigo; a reportagem não conferiu outras estimativas.
11. Afiliação: o PDF não informa a instituição do autor; a matéria não a menciona.
12. Uso de IA declarado nos agradecimentos (p. 15), com o nome "Gemini Neon" como consta no PDF.
13. Local do simpósio de 1973: os anais do IAU Symposium 63 dão Cracóvia; um histórico do princípio antrópico encontrado na busca situa a palestra em Varsóvia. Mantida Cracóvia, a partir do catálogo dos anais.
14. Grafias erradas nas referências do PDF ("M. S. Longhair", "Amededo Balbi", "Ren Asmussen"): não reproduzidas na matéria.
15. Valores lidos em gráficos: nenhum. Todos os números da matéria e das legendas vêm do texto ou das tabelas do artigo.
16. Endereços que não abriram: nenhum.
17. Postagem curta no limite: 848 palavras contando tudo o que o editor cola (corpo, intertítulo, linha da revista e "Saiba mais"), a duas do teto de 850. Qualquer acréscimo na postagem exige corte equivalente.
18. Atribuição na postagem: a ficha da edição pedia "escreve Díaz-Pachón", mas o validador exige a forma "escreveu Díaz-Pachón no artigo" para a citação da postagem; ficou a forma do validador.

## 5. Contas refeitas

- Relógio de 24 horas (10 bilhões de anos = 24 h, a partir da formação da Terra): 3,8 ÷ 10 × 24 = 9,12 h = 9h07; 4,54 ÷ 10 × 24 = 10,896 h = 10h54; 5,5 ÷ 10 × 24 = 13,2 h = 13h12. Confere.
- 300 mil anos no relógio: 300.000 ÷ 10.000.000.000 × 86.400 s = 2,59 s ≈ 2,6 s. Confere.
- Intervalos no relógio: 10h54 − 9h07 = 1h47 ("pouco menos de duas horas"); 13h12 − 10h54 = 2h18 ("pouco mais de duas"). Confere.
- Janela em datas: 4,54 − 3,8 = 0,74 bilhão de anos atrás; 5,5 − 4,54 = 0,96 bilhão de anos no futuro. Confere.
- Taxas e esperas: λk = 10 elevado a (k−1) por bilhão de anos; k = 0 → 0,1 → espera média de pelo menos 10 bilhões de anos; k = −4 → 10⁻⁵ → 10⁵ bilhões = 10¹⁴ anos = 100 trilhões; k = 1, 2, 3 → 1, 10, 100 por bilhão → no máximo 1 bilhão, 100 milhões e 10 milhões de anos. Confere.
- Tabela 1 recalculada com a fórmula exata da Gama (eq. 20, p. 13): 0,107; 1,70 × 10⁻⁵; 2,81 × 10⁻⁷; 3,26 × 10⁻¹¹; 1,82 × 10⁻³; 2,18 × 10⁻⁴; 2,10 × 10⁻⁵; 0,0495 conferem. Para 3,43 × 10⁻²⁹ (N = 6, k = −4) a fórmula perde precisão numérica; aproximação usada: 10⁻³⁰ × (5,5⁶ − 3,8⁶) ÷ 720 = 10⁻³⁰ × (27.680,6 − 3.010,9) ÷ 720 = 3,43 × 10⁻²⁹. Confere.
- "Menos de duas chances em 100 mil": 1,70 × 10⁻⁵ = 1,7 em 100.000. "Perto de três em 10 milhões": 2,81 × 10⁻⁷ = 2,81 em 10.000.000. Confere.
- Mega-Sena: C(60, 6) = 50.063.860; p = 1,997 × 10⁻⁸; p² = 3,99 × 10⁻¹⁶; p³ = 7,97 × 10⁻²⁴; p⁴ = 1,59 × 10⁻³¹. 3,43 × 10⁻²⁹ fica entre p⁴ e p³ (entre três e quatro vitórias seguidas). Confere.
- C1 com uma etapa: e⁻³⁸ (3,8 × 10) = 3,14 × 10⁻¹⁷ ("cerca de 3 × 10⁻¹⁷"); e⁻³⁸⁰ (3,8 × 100) = 10 elevado a −165,03 = 9,29 × 10⁻¹⁶⁶ ("cerca de 9 × 10⁻¹⁶⁶"). Conferem com a Tabela 3.
- Loteria em C1: 3,14 × 10⁻¹⁷ fica entre p² e p³ (entre duas e três vitórias); log₁₀(9,29 × 10⁻¹⁶⁶) ÷ log₁₀(p) = −165,03 ÷ −7,70 = 21,4 (entre 21 e 22 vitórias). Confere.
- 2,38 × 10⁻¹¹: 1 ÷ 2,38 × 10⁻¹¹ = 4,2 × 10¹⁰ ("uma chance em 42 bilhões"); p ÷ 2,38 × 10⁻¹¹ = 839 ("umas 840 vezes menos provável"). Confere.
- k = 3: o maior valor é 6,22 × 10⁻¹⁵⁵ < 10⁻¹⁵⁴. Confere.
- Átomos: (10⁻⁸⁰)² = 10⁻¹⁶⁰; 10⁻¹⁶⁰ ÷ 9,29 × 10⁻¹⁶⁶ = 1,08 × 10⁵ ("umas cem mil vezes menor"). Confere.
- Efeito dos recuos (N = 6, k = −1): 3,26 × 10⁻¹¹ ÷ 8,19 × 10⁻¹³ = 39,8 ("cerca de 40 vezes"); 3,26 × 10⁻¹¹ ÷ 5,42 × 10⁻¹⁶ = 60.148 ("umas 60 mil"); 3,26 × 10⁻¹¹ ÷ 1,70 × 10⁻²² = 1,92 × 10¹¹ ("quase 200 bilhões"). Confere.
- Recuo de taxa 5: 1 ÷ 5 bilhão de anos = 200 milhões de anos. Confere.
- Novo (item 15): N = 6, de µ = 20 para µ = 100, nas três linhas da Tabela 2: 5,31 × 10⁻¹⁹ ÷ 1,70 × 10⁻²² = 3.124; o mesmo em k = −2 e k = −3. 5⁵ = 3.125. Confere.
- Regime severo, k = −1: 1 ÷ λ = 1 ÷ 10⁻² = 100 recuos por bilhão de anos, um a cada 10 milhões de anos; N = 6, n = 5: (N + n)(k − 1) = 11 × (−2) = −22; limite b × λ¹¹ = 5,5 × 10⁻²², da mesma ordem de 1,70 × 10⁻²². Confere.
- Condição do Teorema 2 em k = 0: 3,8 × e^(0,1 × 1,7) = 3,8 × 1,185 = 4,50 ≤ 5,5. λcrit = ln(5,5 ÷ 3,8) ÷ 1,7 = 0,3698 ÷ 1,7 = 0,2175; 1 ÷ 0,2175 = 4,60 bilhões de anos. Confere.
- Tetos em λcrit: 6,02 × 10⁻³ (N = 5) e 1,26 × 10⁻³ (N = 6), recalculados; 1 ÷ 6,02 × 10⁻³ = 166 ("uma em 170"); 1 ÷ 1,26 × 10⁻³ = 794 ("uma em 800"); 1 ÷ 0,0495 = 20,2 ("uma em 20"). Confere.
- Tabela 3 recalculada (eq. 10 e eq. 13): faixa intermediária 0,680; 0,917; 0,905; 0,798; 0,642; 0,471; k = 1 de 0,0224 a 0,816; k = 2 de 3,14 × 10⁻¹⁷ a 2,38 × 10⁻¹¹; k = 3 de 9,29 × 10⁻¹⁶⁶ a 6,22 × 10⁻¹⁵⁵. Confere.
- Paridade exata (λ = N ÷ 10): 0,107; 0,124; 0,122; 0,112; 0,101; 0,088 para N = 1 a 6 (faixa 0,088 a 0,124, pico em N = 2). Confere.
- Gama ótima em [0,1; 1]: 0,135; 0,198; 0,244; 0,283; 0,310; 0,287 para N = 1 a 6 (faixa 0,135 a 0,310; 0,287 em N = 6 é o limite inferior citado); ótimo sem restrição em N = 6, λ = 6 × 0,2175 = 1,305: 0,345 ("cerca de uma chance em três"). Confere.
- Faixa fixa com N grande: 5,38 × 10⁻² (N = 10), 5,99 × 10⁻⁴ (N = 15), 1,45 × 10⁻⁶ (N = 20). Confere.
- "Mais de quatro décadas" e "mais de quarenta anos": 2026 − 1983 = 43. "Nove anos depois": 1983 − 1974 = 9. Confere.
- "Números com mais de 150 zeros após a vírgula" (legenda da fig03): 6,22 × 10⁻¹⁵⁵ tem 154 zeros depois da vírgula. Confere.

## 6. Figuras

- fig01 (Figure 1, p. 7): imagem inteira, eixos, cores e marcadores conferidos com o PDF. Legenda corrigida (item 6). Texto alternativo correto. Marcador depois do parágrafo 22 (valores da Tabela 1) e antes do parágrafo 23, que descreve o gráfico: posição correta.
- fig02 (Figure 2, p. 9): imagem inteira; linhas cheias para µ = 0, tracejadas para µ = 5, e as azuis (N = 1) sobrepostas, como diz a legenda original. Legenda reescrita para não depender da figura anterior (item 19). Texto alternativo correto. Marcador depois do parágrafo 25 (valores com recuos) e antes do parágrafo 26, que descreve o gráfico: posição correta.
- fig03 (Table 3, p. 9): tabela inteira com cabeçalho, sem a legenda impressa, valores idênticos aos do PDF. Legenda corrigida (item 20). Texto alternativo correto. Marcador depois do parágrafo 36 (valores da Tabela 3) e antes do parágrafo 37, que a comenta: posição correta.
- As três legendas trazem o crédito "Crédito: Díaz-Pachón (2026), arXiv:2612.04955 (preprint) · CC BY-NC-ND 4.0" e nenhuma cita figura ou tabela pelo número do artigo.

## 7. Rodadas finais

Auditoria final feita em 12 de dezembro de 2026, sobre os arquivos atuais, com o PDF integral da v1 ao lado.

### Referência das seções anteriores

Os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.602 palavras, 45 parágrafos, 3 figuras). A revisão de texto manteve os 45 parágrafos, na mesma ordem, e as três figuras nas mesmas posições, de modo que os números de parágrafo continuam valendo; só as contagens mudaram (5.825 palavras na versão final).

### Revisão de texto e conferência das frases reescritas

- A revisão de texto mexeu em 43 dos 45 parágrafos (só o 4 e o 20 ficaram intactos) e acrescentou 223 palavras. As mudanças foram de três tipos: reordenação e troca de palavras; glosas para o leigo (cadeia de Markov, janela habitável, prior de suporte limitado, tempo contínuo, distribuições de tipo fase, número de Euler, letra µ, Arqueano, Fanerozoico, escala de 0 a 1 da probabilidade); e arredondamentos verbais ("cerca de" virou "quase" ou "pouco mais de").
- A comparação foi feita parágrafo a parágrafo entre a versão conferida e a revisada, e cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi conferido contra o PDF. Conferem: "quase 40 vezes" (39,8), "quase 840 vezes menor" (839), "quase uma chance em 20" (0,0495), "pouco mais de uma chance em três" (0,345), "um fator próximo de 3.100" (3.124), o expoente −38 e −380 com o número de Euler (Tabela 3), "trabalhos divulgados entre 2021 e 2026" (referências 17 a 21), "o trecho de 1 a 10 pesa tanto quanto o de 1.000 a 10.000" (log-uniforme), a forma algébrica em µ (prova do Teorema 4, p. 14), o Gemini na demonstração de um teorema e na formalização de outro (Teoremas 2 e 4, agradecimentos, p. 15), o caso de k = −1 com taxa 100 no regime severo (Tabela 2 e Teorema 4.2), a idade dos indícios mais antigos de vida no trabalho de Spiegel e Turner (p. 2), os 16 trechos entre aspas (todos idênticos aos da versão conferida) e os demais números das tabelas; o único número que saiu do texto foi o "3,8 bilhões de anos" do parágrafo 32, trocado por "o marco do ozônio", que o parágrafo 31 já define.
- Dois trechos mudaram de sentido e foram corrigidos:
  1. Parágrafo 8. A revisão trocou "a última costuma cair não muito antes do fim da janela" por "a última costuma cair pouco antes de seu fim, com a vela já no toco", o que aproxima demais o último passo do fim do prazo num resultado de contexto externo de confiança média (seção 3, item 15). Ficou: "a última costuma cair não muito antes de seu fim, com a vela já baixa".
  2. Parágrafo 31. A revisão trocou "regido pelos mesmos resultados" por "sujeito às conclusões anteriores", que, logo depois do cenário rápido, podia ser lido como as conclusões do cenário rápido. O artigo diz que a cadeia mista se reduz a um processo lento de M etapas, regido pelo Teorema 3 (p. 8). Ficou: "como um cenário lento com menos degraus, sujeito às mesmas conclusões".

### Postagem curta e kit

- Conferidos contra a matéria e o PDF todos os números, nomes, datas e a citação da postagem (0,107; 3,43 × 10⁻²⁹; 3,26 × 10⁻¹¹ e as quedas de quase 40 e quase 200 bilhões de vezes; 2,38 × 10⁻¹¹ e uma chance em 42 bilhões; 0,471 a 0,917; 0,345; 3,8 e 5,5 bilhões de anos; 9h07, 10h54 e 13h12; 1983, 2012, 2025, 3 e 11 de dezembro de 2026), o título SEO, os alternativos, a linha fina, a meta-descrição, a manchete, a chamada, os três parágrafos do meta-texto e o briefing. Aspas curvas, palavra-chave e as quatro secundárias presentes, linha da revista conforme a ficha, "Saiba mais" igual ao DOI do arXiv de fonte.json, posições do briefing (antes dos parágrafos 1, 10 e 16) iguais às reais.
- Corrigido na postagem:
  1. Parágrafo 7. Estava: "eles contam só as histórias em que a vida tecnológica surge dentro da janela e precisam fixar limites arbitrários [...]". Ficou: "[...] dentro da janela, ou fixam limites arbitrários para a velocidade das etapas, limites que mudam a resposta, ou fazem as duas coisas". Motivo: o artigo diz que a literatura esbarra em L1, em L2 "or both" (p. 1 e p. 2), a mesma correção feita na matéria (seção 2, item 4).
  2. Parágrafo 2. Estava: "uma conclusão estatística sobre a frequência de civilizações no cosmo". Ficou: "sobre quão comuns seriam as civilizações no cosmo". Motivo: "frequência" sugeria uma estimativa numérica, que o estudo não faz (ele mesmo diz, no parágrafo 16, que não estima quantas civilizações existem).
  3. Parágrafo 17 (fecho). Estava: "A palavra final pode vir da busca por tecnoassinaturas [...]". Ficou: "O teste mais direto está na busca por tecnoassinaturas [...]". Motivo: uma detecção acrescentaria um segundo exemplo, mas não daria a palavra final sobre quão comum é a vida tecnológica; promessa maior que a matéria sustenta.
- Corrigido no kit:
  1. briefing_imagens, imagem 1. Estava: "diante de um campo estrelado com sistemas planetários distantes, escuros e sem sinais de luz artificial". Ficou: "diante de um campo estrelado profundo, com estrelas de várias cores ao fundo". Motivo: a cena sugeria "estamos sozinhos", leitura que o estudo não sustenta.
  2. seo.contagem_palavras de 822 para 827 (contagem do validador depois das correções da postagem); seo.contagem_paragrafos continua 17.
- Mantido: a citação da postagem atribuída como "escreveu Díaz-Pachón no artigo", forma exigida pelo validador (a ficha sugeria "escreve Díaz-Pachón"; ver pendência 18).

### Metadados

tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens, todos em maiúsculas e sem repetição; estimativa_palavras igual a 5825; seo.contagem_palavras e seo.contagem_paragrafos iguais a 827 e 17; veiculo_curto ("arXiv · preprint") e licenca_curta presentes e publicáveis em fonte.json; os três créditos de figura com autor, ano, veículo e estágio e licença; nenhuma legenda cita figura ou tabela pelo número do artigo; nenhum caminho de máquina nem anotação de trabalho nos arquivos da pasta. O DOI do arXiv já resolve (pendência 1 atualizada).

### Alterado por último, sem nova conferência independente

As correções desta auditoria (parágrafos 8 e 31 da matéria; parágrafos 2, 7 e 17 da postagem; imagem 1 do briefing; contagem do kit) foram conferidas contra o PDF por quem as fez, mas não passaram por nova checagem independente.

Estado final: reportagem com 5.825 palavras, 45 parágrafos e 3 figuras; postagem com 827 palavras e 17 parágrafos no corpo, 848 contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso cada.

Revisão final da edição: (1) post-blog.md, parágrafo 11 do corpo (o segundo depois da imagem 2). Estava: "como as casas de um jogo de tabuleiro [...] e quase 200 bilhões de vezes com cem." Ficou: "como casas de tabuleiro [...] e quase 200 bilhões de vezes com cem, pelas contas da reportagem." Motivo: as quedas de quase 40 e quase 200 bilhões de vezes são razões calculadas pela redação (39,8 e 1,92 × 10¹¹) entre a Tabela 1 (p. 6; N = 6, k = −1: 3,26e-11) e a Tabela 2 (p. 8; µ = 1: 8,19e-13; µ = 100: 1,70e-22), e "um recuo por bilhão de anos" é leitura da redação, porque a legenda da Tabela 2 e a p. 5 dão µ sem unidade (pendência 5); a etiqueta no fim da frase cobre as duas quedas sem pôr em dúvida o 3,26 × 10⁻¹¹, que é da Tabela 1, como na matéria (parágrafo 25, "quase 40 vezes menos, pelas contas da reportagem"), e segue a regra das contas em terceira pessoa (SKILL, "Regras editoriais consolidadas"); com isso, as razões entre valores das tabelas da pendência 9 ("sinalizadas no texto") ficam sinalizadas também na postagem. A contagem não muda (saem "as", "um", "jogo" e "de"; entram as quatro palavras da etiqueta; o parágrafo segue com 51). Os dois achados da revisão sobre esse trecho apontavam o mesmo problema e foram aplicados uma vez. (2) kit.json regravado com recuo de dois espaços e quebra de linha final, sem mudar nenhum valor (estava com recuo de um; formatos.md §1); editorial.json, figuras.json e fonte.json já estavam com recuo de dois e quebra final. Nenhum achado confirmado ficou sem aplicar. O relógio de 24 horas e a comparação com a Mega-Sena seguem sem etiqueta na postagem, onde a pendência 9 não vale para eles: os revisores os deixaram fora dos achados, por serem comparações que não se leem como dado do artigo, e um deles deixou a decisão ao editor. Conferente independente: diff, Tabelas 1 e 2 (p. 6 e 8), JSON e contagens conferidos; corrigidos só a posição do parágrafo ("o segundo", não "o primeiro", depois da imagem 2) e o alcance da pendência 9 neste registro.

Revisão final da edição (coordenação): figuras.json, fig03, legenda. A frase de 51 palavras foi dividida em duas, sem trocar palavra ("cada vez mais alto: em k = 1" → "cada vez mais alto. Em k = 1"), pelo limite de 50 palavras por frase. Os valores continuam os da Tabela 3 (p. 9).

Estado final: reportagem com 5.825 palavras, 45 parágrafos e 3 figuras; postagem com 827 palavras e 17 parágrafos no corpo, 848 contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso cada; confere_edicao.py sem erro e sem aviso para a matéria, também depois da conferência independente.
