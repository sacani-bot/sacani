# VERIFICAÇÃO — matéria 01 (planetas confirmados do Gaia DR4, PDS 70 e e o deserto das anãs marrons) · edição de 13 de dezembro de 2026

Checagem adversarial feita em 13 de dezembro de 2026 contra o texto integral do artigo (arXiv:2612.06171v1, PDF de 47 páginas com cabeçalho "A&A proofs", aceito na Astronomy & Astrophysics), a página do arXiv, as notas do NASA Exoplanet Archive de 3 e 11 de dezembro de 2026, a página da missão Gaia no mesmo arquivo e a postagem do Astrobiology.com; "p. N" é a página do PDF do artigo, e "§N" é o número do parágrafo na versão final da matéria (50 parágrafos).

## 1. Quanto foi conferido

- materia.md: cerca de 340 afirmações (números, unidades, incertezas, datas, nomes, instrumentos, instituições, autoria, causa e efeito e 15 trechos entre aspas).
- figuras.json: 46 legendas, com cerca de 190 afirmações, comparadas com a legenda original e com a imagem; 46 créditos.
- editorial.json: cerca de 15 afirmações (título, linha fina, chamada, fontes); fonte.json: cerca de 20 campos (autores, datas, DOI, licença, estágio).
- Saldo: 25 erros ou imprecisões corrigidos (12 no texto e 13 nas legendas), 19 suavizações (11 no texto e na chamada, 8 nas legendas), 14 acréscimos de completude, 2 explicações de contexto acrescentadas e 1 ajuste de metadados (estimativa de palavras).
- O texto passou de 46 para 50 parágrafos (dois parágrafos novos e duas divisões) e de 5.627 para 6.359 palavras; nenhum parágrafo passa de 160 palavras.
- Validadores ao fim: matéria APROVADO (6.359 palavras, 50 parágrafos, 46 figuras, 1 aviso por duas figuras seguidas); editorial APROVADO; figuras APROVADO (46).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §40. Estava: "que K. Zhang e colegas encontraram em 2025". Ficou: "que K. Zhang encontrou em 2025, em estrelas de menor massa". Motivo: a referência é Zhang (2025), ApJL 995, L55, de autor único, e o deserto de microlentes vem de hospedeiras de menor massa (p. 9; referências, p. 28).
2. §14. Estava: "a solução do catálogo implica um companheiro de cerca de 0,93 massa solar, e o reajuste dá de 0,38 a 0,74". Ficou: o ajuste de máxima verossimilhança reproduz 0,93; a distribuição de probabilidades, com excentricidade mal determinada, dá valor mais provável de 0,45, mediana de 0,50 e faixa de 0,38 a 0,74. Motivo: o reajuste não "dá de 0,38 a 0,74"; esse é o intervalo de 16% a 84% da distribuição a posteriori (Tabela 8, p. 22; p. 21).
3. §9. Estava: "comparou a média de 32 espectros de 2018 com a de 16 de 2020". Ficou: "a mediana". Motivo: o teste usa a CCF mediana (p. 22; Fig. 24).
4. §21. Estava: "A amplitude do movimento da estrela principal, nos painéis inferiores acima". Ficou: "A amplitude da velocidade da estrela principal no ritmo do companheiro externo, no painel inferior direito acima". Motivo: o artigo aponta a série de velocidades do companheiro externo, no painel inferior direito (p. 26).
5. §39. Estava: "Como nenhuma anã vermelha atende". Ficou: "Como nenhuma anã vermelha de tipo M1.5 ou mais fria atende". Motivo: anãs M0 a M1.5 estão na faixa G9–M1.5, que contribui para os catálogos; só as faixas M1.5–M5.5 e M5.5 ou mais frias ficam de fora (p. 9; Fig. 6).
6. §40. Estava: "Uma faixa quase vazia separa planetas e anãs marrons leves, embaixo, das estrelas, em cima." Ficou: a faixa de escassez separa as anãs marrons mais massivas e as estrelas companheiras do adensamento de planetas gigantes e anãs marrons leves. Motivo: "A deficit separates the more massive brown dwarfs and stellar companions from an overdensity at lower brown-dwarf and giant-planet masses" (p. 9).
7. §6. Estava: "as descartadas [...] se acumulam nos períodos curtos e pouco acima de 300 dias". Ficou: incluem órbitas curtas que implicariam companheiros pesados, excesso de órbitas de perfil, acúmulos perto de um ano e de órbitas muito alongadas, além de órbitas talvez reais, mas mal determinadas, entre 1.000 e 2.500 dias. Motivo: descrição do filtro nas pp. 3–4; não há acúmulo descrito "pouco acima de 300 dias".
8. §12. Estava: "O limite de detecção [...] sobe depressa a partir de cerca de 1.200 dias, porque órbitas mais longas que os 66 meses de observação ficam incompletas." Ficou: abaixo de 1.200 dias o sinal precisa superar 4,5 vezes a precisão; acima disso, a exigência cresce com o quadrado do período. Motivo: o critério está na p. 41; a causa atribuída era inferência e não fechava (1.200 dias são menos que os 66 meses, cerca de 2.000 dias). A razão real da janela de 300 a 3.000 dias foi posta no §42 (p. 11).
9. §50. Estava: "cai mais depressa nas estrelas a 200 parsecs do que nas que estão a 50". Ficou: "na amostra que vai até 200 parsecs do que na restrita a 50". Motivo: as curvas são de amostras limitadas por volume (p. 41; Fig. E.3).
10. §5. Estava: "semieixo maior, o raio médio da elipse". Ficou: "semieixo maior, a metade do eixo mais longo da elipse". Motivo: definição errada.
11. §3. Estava: "soma 453 assinaturas no registro do arXiv". Ficou: "reúne 453 nomes na lista de autores do arXiv, contando a própria colaboração". Motivo: a contagem de 453 inclui a entrada "Gaia Collaboration" (página do arXiv).
12. §2. Estava: "É um mapa ilustrativo da luz difusa [...] O anel claro é o disco externo, com raio de cerca de 54 unidades astronômicas". Ficou: é a imagem residual da luz difusa, com o brilho realçado; a elipse pontilhada reproduz a geometria do disco externo medida por Keppler e colegas em 2019, um anel de cerca de 54 UA. Motivo: a elipse é sobreposta para ilustração, com a geometria de Keppler et al. (2019), e a imagem é multiplicada pelo quadrado da distância projetada (p. 23; Fig. 25).

### Suavização

13. §10. Estava: "de cerca de 15,5 graus, quase alinhada, ou de cerca de 109 graus". Ficou: "uma pouco inclinada, de cerca de 15,5 graus, e outra fortemente inclinada, de cerca de 109 graus, ainda permitida pela astrometria". Motivo: "modest inclination" e "strongly inclined and remains allowed" (p. 22).
14. §9. Estava: "não traz a assinatura de uma segunda estrela". Ficou: "não traz a assinatura que uma estrela quase gêmea deixaria". Motivo: o artigo diz "lacks the secondary signature expected from such a binary"; uma companheira de 10% do brilho não é excluída pelo teste (p. 22; Fig. 24).
15. §13. Estava: os valores do trânsito "coincidem com os do Gaia". Ficou: "são compatíveis com os do Gaia" (p. 21; Fig. G.1).
16. §22. Estava: "ficam bem abaixo de 1, em torno de 0,76 [...] e 0,21". Ficou: "ficam abaixo de 1, sobretudo no externo" (Tabela 11, p. 26).
17. §25. Estava: "dos que podem se desfazer". Ficou: "dos que não têm essa garantia e pedem investigação adicional". Motivo: o critério de Hill garante estabilidade quando passa; quando não passa, o artigo pede investigação, não afirma ruptura (p. 16).
18. §28. Acrescentado "Pela leitura do gráfico" antes dos valores do histograma de inclinações (Fig. 17; a fonte não traz esses números no texto).
19. §29. Estava: "À esquerda da linha vermelha [...] as órbitas são quase coplanares". Ficou: "as inclinações ficam abaixo de cerca de 35 graus [...] em leitura aproximada da reportagem" (Fig. 19).
20. §4. Acrescentado "em leitura aproximada do gráfico" ao valor de cerca de 0,01 milissegundo de arco (Fig. E.1).
21. §41. Acrescentado "pela leitura das cores feita pela reportagem" à tendência ao vermelho abaixo de cerca de 23 massas de Júpiter (Fig. 8).
22. §1. Estava: "e, ao que tudo indica, o de maior massa do trio". Ficou: "e, provavelmente, o de maior massa do trio". Motivo: "probably the most massive" (p. 23).
23. editorial.json, chamada_redes. Estava: "pesou pelo bamboleio da estrela um terceiro planeta". Ficou: "detectou pelo bamboleio da estrela um terceiro planeta".

### Completude

24. §11 (parágrafo novo). Robustez da detecção de PDS 70 e: ΔBIC de 47,8 sobre o modelo sem companheiro e de 22,1 sobre a melhor alternativa ligada à varredura; probabilidade de alarme falso do periodograma de 10 elevado a −9,1; a cadeia de binárias recupera a mesma órbita; excentricidade de 0,39 (+0,22/−0,20); o candidato PDS 70 d, a cerca de 13 UA, segue em debate (pp. 21–22).
25. §12. PDS 70 e fica dentro do disco interno compacto (p. 22); períodos de b e c convertidos para cerca de 96 e 203 anos.
26. §13. Kepler-1541 a cerca de 417 parsecs, ou 1.360 anos-luz (Tabela 8, p. 22).
27. §15. A diferença de 0,27 dia está bem dentro da incerteza astrométrica, e a concordância em período e fase indica que sinal do Gaia e trânsitos vêm do mesmo companheiro; precedentes KOI-74 e KOI-256 (p. 21).
28. §18. Gaia-14 a cerca de 90 parsecs, ou 293 anos-luz (paralaxe de 11,140 mas, Tabela 10, p. 25).
29. §20. Gaia-14 b entrou na lista de exoplanetas confirmados do Gaia DR4 (p. 25).
30. §42. Razão da janela de 300 a 3.000 dias, nas palavras do artigo (órbitas curtas dão sinais menores; as longas ficam incompletamente cobertas pelos 66 meses) e os 646 companheiros abaixo de 23,1 massas de Júpiter (pp. 11 e 20).
31. §43 (divisão do antigo parágrafo da amostra ouro). Os 16 companheiros conhecidos são 13 abaixo de 13 e três acima de 23,1 massas de Júpiter, nenhum entre esses limites; TOI-2537 c com inclinação de 100 ± 6 graus; Gaia-4 b não é recuperação independente; a orientação desconhecida dos nodos impede medir a inclinação mútua dos quatro planetas novos (p. 20; Tabela 7, p. 21).
32. §44. Grether e Lineweaver (2006) situaram o mínimo perto de 31 (+25/−18) massas de Júpiter para estrelas vizinhas de tipo solar e períodos abaixo de cinco anos (p. 2).
33. §45. As hospedeiras continuam ricas em metais até a transição, com medianas de +0,19 (3,9 a 10 MJup) e +0,26 (10 a 23,1 MJup), sem o declínio acima de 4 a 10 MJup relatado por velocidade radial (p. 14).
34. §46. O degrau aparece em todas as faixas de distância e nas duas metades da faixa de cores, com amplitude de +0,10 a +0,25 dex (p. 13).
35. §47 (parágrafo novo). Teste preliminar com hospedeiras F0 a G9: transição em 25,4 MJup (G0–G9) e 39,0 MJup (F0–G0); ajustes exploratórios favorecem uma fronteira que cresce com a massa da hospedeira; um efeito de seleção poderia agir no mesmo sentido, "We have identified no such effect but cannot rule one out" (pp. 13 e 15). O §48 passou a abrir com "Outras duas ressalvas".
36. §14 e §15. O antigo parágrafo de Kepler-1541 foi dividido em dois para acomodar a massa corrigida e os acréscimos sem passar de 160 palavras.
37. §6, §11 e §18. A definição de excentricidade foi para o primeiro uso no texto (§11); o §6 passou a dizer "órbitas muito alongadas".

### Contexto externo acrescentado

38. §11. Explicação do BIC ("penaliza modelos com parâmetros demais") e do periodograma ("a busca de ritmos repetidos nos dados"); definições de manual, confiança alta.

### Metadados

39. editorial.json: estimativa_palavras de 5627 para 6359, a contagem do validador.
40. fonte.json: sem mudança. Autores, datas (recebido em 5/10/2026, aceito em 27/11/2026, enviado ao arXiv em 3/12/2026), DOI do arXiv e licença CC BY 4.0 conferem com a página do arXiv e com o PDF.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (conhecimento consolidado, coerente com as demais fontes da pauta; não houve busca na web nesta etapa):
- PDS 70 na direção da constelação do Centauro (coerente com a edição de 7 de dezembro de 2026).
- O Gaia trabalhou perto do L2, a cerca de 1,5 milhão de quilômetros da Terra.
- HARPS no telescópio de 3,6 metros de La Silla, no Chile; ESO como Observatório Europeu do Sul (o artigo confirma os dados do arquivo do ESO e o PI A.-M. Lagrange, nota 8, p. 22).
- Planetas anunciados nos anos 1960 em torno da Estrela de Barnard e depois descartados.
- Anos e prenomes do efeito von Zeipel-Lidov-Kozai (Hugo von Zeipel, 1910; Mikhail Lidov e Yoshihide Kozai, 1962; os anos conferem com as referências do artigo, p. 2) e prenomes de Mayor, Queloz e Udry, de Genebra (a referência Mayor, Queloz & Udry 1998 está na p. 28).
- NExScI no Caltech/IPAC como mantenedor do NASA Exoplanet Archive; Kepler como telescópio espacial da NASA.
- Anã branca com cerca de 0,6 massa solar num volume parecido com o da Terra; validação estatística de planetas; estrelas T Tauri ainda em contração; queima de deutério perto de 13 massas de Júpiter; acreção de núcleo e fragmentação gravitacional; microlentes gravitacionais; subgigantes; metalicidade como teor de elementos mais pesados que o hélio; efeito Doppler nas velocidades radiais.

Confiança média:
- §30. A circularização das órbitas internas mais curtas "atribuída às marés": o padrão é leitura da Fig. 18, e a explicação é conhecimento consolidado de binárias próximas, mas o artigo não a escreve nesse trecho.

## 4. Pendências para o editor humano

1. O DOI de revista que aparece nos metadados do arXiv (10.1051/0004-6361/202663…) está cortado e não resolve; a matéria usa o DOI do arXiv (10.48550/arXiv.2612.06171). Trocar quando o artigo sair na A&A.
2. O artigo está aceito, não publicado; foi conferida a versão v1 do arXiv (PDF "A&A proofs" de 4/12/2026). Números podem mudar na versão final da revista.
3. A licença CC BY 4.0 é a da versão do arXiv; confirmar a licença da versão da revista se as figuras forem reutilizadas depois da publicação.
4. Gaia-14 b tem cerca de 20 massas de Júpiter, acima das 13 usadas em muitas definições de planeta; o artigo e o arquivo da NASA o chamam de planeta, e o resumo do artigo diz "likely". A matéria mantém uma frase de ressalva (§20).
5. O NASA Exoplanet Archive chama de "published refutation" um artigo que está apenas aceito; a matéria cita a expressão entre aspas, atribuída ao arquivo (§15).
6. Valores lidos em gráficos pela reportagem: incerteza de paralaxe de cerca de 0,01 mas (Fig. E.1, §4 e legenda); medianas de cerca de 10 e 45 graus (Fig. 15, §27 e legenda); histograma das inclinações dos 60 sistemas (Fig. 17, §28 e legenda); cerca de 35 e 55 graus (Fig. 19, §29 e legenda); cores das células abaixo de 23 MJup (Fig. 8, §41 e legenda); oscilação de cerca de 18 km/s do par interno de Gaia-14 (Fig. 26, legenda); faixas de período e mediana de cerca de 0,7 nas Figs. 12 e 18 (legendas); órbitas internas quase circulares (Fig. 18, §30); pontos que se afastam da diagonal (Figs. F.2 e F.3, legendas).
7. Inconsistências internas da fonte, sem efeito no texto: o valor p do teste KS é 2 × 10⁻²⁸ no texto (p. 13) e 2,4 × 10⁻²⁸ na anotação da Fig. 11 (a matéria usa o do texto; a legenda diz "da ordem de 10⁻²⁸"); o eixo da Fig. 22 diz "MG raw", embora a legenda fale em diagrama corrigido pela metalicidade; a p. 21 descreve uma "lacuna larga (~54 UA)", enquanto a legenda da Fig. 25 dá ~54 UA como raio do anel (a matéria segue a legenda); na Fig. 24, a curva de 10% tem amplitude comparável ao resíduo observado, de modo que o teste exclui uma quase gêmea, não qualquer companheira luminosa.
8. Para Gaia-14 há duas soluções no artigo: a do catálogo, supondo companheiros escuros (1.353 dias, 0,018 massa solar ou 18,7 MJup), e a do ajuste conjunto (1.344 dias, 0,0194 massa solar ou cerca de 20 MJup). A matéria cita as duas, dizendo de onde vem cada uma (§18).
9. O trabalho de Harrison et al. sobre a imagem residual está submetido, não publicado.
10. O contexto externo da seção 3, e as definições de manual que a revisão de texto acrescentou (listadas na seção 7), não foi buscado na web.
11. Resolvida nas rodadas finais: o dossiê de apuração dizia que PDS 70 e ficaria "entre as órbitas da Terra e de Marte"; agora diz pouco além da órbita de Marte (1,76 UA contra 1,52 UA), como a matéria.
12. O validador avisa que as figuras D.1 e D.2 aparecem seguidas antes do §48. Elas não foram intercaladas porque o texto chegou ao limite de 50 parágrafos e o §48 comenta as duas.

## 5. Contas refeitas

- Distância de PDS 70: 113,2 pc × 3,2616 = 369,2 anos-luz ("cerca de 369").
- 0,01 mas = 4,85 × 10⁻¹¹ rad; × 384.400 km = 1,9 cm ("moeda de 2 centímetros na Lua").
- 0,129 mas = 6,25 × 10⁻¹⁰ rad; × 384.400 km = 24,0 cm ("prato de 24 centímetros").
- 865 dias / 365,25 = 2,37 anos ("dois anos e quatro meses").
- 1,76 UA contra Marte a 1,524 UA ("pouco além da órbita de Marte").
- 35.000 dias = 95,8 anos; 74.000 dias = 202,6 anos ("96 e 203 anos").
- 10^0,2 = 1,585 ("cerca de 60% mais metais").
- 2^4 = 16 ("brilharia 16 vezes menos" com expoente 4).
- 3.827 dias / 30,44 = 125,7 meses ("cerca de 126"); 125,7 / 66 = 1,9 ("quase o dobro").
- 0,0194 massa solar × 1.047,6 = 20,3 massas de Júpiter ("cerca de 20"); 0,0179 × 1.047,6 = 18,7.
- 417,24 pc × 3,2616 = 1.361 anos-luz ("1.360").
- 1.000 / 11,140 mas = 89,8 pc ("cerca de 90"); × 3,2616 = 293 anos-luz.
- 10 elevado a −9,1 = 7,9 × 10⁻¹⁰ ("menos de uma chance em um bilhão").
- 2,5 × log10(2) = 0,753 magnitude (o dobro da luz).
- 894,1 / 10,11 = 88 (razão de períodos do sistema 5067447679929532032).
- 0,6 massa solar ≈ 200.000 massas terrestres; 5 g × 200.000 = 1.000 kg (bola de gude com o peso de um carro).

## 6. Figuras

As 46 imagens foram abertas e cada legenda em português foi comparada com a legenda original e com a imagem. Nenhuma legenda cita número de figura do artigo. Os 46 créditos seguem o formato "Crédito: Gaia Collaboration, Ségransan et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.06171 · CC BY 4.0". Cada marcador vem antes do parágrafo que o comenta com "acima"; os dois parágrafos novos (§11 e §47) não mudaram nenhuma dessas referências.

Legendas corrigidas (erros):
- fig01: "se acumulam nos períodos mais curtos e numa faixa vertical estreita pouco acima de 300 dias" → órbitas curtas de massa alta, acúmulos perto de um ano e de excentricidades próximas de 1 e órbitas mal determinadas entre 1.000 e 2.500 dias (pp. 3–4).
- fig07: "faixa quase vazia separa os planetas e anãs marrons [...] das estrelas" → faixa de escassez entre anãs marrons massivas e estrelas, em cima, e o adensamento de gigantes e anãs marrons leves, embaixo; linha do vale nas estrelas G0 a K9 (p. 9).
- fig09: "Planetas e anãs marrons se concentram entre 300 e 3.000 dias [...] órbitas mais longas que a missão não chegam a se completar" → a subida rumo aos gigantes só aparece entre 300 e 3.000 dias; as órbitas longas ficam incompletamente cobertas pelos 66 meses (p. 11).
- fig11: "as estrelas com planetas gigantes" → "as hospedeiras dos companheiros mais leves" (o grupo vai de 3,9 a 23,1 MJup); "2,4 × 10⁻²⁸, o que torna praticamente impossível" → "da ordem de 10⁻²⁸, valor que os autores tratam como nominal" (p. 13).
- fig12: internos "quase todos com órbitas de 1 a 300 dias" → "em geral com órbitas de cerca de um dia a um ano" (p. 15).
- fig13: "a maioria fica entre 10 e 20" → "o pico fica entre 10 e 20" (p. 16).
- fig24: "perfis médios" → "perfis medianos" (p. 22).
- fig25: "imagem do disco [...] reconstruída" e "o anel claro é o disco externo" → imagem residual de luz difusa do arquivo do DR4, realçada; a elipse pontilhada reproduz a geometria de Keppler et al. (2019), anel de ~54 UA inclinado 51,7 graus (p. 23).
- fig37: limite "subindo depressa acima de cerca de 1.200 dias, porque órbitas mais longas que a missão ficam difíceis de medir" → 4,5 vezes a precisão abaixo de 1.200 dias e exigência que cresce com o quadrado do período acima disso (p. 41).
- fig38: "estrelas a 200 parsecs [...] as que estão a 50" → "amostra que vai até 200 parsecs [...] restrita a até 50" (p. 41).
- fig39: "o mesmo vale entre cerca de 15 e 40" → vale cujo fundo o artigo situa entre cerca de 15 e 35 MJup (resumo, p. 1).
- fig44: "a razão de brilho do externo chega a cerca de 17%" → "cerca de 17% do brilho do par interno" (razão calculada contra o fluxo do par interno, p. 19).
- fig46: as cruzes verdes eram "um reajuste independente" → "o ajuste de máxima verossimilhança da equipe" (legenda original da Fig. H.1).

Legendas suavizadas ou marcadas como leitura:
- fig23: "quase alinhada" e "quase perpendicular" → "pouco inclinada" e "fortemente inclinada" (p. 22).
- fig45: "coincidem" → "são compatíveis".
- fig33: a tendência é efeito de medição "ao menos nessas cores", nas anãs K tardias (p. 41).
- fig29: padrão "tentativo", ligado "provavelmente" ao efeito von Zeipel-Lidov-Kozai (p. 26).
- fig36, fig17, fig19 e fig08: valores e cores marcados como leitura aproximada do gráfico.

Conferidas sem mudança: fig02, fig03, fig04, fig05, fig06, fig10, fig14, fig15, fig16, fig18, fig20, fig21, fig22, fig26, fig27, fig28, fig30, fig31, fig32, fig34, fig35, fig40, fig41, fig42 e fig43.

## 7. Rodadas finais

Auditoria final de 13 de dezembro de 2026, feita depois da revisão de texto, com o PDF do artigo, as notas do NASA Exoplanet Archive de 3 e 11 de dezembro e a página da missão Gaia no mesmo arquivo ao lado.

### Numeração

Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (50 parágrafos, 6.359 palavras). A revisão de texto manteve os 50 parágrafos, a ordem dos assuntos e a ordem das 46 figuras, de modo que a numeração continua valendo, com dois deslocamentos: a frase sobre a escassez de companheiros entre 15 e 35 massas de Júpiter passou do fim do §41 para a abertura do §42, logo depois do gráfico de massa contra período; e o gráfico dos candidatos a anã branca passou de entre o §13 e o §14 para entre o §14 e o §15.

### O que a revisão de texto mudou e a conferência dessas frases

- Comparação parágrafo a parágrafo entre a versão checada e a revisada: 49 dos 50 parágrafos mudaram em algum ponto, e o texto passou de 6.359 para 6.729 palavras. A maior parte é estilo: ordem das frases, "cerca de" trocado por "uns", "perto de" ou "por volta de", "a equipe" por "os pesquisadores" ou "o grupo", "o artigo" por "o estudo".
- A revisão acrescentou explicações curtas, todas definições de manual, de confiança alta e não buscadas na web: DR4 como *Data Release 4*; arXiv como repositório aberto; KOI como objeto de interesse do Kepler; efeméride; RVS como *Radial Velocity Spectrometer* e o efeito Doppler pela sirene de ambulância; sequência principal como as estrelas que queimam hidrogênio no núcleo; associação como grupo de estrelas jovens nascidas juntas; classificação espectral O, B, A, F, G, K e M, com o Sol no tipo G; binárias eclipsantes; marés; "dinamicamente mais frios"; nodos; fragmentação gravitacional; deutério como forma pesada do hidrogênio; interferometria; Júpiter com quase um milésimo da massa do Sol.
- Cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi conferido com a fonte. Conferem sem mudança, entre outros: inclinação de PDS 70 e "próxima de 121 graus" (121,2, +13,4/−10,0, Tabela 9, p. 22); medianas de 15,5 e 109,4 graus para o ângulo com o disco e a solução inclinada "permitida pelos dados" ("remains allowed by the astrometry", p. 22); período de Gaia-14 b de 1.344 dias "com margem de algumas dezenas de dias" (+67/−42, Tabela 10, p. 25); concentração da inclinação mútua de Gaia-14 perto de 5 graus, com segundo pico fraco perto de 160 (5,1, +3,3/−2,5; "a strong mode at zero, and a weak mode around 160°", p. 25); os fatores de escala de 0,76 e 0,21, que a revisão devolveu ao §22 sem o "bem abaixo" retirado na checagem (Tabela 11 e p. 26); a amplitude de velocidade "umas cinco vezes maior" (p. 26); a fração significativa de soluções espúrias no §6, agora sem "avisa o artigo", mas dentro de um parágrafo inteiramente atribuído ao estudo (resumo, p. 1); "e por isso" no §48, fiel a "The companion mass alone therefore does not identify" (p. 15); "a transição quase não se move e fica em 23,3" (p. 13); Kepler-94 c e TOI-2537 c como planetas externos de sistemas com planetas em trânsito (p. 20); os três companheiros do California Legacy Survey entre 1 e 4 UA (p. 12); e o "No gráfico acima" do §42, que agora aponta corretamente para o gráfico de massa contra período.
- Corrigido na matéria (6):
  1. §5. Estava: "8,6 ± 1,3 massas de Júpiter (o planeta tem quase um milésimo da massa do Sol)". Ficou: "(Júpiter tem quase um milésimo da massa do Sol)". Motivo: o parêntese, acrescentado na revisão, podia ser lido como a massa de PDS 70 e, que tem cerca de 0,008 massa solar.
  2. §13. Estava: "as pequenas quedas de brilho que o telescópio espacial Kepler, da NASA, registrava quando o planeta passava diante da estrela". Ficou: "quando um corpo passava diante da estrela". Motivo: a revisão atribuiu os trânsitos a um planeta; o artigo conclui que trânsitos e sinal do Gaia vêm do mesmo companheiro, provavelmente uma anã branca (p. 21).
  3. §14. Estava: "nenhum brilho extra no diagrama cor-magnitude". Ficou: "quase nenhum brilho extra". Motivo: "a companion that contributes little to the observed light", com Pdark = 0,928 e Cbright = 0,0044 (p. 21).
  4. §15. Estava: "Medidas de velocidade radial [...] já haviam revelado anãs brancas companheiras em KOI-74 e em KOI-256". Ficou: "já haviam confirmado". Motivo: "Radial-velocity follow-up observations of Kepler targets have also confirmed white-dwarf companions" (p. 21).
  5. §15. Estava: "Os histogramas da figura anterior". Ficou: "da figura acima". Motivo: depois do deslocamento da figura, o gráfico dos candidatos a anã branca fica logo acima do §15; "anterior" podia ser lido como o gráfico de Kepler-1541.
  6. §42. Estava: "1.800 companheiros de até 120 massas de Júpiter". Ficou: "abaixo de 120 massas de Júpiter". Motivo: "1800 companions below 120 MJup" (resumo, p. 1).
- Legendas: a revisão mexeu em 28 legendas de figuras.json, só na redação (por exemplo, "cerca de" por "uns" ou "perto de", "duas vezes maior que" por "aproximadamente o dobro do"). Conferidas com a versão checada e com a fonte; nenhuma mudou de sentido, e os valores lidos em gráficos seguem marcados como leitura aproximada.

### Auditoria da postagem e do kit

- Conferidos contra a matéria, o artigo e as notas do arquivo da NASA todos os números, nomes, datas e citações de post-blog.md e kit.json: oito planetas descobertos por astrometria, seis pelo Gaia (nota de 3/12); anúncio de 11/12 e republicação de 13/12; aceite em 27/11; DR4 em 2/12/2026; 5,4 milhões de anos; 369 anos-luz; 9,2 massas de Júpiter; 865 ± 26 dias; 1,76 UA; Gaia-14 a 293 anos-luz, com anã vermelha de 0,335 massa solar e 34,5 dias; Gaia-14 b com cerca de 20 massas de Júpiter e 1.344 dias; 8,4069 e 8,4076 dias; 150.059 estrelas; 200 parsecs, uns 650 anos-luz; 1.800, 566 e 553; 15 a 35 e 23,1 massas de Júpiter; 730 sistemas; 45 e 135 graus; tabela de candidatos no início de 2027; DR5 não antes do fim de 2030. As duas citações ("rejeitam a interpretação..." e "considerados tão bons quanto confirmados porque...") são traduções fiéis e completas (pp. 1 e 22). O "Saiba mais" é o url_principal de fonte.json; a linha da revista é a da ficha; a palavra-chave e as quatro secundárias aparecem no corpo; não há aspas retas na postagem.
- Corrigido:
  7. post-blog.md, parágrafo de Kepler-1541. Estava: "um companheiro de cerca de 0,93 massa solar e quase sem luz". Ficou: "um companheiro com massa de estrela e quase sem luz". Motivo: 0,93 massa solar é a solução do catálogo; a distribuição de probabilidades dá valor mais provável de 0,45 e mediana de 0,50 (Tabela 8, p. 22). A postagem dava 0,93 como a massa medida, sem a nuance que a matéria traz no §14.
  8. kit.json, seo.alternativos. Estava: aspas retas em 'bamboleio'. Ficou: “bamboleio”.
  9. kit.json, meta_texto, terceiro parágrafo. Estava: "que os autores tratam como quase confirmados". Ficou: "que os autores consideram tão bons quanto confirmados". Motivo: fidelidade a "considered as good as confirmed".
  10. kit.json, seo.contagem_palavras: de 822 para 820, a contagem do validador depois da correção 7.
  11. editorial.json, linha_fina. Estava: "põe uma anã branca no lugar de Kepler-1541 b". Ficou: "favorece uma anã branca no lugar de Kepler-1541 b". Motivo: o artigo diz "favors"; "põe" soava como conclusão fechada.
  12. editorial.json, fontes: aspas retas no título da nota de 3 de dezembro trocadas por curvas.
  13. dossie.md: "entre as órbitas da Terra e de Marte" trocado por "pouco além da órbita de Marte (1,52 UA)" (pendência 11).
- Metadados: tags_blog e tags_maiusculas idênticas, 30 itens em maiúsculas; estimativa_palavras (6.729) e seo.contagem_palavras e contagem_paragrafos (820 e 18) iguais aos números do validador; veiculo_curto ("A&A (aceito) · arXiv") e licenca_curta ("CC BY 4.0 (versão do arXiv)") presentes; os 46 créditos têm autor, ano, veículo e estágio e licença; nenhuma legenda cita figura pelo número do artigo; nenhum arquivo da pasta (textos e metadados dos PNG) traz caminho de máquina ou anotação de trabalho.

### Alterado por último sem nova conferência

As 13 correções desta rodada foram conferidas contra a fonte por esta auditoria e passaram pelos validadores; nenhuma outra revisão veio depois delas. O aviso de duas figuras seguidas (pendência 12) continua: resolvê-lo exigiria reescrever as remissões do §48 e do §49.

Estado final: reportagem com 6.729 palavras, 50 parágrafos e 46 figuras; corpo da postagem com 820 palavras e 18 parágrafos; total da postagem, contando intertítulo, linha da revista e "Saiba mais", de 843 palavras; validadores: fonte, figuras, matéria (1 aviso, duas figuras seguidas), editorial, kit e postagem aprovados, sem nenhum erro.

Revisão final da edição: (1) post-blog.md, 14º parágrafo: "Os dois confirmados saem de um catálogo enorme. O DR4 traz órbitas para 150.059 estrelas" → "Os dois confirmados saem da busca de planetas do DR4, com órbitas para 150.059 estrelas". O número é o da cadeia de exoplanetas, rodada sobretudo até 200 parsecs, e não o total do DR4, que tem também as binárias da cadeia NSS (resumo, p. 1; Sect. 2.1, p. 2 e 3). O parágrafo vira uma frase de 43 palavras, e a contagem da postagem não muda. (2) editorial.json, linha_fina: "O mesmo estudo, aceito pela Astronomy & Astrophysics," → "O estudo que os descreve, aceito pela Astronomy & Astrophysics," (147 caracteres), porque o título não fala de estudo e o "mesmo" ficava sem referente; o artigo descreve os dois planetas do título (resumo, p. 1; Sect. 6.4, p. 25). Três lentes apontaram o mesmo trecho, e a troca foi feita uma vez. (3) kit.json, meta_texto, terceiro parágrafo: "a amostra de ouro com 566 gigantes, que os autores consideram tão bons quanto confirmados, mas que ainda não entraram na lista de confirmados da NASA" → "a amostra de ouro com 553 gigantes novos, tão bons quanto confirmados para os autores porque binárias gêmeas estão essencialmente descartadas, mas ainda fora da lista de confirmados da NASA". Treze dos 566 já estão na tabela Planetary Systems do arquivo, e o motivo do "as good as confirmed" passa a vir inteiro, como pede a ficha (resumo, p. 1; Sect. 6.1, p. 20; notas da Tabela 7, p. 21). O parágrafo fica com 43 palavras, dentro dos 12 a 48 do validador, mas acima da convenção de 20 a 40 de formatos.md, desvio que já houve em outras edições e que se aceitou para manter o motivo inteiro. Não usada: a versão alternativa para o mesmo trecho ("embora os 553 novos não estejam na lista de confirmados da NASA", 40 palavras), que corrigia o número mas deixava o motivo de fora. (4) materia.md, §43: "TOI-2537 c, de 100 ± 6" → "TOI-2537 c (TOI, objeto de interesse do TESS, satélite da NASA), de 100 ± 6", e "K2-284, TOI-1533 e TIC 390586021," → "K2-284 (da K2, segunda fase do Kepler), TOI-1533 e TIC 390586021 (do catálogo do satélite TESS),", porque as siglas e a missão não eram explicadas na primeira vez, ao contrário de KOI no §15 (Sect. 6.1 e Tabela 7, p. 20 e 21). O §43 passa de 164 para 184 palavras, com aviso do validador e abaixo do teto de 185. (5) figuras.json, legenda de fig03: "das 48.481 estrelas com um único companheiro na amostra rigorosa" → "das 48.481 estrelas da amostra rigorosa com um único companheiro, de massa escura até 120 massas de Júpiter (80 nas mais frias que o tipo M5.5)". A amostra rigorosa de um companheiro tem 117.583 órbitas, e as 48.481 são só as que passam pelo teto de massa (legenda da Fig. 3, p. 7; Tabela 1, p. 3). (6) fig08: "(grupo A, 6.800 estrelas)" → "(grupo A, 7.857 estrelas, das quais o painel mostra 6.800)", pelo título do painel, "N=6,800 of 7,857" (p. 12). (7) fig09: "a menos de 200 parsecs." → "a menos de 200 parsecs e com companheiro abaixo de 120 massas de Júpiter.", o corte que a legenda omitia (Sect. 4.2, p. 11; legenda da Fig. 9, p. 12). (8) fig45: "meia massa solar, o que favorece uma anã branca" → "meia massa solar. Essa massa de estrela, somada à quase ausência de brilho extra no diagrama cor-magnitude, favorece uma anã branca", porque o artigo tira a conclusão da massa e da classificação no diagrama juntas (Sect. 6.2, p. 21; Sect. 3.5, p. 8). Da versão aprovada saiu "do sistema", para a legenda ficar em 100 palavras. (9) fig18: "com períodos de 2 a 300 dias" → "com períodos de uns 2 a 250 dias". A faixa é leitura do gráfico, o artigo não a dá (Sect. 5.4, p. 19), e o ponto azul mais à direita fica perto de 250 dias. (10) fig10, texto alternativo: "linhas verticais tracejadas marcam 13, 20,2, 23,1 e 78,5" → "linhas verticais marcam 13, 20,2, 23,1 e 78,5", porque só as de 13 e 78,5 são tracejadas na imagem (legenda da Fig. 10, p. 14). (11) fig21: a frase de 68 palavras foi dividida em três, trocando dois pontos e vírgulas por pontos, sem mudar palavra. (12) fig26: a frase de 54 palavras virou duas, "causado por cada companheiro. À esquerda, o interno, [...]; à direita, o externo, [...]", com os mesmos dados. (13) editorial.json, estimativa_palavras: de 6.729 para 6.749, a contagem do validador. A ficha da página passa a dizer "Gaia Collaboration e outros (453 nomes no registro do arXiv)" por mudança no montador feita pela coordenação, que lê o campo autores_nota de fonte.json; a lista de autores de fonte.json não mudou. Os JSON da matéria já estavam com recuo de 2 espaços; editorial.json, figuras.json e kit.json foram regravados nesse formato, e fonte.json não mudou. Nenhum achado confirmado ficou sem aplicação. As páginas geradas são remontadas pela coordenação.

Estado final: reportagem com 6.749 palavras, 50 parágrafos e 46 figuras; corpo da postagem com 820 palavras e 18 parágrafos; total da postagem, contando intertítulo, linha da revista e "Saiba mais", de 843 palavras; validadores: fonte, figuras, matéria (2 avisos, duas figuras seguidas e §43 com 184 palavras), editorial, kit e postagem aprovados, sem nenhum erro.
