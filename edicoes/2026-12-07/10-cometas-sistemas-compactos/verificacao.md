# VERIFICAÇÃO — matéria 10 (entrega de cometas em sistemas compactos) · edição de 7 de dezembro de 2026

Checagem feita em 8 de dezembro de 2026 contra o PDF do arXiv:2612.00499v1 (17 páginas, cabeçalho "Draft version December 2, 2026"), a página do resumo no arXiv e o post do Astrobiology.com de 7 de dezembro; "p. N" é a página do PDF, que coincide com a numeração impressa, e "§ N" é o parágrafo da versão final da matéria, contado sem os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 400 afirmações conferidas (números, unidades, datas, nomes, instituições, citações entre aspas, relações de causa e efeito, comparações e conversões), em 47 parágrafos na versão final.
- figuras.json: 6 legendas, cerca de 60 afirmações, cada uma comparada com a legenda original, com a imagem e com a página do PDF; créditos e páginas conferidos.
- editorial.json e fonte.json: cerca de 30 afirmações (título, linha fina, chamada para redes, autoria, afiliação, estágio de publicação, identificadores, licença, número de páginas e de figuras).
- Saldo: 13 erros ou imprecisões corrigidos (10 no texto, 3 nas legendas), 5 suavizações, 11 acréscimos de completude, 4 acréscimos de contexto externo, 1 marcador de figura movido, 2 parágrafos divididos por terem passado de 160 palavras depois dos acréscimos, 1 metadado atualizado.
- Validadores ao fim da checagem: `validar.py materia` APROVADO (5.814 palavras, 47 parágrafos, 6 figuras, 0 erro, 0 aviso); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO; `validar.py fonte` APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. § 20. Estava: "Pela leitura da reportagem, as discrepâncias maiores aparecem em dois sistemas, com diferenças de cerca de 15 e de 4 vezes na fração que chega perto da estrela, dentro da concordância de ordem de grandeza anunciada no resumo." Ficou: "Pelas contas da reportagem, [...] com diferenças de cerca de 15 e de 4 vezes na fração que chega perto da estrela; a primeira passa um pouco do fator de dez que marca a concordância de ordem de grandeza anunciada no resumo." Motivo: 0,029 contra 0,002 dá 14,5 vezes, mais que uma ordem de grandeza; e os valores vêm de uma tabela, não de leitura de gráfico (Tabela 2, p. 8).
2. § 4. Estava: "É ali que o Telescópio Espacial James Webb [...] procura atmosferas de mundos rochosos" (o "ali" remetia à zona habitável). Ficou: "É em volta dessas estrelas que o Telescópio Espacial James Webb [...] procura atmosferas de mundos rochosos". Motivo: o artigo cita o Hot Rocks Survey e o Rocky Worlds DDT como levantamentos de planetas pequenos em volta de anãs M, não de planetas na zona habitável (p. 2).
3. § 7. Estava: "uma razão quase três vezes maior que a dos oceanos". Ficou: "uma razão cerca de três vezes maior que a dos oceanos". Motivo: Altwegg e colegas (2015), trabalho citado no artigo (nota 3, p. 1), mediram (5,3 ± 0,7) × 10⁻⁴, cerca de 3,4 vezes o valor oceânico de referência, e descrevem o resultado como "aproximadamente três vezes"; "quase" sugeria menos de três (contexto externo; ver seção 3).
4. § 30. Estava: "e por isso as curvas vermelha, verde e ciano ficam separadas por cerca de duas ordens de grandeza. À direita, as duas estrelas diferem por mais duas ordens". Ficou: "e por isso, no painel de baixo à esquerda, as curvas vermelha, verde e ciano ficam separadas [...]. No painel de baixo à direita, as duas estrelas diferem por mais duas ordens". Motivo: o parágrafo trata dos painéis da direita, onde vermelho e verde são o Sol e a anã; a separação de duas ordens se refere às curvas do painel inferior esquerdo (item 3 da lista da p. 10).
5. § 14. Estava: "pode ser capturado, ejetado ou devolvido às bordas do sistema". Ficou: "pode colidir com outro planeta ou voltar a se afastar, rumo às bordas do sistema". Motivo: os planetas pequenos não têm massa para ejetar cometas, só para colisões; o que acontece na travessia é colisão ou difusão de volta para fora (p. 8).
6. § 25. Estava: "e a fração que alcança a barreira deixa de aumentar com a massa da estrela [...] Quando o alvo fica longe da estrela, muitos cometas chegam à distância dele". Ficou: "e, para barreiras afastadas da estrela, a fração que a alcança não aumenta com a massa estelar [...] Quando o alvo fica longe da estrela, parte dos cometas chega à distância dele". Motivo: a fonte restringe a afirmação a "large atarg" e fala em "some comets" (p. 9).
7. § 37. Estava: "de 550 a 5.500 vezes mais". Ficou: "de umas 560 a 5.600 vezes mais". Motivo: conta refeita (seção 5); 10⁸ / 1,8 × 10⁵ = 556 e 10⁹ / 1,8 × 10⁵ = 5.556 (Figura 6, p. 12; p. 12).
8. § 31. Estava: "A linha preta de cada um imita a distribuição de massas adotada". Ficou: "A linha preta de cada um é a distribuição de massas adotada no modelo, que acompanha de modo aproximado a dos planetas reais". Motivo: a linha preta é a função de massas adotada; os pontos são as massas reais (legenda da Figura 6, p. 12; p. 10).
9. § 42 (antigo trecho do parágrafo de limitações). Estava: "Os planetas do modelo ficam parados". Ficou: "As órbitas dos planetas do modelo não mudam, hipótese que exclui as migrações [...]". Motivo: o modelo supõe órbitas estáticas, não planetas imóveis (p. 3).
10. § 40. Estava: "aproximar o alvo da distância usada no Kepler-89". Ficou: "levar o alvo para uma distância parecida com a do Kepler-89". Motivo: "aproximar" podia ser lido como trazer o alvo para perto da estrela; no teste o alvo do Kepler-90 vai para fora, até uma distância semelhante à do Kepler-89 (p. 13).
11. Legenda fig05. Estava: "À direita, o efeito da massa dos planetas externos, para o Sol e para uma anã vermelha de 0,11 massa solar." Ficou: "À direita, o efeito da massa dos planetas externos sobre um alvo de 10 massas terrestres, com zona habitável e cinturão escalados pelo brilho da estrela: em vermelho, o Sol; em verde, uma anã vermelha de 0,11 massa solar." Motivo: nos painéis da direita as cores têm outro significado que nos da esquerda, e o alvo é outro (legenda da Figura 5, p. 11).
12. Legenda fig01. Estava: "e gigantes por fora, até o cinturão de cometas, com as fronteiras do modelo marcadas por linhas tracejadas." Ficou: "e gigantes por fora, até o planeta mais externo, logo além do qual fica o cinturão de cometas. As linhas tracejadas marcam as fronteiras do modelo, entre elas a faixa dominada pelo alvo e, à direita, o limite além do qual o cometa se desliga da estrela." Motivo: o cinturão não aparece no esquema; a última linha tracejada é o limite "unbound" (Figura 1, p. 6).
13. Legenda fig02. Estava: "A ejeção só aparece na região dos gigantes". Ficou: "A ejeção só aparece a partir da região dos gigantes [...] perto do limite em que o cometa se desliga da estrela." Motivo: a curva vermelha continua além do planeta mais externo e só dispara perto de abound (Figura 2, p. 8).

### Suavização

14. § 3. Estava: "Ninguém observou cometas caindo em planetas de outras estrelas." Ficou: "Nenhum cometa caindo em planeta de outra estrela foi observado neste trabalho: tudo sai de cálculo." Motivo: afirmação absoluta, sem respaldo na fonte; o ponto editorial (é modelo, não observação) está na p. 3.
15. § 10. Estava: "Para as anãs vermelhas, os estudos teóricos são poucos." e "Ambos usaram integrações de N corpos". Ficou: "Para as anãs vermelhas, o artigo cita poucos estudos teóricos." e "Trabalhos como esses usam integrações de N corpos". Motivo: a fonte não quantifica a literatura; o uso de N corpos é explícito só para Wyatt e colegas, e implícito para Kral e colegas ("existing N-body studies", p. 2).
16. § 33. Estava: "indica que a entrega não foi constante". Ficou: "sugere que a entrega não foi constante". Motivo: a fonte diz "would suggest" (p. 10).
17. § 36. Estava: "concluiu que um cinturão tão compacto dificilmente existiria". Ficou: "sugeriu que, pelo tempo que resistiria ao desgaste das colisões entre seus corpos, um cinturão tão compacto dificilmente existiria". Motivo: a fonte diz "They suggest that given collisional lifetime estimates" (p. 12); a condição tinha sido suprimida.
18. § 16. Estava: "Essa borda fica a 50 mil UA". Ficou: "Essa borda costuma ficar a 50 mil UA". Motivo: "Typically, we use abound = 5 × 10⁴ AU" (p. 5).

### Completude

19. § 4. Acrescentado: "Um terceiro programa, liderado pelo próprio Kanodia, observa planetas gigantes em volta de anãs M." (JWST GO 3171, p. 2; referência Kanodia et al. 2023, p. 15).
20. § 10. Acrescentado: "Em 2022, a equipe de Matthew Clement sugeriu que asteroides perturbados além da linha do gelo podem levar muitos voláteis a esses sistemas, desde que haja planetas do porte de Netuno ou de Júpiter." (p. 2).
21. § 17. Acrescentado: a vida média vale para todos os destinos somados, mas testes com cometas individuais indicam que aproxima também a dos que atingem o alvo (p. 7); o modelo calcula probabilidades muito baixas sem simular muitas órbitas (p. 3).
22. § 19. Acrescentado: "e um planeta mais externo de 6 a 150 massas terrestres, conforme o caso" (Tabela 2, p. 8).
23. § 20. Acrescentado: "Nesses cinco casos, a vida média calculada pelo modelo de Markov vai de 39 milhões a 9,8 bilhões de anos." (Tabela 2, p. 8).
24. § 27. Acrescentado: a fonte na linha do gelo fica "a 2,5 UA no caso do Sol e também escalada pela raiz quadrada da luminosidade" (Figura 5, p. 11).
25. § 30. Acrescentado: "o cinturão sempre a 20 vezes a distância da zona habitável" (Figura 5, p. 11).
26. § 40. Acrescentado: "No Kepler-90 original, a maioria dos cometas continua ejetada; no Kepler-89 original, o destino principal passa a ser a colisão com um planeta que não é o alvo." (p. 13).
27. § 41. Acrescentado: "Por isso a conclusão de que cadeias de planetas pequenos são as que mais entregam vem com essa ressalva dos autores." (p. 13).
28. § 42. Acrescentado: "embora as integrações de Marino sugiram que ele pesa pouco na prática" (p. 3).
29. § 45. Acrescentado: "Acoplados ao modelo, esses números serviriam até para estudar a frequência de colisões entre corpos grandes, como a que formou a Lua." (p. 14).
Estrutura: os antigos parágrafos sobre os sistemas do Kepler e sobre as limitações passaram de 160 palavras com os acréscimos e foram divididos (hoje § 39–40 e § 41–42); o marcador [[FIGURA:fig05]] foi movido para logo depois do § 27, que apresenta a figura (ver seção 6).

### Contexto externo acrescentado

30. § 44. Acrescentado: "o DR4, segundo a ESA, foi divulgado em 2 de dezembro, dois dias depois do envio do artigo, já com milhares de candidatos." Motivo: o artigo trata o DR4 como futuro; a divulgação ocorreu depois do envio (confirmado só por resumo de busca; pendência 1).
31. § 44. Estava: "descrito no artigo como recém-lançado". Ficou: "lançado em 30 de agosto de 2026 e descrito no artigo como recém-lançado". Motivo: data do lançamento do Roman (confirmado só por resumo de busca; pendência 2).
32. § 10. Prenome de M. S. Clement (Matthew), autor de Clement et al. 2022 (conhecimento consolidado; confiança alta).
33. § 4. "liderado pelo próprio Kanodia": inferência a partir da referência da proposta GO 3171, que tem Kanodia como primeiro autor (pendência 7).

### Metadados

34. editorial.json: estimativa_palavras 5472 → 5814, número do validador.
35. figuras.json: legendas de fig01, fig02 e fig05 corrigidas (itens 11 a 13); créditos, páginas, rótulos e legendas originais conferidos sem alteração.
36. fonte.json e o restante de editorial.json (título, linha fina, chamada, tags, fontes): conferidos, sem alteração.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (conhecimento consolidado, conferido contra valores de referência):
- Temperatura efetiva do Sol, uns 5.800 K (5.772 K); definição de zona habitável; cinturão de Kuiper entre cerca de 30 e 50 UA, com Plutão; 1 UA ≈ 150 milhões de km (149,6).
- Excesso infravermelho de Vega detectado pelo IRAS em 1983; Beta Pictoris como caso de exocometas (o artigo cita, p. 2).
- Andrei Markov; jogo cobras e escadas como exemplo de cadeia de Markov; Jan Oort e a nuvem de Oort (1950); focalização gravitacional; número de Safronov; raio de Hill; Öpik-Arnold como estimativa por sorteio.
- Chambers como autor do integrador Mercury (1999) e como o J. E. Chambers dos trabalhos de 1998 e 2001 citados no artigo.
- Prenomes: Scott Tremaine, Ramon Brasser, Martin Duncan, Sebastián Marino, Ravi Kopparapu, Sean Raymond, Mark Wyatt, Quentin Kral, Matthew Clement.
- Centauros entre Júpiter e Netuno; deutério como hidrogênio com um nêutron; Rosetta, da ESA, no cometa 67P.
- TRAPPIST-1: cerca de 40 anos-luz (12,4 parsecs), constelação de Aquário, cerca de 9% da massa do Sol (0,09), sete planetas de b a h anunciados em 2017 na Nature (Gillon et al. 2017, citado na p. 2), todos dentro da órbita equivalente à de Mercúrio, períodos de 1,51 a 18,77 dias, três na zona habitável, cadeia de ressonâncias.
- Kepler operado pela NASA de 2009 a 2018, milhares de planetas por trânsito; velocidade radial; microlente gravitacional; ELTs de 25 a 39 metros (GMT, TMT, ELT); Habitable Worlds Observatory proposto pela NASA; Spitzer (NASA) e Herschel (ESA); Shoemaker-Levy 9 em 1994; Gaia, da ESA, com quase 2 bilhões de fontes; JWST da NASA com ESA e CSA; DDT como tempo à disposição da direção do telescópio; "peas in a pod" nos dados do Kepler; super-Terras.
- Constantes usadas nas contas: velocidades de escape e orbital da Terra (11,2 e 29,8 km/s) e de Júpiter (59,5 e 13,1 km/s); massa da Lua (0,0123 massa terrestre); massa da Terra (5,97 × 10²⁴ kg); massa dos oceanos (cerca de 1,4 × 10²¹ kg); ano-luz (63.241 UA); massas de Júpiter (317,8) e Netuno (17,1) em massas terrestres.

Confiança média:
- "Perto de três em cada quatro estrelas" da vizinhança solar são anãs M (§ 4): confirmado por busca (Henry et al. 2006, ao menos 75%; outras contagens dão de 69% a 78%, conforme amostra e época).
- Razão D/H do 67P "cerca de três vezes" a dos oceanos (§ 7): confirmado por busca (resumo de Altwegg et al. 2015).
- O James Webb não achou atmosfera espessa rica em dióxido de carbono em TRAPPIST-1 b e c em 2023 (§ 34): conhecimento da redação (Greene et al. 2023; Zieba et al. 2023), não pesquisado nesta checagem.
- Gaia DR4 em 2 de dezembro de 2026 e lançamento do Roman em 30 de agosto de 2026 (§ 44): confirmados só por resumo de busca (pendências 1 e 2).

## 4. Pendências para o editor humano

1. Gaia DR4 (§ 44): a divulgação em 2 de dezembro de 2026 e a lista de "milhares de candidatos" (cerca de 9.600, segundo o resumo de busca das páginas da ESA) foram confirmadas só por resumo de busca; conferir na página da ESA antes de publicar e harmonizar com a matéria 05 desta edição, que trata do DR4. A data de lançamento do Roman coincide com a da matéria 03, que a tirou do comunicado da NASA.
2. Lançamento do Roman em 30 de agosto de 2026 (§ 44): confirmado só por resumo de busca (páginas da NASA e da imprensa).
3. Valores lidos em gráficos, apresentados como leitura da reportagem: § 23 (massa estelar até "pouco mais de 1" massa solar); § 24 (zona habitável com "alguns milésimos a alguns centésimos", Figura 3); § 28 (curva ciano de ~3 × 10⁻³ a ~1,6 × 10⁻⁵, queda de "mais de cem vezes"; azul-marinho de ~3 × 10⁻³ a ~2,5 × 10⁻⁴, "pouco mais de dez vezes"; rosa entre ~2,4 e ~4,5 × 10⁻²; vermelha de ~1 × 10⁻⁷ a ~8 × 10⁻⁵, Figura 5); § 30 (picos de ~1 × 10⁻² e ~2 × 10⁻², Figura 5); legenda fig03 (cores de 10⁻⁶ a alguns por cento).
4. Inconsistências da fonte: cabeçalho "Draft version December 2, 2026" posterior ao envio (30 de novembro); a p. 10 diz que a zona habitável escala "roughly with the stellar luminosity", enquanto a legenda da Figura 5 fala em raiz quadrada da luminosidade (a matéria usa a raiz quadrada); na Tabela 2, as três frações do modelo de Markov nem sempre somam 1 (0,969 na primeira linha, 0,975 na última), sem explicação; "within a factor of a few" convive com uma diferença de 14,5 vezes; o texto fala em Kepler-90 com "seven (potentially eight) planets", e a Figura 6 mostra oito pontos; erros de digitação "is is" (p. 13) e "PRobe for-Infrared" (p. 14); a introdução atribui TRAPPIST-1 a Gillon et al. 2013, trabalho sobre o telescópio.
5. Atribuição a Wyatt e colegas (2017) da comparação entre o Sol e TRAPPIST-1 com N corpos (§ 10): a matéria segue a fonte (p. 2), mas o trabalho citado (MNRAS 464, 3385) saiu em janeiro de 2017, antes do anúncio dos sete planetas; não foi conferido contra o original.
6. Estágio de publicação: aceito para publicação no The Astrophysical Journal segundo o registro do arXiv, sem volume, página nem DOI da revista; a matéria não diz "publicado". Rever quando sair a versão da revista.
7. Inferências da redação, marcadas como tais ou derivadas de equações da fonte: Kanodia como líder do programa GO 3171 (§ 4); "ir de 30 para 15 UA custa o mesmo número de passos que ir de 3 para 1,5 UA" (§ 29, derivado da Eq. 16); explicação pela razão de massas no § 24 (Eq. 1); "o cometa precisa permanecer ali tempo suficiente" (§ 25); "servem para isolar o efeito da arquitetura" (§ 31); "o título fala, com cautela" (§ 2).
8. Licença e direitos das figuras: CC BY 4.0 vale para a versão do arXiv; a versão final na revista pode ter outros termos. As seis figuras foram extraídas do PDF do arXiv; a imagem do post do Astrobiology.com, que traz uma fileira de painéis ausente da v1, não foi usada.
9. Endereços que não abriram ou não foram tentados: o repositório do código no GitHub e o arquivo no Zenodo não foram abertos (o GitHub não está liberado nesta sessão; a matéria só cita o endereço); o artigo de Altwegg e colegas foi conferido só por resumo de busca.
10. Versão conferida: arXiv:2612.00499v1. Se surgir uma v2, conferir números da Tabela 2 e da Figura 6.
11. Numeração dos parágrafos (acrescentada nas rodadas finais): os "§ N" destas pendências e das seções 1 a 6 são os da versão checada, de 47 parágrafos. A revisão de texto dividiu três parágrafos, e a versão final tem 50: os § 1 a 30 mantêm o número (o antigo § 30 virou § 30 e § 31); os antigos § 31 a 36 são hoje § 32 a 37 (o antigo § 36 virou § 37 e § 38); os antigos § 37 a 44 são hoje § 39 a 46 (o antigo § 44 virou § 46 e § 47); os antigos § 45 a 47 são hoje § 48 a 50. Assim, Gaia DR4 (pendência 1) está no § 46 da versão final, o Roman (pendência 2) no § 47, e o trecho "servem para isolar o efeito da arquitetura" (pendência 7) no § 32.

## 5. Contas refeitas

- § 1: 100.000 × 0,96 = 96.000 ejetados; 100.000 × 0,035 = 3.500 em outros planetas; 100.000 × 2,9 × 10⁻⁵ = 2,9 ≈ 3 na Terra; 5,5 × 10⁸ anos = 550 milhões de anos (Figura 6). Confere.
- § 12: raio de Hill da Terra = 1,496 × 10⁸ km × (3,003 × 10⁻⁶ / 3)^(1/3) = 1,496 × 10⁸ × 0,0100 = 1,50 × 10⁶ km. Confere ("cerca de 1,5 milhão").
- § 13: Δa/a ≈ 10 × Mp/M∗. Terra-Sol: 10 × 3,003 × 10⁻⁶ = 3,0 × 10⁻⁵ (três partes em cem mil). Júpiter-Sol: 10 × 9,55 × 10⁻⁴ = 9,5 × 10⁻³ (quase 1%). Estrela de 0,1 massa solar: razão 10 vezes maior. Confere.
- § 14: passeio aleatório, afastamento típico √100 = 10 passos; para ±1.000 passos, tempo médio 1.000² = 10⁶ lances. Confere.
- § 16: 50.000 UA ÷ 63.241 UA por ano-luz = 0,79 ano-luz. Confere ("cerca de 0,8").
- § 20: ejeção 0,819 a 0,985 (82% a 98,5%); chegada a 0,5 UA 0,019 a 0,045 nas integrações e 0,002 a 0,118 no modelo; 0,029 ÷ 0,002 = 14,5; 0,118 ÷ 0,031 = 3,8; vida média de 3,9 × 10⁷ a 9,8 × 10⁹ anos. Confere (corrigida a ordem de grandeza, item 1).
- § 21: 300 massas terrestres contra 317,8 de Júpiter; 15 contra 17,1 de Netuno ("perto de"). Confere.
- § 22: 11,2 ÷ 29,8 = 0,376 (pouco mais de um terço); 59,5 ÷ 13,07 = 4,55 (passa de quatro vezes). Confere.
- § 28: 3 × 10⁻³ ÷ 1,6 × 10⁻⁵ ≈ 190 (mais de cem vezes); 3 × 10⁻³ ÷ 2,5 × 10⁻⁴ = 12 (pouco mais de dez). Confere, com valores lidos no gráfico.
- § 29: com massas uniformes, o número de passos depende de ln(a); ln(30/15) = ln(3/1,5) = ln 2. Confere.
- § 32: 10⁻² massa terrestre contra 0,0123 da Lua (pouco menos que a da Lua); 10⁻⁷ × 5,97 × 10²⁴ kg = 5,97 × 10¹⁷ kg = 5,97 × 10¹⁴ t ≈ 600 trilhões de toneladas; ÷ 1,4 × 10²¹ kg dos oceanos = 0,043% (com os 2 × 10⁻⁴ massa terrestre do artigo, 0,05%). Confere ("perto de 0,04%").
- § 33: 10⁻⁴ ÷ 2 × 10⁻⁴ = 0,5 (metade); 0,55 ÷ 4,57 bilhões de anos = 0,12 ≈ 1/8. Confere.
- § 34: 12,4 parsecs × 3,26 = 40,5 anos-luz; 0,0898 massa solar ≈ 9%. Confere.
- § 35: 1,1 × 10⁻² ÷ 2,9 × 10⁻⁵ = 379 (quase 400); 10% de 10 = 1 massa terrestre; 10⁻² ÷ 2 × 10⁻⁴ = 50. Confere.
- § 37: 10⁸ ÷ 1,8 × 10⁵ = 556; 10⁹ ÷ 1,8 × 10⁵ = 5.556. Estava "550 a 5.500"; corrigido para "umas 560 a 5.600".
- § 38–39: 2,3 × 10⁻² ÷ 2,0 × 10⁻⁴ = 115 (umas cem vezes). Confere.
- § 44: 2 de dezembro menos 30 de novembro = 2 dias.
- Figura 6: posições de TRAPPIST-1 ampliadas por 1,6 (b: 0,0115 × 1,6 = 0,018 UA; h: 0,062 × 1,6 = 0,099 UA) coerentes com o eixo do gráfico; 2,9 × 10⁻⁵ = 0,0029% (legenda arredonda para 0,003%).

## 6. Figuras

- fig01 (Figura 1, p. 6): esquema conferido; setas de ejeção para cima, de colisão para baixo, setas horizontais de duas pontas, linhas tracejadas de ain a "unbound". Legenda corrigida (item 12). Marcador depois do § 15, que apresenta a cadeia de Markov, e antes do § 16, que descreve o esquema: correto.
- fig02 (Figura 2, p. 8): eixo horizontal até cerca de 2,05 × 10⁴ estados; curva verde 5, 2, 300 a 15 massas terrestres; vermelha a partir de atran, mínimo em aout e subida até perto de 1 em abound. Legenda corrigida (item 13). Marcador depois do § 21 (exemplo) e antes do § 22 (resultados do exemplo): correto.
- fig03 (Figura 3, p. 9): dois mapas, escala de 1,0 × 10⁻⁶ a 6,3 × 10⁻², eixos de 0,1 a ~1,1 massa solar e de ~0,05 a ~1,2 UA, curvas da zona habitável. Legenda conferida, sem erro. Marcador depois do § 23 e antes dos § 24–25, que leem os dois painéis: correto.
- fig04 (Figura 4, p. 9): três mapas com gigantes de 300 a 15, de 15 a 300 e de 300 massas terrestres; máximo menor que na Figura 3. Legenda conferida, sem erro. Marcador depois do § 26: correto.
- fig05 (Figura 5, p. 11): quatro painéis; cores e rótulos conferidos com a legenda original. Legenda corrigida (item 11). Marcador movido: estava depois do § 29 (argumento da escala); ficou depois do § 27, que apresenta a figura, antes da leitura das curvas no § 28 e dos painéis da direita no § 30.
- fig06 (Figura 6, p. 12): quatro sistemas, colunas 2,9e-5 / 3,5e-2 / 9,6e-1 / 5,5e+8; 1,1e-2 / 9,8e-1 / 1,4e-2 / 1,8e+5; 2,0e-4 / 3,3e-2 / 9,7e-1 / 5,5e+6; 2,3e-2 / 1,6e-1 / 8,1e-1 / 1,5e+7, todos iguais aos da matéria. Legenda conferida, sem erro. Marcador depois do § 31 e antes do § 32: correto.
- Créditos das seis figuras conferidos com a ficha da edição: "Crédito: Chambers e Kanodia (2026), The Astrophysical Journal (aceito), arXiv:2612.00499 · CC BY 4.0".

## 7. Rodadas finais

Auditoria de fechamento feita em 8 de dezembro de 2026, depois da revisão de texto, contra o mesmo PDF do arXiv:2612.00499v1.

- Numeração: os números de parágrafo ("§ N") e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.814 palavras, 47 parágrafos). Nesta seção, "§ N" é o parágrafo da versão final (50 parágrafos); o mapa entre as duas numerações está na pendência 11.
- O que a revisão de texto mudou: reescreveu cerca de 55 trechos, espalhados pelos 47 parágrafos (ordem das orações, troca de verbos de atribuição, frases longas partidas em duas), dividiu três parágrafos (antigos § 30, § 36 e § 44), trocou a analogia do futebol (zagueiros e goleiros) pela do estilingue no § 26, reescreveu a abertura do fecho (§ 50) e acrescentou explicações curtas: excentricidade (§ 12), exocometas (§ 9), linha do gelo (levada ao § 6), zona habitável (levada ao § 3), número de Safronov (§ 22), acreção tardia (§ 37), sínteses populacionais (§ 49), as siglas DR (§ 46) e ELT (§ 47), o nome do Habitable Worlds Observatory em português (§ 47) e conversões como "um décimo de milionésimo da massa do planeta" (10⁻⁷, § 33), "um centésimo da massa da Terra" (10⁻², § 36), "1,7%" (1,7 × 10⁻², § 42), "dois cometas em cada 100 mil" e "dois em cada 10 bilhões" (2 × 10⁻⁵ e 2 × 10⁻¹⁰, § 42) e "um fator de cem" (§ 31). A matéria passou de 5.814 para 6.152 palavras.
- Conferência dessas frases: cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi comparado com o PDF (p. 1 a 14, Tabela 2, legendas das Figuras 5 e 6). Números, nomes, datas, conversões e citações entre aspas continuam fiéis, e as explicações acrescentadas são conhecimento consolidado. Quatro frases tinham mudado de sentido e foram corrigidas, e uma ganhou precisão:
  1. § 7. Estava: "e essa marca pesa igualmente contra os cometas". Ficou: "e essa marca também levanta dúvidas sobre os cometas". Motivo: a fonte diz só, em nota, que estudos recentes sugerem que a razão D/H dos cometas gelados "might be incompatible" com a água terrestre (nota 3, p. 1); "igualmente" punha a objeção aos cometas no mesmo peso da objeção à segunda hipótese.
  2. § 18. Estava: "Como a fórmula da ejeção é muito sensível à excentricidade adotada, os autores avisam que a taxa pode estar superestimada em até oito vezes." Ficou: "Como o esquema de difusão serve melhor para órbitas muito alongadas e a fórmula da ejeção é muito sensível à excentricidade adotada, os autores avisam [...]". Motivo: a causa dada pela fonte tem as duas partes, o esquema mais adequado a e ≈ 1 e a dependência com 1/e³ (p. 5); com só a segunda, a frase sugeria um defeito da fórmula.
  3. § 37. Estava: "Esse teto vai de 10⁻⁴ a 10⁻² massa terrestre por planeta após a dispersão do disco de gás." Ficou: "[...] por planeta de TRAPPIST-1 após [...]". Motivo: o teto de Raymond e colegas foi calculado para TRAPPIST-1 (p. 13); precisão, não erro.
  4. § 38. Estava: "A equipe de Kral [...] pôs em dúvida o reservatório de cometas. [...] um cinturão tão compacto dificilmente existiria. Os pesquisadores recorreram à hipótese de planetas ainda não descobertos e calcularam [...]". Ficou: "A equipe de Kral [...] já duvidava de um cinturão como o que o novo estudo supõe para TRAPPIST-1. [...] um reservatório tão compacto dificilmente existiria. Os pesquisadores recorreram à hipótese de planetas ainda não descobertos, que trariam para dentro cometas de um cinturão mais distante, e calcularam [...]". Motivo: Kral e colegas duvidam do cinturão compacto suposto no novo artigo, não de qualquer reservatório; eles próprios partem de um cinturão externo e de planetas não descobertos (p. 13).
  5. § 43. Estava: "TRAPPIST-1 forma uma cadeia de ressonâncias, e por isso a conclusão de que cadeias de planetas pequenos são as que mais entregam cometas vem acompanhada dessa ressalva." Ficou: "O próprio TRAPPIST-1 forma uma cadeia de ressonâncias. Ao concluir que cadeias de planetas pequenos são as que mais entregam cometas, os autores lembram que esses efeitos ficaram de fora do cálculo." Motivo: a ressalva dos autores vem de o modelo não incluir ressonâncias (p. 13), não da arquitetura de TRAPPIST-1; a revisão tinha criado essa relação de causa e apagado a atribuição.
- Auditoria da postagem curta e do kit: conferidos contra a matéria e a fonte todos os números (0,1 a 1 e 0,08 a 0,6 massa solar; 30 a 50 UA; 30 de novembro de 2026; três partes em cem mil, iguais a 3 cm em 1 km; 20 mil cometas, até 1 bilhão de anos, 82% a 98,5%; 96%, 3,5% e 0,0029%; 550 milhões de anos; 0,04% e "perto de metade"; 40 anos-luz, 9%, 2017; fator 1,6; 98%, 1,4% e 1,1%; quase 400 vezes; menos de 1 milhão de anos contra 100 milhões a 1 bilhão; queda de perto de dez vezes), nomes, afiliação, estágio de publicação (aceito, não "publicado"), as duas citações (fiéis, com aspas curvas e a atribuição "escreveram os autores no artigo"), a linha da revista, o "Saiba mais" (igual ao doi_arxiv de fonte.json), as tags (30, em maiúsculas, idênticas nos dois arquivos), as posições do briefing (antes dos parágrafos 1, 11 e 15), a palavra-chave e as quatro secundárias (todas presentes no corpo), o título SEO, os alternativos, a linha fina, a meta-descrição, a manchete e os três parágrafos do meta-texto. Duas correções, ambas na postagem:
  1. Parágrafo 16. Estava: "mantém os planetas fixos". Ficou: "mantém fixas as órbitas dos planetas". Motivo: o modelo supõe órbitas estáticas, não planetas imóveis (p. 3); é o mesmo erro corrigido na matéria pela checagem (item 9 da seção 2).
  2. Parágrafo 17. Estava: "a próxima década deve mostrar quantas anãs vermelhas [...]". Ficou: "a próxima década pode mostrar quantas anãs vermelhas [...]". Motivo: a fonte promete vínculos melhores sobre a arquitetura dos sistemas externos (p. 14), não a contagem de sistemas aptos a receber cometas; "deve" prometia mais do que o artigo sustenta.
  Nenhum termo técnico ficou sem explicação, não há aspas retas e nenhum dado do kit precisou de correção.
- Metadados: estimativa_palavras (editorial.json) passou de 6.152 para 6.188 e seo.contagem_palavras (kit.json) de 821 para 823, os números do validador depois das correções; seo.contagem_paragrafos continua 17. fonte.json traz veiculo_curto e licenca_curta publicáveis; os seis créditos de figura têm autores, ano, veículo e estágio, identificador e licença; nenhuma legenda cita figura pelo número do artigo; nenhum arquivo da matéria traz caminho de máquina nem anotação de trabalho.
- Alterado por último sem nova conferência independente: só as correções desta seção (cinco frases da matéria e duas da postagem), conferidas pelo próprio auditor contra o PDF no momento da troca; as contagens foram refeitas pelo validador depois delas.

Estado final: reportagem com 6.188 palavras, 50 parágrafos e 6 figuras; postagem curta com 823 palavras em 17 parágrafos no corpo e 847 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso.
