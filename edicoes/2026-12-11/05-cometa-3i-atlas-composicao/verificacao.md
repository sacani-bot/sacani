# VERIFICAÇÃO — matéria 05 (composição do cometa interestelar 3I/ATLAS) · edição de 11 de dezembro de 2026

Checagem adversarial feita em 12 de dezembro de 2026 contra o PDF de 15 páginas da versão publicada de Trigo-Rodríguez, Gritsevich e Blum (Frontiers in Astronomy and Space Sciences 13:1908441, DOI 10.3389/fspas.2026.1908441, com Tabelas 1 e 2 e Figuras 1 a 6), contra o comunicado do CSIC republicado pelo Astrobiology.com em 11 de dezembro de 2026 e contra a ficha de apuração da edição; "p. N" é a página N do PDF, igual ao número impresso no rodapé do artigo (p. 1 é a do resumo), e "§N" é o N-ésimo parágrafo de texto da matéria já corrigida, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 400 afirmações conferidas (números, unidades, incertezas, datas, nomes, afiliações, instrumentos, instituições, atribuições, relações de causa e efeito e os 31 trechos entre aspas).
- figuras.json: 6 legendas comparadas com a legenda original e com a imagem (cerca de 85 afirmações, incluindo crédito, página, rótulo original e texto alternativo de cada figura) e 6 marcadores conferidos.
- editorial.json e fonte.json: cerca de 45 afirmações (título, linha fina, chamada, tags, fontes, autores, afiliações, identificadores, datas, licença, número de páginas e de figuras).
- Total aproximado: 530 afirmações.
- Saldo: 10 erros ou imprecisões corrigidos no texto, 4 suavizações, 17 acréscimos de completude no texto e 2 nas legendas, 9 contextos externos novos (8 de confiança alta, 1 média), 2 correções de metadado e 5 reorganizações de parágrafo (quatro divisões e um parágrafo novo), que levaram a matéria de 44 para 49 parágrafos de texto, nenhum acima de 160 palavras.
- Todas as citações diretas conferem com frases existentes no artigo ou no comunicado, traduzidas sem suprimir condição. Uma fala do comunicado (Trigo-Rodríguez sobre a Comet Interceptor) entrou como paráfrase, porque o original usa um adjetivo vetado pelo manual da casa.
- Validadores, depois das correções: `validar.py materia` APROVADO (6.246 palavras, 49 parágrafos, 6 figuras no texto); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO; `validar.py fonte` APROVADO. A estimativa de palavras de editorial.json foi regravada com o número do validador (6.246).

## 2. Correções (como estava → como ficou)

Erros e imprecisões

1. §39. Estava: "Belyakov e colegas, num comunicado rápido de 2026, mediram no Observatório Palomar, na Califórnia, entre 580 e 1.020 nanômetros, um espectro relativamente plano, com inclinação negativa de cerca de 3% a cada 100 nanômetros". Ficou: "Belyakov e colegas, num comunicado rápido de julho de 2025, mediram com o telescópio de 200 polegadas, cerca de 5 metros, do Observatório Palomar, na Califórnia, entre 580 e 1.020 nanômetros, um espectro relativamente plano, sem linhas de emissão notáveis e, segundo o artigo, com inclinação negativa de cerca de 3% a cada 100 nanômetros". Motivo: o artigo cita o trabalho como "Belyakov et al. (2026b)", mas a referência é o Astronomer's Telegram nº 17276 (p. 13, lista de referências), publicado em 7 de julho de 2025 com observações de 3 de julho de 2025; o ano 2026 está errado na fonte. Acrescentados também o telescópio de 200 polegadas (título da referência) e a ausência de linhas de emissão (p. 10). Fonte: p. 10 e p. 13.
2. §39. Estava: "Na leitura da reportagem, parte da aparente contradição com o espectro vermelho vem da faixa de cores, já que os pontos do cometa sobem com força no verde e no vermelho e se achatam no infravermelho próximo. Isso torna difícil, admitem os autores, estabelecer uma semelhança direta entre os materiais de laboratório e a poeira da cabeleira." Ficou: a frase "Isso torna difícil…" foi levada para logo depois da inclinação abaixo de 1% dos condritos, que é o seu referente no artigo, e a inferência da reportagem foi trocada por "As primeiras observações pesam mais nessa avaliação, porque vieram antes que a cabeleira evoluísse muito, e nem elas coincidem. […] O artigo não explica como esse espectro plano se concilia com o vermelho descrito por Yang nos comprimentos de onda mais curtos." Motivo: a inferência não se sustenta, porque a faixa de Belyakov (580 a 1.020 nm) inclui o trecho em que o espectro de Yang sobe; o artigo diz que as duas medidas só se parecem acima de 900 nm e diferem nos comprimentos de onda mais curtos, sem conciliá-las. Fonte: p. 10.
3. §42. Estava: "Gray e colegas (2025) encontraram no 3I um ramo de polarização negativa […] de 17 graus, combinação sem precedentes, e um máximo de polarização acima de 30%, maior que na maioria dos cometas." Ficou: "[…] de 17 graus, combinação sem precedentes; as observações polarimétricas disponíveis, diz o artigo, mostram ainda um máximo de polarização acima de 30%, maior que na maioria dos cometas." Motivo: o artigo não atribui o máximo acima de 30% a Gray e colegas, e sim às "existing polarimetric observations". Fonte: p. 8.
4. §1. Estava: "o telescópio robótico Joan Oró, na serra do Montsec, na Catalunha, registrou um borrão de luz de magnitude 15,7". Ficou: "a rede de telescópios catalães liderada pelo robótico Joan Oró, na serra do Montsec, registrou um borrão de luz de magnitude 15,7". Motivo: a Tabela 2 não diz qual telescópio fez a medida de 1º de setembro; o artigo diz que usou vários observatórios da Catalunha, "mainly" o TJO. Fonte: p. 3 e p. 6.
5. §23 e §24. Estava, no parágrafo do periélio: "Os pesquisadores argumentam que pequenas quantidades de água podem ficar líquidas em microambientes da matriz porosa, como achado recentemente no asteroide Ryugu. Num corpo com metal fino, essa água morna provocaria corrosão […] 'ainda está por ser visto', escrevem." Ficou, em parágrafo próprio: "Os pesquisadores argumentam que, já a 2,5 UA, pequenas quantidades de água podem ficar líquidas em microambientes da matriz porosa, como achado recentemente no asteroide Ryugu. Citam trabalhos segundo os quais a camada superficial do gelo de água fica bem mais móvel perto de 210 kelvins e grãos microscópicos de gelo mudam de comportamento nas colisões acima de cerca de 200 kelvins, temperaturas bem abaixo do ponto triplo. Num corpo com metal fino […]". Motivo: no artigo, a água líquida em microambientes e o "still needs to be seen" se referem às condições a 2,5 UA, não ao periélio; colocados sob o periélio, pareciam depender dos 329 K. Fonte: p. 6 e p. 8.
6. §37. Estava: "O artigo cita o asteroide (21) Lutécia, visitado em 2010 pela sonda Rosetta, da ESA, cuja densidade de (3,4 ± 0,3) × 10³ kg/m³, mais de três vezes a da água, indica um interior rico em metal." Ficou: "Como análogo do asteroide de onde viriam meteoritos assim, o artigo cita (21) Lutécia, […] indica um interior resistente e rico em metal; a temperatura da superfície medida pela Rosetta, 245 kelvins, fica perto da estimada para o 3I a 2,5 UA." Motivo: no artigo, Lutécia é análogo do corpo-pai dos condritos CH e CB ("a strong and metal-rich interior"), não do cometa; o texto deixava a relação solta. Fonte: p. 2.
7. §7. Estava: "mostraram que ele não passou perto de nenhuma estrela nos últimos 10 milhões de anos, num raio de cerca de 500 parsecs". Ficou: "mostraram que ele não teve encontros próximos com estrelas nos últimos 10 milhões de anos, considerando as estrelas num raio de cerca de 500 parsecs". Motivo: os 500 pc delimitam a amostra de estrelas do Gaia DR3 analisada ("any stars within about 500 pc"), não a distância mínima de passagem. Fonte: p. 2.
8. §14. Estava: "Com rotação de 16 horas, todas as faces do núcleo passaram várias vezes sob o Sol em poucos dias". Ficou: "Com rotação de 16 horas, o núcleo completou cerca de nove voltas nos seis dias do salto, pelas contas da reportagem". Motivo: que todas as faces recebam Sol depende da orientação do eixo, que o artigo não dá; o artigo só diz que, com a rotação de 16 h, o aumento poderia representar a ativação de toda a superfície. Fonte: p. 7.
9. §31. Estava: "As amostras vieram da coleção antártica da NASA". Ficou: "As amostras principais vieram da coleção antártica da NASA". Motivo: parte dos meteoritos da Figura 5 não é antártica (Allende, Kainsaz, Chelyabinsk, Kendleton). Fonte: p. 4 e p. 11.
10. §6. Estava: "o bastante para ir de São Paulo ao Rio de Janeiro em pouco mais de seis segundos". Ficou: "o bastante para ir de São Paulo ao Rio de Janeiro, em linha reta, em pouco mais de seis segundos". Motivo: os seis segundos valem para a distância em linha reta (cerca de 357 km); pela estrada (cerca de 430 km) seriam mais de sete. Contexto externo; ver seção 5.

Suavização

11. §1. Estava: "comparada à de fragmentos de asteroides recolhidos no gelo da Antártida, indica que o forasteiro é feito de ingredientes parecidos". Ficou: "[…] sugere que o forasteiro é feito de ingredientes parecidos". Motivo: o artigo diz que as características espectrais "suggest" que o cometa "may be similar, but not identical". Fonte: p. 1.
12. §35. Estava: "o GRA 95229 tem dez vezes mais aminoácidos". Ficou: "o GRA 95229 tem cerca de dez vezes mais aminoácidos". Motivo: o artigo diz "an order of magnitude more". Fonte: p. 7.
13. §25. Estava: "O método produz artefatos radiais, e as estruturas precisam ser lidas com cuidado." Ficou: "O método também pode criar estruturas artificiais, e o que ele mostra precisa ser lido com cuidado." Motivo: contexto externo que não está na fonte; "radiais" era específico demais.
14. §43. Estava: "O asfalto reflete de 5% a 10% da luz". Ficou: "O asfalto reflete cerca de 5% a 10% da luz". Motivo: contexto externo; o valor varia com o desgaste (asfalto novo fica perto de 4%).

Completude

15. §3. Acrescentado: "foi revisado em 14 de outubro". Fonte: p. 1.
16. §5. Acrescentado: "O próprio grupo o acompanhou e viu o brilho subir de forma regular, sem saltos nem surtos no período observado; depois do periélio, outros astrônomos registraram um surto e uma provável fragmentação do núcleo." Motivo: contraste direto com o salto do 3I. Fonte: p. 1 e p. 2.
17. §6. Acrescentado: "Segundo Taylor e Seligman (2025), citados no artigo, a velocidade alta em relação às estrelas da vizinhança solar pode indicar que ele foi expulso de outra população de estrelas e acelerado por encontros com estrelas e nuvens moleculares ao longo de 10 bilhões de anos." Fonte: p. 2.
18. §9. Acrescentado: "Segundo o artigo, Cordiner e colegas notaram que esses valores ficam 4,5 desvios-padrão acima dos típicos de cometas do Sistema Solar à mesma distância do Sol." Fonte: p. 3.
19. §11 e §12. O parágrafo dos observatórios foi dividido em dois (observatórios; técnica de fotometria) e ganhou: o TJO "pertence ao governo da Catalunha" (p. 13, agradecimentos); "A câmera do TJO tem um detector de 4 mil por 4 mil pixels e cobre um campo de 27,5 minutos de arco de lado" (p. 3); as aberturas dos telescópios menores, "um de 51 centímetros de abertura em Pujalt e outro de 25 centímetros no Montseny" (Tabela 1, p. 4); e "parte das medidas de julho no filtro vermelho veio de Toni Santana, da Universidade de Barcelona" (p. 4 e p. 13).
20. §15. Acrescentado: "como indicou a fotometria em cores feita por Zhang e Battams (2026) com os coronógrafos espaciais LASCO e CCOR-1". Fonte: p. 4.
21. §16. Acrescentado: "O cálculo foi corrigido para o ângulo de fase, o ângulo entre o Sol e a Terra visto do cometa, que variou de 2,5 a 23 graus no período." Fonte: p. 5 e p. 6.
22. §17 (parágrafo novo, separado do Afρ). Acrescentado: "Os dados do grupo concordam com a variação da produção de poeira com o inverso do quadrado da distância ao Sol, típica de material muito volátil, encontrada por Jewitt e Luu (2025). Esses autores viram na cabeleira predomínio de grãos de cerca de 100 micrômetros, a espessura de um fio de cabelo, e mediram para o 3I um índice heliocêntrico de atividade de 3,8, contra 1,8 do 2I/Borisov." Fonte: p. 7.
23. §19 (parágrafo novo). Acrescentados: início da emissão de CN em meados de agosto (Salazar Manzano e colegas, 2025); o 3I entre os poucos cometas com hidroxila confirmada além de 2,5 UA; HCN a 2,13 UA com o Telescópio James Clerk Maxwell (Coulson e colegas, 2026); metanol (Roth e colegas, 2026), estabilizado perto do periélio (Biver e colegas, 2026); fontes estendidas de água e comparação com o hiperativo 103P/Hartley 2; explicação de Combi e colegas (2026) para as produções de água discrepantes. Fonte: p. 8 e p. 9.
24. §21. Acrescentado: a resistência de 0,1 pascal é "valor previsto pela teoria e medido no cometa 67P/Churyumov-Gerasimenko". Fonte: p. 7.
25. §22. Acrescentado: "no ponto mais quente e a 0,0001 na média do hemisfério, supondo uma camada de poeira permeável". Fonte: p. 12 (conclusão c).
26. §24. Acrescentados os trabalhos sobre o gelo de água perto de 200 e 210 K (ver item 5); "essa água morna" passou a "água cada vez mais morna", como no original ("increasingly warm water"). Fonte: p. 6 e p. 8.
27. §37. Acrescentada a temperatura de 245 K medida pela Rosetta em Lutécia (ver item 6). Fonte: p. 2.
28. §40. Acrescentado: "e misturar silicatos, óxidos e metais ao material carbonáceo a reduz". Fonte: p. 11.
29. §41. Acrescentado: "Outra ideia, discutida por Gritsevich e colegas em 2025, seria recolher e analisar em laboratório a trilha de poeira deixada por um cometa interestelar, se isso for tecnicamente viável." Fonte: p. 11.
30. §47. O parágrafo da defesa planetária e das missões (155 palavras) foi dividido em dois, e §47 ganhou: "Cada objeto novo, escrevem os autores, provavelmente revelará propriedades inesperadas, capazes de testar e ampliar os modelos atuais." Fonte: p. 12 e p. 13.
31. §48. Acrescentado: "O alvo previsto é um cometa dinamicamente novo, em sua primeira viagem ao Sistema Solar interno, e um objeto interestelar só se houver um ao alcance, ressalva o artigo." (p. 2) e a paráfrase da fala do comunicado: "No comunicado do CSIC, Trigo-Rodríguez afirma que missões como essa vão visitar os próximos objetos interestelares e revelar muito mais detalhes sobre eles." Motivo: a ficha registra que a missão é citada por Trigo-Rodríguez; a ressalva do artigo impede que a fala pareça promessa de visita certa a um interestelar.
32. figuras.json, fig02: acrescentado que a data juliana é a "contagem contínua de dias usada pelos astrônomos". fig05: acrescentado que "o espectro do cometa aparece reescalado em cada um" dos painéis (visível nos eixos: cerca de 7 a 11% nos painéis CV e CO, 12 a 20% no CH, 27 a 43% no CB). Fonte: p. 5 e p. 11.

Contexto externo acrescentado (não está na fonte)

33. §6: "em linha reta" para a distância São Paulo–Rio (confiança alta; conta na seção 5).
34. §11: campo do TJO "quase o diâmetro aparente da Lua cheia" (confiança alta; conta na seção 5).
35. §15: LASCO e CCOR-1 são coronógrafos espaciais (LASCO no satélite SOHO; CCOR-1 no GOES-19) (confiança alta).
36. §17: 100 micrômetros, "a espessura de um fio de cabelo" (confiança alta; fios humanos vão de cerca de 20 a 180 micrômetros).
37. §19: CN, "radical de carbono e nitrogênio comum em cometas"; o Telescópio James Clerk Maxwell fica "no Havaí"; fontes estendidas como "gelo que sublima longe do núcleo" (confiança alta).
38. §39: o telescópio de 200 polegadas de Palomar tem "cerca de 5 metros" (confiança alta; 200 × 2,54 cm = 5,08 m).
39. §39: data do comunicado de Belyakov e colegas, julho de 2025 (confiança média: confirmada só pelo resumo de uma busca na web; ver pendências).
40. §48: definição de "cometa dinamicamente novo" como o que faz sua primeira viagem ao Sistema Solar interno (confiança alta).
41. §16: definição de ângulo de fase como o ângulo entre o Sol e a Terra visto do cometa (confiança alta).

Metadados

42. editorial.json, "estimativa_palavras": estava 5546; ficou 6246 (número do validador depois das correções).
43. materia.md, §19: grafia "Salazar-Manzano" unificada como "Salazar Manzano", a mesma do §10 (o artigo alterna as duas).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados, conferidos pelo conhecimento da redação):

- Idade do Sistema Solar, cerca de 4,6 bilhões de anos; definições de cometa e asteroide (iguais às da matéria 08 desta edição); significado da letra I na designação.
- 1I/'Oumuamua achado em 2017 pelo Pan-STARRS1, no Havaí, alongado e sem cabeleira visível; 2I/Borisov descoberto em 2019 pelo amador Gennadiy Borisov, na Crimeia.
- ATLAS: sigla em inglês de Asteroid Terrestrial-impact Last Alert System, rede financiada pela NASA.
- Velocidade de cerca de 58 km/s longe do Sol (velocidade hiperbólica em excesso; a busca na web confirmou 57,99 ± 0,10 km/s no artigo de descoberta e inclinação de 175°, igual à do artigo).
- Gaia é da ESA; JWST é da NASA, ESA e agência espacial canadense; SPHEREx é da NASA; JUICE é da ESA e segue para Júpiter (a referência Bockelée-Morvan e colegas, 2026, trata de observações do JUICE/MAJIS, p. 13).
- Raios cósmicos como núcleos atômicos de altíssima energia; unidade astronômica de cerca de 150 milhões de km; deutério e sua preferência pelo gelo em ambientes frios; escala kelvin e zero absoluto a −273,15 °C.
- Escala de magnitudes (5 magnitudes = fator 100); diâmetro aparente da Lua cheia, cerca de 31 minutos de arco; limite a olho nu perto da magnitude 6.
- Afρ criado por Michael A'Hearn e colegas (1984) e significado de A, f e ρ; gelo seco é CO₂ congelado; hidroxila como fragmento da água quebrada pela luz solar.
- HL Tau fotografado pelo ALMA, no Chile, em 2014; ponto triplo da água em 273,16 K e cerca de 611 Pa.
- Filtro de Larson-Sekanina, de 1984, que subtrai uma cópia girada da imagem; C6 com cerca de 15 cm de abertura; anticauda como efeito de perspectiva; jatos em espiral como padrão de núcleo em rotação com regiões ativas.
- Gemini Sul, de 8,1 m, no Chile; definições de espectro vermelho, espectro sem feições, meteorito, condrito, côndrulo, albedo e objeto transnetuniano (a mais de 30 UA).
- ANSMET em atividade desde 1976; 550 nm na luz verde; nomes dos grupos de condritos (Renazzo, que caiu na Itália em 1824; Vigarano; Ornans; Bencubbin; CH de "high metal"; Rumuruti).
- Murchison, caído na Austrália em 1969; reações criadas por Franz Fischer e Hans Tropsch na Alemanha nos anos 1920; magnetita é óxido de ferro; Allende, caído no México em 1969; Chelyabinsk, que explodiu sobre a Rússia em 2013; condritos ordinários como a classe mais comum.
- Lutécia visitada pela Rosetta em 2010; olivina como silicato de ferro e magnésio; tipo petrológico 2 (alteração aquosa) e 3 (pouco transformado); "R3 PRE 95404" aparece na legenda interna da Figura 1.
- Observatório Palomar na Califórnia; Bennu é asteroide; neve fresca reflete de 80% a 90%; corpos escuros brilham no infravermelho pelo próprio calor; VLT é do ESO, no Chile; carbonilas de níquel; Centauros entre Júpiter e Netuno; formamida em experimentos sobre a origem da vida.
- Giotto fotografou o núcleo do Halley em 1986; Comet Interceptor é da ESA com participação da JAXA e ficará estacionada no espaço à espera de um alvo.
- CSIC como maior instituição pública de pesquisa da Espanha; arXiv como repositório de artigos sem revisão por pares; Breda fica na província de Girona.

Confiança média:

- §43: asfalto com refletância de cerca de 5% a 10% (varia com o desgaste; já suavizado).
- §39: data de julho de 2025 do comunicado de Belyakov e colegas (resumo de busca; ver pendência 1).

## 4. Pendências para o editor humano

1. Comunicado de Belyakov e colegas (§39): o artigo o data como "2026b", mas a referência é o Astronomer's Telegram nº 17276, que, segundo o resumo de uma busca na web, saiu em 7 de julho de 2025 com observações de 3 de julho de 2025. A página do Astronomer's Telegram não foi aberta diretamente. O mesmo resumo fala em inclinação de "cerca de 3% a cada 100 nm" sem dar o sinal; o sinal negativo vem do artigo e está atribuído a ele no texto.
2. Velocidade de 58 km/s (§6): não está no artigo; confirmada só pelo resumo de busca (57,99 ± 0,10 km/s no artigo de descoberta, arXiv:2507.02757).
3. Valor lido em gráfico (§33): "os pontos do cometa sobem de cerca de 9% a 10% de refletividade perto de 500 nanômetros para 12% a 13% perto de 800 e depois se achatam" é leitura aproximada da Figura 1 pela reportagem, e o texto diz isso.
4. Inconsistências da fonte, registradas e não resolvidas: (a) o texto da p. 6 diz que o Afρ das primeiras noites ficou em "280–290 cm", mas a Tabela 2 dá 203 a 231 cm; a matéria usa a tabela. (b) A p. 7 diz que o Afρ ficou dez vezes maior "when the comet crossed 2.5 au", mas na tabela o valor a 2,49 UA é 812 cm; o fator dez só aparece no máximo de 30 de setembro (2.340 cm, a 1,715 UA), que é como a matéria o apresenta. (c) A ativação é situada a 2,53 UA, mas a 2,492 UA (1º de setembro) o cometa ainda estava em 15,7; o salto aparece entre 2,492 e 2,318 UA. (d) A p. 9 dá massa de "2 × 10^18 kg" para um corpo de 1 km com densidade de 0,5 g/cm³; a conta dá cerca de 2,6 × 10^11 kg (1 km de diâmetro) ou 2,1 × 10^12 kg (1 km de raio); o número não foi usado. (e) O texto chama de "Figure 2" os espectros dos condritos, que estão na Figura 1. (f) O texto da p. 10 diz que a Figura 5 inclui condritos CR, mas o painel é de CB (MAC 02675). (g) A inclinação do espectro aparece como vermelha (p. 1, p. 4, p. 12) e também como "blue negative" (p. 4), e a frase de que a inclinação de Yang era "approximately 5%–7% lower at shorter wavelengths" (p. 10) é ambígua; a matéria diz que o artigo não concilia as medidas. (h) Sublimação "vigorosa" do gelo de água (p. 6) versus "probably not fully achieved" (conclusão b); a matéria registra a tensão (§18). (i) Albedo de 10% assumido para cometas (p. 4), de 4% em Hui e colegas (p. 2) e abaixo de 5% pela polarimetria (p. 8). (j) O enriquecimento em deutério é atribuído a Salazar Manzano e colegas (p. 2) e a Cordiner e colegas (p. 7); a matéria segue a p. 2. (k) A razão CO/CO₂ "40 vezes maior" depois do periélio (Shinnaka, 2026) e a razão CO/H₂O de 1,65 ± 0,09 (p. 3) têm redação confusa e não foram usadas. (l) Distância de 4,55 UA na descoberta (p. 4) contra 4,448 UA na primeira linha da tabela (2 de julho); a matéria usa a tabela. (m) A Tabela 2 se diz de "R magnitude", mas as colunas são g' e r', e a última linha repete a data de 2 de outubro com data juliana que corresponde ao fim do dia. (n) O ângulo de inversão da polarização aparece como "17", sem unidade; a matéria escreve "17 graus". (o) O artigo diz que as observações do solo ficaram impossíveis depois de novembro de 2025; a matéria diz só "durante parte da passagem" (§28).
5. Estágio de publicação: versão final publicada em 10 de dezembro de 2026 (recebido em 13 de junho, revisado em 14 de outubro, aceito em 21 de outubro de 2026). A versão preliminar do arXiv (2511.19112, novembro de 2025) tem outro título e não foi usada para dados.
6. Licença e direitos das figuras: artigo em CC BY 4.0. A Figura 3 é foto do astrofotógrafo Pau Montplet i Sanz, publicada dentro do artigo; o crédito segue o formato da ficha e o nome do fotógrafo aparece só na legenda. O editor pode querer incluí-lo também na linha de crédito.
7. Atribuições apoiadas só no comunicado: afiliação de Bin Yang (Universidade Diego Portales), Blum como "professor", faixa de diâmetro de 0,3 a 5,6 km (o limite inferior não está no PDF), "sete vezes mais abundante que a água", ICE-CSIC como único repositório da coleção antártica na Espanha, "dezenas" de espectros comparados (o PDF mostra 14 meteoritos) e as falas dos três autores.
8. A fala de Trigo-Rodríguez sobre a Comet Interceptor (§48) foi parafraseada, não citada entre aspas, porque o original usa "fascinating", adjetivo vetado pelo validador da casa. A data de lançamento "por volta de 2029" é do artigo; o calendário atual da ESA não foi conferido.
9. Inferências e contas da redação, marcadas no texto: "milhares de vezes mais fraco" (§1), "cerca de 690 vezes" (§13), "menos de 0,2 magnitude, um ganho inferior a 20%" (§13), "quase seis vezes" (§1, §13), "cerca de nove voltas" (§14), "cem vezes maior" (§15), "um milionésimo da pressão do ar" (§21). As analogias (refrigerante, pão cru, castelo de bolinhas de gude, vidro embaçado, carta chamuscada) são da redação.
10. Endereços que não abriram: nenhum endereço foi recusado nesta checagem; a página do Astronomer's Telegram não foi acessada diretamente (pendência 1).
11. Versão conferida: PDF da versão publicada, 15 páginas, DOI 10.3389/fspas.2026.1908441; comunicado do CSIC na republicação do Astrobiology.com de 11 de dezembro de 2026.

## 5. Contas refeitas

- §1: 15,7 − 6,0 = 9,7 magnitudes; 10^(0,4 × 9,7) = 10^3,88 ≈ 7.600 (com limite 6,5: 10^(0,4 × 9,2) ≈ 4.800). "Milhares de vezes": confere.
- §1 e §13: 15,7 − 13,8 = 1,9 magnitude; 10^(0,4 × 1,9) = 10^0,76 ≈ 5,75. "Quase seis vezes": confere.
- §13: 18,3 − 11,2 = 7,1 magnitudes; 10^(0,4 × 7,1) = 10^2,84 ≈ 692. "Cerca de 690 vezes": confere.
- §13: lei m = m₀ + 5 log Δ + 2,5 n log r com n = 2,2. Variação de Δ: 5 × log(2,557/2,574) = 5 × (−0,0029) = −0,014. Variação de r: 5,5 × log(2,318/2,492) = 5,5 × (−0,0314) = −0,173. Soma: −0,187 magnitude; 10^(0,4 × 0,187) = 10^0,075 ≈ 1,19, ganho de 19%. "Menos de 0,2 magnitude, inferior a 20%": confere.
- §13: periélio em 29 de outubro; 30 de setembro está 29 dias antes. "A um mês": confere.
- §14: 6 dias × 24 h = 144 h; 144 / 16 = 9 voltas.
- §15: 12 − 7 = 5 magnitudes = fator 10^(0,4 × 5) = 100. Confere.
- §16: 2.340 / 231 = 10,1 (primeiro ponto da tabela); 2.340 / 203 = 11,5 (menor valor). "Dez vezes o valor inicial": confere.
- §6: distância São Paulo–Rio em linha reta, cerca de 357 km; 357 / 58 = 6,2 s. Pela estrada, cerca de 430 km: 7,4 s (daí "em linha reta").
- §7: 11 / 4,6 = 2,4. "Mais que o dobro da idade do Sistema Solar": confere. 500 pc × 3,2616 anos-luz/pc = 1.631 anos-luz. "Perto de 1.630": confere.
- §10: 30 − 273,15 = −243,15 °C. "−243 °C": confere.
- §11: 27,5 minutos de arco contra cerca de 31 da Lua cheia: 89%. "Quase o diâmetro": confere.
- §12: 10 segundos de arco a 3,446 UA: 3,446 × 1,496 × 10⁸ km × (10 / 206.265) = 24.990 km; a 2,492 UA: 18.070 km. "De 25 mil a 18 mil": confere. Lua cheia ≈ 1.860 segundos de arco; 1.860 / 10 = 186. "Cerca de 1/180": confere (com Lua de 30 minutos de arco, 1/180 exato).
- §18: 2,5 × 149,6 milhões de km = 374 milhões de km. Confere.
- §21: 0,1 Pa / 101.325 Pa = 9,9 × 10⁻⁷, cerca de um milionésimo. Confere.
- §22: 241 − 273,15 = −32,15 °C; 203 − 273,15 = −70,15 °C. Confere. Seixo de 10 mm de raio = 2 cm de diâmetro, tamanho de bola de gude. Confere.
- §23: 1,356 × 149,6 = 202,9 milhões de km. "Cerca de 203 milhões": confere. 329 − 273,15 = 55,85 °C (56 °C); 277 − 273,15 = 3,85 °C (4 °C). Confere.
- §27: 50.000 km / 12.742 km (diâmetro da Terra) = 3,9. "Quase quatro vezes": confere.
- §37: densidade de Lutécia 3.400 kg/m³ / 1.000 kg/m³ = 3,4. "Mais de três vezes a da água": confere.
- §39: 200 polegadas × 2,54 cm = 508 cm = 5,08 m. "Cerca de 5 metros": confere.
- §45: balanço de 3 H₂O + 7 CO → 5 CO₂ + C₂H₆: carbono 7 = 5 + 2; oxigênio 3 + 7 = 10 = 10; hidrogênio 6 = 6. Confere. 0,5 g/cm³ é metade de 1,0 g/cm³. Confere.
- Pendência 4(d): esfera de 1 km de diâmetro: (4/3)π(500 m)³ = 5,24 × 10⁸ m³ × 500 kg/m³ = 2,6 × 10¹¹ kg; de 1 km de raio: 4,19 × 10⁹ m³ × 500 = 2,1 × 10¹² kg; o artigo diz 2 × 10¹⁸ kg.
- Pendência 4(m): data juliana 2.460.951,26 = 2 de outubro de 2025, 18h; 2.460.951,49 = 2 de outubro, perto da meia-noite (2,99).
- Figuras: 19 de novembro − 29 de outubro = 21 dias ("três semanas", fig03); 13,216 de novembro − 29 de outubro = 15 dias ("duas semanas", fig04).

## 6. Figuras

- fig01 (Figure 1, p. 5): legenda confere com o original e com a imagem (losangos azul-escuros a partir de cerca de 470 nm; GRA 95229 em lilás, LAP 02342 em bege, EET 92159 em azul, PRE 95404 em laranja; eixo de 400 a 1.000 nm e de 6 a 16%). Sem correção. Marcador depois de §32 (escolha dos três CR e do R) e antes de §33 (resultado da comparação): posição correta.
- fig02 (Figure 2, p. 5): legenda confere (pontos azuis no filtro g', laranja no r'; eixo vertical invertido de 10 a 18; seta "activation by sublimation of ices"). Acrescentada a explicação de data juliana. Marcador depois de §12 (técnica de fotometria) e antes de §13 (números da curva de brilho): posição correta.
- fig03 (Figure 3, p. 8): legenda confere (detalhe com a imagem original embaixo à direita, cabeleira esverdeada e estrelas riscadas; imagem filtrada em cores falsas e negativo; anticauda; duas setas para as ondulações). Data de 19 de novembro confere com "três semanas depois do periélio". Sem correção. Marcador depois de §26 (imagem de Pau Montplet i Sanz) e antes de §27 (jatos de 50 mil km): posição correta.
- fig04 (Figure 4, p. 10): legenda confere (painel a em cima, 6,5 minutos com a MEIA2 em 13 de novembro de 2025; painel b embaixo, mais ampliado, com cruz vermelha no falso núcleo; sul em cima, oeste à direita; barras de 1 minuto de arco). Sem correção. Marcador depois de §25 (imagem do TJO e filtro de Larson-Sekanina) e antes de §26: posição correta.
- fig05 (Figure 5, p. 11): legenda confere com os seis painéis (CV, CO, CH, CB, R e OC) e com os nomes dos meteoritos nas legendas internas; a figura tem painel CB, e não CR, ao contrário do texto do artigo (pendência 4f). Acrescentado que o espectro do cometa aparece reescalado em cada painel. Marcador depois de §36 (comparação com outros grupos): posição correta.
- fig06 (Figure 6, p. 12): legenda confere (GRA 95229 em cima, côndrulos ricos em olivina em matriz escura, barra vermelha de 500 μm; PCA 91467 embaixo, metal em azul-claro, côndrulos fragmentados, barra branca de 1 mm). Sem correção. Marcador depois de §37 (cenário CH e PCA 91467) e antes de §38 (descrição ao microscópio): posição correta.
- Créditos: as seis figuras levam "Crédito: Trigo-Rodríguez, Gritsevich e Blum (2026), Frontiers in Astronomy and Space Sciences · CC BY 4.0", como manda a ficha. Nenhuma legenda cita outra figura pelo número do artigo. A imagem de destaque do post (recorte da Figura 3) não foi usada à parte.
