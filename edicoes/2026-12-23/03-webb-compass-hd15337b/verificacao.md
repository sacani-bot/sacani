# VERIFICAÇÃO — matéria 03 (espectro plano do James Webb para a superterra HD 15337 b) · edição de 23 de dezembro de 2026

Checagem feita em 24 de dezembro de 2026 contra o texto integral do artigo de Gagnebin et al. (versão v1 do arXiv, arXiv:2612.35361, 28 páginas, com as Tabelas 1 a 8 e as 16 figuras abertas no PDF), o registro do arXiv, as tabelas do NASA Exoplanet Archive reunidas pela coordenação e a ficha de apuração da edição; "p. N" indica a página do PDF dessa versão do arXiv.

## 1. Quanto foi conferido

- materia.md: cerca de 400 afirmações conferidas (números, unidades, incertezas, datas, nomes, instrumentos, instituições, atribuições, relações de causa e efeito e 18 citações entre aspas, cada uma comparada com a frase original).
- figuras.json: 16 legendas (cerca de 120 afirmações), cada uma comparada com a legenda original e com a imagem; posição dos 16 marcadores conferida.
- editorial.json: cerca de 20 afirmações (título, linha fina, chamada para redes, fontes); fonte.json: cerca de 30 campos de metadados (autores, afiliações, DOI, arXiv, licença, datas, estágio).
- Total aproximado: 570 afirmações.
- Saldo: 9 erros ou imprecisões corrigidos, 9 suavizações, 13 acréscimos de completude, 1 contexto externo acrescentado (atribuição) e 2 correções de metadados. Nenhum número do artigo estava trocado; os erros eram de formulação (citação que suprimia condição, termo técnico impreciso, mistura de valores do texto e da tabela, descrição errada de etapa da redução).
- Validadores ao fim da checagem: `validar.py materia` APROVADO (5.911 palavras, 47 parágrafos, 16 figuras, 0 erro, 0 aviso); `validar.py editorial` APROVADO (estimativa_palavras regravada para 5911); `validar.py figuras` APROVADO (16 figuras, 0 erro, 0 aviso).

## 2. Correções (como estava → como ficou)

Numeração de parágrafos da versão final da matéria (47 parágrafos de texto, sem contar os marcadores de figura).

### Erros e imprecisões

1. Parágrafo 1. Estava: "um planeta 1,77 vez maior que a Terra". Ficou: "um planeta com 1,77 vez o raio da Terra". Motivo: 1,77 é a razão entre raios; "1,77 vez maior" pode ser lido como volume ou massa (p. 1 e Tabela 1, p. 3).
2. Parágrafo 16. Estava: "descartar pixels mortos ou saturados". Ficou: "trocar pixels mortos ou saturados pela mediana dos vizinhos". Motivo: a ExoTiC-JEDI substitui esses pixels pela mediana dos pixels vizinhos; não os descarta (p. 4).
3. Parágrafo 16. Estava: "Gagnebin liderou o trabalho". Ficou: "Gagnebin liderou as reduções". Motivo: a seção de contribuições diz que A.G. "led the data reductions" com contribuições de T.A.G. e N.L.W. (p. 24).
4. Parágrafo 23. Estava: "o raio da órbita medido em raios da estrela". Ficou: "o semieixo maior da órbita, medido em raios da estrela". Motivo: o parâmetro a/R* é o semieixo maior (Tabelas 3 a 5, p. 9 e p. 11).
5. Parágrafo 26. Estava: "No ajuste linear, ele aponta para baixo, com cerca de 20 a 35 ppm na tabela do artigo; no quadrático, para cima, perto de 35 ppm". Ficou: "No ajuste linear, ele aponta para baixo, de 22 a 36 ppm na tabela do artigo; no quadrático, para cima, de 37 a 38 ppm". Motivo: a frase misturava o valor da tabela (linear) com o do texto (quadrático); a Tabela 7 dá −36 ± 6 e −22 ± 6 ppm no linear e 38 ± 8 e 37 ± 8 ppm no quadrático (p. 15; o texto da p. 14 fala em 20 a 30 ppm e cerca de 35 ppm, ver pendência 3).
6. Parágrafo 34. Estava: "A de Vênus fica sob cerca de 92 bar." Ficou: "Na superfície de Vênus, a pressão é de cerca de 92 bar." Motivo: construção ambígua (o sujeito "a de Vênus" não tinha referente claro).
7. Parágrafo 36. Estava (citação): "Nossos modelos indicam que HD 15337 b perde seu envelope primordial [...] (ou do limite inferior de 5,7 bilhões) [...]". Ficou: "Em toda a faixa permitida, nossos modelos indicam [...] (ou do limite inferior de 1 sigma, de 5,7 bilhões) [...]". Motivo: a tradução suprimia a condição "Across the allowed range" e o "1σ" do original (p. 19).
8. Parágrafo 47. Estava: "com quase o dobro do diâmetro da Terra". Ficou: "com cerca de 1,8 vez o diâmetro da Terra". Motivo: o raio é 1,770 raio terrestre (Tabela 1, p. 3); "quase o dobro" exagerava.
9. figuras.json, fig05. Estava: "raio da órbita medido em raios da estrela (a/R*)". Ficou: "semieixo maior da órbita medido em raios da estrela (a/R*)". Motivo: o mesmo do item 4 (Figura 5, p. 8).

### Suavização

1. Parágrafo 11. Estava: "A equipe escolheu HD 15337 b por dois motivos." Ficou: "O artigo aponta dois motivos que fazem de HD 15337 b um alvo interessante." Motivo: o artigo diz que o planeta "makes an interesting target" por esses motivos; a escolha dos alvos do COMPASS é descrita em outro trabalho (Batalha et al. 2023) (p. 2).
2. Parágrafo 26. Estava: "O degrau venceu, e segundo o texto do artigo a preferência equivale a evidência forte." Ficou: "Todos os ajustes precisaram do degrau, e segundo o texto do artigo a vantagem dele sobre a reta horizontal equivale a evidência forte." Motivo: na Tabela 7 o degrau empata em ln Z com a reta inclinada (Eureka!, linear) e com a gaussiana no NRS1 (ExoTiC-JEDI, quadrático); o artigo diz que nenhum outro modelo é preferido ao degrau, não que ele vença todos (p. 14–15).
3. Parágrafo 32. Estava: "Lida com o corpo do texto, a frase combina duas linhas de evidência." Ficou: "Confrontada com o corpo do texto, a frase combina, na leitura da reportagem, duas linhas de evidência." Motivo: a interpretação do "< 50×" do resumo é da redação (inconsistência 1 da ficha); passa a estar marcada como tal (p. 1, p. 17–18, p. 22–23).
4. Parágrafo 40. Estava: "Os dados de HD 15337 b não cobrem essa faixa e, sozinhos, não descartariam aquele cenário." Ficou: "Por isso, os dados de HD 15337 b, que não chegam abaixo de 2,87 micrômetros, sozinhos não descartariam aquele cenário, segundo os autores." Motivo: atribuição explícita da conclusão (p. 21).
5. Parágrafo 42. Estava: "os autores não viram motivo para investigar a granulação". Ficou: "os autores não viram motivo para aprofundar a investigação da granulação, até porque o artigo não anuncia nenhuma feição no espectro". Motivo: o original diz "no motivation for further investigation", com a ressalva de que não há detecção de feição (p. 25).
6. Parágrafo 46. Estava: "A mais de 700 graus Celsius, HD 15337 b não é candidato a abrigar vida". Ficou: "Com temperatura de equilíbrio acima de 700 graus Celsius, HD 15337 b não é candidato a abrigar vida como a conhecemos". Motivo: 1006 K é temperatura de equilíbrio calculada, não temperatura medida; a frase sobre vida é inferência da redação (o artigo não discute vida nesse planeta).
7. Parágrafo 46. Estava: "Os dados de julho de 2023 estão abertos no arquivo MAST". Ficou: "estão disponíveis no arquivo MAST". Motivo: o artigo dá o DOI dos dados no MAST, mas o estado de acesso público não foi conferido (p. 23).
8. figuras.json, fig16. Estava: "sinal de que as ondulações vêm do instrumento, e não da estrela". Ficou: "o que, para os autores, indica que as ondulações não vêm da estrela e provavelmente se devem ao instrumento". Motivo: o apêndice diz que a falta de correlação "sugere" origem não astrofísica e levanta a "possibilidade" de efeitos instrumentais (p. 24–25).
9. editorial.json, chamada_redes. Estava: "três cenários para esse mundo de 733 °C". Ficou: "três cenários para esse mundo escaldante". Motivo: 733 °C é a conversão da temperatura de equilíbrio (1006 K), não uma temperatura medida do planeta.

### Completude

1. Parágrafo 13: acrescentados o subarranjo SUB2048 e o modo de leitura NRSRAPID (p. 2).
2. Parágrafo 14 (novo, do desmembramento do antigo parágrafo da imagem bruta): pixel de 0,1 segundo de arco "nos dois" detectores e remoção das colunas sem rastro e das colunas de pixels mortos (p. 2; legenda da Figura 1, p. 3).
3. Parágrafo 15 (novo): brilho da companheira estelar (Δm ≈ 9,33 mag em 832 nm; Δm = 3,8 mag no filtro Kcont do Keck/NIRC2), medida feita dez dias depois do trânsito por Zhang et al., direção quase perpendicular à dispersão, e concentração da luz da estrela em dois ou três pixels (energia de 80% entre 1,83 e 3,22 pixels) (p. 2–3).
4. Parágrafo 17: corte das primeiras 500 leituras, por acomodação do instrumento, nas duas reduções (legenda da Figura 2, p. 5).
5. Parágrafo 21: na Eureka!, excentricidade e argumento do periastro fixos nos valores publicados e 50 mil passos de aquecimento mais 50 mil de produção no MCMC (p. 12).
6. Parágrafo 27: comparação de Teske et al. (2025) entre o método de grade com χ² e as recuperações bayesianas completas (p. 17).
7. Parágrafo 32: frase da conclusão segundo a qual cada um dos três cenários é compatível com metalicidade acima de 50 vezes a solar (p. 23).
8. Parágrafo 34: a fração de 0,013% de H2/He é compatível com atmosfera radiativa "e não com um envelope convectivo" (p. 19).
9. Parágrafo 36: massa fixa de 6,52 massas terrestres nos modelos de metalicidade variável (título do painel da Figura 14, p. 22).
10. Parágrafo 37: ressalva dos autores sobre a prescrição G16, feita para gás pobre em metais e que pode superestimar o envelope inicial em alta metalicidade (p. 20). Para caber no limite, "Se o planeta realmente perdeu o envelope primordial" virou "Sem o envelope primordial".
11. Parágrafos 40 e 41 (desmembramento do antigo parágrafo): em TOI-421 b, nenhuma feição molecular significativa na faixa do NIRSpec; precisões comparadas, cerca de 23 e 41 ppm (HD 15337 b, linear) contra cerca de 40 e 70 ppm (visita 1) e 30 e 54 ppm (visita 2) de HD 15337 c (p. 21).
12. Parágrafo 42: coeficientes de correlação entre os detectores, de 0,011 a 0,030 (Tabela 8, p. 24).
13. Parágrafos 45 e 46 (desmembramento do antigo parágrafo): só GJ 486 b, GJ 1132 b e L 98-59 d mostraram sinais iniciais de feições; GJ 1132 b deu espectro plano com a grade G395M (p. 1–2); produtos de dados depositados no Zenodo (p. 23). Na legenda da fig13, acrescentado que HD 15337 b fica junto das curvas de 0,01% de H2/He e de 3,4% de água (leitura do gráfico, coerente com os valores da seção 7.1, p. 19–20).

### Contexto externo acrescentado

1. Parágrafo 9. Estava: "supera os 5,51 da Terra e, segundo o artigo,". Ficou: "supera os 5,51 da Terra, segundo a ficha planetária da NASA, e, de acordo com o artigo,". Motivo: a densidade média da Terra não está no artigo e a ficha de apuração pedia atribuição; a ficha planetária da NASA dá 5.513 kg/m³ (confirmado por resumo de busca, ver pendência 1).
2. Parágrafo 15: conversões de magnitude em razão de brilho (cerca de 5.400 vezes e cerca de 33 vezes) e de 500 leituras em cerca de 38 minutos (parágrafo 17), marcadas como contas da reportagem (seção 5).

### Metadados

1. editorial.json: estimativa_palavras de 5483 para 5911, número do validador depois das correções.
2. editorial.json: chamada_redes corrigida (item 9 de Suavização). fonte.json conferido campo a campo contra a ficha, o PDF e o registro do arXiv; nada a corrigir.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados, conferidos com o mapa de contexto do dossiê e conhecimento de referência):

- James Webb lançado em 25 de dezembro de 2021 (o artigo diz só "2021 December"); parceria NASA, ESA e CSA (também nos agradecimentos, p. 23); espelho de 6,5 metros; opera a cerca de 1,5 milhão de quilômetros da Terra; NIRSpec fornecido pela ESA; NIRISS fornecido pela agência canadense; SOSS é espectroscopia sem fenda de objeto único.
- GO significa General Observer, categoria aberta a toda a comunidade; o Ciclo 1 foi o primeiro ciclo de propostas.
- Fulton et al. (2017), equipe liderada por Benjamin Fulton, com dados do Kepler: escassez de planetas entre cerca de 1,5 e 2 raios terrestres.
- Hidrogênio e hélio, os elementos mais abundantes do Universo; atmosferas secundárias por vulcanismo ou desgaseificação, ricas em água e dióxido de carbono.
- Anãs K são menores, mais frias e mais longevas que o Sol; temperatura efetiva do Sol de 5.772 K; idade do Sol de cerca de 4,6 bilhões de anos; magnitude 9 invisível a olho nu.
- Prenomes Xavier Dumusque e Davide Gandolfi; TESS é satélite da NASA (também no NASA Exoplanet Archive); distância de 44,8155 parsecs e descoberta em 2019 por trânsito com o TESS (NASA Exoplanet Archive, tabela composta).
- Mercúrio a cerca de 57,9 milhões de km do Sol; fusão do chumbo (327 °C) e do alumínio (660 °C).
- Charbonneau et al. (2002), sódio em HD 209458 b com o Hubble, primeira detecção de atmosfera de exoplaneta; Kreidberg et al. (2014), espectro sem feições de GJ 1214 b com o Hubble, atribuído a nuvens.
- Keck fica no Havaí; STScI, em Baltimore, opera o Webb.
- 1 bar é aproximadamente a pressão ao nível do mar; altura de escala é a distância em que a pressão cai cerca de 2,7 vezes (fator e); altura de escala da Terra de cerca de 8 km; 3 sigmas equivalem a cerca de 0,3% de chance de flutuação aleatória.
- Ponto crítico da água perto de 374 °C e 221 bar; pressão na superfície de Vênus de cerca de 92 bar.
- Banda do dióxido de carbono em cerca de 4,3 micrômetros.
- Granulação estelar como células de convecção.
- Densidade média da Terra de 5,51 g/cm³ (5.513 kg/m³ na ficha planetária da NASA; valor conhecido, conferido nesta checagem só por resumo de busca).

Confiança média (corretos no essencial, mas formulados de modo geral ou com nuance):

- "Uma explicação muito discutida para o vale de raios" é a perda do envelope de hidrogênio (parágrafo 7): consolidado na literatura, sem nomear mecanismos (fotoevaporação ou perda movida pelo calor do núcleo).
- Descrições da fotoevaporação ("dá ao gás velocidade para escapar") e do boil-off ("a pressão externa desaparece"): coerentes com Murray-Clay et al. (2009) e Owen & Wu (2016), citados no artigo, mas a explicação é da redação.
- GJ 1214 b chamado de "subnetuno": Kreidberg et al. (2014) usaram "super-Earth" no título; hoje o planeta é classificado em geral como subnetuno.
- Legenda da fig01: "a curvatura vem do próprio instrumento" (o rastro curvo é característico do NIRSpec; o artigo não comenta).

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: a densidade média da Terra na ficha planetária da NASA (5.513 kg/m³); a página da NASA não foi aberta. Também por resumo de busca: Davenport et al. (2025) observaram TOI-421 b com NIRSpec/G395M (ver item 4).
2. Valores lidos em gráficos, não escritos no texto da fonte: peso molecular médio "a mais de 12" g/mol a 1.000 vezes a solar (eixo de cima da Figura 11; parágrafo 28); metalicidade solar "entre cerca de 1,7 e 2 sigmas" no modelo linear (Figura 11; parágrafo 30); elevação de "algumas dezenas de ppm" do CO2 no modelo de 10 vezes a solar (Figura 12; parágrafo 31); posição de HD 15337 c na "região dos planetas envoltos em gás" (Figura 13; parágrafo 35); HD 15337 b "junto das curvas de 0,01% de H2/He e de 3,4% de água" (legenda da fig13). Os qui-quadrados reduzidos de 1,3, 1,5, 1,2 e 1,1 (parágrafo 32 e legenda da fig12) estão impressos na legenda interna da Figura 12, não no corpo do texto.
3. Inconsistências da própria fonte, registradas e não resolvidas: (a) o resumo diz "rule out atmospheres < 50× solar metallicity", mas o espectro, com o modelo linear, descarta só cerca de 10 a 55 vezes a solar; a matéria atribui o "< 50×" à combinação com os modelos de escape (p. 1, p. 17–18, p. 23); (b) a seção 7.1 diz que os dados "rule out a 1 × solar metallicity atmosphere", o que não bate com a Figura 11 (p. 19); a matéria não repete; (c) o resumo dá faixas de "∼ 0.2 μm", mas as contas dão cerca de 0,02 µm (p. 1); (d) a introdução atribui Teq = 1006 K a Gandolfi et al. (2019), e a nota c da Tabela 1, a Dumusque et al. (2019) (p. 2–3); a matéria atribui o número ao artigo; (e) a seção 8 chama de "Rp/R∗" o que é profundidade do trânsito (p. 23); (f) o comentário do arXiv diz 6 tabelas, o PDF tem 8; (g) o cabeçalho do PDF diz 22 de dezembro de 2026, o envio ao arXiv foi em 21; (h) a legenda da Figura 11 põe o painel de cima com nuvens a 10⁻² bar, enquanto o texto e a conclusão tratam esse caso como sem nuvens (p. 17, p. 22); a matéria segue a conclusão ("sem nuvens"); (i) o texto dá desnível linear de 20 a 30 ppm e Δ ln Z ≳ 5 em todos os ajustes, mas a Tabela 7 dá −36 e −22 ppm e, na Eureka! linear, Δ ln Z de 4 (p. 14–15); (j) a p. 21 diz que TOI-421 b foi observado com NIRSpec/G395H e, no parágrafo seguinte, fala da faixa do NIRSpec/G395M; a matéria não nomeia a grade; (k) o artigo pondera que o parâmetro extra do modelo quadrático pode estar "driving" o ΔBIC favorável, embora o BIC penalize parâmetros extras (p. 10); a matéria reproduz a ponderação dos autores ("pode inflar essa vantagem"), e o editor pode preferir retirá-la; (l) na Tabela 8, os valores-p das correlações no modelo linear (0,04 e 0,03) ficam abaixo de 0,05, embora o texto conclua "no significant correlation" (p. 24); a matéria cita só os coeficientes; (m) o texto cita "Tang et al. (2025)" sem distinguir os dois trabalhos desse ano da lista de referências.
4. Estágio de publicação que pode mudar: a matéria diz "publicado no The Astronomical Journal", com base no campo Journal reference do arXiv (volume 173, artigo 26, volume datado de 2027). A data de publicação na revista não foi conferida (página da editora com verificação antirrobô). O ano do crédito das figuras (2026, versão do arXiv) contra o ano do volume (2027) segue para decisão do editor.
5. Licença e direitos das figuras: as 16 figuras vêm da versão do arXiv, sob CC BY 4.0; a licença da versão da revista não foi conferida.
6. Inferências da redação a revisar: explicação do vale de raios (parágrafo 7); "laboratório natural" (parágrafo 10); "o ponto mais delicado do trabalho" (parágrafo 18); nas metalicidades baixas "há pouca água e pouco dióxido de carbono" (parágrafo 30; o artigo fala em abundâncias insuficientes); leitura do "< 50×" (parágrafo 32); "não é candidato a abrigar vida como a conhecemos" (parágrafo 46); fechamento literário (parágrafo 47).
7. Endereços que não abriram: a página do artigo na editora (iopscience.iop.org), que devolveu verificação antirrobô segundo a ficha; a ficha planetária da NASA não foi aberta nesta checagem (só resumo de busca); o post do Astrobiology.com não foi aberto por instrução da produção (usada a cópia já baixada).
8. Versão conferida: v1 do arXiv (única existente em 24 de dezembro de 2026), versão dos autores; a diagramação da revista pode ter diferenças de texto, de numeração de tabelas e de valores.
9. Acesso aos dados: o DOI do MAST (10.17909/d5f4-eh17) e o do Zenodo (10.5281/zenodo.25309363) não foram abertos; a matéria diz "disponíveis", sem afirmar acesso público.
10. Acrescentado na auditoria final: a revisão de texto, feita depois desta checagem, mudou três inferências do item 6. Saíram "laboratório natural" (parágrafo 10) e "o ponto mais delicado do trabalho" (parágrafo 18, agora "A escolha desse modelo se revelou delicada"); "há pouca água e pouco dióxido de carbono" (parágrafo 30) virou "as moléculas pesadas, como água e dióxido de carbono, são escassas demais para se destacar sobre a absorção contínua do gás", mais perto do original ("the abundances are not high enough", p. 17). A mesma revisão acrescentou explicações da redação e contexto externo de confiança alta, que não estão na fonte e foram conferidos só por conhecimento de referência (lista na seção 7).
11. Acrescentado na auditoria final: na postagem curta, "3 sigmas" aparece só com "confiança estatística" como explicação, porque o total contando tudo está em 849 de 850 palavras; o título SEO usa a analogia 'reto como régua', entre aspas simples, que é da redação e não do artigo (o formato do kit admite analogia assim). O editor pode preferir outra solução para os dois casos.

## 5. Contas refeitas

1. Horário: 21h49 UTC menos 3 horas = 18h49 em Brasília, "início da noite" de 16 de julho de 2023 (parágrafo 1).
2. Cadência: 24.917,64 s ÷ 5.500 integrações = 4,53 s, "uma a cada 4,5 segundos" (parágrafo 1).
3. Duração: 24.917,64 s ÷ 3.600 = 6,92 h, "quase sete horas" (parágrafos 1 e 13; o artigo dá ∼ 6,92 h).
4. Período: 0,7559804 dia × 24 = 18,14 h, "4 dias e 18 horas" (parágrafo 9).
5. Distância à estrela: a/R* × R* = 13,104 × 0,855 × 695.700 km = 7,79 milhões de km; conferido pela terceira lei de Kepler: a³ = 0,829 × (4,7559804 ÷ 365,25)² = 1,406 × 10⁻⁴ UA³, a = 0,0520 UA = 7,78 milhões de km; "cerca de 7,8 milhões de quilômetros" (parágrafo 9).
6. Mercúrio: 57,9 ÷ 7,8 = 7,4, "mais de sete vezes mais perto" (parágrafo 9).
7. Temperaturas: 1006 − 273,15 = 732,85 ≈ 733 °C (parágrafo 11); 646,1 − 273,15 = 372,95 ≈ 373 °C (parágrafo 39); 733 °C supera a fusão do alumínio (660 °C) e do chumbo (327 °C).
8. Gravidade: 6,519 ÷ 1,770² = 6,519 ÷ 3,1329 = 2,08, "cerca de duas vezes a terrestre" (parágrafo 28).
9. Distância: 44,8155 pc × 3,2616 = 146,2 anos-luz, "cerca de 146" (parágrafo 8).
10. Idade: 9,6 ÷ 4,6 = 2,1, "cerca do dobro da solar" (parágrafo 8).
11. Profundidades: 0,01995² = 398 ppm; 0,01755² = 308 ppm; diferença de 90 ppm (parágrafo 19; o artigo cita ∼ 398 e ∼ 308 ppm, p. 14). 0,01898² = 360 ppm, coerente com os 360 a 390 ppm da seção 8.
12. Faixas espectrais: (3,69 − 2,87) ÷ 42 = 0,0195 µm; (5,14 − 3,79) ÷ 67 = 0,0201 µm, "cerca de 0,02 micrômetro" (parágrafo 24).
13. Resolução da grade: R ≈ 2.700 equivale a separar cores que diferem em 1 parte em 2.700 (parágrafo 13).
14. Três sigmas: probabilidade bilateral de 0,27%, "cerca de 0,3%" (parágrafo 29).
15. Companheira: 10^(9,33 ÷ 2,5) = 10^3,73 = 5.395, "uns 5.400 vezes"; 10^(3,8 ÷ 2,5) = 10^1,52 = 33,1, "cerca de 33 vezes" (parágrafo 15).
16. Corte inicial: 500 × 4,53 s = 2.265 s = 37,8 min, "cerca de 38 minutos" (parágrafo 17).
17. Amostras do MCMC: 100 cadeias × (100.000 − 1.000) ÷ 10 = 990.000 (parágrafo 21; o artigo dá 990.000).
18. Fatores do PandExo: linear de 1,06 a 1,18 (1,06; 1,17; 1,09; 1,06; 1,18; 1,11) e quadrático de 1,37 a 1,52 (1,38; 1,52; 1,41; 1,37; 1,52; 1,43) (Tabela 6, p. 14; parágrafo 24).
19. Semieixo em raios estelares: valores das Tabelas 3 e 4 de 13,33 a 13,53 (parágrafo 23).
20. Δ ln Z do degrau sobre a reta horizontal (Tabela 7): ExoTiC-JEDI 15 (linear) e 9 (quadrático); Eureka! 4 (linear) e 8 (quadrático).
21. Diâmetro: 1,770 ≈ 1,8 vez o da Terra (parágrafo 47).
22. Densidade: 6,458 g/cm³ contra 5,51 g/cm³ da Terra, cerca de 17% maior (parágrafo 9).
23. Granulação de HD 166620: 43,65 min fica dentro dos intervalos de 27 a 70 min (NRS1) e de 23 a 105 min (NRS2) (parágrafo 42).

## 6. Figuras

Todas as 16 imagens foram abertas e comparadas com a legenda original do PDF e com o que mostram. Créditos uniformes e conforme a ficha ("Crédito: Gagnebin et al. (2026), The Astronomical Journal, arXiv:2612.35361 · CC BY 4.0"). Nenhuma legenda cita outra figura pelo número do artigo. Todos os marcadores estão junto do parágrafo que trata do assunto da figura; nenhum foi movido.

- fig01 (Figura 1, p. 3): imagem bruta nos dois detectores, painéis (a) e (b) completos; legenda correta. Marcador depois do parágrafo 13 (observação) e antes do 14 (que descreve a imagem).
- fig02 (Figura 2, p. 5): curvas brancas com modelo quadrático, quatro painéis com histogramas; legenda correta (degrau de cerca de 2,5 horas confere com o eixo, de −1,3 a +1,3 h). Marcador depois do parágrafo 17.
- fig03 (Figura 3, p. 6): mesmas curvas com modelo linear; legenda correta. Marcador depois do parágrafo 18 (reta contra curva).
- fig04 (Figura 4, p. 7): RMS contra tamanho do bloco; legenda correta. Marcador depois do parágrafo 20 (teste do ruído).
- fig05 (Figura 5, p. 8): gráfico de canto de T0, a/R*, e e ω; corrigido "raio da órbita" para "semieixo maior". Marcador depois do parágrafo 21 (MCMC, e e ω).
- fig06 (Figura 6, p. 10): quatro modelos, com e sem processo gaussiano; legenda correta. Marcador depois do parágrafo 22.
- fig07 (Figura 7, p. 11): seis parâmetros para quatro modelos e valor da literatura; legenda correta (o painel de T0 não tem valor da literatura, o que a legenda não contradiz). Marcador depois do parágrafo 23.
- fig08 (Figura 8, p. 13): espectros (a) linear e (b) quadrático com erros e previsão do PandExo; legenda correta. Marcador depois do parágrafo 24.
- fig09 (Figura 9, p. 15): espectros linear e quadrático sobrepostos; legenda correta (os 90 ppm vêm de 398 − 308, p. 14). Marcador depois do parágrafo 25.
- fig10 (Figura 10, p. 16): modelos sem significado físico (degrau, gaussiana no NRS1 e no NRS2) com faixas de 3 sigmas; legenda correta. Marcador depois do parágrafo 26.
- fig11 (Figura 11, p. 17): sigma contra metalicidade, painéis (a) e (b); legenda correta, explica a horizontal de 3 sigmas e a vertical do escape e não diz a pressão das nuvens do painel de cima (inconsistência registrada). Marcador depois do parágrafo 29; o parágrafo 30 comenta o gráfico.
- fig12 (Figura 12, p. 18): espectros simulados de 1, 10, 250 e 1.000 vezes a solar; qui-quadrados conferidos na legenda interna da figura; a atribuição da elevação de 4,3 µm ao CO2 é contexto externo de confiança alta. Marcador depois do parágrafo 31; o parágrafo 32 comenta os números.
- fig13 (Figura 13, p. 20): diagrama massa-raio, painéis (a) e (b); acrescentada a posição de HD 15337 b junto das curvas de 0,01% de H2/He e 3,4% de água (leitura do gráfico). Marcador depois do parágrafo 34 (modelos de interior); o parágrafo 35 comenta o diagrama.
- fig14 (Figura 14, p. 22): evolução com escape, quatro painéis; legenda correta (0,28 e 0,89 bilhão de anos no texto; 50 vezes perdido até 5,7 bilhões de anos e 55 vezes ou mais persistindo, na legenda original). Marcador depois do parágrafo 36.
- fig15 (Figura 15, p. 23): duas condições iniciais para 300 vezes a solar; legenda correta (1,5% iniciais e 0,03% atuais estão no texto, p. 20). Marcador depois do parágrafo 37.
- fig16 (Figura 16, p. 25): autocorrelação dos resíduos; legenda suavizada (origem instrumental é sugestão dos autores, não conclusão). Marcador depois do parágrafo 42 (autocorrelação e granulação).

## 7. Rodadas finais

Auditoria final feita em 24 de dezembro de 2026, depois da revisão de texto, com a matéria, a postagem curta, o kit, os metadados e as legendas comparados de novo com o PDF da v1 do arXiv.

- Os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.911 palavras, 47 parágrafos). A revisão de texto não juntou nem dividiu parágrafos nem moveu marcadores de figura: os 47 parágrafos e os 16 marcadores continuam na mesma ordem, e a numeração das seções anteriores continua válida. O que mudou foi o tamanho: a matéria passou a 6.200 palavras com a revisão e a 6.211 com as correções desta auditoria.
- O que a revisão de texto mudou: todos os 47 parágrafos tiveram retoques de estilo (troca de palavras, ordem das orações, retirada de "cerca de" antes de números, frases divididas). Acrescentou explicações curtas para leigos: temperatura efetiva e escala de magnitudes (parágrafo 8), catálogo de objetos de interesse do TESS (9), grade de difração e integração (13), abertura S1600A1 e segundo de arco, trecho levado do parágrafo 13 para o 14, ruído 1/f (16), sistemática (17), parábola e qui-quadrado reduzido igual a 1 num ajuste ideal (18), regra da queda do ruído aleatório pela metade quando o bloco fica quatro vezes maior (20), argumento do periastro (21), desvio-padrão (22), por que a resolução das faixas fica abaixo da da grade (24), peso molecular médio (28), atmosfera radiativa e envelope convectivo (34), desvios de linearidade (43), sigla do NIRISS (40), tradução de ICAR e descrição do MAST (46). Acrescentou contexto externo: o Sol é estrela do tipo G (4), quatro coautores do STScI, o instituto de Baltimore que opera o Webb (2), limite do olho nu perto da magnitude 6 (8). Recortou três citações: no parágrafo 36, a frase dos autores termina em "a idade do sistema", e a condição do envelope de metalicidade solar, a idade de 9,6 bilhões de anos e o limite de 1 sigma de 5,7 bilhões ficaram fora das aspas, com a atribuição; no 38, os "três cenários viáveis" entraram na frase; no 43, "é menos que ideal" virou "não é a ideal". Nas legendas (figuras.json), mudanças só de estilo em fig01, fig02, fig03 (legenda e texto alternativo), fig11, fig14 e fig15.
- Conferência dessas frases contra a fonte: cerca de 120 trechos alterados, dos quais perto de 70 com número, unidade, nome, data, citação, relação de causa ou grau de certeza, cada um comparado com o PDF. As três citações recortadas continuam fiéis e sem condição suprimida (p. 19, p. 20, p. 23; "less than ideal" traduzido como "não é a ideal"). A retirada de "cerca de" antes de 310 vezes a solar (parágrafo 41) deixou o texto mais fiel ao "≤ 310 × solar" do artigo (p. 21). Sete trechos tinham mudado de sentido e foram corrigidos:
  1. Parágrafo 5. Estava: "opera a 1,5 milhão de quilômetros da Terra". Ficou: "opera a cerca de 1,5 milhão de quilômetros da Terra". Motivo: a distância é aproximada; a revisão tirou a aproximação.
  2. Parágrafo 6. Estava: "do Ciclo 1 do Webb, a primeira seleção de propostas do telescópio". Ficou: "do Ciclo 1 do Webb, o primeiro ciclo de propostas do telescópio". Motivo: programas de ciência inicial e de tempo garantido foram escolhidos antes do Ciclo 1; o que a checagem tinha conferido é que o Ciclo 1 foi o primeiro ciclo de propostas.
  3. Parágrafo 21. Estava: "O trânsito pouco informa sobre esses dois parâmetros". Ficou: "O trânsito quase nada informa sobre esses dois parâmetros". Motivo: o artigo diz que as observações "essentially do not constrain e or ω" (p. 8).
  4. Parágrafo 24. Estava: "Pelas contas da reportagem, cada faixa cobre uns 0,02 micrômetro, e a resolução mediana é de cerca de 160". Ficou: "Pelas contas da reportagem, cada faixa cobre uns 0,02 micrômetro, e, segundo o artigo, a resolução mediana é de cerca de 160". Motivo: a resolução de cerca de 160 e 220 é do artigo (p. 1), não conta da reportagem; a revisão tinha tirado a atribuição.
  5. Parágrafo 28. Estava: "a gravidade, o dobro da terrestre pelos cálculos da reportagem". Ficou: "a gravidade, cerca do dobro da terrestre pelos cálculos da reportagem". Motivo: 6,519 ÷ 1,770² = 2,08 (seção 5, conta 8).
  6. Parágrafo 29. Estava: "teria 0,3% de chance de surgir por acaso". Ficou: "teria cerca de 0,3% de chance de surgir por acaso". Motivo: a probabilidade é de 0,27% (seção 5, conta 14).
  7. Parágrafo 32. Estava: "exclui a faixa de 10 a 55 vezes a solar". Ficou: "exclui a faixa de cerca de 10 a 55 vezes a solar". Motivo: os limites saem da leitura das curvas (10× < M/H < 55×, p. 17), e o parágrafo 29 já os dá como aproximados.
- Auditoria da postagem curta e do kit: conferidos todos os números, nomes, datas e citações de post-blog.md (18 parágrafos, cerca de 45 dados) e de kit.json (título SEO, alternativos, linha fina, meta-descrição, chamada, manchete, os três parágrafos do meta-texto, hashtags e as três cenas do briefing), além de título, linha fina e chamada de editorial.json. Aspas curvas na postagem; palavra-chave e as quatro secundárias presentes; estágio "publicado no The Astronomical Journal" e linha da revista conforme a ficha; "Saiba mais" igual a url_principal de fonte.json; posições do briefing iguais às dos marcadores. Corrigido:
  1. post-blog.md, parágrafo 13. Estava: "o metano não contribui". Ficou: "o metano quase não contribui". Motivo: o artigo diz que o CH₄ "does not contribute substantial opacity" (p. 18).
  2. post-blog.md, parágrafo 15. Estava: "Só envelopes de 55 vezes a solar ou mais poderiam resistir." Ficou: "Só envelopes acima de 50 vezes a solar poderiam resistir." Motivo: o artigo diz que, para manter o envelope primordial, a metalicidade inicial teria de ser "high (>50× solar)" (p. 20); 55 vezes é só o menor valor simulado que persiste (Figura 14), e valores entre 50 e 55 não foram testados.
  3. post-blog.md, parágrafo 18. Estava: "pode enfim dizer qual dos três retratos combina". Ficou: "pode ajudar a dizer qual dos três retratos combina". Motivo: o artigo diz que medir a razão C/O "could shed light" sobre os processos (p. 20–21); a frase prometia mais que a fonte.
  4. kit.json, terceiro parágrafo do meta-texto. Estava: "como a razão entre carbono e oxigênio pode desempatar". Ficou: "como a razão entre carbono e oxigênio pode ajudar a desempatar". Motivo: o mesmo do item 3.
  5. Contagens: estimativa_palavras (editorial.json) de 6200 para 6211; seo.contagem_palavras (kit.json) de 826 para 827; seo.contagem_paragrafos segue 18.
- Metadados: tags_blog e tags_maiusculas idênticas, 30 itens em maiúsculas, sem repetição; veiculo_curto ("The Astronomical Journal") e licenca_curta ("CC BY 4.0 (versão do arXiv)") presentes e publicáveis; os 16 créditos trazem autor, ano, veículo, identificador do arXiv e licença; nenhuma legenda cita figura pelo número do artigo (fig03 e fig09 falam em "figura anterior", que segue a ordem da página); nenhum caminho de máquina nem anotação de trabalho nos arquivos da pasta da matéria.
- Alterado por último sem nova conferência independente: as sete correções da matéria e as quatro da postagem e do kit acima, conferidas contra o PDF por esta auditoria no momento da troca, mas sem outra leitura depois dela. Nada mais mudou depois da conferência.

Estado final: reportagem com 6.211 palavras, 47 parágrafos e 16 figuras; corpo da postagem com 827 palavras em 18 parágrafos; total da postagem contando tudo o que o editor cola, 849 palavras (corpo 827, intertítulo de 5, linha da revista de 14 e "Saiba mais" de 3); validadores fonte.json, figuras.json, materia.md, editorial.json, kit.json e post-blog.md APROVADOS, com 0 erro e 0 aviso cada.
