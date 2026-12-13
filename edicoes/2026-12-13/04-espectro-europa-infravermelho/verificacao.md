# VERIFICAÇÃO — matéria 04 (CO₂, gelo e geologia no espectro de Europa) · edição de 13 de dezembro de 2026

Checagem feita em 13 de dezembro de 2026 contra o texto integral do preprint arXiv:2612.15726v1 (PDF de 31 páginas, "Draft version December 11, 2026"), com tabelas, apêndices e as 13 figuras abertas uma a uma, o registro do arXiv e o post do Astrobiology.com; "p. N" é a página do PDF (igual à numeração impressa) e "§N" é o parágrafo de texto da matéria, contado sem os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 310 afirmações checáveis (números, unidades, incertezas, datas, nomes, instrumentos, instituições, atribuições, relações de causa e efeito e 17 citações diretas).
- figuras.json: cerca de 85 afirmações (13 legendas, cores, eixos, escalas, créditos e textos alternativos), cada uma comparada com a legenda original e com a imagem.
- editorial.json e fonte.json: cerca de 35 afirmações (título, linha fina, chamada, tags, autores, afiliações, veículo, identificadores, licença, fontes).
- Total aproximado: 430 afirmações.
- Saldo: 7 erros ou imprecisões corrigidos, 6 suavizações, 13 acréscimos de completude, 1 correção de metadados; nenhum contexto externo novo foi acrescentado. Todas as 17 citações diretas conferem com frases existentes na fonte, sem condição suprimida.
- Um parágrafo passou de 160 palavras depois dos acréscimos e foi dividido em dois (§14 e §15); a matéria tem agora 45 parágrafos e 6.045 palavras.
- Validadores ao fim da checagem: materia APROVADO (0 erro, 0 aviso; 6.045 palavras, 45 parágrafos, 13 figuras no texto); editorial APROVADO (0 erro, 0 aviso; estimativa_palavras regravada com 6.045); figuras APROVADO (0 erro, 0 aviso); fonte APROVADO (0 erro, 0 aviso).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §16. Estava: "chamadas G235H e G395H, que juntas cobrem de cerca de 1,7 a 4,5 micrômetros". Ficou: "chamadas G235H e G395H, e os espectros usados no estudo vão de cerca de 1,7 a 4,5 micrômetros". Motivo: 1,7 a 4,5 µm é o trecho dos dados mostrado na figura dos espectros (p. 3); a configuração G395H/F290LP, pela documentação do instrumento, vai além de 5 µm, de modo que a frase atribuía ao espectrógrafo um limite que é só do recorte do estudo.
2. §37. Estava: "Nos mapas, o laranja mais intenso também não segue com exatidão as manchas verdes do caos. Em Tara, a absorção realçada se espalha pela região inteira, e em Powys se concentra no lóbulo antijoviano…", logo depois do resultado da banda de 2,7 µm. Ficou: "No mapa do complexo de 4,25 micrômetros, o laranja mais intenso também não segue…". Motivo: a fonte descreve esse padrão espacial para o complexo de 4,25 µm, no mapa inferior da figura das profundidades de absorção (p. 15); no lugar em que estava, parecia descrever a banda de 2,7 µm.
3. §10. Estava: "Uma delas, de Charles Goldberg e colegas, rendeu o mapa global do composto noticiado pelo Space Today em 9 de dezembro." Ficou: "Uma delas foi apresentada num congresso em 2025 por Charles Goldberg e colegas, o mesmo grupo cujo mapa global do composto o Space Today noticiou em 9 de dezembro." Motivo: o artigo cita Goldberg et al. 2025 como resumo de congresso (Copernicus Meetings, p. 13 e p. 30), não o artigo aceito pela The Planetary Science Journal noticiado em 9/12; os autores coincidem, mas a fonte não diz que um rendeu o outro.
4. §36. Estava: "e o caos mosqueado, descontada a inércia, 70%". Ficou: "e o caos mosqueado, descontados a inércia e os outros mapas, 70%". Motivo: o R² parcial de 0,70 do caos mosqueado desconta a inércia térmica, o caos de baixo brilho e o albedo (p. 7 e p. 29, Apêndice F e Tabela 10).
5. §11. Estava: "A luz do Sol volta da superfície decomposta em comprimentos de onda". Ficou: "A luz do Sol que volta da superfície é decomposta em comprimentos de onda". Motivo: imprecisão física; não é a superfície que decompõe a luz, e sim o espectrógrafo (p. 1, sobre espectroscopia de refletância).
6. figuras.json, fig10. Estava: "As linhas azul-esverdeada, azul e roxa são níveis de inércia térmica medidos pela sonda Galileo, de cerca de 35 a 45 J m⁻² K⁻¹ s⁻¹ᐟ²." Ficou: "As linhas roxa, azul e azul-esverdeada são níveis de inércia térmica de cerca de 35, 40 e 45 J m⁻² K⁻¹ s⁻¹ᐟ², de um mapa ajustado às temperaturas medidas pela sonda Galileo; as linhas branca e preta marcam o terreno escuro e a área mais bombardeada." Motivo: a Galileo mediu temperaturas de brilho; a inércia vem de um modelo termofísico ajustado a elas (Howes et al. 2026; p. 6 e legenda original, p. 14); a correspondência entre cor e valor foi lida na barra de cores da figura; os contornos branco e preto não eram explicados.
7. figuras.json, fig03. Estava: "centrado em 270° oeste". Ficou: "centrado perto de 270° oeste". Motivo: posição lida no gráfico, não escrita na fonte (p. 5).

### Suavização

8. §2. Estava: "sem indicação de revista, e até onde se sabe ainda não passou por revisão por pares". Ficou: "sem indicação de revista e, até agora, sem revisão por pares conhecida". Motivo: os agradecimentos do PDF citam "the referees, whose comments strengthened the clarity and impact of this work" (p. 16), o que sugere avaliação por pares em curso ou concluída; a afirmação de que o trabalho "não passou" por revisão ia além do que se sabe. A nova forma segue a ficha de apuração.
9. §42. Estava: "sem revista indicada e, até onde se sabe, ainda não passou por revisão por pares". Ficou: "sem revista indicada e sem revisão por pares conhecida". Motivo: o mesmo do item 8 (p. 16).
10. §45, última frase. Estava: "a sombra do CO₂ poderá dizer com mais clareza quanto dela vem do oceano e quanto nasce do próprio chão gelado". Ficou: "ficará mais claro quanto da sombra do CO₂ fala do oceano e quanto fala apenas do próprio chão gelado". Motivo: a forma anterior pressupunha que parte do CO₂ vem do oceano e que parte "nasce" na superfície; a fonte diz apenas que a associação com o caos, sozinha, não distingue suprimento do subsolo de condições de superfície (p. 16).
11. §45, primeira frase. Estava: "Em Tara, Powys e Annwn, o Webb continua a ver a luz perder um quarto ou mais da intensidade". Ficou: "Nos pontos mais fundos de Tara, Powys e Annwn, …". Motivo: 26,4%, 27,9% e 30,1% são máximos por *spaxel*, não médias das regiões (p. 14 e p. 15).
12. editorial.json, linha_fina. Estava: "a absorção segue um pouco mais o gelo poroso que o terreno de caos; sozinha, a banda não basta para apontar o oceano como fonte". Ficou: "a absorção segue um pouco mais o gelo de baixa inércia térmica, talvez poroso, que o caos; sozinha, a banda não basta para apontar o oceano". Motivo: o que se mede é a inércia térmica; a porosidade é interpretação "consistent with" (p. 1, p. 15, p. 16).
13. editorial.json, chamada_redes. Estava: "ligação modesta entre a absorção mais forte e um regolito poroso, capaz de prender o gás". Ficou: "ligação modesta entre a absorção mais forte e um gelo de baixa inércia térmica, talvez poroso e capaz de prender o gás". Motivo: o mesmo do item 12.

### Completude

14. §9. Acrescentado: análises independentes acham pouca correspondência entre inércia térmica e limites geológicos, com a citação "a morfologia geológica não determina de modo único o estado da superfície" (p. 8).
15. §14 (antes parte do antigo parágrafo das vistas). Acrescentado: nas bandas da G235H, as vistas aparecem como 92, 153, 252 e 332 graus (p. 7, p. 25, Tabelas 4 e 5); e que a quinta vista, de 38 graus, recuperou forma espectral parecida com as de 94, 155 e 334 graus sem ampliar os terrenos amostrados (p. 2). O parágrafo foi dividido em dois.
16. §15. Acrescentado: dados obtidos no MAST, o Arquivo Mikulski de Telescópios Espaciais, e exposições repetidas em duas ou quatro posições do telescópio (p. 17).
17. §22. Acrescentado: quando o terreno escuro entra na vista, a variação ligada ao albedo pode encobrir sinais locais da textura do gelo talvez relevantes para a retenção do CO₂ no oeste de Powys e em Annwn (p. 16).
18. §25. Acrescentado: o NaCl irradiado em Tara e no leste de Powys indica heterogeneidade de composição no caos, com contribuição incerta ao contraste da banda de 2 µm (p. 12).
19. §28. Acrescentado: nas combinações dominadas pelo lado anterior, o pico de Fresnel acompanha o caos mosqueado de forma modesta (p. 13).
20. §29. Acrescentado o terceiro grupo do pico de Fresnel: combinações com a vista posterior e sem a subjoviana (p. 6 e p. 28).
21. §30. Acrescentado: o máximo de Powys na banda de 2,7 µm é mais difuso (p. 14).
22. §33. Acrescentado: na vista posterior sozinha, a variação de forma do complexo de 4,25 µm é bem mais fraca (p. 15).
23. §35. Acrescentado: a banda de 2,7 µm usa a vista vizinha de 153 graus oeste (p. 6 e p. 29).
24. §36. "Com boa cobertura térmica" virou "com pelo menos 80% de cobertura do mapa térmico" (p. 29).
25. §37. Acrescentados os R² diretos da banda de 2,7 µm (inércia 0,82, caos mosqueado 0,26) e a atribuição de 3,14 e 2,56 áreas do borrão às bandas de 2,7 e 4,25 µm (p. 29, Tabela 10 e Apêndice F).
26. §39. Acrescentado: a sublimação preferencial do gelo pode aumentar a fração de material que não é gelo e deixar resíduos escuros (p. 15).

### Contexto externo acrescentado

Nenhum. Os acréscimos desta checagem vêm todos da fonte.

### Metadados

27. editorial.json, estimativa_palavras: 5778 → 6045, número dado pelo validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados de referência, conferidos pela redação):
- Galileu avistou as quatro grandes luas em janeiro de 1610; Europa tem cerca de 3.122 km de diâmetro (a Lua, 3.474 km), período orbital de 3,55 dias e rotação sincronizada.
- A sonda Galileo orbitou Júpiter de 1995 a 2003; seu magnetômetro registrou em Europa um campo induzido compatível com uma camada condutora; a espessura da crosta é incerta, de poucos a dezenas de quilômetros.
- Júpiter gira em menos de 10 horas (cerca de 9 h 55 min); Europa leva cerca de 85 horas por volta.
- Imagens da Galileo de Conamara Chaos e a comparação com gelo marinho; as regiões (*regiones*) de Europa levam nomes de lugares ligados a mitos celtas; Tara (colina dos reis supremos da Irlanda), Powys (reino galês) e Annwn (outro mundo das lendas galesas).
- Webb: parceria NASA, ESA e CSA, lançado em 25 de dezembro de 2021; o NIRSpec foi fornecido pela ESA; o modo IFU cobre 3″ × 3″ em elementos de 0,1″ (conferido também na documentação do instrumento por busca).
- Um segundo de arco é 1/3.600 de grau; o Planetary Spectrum Generator é ferramenta do Centro Goddard da NASA; a SVD é a base da análise de componentes principais; 3 sigma como limiar convencional de "evidência" em física.
- Juno chegou a Júpiter em 2016 e leva o JIRAM; o pico de Fresnel de 3,1 µm é mais nítido no gelo cristalino; o princípio do carvão ativado como analogia da adsorção.
- Europa Clipper lançada em 14 de outubro de 2024, com chegada prevista para abril de 2030 (coerente com a reportagem do Space Today de 10 de dezembro).
- O sal irradiado em Tara foi achado em 2019 com o Hubble (o artigo cita Trumbo, Brown e Hand 2019, sem nomear o telescópio).
- A superfície de Europa tem poucas crateras.

Confiança média (mantido, mas confirmado só por resumo de busca ou por inferência):
- A Juno passou a 352 km de Europa em 2022 (comunicado da NASA/JPL, visto em resumo de busca).
- A Galileo, pelo espectrômetro NIMS, registrou CO₂ em Europa antes do Webb (resumos de busca: McCord e colegas, 1998, com identificação de início tentativa, confirmada em trabalhos posteriores).
- Europa mede cerca de 1″ vista da Terra e ocupa uns dez *spaxels* (conta da redação e leitura das figuras).
- As analogias da pegada na neve, da praia e do sorvete com afogamentos são da redação e não atribuem nada à fonte.

## 4. Pendências para o editor humano

1. Estágio de publicação: o registro do arXiv não indica revista e o DOI do arXiv aparece como "pending registration"; o PDF, porém, agradece a "referees" e traz "©2026. All rights reserved." (p. 16). A matéria segue a ficha ("sem revisão por pares conhecida"). Se o artigo aparecer numa revista, atualizar texto, fonte.json e postagem curta.
2. Licença e direitos das figuras: o registro do arXiv dá CC BY 4.0 para a versão depositada; a linha "All rights reserved" do PDF é texto padrão do modelo da revista. As 13 figuras saem com o crédito da ficha; vale confirmar se o editor aceita a licença do arXiv como suficiente.
3. Valores lidos em gráficos (não escritos no texto da fonte): albedo de 0,22 a 0,80 (barra de cores do mapa de albedo, p. 5); inércia térmica de cerca de 35, 40 e 45 J m⁻² K⁻¹ s⁻¹ᐟ² (barra de cores, p. 14); "uns dez *spaxels*" de diâmetro (mapas pixelados, p. 22 e p. 23); lente centrada perto de 270° oeste (p. 5); faixa de 1,7 a 4,5 µm (eixo do gráfico dos espectros, p. 3).
4. Os máximos de absorção com incerteza (17,4 ± 0,6%, 15,3 ± 0,7%, 14,4 ± 0,5%; 26,4 ± 0,4%, 27,9 ± 0,3%, 30,1 ± 0,3%) estão escritos nos rótulos da figura (p. 14); o texto do artigo dá só "cerca de 17% e 15%", "cerca de 14%" e "de 26% a 30%".
5. Inconsistências da fonte: o PDF diz "Draft version December 11, 2026", e o envio ao arXiv é de 9 de dezembro (usado 9); os painéis do complexo de 4,25 µm na figura das profundidades de absorção levam as longitudes da outra configuração (153°, 92°, 332° e 252° W), diferença de 1 a 2 graus sem efeito; o resumo fala em associação "mais forte" com a inércia térmica e o corpo, em preferência "modesta" de 1,57 sigma (a matéria explica as duas coisas, §42).
6. Inferências da redação: a ligação entre o resumo de congresso de Goldberg e colegas (2025) e o artigo noticiado em 9/12 (mesmo grupo, mesmos autores, segundo a ficha daquela edição); "não se comparam diretamente com os de outros grupos" (§34), cautela da redação apoiada no alerta do dossiê; as contas da §5 abaixo.
7. Contexto confirmado só por resumo de busca: Juno a 352 km (2022); detecção de CO₂ pela Galileo/NIMS; dimensões do campo do IFU (também conhecidas da documentação).
8. Endereços: nenhum endereço novo foi aberto nesta checagem; usei o PDF e o registro do arXiv baixados na apuração e três buscas na web. Nada foi recusado pelo proxy.
9. Datas de missão sujeitas a mudança: chegada da Europa Clipper em abril de 2030 (cronograma da NASA).
10. Versão conferida: arXiv:2612.15726v1. Se surgir uma v2, conferir de novo as Tabelas 4, 5 e 10 e os rótulos da figura das profundidades de absorção, de onde vêm os números centrais da matéria.

## 5. Contas refeitas

- Combinações de vistas: 2⁴ − 1 = 16 − 1 = 15; 4 isoladas + 6 pares + 4 trios + 1 conjunto = 15. Confere.
- Volta de Europa em horas: 3,551 dias × 24 h = 85,2 h, "cerca de 85 horas". Confere. Júpiter: 9 h 55 min, "menos de dez horas". Confere.
- Europa e Lua: 3.122 km contra 3.474 km, razão 3.122 ÷ 3.474 = 0,90, "pouco menos". Confere.
- Segundo de arco: 1° = 3.600″, logo 1″ = 1/3.600 de grau. Confere.
- Tamanho aparente de Europa: com Júpiter a 4,2 UA (628 milhões de km), 3.122 ÷ 628.000.000 = 4,97 × 10⁻⁶ rad × 206.265 = 1,03″; a 6,2 UA (928 milhões de km), 0,69″. "Cerca de um" segundo de arco. Confere. Com elementos de 0,1″, 1″ ÷ 0,1″ = 10 *spaxels*, coerente com a leitura das figuras.
- Resolução espectral: Δλ = λ ÷ R; 4 µm ÷ 3.100 = 0,0013 µm; 2 µm ÷ 4.000 = 0,0005 µm. "Da ordem de um milésimo de micrômetro perto de 4 micrômetros". Confere.
- Temperatura: 100 K − 273,15 = −173,15 °C, "perto de 173 graus Celsius negativos". Confere.
- Inércia térmica do gelo maciço a 100 K: condutividade k ≈ 567 ÷ T = 5,67 W m⁻¹ K⁻¹; densidade ρ ≈ 930 kg m⁻³; calor específico c ≈ 7,037 × T + 185 = 889 J kg⁻¹ K⁻¹; I = √(k × ρ × c) = √(5,67 × 930 × 889) = √(4.690.000) ≈ 2.165 J m⁻² K⁻¹ s⁻¹ᐟ², "da ordem de 2.000". Confere (fórmulas usuais de laboratório para gelo de água, contexto externo).
- Inversão da preferência no *bootstrap*: |Z| = 1,57 dá p = 2 × [1 − Φ(1,57)] = 2 × (1 − 0,9418) = 0,1164; pela fórmula do artigo (p. 24), n_opp + 1 = p × (N + 1) ÷ 2 = 0,1164 × 5.001 ÷ 2 = 291, logo n_opp ≈ 290; 290 ÷ 5.000 = 5,8%, "cerca de 6%". Confere.
- Luz que sobra no ponto mais fundo: 100% − 30,1% = 69,9%, "cerca de 70%". Confere.
- "Mais de um quarto" e "um quarto ou mais": 26,4%, 27,9% e 30,1% são todos maiores que 25%. Confere.
- R² em porcentagem: 0,67 → 67%; 0,48 (mantido como R²); 0,91 → 91%; 0,93 → 93%; 0,29 → 29%; 0,85 → 85%; 0,70 → 70%; 0,82 e 0,26 (banda de 2,7 µm) → 82% e 26%; 0,82 (ajuste fotométrico do CO₂ na vista anterior) → 82%. Faixa do ajuste fotométrico na Tabela 3: 0,61927 a 0,92682 → "62% a 93%". Confere.
- Quedas da banda de 3 µm: o texto dá "cerca de 10% e 6%" (p. 12); a matéria usa esses valores, não a leitura dos eixos.

## 6. Figuras

- Legendas: as 13 legendas foram comparadas com a legenda original e com a imagem. Cores das curvas e dos grupos, eixos, escalas, vistas e conteúdo conferem; nenhuma legenda cita outra figura pelo número do artigo; os créditos seguem a ficha ("Crédito: Yoffe e Lunine (2026), preprint no arXiv:2612.15726 · CC BY 4.0"). Correções: fig10 (origem e valores dos contornos de inércia térmica, contornos branco e preto) e fig03 (lente "perto de" 270° oeste), descritas nos itens 6 e 7.
- Conferências pontuais: fig01, curvas azul-escura, roxa, rosa e laranja para 92–94°, 153–155°, 252–254° e 332–334° W, eixo de cerca de 1,7 a 4,5 µm, quadro ampliado de 3,0 a 4,45 µm; fig03, contorno laranja nos três painéis e escala de 0,22 a 0,80; fig04, cores e pontos de significância; fig07, grupos azul-escuro, roxo e laranja (só a vista posterior); fig08, grupos só do anterior (azul-escuro), com a subjoviana (roxo) e com a posterior sem a subjoviana (laranja), vistas mais diferentes 94° e 254° W; fig10, rótulos 15,3%, 17,4%, 14,4%, 27,9%, 26,4% e 30,1%; fig11, R = 4.000 e 3.100; fig13, R² = 0,82.
- Posição dos marcadores (todos junto do parágrafo que trata do assunto; nenhum foi movido): fig03 depois de §8 (mapas de referência); fig01 depois de §16 (bandas analisadas); fig11 depois de §17 (espectro solar do PSG); fig02 depois de §18 (decomposição); fig12 depois de §20 (projeção dos mapas); fig04 depois de §22 (quadro geral das associações); fig05 depois de §25 (bandas da G235H, 2 µm); fig09 depois de §27 (contínuos e vista subjoviana); fig06 depois de §28 (bandas da G395H, pico de Fresnel); fig08 depois de §29 (grupos de formas do pico de Fresnel); fig13 depois de §32 (correção fotométrica do modo zero); fig07 depois de §33 (formas residuais do CO₂); fig10 depois de §36 (profundidades de absorção e inércia térmica).

## 7. Rodadas finais

Auditoria final feita em 13 de dezembro de 2026, depois da revisão de texto, contra o mesmo preprint arXiv:2612.15726v1 ("p. N" é a página do PDF).

- Números de parágrafo e contagens: os "§N" e as contagens das seções 1 a 6 são os da versão conferida na checagem (6.045 palavras, 45 parágrafos). A revisão de texto não criou, apagou nem dividiu parágrafos, de modo que a numeração continua valendo para o texto final; só as contagens mudaram (6.188 palavras depois da revisão, 6.187 depois desta auditoria).
- O que a revisão de texto mudou: 37 dos 45 parágrafos (§2, §3, §5 a §9, §11 a §14, §16 a §40 e §44). Foram sobretudo troca de ordem e de verbos, frases longas partidas em duas, formas de atribuição ("escrevem os autores" virou "admite o artigo", "conclui a dupla", "na leitura de Yoffe e Lunine", "segundo Yoffe e Lunine") e explicações curtas acrescentadas (NIMS, JIRAM, ombro da banda, contínuo, estiramentos da molécula, ângulos de fase, incidência e emissão, CO₂ segregado, nome do Planetary Spectrum Generator). Nenhum valor numérico, unidade, data ou texto entre aspas mudou.
- Conferência dessas frases contra a fonte (todas as que têm número, nome, data, citação, relação de causa ou grau de certeza):
  - Conferem: §2, afiliações (os dois na Divisão de Ciências Geológicas e Planetárias do Caltech; Yoffe também no SETI Institute; Lunine também no JPL; p. 1). §6, "elétrons mais lentos" equivale a "lower-energy electrons" (p. 2). §7, a frase partida mantém o "suggest" da fonte como "indício" e a ressalva entre aspas (p. 2). §19, "o de ordem um da banda de 2,7 micrômetros na vista posterior falhou" (antes, "o primeiro componente"): a fonte diz que o primeiro modo dessa banda não é mantido na vista posterior (p. 4 e p. 19; traço na Tabela 4, p. 25); a revisão deixou a frase mais precisa. §24, "por si sós" ("Coarser grains alone", p. 11). §26, "desenho coerente com um controle importante, em grande escala, exercido pelo aquecimento diário do Sol" e "sem permitir separar uma influência da outra" (p. 12). §27, "em números arredondados, de 0,06 para 0,39 ... de 0,13 para 0,21" ("approximately", p. 13). §28, "de forma discreta" (na checagem, "modesta", p. 13) e §29, "vantagem pequena ... de 1,06 e 1,40 sigma" ("modest", p. 6 e p. 28). §36 e §37, todos os números iguais aos da checagem (Tabela 10, p. 29; p. 15). §39, sublimação preferencial e resíduos escuros (p. 15). §40, "uma das causas possíveis" ("a possible contributor") e "é coerente com perda de CO₂" ("consistent with CO2 depletion", p. 15). As quatro citações cuja atribuição mudou (§5, §11, §22, §44) seguem idênticas e conferem com p. 1, p. 6 e p. 16.
  - Corrigidas (mudança de grau de certeza): §28, estava "A supressão vai no sentido oposto e aponta, segundo o artigo, para influência da composição", ficou "A supressão vai no sentido oposto e sugere, segundo o artigo, influência da composição" (a fonte diz "suggesting a compositional influence", p. 13). §38, estava "o que casaria com a forma quase triangular", ficou "o que combina com a forma quase triangular" (a fonte afirma a compatibilidade, "consistent with the broad, approximately triangular feature", p. 16; o condicional da revisão a enfraquecia).
- Auditoria da postagem curta e do kit: números, nomes, datas e a citação conferidos com a matéria e a fonte (26,4%, 27,9% e 30,1% nos rótulos da figura das profundidades de absorção, p. 14; 29 *spaxels*, 93% e 29%, Tabela 10, p. 29; 1,57 sigma, p. 15; afiliações, p. 1; Europa Clipper com chegada em abril de 2030, coerente com a reportagem de 10/12). Aspas curvas, termos técnicos explicados na primeira vez, "Saiba mais" igual ao `url_principal` de fonte.json, palavra-chave e as quatro secundárias presentes no texto, posições do briefing iguais às dos marcadores, linha da revista com o estágio certo (preprint, sem revisão por pares conhecida). Corrigido:
  - post-blog.md, lide: estava "a força desse sinal depende também da textura do gelo, segundo um novo estudo", ficou "pode depender também" (a fonte "sugere"; o título do editorial já dizia "sugere").
  - post-blog.md, primeiro parágrafo depois do intertítulo: estava "O CO₂ se concentra em três máximos", ficou "O sinal do CO₂ tem três máximos" (o máximo é de absorção; dizer que o gás se concentra ali afirma abundância, justamente o que o artigo diz que a banda sozinha não mede; p. 1 e p. 16).
  - post-blog.md, parágrafo da pegada na neve: estava "A força e a forma das bandas de CO₂ “refletem tanto a abundância quanto a microfísica do regolito”, escreveram os autores no artigo", ficou "Os resultados sugerem que força e forma das bandas de CO₂ “refletem ...”", porque o corte da citação suprimia o "our results suggest" da frase original (p. 1).
  - post-blog.md, penúltimo parágrafo: "lançada em 14 de outubro de 2024" virou "lançada em 2024", para compensar as palavras acrescentadas e manter folga no teto de 850.
  - kit.json, seo.titulo: "…, diz estudo" virou "…, sugere estudo" (73 caracteres), coerente com o título do editorial e com a meta-descrição. Os alternativos ficaram como estavam ("diz estudo" e "pode ... aponta estudo", formas aceitas pela casa).
  - Contagens regravadas: editorial.json, estimativa_palavras 6188 → 6187; kit.json, seo.contagem_palavras 824 → 823 (contagem_paragrafos segue 17).
- Metadados: tags_blog e tags_maiusculas idênticas, 30 itens em maiúsculas; veiculo_curto ("arXiv (preprint)") e licenca_curta ("CC BY 4.0 (versão do arXiv)") presentes; os 13 créditos no formato da ficha, com autores, ano, estágio, identificador e licença; nenhuma legenda cita figura pelo número do artigo; nenhum caminho de máquina nem anotação de trabalho nos arquivos da matéria.
- Alterado por último sem nova conferência: nada. As últimas mudanças são as desta auditoria, conferidas contra a fonte como descrito acima; depois delas só foram regravadas as contagens e rodados os validadores.
- Pendências: nenhuma nova; a seção 4 continua valendo.

Estado final: reportagem com 6.187 palavras, 45 parágrafos e 13 figuras; corpo da postagem com 823 palavras em 17 parágrafos; 846 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores: fonte APROVADO, figuras APROVADO, materia APROVADO, editorial APROVADO, kit APROVADO e post APROVADO, todos com 0 erro e 0 aviso.
