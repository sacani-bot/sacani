# VERIFICAÇÃO — matéria 02 (fulerenos C₆₀ em Órion e a formação a partir de PAH) · edição de 13 de dezembro de 2026

Checagem adversarial feita em 13 de dezembro de 2026, contra o PDF de 15 páginas do artigo de Arun, Manoj, Shridharan, Prasoon, Megeath e outros 24 autores (arXiv:2612.16267v1, "Draft version December 11, 2026", com as Figuras 1 a 5, A1, B1 e B2 e as Tabelas B1 e B2), contra a página do artigo no arXiv (campos Comments, Subjects, histórico de envio e licença), contra a republicação do Astrobiology.com de 13 de dezembro, contra o dossiê da matéria e contra a ficha de apuração da edição. "p. N" é a página N do PDF do arXiv v1; "§N" é o N-ésimo parágrafo de texto da matéria já corrigida, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 330 afirmações conferidas. Entram aí números, unidades, incertezas, datas, nomes, instituições, instrumentos, filtros, programas, atribuições, relações de causa e efeito e os 21 trechos entre aspas, todos traduções fiéis de frases do artigo, sem condição suprimida.
- figuras.json: 8 legendas comparadas com a legenda original e com a imagem, 8 textos alternativos e 8 marcadores conferidos. São cerca de 110 afirmações, contando créditos, páginas e rótulos originais.
- editorial.json e fonte.json: cerca de 85 afirmações. Entram título, linha fina, chamada para redes, 30 etiquetas, 29 autores, 22 instituições, DOI, identificador do arXiv, licença, número de páginas (15, conferido no PDF), de figuras (8) e de tabelas (2).
- Total aproximado: 525 afirmações.
- Saldo:
  - 18 erros ou imprecisões corrigidos: 12 no texto e 6 em legendas;
  - 7 suavizações;
  - 7 acréscimos de completude;
  - 1 contexto externo acrescentado (largura efetiva da molécula de C₆₀), que corrige uma conta;
  - 1 correção de metadados;
  - 2 divisões de parágrafo: o antigo parágrafo de Órion e suas estrelas virou §13 e §14 (passaria de 160 palavras), e o antigo parágrafo dos dados da Barra virou §39 e §40.
- Validadores, depois das correções:
  - `validar.py materia`: APROVADO (5.659 palavras, 45 parágrafos, 8 figuras no texto, nenhum erro ou aviso). O maior parágrafo é o §37, com 159 palavras.
  - `validar.py editorial`: APROVADO.
  - `validar.py figuras`: APROVADO (8 figuras).
  - `validar.py fonte`: APROVADO.
- A estimativa de palavras de editorial.json foi regravada com o número do validador (5.659).

## 2. Correções (como estava → como ficou)

Erros e imprecisões

1. §1.
   - Estava: "Quarenta e um anos depois, o telescópio espacial James Webb registrou o brilho infravermelho dessa molécula".
   - Ficou: "Quarenta e um anos depois, um estudo com dados do telescópio espacial James Webb relata o brilho infravermelho dessa molécula".
   - Motivo: os 41 anos (1985 → 2026) levam ao ano do relato, não ao das observações. Os dados são do HEFE, programa do Ciclo 3 do Webb, e do programa GO 1741, e foram reduzidos com a versão 2025.1 do processamento; o artigo não dá as datas das observações (p. 1, p. 3).
2. §2.
   - Estava: "para procurar a assinatura do C₆₀ em 14 regiões do Filamento em Forma de Integral. É uma longa faixa de gás denso ao norte do Trapézio".
   - Ficou: "para procurar a assinatura do C₆₀ em 14 regiões do Filamento em Forma de Integral e arredores. É uma longa faixa de gás denso, e o trecho estudado fica ao norte do Trapézio".
   - Motivo: a amostra tem 13 campos do filamento (OMC-2/3) "and the nearby source d132–183", e o artigo fala de "parts of the integral-shaped filament of Orion north of the Trapezium". Não diz que o filamento inteiro fica ao norte do Trapézio (p. 1, p. 3).
3. §6.
   - Estava: "a gaiola mede cerca de 0,7 nanômetro, e seriam necessárias cerca de 1,4 milhão delas, enfileiradas, para cobrir um milímetro".
   - Ficou: "a gaiola mede cerca de 0,7 nanômetro; com a nuvem de elétrons em volta, cada molécula ocupa cerca de 1 nanômetro, e seriam necessárias cerca de 1 milhão delas, encostadas em fila, para cobrir um milímetro".
   - Motivo: 0,7 nanômetro é a distância entre núcleos de carbono opostos, não a largura de uma molécula encostada na outra. Num cristal de C₆₀, os centros de duas vizinhas ficam a cerca de 1,00 nanômetro (contexto externo, seção 3; conta na seção 5). Não está na fonte.
4. §14.
   - Estava: "NU Ori e 42 Orionis acendem as nebulosas M 43 e NGC 1977, cercadas de bolhas que limitam o alcance de sua radiação".
   - Ficou: "NU Ori e 42 Orionis ionizam as próprias nebulosas, M 43 e NGC 1977, bolhas cujas cascas absorvem boa parte de seu ultravioleta e limitam o alcance dessa radiação".
   - Motivo: o artigo diz que as duas estrelas excitam as próprias regiões H II e "drive bounded bubbles whose shells reprocess a substantial fraction of their FUV output". As nebulosas são as bolhas; não estão cercadas por elas (p. 2).
5. §21.
   - Estava: "O disco d132–183 tem o sinal mais forte".
   - Ficou: "O campo de d132–183 tem o sinal mais forte".
   - Motivo: o C₆₀ medido ali está no gás nebular iluminado de fora, não no disco protoplanetário (resumo, p. 1–2; Figura A1, p. 10). O próprio texto diz isso no §43.
6. §27.
   - Estava: "O disco emite cerca de sete vezes mais C₆₀ que HOPS 60, pelas contas da reportagem."
   - Ficou: "No campo de d132–183, o brilho do C₆₀ é cerca de sete vezes o de HOPS 60 e HOPS 108, pelas contas da reportagem."
   - Motivo: a Tabela B2 dá o brilho superficial da banda de 18,9 µm numa abertura fora da fonte, não a emissão do disco nem a quantidade de moléculas. A razão 14,3/2,0 vale para HOPS 60 e para HOPS 108, que têm o mesmo valor (Tabela B2, p. 12).
7. §28.
   - Estava: "Entre d132–183 e os oito campos do trecho norte, todos sem C₆₀".
   - Ficou: "Entre d132–183 e os oito campos mais distantes, todos sem C₆₀".
   - Motivo: HOPS 394, também do trecho norte e sem C₆₀, ficou fora da conta. Os oito da conta são HOPS 75, 78, 87, 88, 91, 383, 95 e 96, os últimos da Tabela B2, ordenada por distância (p. 12).
8. §33.
   - Estava: "Os campos com C₆₀ e HOPS 394 combinam razão 11,0/11,2 alta e razão 7,7/8,6 baixa, ou seja, PAH maiores e mais ionizados, enquanto nos outros oito campos [...]".
   - Ficou: "Os campos com C₆₀ combinam razão 11,0/11,2 alta e razão 7,7/8,6 baixa, ou seja, PAH maiores e mais ionizados. HOPS 394 tem a razão 11,0/11,2 alta, mas a 7,7/8,6 logo acima da faixa dos campos com C₆₀, e nos outros oito campos [...]".
   - Motivo: a razão 7,7/8,6 de HOPS 394 é 362/87 = 4,2. O artigo diz que os campos com C₆₀ ficam em 3,0–4,0 e os demais têm "systematically higher values that rise from ≃ 4.2" (p. 6; Tabela B2, p. 12). A frase da seção 4.1 que junta HOPS 394 aos campos com C₆₀ só vale para a razão 11,0/11,2 (p. 7).
9. §37.
   - Estava: "No levantamento de 126 estrelas Herbig Ae/Be feito por Arun e colegas com o Spitzer em 2023".
   - Ficou: "No levantamento de 126 estrelas Herbig Ae/Be publicado por Arun e colegas em 2023, com dados do Spitzer".
   - Motivo: o Spitzer deixou de operar em janeiro de 2020 (o próprio §7 diz isso). 2023 é o ano da publicação (Arun et al. 2023, MNRAS 523, 1601; p. 7 e referências, p. 11).
10. §26.
    - Estava: "costuradas num espectro único com pequenos ajustes medidos onde elas se sobrepõem".
    - Ficou: "costuradas num espectro único com deslocamentos aditivos medidos onde elas se sobrepõem".
    - Motivo: o artigo fala em "cumulative additive offsets" e não diz que são pequenos (p. 5).
11. §38.
    - Estava: "de 20 a 350 vezes o que chega aos campos com C₆₀".
    - Ficou: "de cerca de 20 a cerca de 350 vezes o que chega aos campos com C₆₀".
    - Motivo: as contas dão 22 e 355 (seção 5; p. 7).
12. §38.
    - Estava: "no Véu de Órion, gás em primeiro plano logo abaixo da Barra".
    - Ficou: "no Véu de Órion, gás em primeiro plano, numa região ao sul da Barra".
    - Motivo: o artigo diz "'Veil' south of θ1 Ori C and Orion Bar" (p. 2) e "'Veil' region below the Orion Bar" (p. 7). O "logo" não está na fonte.
13. Legenda da fig04 (Figura 4).
    - Estava: "as razões entre bandas 11,0/11,2 (ligada à carga elétrica dos PAH), 17,4/16,4, 7,7/8,6 e 3,3/11,2 (ligadas ao tamanho)".
    - Ficou: "as razões entre bandas 11,0/11,2 (ligada à carga elétrica dos PAH), 17,4/16,4 (ligada à ionização dos PAH grandes, mas misturada ao C₆₀), 7,7/8,6 e 3,3/11,2 (ligadas ao tamanho)".
    - Motivo: "The 17.4/16.4 PAH band ratio traces the ionization of these large PAHs"; os indicadores de tamanho são só 3,3/11,2 e 7,7/8,6 (p. 5–6).
14. Legenda da fig05 (Figura 5).
    - Estava: "com 7,7/8,6 entre 3 e 4 e ionização mais alta que a dos campos sem a molécula (círculos vermelhos)".
    - Ficou: "com 7,7/8,6 entre 3 e 4 e razão 11,0/11,2 mais alta que a dos campos sem a molécula (círculos vermelhos), com exceção de HOPS 394, o círculo vermelho logo à direita da faixa; os círculos claros com seta são limites superiores".
    - Motivo: HOPS 394 tem 11,0/11,2 = 0,111, dentro da faixa dos campos com C₆₀ (0,107 a 0,159), e aparece no gráfico como círculo vermelho cheio logo à direita da faixa sombreada (p. 5 e 7; Tabela B2, p. 12; Figura 5, p. 8).
15. Legenda da fig06 (Figura A1).
    - Estava: "O círculo branco marca a abertura de 0,8 segundo de arco, centrada na cruz".
    - Ficou: "Cada painel tem escala de cor própria. O círculo branco marca a abertura de 0,8 segundo de arco de raio, centrada na cruz".
    - Motivo: 0,8″ é o raio da abertura (p. 5; p. 10–11). As escalas mudam de painel para painel, de cerca de 3,7–5,4 (×10⁻¹⁶) em d132–183 a cerca de 0,2–1,7 em HOPS 73, e sem esse aviso as cores enganam (Figura A1, p. 10).
16. Legendas da fig07 (Figura B1) e da fig08 (Figura B2).
    - Estava: "aplicado ao disco d132–183" e "(o disco d132–183, embaixo)".
    - Ficou: "aplicado ao campo de d132–183" e "(o campo de d132–183, embaixo)".
    - Motivo: o mesmo do item 5; os espectros vêm da abertura no gás em volta (Tabela B2, "off-source", p. 12).
17. Legenda da fig08 (Figura B2).
    - Estava: "O pico de 18,9 micrômetros só se destaca nos campos de baixo".
    - Ficou: "O pico de 18,9 micrômetros só se destaca em campos da parte de baixo, os mais próximos da estrela".
    - Motivo: HOPS 394, o quinto de baixo para cima, não tem a banda (p. 4; Figura B2, p. 13).
18. Legenda da fig01 (Figura 1).
    - Estava: "as cores vão do roxo escuro, onde há pouca emissão, ao amarelo".
    - Ficou: "as cores vão do preto e do roxo, onde há pouca emissão, ao amarelo-claro".
    - Motivo: a barra de cores começa no preto (0 MJy/sr) e termina em amarelo-claro, perto de 14 MJy/sr (Figura 1, p. 3).

Suavização

19. §1.
    - Estava: "o lugar onde deveria brilhar com força e continua apagada".
    - Ficou: "o lugar onde se esperaria que brilhasse com força e onde ela não foi detectada".
    - Motivo: o "deveria" só vale na hipótese de uma população herdada da nuvem (p. 8), e os autores não descartam que franjas e contínuo contribuam para a não detecção (p. 8).
20. §3.
    - Estava: "A peça mais forte do argumento é uma ausência. [...] o C₆₀ não aparece."
    - Ficou: "Uma peça central do argumento é uma ausência. [...] o C₆₀ não foi detectado."
    - Motivo: o artigo não hierarquiza as evidências, e "non detection" é o termo da fonte (p. 1–2, p. 8).
21. §32.
    - Estava: "as medidas desenham um quadro nítido".
    - Ficou: "as medidas desenham uma tendência".
    - Motivo: há dispersão. HOPS 73, a cerca de 1,9 parsec, tem C₆₀ mais forte (3,4) que HOPS 60 e HOPS 108 (2,0), mais próximos da estrela (Figura 4, p. 6; Tabela B2, p. 12).
22. §37.
    - Estava: "estrelas de tipo O e Wolf-Rayet, de grande massa e já sem o envelope de hidrogênio".
    - Ficou: "estrelas de tipo O e Wolf-Rayet, de grande massa e que já perderam boa parte do envelope de hidrogênio".
    - Motivo: contexto externo absoluto demais; há estrelas Wolf-Rayet que ainda mostram hidrogênio.
23. §39.
    - Estava: "Elas e o contínuo mais íngreme da Barra em 19 micrômetros reduzem a detectabilidade".
    - Ficou: "[...] podem reduzir a detectabilidade".
    - Motivo: "Both fringing and rising continuum can reduce the detectability" (p. 8).
24. §40.
    - Estava: "Com a proporção média desses campos, a banda chegaria a 3,7% a 5,9% do contínuo".
    - Ficou: "Com a proporção média desses campos, pelas contas dos autores, a banda chegaria a 3,7% a 5,9% do contínuo".
    - Motivo: a faixa depende da média de 0,47 que o artigo atribui aos cinco campos com C₆₀ e que não se reproduz com a Tabela B2 (pendência 3; p. 8).
25. §45.
    - Estava: "desenham, ainda assim, o mapa de uma oficina local".
    - Ficou: "desenham, ainda assim, o que parece ser o mapa de uma oficina local".
    - Motivo: a formação local é "consistent with" os dados, não demonstrada (p. 8–9).

Completude

26. §14: acrescentado que NU Ori "pode contribuir para o ultravioleta que chega ali" (legenda da Figura 1, p. 3) e que θ¹ Ori A, B e D contribuem "para o ultravioleta total" (p. 2).
27. §20: acrescentado que o JAFA foi "aplicado aos cubos do canal 4 curto do MIRI" (Apêndice A, p. 9).
28. §37: acrescentada a terceira exceção citada pelos autores, "e o novo resultado a encontra ao norte de θ¹ Ori C, uma estrela O7V" (p. 7).
29. §40: acrescentado que as razões de 0,19 a 0,30 valem "na zona atômica e na frente de dissociação" da Barra (p. 8).
30. §44: acrescentado o identificador das observações no MAST, doi:10.17909/jzr1-s322 (p. 9).
31. §44: acrescentada a declaração dos autores sobre o uso do Claude, da Anthropic, na revisão da linguagem e do ChatGPT, da OpenAI, no desenvolvimento do JAFA, com a responsabilidade exclusiva deles pelo conteúdo científico (p. 9).
32. Divisões de parágrafo: §13 e §14 (antes um parágrafo de 167 palavras, depois dos acréscimos); §39 e §40 (antes um parágrafo de 161 palavras).

Contexto externo acrescentado

33. §6: "com a nuvem de elétrons em volta, cada molécula ocupa cerca de 1 nanômetro". Ver item 3 e a seção 3.

Metadados

34. editorial.json: "estimativa_palavras" passou de 5.494 para 5.659, o número do validador.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado; conferido pela redação):

- §1 e §45: o experimento de 1985 na Universidade Rice, no Texas, com laser sobre um disco de grafite e jato de hélio; Kroto, Curl e Smalley tentavam reproduzir a química do carbono de estrelas gigantes ricas em carbono. A fonte cita só Kroto et al. (1985).
- §1: 720 unidades de massa atômica (conta na seção 5).
- §6: Nobel de Química de 1996; o nome em homenagem a Richard Buckminster Fuller, das cúpulas geodésicas; o apelido *buckyball*; o poliedro de 12 pentágonos e 20 hexágonos, como a bola de futebol de 32 gomos; diâmetro de cerca de 0,7 nanômetro entre núcleos de carbono opostos.
- §6: largura efetiva de cerca de 1 nanômetro (distância entre centros de moléculas vizinhas num cristal de C₆₀, 10,02 ångströms, com parâmetro de rede de cerca de 14,17–14,20 ångströms). Confirmado por busca na web, com resultados que trazem esses valores de difração de raios X; a conta é da reportagem.
- §2: Webb lançado em dezembro de 2021 (a parceria NASA, ESA e CSA está nos agradecimentos, p. 9).
- §7: Spitzer, da NASA, em operação de 2003 a janeiro de 2020; NGC 7023 é a Nebulosa da Íris; definição de nebulosa planetária.
- §8: definições de estrela Herbig Ae/Be e de variável luminosa azul.
- §9: PAH na fuligem, na fumaça de escapamento e em alimentos queimados; o mecanismo de emissão infravermelha depois da absorção de um fóton ultravioleta.
- §11: com 12 pentágonos uma rede de hexágonos se fecha (relação de Euler); a curvatura da folha sem hidrogênios; os prenomes Olivier (Berné) e, no §42, Javier (Goicoechea).
- §12: faixa de 91 a 207 nanômetros (conta na seção 5); ultravioleta que queima a pele é menos energético; 13,6 eV ionizam o hidrogênio; definição de região de fotodissociação; G₀ em unidades do campo estimado por Harm Habing em 1968.
- §13: 1 parsec = 3,26 anos-luz; significado de O7V.
- §15: o filamento fica na nuvem Órion A e lembra o sinal ∫; definição de protoestrela de Classe 0; HOPS é o Herschel Orion Protostar Survey, feito com o telescópio espacial Herschel, da ESA. HOPS confirmado por busca na web (catálogo do IRSA, Furlan et al. 2016).
- §17 a §19: filtro F360M centrado em cerca de 3,6 micrômetros; o que é espectroscopia de campo integral e cubo de dados; franjas como artefato de interferência nos detectores.
- §27: 1 erg = 10⁻⁷ joule.
- §28: as bandas de 6,2 e 7,7 µm vêm sobretudo do estiramento carbono–carbono, e as de 11,2 e 12,7 µm, de vibrações de hidrogênio para fora do plano.
- §29: três desvios padrão como critério usual de detecção.
- §35: SPHEREx, observatório da NASA lançado em março de 2025 (11 de março) para espectroscopia do céu inteiro no infravermelho próximo (0,75 a 5,0 micrômetros). Confirmado por busca na web (kit de imprensa do JPL e artigo da missão). A linha Brackett alfa traça gás ionizado.
- §37: definição de estrela Wolf-Rayet.
- §38 e §39: a Barra de Órion vista de perfil; o PDRs4All é o programa do Webb dedicado à Barra.
- §44: a região de Huygens é a parte mais brilhante da Nebulosa de Órion, em volta do Trapézio.
- §21: distância média Sol–Netuno de cerca de 30 unidades astronômicas.
- §43: PAH e fulerenos guardam parte do carbono interestelar; o material das nuvens moleculares forma discos e planetas.
- §45: Órion alto no céu nas noites de verão do Brasil; a Nebulosa de Órion fica na espada do caçador.

Confiança média (plausível e coerente, mas formulação da reportagem):

- §1: "passou a dominar os registros do espectrômetro de massa" (em certas condições de aglomeração, o pico de 720 dominava o espectro, segundo o relato clássico de 1985).
- §18: "milhares de cores separadas" (o MIRI/MRS tem milhares de canais espectrais; a ordem de grandeza é da reportagem).
- §45: "outra receita, mais lenta" (inferência da reportagem: o processo natural é muito mais lento que o pulso de laser; a fonte não dá escala de tempo).

## 4. Pendências para o editor humano

1. Estágio de publicação inconsistente na fonte: o campo Comments do arXiv diz "accepted for publication in Astrophysical Journal Letters"; o PDF diz "Submitted to ApJL" e "Draft version December 11, 2026", um dia depois do envio (10 de dezembro). A matéria (§5) diz "aceito, segundo o registro do arXiv" e registra a marca de submetido. Não há DOI de periódico. Pode mudar: conferir antes de republicar.
2. Licença e direitos das figuras: a versão do arXiv tem a licença padrão não exclusiva (sem Creative Commons). As 8 figuras (Figuras 1 a 5, A1, B1 e B2) entram inteiras, sem separar painéis, como reprodução para fins jornalísticos. Decisão do editor. A imagem de destaque do Astrobiology.com (ilustração, não da fonte) e a cópia da Figura 1 do post não foram usadas.
3. Inconsistência da fonte: a média de I₁₈,₉/I₁₆,₄ nos cinco campos com C₆₀, "0.47" no artigo (p. 8), não se reproduz com a Tabela B2: a média simples dá 0,34 e a razão das somas, 0,19 (seção 5). A faixa de 3,7% a 5,9% do contínuo depende desse 0,47; com 0,34, daria cerca de 2,7% a 4,4%. A matéria não cita o 0,47 e atribui a faixa aos autores ("pelas contas dos autores", §40).
4. Inconsistência da fonte: a seção 3.2 diz que seis campos (os cinco com C₆₀ e HOPS 394) mostram as bandas de 16,4 e 17,4 µm (p. 5); a seção 4.1 diz "the same five fields" (p. 7). A Tabela B2 tem as duas bandas em seis campos. A matéria usa seis (§30).
5. Inconsistência menor da fonte: o texto dá relação sinal-ruído de 4,6 a 20 para a banda de 18,9 µm (p. 5); as incertezas da Tabela B2, que incluem 5% de calibração, dão de 5,0 a 18,8. A matéria usa os números do texto (§23).
6. Inconsistência menor da fonte: o artigo diz que os campos do HEFE ficam "from 1 to 3 pc" de θ¹ Ori C (p. 3), mas HOPS 56 aparece dentro do arco de 1 parsec na Figura 1 e em cerca de 0,85 parsec na Figura 4 (leitura de gráfico). A matéria diz "de cerca de 1 a 3 parsecs" (§16).
7. Valores lidos em gráficos pela reportagem: no §21, picos dos mapas de HOPS 60, HOPS 73 e HOPS 108 "cerca de três vezes mais fracos" que o de d132–183 (escalas de cor da Figura A1, de cerca de 5,4 contra 1,7–1,9 ×10⁻¹⁶); na legenda da fig04, a faixa de distâncias "de cerca de 0,55 a 3 parsecs" (eixo da Figura 4; os 0,55 estão no texto, p. 7); na legenda da fig05, a posição de HOPS 394 "logo à direita da faixa".
8. Ponto que o artigo não discute: a introdução diz que o canal de cima para baixo opera com G₀ de 10³ a 10⁵ (p. 2), e os campos com C₆₀ têm G₀ de 2×10² a 10³ (p. 1, p. 7), com sobreposição só no extremo. A matéria dá os dois números (§12 e §32) sem comentar; não transformar isso em crítica atribuída aos autores.
9. Inferências da redação: a ponte com a astrobiologia (§43; o artigo não trata de vida); a descrição do mapa da Figura 1, com o brilho que "se apaga aos poucos rumo ao norte" (§17); "receita mais lenta" e "oficina local" no fechamento (§45).
10. Declaração de uso de IA pelos autores (§44): incluída porque está na fonte (p. 9) e diz respeito ao programa que fez os mapas. O editor pode cortá-la sem prejuízo do restante.
11. fonte.json traz os 29 autores, e a ficha pedia os cinco primeiros com "e outros". Mantido por ser completo e conferido contra o PDF; o validador aprova.
12. Contexto confirmado só por resumo de busca na web: a distância entre centros de C₆₀ vizinhos num cristal (§6), a data de lançamento e a faixa espectral do SPHEREx (§35) e o significado da sigla HOPS (§15).
13. Endereços: nesta etapa não houve acesso recusado; a checagem usou as cópias já baixadas do PDF, da página do arXiv e do post. Nenhuma versão de periódico foi consultada: o registro do arXiv não traz DOI da revista.
14. Versão conferida: arXiv:2612.16267v1, enviada em 10 de dezembro de 2026. Se sair v2 ou a versão da revista, os números da Tabela B2, a média de 0,47 e o estágio de publicação devem ser conferidos de novo.
15. Numeração e contexto depois da checagem: os §N desta seção e das seções 1 a 6 são os da versão checada (45 parágrafos). Na versão final (46 parágrafos), a numeração é a mesma até o §22; do antigo §23 em diante, some 1 (o §30 citado no item 4 é o §31 final; o §23 do item 5 é o §24; o §32 do item 8 é o §33; os §43, §44 e §45 dos itens 9 e 10 são os §44, §45 e §46). A revisão de texto acrescentou definições curtas (elétron-volt, nebulosa de reflexão, unidade de Habing, nuvens moleculares OMC-2/3, tipo B inicial, segundo de arco, unidade astronômica, esferorradiano, limite superior, desvio padrão, extinção, zona atômica, frente de dissociação, frente de ionização) e a auditoria corrigiu a sigla MRS. É contexto consolidado, conferido pela auditoria sem nova busca na web (seção 7).

## 5. Contas refeitas

- Distância de Órion: 390 pc × 3,2616 anos-luz/pc = 1.272 anos-luz → "cerca de 1.270 anos-luz" (§1, §13).
- Faixa do HEFE: 1 pc × 3,26 = 3,26 → 3,3 anos-luz; 3 pc × 3,26 = 9,78 → 9,8 anos-luz (§16).
- Campos com C₆₀: 0,55 pc × 3,26 = 1,79 → 1,8 ano-luz; 1,9 pc × 3,26 = 6,20 → 6,2 anos-luz (§32).
- Barra: 0,24 pc × 3,26 = 0,78 → "perto de 0,8 ano-luz" (§38).
- NU Ori: 0,37 pc × 3,26 = 1,21 → "cerca de 1,2 ano-luz" (§14).
- Ultravioleta distante: λ (nm) = 1.239,84 / E (eV). 6 eV → 206,6 nm; 13,6 eV → 91,2 nm → "entre cerca de 91 e 207 nanômetros" (§12).
- Massa do C₆₀: 60 × 12 = 720 unidades de massa atômica (com a massa atômica média do carbono, 60 × 12,011 = 720,7) (§1).
- Anos: 2026 − 1985 = 41 ("Quarenta e um anos depois", §1); 2010 − 1985 = 25 ("mais de duas décadas", §7).
- Poliedro do C₆₀: 12 pentágonos × 5 + 20 hexágonos × 6 = 180 lados = 2 × 90 arestas; 180 / 3 = 60 vértices; 60 − 90 + 32 = 2 (Euler) (§6).
- Fila de moléculas: conta antiga, 1 mm / 0,71 nm = 1,41 milhão; conta nova, 1 mm / 1,00 nm = 1,0 milhão (§6).
- Abertura: 0,8″ × 390 pc = 312 unidades astronômicas de raio (1″ a 1 pc corresponde a 1 ua); 312 / 30,07 = 10,4 → "dez vezes a distância média entre o Sol e Netuno" (§21).
- Sinal-ruído: 4,6 a 20 → "quase cinco a vinte vezes a flutuação" (§23). Pela Tabela B2: 14,3/1,3 = 11,0; 7,5/0,4 = 18,8; 2,0/0,3 = 6,7; 2,0/0,4 = 5,0; 3,4/0,5 = 6,8.
- Erg: 1 erg = 10⁻⁷ J = "um décimo de milionésimo de joule" (§27).
- Brilho do C₆₀: 14,3 / 2,0 = 7,15 → "cerca de sete vezes o de HOPS 60 e HOPS 108" (§27).
- Brilho total dos PAH (soma das bandas de 3,3; 6,2; 7,7; 8,6; 11,0; 11,2; 12,7 e 16,4 µm, em 10⁻⁵ erg cm⁻² s⁻¹ sr⁻¹; bandas não detectadas contadas como zero e limites superiores não somados): d132–183 = 11.900. HOPS 75 = 156,2 (razão 76); HOPS 78 = 117,8 (101); HOPS 87 = 76,4 (156); HOPS 88 = 55,0 (216); HOPS 91 = 97,2 (122); HOPS 383 = 43,1 (276); HOPS 95 = 176,1 (68); HOPS 96 = 95,4 (125) → "de cerca de 70 a cerca de 280 vezes" (§28).
- Razão 11,0/11,2: d132–183 0,107; HOPS 56 0,159; HOPS 60 0,117; HOPS 108 0,128; HOPS 394 0,111; HOPS 73 0,120 → "entre 0,1 e 0,16" (§29).
- Razão 7,7/8,6: d132–183 3,03; HOPS 56 3,13; HOPS 60 3,15; HOPS 108 3,52; HOPS 73 4,00 → "entre 3,0 e 4,0"; HOPS 394 = 4,16 (≃ 4,2); demais de 4,86 (HOPS 91) a 24,3 (HOPS 96) → "de cerca de 4,2 até cerca de 24" (§31, §33).
- Razão 17,4/16,4: 0,53; 0,25; 0,27; 0,38; 0,52 (HOPS 394); 0,51, sem tendência com a distância, como diz o artigo (§30).
- G₀ da Barra contra campos com C₆₀: 2,2×10⁴ / 10³ = 22; 7,1×10⁴ / (2×10²) = 355 → "de cerca de 20 a cerca de 350 vezes" (§38).
- G₀ dos campos do HEFE contra o de NGC 7023 onde há C₆₀⁺: 10⁴ / 10³ = 10; 10⁴ / (2×10²) = 50 → "de 10 a 50 vezes menor", como no artigo (§36).
- Média de I₁₈,₉/I₁₆,₄ nos campos com C₆₀: 14,3/99 = 0,144; 7,5/20,9 = 0,359; 2,0/20,8 = 0,096; 2,0/7,9 = 0,253; 3,4/4,1 = 0,829; média simples 0,336; razão das somas 29,2/152,7 = 0,191. O artigo diz 0,47 (pendência 3).
- Escala da Barra: 2,4% × 0,47/0,30 = 3,8%; 2,5% × 0,47/0,19 = 6,2%, perto dos 3,7%–5,9% do artigo; com 0,336, daria 2,7% e 4,4%.
- Picos dos mapas (leitura): 5,4/1,85 = 2,9 (HOPS 60); 5,4/1,75 = 3,1 (HOPS 73); 5,4/1,9 = 2,8 (HOPS 108) → "cerca de três vezes mais fracos" (§21).
- Amostra: 13 + 1 = 14 regiões; 14 − 5 = 9 sem C₆₀; 9 − 1 (HOPS 394) = 8 sem a banda de 11,0 µm; autores: 5 + 24 = 29.

## 6. Figuras

- fig01 (Figura 1, p. 3), mapa NIRCam/F360M. A legenda confere com a original e com a imagem: quatro triângulos verdes (HOPS 56, 60, 108 e 73), nove círculos vermelhos, arcos de 1 a 3 pc, seta para θ¹ Ori C, norte à direita, d132–183 fora do mapa. Corrigida a descrição da escala de cores (item 18). Marcador depois do §16, que apresenta os 13 campos e d132–183, e antes do §17, que descreve o mapa: posição correta.
- fig02 (Figura 2, p. 4), espectros MIRI dos cinco campos com C₆₀. Legenda correta: normalização pelo pico de 11,2 µm, cinco cores (cinza, azul, laranja, vermelho e verde, conferidas na legenda do gráfico), faixas vermelhas nas quatro bandas do C₆₀, 8,5 µm encoberta, painel da direita em outra escala. Marcador depois do §22 (as quatro "notas") e antes do §23 (8,5 encoberta, 18,9 isolada): correto.
- fig03 (Figura 3, p. 4), detalhe de 6,8 a 9,2 µm. Legenda correta: normalização em 7,7 µm, referência da Barra tracejada (cinza-escuro na imagem, "black" na legenda original), NGC 7023 do Spitzer em azul-escuro, excesso em 7,0 µm ausente na Barra. Marcador depois do §25, que trata da banda de 7,0 µm: correto.
- fig04 (Figura 4, p. 6), seis painéis contra a distância projetada. Corrigida a classificação da razão 17,4/16,4 (item 13). O resto confere: eixo horizontal logarítmico, de cerca de 0,55 a 3 pc; limites superiores claros com seta; razões 7,7/8,6 mais baixas nos campos com C₆₀. Marcador depois do §32 (tendências com a distância): correto.
- fig05 (Figura 5, p. 8), diagnóstico de carga e tamanho. Corrigida a frase sobre a ionização (item 14). Painel direito: grade de 6 eV de Maragkoudakis et al. (2020), curvas de neutro a cátion, estrela amarela para NGC 7023, seta "increasing PAH size". Confere. Marcador depois do §34 (grade) e do §33 (razões diretas): correto.
- fig06 (Figura A1, p. 10), mapas de 18,9 µm de d132–183, HOPS 56, HOPS 60, HOPS 73 e HOPS 108. Corrigidos o raio da abertura e o aviso de escalas próprias (item 15). Confere: quadrados brancos mascarados em quatro painéis, nenhum em d132–183. Marcador depois do §20 (construção dos mapas) e antes do §21 (leitura dos mapas): correto.
- fig07 (Figura B1, p. 12), subtração do contínuo em d132–183. Corrigido "disco" para "campo" (item 16). Confere: NIRSpec à esquerda; MIRI de 5 a 20 µm à direita, em escala logarítmica no painel de cima; linha de base azul; contínuo e pontos de ancoragem em vermelho; intervalos de integração azuis (PAH) e vermelhos (C₆₀). Marcador depois do §26 (método do contínuo): correto.
- fig08 (Figura B2, p. 13), os 14 espectros empilhados. Corrigidos "disco" (item 16) e o alcance do pico de 18,9 µm (item 17). Confere: ordem de baixo para cima igual à da Tabela B2 (d132–183, HOPS 56, 60, 108, 394, 73, 75, 78, 87, 88, 91, 383, 95, 96); três janelas; a de 16 a 20 µm ampliada dez vezes. Marcador depois do §31 (a banda de 8,6 µm enfraquece com a distância nos espectros empilhados): correto.
- Créditos das 8 figuras: "Crédito: Arun et al. (2026), The Astrophysical Journal Letters (aceito), arXiv:2612.16267 · reprodução para fins jornalísticos", como manda a ficha. Páginas e rótulos originais conferidos no PDF. Nenhuma legenda cita outra figura pelo número do artigo. As tabelas não entram como imagem.

## 7. Rodadas finais

Auditoria final feita em 13 de dezembro de 2026, depois da revisão de texto, contra o PDF do arXiv v1, a página do artigo no arXiv e a republicação do Astrobiology.com.

Numeração e contagens

- Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem: 5.659 palavras e 45 parágrafos.
- A revisão de texto levou a matéria a 6.021 palavras e 46 parágrafos; a auditoria, a 6.024 palavras e 46 parágrafos.
- Correspondência: até o §22 a numeração não muda. O antigo §22 virou os §22 e §23 finais: a frase "Com os espectros extraídos, era hora de ouvir as notas do C₆₀" passou a abrir um parágrafo próprio, que recebeu também as duas primeiras frases do antigo §23. Do antigo §23 em diante, parágrafo final = antigo + 1. A frase "Para localizar a emissão" passou do fim do §19 para o começo do §20.
- Os oito marcadores de figura continuam junto dos mesmos trechos descritos na seção 6. Pela numeração final: fig01 depois do §16, fig06 depois do §20, fig02 depois do §23, fig03 depois do §26, fig07 depois do §27, fig08 depois do §32, fig04 depois do §33 e fig05 depois do §35.

O que a revisão de texto mudou e a conferência dessas frases

- A revisão reescreveu frases nos 45 parágrafos. A comparação parágrafo a parágrafo com a cópia guardada antes da revisão mostrou cinco tipos de mudança:
  - troca de verbo e de sujeito nas atribuições ("escrevem os pesquisadores", "resume o artigo", "descreve o texto", "afirma o estudo", "conclui a equipe");
  - variação nas aproximações ("umas", "perto de", "aproximadamente", "na casa de", "algo como", "em números redondos");
  - frases longas divididas e uma divisão de parágrafo;
  - o nome em inglês do filamento e a sigla JWST levados ao §2, e a explicação de O7V separada em frase própria no §13;
  - definições curtas acrescentadas (lista na pendência 15).
- Conferido contra a fonte todo trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza:
  - as 21 citações entre aspas estão idênticas às da versão checada;
  - nenhum número mudou de valor (só "sessenta" passou a "60");
  - nomes, datas, programas e instrumentos conferem com o PDF.
- Sete frases tinham mudado de sentido ou de grau de certeza e foram corrigidas (numeração final):
  1. §3.
     - Estava: "Os autores apresentam o resultado como um indício que se encaixa nessa rota."
     - Ficou: "Os autores apresentam o resultado como um indício compatível com essa rota."
     - Motivo: o termo dos autores é "consistent with" (p. 1–2, p. 8–9); volta à formulação checada.
  2. §4.
     - Estava: "O programa de observação que forneceu os dados é coordenado por S. Thomas Megeath".
     - Ficou: "O programa de observação que forneceu a maior parte dos dados é coordenado por S. Thomas Megeath".
     - Motivo: os dados de d132–183 vêm do programa GO 1741 (PI: A. Potapov), não do HEFE (p. 3).
  3. §14.
     - Estava: "bolhas cujas cascas absorvem boa parte da radiação dessas estrelas".
     - Ficou: "bolhas cujas cascas absorvem boa parte do ultravioleta dessas estrelas".
     - Motivo: o artigo fala da fração do ultravioleta distante ("FUV output"), não de toda a radiação (p. 2).
  4. §16.
     - Estava: "Visto de perfil, é um disco protoplanetário".
     - Ficou: "É um disco protoplanetário visto de perfil".
     - Motivo: a ordem nova dava a entender que o objeto só é um disco quando visto de perfil; o artigo diz "an edge-on protoplanetary disk" (p. 3).
  5. §18.
     - Estava: "no modo de espectroscopia de resolução média (MRS, de *Medium Resolution Spectroscopy*)".
     - Ficou: "com seu espectrômetro de resolução média (MRS, de *Medium Resolution Spectrometer*)".
     - Motivo: a revisão expandiu a sigla errado. MRS é o espectrômetro de resolução média do MIRI, descrito por Wells et al. (2015, PASP 127, 646), trabalho citado pelo artigo (p. 3). Contexto externo de confiança alta.
  6. §19.
     - Estava: "do pacote oficial do Webb, que corrige pixels defeituosos e franjas residuais".
     - Ficou: "do pacote oficial do Webb, com correção de pixels defeituosos e de franjas residuais".
     - Motivo: o artigo descreve as duas correções (pixels pelo algoritmo mingrad; franjas residuais) como passos aplicados pela equipe no processamento (p. 3), não como algo que o pacote padrão faz sozinho.
  7. §44.
     - Estava: "O disco d132–183 mostra que planetas nascem nesses ambientes".
     - Ficou: "O disco d132–183 lembra que planetas nascem nesses ambientes".
     - Motivo: grau de certeza. O artigo não trata de formação de planetas; volta à formulação checada.
- Também na auditoria:
  - Legenda da fig01.
    - Estava: "O quinto campo com C₆₀, o disco d132–183, está fora do mapa."
    - Ficou: "O quinto campo com C₆₀, o do disco d132–183, está fora do mapa."
    - Motivo: o mesmo dos itens 5 e 16 da seção 2; o C₆₀ está no gás em volta, não no disco.
  - editorial.json: "estimativa_palavras" passou de 6.021 para 6.024, o número do validador.
- As definições acrescentadas pela revisão foram conferidas com conhecimento consolidado, sem nova busca na web. Estão certas:
  - elétron-volt, nebulosa de reflexão, unidade de Habing, OMC-2/3 como nuvens moleculares 2 e 3 de Órion;
  - tipo B inicial como o mais quente do tipo B, segundo de arco como 1/3.600 de grau, unidade astronômica, esferorradiano;
  - limite superior, três desvios padrão, extinção, zona atômica, frente de dissociação como transição de hidrogênio atômico para molecular, frente de ionização.

Auditoria da postagem curta e do kit

- post-blog.md: conferidos contra a matéria e o PDF todos os números, nomes, datas e as duas citações:
  - números: 5 de 14 regiões; 60 átomos, 12 pentágonos e 20 hexágonos; 1985, 1996 e 2010; 29 autores; 13 protoestrelas e o 14º campo; 390 parsecs e 1.270 anos-luz; O7V; as quatro bandas; HOPS 56, 60, 73 e 108; 0,55 a 1,9 parsec e 1,8 a 6,2 anos-luz; G₀ de 200 a 1.000; 60 ou mais átomos; 50 a 200; 60 a 66; quase 0,8 ano-luz; 20 a 350 vezes;
  - citações: “as bandas do C₆₀ não são detectadas” traduz "yet the C60 bands are not detected" (p. 7); “nossos dados não estabelecem por que a Barra não tem C₆₀ detectável” traduz "Our data do not establish why the Bar has no detectable C60" (p. 8);
  - aspas curvas, linha da revista com o estágio pedido pela ficha e "Saiba mais" igual a url_principal de fonte.json.
- Duas correções na postagem:
  1. Parágrafo 4.
     - Estava: "e, até onde os autores sabem, o Webb nunca a tinha detectado."
     - Ficou: "e, até onde os autores sabem, nenhuma detecção pelo Webb tinha sido relatada."
     - Motivo: o artigo fala em ausência de relatos ("there have not been any reports of new C60 detection with JWST", p. 2), não em ausência de detecção.
  2. Parágrafo 15.
     - Estava: "O argumento central é uma ausência."
     - Ficou: "Outro argumento é uma ausência."
     - Motivo: o artigo não hierarquiza as evidências; é a mesma suavização do item 20 da seção 2.
- kit.json e editorial.json (título, linha fina, chamada para redes, título SEO, alternativos, linha fina e meta-descrição SEO, manchete e parágrafos do meta-texto, briefing): nenhuma promessa além da fonte.
  - Todos usam "indícios", "sugere", "pistas", "podem" ou "compatível" para a formação local, e o meta-texto diz que ela não é um flagrante.
  - O título SEO usa aspas simples retas na analogia, como o formato permite.
  - A palavra-chave "fulerenos" e as quatro secundárias aparecem na postagem.
  - As posições do briefing (antes dos parágrafos 1, 13 e 16) batem com os marcadores.
  - As cenas são concepções artísticas plausíveis.
- Metadados:
  - tags_blog e tags_maiusculas idênticas (30, em maiúsculas, sem repetição);
  - estimativa_palavras (6.024) e seo.contagem_palavras/contagem_paragrafos (815 e 18) iguais aos números do validador;
  - veiculo_curto ("ApJL (aceito) · arXiv") e licenca_curta presentes e publicáveis;
  - créditos das oito figuras com autor, ano, veículo, estágio e licença, no formato da ficha;
  - nenhuma legenda cita figura pelo número do artigo;
  - nenhum caminho de máquina nem anotação de trabalho nos arquivos da matéria (conferido também nos textos embutidos das imagens).

O que foi alterado por último e não passou por nova conferência

- Nada. As correções da auditoria foram conferidas contra o PDF no momento em que foram feitas. Depois delas rodaram os seis validadores e a conferência de fechamento da edição (total da postagem, contagens, tags, aspas, "Saiba mais", briefing, palavras-chave, créditos e caminhos de máquina), sem erro nem aviso para esta matéria.

Estado final: reportagem com 6.024 palavras, 46 parágrafos e 8 figuras; postagem com 815 palavras em 18 parágrafos no corpo e 844 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, sem erro nem aviso.

Revisão final da edição: (1) post-blog.md, parágrafo 3: “o desenho de uma bola de futebol. Cada uma ocupa perto de 1 nanômetro, e uma fila de 1 milhão delas cobriria um milímetro” → “como uma bola de futebol. Pelas contas da reportagem, uma fila de 1 milhão delas, com perto de 1 nanômetro cada, cobriria um milímetro”. A largura é contexto externo e a fila é conta da redação (seções 3 e 5), sem nada no PDF; a matéria já as atribui assim (§6). (2) post-blog.md, parágrafo 4: “ela rendeu” → “rendeu” e “numa nebulosa planetária” → “no gás expelido por uma estrela moribunda”, para explicar o termo técnico, como faz a matéria (o artigo cita a nebulosa planetária Tc 1, de Cami et al. 2010, p. 2). (3) post-blog.md, parágrafo 6: “programa do Webb dedicado ao nascimento de estrelas em filamentos, que observou 13 protoestrelas no Filamento” → “programa do Webb sobre estrelas nascentes em filamentos, que observou 13 protoestrelas, embriões de estrela, no Filamento”, para explicar “protoestrela” na primeira vez (prompt 03 e ficha; “13 Orion protostars”, p. 3). (4) post-blog.md, parágrafo 10: “e não das protoestrelas” → “e não do objeto central”, porque um dos cinco campos é o do disco d132–183, que não é protoestrela (“offset from the central target”, resumo, p. 2; “an edge-on protoplanetary disk”, p. 3; a abertura “on the protostar” vale só para as quatro HOPS, p. 4). (5) post-blog.md, parágrafo 15: “recebe de 20 a 350 vezes mais ultravioleta que esses campos” → “recebe ultravioleta mais intenso, com G₀ de 22 mil a 71 mil,”. A razão é conta da redação (seção 5) e aparecia sem atribuição numa frase creditada aos autores; o artigo dá só os G₀ (“stronger UV field (G0 ≃ 2.2–7.1 × 10⁴)”, p. 7). (6) post-blog.md, parágrafo 16: “não veio pronta da nuvem” → “não estava espalhada por igual”, porque os autores dizem que o C₆₀ não está distribuído de modo uniforme (“not uniformly distributed through the Orion cloud”, p. 8; “not a uniformly inherited population”, resumo, p. 2), e não que ele não venha da nuvem. (7) editorial.json, linha_fina, e kit.json, seo.linha_fina: “e falta na Barra de Órion” → “e não é detectada na Barra de Órion”, porque o artigo fala em não detecção e deixa aberta uma razão C₆₀/PAH só menor (“non detection”, resumo, p. 2; “The lower C60/PAH ratio in the Bar or its absence”, p. 8). A chamada do meta-texto (“o lugar onde elas faltam”) ficou como estava, porque a revisão recusou esse achado. (8) kit.json, seo.alternativos[1]: “Bolas de futebol de carbono em Órion podem vir de fuligem cósmica, aponta estudo” (80 caracteres) → “Bolas de futebol de carbono em Órion podem vir de 'fuligem', aponta estudo” (74), dentro dos 55 a 75 do título SEO (prompt 03; formatos.md, §9), com a analogia entre aspas simples retas. Das cinco versões propostas, é a mais próxima do original. (9) kit.json, cena 3 do briefing: estrela à esquerda, com a parede e as nuvens com C₆₀ do mesmo lado → estrela no centro, parede de gás perto dela à esquerda e nuvens com C₆₀ do lado oposto, mais longe. A Barra fica ao sul de θ¹ Ori C, a ∼0,24 pc, e os campos com C₆₀ ficam ao norte, a 0,55–1,9 pc (p. 2, 3 e 7). (10) figuras.json, legenda da fig03: “(linhas contínuas coloridas)” → “(linhas contínuas, uma preta e quatro coloridas)”, porque na imagem a curva de d132–183 é preta (legenda original: “solid lines”, p. 4). (11) kit.json: seo.contagem_palavras de 815 para 821, o número do validador; editorial.json e figuras.json regravados com recuo de 2 espaços e quebra de linha no fim (formatos.md, §1). Todos os achados confirmados foram aplicados; os que repetiam o mesmo problema (três sobre a razão da Barra, cinco sobre o título alternativo, dois sobre a linha fina) entraram uma vez só.

Estado final: reportagem com 6.024 palavras, 46 parágrafos e 8 figuras; postagem com 821 palavras em 18 parágrafos no corpo e 850 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, sem erro nem aviso.
