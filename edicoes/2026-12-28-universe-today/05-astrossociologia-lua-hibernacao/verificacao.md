# VERIFICAÇÃO — matéria 05 (astrossociologia, vida na Lua e hibernação) · edição Universe Today de 28 de dezembro de 2026

Checagem feita em 28 de dezembro de 2026 contra o texto do Astrosociological Insights Forum, vol. 10, n. 1 (os dois ensaios, a nota de Jim Pass e os relatos de Beth Mund e Ulyana Horodyskyj Peña), o trecho citado do vol. 10, n. 2, o post do Universe Today, páginas da NASA e da ESA e registros do PubMed. "p. N" é a página impressa do boletim (o PDF do n. 1 conta uma página a mais); "P N" é o número do parágrafo de texto da matéria, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 260 afirmações (números, nomes, datas, atribuições, relações de causa e efeito e citações diretas).
- figuras.json: 8 legendas, com textos alternativos e créditos, cerca de 45 afirmações.
- editorial.json e fonte.json: cerca de 40 afirmações.
- Total aproximado: 345 afirmações.
- Saldo: 8 erros e imprecisões corrigidos (6 no texto, 2 em figuras.json), 2 suavizações, 3 acréscimos de completude, 3 acréscimos de contexto externo e 2 ajustes de metadados (4 fontes incluídas e contagem de palavras).
- Validadores: `validar.py materia`, `validar.py editorial` e `validar.py figuras` APROVADOS, sem erro nem aviso (5371 palavras, 46 parágrafos, 8 figuras).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. P18. Estava: "Por volta de 40% do tempo previsto, todas as equipes análogas examinadas haviam relatado ao menos um conflito", com a conta de que, em Marte, isso seria "pouco depois do décimo quarto mês". Ficou: "Até a marca de 40% do tempo previsto ou de 90 dias, [...] entre os tripulantes ou com o controle da missão", e os 90 dias venceriam ainda na viagem de ida. Motivo: o boletim (n. 2, p. 16) encurtou o achado; o artigo original diz "by 40% of mission completion or 90 days" e inclui conflitos com o controle da missão (Bell, Brown e Mitchell, 2019, resumo e discussão). A conta dos 14 meses não se sustentava.
2. P19. Estava: a saída da segunda missão CHAPEA como plano, "com saída marcada para 31 de outubro de 2026", e a informação de que as páginas consultadas eram anteriores a ela. Ficou: "Saíram em 31 de outubro de 2026, depois de 378 dias." Motivo: a NASA publicou o balanço da missão encerrada, com fotografia da saída.
3. P34. Estava: ensaio TTM2 "com 1.861 adultos". Ficou: "com 1.900 adultos". Motivo: o resumo do artigo (NEJM, 2021) informa 1.900 sorteados e 1.850 avaliados no desfecho principal; 1.861 não consta dele.
4. P32. Estava: Jennifer Ngo-Anh "chefiava a equipe científica responsável pelo projeto europeu". Ficou: "chefiava a equipe do SciSpacE, programa de pesquisa espacial da ESA". Motivo: a ESA a identifica como "SciSpacE Team Leader"; o estudo de projeto foi da equipe do Concurrent Design Facility.
5. P17. Estava: "o comando deixou a missão no meio". Ficou: "quem comandava o grupo foi embora no meio da missão". Motivo: "our commander left mid-mission" (p. 09); "o comando" podia ser lido como o controle da missão.
6. P38. Estava: "quase 390 quilômetros" até a Estação Espacial Internacional. Ficou: "cerca de 400 quilômetros". Motivo: número sem respaldo nas páginas consultadas; uma delas registra a estação a 262 milhas (cerca de 420 quilômetros).
7. Texto alternativo de fig01. Estava: "três tripulantes de capacete azul". Ficou: "quatro tripulantes". Motivo: a imagem mostra dois de cada lado, um deles visível só em parte.
8. Legenda de fig06. Estava: missão "planejada para durar 378 dias". Ficou: "terminou em 31 de outubro de 2026, depois de 378 dias". Motivo: o mesmo do item 2.

### Suavização

1. P23. Estava: Veronica do Carmo Aquilino "da secretaria-geral". Ficou: "que ocupa a secretaria-geral". Motivo: o boletim informa o cargo de secretary-general (p. 39), não uma lotação no setor.
2. P39. Estava: "A mais imediata é usar sensores vestíveis". Ficou: "A primeira é usar sensores vestíveis". Motivo: o ensaio só a lista em primeiro lugar (p. 42), sem dizer que é a mais imediata.

### Completude

1. P10. Acrescentado: as missões análogas HI-SEAS, HERA e SIRIUS como laboratórios de tecnologia e de sistemas sociais e psicológicos (p. 36).
2. P28. Acrescentado: os estudos com maior tolerância à radiação em hibernadores naturais e em estados induzidos em laboratório (p. 40).
3. P44. Acrescentado: o argumento de que o torpor poderia encurtar a duração percebida da viagem e trocar o estresse crônico por ciclos programados (p. 40). A frase sobre "formas novas de solidão" ficou separada, como reflexão da reportagem.

### Contexto externo acrescentado

1. P19. Atraso de até 22 minutos em cada sentido e fala de Ellen Ellis, do balanço da NASA. Original: "I have three teammates that I rely on every day to get through the mission."
2. P34. Mortes em seis meses no TTM2: 50% com hipotermia e 48% com normotermia (risco relativo 1,04; intervalo de confiança de 95% de 0,94 a 1,14).
3. P35. Dados de Flickinger e colegas (2025): 11 voluntários, seis horas de sedativo, queda do gasto de energia e, com resfriamento da pele, temperatura mediana de 36,9 °C para 35,4 °C.

### Metadados

1. editorial.json: incluídas como fontes a página da NASA sobre o fim da missão CHAPEA, Bell e colegas (2019), Flickinger e colegas (2025) e o artigo do TTM2.
2. editorial.json: estimativa de palavras atualizada para 5371.

## 3. Contexto externo mantido (não está na fonte)

**Confiança alta, confirmado em página oficial ou em resumo do artigo**

- HERA: 650 pés quadrados, dois pisos e um sótão; missões de 45 dias em 2024 (NASA).
- CHAPEA: 1.700 pés quadrados, impressão em 3D, entrada em 19 de outubro de 2025, duas semanas de corte simulado nas comunicações (NASA).
- Perda óssea de 1% a 1,5% ao mês, atraso de até 20 minutos por sentido, seis meses de viagem, cerca de três anos de missão a Marte e interação entre os perigos (NASA).
- Efeito de visão geral, Frank White, 1987; cúpula de sete janelas (NASA).
- Estudo da ESA de 18 de novembro de 2019: seis pessoas, cinco anos, um terço da massa, 180 dias, 21 dias de recuperação, 75% do metabolismo basal, validação em 20 anos.
- SpaceWorks: 5 a 7 toneladas contra 20 a 50, e 20 metros cúbicos contra 200 (página da proposta na NASA).
- Concordia: altitude, temperaturas, quatro meses sem Sol, até 16 pessoas, 600 quilômetros até Vostok, 13 meses por médico (ESA).
- Peixes-zebra (Cahill, 2021), ratos (Tinganelli, 2019) e redução rasa de cerca de 20% (Regan, 2020): resumos lidos no PubMed.

**Confiança alta, conhecimento consolidado**

- Pousos da Apollo entre 1969 e 1972 e estadia de cerca de três dias da Apollo 17; escala TRL de 1 a 9; fisiologia do torpor, do tremor e do sistema parassimpático; definição de gray.

**Confiança média, confirmado por resumo de busca**

- HI-SEAS: seis pessoas de 28 de agosto de 2015 a 28 de agosto de 2016 (Universidade do Havaí, NPR e outros).
- SIRIUS em Moscou: a página da NASA lida confirma o complexo de vários compartimentos (NEK), não a cidade, que é informação consolidada.

## 4. Pendências para o editor humano

1. Os dois textos são ensaios de opinião, sem indicação de revisão por pares. A matéria diz isso no P3; convém manter a ressalva em qualquer resumo.
2. fig01 é ilustração da SpaceWorks, com direitos reservados: falta autorização. A mesma imagem abre a postagem ilustrada do blog; se a autorização não vier, é preciso trocá-la também ali. fig02 e fig07 seguem a licença padrão da ESA, que permite uso editorial com crédito; uso comercial depende de autorização.
3. O boletim situa o BIOS-3 em 1965. Resumo de busca indica que a obra começou nesse ano e terminou em 1972. A matéria atribui a data a Jim Pass ("que ele situa em 1965").
4. As páginas da NASA divergem sobre o atraso das comunicações com Marte: até 20 minutos por sentido (página geral, usada no P9), até 22 (balanço da CHAPEA, usado no P19) e até 45 (página do primeiro aniversário da missão, não usada).
5. O boletim diz que o HI-SEAS fica no cume do Mauna Loa e, em outro trecho, nas encostas (p. 08); a matéria usa encosta, como as demais fontes.
6. O Universe Today escreve HIBERNIA; o boletim, HIBERIA. A matéria usa a grafia do boletim e registra a diferença.
7. O ensaio sobre hibernação se contradiz: trata os testes em análogos como próximo passo (p. 39) e fala em ambientes que já testam protocolos (p. 43). A matéria aponta a contradição.
8. Titans Space: não se confirmou se o treinamento previsto para janeiro de 2026 começou. Material da empresa visto em resumo de busca põe o primeiro voo em março de 2029.
9. O relato da HERA fala em esperar dez minutos por resposta, sem dizer se é ida e volta; a conta de distância no P9 é condicional.
10. Os textos integrais dos artigos sobre peixes-zebra, ratos, redução rasa, dexmedetomidina e TTM2 não foram lidos, só os resumos. As páginas de artigo do PubMed Central não abriram; a revisão de Bell e colegas foi lida pelo serviço de dados do PubMed.
11. A comparação com um apartamento e um quarto (P30), as contas de quilocalorias (P32) e as reflexões sobre turnos de torpor (P44) são da redação.
12. Nenhum valor foi lido em gráfico.

## 5. Contas refeitas

- Distância para dez minutos de ida e volta: 5 min = 300 s; 300 × 299.792 km/s = 89,9 milhões de km; ÷ 384.400 km = 234 vezes a distância da Lua. Confere com "90 milhões" e "mais de 230 vezes".
- Pior espera em Marte: 20 + 20 = 40 minutos.
- 40% de 30 dias = 12 dias.
- 90 dias equivalem a cerca de 3 meses, menos que os 6 meses de viagem de ida.
- HERA: 650 × 0,0929 = 60,4 m². CHAPEA: 1.700 × 0,0929 = 157,9 m².
- 19 de outubro de 2025 a 31 de outubro de 2026: 377 dias de intervalo, 378 contando o dia de entrada.
- Perda óssea em seis meses: 6 × 1% = 6%; 6 × 1,5% = 9%.
- Volume: 200 m³ ÷ 2,5 m de pé-direito = 80 m²; 20 ÷ 2,5 = 8 m².
- Hipotermia médica: 5 a 10 °F × 5/9 = 2,8 a 5,6 °C, ou cerca de 3 a 6 °C.
- Metabolismo: 1.500 × 0,25 = 375 kcal; 1.500 × 0,80 = 1.200 kcal.
- Sinal entre a Terra e a Lua: 2 × 384.400 ÷ 299.792 = 2,6 s, menos de três segundos.

## 6. Figuras

- fig05 (HERA por fora), entre P6 e P7: legenda confere; posição correta, junto da explicação sobre missões análogas e da descrição do habitat.
- fig08 (HERA por dentro), depois de P8: legenda confere; posição correta, junto do diário da missão.
- fig02 (base lunar), depois de P10: legenda confere (cúpulas com plantas, módulos ligados, painéis solares e a Terra no céu); posição correta.
- fig03 (astronauta na escada), depois de P13: legenda confere; posição correta, junto da frase sobre a figura solitária na escada.
- fig06 (tripulação da CHAPEA), depois de P19: ordem dos nomes conferida com a legenda da NASA; legenda atualizada; posição correta.
- fig04 (cúpula), depois de P21: a imagem mostra a astronauta acenando, como diz a legenda; posição correta.
- fig01 (SpaceWorks), depois de P23: legenda confere; texto alternativo corrigido; posição correta, na abertura do trecho sobre hibernação.
- fig07 (Concordia), depois de P38: legenda confere; posição correta.
- Nenhum marcador foi movido.

## 7. Rodadas finais

- **Sobre as seções anteriores.** Os números de parágrafo e as contagens das seções 1 a 6 (entre elas, 5371 palavras) são os da versão conferida na checagem. A revisão de texto veio depois e deixou a reportagem com 5364 palavras, nos mesmos 46 parágrafos.
- **Revisão de texto.** Mudou escolhas de palavra, pontuação e ligação entre frases em cerca de 25 parágrafos, sem acrescentar dado novo. As frases alteradas com número, nome, data, causa ou grau de certeza foram comparadas com o boletim e com as páginas da NASA e da ESA: duração da Apollo 17, dormitório da LunAres, área e corte de comunicações da CHAPEA, viagem de ida a Marte, massa e volume da SpaceWorks, hipotermia médica, corte de 75% do metabolismo, estrutura de terapia intensiva, distâncias de Concordia e aplicações médicas. Nenhuma mudou de sentido, e a reportagem não precisou de correção nesta rodada.
- **Postagem.** Uma correção: os autores do segundo ensaio "buscam adesões ao próprio projeto, o HIBERIA" passou a "apresentam o HIBERIA, projeto próprio para reunir dados". O pedido de adesão do boletim (p. 43) se refere à ciência aberta da NASA e ao subgrupo de hibernação.
- **Kit.** Uma correção: a manchete do meta-texto dizia "ENSAIOS QUEREM TESTAR"; ficou "ENSAIO QUER TESTAR", porque só o segundo texto propõe testes ligados à hibernação. Título SEO, alternativos, linha fina, meta-descrição, slug e briefing conferem com a fonte. A contagem de palavras do kit foi atualizada.
- **Figuras.** O crédito de fig08 ganhou o ano (2021), que consta dos metadados do arquivo original da NASA, e a legenda passou a usar aspas curvas. As quatro imagens do post do Universe Today estão presentes, e as oito figuras têm marcador no texto, crédito e licença.
- **Relação com o Universe Today.** Nenhum parágrafo da reportagem ou da postagem é tradução corrida do post. Não há fala dada ao site: as citações vêm do boletim, e a de Ellen Ellis, da NASA.
- **Alterado por último, sem nova conferência independente.** A frase da postagem sobre o HIBERIA, a manchete do meta-texto e o crédito e a legenda de fig08.
- **HTML do blog.** Montado de novo depois das correções e aprovado, com quatro imagens. Fica um aviso: a primeira imagem tem 1280 pixels de largura, abaixo dos 1400 pedidos.

Estado final: reportagem com 5364 palavras, 46 parágrafos e 8 figuras; corpo da postagem com 829 palavras e 18 parágrafos, 838 palavras contando intertítulo e "Saiba mais" (não há linha da revista); seis validadores aprovados (fonte, figuras, matéria, editorial, kit e postagem), sem erro nem aviso.
