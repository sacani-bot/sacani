# VERIFICAÇÃO — matéria 03 (tamanho dos mini-Netunos e massa das estrelas no TESS) · edição de 13 de dezembro de 2026

Checagem feita em 13 de dezembro de 2026 contra o texto integral do artigo de Yaptangco, Mulders e Parashivamurthy no arXiv (arXiv:2612.13843v1, PDF de 12 páginas com cabeçalho "Preprint 10 December 2026", com tabelas, equações e as 14 figuras conferidas diretamente no PDF), a página de resumo do arXiv e o post do Astrobiology.com de 13 de dezembro de 2026; "p. N" é a página do PDF da versão v1 do arXiv, e "§N" é o N-ésimo parágrafo de texto da matéria, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 290 afirmações checáveis (números, unidades, incertezas, datas, nomes, instituições, instrumentos, programas, atribuições, citações entre aspas, relações de causa e comparações), parágrafo por parágrafo.
- figuras.json: cerca de 85 afirmações (14 legendas, 14 textos alternativos, créditos, rótulos e páginas), comparadas com as legendas originais e com as imagens.
- editorial.json e fonte.json: cerca de 40 afirmações (título, linha fina, chamada, etiquetas, fontes, autoria, afiliações, identificadores, estágio, licença).
- Total: cerca de 415 afirmações conferidas.
- Saldo: 12 erros e imprecisões corrigidos (8 no texto e 4 nas legendas), 6 suavizações, 8 acréscimos de completude, nenhum contexto externo novo além de um ajuste de nome (Observatório Keck) e 1 ajuste de metadados. As 13 citações diretas da matéria (e a palavra "otimista", entre aspas) foram localizadas na fonte e conferem com o original, sem condição suprimida.
- Título, linha fina e chamada distinguem a queda robusta nas anãs M do indício provisório nas estrelas F e tratam a fotoevaporação como hipótese; o estágio aparece sempre como "aceito", nunca "publicado". fonte.json confere com a ficha da edição.
- Validadores, depois das correções: materia APROVADO (5.722 palavras, 45 parágrafos, 14 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO (14 figuras); fonte APROVADO. estimativa_palavras regravada em editorial.json: 5.722.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §33. Estava: "a massa planetária correspondente na hipótese de proporção direta". Ficou: "a massa planetária correspondente na hipótese de uma relação linear entre as duas massas, de 1 a 4 massas terrestres". Motivo: o artigo supõe "a linear planet mass to stellar mass scaling" (p. 8), e o eixo de cima do gráfico vai de 1 massa terrestre, em cerca de 0,11 massa solar, a 4, em cerca de 1,67; numa proporção direta, 4 massas terrestres cairiam em cerca de 0,44 massa solar (p. 9, gráfico).
2. §33. Estava: "Retas tracejadas mostram o que cada relação massa-raio preveria". Ficou: "Linhas tracejadas mostram o que preveriam duas das relações massa-raio: a de expoente 0,77, desenhada em três alturas diferentes, e a de 0,27". Motivo: o gráfico só traz as relações de Wolfgang et al. (expoente 0,77, três linhas com normalizações diferentes) e de Müller et al. (0,27); a de Chen e Kipping (0,59) não aparece, e as curvas de lei de potência não são retas (p. 9).
3. §27. Estava: "Os afastamentos voltam a ser distribuídos, sorteados conforme a chance de detecção no raio em que cada planeta termina e multiplicados pelo peso do planeta original". Ficou: "Os afastamentos voltam a ser distribuídos por sorteio, com chances que combinam a probabilidade de detecção no raio em que cada planeta termina e o peso do planeta original". Motivo: o peso do planeta de origem multiplica a probabilidade do sorteio, não o afastamento; é o que mostra o painel "4. Which offset gets drawn" (p. 6–7 e p. 12).
4. §17. Estava: "Foram cerca de 30 injeções por estrela, perto de 20 mil no total, segundo cálculo da reportagem, como as feitas na TIC 319431116". Ficou: "Foram cerca de 30 injeções por estrela, perto de 20 mil no total, segundo cálculo da reportagem. Um gráfico do artigo mostra o resultado numa delas, a TIC 319431116". Motivo: "∼30 times per star" é o número geral (p. 4); o gráfico dessa estrela tem cerca de 40 planetas injetados, pela contagem da checagem, provavelmente da grade anterior ao reagrupamento.
5. §12. Estava: "candidatos por intervalo de 100 graus" e "Entre 6.900 e 7.000 kelvin, são cerca de 70 do TESS contra menos de dez do Kepler". Ficou: "candidatos em cada degrau do histograma" e "No último degrau, colado aos 7.000 kelvin, são cerca de 70 do TESS contra menos de dez do Kepler". Motivo: nos quadros ampliados, os degraus do TESS têm cerca de 100 kelvin, mas os do Kepler têm larguras diferentes (cerca de 125 kelvin no quadro frio e de 80 no quente) (p. 2, gráfico).
6. §23. Estava: "Os círculos dourados dão a massa típica da estrela". Ficou: "Os círculos coloridos, do vermelho ao bege, dão a massa típica da estrela". Motivo: só o símbolo da legenda é dourado; os círculos mudam de cor do vermelho, nas anãs M, ao bege, nas estrelas F (p. 6, gráfico).
7. §6. Estava: "que mediu nos telescópios Keck, no Havaí". Ficou: "que mediu no Observatório Keck, no Havaí". Motivo: os espectros do California-Kepler Survey vêm do espectrógrafo HIRES, instalado num só dos dois telescópios Keck (contexto externo consolidado).
8. §38. Estava: "As massas dos discos são conhecidas para uma faixa larga de estrelas". Ficou: "As massas dos discos foram medidas numa faixa larga de estrelas". Motivo: a fonte diz "constrained" (p. 9); "conhecidas" sugeria conhecimento completo.
9. Legenda de fig10. Estava: "supondo proporção direta entre as duas". Ficou: "de 1 a 4 massas terrestres, supondo uma relação linear entre as duas". Motivo: o mesmo do item 1 (p. 8–9).
10. Legenda de fig10. Estava: "À esquerda, retas tracejadas seguem uma relação massa-raio íngreme". Ficou: "À esquerda, linhas tracejadas, em três alturas diferentes, seguem uma relação massa-raio íngreme". Motivo: o mesmo do item 2 (p. 9).
11. Legenda de fig12. Estava: "verde é abaixo disso". Ficou: "verde, até 1,4". Motivo: a categoria verde do gráfico é "RUWE ≤ 1.4" (p. 11).
12. Legenda de fig07. Estava: "As faixas mais frias (azul e laranja) concentram planetas perto de 2 raios terrestres". Ficou: "As faixas mais frias (azul e laranja) têm o pico pouco acima de 2 raios terrestres". Motivo: os picos ficam em cerca de 2,05 e 2,17 (leitura do gráfico, p. 6), como já dizia o §25.

### Suavização

13. §9. Estava: "Courtney Dressing e David Charbonneau notaram em 2013 uma falta de mini-Netunos". Ficou: "viram em 2013 indícios de falta de mini-Netunos". Motivo: a fonte fala em "some indications of a lack of mini-Neptunes" (p. 2).
14. §20. Estava: "Nas anãs M de 3.000 a 3.500 kelvin, a maior parte da grade passa de 80% de recuperação." Ficou: "Pela leitura da reportagem, nas anãs M de 3.000 a 3.500 kelvin a maior parte da grade passa de 80% de recuperação." Motivo: o dado não está no texto do artigo; é leitura do mapa (p. 5).
15. §30. Estava: "modelos com mais parâmetros sempre se ajustam melhor". Ficou: "modelos com mais parâmetros em geral se ajustam melhor". Motivo: a fonte diz "In general, the models with more parameters result in better fits" (p. 7).
16. §34. Estava: "mesmo a relação mais rasa já publicada, com expoente 0,27, não reproduz o platô". Ficou: "mesmo a mais rasa das relações publicadas, com expoente 0,27, segundo os autores, não reproduz o platô". Motivo: "the shallowest published" é avaliação dos autores, não fato verificado pela reportagem (p. 8).
17. §36. Estava: "Isso cria uma correlação negativa entre o tamanho do planeta e a massa da estrela". Ficou: "Isso tenderia a criar uma correlação negativa". Motivo: a fonte apresenta o mecanismo no condicional ("This would occur", "One possible mechanism") (p. 8).
18. §45. Estava: "O Sol, com seus 5.770 kelvin, está bem no meio desse platô" e "a estatística do TESS apostaria num mundo de uns 2,5 raios terrestres". Ficou: "fica dentro desse platô" e "o tamanho típico que o TESS mede nessa faixa de estrelas, de uns 2,5 raios terrestres, daria perto de 16 mil quilômetros de raio". Motivo: o meio da faixa de 4.000 a 6.500 kelvin é 5.250 kelvin; e a extrapolação para um planeta hipotético do Sol é da reportagem, não do artigo (Tabela 2, p. 6).

### Completude

19. §6. Acrescentado: "e sua variação com o tipo de estrela também foi estudada, inclusive por Parashivamurthy e Mulders em 2025". Motivo: a introdução cita esses estudos (Wu 2019; Parashivamurthy & Mulders 2025; Gillis et al. 2026) (p. 1).
20. §17. Acrescentado: "num método semelhante ao de estudos anteriores, um deles da própria Yaptangco, de 2025". Motivo: o artigo diz seguir estudos anteriores de injeção e recuperação (Ment & Charbonneau 2023; Giacalone & Dressing 2025; Yaptangco et al. 2025) (p. 2).
21. §20. Acrescentado: "e, segundo eles, dá o mesmo resultado em escala linear ou logarítmica". Motivo: é a razão que os autores dão para usar a mediana ("robust to log versus linear scaling") (p. 5).
22. §22. Estava: "embora a massa da estrela cresça 76%". Ficou: "embora a massa da estrela suba de 0,68 para 1,20 massa solar, 76% a mais". Motivo: os dois valores estão no texto (p. 5).
23. §38. Acrescentado: "Os modelos de formação costumam ligar a massa inicial do disco e da estrela à do planeta, mas talvez se possam modelar sistemas em que isso não ocorra." Motivo: p. 9 (Andrews et al. 2013; Pascucci et al. 2016).
24. §38. Acrescentado: "Essas duas ideias, admitem os autores, ainda pedem mais modelagem." Motivo: "Both of these ideas require more modeling" (p. 9).
25. §44. Acrescentado: "Na conclusão, os autores resumem a tarefa: é preciso medir, com observações, como a relação entre massa e raio dos planetas muda de um tipo de estrela para outro." Motivo: última frase da conclusão (p. 9).
26. Legenda de fig14. Estava: "levando em conta a chance de ser detectado". Ficou: "levando em conta a chance de detecção do planeta de origem e a do novo". Motivo: legenda original da figura (p. 12).

### Contexto externo acrescentado

27. Nenhum contexto novo; só o ajuste do item 7 (Observatório Keck no lugar de "telescópios Keck").

### Metadados

28. editorial.json: estimativa_palavras de 5551 para 5722, número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Grau alto (conhecimento consolidado da área, conferido também com o mapa de contexto do dossiê; nenhum caso ficou duvidoso a ponto de pedir busca):

- Sequência principal como a fase de fusão de hidrogênio em hélio no núcleo, em que estrelas de maior massa são maiores, mais quentes e mais luminosas; temperatura efetiva como a de um corpo ideal que irradia a mesma energia por unidade de área.
- Classes O, B, A, F, G, K e M, das mais quentes (O acima de 30 mil kelvin) às mais frias; F tardias como as mais frias da classe F; o Sol como estrela G de cerca de 5.770 kelvin (valor nominal: 5.772 K); anãs M como as estrelas mais comuns da vizinhança solar.
- Raio médio da Terra de 6.371 km; Netuno com cerca de 24.600 km de raio médio (quase 3,9 raios terrestres); ausência, no Sistema Solar, de planeta entre o porte da Terra e o de Netuno; mini-Netunos como um dos tipos mais comuns entre os planetas de órbita curta do Kepler; o debate sobre a composição (envelope de hidrogênio e hélio de alguns por cento da massa ou grande proporção de água).
- Vale de raio entre cerca de 1,5 e 2 raios terrestres, separando super-Terras rochosas de planetas com atmosfera; California-Kepler Survey com espectros obtidos no Observatório Keck, no Havaí; prenomes Benjamin (Fulton), Edwin (Kite), Ilaria (Pascucci), Dániel (Apai), Courtney (Dressing), David (Charbonneau), Timothy (Morton), Jonathan (Swift), Erik (Petigura), Michael (Hippke), René (Heller), Simon (Vaughan), Kevin (Hardegree-Ullman) e Steven (Giacalone), que a lista de referências dá só com iniciais.
- Kepler: lançado em março de 2009, cerca de quatro anos observando perto de 150 mil estrelas entre Cisne e Lira, falha da segunda roda de reação em 2013, missão K2 e aposentadoria em outubro de 2018.
- California Planet Survey como levantamento de velocidade radial; TRAPPIST como telescópio robótico da Universidade de Liège em La Silla, no Chile; CARMENES como espectrógrafo do Observatório de Calar Alto, na Espanha.
- TESS: lançado em 18 de abril de 2018, ciência conduzida pelo MIT, quatro câmeras com campo conjunto de 24 por 96 graus, setores de cerca de quatro semanas, preferência por estrelas próximas e brilhantes; zonas de visão contínua perto dos polos da eclíptica, observadas por cerca de um ano; TOI e KOI como candidatos ainda não confirmados; TIC como catálogo de estrelas do TESS; TESS-SPOC como produto do centro de processamento científico da missão.
- Arquivo de Exoplanetas da NASA mantido no Caltech; definição de falso positivo e falso alarme; escala de magnitudes (número maior, menos brilho).
- Profundidade do trânsito igual à razão entre as áreas dos discos; raio solar de cerca de 109 raios terrestres.
- Definições de mediana, bootstrap, estimativa de densidade por núcleo, teste de Kolmogorov-Smirnov e hipótese nula.
- Fotoevaporação e radiação XUV; "metal" como todo elemento mais pesado que hidrogênio e hélio; Gaia como satélite da Agência Espacial Europeia; RUWE como indicador de quanto o movimento aparente foge do de uma estrela isolada.
- MNRAS como revista da Real Sociedade Astronômica; arXiv como repositório aberto; ALMA no deserto do Atacama como ferramenta central para medir massas de discos.

Grau médio:

- Massas de "bem menos de um terço" da solar a 3.000 kelvin e de "cerca de uma vez e meia" a 7.000 kelvin (§1): leitura dos círculos de massa estelar do gráfico de temperatura (p. 6, cerca de 0,15 e 1,5 massa solar), que seguem a tabela de Pecaut e Mamajek citada pelo artigo.
- Limite de "uns 3.900 kelvin" para as anãs M (§4): a fronteira entre K e M varia entre autores (cerca de 3.850 a 3.900 kelvin).
- Candidate Target List descrita como "a lista de alvos prioritários do TESS" (§16): descrição simplificada de um subconjunto do catálogo de estrelas do TESS priorizado para observação.

## 4. Pendências para o editor humano

1. Valores lidos em gráficos, não escritos no texto do artigo, e apresentados na matéria como leitura da reportagem: candidatos do Kepler e do TESS nos quadros ampliados (§12; p. 2); fração da grade acima de 80% de recuperação nas anãs M (§20; p. 5); picos das curvas suavizadas (§25; p. 6); frações de RUWE até 1,4 (§42; porcentagens impressas no gráfico, p. 11). Também vêm de gráficos, mas como números impressos nas figuras: as contagens de 44 a 3 planetas do catálogo Bioverse e a soma de 407 (§40; p. 10), os pontos de quebra de 4.314, 4.227 e 6.108 kelvin e o "43/1000" (§29 e §30; p. 7), e o eixo de 1 a 4 massas terrestres (§33; p. 9).
2. Inconsistências da própria fonte, citadas ou contornadas na matéria: a faixa quente aparece como 6.000–7.000 K (introdução, Figura 1, inclinações) e como 6.500–7.000 K (resumo, Tabela 2, conclusões); o resultado de Petigura et al. (2022) aparece como 0,23 ± 0,04 (p. 2) e 0,25 ± 0,03 (p. 8); 44 em mil no texto e na Tabela 3 contra 43 em mil no painel do gráfico (p. 7–8); o texto diz que a correção reduz o raio em 6,2% em média acima de 4.500 K e quase não afeta as estrelas frias, enquanto a legenda da Figura 5 fala em deslocamentos "fairly consistent" (p. 5); 407 planetas no teste com o Bioverse contra 673 na análise principal, sem explicação (p. 10); cerca de 40 injeções no gráfico da TIC 319431116 contra "∼30 times per star" (p. 4).
3. Inconsistências da fonte que não entram na matéria, registradas para o caso de alguém conferir: a conclusão chama de "terrestrial planets" os de 1 a 4 raios terrestres e de "M-F stars" a faixa de 4.000 a 6.000 K (p. 9); a introdução inverte o nome do satélite ("Transiting Exoplanet Satellite Survey", p. 1); o projeto ANID BASAL aparece como FB210003 e FB21000 (p. 10); a Figura E2 tem dois painéis numerados "4." (p. 12); o painel esquerdo da Figura 10 rotula três linhas como "R ∝ M^.77" sem explicar a diferença de normalização (p. 9); o resumo fala em "more sub-Neptunes around lower mass stars" e a introdução em "fewer mini-Neptunes around M dwarfs" no Kepler, sem reconciliar (p. 1).
4. Estágio de publicação: o artigo está aceito para publicação na Monthly Notices of the Royal Astronomical Society, ainda sem volume, página nem DOI da revista. A versão final pode mudar números, figuras e redação; vale reconferir quando sair.
5. Versão conferida: arXiv:2612.13843v1, enviada em 8 de dezembro de 2026 (PDF com "Preprint 10 December 2026"). Se surgir uma v2, os números desta checagem valem só para a v1.
6. Licença e direitos das figuras: as 14 figuras vêm da versão do arXiv, sob CC BY 4.0, com o crédito da ficha. A versão da revista pode sair com outro regime de direitos; a reprodução se apoia na licença da versão do arXiv.
7. Inferências e recursos da redação, sem respaldo direto na fonte: as analogias (fila de estrelas, herança de estatura, ovos de Páscoa, moeda diante do farol, moeda honesta, secador de cabelo); a explicação de por que estrelas maiores e órbitas longas reduzem a detecção (§20); "Nada indica que as amostras venham de populações diferentes" como leitura dos valores-p do teste KS (§16); "daí a barra de erro maior nessa faixa" (§43), inferência razoável da amostra pequena; "Os dados do estudo não estão abertos" (§43), deduzido de "will be shared on reasonable request"; o planeta hipotético do Sol, de uns 2,5 raios terrestres (§45).
8. Endereços: nenhum endereço novo foi aberto nesta checagem; a conferência usou as cópias já baixadas do PDF, da página de resumo do arXiv e do post do Astrobiology.com. Nenhum contexto dependeu de resumo de busca.
9. Explicações e recursos acrescentados na revisão de texto, depois da checagem, sem respaldo direto na fonte (conferidos na auditoria final como coerentes com ela; ver seção 7): a analogia do bilionário no bar para a mediana (§22); "Faz sentido, porque os planetas menores são os que mais escapam à busca e, corrigida a perda, ganham peso" (§23), leitura da reportagem para a correção que reduz as medianas; "cada planeta em trânsito responde por outros parecidos que o método nunca verá" (§20); "um mini-Netuno pequeno e de órbita longa, que uma anã vermelha deixaria à mostra, pode passar despercebido diante de uma estrela F" (§21), leitura dos mapas de completude; "um feixe apertado de curvas, do qual as duas pontas se afastam em sentidos opostos" (§27), leitura do gráfico; "ninguém sabe ainda por quê" (§47), síntese da reportagem. Os números de parágrafo deste item são os da versão final.
10. Postagem curta com 848 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"), a 2 do teto de 850: qualquer acréscimo feito no blog pede corte equivalente.

## 5. Contas refeitas

- Faixa dos mini-Netunos em quilômetros (§5): 1,8 × 6.371 = 11.467,8 ≈ 11.500 km; 4 × 6.371 = 25.484 ≈ 25.500 km. Confere.
- Netuno em raios terrestres (§5): 24.622 ÷ 6.371 = 3,86, "quase 3,9". Confere.
- Inclinação de Petigura et al. (§9): 2^0,23 = e^(0,23 × 0,693) = e^0,159 = 1,173, ou seja, uns 17% a mais de raio ao dobrar a massa estelar. Confere.
- Profundidade de trânsito (§13): raio solar = 695.700 ÷ 6.371 = 109,2 raios terrestres; (2,5 ÷ 109,2)² = 0,02289² = 0,000524 = 0,052%, "cerca de 0,05%"; para a anã de 0,3 raio solar, 0,3 × 109,2 = 32,8 e (2,5 ÷ 32,8)² = 0,0763² = 0,0058 = 0,58%, "cerca de 0,6%"; razão 0,58 ÷ 0,052 = 11, "mais de dez vezes". Confere.
- Cadeia da amostra (§14): 1.098 → 906 → 713 → 687 → 673 (p. 3); 713 ÷ 906 = 0,79, coerente com os "cerca de 80%" recuperados (§15). Confere.
- Total de injeções (§17): 30 × 664 = 19.920, "perto de 20 mil". Confere.
- Peso de completude (§19): célula com metade dos falsos recuperados, 1 ÷ 0,5 = 2, "vale por dois". Confere.
- Efeito da correção (§21): 2,10 ÷ 2,17 = 0,968 (−3,2%); 2,45 ÷ 2,68 = 0,914 (−8,6%, "cerca de 9%"); 2,80 ÷ 2,89 = 0,969 (−3,1%). Confere.
- Massa estelar no platô (§22): 1,20 ÷ 0,68 = 1,765, 76% a mais. Confere.
- Inclinação por 1.000 kelvin (§23): 4,9 × 10⁻⁴ × 1.000 = 0,49 raio terrestre, "quase meio raio terrestre". Confere.
- Medianas corrigidas em quilômetros (§24): 2,2169 × 6.371 = 14.124 ≈ 14.100 km; 2,5007 × 6.371 = 15.932 ≈ 15.900 km; 2,7978 × 6.371 = 17.825 ≈ 17.800 km. Confere.
- Diferença entre as pontas (§24): 2,7978 ÷ 2,2169 = 1,262, "cerca de 26% maior"; massa estelar 1,44 ÷ 0,26 = 5,54, "umas cinco vezes e meia". Confere.
- Probabilidades (§30): 7 ÷ 1.000 = 0,007; 2 ÷ 1.000 = 0,002. Confere com a Tabela 3 (p. 8).
- Relações massa-raio ao dobrar a massa do planeta (§32): 2^0,27 = e^0,187 = 1,206 (21%); 2^0,59 = e^0,409 = 1,505 (51%); 2^0,77 = e^0,534 = 1,705 (71%). Confere.
- Eixo de massa planetária (§33): 1 massa terrestre em cerca de 0,11 massa solar e 4 em cerca de 1,67 (leitura do gráfico); numa proporção direta, 4 massas terrestres cairiam em 0,11 × 4 = 0,44 massa solar. Não é proporção direta; corrigido para "relação linear".
- Lei média (§34): 2^0,156 = e^0,108 = 1,114, "cerca de 11%". Confere.
- Teste com o Bioverse (§40): 44 + 77 + 56 + 63 + 64 + 73 + 27 + 3 = 407. Confere.
- Sistemas múltiplos (§42): 0,25 × 673 = 168,25, "uns 170". Confere.
- Frações de RUWE até 1,4 (§42): estrelas com mini-Netunos de 80,5% a 92,9%, "entre 80% e 93%"; controle de 72,8% a 84,4%, "entre 73% e 84%". Confere com os números impressos no gráfico (p. 11).
- Planeta hipotético do Sol (§45): 2,5007 × 6.371 = 15.932 km, "perto de 16 mil quilômetros". Confere.
- Massas nas pontas da fila (§1): cerca de 0,15 massa solar a 3.000 K (menor que 1 ÷ 3 = 0,33) e cerca de 1,5 a 7.000 K, lidas no gráfico (p. 6). Confere como aproximação.

## 6. Figuras

Todas as 14 figuras do PDF estão em figuras.json, na ordem do artigo (Figuras 1 a 10, A1, B1, E1 e E2), com o crédito "Crédito: Yaptangco, Mulders e Parashivamurthy (2026), Monthly Notices of the Royal Astronomical Society (aceito), arXiv:2612.13843 · CC BY 4.0". Nenhuma legenda cita figura pelo número do artigo. A imagem de destaque do post (recorte da Figura 1) não é usada. Cada imagem foi aberta e comparada com a legenda original e com a legenda em português.

- fig01 (Figure 1, p. 2): legenda correta (linhas do Kepler com K2 e do TESS, faixas de 3.000–4.000 K e 6.000–7.000 K ampliadas). Marcador depois do §11, que apresenta o histograma; o §12 o lê. Posição correta.
- fig02 (Figure 2, p. 3): legenda correta (quatro histogramas, eixo da direita para o catálogo original). Marcador depois do §16, sobre a amostra de controle e o teste KS. Posição correta.
- fig03 (Figure 3, p. 4): legenda correta (TIC 319431116, 6.762 K no título do gráfico; períodos de 0,6 a 25 dias, raios de 1,8 a 4; perdidos nos períodos longos e raios pequenos). Marcador depois do §17, que agora diz que o gráfico mostra uma das estrelas. Posição correta.
- fig04 (Figure 4, p. 5): legenda correta (três faixas, contornos de 80% em preto e 50% em branco). Marcador depois do §19, antes do §20, que lê os mapas. Posição correta.
- fig05 (Figure 5, p. 5): legenda correta (N = 31, 121 e 18; medianas 2,17→2,10, 2,68→2,45, 2,89→2,80). Marcador entre o §20 e o §21, que dá esses números. Posição correta.
- fig06 (Figure 6, p. 6): legenda correta (círculos coloridos de massa no eixo da direita, linhas azul e verde, letras M, K, G e F). Marcador depois do §22, antes do §23, que descreve o gráfico. Posição correta; o §23 foi corrigido (círculos coloridos, não dourados).
- fig07 (Figure 7, p. 6): legenda corrigida (pico das faixas frias pouco acima de 2 raios terrestres; demais elementos conferem: oito faixas de 500 K, círculos nos picos, médias ponderadas pontilhadas). Marcador depois do §25. Posição correta.
- fig08 (Figure 8, p. 7): legenda correta (quatro cenários, mil simulações, linhas azuis de exemplo, círculos brancos dos dados; 7 e 2 em mil). Marcador depois do §29, que descreve as faixas empilhadas. Posição correta.
- fig09 (Figure 9, p. 8): legenda correta (barras rosa e cinza, contornos marrom e laranja, linha em −28, probabilidades de 0,007 e 0,002). Marcador entre o §30 e o §31, que lê o histograma. Posição correta.
- fig10 (Figure 10, p. 9): legenda corrigida em dois pontos (relação linear, não proporção direta, com eixo de 1 a 4 massas terrestres; linhas tracejadas em três alturas). Marcador depois do §33. Posição correta.
- fig11 (Figure A1, p. 10): legenda correta (Bioverse, sem correção de completude, N de 44 a 3). Marcador depois do §40. Posição correta.
- fig12 (Figure B1, p. 11): legenda corrigida ("verde, até 1,4"); painéis esquerdo (TOIs) e direito (controle) conferem com as sublegendas do PDF, embora o título dos dois painéis diga "mini-Neptune TOIs". Marcador depois do §41, que apresenta o RUWE; o §42 lê o gráfico. Posição correta.
- fig13 (Figure E1, p. 12): legenda correta (um levantamento por cenário, 673 planetas, quebras de 4.314 K e de 4.227 e 6.108 K). Marcador depois do §28, que fala desse levantamento único. Posição correta.
- fig14 (Figure E2, p. 12): legenda completada (sorteio leva em conta a detecção do planeta de origem e a do novo); seis painéis conferem. Marcador depois do §27, que descreve o passo a passo. Posição correta. Na matéria, fig14 aparece antes de fig13 e de fig08 porque cada marcador segue o parágrafo do seu assunto.

## 7. Rodadas finais

Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.722 palavras e 45 parágrafos). A revisão de texto, feita depois, dividiu dois parágrafos e acrescentou explicações, e a versão final tem 47 parágrafos: o §1 continua §1; o §2 virou §2 e §3; do §3 ao §19, some 1 (o §3 da checagem é o §4 final); o §20 virou §21 e §22; do §21 ao §45, some 2 (o §45 da checagem é o §47 final). O item 9 da seção 4 já usa a numeração final.

### O que a revisão de texto mudou

- Reescrita de estilo em quase todos os parágrafos, de 5.722 para 6.229 palavras. O §2 foi desdobrado: o novo §3 resume os três trechos da fila (queda robusta nas anãs M, indício provisório nas F, linha plana entre 4.000 e 6.500 kelvin) e fecha dizendo que a dependência "só se mostra com nitidez numa das pontas da sequência principal e apenas se insinua na outra". O §20 foi dividido em mapas de completude (§21) e mediana (§22).
- Explicações acrescentadas: nome do TESS em inglês, TOI, TIC (*TESS Input Catalog*), cadência longa, SDE, ruído branco, eclíptica, valor-p, roda de reação, *kernel density estimation*, lei de potência, desvio-padrão, razão de verossimilhança, triceratops, migração planetária e ALMA. Recursos novos: o bilionário no bar (mediana), o campo do TESS comparado ao arco do horizonte ao zênite (96 contra 90 graus) e frases de leitura da reportagem (item 9 da seção 4).
- Legendas: só pontuação e ordem das frases em fig02, fig04, fig08, fig09, fig11 e fig12; em fig06, acréscimo de "ainda como indício provisório" para a subida nas estrelas F. editorial.json: título ("encolhem nas anãs vermelhas menores") e linha fina reescritos, sem mudar o estágio ("aceito") nem o grau de certeza.

### Conferência dessas frases contra a fonte

- Comparação parágrafo a parágrafo entre a cópia anterior à revisão e a versão final, com o PDF ao lado. As 14 passagens entre aspas (13 citações e "otimista") ficaram idênticas. Os números também: a única troca foi "cerca de 25%" por "em torno de um quarto" (§44), equivalente.
- Conferem com a fonte: "grosso modo, entre 2 e 4 raios terrestres" ("loosely located", p. 1); super-Terras com eficiência de detecção mais baixa e detectáveis até tamanhos muito menores nas anãs M (p. 1 e 3); amostras de cerca de 50 anãs M (p. 2); "instante do trânsito sorteado" ("randomized t0", p. 4); peso igual ao inverso do produto da completude pela probabilidade de trânsito (equação 1, p. 4); "Os planetas de maior massa ficariam com atmosferas de hidrogênio mais leves" ("more massive planets having lighter hydrogen atmospheres", p. 9); "estrelas de tipos mais quentes" ("earlier type stars", p. 9); "Os autores não descartam o viés" ("It is therefore possible that our results are biased", p. 9); estrelas do TESS na vizinhança solar (p. 9); correção de completude "parecida entre os tipos espectrais para planetas desse porte e período" ("for this region of planet parameter space", p. 10); a área larga usada pelo TESS para medir cada estrela ("wide TESS aperture", p. 11); "quase o dobro" entre 0,6 e 1,1 massa solar (1,1 ÷ 0,6 = 1,83).
- Duas frases tinham mudado de sentido e foram corrigidas:
  1. §9 (§8 na checagem). A revisão escreveu "Em 2013, com a falha de uma segunda roda de reação [...], ele passou a operar como missão K2", o que punha o início da K2 em 2013; a missão K2 só começou a operar em 2014, e a versão checada datava só a falha. Ficou: "Depois que uma segunda roda de reação, peça giratória que mantinha a mira firme, falhou em 2013, ele passou a operar como missão K2, até ser aposentado em outubro de 2018" (contexto externo consolidado).
  2. §19 (§18 na checagem). A revisão trocou "que supõe que um código de verificação completo eliminaria a maioria delas" por "para o qual um código de verificação completo eliminaria a maioria delas", o que transformava suposição em afirmação. A fonte diz "we assume that in a detailed planet vetting code, that most of these false signals would be removed" (p. 4). Ficou: "admite o artigo, cujos autores supõem que um código de verificação completo eliminaria a maioria delas".
- As frases de leitura da reportagem acrescentadas na revisão (item 9 da seção 4) são coerentes com o texto e os gráficos do artigo e não atribuem aos autores nada que eles não escreveram.

### Auditoria da postagem curta e do kit

Cada número, nome, data e citação de post-blog.md e de kit.json (título SEO, alternativos, linha fina, meta-descrição, chamada, manchete e parágrafos do meta-texto, hashtags e briefing) foi conferido com a matéria e o PDF. As duas citações da postagem estão entre aspas curvas e conferem com o original (p. 6 e p. 8); a linha da revista diz "aceito"; o "Saiba mais" é igual ao url_principal de fonte.json; a palavra-chave e as quatro secundárias aparecem no texto; título, linhas finas, meta-descrição, chamada e manchete tratam a queda nas anãs M como firme e a subida nas F como indício, e a fotoevaporação como hipótese. Correções em post-blog.md:

1. Lide. Estava: "Os mini-Netunos, planetas com 1,8 a 4 vezes o raio da Terra". Ficou: "Os mini-Netunos, ou sub-Netunos, planetas com 1,8 a 4 vezes o raio da Terra". Motivo: os dois nomes, como na matéria e nas etiquetas.
2. Segundo parágrafo. Estava: "abaixo do porte de Netuno, a tendência nunca ficou clara". Ficou: "a tendência é menos clara". Motivo: a fonte diz "less clear or even contradictory" (p. 1), e Petigura e colegas acharam uma tendência rasa; "nunca" exagerava.
3. Oitavo parágrafo. Estava: "os autores esconderam planetas falsos, como ovos de Páscoa". Ficou: "esconderam planetas falsos nos dados, como ovos de Páscoa". Motivo: dizer onde os planetas falsos entram.
4. Oitavo parágrafo. Estava: "umas 30 por estrela". Ficou: "uns 30 por estrela". Motivo: concordância com "planetas falsos".
5. Oitavo parágrafo. Estava: "Onde só metade dos falsos foi reencontrada, cada planeta real achado passou a valer por dois". Ficou: "Onde só metade dos falsos voltou, cada planeta real ganhou peso dobrado nessa correção". Motivo: o peso total também inclui a probabilidade geométrica de trânsito (equação 1, p. 4); a postagem não a menciona, e "valer por dois" sem ressalva dava o peso inteiro.
6. Décimo quinto parágrafo. Estava: "a massa do planeta pode não ser proporcional à da estrela". Ficou: "a massa do planeta pode não seguir a da estrela em linha reta". Motivo: a hipótese de trabalho do artigo já é uma relação linear, não uma proporção direta (item 1 da seção 2), e a alternativa citada é a relação não linear (p. 9).
7. Décimo sexto parágrafo. Estava: "O Sol, com 5.770 kelvin, fica no meio do patamar". Ficou: "fica dentro do patamar". Motivo: o meio da faixa de 4.000 a 6.500 kelvin é 5.250 kelvin, como no item 18 da seção 2.

kit.json: seo.contagem_palavras regravado de 818 para 821, número do validador depois das correções; seo.contagem_paragrafos continua 18. O briefing segue nas posições certas (antes dos parágrafos 1, 9 e 14). Fora isso, nada mudou no kit, porque títulos, linha fina, meta-descrição e meta-texto conferem com a fonte.

Metadados: tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas; estimativa_palavras (6.229) igual ao número do validador; veiculo_curto ("MNRAS (aceito) · arXiv") e licenca_curta ("CC BY 4.0") em fonte.json; as 14 figuras com o crédito da ficha (autores, 2026, revista com "(aceito)", arXiv e CC BY 4.0); nenhuma legenda nem texto alternativo cita figura pelo número do artigo; nenhum caminho de máquina nem anotação de trabalho nos arquivos da matéria.

### Alterado por último, sem nova conferência independente

As duas correções da matéria e as sete da postagem feitas nesta rodada foram conferidas contra o PDF na hora, mas não passaram por outra checagem depois. Nada mais foi alterado depois desta auditoria.

Estado final: reportagem com 6.229 palavras, 47 parágrafos e 14 figuras; postagem com 821 palavras em 18 parágrafos no corpo e 848 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, sem erro nem aviso.
