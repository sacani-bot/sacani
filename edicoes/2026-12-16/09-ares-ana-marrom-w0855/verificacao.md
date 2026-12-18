# VERIFICAÇÃO — matéria 09 (astrometria da anã marrom W0855−07, projeto ARES II) · edição de 16 de dezembro de 2026

Checagem feita em 18 de dezembro de 2026 contra o PDF integral da versão arXiv:2612.19267v1 (Libralato et al., aceito na Astronomy & Astrophysics; 14 páginas), com as figuras abertas uma a uma; "p. N" é a página desse PDF, igual ao "Article number, page N" do rodapé.

## 1. Quanto foi conferido

- materia.md: cerca de 320 afirmações conferidas (números, unidades, incertezas, datas, nomes, instrumentos, instituições, relações de causa e efeito), incluindo as 20 citações diretas, todas confirmadas como tradução fiel de frases do artigo.
- figuras.json: 7 legendas, 7 textos alternativos e 7 créditos, cerca de 60 afirmações, comparadas com as legendas originais e com as imagens.
- editorial.json: cerca de 25 afirmações (título, linha fina, chamada para redes, etiquetas, fontes).
- fonte.json: cerca de 20 metadados (título, autores, afiliações, estágio, identificadores, licença).
- Saldo: 15 erros ou imprecisões corrigidos (11 no texto, 3 nas legendas, 1 no editorial), 2 suavizações, 7 acréscimos de completude, nenhum contexto externo novo e 1 correção de metadados (estimativa_palavras). Nenhum erro de número central (paralaxe, movimento próprio, velocidade radial, limites de massa, encontros) foi encontrado; os erros eram de atribuição, de causa, de leitura de gráfico e de contagem.
- Validadores, depois das correções: materia APROVADO (5.869 palavras, 44 parágrafos, 7 figuras no texto; 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO (7 figuras).

## 2. Correções (como estava → como ficou)

Erros e imprecisões

1. Parágrafo 7 ("A equipe juntou..."). Estava: "A equipe juntou imagens de três observatórios espaciais". Ficou: "A equipe juntou observações de três observatórios espaciais". Motivo: do Spitzer entraram posições prontas de catálogo, não imagens (p. 3).
2. Parágrafo 7. Estava: "nenhuma estrela catalogada num raio de 50 parsecs". Ficou: "nenhuma estrela do catálogo do Gaia num raio de 50 parsecs". Motivo: a busca de encontros usou só o Gaia DR3, com cortes de qualidade (p. 1 e p. 8).
3. Parágrafo 13 ("Um corpo tão frio..."). Estava: "a anã registra perto de 23,9 no filtro de 1,6 micrômetro do Hubble, onde mal se distingue do ruído". Ficou: "a anã registra entre 23,7 e 23,9 no filtro de 1,6 micrômetro do Hubble, onde mal aparece nas imagens". Motivo: o F160W foi justamente o único filtro do Hubble com fotometria confiável; o fluxo "consistent with noise" vale para os outros filtros (p. 8); o artigo diz "barely visible in the WFC3/IR images" (p. 2); as magnitudes vão de 23,74 a 23,93 (p. 8).
4. Parágrafo 25 ("O Hubble entra..."). Estava: "com observações em novembro de 2022, maio de 2023 e novembro de 2024. O objetivo original desses programas, escrevem os autores, era". Ficou: "e as observações deles que entraram no ajuste são de novembro de 2022, maio de 2023 e novembro de 2024. A principal motivação científica desses programas, escrevem os autores, era". Motivo: a Tabela 1 lista também uma época de novembro de 2025 no GO-17403, mas a Tabela C.1 não traz medidas de 2025 (p. 2, p. 11–14); o original diz "The primary scientific driver of these programs" (p. 1).
5. Parágrafo 45 ("O grupo não repetiu..."). Estava: "as do Hubble em F160W e as do Webb com QFIT abaixo de 1, mais o Spitzer". Ficou: "as do Hubble em F160W e as do Webb, desde que com QFIT abaixo de 1, mais o Spitzer". Motivo: o corte QFIT < 1 vale para as medidas do Hubble em F160W e do Webb em F444W, não só para o Webb (p. 10, Apêndice A).
6. Parágrafo 53 ("Descontado o deslocamento..."). Estava: "tem pouco mais de 800 milissegundos de arco de ponta a ponta no sentido leste-oeste". Ficou: "tem cerca de 850 milissegundos de arco de ponta a ponta no sentido leste-oeste". Motivo: no gráfico a elipse vai de cerca de +420 a cerca de −430 mas; a conta geométrica dá 846 mas (seção 5) (Figura 3, p. 6).
7. Parágrafo 53. Estava: "se concentram nas duas pontas, onde o laço é mais alongado. É ali que as versões do modelo com e sem velocidade radial mais se afastam, porque a aceleração de perspectiva mexe sobretudo no tamanho da elipse." Ficou: "se concentram perto das duas extremidades do laço. É ali, segundo a legenda do artigo, que as versões do modelo com e sem velocidade radial mais se afastam." Motivo: a causa não está na fonte e é fisicamente imprecisa: a aceleração de perspectiva age sobretudo no movimento próprio (cerca de 0,34 mas/ano a cada ano), enquanto a paralaxe cresce só cerca de 0,009 mas/ano (seção 5); a legenda diz apenas que a diferença é maior perto do alongamento máximo (p. 6); o aglomerado de medidas do Hubble do lado oeste fica perto, mas não exatamente na ponta.
8. Parágrafo 55 ("Com ou sem a velocidade radial..."). Estava: "quando o Hubble fez dezenas de exposições em poucas semanas". Ficou: "quando o Hubble fez mais de cem exposições em poucas semanas". Motivo: a Tabela 1 soma 140 exposições do Hubble em março e abril de 2016, e a Tabela C.1 traz 100 posições desse período usadas no ajuste (p. 2, p. 10–14).
9. Parágrafo 55. Estava: "a solução de cinco parâmetros, que obteve o menor valor do critério de informação bayesiano". Ficou: "a solução de cinco parâmetros, cujo critério de informação bayesiano, 366, ficou abaixo dos 370 da solução de seis". Motivo: o artigo diz "lower BIC" em comparação com a de seis parâmetros; o menor valor absoluto (362) foi o da versão sem os deslocamentos do Spitzer, que não foi adotada (p. 5–6).
10. Parágrafo 85 ("O encontro do passado..."). Estava: "Um levantamento de 2022 de Bailer-Jones". Ficou: "Um estudo de 2022, de Bailer-Jones,". Motivo: Bailer-Jones (2022), ApJ, 935, L9, é um artigo de pesquisa sobre encontros estelares; "levantamento" sugere um censo observacional (p. 8–9).
11. Parágrafo 97 ("Enquanto isso..."). Estava: "A partir deles e de centenas de outras medidas". Ficou: "A partir deles e de mais de uma centena de outras medidas". Motivo: o ajuste usou 140 posições do Hubble, 4 do Webb e cerca de duas dezenas do Spitzer (contagem na Tabela C.1 e na Figura 4; p. 6, p. 10–14).
12. Legenda fig03. Estava: "As curvas dos dois modelos só se separam perto das pontas da elipse, onde o efeito da paralaxe é máximo." Ficou: "A diferença entre os dois modelos é maior perto das pontas da elipse, onde o deslocamento causado pela paralaxe é máximo." Motivo: tradução fiel de "The difference between the two models is larger close to the maximum parallax elongation" (p. 6).
13. Legenda fig05. Estava: "acima dela, quase todos seriam achados". Ficou: "acima dela, pelo menos nove em cada dez planetas simulados foram recuperados". Motivo: a linha marca a taxa de 90% (p. 7).
14. Legenda fig06. Estava: "Cada curva é uma estrela do catálogo Gaia DR3, com faixa cinza de incerteza, e os círculos marcam a máxima aproximação." Ficou: "Cada curva colorida mostra a distância a uma estrela vizinha do catálogo Gaia DR3 (a amarela mais grossa é a do Sol), com faixa de incerteza, e os círculos marcam a máxima aproximação; os pontos cinza são as demais estrelas da amostra." Motivo: o gráfico inclui o Sol, com faixa amarela, e os pontos cinza da amostra (p. 8).
15. editorial.json, chamada_redes. Estava: "ao longo de uma década". Ficou: "ao longo de mais de uma década". Motivo: as medidas vão de 2013 a 2024; só os dados do Hubble já cobrem "more than a decade" (p. 3, p. 5).

Suavização

16. Parágrafo 13. Estava: "fora do alcance do Gaia [...] e dos telescópios em solo". Ficou: "fora do alcance do Gaia [...] e, na precisão astrométrica necessária, dos telescópios em solo". Motivo: o artigo fala da precisão astrométrica exigida ("few hundreds of µas per epoch"); a anã já foi observada do solo, inclusive com o VLT por Zapatero Osorio et al. (2016), citado na própria matéria (p. 1).
17. Parágrafo 95 ("Imagens dedicadas do JWST..."). Estava: "Com a precisão de cerca de 200 microssegundos de arco por época [...] o puxão de planetas bem menores entraria no campo de visão." Ficou: "Com a precisão de cerca de 200 microssegundos de arco [...] o puxão de planetas bem menores poderia entrar no campo de visão." Motivo: a fonte fala em "the expected ∼200 µas", sem "por época", e não calcula novos limites de massa (p. 3, p. 9).

Completude

18. Parágrafo 37 (dividido em dois, "A correção de mira..." e "Mesmo assim..."). Acrescentado: os deslocamentos do Spitzer aumentam as incertezas de posição e movimento próprio pela covariância numa série longa; os parâmetros das duas versões concordam em 1 sigma, exceto o movimento próprio em ascensão reta, dentro de 2 sigmas; o ajuste sem o Spitzer concorda em 1 sigma, com erros maiores (p. 4–5).
19. Parágrafo 61 ("Para saber o que os dados..."). Acrescentado: o critério de alarme falso abaixo de 0,1% vale "em ascensão reta ou em declinação" (p. 6).
20. Parágrafo 69 ("Os pesquisadores insistem..."). Acrescentado: a ausência de anomalia de movimento próprio vale para as duas soluções, e a conta não considera a sobreposição das amostras (p. 7).
21. Parágrafo 77 ("A essas margens..."). Estava: "A margem fica perto de 12 vezes menor que a da estimativa puramente geométrica, que segue compatível com o valor final." Ficou: "Pela conta direta, 53 contra 4,5, a margem fica perto de 12 vezes menor que a da estimativa puramente geométrica (nas conclusões, os autores falam em precisão dez vezes maior), e a medida geométrica segue compatível com o valor final." Motivo: registrar o "factor of 10" das conclusões ao lado da conta (p. 9).
22. Parágrafo 81 ("Com a ferramenta AGAMA..."). Acrescentado: as contas supõem o Sol a 8,122 kpc do centro galáctico, com velocidade circular de 234,04 km/s (p. 8).
23. Parágrafo 91 (dividido em dois, "O artigo confere ainda o clima..." e "No F160W..."). Acrescentado: só o F160W deu fotometria confiável no Hubble; busca de periodicidade dentro de cada época, com 8 a 48 imagens cobrindo de 2,0 a 13,2 horas; diferença de 0,053 ± 0,044 mag entre as épocas do F444W, abaixo de 2 sigmas; épocas de 2 e 4 imagens (p. 8–9).
24. Legenda fig01. Acrescentado: a imagem da NIRCam foi suavizada para ter a nitidez do Spitzer (p. 2).

Contexto externo acrescentado

Nenhum. As correções usaram só a fonte; o contexto externo que já estava no texto foi mantido depois de conferido (seção 3).

Metadados

25. editorial.json, estimativa_palavras. Estava: 5676. Ficou: 5869 (número do validador depois das correções).
26. editorial.json, chamada_redes: ver item 15. fonte.json conferido sem alterações (autores, afiliações, recebido em 2 de novembro e aceito em 11 de dezembro de 2026, arXiv:2612.19267v1, DOI do arXiv 10.48550/arXiv.2612.19267, licença não exclusiva do arXiv, 14 páginas e 7 figuras).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado; quando indicado, confirmado por busca na web)

- WISE, da NASA, lançado em dezembro de 2009, mapeou o céu inteiro no infravermelho médio; o nome do objeto codifica as coordenadas.
- Kevin Luhman, da Universidade Estadual da Pensilvânia, descobriu W0855−07 em 2014 pelo movimento rápido nas imagens do WISE, com medidas do Spitzer; descobriu Luhman 16 um ano antes.
- Ordem dos sistemas mais próximos: Alfa Centauri, Estrela de Barnard, Luhman 16 e W0855−07 (coerente com o "fourth-closest system" da p. 1).
- Limite de fusão do hidrogênio em torno de 75 a 80 massas de Júpiter; do deutério, em torno de 13; termo "objeto de massa planetária isolado".
- Shiv Kumar (previsão, anos 1960), Jill Tarter (nome, 1975), Gliese 229B e Teide 1 (confirmação, 1995); classe Y criada em 2011 com anãs do WISE, abaixo de cerca de 500 K.
- Gaia, da ESA, com posições de mais de um bilhão de estrelas; DR3 de junho de 2022.
- Estrela de Barnard com cerca de 10,3 segundos de arco por ano (confirmado por busca: valores publicados de 10,3 a 10,4).
- Bessel, 1838, paralaxe de cerca de 0,3 segundo de arco para 61 Cygni.
- Órbitas dos telescópios: Hubble em órbita baixa, Webb perto de L2 a cerca de 1,5 milhão de km, Spitzer em órbita solar atrás da Terra; WFC3 instalada em 2009; Spitzer lançado em 2003 e desligado em janeiro de 2020; JPL Horizons é serviço da NASA.
- Catarina Alves de Oliveira como líder do GTO-1230 e Andrew Skemer como líder do GO-2327 (confirmado por busca nas páginas de programas do STScI; o artigo dá só os sobrenomes).
- Dravins, Lindegren e Madsen, do Observatório de Lund, Suécia (confirmado por busca no registro do artigo de 1999).
- Efeito brighter-fatter, efeito Doppler, padrão de Moiré, G395H de resolução maior que a G395M, log g = 4,0 equivalente a 100 m/s².
- Disco espesso, padrão local de repouso, anã M como tipo estelar mais comum, anã branca como núcleo remanescente.
- Último máximo glacial na época do encontro de há 22.600 anos (o máximo vai de cerca de 26 mil a 19 mil anos atrás).
- Estrela de Scholz a cerca de 0,25 pc (52 mil UA) do Sol há cerca de 70 mil anos, estimativa de 2015 (confirmado por busca).
- VLT no Chile; órbita de Vênus a 0,72 UA.

Confiança média (aproximação ou comparação da redação)

- Borda externa da nuvem de Oort na ordem de 100 mil UA ("algumas estimativas"; limites mal conhecidos).
- "Só um punhado de estrelas corre mais depressa no céu": só a Estrela de Barnard e a de Kapteyn (cerca de 8,6"/ano) superam claramente W0855−07; a expressão é vaga, mas não errada.
- Temperatura de "uma manhã de inverno na serra gaúcha" para −8 °C a +12 °C: comparação de cotidiano, plausível.
- 4 a 5 micrômetros "uns sete vezes" o comprimento de onda da luz vermelha (conta na seção 5).

## 4. Pendências para o editor humano

1. Valores lidos em gráficos: a elipse de paralaxe de cerca de 850 × 430 mas (Figura 3) é leitura da reportagem, confirmada pela conta geométrica (846 × 428 mas; seção 5). As dispersões de 18,1 e 18,5 mas vêm das anotações escritas na Figura 2, e as três estrelas de 1,48, 1,87 e 1,88 pc vêm da legenda interna da Figura 6; nenhum desses números está no corpo do texto do artigo.
2. Inconsistência da fonte, distância: o artigo diz "approximately 2.2 pc (Kirkpatrick et al. 2021)" (p. 1), mas o inverso da paralaxe medida dá 2,27 pc; a matéria usa 2,27 pc, apresentado como conta da reportagem.
3. Inconsistência da fonte, velocidade radial astrométrica: −66 +53/−53 km/s na Tabela 2 (p. 5) e −66 +53/−54 km/s na seção 5 (p. 7); a matéria usa ±53.
4. Inconsistência da fonte, conclusões: a p. 9 chama −46,8 ± 4,5 km/s de valor "spectroscopic" e "a factor of 10 more precise" que o astrométrico; pelo resumo e pela seção 5, é a média das três medidas, e a razão das incertezas é 11,8. A matéria descreve o valor como combinado e cita os dois números.
5. Inconsistências menores da fonte, não levadas ao texto: a Tabela 1 lista uma época de novembro de 2025 no GO-17403 sem medidas correspondentes; 196 − 57 = 139 exposições do Hubble, mas a Tabela C.1 tem 140 linhas do Hubble; seis exposições do Webb na Tabela 1, quatro posições na Tabela C.1 e "2 and 4 images" na fotometria; a legenda da Figura 6 diz "closest historical approach" para uma aproximação futura; a legenda da Figura B.1 fala em cinco e seis parâmetros, mas os painéis mostram sete e oito (com os deslocamentos do Spitzer); o desvio sistemático do Spitzer é situado "between 2017 and 2019", embora os dados do Spitzer terminem em agosto de 2018.
6. Estágio de publicação: aceito na Astronomy & Astrophysics (recebido em 2 de novembro e aceito em 11 de dezembro de 2026), ainda sem volume, páginas nem DOI da revista. A versão final pode mudar números, figuras ou legendas; conferir quando sair.
7. Licença e direitos: a versão do arXiv está sob a licença não exclusiva de distribuição do arXiv 1.0, sem Creative Commons; as sete figuras são reproduzidas para fins jornalísticos, com crédito. O cabeçalho do manuscrito já traz "©ESO 2026", e a versão da revista seguirá as regras da A&A/ESO. Decisão editorial.
8. Inferências da redação no texto: a leitura de que o Hubble era a única opção "quando os programas de Bedin foram concebidos" (o artigo diz só "At the time", p. 1); "Ela vale mais como demonstração do método"; "o puxão de planetas bem menores poderia entrar no campo de visão"; "lacunas do tamanho de um planeta como Saturno" (Saturno tem cerca de 0,3 massa de Júpiter, abaixo do melhor limite de 0,6); a pergunta sobre sistemas em torno de objetos de massa planetária isolados. Todas estão redigidas como interpretação, mas convém o olhar do editor.
9. Contas da reportagem apresentadas como tal no texto: aceleração de perspectiva de 0,34 mas/ano por ano, oscilação de 50 mas causada por um Júpiter em órbita de 5 anos, órbita de 10 anos a cerca de 0,7 UA, movimento próprio total de 8,15"/ano e velocidade lateral de 88 km/s (seção 5).
10. Contexto confirmado só por resumo de busca: valor do movimento próprio da Estrela de Barnard (10,3 a 10,4"/ano); nomes completos de Catarina Alves de Oliveira e Andrew Skemer; afiliação de Dravins, Lindegren e Madsen a Lund; números da estrela de Scholz. O resumo de busca menciona uma estimativa mais recente para a estrela de Scholz (cerca de 68,7 mil UA, há cerca de 80,5 mil anos); a matéria mantém a de 2015, identificada pelo ano.
11. Referência do primeiro artigo do projeto (Libralato, Bedin e Burgasser 2026, A&A, 706, A112) não foi conferida fora da lista de referências; a matéria só cita o artigo I pelo que este diz dele.
12. Endereços: nenhum endereço foi recusado nesta checagem; o post do Astrobiology.com não foi aberto, por orientação da produção, e foi conferido pela cópia salva. Versão conferida: PDF arXiv:2612.19267v1, cabeçalho "Astronomy & Astrophysics manuscript no. ARES_II", "December 15, 2026", páginas internas "A&A proofs".

## 5. Contas refeitas

- Temperatura: 265 K − 273,15 = −8,15 °C; 285 K − 273,15 = +11,85 °C → "entre −8 °C e +12 °C". Confere.
- Limite da classe Y: 500 K − 273,15 = 226,85 °C → "perto de 230 °C". Confere.
- 50 pc × 3,2616 anos-luz/pc = 163,1 anos-luz → "uns 163 anos-luz". Confere.
- Distância: 1 / 0,4399" = 2,2732 pc; 2,2732 × 3,2616 = 7,414 anos-luz → "2,27 parsecs", "perto de 7,4 anos-luz", "pouco mais de 7 anos-luz". Confere.
- Incerteza relativa da paralaxe: 1,55 / 439,9 = 0,35%. Confere.
- Moeda: 0,4399" = 0,4399 / 206.265 rad = 2,133 × 10⁻⁶ rad; 1 cm / 2,133 × 10⁻⁶ = 4.689 m → "4,7 quilômetros". Confere.
- Bessel: 314 mas / 1,55 mas = 203 → "umas 200 vezes". Confere.
- Movimento próprio total: √(8.125,64² + 672,88²) = √(66.026.025 + 452.767) = √66.478.792 = 8.153,5 mas/ano → "8,15 segundos de arco por ano". Confere.
- Lua cheia: cerca de 1.865" / 8,153"/ano = 229 anos → "pouco mais de dois séculos". Confere.
- Campo da Figura 1: 2,5' / cerca de 31' = 0,08 → "menos de um décimo do diâmetro da Lua cheia". Confere.
- Datas das épocas da Figura 1: 2015,08 → 0,08 × 365 = 29 dias (fim de janeiro de 2015); 2016,55 → 0,55 × 366 = 201 dias (meados de julho de 2016); 2023,32 → 0,32 × 365 = 117 dias (27 de abril de 2023). Confere.
- Caminho entre o ponto vermelho e o verde: (2023,32 − 2015,08) = 8,24 anos × 8,153"/ano = 67,2" → "uns 67 segundos de arco". Confere.
- Velocidade lateral: 4,7405 × 8,1535 / 0,4399 = 87,9 km/s → "perto de 88 km/s". Confere.
- Velocidade total: √(87,9² + 46,8²) = √(7.726 + 2.190) = 99,6 km/s; módulo de (U, V, W) heliocêntrico: √(35,70² + 44,53² + 81,70²) = √(1.274,5 + 1.983,0 + 6.674,9) = 99,7 km/s → "passa de 99 km/s", "bate com as componentes". Confere.
- 46,8 km/s × 3.600 s/h = 168.480 km/h → "cerca de 168 mil quilômetros por hora". Confere.
- 46,8 km/s × 3,156 × 10⁷ s/ano = 1,477 × 10⁹ km/ano ÷ 1,496 × 10⁸ km/UA = 9,87 UA/ano → "quase dez unidades astronômicas por ano". Confere.
- Maior aproximação do Sol em linha reta: d_min = 2,273 × 87,9 / 99,6 = 2,006 pc; tempo = d × |v_r| / v² = (2,273 × 3,086 × 10¹³ km) × 46,8 / 9.920 = 3,31 × 10¹¹ s = 10.490 anos → confere com os 2,01 pc e 10.500 anos do artigo (p. 8).
- Média ponderada da velocidade radial: erros totais √(7,9² + 5²) = 9,35 e √(1,2² + 5²) = 5,14, mais 53; pesos 1/87,41 = 0,01144, 1/26,44 = 0,03782, 1/2.809 = 0,000356; soma 0,04962; média = (−45,4 × 0,01144 − 47,0 × 0,03782 − 66 × 0,000356) / 0,04962 = −46,77 km/s; erro = 1/√0,04962 = 4,49 km/s → −46,8 ± 4,5. Confere.
- Razão das incertezas: 53 / 4,5 = 11,8 → "perto de 12 vezes" (o artigo diz "a factor of 10", p. 9).
- Diferença entre as medidas espectroscópicas: 47,0 − 45,4 = 1,6 km/s. Confere.
- Distância da medida geométrica ao zero: 66 / 53 = 1,25 desvio-padrão → "pouco mais de um desvio-padrão". Confere.
- Viés da aquisição: 0,138 pixel × 87 km/s por pixel = 12,0 km/s → "cerca de +12 km/s". Confere.
- Gravidade: log g = 4,0 → 10⁴ cm/s² = 100 m/s²; 100 / 9,81 = 10,2 → "perto de dez vezes a da Terra". Confere.
- Aceleração de perspectiva: dμ/dt = 2μ|v_r|/d = 2 × 8.153,5 mas/ano × 9,872 UA/ano / 468.887 UA = 0,343 mas/ano² → "uns 0,34 milissegundo de arco por ano a cada ano". Variação da paralaxe: 439,9 × 9,872 / 468.887 = 0,0093 mas/ano.
- Marca na trajetória em uma década: ½ × 0,343 × 5,5² ≈ 5 mas nas pontas da série (época de referência 2019,0) → "poucos milissegundos de arco"; 5/18 ≈ 0,3 → "três décimos de milímetro" numa régua milimetrada. Confere.
- Fio de cabelo (0,1 mm): 200 μas = 9,70 × 10⁻¹⁰ rad → 0,1 mm / 9,70 × 10⁻¹⁰ = 103 km → "a 100 quilômetros"; 18 mas = 8,73 × 10⁻⁸ rad → 0,1 mm / 8,73 × 10⁻⁸ = 1.146 m → "a pouco mais de 1 quilômetro". Confere.
- Barras de erro: 2,5 pixels × cerca de 0,12"/pixel = 0,30" → "cerca de 300 milissegundos de arco" (o artigo dá "∼300 mas", p. 5). Confere.
- Oscilação: massa total 4 M_J = 4 × 9,546 × 10⁻⁴ = 3,818 × 10⁻³ M_Sol; a = (3,818 × 10⁻³ × 5²)^(1/3) = 0,457 UA; órbita da anã = 0,457 × 1/4 = 0,114 UA × 439,9 mas/UA = 50,3 mas → "uns 50 milissegundos de arco". Sol: 5,20 UA × 9,546 × 10⁻⁴ = 0,00496 UA × 439,9 = 2,2 mas → "uns 2 milissegundos de arco". Confere.
- Órbita de 10 anos: só a anã, (3 × 9,546 × 10⁻⁴ × 100)^(1/3) = 0,66 UA; com um planeta de 1 M_J, 0,73 UA → "cerca de 0,7 unidade astronômica", "pouco menos que a órbita de Vênus" (0,72 UA). Confere.
- Meio parsec: 0,5 × 206.265 = 103.133 UA → "cerca de 100 mil unidades astronômicas". Estrela de Scholz: 52.000 / 206.265 = 0,25 pc. Confere.
- Altura máxima da órbita: 2,03 kpc × 3.261,6 anos-luz/kpc = 6.621 anos-luz → "perto de 6.600 anos-luz". Confere.
- Coerência das velocidades: U_LSR = −35,70 + 12,9 = −22,80; V_LSR = 44,53 + (245,6 − 234,04) = 56,09; W_LSR = −81,70 + 7,8 = −73,90 (artigo: −73,92, arredondamento). Confere.
- Comprimento de onda: 4,5 μm / 0,65 μm = 6,9 → "uns sete vezes". Confere.
- 2 UA = 2 × 149,6 milhões de km = 299 milhões de km → "300 milhões de quilômetros". Confere.
- Elipse de paralaxe (para a pendência 1): ascensão reta 133,78°, declinação −7,24°, obliquidade 23,44°; amplitude em ascensão reta = 439,9 × √(sen²α + cos²α cos²ε) = 439,9 × 0,961 = 423 mas (846 de ponta a ponta); em declinação = 439,9 × √(0,0873² + 0,4782²) = 439,9 × 0,486 = 214 mas (428 de ponta a ponta). Confere com a leitura do gráfico.
- Contagens: 196 − 57 = 139; Tabela C.1: 140 linhas do Hubble (F105W 15, F110W 18, F125W 10, F127M 16, F160W 81) e 4 do Webb; em março e abril de 2016, 100 linhas; Tabela 1, 2016: 18 + 18 + 8 + 4 + 4 + 4 + 4 + 12 + 68 = 140 exposições.

## 6. Figuras

- fig01 (Figure 1, p. 2): legenda confere com a imagem (vermelho 2015,08 Spitzer Ch2, azul 2016,55 Spitzer Ch1, verde 2023,32 JWST F444W, círculos e linha brancos, contorno do JWST); acrescentada a suavização da imagem do Webb. Marcador depois do parágrafo sobre movimento próprio e antes do parágrafo que descreve a imagem. Posição correta.
- fig02 (Figure 2, p. 4): legenda confere (pontos pretos do Hubble, marcadores dourados em forma de espelho do Webb, estrelas verdes do Spitzer, reta cinza sem paralaxe, curva do azul ao vermelho, resíduos com σ = 18,1 e 18,5 mas). Marcador depois do parágrafo sobre o caminho e a dispersão dos resíduos. Posição correta.
- fig03 (Figure 3, p. 6): corrigida a frase sobre a diferença entre os modelos (item 12). Marcador depois do parágrafo da solução de seis parâmetros e antes do parágrafo que descreve a elipse. Posição correta.
- fig04 (Figure 4, p. 6): legenda confere (quatro painéis, ascensão reta em cima e declinação embaixo, sem e com velocidade radial, coluna densa em 2016). Marcador depois do parágrafo sobre os resíduos. Posição correta.
- fig05 (Figure 5, p. 7): legenda confere com os eixos (período de 0,1 a 10 anos, massa em massas de Júpiter, escalas logarítmicas, cores de 0% a 100%, linhas de Júpiter, Netuno e Terra); corrigida a descrição da linha de 90% (item 13). Marcador depois do parágrafo com os limites de massa e antes do parágrafo sobre o mapa. Posição correta.
- fig06 (Figure 6, p. 8): valores conferem com a legenda interna (0,51 pc em 14.514 anos; 0,98 pc em −22.588 anos; 1,48 pc em −48.044 anos; 1,87 pc em 8.138 anos; 1,88 pc em 4.414 anos; Sol, 2,01 pc em 10.497 anos); legenda ajustada para incluir o Sol e os pontos cinza (item 14). Marcador depois do parágrafo dos encontros e antes do parágrafo que lê o gráfico. Posição correta.
- fig07 (Figure B.1, p. 10): legenda confere (sete parâmetros à esquerda, oito à direita, contornos de 1, 2 e 3 sigmas, linhas tracejadas nos valores adotados; a legenda em português já explica os deslocamentos do Spitzer que a original omite). Marcador depois do parágrafo sobre o MCMC e antes do parágrafo sobre os diagramas triangulares. Posição correta.
- Créditos: os sete seguem o formato da ficha ("Crédito: Libralato et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.19267 · reprodução para fins jornalísticos"). Nenhuma legenda cita outra figura pelo número do artigo. Textos alternativos conferem com as imagens.
