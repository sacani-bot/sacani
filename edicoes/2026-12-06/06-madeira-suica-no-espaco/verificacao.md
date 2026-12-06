# VERIFICAÇÃO — matéria 06 (ArboSat: madeira suíça seis meses fora da Estação Espacial) · edição de 6 de dezembro de 2026

Checagem adversarial feita em 6 de dezembro de 2026, à noite (UTC), contra a notícia da ETH Zurich de 30 de novembro de 2026 (texto em inglês, versão em alemão, quadro "In brief", legendas e HTML), a republicação do Astrobiology.com de 6 de dezembro, as duas fotos, as páginas da ETH e da NASA lidas na apuração e buscas na web feitas nesta checagem; "p. 1" designa a página única da notícia da ETH (a fonte não tem paginação), e as demais fontes são citadas pelo título da página; "§N" é o número do parágrafo de texto da matéria, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 320 afirmações (números, unidades, datas, horários, nomes, cargos, instituições, atribuições, relações de causa e efeito e as 7 falas entre aspas), em 45 parágrafos.
- figuras.json: cerca de 18 afirmações (2 legendas, 2 textos alternativos, 2 créditos, legendas originais).
- editorial.json: cerca de 22 afirmações (título, linha fina, chamada para redes, tags, lista de fontes).
- fonte.json: cerca de 12 afirmações (título, autoria, veículo, URLs, licença, citação).
- Total aproximado: 370 afirmações.
- Saldo: 9 erros e imprecisões corrigidos; 5 suavizações; 1 ajuste de completude (divisão de parágrafo; nenhum dado da fonte faltava); 1 acréscimo de contexto externo, com atribuição; 1 correção de metadados.
- As 7 falas entre aspas (Kornfeld, 3; Gschweitl, 1; Kehl, 2; Müller, 1) conferem com o original em inglês (p. 1), com a atribuição definida pela coordenação; o sentido de "it" na segunda fala de Kehl ("o material") foi confirmado na versão alemã ("ein Werkstoff").
- Validadores, depois das correções: materia APROVADO (5.516 palavras, 45 parágrafos, 2 figuras, 0 aviso); editorial APROVADO (estimativa_palavras regravada em 5.516); figuras APROVADO; fonte APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §9. Estava: "A autora principal declarou que o artigo calcula a quantidade de partículas e deixa em aberto quanto ozônio elas destruiriam." Ficou: "Os próprios autores ressalvaram que o artigo calcula a quantidade de partículas e deixa em aberto quanto ozônio elas destruiriam." Motivo: o autor principal do artigo da Geophysical Research Letters é José P. Ferreira, homem; a ressalva sobre o ozônio aparece no comunicado da União Geofísica Americana e em fala do coautor Joseph Wang, não em declaração do autor principal. Fonte: contexto externo (comunicado da AGU de junho de 2024, reportagens da CBC e da Scientific American, por busca).

2. §7. Estava: "A alumina não queima nem se dissolve. Condensa em partículas de 1 a 100 nanômetros, nos cálculos de um trabalho de 2024 (o nanômetro é a milionésima parte do milímetro)." Ficou: "A alumina não queima, porque já é um óxido. Condensa em nanopartículas, nos cálculos de um trabalho de 2024 (o termo designa grãos de 1 a 100 nanômetros, e o nanômetro é a milionésima parte do milímetro)." Motivo: a busca confirma que o trabalho de Ferreira e colegas fala em nanopartículas de óxido de alumínio formadas na mesosfera, mas não confirma a faixa de 1 a 100 nanômetros como resultado dos cálculos; a faixa é a definição do termo nanopartícula. (A parte "nem se dissolve" está tratada no item 10.) Fonte: contexto externo (resumo do artigo, por busca).

3. §30. Estava: "entre eles pesquisas sobre remédios contra câncer e osteoartrite, espalhamento de tumores, perda muscular, detecção de radiação e produção de alimentos para missões longas." Ficou: "entre eles pesquisas para melhorar a entrega de remédios no tratamento de câncer e osteoartrite, prever o espalhamento de tumores, tratar a perda muscular, aprimorar a detecção de radiação e apoiar a produção de alimentos em futuras missões longas à Lua e a Marte." Motivo: a NASA fala em "improve drug delivery for cancer and osteoarthritis treatment, predict cancer spread, advance treatments for muscle loss, enhance radiation sensing, and support food production for future long-duration missions to the Moon and Mars"; a versão anterior dava a entender pesquisa de novos remédios. Fonte: comunicado da NASA "NASA Science, Cargo Launch Aboard Northrop Grumman CRS-25" (página única).

4. §37. Estava: "a MISSE-9, de 2018, levou 138 amostras, que passaram um ano no espaço, e inaugurou a plataforma externa MISSE-FF." Ficou: "a MISSE-9, de 2018, levou 138 amostras e foi a primeira a usar a plataforma externa MISSE-FF." Motivo: a página da NASA de 19 de março de 2018 é anterior ao voo e descreve o plano ("After a year in space, the MISSE-9 samples will be returned"); relatórios técnicos posteriores da NASA, localizados por busca, dão tempos de exposição diferentes conforme a orientação (0,54 ano no lado voltado para trás), o que não sustenta "um ano" como fato. Fonte: NASA, "Predicting the Lifespan of Materials in Space" (página única); relatórios técnicos da NASA sobre a MISSE-9 (por busca).

5. §37. Estava: "Dividida pela quantidade de átomos de oxigênio que atingiram a amostra, ela dá o rendimento de erosão". Ficou: "Convertida em volume e dividida pela quantidade de átomos de oxigênio que atingiram a amostra, ela dá o rendimento de erosão". Motivo: o rendimento de erosão é volume perdido por átomo incidente (centímetros cúbicos por átomo, unidade usada nos relatórios da NASA), não massa por átomo. Fonte: contexto externo (relatórios técnicos da NASA sobre as missões MISSE, por busca).

6. §27 e §28. Estava: "O ensaio dá a medida do desafio. Para passar nesse crivo, um material que carrega perto de 10% de sua massa em água teria de perder, depois de tratado, no máximo um décimo disso." Ficou: "O ensaio dá a medida do desafio para a madeira. Na conta da reportagem, a água que a madeira comum guarda, perto de 10% de sua massa, equivale sozinha a dez vezes o teto de perda total, e a norma mede à parte, como dado opcional, a água que o material volta a absorver do ar." (seguido do acréscimo descrito no item 16). Motivo: a afirmação de que a madeira "teria de" perder no máximo 1% não se sustenta; a norma ASTM E595 deixa os critérios de aceitação a cargo do usuário e registra à parte, como valor opcional, a água recuperada, e o ensaio japonês que antecedeu o LignoSat ultrapassou o valor crítico de perda total por causa da água sem que isso impedisse o voo. Fonte: contexto externo (norma ASTM E595 e documentos da NASA sobre desgaseificação, por busca).

7. §10. Estava: "patrocinada pela Organização Meteorológica Mundial e pela ONU". Ficou: "patrocinada pela Organização Meteorológica Mundial e pelo Programa das Nações Unidas para o Meio Ambiente". Motivo: precisão; a avaliação científica de 2022 é do painel ligado à OMM e ao Pnuma, não da ONU em geral. Fonte: contexto externo (sumário executivo da avaliação de 2022, conhecimento consolidado).

8. §25. Estava: "A reação vem de quem passou um quarto de século em missões planetárias, nas quais uma falha pequena pode pôr tudo a perder." Ficou: "A reação vem de quem passou um quarto de século no JPL, em missões nas quais uma falha pequena pode pôr tudo a perder." Motivo: a página da ETH sobre Kornfeld diz que ele também teve papel de liderança na GRACE Follow-on, missão que mede a massa e a água da superfície da Terra; nem toda a carreira foi em missões planetárias. Fonte: ETH News, "Veteran NASA engineer Richard Kornfeld moves to ETH Zurich", 1.9.2025 (página única).

9. §41. Estava: "Pelo relato da universidade, não houve deformação, mudança de massa nem erosão por oxigênio atômico, e as três escureceram." Ficou: "Pelo relato da universidade e pelo resumo do trabalho científico da equipe, não houve deformação, mudança de massa nem erosão por oxigênio atômico, e as três escureceram." Motivo: a ausência de deformação está no comunicado da Universidade de Kyoto, mas a ausência de erosão por oxigênio atômico, o escurecimento (queda de brilho) e o problema de orientação citado na frase seguinte estão no resumo do artigo, segundo a busca. Fonte: contexto externo (comunicado da Universidade de Kyoto de 25.1.2024 e resumo do artigo, por busca).

### Suavização

10. §7. Estava: "A alumina não queima nem se dissolve." Ficou: "A alumina não queima, porque já é um óxido." Motivo: "nem se dissolve" é absoluto, não tem respaldo e contradiz o §11, segundo o qual não se sabe como essas partículas se misturam ao ácido sulfúrico da estratosfera. Fonte: contexto externo.

11. §16. Estava: "O trabalho mais citado nessa linha saiu na revista Nature em fevereiro de 2018". Ficou: "Um dos trabalhos mais citados nessa linha saiu na revista Nature em fevereiro de 2018". Motivo: superlativo não verificado. Fonte: contexto externo.

12. §16. Estava: "a densidade passa de 1 grama por centímetro cúbico". Ficou: "a densidade pode passar de 1 grama por centímetro cúbico". Motivo: depende do grau de compressão; nem toda densificação ultrapassa a densidade da água. Fonte: contexto externo.

13. §20. Estava: "Essa faixa de livro-texto, de 29% a 37%, coincide com os 30% a 40% do fabricante." Ficou: "Essa faixa de livro-texto, de 29% a 37%, é compatível com os 30% a 40% do fabricante." Motivo: as duas faixas se sobrepõem, não coincidem, e a fonte não diz como o fabricante chegou ao número. Fonte: conta da reportagem (seção 5) e notícia da ETH, p. 1.

14. §33. Estava: "dilatar e contrair milhares de vezes abre trincas." Ficou: "dilatar e contrair milhares de vezes pode abrir trincas." Motivo: efeito possível, não certo; a ETH não dá temperaturas nem prevê trincas. Fonte: notícia da ETH, p. 1 (só "extreme temperature fluctuations").

### Completude

15. §27 e §28. Estava: um único parágrafo de 178 palavras sobre a norma ASTM E595. Ficou: dois parágrafos, de 89 e 98 palavras, divididos depois de "A ETH não diz a que norma a madeira do ArboSat foi submetida." Motivo: regra da redação (dividir parágrafo acima de 160 palavras). Fonte: não se aplica. Conferência de completude: todos os dados da notícia da ETH (17 mil e 100 mil satélites, um terço de alumínio, investigação sobre o ozônio, solução possível, compressão, empresa derivada, metade da densidade, mesma rigidez por quilograma, 30% a 40%, queima sem óxido de alumínio, recurso renovável e local, desgaseificação, tratamento, testes em solo, domingo 29 de novembro às 16h47, Cabo Canaveral, Cygnus XL, missão da NASA, unidade do tamanho de prato de sobremesa, quatro amostras, seis meses, vácuo, radiação, temperatura, oxigênio atômico, retorno no verão de 2027, ETH, Empa e Anaxam, quatro itens de avaliação, LignoSat de 2024 com Universidade de Kyoto e Sumitomo Forestry, cubo de 10 centímetros de magnólia com alumínio, primeiros componentes de satélite e primeira nave com madeira densificada, Falcon 9 da legenda) já estavam na matéria; nada foi acrescentado da fonte principal.

### Contexto externo acrescentado

16. §28. Acrescentado: "No ensaio japonês que antecedeu o LignoSat, segundo o resumo do trabalho da equipe da Universidade de Kyoto, a perda total de massa na triagem anterior ao voo passou do valor crítico, o que os autores atribuíram sobretudo à evaporação de água." Motivo: dá ao leitor um caso concreto do problema da água na madeira e substitui a conclusão sem respaldo do item 6. Fonte: resumo do artigo da equipe de Kyoto, por busca (ver pendência 1).

### Metadados

17. editorial.json. Estava: estimativa_palavras 5.403; papel da fonte Ferreira et al. sem a ressalva sobre o ozônio; papel da fonte da Universidade de Kyoto só "por busca"; título da fonte AeroCorner sem o catálogo de origem. Ficou: estimativa_palavras 5.516 (número do validador); papel de Ferreira et al. com a ressalva de que o estudo não calcula a perda de ozônio; papel da Universidade de Kyoto com o resumo do trabalho científico; título da fonte AeroCorner indicando que os números são do catálogo de Jonathan McDowell (dados de 26 de novembro de 2026). figuras.json e fonte.json conferidos sem alteração.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (página oficial lida, conhecimento consolidado ou confirmação por busca em mais de uma fonte):
- Missão Northrop Grumman CRS-25: Falcon 9, Complexo de Lançamento 40, 10h47 EST, cerca de 11 mil libras, dezenas de experimentos, captura às 2h54 EST de 1º de dezembro por Jessica Watkins com Luke Delaney, instalação no Unity às 5h37 EST, permanência até maio de 2027 e queima na reentrada, nome S.S. James "Jim" A. Lovell e as quatro missões de Lovell (§1, §30, §31, §32): comunicado e notas do blog da estação da NASA, lidos.
- Ausência de menção ao ArboSat e à instalação externa nas notas da NASA de 30 de novembro a 4 de dezembro (§30, §32): páginas da NASA, lidas.
- Estreia da Cygnus XL em setembro de 2025 (§31): busca nesta checagem (missão NG-23, lançada em 14 de setembro de 2025).
- Biografia de Richard Kornfeld (§13): página da ETH de 1.9.2025, lida.
- Tempestade solar de maio de 2024 e "quase metade dos 10 mil satélites então ativos" (§4): ETH News de 2.11.2026, lido.
- Swiss Wood Solutions entre as 25 empresas derivadas de 2016 (§17): ETH News de 9.1.2017, lido.
- Física da reentrada, alumínio a 660 °C, alumina e coríndon, mesosfera de 50 a 85 km, camada de ozônio de 15 a 35 km, CFCs e Protocolo de Montreal de 1987 (§6, §7, §10): conhecimento consolidado.
- Projeções de recuperação do ozônio (2040, 2045, 2066) da avaliação de 2022 (§10): sumário executivo da avaliação, por busca na apuração; números amplamente conhecidos.
- Química heterogênea do cloro, nuvens estratosféricas polares e estudos de laboratório com alumina de foguetes sólidos (§11): conhecimento consolidado.
- Murphy e colegas, PNAS, outubro de 2023: voos do WB-57 a partir de Fairbanks, no Alasca, em fevereiro e março de 2023, até 19 km, cerca de 10% das partículas acima de 120 nm, mais de 20 elementos, lítio, alumínio, cobre e chumbo acima da poeira cósmica, até metade das partículas no futuro, efeito desconhecido (§8, §9): busca nesta checagem (resumo, NOAA, NASA).
- Ferreira e colegas, Geophysical Research Letters, junho de 2024: 250 kg, 30% de alumínio, 30 kg de nanopartículas, 17 toneladas em 2022, mais de 360 toneladas por ano, formação na mesosfera (§7, §9): busca nesta checagem (resumo e reportagens).
- Estrutura e densidade da madeira, densificação, rigidez específica de aço, alumínio, titânio e madeira, módulo de 70 GPa e densidade de 2,70 g/cm³ do alumínio, cinza abaixo de 1%, óxidos de nitrogênio na reentrada, desgaseificação e "cheiro de carro novo", umidade de equilíbrio perto de 10% (§15, §16, §19, §20, §22, §23, §24, §25): conhecimento consolidado.
- Song e colegas, Nature, fevereiro de 2018, grupo de Liangbing Hu e Teng Li (§16): busca na apuração; publicação conhecida.
- Norma ASTM E595: 24 horas, 125 °C, vácuo, perda total de 1,0% e condensáveis de 0,10%, água recuperada como valor opcional (§27, §28): busca nesta checagem.
- Estação a cerca de 400 km, quase 28 mil km/h, volta a cada 90 minutos, cerca de 16 por dia; Anomalia Magnética do Atlântico Sul; ultravioleta e lignina; oxigênio atômico predominante, produtos CO e CO₂, proteção do alumínio pelo óxido (§33, §34, §35, §36): conhecimento consolidado e página da NASA de 19.3.2018, lida.
- Missões MISSE desde 2001, 138 amostras da MISSE-9, primeira na MISSE-FF, orientações "ram" e "wake" (§36, §37): página da NASA de 19.3.2018, lida.
- LignoSat liberado em dezembro de 2024 com outros quatro CubeSats, a partir do módulo Kibo, painéis de honoki com encaixe sem cola nem pregos, armação de alumínio, apresentado como satélite da JAXA (§40): páginas da NASA, lidas; ida à estação em novembro de 2024 na missão SpaceX CRS-31: busca na apuração e conhecimento consolidado.
- Anaxam criada em 2019, com o Instituto Paul Scherrer entre os fundadores, análise de materiais com nêutrons e raios X (§38): busca nesta checagem.
- de Havilland Mosquito (primeiro voo em 25.11.1940), Hughes H-4 Hercules (voo único em 2.11.1947), Ranger 3, 4 e 5 com esfera de balsa, todas fracassadas (§43): conhecimento consolidado.
- Conversões de horário com Brasília em UTC−3 (§1, §29, §31): busca nesta checagem indica que o Brasil não adotou horário de verão em 2026.

Confiança média (uma só confirmação por busca, ou números que variam entre fontes):
- "Cerca de dois em cada três satélites ativos" são da Starlink (§4): catálogo de Jonathan McDowell, 17.316 ativos e 11.177 Starlink em 26 de novembro de 2026, por busca.
- Partículas levariam até cerca de 30 anos para descer à estratosfera (§9): comunicado da AGU citado na apuração; nesta checagem a busca confirmou só "décadas".
- Swiss Wood Solutions como empresa derivada também da Empa, criada para dar a madeiras suíças propriedades de madeiras tropicais como o ébano, e uso em peças de instrumentos de corda (§17): busca nesta checagem; o uso em escalas foi confirmado, o uso em cravelhas não foi confirmado especificamente.
- Ensaio japonês de 2022 (§28, §41): três espécies, cerca de dez meses em 2022, sem deformação, sem mudança de massa, sem erosão por oxigênio atômico, escurecimento, montagem no sentido oposto ao planejado, perda total pré-voo acima do valor crítico por causa da água; tudo por busca (comunicado e resumo do artigo).
- Oscilação de "mais de cem graus negativos a mais de cem positivos" (§33): valores divulgados variam entre documentos (de cerca de ±120 °C a ±200 °C para superfícies externas; ±150 °C no experimento europeu Euro Material Ageing); mantida com "pode".
- Velocidade de 7,5 a 7,8 km/s, ruptura entre 70 e 80 km, vida útil de poucos anos dos satélites de megaconstelação (§5, §6): conhecimento consolidado, com faixas típicas.

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca, sem leitura direta da página: artigo de Ferreira e colegas e comunicado da AGU (o host do comunicado não abriu); catálogo de McDowell (dois terços dos satélites); Swiss Wood Solutions (Empa, ébano, escalas e cravelhas); Anaxam; ensaio japonês de 2022 e perda de massa pré-voo; norma ASTM E595; ausência de horário de verão no Brasil em 2026; estreia da Cygnus XL; relatórios da MISSE-9.
2. Valores lidos em gráficos: nenhum; a fonte não tem gráficos. As cores das quatro amostras (§14) e o céu encoberto (§1, §30) foram lidos nas fotos.
3. Inconsistências da fonte: o quadro "In brief" atribui à madeira em geral, sem citar o fabricante, o que o corpo atribui à Swiss Wood Solutions (a matéria segue o corpo); a versão alemã diz que o material foi aprovado nos testes em solo, a inglesa só que passou por eles (a matéria registra as duas); grafias "Lignosat" (ETH) e "LignoSat" (oficial), "ArboSat" (inglês) e "Arbosat" (alemão); duração do ensaio japonês dada como mais de 240 dias, mais de 290 dias ou 10 meses, conforme a versão (a matéria usa "a maior parte de 2022").
4. Estágio: não há artigo científico nem resultado; o experimento foi lançado em 29 de novembro, mas até 4 de dezembro não havia confirmação pública da montagem do lado de fora da estação; o retorno é previsto para o verão de 2027 (hemisfério norte) sem veículo informado. A página da ETH registra modificação em 3 de dezembro e pode mudar de novo.
5. Licença e direitos: a foto das amostras é da ETH Zurich, com direitos reservados; a reprodução jornalística com crédito é decisão da coordenação, e a página de direitos autorais da ETH só autoriza expressamente cópia para uso privado, científico e não comercial e a citação com fonte; vale confirmar. A foto do lançamento é creditada à NASA pela ETH e tratada como domínio público; o original não foi localizado na galeria da NASA (a foto do comunicado da agência é outra tomada do mesmo lançamento).
6. Inferências da redação, sinalizadas no texto: a Cygnus XL não trará as amostras de volta (dedução do destino da nave); a contagem dos seis meses começa na montagem; o ArboSat não tem órbita própria; densidade estimada de 1,35 g/cm³ e faixa de 29% a 37% (contas da reportagem); correspondência entre cada item da avaliação e cada ameaça (§38).
7. Simplificações aceitas, que o editor pode querer ajustar: "num risco de luz que dura segundos" (§6), quando os rastros de reentrada podem durar mais de um minuto; "Formado em engenharia elétrica na ETH" (§13), quando a ETH diz "studied" e "alma mater".
8. Endereços que não abriram ou não foram tentados: comunicado da AGU (host não resolvido nesta checagem); páginas de etiqueta e matérias anteriores do Astrobiology.com (erro 429 em todas as tentativas da apuração); página da missão CRS-25 na NASA (404); space.ethz.ch (host não liberado, não tentado); páginas da Universidade de Kyoto, da Empa, do Instituto Paul Scherrer e de McDowell (conhecidas só por busca); o vídeo da ETH no YouTube não foi visto.
9. Versão conferida: notícia da ETH em inglês e em alemão, como baixadas em 6 de dezembro de 2026 (HTML com última modificação em 3 de dezembro de 2026, 11h12 UTC); post do Astrobiology.com de 6 de dezembro de 2026.

## 5. Contas refeitas

- Horário do lançamento: 16h47 na Suíça (horário de inverno da Europa Central, UTC+1) − 1 h = 15h47 UTC; 15h47 − 3 h (Brasília, UTC−3) = 12h47. Conferência pela NASA: 10h47 EST (UTC−5) + 5 h = 15h47 UTC. Confere.
- Captura: 2h54 EST + 5 h = 7h54 UTC; − 3 h = 4h54 em Brasília. Instalação: 5h37 EST + 5 h = 10h37 UTC; − 3 h = 7h37 em Brasília. Confere.
- Duração da viagem: de 29/11 às 10h47 a 1/12 às 2h54 (EST) = 40 h 07 min até a captura; até a instalação, 42 h 50 min; a NASA fala em "two-day journey". "Dois dias de viagem" é aceitável.
- Carga: 11.000 libras × 0,45359 kg = 4.989,5 kg, perto de 5 toneladas. Confere.
- Crescimento da frota: 100.000 ÷ 17.000 = 5,88, "quase seis vezes". 17.000 ÷ 10.000 = 1,70, alta de 70%, de maio de 2024 a novembro de 2026 (2 anos e 6 meses). Confere.
- Starlink: 11.177 ÷ 17.316 = 0,645, cerca de dois terços. Confere.
- Alumina: 360 t ÷ 17 t = 21,2, "mais de vinte vezes". 30% de alumínio contra um terço (33,3%) da ETH: "proporção próxima". Confere.
- Brasil de norte a sul: 4.394,7 km (extensão norte-sul) ÷ 7,5 km/s = 586 s (9,8 min); ÷ 7,8 km/s = 563 s (9,4 min); "menos de dez minutos" e "cerca de 4,4 mil quilômetros". Confere.
- Nanômetro: 1 nm = 10⁻⁹ m = 10⁻⁶ mm, a milionésima parte do milímetro. Confere.
- Densidade estimada: 2,70 g/cm³ ÷ 2 = 1,35 g/cm³, acima da água (1,0); afundaria. Confere.
- Gigapascal: 10⁹ Pa ÷ 101.325 Pa por atmosfera = 9.869 atmosferas, "quase dez mil". Confere.
- Módulo da madeira com mesma rigidez por quilograma e metade da densidade: 70 GPa × 0,5 = 35 GPa, "cerca de metade do módulo". Confere.
- Chapa de largura fixa (rigidez ∝ E × t³): t_madeira ÷ t_alumínio = (70 ÷ 35)^(1/3) = 2^(1/3) = 1,26; massa ∝ densidade × espessura = 0,5 × 1,26 = 0,63, 37% a menos. Confere.
- Viga de seção semelhante (rigidez ∝ E × A²): A_madeira ÷ A_alumínio = √2 = 1,41; massa = 0,5 × 1,41 = 0,71, 29% a menos. Confere.
- Desgaseificação: perto de 10% de água ÷ teto de 1,0% de perda total = 10 vezes. Confere.
- Velocidade da estação a 400 km: v = √(GM ÷ (R + h)) = √(3,986 × 10¹⁴ ÷ 6,771 × 10⁶ m) = 7.672 m/s = 27.620 km/h, "quase 28 mil km/h" e "quase 8 km/s". Período = 2π × 6.771 km ÷ 7,672 km/s = 5.545 s = 92,4 min, "a cada 90 minutos"; 1.440 min ÷ 92,4 min = 15,6 voltas por dia, "cerca de 16". Confere.
- Voltas em seis meses: 182 dias × 16 = 2.912; 182 × 15,5 = 2.821; "perto de 2.900". Confere.
- Distância em seis meses: 27.700 km/h × 4.368 h (182 dias) = 121,0 milhões de km (com 27.620 km/h, 120,6 milhões); 121 ÷ 149,6 (distância média Terra–Sol, em milhões de km) = 0,81, "quatro quintos". Confere.
- Energia de impacto do oxigênio atômico: massa do átomo = 16 × 1,6605 × 10⁻²⁷ kg = 2,657 × 10⁻²⁶ kg; ½ × 2,657 × 10⁻²⁶ × (7.660 m/s)² = 7,79 × 10⁻¹⁹ J ÷ 1,602 × 10⁻¹⁹ J/eV = 4,9 eV, "cerca de 5 elétron-volts". Confere.
- Estações do ano: verão do hemisfério norte (junho a setembro) de 2027 corresponde ao inverno no Brasil. Confere.
- Carreira de Kornfeld: entrada no JPL em 1999, saída em 2025; a ETH fala em 25 anos. Mantido como na fonte.

## 6. Figuras

- fig01 (foto das amostras). Legenda original: "For six months, these four wood samples will be exposed to space weather on the outside of the International Space Station. (Image: ETH Zurich)". A imagem mostra uma mão com luva roxa sustentando por baixo uma moldura metálica clara, de cantos chanfrados e furos de fixação, e outra mão apontando a divisa entre as duas tiras mais claras; são quatro tiras lado a lado (duas em marrom-escuro, uma castanho-clara e uma bege). legenda_pt e texto alternativo conferem com a imagem e com a legenda original; "space weather" foi vertido como "ambiente espacial", tradução fiel ao sentido. A legenda não cita outra figura pelo número. Crédito no formato da ficha: "Crédito: ETH Zurich (2026) · direitos reservados, reprodução jornalística com crédito". Marcador [[FIGURA:fig01]] logo depois do §14, que descreve a unidade e a própria foto. Posição correta; sem alteração.
- fig02 (lançamento). Legenda original: "Launch of the SpaceX Falcon 9 rocket from Cape Canaveral in Florida on 29 November 2026 – with the wood samples of ETH Zurich on board. (Image: NASA)". A imagem mostra o Falcon 9 com coifa branca alguns comprimentos acima da plataforma, entre as torres de para-raios, com grandes nuvens de exaustão, céu inteiramente nublado, mar ao fundo e lagoa em primeiro plano. legenda_pt e texto alternativo conferem com a imagem e com a legenda original. A legenda não cita outra figura pelo número. Crédito no formato da ficha: "Crédito: NASA (2026), via ETH Zurich · domínio público". Marcador [[FIGURA:fig02]] logo depois do §29 (horário do lançamento) e antes do §30, que descreve a foto. Posição correta; sem alteração.
- Ordem das fotos conforme a ficha (amostras, depois lançamento); a cópia reduzida usada pelo Astrobiology.com não foi usada.
