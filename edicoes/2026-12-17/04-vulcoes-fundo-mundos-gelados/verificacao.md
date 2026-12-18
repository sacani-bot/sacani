# VERIFICAÇÃO — matéria 04 (vulcões no fundo dos oceanos de mundos gelados) · edição de 17 de dezembro de 2026

Checagem feita em 18 de dezembro de 2026 contra o PDF integral de arXiv:2612.20594v1 (52 páginas: artigo nas p. 1–20 e informação suplementar nas p. 21–52, no mesmo arquivo), as 18 imagens extraídas e o dossiê da matéria; "p. N" é a página impressa no rodapé desse PDF, que coincide com a do arquivo; "§ N" é o N-ésimo parágrafo de texto da matéria, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 510 afirmações conferidas (cerca de 450 números com unidade, 33 citações diretas, nomes de pessoas, corpos, instrumentos, missões e instituições, datas e relações de causa e efeito).
- figuras.json: 18 legendas, com cerca de 130 afirmações (números, cores, eixos, painéis), comparadas com a legenda original e com a imagem; 18 créditos e 18 posições de marcador.
- editorial.json e fonte.json: cerca de 25 afirmações (título, linha fina, chamada, fontes, identificadores, datas, licença).
- Total aproximado: 665 afirmações.
- Saldo: 10 erros ou imprecisões corrigidos (9 no texto, 1 numa legenda); 4 suavizações; 6 acréscimos de completude; nenhum contexto externo novo; 2 correções de metadados.
- Validadores, depois das correções: `validar.py materia` APROVADO (5.887 palavras, 45 parágrafos, 18 figuras no texto, 0 erro, 0 aviso); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO (18 figuras); `validar.py fonte` APROVADO. O campo estimativa_palavras de editorial.json foi regravado com 5887.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. § 18. Estava: "Uma medida num vulcão submarino terrestre, o Axial Seamount, descrita por Chadwick em 2003, ajuda a calibrar a conta." Ficou: "[...] descrita por Chadwick em 2003, serve de teste independente para a conta." Motivo: o modelo não é ajustado a essa observação; a crosta de cerca de 10 cm após 72 minutos "independently brackets the rapid-cooling solution" e "tests the faster cooling endmember". Fonte: p. 8 e p. 32.
2. § 28. Estava: "nenhum magma chega ao leito em quatro resoluções numéricas, e as frentes alcançam só 4,36%, 4,40%, 2,96% e 33,01% da espessura das tampas rochosas." Ficou: "nenhum magma chega ao leito em quatro resoluções numéricas, e, na malha mais fina, as frentes de quatro casos representativos alcançam só 4,36%, 4,40%, 2,96% e 33,01% da espessura das tampas rochosas." Motivo: as quatro porcentagens são de quatro casos diferentes (dois da fonte quente de Europa, um do Tritão quente e um de outra fonte, S080) na malha de 1.024 células, e não das quatro resoluções. Fonte: p. 11; Tabela S22b, p. 51.
3. § 39. Estava: "Num teste local, a malha passa de 60 para 3,75 metros, com fontes de 100 e 20 metros de raio, e a altura estabiliza logo, enquanto a inclinação converge devagar." Ficou: "Num teste local, a malha passa de 60 para 3,75 metros, com fontes de 100 e 20 metros de raio. Na fonte larga, a altura estabiliza logo e a inclinação converge mais devagar; na estreita, as duas medidas ainda mudam nas malhas mais finas." Motivo: o gráfico mostra altura estável só na fonte de 100 m; na de 20 m, o pico sobe de cerca de 35 para cerca de 56 m com o refinamento (leitura de gráfico; ver pendências). Fonte: Fig. S11a–b, p. 50.
4. § 40. Estava: "[...] em malhas de 180, 360 e 720 anéis. Altura e largura do relevo quase não mudam. Só a inclinação média da injeção mais estreita, medida em 2 quilômetros, varia bastante, de 1,588 a 2,086 graus," Ficou: "[...] em malhas de 180, 360 e 720 anéis. Com a malha mais fina, altura e largura do relevo quase não mudam e mantêm a ordem entre as três larguras. Só a inclinação média da injeção mais estreita, medida em 2 quilômetros, varia bastante com a malha, de 1,588 a 2,086 graus," Motivo: a frase dava a entender que altura e largura não dependem da largura de injeção; o que quase não muda é o resultado com o refinamento da malha (a injeção mais estreita dá pico mais alto). Fonte: p. 51–52, Fig. S12.
5. § 44. Estava: "uma camada de gelo de alta pressão ou de lama entre água e rocha mudaria o problema." Ficou: "uma camada de gelo de alta pressão ou de gelo semiderretido, uma mistura pastosa de gelo e água, entre o oceano e a rocha mudaria o problema." Motivo: "slush" no original é mistura de gelo e água, não lama (sedimento). Fonte: p. 15; S1, p. 21.
6. § 25. Estava: "Uma tabela suplementar cruza tolerâncias de erro e de sobreposição [...]". Ficou: "Uma figura suplementar cruza tolerâncias de erro e de sobreposição [...]". Motivo: o cruzamento de tolerâncias e a separação por hipótese de fonte estão na Fig. S9; a Tabela S19 só lista as 30 famílias. Fonte: p. 46–47.
7. § 24. Estava: "Das 30 famílias de parâmetros testadas, que combinam raio das almofadas e temperatura da parede," Ficou: "Das 30 famílias de parâmetros testadas, que combinam hipótese de fonte, raio das almofadas e temperatura da parede," Motivo: as 30 famílias são 5 raios × 3 temperaturas × 2 hipóteses de fonte (duas fissuras ou só a norte). Fonte: Tabela S19, p. 46.
8. § 36. Estava: "num mole, uma pilha dez vezes maior afunda e mostra a mesma altura." Ficou: "num mole, uma pilha mais larga, com dez vezes mais material, afunda e mostra a mesma altura." Motivo: o extremo de 49,7 km³ é o caso "mais disperso e relaxado"; parte do volume a mais vem do espalhamento (área acima de 10 m de cerca de 91 para 326 km²), e não só do afundamento. Fonte: p. 14; Tabela S14, p. 39.
9. § 7. Estava: "Europa tem 30 quilômetros de gelo sobre 97 de oceano [...]". Ficou: "Na coluna de referência, Europa tem 30 quilômetros de gelo sobre 97 de oceano [...]". Motivo: são as camadas adotadas no modelo, não medidas; a espessura real do gelo de Europa é incerta (a matéria 04 da edição de 13 de dezembro fala em "poucos a dezenas de quilômetros"). Fonte: Tabela S2, p. 22.
10. figuras.json, fig06. Estava: "Em (c), o volume exigido por um pico de 100 m vai de pouco mais de 4 km³ a cerca de 50 km³ em Europa e em Encélado." Ficou: "[...] a cerca de 50 km³ em Europa e a cerca de 45 km³ em Encélado." Motivo: a faixa de Encélado vai de 4,36 a 44,5 km³. Fonte: p. 14; Tabela S14, p. 39.

### Suavização

11. § 12. Estava: "Em Europa, a lava perde calor umas 3,4 vezes mais depressa que na Terra." Ficou: "Pelas contas da reportagem, nessa comparação a lava em Europa perde calor umas 3,4 vezes mais depressa que na Terra." Motivo: a razão (307/90) é da redação, vale só na comparação com gravidade fixa, convecção natural e película de 1 mm, e não está escrita na fonte. Fonte: p. 6.
12. § 22. Estava: "o volume e a duração publicados para o evento, 5 milhões de metros cúbicos em 46 horas." Ficou: "as estimativas publicadas de volume e duração do evento, 5 milhões de metros cúbicos em 46 horas." Motivo: a fonte chama esses valores de "proxies" (Le Saout et al. 2020). Fonte: p. 5 e p. 44.
13. § 19. Estava: "Nas combinações sustentadas, o pico de Europa [...]". Ficou: "Nas combinações de reologia e resfriamento que o modelo sustenta, o pico de Europa [...]". Motivo: tradução fiel de "across the supported rheology and thermal comparisons". Fonte: p. 8.
14. § 41. Estava: "O artigo não fala dessas missões, mas cita Koh e colegas (2022) [...]". Ficou: "O artigo não trata dessas missões; fala em "futuras medidas geofísicas" e cita Koh e colegas (2022) [...]". Motivo: atribuição precisa; a única menção à Europa Clipper no PDF está no título da referência de Koh et al. Fonte: p. 16 e p. 19.

### Completude

15. § 15. Acrescentado o número de combinações: "em todas as 45 combinações testadas". Fonte: p. 29.
16. § 17. Acrescentada a condição "sem película" às temperaturas equivalentes de 275,70, 276,95 e 295,56 K. Fonte: S3.3, p. 31.
17. § 22. Acrescentado o tamanho do monte: "com contorno de cerca de 0,17 quilômetro quadrado" (0,166695 km²). Fonte: S6.2, p. 44.
18. § 29. Acrescentada a frase: "Num conjunto anterior de 108 fontes, três reconstruídas com fenda mantida aberta sustentam no máximo 0,032 metro cúbico por segundo, quase mil vezes menos que os 30,19 da alimentação prescrita do H3." Fonte: S4.3, p. 37.
19. § 36. Trocado o genérico "ao longo de milhares a milhões de anos" pelos valores testados: espessura elástica de 0,5, 1 e 3 km e tempos de Maxwell de 30 mil, 300 mil e 3 milhões de anos. Fonte: S5.1, p. 38.
20. § 38. Acrescentada a ressalva: "Nenhum dos 108 cálculos de abertura real do coletor de magma nesses corpos cumpre todas as exigências, e por isso os alimentadores são estipulados." Fonte: S5.3, p. 40.

### Contexto externo acrescentado

Nenhum. A explicação "mistura pastosa de gelo e água" (item 5) é tradução do termo da fonte.

### Metadados

21. editorial.json, chamada_redes. Estava: "Preprint de Cambridge e Manchester mostra que [...]". Ficou: "Preprint de Cambridge e Manchester aponta que [...]". Motivo: trabalho de modelagem, sem revisão por pares; verbo mais forte do que a fonte sustenta.
22. editorial.json, estimativa_palavras: de 5728 para 5887, número do validador.

Conferidos sem alteração: título, linha fina (4,37 a 49,7 km³; congelamento do magma no caminho), as 30 tags, nível técnico, as três fontes; fonte.json (autoria única, duas afiliações, arXiv:2612.20594v1 [astro-ph.EP], envio em 13 de dezembro de 2026, DOI 10.48550/arXiv.2612.20594, licença não exclusiva do arXiv 1.0, 52 páginas, 18 figuras, atribuição CC BY-NC-SA 3.0 US dos dados do Axial).

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, confirmado por busca nesta checagem:

- JUICE, da ESA: lançada em abril de 2023, chegada a Júpiter em julho de 2031, dois sobrevoos de Europa (em julho de 2032) antes da órbita de Ganimedes (dezembro de 2034) (§ 41). Confirmado em páginas da ESA, vistas por resumo de busca.
- Axial Seamount: dorsal de Juan de Fuca, erupções em 1998, 2011 e 2015, monitorado pelo observatório cabeado da Ocean Observatories Initiative (§ 22). Confirmado em páginas da NOAA, da NSF e da Universidade de Washington, por resumo de busca.
- Dorsais meso-oceânicas como origem da maior parte do magma da Terra (§ 4). Busca confirma; as estimativas vão de cerca de 70% a 90% conforme a medida (cerca de 75% em Crisp, 1984).

Confiança alta, fato consolidado (conferido contra conhecimento de referência e, quando cabe, contra a edição de 13 de dezembro):

- Europa Clipper lançada em 14 de outubro de 2024, chegada a Júpiter prevista para abril de 2030 (§ 41 e § 45); igual à ficha e à matéria 04 de 13 de dezembro.
- Galileo em órbita de Júpiter de 1995 a 2003, com o campo magnético induzido em Europa (§ 3); igual à matéria de 13 de dezembro. Diâmetros: Europa 3.122 km, Encélado cerca de 504 km, Tritão cerca de 2.707 km (§ 3). Jatos de Encélado vistos pela Cassini a partir de 2005 (§ 3).
- Gravidade de superfície de Europa, Encélado e Tritão perto de 1,31, 0,11 e 0,78 m/s² (§ 7).
- 1 MPa ≈ 9,87 atm; Fossa das Marianas com cerca de 10,9 km (§ 8).
- Lavas em almofada e derrames inflados (§ 9); lei de Bingham com a analogia de maionese e pasta de dente (§ 10).
- Peso do Havaí curvando a placa do Pacífico (§ 36).
- Submersível Alvin e as fontes hidrotermais com vida quimiossintética na fenda de Galápagos, em 1977 (§ 42).
- Localização de Tagoro (Canárias), Mayotte (Índico) e West Mata (Pacífico Sul) (§ 26); a fonte só dá os nomes.
- Axial "ao largo do Oregon" (§ 22).

Confiança média (comparações do cotidiano, aproximadas):

- "vazão de torneira pouco aberta" para 0,1 L/s, ou 6 L/min (§ 11).
- "pouco mais que a de um chuveiro elétrico potente" para 8,6 kW (§ 42); chuveiros elétricos potentes vendidos no Brasil ficam em torno de 7,5 kW.
- Tamanho das almofadas, "de dezenas de centímetros a cerca de um metro" (§ 9); almofadas maiores existem.

## 4. Pendências para o editor humano

1. Estágio de publicação: preprint arXiv:2612.20594v1, enviado em 13 de dezembro de 2026, sem revisão por pares e sem revista. Pode ganhar nova versão ou ser aceito com mudanças; números e figuras desta matéria são da v1.
2. Licença e direitos das figuras: a versão do arXiv está sob a licença não exclusiva de distribuição do arXiv 1.0 (não é Creative Commons); as 18 figuras entram com o crédito "reprodução para fins jornalísticos". As figuras 4, S8 e S10 (fig04, fig14 e fig16) usam batimetria do Marine Geoscience Data System cujas contribuições derivadas seguem CC BY-NC-SA 3.0 US (uso não comercial, compartilhamento pela mesma licença); confirmar se o uso no site e na newsletter é compatível.
3. Valores lidos em gráficos, e não escritos no texto da fonte: profundidade do H3 "a cerca de 1,8 quilômetro" (escala da Fig. 4a, de −1.780 a −1.850 m) (§ 22); pico de Europa e de Tritão que "sobe em degraus, um por erupção" (Fig. 5a) (§ 31); comportamento da fonte de 20 m no refinamento (Fig. S11a–b) (§ 39). Nas legendas: temperaturas da parede de cerca de 1.500 K e 280 K (fig05), resfriamento "muito antes" em Europa e Tritão (fig03), estabilização da altura na fonte larga (fig17).
4. Inferências da redação: a frase "Sob pressão baixa, a água superaquecida fica pouco densa, parecida com vapor, e isola melhor" (§ 12) é explicação física coerente com as condutividades da fonte (0,098 contra 0,421 W m⁻¹ K⁻¹), mas o artigo não a escreve; "sem que a atividade termine" (§ 38) é leitura das paradas por limite da fundação (Fig. 5c, Tabela S16); a cena de abertura dramatiza um cálculo de gravidade fixa (1,44 m/s²), película de 1 mm e convecção natural; as contas de "peso por metro de lava" e de "altura sustentada por meio megapascal" (§ 19 e § 21) ignoram o termo de raio da unidade e as perdas no caminho da equação de pressão.
5. Identidade dos conjuntos de 108 fontes: a matéria trata como o mesmo conjunto o das "108 source designs" de pequenos corpos (S5.3, p. 40) e o das "earlier 108-source calculations" (S4.3, p. 37); a fonte remete os dois a SI S5, mas não diz expressamente que são o mesmo.
6. Pequenas diferenças internas da fonte, sem efeito no texto: o resumo arredonda 91,7 m e 0,467 milhão de m³ para 92 m e 0,47 milhão; a janela de película por convecção natural é 0,675–1,500 mm com gravidade pareada e 0,725–1,500 mm nas colunas reais (Tabela S6; a matéria usa a primeira, como o texto principal); o comparador de referência a 1.400 K dá 26,96 m e 89,92 m (p. 26), números distintos dos 26,1 m e 91,7 m da Tabela 2a usados na matéria.
7. Contexto confirmado só por resumo de busca: datas da JUICE, erupções do Axial e fração do magma nas dorsais (seção 3).
8. Endereços: nesta checagem não se abriu nenhum endereço; o arquivo de dados no Zenodo (doi:10.5281/zenodo.24525150) não foi consultado, e o post do Astrobiology.com não foi reaberto (só reproduz o resumo).
9. Dados do suplemento deliberadamente fora do texto, por densidade: as 120 trincas de gravidade da Tabela S8 (42 com vantagem da gravidade baixa, 54 em que as três gravidades sustentam, 24 em nenhuma) e outras sensibilidades numéricas; o editor pode pedir sua inclusão.
10. O PDF traz um endereço de e-mail de contato, que não foi publicado.
11. Linha da revista da postagem curta: a ficha da matéria pede "O trabalho foi divulgado no arXiv e ainda não passou por revisão por pares."; a postagem usa "O estudo foi divulgado [...]", com o mesmo conteúdo, porque o validador só reconhece a linha da revista quando ela começa por "O estudo foi", "O estudo está" ou "O estudo será". Se o editor preferir a redação da ficha, a troca é de uma palavra e não muda o total da postagem.
12. Explicações acrescentadas na revisão de texto que não estão na fonte (contexto de referência, confiança alta): dorsais meso-oceânicas como cordilheiras onde as placas se afastam (§ 4); litosfera como camada externa e rígida de rocha e "edifício" como o corpo do vulcão (§ 5); "compensação isostática" para o afundamento da base sob o peso (§ 36; o artigo diz só "compensation", e o modelo é de flexão elástica com relaxação de Maxwell); Zenodo como repositório científico aberto (§ 40); JUICE como sigla em inglês de Explorador das Luas Geladas de Júpiter (§ 41).
13. Título SEO do kit: "régua ambígua" vai entre aspas simples retas como analogia, na convenção do prompt 03 e de formatos.md; a fonte fala em "registro ambíguo" ("ambiguous record"), não em régua.

## 5. Contas refeitas

- 1.500 K − 273,15 = 1.226,85 °C → "uns 1.230 graus Celsius" (§ 1). 275 K − 273,15 = 1,85 °C → "água a dois graus" (§ 1).
- 1.023,15 K − 273,15 = 750,00 °C → "750 graus Celsius exatos" (§ 10).
- 1 MPa = 1/0,101325 atm = 9,869 atm (§ 8).
- 18,2 MPa × 9,869 = 179,6 atm → "umas 180 atmosferas"; 18,2 × 10⁶ Pa ÷ (1.025 kg/m³ × 9,81 m/s²) = 1.810 m, ou cerca de 1.800 m descontada a atmosfera → "cerca de 1,8 quilômetro" (§ 8).
- 177,9 MPa × 9,869 = 1.755,7 atm → "umas 1.756"; 177,9 × 10⁶ ÷ (1.025 × 9,81) = 17.692 m → "mais de 17 quilômetros de mar terrestre" (§ 1 e § 8); 17,69 km ÷ 10,9 km = 1,62 → "cerca de 1,6 vez a profundidade da Fossa das Marianas" (§ 8).
- 280,5 × 9,869 = 2.768,3 atm → "umas 2.768"; 6,33 × 9,869 = 62,5 atm → "62" (§ 8).
- 10⁻⁴ m³/s = 0,1 L/s = 6 L/min (§ 11).
- Volume da almofada: (4/3) × π × 0,5³ = 0,5236 m³ = 524 L; 0,5236 ÷ 10⁻⁴ = 5.236 s = 87,3 min → "cerca de 87 minutos"; 5.236 ÷ 32 = 163,6 s, que confere com os 164 s da fonte (§ 11 e § 14).
- 307 ÷ 90 = 3,41 → "umas 3,4 vezes" (§ 12).
- Peso submerso por metro de lava, com as densidades da água da Tabela S7: Terra (2.800 − 1.008,84) × 9,81 = 17.571 Pa → 17,6 kPa; Europa (2.800 − 1.074,16) × 1,440 = 2.485 Pa → 2,5 kPa; Tritão (2.800 − 1.108,18) × 0,982 = 1.661 Pa → 1,7 kPa; Encélado (2.800 − 1.002,98) × 0,128 = 230 Pa → 0,23 kPa (§ 19).
- Meio megapascal dividido por esses pesos: 500.000 ÷ 17.571 = 28,5 m; ÷ 2.485 = 201 m; ÷ 1.661 = 301 m; ÷ 230 = 2.174 m → "uns 28 metros [...], 200 em Europa, 300 em Tritão e mais de 2 quilômetros em Encélado" (§ 21).
- Raiz cúbica de 5 × 10⁶ m³ = 171,0 m → "cubo de 171 metros de lado" (§ 19).
- 3,775 ÷ 4,615 = 0,818 → volume 18,2% abaixo (confere com a fonte) (§ 23).
- Perda de 36,8%: (5,000 − 3,161) ÷ 5,000 = 0,368 (confere) (§ 20).
- 0,166695 km² → "cerca de 0,17 quilômetro quadrado" (§ 22).
- 4,44 × 10⁴ = 44.400 (§ 18).
- 0,1 Myr ÷ 20 oportunidades = 5.000 anos (§ 27); 0,467 ÷ 5 = 0,093 → "menos de um décimo do oferecido" (§ 27).
- Preparação contra entrega: 14,39 × 10⁹ ÷ 5 × 10⁶ = 2.878; 27,39 × 10⁹ ÷ 5 × 10⁶ = 5.478 → "2.900 a 5.500 vezes" (§ 30).
- Tampões: 64,9 × 10⁶ ÷ 5 × 10⁶ = 12,98 → "umas 13 vezes" (§ 31).
- Alimentação do H3 contra fontes reconstruídas: 30,19 ÷ 0,03193 = 945 → "quase mil vezes menos" (§ 29).
- 50 km³ ÷ 5 × 10⁶ m³ = 50 × 10⁹ ÷ 5 × 10⁶ = 10.000 → "10 mil vezes" (§ 34); 0,28942 Myr = 289.420 anos → "cerca de 289 mil anos" (§ 34).
- 49,7 ÷ 4,37 = 11,37 → fator de 11,4, como na fonte (§ 35); "dez vezes mais material" no § 36 é arredondamento desse fator.
- Relevo líquido: 105,24 − 5,24 = 100,00 m; 311,96 − 211,96 = 100,00 m (§ 35).
- Equivalência em erupções do H3: 4,37 × 10⁹ ÷ 5 × 10⁶ = 874 → "umas 870"; 49,7 × 10⁹ ÷ 5 × 10⁶ = 9.940 → "quase 10 mil" (§ 35).
- Tempos de Maxwell: 0,03, 0,3 e 3 Myr = 30 mil, 300 mil e 3 milhões de anos (§ 36).
- Potência média: 2,709 × 10¹⁶ J ÷ (100.000 × 365,25 × 86.400 s) = 2,709 × 10¹⁶ ÷ 3,156 × 10¹² = 8.584 W → "8,6 quilowatts" (§ 42).
- Razão de energia: 2,709 × 10¹⁶ ÷ 5,807 × 10²¹ = 4,665 × 10⁻⁶ → "uns 4,7 milionésimos" (confere com a fonte) (§ 42).

## 6. Figuras

As 18 legendas foram comparadas com a legenda original e com a imagem; nenhuma cita outra figura pelo número do artigo, e as 12 suplementares começam por "Do material suplementar do estudo". Créditos no formato da ficha; fig04, fig14 e fig16 levam também a atribuição da batimetria do Marine Geoscience Data System e a licença CC BY-NC-SA 3.0 US, como pede a fonte (p. 10, 47 e 48).

- fig01 (Fig. 1, p. 2): confere (coluna planetária, quatro etapas, seta de retroalimentação, relógio comum). Marcador após o § 6, que descreve as quatro estações. Mantido.
- fig02 (Fig. 2, p. 7): confere (cores, símbolos, eixos, linha da pressão crítica; Europa e Tritão na zona coerente a 10⁻⁴ m³/s). Marcador após o § 11. Mantido.
- fig03 (Fig. 3, p. 8): confere (faixas de película, barras verdes, curvas de temperatura e isoterma de competência). Marcador após o § 14, que traz os 164 s e as temperaturas de superfície. Mantido.
- fig04 (Fig. 4, p. 10): confere (terreno de 2013, fissuras em magenta, diferença de batimetria, previsão, resíduo com vermelho perto da fissura sul). Marcador após o § 23. Mantido.
- fig05 (Fig. 5, p. 13): confere (degraus até cerca de 30 m, conjunto de pequenos corpos, três histórias de 100 m a quase 900 m, parede a cerca de 1.500 K ou 280 K). Marcador após o § 31. Mantido.
- fig06 (Fig. 6, p. 14): corrigida (item 10). Marcador após o § 35. Mantido.
- fig07 (Fig. S1, p. 24): confere. Marcador após o § 19 (comparação de gravidades). Mantido.
- fig08 (Fig. S2, p. 28): confere (pressões reais, linhas sem película, 1 mm e 10 mm). Marcador após o § 16. Mantido.
- fig09 (Fig. S3, p. 30): confere (cores das três temperaturas de magma, três leis de troca). Marcador após o § 15. Mantido.
- fig10 (Fig. S4, p. 32): confere (Europa e Tritão com 7,61 e 8,62 mm, triângulos de saída do domínio). Marcador após o § 17. Mantido.
- fig11 (Fig. S5, p. 32): confere (símbolos por película, linhas de 8,5 e 3 MPa). Marcador após o § 18. Mantido.
- fig12 (Fig. S6, p. 41): confere (picos de 67,2 a 272,8 m a 50 km³, Tabela S15). Marcador após o § 34. Mantido.
- fig13 (Fig. S7, p. 42): confere (três combinações; a de 0,5 m e 1.390 K não acumula). Marcador após o § 37. Mantido.
- fig14 (Fig. S8, p. 47): confere (grades de raio e temperatura, verde para as aprovadas, linhas de 20%). Marcador após o § 24. Mantido.
- fig15 (Fig. S9, p. 47): confere (7 famílias no critério de 20% e 0,60, quadro vermelho; azul para duas fissuras, laranja para a norte). Marcador após o § 25. Mantido.
- fig16 (Fig. S10, p. 48): confere (F007 em cima, F009 embaixo; previsão, medida e diferença). Marcador após o § 26. Mantido.
- fig17 (Fig. S11, p. 50): confere (altura estável na fonte de 100 m; razão de 0,311 a 0,325). Marcador após o § 39. Mantido.
- fig18 (Fig. S12, p. 52): confere (as três larguras em azul, vermelho e verde; só a inclinação da mais estreita muda com a malha). Marcador após o § 40. Mantido.

## 7. Rodadas finais

Auditoria final feita em 18 de dezembro de 2026, depois da revisão de texto, contra o mesmo PDF de arXiv:2612.20594v1.

- Referência das seções anteriores: os números de parágrafo (§) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.887 palavras, 45 parágrafos). A revisão de texto não juntou nem dividiu parágrafos; a matéria segue com 45, e cada § citado acima aponta para o mesmo parágrafo na versão final. Só as contagens de palavras mudaram (5.887 → 6.208 com a revisão → 6.210 nesta rodada).
- O que a revisão de texto mudou: frases de 44 dos 45 parágrafos (só o § 31 ficou intacto), com cerca de 140 frases reescritas e 321 palavras a mais. Foram trocas de ordem e de ritmo; verbos de atribuição ("o texto" passou a "o artigo", "o estudo" ou "Hestaphin"); frases longas divididas (§ 8, § 11, § 22, § 27, § 41); explicações em meia frase de termos (m/s², litosfera, edifício vulcânico, colunas planetárias, convecção natural, coeficiente de troca de calor, volumes finitos, resistência à tração, reologia, teto de pressão, IoU nula, Myr, entalpia extraída, Zenodo, sigla da JUICE, compensação isostática); e equivalências novas: "quase três minutos" para 164 s (§ 1), "quase uma hora e meia" para 87 minutos (§ 11), "cinco minutos depois do contato" para 300 s (§ 17), "pouco mais de 289 mil anos" (§ 34) e "ou 22 milionésimos" para 2,2 × 10⁻⁵ (§ 43).
- Conferência dessas frases contra a fonte: todas as frases alteradas com número, unidade, nome, data, citação, relação de causa ou grau de certeza foram comparadas, por diff de parágrafo e de frase, com o PDF (p. 1–2, 6–8, 10–16, 26–27, 37–40, 44 e 48–52). Nenhuma mudou de sentido. As citações diretas reescritas no entorno ("adverte o artigo", "resume Hestaphin", "ressalva o estudo") continuam fiéis. Os itens 1 a 22 da seção 2 seguem valendo na versão final. Uma correção: no § 22, a revisão trocou "com contorno de cerca de 0,17 quilômetro quadrado" por "cujo contorno abrange 0,17 quilômetro quadrado", tirando a aproximação de um valor de 0,166695 km² (S6.2, p. 44); voltou a "cerca de 0,17". As explicações que a revisão acrescentou e que não estão na fonte foram conferidas contra conhecimento de referência e entraram nas pendências (seção 4, item 12).
- Auditoria da postagem curta (post-blog.md), contra a matéria e a fonte. Corrigido: (1) "a lava de Europa esfria umas 3,4 vezes mais depressa que na Terra" apresentava como fato geral uma razão calculada pela redação (307/90), que só vale com película de 1 mm e se refere à troca de calor; ficou "com 1 milímetro dela, a troca de calor em Europa supera o triplo da terrestre" (307 contra 90 na comparação de gravidade fixa e 307 contra 94 nas colunas reais; p. 6 e Tabela S7). (2) A frase da pressão de Europa ligava "o peso de mais de 17 quilômetros de mar terrestre" à unidade, e não à pressão; foi reordenada. (3) "Europa e Tritão formam unidades" passou a "podem formar", como no resumo ("can sustain"). (4) Os 5 milhões de m³ e 91,7 m dos três satélites ganharam a condição "sem película quente" (Tabela 2a: com película de 1 mm, Encélado não acumula), o que tira o choque com o parágrafo anterior. (5) "A simulação reproduziu um monte do Axial Seamount" passou a "reproduziu o essencial de um monte", porque o volume fica 18,2% abaixo e a IoU é de 0,726 a 0,860 (p. 9). (6) "Se a Europa Clipper conseguir enxergar o relevo" passou a "detectar": a sonda mede gravidade, não fotografa o leito. Para manter o total em até 850 palavras, saíram "volume" em "o que chega" e "de água" em "a película nunca foi medida ali" (o termo já estava explicado). Conferidos sem alteração: lide (4,37 a 49,7 km³, pico de 100 m, "segundo um novo estudo"), autoria única e afiliações, data de envio, 164 s, 828 K (555 °C), 1.248 K, citações de Hestaphin (p. 6 e p. 11, aspas curvas), 0,5 MPa, 467 mil m³ e 26,1 m, 14,39 a 27,39 km³ e 2.900 a 5.500 vezes, 212 m de afundamento, abril de 2030, "sete vezes" (17,6 contra 2,5 kPa), piscinas olímpicas (2.500 m³ cada) e prédio de 30 andares. Linha da revista e "Saiba mais" (DOI igual ao de fonte.json) conferidos; ver seção 4, item 11.
- Auditoria do kit (kit.json). Corrigido: o primeiro título alternativo dizia "magma congela no caminho, aponta modelo" e passou a "magma pode congelar na subida, aponta modelo" (o resumo diz "can prevent renewed delivery"; 75 caracteres); o terceiro parágrafo do meta-texto prometia mostrar "o que isso muda para a sonda Europa Clipper", e o artigo não trata da missão; passou a "por que isso importa para a leitura dos dados da sonda Europa Clipper". seo.contagem_palavras foi regravada de 821 para 826. Conferidos sem alteração: título SEO (72 caracteres, palavra-chave no começo; ver seção 4, item 13), segundo alternativo (fator de 11,4 arredondado para 11), linha fina, meta-descrição (4,37 a 49,7 km³), manchete, os outros dois parágrafos do meta-texto (menos de três minutos para 164 s; mais de 90 metros para 91,7 m), hashtags, palavra-chave e as quatro secundárias, todas presentes na postagem, e as três cenas do briefing, com posições que conferem com os marcadores (antes dos parágrafos 1, 8 e 15).
- Metadados: tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas, sem repetição; estimativa_palavras regravada de 6.208 para 6.210 e seo.contagem_palavras/contagem_paragrafos em 826/18, iguais ao validador; veiculo_curto ("arXiv (preprint, sem revisão por pares)") e licenca_curta ("licença não exclusiva do arXiv; direitos reservados") presentes e publicáveis; os 18 créditos com autor, ano, arXiv, estágio e licença, no formato da ficha, e as três figuras com batimetria do Axial com a atribuição CC BY-NC-SA 3.0 US; nenhuma legenda cita figura pelo número do artigo; nenhum arquivo da pasta da matéria traz caminho de máquina nem anotação de trabalho. O conferidor da edição não aponta erro nem aviso nesta matéria.
- Alterado por último sem nova conferência: nada. As correções desta rodada foram conferidas contra o PDF ao serem feitas, e os validadores rodaram depois da última alteração.

Estado final: reportagem com 6.210 palavras, 45 parágrafos e 18 figuras; corpo da postagem com 826 palavras em 18 parágrafos; 849 palavras contando tudo o que o editor cola (corpo, intertítulo, linha da revista e "Saiba mais"); validar.py tudo com os seis validadores (fonte, figuras, materia, editorial, kit e post) APROVADOS, 0 erro e 0 aviso.

Revisão final da edição: (1) materia.md, § 1: "Sob 30 quilômetros de gelo e quase 100 de água, no fundo do oceano de Europa, a escuridão é total" → "Sob 30 quilômetros de gelo e quase 100 de água, numa das versões de Europa usadas no modelo, a escuridão no fundo do oceano é total". Motivo: 30/97 km é a coluna de referência do modelo, não medida (Tabela S2, p. 22: "Europa 30/97/0" e "Europa (warm) 5/124/0"), como já dizia o § 7. (2) materia.md, § 1: "Na pressão do fundo do mar da Terra" → "Na pressão do mar terrestre a cerca de 1,8 quilômetro de profundidade". Motivo: os 18,2 MPa são o caso terrestre de referência (p. 2, "terrestrial benchmark"; S1.1, p. 22), uns 1,8 km de água (seção 5), e não a pressão do fundo do mar em geral. (3) materia.md, § 13: "deixa a Terra e Encélado abaixo" → "deixa o caso terrestre e Encélado abaixo", a pedido da coordenação, para a pressão crítica ficar coerente com o lide; segue a fonte ("the Enceladus and terrestrial references remain below it", S1.1, p. 23). (4) post-blog.md: "A Cassini viu jatos de vapor em Encélado, lua de Saturno, a partir de 2005" → "A sonda Cassini viu [...] em 2005". Motivo: nome de missão explicado na primeira menção; os jatos foram descobertos em 2005 (contexto externo, seção 3). (5) post-blog.md: "de 177,9 megapascais (MPa), contra 18,2 na Terra" → "177,9 megapascais (MPa), contra 18,2 no caso terrestre" (p. 2 e S1.1, p. 22), mantendo "mar terrestre" nos 17 km. (6) post-blog.md: "A gravidade baixa ajuda depois, porque dentro d’água a lava pesa umas sete vezes menos" → "A gravidade baixa ajuda, porque, pelas contas da reportagem, a lava submersa pesa umas sete vezes menos", e "para dentro da pilha" → "pilha adentro". Motivo: a razão é conta da redação (17,6 contra 2,5 kPa por metro; p. 2 e Tabela S7b, p. 30). (7) post-blog.md: "A pressão recuperada no reservatório [...] só no preparo do caminho [...] de 2.900 a 5.500 vezes o que chega" → "A pressão recuperada [...] no preparo do caminho [...] 2.900 a 5.500 vezes o que chega, pelas contas da reportagem". Motivo: a razão não está no artigo (p. 11 e Tabela 2b, p. 12), e a citação fala só em "pressure recovery". (8) kit.json, meta_texto.chamada: "E se os vulcões escondidos no fundo do oceano de Europa contassem [...] a altura deles sugere?" → "E se um vulcão no fundo do oceano de Europa, caso exista, contasse [...] a altura dele sugere?". Motivo: nenhum vulcão foi visto ali, e o artigo não estabelece os caminhos do magma na Europa atual (§ 6.2, p. 15). (9) fonte.json, licenca: "Os mapas do monte H3 do Axial Seamount" → "Os mapas do Axial Seamount (monte H3 e regiões F007 e F009, da mesma erupção)", para incluir a fig16 entre as figuras com batimetria do MGDS (legenda da Figure S10, p. 48: "MGDS attribution and license as in Fig. 4"), como já faziam os créditos de figuras.json. (10) figuras.json: frases de legenda com mais de 50 palavras divididas, sem mudar o conteúdo: fig01 (60 palavras; ": a fonte finita" → ". São a fonte finita"), fig03 (55; "; as barras verdes" → ". As barras verdes"), fig04 (61; "; em (d)" → ". Em (d)"), fig09 (52; ", para cinco temperaturas" → ". Foram testadas cinco temperaturas", p. 29), fig11 (51; "; a cor indica" → ". A cor indica") e fig17 (53; ": na fonte larga" → ". Na fonte larga"). Achados repetidos por lentes diferentes foram aplicados uma vez: no lide ficou a forma "numa das versões de Europa usadas no modelo", que lembra a versão quente, em vez de "que a simulação adota para Europa"; na pressão da postagem e na conta de 2.900 a 5.500 vezes ficaram as formas que não mudam o total. Contagens regravadas: estimativa_palavras de 6.210 para 6.221 (editorial.json); seo.contagem_palavras de 826 para 825 (kit.json), com contagem_paragrafos em 18. Nenhum achado confirmado ficou sem aplicar.

Estado final: reportagem com 6.221 palavras, 45 parágrafos e 18 figuras; corpo da postagem com 825 palavras em 18 parágrafos; 848 palavras contando tudo o que o editor cola (corpo, intertítulo, linha da revista e "Saiba mais"); validar.py tudo com os seis validadores (fonte, figuras, materia, editorial, kit e post) APROVADOS, 0 erro e 0 aviso.

Revisão final da edição (coordenação, 18 de dezembro de 2026): figuras.json, fig08, legenda_pt: "nas pressões reais do leito na Terra (18,2 MPa)" → "nas pressões reais do leito no caso terrestre (18,2 MPa)", pelo mesmo motivo da troca no lide, no §13 e na postagem: os 18,2 MPa são o caso terrestre de referência do modelo (p. 2; S1.1, p. 22). A legenda original (Figure S2) diz "actual Earth … pressures" no sentido de pressão real do caso modelado, não da média do fundo do mar. As contagens não mudam.

Estado final: reportagem com 6.221 palavras, 45 parágrafos e 18 figuras; corpo da postagem com 825 palavras em 18 parágrafos; 848 palavras contando tudo o que o editor cola (corpo, intertítulo, linha da revista e "Saiba mais"); validar.py tudo com os seis validadores (fonte, figuras, materia, editorial, kit e post) APROVADOS, 0 erro e 0 aviso.
