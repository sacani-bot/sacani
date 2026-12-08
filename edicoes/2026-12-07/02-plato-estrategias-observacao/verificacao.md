# VERIFICAÇÃO — matéria 02 (estratégias de observação do PLATO) · edição de 7 de dezembro de 2026

Checagem feita em 8 de dezembro de 2026 contra o PDF integral do preprint arXiv:2610.13686v1 (19 páginas, tabelas e figuras conferidas na imagem da página), a página do registro no arXiv e o post do Astrobiology.com de 7 de dezembro de 2026; "p. N" é o número da página do PDF, de 1 a 19 (o cabeçalho impresso "MNRAS 000, 1–15" é campo de modelo). Os parágrafos (§) são contados na versão final da matéria, sem os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 290 afirmações (números, unidades, incertezas, datas, nomes, instituições, instrumentos, relações de causa, 16 citações diretas) conferidas uma a uma.
- figuras.json: 19 legendas, 19 textos alternativos e 19 créditos, cerca de 95 afirmações, cada legenda comparada com a legenda original e com a imagem.
- editorial.json: cerca de 20 afirmações (título, linha fina, chamada, fontes, contagem de páginas e figuras).
- fonte.json: cerca de 25 afirmações (14 autores na ordem do PDF, 8 afiliações, DOI, identificador, estágio, licença, número de páginas e de figuras).
- Total aproximado: 430 afirmações.
- Saldo: 15 erros ou imprecisões corrigidos (9 no texto, 6 nas legendas), 6 suavizações, 10 acréscimos de completude, 1 contexto externo acrescentado, 1 metadado atualizado. Nenhum número da Tabela 1 (p. 5) ou da Tabela 2 (p. 7) estava errado; nenhuma citação direta estava infiel. Nenhuma correção em fonte.json.
- Validadores, depois das correções: materia APROVADO (5.945 palavras, 47 parágrafos, 19 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO (19 figuras); fonte APROVADO. estimativa_palavras regravado em editorial.json com 5945.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §37 (balanço das estratégias). Estava: "Indo para o norte, o total sobe, mas a sensibilidade a esses análogos continua baixa, porque "a maioria dos planetas pequenos e de período longo na área comum já foi encontrada pela Kepler [...]"". Ficou: "Indo para o norte, o total sobe, mas a sensibilidade e o rendimento para esses análogos e para planetas acima de 1.000 dias continuariam baixos. Nem a soma com a Kepler renderia muitos sistemas novos, porque a área comum é pequena e "a maioria [...]"". Motivo: relação de causa trocada. No artigo, o fato de a Kepler já ter achado esses planetas explica por que a combinação Kepler + PLATO renderia poucos sistemas novos, não por que a sensibilidade continuaria baixa; faltava também o limite de 1.000 dias (p. 10).
2. §42 (atividade estelar). Estava: "Manchas e fáculas causam variações de 100 partes por milhão a 0,5% em estrelas maduras e até 10% nas jovens". Ficou: "As manchas, em particular, causam variações de 100 partes por milhão a 0,5% em estrelas maduras e até 10% nas jovens". Motivo: o artigo dá esses números para as manchas ("Star spots in particular"), não para fáculas (p. 12).
3. §8 (TESS). Estava: "Até agosto de 2026, segundo o arquivo da NASA, o TESS havia confirmado 929 planetas e acompanhava 5.394 candidatos. No campo sul do PLATO, a maioria das estrelas foi vista em 4 a 10 setores, e as da zona contínua, em 40 a 46, mais de três anos de dados segundo cálculo da reportagem." Ficou: "Em 21 de agosto de 2026, nos arquivos da NASA consultados pelos autores, o TESS somava 929 planetas confirmados e 5.394 candidatos em acompanhamento. No campo sul do PLATO, pela leitura do histograma do artigo, a maioria das estrelas foi vista em cerca de 4 a 10 setores, e as da zona contínua, em cerca de 40 a 46, três anos ou mais de dados, pela conta da reportagem." Motivo: as faixas de setores não estão no texto, são leitura da Figura A1 (p. 15) e passam a ser apresentadas assim; a confirmação de planetas não é feita pelo satélite, e os números vêm de dois arquivos (NASA Exoplanet Archive e ExoFOP), com data de consulta (p. 2).
4. §32 (TESS contra PLATO). Estava: "sobretudo para planetas de uma a três vezes o tamanho da Terra, conforme o período". Ficou: "sobretudo, pela leitura dos gráficos, para planetas de menos de uma a cerca de três vezes o tamanho da Terra, conforme o período". Motivo: na Figura C1 a faixa roxa começa abaixo de 1 raio terrestre nos períodos curtos (perto de 0,5 a 1 nas anãs G, K e M) e sobe até cerca de 3 nos longos; valor lido em gráfico, não escrito no texto (p. 16).
5. §9. Estava: "Kepler e TESS revelaram, de quebra, tipos de planeta ausentes do Sistema Solar". Ficou: "A Kepler, com reforço do TESS, revelou de quebra tipos de planeta ausentes do Sistema Solar". Motivo: o artigo atribui a descoberta à Kepler, "further supported by the TESS mission" (p. 1).
6. §15 (software). Estava: "e compara a razão sinal-ruído de cada trânsito com o ruído da curva de luz". Ficou: "e mede a razão sinal-ruído dos trânsitos, comparando a profundidade de cada um com o ruído da curva de luz". Motivo: comparar uma razão sinal-ruído com o ruído não faz sentido físico; a ferramenta compara a profundidade do trânsito com o ruído da curva de luz (p. 4).
7. §14 (tipos espectrais). Estava: "as G, como o Sol, ficam perto de 5.800 kelvin". Ficou: "as G incluem o Sol, que tem cerca de 5.800 kelvin na superfície". Motivo: o tipo G abrange uma faixa de temperaturas (de cerca de 5.300 a 6.000 K); 5.800 K vale para o Sol (5.772 K), não para a classe inteira (contexto externo; o artigo só remete aos limites de Pecaut & Mamajek, p. 4).
8. §13 (amostra do norte). Estava: "e as estrelas com dados da Kepler aparecem como uma faixa estreita". Ficou: "e as estrelas com dados da Kepler aparecem como barras baixas, no pé dos histogramas". Motivo: na Figura 2 as barras verdes se espalham pelas mesmas magnitudes das outras amostras; o que as distingue é a altura pequena, não a largura (p. 5).
9. §29 (comparação norte e sul). Estava: "comparação justa, segundo os autores, porque os catálogos têm tamanhos parecidos". Ficou: "comparação possível, segundo os autores, porque o catálogo do norte é só um pouco menor que o do sul". Motivo: o artigo diz que a amostra do LOPN1 "is slightly smaller than the sample of LOPS2 but similar enough to compare" (p. 7).
10. figuras.json, fig02. Estava: "Em roxo, o total observado pelo PLATO no campo sul". Ficou: "Em roxo, o total da amostra que o PLATO vai observar no campo sul". Motivo: a missão não foi lançada; nada foi observado ainda (p. 1, p. 5).
11. figuras.json, fig05. Estava: "com mais tempo, as colunas de períodos longos e as linhas de planetas pequenos deixam de ficar zeradas". Ficou: "com mais tempo, as duas colunas de períodos mais longos deixam de ficar zeradas, e as linhas de planetas pequenos ganham contagens em períodos maiores". Motivo: na grade de 2 anos as linhas de planetas pequenos já têm contagens em períodos curtos; o que estava zerado eram as duas últimas colunas (p. 9).
12. figuras.json, fig13. Estava: "planetas pequenos, de cerca de um a três raios terrestres conforme o período". Ficou: "planetas pequenos, de menos de um a cerca de três raios terrestres conforme o período". Motivo: mesma leitura do item 4 (p. 16).
13. figuras.json, fig04. Estava: "Amarelo indica detecção quase certa". Ficou: "Amarelo indica sensibilidade de 80% a 100%, ou seja, detecção muito provável". Motivo: a faixa amarela da barra de cores vai de 0,8 a 1,0 (p. 8).
14. figuras.json, fig07. Estava: "Como a área da Kepler cobre só uma fração do campo norte, o total fica praticamente igual ao de dois anos no sul." Ficou: "Como a área da Kepler cobre só uma fração do campo norte, o ganho é pequeno, e o total, de 7.717 planetas, fica praticamente igual aos 7.766 de dois anos no sul." Motivo: o total parecido decorre de catálogos de tamanho parecido; a pequena área da Kepler explica o ganho pequeno; números da Tabela 2 (p. 7).
15. figuras.json, fig11. Estava: "foi vista em 4 a 10 setores" e "soma de 40 a 46 setores". Ficou: "foi vista em cerca de 4 a 10 setores" e "soma cerca de 40 a 46 setores". Motivo: leitura aproximada do histograma (p. 15).

### Suavização

1. §2. Estava: "mas ficar no sul por quatro ou até oito anos rende muito mais planetas pequenos e de órbita longa, a classe dos eventuais gêmeos da Terra." Ficou: "mas ficar no sul por quatro anos rende mais planetas pequenos e de órbita longa, a classe dos eventuais gêmeos da Terra, e estender a permanência a oito anos amplia muito essa vantagem." Motivo: contra dois anos no sul mais dois no norte, quatro anos no sul dão vantagem modesta (1.897 contra 1.852 planetas menores que a Terra, dentro das incertezas; 1.007 contra 891 com período acima de 100 dias, pela soma da reportagem); "muito mais" só vale para oito anos (p. 7).
2. §6. Estava: "Ela encontrou o primeiro planeta rochoso fora do Sistema Solar." Ficou: "Segundo o artigo, ela encontrou o primeiro planeta rochoso fora do Sistema Solar, [...]". Motivo: afirmação absoluta do artigo, discutível porque os planetas do pulsar PSR B1257+12 (1992) são anteriores, embora sem composição medida; passa a ser atribuída (p. 1).
3. §23. Estava: "A conta inclui anãs vermelhas". Ficou: "A conta vale para o catálogo inteiro, que tem também anãs vermelhas". Motivo: o artigo não diz explicitamente que a coluna da zona habitável inclui anãs M; diz que os rendimentos usam o catálogo inteiro, que tem anãs M (P4), com taxas próprias para elas (p. 3, p. 6, p. 7).
4. §25. Estava: "a missão acharia muito mais planetas pequenos e de período longo". Ficou: "as previsões indicam muito mais planetas pequenos e de período longo". Motivo: o artigo fala em rendimentos previstos ("the yields predict"), não em descobertas (p. 7).
5. §45 (decaimento orbital). Estava: "Uma detecção robusta exige trânsitos espalhados por duas décadas ou mais". Ficou: "Uma detecção robusta ganha muito com trânsitos espalhados por duas décadas ou mais". Motivo: o artigo diz "significantly benefits from", não "requires" (p. 13).
6. §47 (fecho). Estava: "é o caminho que as simulações apontam para flagrar". Ficou: "é o caminho que as simulações apontam para ter a chance de flagrar". Motivo: oito anos "opens the possibility" de detectar uma Terra com período da Terra; é sensibilidade, não promessa de achado (p. 7).

### Completude

1. §6. Acrescentado: "mas confirmou por conta própria um número limitado de planetas". Fonte: CoRoT "independently confirmed a limited number of planets" (p. 1).
2. §10. Acrescentado: "Estudos anteriores já haviam estimado o rendimento de dois anos no sul mais dois no norte e de três no sul mais um no norte." Fonte: Matuszewski et al. (2023), Cabrera et al. (2026) e Heller et al. (2022), citados na introdução (p. 2).
3. §13. Acrescentado: "entram também todas as estrelas do P2 e as anãs M do P4 mais brilhantes que a magnitude 9 no infravermelho próximo". Fonte: critério da amostra equivalente do norte (H < 9 no 2MASS) (p. 4).
4. §17. Acrescentado: "a das imagens completas desde a segunda extensão da missão, depois de 30 minutos na fase primária e 10 minutos na primeira extensão". Fonte: histórico de cadências das imagens completas do TESS (p. 2).
5. §34. Acrescentado: "Para alinhar as séries das duas missões, a equipe supôs, como premissa da simulação, que o PLATO seria lançado em 1º de janeiro de 2027." Fonte: p. 6. Apresentado como premissa técnica, não como data prevista.
6. §31. Acrescentado: "Pela mesma conta, as diferenças nos planetas menores que a Terra e nos da zona habitável ficam dentro das margens de incerteza; a das órbitas longas, não." Fonte: incertezas da Tabela 2 (p. 7); conta da reportagem na seção 5. O parágrafo original (então com 165 palavras) foi dividido em dois (§30 e §31).
7. §40 (acompanhamento em solo). Estava: "No norte, haveria o HARPS-N e o HARPS3, em La Palma, mas sem o mesmo apoio de observações contínuas do PLATO." Ficou: "Indo para o norte, mais sistemas poderão ser acompanhados por espectrógrafos desse hemisfério, como o HARPS-N e o HARPS3, em La Palma, mas com apoio limitado de observações contínuas do PLATO." Fonte: "more overall systems could be monitored by RV instruments [...] However, support from continuous PLATO observations would be limited" (p. 11).
8. §41. Acrescentados: o sinal das oscilações "diminui bastante quando os dados são agrupados em intervalos de mais de 15 minutos" e "Erupções e supererupções elevam o brilho por minutos a horas, mas são raras em anãs F, G e K com mais de 1 bilhão de anos e não devem atrapalhar a detecção de trânsitos em nível de população, segundo o artigo." Fonte: p. 12. O parágrafo de atividade estelar foi dividido em dois (§41 e §42).
9. §42. Acrescentado: "Manchas, fáculas e outras regiões magneticamente ativas da superfície fazem o brilho variar na escala do período de rotação da estrela, de dias a meses." Fonte: p. 12.
10. §44. Acrescentados o efeito das conjunções ("chopping"): "Outro caminho é o efeito das conjunções entre planetas vizinhos fora de ressonância, sinal menor, mas visível com poucos trânsitos e ideal para órbitas longas" e "O sinal seria maior com períodos mais próximos ou com um vizinho maior, e uma base de tempo longa ajuda a acumulá-lo e até a denunciar um planeta perturbador ainda não visto." Fonte: p. 13. O parágrafo de TTVs (então com 171 palavras) foi dividido em dois (§43 e §44); a frase dos 4 minutos passou a dizer "Por esse efeito", como no artigo, onde ela está no trecho sobre conjunções.

Ajustes de forma feitos só para manter os parágrafos com até 160 palavras depois dos acréscimos, sem mudança de conteúdo: §8 ("segundo os arquivos" → "nos arquivos"; "o equivalente a três anos ou mais de dados, segundo cálculo da reportagem" → "três anos ou mais de dados, pela conta da reportagem"), §10 (frase dos estudos anteriores encurtada), §37 ("Juntando as peças, o grupo chega a um balanço em que cada escolha tem um preço." → "No balanço do grupo, cada escolha tem um preço.").

### Contexto externo acrescentado

1. §13. "no infravermelho próximo" para explicar a magnitude H do 2MASS (banda centrada em cerca de 1,65 micrômetro). Fato consolidado; o artigo só diz "H < 9 mag in 2MASS" (p. 4).

### Metadados

1. editorial.json, estimativa_palavras. Estava: 5568. Ficou: 5945. Motivo: número do validador depois das correções.
2. editorial.json (título, linha fina, chamada para redes, fontes), fonte.json e créditos de figuras.json conferidos sem alteração: preprint enviado em 9 de outubro de 2026, campo Comments "Submitted to MNRAS", licença CC BY 4.0, DOI 10.48550/arXiv.2610.13686, 14 autores e 8 afiliações na ordem do PDF (p. 1). A chamada "quase quadruplicariam os planetas pequenos na zona habitável" confere (11 para 43, fator 3,9; p. 7).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, confirmado por busca nesta checagem:
1. §3: a ESA escolheu o PLATO em 2014 para o programa Cosmic Vision (seleção em 19 de fevereiro de 2014 como missão de classe média M3; comunicado da ESA).
2. §20: Heike Rauer lidera o consórcio da missão PLATO (é a investigadora principal do PLATO Mission Consortium; páginas do DLR).
3. §45: o período de WASP-12b encurta cerca de 30 milésimos de segundo por ano (medidas publicadas de 29 a 32 ms por ano; Yee et al. 2020 e estudos com o TESS).
4. §40: HARPS3 em La Palma (instalado no Isaac Newton Telescope para o Terra Hunting Experiment).

Confiança alta, fato consolidado (conferido por conhecimento de referência e conta):
5. §1 e §5: profundidade do trânsito da Terra (84 ppm), duração máxima de cerca de 13 horas, Júpiter cerca de 1% (contas na seção 5).
6. §6: 51 Pegasi b, anunciado em 1995 por Mayor e Queloz, primeiro planeta em torno de estrela parecida com o Sol; CoRoT liderada pela agência espacial francesa (CNES), com ESA e Brasil entre os parceiros.
7. §7: campo da Kepler entre Cisne e Lira; K2 até 2018 depois de falha mecânica (rodas de reação).
8. §8: TESS = Transiting Exoplanet Survey Satellite; zonas de visão contínua em torno dos polos da eclíptica.
9. §11: escala de magnitudes (5 magnitudes = fator 100) e limite do olho nu perto de 6.
10. §14: classes espectrais por temperatura, definições de anã e subgigante, Sol com cerca de 5.800 K.
11. §16 e §19: definição de parâmetro de impacto e de distribuição de Poisson.
12. §9 e §23: definição de zona habitável, com a ressalva de que não garante vida.
13. §21: razão sinal-ruído cresce com a raiz quadrada do número de trânsitos.
14. §28: quebra de Kraft em torno de 6.200 K (a literatura usa de 6.200 a 6.250 K).
15. §38: vale de raios (cerca de 1,5 a 2 raios terrestres) e deserto de Netunos quentes.
16. §40: a Terra faz o Sol oscilar cerca de 9 cm/s (conta na seção 5); ESPRESSO no VLT, HARPS e NIRPS no telescópio de 3,6 m de La Silla, todos do ESO no Chile; HARPS-N em La Palma.
17. §4: LOPS2 com "S" de sul e LOPN1 no norte; as quatro equipes de seis câmeras normais apontam em direções levemente diferentes (o artigo não explica a sigla nem descreve o apontamento, mas o padrão de 6 a 24 câmeras da Figura 1 decorre disso).

Confiança média:
18. §5: "Uma queda isolada pode ser só uma mancha estelar ou um raio cósmico no detector." Exemplo genérico de falso sinal; plausível, não está na fonte.
19. §1: "A missão europeia PLATO foi construída para fazer esse papel" (sentido de "projetada"; o estado de montagem da sonda não foi conferido).

## 4. Pendências para o editor humano

1. Data de lançamento: o resumo diz "planned to launch in spring 2027" (p. 1), a seção 2.3 diz "in early 2027" (p. 2) e a simulação supõe 1º de janeiro de 2027 (p. 6). Um comunicado do DLR de janeiro de 2025, achado na busca, falava em lançamento no fim de 2026 num Ariane 6. A matéria segue o artigo ("primavera de 2027 no hemisfério norte, segundo o artigo"); vale conferir o cronograma oficial da ESA antes de publicar.
2. Inconsistência da fonte: o texto fala em 218.146 alvos do catálogo do sul (p. 4), mas as Tabelas 1 e 2 dão 182.581 estrelas (p. 5 e p. 7). A matéria usa 182.581, o número dos rendimentos. A soma aproximada das barras da Figura A1 (leitura da reportagem, cerca de 219 mil) sugere que o histograma usa o catálogo de 218 mil.
3. Inconsistência menor da fonte: amostra Prime "defined to 15000 bright stars" (p. 4) contra 14.997 na Tabela 1 (p. 5); a matéria cita os dois.
4. Valores lidos em gráficos, não escritos no texto da fonte: faixas de 4 a 10 e de 40 a 46 setores do TESS (Figura A1, p. 15); faixa de vantagem do PLATO sobre o TESS de menos de 1 a cerca de 3 raios terrestres (Figura C1, p. 16); somas de 335 e 59 planetas nas duas colunas mais longas da grade de 8 anos (números impressos na Figura 5, p. 9, somados pela reportagem); avanço da fronteira de sensibilidade "em todos os tipos de estrela" (Figura 4, p. 8); maior ganho de oito anos nas subgigantes (Figura D2, p. 17); vantagem do PLATO "ainda mais nítida" nas subgigantes do norte (Figura D3, p. 18); anãs G como maior grupo e barras baixas da Kepler (Figura 2, p. 5); razão de ruído Kepler/PLATO subindo nas estrelas mais quentes (Figura 10, p. 12); padrão em cruz dos campos (Figura 1, p. 3).
5. Inferências da redação: a coluna da zona habitável (11, 25 e 43 planetas) abrange o catálogo inteiro, com anãs M, e o artigo não separa os planetas em torno de estrelas parecidas com o Sol; "duas décadas ou mais" de base de tempo para Kepler + PLATO no norte (2009 a cerca de 2031); "três anos ou mais" de dados do TESS na zona contínua; somas de dois anos no sul mais dois no norte (sem incerteza combinada publicada); na legenda da fig11, a identificação do segundo pico com a zona de visão contínua.
6. Contexto confirmado só por resumo de busca: seleção do PLATO em 2014, papel de Heike Rauer como investigadora principal do consórcio, taxa de decaimento de WASP-12b e instalação do HARPS3 no Isaac Newton Telescope (o estado de operação do HARPS3 em dezembro de 2026 não foi confirmado).
7. Estágio de publicação: preprint v1, submetido à MNRAS, sem revisão por pares; o cabeçalho traz "Accepted XXX. Received YYY" sem preenchimento (p. 1). Números e conclusões podem mudar na revisão; conferir se há versão nova no arXiv antes de republicar.
8. Afirmação do artigo mantida com atribuição: CoRoT como descobridora do "primeiro planeta rochoso fora do Sistema Solar" (p. 1), que pode ser contestada por causa dos planetas de pulsar de 1992.
9. Licença e direitos: as 19 figuras vêm do PDF do arXiv, sob CC BY 4.0, com crédito "Eschen et al. (2026), preprint (submetido à MNRAS), arXiv:2610.13686 · CC BY 4.0" em todas. As imagens do post do Astrobiology.com (concepção artística ESA/ATG medialab, de licença não conferida, e cópia reduzida da Figura 1) não foram usadas.
10. Legenda original da Figura 10: diz "P1 in blue" e "PLATO noise is shown in purple", mas no gráfico a P1 aparece em roxo e o PLATO em preto (a legenda interna do gráfico confirma). A legenda em português segue a imagem (p. 12).
11. Brasil: os agradecimentos citam "institutions from Brazil" no financiamento do consórcio sem nomeá-las (p. 13); a matéria não nomeia nenhuma.
12. Endereços: nenhum endereço foi recusado nesta etapa; a checagem usou o material já baixado e buscas na web, sem abrir páginas novas.
13. Versão conferida: arXiv:2610.13686v1, enviada em 9 de outubro de 2026, PDF de 19 páginas com a data impressa "Preprint 12 October 2026".
14. Grafia na edição (acrescentado na auditoria final): esta matéria trata a Kepler no feminino ("a Kepler", "da Kepler", a sonda ou missão), enquanto as matérias 04 e 10 da mesma edição escrevem "o Kepler" e "do Kepler". O nome é o mesmo e nenhum número se contradiz; o editor pode querer uniformizar.
15. Postagem curta e kit (acrescentado na auditoria final): não passaram pela checagem desta seção, só pela auditoria da seção 7. A postagem traz uma comparação que não está na reportagem, "uns 10 mil discos de Lua cheia" para o campo do PLATO, e o resultado de dois anos em cada campo contra quatro no sul vem das contas da reportagem (seção 5, itens 13 e 14), não de número publicado no artigo.

## 5. Contas refeitas

1. Profundidade do trânsito da Terra: (6.371 km ÷ 695.700 km)² = (0,009158)² = 0,0000839 = 84 partes por milhão = 0,0084%. Confere (§1, §5).
2. Lâmpada no estádio: 1 ÷ 12.000 = 0,0000833 = 83 ppm, equivalente aos 84 ppm. Confere (§1).
3. Duração máxima do trânsito da Terra: (365,25 dias ÷ π) × (695.700 km ÷ 149,6 milhões de km) = 116,3 dias × 0,00465 = 0,541 dia = 13,0 horas. Confere "no máximo umas 13 horas" (§1, §47).
4. Trânsito de Júpiter: (69.911 km ÷ 695.700 km)² = (0,1005)² = 0,0101 = 1,0%. Confere (§5).
5. Campo do PLATO: 5% × 41.253 graus quadrados (céu inteiro) = 2.063 graus quadrados, "uns 2 mil"; 2.063 ÷ 115 = 17,9, "umas 18 vezes" o campo da Kepler. Confere (§4).
6. Escala de magnitudes: 10^(0,4 × 5) = 100; 5 magnitudes = fator 100. Confere (§11).
7. Amostra Prime do sul: 1.917 + 8.289 + 3.883 + 619 + 220 + 69 = 14.997; 2.876 + 12.121 = 14.997; 30.441 + 152.140 = 182.581. Confere com a Tabela 1 (§12).
8. Kepler na amostra do norte: 844 ÷ 12.559 = 0,0672, cerca de 6,7%. Confere (§13).
9. Medidas em oito anos a cada 25 segundos: 8 × 365,25 × 86.400 s = 252.460.800 s; ÷ 25 s = 10.098.432 medidas, "mais de 10 milhões". Confere (§16).
10. Dois para oito anos: 12.873 ÷ 7.766 = 1,658, alta de cerca de 66%; 2.961 ÷ 907 = 3,26, "3,3"; 1.556 ÷ 421 = 3,70, "3,7"; 43 ÷ 11 = 3,91, "3,9". Confere (§22); a chamada "quase quadruplicariam" também confere.
11. Grade de oito anos (Figura 5): penúltima coluna 6 + 15 + 12 + 23 + 50 + 83 + 129 + 15 + 2 + 0 + 0 + 0 = 335; última coluna 1 + 3 + 2 + 5 + 10 + 15 + 21 + 2 + 0 + 0 + 0 + 0 = 59; na grade de dois anos, as duas colunas somam 0. Confere (§23).
12. Kepler no catálogo do norte: 13.806 ÷ 175.597 = 0,0786, perto de 7,9%. Confere (§29).
13. Dois anos no sul mais dois no norte, linhas da Tabela 2: 7.766 + 7.717 = 15.483; 907 + 945 = 1.852; 421 + 470 = 891; 11 + 9 = 20. Confere (§31).
14. Incertezas dessa soma (soma em quadratura): menores que a Terra, √(35² + 33²) = 48,1; contra 1.897 ± 45, diferença de 45 e incerteza combinada √(48,1² + 45²) = 65,9, dentro. Zona habitável, √(3² + 3²) = 4,2; contra 25 ± 5, diferença de 5 e incerteza √(4,2² + 5²) = 6,5, dentro. Período acima de 100 dias, √(19² + 23²) = 29,8; contra 1.007 ± 27, diferença de 116 e incerteza √(29,8² + 27²) = 40,2, fora (cerca de 2,9 vezes a incerteza). Base da frase acrescentada no §31.
15. Zona contínua do TESS na amostra Prime: 2.876 ÷ 14.997 = 0,192, perto de 19%. Confere (§32).
16. Setores do TESS: 40 × 27,4 dias = 1.096 dias = 3,0 anos; 46 × 27,4 = 1.260 dias = 3,45 anos; "três anos ou mais". Confere (§8).
17. Subgigante com o dobro do raio solar: 84 ppm ÷ 2² = 21 ppm, um quarto. Confere (§33).
18. TESS somado ao PLATO: 7.939 ÷ 7.766 = 1,022, alta de 2,2%, "pouco mais de 2%"; 552 ÷ 421 = 1,311, "cerca de 31%"; 924 − 907 = 17, menor que √(35² + 32²) = 47, "diferença menor que as incertezas". Confere (§35).
19. Oscilação do Sol causada pela Terra: 28,4 m/s × (1 ÷ 317,8 massas de Júpiter por massa terrestre) = 0,0894 m/s = 8,9 cm/s, "cerca de 9 cm/s". Confere (§40).
20. Base de tempo Kepler + PLATO no norte: 2009 (início da Kepler) até cerca de 2031 (lançamento em 2027, dois anos no sul e dois no norte) = cerca de 22 anos, "duas décadas ou mais". Confere (§26).
21. Setor do TESS na legenda da fig11: 27,4 dias, "cerca de 27 dias". Confere.

## 6. Figuras

Cada imagem foi aberta e comparada com a legenda original e com a legenda em português. Os 19 créditos estão no formato da ficha. Todos os marcadores estão junto do parágrafo que trata do assunto; nenhum foi movido. A divisão de parágrafos (§30/§31, §41/§42, §43/§44) não afastou nenhum marcador do seu assunto.

1. fig01 (Figura 1, p. 3): legenda confere (cores azuis fora da zona contínua do TESS, amarelo a roxo escuro dentro, 6 a 24 câmeras, área verde da Kepler). Marcador depois do §4, sobre os campos e as câmeras.
2. fig02 (Figura 2, p. 5): corrigido "observado" (item 10 da seção 2). Marcador depois do §13, sobre a amostra do norte e a distribuição por brilho.
3. fig03 (Figura 3, p. 5): confere (subgigantes quentes concentradas entre as magnitudes 7 e 9). Marcador depois do §14, sobre tipos espectrais e subgigantes.
4. fig04 (Figura 4, p. 8): corrigida a descrição do amarelo (item 13). Marcador depois do §20, sobre como ler os mapas; o §21 continua o assunto.
5. fig05 (Figura 5, p. 9): corrigida a frase sobre casas zeradas (item 11); grade de 12 por 12 e somas conferidas. Marcador depois do §23, sobre as grades.
6. fig06 (Figura 6, p. 9): confere (roxo nas anãs F para planetas pequenos; Kepler à frente em órbitas longas). Marcador depois do §26.
7. fig07 (Figura 7, p. 10): corrigida a relação de causa e acrescentados os totais (item 14). Marcador depois do §29.
8. fig08 (Figura 8, p. 11): confere (painéis de diferença quase brancos, leve laranja nos períodos longos da zona contínua). Marcador depois do §34.
9. fig09 (Figura 9, p. 12): confere (7.766 para 7.939; ganho nas colunas longas visível na grade). Marcador depois do §35.
10. fig10 (Figura 10, p. 12): confere com a imagem (P1 roxo, PLATO preto; ver pendência 10). Marcador depois do §27.
11. fig11 (Figura A1, p. 15): acrescentado "cerca de" nas faixas (item 15). Marcador depois do §8, que termina nos setores do TESS.
12. fig12 (Figura B1, p. 15): confere (CDPP de 2 horas contra magnitude T, curva do limite inferior). Marcador depois do §17, que termina no ruído do TESS no melhor caso.
13. fig13 (Figura C1, p. 16): corrigida a faixa de raios (item 12). Marcador depois do §32.
14. fig14 (Figura D1, p. 17): confere (faixa roxa deslocada para raios um pouco maiores que nas anãs). Marcador depois do §33.
15. fig15 (Figura D2, p. 17): confere. Marcador depois do §25, que termina nas subgigantes.
16. fig16 (Figura D3, p. 18): confere (faixa roxa nas duas linhas; mancha laranja nas subgigantes frias, planetas grandes de órbita longa). Marcador depois do §31, que termina nas subgigantes do norte.
17. fig17 (Figura D4, p. 18): confere. Marcador depois do §36, que termina nas subgigantes.
18. fig18 (Figura E1, p. 19): confere (grade de 12 colunas por 15 linhas; vermelho medido, azul extrapolado, cinza zerado; a última coluna aparece cortada pela moldura no próprio PDF). Marcador depois do §18, sobre taxas de ocorrência.
19. fig19 (Figura E2, p. 19): confere (grade de 7 colunas por 11 linhas; medidas de 0,5 a 4 raios terrestres). Marcador depois do §38, que termina nas taxas das anãs M.

## 7. Rodadas finais (8 de dezembro de 2026)

Os números de parágrafo (§) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.945 palavras em 47 parágrafos). Depois dela a reportagem passou pela revisão de texto, que dividiu três parágrafos. Correspondência com a versão final: os §1 a §7 mantêm o número; o §8 virou §8 e §9; os §9 a §16 passaram a §10 a §17; o §17 virou §18 e §19; os §18 a §39 passaram a §20 a §41; o §40 virou §42 e §43; os §41 a §47 passaram a §44 a §50. Nesta seção, os § da reportagem são os da versão final, e os da postagem curta contam só os parágrafos do corpo.

1. O que a revisão de texto mudou. Comparada parágrafo a parágrafo com a versão conferida, a revisão mexeu em todos os blocos e acrescentou 375 palavras, quase todas de explicação no primeiro uso: o sinal ± (§24), a sigla da CoRoT (§6), os polos da eclíptica (§9), o MAST e a cadência longa da Kepler (§18), a excentricidade (§21), a base de tempo (§26), o CDPP (§29), o envoltório convectivo (§30), a temperatura de equilíbrio (§39), a demografia planetária (§40), os falsos positivos (§41) e as conjunções (§47). Mudaram de lugar o resumo do resultado (do fim para o começo do §2) e a frase dos 929 planetas e 5.394 candidatos do TESS (do antigo §8 para o fim do §8 atual). Trocas de palavra com efeito técnico: "pupila de entrada" virou "abertura" (§3) e "queima hidrogênio" virou "funde hidrogênio" (§15). Conta nova: "pouco mais de 300 metros por hora" para 9 cm/s (§42; 0,089 m/s × 3.600 s = 320 m/h).

2. Conferência dessas frases contra a fonte. Cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi relido contra o PDF: números das Tabelas 1 e 2 (p. 5 e p. 7); cerca de 112 mil e 87 mil alvos da Kepler e cadência longa de cerca de 30 minutos (p. 2); abertura de 12 cm (p. 2) e faixas mais azul e mais vermelha das duas F-CAMs (p. 3); P2 com o mesmo perfil do P1, ruído abaixo de 50 ppm por hora, até V < 8,5 (p. 3); cinco horas semanais de envio de dados e 35 graus de Lua e Terra no TESS (p. 5); excentricidade sorteada de uma distribuição Beta (p. 6); "pelo menos um trânsito" além de 1.000 dias e planetas além de 500 dias detectáveis com três trânsitos (p. 7); conclusão de que as estrelas brilhantes são mais ruidosas por atividade estelar, com indício da quebra de Kraft (p. 7); faixa de até cerca de 400 dias em que a Kepler dá as estimativas mais firmes (p. 10); amplitudes de 10 a centenas de ppm das oscilações, efeito "em nível de população" das erupções e das manchas e TTVs em 10% a 60% dos 2.599 candidatos (p. 12); condição das conjunções (razão de períodos pequena e não ressonante) e período de até 2 dias dos planetas ultracurtos (p. 13). Nenhuma frase mudou de sentido. Uma correção de atribuição:
   - §25. Estava: "e na de oito chegam a 335 e 59 planetas, respectivamente, somadas as casas de cada coluna". Ficou: "e na de oito chegam a 335 e 59 planetas, respectivamente, somadas pela reportagem as casas de cada coluna". Motivo: a revisão tirou a atribuição, e o artigo não publica essas somas (seção 4, item 4; seção 5, item 11).
   A revisão também tirou a atribuição "nas contas da reportagem" de três porcentagens simples (6,7% no §14, 7,9% no §31 e perto de 19% no §34). São divisões diretas de números do artigo, apresentadas com "o que dá", e ficaram assim.

3. Auditoria da postagem curta e do kit. Foram conferidos contra a reportagem e contra a fonte todos os números, nomes, datas e citações de post-blog.md e de kit.json (título SEO, alternativos, linha fina, meta-descrição, chamada, manchete e parágrafos do meta-texto, briefing de imagens), além do título, da linha fina e da chamada para redes de editorial.json. Números da Tabela 2 conferidos: 7.766, 10.632 e 12.873 planetas; 11, 25 e 43 na zona habitável; 7.717 no norte com a Kepler; 7.939 com o TESS; 421 e 552 com período acima de 100 dias; 891 (421 + 470) contra 1.007. Contas da postagem refeitas: "uns 10 mil discos de Lua cheia" (cerca de 2.063 graus quadrados ÷ cerca de 0,21 grau quadrado do disco da Lua cheia = cerca de 9.800); "menos de uma em cada 12" (175.597 ÷ 13.806 = 12,7); "pouco mais de 2%" (7.939 ÷ 7.766 = 1,022); "31% a mais" (552 ÷ 421 = 1,311); "quase quadruplicariam" (43 ÷ 11 = 3,9). As duas citações da postagem são fiéis (p. 7 e p. 13) e estão com aspas curvas. "Seu objetivo central" se apoia em "PLATO has the key goal to detect small and long period planets" (p. 6); "reservas para até oito anos" corresponde aos consumíveis para quatro anos de extensão além dos quatro nominais (p. 3); "perto de 5% do céu" está na p. 3. Estágio (preprint sem revisão por pares), linha da revista e link do "Saiba mais" (DOI do arXiv, o mesmo de fonte.json) corretos; a palavra-chave "missão PLATO" e as quatro secundárias aparecem no texto; as posições do briefing coincidem com as dos marcadores. Correções:
   1. post-blog.md, parágrafo 9 da postagem. Estava: "Somadas à frequência conhecida de planetas". Ficou: "Somadas à frequência estimada de planetas". Motivo: as taxas de ocorrência de planetas de órbita longa foram extrapoladas (p. 6), como a própria postagem diz no parágrafo 16; "conhecida" prometia mais do que a fonte sustenta.
   2. post-blog.md, parágrafo 13. Estava: "891 contra 1.007, somando as linhas da tabela". Ficou: "891 contra 1.007, pelas contas da reportagem com a tabela do artigo". Motivo: o artigo não publica o número combinado de dois anos em cada campo; a soma é da reportagem (seção 5, itens 13 e 14).
   3. post-blog.md, parágrafo 16. Estava: "é um preprint, ainda sem revisão por pares". Ficou: "é um preprint, versão preliminar ainda sem revisão por pares". Motivo: termo técnico explicado no primeiro uso, como na reportagem.
   4. kit.json, seo.alternativos. Estava: "Missão PLATO deveria ficar mais tempo no céu do sul, indicam simulações" e "Norte ou sul? Simulações indicam para onde a missão PLATO deve olhar". Ficou: "Mais tempo no sul ampliaria o alcance da missão PLATO, indicam simulações" e "Norte ou sul? Simulações comparam o que a missão PLATO ganha em cada céu". Motivo: o artigo não recomenda uma estratégia ("each observing strategy has its own benefits", p. 13); os títulos passaram a descrever o resultado, e não uma prescrição.
   Mantidos sem mudança: o título SEO, com 'outra Terra' entre aspas simples retas, como pede o formato do blog; o lide "acharia 43 planetas pequenos na zona habitável [...] segundo um novo estudo baseado em simulações", em que o condicional e a menção às simulações deixam claro que se trata de previsão.

4. Metadados. tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas; veiculo_curto e licenca_curta presentes e publicáveis em fonte.json; os 19 créditos no formato da ficha, com autor, ano, estágio e licença; nenhuma legenda nem texto alternativo cita figura pelo número do artigo; nenhum caminho de máquina nem anotação de trabalho nos arquivos da matéria. estimativa_palavras passou de 6.320 para 6.322 (editorial.json) e seo.contagem_palavras de 808 para 814 (kit.json), números do validador depois das correções; seo.contagem_paragrafos continua 17.

5. Alterado por último sem nova conferência: nada. As correções dos itens 2 e 3 foram as últimas mudanças e foram conferidas nesta auditoria. A postagem curta e o kit não passaram pela checagem das seções 1 a 6; esta auditoria é a única conferência deles (seção 4, item 15).

Estado final: reportagem com 6.322 palavras em 50 parágrafos e 19 figuras; corpo da postagem curta com 814 palavras em 17 parágrafos (834 contando o intertítulo, a linha da revista e o "Saiba mais"). Os seis validadores (fonte, figuras, materia, editorial, kit e post) terminam em APROVADO, com 0 erro e 0 aviso.
