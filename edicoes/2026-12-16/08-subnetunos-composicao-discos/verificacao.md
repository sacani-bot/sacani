# VERIFICAÇÃO — matéria 08 (subnetunos: local de formação, fuligem e equilíbrio magma-envelope) · edição de 16 de dezembro de 2026

Checagem feita em 18 de dezembro de 2026 contra o PDF integral da versão v1 do arXiv (arXiv:2612.20569, 22 páginas, 20 figuras), a página de resumo do arXiv, a ficha de apuração da edição e o dossiê da matéria; "p. N" é a página do PDF (o rodapé "Article number, page N of 22"), e "§N" é o N-ésimo parágrafo de texto de materia.md na versão final, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 360 afirmações conferidas (370 ocorrências numéricas, 21 citações diretas, nomes, afiliações, datas, instrumentos, relações de causa e efeito). Saldo: 16 erros ou imprecisões corrigidos no texto, 15 suavizações, 13 acréscimos de completude; 1 parágrafo novo (§31) e 2 parágrafos divididos (§18–19 e §20–21). O texto passou de 45 para 48 parágrafos e de 5.511 para 6.103 palavras.
- figuras.json: 20 legendas, 20 créditos e 20 textos alternativos comparados com as imagens e com as legendas originais (cerca de 110 afirmações). Saldo: 5 legendas corrigidas; créditos e posições dos marcadores sem erro.
- editorial.json e fonte.json: cerca de 35 afirmações (título, linha fina, chamada, fontes, autores, afiliações, estágio, licença, identificadores). Saldo: nenhum erro; estimativa_palavras regravada (5.511 → 6.103).
- Total aproximado: 500 afirmações; 21 erros corrigidos (16 no texto e 5 nas legendas).
- Validadores, depois das correções: `validar.py materia` APROVADO (6.103 palavras, 48 parágrafos, 20 figuras no texto, 0 erro, 0 aviso); `validar.py editorial` APROVADO (0 erro, 0 aviso); `validar.py figuras` APROVADO (20 figuras, 0 erro, 0 aviso).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §11. Estava: "O disco começa a 580 K, abaixo da condensação da troilita (FeS) [...]. Uma variante, a 1.100 K, [...]". Ficou: "As demais abundâncias saem de um cálculo de equilíbrio químico a 580 K, abaixo da condensação da troilita (FeS), [...] como indicam medidas da fotosfera de estrelas dos tipos B e F. Uma variante, calculada a 1.100 K, [...]". Motivo: 580 K não é a temperatura do disco, e sim a temperatura em que se calcula o equilíbrio químico que fixa a composição inicial (FastChem Cond); a justificativa pelos 90% de enxofre refratário vem de Kama et al. (2019). p. 4.
2. §10. Estava: "de cerca de 10 a 84 vezes a massa de Júpiter". Ficou: "de cerca de 10 a 83 vezes". Motivo: 10^−1,1 = 0,0794 massa solar × 1.047,6 = 83,2 massas de Júpiter (conta na seção 5). p. 3.
3. §24. Estava: "Quando C/O e metalicidade entram no mesmo mapa, os cinco grupos se separam." Ficou: "os grupos de cada disco se separam." Motivo: a legenda da Fig. 7 diz que N1 fica "largely hidden behind group S1"; N1 e S1 se sobrepõem no plano; a separação vale dentro de cada composição de disco. pp. 8 e 10.
4. §45. Estava: "Para núcleos de cerca de 6 massas terrestres". Ficou: "Para núcleos de até cerca de 6 massas terrestres". Motivo: a fonte diz "For low enough core masses (∼6 M⊕)", um limite superior. p. 15.
5. §47. Estava: "A lista inclui a dissolução dos materiais capturados, a eficiência do equilíbrio, a mistura no interior e a acreção de pedrinhas". Ficou: "A lista inclui a composição dos discos, a dissolução dos materiais capturados nos envelopes, a eficiência e os parâmetros do equilíbrio e a mistura no interior [...]. A acreção de pedrinhas ficou de fora deste primeiro trabalho, e os ventos magneto-hidrodinâmicos do disco serão estudados no futuro." Motivo: a acreção de pedrinhas não está na lista final de pesquisas; a lista traz a composição do disco, que faltava. pp. 3 e 17.
6. §34. Estava: "O N2 desce pouco na C/O e sobe pouco na metalicidade." Ficou: "O N2 muda menos, com pequena queda da C/O; o texto fala também em pequeno aumento da metalicidade, mas a seta do gráfico, pela leitura da reportagem, vai de cerca de 0,3 a quase 0,6." Motivo: o texto diz "small increase in the metallicity", mas a seta do N2 na Fig. 13 vai de cerca de 0,28 a 0,57, coerente com a Fig. 16 (0,1–0,6 → 0,6); a divergência fica explícita. p. 13.
7. §42. Estava: "cerca de 0,52 no N1 e de 0,47 a 0,48 nos outros". Ficou: "de 0,46 a 0,48 nos outros". Motivo: na Fig. C.1 as barras de N2 e S3 ficam em cerca de 0,467 e 0,464. p. 21.
8. §37. Estava: "o S1 se destaca pelo metano baixo, de uns 2×10⁻³". Ficou: "entre 1 e 2 milésimos". Motivo: na Fig. 15 os pontos do S1 vão de cerca de 1,1×10⁻³ a 2,2×10⁻³. p. 15.
9. §5. Estava: "No Sol, há pouco mais de um carbono para cada dois oxigênios." Ficou: "No Sol, a C/O fica perto de 0,6, cerca de três carbonos para cada cinco oxigênios." Motivo: contexto externo impreciso; as tabelas solares de referência dão C/O entre 0,55 e cerca de 0,62 (a de Magg et al. 2022, usada no artigo, deve ficar no alto dessa faixa; ver pendência 8).
10. §48. Estava: "Os subnetunos são os planetas mais comuns da vizinhança estelar e os mais estranhos ao nosso quintal cósmico. [...] filtrado por uma atmosfera a dezenas de anos-luz." Ficou: "Os subnetunos estão entre os planetas mais comuns da Galáxia e não têm representante no nosso quintal cósmico. [...] a dezenas ou centenas de anos-luz." Motivo: a estatística do Kepler não é da vizinhança do Sol e não sustenta "os mais comuns" sem ressalva; K2-18 b, um dos citados, fica a cerca de 124 anos-luz.
11. §15. Estava: "Entre magma e gás, o programa Atmodeller, de Bower e colegas, adota 3.000 K [...]. A temperatura saída da formação, com mediana de 6.200 K [...]". Ficou: "Entre magma e gás, a equipe usa o programa Atmodeller, de Bower e colegas, com 3.000 K [...]. A temperatura entre núcleo e envelope ao fim da formação, com mediana de 6.200 K [...]". Motivo: os 3.000 K são escolha dos autores, não do programa; a mediana de 6.200 K é a da interface núcleo-envelope ("post-formation core–envelope temperature"). p. 5.
12. §14. Estava: "A energia dos impactos pode derreter grande parte do interior". Ficou: "A energia liberada durante o crescimento do planeta pode derreter grande parte do interior". Motivo: a fonte fala em "energy deposition into planetary interiors during accretion", sem restringir a impactos. p. 4.
13. §12. Estava: "o que dá uma C/O de cerca de 7, pelas contas da reportagem." Ficou: "o que dá uma C/O de cerca de 7, valor que o artigo atribui à própria fuligem." Motivo: o valor está na fonte ("the C/O ratio of the soot itself", "C/O~7 pure soot"); a conta da reportagem só o confirma. pp. 6 e 16.
14. §26 (citação direta). Estava: "é um aspecto importante deste artigo". Ficou: "é um aspecto central deste artigo". Motivo: o original diz "is a major aspect of this paper". p. 9.
15. §6. Estava: "vistos pelo JWST no interior de discos". Ficou: "vistos pelo JWST na região interna de discos". Motivo: o original é "inner disks", a parte do disco perto da estrela. p. 2.
16. §33. Estava: "o manto fica, conforme o grupo, com 60% a 90% do total". Ficou: "com cerca de 60% a mais de 90% do total". Motivo: na Fig. 12 o manto guarda cerca de 0,63 (N1) a 0,93 (S1 e S2). p. 13.
17. figuras.json, fig07. Estava: "Nesse plano, os cinco grupos aparecem separados." Ficou: "Nesse plano, os grupos de cada disco aparecem separados; N1 e S1, de discos diferentes, se sobrepõem." Motivo: o mesmo do item 3. p. 10.
18. figuras.json, fig09. Estava: "os planetas de envelope grande mudam pouco, e parte do grupo S3 chega a subir." Ficou: "os planetas de envelope grande mudam menos, e os do grupo S3, como parte dos do S2, chegam a subir." Motivo: na imagem todos os pontos do S3 ficam acima de 1 (cerca de 1,6 a 3,5) e parte do S2 também. p. 11.
19. figuras.json, fig13. Estava: "N2 sobe na metalicidade; S2 e S3 quase não se movem." Ficou: "N2 sobe na metalicidade, com pequena queda da C/O; S2 sobe um pouco na metalicidade, e S3 vai para C/O maior, com leve queda da metalicidade." Motivo: a seta do S3 vai de C/O de cerca de 1,15 para cerca de 2,6 e a do S2 sobe de cerca de 0,47 para 0,59 em metalicidade; o texto da fonte descreve os dois movimentos. p. 13.
20. figuras.json, fig14. Estava: "o oxigênio dispara em N1 e N2 e sobe em S1". Ficou: "o oxigênio dispara em N1 e S1 e sobe em N2". Motivo: na imagem o oxigênio de S1 sobe cerca de 100 vezes (de ~0,5 para ~50 vezes o solar) e o de N2 cerca de 4 vezes (de ~50 para ~190); a fonte diz que o aumento do oxigênio é forte no "grupo 1" dos dois discos. pp. 13–14.
21. figuras.json, fig15. Estava: "Os símbolos pretos com barras são medições do JWST [...]. A água quase não separa os grupos; o metano separa." Ficou: "Os símbolos pretos são medições do JWST em seis subnetunos, com barras de erro ou setas de limite: [...]. A água quase não separa os grupos; o metano separa N1 de N2 e destaca S1 no disco com fuligem." Motivo: parte das medidas são limites (setas); o metano não separa S2 de S3 ("cannot be distinguished based on the CH4 abundance"). pp. 14–15.

### Suavização

22. §3. Estava: "a ponto de inverter uma relação clássica". Ficou: "a ponto de inverter, no disco sem fuligem, a relação de C/O deixada pela formação". Motivo: a fonte fala em inverter "the relation from formation" e só para discos sem fuligem. p. 1.
23. §4. Estava: "a atmosfera desses mundos era quase inacessível, por causa do tamanho modesto e de nuvens". Ficou: "era difícil de caracterizar, por causa do tamanho modesto e da possível presença de nuvens". Motivo: "difficult to characterise [...] the possible presence of clouds". p. 1.
24. §4. Estava: "Detectar moléculas, porém, não revela a composição do planeta inteiro". Ficou: "não basta para determinar a composição do planeta inteiro". Motivo: a fonte diz que a composição global "remains challenging". p. 1.
25. §13. Estava: "O aprisionamento foi estudado à parte porque os dados são frágeis." Ficou: "O aprisionamento ficou fora do modelo padrão e foi estudado à parte, num terreno de dados frágeis." Motivo: a fonte não liga as duas coisas como causa e efeito. p. 4.
26. §22. Estava: "e o JWST já as mediu no subnetuno GJ 3470 b". Ficou: "e observações do JWST já permitiram estimá-las no subnetuno GJ 3470 b". Motivo: "such ratios have already been reported", com incertezas grandes. p. 6.
27. §23. Estava: "mais enxofre volátil do que se supõe". Ficou: "do que indicam as estimativas usadas no modelo". Motivo: a comparação é com as estimativas de Kama et al. (2019). p. 7.
28. §29. Estava: "O artigo atribui o aumento à dissolução". Ficou: "O artigo atribui o aumento, em parte, à dissolução". Motivo: "can in part be explained by". p. 11.
29. §29. Estava: "Z sobe de algo entre 0,005 e 0,01, conforme o trecho do artigo". Ficou: "Z sobe de cerca de 0,01 (outro trecho do artigo fala em 0,005)". Motivo: deixar clara a divergência interna (p. 7 e Fig. 16 contra p. 11).
30. §30. Estava: "e S2 e S3 precisam da metalicidade." Ficou: "[...] com alguma sobreposição." Motivo: "although there is some overlap". p. 12.
31. §33. Estava: "sinal de que o manto saturou". Ficou: "o que sugere que o manto saturou". Motivo: "which suggests". p. 12.
32. §36. Estava: "No disco nominal, a água fica perto de 0,2". Ficou: "No disco nominal, sobretudo nos planetas de mais massa, a água fica perto de 0,2". Motivo: "especially for more massive planets". p. 14.
33. §41. Estava: "A C/O do N1 desce para poucos milésimos [...] termina abaixo do N2, que fica perto de 10⁻¹." Ficou: "Pela leitura do gráfico feita pela reportagem, a C/O do N1 desce para poucos milésimos [...] termina, na grande maioria dos casos, abaixo do N2, cuja C/O típica fica perto de 10⁻¹." Motivo: valor lido em gráfico; na Fig. B.2 alguns planetas do N2 ficam entre 0,004 e 0,015, e a fonte fala em "large majority". pp. 11 e 21.
34. §44. Acrescentado ao fim da frase sobre hidrocarbonetos: "o que não exclui espécies ainda não detectadas". Motivo: ressalva explícita da fonte. p. 14.
35. §48. Estava: "O trabalho de Polman e colegas mostra que". Ficou: "indica que". Motivo: resultado de modelo, não demonstração.
36. §27. Estava: "A queda é de cerca de 25%." Ficou: "A queda típica é de cerca de 25%." Motivo: "typically ∼25 %". p. 10.

### Completude

37. §10. Acrescentado: "Posição e massa variam em passos de 0,1 na escala logarítmica, um aumento de cerca de 26% a cada passo." p. 3.
38. §12. Acrescentado: origem dos elementos da fuligem (primeiro o estoque refratário, depois os voláteis) e valores da Tabela 1 (fuligem 2,18 por 10 mil em relação ao H; água de 1,68 para 3,07 por 10 mil; sem nitrogênio refratário no disco com fuligem). p. 4.
39. §13. Acrescentado: eficiências no gelo de CO₂ (0,1 para o CO, 0,2 para o CH₄ e 0,15 para o N₂), da Tabela 2. p. 5.
40. §19 (parágrafo dividido do antigo §18). Acrescentado: planetesimais se dissolvem por completo mesmo com envelope pequeno; o gás de C/O > 1 capturado depois pouco altera a razão; no N2, os nascidos mais longe têm envelopes maiores e C/O maior, porque além da linha de gelo do CO₂ o gelo tem C/O de 0,25. p. 6.
41. §21 (parágrafo dividido do antigo §20). Acrescentado: a maioria do S3 tem C/O perto de 1, bem acima do N2, por causa da fuligem; concordância com Li et al. (2026) sobre planetas de fuligem e mundos de fuligem e água. p. 6.
42. §25. Acrescentado: com aprisionamento, o N/O do S3 sobe e o do S2 quase não muda. pp. 8–9.
43. §31 (parágrafo novo). Comparação completa com Steinmeyer et al. (2026): faixa de 10⁻⁶ a 0,3 para os nascidos dentro, C/O de 10⁻¹ e metalicidade de 0,68 para os nascidos fora (faixa de 10⁻⁵ a 10) e as três explicações que o artigo dá para a diferença. pp. 11–12.
44. §32. Acrescentado: o equilíbrio estreita a dispersão da metalicidade para uma mesma fração de envelope, menos nos discos com fuligem. p. 12.
45. §37. Acrescentado: Werlen et al. (2026) acham metano mais alto, de cerca de 10⁻¹, nos planetas de fora; o efeito de tirar a condensação ou usar 400 K pesa mais nos planetas de menor massa. pp. 13–14.
46. §40. Acrescentado "em relação ao solar" ao N/O da seção final e a razão de pôr C/S e N/O ao lado da C/O (a C/O é a razão mais usada nas observações), no lugar de "como um observador as compararia". p. 20.
47. §43. Acrescentado: N1 e S1 se agrupam em fugacidades e pressões parecidas, por terem envelopes pequenos. pp. 21–22.
48. §47. Acrescentado: ventos magneto-hidrodinâmicos como trabalho futuro e financiamento detalhado (Fundação Nacional Suíça de Ciência; Secretaria de Estado suíça para Educação, Pesquisa e Inovação, que financiou uma bolsa inicial do Conselho Europeu de Pesquisa; Observatório da Côte d'Azur). pp. 3 e 17.
49. §36 e §37. Ressalva "sobretudo nos planetas de mais massa" em dois pontos (ver item 32). p. 14.

### Contexto externo acrescentado

50. Nenhum fato externo novo. Dois trechos de contexto externo foram corrigidos (itens 9 e 10).

### Metadados

51. editorial.json. Estava: "estimativa_palavras": 5511. Ficou: 6103 (número do validador).
52. fonte.json e editorial.json conferidos sem alteração: autores e afiliações (p. 1), recebido em 8 de julho e aceito em 20 de novembro de 2026 (p. 1), arXiv v1 de 13 de dezembro de 2026 e campo Comments "22 pages, 20 figures, accepted for publication in A&A" (página do arXiv), licença CC BY 4.0 (página do arXiv), DOI do arXiv 10.48550/arXiv.2612.20569.

## 3. Contexto externo mantido (não está na fonte)

Grau alto (fato consolidado):
- JWST: observatório infravermelho da NASA com ESA e CSA, lançado em 25 de dezembro de 2021 (§4).
- Netuno com cerca de 17 massas terrestres e quase 4 raios terrestres (§3).
- Li et al. (2021) cunharam a "linha da fuligem" (§6); confirmado por busca na web (registro do artigo em Science Advances, DOI 10.1126/sciadv.abd3632, e arXiv 2104.02702). A temperatura de ~500 K está na própria fonte (p. 4).
- Öberg et al. (2011) como trabalho clássico da C/O como traçador da formação; o artigo é citado na fonte (p. 6); o prenome Karin é conhecimento consolidado (§5).
- Linha de gelo da água perto de 150 K (§5); gelo amorfo formado em temperaturas muito baixas (§7); pedrinhas de milímetros a centímetros (§8); G0 como unidade de referência do ultravioleta interestelar (§9).
- Prenome de Alexandre Emsenhuber (§8).
- Bennu com cerca de 490 metros de diâmetro médio (§8); massa da Lua de 0,0123 massa terrestre (§10 e §17); atmosfera da Terra com menos de um milionésimo da massa do planeta (§17); unidade astronômica de cerca de 150 milhões de km (§10).
- Pressão na fronteira núcleo-manto da Terra de cerca de 136 GPa (§15); lava havaiana a cerca de 1.150–1.200 °C (§15); superfície do Sol a cerca de 5.800 K (§15); pressão ao nível do mar (§15 e §36).
- Wustita como óxido de ferro (FeO) no tampão ferro-wustita (§14).
- Metal, em astronomia, como todo elemento mais pesado que o hélio (§23); descrição da espectroscopia de transmissão (§38).
- K2-18 b em volta de uma anã vermelha (§4); a fonte dá 0,36 massa solar para a estrela (p. 3).

Grau médio:
- Subnetunos como a classe mais frequente em órbitas curtas, pela estatística do Kepler (§3), e "entre os planetas mais comuns da Galáxia" (§48): confirmado por busca na web em revisão revisada por pares (Bean, Raymond e Owen, "The nature and origins of sub-Neptune size planets", arXiv 2010.11867) e no artigo de Fulton et al. (2017, arXiv 1703.10375); a frequência das super-Terras é comparável, e a afirmação vale para órbitas de até ~100 dias.
- C/O solar perto de 0,6 (§5): faixa de 0,55 a cerca de 0,62 nas tabelas de referência; o valor exato da tabela de Magg et al. (2022) não foi conferido no original.
- Distâncias de "dezenas ou centenas de anos-luz" para os subnetunos observados (§48).

## 4. Pendências para o editor humano

1. Estágio de publicação: aceito na Astronomy & Astrophysics, sem volume, páginas nem DOI da revista; a versão conferida é a v1 do arXiv (13 de dezembro de 2026), um PDF de prova datado de 15 de dezembro. Números, figuras e licença podem mudar na versão final.
2. Licença e direitos: as 20 figuras seguem a licença CC BY 4.0 da versão do arXiv, com crédito "Polman et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.20569 · CC BY 4.0"; a licença da versão publicada pela revista não foi conferida.
3. Valores lidos em gráficos (não escritos no texto da fonte), todos marcados como leitura da reportagem: Fig. 3 (planeta de dentro com ~0,1 massa terrestre de envelope e C/O ~1,16; o de fora com ~0,75 massa terrestre e C/O ~0,12), §19; Fig. 12 (envelope do N1 de ~0,004% para ~1,3% do oxigênio; manto com ~60% a >90%), §33; Fig. 13 (N2 de ~0,3 para ~0,6 em metalicidade), §34; Fig. 15 (metano: N1 ~10⁻³, N2 na casa de 10⁻², S1 1–2×10⁻³, S2 e S3 0,1–0,5; água no disco com fuligem ~0,05), §37; Fig. B.2 (C/O do N1 em poucos milésimos), §41; Fig. C.1 (0,52; 0,46–0,48; carbono 0,23 e 0,22; ferro ~0,28), §42; Fig. C.2 (fugacidade de −2,7 a −0,3; pressões máximas de ~4,8 milhões de bar de H₂, ~1 milhão de He, ~280 mil de H₂O, ~540 mil de CH₄, ~8.700 de CO e ~100 de CO₂), §43.
4. Inconsistências da fonte (a matéria segue o texto e as explicita quando relevante): metalicidade do N1 após a formação (~0,005 na p. 7 e na Fig. 16; ~0,01 na p. 11); C/O do N1 após o equilíbrio (~10⁻² na p. 16; <0,01 na Fig. 16; poucos milésimos nas Figs. 9, 11 e B.2); metalicidade do S3 (0,6 → 0,5 na p. 11; 0,5 → 0,5 na Fig. 16); N2 com "small increase in the metallicity" (p. 13) contra a seta de ~0,3 a ~0,6 (Fig. 13); efeito do aprisionamento no N/O (~3 vezes na p. 8; 3 a 10 vezes na p. 16); C/O do S1 após a formação (1–1,5 na p. 6; 1–1,7 na Tabela 3 e na Fig. 4; ~1,3 na Fig. 16); legenda da Fig. 10 diz "(red)" para o disco com fuligem, que é verde na imagem; legenda da Fig. C.2 diz que S1 e S2 se sobrepõem, o texto diz N1 e S1; "Planets in group 3" (p. 12, provavelmente S3); frase incompleta "inversely correlated with the accreted" (p. 13), não usada; o equilíbrio é chamado de "parcial" no método (p. 4) e de "completo"/"full" nas pp. 13 e 16; as razões 0,18, 0,28, 0,05, 0,03 e 0,04 em relação à água (p. 4) não se reproduzem diretamente na Tabela 1 (por exemplo, CO/H₂O = 6,17×10⁻⁵ / 1,68×10⁻⁴ = 0,37), provavelmente porque a água da tabela vem do cálculo do FastChem; a matéria usa os números do texto.
5. Ordem dos autores do artigo I: a lista de referências do artigo II traz "Burn, Klahr, Morbidelli & Henning, submitted"; a ficha, a matéria 07 e editorial.json trazem "Burn, Henning, Klahr e Morbidelli" (registro do arXiv do artigo I). A matéria 08 cita só "Remo Burn e colegas".
6. LHS 1140 b aparece como subnetuno porque a fonte o classifica assim (p. 13); a natureza desse planeta (mundo de água ou mini-Netuno) é debatida na literatura.
7. Inferências da redação: cena de abertura com planeta genérico (§1); "Na prática, um envelope [...] termina com uma fração considerável de vapor d'água" (§35, coerente com as pp. 10 e 14); "o recado prático é medir o metano" (§47, apoiado na p. 14); analogia do refrigerante (§28); "como mostra o debate sobre K2-18 b" (§4, a fonte cita três trabalhos sobre K2-18 b como exemplo de incerteza).
8. Contexto externo confirmado só por resumo de busca: linha da fuligem de Li et al. (2021) e estatística do Kepler (seção 3). A C/O solar exata da tabela de Magg et al. (2022) não foi conferida no original (a página do resumo no arXiv não traz o número).
9. Endereços: o site Astrobiology.com não foi aberto nesta checagem, por instrução da coordenação (a publicação de 16 de dezembro já estava salva); a página de resumo do arXiv foi conferida na cópia salva; nenhum endereço foi recusado.
10. Versão conferida: arXiv:2612.20569v1.
11. Faixa da C/O do grupo S2 (acrescentada na auditoria final): o resumo do artigo diz "between three and seven"; a Tabela 3 (p. 7) e a legenda da Fig. 4 (p. 9) dizem 3,5 a 7, e o texto da p. 6 fala em valores "up to 7". Matéria, postagem e legenda da fig04 usam 3,5 a 7; a legenda da fig07 diz "entre 3 e 7", como o resumo e o contorno do gráfico.
12. Postagem curta com 849 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"), uma abaixo do teto de 850 (acrescentada na auditoria final): qualquer acréscimo pede corte equivalente.

## 5. Contas refeitas

- 150 K − 273,15 = −123,15 °C → "cerca de −120 °C" (§5).
- 500 K − 273,15 = 226,85 °C → "perto de 230 °C" (§6).
- 300 K − 273,15 = 26,85 °C → "cerca de 27 °C" (§36).
- C/O solar: 0,55 (Asplund et al. 2009) a 0,62 (10^(8,56−8,77), com as abundâncias de carbono e oxigênio atribuídas a Magg et al. 2022, não conferidas no original) → "perto de 0,6", três para cinco = 0,6 (§5). O carbono solar de 8,56 bate com a Tabela 1 do artigo: (6,17 + 5,62 + 1,03 + 1,71)×10⁻⁵ = 1,453×10⁻⁴ de carbono volátil, que é 40% do total; 1,453×10⁻⁴ / 0,4 = 3,63×10⁻⁴, e 12 + log₁₀(3,63×10⁻⁴) = 8,56; no disco com fuligem, 2,18×10⁻⁴ / 0,6 = 3,63×10⁻⁴, o mesmo total.
- Planetesimal de 300 m de raio = 600 m de diâmetro; 600 / 490 = 1,22 → "pouco maiores que Bennu" (§8).
- 1 m/s × 3,6 = 3,6 km/h → "caminhada lenta" (§9).
- 10^−0,3 = 0,501 UA e 10^1,2 = 15,85 UA → "0,5 a 16 UA" (§10).
- 10^−2 = 0,01 massa solar × 1.047,6 = 10,5 massas de Júpiter; 10^−1,1 = 0,0794 × 1.047,6 = 83,2 → "cerca de 10 a 83 vezes" (corrigido de 84) (§10).
- 10^0,1 = 1,259 → "aumento de cerca de 26% a cada passo" (§10).
- 0,01 massa terrestre contra a Lua, 0,0123 → "pouco menos que a Lua" (§10).
- Fuligem C₁H₀,₇₇O₀,₁₄N₀,₀₃₅S₀,₀₂: C/O = 1 / 0,14 = 7,1; C/S = 1 / 0,02 = 50, e 50 / 22,4 = 2,2 vezes o solar; N/O = 0,035 / 0,14 = 0,25, e 0,25 / 0,162 = 1,5 vez o solar (§12 e §22; batem com as pp. 6–7).
- Tabela 1: H₂S do disco rico em H₂S 1,59×10⁻⁵ / 1,64×10⁻⁶ = 9,7 → "dez vezes mais enxofre volátil" (§23).
- 100 GPa / 101.325 Pa = 986.923 vezes → "perto de um milhão de vezes a pressão ao nível do mar" (§15).
- 3.000 K contra lava havaiana de 1.150–1.200 °C (1.423–1.473 K): 3.000 / 1.473 = 2,04 → "mais que o dobro" (§15).
- 6.200 K contra a fotosfera solar, ~5.772 K → "acima da superfície do Sol" (§15).
- Envelope de 1% de 5 massas terrestres = 0,05 massa terrestre; 0,05 / 0,0123 = 4,1 Luas (§17).
- Atmosfera da Terra 5,15×10¹⁸ kg / 5,97×10²⁴ kg = 8,6×10⁻⁷ → "não chega a um milionésimo" (§17).
- Fração de envelope 5×10⁻³ a 1,5×10⁻² = 0,5% a 1,5%; 5×10⁻³ a 5×10⁻¹ = 0,5% a 50%; 3×10⁻³ a 10⁻² = 0,3% a 1%; 10⁻² a 6×10⁻² = 1% a 6%; 4×10⁻² a 7×10⁻¹ = 4% a 70% (§17, §20, §21).
- Z = 0,005 a 0,01 → meio a um por cento; Z = 0,6 → 60% da massa do envelope (§23 e §29).
- Fig. 9: N1 com razão final/inicial de 0,002–0,006 × C/O inicial de 0,7–1,5 → C/O final de ~0,0015 a ~0,009 → "menos de um centésimo" e "poucos milésimos" (§26 e §41).
- Fig. 12: 3,7×10⁻⁵ = 0,0037% → "cerca de 0,004%"; 1,35×10⁻² = 1,35% → "cerca de 1,3%" (§33).
- Fração de mistura 0,2 = 1 em 5; 10⁻³ = 1 em mil (§36 e §37).
- 1 mbar / 1.013,25 mbar = 0,00099 → "perto de um milésimo da pressão ao nível do mar" (§36).
- Fig. C.1: carbono do N1 = 0,48 − 0,25 = 0,23; do N2 = 0,43 − 0,21 = 0,22; 0,23 / 0,52 = 44% → "quase metade" (§42).
- Netuno: 17,15 massas terrestres; raio médio 24.622 km / 6.371 km = 3,86 → "quase quatro vezes" (§3).

## 6. Figuras

- fig01 (Fig. 1, p. 2): legenda confere com o fluxograma (seis etapas e referências). Marcador depois do §7, que fecha a apresentação da cadeia de modelos. Sem alteração.
- fig02 (Fig. 2, p. 7): confere (caixas N1 e N2, faixas de C/O e envelope, xis). Marcador depois do §16, antes da descrição do disco nominal. Sem alteração.
- fig03 (Fig. 3, p. 8): confere (gás cheio, gelo tracejado, início/0,5/2 milhões de anos, C/O em verde, massa em roxo). Marcador depois do §19, que trata dos dois planetas. Sem alteração.
- fig04 (Fig. 4, p. 9): confere (eixo logarítmico até 10, S1, S2, S3 com as faixas da Tabela 3). Marcador depois do §21. Sem alteração.
- fig05 (Fig. 5, p. 9): confere (símbolos dos grupos, C/S acima do solar, S2 e S3 perto de ~2,3). Marcador depois do §22 (C/S e N/O). Sem alteração.
- fig06 (Fig. 6, p. 9): confere (vermelho, azul, verde; N1 escondido atrás de S1). Marcador depois do §23 (metalicidade). Sem alteração.
- fig07 (Fig. 7, p. 10): corrigida (item 17). Marcador depois do §24. Mantido.
- fig08 (Fig. 8, p. 10): confere (três painéis, cinzentos sem aprisionamento, N/O sobe no disco nominal). Marcador depois do §25. Sem alteração.
- fig09 (Fig. 9, p. 11): corrigida (item 18). Marcador depois do §26 (queda da C/O). Mantido.
- fig10 (Fig. 10, p. 11): confere; a legenda em português põe o disco com fuligem em verde, como na imagem, e não repete o "(red)" errado da legenda original. Marcador depois do §29 (metalicidade após o equilíbrio). Sem alteração.
- fig11 (Fig. 11, p. 12): confere (N1 em C/O ~0,003–0,004 e Z ~0,56; S1 em C/O ~0,02–0,045 e Z ~0,25; seta cinzenta de redução parcial da fuligem). Marcador depois do §31, entre a conclusão principal e o parágrafo sobre a seta da fuligem (§32). Sem alteração.
- fig12 (Fig. 12, p. 13): confere (interior azul e envelope verde à esquerda; núcleo laranja, manto vermelho, envelope verde à direita; N1 com ~3,7×10⁻⁵ e S1 com ~10⁻⁴ antes; N1 com ~1,35% depois). Marcador depois do §33 (partição do oxigênio). Sem alteração.
- fig13 (Fig. 13, p. 13): corrigida (item 19). Marcador depois do §34 (setas). Mantido.
- fig14 (Fig. 14, p. 14): corrigida (item 20). Marcador depois do §35 (elementos). Mantido.
- fig15 (Fig. 15, p. 15): corrigida (item 21). Marcador depois do §37; o §38, sobre as medidas do JWST no mesmo gráfico, vem logo depois. Mantido.
- fig16 (Fig. 16, p. 16): confere com todas as caixas do quadro. Marcador depois do §39 (quadro-resumo). Sem alteração.
- fig17 (Fig. B.1, p. 20): confere (C/S em cima, N/O embaixo, contra a C/O; "no new additional information"). Marcador depois do §40. Sem alteração.
- fig18 (Fig. B.2, p. 21): confere (painéis C/O, N/O e C/S; N1 em poucos milésimos; N/O do disco nominal em ~0,01–0,09 do solar). Marcador depois do §41. Sem alteração.
- fig19 (Fig. C.1, p. 21): confere (cores Fe, Si, S, O, C, outros; altura perto de 0,5; carbono perto de metade do núcleo no disco nominal). Marcador depois do §42. Sem alteração.
- fig20 (Fig. C.2, p. 22): confere (seis painéis contra fO₂ em ΔIW; gases de carbono maiores com fuligem; N1 e S1 agrupados). Marcador depois do §43. Sem alteração.
- Créditos: os 20 seguem o formato da ficha ("Crédito: Polman et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.20569 · CC BY 4.0"). Nenhuma legenda em português cita outra figura pelo número do artigo.

## 7. Rodadas finais

Auditoria final feita em 18 de dezembro de 2026, depois da revisão de texto, contra o mesmo PDF (arXiv:2612.20569v1).

- Numeração e contagens das seções anteriores: os "§N", as contagens (48 parágrafos, 6.103 palavras) e os resultados de validador citados nas seções 1 a 6 são os da versão conferida na checagem. A revisão de texto dividiu dois parágrafos, e a numeração final fica assim: §1 a §10 iguais; o antigo §11 (composição do disco) virou §11 e §12, com o enxofre num parágrafo próprio; os antigos §12 a §44 passam a §13 a §45; o antigo §45 (escape atmosférico) virou §46 e §47; os antigos §46 a §48 passam a §48 a §50. Nesta seção, "§N" já é a numeração final (parágrafos de texto, sem os marcadores de figura).
- O que a revisão de texto mudou: 21 trechos de materia.md, que passou de 48 para 50 parágrafos e de 6.103 para 6.545 palavras. Trocas de verbo e de atribuição das falas ("escrevem os autores" para "escreve a equipe", "concluem Polman e colegas", "admite a equipe" e afins), "cerca de" trocado por "uns", "aproximadamente" ou "algo como", frases reordenadas (comparação com Steinmeyer e colegas no §32, partição do oxigênio no §34, "recado prático" do metano levado para o fim do §49) e explicações novas para o leigo: fase "moderadamente refratária", planetesimais como tijolos dos planetas, embrião como semente do planeta, migração, fotosfera, redutor, programa FastChem Cond, fotoevaporação, ventos magneto-hidrodinâmicos, razões N/O, C/S e S/N por extenso e o bar como pressão ao nível do mar. Acréscimo de conteúdo no §12: o enxofre preso na troilita vai para o núcleo com os refratários, e só o do H₂S pode chegar ao envelope. Em figuras.json, a revisão mexeu nas legendas de fig04 e fig06 (redação), fig12 (fração do oxigênio no envelope de N1 e S1 em porcentagem, "de uns 0,004% a 0,01%") e fig15 ("kelvins").
- Conferência dessas frases contra a fonte: todos os trechos alterados com número, unidade, nome, data, citação, relação de causa ou grau de certeza foram relidos no PDF. As 21 citações diretas da matéria ficaram idênticas às da versão conferida. Sem mudança de sentido: eficiência de 0,05 na captura das pedrinhas (p. 3); pireno como representante das partículas da fuligem (p. 3); C/O do gás acima de 1 dentro de 10 UA após 2 milhões de anos (p. 6); enxofre refratário no núcleo, "relatively little sulfur is accreted onto the envelope" (p. 7); metalicidade de até ~0,55 e ~0,75 e S2 com pequena variação da C/O para cima ou para baixo (p. 11); faixa mais larga de Steinmeyer e colegas e suas causas (pp. 11–12); partição do oxigênio (pp. 12–13); carbono que iria para o manto se a partição fosse considerada (p. 20); fotoevaporação, C/O −12% e S/N +27% (p. 15); fig12 em porcentagem, que bate com a leitura de ~3,7×10⁻⁵ e ~10⁻⁴ da seção 6. Mudaram de sentido e foram corrigidos (como a revisão deixou → como ficou):
  1. §8. "No cálculo, o planeta cresce só por acreção de planetesimais" → "No cálculo, a parte sólida do planeta cresce só por acreção de planetesimais". Motivo: o planeta também captura gás; a fonte só exclui a acreção de pedrinhas entre os sólidos. p. 3.
  2. §23. "Outras razões entre elementos ajudam a separar cenários, como a de nitrogênio para oxigênio (N/O) e a de carbono para enxofre (C/S), e observações do JWST já permitiram estimá-las no subnetuno GJ 3470 b" → "Outras razões entre elementos também ajudam a separar cenários, e o JWST já permitiu estimar algumas no subnetuno GJ 3470 b. O artigo examina duas delas, a de nitrogênio para oxigênio (N/O) e a de carbono para enxofre (C/S), e as expressa em relação ao Sol". Motivo: a fonte diz "such ratios have already been reported" para GJ 3470 b, sem dizer que são N/O e C/S. p. 6.
  3. §45. "mas nos discos os únicos detectados até agora são hidrocarbonetos da região interna" → "mas, nos discos, o que se detectou até agora na região interna são só hidrocarbonetos". Motivo: "os únicos detectados" ficou sem referente claro; o original é "observations of protoplanetary disks only detect hydrocarbons in the inner disk". p. 14.
  4. §48. "o que combina com a explicação dada para a migração quase universal até a borda interna vista agora" → "o que combina com a migração quase universal até a borda interna vista agora, com um embrião só". Motivo: a fonte liga o resultado de 2021 ao achado da migração nas simulações de embrião único ("in line with our findings that nearly all formed sub-Neptunes migrate to the inner disk edge in our single embryo simulations"), não a uma explicação. p. 15.
  5. §49. "A acreção de pedrinhas continua de fora" → "A acreção de pedrinhas ficou de fora deste primeiro trabalho". Motivo: "did not include pebble accretion in this first work"; "continua" sugeria uma exclusão também nos trabalhos seguintes. p. 3.
  Ajustes só de redação: §10, "aproximadamente de 10 a 83 vezes" → "de aproximadamente 10 a 83 vezes"; §42, "A julgar pelo gráfico, na leitura da reportagem," → "Na leitura que a reportagem fez do gráfico,". Com as correções, a matéria ficou com 6.557 palavras e 50 parágrafos; o §23, que chegou a 166 palavras com a correção, foi encurtado para 163, abaixo da faixa de aviso de parágrafo.
- Auditoria da postagem e do kit: conferidos contra a matéria e o PDF todos os números (481 subnetunos em 960 rodadas; 0,4 massa solar; embrião de 0,01 massa terrestre; planetesimais de 300 m de raio; 500 K e cerca de 230 °C; 2 a 15 massas terrestres e Netuno com cerca de 17; C/O perto de 1, de 0,1 e de 3,5 a 7; envelope de 1% e quatro Luas; 3.000 K; C/O de poucos centésimos ou menos; metalicidade de 1% ou menos para até 60%; queda de uns 25%; água em uma molécula em cinco e metano de uma em mil a uma em cem; seis subnetunos medidos pelo JWST), nomes e afiliações, a data de 13 de dezembro, o estágio (linha da revista igual à da ficha: aceito na Astronomy & Astrophysics, disponível no arXiv), as duas citações (fiéis ao original, com aspas curvas e atribuição "escreveram os autores no artigo") e o "Saiba mais" (https://doi.org/10.48550/arXiv.2612.20569, igual a doi_arxiv de fonte.json e à ficha). Corrigido:
  1. post-blog.md, parágrafo 15: "o vapor d’água previsto fica perto de uma molécula em cinco, seja qual for a origem" → "o vapor d’água previsto fica perto de uma molécula em cinco, sobretudo nos de mais massa, seja qual for a origem". Motivo: "especially for more massive planets"; a matéria já trazia a ressalva. p. 14.
  2. post-blog.md, parágrafo 4: "saiu no arXiv em 13 de dezembro" → "saiu no repositório arXiv em 13 de dezembro". Motivo: nome sem explicação para o leitor leigo.
  3. kit.json, seo.alternativos (primeiro): "Subnetunos: oceano de magma muda a atmosfera, mas a marca de origem resiste" → "Subnetunos: magma muda a atmosfera, mas marca de origem resiste, diz modelo" (75 caracteres). Motivo: resultado de simulação apresentado como fato.
  Sem mudança: título SEO (71 caracteres; analogia entre aspas simples retas, como pede o guia de formatos, e "diz estudo"), segundo título alternativo, linha fina, meta-descrição (142 caracteres), chamada, manchete e parágrafos do meta-texto, hashtags e briefing (posições "antes do parágrafo 10" e "antes do parágrafo 16" iguais às reais); palavra-chave "subnetunos" e as quatro secundárias presentes na postagem; nenhuma aspa reta dupla nem apóstrofo reto na postagem; título, linha fina e chamada de editorial.json sem promessa além da fonte.
- Coerência dos metadados: tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas, sem repetição; estimativa_palavras regravada de 6.545 para 6.557 e seo.contagem_palavras de 818 para 824 (seo.contagem_paragrafos segue 18), iguais aos números do validador; veiculo_curto ("Astronomy & Astrophysics (aceito; preprint no arXiv)") e licenca_curta ("CC BY 4.0") presentes e publicáveis em fonte.json; os 20 créditos no formato da ficha, com autores, ano, veículo, estágio e licença; nenhuma legenda cita figura pelo número do artigo; nenhum caminho de máquina nem anotação de trabalho nos arquivos da pasta da matéria (conferido também com o conferidor de fechamento da edição, sem erro nem aviso para esta matéria).
- Alterado por último sem nova conferência: nada. As correções desta rodada foram conferidas no PDF quando feitas, e os seis validadores e o conferidor de fechamento rodaram depois da última alteração.
- Pendências novas: itens 11 e 12 da seção 4.

Estado final: reportagem com 6.557 palavras, 50 parágrafos e 20 figuras; postagem com 824 palavras e 18 parágrafos no corpo e 849 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validar.py tudo com os seis validadores aprovados (fonte, figuras, materia, editorial, kit e post: 0 erro, 0 aviso).
