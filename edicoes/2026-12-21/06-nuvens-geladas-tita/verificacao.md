# VERIFICAÇÃO — matéria 06 (nuvens geladas de Titã: fotoquímica de cristais de benzeno levitados) · edição de 21 de dezembro de 2026

Checagem feita em 22 de dezembro de 2026 contra o PDF da revista (Science Advances 12, eaec6421, versão depositada no PubMed Central, PMC13885342, versão 1), o XML do PMC, o material suplementar (SM), o comunicado da UH News de 18/12/2026, a página de fatos de Titã da NASA e o artigo da PNAS de 2025 do mesmo grupo; "p. N" é a página N de 9 do PDF do artigo, e "§N" é o N-ésimo parágrafo de texto da matéria final, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 300 afirmações (números, unidades, incertezas, datas, nomes, instrumentos, instituições, atribuições, relações de causa, citações diretas e falas), em 44 parágrafos.
- figuras.json: cerca de 40 afirmações (5 legendas, textos alternativos, créditos, páginas e rótulos), com as 5 imagens abertas e comparadas pixel a pixel com os arquivos originais da revista (idênticas).
- editorial.json: cerca de 15 afirmações (título, linha fina, chamada, fontes e papéis).
- fonte.json: cerca de 30 campos (autores, afiliações, datas, DOI, PMCID, PMID, licença, volume, financiamento).
- Total aproximado: 385 afirmações.
- Saldo: 8 erros ou imprecisões corrigidos (5 no texto e 3 nas legendas), 7 suavizações (6 no texto e 1 na legenda), 6 acréscimos de completude, 0 contexto externo novo, 1 metadado atualizado. Um parágrafo (o antigo sobre o laser ultravioleta) foi dividido em dois por ter passado de 160 palavras com os acréscimos.
- Validadores, ao fim: materia APROVADO (5.679 palavras, 44 parágrafos, 5 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO; fonte APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §1. Estava: "um som agudo demais para qualquer ouvido". Ficou: "um som agudo demais para o ouvido humano". Motivo: afirmação absoluta falsa; 58 kHz fica acima da audição humana (cerca de 20 kHz), mas dentro da de vários animais, como morcegos e gatos. A fonte só dá a frequência (p. 7).
2. §1. Estava: "paira no ar sem que nada a toque". Ficou: "paira em meio a nitrogênio sem que nada a toque". Motivo: a câmara é cheia de nitrogênio com pureza de 99,9999%, não de ar (p. 7).
3. §21. Estava: "O feixe entra por uma janela de quartzo que transmite uns 80% da luz e cobre cerca de 4,5 milímetros quadrados no cristal". Ficou: "O feixe, levemente focalizado, entra por uma janela de quartzo que transmite uns 80% da luz e chega à região do cristal com uma seção de cerca de 4,5 milímetros quadrados". Motivo: os 4,5 mm² são a seção do feixe na zona de interação ("cross section at the interaction zone ≈ 4.5 mm²"), maior que a área do próprio grão (cerca de 0,85 mm² de perfil; ver seção 5) (p. 7–8).
4. §21. Estava: "Cada pulso leva 0,9 ± 0,1 milijoule, ou 8,2 ± 0,2 × 10¹⁷ fótons por centímetro quadrado por segundo, segundo o artigo". Ficou: "Cada pulso leva 0,9 ± 0,1 milijoule, o que corresponde, segundo o artigo, a um fluxo de 8,2 ± 0,2 × 10¹⁷ fótons por centímetro quadrado por segundo". Motivo: o "ou" igualava a energia de um pulso a um fluxo por segundo; o artigo diz que a energia por pulso "corresponde" a esse fluxo, com 30 pulsos por segundo (p. 8).
5. §27. Estava: "as curvas da bifenila e do naftaleno se estabilizam ou recuam um pouco depois do máximo". Ficou: "se estabilizam ou recuam depois do máximo, algumas para perto de 70% dele, pela mesma leitura". Motivo: no gráfico, o pico de 1.148 cm⁻¹ da bifenila e o de 1.467 cm⁻¹ do naftaleno terminam em cerca de 0,71 e 0,72 do máximo; "um pouco" subestimava a queda (Fig. 4 do artigo, p. 5; leitura do gráfico).
6. §44. Estava: "É lá que a Dragonfly pretende farejar a composição da superfície a partir do fim de 2034". Ficou: "A Dragonfly pretende farejar a composição da superfície de Titã a partir do fim de 2034". Motivo: o "lá" ligava a missão ao ponto de queda dos produtos das nuvens polares; a Dragonfly vai às dunas equatoriais e à cratera Selk (matéria 04 desta edição, a partir da NASA), longe dos polos. O artigo só diz que a missão poderá sondar a composição da superfície (p. 5).
7. Legenda fig04. Estava: "sobem com força entre cerca de 800 e 1.200 segundos e depois se estabilizam ou caem um pouco. Os picos exclusivos do benzeno (embaixo) declinam devagar e depois mais depressa, à medida que o cristal é consumido". Ficou: "sobem com força sobretudo entre 800 e 1.200 segundos (um pico do naftaleno compartilhado com outra molécula começa a subir antes) e depois se estabilizam ou recuam, alguns para perto de 70% do máximo. Os picos exclusivos do benzeno (embaixo) declinam devagar e depois mais depressa, queda que os autores associam ao crescimento acelerado dos produtos". Motivo: o pico de 1.017 cm⁻¹ já sobe entre 400 e 600 s; alguns picos caem perto de 30% depois do máximo; a causa da queda do benzeno é a dos autores (p. 4–5, Fig. 4).
8. Legenda fig05. Estava: "as versões ampliadas quatro vezes marcam com asteriscos as bandas novas". Ficou: "cada um com uma versão ampliada quatro vezes; na do espectro final, asteriscos marcam as bandas novas". Motivo: só a ampliação do espectro de 2.200 s tem asteriscos (Fig. 5A, p. 6).

### Suavização

9. §12. Estava: "Análises posteriores indicaram que a assinatura combina melhor". Ficou: "Análises posteriores sugeriram que a assinatura combina melhor". Motivo: o artigo diz "suggested" (p. 1).
10. §12. Estava: "As nuvens reais são uma mistura". Ficou: "As nuvens reais provavelmente são uma mistura". Motivo: "likely compositionally mixed" (p. 2).
11. §30. Estava: "Espectros de referência dos dois gases [...] confirmaram as atribuições". Ficou: "[...] serviram de comparação para as atribuições". Motivo: a legenda da Fig. 5 diz que as referências são apresentadas "for comparison to identify products" (p. 6).
12. §32. Estava: "e só acontece porque o fóton leva a molécula a um estado excitado que se desfaz". Ficou: "e se torna possível porque o fóton leva a molécula a um estado excitado que se desfaz". Motivo: o artigo diz "accessible via dissociative electronic excitation", sem exclusividade (p. 5).
13. §33. Estava: "Daí vem o segundo anel. O vinilacetileno reage sem barreira com um radical fenila e forma naftaleno". Ficou: "Daí viria o segundo anel. O vinilacetileno pode reagir sem barreira com um radical fenila e formar naftaleno". Motivo: mecanismo proposto, no texto "can further react" (p. 5).
14. §39. Estava: "terminou em setembro de 2017, quatro meses depois do solstício". Ficou: "cerca de quatro meses depois". Motivo: de maio a setembro de 2017 são pouco menos de quatro meses (seção 5) (p. 6).
15. Legenda fig01. Estava: "Embaixo, a câmara de simulação vista de cima". Ficou: "Embaixo, o esquema da câmara de simulação". Motivo: a legenda original não diz o ponto de vista; o painel é um esquema (p. 2).

### Completude

16. §4. Acrescentado: "Segundo o artigo, todos os dados e códigos necessários para avaliar e reproduzir os resultados estão no texto ou no material suplementar." Motivo: declaração de disponibilidade de dados (p. 9).
17. §22 (parágrafo novo, desmembrado do antigo parágrafo do laser). Acrescentado: o aquecimento acústico é desprezível, os no máximo 2 K do feixe mantêm a amostra bem abaixo do ponto de fusão do gelo de benzeno e a química observada é dominada por processos desencadeados pelo ultravioleta. Motivo: Métodos (p. 7).
18. §27. Acrescentado: "Três picos que podem se sobrepor a bandas do próprio benzeno já têm área no início e crescem até 1.300 ± 100 segundos, evolução que os autores chamam de complexa." Motivo: picos 3, 4 e 15 (p. 3–4; Fig. S6B do SM).
19. §32. Acrescentado: "em que hν representa o fóton". Motivo: símbolo da equação sem explicação para o leigo (p. 5).
20. §34. Acrescentado: "Os benzenos substituídos detectados seriam, para os autores, sinal de ligações entre carbonos promovidas por radicais, também sem barreira." Motivo: interpretação do artigo para os benzenos mono e para-substituídos (p. 5).
21. §36. Acrescentado: "A conclusão ressalva que os produtos podem passar ao estado condensado ou ao gasoso conforme a temperatura e a pressão de cada zona da atmosfera, que variam com a altitude, o local e a estação." Motivo: ressalva da conclusão (p. 6). Na mesma frase seguinte, "concluem" passou a "os autores concluem", para não deixar o sujeito ambíguo.

### Contexto externo acrescentado

Nenhum. A única mudança nesse campo foi a retirada do vínculo entre a Dragonfly e o local de queda dos produtos (item 6).

### Metadados

22. editorial.json. Estava: "estimativa_palavras": 5491. Ficou: 5679. Motivo: número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta:
- Dados gerais de Titã atribuídos à NASA (1,4 bilhão de km do Sol; segunda maior lua, atrás de Ganimedes por 2%; raio de 2.575 km, maior que Mercúrio; única lua com atmosfera densa; rios, lagos e mares de metano e etano; −179 °C na superfície; órbita de 15 dias e 22 horas com rotação sincronizada; estações de mais de sete anos e ano de 29 anos terrestres; luz solar 100 vezes mais fraca e 80 minutos de viagem). Conferidos na cópia da página de fatos de Titã da NASA guardada na apuração.
- Cassini-Huygens como parceria da NASA, da ESA e da ASI; lançamento em outubro de 1997; pouso da Huygens em 14 de janeiro de 2005, o mais distante da Terra já feito; mergulho proposital da Cassini em Saturno em setembro de 2017. A chegada em 2004 e o fim em setembro de 2017 estão no artigo (p. 6); data do pouso e recorde de distância conferidos por busca na web (páginas da NASA e da ESA, lidas por resumo); o resto é conhecimento consolidado.
- Benzeno isolado por Michael Faraday em 1825, obtido do petróleo, cancerígeno reconhecido, ponto de fusão de 5,5 °C; efeito Raman descoberto por C. V. Raman em 1928, Nobel de Física de 1930; limite da audição humana em cerca de 20 kHz; naftaleno das bolinhas de naftalina, que sublima à temperatura ambiente; estrutura da bifenila; acetileno dos maçaricos e presente nos inventários de Titã desde a Voyager 1 (1980); JWST como telescópio da NASA com a ESA e a agência canadense. Conhecimento consolidado de química, física e astronomia.
- Definições didáticas (kelvin e zero absoluto, torr, mol, número de onda, incerteza de dois sigmas, carbono sp² e sp³, deconvolução, camada de ozônio). Conhecimento consolidado; as contas estão na seção 5.
- Estudo de Parker e colegas (PNAS, 2012) sobre naftaleno pela via fenila + vinilacetileno: é a referência 71 do artigo e está na matéria de 5 de dezembro do Space Today.
- Dragonfly (APL, oito rotores, gerador a radioisótopos, lançamento previsto para julho de 2028 e chegada no fim de 2034, segundo a NASA): conferido com a matéria 04 desta edição e o seu dossiê, que citam a NASA.
- Artigo da PNAS de 2025 sobre o levitador (data de 3 de fevereiro de 2025, 760 ± 10 torr, gota de 1 μL que mudou de opacidade a 270,9 ± 0,5 K, crítica aos estudos com gota sobre superfície): conferido no texto do artigo guardado na apuração.
- Falas e afirmações do comunicado (data de 18 de dezembro, cargos de Kaiser e Biswas, "fábricas químicas em miniatura", "minúsculos cristais", "condições extremamente frias", "imita a radiação do Sol", vida "como a conhecemos"): conferidas na cópia do comunicado da UH News guardada na apuração; o post do Astrobiology.com reproduz o mesmo texto.

Confiança média:
- §2, "depois de anos de escuridão": o artigo diz "prolonged darkness"; "anos" é inferência da redação a partir das estações de mais de sete anos (NASA) e da inclinação de 26,7°.
- §44, "Nos próximos anos, à medida que o polo sul de Titã caminha para o verão": equinócio de Saturno em 6 de maio de 2025 (início da primavera no sul) e solstício de verão do sul por volta de 2032, conferidos por busca na web, só pelo resumo; o artigo fala em "approaching southern summer" (p. 6).
- §40, estratosfera polar de Titã com "ar bem mais rarefeito e frio muito mais intenso" que o do experimento: qualitativo, consolidado; nenhuma fonte baixada dá a temperatura ou a pressão dessa região, e a matéria não dá número.
- Comparações do cotidiano (cabeça de alfinete para a gota de 1,2 mm; fio de cabelo mais grosso que 15 μm; lentilha; favos de mel; corda de violão; peça de montar): analogias de escala ou de forma, conferidas por ordem de grandeza.

## 4. Pendências para o editor humano

1. Valores lidos em gráficos (não estão escritos no texto da fonte; a matéria os apresenta como leitura da reportagem): o pico de 1.017 cm⁻¹ começa a subir entre 400 e 600 s (§26); as bandas do benzeno terminam entre cerca de 65% e 82% do valor inicial (§27); algumas curvas de bifenila e naftaleno caem para perto de 70% do máximo (§27 e legenda fig04).
2. Inconsistência da fonte: o texto diz que bifenila e naftaleno "appear only beyond 800 s" (p. 3), mas na Fig. 4 vários picos já têm área a 800 s e o de 1.017 cm⁻¹ sobe desde 400–600 s. A matéria cita o texto e registra a leitura do gráfico.
3. Inconsistências menores da fonte, sem efeito na matéria: pico f do infravermelho em 2.930 cm⁻¹ nos Resultados (p. 4) e 2.933 cm⁻¹ na Discussão e na Tabela S2 (a matéria usa 2.930); respiração do anel em 998 cm⁻¹ no texto e 997 cm⁻¹ na Tabela 1; estiramentos C─H do gelo em 3.062 e 3.051 cm⁻¹ no texto e 3.063 e 3.051 cm⁻¹ na Tabela S1; termosfera a partir de 650 km no esquema da Fig. 1 e química a partir de cerca de 700 km no texto.
4. Inconsistência da fonte: o artigo diz que a gota "undergoes freezing while levitating at a temperature of 262.1 ± 0.5 K" (p. 2), mas a Fig. 2 mostra mudança de aspecto a 273,8 K. A matéria trata 262 K como temperatura do experimento e diz que o texto não dá a temperatura exata de solidificação.
5. Inferência da coordenação mantida (§16): "Antes do resfriamento, a câmara recebeu nitrogênio [...] a 293 K [...] e a 700 torr". Os Métodos dizem "During the experiments, the chamber was filled with nitrogen gas [...] at a temperature of 293 K and a total pressure of 700 torr" (p. 7), e os Resultados dão ~700 torr como pressão de operação a 262 K (p. 2). A leitura "antes do resfriamento" é da ficha de apuração; o artigo não explica como a pressão se manteve depois do resfriamento.
6. Inconsistência da fonte: ventos de até 200 m/s "in the stratosphere" atribuídos à referência 76 (p. 6), cujo título trata de um jato na termosfera. A matéria atribui o número ao artigo.
7. Fluxo de fótons: com os números do próprio artigo (0,9 mJ, 255 nm, 30 Hz, 4,5 mm²), a conta da redação dá cerca de 7,7 × 10¹⁷ fótons por cm² por segundo antes da janela (6,2 × 10¹⁷ com 80% de transmissão), mesma ordem de grandeza dos 8,2 ± 0,2 × 10¹⁷ declarados; a incerteza de ±0,2 é menor que a que decorreria de ±0,1 mJ. A matéria usa o valor do artigo.
8. O artigo dá a recombinação de dois radicais fenila como "exoergic by 27 kJ mol⁻¹" (p. 5); o número não foi conferido em outra fonte e não foi usado, como pede a ficha.
9. Novidade: o artigo diz que a fotólise de cristais de benzeno rumo a aromáticos maiores "has not been explored in laboratory simulation experiments to date" (p. 1–2), mas cita trabalhos anteriores com gelos de benzeno voltados a Titã (Mouzay e colegas, 2021; Couturier-Tamburelli e colegas, 2024 e 2025). A matéria registra as duas coisas e põe a novidade no cristal isolado e no acompanhamento simultâneo de sólido e gás.
10. Inferências da redação, apresentadas como tais no texto: cristais de Titã "mil vezes menores" se tiverem da ordem de um micrômetro (o artigo só diz "micrometer-sized"); conversão de 210 dias como "regra de três" pela dose de fótons; vapor do teste em branco equivalente a cerca de 4 partes por milhão; "anos de escuridão" no polo; o gelo como "estação de reciclagem".
11. Contexto confirmado só por resumo de busca: data do pouso e recorde de distância da Huygens; equinócio de Saturno em maio de 2025 e solstício de verão do sul por volta de 2032.
12. Estágio de publicação: publicado na Science Advances em 18 de dezembro de 2026, com revisão por pares; versão conferida é a 1 do PMC (liberada em 19/12/2026). Uma correção ou errata posterior pode mudar números; vale conferir antes de republicar.
13. Licença e direitos: artigo e figuras em CC BY-NC 4.0 (atribuição, uso não comercial). As 5 figuras entram inteiras, sem corte nem retoque, com crédito. Se o Space Today tiver receita ligada à página (anúncios, assinatura, patrocínio), a cláusula não comercial precisa ser avaliada pelo editor. Material suplementar não entra (a Fig. S9 tem direitos da Elsevier). A imagem de destaque do comunicado e do post (ilustração sem crédito, com indícios de geração por inteligência artificial) não foi usada. O artigo da PNAS de 2025 (CC BY-NC-ND) serviu só de contexto, sem figura.
14. Atribuição de Biswas: o comunicado o apresenta como pesquisador de pós-doutorado da UH Mānoa; o artigo dá como endereço atual o IISER TVM, na Índia. A matéria traz as duas informações, cada uma com sua fonte.
15. Datas da Dragonfly (julho de 2028 e fim de 2034) vêm da notícia da NASA usada pela matéria 04 desta edição; não foram reabertas nesta checagem.
16. Endereços que não abriram ou não foram abertos: www.science.org (fora da lista liberada; o artigo completo veio do PMC) e o site do grupo de Kaiser (conexão reiniciada na apuração). O comunicado da UH News foi lido na apuração, depois da liberação do host; o filme S1 e os dados S1 do material suplementar não foram baixados.
17. Versão conferida: PDF da revista no PMC (9 páginas, PMC13885342 v1), XML do PMC e PDF do material suplementar.

## 5. Contas refeitas

- 262,1 K − 273,15 = −11,05 °C, "cerca de −11 °C" (§1, §18, legenda fig02). Confere.
- 293,1 K − 273,15 = 19,95 °C, "perto de 20 °C" (legenda fig02); 293 K = 19,85 °C, "perto de 20 °C" (§16). Confere.
- 273,8 K − 273,15 = 0,65 °C, "perto de 0,7 °C" (§18). Confere.
- 220 K − 273,15 = −53,15 °C, "perto de −53 °C" (§40). Confere.
- 700 torr ÷ 760 torr/atm = 0,921 atm, "cerca de 0,92 atmosfera" (§16). Confere.
- 1,45 atm ÷ 1 atm = 1,45, ou 45% a mais, "quase metade a mais" (§7). Confere.
- 2.200 s ÷ 60 = 36,67 min = 36 min 40 s, "quase 37 minutos" (§1, §23). Confere.
- De 26/9/2025 a 16/11/2026: 13 meses e 21 dias, "quase 14 meses" (§4). Confere.
- 8,95 × 10⁻⁷ × 10⁶ = 0,895 por milhão, "perto de 0,9 molécula por milhão" (§11). Confere.
- 2,2 × 10⁻¹⁰ × 10⁹ = 0,22 por bilhão (§11). Confere.
- 8,95 × 10⁻⁷ ÷ 2,2 × 10⁻¹⁰ = 4.068, "passa de 4 mil vezes" (§11). Confere.
- 3,28 μm = 3,28 × 10⁻⁴ cm; 1 ÷ 3,28 × 10⁻⁴ = 3.049 cm⁻¹ (§10). Confere.
- Comprimento de onda do ultrassom: 343 m/s ÷ 58.000 Hz = 5,91 mm; 2,5 × 5,91 = 14,8 mm (§16). Confere com o artigo.
- Vapor do teste em branco: n(N₂) = P ÷ kT = 93.326 Pa ÷ (1,381 × 10⁻²³ J/K × 262 K) = 2,58 × 10²⁵ m⁻³ = 2,58 × 10¹⁹ cm⁻³; 10¹⁴ ÷ 2,58 × 10¹⁹ = 3,9 × 10⁻⁶, "umas 4 partes por milhão" (§28); a 293 K, 4,3 por milhão. Confere.
- Energia do fóton de 255 nm: 1.239,84 eV·nm ÷ 255 nm = 4,862 eV; 4,862 × 96,485 kJ/mol por eV = 469,1 kJ/mol, "4,86 elétrons-volt [...] uns 469 quilojoules por mol, pouco acima" dos 465 kJ/mol (§32). Confere.
- Fluxo do laser (pendência 7): energia do fóton = 6,626 × 10⁻³⁴ × 2,998 × 10⁸ ÷ 255 × 10⁻⁹ = 7,79 × 10⁻¹⁹ J; 0,9 × 10⁻³ J ÷ 7,79 × 10⁻¹⁹ J = 1,16 × 10¹⁵ fótons por pulso; × 30 pulsos/s = 3,47 × 10¹⁶ fótons/s; ÷ 0,045 cm² = 7,7 × 10¹⁷ fótons/(cm²·s); × 0,8 = 6,2 × 10¹⁷.
- Laser contra Sol: 8,2 × 10¹⁷ ÷ 10¹⁴ = 8.200, "cerca de 8.200 vezes" e "milhares de vezes" (§37, §42). Confere.
- Projeção para Titã: 2.200 s × 8.200 = 1,804 × 10⁷ s; ÷ 86.400 s/dia = 208,8 dias, "uns 209 dias" (o artigo diz cerca de 210); 15 dias e 22 horas = 15,917 dias; 208,8 ÷ 15,917 = 13,1, "pouco mais de 13 dias locais" (§37). Confere.
- 200 m/s × 3,6 = 720 km/h (§38). Confere.
- Volume da gota como esferoide de 1,2 × 1,2 × 0,9 mm: 4/3 × π × 0,6 × 0,6 × 0,45 = 0,679 mm³ = 0,68 μL, "uns 0,7 microlitro" (§18, legenda fig02). Confere com o valor impresso na Fig. 2.
- Área de perfil da gota: π/4 × 1,2 mm × 0,9 mm = 0,85 mm², menor que a seção de 4,5 mm² do feixe (item 3).
- Tamanho: 1,2 mm ÷ 1 μm = 1.200, "mil vezes menores em diâmetro", condicionado a cristais de cerca de 1 μm (§41). Confere como ordem de grandeza.
- Solstício de verão do norte (24 de maio de 2017) ao fim da Cassini (15 de setembro de 2017): 114 dias, cerca de 3,7 meses, "cerca de quatro meses" (§39). Confere depois da correção.
- Zero absoluto em −273,15 °C (§18); 1 torr = 1/760 atm (§16); 2σ ≈ 95,4% numa distribuição normal, "cerca de 95%" (§26). Confere.

## 6. Figuras

- fig01 (Fig. 1 do artigo, p. 2): legenda conferida com o esquema; camadas a 45, 310 e 650 km, ultravioleta extremo, partículas e raios cósmicos sobre o metano, condensação do benzeno na camada espessa de névoa, HPAs ("Intensifies haze layer") e hidrocarbonetos de cadeia curta ("Sustains total hydrocarbon budget") batem com a imagem. Corrigido "vista de cima" (item 15). Marcador depois do §13 e antes do §14, que descreve o desenho; posição correta.
- fig02 (Fig. 2, p. 3): dimensões (1,2 × 0,9 mm; 0,7 μL), temperaturas dos seis quadros (293,1 a 262,1 K) e espectros Raman do líquido (embaixo) e do gelo (em cima), de ν1 a ν12, conferidos. O erro de digitação "Peak fiiting" está no original e não foi retocado. Marcador depois do §18 (congelamento da gota) e antes do §19 (espectros do líquido e do gelo); posição correta.
- fig03 (Fig. 3, p. 3): 12 espectros, de 0 a 2.200 s, com eixo até 2.400 s; asteriscos nas bandas novas; 17 picos numerados na decomposição, 11 deles atribuídos (sozinhos ou em conjunto) à bifenila ou ao naftaleno, o que sustenta o "sobretudo"; dois quadros ampliados. Sem correção. Marcador depois do §23 (subtração, deconvolução e 17 picos); posição correta.
- fig04 (Fig. 4, p. 5): legenda corrigida (item 7). Picos usados conferidos (bifenila: 9, 10, 12, 14 e 16; naftaleno: 7, 8, 13 e 17; benzeno: ν5, ν8, ν9 e ν12); barras de erro de 2σ. Marcador depois do §26 (perfis no tempo) e antes do §27 (bandas do benzeno); posição correta.
- fig05 (Fig. 5, p. 6): legenda corrigida (item 8). Faixas rosa (acetileno), azuis (vinilacetileno) e cinza (benzeno), letras dos picos e detalhe de 3.000 a 2.800 cm⁻¹ conferidos. Marcador depois do §30 (vinilacetileno e decomposição da faixa de 3.020 a 2.800 cm⁻¹); posição correta.
- Todas: imagem idêntica, pixel a pixel, ao arquivo original da revista depositado no PMC; figura inteira, sem separar painéis; crédito "Crédito: Biswas et al. (2026), Science Advances, doi:10.1126/sciadv.aec6421 · CC BY-NC 4.0", como pede a ficha; páginas e rótulos originais corretos; nenhuma legenda cita outra figura pelo número do artigo.

## 7. Rodadas finais

Auditoria final em 22 de dezembro de 2026, depois da revisão de texto, da postagem curta e do kit, contra o PDF da revista, o XML do PMC, o material suplementar, o comunicado da UH News e a página de fatos de Titã da NASA.

### Numeração

Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.679 palavras, 44 parágrafos, 5 figuras). A revisão de texto manteve os 44 parágrafos e os marcadores de figura nos mesmos lugares (depois dos §13, §18, §23, §26 e §30), mas trocou conteúdo de lugar: o resultado central passou ao §3; data, revista, título, autores e afiliações, ao §4; envio e aceitação, licença, financiamento, contribuições e disponibilidade de dados, ao §5 (o acréscimo do item 16 está agora no §5, e a conta dos “quase 14 meses” da seção 5 também); a definição de kelvin saiu do §18 para o §16; e a frase do §44 sobre a Dragonfly (item 6) foi retirada, de modo que as datas da missão ficam só no §43. As demais referências das seções 2 a 6 continuam valendo para o mesmo parágrafo.

### O que a revisão de texto mudou e a conferência dessas frases

A revisão reescreveu frases em 43 dos 44 parágrafos (só o §35 ficou intacto) e nas cinco legendas, e levou o texto de 5.679 para 5.921 palavras. A comparação foi feita parágrafo a parágrafo, palavra a palavra, entre a cópia anterior à revisão e a versão final. As 36 citações diretas ficaram idênticas, e nenhum número mudou: só saíram a repetição dos “uns 15 litros” no §16 (o dado segue no §1) e o “2034” da frase retirada do §44 (segue no §43). Cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi conferido contra a fonte.

Mudanças de sentido encontradas e corrigidas:

1. §4. Estava: “Wang aparece ligado à Faculdade de Física de Engenharia [...]”. Ficou: “Wang, pela mesma fonte, está hoje ligado à Faculdade de Física de Engenharia [...]”. Motivo: a reescrita perdeu o “hoje”; o artigo dá esse vínculo como endereço atual, não como afiliação do trabalho (p. 1).
2. §10. Estava: “Essa unidade, o número de onda (lê-se “por centímetro”), conta quantas ondas [...]”. Ficou: “Essa unidade (lê-se “por centímetro”) mede o número de onda, que conta quantas ondas [...]”. Motivo: o parêntese acrescentado fazia o nome da grandeza (número de onda) ser lido como a unidade (cm⁻¹).
3. §33. Estava: “O vinilacetileno, que ainda pode nascer da união de dois acetilenos”. Ficou: “que também pode nascer”. Motivo: “ainda” podia ser lido como “no futuro”; o artigo diz “can also be originated from the dimerization” de acetileno (p. 5).

Imprecisão anterior à revisão, achada na mesma leitura e corrigida:

4. §20. Estava: “Um sensor de diodo de silício e uma câmera infravermelha mediram a temperatura da amostra com diferença de até 1 K entre si”. Ficou: “Um sensor de diodo de silício, ao lado da amostra, mediu a temperatura da câmara, e uma câmera infravermelha mediu a da própria amostra. Depois do equilíbrio térmico, as duas leituras diferiram em até cerca de 1 K.” Motivo: o sensor monitora a temperatura da câmara, junto à amostra; a câmera mede a da gota ou do gelo; a concordância “within ∼1 K” vale depois do equilíbrio térmico (Métodos, p. 7).

Mudanças conferidas e mantidas (sentido preservado ou mais próximo da fonte): §8, “revelou em Titã um mundo ‘semelhante à Terra’” (“exposing Titan as a unique, earthlike world”, p. 1); §9, ultravioleta extremo como “a faixa de ondas mais curtas do ultravioleta” (equivalente a “mais energética”); §12, “provavelmente” virou “ao que parece” (mesmo grau de incerteza de “likely”, p. 2); §22, fótons de “energia mais baixa” que “chegam em abundância” à estratosfera e à troposfera (“abundant low-energy UV photons penetrate”, p. 2); §26, “só aparecem depois de 800 s” e “então crescem de forma abrupta” (“followed by a sharp buildup”, p. 3); §29, “O teste garante” (“this finding ensures”, p. 4); §31, máximo do vinilacetileno “por volta dos 1.400 segundos” (texto: “after ∼1400 s”; o gráfico do material suplementar mostra o máximo em 1.400 s); §36, produtos que “ajudariam a formar” uma névoa passageira (“may promote transient haze”, p. 5); §39, “pouco menos de quatro meses” (114 dias, seção 5) e evolução que “segue mal conhecida” (“remains poorly constrained”); §43, a Dragonfly permitiria “trazer novas pistas sobre o destino desses produtos” (“reveal more insights on this”, p. 5); §44, retirada da frase sobre a Dragonfly sem perda de dado. Legendas: fig01 a fig05 reescritas sem mudança de sentido; a orientação da pilha de espectros da fig03 (início na base, 2.200 segundos no topo) foi conferida na imagem.

### Auditoria da postagem curta e do kit

Conferidos contra a matéria e a fonte todos os números, nomes, datas e citações de post-blog.md, de kit.json (título SEO, alternativos, linha fina, meta-descrição, chamada, manchete, parágrafos do meta-texto e briefing) e de editorial.json: Huygens em 1655, 1,4 bilhão de quilômetros, mais de nove vezes a distância Terra-Sol (9,5 UA), maior que Mercúrio e −179 °C (página da NASA); 94,2% e 5,65%; CIRS, Cassini de 2004 a 2017, abaixo de uns 300 km; 18 de dezembro de 2026, cinco autores na ordem certa e financiamento da NASA; 15 litros, 1,2 mm, 262 K e −11 °C; 58 kHz, “quase o triplo” de 20 kHz; 255 nm e 30 pulsos por segundo; 800 s; 200 s (o gráfico de perfis do infravermelho, no material suplementar, mostra acetileno e vinilacetileno com área já aos 200 s); 35% da massa; 10¹⁴ fótons, ou 100 trilhões; 8.200 vezes; 210 dias terrestres e 13 dias de Titã, cada um com quase 16 dias terrestres; fim de 2034 para a Dragonfly (NASA, como na matéria 04). A fala de Kaiser é tradução fiel do comunicado, com o “podem” mantido e atribuída como pede a ficha; “continua mal compreendido” traduz “remains poorly understood” (p. 1). Termos técnicos explicados; estágio de publicação certo; linha da revista e “Saiba mais” iguais aos da ficha, com o link de url_principal; palavra-chave e secundárias presentes no texto; aspas curvas no corpo. Os marcadores [IMAGEM 1], [IMAGEM 2] e [IMAGEM 3] estão antes dos parágrafos 1, 10 e 16, como diz o briefing.

Corrigido:

5. post-blog.md, fecho. Estava: “o grupo de Honolulu pretende aproximar a câmara das condições da lua e testar gelos misturados”. Ficou: “o artigo prevê uma câmara mais próxima das condições da lua e testes com gelos misturados”. Motivo: promessa maior que a fonte; o artigo fala em desenvolvimentos futuros da plataforma para emular melhor a estratosfera polar e oferece o trabalho como base para experimentos futuros com gelos mistos, sem anunciar que o grupo os fará (p. 2).
6. kit.json, seo.titulo. Estava: aspas retas em ‘naftalina’ (forma 'naftalina'). Ficou: “naftalina”, com aspas curvas.
7. kit.json, meta_texto, parágrafo 1. Estava: “congelaram o grão a −11 °C”. Ficou: “congelaram o grão, mantido a −11 °C,”. Motivo: 262 K é a temperatura do experimento; a gota muda de aspecto já a 273,8 K (pendência 4).

### Metadados

tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas. estimativa_palavras atualizada de 5.921 para 5.942 depois das correções 1 a 4; seo.contagem_palavras (828) e seo.contagem_paragrafos (18) conferem com o validador. fonte.json traz veiculo_curto (“Science Advances”) e licenca_curta (“CC BY-NC 4.0 (Atribuição-NãoComercial)”). Os cinco créditos de figura trazem autor, ano, revista, DOI e licença; nenhuma legenda cita figura pelo número do artigo. Nenhum arquivo da pasta tem caminho de máquina nem anotação de trabalho; as cinco imagens não têm metadados de texto.

### Alterado por último sem nova conferência

As correções 1 a 7 desta seção foram conferidas contra a fonte por este auditor ao serem escritas, mas não passaram por nova rodada independente de checagem nem de revisão. Nenhuma pendência nova surgiu; a seção 4 continua valendo.

Estado final: reportagem com 5.942 palavras, 44 parágrafos e 5 figuras; postagem com 828 palavras em 18 parágrafos no corpo e 845 palavras contando corpo, intertítulo, linha da revista e “Saiba mais”; validadores de fonte, figuras, matéria, editorial, kit e postagem APROVADOS (0 erro, 0 aviso).

Revisão final da edição (22 de dezembro de 2026; achados confirmados pelos verificadores): (a) post-blog.md, parágrafo 15 do corpo. Estava: “fótons, as partículas de luz, por centímetro quadrado a cada segundo, umas 8.200 vezes menos que o laser. Pelas contas dos autores, o mesmo efeito levaria [...], cada um com quase 16 dias terrestres”. Ficou: “fótons, partículas de luz, por centímetro quadrado por segundo, umas 8.200 vezes menos que o laser, pelas contas da reportagem. Para os autores, o mesmo efeito levaria [...], de quase 16 dias terrestres cada”. Motivo: a razão de 8.200 é conta da reportagem (8,2 × 10¹⁷ ÷ 10¹⁴) e estava sem atribuição, colada à conta dos autores. O artigo só dá os dois fluxos (laser, p. 3 e p. 8; Sol na estratosfera de Titã, p. 6) e os 210 dias terrestres ou 13 dias de Titã (p. 6). (b) post-blog.md, parágrafo 9 do corpo. Estava: “Então um laser disparou luz ultravioleta de 255 nanômetros, que o benzeno absorve [...]. Técnicas de espectroscopia, que identificam moléculas pela luz, acompanharam o sólido e o gás, porque cada ligação química vibra”. Ficou: “Um laser disparou luz ultravioleta de 255 nanômetros, milionésimos de milímetro, que o benzeno absorve [...]. A espectroscopia, que identifica moléculas pela luz, acompanhou o sólido e o gás, porque cada ligação vibra”. Motivo: a unidade aparecia sem explicação na primeira vez, contra o prompt 03 (255 nm nas p. 2, 3 e 7); os cortes mantêm o parágrafo em 48 palavras. (c) kit.json, seo.titulo. Estava: “naftalina”, com aspas duplas curvas. Ficou: 'naftalina', com aspas simples retas, como pedem o prompt 03 e o formatos.md (seção 9, linha de seo.titulo). Isso desfaz a correção 6 desta seção, que aplicou ao título SEO a regra de aspas curvas da postagem; o título segue com 72 caracteres. (d) figuras.json, legenda da fig04. Estava: “ficam perto de zero no começo, sobem com força [...] começa a subir antes) e depois se estabilizam ou recuam”, numa frase de 51 palavras. Ficou: “ficam perto de zero no começo e sobem com força [...] começa a subir antes). Depois se estabilizam ou recuam”, em frases de 39 e 12 palavras. Motivo: teto de 50 palavras por frase; o conteúdo não mudou (pico de 1.017 cm⁻¹ do naftaleno e do benzeno p-substituído na Tabela 1, p. 4; “sharp buildup until 1300 ± 100 s”, p. 3). Não aplicada: a outra redação proposta para essa legenda, que levava o parêntese para uma frase nova no fim (“antes dos demais”) e deixava a legenda com 102 palavras; ficou a que só divide a frase e mantém 100. Os números das quatro trocas foram conferidos no PDF da revista. index.html, kit.html e edicao-completa.html ficam para a remontagem da coordenação. Conferência independente desta rodada: as quatro trocas foram refeitas contra o PDF, nas páginas citadas acima, e os números conferem. Frases, aspas, marcadores e JSON foram conferidos, sem defeito novo. Só o começo desta linha mudou, para o formato “Revisão final da edição:”.

Estado final: reportagem com 5.942 palavras, 44 parágrafos e 5 figuras; postagem com 828 palavras em 18 parágrafos no corpo e 845 palavras contando corpo, intertítulo, linha da revista e “Saiba mais”; validadores de fonte, figuras, matéria, editorial, kit e postagem APROVADOS (0 erro, 0 aviso).

Revisão final da edição (coordenação): dossie.md, item 2 das ideias de abertura: "segundo a conta dos próprios autores" → "pela conta da reportagem", em acordo com o item CONTA DA REDAÇÃO do próprio dossiê, com a reportagem (§37) e com a postagem; contagens sem mudança.

Estado final: reportagem com 5.942 palavras, 44 parágrafos e 5 figuras; postagem com 828 palavras em 18 parágrafos no corpo e 845 palavras contando corpo, intertítulo, linha da revista e “Saiba mais”; validadores de fonte, figuras, matéria, editorial, kit e postagem APROVADOS (0 erro, 0 aviso).
