# VERIFICAÇÃO — matéria 04 (três candidatas a lua em torno do super-Júpiter STORM 58, em Órion) · edição de 12 de dezembro de 2026

Checagem adversarial feita em 13 de dezembro de 2026. A matéria foi conferida contra o PDF de 41 páginas do artigo de Vanderburg, Limbach et al. (arXiv:2612.13875v1, com Tabelas 1 e 2, Figuras 1 a 22 e Apêndices A e B, as Figuras A1, B1 e B2), contra o comunicado do Center for Astrophysics | Harvard & Smithsonian (CfA) de 9 de dezembro de 2026, contra a republicação do Astrobiology.com de 12 de dezembro, contra o dossiê da matéria e contra a ficha de apuração da edição. "p. N" é a página N do PDF do arXiv v1 (quando a fonte é outra, ela vem nomeada), e "§N" é o N-ésimo parágrafo de texto da matéria já corrigida, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 330 afirmações conferidas. Entram aí números, unidades, incertezas, datas, nomes, cargos, instituições, instrumentos, filtros, atribuições, relações de causa e efeito e os 21 trechos entre aspas.
- figuras.json: 27 legendas comparadas com a legenda original e com a imagem, e 27 marcadores conferidos. São cerca de 160 afirmações, contando créditos, páginas e rótulos originais.
- editorial.json e fonte.json: cerca de 60 afirmações. Entram título, linha fina, chamada para redes, 24 autores, afiliações, DOI, identificador arXiv, licença, número de páginas (41, conferido no PDF) e número de figuras (25 do artigo, mais 2 do comunicado).
- Total aproximado: 550 afirmações.
- Saldo:
  - 16 erros ou imprecisões corrigidos: 11 no texto e 5 em legendas;
  - 9 suavizações;
  - 8 acréscimos de completude;
  - nenhum contexto externo novo;
  - 2 correções de metadados;
  - 1 divisão de parágrafo. O antigo parágrafo da origem de STORM 58 virou §41 e §42, porque passaria de 160 palavras com os acréscimos.
- Todas as citações diretas conferem com frases do artigo ou do comunicado, sem condição suprimida.
- Validadores, depois das correções:
  - `validar.py materia`: APROVADO (5.936 palavras, 47 parágrafos, 27 figuras no texto, nenhum erro ou aviso). O maior parágrafo é o §41, com 154 palavras.
  - `validar.py editorial`: APROVADO.
  - `validar.py figuras`: APROVADO (27 figuras).
  - `validar.py fonte`: APROVADO.
- A estimativa de palavras de editorial.json foi regravada com o número do validador (5.936).

## 2. Correções (como estava → como ficou)

Erros e imprecisões

1. §7.
   - Estava: "O comunicado do CfA arredonda a distância para cerca de 1.500 anos-luz."
   - Ficou: "O comunicado do CfA fala em cerca de 1.500 anos-luz, valor mais alto que o implícito nas escalas do artigo, que a reportagem adota."
   - Motivo: 1.500 não é arredondamento de 1.270. A barra de escala da Figura 2 (5″ = 1.950 au) implica 390 parsecs, cerca de 1.270 anos-luz. O valor do comunicado é outro, mais alto, e agora aparece atribuído a ele, como manda a ficha (Figura 2, p. 5; comunicado do CfA).
2. §11.
   - Estava: "Em 1,6 micrômetro, A tira cerca de 1,5% da luz e B, uns 3%".
   - Ficou: "Em 1,6 micrômetro, A tira cerca de 1,3% da luz, B, uns 3%, e C, mesmo vista pela metade, mais de 8%".
   - Motivo: no modelo da Figura 9, o fundo de A e D fica em cerca de 0,987 do brilho, ou seja, 1,3%. A queda C, a mais forte, não tinha profundidade citada. As leituras continuam marcadas como "lidas no gráfico pela reportagem" (Figura 9, p. 12; Figura 1, p. 3).
3. §16.
   - Estava: "Em 1,6 micrômetro, nenhum tem fonte; em 2,5 micrômetros, só há a emissão difusa da nebulosa, incapaz de variar depressa. A contaminação prevista fica abaixo de um décimo de milésimo do brilho".
   - Ficou: "[...] em 2,5 micrômetros, dois estão vazios e o terceiro só mostra a emissão difusa da nebulosa, incapaz de variar depressa como uma fonte pontual. A contaminação prevista fica, em geral, abaixo de um décimo de milésimo do brilho".
   - Motivo: no F250M, dois dos três pontos não mostram fonte nem emissão significativa; só o terceiro tem emissão nebular, que não produz variações rápidas e coerentes como uma fonte pontual. A legenda da Figura 5 diz que a diafonia fica "typically" abaixo de 10⁻⁴ do brilho, e daí o "em geral" (p. 7 e 8; Figura 5, p. 8).
4. Legenda da fig07 (Figura 5).
   - Estava: "nenhuma fonte surge nesses pontos, e a contaminação prevista fica abaixo de um décimo de milésimo".
   - Ficou: "nenhuma fonte pontual surge nesses pontos, e a contaminação prevista fica, em geral, abaixo de um décimo de milésimo".
   - Motivo: o mesmo do item 3 (p. 7 e 8).
5. §6.
   - Estava: "O primeiro pedido de tempo de telescópio da dupla foi recusado".
   - Ficou: "Um pedido de tempo de telescópio da dupla para caçar exoluas em gigantes gasosos de Órion foi recusado".
   - Motivo: o comunicado não diz que foi o primeiro pedido. Diz que a dupla pediu tempo para caçar exoluas em gigantes gasosos de Órion e que a proposta foi rejeitada (comunicado do CfA).
6. §8.
   - Estava: "o contorno vermelho marca a área vigiada pelo Webb".
   - Ficou: "o contorno vermelho marca, de forma aproximada, a área vigiada pelo Webb".
   - Motivo: a legenda original fala em "approximate footprint" (legenda da imagem do Roman no comunicado do CfA).
7. §17.
   - Estava: "Na queda B, o desvio é de 0,004 pixel, ou 170 milionésimos de segundo de arco."
   - Ficou: "Na queda B, o desvio é de 0,004 pixel na horizontal e outro tanto na vertical, ou 170 milionésimos de segundo de arco."
   - Motivo: 0,004 pixel num só eixo daria 124 microssegundos de arco. Os 170 só saem somando os dois eixos (ver seção 5) (Figura 6, p. 9; Figura B1, p. 35).
8. §18.
   - Estava: "STORM 58 é uns 50 graus mais frio".
   - Ficou: "STORM 58 é uns 50 kelvins mais frio".
   - Motivo: o artigo diz "about 50 K cooler". A diferença numérica é a mesma em kelvins e em graus Celsius, mas "graus" sozinho, num texto que usa kelvins para o planeta, induz a ler Fahrenheit ou temperatura absoluta (p. 10).
9. §33, comparação de tamanho.
   - Estava: "de um pouco menos que Netuno a três quartos de Saturno".
   - Ficou: "de uns três quartos do raio de Netuno a uns três quartos do de Saturno".
   - Motivo: 3 raios terrestres dão 19.113 km, 0,78 do raio de Netuno, e não "um pouco menos" (ver seção 5).
10. §33, rótulo dos valores.
    - Estava: "As medianas ficam em 4,56 [...]".
    - Ficou: "Os valores centrais do ajuste ficam em 4,56 [...]".
    - Motivo: a Tabela 2 traz "Value (68.3% Interval)" e não diz que o valor é a mediana (Tabela 2, p. 20).
11. §38.
    - Estava: "a uns 515 mil quilômetros do planeta, pouco mais que a distância entre a Terra e a Lua".
    - Ficou: "[...] cerca de um terço a mais que a distância entre a Terra e a Lua".
    - Motivo: 514.617 ÷ 384.400 = 1,34 (ver seção 5).
12. §44.
    - Estava: "a mais firme é a de que os quatro sinais são quase certamente astrofísicos e vêm do sistema de STORM 58 [...] com desvios de centésimos de pixel."
    - Ficou: "as mais firmes são as de que os quatro sinais são quase certamente astrofísicos e vêm do sistema de STORM 58 [...] com desvios de no máximo uns dois centésimos de pixel."
    - Motivo: "astrofísicos" e "vêm do sistema" são duas conclusões separadas, as de números 1 e 2 da lista. Os desvios da Figura B1 vão de 0,004 a 0,021 pixel por eixo, alguns abaixo de um centésimo (p. 31 e 32; Figura B1, p. 35).
13. Legenda da fig13 (Figura 11).
    - Estava: "No meio, um trecho do telescópio K2 do sistema WASP-47 [...] de mesma duração e espaçamento que as observações do Webb."
    - Ficou: "No meio, um trecho da curva do sistema WASP-47 obtida pela missão K2 do telescópio Kepler [...] recortado com a mesma duração e o mesmo intervalo das observações do Webb."
    - Motivo: K2 é a segunda missão do telescópio Kepler, não um telescópio. O trecho foi recortado para imitar a cobertura do Webb, não tem "espaçamento" próprio (p. 15; Figura 11, p. 15).
14. Legenda da fig03 (Figura 1).
    - Estava: "Quatro quedas de brilho, batizadas A, B, C e D, aparecem nas duas cores".
    - Ficou: "Quatro quedas de brilho, batizadas A, B, C e D e anotadas com sua significância estatística, são mais nítidas na faixa de 1,6 micrômetro, a mais precisa".
    - Motivo: A e D são detectadas com baixa relação sinal-ruído, uns 3 sigmas, no F250M (legenda da Figura 10, p. 13), e no painel de 2,5 micrômetros mal se distinguem do ruído. A figura anota a significância de cada queda (Figura 1, p. 3).
15. Legenda da fig19 (Figura 17).
    - Estava: "os mundos de massa muito baixa já o perderam".
    - Ficou: "nas massas mais baixas, o raio fica pequeno em todas as idades".
    - Motivo: a figura mostra as curvas convergindo para raios pequenos nas massas baixas. Não mostra, nem a legenda original diz, que o envoltório "já foi perdido" (Figura 17, p. 24).
16. Legenda da fig22 (Figura 20).
    - Estava: "Todos os sistemas são compactos, com períodos próximos entre si".
    - Ficou: "Esses sistemas tendem a ter períodos próximos entre si, e vários mostram ressonâncias orbitais."
    - Motivo: a legenda original diz "tend to have tightly packed orbital periods". O gráfico inclui todos os corpos de raio acima de 225 km, entre eles luas de período longo como Jápeto, que orbita Saturno em cerca de 79 dias, e o "todos" não se sustenta (Figura 20, p. 28).

Suavização

17. §4.
    - Estava: "Antes houve indícios, como os planetas de um pulsar descritos em 1992, e candidatos pioneiros que se revelaram falsos alarmes. [...] e todas atraíram controvérsia."
    - Ficou: "Antes houve indícios e candidatos, como os planetas de um pulsar descritos em 1992, e alguns pioneiros que se revelaram falsos alarmes. [...] e, como nos primórdios dos exoplanetas, essas candidatas atraíram controvérsia."
    - Motivo: o artigo diz "these early candidates have attracted controversy" e que "some might be false positives", sem o "todas" (p. 2).
18. §5.
    - Estava: "encobre uma fração da luz igual à razão entre as áreas dos dois discos".
    - Ficou: "encobre uma fração da luz aproximadamente igual à razão entre as áreas dos dois discos".
    - Motivo: o escurecimento de bordo, citado no §18, e os trânsitos rasantes afastam a profundidade da razão exata das áreas (física do trânsito, coerente com p. 10 e 11).
19. §27.
    - Estava: "A e D têm fundo plano".
    - Ficou: "A e D parecem ter fundo plano, embora os ajustes não excluam trânsitos rasantes".
    - Motivo: o artigo descreve fundo aparentemente plano, mas os parâmetros de impacto admitem geometria rasante (p. 16; Tabela 2, p. 20).
20. §33.
    - Estava: "origem da faixa de três a sete vezes citada no comunicado".
    - Ficou: "e coincidem com a faixa de três a sete vezes citada no comunicado".
    - Motivo: o comunicado não diz de onde tirou a faixa. A relação de causa era inferência da redação (comunicado do CfA; Figura 15, p. 23).
21. §35.
    - Estava: "as relações entre massa e raio de planetas maduros não valem para mundos de 1 milhão de anos".
    - Ficou: "[...] dificilmente valem para mundos de 1 milhão de anos".
    - Motivo: o artigo diz "are unlikely to be accurate" (p. 22).
22. §39.
    - Estava: "Se não for o caso, seria um primeiro indício de que luas maiores [...] se formam fora do Sistema Solar, numa versão ampliada".
    - Ficou: "Se não for o caso, escrevem, os resultados poderiam ser um primeiro indício [...], talvez numa versão ampliada".
    - Motivo: o artigo diz "our results might be a first indication" (p. 26).
23. §16, "em geral". Incluída no item 3.
24. Legenda da fig11 (Figura 9).
    - Estava: "pista de luz extra de poeira quente ao redor do planeta".
    - Ficou: "o que os autores atribuem, na interpretação preferida, à luz extra de poeira quente ao redor do planeta".
    - Motivo: a diluição por poeira é a interpretação preferida do artigo, não um fato medido. Ele examina quatro saídas (p. 17 e 18).
25. Legenda da fig12 (Figura 10).
    - Estava: "Todas ficam abaixo de 1".
    - Ficou: "Todas se concentram abaixo de 1".
    - Motivo: as distribuições têm cauda acima de 1 e excluem quedas iguais com 99,2%, 94,1% e 99,7% de confiança, não com certeza (Figura 10, p. 13).

Completude

26. §11: profundidade da queda C, mais de 8% em 1,6 micrômetro. Ver item 2 (Figura 9, p. 12).
27. §15. Acrescentado: "Um estudo liderado por Brooke Kotten, do mesmo grupo e ainda em avaliação, achou quedas parciais no começo de visitas em outros objetos, mas sempre ao lado de variações típicas de astros envoltos em poeira, ao contrário da curva quieta de STORM 58." Motivo: a nota 18 do artigo responde à dúvida natural sobre quedas no início de visitas (p. 7, nota 18).
28. §31. Acrescentado: "Com outra grade de modelos de evolução, a Sonora Red Diamondback, a massa sairia cerca de 1 massa de Júpiter menor." Motivo: é a ressalva do próprio artigo à massa de 8,5 (p. 19).
29. §32. Acrescentado "e uns 35% em 2,5 micrômetros" à contribuição do disco. Motivo: a matéria só dava o valor de 1,6 micrômetro, e a diferença entre os dois explica a diluição nas duas cores (Tabela 2, p. 20: 0,35, com +0,23 e −0,16).
30. §41. Acrescentado "ou formadas em colisões" e uma frase sobre as estatísticas de formação: as de planetas livres medidas por microlentes e as de estrelas e anãs marrons favorecem levemente a formação como estrela, com as ressalvas dos autores sobre a incerteza e sobre a vizinhança de estrelas O e B (p. 27 e 29).
31. §42, parágrafo novo, saído da divisão do antigo parágrafo da origem. Acrescentados:
    - a densidade de cerca de 17 mil estrelas por parsec cúbico no centro do Trapézio;
    - a expulsão quase certa por sobrevoos estelares nas próximas centenas de milhares de anos a um milhão de anos, se STORM 58 estiver ligado a uma estrela;
    - a possibilidade de ele ter sido ejetado há pouco de um sistema vizinho.
    (p. 27 e 28)
32. Legenda da fig20 (Figura 18). Acrescentado: "As distribuições são cortadas à esquerda no limite da grade de modelos, e as massas reais podem ser menores." Motivo: o artigo diz que as distribuições tocam o corte de baixa massa da grade e que as massas podem ser "considerably smaller" (p. 26).
33. Divisão de parágrafo: o antigo parágrafo da origem de STORM 58 virou §41 e §42, para ficar abaixo de 160 palavras com os acréscimos dos itens 30 e 31.

Contexto externo acrescentado

34. Nenhum. Todos os acréscimos vêm do artigo.

Metadados

35. editorial.json, chamada_redes.
    - Estava: "🌙 A melhor explicação são três luas recém-nascidas e inchadas [...]".
    - Ficou: "🌙 Para os autores, a melhor explicação são três luas recém-nascidas e inchadas [...]".
    - Motivo: a conclusão 5 do artigo diz que essa é a melhor explicação, "although this interpretation is not certain", e a frase precisava de atribuição (p. 32).
36. editorial.json, estimativa_palavras: 5653 → 5936, o número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta

- Mayor e Queloz anunciaram 51 Pegasi b em 1995 e ganharam o Nobel de Física de 2019. O artigo cita 51 Pegasi b (p. 2 e 32); o Nobel é conhecimento consolidado.
- Kepler-1625 b e Kepler-1708 b como candidatos a exolua com dados do Kepler. O artigo cita os trabalhos de Teachey e de Kipping (p. 2) sem nomear os sistemas; os nomes são consolidados na literatura.
- Kaisey Mandel e Eric Agol, autores das equações de trânsito. O artigo cita "Mandel & Agol" (p. 7 e 8); os prenomes são conhecimento consolidado, e Agol aparece no comunicado.
- Saturno com mais de 270 luas. Confirmado por busca: o Minor Planet Center confirmou 128 luas novas em março de 2025, e o total passou a 274.
- PTFO 8-8695 como estrela jovem da constelação de Órion. Confirmado por busca: é CVSO 30, do grupo 25 Orionis, na associação Órion OB1a (Briceño et al. 2007; Bouma et al. 2020).
- TRAPPIST-1 como anã ultrafria a uns 40 anos-luz, com sete planetas do tamanho da Terra.
- Io, com período de 1,77 dia.
- Órbitas de Ganimedes (1,07 milhão de km) e de Calisto (1,88 milhão de km), e a distância média Terra-Lua (384.400 km).
- Ressonância de Laplace de Io, Europa e Ganimedes, com períodos na proporção de 1, 2 e 4.
- θ¹ Orionis C como a estrela mais brilhante do Trapézio, do tipo O. O artigo cita a estrela (p. 2, 5, 6 e 22); a classificação é consolidada.
- Definições didáticas: sigma, esfera de Hill, limite de Roche, escurecimento de bordo, diafonia, nomenclatura dos filtros "M", pulsar (acrescentado na revisão final da edição; ver seção 7).
- Roman como observatório infravermelho de campo largo da NASA, e o Webb como parceria da NASA com a ESA e a CSA.
- TESS como satélite caçador de planetas da NASA.
- Valor de 5 sigmas: chance de acaso abaixo de uma em um milhão, por estatística gaussiana (ver seção 5).

Confiança média

- Abertura do §1: Órion visível no céu de verão do Brasil, junto das Três Marias, e a Nebulosa de Órion chamada de joia da espada. A visibilidade no verão austral é consolidada; "joia da espada" segue a imagem usada no comunicado ("the 'jewel' in Orion's sword").
- Comparações de tamanho e de massa feitas pela reportagem (Netuno, Saturno, densidade da água, moeda de 2 cm). As contas estão na seção 5.

## 4. Pendências para o editor humano

1. Distância. A matéria adota cerca de 390 parsecs (uns 1.270 anos-luz), implícitos na barra de escala do artigo e coerentes com a matéria de 10 de dezembro. Os 1.500 anos-luz ficam atribuídos ao comunicado. Se o editor preferir um número só, este é o ponto a decidir.
2. Valores lidos em gráfico pela reportagem, marcados como tal no texto:
   - profundidades de A (cerca de 1,3%), B (uns 3%) e C (mais de 8%) em 1,6 micrômetro;
   - a data "fim de setembro de 2025", tirada dos tempos BJD da Tabela 2;
   - o pico de 3 a 5 dias da lua iii na Figura 22.
3. Os números da Tabela 2 (4,56, 6,52 e 8,88 raios terrestres) aparecem como "valores centrais do ajuste", porque a tabela não diz se são medianas.
4. Versão conferida: arXiv v1. Não foram conferidos o volume, a página, a versão final nem a licença da revista, porque o site da editora devolve verificação antirrobô. "Acesso aberto" vem só da nota do Astrobiology.com.
5. Licença das figuras. As do artigo são reproduzidas para fins jornalísticos sob a licença não exclusiva do arXiv, e a situação de acesso aberto da revista não foi verificada (pendência da ficha). As duas do comunicado levam os créditos dele: Melissa Weiss/CfA na ilustração; NASA, STScI e Caltech/IPAC na imagem do Roman.
6. Artigos de apoio citados e não lidos:
   - Ashtari et al. (no prelo), que descobriu as quedas;
   - Franson et al. (pertencimento ao aglomerado);
   - Garza et al.;
   - Kotten et al. (submetido).
   O que a matéria diz deles vem do artigo principal.
7. Inconsistências da própria fonte, nenhuma reproduzida na matéria:
   - o PDF se diz "Draft December 10", e o arXiv é de 8 de dezembro;
   - a legenda da Figura 11 fala em "2019–2026", e o rótulo do Setor 6 diz "2018–2019";
   - a legenda da Figura B2 menciona F162M para um painel de F250M (já anotado na legenda da fig27);
   - a legenda do gráfico da Figura 22 repete "Moon ii" (já anotado na legenda da fig24);
   - na p. 25, "best explained orbited by", erro de digitação;
   - "cerca de 250" fontes inspecionadas num trecho e "about 300 stars" em outro (p. 14). A matéria usa 250 para as curvas inspecionadas;
   - a fração do disco em 2,5 micrômetros: 31,67% no ajuste da distribuição espectral contra 0,35 na Tabela 2. A matéria usa o valor da tabela.
8. Datas vagas do comunicado:
   - "Em março" (§10) vem sem ano no comunicado. Pela sequência, é março de 2026, mas a matéria manteve sem ano;
   - "last fall", no comunicado, corresponde às observações de setembro de 2025.
9. Brooke Kotten aparece sem substantivo de gênero ("um estudo liderado por"), porque as fontes não permitem afirmá-lo.
10. Afirmações atribuídas só ao comunicado, sem conferência independente:
    - a colaboração seria a primeira a acompanhar cerca de 40 objetos jovens de uma vez;
    - o total de "quase 6.500 planetas confirmados";
    - as frases biográficas de Vanderburg e Limbach.
11. A conta de "mais de 500 trânsitos" desde setembro de 2025 supõe o período de 0,82 dia. Com os períodos alternativos de 1,23 ou 2,45 dias, seriam cerca de 360 ou 180. O texto diz "já teria feito", no condicional.
12. Os dados de contexto confirmados só por resumos de busca (274 luas de Saturno, PTFO 8-8695 em 25 Orionis) podem ser reconferidos numa fonte primária, se o editor quiser.
13. Postagem curta no limite: com corpo, intertítulo, linha da revista e "Saiba mais", são 848 palavras, para um teto de 850. Qualquer acréscimo do editor pede corte equivalente. Depois da revisão final da edição, são 846 (ver o fim da seção 7).
14. Na postagem curta, a velocidade da lua i aparece como "quase 46 quilômetros por segundo", conta da reportagem (a mesma da matéria), sem a ressalva de que o comunicado fala em "até 45". Se o editor preferir o número do comunicado, basta trocar por "uns 45". Resolvida na revisão final da edição: a postagem marca os 515 mil quilômetros como conta da reportagem e passa a dar a velocidade do comunicado, "O comunicado fala em velocidades de até 45 quilômetros por segundo", como a postagem de 10/12 (ver o fim da seção 7).

## 5. Contas refeitas

- Datas. O tempo de trânsito de A é 2460942,9762 BJD. Como JD 2460942,5 = 24/9/2025, 0h UTC, A ocorreu em 24/9/2025, por volta das 11h26 UTC. C, em 2460944,837, cai em 26/9/2025, por volta das 8h05. D = A + 2,4512 d = 2460945,4274 cai em 26/9/2025, por volta das 22h15. Cada visita durou 1.000 × 64,4 s = 64.400 s = 17,9 h. → "fim de setembro de 2025" ✓.
- Intervalo entre A e B: 2460943,0829 − 2460942,9762 = 0,1067 d = 2,56 h → "cerca de duas horas e meia" ✓.
- Período de 0,81707 d × 24 = 19,61 h → "a cada 19,6 horas" ✓.
- Trânsitos desde o fim das observações. De 27/9/2025 a 13/12/2026 são 365 + 3 + 31 + 30 + 13 = 442 dias, e 442 ÷ 0,81707 = 541 → "mais de 500 vezes" ✓.
- Fração do período coberta pelos trânsitos de A e D: 1,42 h ÷ 19,61 h = 7,2% → "no máximo uns 7%" ✓.
- Distância. Na barra de escala da Figura 2, 5″ = 1.950 au, e 1.950 ÷ 5 = 390 pc. Em anos-luz, 390 × 3,26156 = 1.272 → "cerca de 1.270 anos-luz" ✓.
- Precisão da localização. 0,025 px × 0,031″/px = 0,000775″ = 0,78 mas, arredondados para "cerca de 1 milissegundo de arco" (o artigo diz "within 1 milliarcsecond", p. 31). A 390 pc, 1 mas corresponde a 0,001 au × 390 = 0,39 au → "uns 0,4 unidade astronômica" ✓.
- Desvio da queda B. √(0,004² + 0,004²) = 0,00566 px, e 0,00566 × 0,031″ = 0,000175″ = 175 µas → "170 milionésimos de segundo de arco" ✓. Com um eixo só, seriam 0,004 × 0,031″ = 124 µas (item 7).
- Moeda. 170 µas = 170 × 10⁻⁶ ÷ 206.265 = 8,24 × 10⁻¹⁰ rad, e 0,02 m ÷ 8,24 × 10⁻¹⁰ = 2,43 × 10⁷ m = 24.300 km → "a 24 mil quilômetros" ✓.
- Massa do planeta: 8,5 × 317,83 = 2.702 massas terrestres → "umas 2.700" ✓. O intervalo é 8,5 + 3,5 = 12 e 8,5 − 2,5 = 6 → "6 a 12" ✓.
- Temperatura: 2.251 K − 273,15 = 1.977,85 °C → "perto de 1.978 graus Celsius" ✓.
- Órbita da lua i:
  - 0,00344 au × 149.597.871 km = 514.617 km.
  - Pela terceira lei de Kepler, com M = 8,5 × 1,898 × 10²⁷ kg = 1,613 × 10²⁸ kg, GM = 1,077 × 10¹⁸ m³/s² e P = 0,81707 × 86.400 = 70.595 s, a³ = GM·P²/4π² = 1,359 × 10²⁶ m³ e a = 514.200 km. As duas contas concordam → "uns 515 mil quilômetros" ✓.
  - Comparada à Lua: 514.617 ÷ 384.400 = 1,34 → "cerca de um terço a mais" (item 11).
  - Velocidade: 2π × 514.617 km ÷ 70.595 s = 45,8 km/s → "uns 46 quilômetros por segundo", e o comunicado fala em "até 45" ✓. Com os períodos alternativos (v ∝ P^(−1/3)), seriam 45,8 ÷ 1,5^(1/3) = 40,0 km/s para 1,2256 d e 45,8 ÷ 3^(1/3) = 31,8 km/s para 2,4512 d.
- Órbita da lua iii:
  - 0,0080 au × 149.597.871 km = 1,197 milhão de km → "1,2 milhão de quilômetros", além da órbita de Ganimedes (1,070 milhão de km) ✓.
  - Com 5 dias, a seria 514.617 × (5 ÷ 0,81707)^(2/3) = 514.617 × 3,346 = 1,72 milhão de km, ainda dentro da órbita de Calisto (1,883 milhão de km) → "o sistema inteiro caberia dentro da órbita de Calisto" ✓.
- Raios das luas (R⊕ = 6.371 km). 3 × 6.371 = 19.113 km e 7 × 6.371 = 44.597 km → "de 19 mil a 45 mil quilômetros" ✓.
  - 19.113 ÷ 24.622 (raio de Netuno) = 0,78, ou seja, "uns três quartos do raio de Netuno".
  - 44.597 ÷ 58.232 (raio médio de Saturno) = 0,77; com o raio equatorial, 60.268 km, dá 0,74. → "uns três quartos do de Saturno" ✓ (item 9).
- Densidade de um corpo de 1 massa terrestre e 5 raios terrestres: 5,514 g/cm³ ÷ 5³ = 5,514 ÷ 125 = 0,0441 g/cm³ → "0,044", menos de um vigésimo da água (0,05) ✓.
- 5 sigmas. Numa distribuição gaussiana, a probabilidade unilateral é 2,9 × 10⁻⁷ e a bilateral é 5,7 × 10⁻⁷, ambas abaixo de 10⁻⁶ → "abaixo de uma em um milhão" ✓.
- Contaminante sem relação (p. 14):
  - 5 × 10⁻⁹ por estrela × cerca de 300 estrelas = 1,5 × 10⁻⁶.
  - Fração de binárias eclipsantes no Kepler: 2.878 ÷ 200.000 = 1/69,5, que o artigo arredonda para "1 in 75".
  - 1,5 × 10⁻⁶ ÷ 75 = 2 × 10⁻⁸ = 1 em 50 milhões → "cerca de uma em 50 milhões" ✓.
- Razão média das profundidades: 0,73 ± 0,06, e 1 − 0,73 = 0,27 → "uns 27% mais rasos" ✓.

## 6. Figuras

Legenda contra imagem

- As 27 imagens foram abertas e comparadas com a legenda original e com a legenda em português. Os créditos seguem a ficha:
  - "Vanderburg, Limbach et al. (2026), The Astrophysical Journal Letters" nas 25 figuras do artigo;
  - Melissa Weiss/CfA na ilustração (fig01);
  - NASA, STScI e Caltech/IPAC, com o processamento indicado, na imagem do Roman (fig02).
- Legendas corrigidas: fig03, fig07, fig11, fig12, fig13, fig19, fig20 e fig22 (itens 4, 13 a 16, 24, 25 e 32).
- fig01, ilustração do CfA, com uma lua escura em trânsito diante do planeta brilhante: confere.
- fig02, imagem do Roman com o contorno vermelho: confere. A legenda segue a original.
- fig03 (Figura 1): a visita 2 começa por volta de 2460944,85 BJD, e o meio do trânsito C é 2460944,837. C foi pega a partir de mais ou menos a metade, como dizem o §11 e a legenda.
- fig04 (Figura 2): a barra de escala de 5″ = 1.950 au confirma os 390 pc.
- fig06 (Figura 4): os vizinhos não saturados ficam a distâncias de 6,34″ a 14,56″, coerentes com "6 a 15 segundos de arco" do §15.
- fig08 (Figura 6) e fig26 (Figura B1): os desvios lidos (0,013/−0,006, 0,004/0,004 e −0,021/−0,008 pixel) confirmam os itens 7 e 12.
- fig24 (Figura 22): a legenda do gráfico original repete "Moon ii". A legenda em português já avisa disso.
- fig27 (Figura B2): a legenda original menciona F162M num painel de F250M. A legenda em português já avisa disso.
- As demais legendas (fig05, fig09, fig10, fig14 a fig18, fig21, fig23 e fig25) conferem com a imagem e com a original.

Posição dos marcadores

Todos os 27 marcadores estão junto do parágrafo que trata da figura, e nenhum foi movido.

| Marcador | Depois do | Marcador | Depois do | Marcador | Depois do |
|---|---|---|---|---|---|
| fig01 | §2 | fig10 | §19 | fig19 | §35 |
| fig02 | §7 | fig11 | §20 | fig20 | §36 |
| fig03 | §11 | fig12 | §21 | fig21 | §37 |
| fig04 | §13 | fig13 | §26 | fig22 | §38 |
| fig05 | §14 | fig14 | §27 | fig23 | §39 |
| fig06 | §15 | fig15 | §31 | fig24 | §40 |
| fig07 | §16 | fig16 | §32 | fig25 | §43 |
| fig08 | §17 | fig17 | §33 | fig26 | §44 |
| fig09 | §18 | fig18 | §34 | fig27 | §45 |

## 7. Rodadas finais

Auditoria final feita em 13 de dezembro de 2026, depois da revisão de texto.

Numeração. Os números de parágrafo (§N), as contagens e a tabela de marcadores das seções 1 a 6 são os da versão conferida na checagem, com 47 parágrafos e 5.936 palavras. A revisão de texto dividiu dois parágrafos, e a versão final tem 49:
- o antigo §41 (origem das luas e de STORM 58) virou §41 e §42, este com as estatísticas de formação e a explicação de microlentes gravitacionais. O antigo §42 (vizinhança do Trapézio) passou a §43, e os seguintes andam uma casa;
- o antigo §46 (próximos passos) virou §47 e §48, este com a fala de Agol e a explicação de probabilidade de alarme falso. O fechamento passou a §49;
- por isso, fig25, fig26 e fig27 estão agora depois dos §44, §45 e §46. Nenhum marcador mudou de lugar em relação ao texto.

O que a revisão de texto mudou. Ela reescreveu frases em quase todos os parágrafos, para dar ritmo, desfazer inversões e explicar termos. Acrescentou cerca de 410 palavras, quase todas explicativas:
- termos explicados: arXiv, parsec, "visitas", JWST, filtro casado, unidade astronômica, kelvin, falsos positivos, *dippers*, anã marrom, dobra da curva, excentricidade, fotoevaporação, órbitas coplanares, microlentes e probabilidade de alarme falso;
- frase nova no §47: "a candidata mais rápida soma dois trânsitos registrados, e as outras duas, um cada";
- no §30, o argumento dos eclipses ganhou o complemento do artigo: não haveria razão para ver só eclipses.

Conferência dessas frases contra a fonte. Todos os trechos alterados que têm número, unidade, nome, data, citação, relação de causa ou grau de certeza foram relidos contra o PDF (arXiv v1) e o comunicado do CfA. Conferem, entre outros:
- §2: o departamento de Harvard "which is part of the Center for Astrophysics";
- §6: a proposta recusada e a seguinte, para o Webb, centrada em clima e rotação;
- §8: a colaboração é "the first to use an infrared telescope" para acompanhar uns 40 objetos;
- §9: quatro pipelines, duas de abertura e duas de ajuste de PSF (p. 3);
- §10: "reran the data";
- §11: "pouco mais de duas horas e meia" (2,56 h);
- §17: "menos de 1 milissegundo de arco" e "menos de 0,4 unidade astronômica" (0,78 mas e 0,30 au);
- §18: "pouco menos de dois dias e meio" (2,4512 d);
- §21: as duas soluções do ajuste espectral (bimodalidade, p. 18);
- §22: pertencimento "highly secure" (p. 13);
- §23: p ≳ 0,999;
- §24: rotação de 20 a 30 horas ou mais;
- §30: eclipses (p. 17);
- §35: fluxo de 10⁴ vezes o solar vindo de θ¹ Orionis C (p. 23);
- §38: quase 46 km/s, e Io com mais que o dobro do período da lua i (1,77 ÷ 0,817 = 2,17);
- §39: as razões de massa de Ganimedes, Titã e TRAPPIST-1 b;
- §43: "virtually certain", traduzido como "praticamente certo".

Corrigido nesta rodada, porque a revisão tinha deslocado o sentido ou tirado a incerteza:
1. §12. "Medidos um a um" → "Detectados um a um". O artigo diz "individually detected".
2. §15. "achou quedas parciais no início das observações de outros objetos" → "achou possíveis quedas parciais no começo das visitas em outros objetos". A nota 18 diz "possible partial transits at the start of visits".
3. §21. "trânsitos 27% mais rasos" → "uns 27%". A razão é 0,73 ± 0,06.
4. §31. "ou 2.700 massas terrestres" → "ou umas 2.700". São 2.702, e a massa é estimativa.
5. §32. "e 35% em 2,5 micrômetros" → "e uns 35%". A Tabela 2 dá 0,35, com +0,23 e −0,16.
6. §37. "Para Limbach, esses mundos lembram a Terra primitiva." → "Limbach compara essas luas à Terra primitiva." A frase atribuía a ela uma opinião que não disse. A comparação com a Terra jovem é do texto do comunicado, e a fala dela traça o paralelo.
7. §46. "Em sistemas em ressonância [...] as luas se puxam [...]" → "Caso estejam em ressonância [...] elas se puxarão [...]". O artigo condiciona: "If [...] the moons are in mean-motion resonances, transit timing variations should be measurable" (p. 31).

Auditoria da postagem curta e do kit. Números, nomes, datas e citações de post-blog.md, kit.json e editorial.json foram conferidos contra a matéria, o artigo e o comunicado:
- as duas citações do artigo e as duas falas do comunicado são fiéis e curtas;
- o estágio de publicação está correto ("publicado na revista The Astrophysical Journal Letters");
- o "Saiba mais" é igual a url_principal de fonte.json;
- a palavra-chave "exoluas" e as quatro secundárias aparecem no texto;
- o parágrafo de ressalvas diz que são candidatas, que falta o terceiro trânsito e que a poeira não foi descartada;
- o briefing aponta os parágrafos certos (1, 11 e 16).

Corrigido na postagem e no kit:
8. Postagem, §10. "O sinal vem da posição exata do planeta" → "da posição do planeta". "Exata" prometia mais que os desvios medidos.
9. Postagem, §10. "uma chance em 50 milhões" → "cerca de uma chance em 50 milhões". O artigo diz "about 1 in 5 × 10⁷".
10. Postagem, §14. "a uns 45 quilômetros por segundo" → "a quase 46". É a mesma conta da matéria (45,8 km/s). Ver pendência 14.
11. Postagem, §15. "Quedas 27% mais rasas" → "Quedas uns 27% mais rasas". Mesmo motivo do item 3.
12. Postagem, §17. Agol "quer mais passagens" → "diz que faltam passagens". O comunicado diz "said [...] that more transits are needed".
13. kit.json, seo.titulo. Aspas retas em 'bebês' → aspas curvas ‘bebês’.
14. kit.json, seo.contagem_palavras. 828 → 831, o número do validador depois dos itens 8 a 12.

Coerência dos metadados, sem correção necessária:
- tags_blog (editorial.json) e tags_maiusculas (kit.json) são idênticas: 30 itens em maiúsculas, sem repetição;
- estimativa_palavras (6.350) e seo.contagem_paragrafos (18) batem com o validador;
- veiculo_curto ("ApJL") e licenca_curta estão presentes em fonte.json;
- os 27 créditos têm autor, ano, veículo ou estágio e licença, no formato da ficha;
- nenhuma legenda cita figura pelo número do artigo;
- nenhum arquivo da pasta traz caminho de máquina ou anotação de trabalho.

O que foi alterado por último e não passou por nova conferência: nada. As 14 alterações desta rodada são pontuais, foram conferidas contra a fonte e revalidadas. As frases da revisão que esta rodada não mexeu foram conferidas como descrito acima.

Estado final: reportagem com 6.350 palavras, 49 parágrafos e 27 figuras. Corpo da postagem com 831 palavras em 18 parágrafos; total colado de 848 palavras, contando intertítulo (4), linha da revista (10) e "Saiba mais" (3). Os seis validadores aprovaram, com 0 erro e 0 aviso: fonte, figuras, materia, editorial, kit e post.

Revisão final da edição (13 de dezembro de 2026; achados confirmados pelos verificadores, conferidos de novo no PDF do arXiv e no comunicado do CfA, cada problema aplicado uma vez): (1) post-blog.md, parágrafo 8: "quatro quedas de uma a três horas" → "quatro quedas de poucas horas". As três horas são a duração que o modelo dá ao trânsito C, visto só em parte (Tabela 2: 1,42, 2,13 e 2,97 h; "only a partial transit is observed"), e a postagem de 10/12 fala em quedas de 1 a 2 horas. (2) post-blog.md, parágrafo 13: "Com a massa da Terra e cinco vezes o raio dela, uma lua teria" → "Pelas contas da reportagem, uma Terra inflada a cinco vezes o próprio raio teria". A densidade é conta da redação (seção 5), e o artigo só dá as massas (p. 24 e 25). (3) post-blog.md, parágrafo 14: "a lua i giraria a 515 mil quilômetros do planeta, um terço a mais que a distância Terra-Lua, a quase 46 quilômetros por segundo, mais rápido que a Terra em volta do Sol" → "a lua i giraria, pelas contas da reportagem, a 515 mil quilômetros do planeta, um terço a mais que a distância Terra-Lua. O comunicado fala em velocidades de até 45 quilômetros por segundo". Os 45,8 km/s eram conta da redação sem marca, o artigo não dá velocidade, e o comunicado diz "up to 45 kilometers (28 miles) per second", como a postagem de 10/12. Decisão da coordenação, que resolve a pendência 14 e substitui o item 10 desta seção; o parágrafo segue com 47 palavras. (4) post-blog.md, parágrafo 16: "Só a lua mais rápida [...] e o padrão para confirmar uma lua, como um planeta, é ver ao menos três trânsitos. A poeira ainda é suspeita: “não podemos descartar o cenário dos aglomerados de poeira”" → "Só a mais rápida [...] e o padrão de confirmação, como nos planetas, é ver ao menos três trânsitos. A poeira continua suspeita: “não podemos descartar o cenário dos aglomerados de poeira com os dados existentes”". O corte da citação suprimia a condição "with existing data" (p. 16, seção 5.4), e "o padrão de confirmação, como nos planetas" segue o "gold standard [...] the same bar as for exoplanets" do comunicado; o parágrafo segue com 50 palavras. (5) materia.md, §4: "os planetas de um pulsar descritos em 1992" → "os planetas descritos em 1992 em torno de um pulsar (o resto ultradenso e girante de uma estrela que explodiu)". O termo vinha sem explicação; o artigo diz "planet candidates orbiting pulsars" (p. 2), e "pulsar" entrou nas definições didáticas da seção 3. (6) materia.md, §31: "ou umas 2.700 massas terrestres, num intervalo" → "ou umas 2.700 massas terrestres pelas contas da reportagem, num intervalo". A conversão é da redação (8,5 × 317,83, seção 5), como na matéria de 10/12. (7) materia.md, §31: "o valor cairia em torno de uma massa de Júpiter" → "o valor ficaria cerca de uma massa de Júpiter menor". A frase podia ser lida como massa de 1 massa de Júpiter, e o artigo diz "about 1 MJup lower" (seção 6.1). (8) figuras.json, fig05: a primeira frase da legenda, de 58 palavras, foi dividida ("da imagem da fonte e a luz de um raio" → "da imagem da fonte. Outro diagnóstico é a luz de um raio"), pelo teto de 50 palavras por frase; a legenda original separa o raio de difração dos outros diagnósticos (p. 6). (9) figuras.json, fig13: "vista pelo satélite TESS em três épocas" ganhou "em curvas que sobrepõem ciclos sucessivos, repetidas até cobrir a duração das observações do Webb", como diz a legenda da Figure 11 ("we phase-fold on 2× the transit period and repeat the light curve", p. 15). A primeira forma aplicada, "curvas dobradas", foi trocada na conferência da rodada, porque a figura vem antes do parágrafo que explica a dobra da curva; a legenda fica com 99 palavras. (10) figuras.json, fig14: "no período mais curto possível da lua i, 0,81707 dia, para alinhar as quedas A e D" → "no período mais curto possível sugerido pelas quedas A e D, 0,81707 dia, que as alinha". A legenda vinha antes de a reportagem apresentar a lua i, e a Figure 12 diz "implied by the A/D transits" (p. 16). (11) figuras.json, fig23: "os autores consideram mais provável que as massas estimadas estejam erradas" → "para os autores, talvez a explicação mais provável para a diferença seja que as massas estimadas estejam sistematicamente erradas", como no artigo ("Perhaps the most likely explanation [...] systematically wrong", p. 26) e no §39. (12) figuras.json, fig24: "com mais peso entre 3 e 5 dias" → "com mais peso entre uns 3 e 5 dias, valores lidos no gráfico pela reportagem". A legenda da Figure 22 (p. 30) não dá o intervalo, e a leitura do gráfico é da redação (pendência 2). (13) kit.json, meta_texto.chamada: "mas a prova final ainda depende de uma terceira passagem" → "mas a confirmação ainda depende de novas passagens diante do planeta". Só a lua i tem dois trânsitos, as outras duas pedem várias observações e a poeira só sai com trânsitos estáveis por anos (p. 16, 17 e 31; comunicado). (14) kit.json, meta_texto, parágrafo 2: "de 3 a 7 vezes o tamanho da Terra" → "com raios mais prováveis de 3 a 7 vezes o da Terra". São os raios mais prováveis (p. 20), e os valores centrais da Tabela 2 são 4,56, 6,52 e 8,88. (15) kit.json, seo.titulo: ‘bebês’ → 'bebês', com as aspas simples retas que formatos.md §9 pede no título SEO. Desfaz o item 13 desta seção, por decisão da coordenação; o título segue com 65 caracteres. (16) kit.json, seo.linha_fina: "super-Júpiter de 1 milhão de anos" → "super-Júpiter com cerca de 1 milhão de anos". A idade é estimativa (resumo: "estimates range from 0.1 to 3 Myr"; comunicado: "about one million years old"). (17) kit.json, briefing_imagens, cena 1: saiu "sem estrela por perto". O artigo põe STORM 58 a umas 1.100 unidades astronômicas, em projeção, de uma estrela de 0,15 massa solar, perto do Trapézio (p. 2), e o comunicado diz que ele pode orbitar uma das estrelas vizinhas. Das duas correções propostas para o trecho, ficou a que retira a afirmação, porque uma ilustração não mostra um "talvez", e o fundo da cena já tem estrelas jovens. (18) Contagens regravadas com os números do validador: editorial.json, estimativa_palavras, 6.350 → 6.366; kit.json, seo.contagem_palavras, 831 → 829 (seo.contagem_paragrafos segue em 18); a pendência 13 da seção 4 registra o novo total contando tudo, 846. Achados confirmados não aplicados: nenhum. Os que repetiam o mesmo problema (cena 1 do briefing, citação da poeira, velocidade da lua i e aspas do título SEO) foram aplicados uma vez só, e os recusados pelos verificadores ficaram de fora.

Estado final: reportagem com 6.366 palavras, 49 parágrafos e 27 figuras. Corpo da postagem com 829 palavras em 18 parágrafos; total colado de 846 palavras, contando intertítulo (4), linha da revista (10) e "Saiba mais" (3). Os seis validadores aprovaram, com 0 erro e 0 aviso: fonte, figuras, materia, editorial, kit e post.
