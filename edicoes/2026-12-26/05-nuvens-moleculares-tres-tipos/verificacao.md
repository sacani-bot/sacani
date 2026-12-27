# VERIFICAÇÃO — matéria 05 (classificação em três tipos das nuvens moleculares do MWISP) · edição de 26 de dezembro de 2026

Checagem feita em 27 de dezembro de 2026 contra o PDF integral da versão v1 do arXiv (arXiv:2612.07214v1, 26 páginas, com tabelas, figuras e apêndices abertos página a página), o registro do arXiv, o registro do arXiv e os metadados da Crossref do artigo de dados do MWISP DR1 (arXiv:2512.08260; ApJS 282, 65) e o post do Astrobiology.com; "p. N" é a página do PDF da v1; "§N" é o N-ésimo parágrafo de texto da matéria na versão final (marcadores de figura não contam).

## 1. Quanto foi conferido

- materia.md: cerca de 340 afirmações (números com unidade e incerteza, nomes, afiliações, datas, estágio de publicação, citações entre aspas, relações de causa e efeito, contas da redação e contexto externo), parágrafo por parágrafo.
- figuras.json: 20 legendas, cerca de 140 afirmações, cada uma comparada com a legenda original e com a imagem; créditos e posição dos 20 marcadores.
- editorial.json: cerca de 15 afirmações (título, linha fina, chamada, fontes); fonte.json: cerca de 25 campos de metadados, conferidos contra o registro do arXiv e o PDF.
- Total aproximado: 520 afirmações.
- Saldo: nenhum número, nome, data ou citação errado na matéria; 7 imprecisões corrigidas (6 no texto, 1 numa legenda), 6 suavizações, 9 acréscimos de completude, 1 contexto externo acrescentado e 1 correção de metadado. A matéria passou de 46 para 49 parágrafos (três divisões para acomodar os acréscimos) e de 6.245 para 6.559 palavras.
- Validadores após as correções: materia APROVADO (0 erro, 0 aviso; 6.559 palavras, 49 parágrafos, 20 figuras no texto); editorial APROVADO; figuras APROVADO (20 figuras).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §11 (desenho da Tabela 1). Estava: "O Tipo 3 é um disco maior, em degradê do azul ao verde, com centro vermelho". Ficou: "em degradê do azul ao verde, amarelado perto do centro vermelho". Motivo: no esquema impresso, o degradê do Tipo 3 passa por tons amarelados antes do ponto vermelho central (p. 3, Tabela 1).
2. §22. Estava: "já foi medida em regiões isoladas da Via Láctea". Ficou: "em regiões específicas da Via Láctea". Motivo: o original diz "individual regions"; "isoladas" pode ser lido como nuvens isoladas, sentido técnico diferente (p. 9).
3. §25 (depleção). Estava: "No frio extremo, o CO gruda nos grãos de poeira". Ficou: "Em ambientes muito densos e frios, o CO gruda nos grãos de poeira". Motivo: o artigo situa a depleção "in very dense environments" (p. 9); o frio fica como contexto (ver seção 3).
4. §26. Estava: "uma mancha pequena, de poucas dezenas de pixels a julgar pelo gráfico". Ficou: "de cerca de 25 pixels, a julgar pelo gráfico". Motivo: os histogramas embutidos no mapa somam cerca de 24 a 26 pixels; leitura aproximada da reportagem (p. 10, mapa da nuvem 41430 em C¹⁸O).
5. §31 (métrica CWSS). Estava: "diminui com a diferença média entre eles". Ficou: "diminui com a diferença quadrática média entre eles". Motivo: o índice é f/S, com S definido como a raiz da média dos quadrados das diferenças canal a canal (p. 24, Apêndice C, equações C21 a C23).
6. §5 (contexto). Estava: "reúnem até cerca de 1 milhão de vezes a massa do Sol". Ficou: "reúnem de dezenas de milhares a cerca de 1 milhão de vezes a massa do Sol". Motivo: a faixa típica da literatura é de 10⁴ a 10⁶ massas solares, e o "até" soava como teto absoluto (contexto externo; não está na fonte).
7. figuras.json, fig11. Estava: "do Tipo 3, escolhida por ter área grande". Ficou: "do Tipo 3, de área angular relativamente grande". Motivo: o artigo apresenta a nuvem 70793 como exemplo "which has a relatively large angular area", sem dizer que esse foi o critério de escolha (p. 13).

### Suavização

8. §6. Estava: "sinal, segundo os autores, de que elas resistem bem a vieses de seleção". Ficou: "de que elas são relativamente robustas a efeitos de seleção da amostra". Motivo: "relatively robust against sample selection effects" (p. 1).
9. §21. Estava: "O que a faz subir é o tipo de nuvem." Ficou: "O que acompanha a subida é o tipo de nuvem." Motivo: a fonte mostra associação entre tipo e temperatura de excitação, não causa; o próprio artigo diz que a tendência pede processos físicos adicionais (p. 6–7).
10. §28. Estava: "Como os espectros de CO raramente têm o formato de sino de uma curva gaussiana". Ficou: "muitas vezes fogem do formato de sino". Motivo: "are often non-Gaussian" (p. 12).
11. §34. Estava: "o que dá só uns 10% no extremo baixo." Ficou: "o que dá só uns 10% no extremo baixo, segundo o texto." Motivo: o número vem do texto (p. 13); no gráfico de incerteza relativa da mesma nuvem, os pixels mais frios chegam a cerca de 14% a 16% (p. 14), ver pendência 6.
12. §41. Estava: "Uma antena menos nítida mistura regiões quentes e frias num mesmo pixel e apara os picos de brilho de onde sai a temperatura." Ficou: "O artigo não detalha o mecanismo; uma leitura possível, da reportagem, é que uma antena menos nítida mistura [...]". Motivo: a explicação não está na fonte, que só descreve o efeito (p. 16–17).
13. §43. Estava: "se correlaciona mais fortemente com a escala das nuvens, sinal de gás mais concentrado no centro". Ficou: "o que, segundo os autores, sugere gás mais concentrado no centro". Motivo: o artigo diz que essas nuvens "are expected to have more centrally concentrated gas distributions" (p. 17), e a correlação não aparece em gráfico nem tabela.

### Completude

14. §14. Acrescentados os extremos da Tabela 2: menor nuvem do Tipo 1 com 1 minuto de arco quadrado (pelas contas da reportagem, 2 × 2 pixels) e maior com 1.522; dispersão de velocidade máxima do ¹²CO de 6,76, 12,33 e 20,52 km/s e temperatura de brilho máxima de 3,10, 5,96 e 7,68 K nos Tipos 1, 2 e 3 (p. 4). O parágrafo foi dividido em dois.
15. §15. Acrescentados a base da avaliação de que as nuvens do Tipo 3 são locais (distribuição no céu e em velocidade), o método de Reid e colegas (2019) para as distâncias cinemáticas e a ausência de premissa sobre braços espirais (p. 6).
16. §16. Acrescentadas as medianas de ¹³CO e C¹⁸O da Tabela 1: temperatura de brilho de 0,84 e 1,34 K, dispersão de velocidade de 0,39 e 0,94 km/s e fluxo de 4,29 e 241,70 K km/s arcmin² para o ¹³CO (Tipos 2 e 3); 0,76 K, 0,37 km/s e 3,27 K km/s arcmin² para o C¹⁸O (Tipo 3) (p. 3). O parágrafo foi dividido em dois.
17. §24. Acrescentados "e a calibração" (motivo para não converter a coluna em H₂) e as incertezas de 10% a 40% associadas à hipótese de equilíbrio relatadas por Heyer e colegas em 2009 (p. 9–10). O parágrafo foi dividido em dois.
18. §25. Acrescentadas as hipóteses do cálculo do C¹⁸O: mesma temperatura de excitação do ¹²CO (LTE) e fator de preenchimento do feixe igual a 1 (p. 9).
19. §43. Acrescentada a correlação mais forte entre coluna média e temperatura de excitação, com coeficientes de 0,57 (Tipo 2) e 0,74 (Tipo 3) (p. 17; matriz de correlação, p. 18).
20. §45. Acrescentadas as distâncias de Kolmogorov–Smirnov entre as distribuições por pixel e por nuvem, de 0,23 a 0,43 conforme a grandeza e o tipo (p. 20, legendas do painel superior).
21. §47. Acrescentada a condição da conclusão: os modelos devem reproduzir as frações "once observational conditions are properly taken into account" (p. 21, item 3).
22. §48. Acrescentado o conteúdo do atlas (perfis de linha e mapas de temperatura de excitação, profundidade óptica e densidade de coluna) (p. 4).

### Contexto externo acrescentado

23. §25. "e frios", na frase sobre depleção: o congelamento do CO nos grãos ocorre no gás denso e frio (consenso da área; confiança alta). A fonte fala só em ambientes muito densos (p. 9).

### Metadados

24. editorial.json. Estava: "estimativa_palavras": 6245. Ficou: 6559, o número do validador após as correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados, conferidos por conhecimento da área; os itens marcados foram conferidos também nesta checagem):

- §1 e §9: ¹²CO J=1–0 em 115 GHz e comprimento de onda de 2,6 mm (a frequência está no registro do artigo de dados; o comprimento de onda é conta, seção 5); linhas de ¹³CO e C¹⁸O perto de 110 GHz (110,20 e 109,78 GHz).
- §2: o The Astrophysical Journal é da Sociedade Astronômica Americana.
- §4: Walter Baade definiu as populações estelares em 1944 (a referência Baade 1944, ApJ 100, 137, está na bibliografia, p. 24); o Galaxy Zoo é o projeto de Lintott e colegas, de 2008 (referência na p. 25, DOI 10.1111/j.1365-2966.2008.13689.x).
- §5: nuvens moleculares a 10–20 K; nuvens gigantes de dezenas a centenas de anos-luz e de 10⁴ a 10⁶ massas solares; transições rotacionais do H₂ fracas sem dipolo.
- §6: detecção do CO na Nebulosa de Órion em 1970 por Robert Wilson, Keith Jefferts e Arno Penzias; relações de Larson (1981) ligam tamanho, agitação e densidade (a referência está na p. 25). O mapa de Dame e colegas (2001) foi feito com o telescópio de 1,2 m do CfA e um gêmeo no Chile: conferido no resumo do arXiv astro-ph/0009217 nesta checagem.
- §7: razões isotópicas locais (¹²C/¹³C de dezenas; ¹⁶O/¹⁸O de centenas).
- §10: descrição do DBSCAN como agrupamento por densidade que descarta pontos isolados.
- §18: o FUGIN foi feito com o radiotelescópio de 45 m de Nobeyama, de resolução melhor que a do MWISP (o artigo só cita Umemoto et al. 2017, PASJ).
- §19 e §22: definições de temperatura de brilho, temperatura de excitação, LTE e profundidade óptica.
- §20: na Galáxia interna (longitude até 90°), a linha de visada passa mais perto do centro galáctico que o Sol.
- §27: densidade do ar ao nível do mar, cerca de 2,5 × 10¹⁹ moléculas por centímetro cúbico.
- §30: descrição geral do colapso hierárquico global (a parte "colapsos pequenos começam depois, mas se desenrolam mais depressa" está na fonte, p. 12).
- §43: a relação de Larson de densidade com tamanho implica coluna aproximadamente constante.
- §48: o Programa Nacional SKA da China está ligado ao Square Kilometre Array.
- §49: o Sol e os planetas se formaram numa nuvem molecular há cerca de 4,6 bilhões de anos.

Confiança média:

- §6: feixe de cerca de 8,5 minutos de arco no mapa de Dame e colegas (2001). Confirmado só por resumo de busca na web, que cita artigos posteriores com 8,5′ (há quem cite 8,4′); o resumo do próprio artigo fala em amostragem de 1/8 de grau (pendência 5).
- §46: descrição dos modelos de baixo para cima, de cima para baixo e de nuvens transitórias (o artigo só os nomeia, citando Dobbs et al. 2014, p. 19).

## 4. Pendências para o editor humano

1. Estágio de publicação: "aceito para publicação no The Astrophysical Journal" vem só do campo Comments do registro do arXiv; a folha de rosto do PDF ainda diz "Submitted to ApJ" e traz a data de 7 de dezembro de 2026, posterior ao envio ao arXiv (4 de dezembro). Na busca da coordenação na Crossref (27/12/2026), ainda não havia volume, páginas nem DOI da revista. O texto final da revista pode diferir da v1.
2. Licença e direitos das figuras: a v1 do arXiv está sob a licença não exclusiva de distribuição do arXiv, que não é licença aberta. As 20 figuras entram com o crédito "reprodução para fins jornalísticos". A decisão final é do editor.
3. Valores lidos em gráficos pela reportagem, e não escritos no texto da fonte: §20, núcleos acima de 16 K km/s e trechos com temperatura de excitação acima de 10 K na nuvem 41430 (a escala de cores satura em 20 K km/s e em 10 K); §26, mancha de C¹⁸O com cerca de 25 pixels; §32, índice de semelhança do C¹⁸O da nuvem de Maddalena perto de 0,007; §41, pico da distribuição de temperatura de cerca de 4,5 para 4,2 K depois da suavização.
4. Inconsistências da fonte, registradas e mantidas como estão no artigo:
   - ganho de sensibilidade de "∼2,5" no texto e na conclusão (p. 15 e 21) contra "twice the sensitivity" na legenda da figura (p. 16);
   - queda de 60% na incerteza da temperatura de excitação nas barras (0,10 para 0,04) contra "approximately 50%" no texto (p. 15–16);
   - legenda da Figura 5 citando uma coluna da esquerda vazia que não existe no recorte (p. 8);
   - texto que nega correlação clara da profundidade óptica (p. 16) contra coeficientes de −0,44/−0,58 e −0,34/−0,47 na matriz (p. 18);
   - correlação da coluna de pico com a escala afirmada sem gráfico nem tabela (p. 17);
   - interpretação ligada à temperatura de excitação para um gráfico de intensidade integrada de pico (p. 18);
   - item 4 da conclusão com redação truncada (p. 21);
   - eixo vertical do painel direito da Figura 11 com o rótulo 0.1 repetido (p. 14).
5. Contexto confirmado só por resumo de busca: o feixe de ~8,5′ do levantamento de Dame e colegas (2001), em §6. Se o editor preferir não depender da busca, a frase pode ficar só com "antenas de 1,2 metro".
6. Incerteza da temperatura de excitação no extremo baixo: o texto diz "about 10%" (p. 13), mas 0,5 K sobre cerca de 4 K dá 12,5% pelas contas da reportagem, e o gráfico da nuvem 70793 mostra valores de 14% a 16% nos pixels mais frios (p. 14). A matéria atribui os 10% ao texto.
7. Tabela 2: a linha de temperatura de brilho não repete a nota da Tabela 1 ("média sobre cada nuvem"). A matéria (§14) supõe a mesma definição e chama o valor de "temperatura de brilho média".
8. Dados públicos (§48): o artigo diz que o atlas e a tabela estão "publicly available" no ScienceDB, mas o PDF também traz um link privado anônimo, típico de revisão, que não foi reproduzido. O DOI 10.57760/sciencedb.28684 foi registrado em 4/12/2026 e resolve para scidb.cn, mas a reportagem não abriu o repositório. Convém confirmar que o conjunto está aberto antes de manter "já está aberto ao público" sem a atribuição ao artigo.
9. Inferências da redação, marcadas como tal no texto: o mecanismo do efeito da suavização (§41); "o que não espanta, porque ela é calculada a partir desse brilho" (§42), dedução da equação 1 (p. 6); a explicação geométrica de Galáxia interna (§20); as analogias (estádio, ovo frito, foto embaçada, canudo, floresta).
10. Endereços: o astrobiology.com não foi aberto (regra da redação), e o post foi conferido na cópia salva pela coordenação. O host scidb.cn não foi testado. A consulta ao arXiv (resumo de astro-ph/0009217) abriu normalmente.
11. Versão conferida: arXiv:2612.07214v1 (única versão no registro; PDF de 26 páginas).

## 5. Contas refeitas

- Luas cheias na faixa da DR1 (§1). Com 31,1′ de diâmetro, a Lua cobre π × (15,55′)² ≈ 759,6 arcmin² ≈ 0,211 grau quadrado. 2.310 / 0,211 ≈ 10.950, ou seja, "cerca de 11 mil": confere.
- Tamanho da faixa (§8). 220° × 10,5° = 2.310 graus quadrados. 2.310 / 41.253 (céu inteiro) = 5,60%: confere.
- Comprimento de onda (§9). c / 115,27 GHz = 299.792.458 / 115,27 × 10⁹ ≈ 2,60 mm: confere.
- Resolução contra Lua (§9). 31,1′ = 1.866″; 1.866 / 50 ≈ 37, ou seja, 1/37: confere.
- Área mediana contra Lua (§13). 7,00 / 760 = 0,92%, "cerca de 1%"; 313,12 / 760 = 41%, "perto de 40%": confere.
- Fluxo e área, do Tipo 1 ao Tipo 3 (§13). 2.039,52 / 6,80 = 299,9, "cerca de 300 vezes"; 313,12 / 7,00 = 44,7, "cerca de 45 vezes": confere.
- Intervalos de percentis (§14). Tipo 1: 7,00 − 3,75 = 3,25 e 7,00 + 11,25 = 18,25. Tipo 3: 313,12 − 263,37 = 49,75 ("cerca de 50") e 313,12 + 2.614,83 = 2.927,95 ("quase 2.930"): confere.
- Maior nuvem (§14). 55.861,25 / 760 = 73,5, "cerca de 74 luas cheias": confere.
- Pixels (§14, §17, §38). Pixel de 30″ = 0,25 arcmin². 1 arcmin² = 4 pixels (2 × 2); 7 arcmin² = 28 pixels; 38,25 arcmin² = 153 pixels: confere, e o último valor também está no texto (p. 15).
- Contagens (§3, §11). 92.727 + 10.486 + 304 = 103.517. Frações: 89,58%, 10,13% e 0,29%. 10.486 + 304 = 10.790 (número do artigo de dados): confere.
- Coluna de ¹³CO, Tipo 3 contra Tipo 2 (§23). 2,06 × 10¹⁵ / 6,24 × 10¹⁴ = 3,30: confere.
- Razão C¹⁸O/¹³CO das medianas (§26). 5,00 × 10¹⁴ / 2,06 × 10¹⁵ = 0,243, "0,24": confere; o texto da fonte diz "about 0.2".
- Extinção (§25). 15 magnitudes = 10^(15/2,5) = 10⁶, "1 milhão de vezes": confere.
- Densidade crítica contra ar (§27). 2,5 × 10¹⁹ / 10⁴ = 2,5 × 10¹⁵, "2,5 quatrilhões": confere.
- Leis de potência do índice CWSS (§32). Fator de mil em área: 1.000^(−0,096) = 0,515 ("cai pela metade") e 1.000^(−0,342) = 0,094 ("menos de um décimo"): confere.
- Abundância (§37). 0,06 / 0,25 = 24%: confere com o texto (p. 15).
- Massa (§38). √(10² + 24² + 3² + 1²) = √686 = 26,2%: confere com os ~26% da fonte.
- Preenchimento do feixe na massa (§38). 10% / √153 = 0,81%, "cerca de 1%": confere com o texto (p. 15). √153 = 12,4, "cerca de dez vezes menor" (§40), como diz a fonte (p. 16).
- Sensibilidade (§39). 0,47 / 0,2 = 2,35 e 0,25 / 0,1 = 2,5 (o texto diz ∼2,5). Quedas nas barras: (0,10 − 0,04) / 0,10 = 60%; (0,64 − 0,19) / 0,64 = 70%; (0,22 − 0,11) / 0,22 = 50%: confere.
- Agitação do gás (§44). 1,28 km/s × 3.600 s/h = 4.608 km/h, "cerca de 4.600 km/h": confere.
- Aproximação de linha fina (§44). 34% de subestimativa contra 25% de incerteza estatística típica (p. 18–19): números da fonte, sem conta nova.

## 6. Figuras

Comparação das 20 legendas com a legenda original e com a imagem, e posição de cada marcador:

- fig01 (p. 5): legenda confere; quatro painéis, dois em escala logarítmica, medianas tracejadas. Marcador depois de §13, que dá as medianas dos quatro painéis: adequado.
- fig02 (p. 6): confere; valores 7, 38,25, 313,12 e 131,125 impressos nas barras. Marcador depois de §17, sobre as áreas por isotopólogo e os 7 arcmin²: adequado.
- fig03 (p. 7): confere; nuvens 9952, 29787 e 41430, histogramas magenta nos cantos, escalas de 2 a 20 K km/s e de 3 a 10 K. Marcador depois de §19, que apresenta as três nuvens; §20 descreve os mapas: adequado.
- fig04 (p. 7): confere; medianas e desvios-padrão impressos, cinco faixas de latitude, Galáxia interna contra externa. Marcador depois de §20: adequado.
- fig05 (p. 8): confere. A legenda em português não cita a coluna vazia mencionada na original, que não aparece no recorte. Marcador depois de §22, logo antes de §23, que descreve os mapas: adequado.
- fig06 (p. 8): confere ("mais que o triplo" = 3,3 vezes). Marcador depois de §23: adequado.
- fig07 (p. 10): confere; mancha de C¹⁸O pequena dentro da área cinza; escala de coluna em unidades de 10¹⁵. Marcador depois de §25, que introduz o C¹⁸O; §26 descreve o mapa: adequado.
- fig08 (p. 10): confere. Marcador depois de §26: adequado.
- fig09 (p. 11): confere; DKS impressos; vermelho = um grumo, azul = vários. Marcador depois de §29: adequado.
- fig10 (p. 12): confere; ajustes y = 5,07x^−0,096 e y = 6,62x^−0,342 no painel (b); Maddalena em verde-claro e roxo. Marcador depois de §32: adequado.
- fig11 (p. 14): corrigida (item 7). O restante confere: ajustes em vermelho, eixos logarítmicos. Marcador depois de §34: adequado.
- fig12 (p. 14): confere; incerteza absoluta de Tex entre ~0,40 e ~0,70 K, centrada perto de 0,5 K e menor nos pixels mais quentes. Marcador depois de §35: adequado.
- fig13 (p. 15): confere; mediana de 3% impressa. Marcador depois de §37, que cita os 3%: adequado.
- fig14 (p. 16): confere; valores das barras impressos. A legenda usa "cerca de 2,5 vezes segundo o texto" e evita o "twice" da legenda original. Marcador depois de §39: adequado.
- fig15 (p. 17): confere; medianas 6,07, 9,62 e 16,31 K; cauda até ~40 K. Marcador depois de §40: adequado.
- fig16 (p. 17): confere. Marcador depois de §41: adequado.
- fig17 (p. 18): confere; coeficientes conferidos célula a célula; faixa da profundidade óptica de −0,58 a 0,25. Marcador depois de §42: adequado.
- fig18 (p. 18): confere. Marcador depois de §43: adequado.
- fig19 (p. 19): confere. Marcador depois de §44: adequado.
- fig20 (p. 20): confere; medianas por pixel impressas. Marcador depois de §45: adequado.
- Créditos: as 20 legendas trazem "Crédito: Yan et al. (2026), The Astrophysical Journal (aceito), arXiv:2612.07214 · reprodução para fins jornalísticos", como manda a ficha. Nenhuma legenda cita outra figura pelo número do artigo. Nenhuma imagem do post do Astrobiology.com foi usada.

## 7. Rodadas finais

Auditoria final feita em 27 de dezembro de 2026, depois da revisão de texto, contra o mesmo PDF da v1 (arXiv:2612.07214v1).

### Numeração

- Os números de parágrafo (§) e as contagens das seções 1 a 6 são os da versão conferida na checagem (49 parágrafos, 6.559 palavras).
- A revisão de texto dividiu em dois o antigo §6 (relações de Larson; mapa de Dame e colegas e algoritmos de recorte). Na versão final, do antigo §7 em diante, some 1 ao número.
- Exemplos: os valores lidos em gráficos da pendência 3 estão nos §21, §27, §33 e §42 da versão final; o feixe do mapa de Dame e colegas (pendência 5), no §7; os extremos da Tabela 2 (pendência 7), no §15; o repositório de dados (pendência 8), no §49.

### O que a revisão de texto mudou

- Matéria: passou de 49 para 50 parágrafos e de 6.559 para 6.813 palavras. Trocas de "cerca de" por "uns", "perto de" e "aproximadamente"; atribuições reescritas ("os autores" virou também "os pesquisadores", "a equipe", "o grupo", "o artigo", "Yan e colegas"); frases divididas ou reordenadas (§3, §7, §29, §50).
- Explicações acrescentadas para o leigo: feixe e minuto de arco (§7); DBSCAN como algoritmo do catálogo do MWISP (§7); segundo de arco (§10); mediana (§12); temperatura de brilho e unidade do fluxo (§14); percentis 16 e 84 como "dois terços centrais" (§15); brilho integrado e desvio-padrão (§21); 624 trilhões para 6,24 × 10¹⁴ (§24); densidades críticas por extenso (§28); grumos (§28); propagação de erros e erro relativo (§35); notação N(¹³CO) (§45); linha de base (§47); DOI (§49).
- Legendas: retoques em fig02, fig04, fig08, fig11 e fig19. Editorial: título, linha fina e chamada para redes reescritos.
- Postagem: retoques nos parágrafos 7, 9, 10, 13, 14, 16 e 17.

### Conferência das frases reescritas contra a fonte

Cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi comparado com o PDF. Conferem:

- §3: "crescem em geral" (resumo: "monotonic increase", p. 1).
- §6: "essas relações são relativamente robustas", agora mais fiel ao original ("such relations are relatively robust", p. 2) que o "elas" anterior.
- §7: DBSCAN como algoritmo do catálogo (registro do artigo de dados).
- §12: proporcionalidade do desenho à área mediana (nota a da Tabela 1, p. 3).
- §16: "reforçam essa leitura" ("further supported", p. 6).
- §19: amostras do mesmo cubo e do mesmo algoritmo refletindo as diferenças relativas entre tipos (p. 20).
- §22: coalescência e "conclui a equipe" (p. 6–7).
- §23: profundidade óptica "em geral baixa" em trabalhos anteriores ("generally been reported", p. 9).
- §25: abundância e calibração; 30% de Ripple e colegas; 10% a 40% de Heyer e colegas (p. 9–10).
- §26: 15 magnitudes no C¹⁸O e 3 a 5 no ¹³CO (p. 9).
- §28: 10², 10³ e 10⁴ por centímetro cúbico (p. 11).
- §29: razão sinal-ruído e nuvem de Maddalena (p. 11–12).
- §38: "aproximadamente 30%" do fator de conversão (p. 15).
- §41: separação mais nítida na Tex de pico ("more clearly reflected", p. 16).
- §45: 34% contra 25% (p. 18–19).
- §48: "levadas em conta as condições de observação" (p. 21).
- §50: "há 4,6 bilhões de anos", sem "cerca de": contexto externo, valor já arredondado; mantido.

Corrigidas nesta rodada:

1. Matéria, §19 da versão final. Estava: "numa mesma região do terceiro quadrante da Galáxia, entre 180° e 270° de longitude". Ficou: "numa mesma região do terceiro quadrante da Galáxia, o das longitudes entre 180° e 270°". Motivo: o artigo diz só "over the same Galactic region in the third quadrant" (p. 20). A redação da revisão dava a entender que a comparação cobriu todo o intervalo de 180° a 270°, impossível porque a DR1 termina em 229,75°. Agora os graus definem o quadrante, não a região comparada.
2. Matéria, §44 da versão final. Estava: "Um último gráfico põe a dispersão de velocidade". Ficou: "Mais um gráfico põe a dispersão de velocidade". Motivo: depois desse gráfico o artigo traz outros dois (os dois métodos de cálculo da coluna e a estatística por pixel, p. 19–20), descritos nos parágrafos seguintes.
3. figuras.json, fig04. Estava: "quase se sobrepõem, sinal de que a temperatura muda de um tipo para outro, mas não com a posição na Via Láctea". Ficou: "quase se sobrepõem, sinal de que a temperatura não muda de modo significativo com a posição na Via Láctea, ao contrário do que ocorre entre os tipos". Motivo: a sobreposição das curvas do centro e da direita só indica a ausência de variação com a posição; a variação entre tipos está no painel da esquerda. O artigo fala em ausência de diferença "significativa" (p. 7 e 16).

### Auditoria da postagem e do kit

- Conferidos contra a matéria e a fonte:
  - contagens: 103.517 nuvens; 92.727 (89,6%), 10.486 (10,1%) e 304 (0,3%);
  - dados do levantamento: 2011 a 2022; antena de 13,7 metros; cerca de 11 mil luas cheias (conta);
  - medianas: 1% e 40% da Lua (conta); 0,40 e 1,28 km/s; 4.600 km/h (conta); 4,70 e 6,92 K; 100, 1.000 e 10.000 partículas por centímetro cúbico; 0,776 e 0,286; 26%;
  - data de envio: 4 de dezembro de 2026.
- Citações: "parece herdar boa parte da estrutura de velocidades" ("appears to inherit much of the velocity structure", p. 12) e "pode ser afetada pelos limites de detecção das observações" (p. 4).
- Também conferidos: aspas curvas; estágio "aceito para publicação"; link do "Saiba mais" igual ao DOI de fonte.json; palavra-chave e as quatro secundárias presentes na postagem.
- Postagem: nenhuma correção.
  - "Poucas nuvens abrigam formação de estrelas" equivale a "only a small fraction of the overall molecular cloud population" (p. 19) e está atribuída aos autores.
  - "Cobrem só erros de medida" repete o artigo ("we include only measurement errors", p. 14).
  - "Cada versão do CO [...] respectivamente" segue a ordem ¹²CO, ¹³CO e C¹⁸O apresentada nos parágrafos anteriores.

Corrigido no kit:

4. seo.alternativos[0]. Estava: "Nuvens moleculares da Via Láctea cabem em três tipos, aponta estudo". Ficou: "Nuvens moleculares da Via Láctea ganham classificação em três tipos". Motivo: a divisão é uma proposta de classificação pelas linhas detectadas, não a descoberta de que as nuvens se encaixam naturalmente em três tipos.
5. seo.meta_descricao. Estava: "só 304 têm a marca do gás mais denso". Ficou: "só 304 mostram a marca do gás mais denso". Motivo: o tipo depende do que foi detectado; "têm" afirmaria a ausência nas demais (p. 4–5).
6. meta_texto, parágrafo 2. Acrescentado "versão com carbono-13" depois de "¹³CO", sigla que estava sem explicação.
7. meta_texto, parágrafo 3. Estava: "indício de que se descolam do entorno. Os autores alertam que a divisão depende da sensibilidade da antena". Ficou: "indício, segundo os autores, de que se descolam do entorno. Eles alertam que a divisão pode depender da sensibilidade da antena". Motivo: a leitura do desacoplamento é dos autores ("we find evidence", p. 1), e o artigo diz que a classificação "may be affected" pelos limites de detecção (p. 4).

### Metadados

- tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas: 30 itens, em maiúsculas, sem repetição.
- editorial.json: estimativa_palavras atualizada de 6.813 para 6.814 depois da correção 1.
- seo.contagem_palavras (819) e seo.contagem_paragrafos (18) iguais aos números do validador.
- fonte.json: veiculo_curto e licenca_curta presentes e publicáveis.
- Créditos das 20 figuras com autor, ano, veículo, estágio e licença. Nenhuma legenda cita figura pelo número do artigo.
- Nenhum caminho de máquina nem anotação de trabalho nos arquivos da pasta da matéria.

### Alterado por último, sem nova conferência independente

- As correções 1 a 7 desta rodada e a atualização de estimativa_palavras. Foram feitas pelo auditor com a fonte ao lado, mas não passaram por outra checagem.
- Todo o resto da revisão de texto foi conferido nesta rodada.

Estado final: reportagem com 6.814 palavras, 50 parágrafos e 20 figuras; corpo da postagem com 819 palavras e 18 parágrafos; total da postagem de 843 palavras, contando corpo, intertítulo (5), linha da revista (16) e "Saiba mais" (3); seis validadores (fonte, figuras, matéria, editorial, kit e postagem) APROVADOS, com 0 erro e 0 aviso.

Revisão final da edição: duas mudanças de texto, feitas depois da auditoria acima; nenhuma altera as contagens. Nenhum achado confirmado ficou sem aplicar. Uma conferência independente posterior checou as mudanças contra o artigo (p. 6) e só corrigiu este registro: as formas N(13CO) e τ(13CO) estão apenas na legenda_original, não na legenda_pt.

- post-blog.md, parágrafo 7. Estava: "Assim é o ¹²CO, de linha opticamente espessa, que mostra só a camada externa da nuvem, enquanto o ¹³CO e o C¹⁸O soam como apitos raros". Ficou: "Assim é o ¹²CO, cuja linha, sinal de rádio opticamente espesso, mostra só a camada externa da nuvem, enquanto ¹³CO e C¹⁸O soam como apitos raros". Motivo: "linha", no sentido de linha espectral, aparecia sem explicação e volta nos parágrafos 12 e 13; o prompt 03 pede termo técnico explicado em meia frase na primeira vez. O artigo fala em "optically thick emission lines, such as 12CO (J = 1 → 0)" (p. 6). O parágrafo segue com 50 palavras.
- figuras.json, legenda_pt de 18 figuras (fig01 a fig03, fig05 a fig14 e fig16 a fig20). Estava: "12CO", "13CO" e "C18O", 56 vezes. Ficou: "¹²CO", "¹³CO" e "C¹⁸O". Motivo: a página mostrava duas grafias da mesma molécula; a reportagem, a postagem e o kit usam sobrescrito (formatos.md, "Fórmulas e unidades em Unicode"). Só a grafia mudou. Ficaram como estavam a legenda_original, o alt, o crédito e as tags "13CO" e "C18O".
- editorial.json e fonte.json: só ganharam a quebra de linha no fim do arquivo (formatos.md, seção 1), sem mudança de conteúdo.

Estado final: reportagem com 6.814 palavras, 50 parágrafos e 20 figuras; corpo da postagem com 819 palavras e 18 parágrafos; total da postagem de 843 palavras, contando corpo, intertítulo (5), linha da revista (16) e "Saiba mais" (3); seis validadores (fonte, figuras, matéria, editorial, kit e postagem) APROVADOS, com 0 erro e 0 aviso.

Revisão final da edição: a coordenação, depois da rodada de aplicação, em figuras.json, a primeira frase do texto alternativo da fig03 (53 palavras) e a segunda frase da legenda em português da fig20 (56 palavras) foram divididas, por passarem do teto de 50; sem mudança de conteúdo.

Estado final: reportagem com 6.814 palavras, 50 parágrafos e 20 figuras; corpo da postagem com 819 palavras e 18 parágrafos; total da postagem de 843 palavras, contando corpo, intertítulo (5), linha da revista (16) e "Saiba mais" (3); seis validadores (fonte, figuras, matéria, editorial, kit e postagem) APROVADOS, com 0 erro e 0 aviso.
