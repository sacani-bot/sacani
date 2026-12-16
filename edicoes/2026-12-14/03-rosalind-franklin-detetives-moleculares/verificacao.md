# VERIFICAÇÃO — matéria 03 (ensaio do laboratório do rover Rosalind Franklin em Turim) · edição de 14 de dezembro de 2026

Checagem feita em 16 de dezembro de 2026 contra o texto da ESA republicado pelo Astrobiology.com em 14 de dezembro de 2026 (texto e HTML baixados em 16/12/2026), contra as seis fotos e legendas originais e contra as páginas complementares da ESA listadas no dossiê; "p. 1" é a página única do texto republicado (não há artigo científico), "§N" é o parágrafo da fonte na numeração do dossiê (§1 a §28) e "§N da matéria" conta os parágrafos de texto da matéria, sem os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 225 afirmações conferidas (números, datas, nomes, cargos, instituições, instrumentos, 11 citações diretas, relações de causa e efeito e 9 contas ou comparações do cotidiano).
- figuras.json: 6 itens, cerca de 30 afirmações (legenda, texto alternativo, crédito e posição de cada marcador), com as seis imagens abertas e comparadas às legendas originais.
- editorial.json e fonte.json: cerca de 35 afirmações (título, linha fina, chamada, 12 fontes com endereço e data conferidos no endereço canônico de cada página baixada, autoria, veículo, licença).
- Total aproximado: 290 afirmações.
- Saldo: nenhum número, data ou nome trocado; nenhuma frase sugere pouso real, amostra de Marte ou resultado científico marciano. Foram corrigidos 9 erros e imprecisões, 6 suavizações, 2 acréscimos de completude e precisão, 3 ajustes de legenda e 1 metadado. Nenhum contexto externo novo precisou ser removido.
- As 11 citações diretas foram comparadas frase a frase com o original; 10 estavam fiéis e 1 recebeu ajuste de tradução (item 7).
- Validadores, depois das correções: `validar.py materia` APROVADO (5497 palavras, 44 parágrafos, 6 figuras, 0 erro, 0 aviso); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO. `estimativa_palavras` regravado em editorial.json: 5456 → 5497.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §41 da matéria. Estava: "Os comandos vinham de cerca de 100 cientistas e engenheiros instalados no ROCC, a uns 1.200 quilômetros dali". Ficou: "O exercício reuniu cerca de 100 cientistas e engenheiros de toda a Europa, e os comandos vinham da equipe científica instalada no ROCC, a uns 1.200 quilômetros dali". Motivo: a ESA diz que o treino reuniu "around 100 scientists and engineers from across Europe" e que havia operadores em campo, na Espanha; não diz que os 100 estavam no ROCC. Fonte: ESA, "European rover trains for Mars in the desert", 9 out. 2026.
2. §43 da matéria. Estava: "Segundo a FAQ da ESA, o orbitador já retransmite a maior parte dos dados [...] e tem reservas de combustível compatíveis com mais três décadas de operação". Ficou: "Segundo a FAQ da ESA, com informações do início de 2024, o orbitador retransmitia [...] e tinha reservas [...]". Motivo: a FAQ declara responder ao "current status (as of early 2024)"; o presente do indicativo apresentava como atual um dado de quase três anos atrás. Fonte: ESA, "FAQ: The 'rebirth' of ESA's ExoMars Rosalind Franklin mission".
3. §29 da matéria. Estava: "Em setembro, num treino de campo na Espanha, a ESA descreveu a mesma rotina". Ficou: "Ao relatar um treino de campo feito em setembro na Espanha, a ESA descreveu a mesma rotina". Motivo: o treino foi em setembro, mas o relato da ESA é de 9 de outubro de 2026. Fonte: ESA, 9 out. 2026.
4. §4 da matéria. Estava: "A fase ensaiada tem nome de versão de software." seguido da fala de Vago "É aí que começamos [...]". Ficou: "A fase ensaiada, que começa quando o laboratório de bordo é aberto pela primeira vez em Marte, tem nome de versão de software." Motivo: na fonte, "This is when we start" vem logo depois da frase sobre a primeira exposição da ALD à atmosfera; na matéria, o "aí" da fala ficava sem antecedente e a citação, fora do contexto. Fonte: p. 1, §8 e §9.
5. §3 da matéria. Estava: "o exercício dispensou até a parte motorizada". Ficou: "o exercício dispensou até os deslocamentos do rover". Motivo: o que a fonte diz é que Amalia não precisou se mover ("No driving"); os mecanismos do laboratório funcionaram ("Amalia executed the commands"). Fonte: p. 1, §5, §17 e legenda da Foto 2.
6. §19 da matéria. Estava: "o recorde de frio já medido na superfície da Terra, na Antártida, fica perto de 89 graus negativos". Ficou: "o recorde oficial de frio da Terra, medido em 1983 na estação de Vostok, na Antártida, é de 89,2 graus negativos". Motivo: "na superfície" é impreciso (há estimativas por satélite mais baixas, que não contam como recorde oficial); o valor oficial da Organização Meteorológica Mundial é −89,2 °C, em Vostok, em 21 de julho de 1983. Contexto externo, conferido por busca.
7. §29 da matéria (citação de Ligeza). Estava: "Mesmo quando temos um plano, sempre há ajustes a fazer." Ficou: "Mesmo que tenhamos um plano, sempre há ajustes a fazer." Motivo: tradução fiel de "Even if we have a plan". Fonte: p. 1, §18.
8. §27 da matéria. Estava: regolito é a camada que "cobre a rocha firme de um corpo sem solo biológico, como a Lua ou Marte". Ficou: "que cobre a rocha firme de corpos como a Lua ou Marte". Motivo: o termo regolito também se aplica à Terra; a restrição a corpos "sem solo biológico" era imprecisa. Contexto externo.
9. figuras.json, fig03. Estava: "para a Gaveta do Laboratório Analítico (ALD) do rover gêmeo, em Turim." Ficou: "para a Gaveta do Laboratório Analítico (ALD) do rover, em foto divulgada pela ESA com o relato do ensaio." Motivo: a legenda original ("Delivery of samples from the tip of the drill to the rover's analytical laboratory drawer. Credits: ESA") não diz que a foto é do gêmeo nem que foi feita em Turim. Fonte: p. 1, legenda da Foto 3.

### Suavização

10. §10 da matéria. Estava: "O rover pesa 300 quilos na Terra, segundo a agência". Ficou: "O rover tem cerca de 300 quilos, segundo a agência". Motivo: a ESA dá 300 kg (texto de 12 out. 2026), 310 kg (página da missão) e 290 kg (texto de 2021, sobre o modelo de testes). A conta de 100 quilos sobre as rodas foi mantida.
11. §18 da matéria. Estava: coreografia "para que cada instrumento receba exatamente a porção de que precisa". Ficou: "para que os instrumentos possam fazer seu trabalho". Motivo: tradução fiel de "to make sure that the instruments can do their job". Fonte: ESA, vídeo "Sample processing", 3 out. 2025.
12. §31 da matéria. Estava: "cada sol comporta um único ciclo de planejamento". Ficou: "cada sol costuma comportar um único ciclo de planejamento". Motivo: afirmação absoluta de contexto externo; é a regra geral das missões em Marte, não uma lei.
13. §33 da matéria. Estava: "as manchas claras e escuras correspondem a grãos com comportamentos espectrais diferentes". Ficou: "as diferenças de brilho e de tom sugerem grãos com comportamentos espectrais diferentes". Motivo: leitura da imagem feita pela reportagem; a legenda original não explica as cores.
14. §38 da matéria. Estava: "quando a superfície marciana se parecia mais com a da Terra jovem". Ficou: "quando as condições na superfície marciana se pareciam mais com as da Terra jovem". Motivo: fidelidade a "when conditions on the surface of Mars were more like those on infant Earth". Fonte: ESA, vídeo "Sample processing", 3 out. 2025.
15. §41 da matéria. Estava: "O Mini-Sim#6 integra uma sequência de treinos que se intensificou em 2026." Ficou: "O Mini-Sim#6 se soma a outros treinos que a ESA divulgou em 2026." Motivo: nenhuma fonte compara a frequência dos treinos de 2026 com a dos anos anteriores.

### Completude

16. §1 da matéria. Estava: "O rover verdadeiro continua na mesma cidade, dentro de uma sala ultralimpa, à espera de um lançamento previsto para 2028." Ficou: "[...] numa sala ultralimpa onde passa por reforma e testes, à espera de um lançamento previsto para 2028." Motivo: a fonte diz que a Thales Alenia Space está "refurbishing, integrating and testing" o rover; o lide já deixa claro que o rover não está parado nem em Marte. Fonte: p. 1, §27.
17. §41 da matéria. Estava: "O próximo teste de campo, no verão europeu de 2027, deve incluir o TGO." Ficou: "[...] deve acrescentar desafios envolvendo o orbitador TGO." Motivo: fidelidade a "new challenges from Mars orbit involving the ExoMars Trace Gas Orbiter". Fonte: ESA, 9 out. 2026.

O inventário de dados do dossiê foi comparado item a item com a matéria: todos os dados concretos da fonte (50 pessoas, novembro, ROCC, Amalia, Mini-Sim#6, sexto da série, 60 metros, cerca de 20 dias, ALD, Science.0, amostra testemunha de sílica, medidas imitadas em laboratório com instrumentos equivalentes, MicrOmega, RLS, MOMA e MOMA LDMS, CLUPI, PanCam HRC, Enfys, sóis 26 a 30, dois turnos e funções, incertezas do ensaio, imagem de cerca de 5 mm, uma semana de trabalho, composição identificada, lições, Oxia Planum, reforma em Turim, próxima simulação de perfuração profunda, quatro autores e seus cargos) estão na matéria. O único detalhe deixado de fora de propósito é o percurso literal da amostra testemunha (ver pendência 3).

### Contexto externo acrescentado

Nenhum. A única mudança em contexto externo foi a precisão do recorde de frio (item 6).

### Metadados

18. figuras.json, fig04. Estava: "a equipe científica concluiu que se tratava de material basáltico [...]". Ficou: "a equipe científica identificou como principais componentes material basáltico [...]". Motivo: a fonte fala em "main components" (p. 1, §24).
19. figuras.json, fig05. Estava: "grãos de interesse escolhidos pela análise espectral automática". Ficou: "grãos de interesse identificados pela análise espectral automática". Motivo: tradução fiel de "identified by automatic onboard spectral analysis" (legenda da Foto 5).
20. figuras.json, fig06. Estava: "painéis com paisagem marciana ao fundo". Ficou: "painéis com paisagem marciana na parede lateral". Motivo: na foto, os painéis estão na parede da direita; ao fundo há as janelas da sala de controle e o logotipo da Altec.
21. editorial.json: `estimativa_palavras` 5456 → 5497, número do validador depois das correções.

fonte.json conferido contra a ficha da coordenação: endereço principal, veículo, veículo curto, autores, licença e ano corretos; nada mudou.

## 3. Contexto externo mantido (não está na fonte)

Grau alto, fato consolidado, conferido pela checagem:
- Rosalind Franklin (1920–1958), difração de raios X, Foto 51 em 1952, modelo de Watson e Crick em 1953, morte aos 37 anos, de câncer; nome do rover anunciado pela ESA em fevereiro de 2019, escolhido entre dezenas de milhares de sugestões (§6 da matéria).
- Baikonur fica no Cazaquistão; a invasão russa da Ucrânia começou em fevereiro de 2022 (§7 da matéria).
- Thales Alenia Space é empresa franco-italiana (§12 da matéria).
- Amalia, o gêmeo, homenageia a engenheira italiana Amalia Ercoli Finzi; confirmado por busca, que retornou páginas de imagens e vídeos da ESA de janeiro de 2022 (não abertas) atribuindo o nome a ela (§11 da matéria).
- Viking (1976) com cromatógrafo a gás e espectrômetro de massa sem detecção convincente de orgânicos; Phoenix (2008) e o perclorato; Curiosity (2018) e orgânicos em rochas de cerca de 3 bilhões de anos na cratera Gale (§17 da matéria).
- Definição de moléculas orgânicas e de fundo orgânico; orgânicos em nuvens interestelares e em meteoritos (§16 da matéria).
- Efeito Raman, descrito por C. V. Raman em 1928; técnica não destrutiva (§22 da matéria).
- MicrOmega como microscópio hiperespectral; princípio da dessorção a laser e da cromatografia a gás (§21, §23 da matéria).
- CLUPI como "lupa de geólogo"; "enfys" é a palavra galesa para arco-íris (§25 da matéria).
- Sol de cerca de 24 h 40 min; sinais de rádio de cerca de 3 a 22 minutos entre a Terra e Marte (§24, §28, §31 da matéria).
- Basalto, hematita (Fe₂O₃) e as esférulas do Opportunity em Meridiani Planum (2004); gipsita (CaSO₄·2H₂O) e o veio da borda da cratera Endeavour (2011); argilas laminadas como a vermiculita (§36, §37 da matéria).
- Ausência de campo magnético global em Marte (§38 da matéria); proteção planetária e salas ultralimpas (§42 da matéria); definição de bioassinatura (§43 da matéria).
- Recorde oficial de frio de −89,2 °C em Vostok, em 21 de julho de 1983, conferido por busca na página de recordes da Organização Meteorológica Mundial (§19 da matéria).

Grau médio:
- Parte dos compostos clorados medidos pelo SAM, do Curiosity, vinha de reação com um reagente do próprio instrumento (o MTBSTFA). Conferido só pelo resumo de busca de Glavin et al. (2013, JGR Planets), que atribui os clorados de Rocknest principalmente a esse reagente; trabalho de 2015 (Freissinet et al.) mostrou fonte marciana para parte dos compostos em outra amostra. A frase da matéria ("parte [...] vinha") é compatível com os dois (§17 da matéria).
- Enfys como o substituto europeu do espectrômetro infravermelho russo retirado do rover: a matéria só sugere a ligação, citando a FAQ da ESA, que fala em "considering" a troca (§25 da matéria).

## 4. Pendências para o editor humano

1. Data, endereço e título originais do texto no site da ESA não foram localizados; a reportagem usa a republicação do Astrobiology.com de 14 de dezembro de 2026 (metadado 2026-12-14T18:12:11+00:00) e diz que não conseguiu confirmar a data original. O título "Fast-forward To 2030" pode ser do Astrobiology.com.
2. Valores lidos em imagem, não no texto: o horário de 14h57 (hora local da Altec) de 17 de novembro de 2026 e o título "Sol#28 Plan Validation" do telão vêm da Foto 1 (§1 da matéria e legenda de fig01). A matéria os apresenta como leitura dos relógios da foto; não há confirmação textual de que o sol 28 foi ensaiado nesse dia.
3. Inconsistência da fonte: o §10 diz que a primeira ação foi "to drop the 'witness sample' stored in the drill tip onto the martian surface", mas o parágrafo seguinte trata da verificação de limpeza pelo MOMA. A matéria evita o percurso físico da amostra e a trata como um "branco" de controle; a ideia de que o laboratório mede orgânicos na própria amostra de sílica é inferência da redação (§14 da matéria).
4. Massa do rover: 300 kg (ESA, 12 out. 2026), 310 kg (página da missão) e 290 kg (ESA, 2021, modelo de testes). A matéria usa "cerca de 300 quilos".
5. Calendário de lançamento: a FAQ fala em "launch opportunity in October 2028"; a página da missão, em janelas em setembro e dezembro de 2028; a linha do tempo da página "Mars" da ESA marca setembro de 2028 para o lançamento e novembro de 2030 para a chegada, e a FAQ fala em primeiros dados "already in October 2030". A matéria usa setembro e dezembro de 2028 e "2030".
6. A FAQ da ESA exibe data de 13 de março de 2023, mas declara informações do início de 2024 e cita o acordo de 16 de maio de 2024; as informações tiradas dela podem estar desatualizadas.
7. Rampas: o texto de 2025 fala em "two ramps"; o de 2026, em "two pairs of ramps". A matéria só diz "rampas" de três metros.
8. Treino de Tabernas: oito dias de deslocamento, numa "20-day test campaign" segundo o mesmo texto da ESA; a matéria usa só os oito dias e os 220 metros.
9. Estágio de publicação: texto institucional, sem artigo científico; não há resultado revisado por pares. O resultado da composição vale para o simulante preparado na Terra.
10. Licença e direitos das figuras: todas com "direitos reservados, reprodução jornalística com crédito", pelos termos gerais da ESA, não conferidos imagem a imagem; fig05 é "cortesia da equipe do MicrOmega" (Courtesy of the MICR team). A imagem de destaque do post (concepção artística do rover em Marte, sem crédito confirmado) ficou de fora, como manda a ficha.
11. Contexto confirmado só por resumo de busca, sem a página aberta: a homenagem a Amalia Ercoli Finzi; o episódio do reagente do SAM; o recorde de Vostok.
12. Inferências da redação que o editor pode querer revisar: "a leitura do MOMA não saiu do gêmeo" (§15 da matéria, a partir de "mimicked in a laboratory using equivalent instruments"); o RLS examinar os grãos antes do MOMA (§22 da matéria); o Science.0 começar com a abertura do laboratório (§4 da matéria, pela ordem dos parágrafos da fonte); a ligação implícita entre o Enfys e o espectrômetro russo retirado (§25 da matéria).
13. A fonte não diz de que instituição é a bolsa de Gabriela Ligeza ("research fellow"); a matéria não a atribui a nenhuma.
14. Endereços que não abriram: a página da etiqueta "Rosalind Franklin Rover" no Astrobiology.com (HTTP 403 do próprio site); o original do texto no site da ESA não foi localizado.
15. Versão conferida: texto e HTML do Astrobiology.com baixados em 16 de dezembro de 2026; páginas complementares da ESA lidas na mesma data.

## 5. Contas refeitas

1. Frenagem da plataforma (§9 da matéria): 45 m/s × 3,6 = 162 km/h; 3 m/s × 3,6 = 10,8 km/h, portanto "menos de 11 km/h". Correto; 10,8 km/h equivale a um trote, o que sustenta "o ritmo de quem corre devagar".
2. Peso sobre as rodas no ensaio de saída (§10 da matéria): o dispositivo carrega dois terços de 300 kg = 200 kg; sobram 300 − 200 = 100 kg. Correto.
3. Distância de 60 metros (§13 da matéria): campo de futebol oficial tem de 100 a 110 metros de comprimento; metade = 50 a 55 metros; 60 metros é "um pouco maior que meio campo". Correto.
4. Deriva do relógio marciano (§24 da matéria): um sol dura 24 h 39 min 35 s; excesso de 39 min 35 s = 2.375 s por sol; × 30 sóis = 71.257 s = 19,8 horas, "quase 20 horas". Correto.
5. Tempo de sinal Terra–Marte (§28 e §31 da matéria): distância mínima de cerca de 54,6 milhões de km ÷ 299.792 km/s = 182 s ≈ 3,0 min; distância máxima de cerca de 401 milhões de km ÷ 299.792 km/s = 1.338 s ≈ 22,3 min; ida e volta na distância máxima ≈ 44,6 min, "mais de 40 minutos". Correto.
6. Largura da imagem do MicrOmega (§32 da matéria): cerca de 5 mm, comparável ao comprimento de um grão de arroz (5 a 7 mm). Correto como aproximação.
7. Profundidade da broca (§38 da matéria): 2 metros, "mais ou menos a altura de uma porta" (portas residenciais têm cerca de 2,1 metros). Correto como aproximação.
8. Distância Turim–Tabernas (§41 da matéria): a ESA diz "some 1200 kilometres"; pela fórmula do grande círculo, Turim (45,07° N; 7,69° L) a Tabernas (37,05° N; 2,39° O) ≈ 1.226 km; Rio de Janeiro (22,91° S; 43,17° O) a Salvador (12,98° S; 38,50° O) ≈ 1.209 km. A comparação "mais ou menos a distância em linha reta entre o Rio de Janeiro e Salvador" está correta.
9. Intervalo entre a Foto 51 e o ensaio (§44 da matéria): 2026 − 1952 = 74, "setenta e quatro anos depois". Correto.
10. Idade de Rosalind Franklin (§6 da matéria): nascida em julho de 1920, morta em abril de 1958, aos 37 anos. Correto.
11. Sóis do cenário (§24 da matéria): do sol 26 ao 30 são cinco sóis (26, 27, 28, 29 e 30). Correto.
12. Relógios da Foto 1: 13:57 UTC e 14:57 na hora local da Altec; Turim em novembro está em UTC+1. Leitura coerente.

## 6. Figuras

As seis imagens foram abertas e comparadas com as legendas originais da p. 1 e com o que mostram.

- fig01 (Foto 1, ESA/Altec): sala de controle com cientistas diante de laptops; no telão, o título "Sol#28 Plan Validation" com o logotipo da ESA; relógios com 17/11/2026, 13:57:26 UTC e 14:57:26 na hora local da Altec. Legenda e texto alternativo conferem. Marcador depois do §2 da matéria, junto do lide que descreve a cena (na fonte, a foto vem depois do §4). Posição correta.
- fig02 (Foto 2, ESA/Altec): o gêmeo Amalia, de seis rodas, sobre plataforma metálica num galpão alto. Legenda confere com a original. Marcador depois do §11 da matéria, que termina dizendo que o gêmeo não precisou sair do lugar. Posição correta.
- fig03 (Foto 3, ESA): compartimento de fibra de carbono com abertura circular e, abaixo, um mecanismo metálico. Legenda corrigida (item 9): a original não diz que é o gêmeo nem que foi em Turim. Marcador depois do §14 da matéria (amostra testemunha na ponta da broca) e antes do §15, que começa por "É por uma passagem como a da foto". Posição correta.
- fig04 (Foto 4, ESA): grãos avermelhados de simulante num recipiente escuro preso a um suporte de metal polido. Legenda ajustada (item 18). Marcador depois do §26 da matéria (teste às cegas) e antes do §27, que começa por "A amostra da foto". Posição correta.
- fig05 (Foto 5, cortesia da equipe do MicrOmega): imagem infravermelha em tons de azul e verde com dois pontos vermelhos; a legenda original fala em composição de três imagens infravermelhas e cerca de 5 mm de largura, e em grãos enviados ao RLS e ao MOMA LDMS. Legenda ajustada (item 19). Marcador depois do §32 da matéria, que anuncia "A imagem a seguir". Posição correta.
- fig06 (Foto 6, ESA/Altec): foto de grupo com dezenas de pessoas sobre chão avermelhado com pedras, logotipo da Altec, janelas da sala de controle ao fundo e painéis com paisagem marciana na parede da direita. Legenda ajustada (item 20). Marcador depois do §41 da matéria e antes do §42, que começa por "A foto reúne". Posição correta.

Nenhuma legenda cita outra figura pelo número; todos os créditos seguem o formato da ficha (autoria, ano 2026, via Astrobiology.com ou via ESA, direitos reservados, reprodução jornalística com crédito). Nenhuma imagem mostra Marte de verdade; a concepção artística do rover em Marte continua fora da matéria.

## 7. Rodadas finais

Auditoria final feita em 16 de dezembro de 2026, depois da revisão de texto, contra a mesma fonte (texto da ESA republicado pelo Astrobiology.com) e as mesmas páginas complementares da ESA usadas na checagem.

Os números de parágrafo ("§N da matéria") e as contagens das seções 1 a 6 são os da versão conferida na checagem (5497 palavras, 44 parágrafos de texto). A revisão de texto veio depois e mudou a contagem; o estado final está no fim desta seção. A numeração dos parágrafos não mudou: a revisão não juntou, dividiu nem moveu parágrafos, e os seis marcadores de figura continuam nas mesmas posições.

### O que a revisão de texto mudou

A revisão de estilo mexeu nos 44 parágrafos de texto (5497 → 5605 palavras): ordem das frases, troca de verbos e conectivos, "cerca de" trocado por "uns", "perto de" ou "aproximadamente", siglas desdobradas (ROCC, SAM, CLUPI, HRC, FAQ), analogias completadas (simulador de voo no §11, flores prensadas no §36) e uma frase nova no §6 (a homenagem a Rosalind Franklin "faz sentido" porque o trabalho dela era deduzir estruturas invisíveis a partir de padrões numa chapa fotográfica, o que é fato consolidado). Todos os trechos alterados com número, unidade, nome, data, citação, relação de causa ou grau de certeza foram comparados de novo com a fonte. Os números, datas e nomes da revisão conferem (sol 28 e 14h57 de 17 de novembro; 50 pessoas; 60 metros e cerca de 20 dias; TGO lançado em março de 2016, em Marte em outubro de 2016 e em estudo desde 2018; Franklin, 1920–1958, aos 37 anos; acordo de 16 de maio de 2024; dois anos de viagem; um terço da gravidade; 31 fornos; texto de 2019 e vídeo de 2025; sol de perto de 24 h 40 min; 3 a 22 minutos de sinal; 5 milímetros; Opportunity em 2004 e 2011; 96% de dióxido de carbono; Tabernas, Charlie, 220 metros, oito dias, perto de 100 pessoas, 1.200 quilômetros e teste de campo no verão de 2027). As 11 citações diretas não foram alteradas pela revisão. Cinco trechos tinham mudado de sentido e foram corrigidos:

1. §6 da matéria. A revisão escreveu "A ESA anunciou o nome em fevereiro de 2019, depois de escolhê-lo entre dezenas de milhares de sugestões do público", atribuindo a escolha à ESA. Ficou: "A ESA anunciou o nome em fevereiro de 2019, escolhido entre dezenas de milhares de sugestões do público", como na versão checada, sem dizer quem escolheu.
2. §8 da matéria. A revisão trocou "os dois instrumentos russos" por "os dois instrumentos do país", ambíguo (podia ser lido como retirada "do país"). Voltou a "dois instrumentos russos" ("The two Russian instruments on board the rover will be dismounted", FAQ da ESA).
3. §10 da matéria. A revisão trocou "pelas contas da reportagem, sobravam uns 100 quilos" por "o que, feitas as contas, deixava uns 100 quilos", e a frase passou a parecer conta da ESA. Ficou: "Segundo a agência, o rover tem cerca de 300 quilos; pelas contas da reportagem, sobravam uns 100 quilos sobre as rodas." A ESA dá só os 300 kg e os dois terços sustentados pelo dispositivo (texto de 12 out. 2026).
4. §19 da matéria. A revisão trocou "numa instalação da Thales Alenia Space" por "numa instalação da empresa", e o antecedente mais próximo passou a ser a OHB, de Munique. Voltou a "numa instalação da Thales Alenia Space, também em Turim" ("at a Thales Alenia Space facility", ESA, 8 maio 2019).
5. §40 da matéria. A revisão trocou "poucos sóis após o pouso" por "poucos sóis depois da descida", que no contexto (o parágrafo fala da descida do rover da plataforma) mudava o marco. Voltou a "poucos sóis depois do pouso" ("The lander will cease to operate a few sols after landing", FAQ da ESA).

### Auditoria da postagem curta e do kit

Cada número, nome, data e citação de post-blog.md e de kit.json foi comparado com a matéria e com a fonte. A primeira frase da postagem deixa claro que é um ensaio em Turim com um gêmeo de testes; nenhuma frase da postagem, do kit ou do editorial dá a entender pouso, amostra de Marte ou resultado marciano; não há linha da revista nem "segundo um novo estudo"; o "Saiba mais" é igual a `url_principal` de fonte.json; as duas citações da postagem são fiéis e têm aspas curvas; a palavra-chave e as quatro secundárias aparecem no texto. Correções:

1. post-blog.md, §6. "até 2 metros, a altura de uma porta" → "até 2 metros, mais ou menos a altura de uma porta" (aproximação, como na matéria).
2. post-blog.md, §12. Ligeza "liderou o planejamento da simulação" → "liderou o grupo de planejamento da simulação" ("simulation planning group lead").
3. post-blog.md, §14. "numa área de uns 5 milímetros, o comprimento de um grão de arroz" → "numa área de uns 5 milímetros de largura, mais ou menos o comprimento de um grão de arroz" (a legenda original dá "about 5mm in width").
4. post-blog.md, §18. "Se os próximos ensaios correrem tão bem quanto este, o rover chegará a Oxia Planum com uma equipe já treinada [...]" → "Se o pouso der certo em 2030, a equipe chegará a Oxia Planum já treinada e, como espera Joudrier, com mais tempo para aprender o que só Marte pode ensinar." A versão anterior fazia a chegada do rover depender dos ensaios e prometia mais do que a fonte; a nova segue a fala de Joudrier sobre o primeiro mês em Marte.
5. kit.json, `seo.titulo`. "Rover Rosalind Franklin ensaia na Terra seus primeiros dias em Marte" → "Equipe do rover Rosalind Franklin ensaia na Terra a ciência em Marte" (68 caracteres). Quem ensaiou foi a equipe, com o gêmeo Amalia; o rover verdadeiro está numa sala ultralimpa e não participou.
6. kit.json, `seo.alternativos`. Aspas retas em 'prova às cegas' → aspas curvas “prova às cegas”.
7. kit.json, terceiro parágrafo do meta-texto. "a equipe chegou a basalto com hematita, gipsita e vermiculita" → "a equipe chegou a material basáltico com hematita, gipsita e vermiculita" ("basaltic material").
8. editorial.json, títulos de duas fontes. Aspas e apóstrofos retos trocados pelos curvos dos títulos originais da ESA ("FAQ: The ‘rebirth’ of ESA’s ExoMars Rosalind Franklin mission"; "[...] in ‘Mars Terrain Simulator’").
9. Contagens: `estimativa_palavras` 5605 → 5603 (editorial.json) e `seo.contagem_palavras` 823 → 832 (kit.json), iguais aos números do validador depois das correções; `seo.contagem_paragrafos` continua 18.

Metadados conferidos sem mudança: `tags_blog` e `tags_maiusculas` idênticas, 30 itens em maiúsculas; `veiculo_curto` ("ESA · texto institucional") e `licenca_curta` presentes e publicáveis; os seis créditos trazem autoria, ano 2026, "via Astrobiology.com" ou "via ESA" e licença; nenhuma legenda cita figura pelo número; as 12 fontes de editorial.json batem com o endereço canônico das páginas baixadas; nenhum arquivo da pasta tem caminho de máquina ou anotação de trabalho.

### Alterado por último, sem nova conferência independente

As correções desta rodada (os cinco trechos da matéria, as quatro frases da postagem, o título SEO, o meta-texto e os títulos das fontes) foram conferidas contra a fonte por esta própria auditoria, mas não passaram por outra checagem depois dela. O título SEO novo e a última frase da postagem são as mudanças de redação mais visíveis; o editor pode preferir outra forma, desde que continue claro que quem ensaiou foi a equipe, com o gêmeo, na Terra.

Estado final: reportagem com 5603 palavras, 44 parágrafos e 6 figuras; corpo da postagem com 832 palavras e 18 parágrafos; total da postagem com tudo o que o editor vai colar, 839 palavras (corpo, intertítulo de 4 palavras e linha "Saiba mais" de 3; sem linha da revista, por não haver artigo científico); validadores (`validar.py tudo --sem-artigo`): fonte, figuras, materia, editorial, kit e post APROVADOS, 0 erro e 0 aviso.

Revisão final da edição: post-blog.md, §14. Estava: "No ensaio, a análise automática de bordo, uma das funções autônomas da missão, usou os dados do MicrOmega para marcar os grãos mais promissores numa área de uns 5 milímetros de largura, mais ou menos o comprimento de um grão de arroz, e enviá-los ao RLS e ao MOMA." Ficou: "No ensaio, a análise automática de bordo, uma das funções autônomas da missão, marcou numa imagem do MicrOmega os grãos mais promissores e os enviou ao RLS e ao MOMA. A imagem cobria uns 5 milímetros de largura, mais ou menos o comprimento de um grão de arroz." Motivo: era uma frase só de 49 palavras fora do lide e do fecho, acima do teto de 45 de formatos.md (seção 10); a correção 3 da auditoria da postagem tinha levado o parágrafo a esse tamanho. Agora são duas frases (30 e 18 palavras, 48 no parágrafo), e os 5 milímetros passam a medir a imagem. Fonte, no texto da ESA republicado pelo Astrobiology.com: legenda da Foto 5 ("grains of interest identified by automatic onboard spectral analysis, and sent for further analysis to [...] RLS and MOMA LDMS [...] showing about 5mm in width") e fala de Joudrier ("find the juiciest spots on the sample using the MicrOmega data, then targets them for analysis with the RLS and MOMA instruments"). Três revisores apontaram o mesmo parágrafo; a outra correção proposta ("grão de arroz. Depois, enviou-os ao RLS e ao MOMA.") também resolvia o tamanho, mas mantinha os 5 milímetros como largura da área marcada, e ficou de fora por isso. kit.json, `seo.contagem_palavras` 832 → 831, igual ao validador; `seo.contagem_paragrafos` continua 18. A reportagem, o editorial e as figuras não mudaram.

Estado final: reportagem com 5603 palavras, 44 parágrafos e 6 figuras; corpo da postagem com 831 palavras e 18 parágrafos; total da postagem com tudo o que o editor vai colar, 838 palavras (corpo, intertítulo de 4 palavras e linha "Saiba mais" de 3; sem linha da revista, por não haver artigo científico); validadores (`validar.py tudo --sem-artigo`): fonte, figuras, materia, editorial, kit e post APROVADOS, 0 erro e 0 aviso.
