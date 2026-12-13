# VERIFICAÇÃO — matéria 01 (filtro de vários feixes do FAST na direção de K2-18) · edição de 12 de dezembro de 2026

Checagem feita em 13 de dezembro de 2026 contra o texto integral do artigo de Tao et al. no arXiv (arXiv:2612.05154v1, PDF de 23 páginas, com tabelas, equações e as sete figuras conferidas diretamente no PDF), a página de resumo do arXiv e o post do Astrobiology.com de 12 de dezembro de 2026; "p. N" é a página do PDF da versão v1 do arXiv.

## 1. Quanto foi conferido

- materia.md: cerca de 330 afirmações checáveis (números, unidades, datas, horários, nomes, instituições, versões de programas, atribuições, citações entre aspas, relações de causa e comparações), parágrafo por parágrafo.
- figuras.json: cerca de 50 afirmações (7 legendas, 7 textos alternativos, créditos, rótulos e páginas), comparadas com as legendas originais e com as imagens.
- editorial.json e fonte.json: cerca de 45 afirmações (título, linha fina, chamada, etiquetas, autoria, afiliações, identificadores, estágio, licença).
- Total: cerca de 425 afirmações conferidas.
- Saldo: 17 erros e imprecisões corrigidos (14 no texto e 3 nas legendas), 4 suavizações, 9 acréscimos de completude, nenhum contexto externo novo e 2 ajustes de metadados e formato. Todas as 23 citações diretas da matéria foram localizadas na fonte e conferem com o original.
- Validadores, depois das correções: materia APROVADO (5.825 palavras, 45 parágrafos, 7 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO (7 figuras); fonte APROVADO. estimativa_palavras regravada em editorial.json: 5.825.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 1. Estava: "Quando a sessão terminou, os programas de busca tinham anotado 2.325.131 disparos nos sete feixes usados na análise". Ficou: "Mais tarde, quando os dados dessa sessão passaram pelo programa de busca, os sete feixes usados na análise renderam 2.325.131 disparos". Motivo: a busca com o BLISS foi feita depois, sobre os produtos HDF5 convertidos, e não durante a sessão; o número é o total de hits dos sete feixes em 9 de maio (p. 3 e Tabela 4, p. 14).
2. Parágrafo 8. Estava: "Essas populações, prossegue o texto, exigem métodos de filtragem" (logo depois de citar "a primeira frase do resumo"). Ficou: "Essas populações, diz a introdução do artigo, exigem métodos de filtragem". Motivo: a frase sobre "regras de seleção explícitas e limites quantificados de preservação do sinal" está na introdução, não no resumo (p. 1).
3. Parágrafo 9. Estava: "na província de Guizhou, no sul da China". Ficou: "no sudoeste da China". Motivo: Guizhou fica no sudoeste da China (contexto externo consolidado, confirmado em documentos do próprio observatório).
4. Parágrafo 12. Estava: "examinou o contexto de todos os feixes antes de julgar cada candidato". Ficou: "examinou o contexto dos sete feixes". Motivo: a inspeção usou o M01 e os seis feixes de referência, não os 19 (p. 3 e p. 11).
5. Parágrafo 22. Estava: "num corredor de 15 hertz em torno do risco". Ficou: "num corredor que se estende 15 hertz para cada lado do risco". Motivo: 15 Hz é a meia-largura do corredor (h_cont, Equação 10, p. 7; "Continuity half-width", Figura 5, p. 18).
6. Parágrafo 24. Estava: "Tudo foi fixado com os dados de maio e aplicado sem mudança aos de julho." Ficou: "As definições das pontuações, os parâmetros do agrupamento e esses limiares foram fixados com os dados de maio e aplicados sem mudança aos de julho, mas cada data teve o próprio agrupamento, ajustado aos seus dados científicos." Motivo: o artigo fixa definições, hiperparâmetros e limiares em maio, mas cada época tem escala e estrutura de densidade próprias (p. 1 e p. 7).
7. Parágrafo 27. Estava: "com folga de 10 quilohertz para a vizinha". Ficou: "com folga de pelo menos 10 quilohertz". Motivo: "at least 10 kHz between neighboring window edges" (p. 8).
8. Parágrafo 28. Estava: "e esses correspondentes prévios caíram na pré-seleção sem entrar na conta". Ficou: "as de número 22 e 103 [...]. Esses correspondentes prévios caíram na pré-seleção, e nenhuma das duas injeções entrou na conta final de recuperadas." Motivo: a frase original era ambígua; o artigo diz que nenhum dos dois identificadores contribui para a recuperação final (p. 10).
9. Parágrafo 29. Estava: "os sinais de teste recuperados formam uma nuvem no alto, perto da continuidade máxima". Ficou: "aparecem, pela leitura que a reportagem faz da figura, sobretudo na parte de cima". Motivo: leitura de gráfico, não escrita no texto da fonte; e no painel de 18 de julho a nuvem fica em torno de 0,8 a 0,9, não perto do máximo (Figura 4, p. 13).
10. Parágrafo 32. Estava: "Com as pontuações fixas, mudar o tamanho mínimo de grupo para 30 ou 70 manteve as 900 recuperações de maio e deixou 3.007 ou 3.139 linhas científicas". Ficou: "Num teste só com os dados de maio e com as pontuações fixas, mudar o tamanho mínimo de grupo de 50 para 30 ou 70 manteve as 900 recuperações e deixou 3.007 ou 3.139 linhas científicas, contra 3.088 na configuração adotada." Motivo: o teste de pontuações fixas foi feito só com maio; as contagens de linhas são de maio, não do total (p. 11 e p. 14).
11. Parágrafo 34. Estava: "Estreitar o corredor de continuidade para 7,5 hertz custou 326 recuperações, e alargá-lo para 22,5 hertz rendeu 7.788 linhas e 18 sinais a mais." Ficou: "para 7,5 hertz de cada lado [...] e alargá-lo para 22,5 hertz rendeu 7.788 linhas e um saldo de 18 sinais." Motivo: 18 é ganho líquido (21 ganhos e 3 perdas), e os valores são meias-larguras (Tabela 10, p. 18; p. 17 e p. 21).
12. Parágrafo 41. Estava: "Os autores advertem que as estimativas omitem perdas". Ficou: "omitem parte das perdas, como as da deriva, da filtragem e da resposta dos vários feixes". Motivo: tradução fiel de "omit some losses from drift, morphology, filtering, duty cycle, and multibeam response" (p. 19).
13. Parágrafo 43. Estava: "e nem a chamada exata nem a versão histórica do setigen puderam ser verificadas". Ficou: "e nem a chamada exata do gerador nem a versão do setigen usada na época foram confirmadas por um registro de execução preservado". Motivo: o artigo diz que não foram verificadas a partir de um registro preservado, não que a verificação tenha sido impossível (p. 8 e p. 21).
14. Parágrafo 45. Estava: "chegariam aqui por volta de 2150". Ficou: "por volta de 2151". Motivo: dezembro de 2026 mais 124,04 anos dá o começo de 2151 (conta na seção 5), coerente com a conta de 1901 do parágrafo 13.
15. Legenda da figura dos espectros dinâmicos (fig03). Estava: "As cores foram normalizadas painel a painel e não comparam o ganho entre noites." Ficou: "[...] e não representam ganhos calibrados dos feixes." Motivo: tradução fiel de "do not represent calibrated beam gains" (p. 9).
16. Legenda da figura de sensibilidade aos parâmetros (fig05). Estava: "a largura gaussiana da pontuação de voto". Ficou: "o desvio-padrão da curva gaussiana da pontuação de voto [...], estes dois de 7,5 a 22,5 Hz". Motivo: o parâmetro é o desvio-padrão σ_vote, não a largura (p. 7 e p. 18). No texto alternativo, as cores das quatro séries foram corrigidas (só os losangos são pretos).
17. Legenda do arranjo de feixes (fig02). Estava: "com a numeração oficial". Ficou: "com a numeração publicada na literatura". Motivo: o original diz "published beam numbering" (p. 5).

### Suavização

1. Parágrafo 3. Estava: "e o de provar que a peneira não engole o que deveria reter". Ficou: "e o de medir quanto a peneira preserva daquilo que deveria reter". Motivo: a validação mede preservação para a população testada e "não estabelece completude perto do limiar de detecção" (p. 1 e p. 21).
2. Parágrafo 13. Estava: "Um segundo planeta, K2-18 c". Ficou: "Um candidato a segundo planeta, K2-18 c". Motivo: o artigo o trata como candidato por velocidade radial, de status "ainda debatido" (p. 2).
3. Parágrafo 18. Estava: "Nos dados de K2-18 entre 1.050 e 1.450 megahertz, essas faixas brilhantes se repetem". Ficou: "[...], a julgar pela figura, essas faixas brilhantes se repetem". Motivo: leitura da Figura 3, não escrita no texto da fonte (p. 9).
4. Parágrafo 35. Estava: "Em maio, as curvas quase coincidem, e em julho os candidatos tendem a pontuar mais alto." Ficou: "Pela leitura que a reportagem faz do gráfico, em maio as curvas quase coincidem [...]". Motivo: leitura da Figura 6; o texto da fonte não descreve as curvas assim (p. 19).

### Completude

1. Parágrafo 10. Acrescentado que as larguras de feixe de 2,8 a 3,4 minutos de arco valem "ao longo da banda L" e são medidas publicadas antes, "não refeitas nestas observações" (p. 2).
2. Parágrafo 28. Acrescentada a tolerância de deriva do casamento de recuperação: três passos da grade, 0,019 hertz por segundo em maio e 0,038 em julho (p. 10).
3. Parágrafo 29. Acrescentadas as porcentagens por data (90,00%, 96,40% e 95,10%) e o intervalo de Wilson de 95% do total (92,92% a 94,64%), com a ressalva dos autores de que é descritivo porque as injeções compartilham o fundo de cada data (Tabela 6, p. 15; p. 10).
4. Parágrafo 30. Acrescentado que a divisão 28 + 2 compara as duas regras finais, e não etapas em sequência, e que a intensidade nominal q não mostrou tendência regular entre os sinais sem par inicial (p. 13 e p. 14; Tabela 7, p. 16).
5. Parágrafo 31. Acrescentado que as duas perdas extras da hierarquia foram atribuídas com alta força de pertencimento a grupos rejeitados, e não perdidas na fronteira entre grupos (p. 14).
6. Parágrafo 32. Acrescentados o valor de referência de 3.088 linhas, o tamanho mínimo de grupo adotado (50) e o parâmetro de densidade local adotado (20) e testado (10 ou 30) (p. 7 e p. 14).
7. Parágrafo 33. Acrescentado que, com k = 3,0, a equipe perdeu 327 recuperações e não ganhou nenhuma (p. 17; Tabela 10, p. 18).
8. Parágrafo 34. Acrescentado o teste da escala do voto (7,5 ou 22,5 Hz), com 2.795 e 2.805 sinais recuperados (Tabela 10, p. 18).
9. Parágrafo 40. Acrescentados os parâmetros da estimativa pelo radiômetro: relação sinal-ruído mínima de 10, canais de 7,45 Hz, duas polarizações, A_ef/T_sis = 2.000 m²/K e nenhuma soma coerente das datas (p. 19).

### Contexto externo acrescentado

Nenhum. A única mudança em contexto externo foi a correção de "sul" para "sudoeste" da China (item 3 dos erros).

### Metadados

1. editorial.json: estimativa_palavras de 5.554 para 5.825, com o número do validador.
2. Formato: o antigo parágrafo da sensibilidade aos parâmetros de pontuação (166 palavras depois dos acréscimos) foi dividido em dois (parágrafos 33 e 34), e o da equação do radiômetro (195 palavras) também (parágrafos 40 e 41), sem mudar a ordem das frases além da passagem da comparação com Itaipu para o começo do parágrafo 41. A matéria tem 45 parágrafos, dentro do teto de 50.

## 3. Contexto externo mantido (não está na fonte)

### Confiança alta (fato consolidado; quando indicado, confirmado por busca na web ou pelos títulos das referências do próprio artigo)

1. K2-18 fica na constelação do Leão (coerente com as coordenadas da p. 2).
2. 11h10 do Tempo Universal correspondem a 19h10 no horário de Pequim (UTC+8), "começo da noite".
3. FAST: maior radiotelescópio de prato único do mundo; concluído em 2016 e operado pelos Observatórios Astronômicos Nacionais da Academia Chinesa de Ciências; numa depressão cárstica de Guizhou, no sudoeste da China; usa a cada momento uma área de cerca de 300 metros dos 500; superfície ativa; cabine dos receptores suspensa por cabos. Confirmado por busca (documentos técnicos do observatório, entre eles o de Nan et al. 2011, citado pelo artigo).
4. Banda L definida como a faixa de cerca de 1 a 2 gigahertz.
5. Cocconi e Morrison, 1959, na Nature (referência do artigo, p. 22), propuseram buscar perto de 1.420 MHz, linha do hidrogênio neutro; o hidrogênio é o elemento mais abundante do Universo; Projeto Ozma, de Frank Drake, em 1960, em Green Bank, mirando Tau Ceti e Epsilon Eridani.
6. Canal de FM de 200 quilohertz.
7. Breakthrough Listen, lançado em 2015 com financiamento privado, usa em muitas buscas a alternância de apontamentos no alvo e fora dele.
8. Lua cheia com cerca de 30 minutos de arco; parsec de cerca de 3,26 anos-luz.
9. K2-18 b descoberto pela missão K2 do Kepler (Montet et al. 2015, referência do artigo) e situado na zona habitável (título de Benneke et al. 2019); órbita bem menor que a da Terra (semieixo de cerca de 0,16 unidade astronômica).
10. Estudos da atmosfera, com atribuição e sem afirmar bioassinatura: vapor d'água com o Hubble (Benneke et al. 2019); metano, dióxido de carbono e indício fraco de DMS com o James Webb (Madhusudhan et al. 2023, da Universidade de Cambridge); novas observações em 2025 (Madhusudhan et al. 2025); explicação por mini-Netuno rico em gás sem superfície habitável (Wogan et al. 2024, cujo título diz exatamente isso); evidência insuficiente de DMS (Luque et al. 2025, cujo título diz exatamente isso). DMS produzido na Terra sobretudo por organismos marinhos.
11. VLA no Novo México, do Observatório Nacional de Radioastronomia dos Estados Unidos; MeerKAT, sul-africano.
12. 3I/ATLAS, cometa interestelar descoberto em 2025.
13. BLC1: sinal captado em 2019 pelo radiotelescópio de Parkes, da CSIRO, na direção de Proxima Centauri, depois atribuído a interferência (Sheikh et al. 2021, referência do artigo).
14. turboSETI, programa usado há anos pelo Breakthrough Listen.
15. Dezhou, na província de Shandong (coerente com o financiamento da Fundação de Ciências Naturais de Shandong, p. 22).
16. SKA em construção na África do Sul e na Austrália.
17. Potência instalada de Itaipu: 14 mil megawatts.
18. Física geral: efeito Doppler da sirene, aceleração centrípeta da rotação da Terra no equador, relação entre EIRP e ganho de antena (um transmissor direcional alcança a mesma EIRP com menos potência).

### Confiança média

1. "As fontes naturais de linhas mais finas que se conhecem, os masers astrofísicos, [...] emitem linhas com centenas de hertz de largura ou mais": a busca mostrou que a literatura de SETI repete cerca de 500 Hz (Cohen et al. 1987), com variações de 300 Hz a 1 kHz conforme a fonte; a formulação da matéria cobre essa faixa. Confirmado só por resumo de busca.
2. "Um sinal que não escorrega nada tende a vir de algo preso à própria Terra": heurística comum nas buscas de banda estreita; a matéria logo em seguida cita o artigo dizendo que deriva zero, sozinha, não justifica a rejeição (p. 11).
3. "o vazamento de um radar também contaria" como tecnoassinatura: noção geral da área, sem fonte específica.

## 4. Pendências para o editor humano

1. Estágio de publicação: o artigo está aceito na The Astronomical Journal segundo o campo Comments do arXiv; ainda não há volume, página nem DOI da revista. A versão final pode mudar números e frases; a matéria cita a revista só como "aceito para publicação". Versão conferida: arXiv:2612.05154v1, enviada em 3 de dezembro de 2026 (PDF de 23 páginas, 7 figuras, 10 tabelas).
2. Licença e direitos: a versão do arXiv está sob a licença padrão não exclusiva do arXiv, que não é Creative Commons. As sete figuras entram como "reprodução para fins jornalísticos"; a decisão de publicá-las é do editor.
3. Valores e descrições lidos em gráficos, e não escritos no texto da fonte: parágrafo 18 (faixas de interferência que se repetem nas três datas ou aparecem numa só, Figura 3); parágrafo 29 (sinais recuperados na parte de cima do espaço das pontuações, Figura 4); parágrafo 35 (curvas cumulativas que quase coincidem em maio e candidatos com pontuação mais alta em julho, Figura 6); legenda da fig05 ("sobretudo em maio"); legenda da fig06 (a mesma leitura das curvas); parágrafo 37 e legenda da fig07 (descrição visual de "riscos inclinados" e "riscos regularmente espaçados"). As derivas dos dois exemplos (0 e −0,102514 Hz/s) estão escritas nos títulos dos painéis da Figura 7 (p. 20).
4. Contexto confirmado só por resumo de busca: largura mínima das linhas de masers (cerca de 500 Hz); ano de conclusão do FAST (os documentos achados previam a conclusão para setembro de 2016; o fato é amplamente registrado).
5. Inferências e comparações da redação, todas marcadas no texto como contas da reportagem ou analogias: "perto de 2 mil disparos por segundo"; "quase 27 mil vezes mais estreitos" que um canal de FM; aceleração de 0,034 m/s² e deriva de 0,16 Hz/s pela rotação da Terra; 1,0 a 1,4 m/s² para 5 Hz/s; 124 anos-luz, 1901 e 2151; "quase 7 mil vezes" (feixe contra a separação Terra-Sol vista de K2-18); "cerca de 40 minutos de céu"; EIRP de maio igual a "quase dez vezes" a potência instalada de Itaipu (EIRP e potência instalada são grandezas diferentes; o texto já avisa que um transmissor direcional chega à mesma EIRP com uma fração disso); "o agrupamento não é o principal vilão" (interpretação apoiada nas pp. 20–21); analogias do técnico de som, do raio X do aeroporto, do palheiro e dos filtros de spam.
6. Divergência entre a ficha e a fonte: a ficha menciona o código "no GitHub e no Zenodo", mas a seção de disponibilidade do PDF só indica o GitHub para o código (o único Zenodo do artigo é o do programa BLISS, na referência de West 2026). A matéria cita só o GitHub, como o PDF.
7. Inconsistências menores da própria fonte, sem efeito na matéria: o artigo cita "Tao et al. 2023a" sem que exista um "2023b" na lista de referências; o próprio artigo registra que contagens anteriores de eventos do turboSETI (119, 170 e 113) incluíam uma linha de cabeçalho e usa 118, 169 e 112 (p. 17).
8. Inspeção humana: as seções 3.7.2 e 4.7 dizem que um único autor avaliou as 5.257 trilhas, e a seção 5.4, que "os autores confirmam" a inspeção da lista completa (pp. 11, 17 e 21). Não é contradição; a matéria diz que a inspeção foi de uma pessoa, sem segundo revisor e sem registro de motivos por candidato.
9. Endereços: nenhum endereço foi recusado nesta etapa; a checagem usou as cópias do PDF, da página de resumo do arXiv e do post do Astrobiology.com baixadas na apuração, mais buscas na web para o contexto externo.
10. Título, linha fina e chamada (editorial.json) foram conferidos: não sugerem sinal nem detecção; "761.896 alarmes" são os hits do feixe central, filtrados com a ajuda dos sete feixes, o que o título descreve corretamente.
11. Postagem curta (conferida só na rodada final, seção 7): a comparação com "quase dez Maracanãs lotados" é conta da redação (761.896 ÷ 78.838 lugares, capacidade atual do estádio, = 9,7), com a capacidade tirada de conhecimento geral e não confirmada por busca nesta etapa; também são da redação o "ginásio com uns 5 mil lugares", o técnico de som e os inspetores de aeroporto. Com outra cifra de capacidade (há registros de cerca de 73 mil lugares, o que daria 10,4), a frase passaria a "uns dez Maracanãs".
12. Leitura de gráfico também na legenda da fig04 ("concentrados no alto do gráfico", sobre os sinais de teste recuperados), na mesma linha do parágrafo 29 (pendência 3).

## 5. Contas refeitas

1. Distância: 38,03 pc × 3,2616 anos-luz por parsec = 124,04 anos-luz, "cerca de 124".
2. Partida e chegada da luz: 2025 − 124 = 1901; dezembro de 2026 + 124,04 anos = começo de 2151.
3. Fuso: 11h10 UTC + 8 h = 19h10 no horário de Pequim.
4. Duração: 116 × 10,20054733 s = 1.183,26 s = 19,7 min ("cerca de 20 minutos"); 58 × 10,20054733 s = 591,63 s = 9,86 min ("perto de 10 minutos"); 1.183,26 + 2 × 591,63 = 2.366,52 s = 39,4 min ("cerca de 40 minutos").
5. Ritmo de disparos: 2.325.131 ÷ 1.183,26 s = 1.965 por segundo ("perto de 2 mil").
6. Canal de FM contra canal da busca: 200.000 Hz ÷ 7,45 Hz = 26.846 ("quase 27 mil vezes").
7. Número de canais: 67.108.864 = 2^26; 500.000.000 Hz ÷ 2^26 = 7,4505806 Hz, a largura de canal do artigo (p. 3 e p. 6).
8. Rotação da Terra: ω = 2π ÷ 86.164 s = 7,292 × 10^−5 rad/s; a = ω² × 6.378 km = 0,0339 m/s² ("cerca de 0,034"); deriva = (0,0339 ÷ 2,998 × 10^8 m/s) × 1,42 × 10^9 Hz = 0,161 Hz/s ("no máximo 0,16").
9. Aceleração equivalente a 5 Hz/s: a = 5 × 2,998 × 10^8 ÷ 1,45 × 10^9 = 1,03 m/s²; ÷ 1,05 × 10^9 = 1,43 m/s² ("1,0 a 1,4").
10. Três canais: 3 × 7,45058 Hz = 22,35 Hz.
11. Passo de deriva: 7,45058 ÷ 1.173,06 s = 0,0063514 Hz/s (maio); 7,45058 ÷ 581,43 s = 0,0128142 Hz/s (julho). Três passos: 0,01905 e 0,03844 Hz/s ("0,019" e "0,038").
12. Reduções: 1 − 5.257 ÷ 761.896 = 99,31%; 1 − 5.257 ÷ 635.973 = 99,17%; 1 − 5.257 ÷ 169.476 = 96,90%; somas por data: 340.798 + 300.472 + 120.626 = 761.896; 109.013 + 30.891 + 29.572 = 169.476; 3.088 + 1.409 + 760 = 5.257; 2.325.131 + 2.078.695 + 733.427 = 5.137.253.
13. Recuperação: 900 + 964 + 951 = 2.815; 2.815 ÷ 3.000 = 93,83%; 1.915 ÷ 2.000 = 95,75%; intervalo de Wilson de 95% para 2.815 em 3.000: 92,92% a 94,64%.
14. Perdas: 151 + 4 + 0 + 28 + 2 = 185; 13 + 6 + 11 = 30; 62 ÷ 532 = 11,65% (36 + 26 = 62; 321 + 211 = 532); 151 ÷ 3.000 = 5,03%; 69 ÷ 684 = 10,09%; 69 ÷ 992 = 6,96%; 257 ÷ 273 = 94,14%.
15. Hierarquia: 1 − 5.257 ÷ 11.058 = 52,46%; 1 − 8.122 ÷ 13.882 = 41,49%; 2.817 − 2.815 = 2.
16. Normalização: 26.067 ÷ 5.257 = 4,96 ("quase cinco vezes"); 2.822 − 2.815 = 7 = 15 − 8; 2.822 ÷ 3.000 = 94,07%.
17. Parâmetros de pontuação: 15.460 ÷ 5.257 = 2,94; k = 1,5: 15 − 4 = 11; k = 3,0: 2.815 − 327 = 2.488; corredor de 7,5 Hz: 2.815 − 326 = 2.489; corredor de 22,5 Hz: 21 − 3 = 18.
18. Inspeção: 4.666 + 591 = 5.257; 217 + 291 + 83 = 591.
19. turboSETI: 86.722 + 110.423 + 151.628 = 348.773; 118 + 169 + 112 = 399.
20. Trajetórias de controle: 8 faixas × 7 grupos de deriva = 56 combinações; 56 × 80 = 4.480.
21. Sub-bandas excluídas (Tabela 3, p. 9): maio, 400 − 313 = 87 MHz; 10 de julho, 400 − 339 = 61 MHz; 18 de julho, 400 − 326 = 74 MHz.
22. Separação angular: 1 unidade astronômica vista de 38,03 pc = 1 ÷ 38,03 = 0,0263 segundo de arco; feixe de 3′ = 180″; 180 ÷ 0,0263 = 6.845 ("quase 7 mil vezes"); 3′ ÷ 30′ = um décimo do diâmetro da Lua.
23. EIRP (Equações 20 e 21, p. 19): d = 38,03 × 3,0857 × 10^16 m = 1,1735 × 10^18 m; maio: F_min = 10 × 2 × 1,3806 × 10^−23 ÷ 2.000 × √(7,45 ÷ (2 × 1.183,26)) = 7,75 × 10^−27 W/m²; EIRP = 4π d² F_min = 1,34 × 10^11 W; julho, com 591,63 s: 1,90 × 10^11 W. Os dois valores do artigo conferem.
24. Itaipu: 1,34 × 10^11 W ÷ 1,4 × 10^10 W = 9,6 ("quase dez vezes").
25. Borramento: 4 Hz/s × 10,2005 s = 40,80 Hz.

## 6. Figuras

Cada imagem foi aberta e comparada com a página do PDF, com a legenda original e com a legenda em português. Os recortes estão completos (todos os painéis, eixos, legendas internas e barras de cor; nenhum texto corrido). Os créditos das sete seguem o formato da ficha.

1. fig01 (fluxograma do método, p. 4): legenda correta; o texto alternativo confere (nove caixas de linha cheia e quatro tracejadas). Marcador depois do parágrafo 19, que descreve as duas trilhas paralelas, científica e de teste. Posição correta.
2. fig02 (arranjo dos 19 feixes, p. 5): "numeração oficial" corrigida para "numeração publicada na literatura"; o resto confere (M01 vermelho, seis referências verde-azuladas a 11,6′, cinza fora da análise, desenho idealizado). Marcador depois do parágrafo 10, sobre a geometria dos feixes. Posição correta.
3. fig03 (espectros dinâmicos das três datas, p. 9): última frase corrigida ("não representam ganhos calibrados dos feixes"); eixos de 1.050 a 1.450 MHz e tempo em segundos conferidos na imagem. A mancha branca no canto do painel de maio está no original. Marcador depois do parágrafo 18, sobre o espectro dinâmico. Posição correta.
4. fig04 (espaço das duas pontuações e recuperação, p. 13): legenda correta; os totais escritos na figura (109.013, 1.409, 760 etc.) e as recuperações de 90,0%, 96,4% e 95,1% conferem com as Tabelas 4 e 6. Marcador depois do parágrafo 29, sobre a recuperação. Posição correta.
5. fig05 (sensibilidade aos parâmetros, p. 18): "largura gaussiana" corrigida para "desvio-padrão da curva gaussiana"; cores das séries corrigidas no texto alternativo; "sobretudo em maio" é leitura da figura (pendência 3). Marcador depois do parágrafo 34, que fecha o assunto da sensibilidade. Posição correta.
6. fig06 (distribuições cumulativas, p. 19): legenda correta (linha azul contínua para os controles, laranja tracejada para os candidatos; janelas de 0 a 0,10 e de 0 a 0,20, com quadros inseridos de 0 a 1); a frase sobre maio e julho é leitura da figura (pendência 3). Marcador depois do parágrafo 35, sobre as trajetórias de controle. Posição correta.
7. fig07 (dois exemplos reprovados na inspeção, p. 20): legenda correta (janela de 3 kHz, de −1,5 a +1,5 kHz; sete feixes; 1.179,330017 MHz com deriva zero em 9 de maio e 1.265,180510 MHz com −0,102514 Hz/s em 10 de julho). Marcador depois do parágrafo 37, que descreve os dois exemplos. Posição correta.

## 7. Rodadas finais

Auditoria final feita em 13 de dezembro de 2026, com o mesmo material da checagem (texto integral do arXiv:2612.05154v1 e PDF de 23 páginas). Os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.825 palavras e 45 parágrafos). A revisão de texto não mudou o número nem a ordem dos parágrafos, de modo que a numeração continua valendo; a versão final tem 6.177 palavras.

### O que a revisão de texto mudou e como foi conferido

A comparação parágrafo a parágrafo da versão checada com a final mostra mudanças em 43 dos 45 parágrafos (só os parágrafos 36 e 37 ficaram intactos); em figuras.json, ajustes de redação em cinco legendas e no texto alternativo da fig03 (números com ponto de milhar); em editorial.json, título e chamada reescritos sem mudar fatos. Quase tudo é troca de palavras e ordem de frases ("tem estrada" por "não é estreante", "escrevem os autores" por "advertem Tao e colegas" etc.) e explicações curtas para o leigo, sem número novo. Cada trecho alterado com número, unidade, nome, data, citação, causa ou grau de certeza foi conferido contra a fonte:

1. Parágrafo 3. "Mesmo um sobrevivente teria alcance limitado" virou "E um sobrevivente, se houvesse, não bastaria como prova". Confere: a frase seguinte traduz "This designation would not establish an extraterrestrial origin" (p. 5).
2. Parágrafo 2. Estágio reescrito ("Segundo o registro do arXiv [...], o trabalho foi aceito para publicação"): continua "aceito", sem volume, página nem DOI da revista. Confere.
3. Parágrafo 10. "a 11,6 minutos de arco do centro pela separação nominal": confere com "nominal separations" e 11,6′ (legenda da Figura 2, p. 5).
4. Parágrafo 16. A busca de Tremblay e colegas passou a abrir a frase, "publicou em 2026", com VLA e MeerKAT e "também não encontrou candidato crível" atribuído a Tao e colegas: confere (p. 2; referência Tremblay et al. 2026, The Astronomical Journal, 171, 210, p. 23).
5. Parágrafo 21. Teto de referência como média mais duas vezes o desvio-padrão, "que o artigo chama de envelope": confere (Equações 3 a 5, p. 6).
6. Parágrafo 22. Citação "Ambas ficam entre zero e um [...] origem celeste" agora com "advertem Tao e colegas": a frase do artigo é uma ressalva, e o verbo não muda o sentido (p. 7).
7. Parágrafo 25. "pontuação, agrupamento e regras de retenção eliminaram 96,90% das 169.476 linhas": conta refeita (1 − 5.257 ÷ 169.476 = 96,90%).
8. Parágrafo 29. Porcentagens por data passadas para parênteses e "intervalo de confiança de 95% calculado pelo método de Wilson": mesmos números (Tabela 6, p. 15).
9. Parágrafo 30. "a fração de sinais sem par na busca inicial foi de 11,65%": confere (p. 13).
10. Parágrafo 31. "regra hierárquica, que julga os grupos em bloco" contra "pontos soltos": confere com a descrição das regras (pp. 7 e 14).
11. Parágrafo 33. O multiplicador do teto agora explicado como "aquele fator aplicado ao desvio-padrão dos feixes de referência": confere (k multiplica o desvio-padrão entre os seis feixes OFF, p. 6); 692, 2.488, 327 e 15.460 inalterados.
12. Parágrafos 34 e 35. A frase "Os autores tratam essas comparações como análises retrospectivas, que não estabelecem um ajuste ótimo" saiu do começo do parágrafo 35 e foi para o fim da terceira frase do parágrafo 34, junto dos testes de parâmetros. Confere melhor com a fonte: "These retrospective comparisons [...] neither optimize the configuration" vem logo depois desses testes (p. 17).
13. Parágrafo 35. "trajetórias ao acaso" virou "trajetórias de controle" sorteadas (o sorteio continua dito) e entrou uma definição de falso positivo, da redação, coerente com o artigo.
14. Parágrafo 40. "(134 bilhões de watts)" = 1,34 × 10¹¹ W. Confere.
15. Parágrafo 41. Entraram a explicação de que a comparação com Itaipu vale para emissor que espalha a energia por igual (definição de EIRP) e uma definição de completude; nenhuma muda número ou atribuição.
16. Parágrafo 42. "derivas rápidas ou curvas" virou "sinais com deriva rápida ou não linear": confere com "Rapid or nonlinear drift" (p. 21).
17. Parágrafo 43. "impressão digital criptográfica [...], código calculado a partir do conteúdo": confere com "independent whole-file hashes" (p. 21).
18. Parágrafo 44. "os dados processados podem ser pedidos aos autores correspondentes": confere com a seção de disponibilidade de dados (p. 22); a frase dos financiadores mudou de lugar e ganhou a sigla do SKA explicada, sem mudar o conteúdo.
19. Legendas: fig04 ("os 30 sinais de teste que chegaram às pontuações e se perderam depois") ficou mais fiel a "associated with scored rows but not recovered after hierarchy retention" (p. 13); fig07 ("reprova os dois candidatos no critério de origem localizada no feixe central") confere com "failing the adopted M01-localization criterion" (p. 20); as demais mudanças são de redação.

Resultado: nenhuma frase reescrita mudou de sentido em relação à fonte; nada foi corrigido em materia.md nesta rodada.

### Auditoria da postagem curta e do kit

Cada número, nome, data e citação de post-blog.md e de kit.json foi conferido contra a matéria e a fonte. Correções:

1. post-blog.md, lide. Estava: "tecnoassinatura, um sinal de rádio produzido por tecnologia". Ficou: "tecnoassinatura, um sinal produzido por tecnologia". Motivo: a definição ficava estreita demais (tecnoassinatura não é só rádio), e a da matéria é geral.
2. post-blog.md, parágrafo 14. Estava: "difícil é provar que o sinal procurado não foi junto". Ficou: "difícil é medir quanto do sinal procurado vai junto". Motivo: o teste mede preservação para a população testada e "não estabelece completude perto do limiar de detecção"; "provar" prometia mais que a fonte (mesma suavização feita na matéria, seção 2).
3. post-blog.md, parágrafo 16. Estava: "“não encontrou nenhum candidato de banda estreita crível”, escreveram os autores no artigo. Uma busca independente com o programa turboSETI chegou ao mesmo resultado nos 399 eventos restantes." Ficou: "“não encontrou nenhum candidato de banda estreita crível com deriva de frequência aproximadamente linear”, escreveram os autores no artigo. Uma busca independente com o programa turboSETI chegou ao mesmo resultado." Motivo: a citação cortava a ressalva do resumo ("with approximately linear frequency drift", p. 1), que delimita o resultado nulo; os "399 eventos restantes" saíram por falta de espaço e de explicação (o número continua na matéria).
4. kit.json, segundo parágrafo do meta-texto. Estava: "duas pontuações, agrupamento por densidade e regras fixas reduziram 761.896 detecções a 5.257 trilhas". Ficou: "comparação entre feixes, duas pontuações, agrupamento por densidade e regras fixas reduziram [...]". Motivo: a pré-seleção com os feixes de referência faz parte da redução de 761.896 para 5.257 (p. 1).
5. kit.json, terceiro parágrafo do meta-texto. Estava: "resultado que vale para sinais relativamente fortes, não para os fracos". Ficou: "resultado que vale para sinais relativamente fortes e não mede o desempenho com os fracos". Motivo: o artigo diz que a validação não estabelece completude perto do limiar, não que o filtro falhe com sinais fracos.
6. kit.json, seo.contagem_palavras: de 824 para 823, número do validador depois das correções.

Conferido e mantido: título SEO, alternativos (as aspas simples retas de 'Peneira' seguem a convenção do blog para títulos SEO), linha fina, meta-descrição, manchete, chamada, hashtags e briefing (as posições "antes do parágrafo 1, 9 e 16" batem com os marcadores da postagem); nenhum título ou chamada sugere sinal, detecção ou vida. Estágio correto em todos os campos ("aceito para publicação" na The Astronomical Journal, versão no arXiv). Linha da revista igual à da ficha. "Saiba mais" igual ao DOI de fonte.json (https://doi.org/10.48550/arXiv.2612.05154). Palavra-chave "tecnoassinaturas" e as quatro secundárias aparecem na postagem. Aspas da postagem todas curvas. Analogias e contas da postagem (Maracanã, ginásio) foram para as pendências (item 11).

### Metadados

tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas, sem repetição. estimativa_palavras (6.177) igual ao validador; seo.contagem_palavras e seo.contagem_paragrafos (823 e 18) iguais ao validador. veiculo_curto ("AJ (aceito) · arXiv") e licenca_curta presentes em fonte.json. Os sete créditos seguem o formato da ficha (autor, ano, revista com estágio, arXiv e reprodução para fins jornalísticos); nenhuma legenda cita figura pelo número do artigo; nenhum arquivo da pasta tem caminho de máquina nem anotação de trabalho.

### O que mudou por último sem nova conferência

Nada. As últimas alterações (itens 1 a 6 da auditoria da postagem e do kit, e os itens 11 e 12 da seção 4) foram feitas nesta rodada com a fonte ao lado.

Estado final: reportagem com 6.177 palavras, 45 parágrafos e 7 figuras; postagem com 823 palavras em 18 parágrafos no corpo e 847 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, sem erro nem aviso.

Revisão final da edição (13 de dezembro de 2026), feita com a fonte ao lado: (1) post-blog.md, parágrafo 17: "O próprio artigo aponta os limites [...] e não dizem quantos sinais fracos, perto do limiar de detecção, a busca conseguiria achar. “Três observações curtas não podem excluir emissão intermitente”" → "O artigo aponta limites [...] e nada dizem sobre sinais fracos, perto do limiar de detecção. “Três observações curtas não podem excluir emissão intermitente ou de outro modo não testada”", porque o corte suprimia parte da ressalva ("intermittent or otherwise untested emission from K2-18", p. 21, seção 5.4; resumo, p. 1); a tradução agora é a mesma da matéria. (2) materia.md, parágrafo 4, e post-blog.md, parágrafo 6: "Desde 2022, parte dele assina buscas" → "Parte dele assina, há anos, buscas" e "com o FAST desde 2022" → "com o FAST há anos", porque o artigo só cita buscas anteriores do grupo com comparação de feixes a partir de Tao et al. 2022 (p. 1; referências, p. 23), sem fixar início, e "desde 2022" era inferência da redação; a revisão registrou ainda uma busca de 2020 com o receptor de 19 feixes assinada por Tong-Jie Zhang (arXiv:2002.02130). Das cinco formas propostas pelos revisores ficou uma só, a mesma nos dois arquivos, sem mudar a contagem. (3) post-blog.md, parágrafo 8: "o que soa em todos os microfones vem dos alto-falantes" → "costuma vir dos alto-falantes", porque a ocorrência em vários feixes, sozinha, não estabelece origem terrestre (p. 11, seção 3.7.2) e fontes celestes muito brilhantes no M01 também podem ser descartadas (p. 3, seção 2.1). (4) post-blog.md, parágrafo 10: "quase 27 mil vezes mais estreitos que o canal de uma rádio FM" → "pelas contas da reportagem, quase 27 mil deles cabem num canal de FM", porque a conta é da redação (seção 5, item 6) e estava sem marca na postagem. (5) post-blog.md, parágrafo 18: "Com o código aberto" → "Com o código público", porque o artigo diz só que o código "is publicly available on GitHub", sem citar licença (p. 22, disponibilidade de código e dados). (6) post-blog.md, parágrafo 3: "descoberto pela missão K2 [...] e completa a órbita em 32,94 dias" → "descoberto em 2015 pela missão K2 [...] e órbita de 32,94 dias", porque o prompt 03 pede quando o planeta foi descoberto; o ano vem de Montet et al. 2015 (The Astrophysical Journal, 809, 25), citado na p. 2 para o planeta validado e listado nas referências (p. 23), contexto já registrado na seção 3, item 9. A matéria segue sem o ano, o que não cria contradição. (7) materia.md, parágrafo 14: "por um mini-Netuno rico em gás, sem superfície habitável, e uma reanálise de 2025" → "por um mini-Netuno, ou sub-Netuno, planeta maior que a Terra e menor que Netuno, rico em gás e sem superfície habitável. Uma reanálise de 2025", para explicar o termo e alinhá-lo ao "sub-Netuno" da matéria 02 e das edições anteriores (título de Wogan et al. 2024, seção 3, item 10); o parágrafo passou de 146 para 157 palavras. (8) figuras.json, legendas da fig02, fig03, fig04 (duas vezes) e fig06: "noite" e "noites" → "sessão" e "sessões" ("cada coluna é uma sessão de observação" na fig06), porque o artigo fala sempre em "epochs" e, pela Tabela 1 (p. 4, horários em UTC), as sessões de julho começaram às 18h06 e às 16h56 no horário de Pequim, com dia claro. (9) figuras.json, texto alternativo da fig04: "eixos de pontuação de 0 a 1" → "eixos de pontuação, o vertical de 0 a 1 e o horizontal de 0 a 0,75", como mostra a figura (p. 13). (10) figuras.json, legenda da fig01: a frase de 58 palavras virou duas ("pelo agrupamento. Depois vem a inspeção das 5.257 trilhas retidas"), pelo teto de 50 palavras por frase. (11) kit.json, segundo título alternativo: "'Peneira' do FAST recupera 2.815 de 3.000 sinais plantados nos dados de K2-18" (77 caracteres) → "'Peneira' do FAST recupera 2.815 de 3.000 sinais-teste nos dados de K2-18" (73), pela faixa de 55 a 75 caracteres do título SEO (prompt 03); das quatro formas propostas, ficou a que mantém o verbo fiel a "recovered" (p. 1) e a base dos números, com folga no limite. (12) kit.json, briefing da imagem 1: "e, no céu ainda azulado, uma estrela avermelhada discreta" → ", sob um céu ainda azulado, sem estrelas em destaque", porque a estrela seria lida como K2-18, anã M a 38,03 parsecs (p. 2), invisível a olho nu, e a cena tem de ser plausível (formatos.md, §9). (13) Contagens regravadas com os números do validador: estimativa_palavras de 6.177 para 6.188 em editorial.json (regravado também com a quebra de linha no fim) e seo.contagem_palavras de 823 para 824 em kit.json (seo.contagem_paragrafos segue 18). Todos os achados confirmados foram aplicados; os dois recusados pelos verificadores (briefing da imagem 2 e "sob a licença não exclusiva do arXiv" em editorial.json) ficaram de fora.

Estado final: reportagem com 6.188 palavras, 45 parágrafos e 7 figuras; postagem com 824 palavras em 18 parágrafos no corpo e 848 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, sem erro nem aviso.
