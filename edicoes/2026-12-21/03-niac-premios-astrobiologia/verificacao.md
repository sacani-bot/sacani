# VERIFICAÇÃO — matéria 03 (os onze conceitos da Fase II do NIAC e o recorte de astrobiologia) · edição de 21 de dezembro de 2026

Checagem feita em 22 de dezembro de 2026 contra o comunicado da NASA de 18 de dezembro de 2026, a republicação do Astrobiology.com de 21 de dezembro, as onze páginas da Fase II, as dez páginas de Fase I, as listas de seleção do NIAC de 2022 a 2026, os comunicados de janeiro de 2025 e julho de 2026, as páginas "About NIAC" e da RTMD e a página do artigo da Nature Astronomy. Como a fonte principal é uma página web única, "p. 1" designa o comunicado da NASA; as demais fontes são citadas pelo nome da página ("Fase II/HOEE", "Fase I/MAGGIE", "lista NIAC 2024", "RELEASE26-057"). "§N" é o parágrafo de texto N da matéria corrigida, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 260 afirmações conferidas (números, unidades, datas, nomes, instituições e cidades, atribuições, citações entre aspas, relações de causa e comparações), nos 48 parágrafos da versão final.
- figuras.json: 12 legendas, 12 textos alternativos e 12 créditos comparados com as imagens abertas uma a uma e com as legendas originais (cerca de 60 afirmações).
- editorial.json: título, linha fina, chamada para redes e as 36 fontes, com o endereço de cada uma conferido contra o endereço canônico das páginas baixadas (cerca de 45 afirmações).
- fonte.json: 12 campos conferidos contra a ficha e o comunicado.
- Saldo: 10 erros e imprecisões corrigidos, 4 suavizações, 13 acréscimos de completude (três deles com divisão de parágrafo), 3 itens de contexto externo acrescentados e 3 correções de metadados.
- Validadores, depois das correções: materia APROVADO (6.238 palavras, 48 parágrafos, 12 figuras no texto, nenhum aviso); editorial APROVADO; figuras APROVADO; fonte APROVADO. estimativa_palavras regravada em editorial.json: 6238.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §28 (vela solar). Estava: "Todas precisam de mastros ou estruturas para ficar esticadas, e essas peças pesam e complicam o desdobramento." Ficou: "Para ficarem esticadas, elas dependem de mastros, como os do ACS3, ou da rotação da nave, como a IKAROS, soluções que pesam ou complicam o desdobramento e o controle." Motivo: a IKAROS não usava mastros; abria e mantinha a vela esticada pela força centrífuga da rotação (conferido em busca: material da JAXA e reportagens de 2010). Fonte: contexto externo; a ideia de que a fita dispensa a estrutura das outras velas está na Fase II/Ribbon e na Fase I/Ribbon.
2. §17 (MitoMars). Estava: "Na Fase I, de 2025, a ideia era transplantar mitocôndrias isoladas do próprio astronauta antes da exposição". Ficou: "a ideia era isolar e guardar mitocôndrias do próprio astronauta antes da exposição, para transplantá-las durante a viagem". Motivo: a frase podia ser lida como transplante antes da exposição; a página diz mitocôndrias "isolated from each individual pre-exposure", com um sistema para "extract, isolate, and shield mitochondria for therapeutic use during travel in deep space". Fonte: Fase I/MitoMars.
3. §15 (HOEE). Estava: "testar pétalas em escala reduzida e, com o ESO, modelar o alinhamento por um farol laser em órbita". Ficou: "projetar testes do desdobramento em escala reduzida e de pétalas individuais e, com o ESO, modelar instrumentos e testes ópticos, com o alinhamento guiado por um farol laser em órbita". Motivo: a Fase II vai projetar ("design") os testes, não executá-los; com o ESO, modela instrumentos e testes ópticos de ponta a ponta junto com o controle de alinhamento. Fonte: Fase II/HOEE.
4. §14 (artigo da Nature Astronomy). Estava: "O que ele apresenta são simulações, segundo as quais seria possível observar oxigênio e água numa exo-Terra a alguns parsecs". Ficou: "Ele apresenta o desempenho previsto por modelos para uma sombra de 99 metros, combinada ao ELT, ao GMT ou ao TMT [...]. Nos espectros simulados aparecem oxigênio e água numa exo-Terra, e a revista resume que seria possível obter imagens de uma exo-Terra a alguns parsecs". Motivo: o texto fundia duas afirmações distintas do resumo (espectros simulados com oxigênio e água; imagem de uma exo-Terra a alguns parsecs) e omitia que o artigo usa 99 metros e inclui o TMT. Fonte: página do artigo na Nature Astronomy (resumo e frase-resumo).
5. §8 (AeSI). Estava: "tempos de coerência de 10 a mais de 100 segundos, milhares de vezes mais longos num cálculo da reportagem". Ficou: "o limite passa a ser o próprio instrumento, e a equipe estima tempos de coerência de 10 a mais de 100 segundos, de milhares a dezenas de milhares de vezes mais longos". Motivo: refeita a conta (seção 5), a razão vai de cerca de 2 mil a cerca de 50 mil; a página fala em tempos "instrumentally driven". Fonte: Fase II/AeSI.
6. §13 (óptica adaptativa). Estava: "Os telescópios gigantes a corrigem com óptica adaptativa". Ficou: "Os telescópios gigantes vão corrigi-la com óptica adaptativa". Motivo: o ELT e o GMT ainda estão em construção ("upcoming", na página). Fonte: Fase II/HOEE.
7. §20 (MAGGIE). Estava: "o sistema ainda não funciona como um todo integrado". Ficou: "ainda falta integrá-los e acoplá-los num sistema coeso". Motivo: a página diz "the system lacks integration and coupling as a cohesive whole"; a versão anterior sugeria um aparelho construído que falha. Fonte: Fase II/MAGGIE.
8. §41 (Encélado). Estava: "os grãos dos jatos trazem sal e moléculas orgânicas, sinal de contato da água com rocha". Ficou: "trazem moléculas orgânicas e sal, este um sinal de contato da água com rocha". Motivo: o sal é que indica contato com rocha; moléculas orgânicas não são esse sinal. Fonte: contexto externo consolidado.
9. §2 (lista). Estava: "Entre um e outro aparecem um interferômetro na Lua, [...] e um estaleiro robótico em órbita." Ficou: "Entre um e outro, além da sombra estelar e do estudo da hibernação, aparecem [...]". Motivo: a enumeração parecia completa e omitia dois dos onze. Fonte: p. 1.
10. §27 (Vênus). Estava: "para uma missão precursora não identificada". Ficou: "para uma missão precursora de habitabilidade, que a página não nomeia". Motivo: a página diz "precursor habitability mission"; quem não identifica é a página, não a missão. Fonte: Fase II/Vênus.

### Suavização

11. §25 (Vênus). Estava: "Um absorvedor de ultravioleta não identificado capta cerca de metade da energia solar incidente, e uma névoa mais baixa foi atribuída há pouco à poeira cósmica." Ficou: "Entre os enigmas que a equipe lista estão um absorvedor de ultravioleta não identificado, que capta cerca de metade da energia solar incidente, e uma névoa mais baixa atribuída há pouco à poeira cósmica." Motivo: a frase vem da página da equipe e estava como fato da reportagem; a literatura costuma falar em metade do aquecimento solar no topo das nuvens ou da energia absorvida (ver pendência 1). Fonte: Fase II/Vênus.
12. §30 (vela de fita) e legenda da fig06. Estava: "as setas roxas ao longo da fita indicam o empuxo". Ficou: "as pequenas setas roxas ao longo da fita parecem indicar esse empuxo, que, segundo a equipe, corre no sentido do comprimento" (na legenda, redação equivalente). Motivo: a página não explica o esquema; a leitura das setas é inferência compatível com a descrição da Fase I. Fonte: Fase I/Ribbon; imagem da Fase II/Ribbon.
13. §44 (ThinkPlatform). Estava: "naves grandes demais para qualquer foguete". Ficou: "naves grandes demais para serem lançadas inteiras". Motivo: a página fala em estruturas grandes demais para lançar "as integrated structures" e que excedem a coifa. Fonte: Fase II/ThinkPlatform.
14. §15 (HOEE), frase nova e ajuste de tamanho. Redação escolhida: "Para a equipe, a maior barreira tecnológica é desdobrar de forma confiável estruturas enormes e leves no espaço." Motivo: atribuída à equipe, tal como "the single largest technology barrier". Para manter o parágrafo abaixo de 160 palavras, saiu a expressão "nas palavras dela" da frase anterior, que continua atribuída à equipe. Fonte: Fase II/HOEE.

### Completude

15. §9 e §10 (AeSI): acrescentados o Centro de Projeto Integrado do Goddard, a confirmação alegada de que o interferômetro pode ser construído e instalado com a infraestrutura da era Artemis e os objetivos científicos (superfície de estrelas, discos em volta de estrelas nascentes e buracos negros, detalhes e padrões de clima nos exoplanetas mais próximos). O parágrafo passou de 160 palavras e foi dividido. Fonte: Fase II/AeSI.
16. §13 e §14 (HOEE): o parágrafo com o artigo passou de 160 palavras e foi dividido; acrescentados os 99 metros e o TMT do artigo. Fonte: Nature Astronomy.
17. §15 (HOEE): instrumentos e testes ópticos com o ESO; maior barreira tecnológica. Fonte: Fase II/HOEE.
18. §17 (MitoMars): "Diferentemente de remédios de moléculas pequenas, as mitocôndrias se integrariam às células e restaurariam funções por longo prazo, segundo o grupo." Fonte: Fase II/MitoMars.
19. §20 (MAGGIE): dados da proposta de 2024 (cruzeiro a Mach 0,25; 179 km por carga completa da bateria, a cada 7,6 sóis; 1.000 m de altitude). Fonte: Fase I/MAGGIE.
20. §21 (MAGGIE): primeira missão a permitir exploração ampla das antigas terras altas do sul de Marte, atribuído ao grupo. Fonte: Fase II/MAGGIE.
21. §24 (EVE): o cabo com vela serviria para "controlar a latitude do balão". Fonte: Fase II/EVE.
22. §31 (vela de fita, parágrafo novo por divisão): Fase II completa a modelagem e compara a missão polar com alternativas; testes no espaço pequenos, de baixo risco e baratos; recomendação de demonstração em órbita; outros usos citados na Fase I (rebocadores de lixo espacial, defesa planetária); Amber Dubill, do Laboratório de Física Aplicada da Universidade Johns Hopkins (antes, só "Universidade Johns Hopkins"). Fontes: Fase II/Ribbon, Fase I/Ribbon, lista NIAC 2022.
23. §35 e §36 (ALF, parágrafo dividido): resultados da Fase I (DNA e polímeros policatiônicos sintéticos), resultados posteriores alegados pela fundação (litros a cerca de 10 mL, mais de 10 meses de uso, limpeza de restos de DNA), papéis dos parceiros, principal risco de engenharia, lacunas do relatório da NASA (sem identificá-lo) e a afirmação da equipe de que polímeros genéticos são a classe menos ambígua de bioassinatura. "O maior risco científico" virou "o principal risco científico" ("The main science risk"). Fonte: Fase II/ALF.
24. §38 (STASH): torpor como caminho promissor contra estresses psicológicos e físicos, inclusive lesões por radiação (atribuído); RESPYRS para a Estação Espacial Internacional e estações comerciais e lunares. "Ela mediria" virou "O equipamento mediria". Fonte: Fase II/STASH.
25. §43 (LEAP): as medições ajudariam a entender a variação da composição da pluma e a mecânica dos jatos. Fonte: Fase II/LEAP.
26. §46 (ThinkPlatform): comparação entre poucos robôs soldadores muito capazes e muitos agentes autônomos; efeito do tamanho sobre painéis, soldas e duração da obra. Fonte: Fase II/ThinkPlatform.
27. Contagem final: 48 parágrafos (limite de 50), todos entre 72 e 158 palavras.

### Contexto externo acrescentado

28. §28: a IKAROS se mantinha esticada pela rotação (busca: JAXA, reportagens de 2010; confiança alta).
29. §14: TMT expandido como "Telescópio de Trinta Metros" (nome do Thirty Meter Telescope; confiança alta; a sigla está no resumo do artigo).
30. §20: "sóis (dias marcianos)" e "Mach 0,25, um quarto da velocidade do som" (definições; confiança alta).

### Metadados

31. editorial.json, estimativa_palavras: 5681 → 6238 (número do validador).
32. editorial.json, fonte "Research and Technology Mission Directorate": endereço trocado de https://www.nasa.gov/rtmd/ para o canônico da página baixada, https://www.nasa.gov/directorates/rtmd/.
33. figuras.json, fig06: legenda suavizada (item 12).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (conhecimento consolidado ou confirmado em busca na apuração):
- História do NIAC: instituto de 1998 a 2007, retomado em 2011 (§6; busca na apuração: Wikipedia, relatório de 2009 das National Academies, NTRS).
- Keith Cowing como editor do Astrobiology.com (§3; o post é assinado por ele e traz a "Editor's note").
- Escala TRL de 1 a 9 e o significado dos níveis 1, 3, 5 e 9 (§6).
- Interferometria, linha de base, fase e coerência; ultravioleta barrado pelo ozônio (§8, §9).
- Contraste de cerca de dez bilhões entre uma estrela como o Sol e uma Terra em luz visível; coronógrafo; pétalas e ponto brilhante no centro da sombra de um disco (§11).
- 100 metros perto do comprimento de um campo de futebol; distância média da Lua de 384 mil km (§12).
- ELT de 39 m e GMT de 25,4 m, no Chile, em construção (§12; busca na apuração: ESO).
- Óptica adaptativa (§13); parsec de 3,26 anos-luz (§14).
- Mather: Nobel de Física de 2006 com George Smoot, pelo COBE; cientista sênior do James Webb (§15).
- Raios cósmicos galácticos, eventos de partículas solares, mitocôndrias e moléculas reativas de oxigênio (§16).
- Ar marciano com cerca de 1% da densidade do terrestre; Ingenuity de 1,8 kg, 72 voos até janeiro de 2024; ano marciano de cerca de 687 dias (§19).
- Número de Reynolds; origem possível do metano (§20, §21).
- Vênus: 464 °C, 92 bar, 96,5% de CO₂ (iguais à matéria de 16/12, 05-venus-rotacao-clima); condições perto das terrestres entre 50 e 60 km; nuvens entre cerca de 48 e 70 km (§22, §25).
- Eletrólise de óxido sólido; MOXIE com Hecht como pesquisador principal, 122 g de oxigênio entre 2021 e 2023 (§23; busca na apuração: NASA/JPL, setembro de 2023).
- Levantamento decenal das Academias Nacionais (§24).
- Fosfina relatada em 2020 na Nature Astronomy e depois contestada (§26).
- Pressão de radiação de cerca de 9 µN/m² a 1 UA; IKAROS (2010) e ACS3 (2024); Ulysses com assistência de Júpiter (§28, §30).
- Viking (1976) como últimas a testar vida atual, com resultados ambíguos (§32; o white paper arXiv:2507.16866 diz o mesmo).
- Fosfatos da espinha dorsal do DNA e do RNA; eletroforese capilar (§33, §34).
- Mars Life Explorer priorizado pelo levantamento decenal de 2022 (§36; busca na apuração).
- Torpor em esquilos-terrestres e preservação de osso e músculo em hibernantes; perda óssea de 1% a 1,5% por mês em astronautas (§37, §38).
- Encélado: cerca de 500 km, jatos vistos pela Cassini em 2005, oceano global, sal e orgânicos, gravidade de cerca de 0,11 m/s² (§41).
- Enceladus Orbilander como conceito de missão de grande porte, não aprovado (§43; busca na apuração).
- Coifa; órbita baixa até cerca de 2.000 km; massa da ISS; soldagem por feixe de elétrons no vácuo; Soyuz 6 e o Vulkan em 1969 (§44 a §46).

Confiança média (confirmado só por resumo de busca ou por conhecimento não conferido em fonte baixada):
- Teoria polieletrolítica do gene atribuída a Benner e Hutter, Bioorganic Chemistry, 2002 (§33; busca na apuração).
- Robô Salto criado na Universidade da Califórnia em Berkeley, onde Yim fez a pós-graduação (§42; busca na apuração).
- Mecanismo da CoFlow Jet, com sucção perto da borda de fuga e sopro perto da borda de ataque (§20; conhecimento do conceito, não descrito nas páginas baixadas, que só citam os microcompressores).
- IKAROS esticada por rotação (§28; resumo de busca, coerente com o que se sabe da missão).

## 4. Pendências para o editor humano

1. Absorvedor de ultravioleta de Vênus (§25): a página da equipe diz "roughly half the incident solar energy". A literatura costuma falar em cerca de metade do aquecimento solar no topo das nuvens ou da energia solar absorvida, e Vênus reflete a maior parte da luz que recebe; uma revisão de 2024 fala em "mais de 50% da energia solar que chega a Vênus". Mantido como enumeração da equipe; confirmado só por resumo de busca.
2. "Cover feature" da Nature Astronomy: que o artigo tenha sido capa da revista não foi confirmado; a matéria não diz isso. O "provou" da página foi mantido entre aspas e atribuído.
3. HOEE, inconsistências: o texto da Fase II diz 100 m e 170.000 km; a imagem da página (não usada) diz 99 m e 175.000 km; o artigo usa 99 m. A imagem e o artigo incluem o TMT; o texto da Fase II cita só ELT e GMT. A matéria usa os números do texto e cita os outros.
4. Qual Fase I de Mather originou esta Fase II (HOEE de 2022 ou ISEE de 2025): a página só diz "our Phase I". A matéria cita as duas sem decidir.
5. STASH: 4 °C na Fase I (2024) e 5 °C na Fase II; a matéria usa 5 °C e registra a diferença.
6. Trocas de responsável, registradas sem explicação: Vênus (Sara Seager na Fase I de 2022, Christopher Carr na Fase II); ThinkPlatform (Frank Tybor na página e na lista de 2025, Ryan Benson no comunicado de janeiro de 2025 e no crédito da ilustração da Fase I, Dakota Labine na Fase II).
7. ALF: o comunicado diz que todos concluíram a Fase I, mas a página da Fase II do ALF não cita o título da Fase I. A matéria diz que a página de 2024 de Steven Benner, da mesma fundação, já propunha um sistema chamado ALF, sem afirmar que é a origem; dois white papers de 2025 (não revisados por pares) atribuem o nível 4 do ALF ao apoio do NIAC. Decisão editorial.
8. MAGGIE: "179 km por carga completa da bateria, a cada 7,6 sóis" é leitura literal de "The range of MAGGIE for a fully charged battery per 7.6 sol is 179 km"; a conta 16.048 / 179 × 7,6 ≈ 681 sóis fica perto de um ano marciano (cerca de 669 sóis), mas a página não explica o ciclo. Os 16.048 km (2024) e os mais de 40.000 km (2026) são estimativas de fases diferentes.
9. Alegações das equipes sem publicação citada: dados de prova de conceito do MitoMars; resultados posteriores à Fase I do ALF; "primeira soldagem robótica no espaço" da ThinkOrbital em maio de 2024 (não confirmada); números econômicos da ThinkOrbital; desempenho da fita.
10. Inferências e contas da reportagem: teto somado de US$ 8,25 milhões; turma de onze como a maior das listas de 2022 a 2026; 35 projetos de Fase II e 2 de Fase III nessas listas; classificação dos oito destacados em quatro de vida ou habitabilidade, dois de saúde e dois de astronomia e ciência planetária.
11. "NASA's latest search-for-life report" (ALF) e a "missão precursora de habitabilidade" (Vênus) não foram identificados, por instrução da ficha.
12. Figuras: nenhuma tem licença aberta declarada; uso como reprodução jornalística com crédito. As fotos da Fase I do STASH (fig09 e fig10) não têm data na página. A fig11 traz a inscrição "Adapted from" com assinatura de artista, não nomeada. A fig08 tem peças numeradas não explicadas pela página. A leitura das setas roxas da fig06 é inferência.
13. Endereços que não abriram ou não foram abertos: go.nasa.gov (host não liberado; não tentado); astrobiology.com (não aberto por instrução; usada a cópia salva antes da produção); texto integral da Nature Astronomy (pago; só resumo e metadados).
14. Versão conferida: comunicado da NASA publicado em 18/12/2026 às 15h42 UTC (modificado dois segundos depois); páginas da Fase II de 18/12/2026; post do Astrobiology.com de 21/12/2026. Páginas institucionais podem ser atualizadas depois desta checagem.
15. Mudanças de nome e endereço das instituições, registradas nas páginas: Coflow Jet, LLC (2024) e Coflow Jet Aerospace Inc. (2026); Fauna Bio em Newark (2024) e em Emeryville (2026); Hecht no MIT (2025) e no Planetary Science Institute (2026).

## 5. Contas refeitas

- Teto da rodada: 11 × US$ 750.000 = US$ 8.250.000 = US$ 8,25 milhões (máximo possível).
- Fase I de 2026: 18 × US$ 175.000 = US$ 3.150.000, coerente com o total de US$ 3,2 milhões do comunicado de julho.
- Conversão do MAGGIE: 40.000 km ÷ 1,609344 km/milha = 24.854,8 milhas ≈ 24.855 milhas (confere com o comunicado).
- 40.000 km diante da circunferência equatorial da Terra (40.075 km): 40.000 ÷ 40.075 = 0,998, "quase a circunferência".
- Circunferência equatorial de Marte: 2 × π × 3.396,2 km = 21.339 km; 40.000 ÷ 21.339 = 1,87, "perto de 1,9 vez".
- Coerência do AeSI: atmosfera com "poucos milissegundos" (2 a 5 ms); 10 s ÷ 5 ms = 2.000; 100 s ÷ 2 ms = 50.000; daí "de milhares a dezenas de milhares de vezes".
- Distância da sombra do HOEE: 170.000 ÷ 384.400 = 0,44 da distância média da Lua (a matéria dá os dois números, sem a razão).
- Parsec: 1 pc = 3,26 anos-luz; 16 anos-luz ÷ 3,26 = 4,9 pc ("alguns parsecs" é a expressão da revista).
- Pressão de radiação: 2 × 1.361 W/m² ÷ 299.792.458 m/s = 9,08 × 10⁻⁶ N/m² ≈ 9 µN. Peso equivalente: 9,08 × 10⁻⁶ N ÷ 9,81 m/s² = 9,3 × 10⁻⁷ kg ≈ 0,93 mg. Grão de quartzo de 1 mm de diâmetro: (4/3) × π × (0,05 cm)³ × 2,65 g/cm³ = 5,24 × 10⁻⁴ cm³ × 2,65 g/cm³ ≈ 1,4 mg; ordem de grandeza de "um grão de areia grossa".
- ALF: 3 L = 3.000 mL; 3.000 mL → 1 mL dá fator 3.000 (confere com "3000x or more"); 1 mL ÷ 0,05 mL por gota ≈ 20 gotas.
- Salto em Encélado: com a mesma velocidade de partida, h ∝ 1/g; h na Terra = 90 m × (0,113 ÷ 9,81) = 90 × 0,0115 = 1,04 m, "cerca de 1 metro".
- Gravidade de Encélado: 0,113 ÷ 9,81 = 1,15%, "pouco mais de 1%".
- ThinkPlatform: 2.000 t ÷ cerca de 420 t (massa da ISS) = 4,8, "quase cinco vezes".
- Turmas de Fase II nas listas: 5 (2022) + 6 (2023) + 6 (2024) + 7 (2025) + 11 (2026) = 35; antes de 2026, de 5 a 7 por ano. Fase III: 1 (2022, Dubill) + 1 (2024, Rothschild) = 2; nenhuma em 2023, 2025 e 2026.
- Datas: de 18 a 21 de dezembro, três dias; de 1976 a 2026, 50 anos ("meio século").
- MAGGIE, coerência interna da proposta de 2024: 16.048 km ÷ 179 km = 89,7 ciclos; 89,7 × 7,6 sóis = 681 sóis, perto de um ano marciano de cerca de 669 sóis (ver pendência 8).
- Mach 0,25 = 25% da velocidade do som local, "um quarto".
- Destaques do Astrobiology.com no HTML do post: 8 itens em negrito e itálico (AeSI, HOEE, MitoMars, MAGGIE, retorno de amostras de Vênus, ALF, STASH, LEAP) e 3 em cinza (EVE, vela de fita, ThinkPlatform); 8 + 3 = 11.

## 6. Figuras

Todas as imagens foram abertas e comparadas com a legenda original e com a legenda em português. Nenhuma legenda cita outra figura pelo número. Os créditos seguem o formato da ficha, com a licença.

- fig01 (montagem do comunicado): sete painéis na ordem do crédito original (vela de fita, ThinkPlatform, MAGGIE, AeSI, MitoMars, HOEE, Vênus); legenda e texto alternativo conferem. Marcador depois do §3, antes do §4, que descreve a montagem. Posição correta.
- fig02 (AeSI): telescópios sobre plataformas com rodas, feixes paralelos e ligações no solo; confere. Marcador depois do §8 (interferometria), antes do §9 (Fase I do AeSI). Posição correta.
- fig03 (MitoMars): coleta de sangue na Terra, mitocôndria num quadro, astronauta com pontos vermelhos, seringa, Lua e Marte; confere e agora bate com a correção do §17 (isolamento antes da exposição e transplante na viagem). Marcador depois do §17. Posição correta.
- fig04 (MAGGIE): dois painéis e detalhe de simulação com escala "Mach"; confere. Marcador depois do §20, antes do §21, que explica o detalhe. Posição correta.
- fig05 (Vênus): balão com gôndola e foguete, outro foguete subindo rumo a uma nave em órbita, rótulos "Solid Sampler", "Liquid Sampler" e "Gas Sampler"; confere. Marcador depois do §26, antes do §27, que descreve a ilustração. Posição correta.
- fig06 (vela de fita): Sol, ondas e setas amarelas, fita estriada inclinada, setas amarelas saindo para a direita, pequenas setas roxas ao longo da fita e um círculo roxo com seta na ponta de baixo (não interpretado). Legenda suavizada (item 12). Marcador depois do §29, antes do §30, que comenta o esquema. Posição correta.
- fig07 (ALF): fluxograma com as caixas descritas na legenda e um módulo de pouso ao fundo; confere ("EDPM Stack" tratado como a pilha de eletrodiálise, como na página). Marcador depois do §33, antes do §34, que apresenta o fluxograma. Posição correta.
- fig08 (STASH, desenho técnico): peças numeradas de 1 a 7, sem explicação na página; a legenda não as interpreta. Marcador depois do §37, que menciona o desenho. Posição correta.
- fig09 (foto real, esquilo-terrestre em infravermelho): confere com a legenda original (janela de observação no alto à esquerda, furos de circulação ao fundo); a legenda diz que é da fase anterior, em laboratório na Terra. Marcador depois do §38, antes do §39, que retoma a foto. Posição correta.
- fig10 (foto real, RESPYRS no SABL): unidade de alumínio numa gaveta aberta da unidade maior, com painel de conectores; confere. Marcador depois do §39, antes do §40, que descreve o teste. Posição correta.
- fig11 (LEAP): robô em forma de roda com perna, trajetórias em arco verdes e azuis, cones coloridos sobre o gelo, jato ao fundo, Saturno à direita, inscrição "Adapted from" com assinatura não nomeada; confere. Marcador depois do §42, antes do §43, que descreve a ilustração. Posição correta.
- fig12 (ThinkPlatform): nave com esfera branca, módulo cilíndrico e quatro painéis solares sobre a Terra; a legenda não afirma que a imagem mostre o estaleiro. Marcador depois do §44. Posição correta.

## 7. Rodadas finais

Auditoria final feita em 22 de dezembro de 2026, depois da revisão de texto, contra o comunicado da NASA, a republicação do Astrobiology.com e as páginas da apuração (Fase II e Fase I de cada projeto, listas de seleção, comunicado de julho de 2026).

### 7.1 Numeração das seções anteriores

Os "§N", as contagens (6.238 palavras, 48 parágrafos) e as posições das figuras citados nas seções 1 a 6 são os da versão conferida na checagem, antes da revisão de texto. A revisão dividiu em dois o parágrafo do MAGGIE que começava pelo detalhe colorido da ilustração: o §21 da checagem virou os §21 e §22 atuais. Do §22 da checagem em diante, a numeração atual é a antiga mais 1 (o §25 da pendência 1 é hoje o §26; o §41 do item 8 é o §42; o §44 do item 13 é o §45). Os marcadores de figura continuam nos mesmos pontos do texto; na numeração atual, ficam depois dos §3, §8, §17, §20, §27, §30, §34, §38, §39, §40, §43 e §45.

### 7.2 O que a revisão de texto mudou e a conferência dessas frases

A comparação parágrafo a parágrafo entre a cópia da versão conferida e a versão revisada mostra que a revisão mexeu nos 48 parágrafos: divisão de frases longas, troca de ordem, sinônimos ("publicou" por "divulgou", "realce" por "destaque", "cerca de" por "uns", "perto de" ou "aproximadamente"), definições em meia frase e uma divisão de parágrafo (§21 e §22 atuais). Cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi conferido contra a fonte:

- §8 (AeSI): "Os proponentes estimam tempos de coerência [...] de 10 a mais de 100 segundos" e "Pela conta da reportagem, são de milhares a dezenas de milhares de vezes mais longos" conferem com a Fase II/AeSI ("instrumentally driven 10-100+ seconds vs. the atmospheric limit of a few milli-seconds") e com a conta da seção 5.
- §10 (AeSI): MUDOU DE SENTIDO e foi corrigido. A checagem tinha "detalhar o papel de astronautas e robôs"; a revisão pôs "definir o papel de astronautas e robôs". A página diz "detailing the role of Artemis and optimizing the mix of humans and robots for deployment and servicing". Ficou: "detalhar o papel do Artemis e a melhor combinação de astronautas e robôs na montagem e na manutenção". O "fotografar a superfície de estrelas" (antes "resolver") confere com "resolve the surfaces of stars" num instrumento de imageamento.
- §12 (HOEE): "Segundo a equipe" virou "Segundo o resumo do projeto"; 100 m, 170 mil km, ELT de 39 m, GMT de 25,4 m, 16 anos-luz, um minuto e os números da ilustração (99 m, 175 mil km) conferem. "Telescópio Gigante Magalhães" virou "Telescópio Gigante de Magalhães".
- §14 e §15 (HOEE): "Em vez de observações, apresenta o desempenho previsto por modelos" mantém a suavização do item 4; 99 m, TMT, parsec de 3,26 anos-luz, Fases I de 2022 e 2025, 35 a 100 m e 1.700 kg conferem.
- §17 e §18 (MitoMars): atribuições reorganizadas ("diz o resumo", "Outra vantagem alegada é a duração", "É uma alegação da equipe, que não cita artigo publicado"); "mitocôndrias do próprio astronauta" virou "de cada astronauta", fiel a "isolated from each individual pre-exposure". A frase sobre remédios de moléculas pequenas confere com "Unlike small molecule pharmaceuticals, the mitochondria integrate into target cells restoring functions long term".
- §19 a §22 (MAGGIE): "A equipe calcula" virou "Pelo resumo do projeto"; 1%, 1,8 kg, 72 voos, 14 m, 153 kg, mais de 40 mil km, 24.855 milhas, 687 dias, "quase uma volta à Terra pelo equador e perto de 1,9 volta em Marte", 1.000 m, Mach 0,25, 179 km, 7,6 sóis, 16.048 km, níveis de maturidade 2 e 3 e as quatro investigações conferem. "Asa de perfil grosso, com espessura igual a 21% da corda" é fiel a "airfoil of 21% thickness". A ressalva sobre a integração passou do §20 para o §21 e se liga ao plano da Fase II por "Por isso"; a relação de causa confere com a página ("the system lacks integration and coupling as a cohesive whole" seguido de "The objective of the proposed Phase II work is to demonstrate the feasibility of the fully integrated MAGGIE system"). "Dínamo do núcleo, o motor do antigo campo magnético global de Marte" é definição correta.
- §23 (Vênus): acréscimo da revisão, "92 bar de pressão, mais de 90 vezes a do nível do mar na Terra"; conta refeita: 92 ÷ 1,013 = 90,8, confere. "Como o CO₂ é um gás pesado" (antes "mais denso que o ar") está correto.
- §24 e §25 (EVE): "Hecht já fez algo parecido em outro planeta" e a frase do MOXIE (122 g, 2021 a 2023) repetem o contexto externo da seção 3; "umas 50 horas" confere com a Fase I/EVE ("~50 hr night-time traverse"); "gás presente na atmosfera venusiana" confere ("SO2 contamination from the Venus atmosphere").
- §27 (Vênus): acréscimo da revisão, "gás que na Terra vem de micróbios e de processos industriais", sobre a fosfina; contexto externo consolidado, confiança alta. A citação "um resultado de baixa probabilidade, mas transformador" ficou numa frase própria e continua atribuída ao grupo; "a química que existiria ali sem nenhuma vida" define bem o fundo não biológico.
- §28 (Vênus): frases divididas, com a atribuição mantida ("diz ter testado", "Diz também ter voado"); 1 g, 45 a 60 km e 70 km conferem com a Fase I de 2022.
- §29 a §32 (vela de fita): "uns 9 micronewtons", IKAROS (2010), ACS3 (2024), Ulysses e a Fase III de Amber Dubill em 2022 conferem. "A equipe afirma" virou "A página afirma ainda", e a página é a da Fase I citada na frase anterior, que diz "the operational state is inherently stable" e "zig-zag packing or roll-up": confere. "Defesa planetária, o desvio de asteroides que ameacem a Terra" é definição correta.
- §33 a §37 (ALF): atribuições ("conta a equipe", "lembra a página", "Numa comparação da reportagem", "Para o grupo"), números (menos de 1 mL, 3.000 vezes, 3 L, cerca de 1 mL de cada fração, umas vinte gotas, 10 mL, mais de 10 meses, níveis 4 e 5) e definições acrescentadas (agnóstico, polímero linear, polieletrólito, microfluídica, bioassinatura) conferem com a Fase II/ALF. O §37 passou a dizer que o comunicado afirma que os onze concluíram a Fase I e que o resumo do ALF não diz de qual: é a inconsistência (e) já registrada, agora explícita no texto.
- §38 a §41 (STASH): 1% a 1,5% por mês, 5 °C e 4 °C conferem; "O risco de trombose, os coágulos dentro dos vasos, continua sem solução, escreve a equipe" é fiel a "thrombosis risk remains unmitigated"; "nunca foi examinado fora da Terra" é fiel a "nor has it been studied in space"; "oferece a proteção esperada" é fiel a "provides the anticipated protection"; "RIDGE, iniciais em inglês de" confere.
- §42 a §44 (Encélado e LEAP): 500 km, 2005, 0,11 m/s², 90 m, 170 m e cerca de 1 m conferem; "Segundo o comunicado" virou "Para a NASA", fiel a "The concept would help investigate the moon's chemistry and potential habitability"; a citação final segue atribuída a Yim e colegas.
- §45 a §47 (ThinkPlatform): "Toda nave lançada inteira cabe na coifa" virou "Toda nave montada na Terra precisa caber na coifa", mesmo sentido; "Em casos de grande volume" virou "Em missões de grande porte" ("large-volume mission cases"); 20% a 40%, cerca de 500 t, 200 e 2.000 t, cerca de 30%, 2.000 km e "quase cinco vezes" conferem; "o Vulkan, que soldava com feixe de elétrons, entre outros métodos" confere com o contexto externo da seção 3.
- §48 e §49: "a reportagem contou 35 projetos escolhidos para a Fase II e só dois para a fase final" confere com a seção 5; o fecho não traz dado novo.

Resultado: a revisão não alterou nenhum número, nome, data ou citação; uma frase mudou de sentido (§10) e foi corrigida. O contexto externo que a revisão trouxe (pressão de Vênus diante da terrestre, origem da fosfina na Terra e definições de meia frase) é de confiança alta.

### 7.3 Auditoria da postagem curta e do kit

post-blog.md e kit.json foram feitos depois da checagem e conferidos agora, frase a frase, contra a matéria e a fonte: lide sem "segundo um novo estudo" e sem linha da revista (não há artigo), datas de 18 e 21 de dezembro, oito destacados como recorte do editor do Astrobiology.com, estudos financiados e não missões aprovadas, conta do teto de US$ 8,25 milhões atribuída à reportagem (mais que o dobro dos US$ 3,2 milhões da Fase I de julho: 8,25 ÷ 3,2 = 2,6), citação curta de Cavolowsky com aspas curvas e atribuída ao comunicado, 100 m, 170 mil km ("menos da metade do caminho até a Lua": 170 ÷ 384 = 0,44), 16 anos-luz, 50 a 60 km, 40 mil km, 3 L e cerca de 2 mL no total (1 mL de cada fração; menos de meia colher de chá, que tem uns 2,5 mL), 90 m e cerca de 1 m, 5 °C, 35 e 2. Palavra-chave (NIAC) e as quatro secundárias aparecem no texto; título SEO com 69 caracteres, alternativos com 66 e 71, meta-descrição com 144; o "Saiba mais" é igual ao url_principal de fonte.json; o briefing aponta os parágrafos certos (antes do 1, do 11 e do 14). Correções:

1. post-blog.md, Mather: "quer achar água e oxigênio" → "quer procurar água e oxigênio" (o comunicado diz que os telescópios poderiam analisar planetas em busca desses sinais; "achar" prometia resultado).
2. post-blog.md, HOEE: "que veriam uma exo-Terra a 16 anos-luz" → "que veriam uma exo-Terra, planeta parecido com o nosso, a 16 anos-luz" (termo sem explicação na postagem).
3. post-blog.md, ThinkPlatform: "naves grandes demais para caber num foguete" → "naves grandes demais para serem lançadas inteiras" (mesma suavização do item 13 da seção 2).
4. kit.json, meta-texto, primeiro parágrafo: "pela ligação com a astrobiologia" → "pela ligação com a astrobiologia e a biologia espacial" (a nota do editor fala nas duas áreas).
5. kit.json, seo.contagem_palavras: 829 → 834 (número do validador depois das correções; contagem_paragrafos segue 18).

Metadados conferidos e corrigidos:

6. fonte.json, citacao_completa: título do Astrobiology.com entre aspas retas → aspas curvas.
7. editorial.json, papel da fonte "MitoMars, Fase I de 2025": "ideia original de transplantar mitocôndrias do próprio astronauta antes da exposição" → "ideia original de isolar e guardar mitocôndrias de cada astronauta antes da exposição, para transplantá-las durante a viagem" (mesma ambiguidade corrigida na matéria pelo item 2 da seção 2).
8. editorial.json, estimativa_palavras: 6238 → 6525 (número do validador; a revisão de texto já tinha gravado 6519, e a correção do §10 somou 6 palavras).

Sem mudança necessária: tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas, sem repetição; veiculo_curto ("NASA · comunicado do NIAC") e licenca_curta presentes e publicáveis; créditos das doze figuras no formato da ficha, com autor, ano (exceto as duas fotos do STASH, que a ficha manda não datar), NASA NIAC e a licença ("reprodução para fins jornalísticos"); nenhuma legenda cita figura pelo número; nenhum caminho de máquina nem anotação de trabalho nos arquivos da pasta (o dossiê cita a ficha de apuração pelo nome, como nas edições anteriores).

### 7.4 Alterações finais sem nova conferência

Nenhuma. As correções desta rodada (§10 da matéria, itens 1 a 8 acima) foram conferidas contra a fonte antes de gravar e passaram pelo validador; depois delas, só se acrescentou esta seção. Nenhuma pendência nova surgiu; a seção 4 continua valendo, com a numeração de parágrafos explicada em 7.1.

Estado final: reportagem com 6.525 palavras, 49 parágrafos e 12 figuras; postagem com 834 palavras e 18 parágrafos no corpo, 841 palavras contando tudo o que o editor vai colar (corpo, intertítulo de 4 palavras e "Saiba mais" de 3; sem linha da revista, por não haver artigo); validadores fonte, figuras, matéria, editorial, kit e postagem (com --sem-artigo) aprovados, sem erro e sem aviso.

Revisão final da edição: aplicados os achados confirmados pela revisão final da edição, cada um conferido de novo na fonte antes de gravar. (1) editorial.json, linha_fina: “Cada estudo do NIAC recebe até US$ 750 mil em dois anos” → “Cada uma das onze recebe até US$ 750 mil em dois anos” (o teto é só da Fase II, original_nasa.txt, linha 60, “up to $750,000 each over two years”; a Fase I recebe até US$ 175 mil em nove meses, release_niac2026_fase1.txt, linha 33; a linha fina fica com 145 caracteres). (2) post-blog.md, AeSI: “Sem ar para desafinar o conjunto, ele faria imagens muito detalhadas de estrelas e buracos negros, diz o comunicado” → “Sem ar, o coro desafina menos, e o comunicado fala em imagens muito detalhadas de estrelas e buracos negros” (o comunicado, linha 66, tira a nitidez de “multiple coordinated telescopes” e não fala de ar; a falta de atmosfera dá tempos de coerência mais longos, estudo_01_aesi.txt; mesmas 19 palavras). (3) post-blog.md, LEAP: “pulos estimados em até 90 metros de altura, impulso que na Terra daria cerca de 1 metro” → “pulos verticais estimados em até 90 metros, equivalentes a 1 metro na Terra, pela conta da reportagem” (o equivalente terrestre é conta da redação, seção 5, 1,04 m; fase1_leap.txt, linha 46, só dá “90 m vertically”; mesmas 18 palavras). (4) materia.md §15 e post-blog.md: “Centro de Voos Espaciais Goddard” → “Centro de Voo Espacial Goddard”; materia.md §37 e post-blog.md: “Centro de Pesquisas Ames” → “Centro de Pesquisa Ames” (grafia da 04 e da 08 desta edição e do resto do site, para “NASA Goddard Space Flight Center”, estudo_01_aesi.txt, linha 37, e “NASA Ames Research Center”, estudo_03_mitomars.txt, linha 38; contagens iguais). (5) kit.json, cena do briefing 1: “flutuando no espaço negro diante de uma estrela brilhante parcialmente encoberta pela borda, com a Terra em fase crescente ao fundo” → “vista em ângulo oblíquo no espaço negro, alinhada entre uma estrela brilhante distante, num canto, e a Terra em fase crescente, no canto oposto” (a cena antiga punha a estrela e a Terra do mesmo lado da sombra; no conceito, a sombra fica entre a estrela-alvo e os telescópios, estudo_02_hoee.txt, “casts a precision shadow of a target star onto the telescope”, como no painel do HOEE da fig01; a cena continua numa frase só, como pede o prompt 03 para cada imagem do briefing, com 50 palavras, o teto por frase: para caber, saíram “flutuando” e “da cena”, sem perder informação). (6) editorial.json, fonte do arXiv:2508.02746: “Temby, Spacek e outros” → “Temby e Spacek”; dossie.md, item 34 da lista 0.4 e seção 4.3: “Christopher Temby, Jan Spacek e outros” → “Christopher Temby e Jan Spacek” e “(Temby, Spacek e outros, agosto de 2025)” → “(Temby e Spacek, agosto de 2025)” (o white paper tem só dois autores, nas metatags citation_author da página do arXiv e no cabeçalho do PDF). (7) editorial.json, papel da fonte do LEAP, Fase I de 2025: “90 metros na vertical e 170 metros na horizontal” → “90 metros na vertical ou 170 metros na horizontal” (fase1_leap.txt, linha 46, “90 m vertically or 170 m horizontally”). (8) figuras.json, créditos da fig09 e da fig10: acrescentado “(página da Fase I do STASH, de 2024; foto sem data)” antes da licença (a página é de 4 de janeiro de 2024, fase1_stash.txt, linha 2, e fotos/LEIAME.txt, itens 8a e 8b, diz que as fotos entraram depois, em data não informada; o ano é o da página, não o da foto, como manda a ficha; os dois avisos de crédito do confere_edicao.py sumiram, e fica superada a ressalva da 7.3 sobre as duas fotos sem ano). (9) figuras.json, alt da fig07: “sobre foto de terreno marciano com um módulo de pouso ao fundo” → “sobre ilustração de terreno marciano com um módulo de pouso ao fundo e o subsolo em corte, em camadas” (a legenda original da NASA diz “Artist illustration”, e a imagem mostra o subsolo em corte). Nenhum achado confirmado ficou de fora; as páginas geradas (index.html e kit.html da matéria, capa e edicao-completa.html) dependem da remontagem do site.

Estado final: reportagem com 6.525 palavras, 49 parágrafos e 12 figuras; postagem com 834 palavras e 18 parágrafos no corpo, 841 palavras contando tudo o que o editor vai colar (corpo, intertítulo de 4 palavras e “Saiba mais” de 3; sem linha da revista, por não haver artigo); validadores fonte, figuras, matéria, editorial, kit e postagem (com --sem-artigo) aprovados, sem erro e sem aviso; confere_edicao.py sem erro e sem aviso para esta matéria; as três cenas do briefing têm uma frase cada.
