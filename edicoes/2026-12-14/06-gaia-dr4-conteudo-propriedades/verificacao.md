# VERIFICAÇÃO — matéria 06 (o conteúdo e as propriedades do Gaia DR4) · edição de 14 de dezembro de 2026

Checagem feita em 16 de dezembro de 2026 contra o texto integral do artigo "Gaia Data Release 4. Content and Properties" (Gaia Collaboration, Brown, Vallenari, Sahlmann et al., arXiv:2612.06191v1, PDF de 38 páginas datado de 4 de dezembro de 2026), com tabelas, eixos de figuras e consultas ADQL conferidos diretamente nas páginas do PDF; "p. N" é a página N desse PDF ("Article number, page N"), e "§N" é o N-ésimo parágrafo de texto da matéria na versão final (os marcadores de figura não contam).

## 1. Quanto foi conferido

- materia.md: cerca de 380 afirmações conferidas (números, unidades, incertezas, datas, nomes próprios, instrumentos, instituições, atribuições, relações de causa e efeito e 17 citações entre aspas). Todas as citações diretas foram comparadas com a frase original e estão fiéis.
- figuras.json: 17 itens, cerca de 130 afirmações entre legendas, textos alternativos, rótulos, páginas e créditos; as 17 imagens foram abertas e comparadas com a legenda original e com o que mostram.
- editorial.json: cerca de 25 afirmações (título, linha fina, chamada, tags, fontes); fonte.json: cerca de 20 (autoria, afiliações, estágio, identificadores, licença).
- Total aproximado: 555 afirmações.
- Saldo: 22 erros ou imprecisões corrigidos (15 na matéria, 7 em figuras.json), 2 suavizações, 12 acréscimos de completude (dois deles em parágrafos novos), 4 pequenos acréscimos de contexto externo e 1 correção de metadado.
- Validadores ao fim da checagem: materia APROVADO (6.320 palavras, 47 parágrafos, 17 figuras, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO; fonte APROVADO. O campo estimativa_palavras de editorial.json foi regravado com 6.320.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §16. Estava: "Para o DR4, ela partiu de uma lista de fontes montada sem depender do DR3, para não herdar seus erros, e deu a todas as fontes uma solução de seis parâmetros, que inclui uma estimativa da cor. A tabela completa tem 2.793.009.568 fontes, 1,85 bilhão com essa solução, 865 milhões só com a posição e 73 milhões com astrometria herdada de etapas anteriores." Ficou: "Para o DR4, a etapa que agrupa as detecções em fontes foi refeita sem usar a solução astrométrica anterior, para não herdar os erros sistemáticos do DR3, e a cor de cada fonte passou a ser estimada na própria solução, que, quando completa, tem sempre seis parâmetros. A tabela completa tem 2.793.009.568 fontes, 1,85 bilhão com seis parâmetros, 865 milhões só com a posição e 73 milhões com astrometria de uma liberação anterior ou da etapa de agrupamento, mantidas para preservar suas séries temporais." Motivo: o texto se contradizia ("todas" com seis parâmetros e 865 milhões só com posição); o que ficou independente foi a rodada inicial do IDU em relação ao AGIS, e os 73 milhões vêm de liberação anterior ou do IDU (p. 7).
2. §31. Estava: "As posições anteriores a 29 de novembro de 2014 ficaram de fora por descuido". Ficou: "As posições por época anteriores a 29 de novembro de 2014 ficaram de fora dessa análise por descuido, embora estejam publicadas e possam ser usadas". Motivo: o descuido vale só para o processamento de estrelas não simples; os dados estão no catálogo e, segundo os autores, "podem (e devem)" ser usados (p. 16).
3. §45. Estava: "Um defeito no módulo dedicado às estrelas com linhas de emissão deixou de fora cerca de 77 mil fontes". Ficou: "impediu o processamento de cerca de 77 mil fontes que deveriam passar por ele". Motivo: as fontes ficaram fora do processamento daquele módulo, não do catálogo (p. 20).
4. §18. Estava: "a incerteza mediana da paralaxe fica perto de 10 µas entre as magnitudes 6 e 11 [...] Nos movimentos próprios, a mediana fica entre 5 e 7 µas por ano nas estrelas de brilho intermediário, contra uns 20 no DR3." Ficou: "fica entre 8 e 13 µas das magnitudes 6 a 11 [...] Nos movimentos próprios, na mesma leitura, a mediana fica entre 4 e 8 µas por ano das magnitudes 6 a 12, contra 15 a 30 no DR3." Motivo: releitura do gráfico (Fig. 5, p. 8): a mediana da paralaxe chega a cerca de 13 µas perto de G = 8, e a do movimento próprio vai de cerca de 4 (G = 12) a cerca de 8 (G = 8), contra cerca de 16 a 30 no DR3.
5. §29. Estava: "a incerteza mediana fica perto de 0,15 km/s". Ficou: "perto de 0,12 km/s". Motivo: na Fig. 8 (p. 14), a mediana do DR4 entre G_RVS 4 e 7 fica em cerca de 0,12 km/s; 0,14 a 0,15 é a curva do DR3.
6. §32. Estava: "examinou uma amostra completa até 200 parsecs, perto de 650 anos-luz, e publicou 150.059 órbitas". Ficou: "examinou uma amostra completa até 200 parsecs, perto de 650 anos-luz, somada à lista já processada no DR3, e publicou soluções orbitais para 150.059 sistemas". Motivo: a amostra inclui a lista do DR3 (p. 15); a p. 22 fala em "150 059 systems", e a reportagem de 7 de dezembro do Space Today registrou 150.830 soluções para 150.059 estrelas; a nova forma é coerente com as duas.
7. §33. Estava: "o deserto das anãs marrons, a escassez desses corpos intermediários entre planetas e estrelas". Ficou: "Em estrelas dos tipos G9 a M1.5, ele mostra com clareza o deserto das anãs marrons, a escassez desses corpos intermediários entre planetas e estrelas como companheiras, com um mínimo perto de 20 massas de Júpiter". Motivo: o deserto é a escassez de anãs marrons como companheiras, observada para hospedeiras G9 a M1.5 com mínimo perto de 20 M_J (p. 22), não a escassez de anãs marrons em geral.
8. §17. Estava: "desloca as posições aparentes dos quasares". Ficou: "imprime nos quasares um movimento aparente". Motivo: a aceleração produz um padrão nos movimentos próprios dos quasares (p. 7; o efeito de 2021 é medido em µas por ano).
9. §22. Estava: "os modelos calibrados da resposta do instrumento ficam para o DR5". Ficou: "os modelos calibrados da função de espalhamento de ponto, a forma com que o instrumento registra uma fonte pontual, ficam para o DR5". Motivo: o que fica para o DR5 são os modelos calibrados de ELSF/PSF (p. 9).
10. §22. Estava: "os anéis da nebulosa, resolvidos em poucas fontes". Ficou: "os anéis da nebulosa, que na tabela principal se resumem a um número bem menor de fontes". Motivo: o texto da fonte diz "small number of sources" (p. 10), mas a ampliação da Fig. 6 mostra algumas centenas de quadrados vermelhos; a nova forma é fiel ao texto e à imagem (ver pendência 3).
11. §39. Estava: "O número de fontes desse tipo cresceu dez vezes em relação ao DR3." Ficou: "O número de quasares com galáxia hospedeira detectada cresceu dez vezes em relação ao DR3." Motivo: o fator 10 refere-se às galáxias hospedeiras de quasares (p. 18); a forma anterior era ambígua.
12. §45. Estava: "os identificadores podem mudar entre DR3 e DR4". Ficou: "os identificadores de uma pequena fração das fontes podem ter mudado entre DR3 e DR4". Motivo: "the source IDs of a small fraction of Gaia sources may have changed" (p. 20).
13. §47. Estava: "e a colaboração quer que ela seja o principal legado da missão". Ficou: "O DR5 será a última liberação e, segundo os autores, também o principal legado da missão." Motivo: a fonte afirma, sem condicional, "Gaia DR5 will also be the main legacy of Gaia" (p. 24).
14. §4. Estava: "entre 330 e 1.050 nanômetros, do violeta ao infravermelho próximo". Ficou: "do ultravioleta próximo ao infravermelho próximo". Motivo: 330 nm está no ultravioleta próximo (faixa da banda G na p. 2).
15. §1. Estava: "depois de dez anos e meio girando a 1,5 milhão de quilômetros da Terra" e "quase 14 vezes a população brasileira". Ficou: "depois de dez anos e meio de observações a 1,5 milhão de quilômetros da Terra" e "mais de 13 vezes a população brasileira". Motivo: os 10,5 anos são o período de observações, de julho de 2014 a janeiro de 2025 (p. 2); a nave chegou a L2 no começo de 2014. Com a estimativa do IBGE para 2025 (213,4 milhões), 2,8 bilhões dão 13,1 vezes; "quase 14" só valia com o Censo de 2022 (ver seção 5).
16. figuras.json, fig08, legenda. Estava: "e fica abaixo da laranja nas fontes mais fracas que a magnitude 11". Ficou: "e fica abaixo da laranja em toda a faixa, com ganho de cerca de 1,4 vez ou mais nas fontes mais fracas que a magnitude 11". Motivo: na Fig. 8 a curva do DR4 fica abaixo da do DR3 em toda a faixa; o ganho de √2 ou mais é que vale para G*_RVS > 11 (p. 14).
17. figuras.json, fig06, legenda. Estava: "resolvidos em poucas fontes". Ficou: "que na tabela principal se resumem a um número bem menor de fontes"; acrescentado: "as duas vizinhas mais próximas dela são estrelas reais". Motivo: o mesmo do item 10; o acréscimo vem da p. 10.
18. figuras.json, fig05, legenda, e §19. Estava: "A linha vermelha tracejada". Ficou: "A linha vermelha de traço e ponto". Motivo: a legenda original diz "dot-dashed red lines" (p. 8).
19. figuras.json, fig06, alt. Estava: "com quadrados vermelhos ao longo das bordas". Ficou: "com quadrados vermelhos espalhados por toda a forma". Motivo: na imagem, os quadrados se distribuem por toda a nebulosa.
20. figuras.json, fig08, alt. Estava: "ficam quase planas perto de 0,15 até a magnitude 8". Ficou: "ficam quase planas pouco acima de 0,1 até a magnitude 7". Motivo: leitura da imagem.
21. figuras.json, fig10, alt. Estava: "duas contínuas das mesmas cores só começam perto de 13". Ficou: "só começam entre 13 e 15". Motivo: a contínua azul começa perto de 13 e a laranja perto de 14 a 15 (Fig. 10, p. 18).
22. figuras.json, fig17, alt. Estava: "com seis linhas". Ficou: "com cinco linhas". Motivo: a consulta da Fig. C.2 tem cinco linhas (p. 35).

### Suavização

23. §30. Estava: "O capítulo das estrelas não simples [...] foi o que mais cresceu." Ficou: "foi um dos que mais cresceram." Motivo: a fonte não compara o crescimento das seções; diz só que o catálogo foi "vastly expanded" (p. 15).
24. §18. Acrescentado: "embora além da 20,5 a comparação com o DR3 perca o sentido, porque ali dominam as incertezas maiores dos campos densos". Motivo: a afirmação de que a redução esperada foi alcançada de G = 2 a 21 vem, na fonte, com essa ressalva (p. 8).

### Completude

25. §8. Acrescentado: curvas de luz de 5,5 anos, com escalas de menos de um minuto, e séries de espectros XP para 2,1 bilhões de fontes (p. 13).
26. §17. Acrescentado: nos movimentos próprios, a variação sistemática em escalas maiores que um grau caiu por fatores de 0,3 a 0,4 (p. 7).
27. §24. Acrescentado: as limitações do modo de campos densos, com exposições de 2,8 s em vez de 4,4 s e pixels somados em blocos de 2 × 2 (p. 10).
28. §26. Acrescentado: as imagens residuais revelam binárias quase resolvidas que escapam ao RUWE e à cadeia de estrelas não simples (p. 11).
29. §28. Acrescentado: magnitudes G_RVS para 230 milhões de fontes, 130 milhões válidas, e resumo das 312 milhões processadas (p. 13).
30. §33. Acrescentado: metalicidade maior nas estrelas com planetas gigantes (p. 22); a frase dos 550 candidatos "tão bons quanto confirmados" foi separada para ficar legível.
31. §35. Acrescentado: espaço latente de 18 dimensões para 102 milhões de fontes; 6.224 candidatos a companheiros compactos por modulação elipsoidal; 75 das 468 estrelas simbióticas são novas (p. 17).
32. §38. Acrescentado: o estudo do referencial que procura nos movimentos dos quasares a marca de um fundo de ondas gravitacionais de baixa frequência e a paralaxe cósmica (p. 23).
33. §41. Acrescentado: 1.957 objetos do Sistema Solar ainda não identificados (p. 16) e as forças não gravitacionais do cometa P/Kowalski medidas com poucas observações (p. 21).
34. §42. Acrescentado: movimentos de fotocentro sugestivos de planetas em Épsilon Eridani, Tau Ceti e outras cinco estrelas próximas (G254-29, L 471-42, Ross 318, GJ 357 e G36-4) (p. 23).
35. §43 (parágrafo novo). Aglomerados (50 abertos novos no anticentro, 131 globulares, gradiente de metalicidade com 2.199 aglomerados, censo de variáveis em globulares de cerca de 3 mil para quase 70 mil), relação massa-luminosidade com trezentos pares de 2 M☉ a 30 M_J, fundo da sequência principal (423 mil candidatas a binárias e 236 mil sistemas de ordem maior), catálogo de seis milhões de estrelas massivas (1,9 milhão com velocidades robustas e 4.302 candidatas a múltiplas hierárquicas), rotação de M31 e M33 e expansão da Pequena Nuvem (pp. 22–23).
36. §44 (parágrafo novo). Outros produtos: histórico de alertas fotométricos e do Sistema Solar, monitor do ângulo básico, lei de varredura comandada, registro de eventos, efemérides, simulações na versão 21 com galáxias, quasares e supernovas, e ferramentas em Python, inclusive cadernos na plataforma ESA Datalabs (pp. 19–20).
Os parágrafos que receberam acréscimos ficaram com no máximo 160 palavras, e a matéria passou de 45 para 47 parágrafos de texto.

### Contexto externo acrescentado

37. §22: "função de espalhamento de ponto" como tradução de PSF, com a explicação "a forma com que o instrumento registra uma fonte pontual" (terminologia consolidada).
38. §43: "galáxia do Triângulo" para M33 e "Andrômeda" para M31 (fato consolidado).
39. §35: "estrelas deformadas pela gravidade de uma companheira" como explicação de modulação elipsoidal (fato consolidado).
40. §33: "como companheiras", na definição do deserto das anãs marrons (definição consolidada).

### Metadados

41. editorial.json: estimativa_palavras passou de 5.672 para 6.320, número do validador.
42. fonte.json e o crédito das 17 figuras foram conferidos contra a ficha da edição e o registro do arXiv e não precisaram de mudança.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados; os marcados com "busca" foram confirmados por resumo de busca na web em 16 de dezembro de 2026):

- Lançamento do Gaia em 19 de dezembro de 2013, por um Soyuz, de Kourou (§3); L2 a cerca de 1,5 milhão de km da Terra (§1).
- Plano focal com 106 CCDs (§3); papel do SM (detecção) e do AF (medida de posição) (§4).
- Hipparcos: satélite da ESA lançado em 1989, catálogo de 1997 com 118.218 estrelas e precisão da ordem de 1 milissegundo de arco (§5).
- DR3 de junho de 2022, com 34 meses de dados e cerca de 1,8 bilhão de fontes (§6); cerca de 33,8 milhões de velocidades radiais (§28); pouco mais de 800 mil fontes no catálogo de estrelas não simples do DR3 (§30).
- Medida de 2021, com o EDR3, da aceleração do Sistema Solar, com amplitude de cerca de 5 µas por ano: 5,05 ± 0,35 µas/ano (busca; Gaia Collaboration, Klioner et al. 2021, A&A 649, A9) (§17).
- Moeda de 1 real com 27 mm de diâmetro (busca; Banco Central) (§5, §17).
- População brasileira: 203,1 milhões no Censo de 2022 e 213,4 milhões na estimativa do IBGE para 1º de julho de 2025 (busca) (§1).
- Gaia BH3 com cerca de 33 massas solares (§34); Nuvens de Magalhães e 47 Tucanae visíveis no céu austral (§11, §24); Grande Nuvem a cerca de 160 mil anos-luz (§42); NGC 6543 como nebulosa planetária (§22).
- Alfa Centauri A e B como o par de estrelas parecidas com o Sol mais próximo (§23); Sírius como a estrela mais brilhante do céu noturno (a fonte diz "brightest star on the sky") (§23).
- ADQL como padrão derivado do SQL (§13); TAP (§8).
- Tensão de Hubble: cerca de 73 contra cerca de 67 km/s por megaparsec (§40).
- Quasares como pontos praticamente fixos no céu (§38); desvio para o vermelho como indicador de distância (§39).
- BeyondPlanck como reprocessamento dos dados do Planck (§47; a fonte cita o projeto).
- Primeiros planetas do DR4 confirmados no NASA Exoplanet Archive: dois, PDS 70 e e Gaia-14 b, na nota de 11 de dezembro de 2026, consultada em 16 de dezembro, ainda a mais recente sobre o DR4 (§33). A mesma nota fala em "Last week's Gaia DR4 release", o que sustenta "no começo de dezembro de 2026" (§1).
- Analogias e explicações da redação: efeito Doppler e o carro (§4), polegar e paralaxe (§5), pião (§3), livro e rascunhos (§7), soma de fotos (§25), arremesso de martelo (§31), raios de difração (§14), dano de radiação e CTI (§16).

Confiança média:

- "depois de dois meses de testes" (§1): pela fonte, as observações acabaram em 15 de janeiro e os testes em 25 de março de 2025 (p. 2), pouco mais de dois meses.
- "Cada catálogo é refeito do zero, com mais dados e calibrações melhores" (§6): prática conhecida da missão, não declarada nesses termos no artigo.
- "fração mínima das dezenas de quilômetros por segundo com que as estrelas costumam se mover em relação ao Sol" (§29): ordem de grandeza consolidada.
- "Essa grandeza [...] sozinha, não distingue um planeta de uma estrela fraca" (§32): explicação da redação, coerente com a p. 22 (binárias de brilho igual geram falsos positivos).

## 4. Pendências para o editor humano

1. Data de divulgação do DR4: a matéria diz "No começo de dezembro de 2026". Não foi confirmada numa página da ESA. O NASA Exoplanet Archive dá 2 de dezembro de 2026, segundo o dossiê, e a nota de 11 de dezembro fala em "Last week's Gaia DR4 release". Se a data exata for desejada, confirmar com a ESA.
2. Valores lidos em gráficos, todos apresentados como leitura aproximada: Fig. 5 (paralaxe de 8 a 13 µas entre G = 6 e 11, cerca de 7 µas em G = 12, centenas de µas em G = 20; movimento próprio de 4 a 8 µas/ano entre G = 6 e 12, contra 15 a 30 no DR3), §18; Fig. 8 (cerca de 0,12 km/s nas brilhantes), §29; legenda da fig08 (0,1 a 0,2 km/s nas brilhantes, mais de 10 km/s nas fracas).
3. Inconsistências internas da fonte, registradas e não resolvidas: (a) 8.300 candidatos a exoplanetas na introdução (p. 1) e cerca de 8.200 na seção 13 (p. 22); a matéria usa 8.200 e cita os 8.300. (b) Estrelas muito brilhantes: 49 das 51 processadas, mas 21 soluções de seis parâmetros e 20 de dois somam 41 (p. 10). (c) A legenda da Fig. 1 diz que os quadros vermelhos ficam "top right"; o texto (p. 3) e a imagem os põem à esquerda; a legenda em português segue a imagem. (d) A data de fim do intervalo vem escrita "J2458869.417711 TCB" (p. 6). (e) A precisão "∼ 50 across-scan" vem sem unidade (p. 16). (f) O piso artificial de "40–50 mmag" em BP/RP (p. 12) não aparece na Fig. 7, cujas medianas e percentis ficam abaixo de cerca de 10 mmag na faixa central; o número foi deixado fora da matéria. (g) Fig. 6: o texto diz "small number of sources", mas a ampliação mostra algumas centenas de fontes (contagem visual, não exata). (h) 1,8 bilhão de fontes com espectrofotometria, "um bilhão de parâmetros" e "33 milhões de entradas" de estrelas não simples só aparecem no resumo; o corpo do artigo não soma as parcelas. (i) As 150.059 aparecem como "orbit solutions" na p. 15 e como "systems" na p. 22; a reportagem de 7 de dezembro registrou 150.830 soluções para 150.059 estrelas. (j) Os cerca de 550 candidatos "tão bons quanto confirmados" (p. 22) aparecem como 566 na reportagem de 13 de dezembro, tirados do artigo específico; não há contradição ("uns 550"), mas o editor pode querer harmonizar.
4. Estágio de publicação: aceito pela Astronomy & Astrophysics segundo o campo Comments do arXiv; o PDF traz "A&A proofs" e as linhas "Received ; accepted" em branco; ainda sem volume, página nem DOI da revista. Pode mudar: atualizar quando sair o DOI da A&A.
5. Licença e direitos das figuras: a versão do arXiv está sob CC BY 4.0, e o crédito segue a ficha. A Fig. 9 é "adapted from Arenou et al. (2026a)", capítulo da documentação on-line do DR4 da ESA; a reprodução se apoia na licença do artigo, mas convém o editor confirmar que basta.
6. Inferências e contas da redação: 170 instituições em 27 países (contagem da reportagem sobre a lista de afiliações das pp. 28–31, com a afiliação 1 vazia e variações de grafia unificadas, como "Czechia" e "Czech Republic"); "a primeira metade das observações" (66 de 126 meses, 52%); "uma em cada dez" fontes variáveis; "pouco mais da metade e 86%"; "quase sempre um único acompanhante" (fonte: "in the vast majority of cases only one additional component"); a ligação causal "porque a coordenada perpendicular é calculada a partir dos parâmetros da fonte" (§21), coerente com a p. 9, mas que lá aparece em frases separadas.
7. Contexto confirmado só por resumo de busca: população do IBGE, diâmetro da moeda de 1 real e a medida de 2021 da aceleração do Sistema Solar (seção 3).
8. Endereços que não abriram: nenhum nesta checagem (a página de notícias do NASA Exoplanet Archive respondeu normalmente). O dossiê registra que as páginas da ESA consultadas na apuração responderam "não encontrado".
9. Versão conferida: arXiv:2612.06191v1, PDF de 38 páginas com cabeçalho "Astronomy & Astrophysics manuscript no. GaiaDR4Summary-20261202", datado de 4 de dezembro de 2026. Uma versão nova no arXiv ou a versão da revista pode mudar números e páginas.
10. Erros de digitação do original que não passaram para a matéria: "ground-braking" (p. 24), "Frequecy" no eixo da Fig. 9, "AccelrationAstro" (p. 15), "know Milky Way features" (p. 4), "and alternative way" (legenda da Fig. B.5), "The grey histogram in the shows" (legenda da Fig. 4).
11. (Acrescentada na auditoria final.) Linha da revista da postagem curta: a ficha da edição pede "O artigo foi aceito para publicação na revista Astronomy & Astrophysics e está disponível no arXiv.", mas o prompt 03 do editor, o formatos.md da skill e o validador da postagem exigem a forma "O estudo foi aceito…", usada também nas reportagens de 7 e 13 de dezembro. Ficou "O estudo foi aceito para publicação na revista Astronomy & Astrophysics e está disponível no arXiv."; o estágio informado é o mesmo. Trocar "estudo" por "artigo" só se o editor preferir, sabendo que o validador vai reclamar.
12. (Acrescentada na auditoria final.) Autoria institucional: a matéria (§2 da versão final) e a postagem diziam "170 instituições"; a lista do PDF tem 170 afiliações efetivas, mas várias pertencem à mesma instituição (a ESA aparece em 16, o INAF em 9, as Universidades de Genebra, Turim e Vigo em 3 cada). As duas passaram a dizer "170 afiliações institucionais em 27 países", como fonte.json. O número de instituições distintas não foi contado; se o editor quiser "instituições", é preciso fazer essa contagem.

## 5. Contas refeitas

- 2,8 bilhões de fontes contra a população brasileira: 2.793.009.568 ÷ 213.421.037 (estimativa do IBGE para 2025) = 13,09; com o Censo de 2022, 2.793.009.568 ÷ 203.080.756 = 13,75. Por isso "mais de 13 vezes", verdadeiro nas duas bases (§1).
- Moeda de 1 real vista da Lua: 0,027 m ÷ 384.400.000 m = 7,02 × 10⁻¹¹ rad; × 206.265 segundos de arco por radiano = 1,45 × 10⁻⁵ segundo de arco = 14,5 µas, "uns 14 µas" (§5). Meia moeda: 7,2 µas, dentro dos "7 a 8 µas" de §17.
- Ganho de precisão com o dobro da base de tempo: √2 = 1,414, "perto de 1,4"; 2√2 = 2,828, "quase 2,8" (§6, §46). Fatores esperados de 0,72 e 0,38 conferem com 1/√2 = 0,707 e 1/(2√2) = 0,354, com folga (p. 8).
- Pixel dos mapas: 41.253 graus quadrados ÷ 3.145.728 pixels (HEALPix nível 9) = 0,013114 grau quadrado × 3.600 = 47,2 minutos de arco quadrados. Lua cheia com diâmetro médio de cerca de 31 minutos de arco: π × (15,5)² = 755 minutos de arco quadrados; 47,2 ÷ 755 = 0,0625 = 1/16 (§11).
- Magnitude 23 contra magnitude 6: diferença de 17 magnitudes; 10^(17 ÷ 2,5) = 10^6,8 = 6,31 milhões, "uns 6 milhões de vezes" (§12).
- Paralaxe a mil parsecs: 1 ÷ 1.000 pc = 0,001 segundo de arco = 1.000 µas; 10 µas ÷ 1.000 µas = 1%; 1.000 pc × 3,2616 = 3.262 anos-luz, "3.260 anos-luz" (§18).
- Fontes da tabela completa por tipo de solução: 1,85 bilhão + 0,865 bilhão + 0,073 bilhão = 2,788 bilhões, compatível com 2.793.009.568 dado o arredondamento (§16).
- Velocidades radiais robustas contra o total do DR3: 85 milhões ÷ 33,8 milhões = 2,51, "duas vezes e meia" (§28).
- 200 parsecs em anos-luz: 200 × 3,2616 = 652, "perto de 650 anos-luz" (§32).
- Variáveis: 281 milhões ÷ 2.793 milhões = 10,1%, "uma em cada dez" (§35).
- Amostras extragalácticas mais puras: 2.919.816 ÷ 5.370.820 = 54,4%, "pouco mais da metade"; 6.967.282 ÷ 8.120.093 = 85,8%, "86%" (§37).
- Duração dos dados do DR4: 25 de julho de 2014 a 20 de janeiro de 2020 = 5 anos e quase 6 meses, cerca de 66 meses; 66 ÷ 126 meses (10,5 anos) = 52%, "a primeira metade" (§1, §6).
- Testes de fim de missão: 15 de janeiro a 25 de março de 2025 = 69 dias, "dois meses" (§1).
- Buraco negro de cerca de 37 M☉ contra o BH3, de cerca de 33 M☉: 37 > 33, "mais que" (§34).
- Buracos negros adormecidos: 3 conhecidos para 26 no catálogo, 8,7 vezes, compatível com "uma ordem de grandeza" da fonte (§34).

## 6. Figuras

As 17 imagens foram abertas e comparadas com a legenda original e com a legenda em português. A Fig. B.4 existe e está na p. 33, logo abaixo da B.3 (fig14). Nenhuma legenda cita outra figura pelo número do artigo, e os 17 créditos seguem o formato da ficha ("Crédito: Gaia Collaboration, Brown et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.06191 · CC BY 4.0").

- fig01 (Fig. 1, p. 3): legenda correta; os quadros vermelhos ficam à esquerda na imagem, como diz a legenda em português (a original diz "top right"). Marcador depois de §7, que descreve os quatro níveis.
- fig02 (Fig. 2, p. 4): legenda e alt corretos. Marcador depois de §10, sobre a montagem da gaia_source.
- fig03 (Fig. 3, p. 5): legenda correta; Nuvens de Magalhães abaixo e à direita do centro, arcos da varredura visíveis no mapa de cima. Marcador depois de §11.
- fig04 (Fig. 4, p. 5): legenda correta; a curva do SEAPipe, descrita como "magenta" no texto da fonte, aparece rosa na imagem, como diz a legenda em português. Marcador depois de §12.
- fig11 (Fig. B.1, p. 33): consulta e legenda conferem (junção de astrometria e fotometria, G calibrada ou bruta, faixas de 0,1). Marcador depois de §13, que a descreve.
- fig12 (Fig. B.2, p. 33): confere (in_gaia_source = 'false' e spurious_class > 0). Marcador depois de §14, sobre detecções falsas.
- fig05 (Fig. 5, p. 8): legenda corrigida ("traço e ponto"); faixas de 10% a 90% = 80% das fontes, correto. Marcador depois de §18.
- fig15 (Fig. B.5, p. 34): confere (semieixo maior a partir de pmra_error, pmdec_error e pmra_pmdec_corr; casas de 1/20 = 0,05). Marcador depois de §20, que a descreve.
- fig06 (Fig. 6, p. 9): legenda e alt corrigidos (itens 17 e 19). Marcador depois de §22.
- fig14 (Fig. B.4, p. 33): confere (crowded_field_source, 0 ≤ G ≤ 25, matched = 'false'). Marcador depois de §24, sobre campos densos.
- fig13 (Fig. B.3, p. 33): confere (matched = 'false', duplicatas, subconsulta em all_source_match). Marcador depois de §25, sobre o SEAPipe.
- fig07 (Fig. 7, p. 12): legenda correta (em BP e RP, a mediana do DR4 fica pior que a do DR3 entre G ≈ 5,5 e 8,5). Marcador depois de §27.
- fig08 (Fig. 8, p. 14): legenda e alt corrigidos (itens 16 e 20). Marcador depois de §28; §29 comenta o gráfico.
- fig09 (Fig. 9, p. 15): legenda correta; as dez categorias da imagem estão cobertas, e a adaptação de Arenou et al. está indicada. Marcador depois de §30.
- fig10 (Fig. 10, p. 18): legenda correta; alt corrigido (item 21). Marcador depois de §37.
- fig16 (Fig. C.1, p. 35): confere (cinco condições ligadas por "or"; 2.919.816 fontes, p. 32). Marcador depois de §38, que a descreve.
- fig17 (Fig. C.2, p. 35): legenda confere (quatro condições; 6.967.282 fontes, p. 32); alt corrigido (item 22). Marcador depois de §39, que a descreve.

Todos os marcadores ficam junto do parágrafo que trata da figura, e nenhum foi movido. Os quadros de ADQL entram na ordem do texto, não na do apêndice (B.4 antes de B.3), porque cada um acompanha o parágrafo de seu assunto; o validador aceita essa ordem.

## 7. Rodadas finais

Auditoria final feita em 16 de dezembro de 2026, depois da revisão de texto, contra o mesmo PDF (arXiv:2612.06191v1, 38 páginas).

### Numeração e contagens

Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (6.320 palavras, 47 parágrafos). A revisão de texto desmembrou três parágrafos, e a versão final tem 50. Correspondência entre as duas versões: §1 a §14 não mudam; o antigo §15 virou o §15 (DPAC, dano de radiação e detecção de picos) e o §16 (AGIS e manobra de 2019); o antigo §16 virou o §17 (agrupamento das detecções e tipos de solução); os antigos §17 a §34 são agora §18 a §35; o antigo §35 virou o §36 e o §37 (variáveis); os antigos §36 a §42 são §38 a §44; o antigo §43 virou o §45 e o §46 (aglomerados, fundo da sequência principal, estrelas massivas e galáxias vizinhas); os antigos §44 a §47 são §47 a §50. Nenhum marcador de figura mudou de lugar, e cada um continua junto do parágrafo que trata da figura.

### O que a revisão de texto mudou e o resultado da conferência

A revisão (a) desmembrou os três parágrafos acima e moveu frases dentro deles: a apresentação do AGIS abre o novo §16, a ressalva das 92 mil fontes fora do Gaia-CRF4 subiu para o meio do §40, o critério bayesiano passou para depois da analogia do arremesso de martelo (§32) e a explicação do atraso temporal veio antes dos números (§42); (b) acrescentou cerca de 450 palavras de explicações para o leitor leigo (DOI, CCD, TAP, comissionamento, incertezas formais, eclipsantes, pares resolvidos, metais, microlente, rotação diferencial e movimento peculiar do Sol, trânsitos, sequência principal, espectrofotometria, extinção, perfis de brilho, tensão de Hubble e megaparsec, troianos, Miras, anticentro, massas dinâmicas, efemérides, fotometria sintética, Planck e a sigla do AGIS); (c) trocou verbos de atribuição ("escrevem os autores" por "afirma o artigo", "avaliam os autores", "diz a colaboração", "reconhecem", "lembra a equipe", "registra o artigo", "prevê o artigo") e aproximações ("cerca de" por "em torno de", "uns", "perto de", "na casa de"; "Em números redondos" no §34); (d) mexeu em três legendas de figuras.

Todos os trechos alterados com número, unidade, nome, data, citação, relação de causa ou grau de certeza (cerca de 120) foram comparados com o PDF. As 17 citações diretas continuam idênticas às da versão conferida, e os novos verbos de atribuição são compatíveis com o original; o "raro ponto de exclamação" do §18 confere (é o único do texto do artigo, p. 7). Conferem com a fonte, entre outros: "foi multiplicada por fatores de 0,7 a 0,9" ("reduced by factors of 0.7–0.9", p. 7); "com o sinal de cada pixel em elétrons e só o viés eletrônico removido" (p. 9); "estruturas compactas e luminosas" ("bright compact features", p. 10); "outros devem surgir" ("can be expected", p. 11); "Os mesmos bamboleios denunciam" os buracos negros, tirados das soluções de estrelas não simples (p. 22); "multiplica por umas 20 o volume" (p. 23); 1.007 sistemas com trânsitos e 362 candidatos inéditos (p. 17); "Em estrelas mais frias que o Sol, dos tipos G9 a M1.5" (p. 22, com a classificação espectral consolidada). As explicações novas sem número (megaparsec de 3,26 milhões de anos-luz, troianos, Miras como gigantes vermelhas, eclipsantes, trânsitos, atraso das imagens de lentes) são fatos consolidados. Nas legendas, a revisão só acertou a concordância da fig03 e da fig11 e trocou "Precisão do brilho medido pelo Gaia" por "Precisão da fotometria do Gaia" na fig07, sem mudança de sentido.

Corrigido na matéria:

1. §6. Estava: "O Gaia foi concebido para um levantamento de cinco anos, a chamada missão nominal, e acabou durando dez anos e meio." Ficou: "e acabou observando o céu por dez anos e meio." Motivo: a revisão trocou "observando por" por "durando", com o Gaia como sujeito; a nave operou de 2013 a 2025, e o que durou 10,5 anos foram as observações ("The full Gaia survey spans 10.5 years", p. 2).
2. §32. Estava: "O catálogo, explica o texto, priorizou a pureza em vez da completude, preferindo deixar casos duvidosos de fora a aceitar companheiras falsas." Ficou: "O catálogo, explica o texto, priorizou a pureza, evitando companheiras falsas, em vez de tentar incluir todos os casos, o que deixa muito a descobrir para quem usar os dados." Motivo: o acréscimo da revisão vinha atribuído ao artigo, que diz outra coisa: "prioritised purity over completeness, leaving a large discovery space for the users of Gaia DR4" (p. 16).
3. §17. Estava: "A reforma começou pela base da cadeia." Ficou: "As melhorias do processamento começaram pela base da cadeia." Motivo: "reforma" não tinha antecedente no texto; o artigo lista "improvements compared to the processing for Gaia DR3" (p. 7).
4. §2 (imprecisão anterior à revisão, achada nesta rodada). Estava: "centenas de colegas de 170 instituições em 27 países". Ficou: "centenas de colegas, com 170 afiliações institucionais em 27 países". Motivo: são 170 afiliações, e várias pertencem à mesma instituição (pendência 12).

### Auditoria da postagem curta e do kit

Conferidos contra a matéria e o PDF todos os números, nomes e datas da postagem, as duas citações ("Essas podem ser consideradas fontes robustas, reais", p. 4; "é provável que existam muitos problemas…", p. 20), o título SEO, os dois alternativos, a linha fina, a meta-descrição, a chamada, a manchete, os três parágrafos do meta-texto, as hashtags e o briefing das três imagens (posições conferem com os marcadores da postagem). A palavra-chave "Gaia DR4" e as quatro secundárias aparecem no texto da postagem; todas as aspas são curvas; o "Saiba mais" leva ao DOI do arXiv, igual ao doi_arxiv de fonte.json e à ficha; "23 novos buracos negros adormecidos" e "mais de 8 mil candidatos a planetas" têm base no resumo e na seção 13 (pp. 1 e 22). Corrigido:

1. post-blog.md, parágrafo 4. Estava: "de julho de 2014 a janeiro de 2020, período da missão nominal, a planejada na origem." Ficou: "de julho de 2014 a janeiro de 2020, e é o catálogo da missão nominal, a planejada na origem." Motivo: a fase nominal foi de cinco anos e terminou em agosto de 2019; os 66 meses vão além dela, e o artigo chama o DR4 de "the nominal mission release" (pp. 1–2).
2. post-blog.md, parágrafo 5. Estava: "e pesquisadores de 170 instituições em 27 países". Ficou: "e 170 afiliações institucionais em 27 países". Motivo: o mesmo do item 4 da matéria.
3. post-blog.md, parágrafo 8. Estava: "mais confiáveis ganharam uma tabela principal". Ficou: "mais confiáveis ficaram reunidos na tabela principal". Motivo: a gaia_source existe em todas as liberações; o que mudou foi o critério de quem entra nela (p. 4).
4. post-blog.md, parágrafo 16. Estava: "As incertezas atribuídas a cada medida estão subestimadas em 3% a 30%." Ficou: "As incertezas atribuídas às medidas de astrometria estão subestimadas em 3% a 30%." Motivo: os fatores de 1,03 a 1,3 valem para a astrometria do AGIS, não para todas as medidas (p. 8).
5. kit.json, meta_texto, parágrafo 2. Estava: "o que muda com as séries temporais, liberadas pela primeira vez: 250 milhões de velocidades radiais, 281 milhões de fontes variáveis e 33 milhões de entradas de estrelas com companheiras." Ficou: "o que muda com as séries temporais, liberadas pela primeira vez para todas as fontes, e os números do pacote: 250 milhões…". Motivo: os dois-pontos apresentavam esses números como se fossem as séries temporais.
6. kit.json, seo.meta_descricao. Estava: "as séries temporais de todas elas". Ficou: "as séries temporais de todas as fontes". Motivo: "elas" podia remeter às velocidades radiais; as séries saem para todas as 2,8 bilhões de fontes (p. 3).
7. Metadados: estimativa_palavras de editorial.json passou de 6.777 para 6.791, e seo.contagem_palavras de kit.json, de 815 para 819, os números do validador; seo.contagem_paragrafos continua 18.

Mantido de propósito: a linha da revista "O estudo foi aceito para publicação na revista Astronomy & Astrophysics e está disponível no arXiv.", e não "O artigo…", como pedia a ficha (pendência 11).

Coerência dos metadados: tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas; veiculo_curto ("Astronomy & Astrophysics (aceito) · arXiv") e licenca_curta ("CC BY 4.0 (versão do arXiv)") presentes e publicáveis; os 17 créditos com autoria, ano, revista com o estágio e licença; nenhuma legenda ou texto alternativo cita figura pelo número do artigo; nenhum caminho de máquina nem anotação de trabalho nos arquivos da pasta (textos e metadados das 17 imagens conferidos).

### Alterado por último sem nova conferência

As correções desta rodada (§2, §6, §17 e §32 da matéria; parágrafos 4, 5, 8 e 16 da postagem; dois textos do kit; as duas contagens) foram feitas e conferidas contra o PDF pelo próprio auditor e não passaram por outra leitura.

Estado final: reportagem com 6.791 palavras, 50 parágrafos e 17 figuras; postagem com 819 palavras e 18 parágrafos no corpo, e 844 palavras contando intertítulo (6), linha da revista (16) e "Saiba mais" (3); validadores fonte, figuras, materia, editorial, kit e post: APROVADO, com 0 erro e 0 aviso em cada um.
