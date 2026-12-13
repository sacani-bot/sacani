# VERIFICAÇÃO — matéria 02 (gradiente de fugacidade do oxigênio nos mantos rochosos) · edição de 12 de dezembro de 2026

Checagem feita em 13 de dezembro de 2026 contra o PDF do preprint arXiv:2612.06151v1 ("Draft version December 4, 2026", 17 páginas, figuras abertas na própria imagem), a página de resumo do arXiv e o post do Astrobiology.com de 12 de dezembro de 2026; "p. N" é a página do PDF, e "parágrafo N" conta só os parágrafos de texto da matéria, sem os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 290 afirmações conferidas (cerca de 200 números, unidades e datas; 27 trechos entre aspas; nomes, afiliações, referências citadas, relações de causa e efeito e comparações do cotidiano).
- figuras.json: cerca de 75 afirmações (10 legendas comparadas com a legenda original e com a imagem, 10 créditos, rótulos e páginas).
- editorial.json: cerca de 12 afirmações (título, linha fina, chamada, fontes, contagem de palavras).
- fonte.json: cerca de 20 campos (autores, instituições, identificadores, licença, citação), todos confirmados.
- Total aproximado: 400 afirmações.
- Saldo: 12 erros e imprecisões corrigidos; 7 suavizações, mais a marcação de leituras de gráfico em 6 parágrafos; 9 acréscimos de completude; 1 acréscimo de contexto externo; 1 ajuste de metadados.
- Validadores, depois das correções: materia APROVADO (5.842 palavras, 45 parágrafos, 10 figuras, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO; fonte APROVADO. estimativa_palavras regravada com 5842.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 27. Estava: "No caso terrestre, os dois perfis frios testados dão fugacidades de superfície separadas por cerca de meia ordem de grandeza". Ficou: "No caso terrestre, os dois perfis frios de De Koker, para MgSiO₃ e Mg₂SiO₄, dão fugacidades de superfície separadas por cerca de meia ordem de grandeza". Motivo: foram testados três perfis frios (Korenaga pirolítico e dois de De Koker); a meia ordem de grandeza é a diferença entre os dois de De Koker. Fonte: p. 7–8 e legenda da Figura 5 (p. 8).
2. Parágrafo 17. Estava: "Num corpo de 3,5 massas terrestres, a primeira receita leva a base a pouco mais de 4.200 K, e a segunda, a algo como 7.000 K". Ficou: "Num corpo de 3,5 massas terrestres com núcleo de 30% da massa, a primeira receita…". Motivo: a frase vinha logo depois dos valores para núcleo de 70% e podia ser lida como desse caso; com núcleo de 70%, as bases ficam perto de 4.050 K e 5.400 K. Fonte: Figura 3, painel direito (p. 4).
3. Parágrafo 4. Estava: "A fugacidade do oxigênio é a pressão parcial que esse elemento teria…". Ficou: "A fugacidade do oxigênio é uma generalização da pressão parcial que esse elemento teria…". Motivo: o artigo diz "the generalization of the partial pressure of oxygen". Fonte: p. 1.
4. Parágrafo 13. Estava: "Por isso, a relação de Chen e Kipping só ilustra tendências e depois dá lugar a uma população simulada de planetas." Ficou: "De todo modo, o artigo usa a relação de Chen e Kipping só para explorar tendências e depois a troca por uma população simulada de planetas." Motivo: o artigo não liga a troca pela população simulada ao artefato do manto mais denso que o núcleo; a relação de causa era da redação. Fonte: p. 3.
5. Parágrafo 14. Estava: "Com magnésio e silício, a relação se complica". Ficou: "Com magnésio e silício, a relação precisa ser generalizada". Motivo: o artigo diz que a relação entre f, z e x "generalizes". Fonte: p. 4.
6. Parágrafo 16. Estava: "embora os resultados concordem com experimentos até a pressão da base do manto terrestre". Ficou: "embora os resultados sejam comparáveis a dados experimentais até a pressão da base do manto terrestre". Motivo: o artigo diz "comparable to experimental data". Fonte: p. 5.
7. Parágrafo 42. Estava: "Precisaria ainda da composição completa do fundido, com ferro, silício, magnésio e oxigênio". Ficou: "Precisaria ainda de uma composição do fundido com ferro, silício, magnésio e oxigênio". Motivo: quatro elementos não são a composição completa; o artigo fala em "iron, silicon, magnesium and oxygen in the melt composition". Fonte: p. 10.
8. Parágrafo 31. Estava: "Dela, a equipe de Munique recortou…". Ficou: "Dela, o grupo de Tian e Heng recortou…". Motivo: dois dos cinco autores não são de Munique (Gaillard, de Orléans; Mojzsis, de Bayreuth, Budapeste e Colorado). Fonte: p. 1.
9. Parágrafo 39. Estava: "No carbono, a fugacidade do CO₂ vai de 8 a 1.500 vezes a do CO num caso, e o CO predomina no outro." Ficou: "No carbono, com o valor da superfície, a fugacidade do CO₂ vai de 8 a 1.500 vezes a do CO; com o da base, a razão fica entre cerca de 0,025 e 0,5, e o CO predomina." Motivo: "num caso" e "no outro" não diziam qual era qual. Fonte: Figura 8 (p. 11), leitura do gráfico.
10. editorial.json, linha_fina. Estava: "Modelo de ferro e oxigênio reproduz Terra, Marte e Lua…". Ficou: "Modelo de ferro e oxigênio reproduz perfis calculados para Terra, Marte e Lua…". Motivo: o modelo reproduz os perfis de fugacidade calculados por Deng e colegas (2020), não medições dos três corpos. Fonte: p. 7–8.
11. figuras.json, fig05. Estava: "a curva cinza é o resultado publicado por Deng e colegas em 2020" e "(cinza e preto)". Ficou: "as curvas cinza são os resultados publicados por Deng e colegas em 2020" e "(cinza, o frio, e preto, o quente)". Motivo: há uma curva cinza por corpo no painel esquerdo; no direito, o cinza é o perfil frio de Deng e colegas e o preto, o quente. Fonte: Figura 5 (p. 8).
12. figuras.json, fig06. Estava: "cai de cerca de +6 na superfície para cerca de −0,6 na base". Ficou: "cai de cerca de +5,8 na superfície para algo entre −0,5 e −0,7 na base". Motivo: precisão da leitura do painel direito, coerente com o parágrafo 34. Fonte: Figura 6 (p. 9).

### Suavização

13. Parágrafo 1 (abertura). Estava: "Entre o topo e a base do manto, a queda chegaria a um fator de aproximadamente um milhão." Ficou: "Entre o topo e a base do manto, medida contra uma régua química de referência, a queda chegaria…". Motivo: as seis ordens de grandeza são medidas em relação ao tampão ferro-wustita local (log fO₂ − IW), não em fugacidade absoluta. Fonte: p. 1, p. 8 e eixo da Figura 6 (p. 9).
14. Parágrafo 8. Estava: "demonstrar que ele varia por ordens de grandeza". Ficou: "demonstrar que ele em geral varia por ordens de grandeza". Motivo: o artigo diz "generally varies". Fonte: p. 2.
15. Parágrafo 16. Estava: "porque o ferro ferroso tende, em termos qualitativos, a baixar a temperatura de fusão dos silicatos e a produzir adiabatas mais frias". Ficou: "porque, em termos qualitativos, a presença de ferro ferroso pode baixar a temperatura de fusão dos silicatos e produzir adiabatas mais frias". Motivo: o artigo diz "potentially decreases". Fonte: p. 5.
16. Parágrafo 36. Estava: "É a direção da relação vista no Sistema Solar, estendida, no papel…". Ficou: "Na comparação feita pela reportagem, é a mesma direção da relação vista no Sistema Solar, agora estendida, no papel…". Motivo: o artigo não faz essa ligação explicitamente na seção de resultados; é inferência da redação, coerente com a motivação da p. 2. Fonte: p. 2 e p. 9.
17. Parágrafo 38. Estava: "em tom deliberadamente condicional". Ficou: "em tom condicional". Motivo: a intenção dos autores não está na fonte. Fonte: p. 9.
18. Parágrafo 39. Estava: "O grupo também mediu o tamanho do efeito". Ficou: "O grupo também estimou o tamanho do efeito". Motivo: é um cálculo de modelo, não uma medição. Fonte: p. 9.
19. editorial.json, chamada_redes. Estava: "com efeito direto nos gases que o magma solta". Ficou: "com efeito direto na previsão dos gases que o magma solta". Motivo: o resumo fala em consequências "for predicting the outgassing chemistry"; nenhum planeta real foi observado. Fonte: p. 1.
20. Marcação de leituras de gráfico (valores que não estão escritos no texto da fonte): parágrafo 2 ("os números, alguns deles lidos nos gráficos pela reportagem, saem de um estudo"); parágrafo 13 ("pela mesma leitura", para 145 a 160 GPa); parágrafo 21 ("pela escala de cores do gráfico", para −0,96 a −0,16); parágrafo 32 ("Nos histogramas, também lidos pela reportagem", para os raios totais); parágrafo 34 ("ainda pela leitura da reportagem", para −0,5 a −0,7 e +5,8); parágrafo 36 ("ainda pela leitura da reportagem", para 3,9 a 6,8). Fonte: Figuras 2, 4, A1, 6 e 7 (p. 3, 5, 12, 9 e 10).

### Completude

21. Parágrafo 6. Acrescentado: a primeira frase do resumo, em que os autores chamam a fugacidade de "parâmetro de controle-chave" dos corpos rochosos porque descreve o estado de oxidação dos mantos e como ele "se expressa quimicamente" na forma de atmosferas secundárias ou híbridas. Motivo: a ficha pede que o termo seja explicado ao leitor, e ele não aparecia. Fonte: p. 1.
22. Parágrafo 9. Acrescentado: a nota de rodapé 1, sobre a convenção de "núcleo" (só o ferro, no uso dos geólogos; ferro mais manto de silicatos, no de muitos astrônomos de exoplanetas). Fonte: p. 1.
23. Parágrafo 15. Acrescentado: os autores consideram a formulação de Korenaga (2023) a mais próxima de um manto só de ferro e oxigênio. Fonte: p. 4.
24. Parágrafo 21. Acrescentado: "Como esperado, escrevem os autores, as condições da superfície pesam mais sobre a fugacidade de superfície do que as da fronteira com o núcleo." Fonte: p. 7.
25. Parágrafo 32. Acrescentado: a divisão do corpo rochoso em núcleo e manto é um refinamento do novo estudo, ausente dos modelos de Rogers e Owen (2021). Fonte: p. 11.
26. Parágrafo 33. Acrescentado: a legenda da Figura 6 não diz se 1,3, 1,5 e 1,6 raios terrestres são o raio do planeta inteiro ou o da parte rochosa. Motivo: o histograma de raios totais da amostra começa em cerca de 1,4 raio terrestre, o que torna a leitura ambígua. Fonte: p. 9 e p. 12.
27. Parágrafo 39. Acrescentada a faixa da razão CO₂/CO com o valor da base (cerca de 0,025 a 0,5), lida no gráfico. Fonte: Figura 8 (p. 11).
28. Parágrafo 43. Acrescentado: segundo o artigo, as formas químicas do ferro exercem o controle dominante sobre a fugacidade num oceano de magma, mas hidrogênio, carbono e silício podem alterá-la no topo e na base. Fonte: p. 10.
29. Parágrafo 44. Acrescentado: Heng também conferiu o formalismo matemático, e Tian e Heng desenharam e produziram juntos as figuras. Fonte: p. 11.

### Contexto externo acrescentado

30. Parágrafo 6. Acrescentado: "Secundária é a atmosfera formada sobretudo por gases liberados do interior do planeta, caso da Terra; híbrida é a que mistura esse gás ao hidrogênio primordial, capturado do disco em que o planeta nasceu." Motivo: o artigo usa os termos sem defini-los; definição consolidada na literatura de exoplanetas, coerente com o dossiê. Fonte do uso dos termos: p. 1 e p. 2.

### Metadados

31. editorial.json, estimativa_palavras. Estava: 5525. Ficou: 5842, o número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta:

- Gilbert N. Lewis introduziu a fugacidade em 1901, a partir do latim *fugere*, "fugir" (parágrafo 4). Confirmado por busca na web (verbete de referência que cita o artigo de Lewis de 1901 nos Proceedings of the American Academy of Arts and Sciences).
- Para um gás comum em condições moderadas, a fugacidade praticamente coincide com a pressão parcial (parágrafo 4). Química básica.
- Em ambiente oxidante predominam vapor d'água e CO₂ entre os gases liberados; em ambiente redutor, hidrogênio e CO (parágrafo 3). Geoquímica consolidada, coerente com a Figura 8 (p. 11).
- Olivina verde pelo ferro ferroso; ferrugem dominada pelo férrico (parágrafo 7). Mineralogia básica.
- Kepler, da NASA, operou de 2009 a 2018; sub-Netunos estão entre os tipos mais comuns entre os planetas que ele encontrou e não existem no Sistema Solar (parágrafo 9). Conhecimento consolidado.
- Pressão no centro da Terra perto de 360 GPa (parágrafo 12; o valor do modelo de referência PREM é de cerca de 364 GPa). Conhecimento consolidado.
- Temperatura da superfície visível do Sol, quase 5.800 K (parágrafo 17; cerca de 5.772 K). Conhecimento consolidado.
- Princípio de Le Chatelier aplicado à reação 3FeO ⇄ 2FeO₁,₅ + Fe (parágrafo 18): se a pressão favorece o sentido direto, como diz o artigo (p. 5), a reação nesse sentido diminui o volume; é identidade termodinâmica, não dado novo.
- Vale de raios de 1,5 a 2 raios terrestres descrito por Fulton e colegas (2017) nos dados do Kepler, com a fotoevaporação como uma das explicações propostas (parágrafo 30). Conhecimento consolidado.
- Telescópio Espacial James Webb, da NASA com as agências espaciais europeia e canadense, lançado em 25 de dezembro de 2021; metano e CO₂ anunciados em K2-18 b em 2023; busca de atmosferas em planetas rochosos (parágrafo 41). Conhecimento consolidado; a própria matéria diz que o artigo não trata de telescópios.
- Experimento de Miller e Urey (1953), com aminoácidos produzidos numa mistura de metano, amônia, hidrogênio e água (parágrafo 41). Conhecimento consolidado.
- Hidrogênio como redutor poderoso (parágrafo 37). Química básica; coerente com a p. 10, que fala em redução de óxidos de ferro pelo hidrogênio.

Confiança média (conferida, mas com margem):

- Pressão no fundo da Fossa das Marianas, base da comparação "mais de seis vezes" (parágrafo 1): cerca de 1.086 bar, confirmado por resumo de busca (verbetes de referência e material da UCL).
- Fração de massa do núcleo de Mercúrio perto de 0,7, base de "o de 0,7 lembra mais Mercúrio" (parágrafo 11): estimativas derivadas da MESSENGER entre cerca de 69% e 77%, confirmado por resumo de busca. A comparação é da reportagem, não dos autores.
- "A plausibilidade daquela receita depende, em boa parte, dos gases que o manto da Terra jovem soltava" (parágrafo 41): ideia corrente no debate sobre a atmosfera primitiva; a expressão "em boa parte" é juízo da redação.
- Terra, Marte e Lua alinhados na ordem do estado de oxidação do manto superior (parágrafo 29): coerente com os perfis da Figura 5 (p. 8) e com a relação citada na p. 2, mas a ordem não está escrita no texto.

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: pressão no fundo da Fossa das Marianas (1.086 bar), fração de massa do núcleo de Mercúrio (cerca de 0,69 a 0,77) e data de 1901 para a introdução da fugacidade por Lewis.
2. Valores lidos em gráficos (aproximados, não escritos no texto da fonte; todos marcados como leitura na matéria): abertura e parágrafo 33 (mais de 4.200 K e 350 GPa na base do exemplo de 4 massas terrestres; 180, 365 e 435 GPa; 3.770 a 4.270 K); parágrafos 12 e 13 (cerca de 390 GPa; 145 a 160 GPa); parágrafo 17 (cerca de 1.200, 4.000, 1.050 e 2.300 a 2.400 K; pouco mais de 4.200 K e cerca de 7.000 K); parágrafo 21 (−0,96 a −0,16; 3,9 a mais de 6,9; 1.300 a 2.000 K); parágrafo 27 (Terra de IW − 2 a IW + 1,7 a + 2,6; Marte até IW + 0,2 e IW − 0,3; Lua até IW − 1,6); parágrafo 32 (1.100 a 4.000 K; 750 a 40 mil bar; raios de 1,4 a 2,1 com pico perto de 1,75); parágrafo 34 (−0,5 a −0,7 e +5,8); parágrafo 35 (−0,3 a −0,8; x de 0,45 a 1,55); parágrafo 36 (3,9 a 6,8; 1.500 a 2.000 K); parágrafos 39 e 40 (razões H₂O/H₂ de 70 a 2.500 e de 0,25 a 0,65; CO₂/CO de 8 a 1.500 e de 0,025 a 0,5; Terra 12 e 0,06, 2,3 e 0,013). Legendas de fig02, fig03, fig06, fig07 e fig09 repetem algumas dessas leituras.
3. Inconsistências da própria fonte, não resolvidas na matéria: (a) p. 3 diz que o raio do sub-Netuno é Rp ∼ 2R e, logo depois, que R ≈ 0,8 Rp (a matéria usa 0,8, confirmado pela Figura A1); (b) p. 3 diz "PCMB ∼ 100 GPa (1 Mbar)", mas as Figuras 2 e 6 mostram de cerca de 145 a 435 GPa (a matéria usa os valores das figuras); (c) o histograma do raio rochoso R na Figura A1 tem contagens de até cerca de 280 por barra, o que soma muito mais que os 1.555 planetas da amostra (a matéria não usa esse painel); (d) os raios de 1,3 a 1,6 da legenda da Figura 6 ficam abaixo do mínimo de cerca de 1,4 do histograma de raios totais (a matéria agora registra a ambiguidade); (e) a legenda da Figura 3 fala em perfis de temperatura e pressão, mas o eixo vertical do painel direito é r/R; (f) o tampão IW líquido é atribuído ora a Hirschmann (2022), ora a Komabayashi (2014) (p. 6, p. 7 e p. 13); (g) as pressões de 55, 14 e 5 GPa são chamadas de PCMB, mas são as bases dos oceanos de magma modelados (a matéria escreve assim); (h) o artigo não explica como as razões da Figura 8 foram calculadas.
4. Estágio de publicação: preprint v1, ainda sem revisão por pares; números, figuras e conclusões podem mudar numa versão revisada ou na publicação em revista. Antes de republicar, conferir se há v2 no arXiv.
5. Licença e direitos das figuras: a página do arXiv indica CC BY 4.0 para esta versão; as dez figuras foram recortadas do PDF e levam o crédito "Tian et al. (2026), arXiv:2612.06151 (preprint) · CC BY 4.0". Se sair uma versão em revista, a licença das figuras publicadas pode ser outra.
6. Inferências da redação (coerentes com a fonte, mas não escritas nela): a explicação de que a fugacidade da base fica pouco abaixo do tampão "porque o FeO está diluído pelo férrico" (parágrafo 19, leitura da equação 30); a analogia da umidade relativa e a frase de que a proporção de férrico do fundo "vira um excesso perto do topo" (parágrafo 20); a atribuição da discrepância restante aos perfis térmicos (parágrafo 28); a comparação com a relação de massa e oxidação do Sistema Solar (parágrafo 36, agora atribuída à reportagem); "para simplificar as contas", sobre a notação FeO₁,₅ (parágrafo 7); "a história de formação… amarra assim o estoque de oxigênio" (parágrafo 14); o envelope de hidrogênio que "pode puxar" a oxidação da superfície para baixo (parágrafo 37); a ligação com Miller e Urey (parágrafo 41).
7. Uso de IA pelos autores (parágrafo 23): relatado como o artigo descreve (checagem de reprodutibilidade com Claude Code, modelo Opus 5.5, Figuras 2 a 7 reproduzidas, auditoria do código com erros corrigidos, busca inicial de literatura, tudo verificado manualmente; nenhuma palavra do texto escrita por IA). Não há como conferir isso fora do próprio artigo.
8. Endereços: nesta etapa não houve recusa do proxy; a checagem usou as cópias da fonte baixadas na apuração (PDF, página de resumo do arXiv e post do Astrobiology.com) e uma busca na web para o contexto externo.
9. Versão conferida: arXiv:2612.06151v1, enviada em 3 de dezembro de 2026 por Kevin Heng, PDF com "Draft version December 4, 2026", 17 páginas, Figuras 1 a 8, A1 e C2 e Tabelas B1 a B3.
10. Título SEO do kit: "Fugacidade do oxigênio sobe 1 milhão de vezes em sub-Netunos simulados" arredonda o "about 6 orders of magnitude" do artigo; com "cerca de" e com "simulados", que não pode sair, o título passaria do limite de 75 caracteres. O título da reportagem, a meta-descrição e a manchete trazem "cerca de". Fica a critério do editor trocar a redação.
11. Numeração dos parágrafos: os números citados nas seções 1 a 6, inclusive nas pendências 2, 3 e 6, são os da versão checada. A revisão de texto desmembrou um parágrafo e mudou outro de lugar; a correspondência com a versão final está na seção 7.

## 5. Contas refeitas

- Pressão na superfície do manto do exemplo de 4 massas terrestres contra o fundo da Fossa das Marianas: 0,7 GPa = 7.000 bar; 7.000 ÷ 1.086 ≈ 6,4. "Mais de seis vezes": correto.
- Gigapascal em atmosferas: 1 GPa = 1.000.000.000 Pa; 1 atm = 101.325 Pa; 1.000.000.000 ÷ 101.325 ≈ 9.869. "Quase 10 mil vezes a pressão do ar ao nível do mar": correto.
- Densidade do núcleo: 10 g/cm³ ÷ 1 g/cm³ (água) = 10. "Dez vezes a densidade da água": correto.
- Volume do envelope: se o raio da parte rochosa é 0,8 do raio do planeta, o volume rochoso é 0,8 × 0,8 × 0,8 = 0,512 do total; o envelope ocupa 1 − 0,512 = 0,488, ou 48,8%. "Quase metade do volume" com cerca de 1% da massa (o artigo diz que a rocha tem "about 99%"): correto.
- Faixa de oxigênio com núcleo de metade da massa: limite inferior 2 × (1 − 0,5) ÷ 9 = 1 ÷ 9 ≈ 0,111; limite superior 3 × (1 − 0,5) ÷ 10 = 0,15; aproximação 0,26 × 0,5 = 0,13, dentro da faixa. "Entre 11% e 15%": correto.
- Escala do tampão: IW + 2 = 10² = 100 vezes acima; IW − 2 = 100 vezes abaixo. Correto.
- Seis ordens de grandeza: 10⁶ = 1.000.000; 1 km ÷ 1 mm = 1.000 m ÷ 0,001 m = 1.000.000. Correto.
- Topo contra base da pressão nos exemplos: 180 ÷ 0,8 = 225; 365 ÷ 0,7 ≈ 521; 435 ÷ 0,6 = 725. "Centenas de vezes menor" no topo: correto.
- Base contra centro da Terra: 435 GPa > cerca de 364 GPa. "Passa da estimada para o centro da Terra": correto para o caso de 5 massas terrestres (o de 4 massas, com cerca de 365 GPa, fica praticamente igual, e a matéria não afirma nada sobre ele).
- Temperatura da base no corpo de 3,5 massas terrestres com núcleo de 30%: 3.000 K + cerca de 1.220 K ≈ 4.220 K (Korenaga) e 3.000 K + cerca de 4.015 K ≈ 7.015 K (De Koker), coerentes com o painel direito da Figura 3. 7.000 K > 5.772 K do Sol: "acima dos quase 5.800 K da superfície visível do Sol": correto.
- Amplitude no exemplo da Figura 6: de cerca de −0,7 a +5,8 = 6,5 unidades logarítmicas, fator de cerca de 3 milhões; o texto dos autores diz "about 6 orders of magnitude", e a matéria usa "aproximadamente um milhão", seguindo os autores.
- Amplitude na população (Figura 7): superfície de 3,9 a 6,8 menos base de −0,3 a −0,8 dá diferenças de 4,2 a 7,6 unidades, com valor típico perto de 6. Coerente com "cerca de 6 ordens".
- Razões da Figura 8, planeta a planeta, superfície contra base: H₂O/H₂ dos planetas mais quentes, cerca de 70 ÷ 0,25 ≈ 280 (2,4 ordens); dos mais frios, cerca de 2.500 ÷ 0,65 ≈ 3.800 (3,6 ordens). CO₂/CO dos mais quentes, cerca de 8 ÷ 0,03 ≈ 270 (2,4 ordens); dos mais frios, cerca de 1.500 ÷ 0,5 = 3.000 (3,5 ordens). Coerente com os "2 a 3" e "2 a 4" ordens do texto (p. 9), dentro da precisão da leitura.
- Caso da Terra na Figura 8: 12 ÷ 0,06 = 200 (2,3 ordens); 2,3 ÷ 0,013 ≈ 177 (2,2 ordens).
- Figuras reproduzidas pela IA: Figuras 2, 3, 4, 5, 6 e 7 = seis. "Seis das figuras": correto.
- Base do oceano de magma terrestre contra a fronteira núcleo-manto atual: 55 GPa contra cerca de 140 GPa. "Bem mais raso": correto.
- Kepler: lançado em 2009, aposentado em 2018. "De 2009 a 2018": correto.

## 6. Figuras

Todas as dez legendas foram comparadas com a legenda original e com a imagem recortada. Nenhuma cita outra figura pelo número do artigo, e todos os créditos seguem o formato da ficha ("Crédito: Tian et al. (2026), arXiv:2612.06151 (preprint) · CC BY 4.0").

- fig01 (Figura 1, p. 2): legenda correta (núcleo de ferro, manto com FeO, Fe₂O₃ e outras espécies, quatro parâmetros). Marcador depois do parágrafo 10 (modelo de brinquedo e corpo idealizado), antes do 11 (os quatro parâmetros). Posição adequada.
- fig02 (Figura 2, p. 3): curvas e valores conferidos na imagem (cerca de 390 a 384 GPa com núcleo de 30%; 146 a 159 GPa com 70%). Legenda correta. Marcador depois do parágrafo 12, que trata dessa pressão. Adequado.
- fig03 (Figura 3, p. 4): cores, espessuras e valores conferidos; a legenda diz corretamente que o painel direito mostra a temperatura ao longo do raio. Marcador depois do parágrafo 16, antes do 17, que descreve os números. Adequado.
- fig04 (Figura 4, p. 5): escalas de −0,96 a −0,16 e de 3,9 a mais de 6,9, faixa de pressão até 450 GPa e de temperatura de 2.000 a 6.000 K conferidas. Legenda correta. Marcador antes do parágrafo 21, que descreve os mapas. Adequado.
- fig05 (Figura 5, p. 8): legenda corrigida (curvas cinza no plural; cinza é o perfil frio de Deng e colegas e preto, o quente). Marcador depois do parágrafo 26 (perfis térmicos), antes do 27 (perfis de fugacidade). Adequado.
- fig10 (Figura C2, p. 16): curvas coloridas sobre as faixas cinza conferidas. Legenda correta. Marcador depois do parágrafo 28, que descreve essa checagem extra. Adequado.
- fig09 (Figura A1, p. 12): faixas de temperatura, pressão, razões e densidade conferidas; a legenda não usa o painel do raio rochoso, que tem a inconsistência de contagens (pendência 3c). Marcador depois do parágrafo 32, que descreve a amostra. Adequado.
- fig06 (Figura 6, p. 9): legenda corrigida (+5,8 na superfície; −0,5 a −0,7 na base). Cores (vermelho, verde e azul para 2, 4 e 5 massas terrestres) conferidas. Marcador entre o parágrafo 33 (pressão e temperatura dos exemplos) e o 34 (fugacidade dos exemplos). Adequado.
- fig07 (Figura 7, p. 10): faixas de −0,3 a −0,8 e de 3,9 a 6,8 e escalas de cores (x, f e temperatura) conferidas. Legenda correta. Marcador depois do parágrafo 35, antes do 36; os dois tratam da figura. Adequado.
- fig08 (Figura 8, p. 11): triângulos para a superfície, círculos para a base e pontos da Terra em 1 massa terrestre conferidos. Legenda correta. Marcador depois do parágrafo 39, que descreve as razões, antes do 40, que trata do caso da Terra. Adequado.

Nenhum marcador precisou ser movido.

## 7. Rodadas finais

Auditoria final feita em 13 de dezembro de 2026, depois da revisão de texto e da produção da postagem curta e do kit, contra o mesmo PDF do preprint arXiv:2612.06151v1.

### Numeração e contagens das seções anteriores

- Os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.842 palavras, 45 parágrafos, 10 figuras).
- A revisão de texto desmembrou o antigo parágrafo 22 (o atalho semianalítico e as limitações do modelo) em dois, 22 e 23, e levou o antigo 44 (divisão de tarefas entre os autores e financiamento) para logo depois do parágrafo sobre o uso de inteligência artificial.
- Correspondência com a versão final: os parágrafos 1 a 21 mantêm o número; o antigo 22 virou 22 e 23; o 23 virou 24; o 44 virou 25; do 24 ao 43, soma-se 2 (o 27 virou 29, o 39 virou 41); o 45 virou 46.
- Os marcadores de figura acompanharam os parágrafos: fig01 depois do 10, fig02 depois do 12, fig03 depois do 16, fig04 depois do 20, fig05 depois do 28, fig10 depois do 30, fig09 depois do 34, fig06 depois do 35, fig07 depois do 37 e fig08 depois do 41.

### O que a revisão de texto mudou

- Reescreveu trechos de 43 dos 45 parágrafos; só os antigos 23 (uso de inteligência artificial) e 43 (retroalimentações químicas) ficaram idênticos. Nenhum número foi trocado.
- Acrescentou explicações para o leitor leigo, todas de conhecimento básico: ordens de grandeza como potências de dez; MgO e SiO₂ por extenso; MgSiO₃ como um silicato de magnésio; equação de estado; mistura ideal; 1 bar como praticamente a pressão do ar ao nível do mar; disco "de gás e poeira"; escape atmosférico como perda de gás para o espaço; trânsito; *toy model*.
- Trocou atribuições ("os autores" por "a equipe", "o grupo", "o estudo", "o artigo", "os pesquisadores"), sem mudar quem diz o quê.
- Trocou parte das marcas de leitura de gráfico ("pela leitura da reportagem") por "valor lido no gráfico", "a julgar pelo gráfico", "pela mesma figura" e "pelos gráficos". Todas continuam dizendo que o valor vem da figura.
- Acrescentou uma frase sobre o efeito prático do atalho semianalítico e reescreveu o fecho: a sonda da abertura refaz a viagem de baixo para cima.

### Conferência das frases alteradas contra a fonte

Todos os trechos alterados que contêm número, unidade, nome, data, citação, relação de causa ou grau de certeza foram comparados com o PDF.

Conferem sem mudança:

- afiliações e "três dos cinco autores" de Munique (p. 1);
- 3.042 K e 0,7 GPa na superfície do exemplo de 4 massas terrestres (p. 9);
- base desse exemplo perto de 4.270 K e 365 GPa, conferida na imagem da Figura 6;
- 0,3 "Earth-like" (p. 3);
- 390 GPa e 145 a 160 GPa (Figura 2);
- 140 GPa (p. 4);
- faixa de 11% a 15% de oxigênio (p. 4);
- composição pirolítica e Korenaga, 2023 (p. 4 e p. 5);
- "Essa inovação é crucial" ("critical", p. 6);
- divisão de tarefas, as duas afiliações extras de Heng e a bolsa 101166936 do Conselho Europeu de Pesquisa (p. 1 e p. 11);
- Campbell e colegas, 2009, até 100 GPa e de 1.000 a 2.600 K (p. 7);
- 200 K mais frio e 1 bar suposto (p. 7);
- 1.352 km (Figura 5);
- "Por ora, a relação só foi estudada até o limite da massa terrestre" (p. 2);
- 2 a 3 e 2 a 4 ordens de grandeza (p. 9);
- as citações retraduzidas, que mantêm o sentido do original.

A antiga correção 4 da seção 2 ficou assim: "De todo modo, a relação de Chen e Kipping serve só para explorar tendências e depois dá lugar a uma população simulada de planetas". A frase continua sem a relação de causa que a checagem retirou.

Corrigido nesta rodada (numeração da versão final):

1. Parágrafo 1. Estava: "A temperatura ali beira os 3.000 kelvins". Ficou: "A temperatura ali fica pouco acima de 3.000 kelvins". Motivo: no exemplo, Ts = 3.042 K, e "beirar" sugere um valor um pouco abaixo. Fonte: p. 9, legenda da Figura 6.
2. Parágrafo 22. Estava: "Na prática, o atalho agiliza o cálculo de mapas como esses e a repetição da conta para os mais de mil planetas simulados usados mais adiante." Ficou: "Na prática, o atalho barateia a varredura de muitas combinações de temperatura e pressão, como as desses mapas." Motivo: a frase foi acrescentada na revisão. O artigo diz só que a inovação é crucial "for sampling parameter space efficiently" e não liga o atalho ao cálculo da população. Fonte: p. 6 e Apêndice B.3 (p. 14).
3. Parágrafo 23. Estava: "Uma das equações não tem solução física a 1 bar, praticamente a pressão do ar ao nível do mar, e acima de 4.060 K". Ficou: "Uma das equações não tem solução física quando se combinam 1 bar, praticamente a pressão do ar ao nível do mar, e temperaturas a partir de 4.060 K". Motivo: o aposto da revisão separava as duas condições, e o artigo diz "P = 1 bar and T ≥ 4060 K". Fonte: Apêndice B.4 (p. 15).
4. Parágrafo 23. Estava: "como se os componentes se combinassem sem liberar nem absorver energia". Ficou: "… sem liberar nem absorver calor". Motivo: a explicação foi acrescentada na revisão. Numa mistura ideal, o calor de mistura é nulo, mas a energia livre muda por causa da entropia. Termodinâmica básica.
5. Parágrafo 33. Estava: "e responde por praticamente toda a massa, com densidade na casa dos 6 gramas por centímetro cúbico". Ficou: "… e a parte rochosa tem densidade na casa dos 6 gramas por centímetro cúbico". Motivo: a revisão deixou ambíguo de quem é a densidade. Os cerca de 6 g/cm³ são da parte rochosa (5,5 a 6,9 no histograma); a do planeta com o envelope seria perto da metade. Fonte: Figura A1 (p. 12).
6. Parágrafo 46 (fecho). Estava: "veria o ponteiro do sensor subir por volta de seis ordens de grandeza". Ficou: "veria o ponteiro do sensor, aferido pela régua ferro-wustita, subir por volta de seis ordens de grandeza". Motivo: o fecho reescrito tinha perdido a referência ao tampão que a checagem pôs na abertura (seção 2, item 13); as seis ordens são de log fO₂ − IW. Fonte: p. 1, p. 8 e eixo da Figura 6 (p. 9).

### Auditoria da postagem curta e do kit

A postagem e o kit foram escritos depois da checagem e conferidos aqui pela primeira vez, item por item, contra a matéria e o PDF.

Na postagem, conferem:

- 99% da massa e 80% do raio (p. 3); quase metade do volume (conta da seção 5);
- 3 de dezembro de 2026; autores e afiliações (p. 1);
- 3 bilhões de anos (p. 8) e 1.555 sub-Netunos de 2 a 5 massas terrestres (Apêndice A, p. 11);
- fração do núcleo sorteada de 30% a 70% (p. 8);
- 3.042 K e 0,7 GPa (p. 9); mais de 350 GPa (Figura 6);
- cerca de seis ordens de grandeza (p. 1 e p. 8);
- 100 a 1.000 e 100 a 10.000 vezes, que equivalem a 2 a 3 e 2 a 4 ordens de grandeza (p. 9);
- as duas citações ("must exist across any mantle", p. 1; "is a poor approximation", p. 8);
- o hidrogênio como redutor que pode baixar a oxidação, que tem base na p. 11 ("Iron oxides in silicate melts may be reduced by hydrogen").

Ainda na postagem: aspas e apóstrofos curvos, termos técnicos explicados na primeira menção e população apresentada como simulada. A linha da revista é a de preprint, e o "Saiba mais" leva o DOI do arXiv, igual ao de fonte.json. A expressão "concordância quase exata" fica aquém do "essentially exact" do artigo e foi mantida.

No kit, conferem:

- título SEO, alternativos, linha fina, meta-descrição, slug e hashtags;
- a palavra-chave, que aparece literalmente na postagem, e as quatro secundárias, que também aparecem;
- o briefing, com marcadores antes dos parágrafos 1, 9 e 16, como na postagem, e cenas plausíveis, sem pessoas;
- as tags: 30, em maiúsculas, sem repetição e idênticas às de editorial.json.

Corrigido:

1. post-blog.md, parágrafo 2. Estava: "o estado de oxidação do magma decide que gases ele solta para a atmosfera". Ficou: "o estado de oxidação do magma influi nos gases que ele solta para a atmosfera". Motivo: o estado de oxidação pesa nas proporções (vapor d'água e hidrogênio, CO₂ e CO), não decide sozinho que gases saem. O artigo fala em consequências para prever a química da degaseificação. Fonte: p. 1.
2. post-blog.md, parágrafo 17 (fecho). Estava: "calcule o perfil inteiro do manto e preveja que gases cada mundo libera para a atmosfera". Ficou: "calcule o perfil de fugacidade do manto e alimente a previsão dos gases que cada mundo libera". Motivo: o modelo global calcula o perfil de fugacidade, e o valor da superfície alimenta modelos de degaseificação à parte. Fonte: p. 11, seção 4.2.
3. kit.json, meta_texto.manchete. Estava: "🚨 DO NÚCLEO À SUPERFÍCIE: A FUGACIDADE DO OXIGÊNIO SOBE UM MILHÃO DE VEZES EM SUB-NETUNOS SIMULADOS 🚨". Ficou: "🚨 DA BASE AO TOPO DO MANTO: A FUGACIDADE DO OXIGÊNIO SOBE CERCA DE UM MILHÃO DE VEZES EM SUB-NETUNOS SIMULADOS 🚨". Motivo: o gradiente vai da fronteira núcleo-manto à superfície do manto, e o artigo fala em "about 6 orders of magnitude". Fonte: p. 1.
4. kit.json, meta_texto.chamada. Estava: "… do mesmo jeito do núcleo à superfície, e isso muda os gases que o magma solta." Ficou: "… do mesmo jeito no fundo e no topo do manto, e isso muda a previsão dos gases que o magma solta." Motivo: o mesmo do item 3; além disso, nenhum planeta real foi observado, e o efeito descrito é sobre a previsão. Fonte: p. 1.
5. kit.json, meta_texto.paragrafos, segundo. Estava: "de uma equipe da Universidade Ludwig Maximilian de Munique, testado com Terra, Marte e Lua". Ficou: "de um grupo com pesquisadores da Universidade Ludwig Maximilian de Munique, testado com perfis calculados para Terra, Marte e Lua". Motivo: dois dos cinco autores não são de Munique, a mesma correção do item 8 da seção 2. O teste reproduz perfis calculados por Deng e colegas (2020), não medições, a mesma correção do item 10. Fonte: p. 1 e p. 7–8.
6. editorial.json, chamada_redes. Estava: "o “apetite” químico do oxigênio muda do núcleo à superfície." Ficou: "… muda da base ao topo do manto." Motivo: o mesmo do item 3.
7. Contagens regravadas: estimativa_palavras de 6024 para 6030; seo.contagem_palavras de 824 para 826; seo.contagem_paragrafos continua em 17.

### Alterado por último sem nova conferência

Nada. Todas as alterações desta rodada foram conferidas contra o PDF. Depois delas, só foram regravadas as contagens e rodados os validadores. Os parágrafos que a revisão não alterou não foram reconferidos nesta rodada; valem para eles as seções 1 a 6.

Estado final: reportagem com 6.030 palavras, 46 parágrafos e 10 figuras; postagem com 826 palavras e 17 parágrafos no corpo, 847 palavras contando intertítulo, linha da revista e "Saiba mais"; validadores fonte, figuras, materia, editorial, kit e post APROVADO, com 0 erro e 0 aviso.

Revisão final da edição: (1) post-blog.md, lide: “tende a oxidar o que está nele” passou a “tende a oxidar”, a mesma definição do meta-texto de kit.json. Motivo: a frase única tinha 52 palavras, acima do teto de 50 por frase (SKILL, regras consolidadas, Estilo); ficou com 48. (2) post-blog.md, parágrafo 13: “sorteada entre 30% e 70% da massa rochosa” passou a “sorteada entre 30% e 70%”, e “3.042 kelvins e 0,7 gigapascal” passou a “3.042 kelvins, quase 2.770 °C, e 0,7 gigapascal”. Motivo: o kelvin aparecia sem explicação na única vez em que é usado na postagem (3.042 − 273,15 = 2.768,85 °C; p. 9, legenda da Figura 6); o corte, redundante com a fração de massa do núcleo, compensa o acréscimo. (3) post-blog.md, parágrafo 13: “e a base passa de 350 gigapascals” passou a “e a base, pela leitura da reportagem, supera 350 gigapascals”. Motivo: o valor não está no texto do artigo; é leitura do painel esquerdo da Figura 6, em que a curva de 4 massas terrestres termina perto de 365 GPa, e a legenda só dá Ts e Ps (p. 9). A reportagem marca a mesma leitura nos parágrafos 2 e 35 (pendência 2 da seção 4). (4) post-blog.md, parágrafo 15: “Se o valor da base valesse para o manto todo, […] subestimada em 100 a 1.000 vezes, e […], em 100 a 10.000” passou a “Com o valor da base no manto todo, […] subestimada em cerca de 100 a 1.000 vezes, e […], em cerca de 100 a 10.000”. Motivo: o artigo diz “about 2 to 3” e “about 2 to 4 orders of magnitude” (p. 9, seção 4.1), e na Figura 8 o fator dos planetas mais frios chega a uns 3.800 (seção 5); o item da auditoria acima que dava essas faixas como conferidas vale com a ressalva. (5) kit.json, terceiro parágrafo do meta-texto: “subestimaria de 100 a 10 mil vezes” passou a “subestimaria em cerca de 100 a 10 mil vezes”, pelo mesmo motivo (p. 9); o parágrafo ficou com 39 palavras. (6) figuras.json, legenda da fig05: “o tipo de traço, o perfil térmico; as curvas cinza são os resultados publicados por Deng e colegas em 2020” passou a “o tipo de traço, o perfil térmico frio adotado; em cinza, os resultados de Deng e colegas (2020)”. Motivo: todas as fugacidades do painel esquerdo usam perfis frios (“various cold thermal profiles”, p. 8, legenda da Figura 5; os perfis quentes não entram no cálculo, p. 7); a legenda caiu de 102 para 100 palavras. (7) figuras.json, legenda da fig06: “4.300 K; à direita” passou a “4.300 K. À direita”, para dividir uma frase de 62 palavras em duas, de 28 e 34 (SKILL, regras consolidadas, Estilo); nenhuma palavra mudou. Contagens regravadas: seo.contagem_palavras de 826 para 827 em kit.json; seo.contagem_paragrafos continua em 17, e estimativa_palavras continua em 6030, porque materia.md não mudou. Todos os achados confirmados da revisão final foram aplicados.

Estado final: reportagem com 6.030 palavras, 46 parágrafos e 10 figuras; postagem com 827 palavras e 17 parágrafos no corpo, 848 palavras contando intertítulo, linha da revista e "Saiba mais"; validadores fonte, figuras, materia, editorial, kit e post APROVADO, com 0 erro e 0 aviso.

Revisão final da edição (fecho da coordenação): materia.md, 1º parágrafo, "pouco acima de 3.000 kelvins, e a pressão" passou a "pouco acima de 3.000 kelvins, na escala que parte do zero absoluto, ou quase 2.770 graus Celsius, e a pressão". Motivo: o kelvin aparecia sem explicação na única vez em que a reportagem o usa (regra de explicar toda unidade na primeira vez); a conversão 3.042 − 273,15 = 2.768,85 °C, já usada na postagem, é conta da redação sobre o valor da legenda da Figura 6 (p. 9). A frase ficou com 39 palavras e o parágrafo com 164. editorial.json: estimativa_palavras de 6030 para 6042, a contagem do validador; editorial.json e fonte.json regravados com quebra de linha no fim (formatos.md §1).

Estado final: reportagem com 6.042 palavras, 46 parágrafos e 10 figuras; postagem com 827 palavras e 17 parágrafos no corpo, 848 palavras contando intertítulo, linha da revista e "Saiba mais"; validadores fonte, figuras, materia, editorial, kit e post APROVADO, com 0 erro e 0 aviso.
