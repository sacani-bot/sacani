# VERIFICAÇÃO — matéria 05 (Gaia DR4: órbitas astrométricas e candidatos a exoplanetas) · edição de 7 de dezembro de 2026

Checagem feita em 8 de dezembro de 2026, afirmação por afirmação, contra o texto integral do artigo de Sahlmann et al., arXiv:2612.02820v1 (20 páginas, 19 figuras, tabelas 1, 2 e A.1 a A.3), as 19 figuras extraídas e o registro do arXiv; "p. N" é a página N do PDF da versão v1 do arXiv (a numeração "Article number, page N" impressa no rodapé). Os números de parágrafo (§) contam só os parágrafos de texto da matéria corrigida, sem os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 340 afirmações conferidas (números, unidades, incertezas, datas, nomes, instituições, atribuições, relações de causa e efeito e as 27 citações diretas do texto original). Todas as citações entre aspas correspondem a frases existentes no artigo e foram mantidas; uma citação foi acrescentada (item 21), e a matéria tem agora 28.
- figuras.json: 19 legendas, 19 textos alternativos e 19 créditos comparados com as legendas originais e com as imagens (cerca de 110 afirmações).
- editorial.json e fonte.json: cerca de 50 afirmações (título, linha fina, chamada, tags, autores, afiliações, estágio, identificadores, licença).
- Total: cerca de 500 afirmações.
- Saldo: 11 erros e imprecisões corrigidos, 2 suavizações, 12 acréscimos de completude (11 na matéria, 1 em legenda), 1 explicação de contexto externo acrescentada, 2 correções de metadados. Nenhum número central (150.830 soluções, 66 meses, 1.293 candidatos, 5.798.902 fontes, tabelas por tipo, limiares de função de massa, valores de Beta Pictoris c) estava errado.
- Um parágrafo (o antigo §41, sobre Beta Pictoris c) foi dividido em dois ao receber acréscimo; a matéria passou de 46 para 47 parágrafos e de 5.780 para 6.103 palavras. Nenhum parágrafo passa de 160 palavras.
- Validadores, depois das correções: `validar.py materia` APROVADO (6.103 palavras, 47 parágrafos, 19 figuras no texto, 0 erro, 0 aviso); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO (19 figuras); `validar.py fonte` APROVADO. estimativa_palavras regravada em editorial.json: 6103.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §31. Estava: "Esse cruzamento simples deixa de fora, por exemplo, sistemas com solução de duas órbitas ou além de 200 parsecs." Ficou: "Esse cruzamento, que o artigo chama de verificação preliminar, deixa de fora, por exemplo, sistemas cuja solução foi para a tabela de órbitas múltiplas, com aceleração, variação da aceleração ou duas órbitas, e os que estão além de 200 parsecs." Motivo: o artigo fala em sistemas que receberam solução na tabela nss_multiple_orbits, que reúne os três tipos (aceleração, jerk e duas órbitas), não só os de duas órbitas; e chama o teste de "preliminary check" (p. 9; Tabela 2, p. 8).
2. §21. Estava: "o segundo pede um semieixo maior significativo." Ficou: "o segundo, um semieixo maior acima da metade da própria incerteza." Motivo: o filtro 2 é a0,1/σa0,1 > 0,5, exigência fraca; "significativo" passava a ideia de um corte estatístico forte (p. 6).
3. §29. Estava: "esta é a única cadeia do DR4 que modelou sistemas não resolvidos com mais de um companheiro." Ficou: "...que modelou, na astrometria, sistemas não resolvidos com mais de um companheiro." Motivo: o artigo fala em "unresolved astrometric systems" e "the only Gaia DR4 astrometric solutions"; o programa espectroscópico também produziu soluções de duas órbitas (SB1SB1), citadas no §30 (p. 1, 9 e 12).
4. §32. Estava: "Abaixo da magnitude 3, a incerteza estimada despenca..." Ficou: "Nas fontes mais brilhantes que a magnitude 3, a incerteza estimada despenca..." Motivo: o artigo trata de G < 3, isto é, estrelas mais brilhantes; "abaixo da magnitude 3" seria lido pelo leigo como estrelas mais fracas (p. 9).
5. §2. Estava: "São 150.830 soluções de estrelas que bamboleiam em torno de companheiros invisíveis, na maioria outras estrelas. Cerca de 1% delas..." Ficou: "São 150.830 soluções para 150.059 estrelas que bamboleiam puxadas por companheiros que o Gaia não enxerga separados delas, na maioria outras estrelas. Cerca de 1% dessas soluções..." Motivo: as estrelas giram em torno do centro de massa, não do companheiro; os companheiros são não resolvidos, e muitos brilham (as binárias gêmeas são justamente o falso positivo discutido no §34); o "cerca de 1%" do resumo se refere às soluções; e são 150.059 estrelas distintas (p. 1, 3, 8, 9–10).
6. §36. Estava: "Uma revisão mais recente, publicada por Lammers e Winn em 2026..." Ficou: "Uma estimativa revista, publicada por Lammers e Winn em 2026 na revista The Astronomical Journal..." Motivo: o artigo diz que Lammers e Winn "revised the expected Gaia DR4 exoplanet yield"; "revisão" podia ser lido como artigo de revisão. Revista e volume conferidos na lista de referências (AJ 171, 18) (p. 10 e 13).
7. §19. Estava: "O núcleo adapta para Java o pacote kepmodel, da Universidade de Genebra, baseado em métodos de Delisle e Ségransan, de 2022." Ficou: "O núcleo é uma adaptação para Java dos métodos de Delisle e Ségransan, de 2022, implementados no pacote kepmodel, escrito em Python na Universidade de Genebra." Motivo: o artigo diz "Java adaptation of the methods described in Delisle & Ségransan (2022) and implemented in the kepmodel Python package"; o pacote está hospedado no servidor da Universidade de Genebra (nota 4) (p. 4).
8. §23. Estava: "Estrelas com menos observações caíram nessa etapa..." Ficou: "Soluções de estrelas com menos períodos de visibilidade caíram nessa etapa..." Motivo: o critério é o número de períodos de visibilidade (mínimo de 21), não o de observações (p. 7).
9. §6. Estava: "O do Gaia tem cerca de 2,8 bilhões de fontes." Ficou: "O Gaia DR4 tem cerca de 2,8 bilhões de fontes." Motivo: o número é o das fontes do Gaia citadas no contexto do DR4; sem o nome do catálogo, a frase era ambígua (p. 2).
10. §6. Estava: "...um fio de cabelo de um décimo de milímetro vista a 20 quilômetros." Ficou: "...vista a pouco mais de 20 quilômetros." Motivo: a conta dá 20,6 km (seção 5).
11. §8. Estava: "A velocidade radial... enfraquece com a distância do planeta e só dá uma massa mínima." Ficou: "...enfraquece à medida que a órbita do planeta se alarga e só dá uma massa mínima." Motivo: "distância do planeta" podia ser lida como distância até a Terra; o sinal de velocidade radial cai com o tamanho da órbita (contexto externo consolidado).

### Suavização

12. §1. Estava: "Quem provoca o vaivém é Beta Pictoris c..." Ficou: "O vaivém dominante, segundo o artigo, é obra de Beta Pictoris c..." Motivo: a legenda da Fig. A.10 fala em "the dominating single-Keplerian signal"; o sistema tem também Beta Pictoris b, cujo efeito o ajuste de uma órbita não descreve (p. 12 e 17).
13. editorial.json, chamada_redes. Estava: "...mais de 150 mil estrelas, quase todas puxadas por outras estrelas." Ficou: "...na maioria puxadas por outras estrelas." Motivo: o artigo diz "most of these systems correspond to binary stars"; há também anãs marrons e candidatos a planeta (p. 9, 13).

### Completude

14. §14. Acréscimo: a correção da aceleração de perspectiva aplicada às séries das estrelas com paralaxe acima de 5 milissegundos de arco e velocidade radial conhecida, com uma frase de explicação (p. 3, seção 2.2.2).
15. §15. Acréscimo: "passagens com menos de cinco medidas saíram inteiras" (p. 3).
16. §19. Acréscimo: os 50 mil passos do periodograma são "igualmente espaçados em frequência" (p. 4).
17. §24. Acréscimo: uma solução da rodada suplementar só foi publicada se a tabela original não tinha solução do mesmo tipo para a mesma estrela; as tabelas de órbitas simples guardam também soluções de outros programas, e as de órbitas múltiplas são exclusivas deste (p. 7).
18. §26. Acréscimo: os números de cada amostra do teste de inclinações, 12.693 órbitas de menos de 10 dias entre as 135.859 e 76.453 de mais de 100 dias com significância acima de 10 (rótulos impressos na Fig. 4, p. 9).
19. §35. Acréscimo: "Praticamente todos os 1.293 candidatos de agora têm razão sinal-ruído acima de 1 e Δχ² acima de 30" ("essentially all our solutions have S/N > 1 and Δχ² > 30", p. 10).
20. §38. Acréscimo: o outro programa que alimenta o conjunto de candidatos do consórcio é o de binárias não resolvidas, com outro limiar efetivo e outro limite de distância (p. 12).
21. §41–§42. O antigo §41 foi dividido; o novo §42 recebeu a frase dos autores sobre as estrelas muito brilhantes: "a detecção bem-sucedida, pelo Gaia, de órbitas de exoplanetas em torno de estrelas muito brilhantes é mais uma validação dos esforços feitos para permitir as observações de estrelas muito brilhantes com o Gaia" (tradução de frase da p. 12). Também se precisou que o semieixo de 2,2 milhões de km é o da órbita que a estrela descreve.
22. §45. Acréscimo: no próprio DR4, o programa de binárias não resolvidas determinou órbitas além de 200 parsecs, com um algoritmo diferente e mais simples (p. 12).
23. §46. Acréscimos: os filtros deram amostras razoáveis para períodos acima de 10 dias, mas deixaram contaminação significativa abaixo disso; métodos sob medida para os sinais mais fracos podem ser necessários para medir com segurança a frequência de exoplanetas (p. 11).
24. figuras.json, fig12 (legenda_pt). Acréscimo: o gráfico mostra as 10.531 estrelas com órbita astrométrica de significância acima de 10 e órbita SB1 (p. 9; a legenda original não diz o corte, o texto diz).

### Contexto externo acrescentado

25. §14. A explicação da aceleração de perspectiva ("efeito geométrico que altera aos poucos o movimento aparente de uma estrela próxima que se aproxima ou se afasta do Sol") não está na fonte; é definição consolidada da astrometria.

### Metadados

26. figuras.json, fig16 (crédito). Estava: "... · mapa de fundo: ESA/Gaia/DPAC (Gaia EDR3)". Ficou: "... · mapa de fundo: ESA/Gaia/DPAC (Gaia EDR3), CC BY-SA 3.0 IGO, agradecimento a A. Moitinho". Motivo: a legenda da Fig. A.8 indica que o fundo é a imagem da ESA "The colour of the sky from Gaia's Early Data Release 3"; o crédito e a licença dessa imagem foram conferidos por busca (ver pendência 1) (p. 16).
27. editorial.json, estimativa_palavras. Estava: 5780. Ficou: 6103 (número do validador depois das correções).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados, conferidos pela redação; os marcados com "busca" foram confirmados por busca na web nesta checagem):

- Beta Pictoris está na constelação do Pintor, a cerca de 6 graus de Canopus, a segunda estrela mais brilhante do céu noturno; é visível a olho nu em todo o Brasil (conta na seção 5) (§1, §47).
- Beta Pictoris fica a cerca de 63 anos-luz; seu disco de poeira foi fotografado pela primeira vez em 1984; Beta Pictoris b foi fotografado com o VLT, do ESO, no Chile (o artigo só diz que é "um dos primeiros exoplanetas fotografados diretamente") (§40).
- Beta Pictoris c: detectado por velocidade radial em 2019 e observado diretamente com o GRAVITY, no interferômetro do VLT, em fevereiro e março de 2020 (busca: Nowak et al. 2020, A&A 642, L2, citado pelo próprio artigo) (§41).
- PDS 70: a cerca de 370 anos-luz, com dois planetas em formação no disco, a cerca de 21 e 34 unidades astronômicas, com voltas de mais de um século (busca: verbetes de referência e NASA Exoplanet Archive); planetas jovens brilham no infravermelho (§43). A constelação do Centauro vem do conhecimento da redação (designação de estrela variável V1032 Centauri); ver confiança média.
- Gaia: lançado em 19 de dezembro de 2013, por um Soyuz, de Kourou; operou perto do ponto L2, a 1,5 milhão de km da Terra; girava uma volta a cada seis horas, com dois telescópios e um plano focal de 106 CCDs; observações científicas de julho de 2014 a janeiro de 2025; DR3 divulgado em junho de 2022; o Gaia já não observa e o catálogo final ainda virá (§5, §47).
- Hipparcos: ESA, operou de 1989 a 1993, catálogo de 1997 com cerca de 118 mil estrelas e precisão da ordem de 1 milissegundo de arco (§6).
- Definições: milissegundo de arco; unidade astronômica (150 milhões de km); parsec e ano-luz; escala de magnitudes (5 magnitudes = fator 100; olho humano até perto da magnitude 6); binária espectroscópica SB1; fotocentro de binárias gêmeas; anãs marrons e o limite de cerca de 13 massas de Júpiter; aproximação da função de massa (cubo da massa do companheiro sobre o quadrado da massa da estrela) (§6, §7, §12, §28, §33, §34).
- Júpiter: cerca de um milésimo da massa do Sol, 5,2 UA, 11,9 anos; raio solar de cerca de 696 mil km (§7).
- Métodos de trânsito e de velocidade radial e por que a astrometria favorece órbitas largas (§8).
- História: Peter van de Kamp, Observatório Sproul, Estrela de Barnard nos anos 1960, sinal atribuído depois a alterações no telescópio; 51 Pegasi b em 1995, por Michel Mayor e Didier Queloz, da Universidade de Genebra (§10).
- Kepler-16 b, primeiro planeta circumbinário em trânsito, descoberto em 2011 pelo Kepler, da NASA (§30).
- Identificações nas figuras: anãs brancas e ramo das gigantes no diagrama cor-magnitude (fig03), Nuvens de Magalhães no mapa do céu (fig16).

Confiança média:

- "Mais de 6 mil exoplanetas confirmados" (§10, §37): número que muda com o tempo; correto desde setembro de 2025 no NASA Exoplanet Archive, não reconferido na data desta edição.
- PDS 70 na constelação do Centauro (§43): conhecimento da redação, não reconferido por busca.
- Gaia-4 b como "planeta gigante" (legenda da fig17): o artigo diz só "exoplaneta conhecido do Gaia DR3"; a massa de cerca de 12 massas de Júpiter vem do artigo de descoberta (Stefánsson et al. 2025), não reconferida.
- Licença do mapa de fundo da fig16 (CC BY-SA 3.0 IGO): ver pendência 1.

## 4. Pendências para o editor humano

1. Licença do mapa de fundo da fig16 (Fig. A.8): a imagem da ESA "The colour of the sky from Gaia's Early Data Release 3" aparece, segundo resumo de busca da página científica da ESA, com crédito "ESA/Gaia/DPAC; CC BY-SA 3.0 IGO; Acknowledgement: A. Moitinho". A página da ESA não foi aberta diretamente. A licença do fundo tem cláusula de compartilhamento pela mesma licença; o editor deve decidir se a composição (artigo em CC BY 4.0 sobre fundo em CC BY-SA 3.0 IGO) pode ser reproduzida como está.
2. Valores lidos em gráficos (não escritos no texto da fonte, apresentados na matéria como leitura da reportagem): cerca de 0,5 milissegundo de arco de ponta a ponta na elipse de Gaia-4 (Fig. A.9; §9); laçadas de paralaxe de Beta Pictoris com cerca de 100 milissegundos de arco de largura (Fig. A.10; §42); a maioria das 1.065 soluções de duas órbitas com a segunda órbita mais curta (Fig. A.6; §29); 82% dos candidatos acima dos dois limiares de Lammers e Winn (rótulo impresso na Fig. 8; o texto só diz "the bulk"; §36); achatamento dos histogramas de inclinação (Fig. 1 e A.3; §22, §27).
3. Inconsistências da própria fonte, mantidas fora da matéria: cabeçalho do manuscrito com data de 3 de dezembro de 2026, envio ao arXiv em 1 de dezembro; "weighted mean" (p. 3) contra "median-average combination" (p. 5) para a combinação das medidas de cada passagem; a legenda da Fig. A.8 fala em mapa do "Gaia DR3", mas o endereço é o da imagem do EDR3; o "cerca de 1%" do resumo vale para as 150.830 soluções, mas o texto só conta os candidatos de órbita simples (1.293 de 135.859, 0,95%; 0,86% das 150.830); erros tipográficos ("significanceo f", "the the").
4. Estágio de publicação: aceito pela Astronomy & Astrophysics (recebido em 24 de setembro e aceito em 7 de novembro de 2026), para a edição especial do Gaia DR4, sem volume, página nem DOI da revista. Quando a versão da revista sair, conferir se números, figuras e citações mudaram. Versão conferida: arXiv:2612.02820v1.
5. Licença e direitos das figuras: as 19 figuras vêm da versão do arXiv, em CC BY 4.0 (registro do arXiv, conforme a ficha de apuração); a licença da versão final na revista não foi conferida.
6. Inferências da redação, que a fonte não afirma: o limiar de função de massa pode incluir anãs marrons (dedução dos 16,7 massas de Júpiter para estrelas de 2 massas solares; §34); a órbita de 852 dias de PDS 70 não corresponde aos dois protoplanetas conhecidos, de períodos de mais de um século (o artigo não diz a que corpo ela corresponde; §43); o bamboleio orbital de Beta Pictoris é pequeno diante do vaivém da paralaxe (§42); o pacote kepmodel "da Universidade de Genebra" vem do endereço do repositório na nota 4 (§19); "cerca de 3.400 das estrelas mais brilhantes do céu" (§4) interpreta "those ∼3400 stars" com G < 5,7 (p. 3), frase que não deixa claro se a contagem é do céu inteiro ou só da amostra.
7. Endereços que não abriram: a página da ESA com o mapa de fundo da fig16 (já registrado no dossiê) não foi aberta nesta checagem; a licença veio de resumo de busca.
8. A data de divulgação pública do Gaia DR4 não aparece no artigo e não foi informada na matéria.
9. O prenome "Johannes" do primeiro autor tem duas origens: o registro de envio do arXiv (ficha de apuração) e o endereço de correspondência impresso na p. 1 do PDF.

## 5. Contas refeitas

1. 1 milissegundo de arco = 1/3.600.000 de grau = 4,848 × 10⁻⁹ radiano. Fio de cabelo de 0,1 mm: 0,0001 m ÷ 4,848 × 10⁻⁹ = 20.626 m, cerca de 20,6 km (§6, corrigido para "pouco mais de 20 quilômetros").
2. 0,77 milissegundo de arco = 3,733 × 10⁻⁹ rad; 0,0001 m ÷ 3,733 × 10⁻⁹ = 26.788 m, cerca de 27 km (§1). Confere.
3. 0,025 milissegundo de arco = 1,212 × 10⁻¹⁰ rad; 0,0001 m ÷ 1,212 × 10⁻¹⁰ = 825.000 m, cerca de 825 km (§32). Confere.
4. Sol em torno do baricentro Sol-Júpiter: 5,2 UA × (1/1.047,6) ÷ (1 + 1/1.047,6) = 0,00496 UA; 0,00496 × 149,6 milhões de km = 742 mil km, pouco mais que o raio solar de 696 mil km. A 10 parsecs: 0,00496 UA ÷ 10 pc = 0,000496 segundo de arco = 0,50 milissegundo de arco; 10 pc × 3,2616 = 32,6 anos-luz (§7). Confere.
5. 50.000 dias ÷ 365,25 = 136,9 anos, "quase 137 anos" (§19). Confere.
6. 5.798.902 estrelas ÷ (32 h × 3.600 s = 115.200 s) = 50,3 estrelas por segundo; como a rodada durou "quase 32 horas", o ritmo foi um pouco acima de 50 (§4). Confere.
7. 5.798.902 ÷ 2,8 bilhões = 0,00207, cerca de duas em cada mil fontes (§13). Confere.
8. Paralaxe de 5 milissegundos de arco = 0,005 segundo de arco; 1 ÷ 0,005 = 200 parsecs; 200 × 3,2616 = 652 anos-luz, "perto de 650" (§13). Confere.
9. 66 ÷ 34 = 1,94, "quase o dobro"; 66 meses = 5,5 anos; de 25 de julho de 2014, 66 meses levam a janeiro de 2020 (§5). Confere.
10. 25 de julho de 2014 + 127 dias = 29 de novembro de 2014 (6 + 31 + 30 + 31 + 29 = 127). 127 dias ÷ (66 × 30,44 ≈ 2.009 dias) = 6,3%, "cerca de 6%" (§15). Confere.
11. 1.000 e 2.000 dias ÷ 365,25 = 2,74 e 5,48 anos, "de 2,7 a 5,5 anos" (§22). Confere.
12. 132.616 ÷ 1.385.553 = 0,096, "cerca de uma em cada dez" (§22); o artigo fala em redução de uma ordem de grandeza (p. 6). Confere.
13. 132.616 + 8.680 + 4.073 + 1.065 + 3.243 + 732 + 384 + 37 = 150.830; 150.830 − 771 = 150.059 (§24). Confere com a p. 8.
14. Somas das duas rodadas: 8.680 + 732 = 9.412; 4.073 + 384 = 4.457; 1.065 + 37 = 1.102; 132.616 + 3.243 = 135.859 (§27, §32). Conferem com as Figs. A.3 e 5.
15. G 2,2 a 20,8: diferença de 18,6 magnitudes; 10^(0,4 × 18,6) = 10^7,44 = 2,75 × 10⁷, "cerca de 27 milhões de vezes" (§25). Confere.
16. 1.293 ÷ 135.859 = 0,952%, "0,95%" (§34); 1.293 ÷ 150.830 = 0,857%. Confere.
17. Limiar de função de massa de 10⁻⁶ massa solar, resolvendo M₂³ ÷ (M₁ + M₂)² = 10⁻⁶ com 1 massa solar = 1.047,6 massas de Júpiter: M₁ = 2 → 16,7; M₁ = 1 → 10,5; M₁ = 0,5 → 6,7 massas de Júpiter (§33). Confere com a p. 9.
18. Fig. 7: acima de Δχ² = 100, 0,01 + 0,14 + 0,59 = 0,74 (74%); entre 30 e 50, 0,04 + 0,01 = 0,05 (5%). Fig. 8: abaixo de ΔBIC = 19, 0,03 + 0,14 = 0,17 (17%); acima dos dois limiares, 0,82 (§35, §36). Confere com a p. 10.
19. Beta Pictoris c: 63 anos-luz ÷ 3,2616 = 19,3 parsecs; 0,77 milissegundo de arco × 19,3 pc = 0,0149 UA; × 149,6 milhões de km = 2,23 milhões de km, "cerca de 2,2 milhões" (§42). Confere.
20. Gaia contra literatura para Beta Pictoris c: período 1.313 − 1.202 = 111 dias, cerca de 1,9 desvio-padrão combinado (√(54² + 26²) ≈ 60 dias); semieixo 0,77 − 0,63 = 0,14 mas, cerca de 0,9 desvio-padrão (√(0,14² + 0,06²) ≈ 0,15). Compatível com a "concordância geral" citada (§41).
21. Separação Beta Pictoris–Canopus (coordenadas J2000: 05h47m17s, −51°04′ e 06h23m57s, −52°42′): cerca de 5,9 graus, "uns seis graus" (§1). Altura máxima de Beta Pictoris no extremo norte do Brasil (latitude de cerca de +5,3°): 90° − (5,3° + 51,1°) ≈ 34°, visível em todo o país (§1).
22. Largura das laçadas de paralaxe de Beta Pictoris: paralaxe de cerca de 50 milissegundos de arco (19,4 pc), laçada de cerca de 2 × 50 = 100 milissegundos de arco, coerente com a leitura da Fig. A.10 (§42).
23. PDS 70: 370 anos-luz ≈ 113 pc; planeta b a cerca de 21 UA de uma estrela de 0,76 massa solar: período ≈ √(21³ ÷ 0,76) ≈ 109 a 120 anos, "mais de um século" (§43). Confere.
24. "Seis décadas depois" dos planetas da Estrela de Barnard: anúncio de 1963, 2026 − 1963 = 63 anos (§47). Confere.

## 6. Figuras

- As 19 imagens foram abertas e comparadas com as legendas originais (p. 7 a 18). Todas as legendas em português descrevem corretamente o que a imagem mostra, não citam outras figuras pelo número do artigo e trazem o crédito padrão "Crédito: Sahlmann et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.02820 · CC BY 4.0". Páginas de origem conferidas (fig01 p. 7; fig02 e fig03 p. 8; fig04 p. 9; fig05 a fig07 p. 10; fig08 p. 11; fig09 a fig11 p. 15; fig12 a fig16 p. 16; fig17 e fig18 p. 17; fig19 p. 18).
- Números das figuras conferidos nas imagens: Fig. 1 (1.385.553; 869.099; 574.853; 242.119; 136.569; 132.616), Fig. 4 (135.859; 123.166; 12.693; 76.453), Fig. 7 (frações 0,01 a 0,59), Fig. 8 (0,01; 0,82; 0,03; 0,14), Fig. A.3 (9.412; 4.457; 1.102), Fig. A.6 (escala de cores de −20 a 20 mas), Fig. A.10 (elipse estreita, quase de perfil).
- Correções: fig12, acréscimo do corte de significância acima de 10 e do número de estrelas (10.531); fig16, licença do mapa de fundo no crédito (ver pendência 1). As demais 17 legendas ficaram como estavam.
- Interpretações da redação nas legendas, conferidas na imagem: anãs brancas e ramo das gigantes (fig03); Nuvens de Magalhães (fig16); "estrela jovem conhecida por abrigar planetas em formação" (fig19, contexto externo).
- Marcadores: todos os 19 estão junto do parágrafo que trata do assunto da figura. fig16 depois do §2 (mapa dos candidatos); fig17 antes do §9 (Gaia-4); fig02 depois do §16 (rodada suplementar e estrelas brilhantes); fig09 depois do §18 e antes do §19 (modelos e fluxograma); fig01 depois do §21 (filtros); fig10 depois do §22 (probabilidade de falso alarme); fig03 depois do §25 (diagrama cor-magnitude); fig04 depois do §26 (inclinações); fig11 depois do §27 (soluções complexas); fig12 depois do §28 (comparação com SB1); fig14 depois do §29 (duas órbitas); fig13 depois do §30 (60 sistemas); fig05 depois do §32 (tamanho das órbitas e brilho); fig06 depois do §33 (1.293 candidatos); fig15 depois do §34 (inclinações dos candidatos); fig07 depois do §35 (Δχ²); fig08 depois do §36 (ΔBIC); fig18 depois do §40 e antes do §41 (Beta Pictoris); fig19 depois do §43 (PDS 70). Nenhum marcador foi movido.
