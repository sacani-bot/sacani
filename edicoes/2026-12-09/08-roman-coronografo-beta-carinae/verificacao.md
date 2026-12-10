# VERIFICAÇÃO — matéria 08 (coronógrafo do Roman apaga a luz de Beta Carinae) · edição de 9 de dezembro de 2026

Checagem feita em 10 de dezembro de 2026 contra o texto da NASA "NASA’s Roman Successfully Masks Glare of Nearby Star Beta Carinae" (science.nasa.gov, publicado em 7/12/2026, atualizado em 8/12/2026), a republicação do Astrobiology.com (9/12/2026), as páginas de apoio e a apuração complementar listadas no dossiê. A fonte é uma página web única: "p. 1" designa o texto da NASA, e "§N" o parágrafo N do texto corrido dele, contado como no dossiê; as demais páginas são citadas pelas siglas do dossiê ([AN] página da animação, [AT] página do vídeo narrado, [V] narração do vídeo, [K] página do coronógrafo, [W] página do Wide Field Instrument, [CM] página do comissionamento, [B1] a [B5] blog do Roman, [J22] texto da NASA de 2022, [I24] texto da NASA de 2024, [HWO] página do Habitable Worlds Observatory, [X1] documento técnico de 2020, arXiv:2008.05624, [X2] trabalho de anais da SPIE de 2026, arXiv:2608.17077, [E7] matéria 03 da edição de 7 de dezembro de 2026). "Parágrafo N" é o N-ésimo parágrafo de texto de materia.md já corrigido, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 300 afirmações (números, unidades, datas, nomes, cargos, instituições, citações diretas, atribuições, relações de causa e efeito e comparações), todas localizadas na fonte, nas páginas de apoio ou classificadas como contexto externo.
- figuras.json: cerca de 36 itens (4 legendas, 4 textos alternativos, 4 créditos, 4 rótulos de origem), comparados com as imagens abertas, com os arquivos baixados da NASA (idênticos pixel a pixel) e com o LEIAME das imagens.
- editorial.json: cerca de 20 itens (título, linha fina, chamada para redes, papel de cada fonte).
- fonte.json: cerca de 14 campos, conferidos contra a ficha de apuração e o HTML da NASA (editora Ashley Balzer; publicação em 7/12/2026 às 15h31 no horário da costa leste dos EUA; atualização em 8/12/2026).
- Saldo: 1 erro factual corrigido (número de autores do documento de 2020); 6 imprecisões corrigidas; 4 suavizações; 2 acréscimos de completude; 1 acréscimo de contexto externo calculado; 1 correção de metadado; 1 parágrafo dividido (passou de 160 palavras com as correções; o texto foi de 42 para 43 parágrafos).
- Validadores, depois das correções: `validar.py materia` APROVADO (5.610 palavras, 43 parágrafos, 4 figuras, 0 erro, 0 aviso); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO; `validar.py fonte` APROVADO. estimativa_palavras regravado em editorial.json com 5.610.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 18. Estava: "Um documento técnico de 2020, assinado por 37 pesquisadores e engenheiros". Ficou: "assinado por 36 pesquisadores e engenheiros". Motivo: a lista de autores do PDF de [X1] (Mennesson et al. 2020, v2) tem 36 nomes, de B. Mennesson a F. Zhao; a página de resumo do arXiv diz "and 46 other authors" porque conta os números de afiliação, e o dossiê tinha registrado 37. Fonte: [X1], p. 1 do PDF.
2. Parágrafo 18. Estava: "As do primeiro grupo, chamadas em inglês de shaped pupil (pupila moldada), alteram o padrão de difração". Ficou: "Segundo o blog da missão, as do tipo chamado em inglês de shaped pupil (pupila moldada) têm, cada uma, esse tamanho de moeda e alteram o padrão de difração". Motivo: o texto da NASA não diz que todas as máscaras do tamanho de uma moeda são do tipo shaped pupil; é o blog que diz que cada máscara shaped pupil tem esse tamanho. Fonte: p. 1, §12; [B2].
3. Parágrafo 24. Estava: "No quadro do meio da animação". Ficou: "Num quadro intermediário da animação, a cerca de um terço da sequência". Motivo: a figura é o quadro 81 de 240, a um terço do vídeo, não o do meio (seria o 120). Fonte: LEIAME das imagens; arquivo de vídeo conferido (240 quadros, 30 por segundo, 8 segundos).
4. Parágrafo 28. Estava: "Do lançamento à primeira exposição de Beta Carinae passaram-se pouco mais de dez semanas." Ficou: "passaram-se 74 dias, pouco mais de dez semanas e meia." Motivo: precisão; de 30 de agosto a 12 de novembro são 74 dias (10,6 semanas). Fonte: p. 1, §11; [AN].
5. Parágrafo 29. Estava: "Vanessa Bailey [...] disse no blog que o coronógrafo produzia uma imagem focada, num teste muito limitado" (logo depois da observação de 27 de setembro). Ficou: "disse no blog que a primeira observação confirmara que o coronógrafo produzia uma imagem focada, num teste muito limitado". Motivo: no blog, a frase de Bailey ("This observation confirms that the instrument can produce a focused image") se refere à primeira observação, de 22 de setembro, e não à de 27. Fonte: [B3].
6. Parágrafo 33. Estava: "o coronógrafo teria desempenho várias centenas de vezes melhor que o dos instrumentos da época [...]. Fotografar planetas como a Terra, acrescentava, exigiria desempenho 10 mil vezes melhor." Ficou: "fotografar planetas como a Terra exigiria desempenho 10 mil vezes melhor que o dos instrumentos da época. O coronógrafo, completava, teria desempenho várias centenas de vezes melhor que o deles [...]". Motivo: a frase podia ser lida como "10 mil vezes melhor que o Roman"; a fonte compara com os instrumentos de então ("than today’s instruments provide"), e a frase sobre a Terra vem primeiro. Fonte: [J22].
7. Parágrafo 34. Estava: "limita o contraste máximo, mas faz do coronógrafo um ótimo banco de provas." Ficou: "[...] um ótimo banco de provas para o controle das distorções de baixa ordem da frente de onda, como desfoco e astigmatismo." Motivo: o documento restringe o elogio ("an excellent technology demonstrator from a low-order wavefront control point of view"); sem a ressalva, a frase generalizava. Fonte: [X1], seção 2.1.

### Suavização

8. Parágrafo 1. Estava: "quem olha para o sul encontra uma estrela branco-azulada que nunca chega a se pôr". Ficou: "quem olha para o sul pode encontrar". Motivo: em São Paulo a estrela desce a uns 3 graus do horizonte no ponto mais baixo da volta e pode ficar escondida por prédios ou névoa (conta na seção 5); "em qualquer noite [...] encontra" era absoluto demais.
9. Parágrafo 6. Estava: "o que conta é o que não se vê". Ficou: "o que impressiona é o que não se vê". Motivo: tradução mais fiel de "it’s what we don’t see that’s impressive" (comunicado das primeiras imagens, via [E7]); não contradiz a matéria de 7 de dezembro.
10. Parágrafo 17. Estava: "O aparelho que fez o teste foi apelidado numa página da NASA de starglasses". Ficou: "Uma página da NASA diz que o aparelho que fez o teste poderia muito bem ser chamado de starglasses". Motivo: a página diz "might more rightly be called 'starglasses'"; não é apelido oficial. Fonte: [K]; [W].
11. Parágrafo 26. Estava: "Uma vibração mínima ou um erro de apontamento bastariam para deixar a luz da estrela vazar". Ficou: "Segundo o blog, uma vibração mínima ou um erro de apontamento poderiam deixar a luz da estrela vazar". Motivo: a fonte usa "could", e a frase não tinha atribuição. Fonte: [B3].

### Completude

12. Parágrafo 5. Acrescentada a ascensão reta do alvo, "9h13min12s", que está na ficha do objeto ao lado da declinação já citada. Fonte: [AN].
13. Parágrafo 36. Estava: "A lista preliminar de alvos dos primeiros seis meses, publicada em agosto e sujeita a mudanças, inclui planetas descobertos pelo método da velocidade radial, que o coronógrafo tentaria fotografar em luz refletida". Ficou: "A lista preliminar de alvos dos primeiros seis meses de observação, que o trabalho situa entre meados de dezembro de 2026 e junho de 2027, foi publicada em agosto e está sujeita a mudanças. Inclui planetas descobertos pelo método da velocidade radial, até três dos quais o coronógrafo tentaria fotografar em luz refletida". Motivo: dados concretos do trabalho de anais (janela dos seis meses e tentativa de fotografar "as many as three reflected light planets"). Fonte: [X2], seções 1 e 3.

### Contexto externo acrescentado

14. Parágrafo 5. Acrescentado: "embora em São Paulo, no ponto mais baixo da volta, fique só uns 3 graus acima do horizonte". Motivo: qualificar a afirmação de que a estrela nunca se põe no Sul e no Sudeste; cálculo da reportagem a partir da declinação da ficha [AN] e da latitude de São Paulo (seção 5).

### Metadados

15. editorial.json, estimativa_palavras. Estava: 5513. Ficou: 5610 (contagem do validador depois das correções).
16. materia.md, formato. O parágrafo sobre as estimativas anteriores ao lançamento passou de 160 palavras (166) com a correção 7 e foi dividido em dois (parágrafos 33 e 34, com 75 e 91 palavras), sem mudança de texto.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado, conferido por busca na web nesta checagem ou na apuração, ou por conta direta):

- NASA Exoplanet Archive acima de 6.000 planetas confirmados em setembro de 2025 (parágrafo 9). Confirmado por busca nesta checagem: anúncio da NASA de 17 de setembro de 2025 (nasa.gov, jpl.nasa.gov, ipac.caltech.edu).
- HR 8799: três planetas anunciados em novembro de 2008 na Science, com imagens do Keck e do Gemini, no Havaí (parágrafo 14). Confirmado por busca nesta checagem: Marois et al. 2008, Science 322, 1348 (publicação on-line em 13/11/2008). O quarto planeta da animação vem de [J22].
- Bernard Lyot, eclipse artificial no começo dos anos 1930, Pic du Midi, diafragma de Lyot (parágrafo 12). Conferido na apuração (Britannica, HAO/UCAR); as fontes divergem sobre a data exata (1930 ou 1931), por isso "no começo dos anos 1930".
- Coronógrafos do Hubble (NICMOS, ACS, STIS) e do Webb (NIRCam, MIRI), com peças fixas (parágrafo 13); SPHERE no VLT do ESO e Gemini Planet Imager no Gemini Sul, ambos no Chile, com óptica adaptativa de centenas a milhares de correções por segundo (parágrafo 16). Conhecimento consolidado.
- Métodos do trânsito e da velocidade radial (parágrafo 9); speckles (parágrafo 11); escala de magnitudes, 5 magnitudes = fator 100 (parágrafo 24); razão sinal-ruído de 5 como patamar usual de detecção (parágrafo 31); princípio do EMCCD (parágrafo 27); polarização da luz refletida pela poeira e óculos polarizados (parágrafo 38, com apoio de [J22]); discos de detritos, cinturão de Kuiper e poeira zodiacal (parágrafo 38); zona habitável não garante água nem vida (parágrafo 15). Conhecimento consolidado.
- Beta Carinae com magnitude aparente de cerca de 1,7, segunda mais brilhante de Carina, atrás de Canopus (parágrafo 4). Conferido na apuração em catálogos (1,67 a 1,69).
- WFIRST rebatizado em 20 de maio de 2020; espelho principal de 2,4 metros; Nancy Grace Roman, primeira chefe de astronomia da NASA, "mãe do Hubble" (parágrafo 41); Astro2020 publicado em novembro de 2021 (parágrafo 40). Conferidos na apuração e coerentes com [E7].
- Constantes e medidas usadas nas contas: picômetro, átomo de hidrogênio (cerca de 0,1 nm), dupla hélice do DNA (cerca de 2 nm), ano-luz, velocidade da luz, distância Terra-Lua, moeda de 25 centavos de dólar (24,26 mm), moeda de 1 real (27 mm), largura leste-oeste do Brasil (cerca de 4.319 km), órbita de Júpiter (5,2 UA), 10 parsecs (32,6 anos-luz), 2 polegadas (5,08 cm).
- Ordem de grandeza do brilho refletido: Júpiter da ordem de 10⁻⁹ e Terra da ordem de 10⁻¹⁰ da luz do Sol, em luz visível (parágrafo 10). Conta aproximada na seção 5; [X1] confirma que missões futuras precisam detectar fontes 10¹⁰ vezes mais fracas que a estrela.

Confiança média (inferência ou simplificação da redação, marcada no texto como tal):

- "A lógica provável" de por que o brilho acelera a escavação (menos tempo de exposição por medida) (parágrafo 24). A NASA só diz que o brilho acelera o processo.
- Os filtros 1A, 1B e 1C como subdivisões da faixa de 575 nanômetros (parágrafo 30), apresentada como sugestão dos nomes; coerente com [X2], que lista Beta Car em imagem de campo estreito na banda 1.
- "Dezenas de horas" de trabalho (parágrafos 1 e 7), deduzidas de "dozens of hour-long iterations".
- A luz do planeta "chega por uma direção ligeiramente diferente, fica fora desse ajuste e atravessa o sistema" (parágrafo 22): simplificação didática do controle de frente de onda.
- Analogia do vaga-lume na borda de um farol (parágrafo 10) e do degrau de menos de um milímetro (parágrafo 20): comparações da reportagem, com a conta na seção 5.

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: a data de 17 de setembro de 2025 para os 6.000 exoplanetas e os dados de publicação de HR 8799 foram confirmados por resumos de busca na web, sem abrir as páginas (nasa.gov e o registro ADS não foram lidos na íntegra nesta checagem).
2. Valores lidos em gráficos: nenhum. As figuras são descritas só em termos visuais (cor, forma, tendência de escurecimento); nenhum valor de brilho foi lido nas imagens, e a NASA não informa a escala de brilho de cada quadro nem quantas iterações cada um representa.
3. Inconsistências da fonte (registradas no texto ou nas legendas, sem resolução): número de atuadores ("milhares" no texto da NASA; 1.600 na narração, sem dizer se por espelho ou no total; dois espelhos de 48 por 48 em 2020; "mais de 3.000" peças móveis no blog de novembro); créditos divergentes da mesma sequência (com e sem "JPL"; com e sem Robert Hurt) entre o texto da NASA e a página da animação; "would have complicated" e "could have complicated" nas legendas; "90 dias ou 2.200 horas" em [X2] (90 dias são 2.160 horas); páginas antigas da NASA ([HWO], [I24]) ainda falam em lançamento até maio de 2027.
4. Estágio de publicação que pode mudar: o texto da NASA foi atualizado em 8/12/2026 depois da publicação; [X2] é trabalho enviado a anais de congresso (não é artigo de periódico revisado) e diz que a lista de alvos "is subject to change"; a data de 1º de janeiro de 2027 para as operações científicas completas é meta ("by").
5. Licença e direitos das figuras: os créditos seguem exatamente o LEIAME das imagens, com "uso livre com crédito, conforme as diretrizes de mídia da NASA"; os termos específicos de material do JPL/Caltech e do Caltech/IPAC não foram conferidos.
6. Inferências da redação a validar: as do item "confiança média" da seção 3; a frase de que a estrela nunca se põe ao sul de cerca de 20 graus de latitude sul despreza a refração atmosférica; "a luz partiu por volta de 1913" usa a distância de 113 anos-luz da ficha, que tem incerteza não informada; "o recorde fica por conta do engenheiro" registra que o texto não traz número de comparação.
7. A NASA não informa o contraste obtido, o modo de observação, as máscaras usadas, o número de iterações, o tempo total da supressão nem se o requisito formal de 10⁻⁷ já foi atingido; a matéria diz isso explicitamente.
8. Endereços que não abriram (na apuração, não nesta checagem): páginas de etiqueta do Astrobiology.com "coronagraph" e "beta-carinae" (HTTP 429) e export.arxiv.org (recusado pelo proxy). Nesta checagem não houve novas requisições a sites além das buscas citadas.
9. Versão conferida: texto da NASA com data de modificação de 8/12/2026 (14h22 no horário da costa leste dos EUA), republicação do Astrobiology.com de 9/12/2026, [X1] versão 2 (24/9/2020), [X2] versão 1 (17/8/2026), página da animação e do vídeo narrado de 7/12/2026, blog do Roman de 1/9, 15/9, 30/9, 22/10 e 13/11/2026.
10. O dossiê registra "37 autores" para [X1]; a matéria foi corrigida para 36 (correção 1), mas o dossiê não foi alterado.
11. Contexto acrescentado pela revisão de texto depois desta checagem (definições de magnitude aparente, coordenadas celestes, espectro, difração, óptica adaptativa, oposição de fase, frente de onda, ponto L2, EMCCD, contraste, aberrações de baixa ordem, período de uso exclusivo e levantamento decenal Astro2020): conferido na auditoria final (seção 7) contra as fontes e como conhecimento consolidado, sem nova busca na web.

## 5. Contas refeitas

- Luz que passou: 100% − 99,9999% = 0,0001% = 1 × 10⁻⁶, um fóton por milhão; como o bloqueio é "mais de" 99,9999%, "menos de um" por milhão. Confere.
- Partida da luz: 2026 − 113 = 1913, antes da Primeira Guerra (1914). Confere.
- Distância em quilômetros: 113 × 9,4607 × 10¹² km = 1,069 × 10¹⁵ km, cerca de 1,07 quatrilhão. Confere.
- Estrela circumpolar: 90° − 69,72° (declinação de −69°43′01,9″) = 20,28°; nunca se põe ao sul de cerca de 20° S. Altura mínima (culminação inferior) = latitude − 20,28°: São Paulo, 23,55° − 20,28° = 3,3°; Curitiba, 25,43° − 20,28° = 5,2°; Porto Alegre, 30,03° − 20,28° = 9,8°. Confere com "uns 3 graus" em São Paulo.
- Coordenadas: 09:13:12.0 = 9h13min12s; −69:43:01.9 = 69 graus e 43 minutos de arco ao sul do equador. Confere.
- Magnitude: 5 − 1,7 = 3,3; 10^(0,4 × 3,3) = 10^1,32 = 20,9, "umas 20 vezes". Com 1,68, 21,4. Confere.
- Bilhão de segundos: 1.000.000.000 ÷ 31.557.600 s por ano = 31,7 anos, "quase 32". Confere.
- Brilho refletido: Júpiter, (71.492 km ÷ 778.500.000 km)² = 8,4 × 10⁻⁹, vezes albedo de cerca de 0,5 = 4 × 10⁻⁹ na fase cheia, cerca de 10⁻⁹ em fase intermediária; Terra, (6.371 ÷ 149.600.000)² = 1,8 × 10⁻⁹, vezes 0,37 = 7 × 10⁻¹⁰ na fase cheia, cerca de 2 × 10⁻¹⁰ em fase intermediária. "Da ordem de um bilionésimo" e "da ordem de um décimo de bilionésimo" conferem como ordem de grandeza.
- Separação de Júpiter a 10 parsecs: 5,2 UA ÷ 10 pc = 0,52 segundo de arco; 10 pc = 32,6 anos-luz, "cerca de 33". Confere.
- Moeda de 1 real a meio segundo de arco: 0,5″ = 0,5 ÷ 206.265 = 2,42 × 10⁻⁶ rad; 0,027 m ÷ 2,42 × 10⁻⁶ = 11.140 m, "cerca de 11 quilômetros". Confere.
- Segundo de arco: 1° ÷ 3.600. Confere.
- Guiagem: 1/100.000 de grau = 3.600″ ÷ 100.000 = 0,036″. Confere. (A analogia da NASA, moeda de dez centavos de 17,9 mm a 240 km, dá 17,9 mm ÷ 240 km = 7,5 × 10⁻⁸ rad = 0,015″; é compatível, porque o requisito é "melhor que" 0,036″.)
- Moedas: 25 centavos de dólar = 24,26 mm, "cerca de 2,4 centímetros", menor que a de 1 real (27 mm). Confere.
- Picômetro: 10⁻¹² m; átomo de hidrogênio de cerca de 100 pm (raio de Bohr de 52,9 pm, diâmetro de 106 pm); 10 pm = um décimo. Confere. Fita do DNA de cerca de 2 nm = 2.000 pm, 200 vezes 10 pm; compatível com "erros menores que a largura do DNA".
- Ampliação do espelho: 2 polegadas = 5,08 cm, "cerca de 5 centímetros". 4.300 km ÷ 0,05 m = 8,6 × 10⁷; 10 pm × 8,6 × 10⁷ = 0,86 mm (com 5,08 cm, 0,85 mm), "menos de um milímetro". Confere.
- Grade de atuadores: 48 × 48 = 2.304 por espelho (4.608 nos dois). Confere.
- Sinal de rádio até L2: 1.500.000 km ÷ 299.792 km/s = 5,0 s, "cerca de cinco segundos". Confere.
- L2 e a Lua: 1.500.000 km ÷ 384.400 km = 3,9, "quase quatro vezes". Confere.
- Horário: 7h27 EDT (UTC−4) = 11h27 UTC = 8h27 em Brasília (UTC−3); 8h22 EDT = 9h22 em Brasília. Confere.
- Intervalo: 30 de agosto a 12 de novembro = 1 + 30 + 31 + 12 = 74 dias = 10,6 semanas. Corrigido no texto (correção 4).
- Dias da semana: 7/12/2026 é segunda-feira (fonte); 27/9/2026 = 7/12 − 71 dias (10 semanas e 1 dia) = domingo; 30/8/2026 = 27/9 − 28 dias = domingo. Confere com "no domingo seguinte, 27 de setembro" e "num domingo, 30 de agosto".
- Contraste: 10⁻⁷ = 1 ÷ 10.000.000, "um décimo de milionésimo". Confere. Não foi convertido em porcentagem bloqueada, como deve ser.
- Separação do requisito: λ/D = 575 × 10⁻⁹ m ÷ 2,36 m = 2,44 × 10⁻⁷ rad = 0,050″; 6 λ/D = 0,30″ e 9 λ/D = 0,45″. Confere com "entre 0,3 e 0,45 segundo de arco".
- Tempo de observação: 90 dias × 24 h = 2.160 h; a fonte arredonda para 2.200 h (pendência 3).
- Do eclipse de Lyot ao Roman: de 1930–1931 a 2026, 95 a 96 anos, "quase um século". Confere.
- Desempenho: 99,9999% (fração bloqueada) e 10 milhões de vezes (contraste mínimo do critério) tratados como medidas diferentes, sem conversão. Confere com a fonte.

## 6. Figuras

- fig01 (imagem fixa da animação "Roman Cancels Out Beta Carinae’s Light", 2.512 × 1.413 px): idêntica ao arquivo baixado da NASA. A imagem mostra uma mancha arredondada azulada e granulada, com um ponto mais claro no centro, sobre fundo azul-escuro pontilhado, como dizem a legenda, o texto alternativo e o parágrafo 5. Datas de exposição (12/11 e 2–3/12/2026), três filtros, 113 anos-luz e motivos da escolha conferem com [AN] e com a legenda original. Crédito igual ao do LEIAME ("NASA, Caltech/IPAC, STScI; processamento: Garreth Ruane (JPL), Joon Seo (JPL)"). Marcador logo depois do parágrafo 5, que descreve essa imagem. Sem correção.
- fig02 (quadro 1 de 240 do vídeo): idêntico ao arquivo extraído. Mostra uma mancha circular clara, verde-água, com estrutura interna, sobre fundo granulado azul e preto. A legenda diz que é quadro de um vídeo da NASA, que a escala de brilho não é informada e que a sequência mostra tendência, não valores. Crédito igual ao do LEIAME (com JPL e Robert Hurt). Marcador logo depois do parágrafo 7, que descreve o primeiro quadro. Sem correção.
- fig03 (quadro 81 de 240): idêntico ao arquivo extraído. Mostra a mancha azul mais apagada, sobre fundo azul-escuro quase uniforme. A legenda ("quadro intermediário") está correta; o texto do parágrafo 24, que chamava o quadro de "do meio", foi corrigido (correção 3). Marcador entre os parágrafos 23 e 24, junto do parágrafo que descreve o quadro. Sem correção na legenda.
- fig04 (quadro 240 de 240): idêntico ao arquivo extraído. Mostra um contorno circular azul muito tênue, quase confundido com o fundo, com faixas internas mais escuras. Legenda, texto alternativo e parágrafo 30 conferem; a legenda atribui à NASA o bloqueio de mais de 99,9999% e diz que Beta Carinae não tem planetas conhecidos. Marcador logo depois do parágrafo 30, que descreve o último quadro. Sem correção.
- Nenhuma legenda cita outra figura pelo número; todas as quatro dizem que o material é da NASA, e as três do vídeo dizem que a luz residual diminui ao longo da sequência, como pede a ficha de apuração.
