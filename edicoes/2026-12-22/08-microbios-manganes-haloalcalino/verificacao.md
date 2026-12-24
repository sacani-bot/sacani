# VERIFICAÇÃO — matéria 08 (micróbios do lago Lonar, sulfeto e manganês) · edição de 22 de dezembro de 2026

Checagem feita em 24 de dezembro de 2026 contra o PDF da revista iScience (versão final, 20 páginas, a mesma do PubMed Central, PMC13883287 v1), o material suplementar (21 páginas), os registros do PubMed e do PubMed Central e as sete imagens publicadas; "p. N" é a página do PDF da revista (a p. 1 é a capa com o resumo gráfico, e a numeração impressa é N − 1), "SI p. N" é a página do material suplementar e "§N" é o parágrafo de texto da matéria na versão final, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 320 afirmações (perto de 270 valores numéricos com unidade e incerteza, 18 citações diretas, nomes de pessoas, instituições, revistas, micro-organismos e genes, datas e relações de causa e efeito).
- figuras.json: cerca de 55 afirmações (7 legendas, 7 créditos, rótulos, páginas e textos alternativos), com cada legenda comparada à imagem e à legenda original.
- editorial.json: cerca de 20 afirmações (título, linha fina, chamada para redes, etiquetas e fontes).
- fonte.json: cerca de 35 afirmações (autores, afiliação, revista, volume, datas, DOI, PMID, PMCID, licença, financiamento, dados depositados).
- Total aproximado: 430 afirmações.
- Saldo: 14 erros e imprecisões corrigidos (3 erros de fato, na linha fina e na legenda da Figura 1 do artigo; 11 imprecisões), 6 suavizações, 12 acréscimos de completude, 1 correção de metadado e nenhum contexto externo novo. Dois parágrafos que passaram de 160 palavras com os acréscimos foram divididos (§8/§9 e §39/§40). Todas as 18 citações diretas foram conferidas palavra por palavra contra o original em inglês; nenhuma suprime condição.
- Validadores na versão final: materia APROVADO (6.000 palavras, 47 parágrafos, 7 figuras, 0 erro, 0 aviso); editorial APROVADO (estimativa_palavras regravada em 6.000); figuras APROVADO (7 figuras); fonte APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. editorial.json, linha_fina. Estava: "micróbios produziram sulfato bem mais rápido que a química sozinha". Ficou: "micróbios oxidaram sulfeto bem mais rápido que a química sozinha e geraram sulfato". Motivo: os controles sem micróbios não produziram sulfato nenhum, então não há velocidade de produção de sulfato para comparar (p. 3, p. 5 e p. 10).
2. figuras.json, fig02 (Figura 1 do artigo). Estava: "Com micróbios, o sulfeto some em poucos dias". Ficou: "Com micróbios, o sulfeto some (em cerca de duas semanas no primeiro ciclo e em três dias nos seguintes)". Motivo: no ciclo C1 o sulfeto só chegou a 0,05 mM no 15º dia; os três dias valem para C2 e C3 (p. 3 e p. 4; painel A da figura, p. 4).
3. figuras.json, fig02. Estava: "caixas que comparam as taxas com e sem micróbios". Ficou: "caixas que comparam, com e sem micróbios, a taxa de oxidação do sulfeto e o máximo de manganês dissolvido". Motivo: a segunda caixa do painel I é a concentração máxima de Mn²⁺, não uma taxa; o método fala em "sulfide oxidation rates and maximum Mn2+ production" (p. 4 e p. 19–20).
4. figuras.json, fig02. Estava: "sem eles, o sulfeto cai devagar e não aparece sulfato". Ficou: "sem eles, o sulfeto cai devagar e a linha do sulfato não sobe". Motivo: nos painéis dos controles a curva de sulfato fica num patamar de cerca de 0,15 a 0,2 mM desde o dia 0 (leitura do gráfico); o texto diz que não houve produção de sulfato, não que a medida tenha sido zero (p. 3 e p. 4).
5. §20. Estava: "No conjunto, os frascos inoculados oxidaram sulfeto mais depressa e produziram mais Mn²⁺ que os controles, com valor p menor que 0,0001". Ficou: "Na comparação entre os cinco frascos do terceiro ciclo e seus cinco controles, os inoculados oxidaram sulfeto mais depressa e chegaram a concentrações máximas de Mn²⁺ maiores, com valor p menor que 0,0001". Motivo: o teste de Welch do painel I compara C3 (n = 5) com AC3 (n = 5) e usa o Mn²⁺ máximo (p. 4, p. 5 e p. 19–20).
6. §14. Estava: "Antes de cultivar, a equipe calculou a energia livre de Gibbs". Ficou: "Os resultados do artigo começam por uma conta. A equipe calculou a energia livre de Gibbs". Motivo: o artigo apresenta o cálculo primeiro, mas não diz que ele foi feito antes dos cultivos (p. 3 e p. 20).
7. §14. Estava: "força iônica mede a concentração total de íons, ponderada pelas cargas". Ficou: "ponderada pelo quadrado das cargas". Motivo: definição da força iônica, I = ½ Σ cᵢzᵢ² (contexto externo de alta confiança).
8. §18. Estava: "Para os autores, o que se formou nos frascos com micróbios 'provavelmente reflete uma combinação...'". Ficou: "Para os autores, o enxofre elementar acumulado nos frascos com micróbios 'provavelmente reflete uma combinação...'". Motivo: a frase original trata só do acúmulo de enxofre elementar em C3 ("S0 accumulation in C3 likely reflects a combination of biological and abiotic sulfur transformations", p. 5).
9. §22. Estava: "os dois números que abrem o resumo do artigo". Ficou: "os dois números citados no resumo do artigo". Motivo: as duas taxas aparecem no meio do resumo, não no início (p. 2).
10. §44. Estava: "em sedimentos sem oxigênio os óxidos de manganês se acumulam por assentamento". Ficou: "em sedimentos marinhos e de água doce sem oxigênio". Motivo: a introdução fala de "anoxic marine and freshwater sub-surface sediments", não de lagos de soda (p. 2).
11. §45. Estava: "comparar comunidades de outros lagos haloalcalinos". Ficou: "comparar micróbios de outros ambientes haloalcalinos". Motivo: "comparative studies of microbes from other haloalkaline environments" (p. 12).
12. §45. Estava: "Sequências e genomas estão abertos no Centro Nacional de Informação Biotecnológica". Ficou: "Sequências e genomas foram depositados no Centro Nacional de Informação Biotecnológica". Motivo: o artigo diz "have been uploaded to the NCBI database" (p. 12); a liberação pública dos registros não foi conferida (pendência 8).
13. §47. Estava: "Continua, porém, sem cultivo próprio, guardada num sedimento que já esperou dezenas de milênios". Ficou: "Continua, porém, sem ter sido isolada em cultura pura, misturada às vizinhas nos frascos do laboratório e no sedimento que já esperou dezenas de milênios". Motivo: o Desulfurivibrio dominante vive na cultura enriquecida mantida no laboratório; o que falta é o isolamento ("was not isolated", p. 12).
14. figuras.json, fig04 (Figura 3 do artigo). Estava: "Em roxo-escuro, a soma dos grupos raros." Ficou: "Em roxo-escuro, a soma dos grupos com menos de 4% das sequências (no alto) e de 1% (embaixo)." Motivo: limiares dados pela legenda original e pela própria imagem ("Others (<4% RSA)" e "Others (<1% RSA)", p. 8).

### Suavização

15. §20. Estava: "A comunidade também crescia." Ficou: "A comunidade também dava sinais de crescimento." Motivo: o aumento do carbono orgânico total é apresentado como "further supporting microbial growth"; não houve contagem de células (p. 5).
16. §23. Estava: "Os autores atribuem a pequena queda à formação de sulfeto de manganês". Ficou: "Para os autores, a pequena queda pode vir da formação de sulfeto de manganês". Motivo: "This drop in sulfide could be attributed to manganese-sulfide formation" (p. 5).
17. §24. Estava: "proporção próxima de um para um, a marca de uma troca de apenas dois elétrons". Ficou: "proporção próxima de um para um, que, segundo os autores, sugere uma troca de apenas dois elétrons". Motivo: "suggesting a 2-electron transfer in the chemical redox transformation" (p. 5).
18. §25. Estava: "O MnO₂, concluem, atua como aceptor da respiração microbiana e como mineral quimicamente reativo". Ficou: "pode atuar como aceptor". Motivo: "MnO2 can function not only as a terminal electron acceptor... but also as a chemically reactive mineral" (p. 5).
19. §34. Estava: "A bactéria do Lonar, portanto, não é a D. alkaliphilus sugerida pelo primeiro programa." Ficou: "não seria". Motivo: o próprio artigo diz que o MAG6 "likely represents an unknown species" (p. 7).
20. §44. Estava: "O Mn²⁺ produzido volta espontaneamente a MnO₂". Ficou: "pode voltar espontaneamente a MnO₂". Motivo: "can spontaneously oxidize back to MnO2 when it comes into contact with oxygen" (p. 2).

### Completude

21. §8. Acrescentado: "Quanto mais MnO₂ em relação ao sulfeto, maior a fração de tiossulfato, e o próprio tiossulfato ainda reage com o mineral e forma tetrationato." Fonte: p. 3. O parágrafo foi dividido em seguida (§8 e §9) para ficar abaixo de 160 palavras.
22. §10. Acrescentado que o Lonar já foi muito pesquisado em geologia, geofísica, geoquímica e diversidade microbiana geral, mas que o papel dos haloalcalifílicos anaeróbios nos ciclos de enxofre e manganês continua, na avaliação dos autores, em grande parte inexplorado. Fonte: p. 3.
23. §12. Acrescentados os métodos de medida: sulfeto pelo azul de metileno, sulfato e tiossulfato por cromatografia iônica, Mn²⁺ pelo método do periodato (permanganato rosa). Fonte: p. 18.
24. §15. Acrescentado o tamanho dos frascos de C1 (100 mililitros, com 50 mililitros de meio). Fonte: p. 18.
25. §27. Acrescentados os números do sequenciamento (cerca de 1,9 milhão de leituras e 4,84 bilhões de bases do sedimento; 4,1 milhões de leituras e 3,82 bilhões de bases da cultura) e a queda dos outros três índices de diversidade, citados na matéria sem números (na Tabela S2, Simpson de 0,99 para 0,93, Chao1 de 21.420,76 para 15.971,34 e ACE de 19.566,82 para 15.372,86). Fontes: SI p. 10–11 (Tabelas S1 e S2) e p. 7.
26. §30. Acrescentado que a enzima sulfeto:quinona oxidorredutase é comum no gênero Halomonas. Fonte: p. 7.
27. §31. Acrescentado que D. dismutans cresce de forma autotrófica desproporcionando enxofre e que D. nitratireducens e D. modestus desproporcionam enxofre elementar, sulfito e tiossulfato, só a primeira usando nitrato. Fonte: p. 7.
28. §32. Acrescentados os mecanismos de transferência extracelular de elétrons citados pelo artigo: citocromos da membrana externa e filamentos condutores (pili), ou lançadeiras como flavinas e fenazinas. Fonte: p. 2.
29. §37. Acrescentado que faltam os genes fdhAB (formiato a partir de gás carbônico), mas há outras formiato desidrogenases (fdoG, fdhF e fdwA) que, para os autores, provavelmente suprem a falta. Fonte: p. 10.
30. §38. Acrescentados o volume do inóculo (4 mililitros) e a composição que impediu medir o tiossulfato (cerca de 179 mM de bicarbonato e 165 mM de carbonato no meio da cultura pura). Fonte: p. 19.
31. §40. Acrescentados o balanço do controle (0,49 mM de enxofre elementar para cerca de 1,4 mM de sulfeto consumido, sinal de outros intermediários) e a razão das taxas de oxidação de sulfeto (cerca de 3,4 vezes, conta da reportagem). Fonte: p. 10. O parágrafo original foi dividido (§39 e §40).
32. figuras.json, fig01 (resumo gráfico). Acrescentado à legenda o bloco do genoma montado "com potencial para passar elétrons para fora da célula", que está na imagem ("Metabolic potential for Extracellular Electron Transfer (EET)-based sulfide oxidation", p. 1).

### Contexto externo acrescentado

Nenhum.

### Metadados

33. editorial.json, estimativa_palavras. Estava: 5695. Ficou: 6000, número dado pelo validador na versão final.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados de química, biologia e geologia; conferidos por conhecimento de referência e, quando indicado, por busca):

- Traps do Decã como derrames de lava basáltica do oeste e do centro da Índia, formados em grande parte há cerca de 66 milhões de anos, na época da extinção que encerrou o reinado dos dinossauros (§11). Confirmado por busca: datações U-Pb e Ar-Ar publicadas situam a fase principal entre cerca de 66,3 e 65,6 milhões de anos, atravessando o limite Cretáceo–Paleógeno (ver pendência 1).
- Água do mar com, em média, uns 35 gramas de sais por quilo (§11); o mesmo valor já foi usado na edição de 16 de dezembro (matéria do lago Magadi).
- Gás sulfídrico (H₂S) produzido por bactérias que respiram sulfato, com cheiro de ovo podre de manguezais e esgotos (§5).
- Escala de pH logarítmica, com 7 neutro e fator 10 por unidade (§5).
- Números de oxidação do enxofre (−2 no sulfeto, 0 no enxofre elementar, +6 no sulfato) e a contagem de 2 + 6 elétrons (§5); a Figura 6 do artigo marca "2e⁻" e "6e⁻".
- Enxofre elementar como pó amarelo vendido em farmácias (§5).
- Dióxido de manganês como mineral escuro, insolúvel, de forma natural mais conhecida a pirolusita, e como material que recebe elétrons nas pilhas alcalinas (§6); Mn(IV) para Mn(II) com dois elétrons (§6).
- Respiração aeróbia e aceptores alternativos (nitrato, sulfato, óxidos de ferro e de manganês) e a imagem de micróbios que "respiram rochas" (§4).
- Lagos de soda (alcalinos, ricos em carbonato e bicarbonato de sódio, em geral em bacias fechadas) e o lago Magadi, no Quênia, como exemplo (§10); a menção à edição de 16 de dezembro foi conferida na matéria publicada naquela data.
- M9 como receita padrão de meio mínimo em microbiologia (§12); controle abiótico comparado a grupo placebo (§12).
- Definição de milimolar e etimologia de quimiolitoautotrófico (§13).
- Energia livre de Gibbs e o sentido do sinal negativo; força iônica (§14).
- Desvio-padrão, teste t de Welch e valor p (§15, §20).
- Princípio da espectroscopia Raman (§19), do microscópio eletrônico de varredura e da EDS (§26); SYTO9 como corante fluorescente que marca células (§26).
- Metagenômica, sequenciamento Nanopore e índice de Shannon (§27); diferença entre abundância relativa de sequências e proporção de células (§28); Kraken2 e GTDB-Tk (§29, §34); ANI e dDDH e seus limiares (§34; os limiares de 95% e 70% também estão na p. 7).
- Sistema sox e uso das enzimas Dsr por bactérias redutoras de sulfato (§35).
- Geobacter sulfurreducens como modelo clássico de micróbio eletroativo; citocromos com heme de ferro; periplasma (§36).
- Via de Wood-Ljungdahl juntando duas moléculas de CO₂ em acetil-CoA (§37).
- Definição de cepa-tipo e nome da coleção DSMZ em português (§38).
- D. alkaliphilus como espécie de referência do gênero (§25): a referência 42 do artigo descreve "Desulfurivibrio alkaliphilus gen. nov. sp. nov." (gênero e espécie descritos juntos, o que faz dela a espécie-tipo); busca confirmou a cepa-tipo AHT2, de lagos alcalinos de Wadi al Natrun, no Egito.
- Menaquinonas (§42), transcriptômica (§45), NCBI (§45) e PNAS como revista da Academia Nacional de Ciências dos Estados Unidos (§7).
- Basalto no assoalho oceânico, nos mares da Lua e em boa parte da crosta marciana; papel de um análogo planetário (§46).
- Bactérias-cabo conduzindo elétrons do sulfeto por centímetros até o oxigênio (§32), conferido na edição de 16 de dezembro; lago Ashenge, na Etiópia, alcalino e sobre basalto (§46), conferido na edição de 21 de dezembro.
- Pó de MnO₂ "grande demais para entrar na célula" (§6): o pó usado tem de 60 a 230 mesh (p. 16), isto é, grãos de cerca de 60 a 250 micrômetros, contra células de poucos micrômetros.

Confiança média (inferência narrativa plausível, mantida com redação cuidadosa):

- "No sedimento aonde o oxigênio não chega" (§1): o artigo usa sedimento de subsuperfície e cultiva sem oxigênio, mas não mede o oxigênio do lago.
- "A água encheu a cavidade, os sais se concentraram" (§47): formação do lago não descrita no artigo; coerente com a descrição de lago de soda em cratera.
- "Numa espécie de fermentação inorgânica" (§25): analogia corrente para o desproporcionamento.
- "No planalto do Decã, no oeste da Índia" (§1): o artigo dá Maharashtra e os Traps do Decã; a localização regional é geografia de referência.

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: a idade dos Traps do Decã (cerca de 66 milhões de anos, §11) e a origem da cepa-tipo AHT2 em Wadi al Natrun (usada só nesta verificação). Ambas são consolidadas, mas não foram lidas nas fontes primárias.
2. Valores lidos em gráficos, apresentados na matéria como leitura da reportagem: picos Raman perto de 153, 219 e 473 cm⁻¹ (§19); barras do experimento C4, de uns 0,41 contra 0,06 mM por dia (sulfeto) e 0,80 contra 0,08 (manganês) (§22). Os "cerca de sete e dez vezes" (§22 e legenda fig01) estão só no resumo gráfico ("~7X" e "~10X"), não no texto. Na legenda fig02, o patamar de sulfato dos controles (cerca de 0,15 a 0,2 mM) também é leitura de gráfico e não foi escrito na legenda com número.
3. Inconsistências da fonte (registradas, não resolvidas): (a) o resumo gráfico chama o ambiente de "Hypersaline–alkaline" e o resumo, de "highly saline-alkaline", mas o texto dá ao Lonar salinidade de 5 a 24 g/L, abaixo da do mar, e o meio tinha 20 g/L de NaCl; a matéria aponta a diferença (§11) e não usa "hipersalino"; (b) Tabela S3: o N50 do MAG6 (2.965.835) é maior que o tamanho do genoma (2,955835 Mb), o que é impossível, provável erro de digitação; o GC do MAG6 é 62% na tabela e 61,79% no texto (arredondamento); (c) a Tabela S4 e a legenda da Figura 4A falam em genomas com contaminação "<0.5%", mas o MAG4 tem 0,51%, e a Tabela S4 diz "related to Figure 6" embora trate da Figura 4A; (d) a plataforma Galaxy aparece como "usegalaxy.eu" nos métodos e "usegalaxy.org" na tabela de recursos; (e) na Figura S3, "**" significa P < 0,05, e no artigo, p < 0,01; (f) no C3, o Mn²⁺ fica em 3,71 ± 0,73 mM no 9º dia e em 3,49 ± 1,26 mM no 30º (dentro do erro); (g) na Figura 5, a legenda dá barras de escala de 2 µm para as micrografias E e F, mas os rótulos impressos nas imagens marcam 5 µm; (h) o resumo diz que a cepa-tipo "confirmed these observations", e o corpo do artigo é mais cauteloso (primeiro teste sem sulfato); a matéria registra a diferença (§41); (i) a classificação das leituras aponta D. alkaliphilus, e a do genoma montado, uma espécie desconhecida mais próxima de D. modestus; a matéria explica (§29 e §34). Nenhuma muda a conclusão.
4. Observações da checagem, não declaradas pelos autores: (a) o meio é descrito com bicarbonato (20 mM) como "única fonte de carbono", mas o M9 modificado também leva 4,3 g/L de carbonato de sódio (cerca de 40 mM, valor que o próprio artigo cita na p. 19), de modo que o carbono inorgânico disponível era maior que 20 mM; a matéria mantém a formulação dos autores (§13); (b) a concentração de MnO₂ do experimento C4 não é dita explicitamente (pela regra "unless otherwise stated", seria 10 mM, compatível com os 9,66 mM de Mn²⁺ medidos); (c) parte do Mn²⁺ do C4 pode ter vindo do inóculo, pré-cultivado com 2,5 mM de MnO₂ totalmente reduzido (p. 18); a matéria usa a formulação "compatível" dos autores (§24); (d) o cálculo de energia livre usa 25 °C, e os cultivos foram a 30 °C (dito na matéria, §14).
5. Estágio de publicação: artigo publicado, com revisão por pares; recebido em 14/12/2025, revisado em 31/07/2026, aceito em 18/11/2026 (p. 13), on-line em 8/12/2026 e na edição de 22/12/2026 (PubMed e rodapé do PDF). Estágio definitivo; só uma eventual errata mudaria algo.
6. Licença e direitos das figuras: CC BY-NC-ND 4.0. As sete figuras entram inteiras, sem separar painéis nem retocar, com crédito e licença; as legendas são texto próprio. Uso comercial (por exemplo, em produto pago ou monetizado) depende de autorização dos detentores; convém o editor confirmar se o uso no site se enquadra como não comercial.
7. Inferências da redação que o editor pode querer revisar: a ligação causal "Como o Desulfurivibrio do Lonar não foi isolado, a equipe testou o gênero com um parente de coleção" (§38), montada a partir da limitação declarada (p. 12) e do objetivo do teste (p. 10 e p. 19); "as maiores marcas obtidas com a comunidade do lago" (§21), comparação feita pela reportagem com os números de C1 a C3; "as amostras do quarto ciclo" na microscopia (§26), inferido de as micrografias estarem na figura do C4; "o que em tese fecha um ciclo" (§44); "réplicas pequenas, de um a cinco frascos" (§43), apresentada como observação da reportagem; o título usa o presente ("oxidam") para um resultado de laboratório, esclarecido na linha fina e no texto.
8. Endereços: nenhum endereço novo foi aberto nesta checagem além da busca na web; astrobiology.com não foi aberto (restrição desta produção; o post já estava baixado). A disponibilidade pública do BioProject PRJNA1367075 e das BioSamples SAMN53840828 a SAMN53840838 no NCBI não foi conferida.
9. Versão conferida: PDF da revista (versão final, igual à do PubMed Central, versão 1), 20 páginas, e material suplementar de 21 páginas, ambos baixados em 24 de dezembro de 2026.
10. Postagem curta perto do teto: contando tudo o que vai ser colado (corpo, intertítulo, linha da revista e “Saiba mais”), são 846 palavras, para um limite de 850. Qualquer acréscimo do editor precisa ser compensado com um corte; o parágrafo do lago (o terceiro) já está no máximo de 60 palavras.

## 5. Contas refeitas

- Enxofre em 2,5 mM de sulfeto (§13): 2,5 mmol/L × 32,06 mg/mmol = 80,2 mg/L, "uns 80 miligramas por litro". Confere.
- Massa de 10 mM de MnO₂ (§13): 10 mmol/L × 86,94 mg/mmol = 869 mg/L, "menos de 1 grama do pó por litro". Confere.
- Bicarbonato do C4 (§21): 15 g/L ÷ 84,01 g/mol = 0,1786 mol/L = 178,6 mM, os 179 mM do artigo; 179 ÷ 20 = 8,95, "perto de nove vezes a dose anterior". Confere.
- C1 contra AC1 (§15): 2,64 ÷ 0,55 = 4,8, "quase cinco vezes menos". Confere.
- C2 contra AC2 (§16): 0,79 ÷ 0,13 = 6,1, "cerca de seis vezes mais depressa". Confere.
- Carbono orgânico total do C3 (§20): 0,43 ÷ 0,08 = 5,4, "mais de cinco vezes". Confere.
- Estequiometria do C4 (§24): 1,86 mM de sulfato × 3 MnO₂ por sulfato (6 elétrons ÷ 2 elétrons por manganês) = 5,58 mM de Mn²⁺. Confere com o artigo (p. 5).
- Controle AC4 (§24): 0,55 ÷ 0,69 = 0,80, "proporção próxima de um para um" (formulação dos autores). Confere.
- Barras do C4, leitura de gráfico (§22): 0,41 ÷ 0,06 = 6,8, perto de 7; 0,80 ÷ 0,08 = 10. Compatível com "~7X" e "~10X" do resumo gráfico.
- Segundo teste com D. alkaliphilus (§40): 0,6 ÷ 0,04 = 15, "cerca de 15 vezes" para o manganês; 0,34 ÷ 0,1 = 3,4, "cerca de 3,4 vezes" para o sulfeto (conta acrescentada). Confere.
- Elétrons do enxofre (§5): de −2 a 0, 2 elétrons; de 0 a +6, 6 elétrons; total de 8. Manganês de +4 a +2, 2 elétrons. Confere.
- Temperatura do cálculo (§14): 298 K − 273,15 = 24,85 °C, "25 °C". Confere.
- Idade do lago (§47): cerca de 52 mil anos = 5,2 dezenas de milênios, "dezenas de milênios". Confere.
- Salinidade (§11): 5 a 24 g/L no Lonar contra cerca de 35 g/kg no mar (densidade perto de 1 kg/L, comparação válida em ordem de grandeza), "salgado, mas menos que o mar". Confere.
- Grãos de MnO₂ (§6): 60 mesh ≈ 250 µm e 230 mesh ≈ 63 µm, dezenas a centenas de vezes maiores que células de poucos micrômetros. Confere.

## 6. Figuras

- fig01, resumo gráfico (p. 1). Legenda conferida com a imagem: sedimento, frasco com 20 g/L de NaCl e pH 9,5, barras biótico (azul e vermelho) contra abiótico (cinza) com "~7X" e "~10X" atribuídos ao resumo gráfico, Desulfurivibrio como grupo dominante e o teste com D. alkaliphilus. Acrescentado o bloco do genoma montado com potencial de transferência extracelular de elétrons. A legenda não repete o termo "hipersalino" da imagem, de propósito. Marcador depois do §3, o parágrafo que resume o estudo e anuncia o esquema. Posição correta.
- fig02, Figura 1 (p. 4). Três correções (itens 2, 3 e 4): tempo de queda do sulfeto no C1, natureza da segunda caixa do painel I e descrição da linha de sulfato nos controles. Cores, escalas e painéis conferidos. Marcador depois do §20, que fecha a descrição dos ciclos C1 a C3, dos controles, do Raman e do teste estatístico. Posição correta.
- fig03, Figura 2 (p. 6). Legenda confere com a imagem: no C4 o sulfeto zera no 6º dia, o enxofre elementar sobe e cai, sulfato e Mn²⁺ sobem até o 12º dia; controles abiótico, sem MnO₂ e sem sulfeto; barras de taxa; micrografias com crescimento parecido com biofilme e grãos soltos no controle; gráfico de elementos (Mn, Cl, P, Na, O, C). Sem correção. Marcador depois do §26, que fecha o bloco do C4, dos controles e da microscopia. Posição correta.
- fig04, Figura 3 (p. 8). Legenda confere (Desulfurivibrio com 22,66%, arredondado para "cerca de 23%"; Halomonas, Desulfurispirillum e Geoalkalibacter; Kraken2 apontando D. alkaliphilus, depois revisto pelo genoma). Corrigido o item 14 (limiares do grupo "outros"). Marcador depois do §29, que fecha a composição da comunidade. Posição correta.
- fig05, Figura 4 (p. 9). Legenda confere: grade de presença e ausência de genes nos quatro genomas mais completos (MAG1, MAG4, MAG6 e MAG11; o seguinte, MAG10, tem 99,27%), com o MAG6 reunindo todos; diagrama circular do MAG6 (anel lilás) com quatro espécies de Desulfurivibrio. Sem correção. Marcador depois do §37, que fecha o bloco dos genes. Posição correta.
- fig06, Figura 5 (p. 11). Legenda confere com o segundo teste, com a cultura pura aclimatada: sulfeto cai, enxofre elementar sobe até o 6º dia e some, sulfato e Mn²⁺ sobem; controle sem sulfato; barras; células curvas sobre grãos de manganês. Sem correção (a divergência das barras de escala vai à pendência 3g). Marcador depois do §41, que fecha os testes com D. alkaliphilus. Posição correta.
- fig07, Figura 6 (p. 12). Legenda confere: três equações (conferidas em massa e carga), caminho biológico com 2 e 6 elétrons, cadeia qmoABC/imcH/PMHCs/OMCs até o MnO₂, arco do desproporcionamento e reação química à parte. Sem correção. Marcador depois do §42, que descreve o modelo. Posição correta.
- Créditos: os sete trazem "Crédito: Singh, Chaudhary & Patil (2026), iScience · CC BY-NC-ND 4.0", com autores, ano, veículo e licença; nenhuma legenda cita outra figura pelo número do artigo.

## 7. Rodadas finais

- Numeração e contagens. Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (6.000 palavras, 47 parágrafos, 7 figuras). A revisão de texto veio depois e não criou nem eliminou parágrafos, nem mudou a posição dos marcadores de figura; por isso os §N continuam apontando para os mesmos parágrafos da versão final. Só a contagem de palavras mudou (6.094).
- O que a revisão de texto mudou. Alterou 42 dos 47 parágrafos; ficaram intactos §6, §17, §19, §32 e §39. Quase tudo é estilo: troca de verbos de atribuição (“escrevem os autores” por “registram os pesquisadores”, “o trio”, “a equipe”), divisão de frases longas (§4, §8, §13, §14, §20, §35, §37, §41), inversão de ordem (§5, §46), pontes novas (“A diferença também se via nos grãos”, §26) e a expansão das siglas MAG (§33) e DSR (§35). Fora da matéria, a revisão reescreveu a linha fina de editorial.json (“a oxidação foi bem mais rápida que sem micróbios e chegou ao sulfato; o DNA aponta uma provável espécie nova”) e a redação de três legendas de figuras.json (fig01, fig02 e fig04), e a estimativa de palavras foi regravada em 6.094.
- Conferência dessas frases contra a fonte. Cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi relido no PDF:
  - §8: “a partir de pH 7, o produto que predomina é o enxofre elementar” (“under alkaline conditions (pH ≥ 7), the reaction primarily yields S0”, p. 3). Confere.
  - §16: semente do C2 “na proporção de 10% do volume” (10% v/v, p. 18); aceleração atribuída à troca de inóculo (p. 3). Confere.
  - §18: “sulfato não apareceu em momento algum” no AC3 (“No sulfate production was observed in AC3”, p. 5). Confere.
  - §21: “concluíram os pesquisadores” sobre o efeito do carbono inorgânico. O verbo ficou mais firme que o “segundo os autores” anterior, mas o original sustenta (“These results further confirm that increasing inorganic carbon availability alleviated carbon limitation”, p. 5). “Quase nove vezes” (179 ÷ 20 = 8,95). Confere.
  - §22: “C2 e C3, que chegaram perto de 0,8 mM por dia” (0,79 e 0,80, p. 3 e p. 4). Confere.
  - §23: “explicam os cientistas, pode vir” mantém o condicional de “could be attributed” (p. 5). Confere.
  - §24: conta de elétrons reescrita (“libera seis elétrons, que exigem três unidades de MnO₂”), mesma proporção de 1 para 3 do original; “aproximadamente 5,58”, “por volta de 0,69” e “perto de 0,55” traduzem o “∼” do artigo (p. 5). Confere.
  - §25: “do gênero que, como se verá adiante, dominou os frascos” (antes, “que dominaria os frascos”). O artigo remete aqui à seção “The Desulfurivibrio genus dominated the mixed microbial culture” (p. 5 e p. 7); a mudança só torna explícita a antecipação. Mantido.
  - §27: “pouco mais de 1,9 milhão de leituras” e “quase 4,1 milhões” (1.907.358 e 4.076.963, Tabela S1, SI p. 10). Confere.
  - §30: “devem ter crescido em sintrofia” (“most likely grew”, p. 7). Confere.
  - §31: “foi isolada como redutora de enxofre, com acetato como fonte de carbono” (“isolated for sulfur … reducing metabolism with acetate as the carbon source”, p. 7) e “revelou que ela é capaz de oxidar sulfeto quando há nitrato”. Confere; a redação nova é mais fiel que a anterior (“isolada por reduzir enxofre usando acetato”).
  - §34: “O MAG6 e a D. modestus têm, respectivamente, 2.698 e 2.734 agrupamentos de genes, com 61,79% e 61,67%”, na ordem do original (“the two genomes have 2,698 and 2,734 gene clusters, with GC contents of 61.79% and 61.67%, respectively”, p. 7, com o MAG6 citado primeiro). Confere.
  - §35: DSR como sigla da sulfito redutase dissimilatória (“dissimilatory sulfite reductases”, p. 7). Confere.
  - §37: “o grupo enxerga um papel ainda hipotético do MAG6 no ciclo do nitrogênio” (“suggesting the putative role”, p. 10). Confere.
  - §38: “uns 179 mM” e “ritmos superiores aos do controle” (p. 10 e p. 19). Confere.
  - §40: “a reportagem calcula que a cultura aclimatada oxidou o sulfeto 3,4 vezes e reduziu o mineral 15 vezes mais depressa”. A revisão tirou o “cerca de” e especificou a cultura aclimatada. As taxas de 0,1 e 0,04 mM por dia são as do controle da Figura 5B, o “corresponding abiotic control” do segundo teste, feito com a cultura pura aclimatada (p. 10 e legenda na p. 11); as razões (0,34 ÷ 0,1 e 0,6 ÷ 0,04) são entre médias, e o “comparando as médias” avisa isso. Confere.
  - §44: “abaixo dos 5 centímetros de profundidade” (antes, “abaixo de uns 5 centímetros”); o original dá “suboxic zone (>5 cm)” (p. 2). Confere.
  - §46: na nova ordem, as ressalvas (“semelhança de rocha não implica vida”, “o estudo do Lonar não fala em vida fora da Terra”) continuam no parágrafo. Confere.
  - §47: “uns 52 mil anos … pela idade que o estudo atribui ao lago”; “já tem genoma montado e nome de gênero, e pertence, provavelmente, a uma espécie ainda sem descrição”. Confere.
  - Demais parágrafos alterados (§1–§5, §7, §9–§15, §20, §26, §28, §29, §33, §36, §41–§43, §45): só estilo; números, citações e graus de certeza iguais aos da versão conferida.
  - editorial.json, linha fina: a nova redação não volta a comparar velocidade de produção de sulfato (item 1 da seção 2). Confere. figuras.json: na fig01, o “sete e dez vezes” continua atribuído ao resumo gráfico; fig02 e fig04 mudaram só a redação. Confere.
  - Resultado: nenhuma frase da revisão mudou de sentido; nenhuma correção na matéria nesta rodada.
- Auditoria da postagem e do kit (o que foi corrigido):
  1. post-blog.md, terceiro parágrafo. A idade do lago estava sem atribuição (“O lago Lonar tem cerca de 52 mil anos…”). Ficou: “O Lonar tem cerca de 52 mil anos, segundo o artigo, e é um lago de soda…”; e “Para os autores, a cratera, uma de só cinco conhecidas na Terra abertas em basalto, rocha vulcânica escura, serve de análogo de Marte” (p. 2). O parágrafo continua com 60 palavras.
  2. post-blog.md, oitavo parágrafo. “ritmo seis vezes maior” → “ritmo cerca de seis vezes maior” (conta da reportagem, 0,79 ÷ 0,13 = 6,1). “Só nos frascos com vida surgiu sulfato” → “Em todas as rodadas, só nos frascos com vida surgiu sulfato”: a frase vinha colada aos dados da segunda rodada, cujos controles não mediram enxofre elementar; a ausência de sulfato sem micróbios vale para todos os ciclos (p. 3 a p. 5).
  3. post-blog.md, 12º parágrafo. “os genes para ligar as duas reações” → “os genes que poderiam ligar” (“all the genes that could link”, p. 7).
  4. post-blog.md, 16º parágrafo. “comparar a comunidade com a de outros ambientes salgados e alcalinos” → “comparar micróbios de outros ambientes salgados e alcalinos” (“comparative studies of microbes from other haloalkaline environments”, p. 12), como na correção 11 da seção 2.
  5. kit.json, seo.titulo: aspas retas → curvas (“respiram”).
  6. kit.json, meta_texto.manchete: acrescentado “EM LABORATÓRIO”; a manchete apresentava como comportamento geral um resultado obtido em frascos.
  7. kit.json, seo.contagem_palavras: 824 → 828, número do validador depois das correções.
  8. fonte.json: aspas retas → curvas em titulo_astrobiology_nota, autores_detalhe e conflito_de_interesses, e apóstrofo curvo em “Prime Minister’s”.
  - Conferido sem correção: os números da postagem (0,07 mM em três dias; 0,79 contra 0,13 mM por dia; 0,40 e 0,80 mM por dia do C4, com o “sete e dez vezes” atribuído ao resumo gráfico; quase nove vezes mais bicarbonato; 18,82%, 12,63% e 22,66% das sequências; 11 genomas; 91,06% contra a régua de 95%; 2,19 mM de sulfato em 12 dias; 52 mil anos; 5 a 24 g/L; 20 g/L; pH 9,5; 30 °C; 2,5 e 10 mM), os nomes, as datas (on-line em 8 de dezembro; edição de 22 de dezembro), o estágio (revisado por pares), as duas citações (fiéis a “genomic predictions alone do not confirm functional activity” e “best viewed as a combination of abiotic and biotic reactions”, p. 9 e p. 5), o lide com “segundo um novo estudo”, a linha da revista, o “Saiba mais” com o mesmo endereço de url_principal em fonte.json, a palavra-chave e as quatro secundárias presentes no corpo, o título SEO, os alternativos, a linha fina, a meta-descrição, os três parágrafos e a chamada do meta-texto e o briefing (cenas e posições coerentes com os marcadores, antes dos parágrafos 1, 8 e 13).
- Metadados. tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas: 30 itens, em maiúsculas, sem repetição. estimativa_palavras (6.094) e seo.contagem_palavras e contagem_paragrafos (828 e 17) iguais aos números do validador. veiculo_curto (“iScience”) e licenca_curta (“CC BY-NC-ND 4.0”) presentes e publicáveis. Os sete créditos trazem autores, ano, revista e licença; nenhuma legenda própria cita figura pelo número do artigo. Nenhum caminho de máquina, e-mail ou anotação de trabalho nos arquivos da pasta (busca feita em todos os .md e .json).
- Alterado por último e sem nova conferência. As quatro frases da postagem, a manchete e o título SEO do kit e as aspas de fonte.json foram mudados nesta rodada e conferidos contra o artigo no ato; não passaram por outra revisão de estilo. Nenhum outro arquivo mudou depois da checagem, além do que a revisão de texto já tinha mudado e que foi conferido acima.
- Estado final: reportagem com 6.094 palavras, 47 parágrafos e 7 figuras; corpo da postagem com 828 palavras e 17 parágrafos; total da postagem contando tudo o que vai ser colado, 846 palavras (corpo 828, intertítulo 5 com a marca “##”, linha da revista 10, “Saiba mais” 3), dentro do teto de 850; validadores: fonte, figuras, matéria, editorial, kit e postagem APROVADOS, com 0 erro e 0 aviso.
