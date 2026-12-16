# VERIFICAÇÃO — matéria 10 (vesículas de lipídios em gota que seca e volta a molhar) · edição de 15 de dezembro de 2026

Checagem feita em 16 de dezembro de 2026 contra o PDF integral do preprint arXiv:2612.13576v1 (32 páginas: artigo nas p. 1 a 23 e material suplementar nas p. 24 a 32), a página do registro no arXiv, o post do Astrobiology.com de 15 de dezembro e resumos no PubMed das fontes de contexto; "p. N" é a página do PDF, e "SI p. N", quando aparece, é a numeração interna do suplemento (SI p. 1 = p. 24). Os parágrafos (§) são contados no texto final, sem os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 290 afirmações checáveis (números, unidades, incertezas, datas, nomes, instituições, instrumentos, citações diretas, relações de causa e efeito e contexto externo) nos 46 parágrafos finais.
- figuras.json: 13 legendas, com cerca de 85 afirmações, comparadas com as legendas originais e com as imagens; 13 créditos e 13 marcadores de posição.
- editorial.json: título, linha fina, chamada para redes e lista de fontes, cerca de 20 afirmações.
- fonte.json: autores, afiliações, veículo, estágio, identificadores, licença e citação, cerca de 20 afirmações; nada a corrigir.
- Saldo: 10 erros ou imprecisões corrigidos (6 no texto, 1 no título, 3 em legendas), 4 suavizações, 9 acréscimos de completude (7 no texto, 2 em legendas) e 1 parágrafo dividido; nenhum contexto externo novo foi acrescentado.
- Validadores ao final: `validar.py materia` APROVADO (5584 palavras, 46 parágrafos, 13 figuras no texto, 0 erro, 0 aviso); `validar.py editorial` APROVADO (estimativa_palavras regravada para 5584); `validar.py figuras` APROVADO (13 figuras, 0 erro, 0 aviso).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §28. Estava: "Enquanto o filme ficou coberto por uma coluna de líquido parado, nada aconteceu." Ficou: "Enquanto o filme ficou submerso, sem evaporação, nenhum tubo se formou." Motivo: a fonte diz só que não se viram figuras de mielina enquanto o filme esteve imerso; a hidratação e o inchaço do filme acontecem, e "líquido parado" não está no artigo (p. 8 e 10; Figura S3, p. 27).
2. §29. Estava: "a dinâmica física da hidratação e as forças hidrodinâmicas governam a formação das estruturas". Ficou: "governam predominantemente a formação das estruturas". Motivo: o original diz "predominantly govern" (p. 10).
3. §30. Estava: "facilita a hidratação das bicamadas e o descolamento do filme". Ficou: "o descolamento delas do filme". Motivo: quem se descola são as bicamadas ("their detachment from the lipid film", p. 10); a frase anterior sugeria o filme se soltando do vidro.
4. §12. Estava: "o clorofórmio, muito volátil, evapora em segundos nos dois casos". Ficou: "evapora em segundos ou menos nos dois casos". Motivo: a fonte diz "within seconds" em ar ambiente e "within tenths of a second" em alta pressão de vapor (p. 5); a redação nova não afirma o que a fonte não diz e não reproduz a frase estranha do original.
5. §32. Estava: "As observações ao microscópio independem dessas contas, que afetam as estimativas de força discutidas a seguir." Ficou: "As observações ao microscópio independem dessas contas, mas o raio da gota entra na estimativa de força discutida a seguir." Motivo: a pressão osmótica e a receita do tampão não entram na conta do cisalhamento, que usa viscosidade, velocidade, altura e raio da gota (equação 2, p. 11; SI p. 9, p. 32).
6. §33. Estava: "e fica quase nula no centro, onde ficam os brotos". Ficou: "e é mínima no centro, onde ficam os brotos". Motivo: o gráfico da Figura 5b (p. 11) mostra décimos de micropascal no centro, não zero; o §34 já dava esse valor.
7. Título (editorial.json): descrito em Metadados, item 22.
8. Legenda de fig04: descrita em Metadados, item 24.
9. Legenda de fig05: descrita em Metadados, item 25.
10. Legenda de fig11: descrita em Metadados, item 28.

### Suavização

11. §3. Estava: "a estrutura básica de toda membrana celular". Ficou: "a estrutura básica das membranas celulares". Motivo: afirmação absoluta; algumas arqueias têm membranas de monocamada de lipídios tetraéter (contexto consolidado).
12. §6. Estava: "são feitas as membranas de todas as células vivas". Ficou: "de praticamente todas as células vivas". Motivo: o mesmo do item 11.
13. §13. Estava: "e nenhum microscópio óptico resolve essa escala". Ficou: "e os microscópios ópticos comuns não resolvem essa escala". Motivo: técnicas ópticas de super-resolução chegam perto dessa escala; a fonte diz apenas que a microscopia usada no estudo "does not resolve structures at the nanometer scale" (p. 8).
14. §42. Estava: "Marte entrou na conversa em 2023". Ficou: "Marte acrescentou um capítulo a essa conversa em 2023". Motivo: a frase sugeria que o tema dos ciclos de secar e molhar só chegou a Marte em 2023, o que não foi apurado; o resumo de Rapin et al. (2023) não reivindica primazia.

### Completude

15. §11. Acrescentado o instrumento do perfilômetro: "o VK-X200, da Keyence, que usa luz violeta de 408 nanômetros" (p. 17).
16. §13. Acrescentado que o GISAXS foi feito "com a solução diluída, de 5,5 mM, sobre vidro com a escova polimérica" (p. 6). Com o acréscimo, o parágrafo passou de 160 palavras e foi dividido em dois: o novo §14 começa em "Na linha de luz P03".
17. §17. Acrescentado: "Em seguida, a varredura foi repetida sobre o filme já seco." (p. 6: "The scan is repeated twice with the second scan during the fully dried stage").
18. §19. Acrescentado: "No detector, a distância do P2 até esse reflexo é cerca do dobro da distância do P1." (p. 6), que sustenta a explicação do pico secundário.
19. §31. Acrescentado: "Segundo a seção de métodos, o PEG foi dissolvido no próprio tampão de sacarose, e não em água pura." (p. 16). É relevante porque o teste com PEG não é um teste sem sacarose.
20. §32. Acrescentados o valor impresso e o calculado ("0,49 quilopascal, fica mil vezes abaixo dos cerca de 496 que a fórmula dá") e a inconsistência "a tabela fala em PEG dissolvido em água" (Tabela 2 do suplemento, p. 31; métodos, p. 16).
21. §35. Estava: "mostram conjuntos de uma camada só e de várias, distinguíveis como as camadas de uma cebola cortada." Ficou: "mostram conjuntos de uma camada só e de várias. Na fluorescência, os de várias camadas brilham mais; no contraste de fase, suas camadas se distinguem como as de uma cebola cortada." Motivo: a fonte separa os dois métodos (p. 13).

### Contexto externo acrescentado

Nenhum. O contexto externo que já estava no texto foi conferido (seção 3).

### Metadados

22. editorial.json, título. Estava: "Gota com açúcar que seca e volta a molhar leva lipídios a formar tubos e vesículas gigantes". Ficou: "Gota que seca e volta a ser molhada com água açucarada leva lipídios a formar tubos e vesículas gigantes". Motivo: a gota que seca primeiro é a de lipídios em clorofórmio; a água com açúcar é a segunda gota, que reidrata o filme e depois evapora (p. 3, 8 e 16). O título antigo atribuía o ciclo inteiro à gota com açúcar.
23. editorial.json, estimativa_palavras: de 5466 para 5584 (número do validador).
24. figuras.json, fig04. Estava: "Os desenhos (g, h) ilustram o fluxo de Marangoni, dirigido ao centro, puxando um tubo". Ficou: "O desenho (g) ilustra a recirculação entre o fluxo capilar e o de Marangoni, e o (h), o fluxo de Marangoni, dirigido ao centro, puxando um tubo". Motivo: o painel g mostra os dois fluxos em laço (legenda original: "capillary and solutal Marangoni flow", p. 9).
25. figuras.json, fig05. Estava: "quase nula no meio". Ficou: "mínima no meio, em décimos de micropascal". Motivo: leitura do gráfico (p. 11), como no item 6.
26. figuras.json, fig07. Acrescentado que (d), (g) e o histograma (f) são de "estruturas recolhidas da gota" (legenda original, p. 14; coleta descrita na p. 19).
27. figuras.json, fig08. Acrescentada a concentração: "solução de lipídios de 5,5 milimolar" (p. 4: a Figura S1 é a medida de 5,5 mM em vidro limpo).
28. figuras.json, fig11. Estava: "Os dois movimentos aparecem por toda a gota, o que os autores associam a um vórtice de recirculação." Ficou: "Os dois movimentos aparecem por toda a gota; para os autores, os fluxos para dentro e para fora, de velocidades semelhantes, formam um vórtice de recirculação." Motivo: os autores ligam o vórtice à semelhança das velocidades ("similar value and trend", p. 9), não à distribuição das trajetórias.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta:

- Deegan e colegas, Universidade de Chicago, *Nature*, 1997, explicação do anel de café (§8): a referência 11 do artigo dá revista e ano; afiliação e coautoria de Sidney Nagel (§39) são fato consolidado.
- Zou e Nagel, Universidade de Chicago, 2006: "Myelins only form and grow in the presence of a driving stress; when the stress is removed, the myelins retract" (resumo no PubMed, PMID 16712041). Confirma o "só se formam e crescem" do §39.
- Hanczyc, Fujikawa e Szostak, Massachusetts General Hospital (Boston), *Science*, 2003: montmorilonita acelera a conversão de micelas de ácidos graxos em vesículas, que crescem e se dividem (por extrusão por poros) (PubMed, PMID 14576428) (§41).
- Deamer: extratos do meteorito Murchison formam estruturas parecidas com membranas (revisão de 1986 no PubMed, PMID 3796965; trabalho original de 1985) (§41). Queda do Murchison na Austrália em 1969: fato consolidado.
- Damer e Deamer, Universidade da Califórnia em Santa Cruz, *Astrobiology*, 2020: hipótese das poças de fontes termais vulcânicas que oscilam, com ciclos de hidratação e desidratação formando protocélulas com polímeros encapsulados (PubMed, PMID 31841362) (§42).
- Rapin e colegas, Instituto de Pesquisa em Astrofísica e Planetologia (Toulouse), *Nature*, 2023: cristas poligonais centimétricas, com sulfatos, que registram rachaduras em lama fresca por ciclos repetidos de secar e molhar, vistas pelo Curiosity na cratera Gale (PubMed, PMID 37558847) (§42).
- PETRA III com 2,3 km de circunferência (2304 m): página do DESY e artigos técnicos, por busca na web (§13).
- Darwin, carta a Hooker de 1871 sobre o "pequeno lago morno"; Oparin a partir dos anos 1920; Zernike, Nobel de Física de 1953 pelo contraste de fase; Carlo Marangoni, tese de 1865; James Thomson, irmão de Lord Kelvin, lágrimas do vinho em 1855: fatos consolidados de história da ciência (§24, §35, §41).
- Estrutura dos fosfolipídios, bicamada de 4 a 5 nm, definição de protocélula, vesículas gigantes acima de cerca de 1 µm, lipossomos como veículos de medicamentos, microfluídica de gotas, química da PLL-g-PEG, instabilidade aparentada à de Rayleigh-Plateau, ácidos graxos como candidatos a membranas primitivas: conhecimento consolidado de biofísica (§4, §6, §9, §35, §37, §40, §43).
- Comparações do cotidiano: fio de cabelo de 50 a 100 µm, hemácia de 7 a 8 µm, pressão atmosférica de cerca de 100 mil pascals, bactérias de poucos micrômetros: valores de referência consolidados.

Confiança média:

- Alec Bangham e os lipossomos "nos anos 1960" (§5): busca confirma publicações de 1964 e 1965 e o método de hidratar filme seco; o qualificativo "biofísico britânico" aparece em parte das fontes, outras o chamam de hematologista.
- Virchow e as figuras de mielina em meados do século XIX (1854) (§22): fato conhecido da história da biofísica, não conferido nesta etapa.
- "Cerca de dois terços do que leva um refrigerante comum" (§21): refrigerantes com açúcar ficam em torno de 100 a 110 g/L, conforme a marca.
- Papel sulfite com cerca de 0,1 mm por folha (§26): valor típico do papel de 75 g/m².

## 4. Pendências para o editor humano

1. Estágio de publicação: preprint arXiv:2612.13576v1 (enviado em 8 de dezembro de 2026), sem revisão por pares e sem revista no registro. Versões futuras podem mudar números e conclusões; a checagem vale para a v1.
2. Valores lidos em gráficos, apresentados no texto como leitura da reportagem: áreas da Figura 4f (tubos de cerca de 200 a 440 µm², brotos de cerca de 2.350 a 2.870 µm², em cerca de 8 min) (§23); tensões da Figura 5b (cerca de 5 µPa para a sacarose, 10 µPa para o PEG a 1%, décimos de µPa no centro) (§34); Figura 6b (tubo de cerca de 350 a 160 µm em pouco mais de meia hora; broto de cerca de 1.400 a 5.600 µm²) (§38); histograma da Figura 7f (cerca de 0,5 a 12,5 µm, maioria entre 1,5 e 7 µm, pico entre 2 e 2,5 µm) (§37); perfil da Figura S1 (quase 14 µm junto à borda, um ou dois micrômetros a cerca de 200 µm dela) (§12). Na legenda de fig02, 10,5 e 6,3 µm são os topos das escalas dos perfis.
3. A abertura (§1) diz que algumas bolhas na gota são maiores que um glóbulo vermelho. O apoio é o histograma das vesículas recolhidas e examinadas três dias depois (Figura 7f) e a vesícula da Figura 7a, de cerca de 10 µm pela barra de escala de 5 µm (leitura da reportagem).
4. O "4,2 minutos" do §29 é o rótulo das imagens da Figura S5; o texto do artigo não diz a partir de que momento o tempo é contado.
5. Inconsistências da fonte (registradas, não resolvidas): pressão osmótica da sacarose de 0,49 kPa na Tabela 2, contra cerca de 496 kPa pela fórmula citada; receita de 6,846 g de sacarose em 500 mL, que dá 0,04 M e não 0,2 M; raio da gota de 1 mm (Figura 5 e Tabela 1) e de 2 mm (derivação do cisalhamento, com altura de 0,5 mm); PEG dissolvido em tampão de sacarose (métodos) e "PEG-20k in water" (Tabela 2); viscosidade da sacarose 0,2 M de cerca de 1,1 mPa·s (SI p. 7) e 0,001 Pa·s (Tabela 1); "Navier slip" na introdução da derivação e não deslizamento no modelo; concentrações de 54,5 e 5,5 mM nos resultados e 54,55 e 5,55 mM nos métodos; tubo dispensador a cerca de 1 mm (p. 18) ou 0,5 mm (SI p. 3); remissões trocadas (Figura S2 no lugar da S3, "Table S1" para as Tabelas 1 e 2, "Video 3" e "Video S3"); capa do suplemento com 11 páginas, contra 9 no arquivo; "series of hydration and rehydration cycles" nos métodos sem descrição nos resultados; evaporação "within tenths of a second" em alta pressão de vapor (p. 5); sobrenome do autor de contato grafado "Nasirimarkani" no suplemento.
6. Inconsistência a mais, achada nesta checagem: com os parâmetros declarados (µ = 0,001 Pa·s, U = 0,1 µm/s, altura de 0,5 mm), a tensão no centro da gota de sacarose daria 0,2 µPa, mas a Figura 5b mostra cerca de 0,1 µPa, valor que corresponde a uma altura de 1 mm. A razão entre as curvas do PEG e da sacarose no gráfico é de cerca de 2, e não de 1,5, a razão entre as viscosidades da Tabela 1. A curva não pode ser reproduzida com os dados publicados; o texto da matéria só traz as leituras do gráfico.
7. A Tabela 1 dá dγ/dc negativo para a sacarose (a tensão superficial cairia com o açúcar). Pelo que se sabe, soluções de açúcar elevam levemente a tensão superficial da água, e o sentido do fluxo de Marangoni depende desse sinal. Não foi confirmado com fonte independente nesta etapa, e a matéria não reproduz a tabela de parâmetros.
8. Licença e direitos das figuras: a página do arXiv indica CC BY 4.0 para a v1; as 13 figuras (7 do artigo e 6 do suplemento, no mesmo PDF) levam o crédito "Jahangir et al. (2026), arXiv:2612.13576 (preprint) · CC BY 4.0". A foto da Figura S2 mostra a marca do fabricante da bomba de seringa; não há conteúdo de terceiros identificado.
9. Afiliação 5: o PDF dá só o departamento e o endereço (Teknikringen 56, Estocolmo); o nome do KTH, Instituto Real de Tecnologia, vem da ficha da coordenação e do endereço.
10. Inferências da redação, que o artigo não afirma: a observação de que a troca de lipídio envolveu um único ingrediente (§29); a distância entre o experimento e a Terra primitiva, a química moderna dos reagentes e a sugestão de ácidos graxos (§43); as perguntas para a astrobiologia e a frase "Boa parte delas cabe numa bancada comum" (§45); "Ninguém sabe se algo parecido aconteceu" e "há 4 bilhões de anos" (§46).
11. Título alterado em editorial.json (item 22 da seção 2): o editor pode preferir outra redação, desde que não diga que a gota com açúcar é a que seca e volta a molhar.
12. Endereços: todos os consultados abriram (resumos no PubMed por eutils.ncbi.nlm.nih.gov; registro do arXiv e post do Astrobiology.com já baixados). Os vídeos suplementares S1 a S3 não foram baixados, e a matéria não descreve o que mostram além do que o texto diz.
13. Versão conferida: arXiv:2612.13576v1, PDF de 32 páginas, artigo e suplemento.
14. Numeração dos parágrafos: os "§" das seções 1 a 6 e desta seção 4 são os da versão conferida na checagem (46 parágrafos). A revisão de texto dividiu o antigo §32 em dois, e a reportagem final tem 47: do §1 ao §31 nada muda; o antigo §32 virou o §32 e o §33; do antigo §33 em diante, some 1 (por exemplo, §34 → §35, §37 → §38, §38 → §39, §43 → §44, §45 → §46, §46 → §47).
15. A postagem curta, contando tudo o que vai para o blog (corpo, intertítulo, linha da revista e "Saiba mais"), tem 847 palavras, a 3 do teto de 850: qualquer acréscimo do editor pede um corte equivalente.

## 5. Contas refeitas

- Proporção POPC:DOPS (§7): POPC 50 mg/mL ÷ 760,076 g/mol = 65,78 mM × 0,792 = 52,10 mM; DOPS 10 mg/mL ÷ 810,03 g/mol = 12,35 mM × 0,198 = 2,44 mM; total 54,54 mM (bate com 54,5 mM); 52,10 ÷ 54,54 = 95,5% → "cerca de 95 para cada 5". Confere.
- Diluição: 54,5 ÷ 10 = 5,45 ≈ 5,5 mM. Confere.
- 1 µL = 1 mm³ (cubo de 1 mm de lado). Confere.
- Moléculas em 1 µL a 5,5 mM (§7): 5,5 × 10⁻³ mol/L × 10⁻⁶ L = 5,5 × 10⁻⁹ mol × 6,022 × 10²³ = 3,3 × 10¹⁵ → "cerca de 3 quatrilhões". Confere.
- 1 nm = 10⁻⁹ m = 10⁻⁶ mm ("milionésimos de milímetro"); 1 µm = 10⁻³ mm ("milésimos de milímetro"). Confere.
- Anel de 10 µm contra cabelo de 50 a 100 µm (§11): 10 ÷ 100 = 1/10; 10 ÷ 50 = 1/5 → "entre um décimo e um quinto". Confere.
- Rampa de 0,35° (§15): tan 0,35° = 0,00611 → 6,1 mm por metro → "6 milímetros a cada metro". Confere. Pegada do feixe de 19 µm de altura: 19 µm ÷ sen 0,35° ≈ 3,1 mm, o que justifica "percorre um trecho longo da superfície".
- Comprimento de onda a 12 keV: 12,398 keV·Å ÷ 12 keV = 1,033 Å = 0,1033 nm → "cerca de um décimo de nanômetro". Confere.
- Detector a 7860 ± 1 mm = 7,86 m. Confere.
- Pico P1 (§18): 2π ÷ 1,11 nm⁻¹ = 5,660 nm. Confere.
- Cabelo de 0,07 mm contra 5,66 nm (§18): 70.000 nm ÷ 5,66 nm = 12.367 → "mais de 12 mil vezes". Confere.
- Sacarose 0,2 M (§21): 0,2 mol/L × 342,30 g/mol = 68,46 g/L → "68 gramas por litro". Contra cerca de 106 g/L de um refrigerante de cola comum: 68 ÷ 106 = 0,64 → "cerca de dois terços". Confere, como aproximação.
- Pressão osmótica da sacarose 0,2 M a 25 °C (§21 e §32): Π = CRT = 200 mol/m³ × 8,314 J/(mol·K) × 298,15 K = 495,8 kPa = 4,89 atm → "quase 5 atmosferas" e "cerca de 496". Confere. Contra 0,49 kPa da tabela: 495,8 ÷ 0,49 = 1.012 → "mil vezes abaixo". Confere.
- Pressão osmótica do PEG 20k: 1% → 10 kg/m³ ÷ 20 kg/mol = 0,5 mol/m³ × 8,314 × 298,15 = 1,24 kPa (tabela: 1,23); 3% → 1,5 mol/m³ → 3,72 kPa (tabela: 3,73). Batem, como diz o §32.
- Receita do tampão (§32): 6,846 g ÷ 342,30 g/mol = 0,0200 mol; 0,0200 mol ÷ 0,5 L = 0,040 M = 1/5 de 0,2 M. Confere.
- Números de Marangoni (§31), Ma = |dγ/dc| · Δc · R ÷ (µ · D): sacarose, Δc = 0,0025% de 200 mol/m³ = 0,005 mol/m³ → 2 × 10⁻⁴ × 0,005 × 0,001 ÷ (0,001 × 5 × 10⁻¹⁰) = 2.000; PEG 1%, Δc = 2% de 0,5 = 0,01 mol/m³ → 10⁻⁴ × 0,01 × 0,001 ÷ (0,0015 × 10⁻¹⁰) = 6.667; PEG 3%, Δc = 0,03 mol/m³ → 3 × 10⁻⁹ ÷ (0,0025 × 10⁻¹⁰) = 12.000. Batem com 2,0 × 10³, 6,7 × 10³ e 1,2 × 10⁴.
- Deslocamento a 0,1 µm/s (§26): 0,1 µm/s × 3.600 s = 360 µm = 0,36 mm; folha de sulfite de cerca de 0,1 mm → 3,6 folhas → "três ou quatro folhas". Confere.
- Cisalhamento no centro (pendência 6): τ = µU ÷ h0 = 0,001 × 10⁻⁷ ÷ 5 × 10⁻⁴ = 2 × 10⁻⁷ Pa = 0,2 µPa; com h0 = 1 mm, 0,1 µPa, o valor do gráfico.
- 1 µPa sobre 1 m² (§34): 10⁻⁶ N ÷ 9,81 m/s² = 1,02 × 10⁻⁷ kg = 0,1 mg → "peso de um décimo de miligrama". Confere. Pressão atmosférica de 101.325 Pa → "cerca de 100 mil pascals". Confere.
- Broto na Figura 6b (§38): 5.600 ÷ 1.400 = 4 → "quadruplica". Confere (leitura de gráfico).
- Vesículas maiores que hemácia (§37): máximo do histograma de cerca de 12,5 µm contra 7 a 8 µm. Confere (leitura de gráfico).

## 6. Figuras

Todas as 13 imagens foram abertas e comparadas com a legenda original e com o que mostram. As 13 legendas citam autores, ano, arXiv, estágio (preprint) e licença no crédito; nenhuma cita outra figura pelo número do artigo; as de fig08 a fig13 dizem que são do material suplementar.

- fig01 (Figura 1, p. 3): esquema da hipótese; legenda fiel. Marcador depois do §4 e antes do §5, que começa "O desenho acima" e descreve a figura. Posição certa.
- fig02 (Figura 2, p. 5): padrões secos, relevos 3D e perfis; legenda fiel (54,5 e 5,5 mM, vidro limpo, barra de 500 µm, topos de escala de 10,511 e 6,346 µm). Marcador depois do §10 (padrões) e antes do §11 (alturas). Posição certa.
- fig08 (Figura S1, p. 25): perfil em vidro limpo; legenda corrigida para dizer a concentração de 5,5 mM; leitura de 13,9 µm no topo da escala confere. Marcador depois do §12, que cita a Figura S1. Posição certa.
- fig09 (Figura S2, p. 26): suporte, bomba de seringa, montagem e câmera; legenda fiel. Marcador depois do §16 (bomba e câmera). Posição certa.
- fig03 (Figura 3, p. 7): esquema da varredura, padrões no detector, cortes com P1 em cerca de 1,11 nm⁻¹ e P2 em cerca de 1,45 nm⁻¹, crescimento linear de P2; legenda fiel. Marcador depois do §19 (P2) e antes do §20. Posição certa.
- fig04 (Figura 4, p. 9): legenda corrigida no painel g (recirculação dos dois fluxos); as leituras do gráfico f (cerca de 8,3 min; 205 a 440 µm²; 2.344 a 2.877 µm²) e as velocidades do painel i (entre cerca de 0,07 e 0,13 µm/s) conferem. Marcador depois do §23 (sequência e áreas). Posição certa.
- fig11 (Figura S4, p. 28): trajetórias em azul e vermelho num campo de 0 a 1.750 µm; legenda corrigida na atribuição do vórtice. Marcador depois do §26 (velocimetria) e antes do §27, que começa "As trajetórias acima". Posição certa.
- fig10 (Figura S3, p. 27): poço tampado aos 48 min sem tubos; destampado aos 63, 78 e 100 min com tubos; esquemas g e h com fluxo de Marangoni rumo à parede; barra de 200 µm; legenda fiel. Marcador depois do §27 (poço). Posição certa.
- fig12 (Figura S5, p. 29): POPC puro, 5,5 mM, sacarose 0,2 M, quadros ampliados com rótulo de 4,2 min, barra de 200 µm; legenda fiel. Marcador depois do §29 (controle com POPC). Posição certa.
- fig13 (Figura S6, p. 30): água pura, 0 e 40 min sem tubos, barra de 500 µm, esquema do fluxo capilar; legenda fiel. Marcador depois do §30 (água pura). Posição certa.
- fig05 (Figura 5, p. 11): modelo da calota e gráfico do cisalhamento até 1,0 mm; legenda corrigida ("mínima no meio, em décimos de micropascal"). Marcador depois do §33 (modelo) e antes do §34 (leitura do gráfico). Posição certa.
- fig07 (Figura 7, p. 14): estruturas na gota (a a c) e recolhidas (d a g), histograma de 0,5 a 12,5 µm com pico em 2 a 2,5 µm; legenda completada para dizer que d, f e g são de estruturas recolhidas. Marcador depois do §36 (coleta) e antes do §37, que começa "A coleção acima". Posição certa.
- fig06 (Figura 6, p. 12): instantâneos de 0, 10, 20 e 33 min, gráfico b (cerca de 347 a 159 µm; cerca de 1.400 a 5.600 µm²), enrugamento e deformação; legenda fiel. Marcador depois do §38 (retração). Posição certa.

## 7. Rodadas finais

Auditoria final feita em 16 de dezembro de 2026, com a reportagem, a postagem curta, o kit, os metadados e o PDF do preprint lado a lado.

- Numeração e contagens. Os números de parágrafo (§) e as contagens das seções 1 a 6 (5584 palavras, 46 parágrafos) são os da versão conferida na checagem. A revisão de texto veio depois: a reportagem final tem 5845 palavras e 47 parágrafos, e a correspondência entre as duas numerações está no item 14 da seção 4.
- O que a revisão de texto mudou. Reescreveu frases em quase todos os parágrafos (63 trechos, comparados frase a frase com a versão conferida), acrescentou 260 palavras e dividiu o antigo §32 em dois ("Esses números carregam hipóteses" e "Há outros descompassos"). Os acréscimos são explicações para o leitor leigo: o mol (pouco mais de 602 sextilhões de moléculas), a vesícula como bicamada fechada sobre si, o "g" de *grafted* em PLL-g-PEG, a radiação síncrotron e a linha de luz como estação experimental, a seção de contribuições do artigo, a microfluídica, as lágrimas do vinho, o termo solutal, a área projetada, o PDMS (polidimetilsiloxano), o PEG como o mesmo polímero da escova, o "tampão de sacarose", o quilopascal e a fórmula de van 't Hoff, a tensão de cisalhamento, os multilamelares, o jargão "gigantes", os ácidos graxos de uma cauda só e os polímeros como cadeias longas. A revisão também trocou atribuições ("os autores" por "a equipe", "o grupo" ou "o artigo"), escreveu os números de Marangoni por extenso (2 mil, 6,7 mil e 12 mil), tirou alguns "cerca de" de leituras de gráfico, mantendo "valores aproximados lidos pela reportagem", "em números redondos" ou "em leitura aproximada da reportagem", juntou o tamanho do feixe (23 por 19 µm) à frase da inclinação, retirou a comparação do feixe com o fio de cabelo e reescreveu a abertura e o fecho (a xícara virou um pingo de café; no fecho, só os tubos crescem e se recolhem). No editorial.json, mudaram depois da checagem o título ("Lipídios de uma gota que seca e é molhada com água açucarada formam sozinhos tubos e vesículas gigantes"), a linha fina e a chamada para redes; na figuras.json, só a forma das legendas de fig04 (asteriscos por extenso), fig05 ("com subida abrupta") e fig07 (*pearling* em itálico).
- Conferência das frases reescritas contra a fonte. Cada trecho alterado com número, unidade, nome, data, citação, causa ou grau de certeza foi conferido no PDF: 18,2 s contados da deposição (t = 0 na legenda da Figura 3, p. 7); segunda varredura no filme seco (p. 6); P2 surgido "in late stages" e "much delayed" (p. 6); umidade de cerca de 90% (p. 4: "∼90% RH"), com evaporação em segundos ou décimos de segundo (p. 5); padrões "found earlier" em outros trabalhos (p. 4); perfilômetro com empilhamento óptico de focos (p. 17); citações da abertura do resumo (p. 1), do controle com POPC (p. 10), da conclusão (p. 15), da sugestão prática e de "adaptable to further improvements" (p. 13); hipótese dos multilamelares na periferia (p. 15); fase final da secagem lenta em ar ambiente (p. 12); viscosidade de cerca de 1,1 mPa·s e mudanças de tensão superficial e evaporação "deliberate aspects of the design" (SI p. 7, p. 30); PEG dissolvido no "0.2 M sucrose buffer" (p. 16); objetiva de 60 aumentos (p. 19); poço de PDMS de 3,5 por 2,5 mm, tampado com adesivo translúcido (p. 16). Tudo manteve o sentido, com uma exceção, corrigida: no §5, a revisão escreveu "A receita clássica para fabricá-las", com o pronome ligado às vesículas gigantes da frase anterior, o que punha o ultrassom e a agitação como receita de vesículas gigantes; a fonte fala de vesículas em geral (p. 2 e 3), e o ultrassom costuma produzir vesículas pequenas. Ficou "A receita clássica para fabricar vesículas" (mais 1 palavra). A glosa do quiloelétron-volt como "unidade usual na física de partículas" é correta e foi mantida; "Assim lidos, os dois picos sustentam" preserva o caráter condicional da interpretação do grupo.
- Auditoria da postagem curta e do kit. Conferidos contra a reportagem e o PDF todos os números, nomes, datas e citações de post-blog.md (gotas de 0,2 a 1 µL; 2 a 10 s; 6 a 10 µm; PETRA III de 2,3 km; 0,35 grau e 6 mm por metro; 18,2 s; 5,66 nm e o fio de 0,07 mm; sacarose 0,2 molar e 68 g/L; 0,1 µm/s e 0,36 mm por hora; 40 e 48 minutos dos controles; uma hora e três dias; 0,5 a 12,5 µm; hemácia de 7 a 8 µm; 8 de dezembro de 2026; Deegan, 1997; Bangham, anos 1960) e de kit.json (título SEO, alternativos, linha fina, meta-descrição, manchete, chamada, três parágrafos do meta-texto e briefing). As duas citações são curtas e fiéis ao resumo (p. 1) e à p. 13; as aspas são curvas em todos os arquivos; a palavra-chave "vesículas lipídicas" está no lide; o estágio de publicação aparece como preprint sem revisão por pares no meta-texto, na linha fina e na linha final da postagem; o "Saiba mais" leva ao DOI de fonte.json; os marcadores [IMAGEM 1] a [IMAGEM 3] ficam antes dos parágrafos 1, 10 e 14, como no briefing. Nenhuma promessa além da fonte: a protocélula aparece como modelo previsto pelos autores, e os limites (lipídios modernos, clorofórmio, raios X só na secagem, repetições não informadas, contas que não fecham) estão no parágrafo 16. Nada precisou ser corrigido na postagem nem no kit.
- Metadados. tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas, sem repetição; estimativa_palavras regravada de 5844 para 5845, o número do validador depois da correção do §5; seo.contagem_palavras (824) e seo.contagem_paragrafos (17) iguais aos do validador; veiculo_curto ("arXiv (preprint, sem revisão por pares)") e licenca_curta ("CC BY 4.0") presentes em fonte.json; os 13 créditos trazem autores, ano, arXiv, estágio e licença; nenhuma legenda cita figura pelo número do artigo; as 13 imagens têm no máximo 1856 px de largura e não trazem metadados de texto; nenhum caminho de máquina, endereço de e-mail ou anotação de trabalho nos arquivos da pasta da matéria.
- Alterado por último. A troca do §5 e a regravação de estimativa_palavras, feitas nesta auditoria e conferidas contra o PDF (p. 2 e 3), sem nova checagem independente. Depois delas, só esta seção 7 e os itens 14 e 15 da seção 4.

Estado final: reportagem com 5845 palavras, 47 parágrafos e 13 figuras; postagem curta com 824 palavras e 17 parágrafos no corpo, 847 contando intertítulo, linha da revista e "Saiba mais"; validar.py tudo: fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso.
