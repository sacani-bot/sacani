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
