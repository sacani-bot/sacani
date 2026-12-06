# VERIFICAÇÃO — matéria 07, ExoMOD II (TTVs no Kepler)

Checagem feita em 6 de dezembro de 2026 contra o PDF integral (arXiv:2608.28550v1, 38 páginas), a página do arXiv salva (abs.html), o post do Astrobiology.com e o PDF da Parte I (arXiv:2608.28548v1). Páginas citadas = numeração impressa no PDF. As 13 figuras foram abertas uma a uma e comparadas com as páginas 26 a 38.

## 1. Balanço

- Afirmações conferidas no texto: cerca de 290 (números, unidades, datas, nomes, afiliações, atribuições, relações de causa e 17 citações entre aspas), nos 45 parágrafos originais.
- Legendas conferidas: 13 (legenda_pt, alt, página, crédito), além de editorial.json e fonte.json.
- Resultado: nenhum número da fonte estava trocado. Foram feitas 9 correções no texto e 2 em legendas (seção 2), mais 14 acréscimos de dados que faltavam (seção 3).
- Todas as 17 citações diretas são tradução de frases existentes no artigo; uma delas teve a tradução ajustada.
- Contas refeitas e corretas: 12% ≈ um em oito; 66% ≈ dois em três; 260/2.339 ≈ um em nove; 687/1.441 = 47,7% ("quase metade"); 502/958 = 52,4% ("pouco mais da metade"); 1.591/2.761 = 57,6% ("quase seis em dez"); 291/873 = exatamente um terço; 15% a 18% ≈ um em seis; 1.000 min = 16,7 h; soma 1.591+657+327+129+45+12 = 2.761; 1846+180 = 2026; 1846+13 = 1859.
- Validação final: materia, editorial, figuras e fonte APROVADOS, sem avisos (6.096 palavras, 46 parágrafos, 13 figuras).

## 2. Correções (como estava → como ficou)

1. Duração da missão (sentido invertido). "soma 1.500 dias, quase toda a duração da missão" → "soma cerca de 1.500 dias, praticamente a duração inteira da missão". A fonte diz que o limite de 500 órbitas é ditado pelo período mínimo de 3 dias e pela duração da missão (pág. 10); 1.500 dias não é menos que a missão principal (cerca de quatro anos, perto de 1.460 dias).
2. Catálogo de Ofir (estatística mal atribuída). "as amplitudes e razões de períodos, separadas em 8 casos de sistemas duplos, 14 de triplos e 8 com quatro ou mais planetas, também passam com valores-p acima de 0,1" → "as amplitudes também passam, assim como as razões de períodos, estas separadas em 8 casos [...], com probabilidades acima de 0,1 no mesmo teste". Só as razões de períodos são separadas por multiplicidade, e o número citado é a probabilidade do teste de Kolmogorov-Smirnov (pág. 15; legenda da Fig. 11, pág. 36).
3. Exoluas (contexto externo desatualizado). "Nenhuma exolua está confirmada" → "Até hoje nenhuma exolua foi confirmada de forma consensual, os casos anunciados seguem como candidatos". Em 2026 houve anúncios de candidatas (HD 206893 B, em janeiro; CD-35 2722 B, em julho, com comunicado do ESO), tratadas pelas fontes como candidatas e com definição em disputa. Ver pendência 1.
4. Nome "tenda de circo". "Yahalomi e colegas deram à figura o nome de circus tent" → "O perfil, apontado por Yahalomi e colegas em 2025, aparece no artigo com o nome de circus tent". A fonte atribui o perfil a Yahalomi et al. (2025), mas não diz quem cunhou o termo (pág. 11; legenda da Fig. 2, pág. 27).
5. Ordem dos argumentos. "é o primeiro argumento a favor da tese dos autores" → "é o primeiro de dois argumentos adicionais a favor da tese dos autores". A fonte fala em "two additional supporting arguments" (pág. 11).
6. Verbo forte sem atribuição. "Ficam descartadas as distribuições de multiplicidade..." → "Ficam descartadas, concluem os autores, as distribuições de multiplicidade...". É conclusão do resumo ("thus ruling out", págs. 1-2); o corpo do texto é mais cauteloso (pág. 13).
7. Tradução de citação. "é, possivelmente, o primeiro passo necessário" → "é, pode-se dizer, o primeiro passo necessário". O original é "arguably" (pág. 18).
8. Termo do método. "ao menos um planeta detectável" → "ao menos um planeta detectado pelo modelo" ("model-detected planet", pág. 6).
9. Kepler. "para vigiar sem interrupção" → "para vigiar quase sem interrupção". O próprio artigo trata de trimestres sem observação (pág. 7).
10. Legenda fig01. "faixa em que o modelo quase não prevê sinais" → "faixa em que o modelo prevê poucos sinais". O M219 prevê 12% dos sinais abaixo de dez órbitas (pág. 10), e há pontos vermelhos nessa faixa.
11. Legenda fig02. "os sinais medidos (preto) acompanham as lonas" → "tendem a acompanhar as lonas" ("tend to follow", pág. 11).

Ajustes sem mudança de conteúdo: "Os dados reais só a acompanham em parte" → "só acompanham a tenda em parte" (clareza após inserção); a frase sobre as amplitudes do empilhamento superarem o máximo do ExoMOD passou do parágrafo das manchas para o seguinte, ao lado da Fig. 12, para manter os parágrafos no limite; estimativa_palavras em editorial.json atualizada de 5561 para 6096.

## 3. Acréscimos de completude (dados da fonte que faltavam)

1. TDVs não entram na análise, e por quê (nota 2, pág. 3).
2. A modelagem direta já fora usada por Mulders, Zhu e He, 2018 a 2021 (pág. 2).
3. Os quatro testes de Holczer et al. (2016), nomeados, e a exigência de variação astrofísica genuína (pág. 4).
4. Indício de correlação entre período e amplitude no modelo e a lei da amplitude máxima, cerca de 10⁻⁵ vez o quadrado do período normalizado (pág. 10 e nota 6).
5. Gráficos sem normalização não trazem informação nova; o amontoado aparece abaixo de 100 dias (pág. 10).
6. Como funcionava o indicador de Zhu et al. (2018), suas duas falhas e o uso só da condição geométrica (Apêndice A, págs. 20-21).
7. Detalhes do integrador: Swift de Levison e Duncan (1994), coordenadas de Jacobi, corretor de Wisdom, Holman e Touma (1996), rotina de trânsitos de Nesvorný et al. (2013), mesmo esquema do TTVFast, conferência de parâmetro de impacto e duração, apoio da divisão NAS (págs. 6-7 e 20). O trecho virou dois parágrafos.
8. Modelos-base e auxiliar não são comparáveis pelo fator de Bayes (págs. 8-9).
9. Quatro dos cinco KOIs anômalos estão no catálogo conjunto; removê-los seria irrelevante diante de 687 sinais (nota 3, pág. 5).
10. Previsões da hipótese das manchas: amplitude ligada à modulação rotacional e espectro de Fourier complexo (pág. 16).
11. Faseamento: atribuição a Kipping e Bakos (2018) e dependência da fase exata (págs. 17-18).
12. Períodos espúrios do teste de faseamento seguem o perfil rebatido e ficam abaixo de dez órbitas (pág. 18).
13. Do que dependeria um limite de detecção robusto (pág. 18).
14. Lista do que os modelos reproduzem: multiplicidade, períodos, raios, profundidades e durações (pág. 8).

Deixados de fora de propósito: a notação da nota 1 (multiplicidade do sistema e do planeta); o expoente do perfil de aliasing, impresso como +2 em três lugares, embora a curva da Fig. 3 decresça (o texto descreve a queda em palavras); os "11 casos" da linha do meio da Fig. 9, incompatíveis com o histograma; β_zipf < 0; resultados da Parte I alheios às TTVs (eta-Terra etc.).

## 4. Legendas e marcadores de figura

- As 13 imagens correspondem às Figs. 1 a 13 (págs. 26 a 38), com eixos e painéis completos. Páginas, rótulos, legendas originais e crédito conferem.
- Legendas corrigidas: fig01 e fig02 (itens 10 e 11 acima). As outras 11 estão fiéis à legenda original e à imagem.
- Marcadores: todos junto do parágrafo que trata da figura; nenhum foi movido. Ordem no texto: 1, 2, 3, 4, 5, 7, 6, 8, 9, 11, 12, 13, 10. A fig10 (catálogo de Ofir sem cortes) fica entre o parágrafo do faseamento e o que abre com "No catálogo de Ofir, examinado sem nenhum corte", que é o que a descreve; juntá-la à fig11 criaria duas figuras seguidas.

## 5. Contexto externo mantido (não está na fonte)

Confiança alta:
- Netuno: Galle, Observatório de Berlim, noite de 23 de setembro de 1846, carta de Le Verrier, menos de uma hora de busca, a menos de 1 grau da posição prevista. Confirmado por busca na web (APS News, NASA, Wikipedia).
- Kepler: lançamento em março de 2009, abertura de 0,95 m, mais de 150 mil estrelas, campo entre Cisne e Lira, fim da missão principal em maio de 2013 com a falha da segunda roda de reação, aposentadoria em 30 de outubro de 2018, mais de 2.600 planetas confirmados. Fatos consolidados; coincidem com a matéria 06 nos pontos em comum.
- TTVs propostas em 2005 em dois artigos independentes (Agol et al.; Holman e Murray, ambos citados na fonte) e observadas em 2010 no Kepler-9.
- DR25 como catálogo final e uniforme da missão principal; cadência longa de cerca de meia hora (a fonte diz 30 min).
- Ressonância 3:2 entre Netuno e Plutão; 24 quadros por segundo no cinema; limite de Nyquist.
- Kipping (2021): metade das exoluas teria TTVs de 2 a 4 ciclos por rebatimento. Confirmado no resumo do arXiv 2012.00764, via busca.
- Bertram Bitsch e André Izidoro (brasileiro); cenário de Izidoro et al. (2017) das cadeias ressonantes que se rompem. A fonte cita os dois trabalhos; os prenomes e a nacionalidade são de conhecimento geral.
- Le Verrier, 1859, anomalia de Mercúrio, Vulcano; relatividade geral, 1915.
- Netuno com menos de 7 raios terrestres; XRP = programa de pesquisa em exoplanetas da NASA.

Confiança média:
- Situação das exoluas em dezembro de 2026 (frase suavizada). Confirmada só por busca na web; os anúncios de 2026 são posteriores ao que conheço de memória.
- "Dicotomia do Kepler" como alvo do resultado: o termo não aparece na Parte II (a Parte I cita distribuições "dichotomous"); a ligação é leitura da redação, coerente com o resumo.
- "Um punhado de planetas sem trânsito [...] na década passada": os trabalhos citados são de 2011 a 2014 (pág. 3).

## 6. Pendências para o editor humano

1. Exoluas: reler a frase no dia da publicação. Parte da imprensa tratou a candidata de CD-35 2722 B como "primeira exolua"; o ESO e a Scientific American a descrevem como candidata.
2. Direitos das figuras: o preprint está sob a licença não exclusiva do arXiv, que não é Creative Commons. A skill (6.3) manda não embutir imagens sem licença de reprodução; o crédito adotado fala em "reprodução para fins jornalísticos". A decisão de embutir ou só referenciar as 13 figuras é da redação.
3. Status de publicação: "aceito, no prelo" vem só do comentário do arXiv ("ApJ, in press"). Não há DOI, volume nem páginas; se a versão do ApJ já saiu, atualizar fonte.json e o rodapé.
4. "Cerca de 7% a 8%" de planetas únicos e duplos com TTV longa é leitura visual da Fig. 7; o artigo não dá esses números. O texto avisa ("pela leitura do gráfico publicado").
5. Erros da própria fonte, que o texto contorna: expoente do perfil de aliasing com sinal aparentemente trocado; "Yahalomi et al. (2016)" e "Ofir et al. (2016)" no lugar de 2025 e 2018 (págs. 15 e 19); "11 cases" na Fig. 9; a Fig. 13 mostra menos que os 291 planetas citados na pág. 17; MultiNest citado com anos 2018/2019 no texto e 2008/2009 nas referências.
6. "Kipping e Bakos (2018)" está na lista de referências só como "ArXiv", sem número; a atribuição reproduz a citação da pág. 17 e não pôde ser conferida fora dela.
7. A autoria do termo "circus tent" não pôde ser confirmada fora do artigo; a redação atual não afirma quem o cunhou.
8. Números compartilhados com a matéria 06 (2.761 planetas, 1.591 únicos, 2,4 ± 0,2, quase 60% e cerca de 40%, Kepler-102) conferem entre as duas matérias; a faixa "62% a 85%" usa os valores por modelo da Parte I (pág. 24), enquanto as conclusões dela arredondam para "60-85%".

## 7. Rodadas finais (6 de dezembro de 2026)

Os números de parágrafo e as contagens de palavras das seções anteriores são os da versão conferida na checagem. Depois dela o material passou pelas etapas abaixo; o estado final está no último item.

- Revisão de estilo da reportagem: 59 trechos reescritos para cumprir as regras de redação (conectivos proibidos, tamanho dos parágrafos, termos explicados no primeiro uso). Uma nova conferência dessas frases contra a fonte foi iniciada e interrompida a pedido do editor; se algum dado causar estranheza, vale o que está no artigo.
- Auditoria da postagem curta e do kit: todas as afirmações da postagem, do bloco de SEO, do meta-texto e do briefing de imagens foram conferidas contra a reportagem e contra a fonte, e as correções foram aplicadas.
- Revisão final de formato (texto, figuras, metadados e navegação do site), com os seguintes ajustes nesta matéria:
  - legenda da fig10 ajustada (referência ao painel esquerdo da figura 1);
  - citação da fonte completada com o DOI do arXiv;
  - reportagem: «de 60% a 85% dos planetas vistos sozinhos» e «aproximadamente 150 mil estrelas», a mesma formulação da matéria 06;
  - linha fina do bloco de SEO reduzida a uma frase;
  - postagem curta: «trânsito» explicado já no lide, parágrafo de autoria dividido, palavras-chave usadas literalmente (telescópio Kepler, exoplanetas, planetas ocultos, ressonância orbital) e cortes para o limite de 850 palavras;
  - linha fina reduzida a uma linha, chamada para redes encurtada e tags unificadas com as do kit.
- Os cortes e ajustes da postagem curta feitos nessa última revisão não passaram por nova conferência contra a fonte.
- Estado final: reportagem com 6.381 palavras em 49 parágrafos e 13 figuras; postagem curta com 826 palavras em 18 parágrafos (849 com o intertítulo, a linha da revista e o «Saiba mais»). Os seis validadores (`materia`, `figuras`, `fonte`, `editorial`, `kit` e `post`) terminam em APROVADO, sem erros.
