# VERIFICAÇÃO — matéria 02 (benzonitrila no núcleo pré-estelar L1544) · edição de 9 de dezembro de 2026

Checagem adversarial feita em 10 de dezembro de 2026 contra o PDF de 22 páginas do artigo de Scibelli et al. na Nature Astronomy (texto, métodos, Tabelas 1 e 2, tabelas e figuras de dados estendidos), contra o texto do comunicado do MPE reproduzido pelo Astrobiology.com e contra a ficha de apuração da edição; "p. N" é a página N do PDF do artigo, e "§N" é o N-ésimo parágrafo de texto de materia.md, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 320 afirmações conferidas (números, unidades, incertezas, datas, nomes, instrumentos, instituições, atribuições, relações de causa e os 24 trechos entre aspas).
- figuras.json: 11 legendas comparadas com a legenda original e com a imagem (cerca de 90 afirmações, incluindo crédito, página e rótulo original de cada figura) e 11 marcadores conferidos.
- editorial.json e fonte.json: cerca de 45 afirmações (título, linha fina, chamada, autores, afiliações, datas, DOI, licença, financiamento).
- Total aproximado: 455 afirmações.
- Saldo: 6 erros ou imprecisões corrigidos (5 no texto, 1 em legenda), 3 suavizações de atribuição ou de força, 12 acréscimos de completude (10 no texto, 2 em legendas), nenhum contexto externo novo acrescentado, 1 correção de metadado.
- Todas as citações diretas conferem com frases existentes na fonte (artigo ou comunicado), sem condição suprimida.
- Validadores, depois das correções: `validar.py materia` APROVADO (5.899 palavras, 44 parágrafos, 11 figuras no texto, nenhum parágrafo acima de 160 palavras); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO.

## 2. Correções (como estava → como ficou)

Erros e imprecisões

1. §29. Estava: "Com 75 e 99 unidades de massa atômica, são os de massa mais próxima dos 103 da benzonitrila." Ficou: "Com 75 e 99 unidades de massa atômica, têm massa parecida com a da benzonitrila, de 103, e por isso entraram na comparação." Motivo: a frase dizia que HC₅N e HC₇N são os cianopoliínos de massa mais próxima, mas o HC₉N, citado no §28, tem 123 unidades, mais perto de 103 que as 75 do HC₅N; o artigo fala em massas "similar" e "most closely matched" entre as moléculas analisadas (p. 6 e 9).
2. §30. Estava: "é perto de 80 vezes a intensidade das linhas mais fortes da benzonitrila". Ficou: "é de 70 a 80 vezes a intensidade das linhas mais fortes da benzonitrila". Motivo: os picos vermelhos do HC₅N vão de 2.920 a 3.260 mK e a linha mais forte da benzonitrila tem 41,5 mK, o que dá de 70 a 79 vezes (Extended Data Table 2, p. 14; Tabela 1, p. 4).
3. Legenda fig08. Estava: "O pico passa de 3.000 milikelvins, quase 80 vezes o das linhas da benzonitrila." Ficou: "O pico dominante fica entre 2.920 e 3.260 milikelvins, de 70 a 80 vezes o das linhas mais fortes da benzonitrila." Motivo: um dos três picos (J = 16–15) fica abaixo de 3.000 mK, e a razão vale para as linhas mais fortes, não para todas (p. 14 e 19; Tabela 1, p. 4).
4. §13. Estava: "A benzonitrila apareceu ainda em outras fontes frias de baixa massa, no levantamento ARKHAM, do GBT, publicado em 2021, e em nuvens do Centro Galáctico." Ficou: "... no levantamento ARKHAM, do GBT, publicado em 2021, e num estudo de 2023, além de nuvens do Centro Galáctico." Motivo: o artigo apoia essa afirmação em duas referências, o ARKHAM (Burkhardt et al. 2021, ref. 19) e Agúndez et al. 2023 (ref. 20), de onde vêm Lupus-1A, L1495B e L483 da Tabela 2 (p. 2 e 7).
5. §43. Estava: "Caselli, diretora do MPE". Ficou: "Caselli, diretora no MPE e chefe do seu Centro de Estudos Astroquímicos". Motivo: o comunicado diz "director at MPE and head of the Center for Astrochemical Studies"; o MPE tem mais de um diretor, e "diretora do MPE" sugere direção única (comunicado; ficha).
6. §44. Estava: "viaja num gás mais lento que o som". Ficou: "viaja num gás de agitação mais lenta que o som". Motivo: o que o artigo chama de subsônico é a dispersão não térmica das velocidades, não o movimento do gás como um todo (p. 6 e 9).

Suavização

7. §6. Estava: "Esses picos foram revelados por Silvia Spezzano, [...], e esse mapa químico, diz o comunicado, permitiu ligar a benzonitrila à região externa". Ficou: "Segundo o comunicado, esses picos foram revelados por Silvia Spezzano, [...], e esse mapa químico permitiu ligar...". Motivo: a primazia de Spezzano vem do comunicado; o artigo atribui os picos às refs. 23, 24 e 36, a primeira delas de Bizzocchi et al. 2014, e não personaliza a descoberta (p. 2 e 5).
8. §20. Estava: "cada sessão conferia o brilho de linhas fortes de HC₃N e HC₅N, que variou no máximo de 10% a 20%." Ficou: "cada sessão conferia o brilho de linhas fortes de HC₃N e HC₅N, e a precisão da escala de intensidade, tipicamente, não variou mais de 10% a 20%." Motivo: o artigo fala da precisão da temperatura de antena e diz "Typically" (p. 8).
9. §43. Estava: "Spezzano vê no achado um acréscimo ao 'orçamento químico [...]'". Ficou: "No comunicado, Spezzano vê no achado um acréscimo ao 'orçamento químico [...]'". Motivo: a fala está no comunicado do MPE, não no artigo; a ficha pede essa atribuição (comunicado).

Completude

10. §6. Acrescentado: "numa escala que o desenho situa entre 200.000 e 10.000 UA". Motivo: dado do rótulo da Figura 1 que não estava no texto (p. 2).
11. §7. Acrescentado: "em escalas de 100 a 1 UA" para o sistema de estrela e planetas. Motivo: rótulo da Figura 1 (p. 2).
12. §16. Acrescentado: "Os dados brutos podem ser pedidos ao NRAO, e os dados calibrados do levantamento serão liberados numa publicação futura." Motivo: seção de disponibilidade de dados (p. 9).
13. §17. Acrescentado: "Scibelli fez o trabalho como bolsista Jansky do NRAO, e Caselli e Spezzano tiveram apoio da Sociedade Max Planck." Motivo: seção de financiamento (p. 12).
14. §19. Acrescentado: "A maioria dos instrumentos milimétricos trabalha com canais de dezenas de quilohertz, alguns décimos de km/s." Motivo: comparação do próprio artigo (p. 4).
15. §20. Acrescentado: "Esse programa e o molsim, usado na modelagem, têm código aberto." Motivo: seção de disponibilidade de código (p. 9).
16. §25. Acrescentado: a coluna de H₂ de 7,2 × 10²² cm⁻² é um "valor ajustado pelos autores para um raio de uns 1.500 UA, metade do feixe". Motivo: nota da Tabela 2 (p. 7); a abundância depende dessa escolha.
17. §29. Acrescentado ao estudo de 2023: "de 8 a 15 gigahertz, e com feixes de 48 a 90 segundos de arco". Motivo: p. 6.
18. §34. Acrescentado: "Em L1544, a emissão dos cianopoliínos cobre toda a extensão do núcleo, uns 20.000 UA". Motivo: dado do artigo que sustenta a inferência espacial (p. 6).
19. §38. Acrescentado: o limite superior da componente azul da benzonitrila é "de 3 sigma". Motivo: p. 9.
20. Legenda fig04. Acrescentado: a estrela da benzonitrila fica também junto "do ponto laranja da componente vermelha do HC17O+, marcador da contração do núcleo". Motivo: o ponto está no gráfico e é citado no §33 (p. 6).
21. Legenda fig01. Acrescentado: a benzonitrila, "cujo sinal no miolo os autores ligam, pela velocidade, ao pico dos hidrocarbonetos". Motivo: é a mensagem central da legenda original (p. 2).

Contexto externo acrescentado

- Nenhum. A checagem não acrescentou contexto externo; o que havia foi conferido (seção 3).

Metadados

22. editorial.json, estimativa_palavras. Estava: 5743. Ficou: 5899, o número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado; quando indicado, confirmado por busca na web):

- Benzonitrila: líquido incolor com cheiro de amêndoa amarga, usado como solvente e em sínteses (§1). O comunicado atribui por engano essa descrição ao benzeno; a matéria atribui corretamente à benzonitrila.
- Michael Faraday isolou o benzeno em 1825; August Kekulé propôs o anel em 1865; aromaticidade explicada pelos elétrons compartilhados pelo anel; PAHs presentes na fuligem e na fumaça (§8).
- A hipótese de que os PAHs causam as bandas infravermelhas não identificadas vem de meados dos anos 1980 (Léger e Puget, 1984; Allamandola, Tielens e Barker, 1985) (§8).
- James Webb, da NASA com as agências espaciais europeia e canadense (§9).
- Dipolo da benzonitrila de cerca de 4,5 debye, mais que o dobro do da água, de 1,85 D (§11). O valor (4,5152 D) é de Wohlfart et al. 2008, ref. 67 do artigo, que não o cita no texto; confirmado por busca.
- A estrutura hiperfina em trios vem do núcleo de nitrogênio (§12). Coerente com os títulos das refs. 64 e 65 do artigo ("quadrupole coupling").
- CDMS, da Universidade de Colônia (§12): o endereço do banco de dados citado no artigo é da Universidade de Colônia.
- Catálogo de nebulosas escuras de Beverly Lynds, de 1962 (§4); densidade do ar ao nível do mar, cerca de 2,5 × 10¹⁹ moléculas por cm³ (§4).
- Unidade astronômica de 150 milhões de km, parsec de 3,26 anos-luz, órbita de Netuno a 30 UA do Sol, Lua cheia com cerca de 1.800 segundos de arco (§4, §6, §26).
- GBT: maior radiotelescópio totalmente orientável do mundo, inaugurado em 2000 (primeira luz em agosto de 2000), no lugar do telescópio de 300 pés (cerca de 91 m) que desabou em novembro de 1988 (§15). Confirmado por busca (páginas do NRAO, do Green Bank Observatory e Wikipedia).
- ALMA: 66 antenas no deserto do Atacama, no Chile; a Banda 1 é a de frequência mais baixa (§19).
- A detecção de 2018 em TMC-1 foi feita com o GBT (§13): é o artigo de McGuire et al. na Science, ref. 4.
- Amostras de Ryugu trazidas à Terra pela Hayabusa2 em 2020 (§14).
- Critério de 5 sigma da física de partículas (§23).
- Definição do padrão local de repouso (§27).
- IRAM como instituto franco-germano-espanhol (§6).
- Classes 0, I, II e III definidas pela forma da emissão infravermelha (§7).
- O quasar 0319+4130 descrito como núcleo de galáxia muito luminoso (§20); o artigo o chama de quasar milimétrico brilhante.
- Deutério: hidrogênio com um nêutron a mais; razão cósmica de cerca de 2 deutérios para 100 mil hidrogênios (§5).
- Assimetria azul como assinatura clássica de colapso (§31).
- O Sistema Solar tem mais de 4,5 bilhões de anos (§44).
- O ngVLA é uma rede proposta pelo NRAO (§42); o comunicado o descreve como instrumento futuro.

Confiança média:

- Velocidade de cruzeiro de turboélices regionais, de 500 a 670 km/h, usada para comparar com 540 km/h (§27).
- População mundial de cerca de 8,2 bilhões, usada nos "15 planetas Terra" (§25).
- O título de "maior totalmente orientável" vale hoje, mas o radiotelescópio de Qitai, na China, de 110 metros, tem conclusão prevista para 2027 ou 2028, segundo notícias encontradas na busca (§15).

## 4. Pendências para o editor humano

1. Inconsistência da fonte: a razão benzonitrila/HC₇N de L1544 aparece como 0,151 (+0,135/−0,067) no texto (p. 6) e como 0,207 (+0,248/−0,119) na Tabela 2 (p. 7). A matéria usa "cerca de 0,21, segundo a tabela do artigo" (§39), valor que confere com 5,94 × 10¹¹ / 2,86 × 10¹² = 0,208. Vale uma errata da revista, se houver.
2. Inconsistência da fonte: as precisões "vLSR (~0.03%)" e "linewidth (~5%)" (p. 8) não saem da conta direta (0,004/7,354 = 0,05%; cerca de 0,011/0,092 = 12%). A matéria não as usa.
3. Inconsistências menores da fonte, não usadas na matéria: a legenda da Extended Data Fig. 2 diz "≤3σ" onde o texto diz "≥3σ" (p. 17); a Extended Data Table 2 rotula duas linhas do HC₇N como "36 → 35", e a de 41.735 MHz é J = 37–36 na Extended Data Fig. 5 (p. 14 e 20); os rótulos de frequência da Figura 3 ficam cerca de 1 MHz abaixo das frequências de repouso da Tabela 1 (p. 4 e 5); as contribuições usam "A.L.V." para Anton I. Vasyunin (p. 11 e 12).
4. Comunicado contra artigo: o comunicado diz que a benzonitrila foi "também localizada" na casca externa do núcleo; o artigo não fez mapa e liga a molécula ao envelope pela velocidade. A matéria registra a diferença (§34 e §43).
5. Comunicado com erro: atribui ao benzeno o cheiro de amêndoa, que é da benzonitrila. A matéria não reproduz o erro (§1).
6. Valores lidos em gráficos: as posições de N₂H⁺ e N₂D⁺ na Figura 4 (7,1 a 7,2 km/s; razões de 0,6 a 0,9; §33, já marcadas no texto como leitura da reportagem); a descrição das posições relativas dos pontos na legenda de fig04; o "histograma quase plano" e o "em forma de U" das legendas de fig07, fig10 e fig11. São leituras visuais e aproximadas.
7. Estágio de publicação: o PDF conferido ainda traz "Published online: xx xx xxxx". A data de 9 de dezembro de 2026 vem da página da revista (ficha), e o artigo ainda não tem volume nem páginas. Os metadados podem mudar quando o artigo entrar numa edição.
8. Licença e direitos das figuras: CC BY-NC-ND 4.0. As 11 figuras entram inteiras, sem corte de painéis nem retoque, com crédito e licença. A licença proíbe uso comercial e obras derivadas: confirmar se o uso no site, no kit de divulgação e no blog do Space Today é compatível (sem monetização direta das figuras) e não montar as figuras em composições, cortes ou artes.
9. Contexto confirmado só por resumo de busca: o dipolo de 4,5 D, o título de maior radiotelescópio totalmente orientável, as datas do GBT e do colapso de 1988 (as fontes divergem entre 15 e 16 de novembro; a matéria só cita o ano) e o prazo do radiotelescópio de Qitai.
10. Inferências da redação, sem atribuição ao artigo: a explicação geométrica de que, para gás entre nós e o centro, afastar-se equivale a cair (§27, apresentada como "termos geométricos gerais"); "milhares de vezes" para o enriquecimento de deutério (comparação grosseira entre NH₂D/NH₃ e D/H; §5); as comparações cotidianas (corredor, ciclista, turboélice, 15 planetas Terra); "Nada disso faz da benzonitrila uma molécula da vida" (§9), coerente com o alerta da ficha.
11. Atribuição dos picos químicos de L1544: o comunicado credita a Spezzano; o artigo cita Bizzocchi et al. 2014 e Spezzano et al. 2016 e 2017. A matéria agora diz "segundo o comunicado" (§6).
12. Endereços: nenhum endereço foi recusado nesta checagem. O material suplementar que só existe no site da revista não foi baixado nem consultado (ficha).
13. Versão conferida: o PDF de 22 páginas da versão publicada (sem data impressa) e o post do Astrobiology.com de 9 de dezembro de 2026 (comunicado do MPE).

## 5. Contas refeitas

1. Distância: 170 pc × 3,26 anos-luz/pc = 554 anos-luz, ou "uns 550" (§1, §4, §44). Confere com o comunicado.
2. Rarefação: 2,5 × 10¹⁹ cm⁻³ (ar) / 1 × 10⁷ cm⁻³ (centro de L1544) = 2,5 × 10¹², ou 2,5 trilhões de vezes (§4).
3. Queda livre: t = √(3π / 32Gρ), com n = 10⁷ cm⁻³ e massa média de 2,8 massas de hidrogênio por molécula de H₂: ρ = 10⁷ × 2,8 × 1,67 × 10⁻²⁴ g/cm³ = 4,7 × 10⁻¹⁷ g/cm³ = 4,7 × 10⁻¹⁴ kg/m³; 3π / (32 × 6,67 × 10⁻¹¹ × 4,7 × 10⁻¹⁴) = 9,4 × 10²²; raiz = 3,1 × 10¹¹ s = 9.700 anos. Confere com os "~10.000 anos" do artigo (§4).
4. Deutério: 0,5 / (2 × 10⁻⁵) = 25.000; com o fator estatístico 3 da amônia (3 hidrogênios substituíveis), 0,5 / (6 × 10⁻⁵) = 8.300. "Milhares de vezes" cobre os dois casos (§5).
5. 3.000 UA / (2 × 30,07 UA) = 49,9, ou 50 vezes o diâmetro da órbita de Netuno (§6).
6. Mês-luz: a luz percorre 1 UA em 499 s, ou 173,1 UA por dia; 30,44 dias × 173,1 = 5.270 UA. 10.000 / 5.270 = 1,90, "quase dois meses-luz" (§6).
7. Dipolo: 4,5 D / 1,85 D (água) = 2,4, "mais que o dobro" (§11).
8. Comprimento de onda: 299.792 km/s / 40 × 10⁹ Hz = 7,49 mm, "uns 7,5 milímetros" (§12).
9. Resolução relativa: 40 × 10⁹ Hz / 1,4 × 10³ Hz = 2,86 × 10⁷; com os canais de 1.430 Hz dos métodos, 2,80 × 10⁷. "Cerca de 28 milhões" (§18).
10. Canal em velocidade: 299.792 km/s × 1,4 × 10³ / 40 × 10⁹ = 0,0105 km/s; 0,01 km/s = 10 m/s × 3.600 s/h = 36 km/h; 22 milhas/h × 1,609 = 35,4 km/h (§18).
11. Incerteza do vLSR: 0,004 km/s × 3.600 = 14,4 km/h, "uns 14 km/h" (§25).
12. Temperatura de excitação: 7,11 K − 273,15 = −266,0 °C (§25).
13. Abundância: 5,94 × 10¹¹ / 7,2 × 10²² = 8,25 × 10⁻¹² (o artigo dá 8,20 × 10⁻¹², diferença de arredondamento); 1 / 8,20 × 10⁻¹² = 1,22 × 10¹¹, ou 122 bilhões, "120 bilhões"; 122 × 10⁹ / 8,2 × 10⁹ habitantes = 14,9, "15 planetas Terra" (§25).
14. Coluna em escala logarítmica: 10^11,77 = 5,9 × 10¹¹ (legenda de fig07, "cerca de 6 × 10¹¹"); 10^13,17 = 1,48 × 10¹³ (HC₅N, "aproximadamente 1,5 × 10¹³", §37); 10^12,46 = 2,88 × 10¹² (HC₇N; o artigo dá 2,86 × 10¹², legenda de fig11 "cerca de 3 × 10¹²").
15. Lua cheia: 0,5° × 3.600″/° = 1.800″ (§26).
16. Desvio: 7,354 − 7,2 = 0,154 km/s; 0,15 × 3.600 = 540 km/h (com 0,154, 554 km/h) (§27).
17. HC₅N contra benzonitrila: 3.260 / 41,5 = 78,6; 2.920 / 41,5 = 70,4; "de 70 a 80 vezes" (§30 e fig08, corrigido).
18. HC₇N, vermelha sobre azul: 430/87,7 = 4,9; 315/76,8 = 4,1; 355/63,0 = 5,6; 261/54,0 = 4,8; 191/38,7 = 4,9; 231/47,5 = 4,9; "de quatro a seis vezes" (§30 e fig09).
19. Envelope: 0,5 pc × 3,26 = 1,63 ano-luz, "1,6 ano-luz" (§31).
20. Velocidade do som a 10 K: cs = √(kT / μ mH) = √(1,381 × 10⁻²³ × 10 / (2,351 × 1,674 × 10⁻²⁷)) = 187 m/s = 0,187 km/s, "uns 0,19 km/s"; 0,187 × 3.600 = 674 km/h, "perto de 680 km/h" (§32).
21. Dispersão não térmica da benzonitrila: σobs = 0,092 / 2,355 = 0,0391 km/s; σth = √(kT / 103 u) = √(1,381 × 10⁻²² / 1,710 × 10⁻²⁵) = 28,4 m/s; σnt = √(0,0391² − 0,0284²) = 0,0268 km/s, "em torno de 0,03"; 0,0268 / 0,187 = 0,143, "perto de 0,14" (§32). Para conferência: HC₅N (largura de 0,105 km/s, 75 u) dá σnt = 0,030 km/s e razão 0,16; HC₇N (0,111 km/s, 99 u) dá 0,037 km/s e razão 0,20, como no gráfico da Figura 4.
22. Massas: HC₅N = 1 + 5 × 12 + 14 = 75; HC₇N = 99; HC₉N = 123; benzonitrila, C₇H₅N = 84 + 5 + 14 = 103. |123 − 103| = 20 < |75 − 103| = 28: base da correção 1.
23. Componente azul: 5,94 × 10¹¹ / 2,15 × 10¹¹ = 2,8, "cerca de três vezes"; HC₇N: 2,86 × 10¹² / 0,932 × 10¹² = 3,07 (§38).
24. Razão HC₅N/HC₇N vermelhas: 10^(13,17 − 12,46) = 10^0,71 = 5,1, "cerca de 5" (§37).
25. Razão benzonitrila/HC₇N em L1544: 5,94 × 10¹¹ / 2,86 × 10¹² = 0,208, "cerca de 0,21" (§39; ver pendência 1).
26. Linha mais forte: maior Tmb da Tabela 1 = 41,5 mK, abaixo dos "42 milésimos de kelvin" (§1).
27. Países: EUA, Alemanha, Japão, Espanha, Suécia, Dinamarca e Rússia = 7 (§17).
28. Unidades: 1 segundo de arco = 1/3.600 de grau (§26); 1 micrômetro = 1/1.000 de milímetro (§8).

## 6. Figuras

- fig01 (Figure 1, p. 2): a legenda confere com a imagem (filamento lilás embaixo, círculo preto do miolo, cruz amarela do metanol, mancha azul com cruz preta dos hidrocarbonetos, três etapas em cima, quadro com a molécula, aviso de fora de escala). Acrescentada a ligação cinemática, que é a mensagem da legenda original. Marcador depois do §6, que descreve o desenho; o §7 continua a descrição. Posição correta.
- fig02 (Figure 2, p. 3): confere (oito quadros em duas colunas, linha cinza de 3σ, verticais em 7,2 e 7,35 km/s, curva vermelha do modelo, eixo em mK). Marcador depois do §21 (as oito linhas) e antes do §22, que comenta os quadros. Correto.
- fig03 (Figure 3, p. 5): confere (34 quadros, oito com rótulo cinza, empilhamento com pico pouco acima de 10σ, resposta ao impulso de 15,6σ). Marcador depois do §23 (empilhamento e filtro casado). Correto.
- fig04 (Figure 4, p. 6): confere; acrescentado o ponto laranja do HC¹⁷O⁺ vermelho, que fica junto da estrela. Linha tracejada horizontal em 1,0 (limite subsônico) e vertical em 7,2 km/s conferidas. Marcador depois do §32 e antes do §33, que descreve o gráfico. Correto.
- fig05 (Extended Data Fig. 1, p. 16): confere (resolução nativa de 0,01 km/s com o pico acima de 3σ; suavizado para 0,1 km/s, abaixo; menção à Banda 1 do ALMA). Marcador entre o §18 (VEGAS) e o §19 (a comparação). Correto.
- fig06 (Extended Data Fig. 2, p. 17): confere (espectro de 37.170 a 43.015 MHz, modelo em vermelho, faixas rosadas, linha azul de 1 mK). A legenda em português evita o "≤3σ" trocado do original. Marcador antes do §21, que descreve o espectro final. Correto.
- fig07 (Extended Data Fig. 3, p. 18): confere com os títulos do gráfico (θsrc = 118,37″; vLSR = 7,35; Ncol = 11,77; Tex = 7,11 K; FWHM = 0,09 km/s; linhas magenta). Marcador entre o §25 (valores do ajuste) e o §26 (gráfico de canto). Correto.
- fig08 (Extended Data Fig. 4, p. 19): confere (três linhas do HC₅N, pico azul perto de 7,05 km/s e vermelho perto de 7,35 km/s, curvas azul e vermelha); corrigida a frase da intensidade. Marcador entre o §29 (dois picos dos cianopoliínos) e o §30 (detalhes do HC₅N). Correto.
- fig09 (Extended Data Fig. 5, p. 20): confere (seis linhas do HC₇N, vermelha perto de 7,38 km/s, de 4 a 6 vezes mais forte que a azul). Marcador depois do §30, que trata do HC₇N. Correto.
- fig10 (Extended Data Fig. 6, p. 21): confere com os títulos do gráfico (vLSR azul 7,05; vermelha 7,34; Ncol vermelho 13,17; Tex 7,07 K; FWHM 0,10 km/s; seis parâmetros; linhas azuis; histograma de Ncol azul quase plano). Marcador antes do §37, que trata do ajuste do HC₅N. Correto.
- fig11 (Extended Data Fig. 7, p. 22): confere (vLSR vermelha 7,38; Ncol vermelho 12,46; azul em forma de U; Tex 8,98 K; FWHM 0,11 km/s; linhas vermelhas). Marcador antes do §38, que trata do HC₇N. Correto.
- Créditos: as 11 legendas trazem "Crédito: Scibelli et al. (2026), Nature Astronomy, doi:10.1038/s41550-026-03023-0 · CC BY-NC-ND 4.0", no formato da ficha. Páginas e rótulos originais conferidos com o PDF. Nenhuma legenda cita outra figura pelo número do artigo. A imagem de destaque do post, sem crédito, não foi usada.

## 7. Rodadas finais

Auditoria final feita em 10 de dezembro de 2026, depois da revisão de texto e da produção da postagem curta e do kit, contra o mesmo PDF de 22 páginas e o mesmo comunicado do MPE.

Referência das seções anteriores

- Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.899 palavras, 44 parágrafos). A revisão de texto não juntou nem separou parágrafos nem moveu marcadores de figura: a matéria segue com 44 parágrafos e 11 figuras, e a numeração dos § continua valendo para a versão final.

O que a revisão de texto mudou

- materia.md: frases reescritas em 42 dos 44 parágrafos (só §35 e §36 ficaram iguais), de 5.899 para 6.127 palavras. A maior parte das mudanças explica termos na primeira menção (espectroscopia rotacional e transição, efeito Doppler, cinemática, gráfico de canto, radical CN, íons N₂H⁺ e N₂D⁺, HC¹⁷O⁺, isótopos do CO, assimetria azul, percentis 16 e 84, ordens de grandeza), desdobra siglas (MPE "na sigla em alemão"; MIT, CDMS, NSF, GBT e MCMC "na sigla em inglês"), troca verbos de atribuição e acerta concordâncias ("umas 4.000 UA"). As 24 citações diretas mantiveram o texto; só mudaram os verbos de atribuição.
- figuras.json: legenda de fig04 reordenada, com os mesmos fatos; fig01 com concordância; fig08 a fig11 com fórmulas em subscrito (HC₅N, HC₇N).
- editorial.json: linha fina e chamada para redes reescritas; estimativa_palavras atualizada.

Conferência dessas frases contra a fonte

Cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi comparado com o artigo e com o comunicado. Três mudaram de sentido e foram corrigidos:

1. §20. Estava (depois da revisão): "e a escala de intensidade se manteve, em geral, com precisão de 10% a 20%." Ficou: "e a precisão da escala de intensidade, em geral, não variou mais de 10% a 20%." Motivo: a revisão desfez a correção 8 da checagem; o artigo diz que a precisão da temperatura de antena "did not vary by more than 10–20%", um teto de variação, não uma precisão de 10% a 20% (p. 8).
2. §5. Estava: "Também do ponto de vista químico, o núcleo está maduro." Ficou: "Também do ponto de vista químico, o centro do núcleo está maduro." Motivo: o artigo diz "At its centre, L1544 is also chemically evolved" (p. 2); o congelamento de mais de 90% do CO e o enriquecimento de deutério citados em seguida são do centro.
3. §13. Estava: "TMC-1 virou um baú de aromáticos". Ficou: "TMC-1 virou um baú de moléculas em anel". Motivo: o artigo fala em "large cyclic species", e a lista dele inclui moléculas cíclicas que não são aromáticas, como o ciclopentadieno (p. 2).

Conferidas e mantidas, com o sentido preservado: §2 (primeira detecção de química precursora dos PAHs numa fonte pré-estelar, p. 7); §4 (queda livre "da ordem de 10 mil anos", p. 2); §6 (feixe de 3.000 UA; picos atribuídos a Spezzano "segundo o comunicado"); §7 (nota "[Not to exact scale]" no próprio desenho, p. 2); §11 (experimentos de 2020 com o radical CN, ref. 5); §16 ("mais 1 gigahertz em dados de calibração", p. 4); §17 (bolsa Jansky, p. 12); §21 ("limiar da detecção" para "marginally detected", p. 4); §24 (100 caminhantes e 10 mil amostras; percentis, p. 8); §25 (conversões de 14 km/h e −266 °C; coluna de H₂ "ajustada" para 1.500 UA, p. 7); §26 ("principal origem de erro" para "largest source of error", p. 8); §27 (padrão local de repouso; 540 km/h); §33 (HC¹⁷O⁺ e o estudo de 2022 de Ferrer Asensio, ref. 45); §34 (Yebes, trabalho em preparação, p. 6); §37 e §38 ("Os autores evitam ir além" para "We are hesitant", p. 9); §39 ("um fator de dez, aproximadamente" para "within factors of ~10", p. 7); §41 (a demonstração "multiescala" atribuída à equipe, p. 7); §42 ("afirma o artigo"); §43 (Caselli liderou, segundo o comunicado, as observações do congelamento do CO e as do ALMA); §44 ("deve se achatar"; margem comparada à velocidade de um corredor, como na fala de Scibelli). A linha fina do editorial ("os autores supõem que ela sobreviva até a formação de planetas") corresponde a "we have hypothesized that benzonitrile can survive the gravitational collapse" (p. 7), e a chamada para redes mantém o condicional ("estaria").

Auditoria da postagem curta e do kit

- post-blog.md, escrita depois da checagem, conferida inteira contra a matéria e a fonte: 550 anos-luz; 2,5 trilhões de vezes mais rarefeito que o ar; mais de 90% do CO congelado; 18 pesquisadores de sete países; Scibelli no NRAO, Caselli e Spezzano no MPE; PAHs com 10% a 25% do carbono; antena de 100 metros; GLUCOSE iniciado em 2022; canais equivalentes a 36 km/h; oito linhas com 3,1 a 4,7 vezes o ruído; 34 linhas empilhadas; mais de dez vezes o ruído; 15,6 sigma; 7,354 e 7,2 km/s e os 540 km/h; pico das cadeias de carbono a umas 10.000 UA ao sul; Ryugu em 2020 com PAHs de dois a quatro anéis; uma molécula em 120 bilhões; ngVLA. As duas citações ("serve como um substituto observacionalmente conveniente para o benzeno", p. 1; "a química aromática poderia sobreviver ao colapso gravitacional", p. 6) conferem, com aspas curvas. Hipótese apresentada como hipótese; estágio de publicação certo na linha da revista; "Saiba mais" igual a url_principal de fonte.json; palavra-chave e as quatro secundárias presentes no texto; termos técnicos explicados na primeira menção.
- Correção na postagem: §1, "molécula em anel de seis carbonos" passou a "molécula com anel de seis carbonos", porque a benzonitrila tem sete carbonos, seis no anel e um no grupo nitrila.
- kit.json: título SEO, alternativos, linha fina, meta-descrição, manchete, chamada, os três parágrafos do meta-texto, hashtags e briefing conferidos; nada promete mais que a fonte (a ligação com o gás que cai vem "pela velocidade" e com "parece"; a chegada aos planetas aparece como hipótese). As posições "antes do parágrafo 1, 11 e 14" do briefing batem com os marcadores [IMAGEM n]. O título SEO mantém ‘pegada’ entre aspas simples retas, como pede a convenção do kit para o blog; não há aspas retas duplas em nenhum texto publicável.
- Metadados: tags_blog e tags_maiusculas idênticas, 30 itens em maiúsculas; estimativa_palavras passou de 6127 para 6132 (número do validador depois das correções acima); seo.contagem_palavras (825) e seo.contagem_paragrafos (18) iguais aos do validador; veiculo_curto e licenca_curta presentes e publicáveis; as 11 legendas com crédito de autor, ano, revista, DOI e licença CC BY-NC-ND 4.0; nenhuma legenda cita figura pelo número do artigo; nenhum caminho de máquina nem anotação de trabalho nos arquivos da matéria.

Alterado por último

- As três correções da matéria, a correção da postagem e a atualização de estimativa_palavras foram conferidas contra a fonte no momento da troca. Nada foi alterado depois disso sem conferência.
- Nenhuma pendência nova: a seção 4 continua valendo como está.

Estado final: reportagem com 6.132 palavras em 44 parágrafos e 11 figuras; postagem curta com 825 palavras em 18 parágrafos no corpo (841 contando o intertítulo, a linha da revista e o "Saiba mais"). Os seis validadores (`materia`, `figuras`, `fonte`, `editorial`, `kit` e `post`) terminam em APROVADO, sem erros nem avisos; `confere_edicao.py` não aponta erro nem aviso nesta matéria.

- Revisão final da edição (conferência entre as matérias): (1) post-blog.md, par. 3: os “2,5 trilhões de vezes mais rarefeito que o ar” ganharam a marca “pelas contas da reportagem”, como no §4 da reportagem, porque a razão é conta da redação (seção 5, conta 2) e o artigo só dá a densidade central (p. 2). (2) post-blog.md, par. 11: “O que mais chamou a atenção da equipe foi o movimento. A benzonitrila se afasta de nós a 7,354 km/s” passou a “O que mais intrigou a equipe foi a velocidade. Descontado o movimento do Sol diante das estrelas vizinhas, a benzonitrila se afasta a 7,354 km/s”, porque 7,354 e 7,2 km/s são velocidades no padrão local de repouso (p. 3 a 5), não em relação a nós, como já explica o §27 da reportagem; no mesmo parágrafo, “a velocidade de um avião turboélice” virou “a de um avião turboélice”, para a postagem não passar de 850 palavras. (3) post-blog.md, par. 13: “Há um paradoxo” passou a “Há um aparente paradoxo”, como no artigo (“This presents an apparent paradox”, p. 6) e no §36 da reportagem. (4) materia.md (17 ocorrências) e figuras.json (legenda de fig01, 2 ocorrências): a unidade astronômica passou de “UA” a “au”, com a definição “em unidades astronômicas, ou au,” (§6), como na matéria 03 da edição, no dossiê e no artigo; a postagem, o kit e o editorial não usavam a sigla. (5) figuras.json, legendas de fig08 e fig09: “de 70 a 80 vezes” e “de quatro a seis vezes mais intenso” ganharam “pelas contas da reportagem”, como no §30 da reportagem (seção 5, contas 17 e 18). (6) kit.json: seo.contagem_palavras passou de 825 para 834, o número do validador; materia.md manteve 6.132 palavras e estimativa_palavras não mudou. Nenhuma conta da seção 5 mudou de valor, e nenhuma pendência da seção 4 foi resolvida por essas correções.
- Estado final: reportagem com 6.132 palavras em 44 parágrafos e 11 figuras; postagem curta com 834 palavras em 18 parágrafos no corpo (850 contando o intertítulo, a linha da revista e o "Saiba mais", no teto). Os seis validadores (`materia`, `figuras`, `fonte`, `editorial`, `kit` e `post`) terminam em APROVADO, sem erros nem avisos; `confere_edicao.py` não aponta erro nem aviso nesta matéria.
