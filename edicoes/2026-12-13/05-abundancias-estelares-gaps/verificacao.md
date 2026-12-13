# VERIFICAÇÃO — matéria 05 (a química das estrelas com planetas no programa GAPS) · edição de 13 de dezembro de 2026

Checagem feita em 13 de dezembro de 2026 contra o texto integral do artigo (arXiv:2612.15672v1 [astro-ph.SR], 18 páginas, aceito pela Astronomy & Astrophysics), as 14 figuras extraídas dele, a página do arXiv e o post do Astrobiology.com; "p. N" é a página do PDF da versão 1 do arXiv, que coincide com o "Article number, page N" impresso no rodapé.

## 1. Quanto foi conferido

- materia.md: cerca de 430 afirmações (345 números, unidades e incertezas, 13 citações diretas, nomes, instituições, instrumentos, datas, relações de causa e efeito e contexto externo), parágrafo por parágrafo.
- figuras.json: 14 legendas, 14 textos alternativos e 14 créditos (cerca de 90 afirmações), cada um comparado com a legenda original e com a imagem.
- editorial.json e fonte.json: cerca de 35 afirmações (título, linha fina, chamada, tags, fontes, estágio, identificadores, licença, autores e afiliações).
- Total aproximado: 555 afirmações.
- Saldo: 1 erro factual (WASP-10 b), 7 imprecisões (6 no texto e na chamada, 1 em legenda), 4 suavizações, 10 acréscimos de completude (8 no texto, 2 em legendas), 1 contexto externo acrescentado e 2 ajustes de metadados. Um parágrafo que passou de 160 palavras foi dividido; a matéria tem agora 46 parágrafos.
- Validadores, depois das correções: materia APROVADO (5.902 palavras, 46 parágrafos, 14 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO (14 figuras); fonte APROVADO. estimativa_palavras regravada para 5.902.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 33 (WASP-10 b). Estava: "WASP-10 b fica num meio-termo, com C/N normalizado pouco acima de C/O e N/O pouco abaixo de 1, combinação mais fácil de reproduzir com discos quimicamente reprocessados." Ficou: "WASP-10 b se comporta de modo parecido, com C/N e C/O normalizados de 3,16 e 2,22 e N/O de 0,68, um pouco abaixo de 1, combinação mais fácil de reproduzir com discos quimicamente reprocessados." Motivo: o artigo diz "WASP-10 b behaves similarly", logo depois de descrever HAT-P-11 b e HAT-P-12 b, que têm C/N e C/O acima dos da estrela; os valores da Tabela 3 (3,16, 2,22 e 0,68) confirmam que o planeta não fica num meio-termo. Fonte: p. 9 (texto) e p. 7 (Tabela 3).
2. Parágrafos 32 e 33 (incertezas das razões normalizadas). Estava: "com C/O normalizados de 0,45 ± 0,18 e 0,51 ± 0,17" e "C/O normalizados de 2,73 ± 0,22 e 2,58 ± 0,23". Ficou: "com C/O normalizados de 0,45 e 0,51, cerca de metade do valor da estrela" e "C/O normalizados de 2,73 e 2,58". Motivo: as incertezas da Tabela 3 estão em escala logarítmica (dex), como mostram as barras de erro da figura em eixo logarítmico e as contas da seção 5; lidas como lineares, como o leitor faria, 0,45 ± 0,18 ficaria a 3 desvios-padrão de 1, em contradição com o "∼1,5–2σ" que a própria frase cita. O nível de significância do artigo foi mantido. Fonte: p. 7 (Tabela 3), p. 9 (texto e figura 4).
3. Parágrafo 34 (resultados do JWST). Estava: "deu a HD 189733 b um C/O de 0,41 ± 0,14, perto dos 0,47 ± 0,18 do catálogo. Para HD 209458 b, deu 0,11 ± 0,47, abaixo dos 0,50 ± 0,17, mas com incerteza grande." Ficou: "deu a HD 189733 b um C/O de 0,41, perto dos 0,47 do catálogo. Para HD 209458 b, deu 0,11, abaixo dos 0,50, mas com incerteza grande." Motivo: mesmo caso do item 2 (as barras da figura 4 correspondem a incertezas em dex). Fonte: p. 7 (Tabela 3, notas b e c) e p. 9.
4. Parágrafo 11 (parâmetros contra estimativas iniciais). Estava: "A microturbulência só se afasta nas estrelas mais quentes que uns 6.400 K, fora da validade da relação empírica, e valeu o valor espectroscópico." Ficou: "A microturbulência se afasta nas estrelas mais quentes que uns 6.400 K, fora da validade da relação empírica, e valeu o valor espectroscópico. Na gravidade, duas estrelas destoaram, WASP-35, com 0,25 dex a menos que a estimativa inicial, e WASP-76, com 0,26 dex a mais, valores que, segundo os autores, outras análises confirmam." Motivo: o "só" era falso; o Apêndice B.1 registra as duas exceções em log g. Fonte: p. 14 (B.1) e p. 15 (figura B.1).
5. Parágrafo 16 (comparação com a Ariel). Estava: "Os parâmetros batem bem, com diferença média de 21 K na temperatura e de −0,01 dex em log g, e a metalicidade coincide, assim como nitrogênio e oxigênio." Ficou: "Os parâmetros batem bem, com diferença média de 21 K na temperatura e de −0,01 dex em log g, ainda que com dispersão de 115 K na temperatura e algumas estrelas fora da curva. A metalicidade coincide, assim como nitrogênio e oxigênio." Motivo: o artigo ressalva "though there are some outliers", e a figura B.4 traz 21,0 ± 115,0 K. Fonte: p. 5, p. 14 e p. 16.
6. Parágrafo 8 (resolução do HARPS-N). Estava: "É como medir uma estrada de 115 quilômetros com erro de um metro." Ficou: "É como enxergar detalhes de um metro numa estrada de 115 quilômetros." Motivo: resolução espectral (R = λ/Δλ ≈ 115.000) é a capacidade de separar detalhes, não o erro de uma medida; a conta continua certa. Fonte: p. 3.
7. Legenda de fig13. Estava: "e desvios maiores para carbono e oxigênio." Ficou: "e desvios maiores para carbono, nitrogênio e oxigênio." Motivo: o nitrogênio tem desvio de −0,12 dex, igual ao do oxigênio. Fonte: p. 14 (B.3).

### Suavização

8. Parágrafo 4. Estava: "e quase tudo o que se sabe de cada um depende das medidas da estrela." Ficou: "e boa parte do que se sabe de cada um depende das medidas da estrela." Motivo: o artigo diz "relies largely" ("depende em grande parte"). Fonte: p. 1.
9. Parágrafo 6. Estava: "Os gigantes, lembra o artigo, aparecem em média em torno de estrelas com ferro acima de +0,2 a +0,3 dex, de 1,6 a 2 vezes a proporção solar, pelas contas da reportagem." Ficou: "Só a metalicidade, lembra o artigo, já serve para prever a ocorrência de planetas, como a de gigantes em torno de estrelas com ferro acima de +0,2 a +0,3 dex, em média, de 1,6 a 2 vezes a proporção solar, pelas contas da reportagem." Motivo: a frase do artigo trata da metalicidade como previsora das taxas de ocorrência (Adibekyan 2019); a versão anterior dava a entender que gigantes em geral orbitam estrelas acima de +0,2 dex, o que nem a média das 17 hospedeiras de gigantes (+0,10) sustenta. Fonte: p. 2.
10. Parágrafo 26. Estava: "Ela age aqui como causa comum." Ficou: "Ela parece agir aqui como causa comum." Motivo: o artigo diz que a tendência "não pode ser separada" da dependência com a metalicidade e que esta é "um dos fatores dominantes"; não demonstra causalidade. Fonte: p. 6 e p. 12.
11. Parágrafo 23. Estava: "O silício recebe também uma parte relevante das supernovas do tipo Ia". Ficou: "O silício recebe também uma parte não desprezível das supernovas do tipo Ia". Motivo: tradução fiel de "non-negligible contribution". Fonte: p. 6.

### Completude

12. Parágrafo 12: acrescentado "nem com a gravidade (0,13) ou a microturbulência (0,31)", os outros dois testes de viés da análise. Fonte: p. 5.
13. Parágrafo 23: acrescentadas as medianas de [Mg/Fe] e [Si/Fe] ("cujas medianas são −0,03 e +0,01") e o fato de as sete jovens serem todas do estudo de 2024. Fonte: p. 6.
14. Parágrafo 26: acrescentados os coeficientes da correlação depois do controle da metalicidade ("com coeficientes de −0,29 e −0,25"). Fonte: p. 6.
15. Parágrafo 29: acrescentado que o teste da mistura interna seria indireto e "esbarra no pouco que se sabe sobre a matéria nesses interiores" (incerteza das equações de estado citada pelo artigo). Fonte: p. 7.
16. Parágrafo 31: acrescentado "As abundâncias do catálogo saem ainda de modelos de atmosfera que ignoram a fotoquímica." Fonte: p. 8–9.
17. Parágrafos 37 e 38 (antes um só, de 163 palavras, dividido em dois): "viscosidade do disco variada" virou "viscosidade do disco (o parâmetro α) entre 0,0003 e 0,003, em discos de raio característico de 50 unidades astronômicas, 50 vezes a distância entre a Terra e o Sol". Fonte: p. 10.
18. Parágrafo 42: acrescentado "As simulações também não separam planetas que passam diante da estrela dos que não passam, para evitar vieses dos diferentes regimes de migração." Fonte: p. 10.
19. Parágrafo 43: "e entre baixa massa e super-Júpiteres, com O/Si em p = 0,002" virou "em O/Si (p = 0,002), [O/Fe] (p = 0,011) e O/S (p = 0,026)"; acrescentada a ressalva "As classes dependem ainda da massa da estrela, da massa do disco e do reservatório de sólidos, como mostraram as simulações." Fonte: p. 11 (figura 8) e p. 12.
20. Legenda de fig01: acrescentado "e a linha vermelha marca outro limiar, em 0,4", linha citada na legenda original. Fonte: p. 7.
21. Legenda de fig09: acrescentado "na gravidade, duas estrelas ficam cerca de 0,25 dex fora da linha". Fonte: p. 14–15.

### Contexto externo acrescentado

22. Parágrafo 38: "50 vezes a distância entre a Terra e o Sol", definição da unidade astronômica (conhecimento consolidado; confiança alta).

### Metadados

23. editorial.json, chamada_redes (imprecisão). Estava: "🪨 Todas têm menos carbono que oxigênio, mas magnésio, silício e ferro variam muito de uma para outra." Ficou: "🪨 As que tiveram os dois medidos têm menos carbono que oxigênio, mas magnésio, silício e ferro variam muito de uma para outra." Motivo: o C/O foi medido em 41 das 55 estrelas. Fonte: p. 5 e Tabela B.1, p. 18.
24. editorial.json, fontes, papel da fonte primária. Estava: "reproduzidas para fins jornalísticos sob a licença não exclusiva do arXiv". Ficou: "reproduzidas para fins jornalísticos (a versão do arXiv tem a licença não exclusiva do arXiv, que não é Creative Commons)". Motivo: a licença do arXiv não autoriza a reprodução por terceiros; a frase antiga sugeria isso.
25. editorial.json, estimativa_palavras: de 5715 para 5902, número do validador.
26. fonte.json: conferido sem mudança (título, 21 autores e afiliações da p. 1, veículo e estágio "aceito", DOI do arXiv, arXiv 2612.15672 [astro-ph.SR], 18 páginas, 14 figuras, licença e endereço do post). Ver a pendência 11 sobre a lista de autores.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, conhecimento consolidado conferido pela redação:
- Roque de los Muchachos a mais de 2.300 metros de altitude (o TNG fica a cerca de 2.390 m); o Sol com mais de 99,8% da massa do Sistema Solar.
- 51 Pegasi b anunciado em 1995 por Michel Mayor e Didier Queloz, Nobel de Física de 2019.
- "Metais" como elementos mais pesados que o hélio; dex como fator 10; conversões de +0,3 e −0,3 dex.
- O Sol como anã G2 de cerca de 5.770 K; definição de anã; rotação equatorial do Sol perto de 2 km/s (base do "quase nove vezes").
- HARPS-N como versão para o hemisfério norte do HARPS, do ESO, no Chile; ångström como décimo de nanômetro; GIARPS como uso simultâneo dos dois espectrógrafos.
- Definições de largura equivalente, síntese espectral, LTE, correções NLTE, microturbulência, efeito Doppler, valor-p, coeficiente de Spearman e teste de Mann-Whitney.
- Gaia como satélite da ESA e 2MASS como levantamento infravermelho; log R'HK como medida da emissão nas linhas H e K do cálcio ionizado; efeitos da atividade em estrelas jovens.
- Olivina com dois átomos de magnésio ou ferro por silício, piroxênios com um; feldspatos como silicatos de alumínio da crosta; núcleo da Terra com cerca de um terço da massa do planeta.
- Química do monóxido de carbono (carbono que sobra forma carbetos e grafite; oxigênio que sobra forma silicatos e óxidos).
- Supernovas de colapso de núcleo (estrelas de grande massa) e do tipo Ia (anãs brancas); oxigênio, magnésio, silício e enxofre como elementos alfa.
- Júpiter quente; formação por acreção de núcleo; espectroscopia de transmissão; instabilidade do disco.
- Hubble (NASA e ESA), Spitzer (NASA) e JWST (NASA, ESA e Agência Espacial Canadense); HD 209458 b como primeiro exoplaneta observado em trânsito e primeiro com atmosfera detectada; órbita muito alongada de HD 80606 b.
- Netuno com cerca de 17 massas terrestres; Júpiter com cerca de 318; anãs marrons fundem deutério, mas não hidrogênio comum; corpos giram mais depressa em torno de estrelas de maior massa (leis de Kepler); unidade astronômica.

Confiança alta, confirmada por busca na internet (só pelos resumos da busca):
- CARMENES como espectrógrafo do telescópio de 3,5 metros do Observatório de Calar Alto, na Espanha (páginas do consórcio CARMENES e do IAC).
- Ariel como missão da ESA para medir a atmosfera de cerca de mil exoplanetas (páginas da ESA). A matéria não dá data de lançamento.
- Giuseppina Micela, do INAF, como coordenadora do GAPS: o PDF traz só "PI: Micela" (p. 1); prenome e vínculo vêm de páginas do INAF.

Confiança média:
- "Na virada para os anos 2000, ficou claro" que gigantes aparecem mais em estrelas ricas em metais: datação aproximada, compatível com as referências que o artigo cita (Fischer e Valenti, 2005; Gonzalez, 2006).
- HD 189733 b como "um dos Júpiteres quentes mais observados" e a olivina como "mineral esverdeado": caracterizações correntes, sem número preciso.

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: o prenome de Giuseppina Micela e o seu papel atual no GAPS (as páginas encontradas são de anos anteriores; o PDF confirma o sobrenome como coordenadora); o telescópio do CARMENES; o número de alvos da Ariel.
2. Valores lidos em gráficos, e não escritos no texto da fonte, apresentados na matéria como leitura da reportagem: o C/O do Sol perto de 0,57 (parágrafo 20, figura 1); a eficiência de formação de gigantes de quase zero a cerca de 23% e os 23% e 17% do exemplo de discos iguais (parágrafos 39 e 40, figura 6); 56% de anãs marrons e 42% de super-Júpiteres no cenário mais rico e cerca de 90% de sub-Júpiteres no mais pobre (parágrafo 41, figura 7). Os números da comparação com a Ariel (21 K, 115 K, −0,01 dex, −0,17 dex) e os valores-p das figuras 2 e 8 estão impressos dentro das figuras, não no corpo do texto.
3. Incertezas em escala logarítmica: a fonte não diz em que escala estão as incertezas das razões (Tabelas 3 e B.1). A redação concluiu que estão em dex pelas barras de erro da figura 4 e pela coerência com o "∼1,5–2σ" e o "dentro de aproximadamente 1σ" do texto (contas na seção 5). Por isso as incertezas das razões normalizadas e do C/O do JWST saíram da matéria. Isso também explica por que WASP-10 b, com 3,16 e 2,22, é "compatível com a estrela em cerca de 1σ".
4. Inconsistências da própria fonte (registradas, não resolvidas): 10^5 planetas simulados por combinação (p. 10) contra 5 × 10^4 sementes (legenda da figura 6 e p. 11), e a matéria fala em "dezenas de milhares"; o texto dá os índices de atividade entre −4,58 e −5,18 (p. 3), mas a Tabela 1 traz HD 189733 com −4,4894; "cinco destes seis sistemas" (p. 6) contra "quatro das cinco" hospedeiras de baixa massa (p. 12); linha de neve da água perto de 180 K (p. 9) contra o limite de 120 K entre regiões do disco nas simulações (p. 10), e a matéria usa os dois em contextos separados; a p. 12 diz que as diferenças entre baixa massa e sub-Júpiteres são significativas "com exceção de [Ni/Fe] e O/S", mas na figura 8 [Fe/H] também não é (p = 0,085); a Tabela 3 traz C/O estelar de WASP-10 e WASP-39, ausentes da Tabela B.1; o texto atribui os resultados do JWST a Lothringer et al. (2026) e ao banco ExoAtmospheres (p. 8), enquanto as notas da Tabela 3 e a legenda da figura 4 citam Zhang et al. (2025) e Xue et al. (2024); 40 estrelas com oxigênio nas correlações com a massa (p. 6) contra 41 com O/Si na Tabela B.1; 7 jovens mais 46 velhas somam 53, contra 54 estrelas com Mg/Si; Pacetti et al. 2022a e 2022b têm a mesma referência; para WASP-35, o artigo fala em "concordância perfeita" entre o log g espectroscópico (4,18) e o do Gaia RVS (4,25).
5. Estágio de publicação: aceito pela Astronomy & Astrophysics, sem volume, página nem DOI da revista; o PDF ainda diz "Received xxx; accepted xxx". Em 13 de dezembro de 2026 a página do arXiv mostrava só a versão 1, sem referência de revista. Quando sair a versão final, atualizar veículo e DOI.
6. Licença e direitos das figuras: a versão do arXiv tem a licença não exclusiva do arXiv, que não é Creative Commons; as 14 figuras entram inteiras, com o crédito "reprodução para fins jornalísticos". A decisão sobre o uso é do editor.
7. Inferências da redação, não afirmadas pela fonte: HD 80606 e WASP-76 "de lados opostos da linha" de Fe/Mg = 0,9 (valores nominais de 0,86 e 1,07; com as incertezas de 0,09 e 0,07 dex, as faixas encostam na linha); "Escalar o Sol pela metalicidade apagaria essas diferenças"; "cerca de metade do valor da estrela" para C/O normalizados de 0,45 e 0,51; as analogias (bolo, sorvete e verão, canteiro de obras, bola de neve).
8. Endereços que não abriram: nenhum. A página do arXiv abriu; o artigo foi lido do PDF da versão 1.
9. Versão conferida: arXiv:2612.15672v1, enviada em 9 de dezembro de 2026 (o cabeçalho do PDF traz "December 11, 2026", provável data de compilação), manuscrito A&A aa61770-26.
10. Ordem das figuras no texto: os marcadores estão junto dos parágrafos de cada assunto, por isso cinco figuras do apêndice (B.1, B.2, B.6, B.4 e B.5) aparecem antes da figura 1 do artigo. figuras.json segue a ordem do artigo. Se o editor preferir a ordem do artigo também no texto, os marcadores precisam mudar de lugar.
11. fonte.json lista os 21 autores com nome completo, como pede o formato do arquivo e como fazem as edições anteriores; a ficha da matéria pedia os quatro primeiros "se o formato permitir". A lista ficou como estava.

## 5. Contas refeitas

- +0,3 dex: 10^0,3 = 1,995, cerca do dobro; −0,3 dex: 10^−0,3 = 0,501, cerca da metade. Confere.
- +0,2 a +0,3 dex: 10^0,2 = 1,585 (cerca de 1,6) e 10^0,3 = 1,995 (cerca de 2). Confere.
- [Fe/H] médio de +0,10: 10^0,10 = 1,259, cerca de 26% mais ferro. Confere (média de logaritmos, como no artigo).
- HD 80606, +0,37: 10^0,37 = 2,34, mais que o dobro. WASP-127, −0,21: 10^−0,21 = 0,617, perto de 62%. Confere.
- HAT-P-33: 17,5 km/s ÷ cerca de 2,0 km/s (rotação equatorial do Sol) = 8,75, "quase nove vezes". Confere.
- Resolução de 115.000: 115 km ÷ 115.000 = 1 m. Confere (frase reformulada, item 6).
- Carbono 1,0 dex acima: 10^1,0 = 10 vezes. Confere.
- Ferro: 82 linhas de Fe I mais 19 de Fe II = 101 linhas (Tabela A.1, p. 15). Confere.
- Carbono do GAPS 0,17 dex abaixo da Ariel: 10^−0,17 = 0,676, cerca de 32% menos. Confere.
- Desvios de até 0,07 dex: 10^0,07 = 1,175, menos de 20%. Confere.
- Amostra: 28 (Biazzo et al. 2022) + 10 (Filomeno et al. 2024) = 38; 38 + 17 = 55. Recontado na Tabela B.1. Confere.
- C/O medido em 41 de 55: 41 ÷ 55 = 74,5%; abaixo de 0,4: 13 ÷ 41 = 31,7%, cerca de 32%. Confere.
- Mg/Si em 54 estrelas: acima de 1, 34 ÷ 54 = 63,0%; abaixo de 1, 14 ÷ 54 = 25,9%; igual a 1,00, 6 ÷ 54 = 11,1%. Confere com 63%, 26% e 11%.
- Fe/Mg acima de 0,9: 20 ÷ 54 = 37,0%. Confere.
- Faixas da Tabela B.1: C/O de 0,28 (WASP-127) a 0,69 (KELT-8); Mg/Si de 0,81 (WASP-10) a 1,48 (HAT-P-26); Fe/Mg de 0,55 (HAT-P-26) a 1,17 (WASP-10). Confere.
- C/O de 0,28 a 0,69: 0,69 ÷ 0,28 = 2,46, "quase 2,5 vezes"; Fe/Mg de 0,55 a 1,17: 1,17 ÷ 0,55 = 2,13, "mais que o dobro". Confere.
- WASP-127: O/C = 1 ÷ 0,28 = 3,57, "mais de três átomos e meio de oxigênio para cada carbono"; KELT-8: 1 ÷ 0,69 = 1,45, "menos de um e meio". Confere.
- 30 massas terrestres ÷ 17,15 (Netuno) = 1,75, "pouco menos que o dobro da massa de Netuno". Confere. 1 massa de Júpiter = 317,8 massas terrestres, "cerca de 318". Confere.
- Reservatório de gás, log10(Md/0,05) + log10(M★/M☉), com Md como fração da massa da estrela: 0,8 M☉ e 5%: 0 + (−0,097) = −0,10; 1,2 M☉ e 5%: 0,079 = 0,08; 0,8 M☉ e 10%: 0,301 − 0,097 = 0,20; 1,6 M☉ e 5%: 0,204 = 0,20; 1,2 M☉ e 10%: 0,301 + 0,079 = 0,38; 1,6 M☉ e 10%: 0,301 + 0,204 = 0,50. Confere com o eixo de cima da figura 7.
- Reservatório de sólidos: 0,50 + 0,34 = 0,84 (máximo) e −0,10 + (−0,16) = −0,26 (mínimo); amplitude de 1,10 dex, e 10^1,10 = 12,6, "quase 13 vezes". Confere.
- Discos iguais: 1,6 M☉ × 5% = 0,08 M☉ e 0,8 M☉ × 10% = 0,08 M☉; os dois têm reservatório de gás de 0,20 e, com a química de HD 80606 (+0,34), de sólidos de 0,54, as populações 3 e 4 do artigo. Confere.
- Leituras da figura 7: primeira coluna, anãs marrons até 0,563 e super-Júpiteres de 0,563 a 0,985 (0,42); última coluna, super-Júpiteres até 0,10 e sub-Júpiteres de 0,10 a 1 (0,90). Leituras da figura 6 em 0,54: círculo grande (1,6 M☉, disco de 5%) perto de 0,227, quadrado pequeno (0,8 M☉, disco de 10%) perto de 0,169. Confere com 56%, 42%, 90%, 23% e 17%, como leituras aproximadas.
- Populações 5 e 8 (reservatório de gás de 0,50): 0,50 − 0,03 = 0,47 e 0,50 − 0,16 = 0,34; anãs marrons em 0,295 e 0,18 da população, contra 0,055 e 0,007 nas populações 3 e 4 (leitura da figura 7). Confere.
- Incertezas das razões normalizadas (Tabela 3), lidas em dex: HAT-P-26 b, log10(0,45) = −0,347 e 0,347 ÷ 0,18 = 1,9σ; WASP-39 b, log10(0,51) = −0,292 e 0,292 ÷ 0,17 = 1,7σ, dentro do "∼1,5–2σ" do artigo. Lidas como lineares, (1 − 0,45) ÷ 0,18 = 3,1σ e (1 − 0,51) ÷ 0,17 = 2,9σ, fora dele. WASP-10 b em dex: log10(2,22) = 0,346 e 0,346 ÷ 0,35 = 1,0σ; log10(3,16) = 0,500 e 0,500 ÷ 0,38 = 1,3σ; log10(0,68) = −0,167 e 0,167 ÷ 0,21 = 0,8σ, coerente com "dentro de aproximadamente 1σ". Barras da figura 4 para HAT-P-26 b: 0,45 × 10^±0,18 dá 0,30 a 0,68, como no gráfico. Base das correções dos itens 2 e 3.
- C/O normalizados de 0,45 e 0,51: cerca de metade de 1. Confere.
- JWST: C/O normalizados de 0,41 ÷ 0,47 = 0,87 (HD 189733 b) e 0,11 ÷ 0,48 = 0,23 (HD 209458 b), posições dos símbolos cinzas da figura 4. Confere.
- Unidade astronômica: 50 au = 50 vezes a distância média entre a Terra e o Sol. Confere.

## 6. Figuras

- As 14 figuras do PDF (1 a 8 e B.1 a B.6) estão em figuras.json, na ordem do artigo, sem a cópia do post do Astrobiology.com e sem tabelas. As 14 imagens foram abertas e comparadas com a legenda original e com a legenda em português. Nenhuma legenda cita figura pelo número do artigo. Os 14 créditos seguem o formato da ficha: "Crédito: Baratella et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.15672 · reprodução para fins jornalísticos".
- fig01 (C/O e Fe/Mg contra Mg/Si): símbolos, linhas e rótulos conferem com a imagem; acrescentada a linha vermelha de 0,4 (item 20). O Sol aparece em C/O perto de 0,57. Marcador depois do parágrafo 20 (C/O); os parágrafos 21 e 22 tratam dos dois outros eixos da mesma figura.
- fig02 (seis razões contra a massa planetária): coeficientes e valores-p dos painéis conferem com o texto. Marcador depois do parágrafo 24.
- fig03 (C/Si contra O/Si e C/S contra O/S): código de cores confere (seis símbolos vermelhos, cinco deles de Filomeno et al. 2024). Marcador depois do parágrafo 28.
- fig04 (razões normalizadas de nove planetas): ordem dos sistemas, linha em 1, símbolos do JWST e símbolos vazios de nitrogênio suposto conferem. Marcador depois do parágrafo 31, que apresenta os nove planetas; os parágrafos 32 a 34 os discutem.
- fig05 (razões normalizadas cruzadas): painéis C/N contra C/O, C/N contra N/O e N/O contra C/O, com a diagonal no primeiro, conferem. Marcador depois do parágrafo 35.
- fig06 (eficiência de formação contra reservatório de sólidos): círculos para discos de 5%, quadrados para 10%, tamanho pela massa da estrela e cor pela metalicidade (0,34, −0,03 e −0,16) conferem. Marcador depois do parágrafo 39; o parágrafo 40 também a usa.
- fig07 (partição das 18 populações): cores, eixos de sólidos e gás, círculos e faixas conferem. Marcador depois do parágrafo 41.
- fig08 (diagramas de caixa por classe de planeta): valores-p, N de cada grupo e mediana em traço grosso conferem. Marcador depois do parágrafo 43.
- fig09 (parâmetros iniciais contra espectroscópicos): acrescentada a dispersão em log g (item 21). Marcador depois do parágrafo 11.
- fig10 ([Fe/H] contra temperatura e histograma): linha solar tracejada azul e histograma deitado conferem. Marcador depois do parágrafo 12.
- fig11 ([Mg/Si] contra [Fe/H]): o painel traz rs = −0,31 e p = 0,022, com sinal negativo, como na matéria. Marcador depois do parágrafo 23.
- fig12 (GAPS menos Ariel): os sete valores em vermelho conferem com a legenda e com o parágrafo 16. Marcador depois do parágrafo 16.
- fig13 ([X/H] contra [Fe/H] e vizinhança solar): nove painéis conferem; acrescentado o nitrogênio entre os desvios maiores (item 7). Marcador depois do parágrafo 17.
- fig14 (C e O contra temperatura, por dois métodos): nas estrelas mais frias, as linhas atômicas dão valores mais altos (carbono 1,15 contra 0,00 na mais fria), como diz a legenda. Marcador depois do parágrafo 15, que trata do oxigênio e vem logo depois do carbono (parágrafo 14).
- Nenhum marcador precisou mudar de lugar. Ordem no texto: ver a pendência 10.
