# VERIFICAÇÃO — matéria 03 (núcleo, manto e escudo magnético de nove exoplanetas rochosos) · edição de 24 de dezembro de 2026

Checagem feita em 25 de dezembro de 2026 contra o PDF integral do preprint arXiv:2612.27503v1 (47 páginas, com as tabelas 1 a 6 e as figuras das páginas 17 a 21), o registro do arXiv (data de envio e licença) e a consulta ao NASA Exoplanet Archive feita pela coordenação; "p. N" é a página impressa do PDF da versão 1 do arXiv, que coincide com a página do arquivo, e "P N" é o parágrafo de texto da matéria, contado sem os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 520 afirmações conferidas (perto de 440 números com unidade ou incerteza, 34 citações entre aspas e uns 50 nomes, datas, instituições, atribuições e relações de causa).
- figuras.json: cerca de 45 itens (5 legendas, 5 créditos, 5 textos alternativos, rótulos e páginas), todos comparados com as imagens e com as legendas originais.
- editorial.json e fonte.json: cerca de 40 itens (título, linha fina, chamada, fontes, identificadores, licença, datas, contagens).
- Saldo: 10 erros ou imprecisões corrigidos, 4 suavizações, 8 acréscimos de completude, 1 ajuste de contexto externo e 1 correção de metadado. Um parágrafo foi dividido (o da diferença entre valor nominal e sorteios); a matéria passou de 46 para 47 parágrafos de texto e de 5.995 para 6.252 palavras, com nenhum parágrafo acima de 160 palavras.
- Nenhum número central (frações do núcleo, campos, frações de liberação, pressões, contagens de sorteios) estava trocado: os erros encontrados são de atribuição, de precisão de termo, de citação cortada e de generalização.
- Validadores ao fim da checagem: materia APROVADO (6.252 palavras, 47 parágrafos, 5 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO (5 figuras). O campo estimativa_palavras de editorial.json foi regravado com 6.252.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. P27. Estava: "a pressão magnética nominal cai cerca de sete vezes, por exemplo de 1,28 × 10⁻³ para 1,78 × 10⁻⁴ pascal em 55 Cancri e, segundo cálculo da reportagem." Ficou: "a pressão magnética nominal cai de sete a pouco mais de oito vezes, pelas contas da reportagem sobre uma das tabelas do artigo; em 55 Cancri e, ela vai de 1,28 × 10⁻³ para 1,78 × 10⁻⁴ pascal." Motivo: os dois valores de pressão estão impressos na Tabela 5a (p. 35) e não são conta da reportagem; a razão vai de 7,06 (LHS 1140 b) a 8,23 (HD 219134 b), de modo que "cerca de sete vezes" subestimava os dois planetas de HD 219134.
2. P14. Estava: "com 94,9% e 93,2% do metal do planeta guardados no núcleo." Ficou: "do ferro do planeta". Motivo: a grandeza é a fração do ferro total que vai para o núcleo (f_Fe^core = 0,949 e 0,932; p. 9; Tabela 4b, p. 32), não a do metal.
3. P6. Estava: "Trabalhos de Olson e Christensen, citados por Hart, indicam que a intensidade do campo cresce aproximadamente com a raiz cúbica do fluxo de empuxo, a força que faz o fluido quente subir, e que a rotação ajuda a moldar a forma do campo." Ficou: "Trabalhos de Olson e Christensen e do próprio Christensen [...] do fluxo de empuxo, ligado à força que faz o fluido quente subir [...]". Motivo: a frase sobre a rotação vem de Christensen (2010), não de Olson e Christensen (2006) (p. 2); fluxo de empuxo não é uma força.
4. P37. Estava: "Com a fração do núcleo fixa, o controle P3 dá 77,5% a 55 Cancri e, contra 26,4% no C1." Ficou: "Na lei A0, o controle P3, que, como o C1, mantém fixa a fração do núcleo dentro de cada modelo, dá 77,5% a 55 Cancri e, contra 26,4% no C1." Motivo: o artigo diz que P3 e C1 mantêm os dois a fração do núcleo fixa (é isso que torna a comparação limpa), e os valores são da lei A0, embora o parágrafo trate da lei F1 (p. 11; Tabela 6a, p. 39).
5. P44. Estava: "e a falta do código e dos sorteios 'limita a reprodutibilidade'." Ficou: "e entradas de incerteza incompletas, somadas à falta do código original e dos sorteios, 'limitam a reprodutibilidade'." Motivo: a citação cortava uma das causas que a frase original enumera ("Incomplete uncertainty inputs and unavailable original code and draw arrays limit reproducibility", p. 8).
6. P2. Estava: "Nenhum campo de exoplaneta foi medido, e o modelo supõe [...]". Ficou: "Nenhum campo de exoplaneta foi medido no trabalho [...]". Motivo: lida como afirmação geral, a frase ficaria errada; o próprio artigo cita uma estimativa indireta do campo de um exoplaneta por interação estrela-planeta (Revilla et al. 2026, sobre GJ 436; p. 12 e referências).
7. P23. Estava: "os corpos do Sistema Solar aparecem alinhados sobre as retas". Ficou: "sobre a reta contínua da lei A0". Motivo: na figura do momento magnético (p. 18), Marte, Mercúrio e Ganimedes ficam sobre a reta contínua (A0), abaixo da tracejada (F1); só a Terra fica no cruzamento.
8. P19. Estava: "a composição solar dos seis planetas passou ao campo do piroxenito". Ficou: "a composição solar escalonada dos seis planetas". Motivo: é a composição "scaled-solar" imposta, não a solar (p. 9; Tabela 4c, p. 33).
9. P45. Estava: "O trabalho teve apoio do programa NASA Rhode Island Space Grant". Ficou: "teve apoio, em parte, do programa". Motivo: "supported in part by" (p. 12).
10. P25. Estava: "Um vento dez vezes mais forte aproxima a magnetopausa a cerca de 68% da distância anterior; cem vezes mais forte, a uns 46%." Ficou: acrescido "pelas contas da reportagem". Motivo: as duas porcentagens são conta da redação (raiz sexta), não estão na fonte; o fator 64 da frase seguinte está no artigo (p. 11).

### Suavização

11. P8. Estava: "como Hart registra com uma longa lista de estudos". Ficou: "como Hart registra citando vários estudos". Motivo: são quatro referências (p. 1).
12. P12. Estava: "que diz ter filtrado e selecionado exoplanetas rochosos 'interessantes', sem a pretensão de um levantamento." Ficou: "[...] 'interessantes'; é uma seleção, não um levantamento." Motivo: o artigo não fala em pretensão; a caracterização é da reportagem e fica como tal (p. 3).
13. P13. Estava: "Os seis planetas de Kepler-11, de densidade baixíssima". Ficou: "de densidade baixa". Motivo: o artigo diz "low densities" (p. 10; Tabela 3b, p. 27).
14. P43. Estava: "e mundos-oceano que mantêm água líquida com pouca troca com o manto." Ficou: "e alguns mundos-oceano capazes de manter água líquida com pouca troca com o manto." Motivo: "some waterworlds can retain liquid water with little mantle exchange" (p. 12).

### Completude

15. P12. Acrescentado: massa de Kepler-442b, 2,36 massas terrestres, com incerteza de 0,5 massa terrestre (inferida), e raio adotado de 1,34 raio terrestre (Tabela 3a.1, p. 25). A matéria dava massa e raio dos outros oito planetas, mas não deste.
16. P13. Acrescentado: o sinal de 162 dias é de tau Ceti e e corresponde a 3,93 massas terrestres; o de 636 dias é de tau Ceti f; entre os oito casos de comparação, tau Ceti f tem a menor razão nominal entre pressão do vento e pressão magnética, condicionada ao sinal disputado e ao raio inferido (p. 4 e p. 9). Para manter o parágrafo abaixo de 160 palavras, saíram a frase "Os candidatos tau Ceti e e tau Ceti f têm sinais contestados" (o conteúdo ficou na frase seguinte) e o adjetivo "de altíssima precisão" aplicado ao ESPRESSO.
17. P31. Acrescentado: nos modelos químicos, de C1 a C3, a fração do núcleo fica fixa nos sorteios, porque variá-la à parte quebraria o balanço de massa (p. 7). Sem isso, o texto dava a entender que todos os modelos sorteavam a fração do núcleo.
18. P32. Acrescentado: nos três planetas de TRAPPIST-1, a mediana dos sorteios põe a magnetopausa entre 1,51 e 1,60 raio planetário, acima dos valores nominais, de 1,02 a 1,26 (p. 9).
19. P33 (parágrafo novo, separado do P32). Acrescentado: com o raio inferido de Proxima b, 65,4% dos sorteios deixam a magnetopausa acima da superfície, e a liberação nominal falha a partir do limite de 1,50 raio (p. 9; Tabela 5b, p. 37).
20. P35. Acrescentado: a 1,10 raio, Kepler-442b liberou os 20.000 sorteios e HD 219134 c perdeu cinco, embora as duas frações arredondem para 1,000 (p. 11; Tabela 6c, p. 42).
21. P37. Acrescentado: Kepler-442b ganha 39 liberações na lei F1 "apesar do campo nominal um pouco mais fraco" (13,74 contra 13,92 microteslas; p. 9; Tabela 1b, p. 10).
22. P39. Acrescentado: os maiores desvios dos testes de semente e de 100.000 sorteios ocorreram em TRAPPIST-1f, no C1, a 1,10 raio (p. 9); no C1, o teste de densidade rejeitou quatro sorteios de HD 219134 c e dois de HD 219134 b, que não contam como fracassos (p. 9; Tabela 2b, p. 22; notas da Tabela 6, p. 46).

### Contexto externo acrescentado

23. P28. Estava: "muito além da exobase, da ordem de 500 km". Ficou: "muito além da exobase, entre 500 e 1.000 km conforme a atividade do Sol". Motivo: a altitude da exobase terrestre varia de cerca de 500 a 1.000 km com a atividade solar; o número único puxava para o limite inferior (confirmado por busca, ver seção 3).

### Metadados

24. editorial.json. Estava: "estimativa_palavras": 5995. Ficou: 6252 (contagem do validador depois das correções).
- fonte.json conferido sem alteração: título, autor único, afiliação, identificador v1 [astro-ph.EP], envio em 16 de dezembro de 2026 às 20h31min49 UTC, DOI 10.48550/arXiv.2612.27503, licença CC BY-NC-ND 4.0 (link do registro do arXiv), 47 páginas, 5 figuras, financiamento 80NSSC20M0053 e subprêmio 00002512 (p. 12).

## 3. Contexto externo mantido (não está na fonte)

Alto grau de confiança (conhecimento consolidado; conferido contra conhecimento de referência e coerente com a fonte):

- P1: magnetopausa terrestre a cerca de dez raios terrestres no lado diurno; vento solar a centenas de km/s; auroras ligadas às partículas que atravessam a magnetosfera.
- P2: arXiv como repositório público de artigos.
- P5: núcleo externo líquido a partir de quase 3 mil km de profundidade (cerca de 2.900 km); campo de superfície da Terra de cerca de 25 microteslas no equador a 65 perto dos polos.
- P8: massa por velocidade radial ou por variação dos horários de trânsito; raio pelo trânsito (os métodos aparecem como siglas RV e TTV nas abreviações do artigo, p. 12).
- P9: ferro, magnésio e silício como elementos que se condensam em alta temperatura.
- P10, P11 e P47: tipos espectrais, temperaturas das estrelas (5.172 K e 2.566 K), distâncias, período de 55 Cancri e e temperatura de equilíbrio de 1.958 K, do NASA Exoplanet Archive (consulta de 25 de dezembro de 2026 feita pela coordenação); Kepler-442b descoberto pelo telescópio Kepler (campo de descoberta do mesmo catálogo); Sol mais quente que 5.172 K (cerca de 5.772 K).
- P11: TRAPPIST-1 com sete planetas; primeiro nome de E. Agol (Eric).
- P13: ESPRESSO como espectrógrafo do Very Large Telescope, do ESO, no Chile.
- P14: núcleo da Terra com cerca de um terço da massa do planeta.
- P18: peridotito dominado por olivina; piroxenito por piroxênios.
- P21: raio do núcleo terrestre de cerca de 3.480 km.
- P24: unidade astronômica de cerca de 150 milhões de km.
- P25: equilíbrio de pressões descrito por Chapman e Ferraro nos anos 1930.
- P30: método de Monte Carlo criado em Los Alamos nos anos 1940 por Ulam, von Neumann e Metropolis, entre outros, com nome tirado do cassino de Mônaco.
- P31: previsão do tempo por conjunto com dezenas de rodadas.
- P39: intervalo de Clopper–Pearson proposto em 1934.
- P40: correlação de Spearman entre −1 e 1.
- P41: explicação de reconexão magnética e do regime sub-alfvênico (sem onda de choque; o artigo cita as asas de Alfvén, p. 12).
- P42: Ganimedes como maior lua de Júpiter; magnetização da crosta marciana mapeada pela Mars Global Surveyor no fim dos anos 1990 (a magnetização remanescente em si está na Tabela 3b.4, p. 29).
- P46: PREM publicado por Dziewonski e Anderson em 1981, a partir de dados sísmicos.
- P7: a barreira magnética induzida de Vênus, que parecia contexto externo, está na fonte (Tabela 3b.4, p. 29: "induced magnetosphere").
- P20: o artigo da Nature de 2009 de Christensen e colaboradores está na lista de referências (p. 13); o resumo do resultado é a tradução do título.

Alto a médio, confirmado por resumo de busca na web (sem leitura da página de origem):

- P28: exobase terrestre entre cerca de 500 e 1.000 km, conforme a atividade solar.
- P11: anãs M como cerca de três em cada quatro estrelas (estimativas de 70% a 80% na vizinhança solar).
- P46: SWMF desenvolvido no Center for Space Environment Modeling da Universidade de Michigan.
- P45: primeiro nome de J. I. Zuluaga (Jorge I. Zuluaga, autor do artigo de 2013 no Astrophysical Journal, volume 770).

Médio:

- P4: definição de super-Terra entre uma e cerca de dez massas terrestres; algumas definições usam limites um pouco diferentes.
- P45: "Medir o campo de um exoplaneta rochoso continua fora de alcance direto." É avaliação da reportagem. Não há medição direta conhecida para planeta rochoso, e o artigo só cita estimativa indireta para GJ 436 b, que não é rochoso (p. 12).

## 4. Pendências para o editor humano

1. Estágio de publicação: preprint v1, sem revisão por pares e sem revista indicada. Uma nova versão ou a publicação em revista pode mudar números e texto. O cabeçalho do PDF diz "Draft version December 18, 2026", data diferente do envio (16 de dezembro); a matéria usa a data de envio.
2. Licença das figuras: CC BY-NC-ND 4.0. As cinco entram inteiras, sem painel separado nem retoque. A cláusula NC (uso não comercial) pode conflitar com uso comercial da newsletter; a decisão é do editor.
3. Leituras de gráfico (qualitativas, coerentes com as tabelas):
   - P23: pontos do Sistema Solar sobre a reta contínua; Terra no cruzamento das leis.
   - P27: triângulos de TRAPPIST-1 à direita do zero.
   - P35: cinco primeiros planetas "amarelos", Proxima b como faixa mais escura, "a queda acelera".
   - Legenda da primeira figura: cores dos grupos.
   Nenhum valor numérico da matéria foi tirado de gráfico.
4. Inconsistências e lacunas da própria fonte:
   - O raio de referência de 3.850 km é rotulado com o símbolo da Terra, mas descrito só como normalização herdada do modelo de origem, e é maior que o núcleo terrestre real (cerca de 3.480 km); a matéria não o chama de raio do núcleo da Terra (P21).
   - Nome da ferramenta de IA: "GPT-6" na seção 2.10 e "GPT-6 Pro" nos agradecimentos (p. 8 e p. 12).
   - Data S1–S20, código original e planilhas não acompanham o PDF; várias células das tabelas são derivadas ("d") ou extraídas de gráficos (Tabela 2, p. 24).
   - tau Ceti e e f têm massa e raio idênticos (Tabela 3, p. 25).
   - Erros de digitação no resumo e na introdução, não reproduzidos.
5. Inferências da redação a validar:
   - P15: "O erro pode estar na massa, no raio, na densidade suposta para o núcleo ou na química atribuída ao planeta" (o artigo só diz que a violação "não identifica qual entrada falhou", p. 10).
   - P36: o campo de Kepler-442b "fica no meio da tabela", ordenação da Tabela 1b feita pela reportagem.
   - P34: "o vento ganha acesso mais direto à atmosfera" nas calotas. O artigo avisa que as estatísticas de campo aberto não são eficiências de transmissão de partículas (Tabela 6, p. 46).
   - P45: "O novo trabalho acrescenta a amarração entre a química da estrela, o orçamento de ferro e o tamanho do núcleo" é avaliação da reportagem.
   - P12: "é uma seleção, não um levantamento" é caracterização da reportagem.
6. Contexto confirmado só por resumo de busca: os quatro itens listados na seção 3 (exobase, fração de anãs M, SWMF, nome de Zuluaga).
7. Conversões de distância (parsecs para anos-luz, 1 pc = 3,26156 anos-luz) são contas da reportagem e não levam a marca "pelas contas da reportagem" no texto (P1, P10, P11, P47); padrão das edições anteriores, a critério do editor.
8. Dados da fonte deixados de fora por escolha de espaço:
   - coordenadas minerais de 55 Cancri e (olivina/ortopiroxênio/clinopiroxênio de 0,549/0,352/0,099 para 0,432/0,485/0,082, p. 9);
   - medianas das calotas a dois raios no C1 de TRAPPIST-1f e g, apoiadas em só 185 e 277 sorteios (p. 9);
   - frações de P2 e P3 nos demais planetas (Tabela 6a);
   - pressão magnética corrigida de Kepler-11 f (1,72 × 10⁻⁶ Pa) e log E de −1,730 (p. 9);
   - mediana de 1,162 da margem de Proxima b com a exobase de 200 km (p. 9);
   - menção ao índice SEPHI 2.0 (p. 12);
   - a frase "Observational confidence, dynamo likelihood, and habitability require separate evidence" (p. 8).
9. Versão conferida: arXiv:2612.27503v1 (única versão no registro), PDF de 47 páginas. Nenhum endereço foi recusado nesta etapa; iopscience.iop.org e www.pnas.org não foram usados.
10. Contexto externo acrescentado pela revisão de texto, depois da checagem (não está na fonte). Foi conferido na auditoria final contra conhecimento de referência, sem busca na web, com grau de confiança alto. Numeração da versão final:
   - P5: ímã de geladeira com “alguns milhares” de microteslas junto à face (valor típico de referência, da ordem de 5 militeslas);
   - P25: ar ao nível do mar com uns 100 mil pascals;
   - P30: 1 bar “praticamente” igual a essa pressão;
   - P46: ciclo de atividade de 11 anos do Sol;
   - P10: estrela G8 “da mesma classe do Sol” e kelvin como graus acima do zero absoluto;
   - P11: anã ultrafria definida como “as anãs vermelhas menores e mais frias”; é uma simplificação, porque a categoria também abrange anãs marrons, que a matéria não cita;
   - explicações curtas de mini-Netuno (P12), da origem da barreira induzida de Vênus (P7), de magnésio-wüstita e piroxênios (P19), de equação de estado e ferro férrico (P42), de intemperismo de silicatos e fotossíntese oxigênica (P44) e de Python (P45).
11. Atualização do item 5, na numeração da versão final:
   - a caracterização da amostra (antigo P12, hoje P12) passou a “Os nove formam uma seleção, sem valor de levantamento estatístico”; continua caracterização da reportagem;
   - a avaliação sobre o que o trabalho acrescenta (antigo P45, hoje P46) passou a vir marcada no texto: “Na leitura da reportagem”;
   - a inferência sobre onde pode estar o erro de L0 (antigo P15, hoje P16) ganhou “Em tese”.

## 5. Contas refeitas

- Pressão nominal do vento, em múltiplos da referência terrestre de 2,0 × 10⁻⁹ Pa: Kepler-442b, 2,39 × 10⁻⁸ ÷ 2,0 × 10⁻⁹ = 11,95, ou seja, cerca de 12 (também 2 ÷ 0,409² = 11,96); TRAPPIST-1e, 2,34 × 10⁻⁴ ÷ 2,0 × 10⁻⁹ = 117.000 (também 100 ÷ 0,02925² = 116.882). Confere com "cerca de 12" e "uns 117 mil" (P1, P24).
- Período de 55 Cancri e: 0,7365 × 24 = 17,68 horas, umas 17,7 horas (P10).
- Distâncias: 12,5855 × 3,26156 = 41,0 anos-luz; 6,53127 × 3,26156 = 21,3; 365,965 × 3,26156 = 1.193,6 (cerca de 1.190); 14,9861 × 3,26156 = 48,9 (uns 49); 1,30119 × 3,26156 = 4,24 (cerca de 4,2); 12,4299 × 3,26156 = 40,5 (P10, P11).
- [Fe/H] = +0,37: 10^0,37 = 2,34, cerca de 2,3 vezes a proporção solar (P17).
- Expoentes das leis: 2^(11/3) = 12,70; 2³ = 8 (P21).
- Campo de 55 Cancri e: 21,17 ÷ 56,74 = 0,373, cerca de 37% (P22).
- Pressão magnética, B²/(2μ₀) com μ₀ = 4π × 10⁻⁷: 56,74 µT dá 1,281 × 10⁻³ Pa e 21,17 µT dá 1,783 × 10⁻⁴ Pa, iguais à Tabela 5a. Razões L0/A0 ÷ C1/A0 pela Tabela 5a: Kepler-442b 7,08; HD 219134 c 8,21; HD 219134 b 8,23; 55 Cancri e 7,19; LHS 1140 b 7,06; Proxima b 7,09; TRAPPIST-1g 7,07; f 7,08; e 7,08. Daí "de sete a pouco mais de oito vezes" (P27).
- Raiz sexta: 10^(−1/6) = 0,681, cerca de 68%; 100^(−1/6) = 0,464, uns 46%; 2⁶ = 64 (P25).
- Kepler-11 f: 2,49⁶ = 238,3; log₁₀ 238,3 = 2,377, ou 2,38 ordens de grandeza (P26).
- Limites de TRAPPIST-1e: 0,920 × 6.371 km = 5.861 km; 1% disso dá 58,6 km, cerca de 59 km; valores também impressos na Tabela 3b.2 (p. 28) (P28).
- Terra a dois raios: 2 × 6.371 − 6.371 = 6.371 km de espessura (P28).
- Exobase de Proxima b: 0,0308 × 1,020 × 6.371 km = 200 km, coerente com ξ = 1,0308 (P29).
- Calotas: 1 − cos θ = 0,112 dá θ = 27,4°, contra 27,3° na Tabela 6c (diferença de arredondamento da mediana); 1 − cos θ = 0,470 dá θ = 58,0° (P34).
- Dipolo reduzido: 0,3^(1/3) = 0,669, cerca de 67%; 0,1^(1/3) = 0,464, uns 46% (P38).
- Queda absoluta a dois raios: HD 219134 b, 0,79615 − 0,39494 = 0,40121, cerca de 40 pontos percentuais; é a maior dos nove (55 Cancri e 0,397; LHS 1140 b 0,379; HD 219134 c 0,287) (P36).
- Largura da faixa central: 10^0,227 = 1,69, um fator de cerca de 1,7; 10^0,341 = 2,19 para Proxima b (não usado no texto). Faixa de pressão log-uniforme de duas décadas: 0,68 × 2 ÷ 6 = 0,227 dex; de três décadas: 0,68 × 3 ÷ 6 = 0,34 dex, coerente com a Tabela 5c (P40).
- Semente: 0,01085 = 1,085 ponto percentual, "pouco mais de um ponto percentual" (P39).
- TRAPPIST-1e na lei F1: 71 ÷ 20.000 = 0,355% (o resumo arredonda para 0,4%); 468 ÷ 20.000 = 2,34% (P37).

## 6. Figuras

- fig01 (página 17, primeira figura do artigo). A imagem traz os quatro painéis inteiros, a legenda de cores e a lista numerada dos 22 corpos. A legenda em português confere com o original e com a imagem: massa contra raio com curvas de densidade; ferro no núcleo da linha de base contra o índice litológico, com a linha de 100%; magnésio/silício contra o índice; curvas da fração do núcleo para as três partições de ferro. Ressalva menor: tau Ceti e e f aparecem sobrepostos, e o ponto visível é laranja (sinal desfavorecido); o amarelo do candidato controverso só aparece na legenda de cores. Marcador depois do P18, entre a litologia (P18) e o painel de sensibilidade (P19): posição correta.
- fig02 (página 18). Inteira, com os três painéis. A legenda confere: frações do núcleo com círculos, quadrados e triângulos; momento contra raio do núcleo com as duas retas cruzando em 3.850 km; corpos do Sistema Solar como valores do modelo; campo equatorial em microteslas. Marcador depois do P22 (queda dos campos), antes do P23, que descreve o gráfico do momento: posição correta.
- fig03 (página 19). Inteira, com os três painéis. A legenda confere: setas de L0 para C1 nas duas leis; faixa de 16 a 84% equivalente a 68% dos sorteios; à direita do zero, magnetopausa abaixo da superfície; eixo superior em raios planetários; barra longa de Kepler-11 f no painel de correções. Marcador depois do P26, que anuncia "a figura a seguir", e antes do P27, que descreve as setas e os triângulos: posição correta.
- fig04 (página 20). Inteira, com os quatro painéis e a barra de cor. A legenda confere: margem a 1,10 raio com a linha tracejada em 1; mapas das frações nos seis limites, do amarelo (todos) ao azul-escuro (nenhum); calotas abertas do dipolo ideal; queda da fração com o limite para Proxima b e TRAPPIST-1. Marcador depois do P34 (calotas), antes do P35 (mapas de cor): posição correta.
- fig05 (página 21). Inteira, com os dois painéis, a legenda de símbolos e a nota de rodapé da figura. A legenda confere: seis combinações a dois raios, com barras de Clopper–Pearson; caso C1/F1 com o dipolo a 100%, 30% e 10%, e só Kepler-442b acima de zero a 10%. Marcador depois do P37 (troca de lei a dois raios), antes do P38 (amplitude do dipolo) e do P39 (barras de erro): posição correta.
- Créditos: os cinco usam "Crédito: Hart (2026), preprint sem revisão por pares, arXiv:2612.27503 · CC BY-NC-ND 4.0", conforme a ficha. Nenhuma legenda cita figura ou tabela pelo número do artigo. As cinco imagens foram renderizadas inteiras do PDF, sem separar painéis, e a imagem de destaque do post de origem não foi usada. Nenhuma alteração em figuras.json.

## 7. Rodadas finais

Auditoria final feita em 25 de dezembro de 2026, depois da revisão de texto. Base da conferência: o PDF integral do preprint arXiv:2612.27503v1 e o texto extraído dele.

### Numeração e contagens

- Os números de parágrafo (P N) e as contagens das seções 1 a 6 vêm da versão conferida na checagem: 6.252 palavras, 47 parágrafos e 5 figuras.
- A revisão de texto dividiu o antigo P13, o dos grupos de comparação, em dois: o novo P13 trata de tau Ceti, e o novo P14, de Kepler-11 e do Sistema Solar.
- Do antigo P14 em diante, some 1 para achar o parágrafo na versão final (o antigo P47 virou o P48).
- Os itens 10 e 11 da seção 4 e esta seção usam a numeração final.

### O que a revisão de texto mudou e a conferência dessas frases

- Alcance da revisão: mexeu em 45 dos 47 parágrafos, em 72 trechos. Só o antigo P34 (calotas, hoje P35) e o antigo P46 (PREM e SWMF, hoje P47) ficaram intactos.
- Tipo das mudanças: frases longas divididas, “cerca de” trocado por “uns”, “perto de” ou “aproximadamente”, ordem de alguns elementos invertida e explicações curtas para o leitor leigo.
- Volume: a matéria passou de 6.252 para 6.655 palavras e de 47 para 48 parágrafos, todos abaixo do teto de 185 palavras do validador (o maior, o P32, tem 164).
- Método: comparei com a fonte cada trecho alterado que contém número, unidade, nome, data, citação, relação de causa ou grau de certeza.
- Números: nenhum número mudou de valor.
- Reordenações conferidas, pares mantidos:
  - P16: razões de ferro de 1,338, 1,079 e 1,261 para HD 219134 c, Kepler-442b e 55 Cancri e (Tabela 4b);
  - P23: raios do núcleo de 3.406 para 2.608 km em TRAPPIST-1e e de 7.580 para 5.793 km em 55 Cancri e (Tabela 5a);
  - P36: a frase dos limites de TRAPPIST-1 (1,05, 1,25 e 1,50 raio), que mudou de parágrafo, continua presa à versão de partida (p. 9).
- Arredondamentos que mudaram de forma e continuam certos:
  - “12,7 vezes”, sem o “cerca de”: 2 elevado a 11/3 dá 12,70;
  - “quase 12 vezes”: a conta dá 11,95;
  - “perto de 46%”: a conta dá 46,4%.
- Frases novas ou reescritas que conferem com a fonte:
  - P9: “balizam até que ponto a química da estrela permite deduzir, de forma direta, a composição do planeta” traduz melhor “guardrails on how directly stellar abundances can be used to infer overall planetary composition” (p. 2) do que a versão anterior;
  - P14: “Esses cinco corpos ficam fora dos sorteios” corresponde a “Solar System controls are unsampled” (p. 8);
  - P22: “sem dar mais peso a uma que a outra e sem esgotar as possibilidades” corresponde a “unweighted, nonexhaustive cases” (p. 8);
  - P30: “A conta deixa de fora a coroa de oxigênio quente” corresponde a “excludes extended coronae” e a “beneath the extended hot-O corona” (p. 8 e 9);
  - P34: a definição do percentil 16 está correta;
  - P38: “permite isolar o tamanho do núcleo das diferenças de amostragem” corresponde a “P2 also varies CMF, so its comparison with C1 mixes the effects of core size and sampling” (p. 11);
  - P41: “entre os percentis 16 e 84” corresponde a “16th–84th percentile width” (p. 9).
- Grau de certeza:
  - P4: “nenhum deles diz se há ar ou água nesses mundos” mantém a cautela de “nada dizem sobre ar, oceanos ou vida”;
  - P16: “Em tese” deixa clara a hipótese;
  - P46: a avaliação da reportagem passou a vir marcada no texto.
- Três trechos mudaram de sentido na revisão e foram corrigidos:
  1. P10. A divisão da frase fez o “lhe” de “O catálogo de exoplanetas da NASA lhe atribui temperatura de equilíbrio de 1.958 kelvins” apontar para a estrela, que tem 5.172 K. A temperatura de equilíbrio é a do planeta. Ficou: “O catálogo de exoplanetas da NASA atribui ao planeta temperatura de equilíbrio de 1.958 kelvins”.
  2. P25. A frase inserida sobre o ar ao nível do mar (uns 100 mil pascals) ficou entre a pressão de referência do vento, de 2 nanopascals, e “O autor multiplica esse valor por um peso”. Com isso, “esse valor” passou a apontar para a pressão do ar. Ficou: “O autor multiplica os 2 nanopascals por um peso”. A conta descrita é a diluição pelo inverso do quadrado da distância, com pesos por tipo de estrela (p. 8).
  3. P32. A revisão trocou “uma nota do artigo avisa que a fração” por “uma das notas avisa que a liberação”, aplicando à liberação nos seis limites uma nota que trata de outra fração: a dos sorteios com a magnetopausa acima da superfície (notas da Tabela 5b, p. 37). Ficou: “uma nota do artigo avisa que uma fração desse tipo, a dos sorteios com a magnetopausa acima da superfície, “não é uma probabilidade de sobrevivência atmosférica ou de habitabilidade””. A ideia geral, de que liberação não é sobrevivência nem habitabilidade, está no resumo e nas conclusões (p. 1 e 12).
- Contexto externo: o que a revisão acrescentou está no item 10 da seção 4.
- Figuras e editorial: a revisão mexeu nas cinco legendas, num texto alternativo (fig02) e na linha fina de editorial.json. Nenhuma mudança alterou o sentido. A linha fina trocou “vê a magnetopausa recuar” por “põe a magnetopausa mais perto do solo”; agora diz o certo, porque a magnetopausa se aproxima da superfície.

### Auditoria da postagem curta e do kit

- O que foi conferido:
  - cada número, nome, data e citação de post-blog.md e de kit.json, contra a matéria e a fonte: título SEO, alternativos, linha fina, meta-descrição, manchete e parágrafos do meta-texto, chamada e briefing;
  - números: 40% a 52% para 17% a 20%; 63% a 66%; 56,74 para 21,17 e 25,57 para 9,60 microteslas; 66,1% para 26,4% e 55,1% para 17,3%; 79,6% para 39,5%; 9,67% para 0,135% (27 sorteios); 99,93% para 99,30%; 16,9%; 0,4% para 2,3%; 34,1% contra 99,5%; 4,2 anos-luz; umas 117 mil vezes; 46%; 20.000 sorteios; 16 de dezembro de 2026. Todos batem.
- Também conferido:
  - as duas citações da postagem são traduções fiéis do resumo (p. 1);
  - o estágio está certo: preprint sem revisão por pares, enviado em 16 de dezembro, sem “publicado”;
  - o link do “Saiba mais” é o DOI de fonte.json;
  - a palavra-chave “escudo magnético” está no título SEO, na meta-descrição e no lide, e as quatro secundárias estão no texto;
  - nenhuma frase apresenta simulação como observação, e não há “descobriu” nem “comprovou”;
  - os termos técnicos vêm explicados na primeira vez;
  - o briefing aponta os parágrafos certos (antes dos parágrafos 1, 8 e 13).
- Correções:
  1. post-blog.md, sexto parágrafo: “o núcleo pedia mais metal do que o planeta inteiro teria” → “mais ferro”. A grandeza é o ferro do núcleo comparado ao ferro total do planeta; a matéria recebeu a mesma correção na checagem (item 2).
  2. kit.json, primeiro título alternativo: aspas retas em 'ímã' → curvas, ‘ímã’.
  3. kit.json, segundo título alternativo: tinha 79 caracteres, acima do teto de 75 do prompt 03. Ficou “Núcleos menores deixam nove exoplanetas mais expostos ao vento em simulação” (75).
  4. kit.json, meta-descrição: “quando a simulação conserva o ferro do núcleo” → “quando a simulação fecha a conta do ferro”. O que se conserva é o ferro do planeta; o do núcleo é justamente o que diminui.

### Metadados

- tags_blog (editorial.json) e tags_maiusculas (kit.json): idênticas, 30 itens, todos em maiúsculas, sem repetição.
- seo.contagem_palavras e seo.contagem_paragrafos (826 e 18): iguais aos números do validador.
- estimativa_palavras: 6.655 → 6.669, contagem do validador depois das correções desta auditoria.
- fonte.json: tem veiculo_curto (“arXiv · preprint”) e licenca_curta, ambos publicáveis.
- Créditos das cinco figuras: trazem autor, ano, estágio, identificador e licença.
- Nenhuma legenda, nem a matéria, nem a postagem cita figura ou tabela pelo número do artigo.
- Nenhum caminho de máquina nem anotação de trabalho nos arquivos da pasta, incluindo os metadados das imagens PNG.

### Alterado por último

- As três correções da matéria, a da postagem e as três do kit foram feitas nesta auditoria e conferidas contra a fonte pelo próprio auditor, sem uma segunda leitura independente. O mesmo vale para a regravação de estimativa_palavras.
- A postagem curta e o kit foram escritos depois da checagem; esta auditoria foi a primeira conferência dos dois.
- Nada mais mudou depois disso.

Estado final: reportagem com 6.669 palavras, 48 parágrafos e 5 figuras; corpo da postagem com 826 palavras e 18 parágrafos; 847 palavras ao todo, somando o intertítulo (5), a linha da revista (13) e o “Saiba mais” (3), dentro do teto de 850; os seis validadores (fonte, figuras, materia, editorial, kit e post) deram APROVADO, com 0 erro e 0 aviso cada.

Revisão final da edição: em 25 de dezembro de 2026, os sete achados confirmados pelos verificadores entraram; os três que tratavam do mesmo título alternativo foram aplicados numa troca só. (1) post-blog.md, parágrafo de fecho: “O próximo passo mais útil, segundo Hart, é trocar os limites genéricos por raios atmosféricos calculados para cada planeta e combiná-los com modelos do vento estelar de Proxima Centauri e de TRAPPIST-1” → “Para Proxima b e os planetas de TRAPPIST-1, o próximo passo mais útil, segundo Hart, é combinar modelos do vento estelar com raios atmosféricos calculados para cada planeta”. No artigo, o recorte vale para o passo inteiro, e “trocar os limites genéricos” era inferência da redação (seção 5, p. 12: “For Proxima b and TRAPPIST-1, the most useful next step is to pair stellar wind models with atmospheric radii calculated for each planet”); agora a postagem diz o mesmo que o P47 da reportagem; o parágrafo foi de 32 para 28 palavras. (2) post-blog.md, sétimo parágrafo: “cai no campo do peridotito, rocha rica em olivina” → “cai na classe de rocha chamada peridotito”, porque a olivina ficava sem explicação (prompt 03, etapa 1) e o artigo classifica a rocha só pela razão (FeO + MgO)/SiO2 (p. 4); nas coordenadas minerais da Tabela 4a (p. 30 a 32), a composição solar escalonada dos seis planetas dá mais ortopiroxênio que olivina (0,241/0,653/0,106); o parágrafo foi de 51 para 49 palavras. (3) materia.md, P25 (pressão do vento): “UA” → “ua” nas três ocorrências (na definição, em “0,409 ua” e em “0,02925 ua”), a mesma sigla da 06 desta edição, como pede a coordenação; a contagem não muda. (4) kit.json, primeiro título alternativo: “Conta do ferro encolhe núcleos e enfraquece o ‘ímã’ de nove exoplanetas” → “Conta do ferro encolhe núcleos e enfraquece 'ímã' simulado de 9 exoplanetas” (75 caracteres). A analogia volta às aspas simples retas que formatos.md (§9) pede para o título SEO, que o alternativo substitui no blog, o que desfaz a correção 2 da auditoria acima. O título também ganha “simulado”, porque nenhum campo foi medido e o modelo supõe dínamo ativo (resumo, p. 1: “Assuming an active dynamo” e “the modeled fields”); para caber no teto de 75 caracteres, saiu o artigo “o” e “nove” virou “9”. (5) figuras.json, fig05, legenda_pt: a frase do painel (a), de 54 palavras, virou duas, de 17 e 34 (“…de interior e lei de campo. Círculos marcam a versão de partida; quadrados, os controles P2 e P3; e triângulos, o modelo que conserva o ferro…”), sem mudar o conteúdo (legenda da Figure 5, p. 21); a legenda foi de 99 para 96 palavras. (6) kit.json, seo.contagem_palavras: 826 → 820, o número do validador; seo.contagem_paragrafos continua 18, e estimativa_palavras continua 6.669. (7) fonte.json: regravado com a quebra de linha que faltava no fim (formatos.md, §1), sem outra mudança. As trocas foram conferidas contra a fonte pelos verificadores da revisão, mas a aplicação não teve nova leitura independente.

Estado final: reportagem com 6.669 palavras, 48 parágrafos e 5 figuras; corpo da postagem com 820 palavras e 18 parágrafos; 841 palavras ao todo, somando o intertítulo (5), a linha da revista (13) e o “Saiba mais” (3), dentro do teto de 850; os seis validadores (fonte, figuras, materia, editorial, kit e post) deram APROVADO, com 0 erro e 0 aviso cada.
