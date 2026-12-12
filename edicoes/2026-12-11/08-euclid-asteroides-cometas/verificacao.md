# VERIFICAÇÃO — matéria 08 (asteroides e cometas no levantamento da eclíptica do Euclid) · edição de 11 de dezembro de 2026

Checagem adversarial feita em 12 de dezembro de 2026 contra o PDF de 28 páginas do preprint de Pöntinen et al. (arXiv:2612.13845v1, com Tabelas 1 a 3, Figuras 1 a 18, Figura A.1 e Apêndices A e B), contra a página do arXiv, o post do Astrobiology.com de 11 de dezembro de 2026 e a ficha de apuração da edição; "p. N" é a página N do PDF, que coincide com o rodapé "Article number, page N", e "§N" é o N-ésimo parágrafo de texto da matéria já corrigida, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 360 afirmações conferidas (números, unidades, incertezas, datas, nomes, afiliações, instrumentos, instituições, atribuições, relações de causa e efeito e os 16 trechos entre aspas).
- figuras.json: 19 legendas comparadas com a legenda original e com a imagem (cerca de 120 afirmações, incluindo crédito, página e rótulo original de cada figura) e 19 marcadores conferidos.
- editorial.json e fonte.json: cerca de 45 afirmações (título, linha fina, chamada, fontes, contagem de 164 autores, 102 afiliações, identificadores, licença, número de páginas e de figuras).
- Total aproximado: 525 afirmações.
- Saldo: 13 erros ou imprecisões corrigidos (8 no texto, 2 em legendas, 2 em editorial.json e 1 de sentido ambíguo na escala de magnitudes), 5 suavizações, 20 acréscimos de completude, 3 contextos externos novos (todos de confiança alta), 1 correção de metadado (estimativa de palavras) e 5 reorganizações de parágrafo para respeitar o limite de 160 palavras.
- Todas as citações diretas conferem com frases existentes no artigo, traduzidas sem suprimir condição.
- Validadores, depois das correções: `validar.py materia` APROVADO (6.370 palavras, 50 parágrafos, 19 figuras no texto, nenhum parágrafo acima de 160 palavras); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO; `validar.py fonte` APROVADO. A estimativa de palavras de editorial.json foi regravada com o número do validador (6.370).

## 2. Correções (como estava → como ficou)

Erros e imprecisões

1. §41. Estava: "a fórmula de bordo, equivalente a uma média quadrática dos incrementos, dá peso demais aos saltos grandes. Num exemplo com números escolhidos pela reportagem, para incrementos de 10, 0, 0 e 0 a média comum dá 2,5 e a quadrática, 5; se os quatro forem iguais, as duas coincidem." Ficou: "a fórmula de bordo, que com sinal alto se reduz essencialmente a uma média quadrática dos incrementos entre grupos consecutivos [...] se os três incrementos entre os quatro grupos forem 9, 0 e 0, a média comum dá 3 e a quadrática, cerca de 5,2; se os três forem iguais, as duas coincidem." Motivo: com quatro grupos de leituras há só três diferenças entre grupos consecutivos, e o artigo diz que o estimador "essentially reduces", em sinal alto, a (N − 1) vezes a média quadrática dessas diferenças; "equivalente" era forte demais (Apêndice A, p. 27).
2. §34. Estava: "método que, testado nos próprios conhecidos, errou em mediana só 0,003 unidade astronômica." Ficou: "método que, testado nos próprios conhecidos, não mostrou viés, com erro mediano de 0,003 unidade astronômica, e teve dispersão típica de 0,12 unidade astronômica." Motivo: 0,003 au é o viés mediano; a precisão do método é dada pelo desvio padrão robusto de 0,12 au (desvio padrão de 0,30 au); o texto sugeria precisão 40 vezes melhor que a real (p. 20).
3. §31. Estava: "As simulações de 2020, refeitas para faixas parecidas, davam cerca de 24,1, 23,7 e 23,2." Ficou: "Nas faixas de velocidade mais próximas dessas, as simulações de 2020 davam cerca de 24,1, 23,7 e 23,2." Motivo: as simulações não foram refeitas; os autores tiraram médias das células da figura 5 do estudo de 2020 nas faixas de 9–33, 33–48 e 52–80 segundos de arco por hora (p. 18).
4. §38. Estava: "Das 3.981 trilhas, sobraram 3.486, após o descarte das que não admitiam órbita aceitável." Ficou: "[...] após o descarte de 470 que não admitiam nenhuma órbita aceitável e de 25 provavelmente erradas." Motivo: das 495 trilhas removidas, 25 caíram por tendências sistemáticas nos resíduos, não por falta de órbita (p. 14).
5. §24. Estava: "Os Hungaria e os que cruzam Marte passam de 50 e seguem outras direções". Ficou: "Os Hungaria e os que cruzam Marte, com medianas de 52 e 57, andam mais depressa que a maioria dos objetos do cinturão e em outras direções." Motivo: 52 e 57 são as medianas da Tabela 2, e não limites inferiores; o artigo diz que os Hungaria e "many Mars-crossers" andam mais rápido que a maioria dos objetos do cinturão e em outras direções, não que todos passem de 50 (Tabela 2, p. 10; p. 9).
6. §16. Estava: "O detector de rastros funcionou nas imagens reais quase como nas simuladas." Ficou: "O detector de rastros passou das imagens simuladas às reais com os parâmetros praticamente inalterados." Motivo: o que o artigo afirma é que os parâmetros do StreakDet otimizados nas simulações "remained largely unchanged" (p. 21); a comparação de desempenho vem depois, e é qualitativa (§31).
7. §19. Estava: "1.753 não têm três riscos com brilho concordando dentro de 29%". Ficou: "1.753 não têm três riscos com brilho por unidade de comprimento concordando dentro de 29%". Motivo: a tolerância de 29% vale para o fluxo por unidade de comprimento, não para o brilho total (p. 4 e 19).
8. §50. Estava: "Para esses, a semana entre o Natal e o Ano-Novo de 2023 terá sido a primeira página de uma biografia." Ficou: "Para esses, aqueles últimos dias de dezembro de 2023 terão sido a primeira página de uma biografia." Motivo: as observações começaram em 23 de dezembro, antes do Natal (legenda da Figura 1, p. 3).
9. §32 e §33 (sentido na escala invertida). Estava: "A mediana dos conhecidos fica 1,1 magnitude acima desse cruzamento, do lado brilhante, e a dos desconhecidos, só 0,3 abaixo." e "Nos dois casos, os desconhecidos ficam cerca de 1,5 magnitude abaixo dos conhecidos." Ficou: "A mediana dos conhecidos fica 1,1 magnitude do lado brilhante desse cruzamento, e a dos desconhecidos, só 0,3 do lado fraco." e "nos dois casos os desconhecidos ficam cerca de 1,5 magnitude mais fracos que os conhecidos." Motivo: em magnitudes, "acima" e "abaixo" se leem ao contrário do brilho; o artigo diz "brighter" e "fainter" (p. 20).
10. Legenda fig01. Estava: "A seta mostra o deslocamento médio dos asteroides detectados ao longo dos 7,7 dias." Ficou: "A seta mostra o deslocamento médio dos 16.292 tracklets detectados ao longo dos 7,7 dias entre a primeira e a última visita." Motivo: a seta é a média de todos os tracklets, conhecidos e desconhecidos, e não só de asteroides confirmados (legenda da Figura 1, p. 3).
11. Legenda fig08. Estava: "O comprimento das setas varia com a velocidade aparente de cada corpo". Ficou: "O comprimento das setas depende da velocidade aparente de cada corpo e do intervalo entre o primeiro e o último registro". Motivo: as setas vão do primeiro ao último registro do tracklet, que pode ter três ou quatro riscos (legenda da Figura 8, p. 10).
12. editorial.json, título. Estava: "Euclid flagra 2.720 asteroides conhecidos". Ficou: "Euclid flagra 2.720 objetos conhecidos". Motivo: entre os 2.720 objetos conhecidos está o cometa 472P/NEAT-LINEAR (Tabela 2, p. 10).
13. editorial.json, chamada para redes. Estava: "Achou 2.720 objetos conhecidos, um cometa com cauda e 4.300 registros sem correspondência". Ficou: "Achou 2.720 objetos conhecidos, entre eles um cometa com cauda, e 4.300 registros sem correspondência". Motivo: a redação anterior somava o cometa aos 2.720 (Tabela 2, p. 10).

Suavização

14. §1. Estava: "A galáxia fica a milhões de anos-luz". Ficou: "A galáxia fica muito além da Via Láctea". Motivo: o artigo não dá a distância da galáxia de disco vista de perfil; "milhões" sugeria uma ordem de grandeza não apurada (legenda da Figura 3, p. 4).
15. §39. Estava: "e somem quase todas as soluções que punham objetos perto demais do Euclid." Ficou: "e cai a maior parte das soluções que punham objetos perto demais do Euclid." Motivo: o artigo diz "the majority of the solutions placing the objects close to Euclid are rejected" (p. 14).
16. §40. Estava: "cuja rejeição automática de raios cósmicos descarta parte dos rastros." Ficou: "cuja rejeição automática de raios cósmicos, ao que indicam os testes da equipe, descarta parte dos rastros." Motivo: o artigo diz que a associação "suggests" e que a rejeição "appears to contribute" às perdas (p. 16 e 22).
17. §47. Estava: "Na fila de acompanhamento entram objetos com rastros anormalmente largos, que podem estar ativos, asteroides de brilho muito variável, cores incomuns e possíveis rotadores rápidos." Ficou: "Além de cometas e objetos próximos da Terra, o acompanhamento poderia mirar objetos com rastros anormalmente largos, que podem estar ativos, e asteroides de brilho muito variável; se cores e curvas de luz puderem ser extraídas automaticamente, também cores incomuns e possíveis rotadores rápidos." Motivo: o artigo usa "could target" e condiciona cores e rotadores à extração automática (p. 20 e 21).
18. §33. Estava: "Na leitura da reportagem, os levantamentos anteriores já catalogaram a maior parte do que é brilhante nessa faixa do céu." Ficou: "Segundo o artigo, os conhecidos se acumulam perto da magnitude em que o censo de objetos catalogados deixa de ser completo, e os desconhecidos ficam entre essa magnitude e o limite do levantamento." Motivo: a inferência da redação foi trocada pela formulação da própria fonte (p. 20). Também nas legendas fig14 e fig15 os valores que vêm só do gráfico passaram a ser apresentados como leitura aproximada (ver pendência 2).

Completude

19. §2. Acrescentado: os autores depositarão os resultados no CDS quando o artigo for aceito (p. 22).
20. §6. Acrescentado: campos de visão de 0,54 e 0,57 grau quadrado do VIS e do NISP (p. 1).
21. §7. Acrescentado: 104 visitas tiveram uma terceira exposição curta, no terceiro ciclo (p. 2).
22. §9. Acrescentado: a visita 66333 não rendeu tracklets porque o apontamento aparentemente derivou e deixou poucas estrelas nítidas para a calibração (p. 5).
23. §19. Acrescentado: sem o quarto estágio de ligação, todos os 1.753 tracklets teriam sido perdidos (p. 19).
24. §20. Acrescentado: o SkyBoT reconheceu 96% dos tracklets de objetos conhecidos (p. 8).
25. §21. Acrescentado: ângulo de fase dos objetos conhecidos de 14,7 a 59,5 graus, mediana de 22,5 (p. 9).
26. §22 (parágrafo novo, desmembrado do antigo parágrafo do mapa). Acrescentado: 225 tracklets por grau quadrado por visita, contra 207 ± 8 asteroides do cinturão principal por grau quadrado (R até 23,0, na oposição) de Heinze et al. (2019), com a ressalva de que as amostras não são comuns (p. 19 e 20).
27. §25 (desmembrado do antigo parágrafo das velocidades). Acrescentado: dois dos quatro asteroides próximos da Terra andam mais rápido que qualquer objeto do cinturão, e a comparação de "mil vezes mais" ignora dois efeitos opostos, maior brilho por proximidade e maior perda no rastro por velocidade (p. 9).
28. §26. Acrescentado: as efemérides do JPL para o Euclid batem com as posições do 472P dentro de 0,45 a 0,64 segundo de arco (p. 9). A frase do leque de luz difusa passou do antigo parágrafo seguinte para este, e a frase da largura dos riscos fez o caminho inverso, para os dois parágrafos caberem no limite de tamanho.
29. §27 e §28 (o antigo parágrafo do candidato a cometa foi dividido em dois). Acrescentado: a trajetória prevista cruzou cinco visitas em cerca de 15 horas em 27 de dezembro de 2023, e nelas o objeto aparece 1,6 a 3,0 vezes mais largo que o típico; a órbita muito improvavelmente é de troiano de Júpiter ou interna à de Júpiter (p. 10).
30. §30. Acrescentado: incerteza de 0,4 ponto percentual na completude de 87,7%; a completude por objeto é maior porque a maioria aparece em vários campos; para V mais fraco que cerca de 24, a completude medida cai mais depressa que a curva (p. 11 e 12).
31. §32 (desmembrado). Acrescentado: no teste de redetecção, a taxa de reencontro dos desconhecidos fica 5 a 7 pontos percentuais abaixo da de conhecidos de mesmo brilho, sobretudo por perdas na detecção, o equivalente a 0,1 a 0,2 magnitude (p. 20).
32. §33 (desmembrado). Acrescentado: 26,4% dos tracklets do Euclid não têm correspondência, fração que não se compara diretamente aos 61% do Hubble por diferenças de profundidade, filtro e data do censo (p. 19 e 20).
33. §37 (desmembrado do antigo parágrafo da repetibilidade). Acrescentado: 5,1% dos riscos a mais de 0,5 segundo de arco da posição prevista, quase todos ao longo do movimento; por visita, em 8.640 pares de 2.377 objetos, dispersão de 37 e 9 milissegundos de arco; juntar os riscos de uma visita reduz a dispersão só na perpendicular (p. 13).
34. §42. Acrescentado: para rastros mais fracos que a magnitude 21,5, a correção da superleitura ainda é previsão de simulação (p. 8 e 28).
35. §43. Acrescentado: a referência de 265 objetos sobrou de 324 após o descarte de pares suspeitos de classe e cor; classificador bayesiano ingênuo gaussiano treinado com 90% e testado em 10% (p. 17).
36. §47. Acrescentado: a equipe pretende relatar novos candidatos com rapidez; as detecções pelo Fink serão de novas observações; os períodos de rotação dos mesmos dados estão em estudo à parte de Irureta-Goyena et al. (2026) (p. 2, 20 e 21).
37. §48. Acrescentado: estudo de 2023 do mesmo grupo (Pöntinen et al. 2023) com rede de aprendizado profundo 0,25 a 0,5 magnitude mais funda nas simulações, com a ressalva sobre imagens reais, e uso dos rastros reais para treiná-la (p. 22).
38. §49. Acrescentado: cerca de 70% dos asteroides do LSST identificáveis já nos dois primeiros anos; o SPHEREx mapeia o céu inteiro de 0,75 a 5 micrômetros e deve medir o fluxo de cerca de 100 mil asteroides (p. 21).

Contexto externo acrescentado

39. §1. "muito além da Via Láctea" para a galáxia da Figura 3 (confiança alta: é uma galáxia de disco distinta da nossa).
40. §2. CDS identificado como o centro de dados astronômicos de Estrasburgo (confiança alta).
41. §28. Troiano de Júpiter explicado como asteroide que compartilha a órbita do planeta (confiança alta).

Metadados

42. editorial.json: "estimativa_palavras" passou de 5600 para 6370, o número do validador. fonte.json conferido sem alteração: 164 autores na ordem do PDF (p. 24), prenome Mikko confirmado pelo e-mail de correspondência (p. 26), identificadores, licença CC BY 4.0, 28 páginas e 19 figuras.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (conhecimento consolidado, conferido na revisão; nenhum caso exigiu busca na web, e o único duvidoso, a distância da galáxia, foi suavizado):
- §5: lançamento do Euclid por um Falcon 9, da SpaceX, a partir de Cabo Canaveral; L2 a cerca de 1,5 milhão de quilômetros, do lado oposto ao Sol; espelho principal de 1,2 metro; imagens de bilhões de galáxias (a data de 1º de julho de 2023, o programa Cosmic Vision, o L2 e o terço do céu estão na fonte, p. 1).
- §6: os 16 detectores do NISP foram fornecidos pela NASA (o arranjo de 4 × 4 está na fonte, p. 6); a Lua cheia tem cerca de 1.800 segundos de arco.
- §2: arXiv mantido pela Universidade Cornell.
- §8: definição de eclíptica e concentração dos pequenos corpos perto do plano da órbita da Terra.
- §10: definições de asteroide e cometa, coerentes com as da matéria 05 desta edição.
- §12: Ceres descoberto por Giuseppe Piazzi em 1º de janeiro de 1801; Max Wolf, Heidelberg, 1891, chapas de longa exposição; (323) Brucia, dezembro de 1891.
- §14: Minor Planet Center como centro da União Astronômica Internacional.
- §15: o Gaia mapeia mais de um bilhão de estrelas.
- §16: picos de difração criados pelas estruturas que sustentam o espelho secundário (as três direções, 20°, 80° e 140°, estão na fonte, p. 8).
- §20: SkyBoT do Observatório de Paris; Horizons do JPL da NASA.
- §23: unidade astronômica de cerca de 150 milhões de quilômetros; asteroides Hilda em ressonância de três voltas para cada duas de Júpiter; Apollo cruzam a órbita da Terra e Amor se aproximam sem cruzá-la (os limites em periélio estão na Tabela 2, p. 10).
- §26: NEAT e LINEAR como levantamentos automáticos americanos; cometa da família de Júpiter de período curto (a classe "Jupiter-family comet" está na fonte, p. 9).
- §29: magnitude herdada da Grécia antiga, escala invertida e logarítmica, 5 magnitudes valem 100 vezes, limite do olho nu perto da magnitude 6.
- §38: statistical ranging desenvolvido na Universidade de Helsinque; período de cerca de 4,6 anos para um asteroide típico do cinturão (terceira lei de Kepler).
- §33: o estudo de Kruk et al. (2022) é o do projeto Hubble Asteroid Hunter.
- §44: família de Vesta formada por fragmentos de impactos; sonda Dawn em Vesta entre 2011 e 2012.
- §45: objetos do cinturão de Kuiper como corpos gelados além de Netuno; JWST como parceria de NASA, ESA e agência espacial canadense.
- §47: Fink como sistema que filtra e redistribui alertas astronômicos.
- §49: primeiras imagens do Observatório Rubin em junho de 2025; lançamento do SPHEREx em março de 2025.

Confiança média (inferências razoáveis da redação, mantidas):
- §24: a explicação de por que os objetos do cinturão interno cruzam o céu mais depressa (mais perto do Sol e do telescópio); a fonte só dá as medianas.
- §26: o leque de luz difusa como sinal de gás e poeira soltos pelo gelo; a fonte fala em "fan of diffuse light" e "visible tail".
- §10: "mesmo longe da eclíptica" para a estimativa de Carry (2018), inferida do fato de o levantamento principal evitar a eclíptica (p. 2).
- §4: "ninguém sabe onde o objeto estará daqui a um mês" como consequência de arcos de um dia.
- §9: "a primeira grande liberação pública" para o DR1 (houve antes uma liberação rápida menor, a Q1, em março de 2025).
- §35: "Para uma estrela, tanto faz", dedução da redação: uma estrela não se move durante o atraso, e a calibração de posição feita com estrelas não é afetada.

## 4. Pendências para o editor humano

1. Estágio de publicação: preprint submetido à Astronomy & Astrophysics (campo Comments do arXiv), sem revisão por pares concluída; números e conclusões podem mudar até a publicação. Foi conferida a versão v1 do arXiv, de 8 de dezembro de 2026; o cabeçalho do PDF traz a data de 10 de dezembro de 2026, e o carimbo "A&A proofs" é do modelo da revista, não indica aceite.
2. Valores lidos em gráficos, e não escritos no texto da fonte, apresentados como leitura aproximada: legenda fig14 (erros de cerca de 1,5 a 3,5 unidades astronômicas sem informação prévia); legenda fig15 (concentração entre 20 e 40 segundos de arco por hora e magnitudes 22 a 24); legenda fig11 (pico de tracklets previstos entre as magnitudes 22 e 23); legenda fig09 ("quase zero até a magnitude 22"); legenda fig13 e §39 ("entre cerca de 2 e 3,3 unidades astronômicas", que coincide com os limites do cinturão na Tabela 2, de 2,0 a 3,27); §46 e legenda fig18 (a refletância do Euclid fica "abaixo" das curvas do Webb no visível: o texto fala só em discrepância, o sentido vem da figura); legenda fig18 ("valor 1 na segunda banda": a figura normaliza em Y, enquanto a equação 12 do texto normaliza os pseudoespectros da Figura 16 em I); legenda fig19 e §42 (16% vem da legenda da Figura A.1, calculado com o modelo ajustado, sem ruído).
3. Inconsistências da fonte, não resolvidas: as medianas de 22,3 (conhecidos) e 23,7 (desconhecidos) e o cruzamento em 23,3 dariam 1,0 e 0,4 magnitude, mas o artigo escreve 1,1 e 0,3 (arredondamento; a soma, 1,4, confere); a velocidade do 2024 AF2 aparece como 226 (mediana dos tracklets, p. 9 e 10) e 218 segundos de arco por hora (exemplo do Apêndice A, p. 27); a ligação entre visitas usou 15.415 tracklets e 43.885 riscos de exposições longas, contra 16.292 tracklets e 54.304 riscos do catálogo final, sem a diferença explicada (p. 8 e 14). A matéria usa os números do catálogo final e o 226 da tabela de velocidades.
4. A fonte não informa quantos objetos distintos estão por trás dos 4.300 tracklets sem correspondência; a matéria não converte tracklets em objetos.
5. Licença e direitos das figuras: o artigo está sob CC BY 4.0 no arXiv, e o crédito das 19 figuras segue o formato da ficha. As figuras fig03 e fig10 são imagens montadas pelos autores com dados do Euclid (ESA, DR1); as legendas originais não trazem crédito próprio da ESA, mas o editor pode querer acrescentar "dados: ESA/Euclid/Consórcio Euclid" se a política da casa pedir.
6. Inferências da redação a revisar, além das listadas na seção 3: as analogias (avenida, pista de pouso, cronômetro e cortina, lanternas, moeda, vídeo de meia hora) e o juízo "achado instrumental mais curioso do artigo" (§41).
7. Cometa C/2026 S1 (Euclid): a fonte diz só que foi achado em imagens de setembro de 2026, relatado ao Minor Planet Center e acompanhado por dez estações em solo, com a circular MPEC 2026-T146; data de anúncio e descobridores individuais não foram apurados.
8. Endereços: a checagem usou o PDF, a página do arXiv e o post já baixados na apuração; nenhum endereço novo foi consultado, e nenhum falhou.
9. A distância da galáxia de perfil da Figura 3 não é dada pela fonte; o texto diz só que ela fica muito além da Via Láctea.

## 5. Contas refeitas

- §3: 1,4 magnitude em fator de luz: 10^(0,4 × 1,4) = 10^0,56 ≈ 3,63, "cerca de 3,6 vezes menos luz". Confere.
- §9: área de 19 graus quadrados em Luas cheias: diâmetro da Lua ≈ 0,518 grau, área = π × (0,259)² ≈ 0,211 grau quadrado; 19 ÷ 0,211 ≈ 90. Confere.
- §6: Lua cheia em segundos de arco: 0,5 grau × 3.600 = 1.800. Confere.
- §12: rastro de um objeto a 30 segundos de arco por hora numa exposição de 566 segundos: 30 × 566 ÷ 3.600 ≈ 4,72 segundos de arco; com pixel de 0,1 segundo de arco, ≈ 47 pixels (com o tempo de obturador aberto de 560,52 s, 46,7 pixels). Confere.
- §13: nove pixels = 0,9 segundo de arco; 0,9 × 3.600 ÷ 566 ≈ 5,7 segundos de arco por hora, "cerca de 6", como diz a fonte. Confere.
- §15: 12 milissegundos de arco ÷ 100 milissegundos de arco por pixel = 0,12 pixel, "pouco mais de um décimo de pixel"; na legenda fig02, "cerca de um oitavo" (0,125). Confere.
- §18: falsos positivos: 22 ÷ (16.292 + 22) ≈ 0,135% e 22 ÷ (4.300 + 22) ≈ 0,51%, como a fonte (0,13% e 0,5%). Confere.
- §20: 40.199 ÷ 54.304 ≈ 74,0%; 14.105 ÷ 54.304 ≈ 26,0%; 5.428 + 10.864 = 16.292; 11.992 + 4.300 = 16.292. Confere.
- §23: 2.665 ÷ 2.720 ≈ 98,0%; 954 + 887 + 824 = 2.665; 2.665 + 10 + 11 + 14 + 15 + 4 + 1 = 2.720. Confere.
- §30: 11.181 ÷ 12.744 ≈ 87,7%; 2.541 ÷ 2.585 ≈ 98,3%. Confere.
- §30: magnitude 24 contra magnitude 6: diferença de 18 magnitudes, 10^(0,4 × 18) = 10^7,2 ≈ 1,58 × 10^7, "cerca de 16 milhões de vezes". Confere.
- §33: 4.300 ÷ 16.292 ≈ 26,4%. Confere.
- §35: deslocamento em 9,64 segundos a 35 segundos de arco por hora: 35 × 9,64 ÷ 3.600 ≈ 0,0937 segundo de arco ≈ 94 milissegundos de arco, compatível com os 92 da fonte. Confere.
- §36: moeda de 1 centímetro: 35 milissegundos de arco = 35 × 10⁻³ ÷ 206.265 ≈ 1,70 × 10⁻⁷ radiano; 0,01 m ÷ 1,70 × 10⁻⁷ ≈ 58,9 km, "cerca de 59 quilômetros"; 13 milissegundos de arco ≈ 6,30 × 10⁻⁸ radiano; 0,01 ÷ 6,30 × 10⁻⁸ ≈ 158,7 km, "cerca de 160 quilômetros". Confere.
- §38: período de um asteroide com semieixo de 2,77 unidades astronômicas: 2,77^1,5 ≈ 4,61 anos ≈ 1.684 dias; 1,13 ÷ 1.684 ≈ 0,067%, "cerca de 0,07%"; 0,067% de 1.800 segundos ≈ 1,21 segundo, "1,2 segundo de um vídeo de meia hora". Confere.
- §41: exemplo da superleitura (corrigido): incrementos 9, 0 e 0; média aritmética = 9 ÷ 3 = 3; média quadrática = √(81 ÷ 3) = √27 ≈ 5,2; com incrementos iguais (3, 3 e 3), as duas dão 3.
- §43: 162 + 68 + 14 + 9 + 7 + 3 + 2 = 265. Confere.
- §45: objeto do cinturão de Kuiper a 0,56 segundo de arco por hora em 560,52 segundos: 0,56 × 560,52 ÷ 3.600 ≈ 0,087 segundo de arco ≈ 0,87 pixel, "menos de um pixel". Confere.
- §50: de 1891 a 2026, 135 anos, "mais de 130 anos". Confere.

## 6. Figuras

- fig01 (Figura 1, p. 3): legenda confere com o mapa e a barra de cores (23 a 31 de dezembro; longitude crescendo para a esquerda; painel lateral de visitas por latitude); corrigida a origem da seta (item 10). Marcador depois do §9, que descreve a área e a faixa observadas. Posição correta.
- fig02 (Figura 2, p. 3): médias de 11,9 e 12,3 milissegundos de arco conferem com a legenda da imagem. Marcador depois do §15 (astrometria). Correta.
- fig03 (Figura 3, p. 4): asteroide (110482) 2001 TG59, campo 66244, 26 de dezembro de 2023, cerca de 63 minutos, traços 1, 3 e 4 detectados, barra de 5 segundos de arco, norte para cima e leste à esquerda: tudo confere. Marcador depois do §1, que descreve a cena. Correta.
- fig04 (Figura 4, p. 7): (142255) 2002 RQ106, abertura verde, borda externa do anel em ciano, b = 3 pixels: confere. Marcador depois do §40 (fotometria do NISP). Correta.
- fig05 (Figura 5, p. 9): curva preta dos tracklets finais, barras laranja dos removidos sobre as linhas dos picos e grupo perto de 90 graus nas colunas de pixels: confere. Marcador entre o §17 (checagem de estacionariedade) e o §18 (direções dos removidos). Correta.
- fig06 (Figura 6, p. 9): painéis de conhecidos e desconhecidos, símbolos vazados para os grupos raros: confere (a cor do "cinturão externo" inclui Cybele e Hilda, detalhe omitido sem prejuízo). Marcador depois do §25, fim do trecho sobre velocidades. Correta.
- fig07 (Figura 7, p. 10): setas dez vezes maiores, azul e laranja, histograma de latitude com área cinza: confere. Marcador antes do §21 ("No mapa..."). Correta.
- fig08 (Figura 8, p. 10): campo 66244, setas cinco vezes maiores, sentido de longitude crescente: confere; corrigido o comprimento das setas (item 11). Marcador depois do §22, que termina falando desse campo. Correta.
- fig09 (Figura 9, p. 11): histograma empilhado e fração de desconhecidos cruzando 50% perto de 23,3 (valor do texto, p. 20): confere. Marcador depois do §29 (magnitudes de conhecidos e desconhecidos). Correta.
- fig10 (Figura 10, p. 11): cometa 472P no campo 66295, 28 de dezembro de 2023, leque voltado para o norte, quarto traço em área de três exposições, detectado nas quatro: confere. Marcador depois do §26, que agora descreve o leque. Correta.
- fig11 (Figura 11, p. 11): patamar de 96%, V50 = 24,02 na linha tracejada: confere. Marcador depois do §30 (completude). Correta.
- fig12 (Figura 12, p. 13): círculos vazios sobre a reta do atraso de 9,64 s, círculos cheios perto de zero, histograma mais estreito na perpendicular: confere. Marcador entre o §35 (atraso) e o §36 (repetibilidade). Correta.
- fig13 (Figura 13, p. 15): excentricidade e inclinação contra semieixo maior, V sem prior, concentração no cinturão com prior: confere (faixa de 2 a 3,3 unidades astronômicas como leitura, pendência 2). Marcador entre o §38 (órbitas) e o §39 (V e prior). Correta.
- fig14 (Figura 14, p. 16): seis painéis de erro e incerteza da distância, com e sem prior: confere; valores do gráfico marcados como leitura aproximada. Marcador depois do §39, que trata das soluções perto demais do Euclid. Correta.
- fig15 (Figura 15, p. 16): borda fraca subindo para magnitudes mais brilhantes com a velocidade: confere com o texto (p. 16); concentração marcada como leitura do gráfico. Marcador depois do §31 (velocidade e completude). Correta.
- fig16 (Figura 16, p. 18): espaço de cores com classes S, C, X, B, V e D, letras pretas das classes de referência, pseudoespectros e cores de referência; V com queda entre J e H: confere. Marcador depois do §43 (cores e classificador). Correta.
- fig17 (Figura 17, p. 19): elementos próprios de S, C e V, linhas tracejadas da Tabela 2: confere. Marcador depois do §44 (distribuição no cinturão). Correta.
- fig18 (Figura 18, p. 19): 19 objetos do cinturão de Kuiper, classes Cliff, Double Dip e Bowl do JWST, mediana do Euclid em preto: confere (normalização em Y vista na imagem, pendência 2). Marcador entre o §45 e o §46, que tratam da figura. Correta.
- fig19 (Figura A.1, p. 27): médias de grupo, sem ruído e calculadas com o modelo ajustado, de três pixels do 2024 AF2 (céu; pixel iluminado sobretudo num único intervalo entre grupos, razão 1,16; pixel iluminado em dois intervalos, 1,04) e mapa da razão ao longo do rastro, maior entre as cruzes: confere; corrigida no texto a descrição do pixel de 16% (§42). Marcador depois do §42 (teste da superleitura e caso do 2024 AF2). Correta.
- Nenhuma legenda cita outra figura pelo número do artigo. Créditos das 19 no formato da ficha: "Crédito: Pöntinen et al. (2026), Consórcio Euclid, arXiv:2612.13845 (submetido à Astronomy & Astrophysics) · CC BY 4.0".
