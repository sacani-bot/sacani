# VERIFICAÇÃO — matéria 06 (por que a vida é quente: o calor como preço de afinar a química celular) · edição de 11 de dezembro de 2026

Checagem feita em 12 de dezembro de 2026 contra o PDF publicado de "Why life is hot" (Schilling, Warren e Poon, Journal of the Royal Society Interface 23: 20260171, versão 1 do PubMed Central, PMC13847680), o XML do artigo, os arquivos originais das seis figuras da editora e o post do Astrobiology.com com o comunicado da Universidade de Freiburg; "p. N" indica a página N do PDF publicado, de 12 páginas, e "parágrafo N" é o N-ésimo parágrafo de texto da matéria, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 240 afirmações conferidas (144 números, 33 trechos entre aspas, nomes, datas, instituições, relações de causa e efeito e contexto externo), em 45 parágrafos.
- figuras.json: cerca de 40 afirmações (6 legendas, 6 textos alternativos, créditos, páginas e rótulos), com cada imagem aberta e comparada pixel a pixel com o arquivo da editora (as seis são idênticas).
- editorial.json e fonte.json: cerca de 35 afirmações (título, linha fina, chamada, fontes, autoria, afiliações, veículo, DOI, licença, datas, número de páginas e de figuras).
- Saldo: 12 erros ou imprecisões corrigidos (9 no texto, 2 nas legendas, 1 na linha fina), 7 suavizações (6 no texto, 1 na chamada para redes), 3 acréscimos de completude, 1 ajuste de metadado (estimativa de palavras). Nenhuma citação direta precisou de correção.
- Validadores, depois das correções: materia APROVADO (5.691 palavras, 45 parágrafos, 6 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 31 ("Restava entender..."). Estava: "Restava entender de onde vem o resto, pelo menos 1 pW por célula". Ficou: "Restava entender de onde vem o restante de um calor total que chega a 1 pW ou mais por célula". Motivo: no artigo, "≳1 pW" qualifica o calor total de E. coli em crescimento ("the remainder of the ≳1 pW heat dissipation"), não o restante; se o total é de 1 a 4 pW e a revisão cinética responde por 0,2 pW, o restante vai de 0,8 a 3,8 pW (p. 7).
2. Parágrafo 37 ("A faixa cinzenta do gráfico..."). Estava: "Dividido pela concentração de ribossomos, dá as cerca de 10 voltas por segundo informadas na legenda". Ficou: "dá cerca de 9 voltas por segundo, perto das cerca de 10 informadas na legenda". Motivo: 37 µM/s divididos por 4,15 µM dão 9,0 por segundo; a legenda da figura dá kˢ ≃ 10 s⁻¹ (p. 8).
3. Parágrafo 22 ("Para mostrar quanto isso é extremo..."). Estava: "a quebra do ATP nas células fica pelo menos umas 700 vezes mais longe do equilíbrio que essa campeã, e de cem milhões a um trilhão de vezes mais longe que as reações típicas". Ficou: "a razão K/Q da quebra do ATP nas células é pelo menos umas 680 vezes maior que a dessa campeã, e de cem milhões a um trilhão de vezes maior que a das reações típicas". Motivo: 10⁹ ÷ 1,47 × 10⁶ = 680, não 700; e a comparação é entre razões K/Q, não entre distâncias do equilíbrio em energia (p. 5 e Tabela 1, p. 10).
4. Parágrafo 22. Estava: "As reações vêm da glicólise, da via das pentoses fosfato e do ciclo do ácido cítrico." Ficou: acrescido ", além de duas que ligam essas vias." Motivo: a Tabela 1 inclui uma reação anaplerótica (ME1) e a oxidação do piruvato (PDH), que não pertencem às três vias nomeadas na legenda da tabela (p. 9–10).
5. Parágrafo 45 (último). Estava: "A célula mantém suas moedas de energia muito longe do equilíbrio para que o ribossomo confira duas vezes cada aminoácido e para que o citoesqueleto monte filamentos do tamanho certo, e paga a conta inteira". Ficou: "As células mantêm [...] e, nas de animais, para que o citoesqueleto monte filamentos de actina do tamanho certo, e pagam a conta inteira". Motivo: o parágrafo fala de uma E. coli; o exemplo da actina no artigo é de lamelipódios de fibroblastos, células animais, e bactérias não têm citoesqueleto de actina (p. 2 e p. 6).
6. Parágrafo 42 ("Essas afirmações pedem cautela..."). Estava: "As arqueias [...] não aparecem nos cálculos". Ficou: "não são mencionadas no artigo". Motivo: o PDF não contém nenhuma ocorrência de arqueias; a menção é só de Schilling no comunicado (busca no texto integral, p. 1–12).
7. Parágrafo 13 ("Para mostrar a utilidade desses ciclos..."). Estava: "O que interessa à célula são os estados estacionários". Ficou: "O que interessa aos autores são os estados estacionários". Motivo: o artigo diz "We are, in particular, interested in the steady-state solutions" (p. 3).
8. Parágrafo 5 ("É desse enigma que trata..."). Estava: "revista da Royal Society dedicada à fronteira entre biologia e física". Ficou: "dedicada à fronteira entre as ciências da vida e as ciências físicas". Motivo: a revista cobre a interface entre ciências da vida e ciências físicas em geral (química, engenharia, matemática e física); a categoria do artigo é "Life Sciences–Physics interface" (p. 1).
9. Parágrafo 33 ("Os próprios autores avisam..."). Estava: "dá algo entre 12% e 60% do calor medido". Ficou: "dá algo entre 12,5% e 60%". Motivo: (0,2 + 0,3) ÷ 4 = 12,5% (conta da reportagem sobre valores da p. 6–7).
10. figuras.json, fig01. Estava: "As unidades entram pela ponta chamada farpada (+) e saem pela ponta afilada (−)". Ficou: "Unidades entram e saem pelas duas pontas, a farpada (+) e a afilada (−), em ritmos que mudam conforme a ponta e o tipo de unidade". Motivo: o desenho mostra setas de entrada e de saída nas duas pontas, com espessuras diferentes, e o texto diz que as taxas diferem entre as pontas e entre os tipos de unidade (p. 2).
11. figuras.json, fig02. Estava: "cada par de setas, as velocidades da reação nos dois sentidos". Ficou: "os coeficientes de velocidade da reação nos dois sentidos". Motivo: "edges represent rate coefficients" (p. 3); coeficiente não é velocidade.
12. editorial.json, linha_fina. Estava: "a revisão das proteínas no ribossomo responde sozinha por fração significativa". Ficou: "a revisão cinética que confere os aminoácidos no ribossomo responderia sozinha por fração significativa". Motivo: a revisão cinética confere a escolha do aminoácido, não revisa proteínas prontas; e o artigo diz "apparently responsible" (p. 6).

### Suavização

13. Parágrafo 16 ("Entre todos os ciclos possíveis..."). Estava: "os mais versáteis, segundo o artigo, envolvem as moedas de energia". Ficou: "os mais versáteis nos seres vivos, diz o artigo com um "talvez", envolvem as moedas de energia". Motivo: "In living organisms, perhaps the most versatile cycles..." (p. 3).
14. Parágrafo 28 ("Para fazer contas, o grupo escolheu E. coli..."). Estava: "Sem medida para a saída do complexo hidrolisado". Ficou: "Como não conhecem medida da saída do complexo hidrolisado". Motivo: "We know of no measured value of k₁₃" (p. 6).
15. Parágrafo 43 ("Outros pontos frágeis..."). Estava: "não tem valor medido e foi estimada por analogia". Ficou: "não tem valor medido conhecido pelos autores". Motivo: o mesmo trecho (p. 6).
16. Parágrafo 43. Estava: "Medidas de calorimetria em fragmentos de queratócitos testariam a estimativa". Ficou: "poderiam testar". Motivo: "could perhaps come from calorimetric measurements" (p. 6).
17. Parágrafo 36 ("No eixo horizontal do gráfico..."). Estava: "bate com a previsão de Hopfield". Ficou: "é compatível com a previsão de Hopfield". Motivo: comparação feita pela reportagem sobre valores lidos no gráfico, não pelo artigo (p. 8).
18. Parágrafo 24 ("O número parece irrisório..."). Estava: "quatro vezes o que um adulto em repouso dissipa por quilo". Ficou: "umas quatro vezes". Motivo: a conta dá de 3,5 a 4,4 vezes (seção 5).
19. editorial.json, chamada_redes. Estava: "de 60% a 90% da energia que processam, mesmo sem precisar se aquecer". Ficou: "e a maioria nem precisa se aquecer". Motivo: só a maioria dos organismos não é endotérmica (p. 2).

### Completude

20. Parágrafo 5. Acrescentado: a sabática de Schilling em Edimburgo foi "custeada em parte pelo Higgs Centre for Theoretical Physics" (p. 9). Para manter o parágrafo em 160 palavras, saiu a palavra "on-line" de "publicado on-line em 9 de dezembro".
21. Parágrafo 35 ("Para localizar esse ponto..."). Acrescentado: "As constantes de referência valem 10⁸ por molar por segundo, para a ligação, e 100 por segundo, para o desprendimento." (apêndice A.3, p. 9–10).
22. Parágrafo 43. Acrescentado: o modelo numérico não representa de forma explícita o alongamento da cadeia de proteína nem a quebra do GTP fora do ribossomo, e os programas que geram os resultados não foram publicados, estando disponíveis a pedido (p. 10–11).

### Contexto externo acrescentado

Nenhum. Todo o contexto externo da matéria já estava no texto entregue pela redação e foi conferido (seção 3).

### Metadados

23. editorial.json, estimativa_palavras: 5.581 → 5.691, o número do validador depois das correções.
24. fonte.json: conferido e sem mudanças (autores na forma do PDF publicado, afiliações por autor, volume 23, número 245, artigo 20260171, DOI, licença CC BY 4.0, 12 páginas, 6 figuras). Data de publicação, 9 de dezembro de 2026, confirmada no XML (data "pub"), p. 1 para recebimento e aceite.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado, conferido por conhecimento de referência; nos casos marcados, também por busca na web):

1. Adulto em repouso dissipa da ordem de 80 a 100 W, pouco mais de 1 W/kg.
2. Mamíferos e aves como endotérmicos; bactérias, arqueias, fungos, a maioria das plantas, dos invertebrados e dos peixes, anfíbios e répteis acompanham a temperatura do ambiente.
3. Variação de 1 kelvin igual à de 1 grau Celsius; picograma igual a um trilionésimo de grama; quintilhão igual a 10¹⁸.
4. Hartree Centre como centro de computação científica (supercomputação) do STFC no campus Sci-Tech Daresbury (confirmado também por busca).
5. Erwin Schrödinger, What Is Life?, 1944, e a expressão "entropia negativa"; o termo "negentropia" veio depois (Léon Brillouin, 1953), por isso o texto diz que a expressão "originou" o termo.
6. Definições de entropia e da segunda lei da termodinâmica; distribuição de Poisson; termodinâmica estocástica; análise de balanço de fluxos; fases exponencial e estacionária; estado estacionário fora do equilíbrio.
7. Actina como uma das proteínas mais abundantes das células de animais, plantas e fungos; lamelipódios; fibroblastos como células do tecido conjuntivo; queratócitos de peixe como células da pele que deslizam depressa.
8. ATP e GTP com três fosfatos, hidrólise a ADP ou GDP e fosfato inorgânico, regeneração pela respiração e pela fermentação; massa molar do ATP perto de 507 g/mol ("cerca de meio quilo" por mol).
9. Ribossomo, tRNA, anticódon e códon; nas bactérias, o aminoacil-tRNA chega ao ribossomo com o fator de elongação ligado a GTP.
10. Revisão cinética proposta de forma independente por Hopfield (1974) e Ninio (1975), com anos confirmados nas referências 17 e 18 do artigo; pela teoria clássica, um passo de revisão pode elevar ao quadrado o poder de discriminação (erro de 1/100 para 1/10.000).
11. E. coli em forma de bastonete com 1 a 2 µm, descrita por Theodor Escherich em 1885 (confirmado também por busca), organismo-modelo da biologia molecular.
12. Metabolismo de transbordamento como excreção de acetato por E. coli em crescimento rápido mesmo com oxigênio.
13. John Hopfield dividiu o Nobel de Física de 2024 com Geoffrey Hinton por trabalhos fundadores das redes neurais artificiais; a palestra foi publicada em 2025 (referência 55 do artigo).
14. Arqueias reconhecidas como domínio próprio a partir de Carl Woese e George Fox (1977).
15. Desequilíbrio químico como possível marca de vida, a partir de propostas de James Lovelock nos anos 1960, com o exemplo de oxigênio e metano na atmosfera terrestre.
16. Proteínas de choque térmico (ajudam outras a recuperar a forma) e quimiotaxia (seguir gradientes químicos), como definições.

Confiança média:

17. Lavoisier e Laplace, porquinho-da-índia no calorímetro de gelo, "no inverno de 1782 para 1783", e a conclusão de que a respiração é uma combustão lenta. A busca confirma o experimento, a comparação do calor com o gás carbônico e uma data de 3 de fevereiro de 1783, compatível com o inverno de 1782–1783; a memória sobre o calor foi lida na Academia em junho de 1783.
18. "Microcalorímetro" para o aparelho da medida de 2005: o artigo citado descreve um microrreator com termopilhas para calorimetria de crescimento microbiano; a palavra é adequada, mas é escolha da redação.
19. "Uma baleia de cem toneladas" como extremo superior de massa, para ilustrar as 20 ordens de grandeza (a conta está na seção 5; o artigo não diz quais organismos estão nos extremos).

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: a data do experimento de Lavoisier e Laplace (busca dá 3 de fevereiro de 1783), o ano de 1885 para Escherich (há fontes que datam a publicação de 1886) e a descrição do Hartree Centre.
2. Valores lidos em gráfico (figura 6, p. 8), apresentados no texto como leitura da reportagem: taxa de erro de cerca de 10⁻² no início e pouco acima de 10⁻⁴ no fim (leitura: cerca de 1,15 × 10⁻⁴); fluxo saturado de cerca de 37 µM/s (3,74 na escala de 10 µM/s); faixa cinzenta começando perto de 10⁹; e, derivadas dessas leituras, as cerca de 9 voltas por segundo e a compatibilidade com o fator 100² de Hopfield.
3. Inconsistências da própria fonte, que a matéria contorna sem resolver: (a) K de 10⁵ a 10⁶ M e Q de 10⁻⁵ a 10⁻⁶ M dão K/Q de 10¹⁰ a 10¹², mas o artigo escreve 10⁹ a 10¹² (a faixa de 21 a 28 k_BT corresponde a 10⁹ a 10¹²) (p. 5); (b) fosfato na faixa milimolar na p. 5 e micromolar na p. 7–8, com 1 mM no modelo (a matéria registra isso); (c) o artigo chama de "média harmônica" uma expressão que é metade dela (p. 8; a matéria não usa o termo); (d) kˢ de 20 a 35 s⁻¹ no texto e cerca de 10 s⁻¹ no modelo (p. 6 e p. 8); (e) 200 W/kg para E. coli em crescimento dito "again" dentro da faixa medida, cujo teto citado é 100 W/kg, e 1 a 4 pW por célula de 1 pg equivalem a 1.000 a 4.000 W/kg (p. 1 e p. 6; a matéria aponta só o primeiro ponto); (f) a faixa sombreada começa "at around" 10¹⁰ no texto e perto de 10⁹ no desenho (p. 7–8); (g) resumo diz "near saturation", conclusão diz "at saturation" (p. 1 e p. 8; a matéria registra); (h) o artigo atribui a Schrödinger a criação do termo "negentropy" (p. 1); (i) a legenda da Tabela 1 nomeia três vias, mas a tabela tem duas reações de fora delas; (j) erros de digitação no PDF ("karatocytes", "lamellopodia-like", "c₁ˢ + c₃ˢ + c₃ˢ", "A + E" e "E + D" nas reações, e "(+)i" no rótulo da figura 1).
4. Estágio de publicação: artigo revisado por pares e publicado em 9 de dezembro de 2026 (data "pub" do XML); o fascículo tem data de 1º de dezembro de 2026, que é a que aparece no resumo do PubMed. Versão conferida: versão 1 do PubMed Central. Uma errata futura pode mudar números.
5. Licença e direitos das figuras: as seis figuras são CC BY 4.0, com crédito aos autores e à revista (p. 1); as imagens entregues são idênticas aos arquivos da editora. A versão do arXiv (licença CC BY-NC-ND) não foi usada. A ilustração do post do Astrobiology.com (bactéria e elefante com manchas de calor, "Image: Tanja Schilling") não foi usada, por não ser figura do artigo nem ter origem confirmada das fotos de base.
6. Inferências da redação, marcadas no texto como contas ou reflexão da reportagem: as frações de 5% a 20% e de 12,5% a 60% do calor medido (a segunda soma duas estimativas que podem se sobrepor); as comparações com o corpo humano; a observação de que 200 W/kg supera o teto de 100 W/kg; a compatibilidade da queda do erro com o fator 100²; a analogia da lâmpada LED; e a ligação com a astrobiologia (o artigo não fala de astrobiologia, exoplanetas nem bioassinaturas).
7. Endereços que não abriram: o site da Universidade de Freiburg não estava liberado; as falas de Tanja Schilling vêm do post do Astrobiology.com, que reproduz o comunicado e chega truncado ("Themal"). Os títulos de "Prof. Dr." do comunicado não constam do PDF e não foram usados.
8. Atribuições do comunicado: "a maior parte do calor" e "absolutamente universal", inclusive em arqueias, ficam atribuídas ao comunicado e a Schilling; a matéria aponta que vão além do artigo.
9. Reprodutibilidade: o programa do modelo de revisão cinética e os da análise de balanço de fluxos estão "disponíveis mediante pedido", não publicados (p. 10–11).
10. Nome do segundo autor: "Patrick Warren" no PDF publicado (usado) e "Patrick B. Warren" no arXiv.
11. Contas da redação sem a marca de "conta da reportagem" (acrescentado na auditoria final, seção 7): na postagem curta, por falta de espaço, as frações de 5% a 20%, a lâmpada LED e a baleia aparecem sem marca; na reportagem, a inversão "um quintilhão de filamentos para chegar a 1 watt" (parágrafo 23) perdeu a marca na revisão de texto. São contas diretas sobre números do artigo (seção 5, itens 2, 7, 9 e 14); o editor decide se quer a marca de volta.

## 5. Contas refeitas

1. Aquecimento por uma bactéria: 1 µm = 0,001 mm (um milésimo de milímetro); 10⁻⁷ K = 0,0000001 grau = um décimo de milionésimo de grau. Confere.
2. Vinte ordens de grandeza de massa: 1 pg = 10⁻¹² g = 10⁻¹⁵ kg; 100 t = 10⁵ kg; 10⁵ ÷ 10⁻¹⁵ = 10²⁰. Confere.
3. Adulto em repouso: 80 W ÷ 70 kg = 1,14 W/kg; 100 W ÷ 70 kg = 1,43 W/kg ("pouco acima de 1 W/kg"). Confere.
4. Aglomerados: 10⁹ a 10¹² = de um bilhão a um trilhão; fator de 10⁻³ a 10⁻² = de cem a mil vezes menos. Conferência de ordem de grandeza da nota de rodapé: 10⁹ células de cerca de 1 µm³ ocupam 1 mm³, raio de 0,62 mm; q = 10⁻¹² W ÷ 10⁻¹⁸ m³ = 10⁶ W/m³; ΔT ≈ R²q/k = (6,2 × 10⁻⁴ m)² × 10⁶ ÷ 0,6 ≈ 0,6 K, da ordem de 1 K. Coerente com o artigo.
5. Energia da quebra do ATP: ln(10⁹) = 20,7 e ln(10¹²) = 27,6, isto é, 21 a 28 k_BT; com RT = 2,49 kJ/mol a 300 K, 52 a 69 kJ/mol; a 310 K (RT = 2,58 kJ/mol), 53 a 71 kJ/mol. Confere com "50 a 70 kJ/mol".
6. Faixa de K/Q: 10⁵ ÷ 10⁻⁵ = 10¹⁰ e 10⁶ ÷ 10⁻⁶ = 10¹²; o artigo diz 10⁹ a 10¹² (pendência 3a). Milimolar ÷ micromolar = 10⁻³ ÷ 10⁻⁶ = 1.000 ("mil vezes mais diluídas").
7. Lâmpada LED: massa molar do ATP perto de 507 g/mol, "cerca de meio quilo"; 50.000 a 70.000 J ÷ 10 W = 5.000 a 7.000 s = 1,4 a 1,9 hora ("mais de uma hora"). Confere.
8. Tabela 1: de RPI (1,0016) a TALA (8,212) são 15 reações abaixo de 10; ICDHyr (10,01) já passa de 10; a maior, CS, é 1,470 × 10⁶. 10⁹ ÷ 1,47 × 10⁶ = 680 (corrigido de 700); 10⁹ ÷ 10 = 10⁸ e 10¹² ÷ 1 = 10¹² ("de cem milhões a um trilhão").
9. Calor por filamento de actina: 10 s⁻¹ × 60.000 J/mol ÷ 6 × 10²³ mol⁻¹ = 1 × 10⁻¹⁸ W; 1 W ÷ 10⁻¹⁸ W = 10¹⁸, um quintilhão de filamentos. Confere.
10. Lamelipódio: 1 mM de subunidades ÷ 100 subunidades por filamento = 10 µM de filamentos; 10⁻⁵ mol/L × 6 × 10²³ = 6 × 10¹⁸ filamentos por litro × 10⁻¹⁸ W = 6 W por litro, perto de 6 W/kg; coerente com "≃ 5 W/kg". Comparação humana: 5 ÷ 1,43 = 3,5 e 5 ÷ 1,14 = 4,4 ("umas quatro vezes").
11. Ribossomos em mols: 5.000 ÷ 6,02 × 10²³ = 8,3 × 10⁻²¹ mol e 10.000 ÷ 6,02 × 10²³ = 1,7 × 10⁻²⁰ mol ("cerca de 10⁻²⁰"); 55.000 ÷ 6,02 × 10²³ = 9,1 × 10⁻²⁰ mol ("cerca de 10⁻¹⁹"). Confere.
12. Voltas por ribossomo: k₃₂k₁₃ ÷ (k₃₂ + k₁₃) = 25 × 100 ÷ 125 = 20 s⁻¹ e 54 × 100 ÷ 154 = 35 s⁻¹. Confere com "20 a 35". A analogia dos dois guichês: 1/k = 1/k₃₂ + 1/k₁₃, os tempos somam. Confere.
13. Calor da revisão: 10⁻¹⁹ mol × 20 a 35 s⁻¹ × 60.000 J/mol = 1,2 a 2,1 × 10⁻¹³ W, cerca de 0,2 pW; com 10⁻²⁰ mol, cerca de 0,02 pW. Por massa: 0,2 × 10⁻¹² W ÷ 10⁻¹⁵ kg = 200 W/kg; 0,02 pW dá 20 W/kg. Comparação humana: 200 ÷ 1,43 = 140 e 200 ÷ 1,14 = 175 ("umas 150 vezes").
14. Frações do calor medido: 0,2 ÷ 4 = 5% e 0,2 ÷ 1 = 20%; (0,2 + 0,3) ÷ 4 = 12,5% e (0,2 + 0,4) ÷ 1 = 60% (corrigido de 12%). Calorimetria por massa: 1 a 4 pW ÷ 10⁻¹⁵ kg = 1.000 a 4.000 W/kg (pendência 3e).
15. Tempo de duplicação: ln 2 ÷ 0,98 h⁻¹ = 0,707 h = 42 min; ln 2 ÷ 0,88 h⁻¹ = 0,788 h = 47 min. Confere com "40 a 50 minutos".
16. Calor da manutenção do ATP: 60 mmol/g × 30,5 kJ/mol = 1.830 J por grama de massa seca × 0,43 × 10⁻¹² g = 7,9 × 10⁻¹⁰ J por geração, ÷ 2.546 s (42 min) = 0,31 pW; 80 mmol/g dá 1,05 × 10⁻⁹ J, ÷ 2.837 s (47 min) = 0,37 pW e ÷ 2.546 s = 0,41 pW. Confere com "0,3 a 0,4 pW". Parcela não associada ao crescimento: 6% a 10% de 0,3 a 0,4 pW = 0,02 a 0,04 pW. Confere.
17. Ribossomos no modelo: 5.000 ÷ 6,022 × 10²³ = 8,30 × 10⁻²¹ mol ÷ 2 × 10⁻¹⁵ L = 4,15 µM ("cerca de 4,2 µM"). Confere.
18. Restrição de ciclo do modelo: (l′/l)(k/k′)(g_t/g′_t)(g′_d/g_d) = (0,01 k_on/k_off)(k_off/k_on)(k_off/k_on)(k_on/10 k_off) = 0,001; m′/m = 5 × 10⁵ M × 0,001 = 500 M; m′ = 0,1 × 100 s⁻¹ = 10 s⁻¹; m = 10 ÷ 500 = 0,02 M⁻¹ s⁻¹. Confere com o apêndice A.3.
19. Figura 6: fluxo saturado de 3,74 × 10 µM/s = 37 µM/s; 37 ÷ 4,15 = 9,0 s⁻¹ (corrigido de "as cerca de 10"). Fator do aminoácido errado: 100² = 10.000, compatível com a queda do erro de cerca de 10⁻² para cerca de 10⁻⁴.
20. Revisão de Hopfield: erro de 1/100 elevado ao quadrado = 1/10.000. "≳ 10¹⁰" = da ordem de dez bilhões ou mais. Eixo de 1 a 10¹². Conferem.

## 6. Figuras

- fig01 (Figure 1, p. 2), esquema da polimerização da actina: imagem idêntica ao arquivo da editora. Cores, esferas roxas e espessura das setas conferem; a legenda dizia que as unidades entram por uma ponta e saem pela outra, mas o desenho mostra entrada e saída nas duas pontas, em ritmos diferentes: corrigida (item 10). Marcador depois do parágrafo que apresenta o acoplamento da polimerização à quebra do ATP e antes do parágrafo que descreve o esquema: posição correta.
- fig02 (Figure 2, p. 3), redes como grafos: painéis a, b e c, ciclo azul, reservatórios em círculos vermelhos e reticências conferem; "velocidades" trocado por "coeficientes de velocidade" (item 11). Marcador entre o parágrafo que apresenta os grafos e os que tratam de árvore, ciclos e do painel da direita: posição correta.
- fig03 (Figure 3, p. 5), modelo mínimo: estados E, ET e ED, rótulos k, três reservatórios em círculos verdes pontilhados e o banho térmico conferem com a legenda. Marcador depois do parágrafo do triângulo de três estados: posição correta.
- fig04 (Figure 4, p. 5), esteira rolante da actina: cores, número de esferas roxas, liberação de fosfato e filamento que volta ao tamanho inicial (cinco unidades) conferem com a legenda. Marcador depois do parágrafo que aplica o modelo à actina: posição correta.
- fig05 (Figure 5, p. 6), revisão cinética: ciclo azul (errado) em cima, vermelho (correto) embaixo, GTP, GDP, fosfato e saídas para "protein" conferem com a legenda. Marcador depois do parágrafo que explica a revisão e antes do que descreve o esquema: posição correta.
- fig06 (Figure 6, p. 8), resultado do modelo numérico: eixo horizontal de 1 a 10¹², curva vermelha no eixo esquerdo, azul no eixo direito logarítmico (10⁻⁴ a 10⁻²), curvas pretas de GTP, GDP e fosfato e faixa cinzenta conferem; os valores da legenda em português (de cerca de um erro em cem para pouco mais de um em dez mil) são leitura do gráfico (pendência 2). Marcador depois do parágrafo que descreve o modelo e antes dos dois que leem o gráfico: posição correta.
- Créditos das seis figuras no formato da ficha ("Crédito: Schilling, Warren e Poon (2026), Journal of the Royal Society Interface · CC BY 4.0"), com páginas e rótulos originais corretos. Nenhuma legenda cita outra figura pelo número do artigo.

## 7. Rodadas finais

Os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.691 palavras em 45 parágrafos). A revisão de texto manteve a mesma divisão em 45 parágrafos, na mesma ordem e com as figuras nos mesmos lugares, de modo que a numeração das seções anteriores continua valendo para a versão final.

### Revisão de texto e conferência das frases reescritas

- O que mudou: 44 dos 45 parágrafos foram retocados (só o parágrafo 20 ficou igual), e o texto passou de 5.691 para 5.840 palavras. As mudanças são de sintaxe e vocabulário (ordem das orações, troca de verbos, atribuições variadas como "o trio", "o grupo", "o artigo"), definições acrescentadas para o leitor leigo (banho térmico no parágrafo 3; ATP e GTP por extenso no parágrafo 6; ADP no 10; revisão cinética como "etapa de conferência movida a energia" no 12; termopilhas no 30; função de aptidão no 27; ciclos de fosforilação e desfosforilação no 39), marcas de conta da reportagem reescritas ("Num cálculo feito para esta reportagem", "Numa divisão que o artigo não apresenta", "Numa comparação que o artigo não faz") e um contexto externo novo: o título brasileiro de *Molecular Biology of the Cell*, *Biologia Molecular da Célula* (parágrafo 8; confiança alta, conhecimento de referência).
- Conferência: cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi comparado com o PDF (p. 1–11) e com o comunicado reproduzido no Astrobiology.com. Números, unidades, datas, nomes e citações diretas continuam iguais à fonte; o grau de certeza ficou igual ou mais prudente (parágrafo 1: "propõe que esse calor seja"; parágrafo 33: "o artigo conclui").
- Corrigido nesta rodada: (1) parágrafo 41, "pode ser atribuída ao acoplamento" → "pode ser atribuída ao mecanismo", a forma da versão conferida, porque o comunicado fala de "an omnipresent and versatile chemical mechanism", e a frase relata o comunicado; (2) parágrafo 45, "ele é o recibo de uma estratégia" → "esse calor é o recibo de uma estratégia", porque, depois da frase sobre a bactéria, o pronome deixava o antecedente ambíguo.
- Conferido e mantido: no parágrafo 23, "Numa conta da reportagem" virou "Invertendo a conta"; a inversão de 10⁻¹⁸ W por filamento para 10¹⁸ filamentos por watt é aritmética direta (seção 5, item 9) e foi mantida, com registro na pendência 11.

### Auditoria da postagem curta e do kit

- Conferidos contra a reportagem e o PDF: 0,2 pW por *E. coli* em crescimento; 60% a 90% do balanço de energia; 1 a 100 W/kg e 20 ordens de grandeza de massa; 1 a 4 pW medidos; 10⁻⁷ K a 1 µm; fator da ordem de cem (2013); publicação em 9 de dezembro; autores e afiliações; K/Q de 10⁹ a 10¹² nas células; 50 a 70 kJ/mol; 5 W/kg nos lamelipódios; Hopfield (1974) e Ninio (1975); erro de 1/100 a 1/10.000 pela teoria clássica; até 55 mil ribossomos; 20 a 35 voltas por segundo; 5% a 20%; 0,3 a 0,4 pW; queda do erro a partir de cerca de 10⁷ e estabilização perto de 10¹⁰. As duas citações da postagem ("nada mais se ganha convertendo ainda mais energia química em calor", p. 7; "A vida é quente porque é versátil e adaptável", p. 8, sem o "If so" inicial) são fiéis; as aspas e o apóstrofo da postagem são curvos; a linha da revista e o "Saiba mais" (DOI, igual a url_principal de fonte.json) seguem a ficha; o estágio é o de artigo publicado.
- Kit: título SEO, alternativos, linha fina, meta-descrição (138 caracteres), manchete, chamada, briefing e 30 tags idênticas às de editorial.json conferidos; a palavra-chave "calor dos seres vivos" e as quatro secundárias aparecem na postagem; o briefing aponta para os parágrafos 1, 8 e 14, iguais às posições reais de [IMAGEM 1], [IMAGEM 2] e [IMAGEM 3]. As aspas simples retas do título SEO ('preço da precisão') são a convenção do blog para analogias.
- Corrigido: (1) postagem, parágrafo 4, "aquece a água a um milésimo de milímetro em" → "aquece a água a um milésimo de milímetro de distância em", porque a frase podia ser lida como medida da água aquecida, e não como distância da fonte (nota de rodapé 1, p. 2); (2) postagem, parágrafo 9, "A razão K/Q" → "Nas células, a razão K/Q", porque a faixa de 10⁹ a 10¹² vale para as concentrações celulares (p. 5); (3) postagem, parágrafo 14, "Num modelo" → "Numa simulação", para deixar claro ao leigo que a queda do erro sai de um modelo numérico, e não de observação (p. 7–8); (4) postagem, parágrafo 18, "capazes de dizer se a conta da actina fecha" → "para ver se a conta da actina fecha", porque quem testaria a estimativa é a medida calorimétrica, e não os fragmentos, e o artigo só sugere esse teste (p. 6); (5) kit, segundo parágrafo do meta-texto, "0,2 picowatt por bactéria E. coli" → "0,2 picowatt por bactéria E. coli em crescimento", porque na fase estacionária o valor é de 0,02 pW (p. 6).
- Metadados: estimativa_palavras de 5.840 para 5.841 (editorial.json) e seo.contagem_palavras de 824 para 827 (kit.json), os números do validador depois das correções; seo.contagem_paragrafos continua 18. Em fonte.json, veiculo_curto ("Journal of the Royal Society Interface") e licenca_curta ("CC BY 4.0") estão presentes e publicáveis. Os seis créditos de figura trazem autores, ano, revista e licença no formato da ficha; nenhuma legenda em português cita figura pelo número do artigo; nenhum arquivo da pasta traz caminho de máquina ou anotação de trabalho.

### Alterado por último sem nova conferência

Nada. As sete correções desta rodada foram conferidas contra a fonte, uma a uma, e os validadores rodaram depois delas. figuras.json, fonte.json e dossie.md não mudaram nesta rodada.

Estado final: reportagem com 5.841 palavras, 45 parágrafos e 6 figuras; postagem curta com 827 palavras em 18 parágrafos no corpo e 846 contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso.
