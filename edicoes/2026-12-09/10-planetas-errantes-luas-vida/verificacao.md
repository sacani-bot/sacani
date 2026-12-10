# VERIFICAÇÃO — matéria 10 (planetas errantes com luas aquecidas por marés) · edição de 9 de dezembro de 2026

Checagem feita em 10 de dezembro de 2026 contra o texto integral do artigo de Valeri V. Makarov (arXiv:2612.07878v1, de 4 de dezembro de 2026, já no molde da revista Geosciences, 11 páginas), a página do arXiv e o post do Astrobiology.com de 9 de dezembro de 2026; "p. N" é a página N desse PDF (a numeração "N of 11" impressa no cabeçalho). Equações, números do caso de referência e figura foram conferidos também na imagem das páginas, não só no texto extraído.

## 1. Quanto foi conferido

- materia.md: cerca de 265 afirmações verificáveis (números, unidades, datas, nomes, instituições, atribuições, relações de causa e efeito e 27 citações diretas), parágrafo por parágrafo, nos 42 parágrafos.
- figuras.json: 9 afirmações (elementos da legenda, posição da figura na p. 3, texto alternativo, crédito e licença).
- editorial.json: cerca de 15 afirmações (título, linha fina, chamada para redes, fontes e datas).
- fonte.json: cerca de 12 afirmações de metadados (autor, afiliação, veículo, volume, DOI, arXiv, licença, páginas, número de figuras).
- Total aproximado: 300 afirmações.
- Saldo: nenhum número do artigo estava trocado e todas as 27 citações diretas são traduções fiéis de frases existentes na fonte. Foram feitas 18 alterações distintas, registradas em 19 itens na seção 2: 7 erros e imprecisões, 4 suavizações, 4 acréscimos de completude, 2 acréscimos de contexto externo (um deles, o item 17, é a mesma frase do item 10) e 2 ajustes de metadados.
- Validadores, depois das correções: `validar.py materia` APROVADO (5.603 palavras, 42 parágrafos, 1 figura no texto, 0 erro, 0 aviso); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO. O campo estimativa_palavras de editorial.json foi regravado de 5.494 para 5.603. Depois dos acréscimos, nenhum parágrafo passa de 160 palavras (o maior tem 160).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafo 6. Estava: "e brilham no infravermelho médio, faixa em que foi achada a maioria dos conhecidos." Ficou: "e brilham no infravermelho médio; por isso, a maioria dos conhecidos foi achada por espectroscopia e fotometria no infravermelho." Motivo: o artigo diz que eles são visíveis no infravermelho médio e que, "therefore", a maioria foi detectada "via infrared spectroscopy and photometry", sem restringir as detecções ao infravermelho médio (p. 2).
2. Parágrafo 7. Estava: "baixaram o número para 0,25 planeta de grande massa por estrela." Ficou: "baixaram o número para no máximo 0,25 planeta de grande massa por estrela, um limite superior." Motivo: no trabalho de Mróz e colegas (Nature, 2017), 0,25 por estrela da sequência principal é o limite superior com 95% de confiança, e não uma estimativa central. O artigo de Makarov diz só "reassessed down to 0.25" (p. 2). Conferido por busca na web (resumos de revisões sobre microlente e do próprio artigo de 2017).
3. Parágrafo 18. Estava: "está no gelo, que conduz mal o calor e transforma esse fio de energia em cobertor eficiente." Ficou: "está na casca de gelo, que funciona como um cobertor isolante e retém esse fio de energia." Motivo: a condutividade usada no próprio artigo (2 a 3 W m⁻¹ K⁻¹, p. 5) é parecida com a de rochas comuns. O isolamento vem da espessura da crosta, que o artigo chama de "insulating ice crust", e não de o gelo ser mau condutor por natureza.
4. Parágrafo 26. Estava: "O gelo conduz mal o calor." Ficou: "Uma camada espessa de gelo funciona como isolante." Motivo: o mesmo do item 3 (p. 5).
5. Parágrafo 23. Estava: "(de 60 a 70 vezes, na conta da reportagem)". Ficou: "(umas 60 vezes, na conta da reportagem)". Motivo: com o valor arredondado do artigo (3 × 10¹⁵ W) a razão em relação a 44–47 TW dá 64 a 68; com a energia de rotação calculada sem arredondar (8,3 × 10¹⁵ J ao longo de 1 bilhão de anos, ou 2,6 × 10¹⁵ W) dá 56 a 60. "Umas 60 vezes" vale nos dois casos (p. 5; contas na seção 5).
6. Parágrafo 41. Estava: "trabalhos anteriores de Makarov sobre o aquecimento de maré [...] e sobre a sobrevivência de exoluas". Ficou: "trabalhos anteriores de Makarov com colegas sobre [...]". Motivo: os dois trabalhos têm coautores: Makarov, Berghea e Efroimsky (2018) e Makarov e Efroimsky (2023) (refs. 29 e 30, p. 10).
7. Parágrafo 42. Estava: "devem chegar a Júpiter em 2030 e 2031 para estudar oceanos aquecidos por marés." Ficou: "devem chegar a Júpiter em 2030 e 2031 para estudar as luas geladas do planeta e seus oceanos subterrâneos." Motivo: a JUICE tem Ganimedes como alvo principal, e o oceano de Ganimedes não é tido como aquecido principalmente por marés. A frase anterior generalizava demais (contexto externo).

### Suavização

8. Parágrafo 4. Estava: "sua atração enfraquece e as órbitas mais largas se desfazem." Ficou: "[...] as órbitas mais largas podem se desfazer." Motivo: a perda de massa da estrela não desfaz automaticamente todas as órbitas largas. O resumo do artigo diz apenas que planetas podem se soltar por perda de massa estelar (p. 1).
9. Parágrafo 28. Estava: "A prova veio em 1977". Ficou: "A demonstração veio em 1977". Motivo: evitar o verbo forte num parágrafo sobre habitabilidade. O fato de 1977 (comunidades em fontes hidrotermais) é real, mas "prova" podia ser lido como prova do argumento de Makarov.
10. Parágrafo 32. Estava: "Segundo o artigo, eles foram formados por cianobactérias, que fazem fotossíntese e dependem da luz de uma estrela." Ficou: a mesma frase seguida de ", embora, para os de 3,5 bilhões de anos, a identidade dos construtores ainda seja debatida." Motivo: a matéria juntava a idade de 3,5 bilhões de anos (contexto externo) à afirmação do artigo sobre cianobactérias (p. 7). A autoria dos estromatólitos mais antigos é debatida na literatura (a fotossíntese que libera oxigênio pode ser mais recente), e a frase dava como certo o que não é.
11. editorial.json, linha_fina. Estava: "abrigos potenciais de vida, capazes até de levá-la a outras estrelas". Ficou: "abrigos potenciais de vida, que poderiam até levá-la a outras estrelas". Motivo: o próprio autor apresenta a captura e a transferência como "a theoretical possibility to be tested rather than as an established mechanism" (p. 9).

### Completude

12. Parágrafo 8. Acrescentado ao fim da frase sobre luas levadas ao espaço interestelar: "ou adquirir novos por captura". Motivo: o artigo diz que um planeta pode levar seus satélites "or acquire new ones by capture" (p. 2).
13. Parágrafo 17. Acrescentado: "No resumo, Makarov chama esses fluxos de comparáveis aos que mantêm os oceanos de Encélado e Europa, numa comparação larga. O artigo não dá números para Europa, e os 10¹⁰ watts de Encélado, espalhados pela superfície dele, dão uns 0,013 W m⁻², 14 vezes menos, pelas contas da reportagem." Motivo: é a afirmação central do resumo do artigo (p. 1) e não aparecia na matéria. O artigo não tem número para Europa, e a conta mostra que "comparável" vale só em sentido amplo.
14. Parágrafo 21. Acrescentado: "e, na aproximação usada, já entram na fórmula" (sobre as librações forçadas). Motivo: o artigo diz que, na menor ordem em excentricidade, a contribuição das librações "is subsumed into the e² scaling of the heating rate" (p. 4).
15. Parágrafo 41. Acrescentado: "e o autor declara não ter conflito de interesses." Motivo: declaração do artigo, "The author declares no conflict of interest" (p. 9). A frase seguinte passou a começar por "A declaração de dados menciona".

### Contexto externo acrescentado

16. Parágrafo 42. Acrescentado: "lançado em agosto de 2026" ao Telescópio Espacial Nancy Grace Roman. Motivo: o Roman foi lançado em 30 de agosto de 2026 num Falcon Heavy, conforme a matéria 08 desta edição e confirmado por busca na web (blog da missão na NASA e noticiário). Sem isso, o texto podia sugerir que o telescópio ainda não tinha sido lançado.
17. Parágrafo 32. A ressalva sobre o debate em torno dos estromatólitos mais antigos (ver item 10) é contexto externo, de confiança alta.

### Metadados

18. figuras.json, alt. Estava: "Desenho colorido a lápis:". Ficou: "Desenho colorido feito à mão:". Motivo: a legenda original diz só "A hand drawing". A imagem mostra lápis de cor no planeta, mas a lua parece pintada, e a técnica não é declarada.
19. editorial.json, estimativa_palavras: de 5494 para 5603, o número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados, conferidos pelo conhecimento científico da redação; os marcados com * foram confirmados também por busca na web nesta checagem):
- Etimologia: o latim solivagus, "que vaga sozinho"; o adjetivo português solívago existe. Planetas errantes seguem órbitas em torno do centro da Via Láctea.
- O James Webb é da NASA com a ESA e a CSA. Os candidatos a pares de massa de Júpiter do Trapézio (Pearson e McCaughrean, 2023, ref. 11) vieram de imagens do Webb.
- O deutério é uma forma pesada de hidrogênio. 800 K equivalem a cerca de 527 °C.
- Microlente gravitacional pela relatividade geral; eventos de um a dois dias para uma massa como a de Júpiter.
- O MOA reúne Japão e Nova Zelândia, e o OGLE é liderado pela Universidade de Varsóvia. Estrelas da sequência principal fundem hidrogênio no núcleo.
- *O 0,25 por estrela de Mróz e colegas (2017) é um limite superior com 95% de confiança.
- 1 parsec equivale a 3,26 anos-luz; Proxima Centauri fica a 1,30 parsec.
- Tritão é retrógrado e foi provavelmente capturado. O limite de Roche é a distância em que a maré despedaça um satélite.
- Absorção induzida por colisão do H₂.
- Europa é lua de Júpiter e Encélado, de Saturno. Io é a mais interna das luas galileanas e o corpo vulcanicamente mais ativo do Sistema Solar.
- Bojo de maré e marés de corpo na Terra.
- George Darwin era filho de Charles Darwin. Nomes completos a partir das iniciais das referências: Stanton Peale e Patrick Cassen, Horst Gerstenkorn, William Kaula, Przemek Mróz, J. Hunter Waite, David Stevenson, Dorian Abbot e Eric Switzer, Jay Melosh, William Napier, Hagai Perets, Idan Ginsburg, Manasvi Lingam e Abraham Loeb.
- Netuno tem cerca de 17 massas terrestres e gira em 16,1 horas (o artigo dá o período). A distância média entre a Terra e a Lua é de 384.400 km.
- Os dinossauros foram extintos há 66 milhões de anos; a Terra tem 4,54 bilhões de anos.
- Ressonância 4:2:1 de Io, Europa e Ganimedes; Encélado em ressonância 2:1 com Dione; Mercúrio em ressonância 3:2.
- A Lua se afasta 3,8 cm por ano, medida por laser em retrorrefletores deixados na superfície. Plutão e Caronte estão em estado duplamente síncrono.
- O Universo tem 13,8 bilhões de anos; o tempo de Hubble é de cerca de 14 bilhões de anos.
- A Cassini era da NASA, da ESA e da ASI e descobriu os jatos de Encélado em 2005. Europa tem cerca de 3.100 km de diâmetro e Encélado, cerca de 500 km. A Galileo orbitou Júpiter de 1995 a 2003, e seu magnetômetro indicou o oceano de Europa.
- O Alvin, da Instituição Oceanográfica Woods Hole, achou em 1977, na Fenda de Galápagos, fontes hidrotermais com vermes tubulares e mariscos.
- Lost City foi descoberto em 2000, na Dorsal Mesoatlântica. Rochas ultramáficas são pobres em sílica e ricas em magnésio e ferro.
- *Candidatus Desulforudis audaxviator* vive numa mina de ouro da África do Sul, e seu nome vem de Júlio Verne. Radiólise vem da radiação dos elementos radioativos das rochas.
- 1 bar é cerca da pressão do ar ao nível do mar. Nas fossas abaixo de 10 km a pressão passa de 1.000 bar. A gravidade lunar é cerca de um sexto da terrestre.
- Os estromatólitos mais antigos aceitos, na Austrália, têm cerca de 3,5 bilhões de anos, e a identidade de seus construtores é debatida.
- A Terra já recebeu centenas de meteoritos vindos de Marte.
- O Observatório Naval dos EUA tem origem em 1830 e cuida da astrometria e da hora de referência militar. TRAPPIST-1 é uma anã vermelha com sete planetas.
- O arXiv é mantido pela Universidade Cornell. A MDPI é suíça (o artigo diz "Basel, Switzerland").
- O Roman foi projetado para um levantamento de microlente na direção do centro da Galáxia. *Foi lançado em 30 de agosto de 2026 (busca na web e matéria 08 desta edição).
- A Europa Clipper foi lançada em outubro de 2024 e deve chegar em 2030; a JUICE foi lançada em abril de 2023 e deve chegar em 2031 (as datas de chegada são previsões).

Confiança média (comparações e aproximações da redação):
- "Um punho fechado com o braço esticado" para cerca de 11 a 12 graus: a regra prática dá cerca de 10 graus.
- "Pequena lâmpada de LED" para 9 W: lâmpadas comuns de LED consomem de 7 a 12 W.
- "Faixa de alcalinidade de uma água com sabão" para pH de 9 a 11.
- Nomes completos de Michael Russell e Allan Hall (ref. 40, "Russell, M.J.; Hall, A.J.") e de Thijs Kouwenhoven (ref. 53, "Kouwenhoven, M.B.N."), conferidos de memória.

## 4. Pendências para o editor humano

1. Versão conferida: a checagem usou a cópia do arXiv (v1, 4 de dezembro de 2026), já no molde da Geosciences. O cabeçalho ainda traz os valores de modelo "Geosciences 2026, 1, 0" e o DOI provisório 10.3390/geosciences1010000, e as datas de recebimento, revisão, aceite e publicação estão em branco. A referência Geosciences 16(12), 511, DOI 10.3390/geosciences16120511, vem do registro do arXiv e da ficha de apuração. A página da revista na MDPI não foi aberta nesta checagem; se a versão final da revista diferir do PDF do arXiv, números e citações devem ser reconferidos.
2. Licença e direitos da figura: o artigo declara CC BY (Licensee MDPI), e o arXiv distribui a cópia sob a licença não exclusiva dele. O crédito segue a ficha. O artigo não diz quem fez o desenho à mão.
3. Inconsistências da fonte, registradas e não resolvidas: (a) na p. 2, 0,25 planeta por estrela e cerca de 20 bilhões na Galáxia; na p. 8, "at least as numerous as stars". A matéria aponta a contradição no parágrafo 7. (b) O resumo chama os fluxos de "comparable" aos de Encélado e Europa, mas não há número para Europa, e o fluxo do caso de referência é cerca de 14 vezes o de Encélado. A matéria agora registra isso no parágrafo 17. (c) Na p. 5, a frase truncada "in which the eccentricity the heating would be extinguished". (d) As palavras-chave ("numerical methods") e a declaração de dados mencionam simulações que o artigo não mostra. (e) As escalas de tempo têm nomes diferentes: idade da Galáxia, do Universo e tempo de Hubble.
4. Os cerca de 20 bilhões de planetas errantes são conta de Makarov a partir do 0,25 por estrela, que no trabalho de 2017 é um limite superior. A matéria atribui o número ao autor e, no fechamento, condiciona a frase ("Se as estimativas citadas no artigo estiverem certas"). O editor pode preferir "até 20 bilhões".
5. Contexto confirmado só por resumo de busca na web: o limite superior de 95% de Mróz e colegas (2017) e a data de lançamento do Roman (30 de agosto de 2026). Nos dois casos a busca concorda com o conhecimento da redação e, no Roman, com a matéria 08 desta edição.
6. Inferências e contas da reportagem, todas sinalizadas no texto como da reportagem e não do autor: a cena de abertura (tamanho aparente do planeta, variação de cerca de 10%, superfície a cerca de 42 K, ou −231 °C), os cerca de 4 × 10¹⁰ W a 20 raios do planeta (o artigo não dá esse número), a crosta de 2,5 a 4 km, os 480 bar sob 30 km de água, os 300 trilhões de anos, os 0,013 W m⁻² de Encélado e as comparações do cotidiano.
7. O caso de referência usa parâmetros de rocha para a lua (k₂ = 0,024, Q = 100), embora o habitat tenha oceano e crosta de gelo. O artigo não refaz a conta para uma lua com oceano. A matéria diz "recebe parâmetros de rocha", mas não discute a diferença. Fica a critério do editor.
8. A afirmação de que o artigo atribui os estromatólitos a cianobactérias é fiel à fonte (p. 7), mas é discutível. A matéria agora registra o debate.
9. Valores lidos em gráficos: nenhum. A única figura é uma ilustração, sem eixos nem dados.
10. Endereços que não abriram: nenhum endereço foi recusado nesta checagem. A página da Geosciences na MDPI não foi tentada (ver item 1).
11. Numeração dos parágrafos (acrescentado nas rodadas finais): as seções 1 a 6 usam a numeração da versão checada, que contava o marcador da figura como bloco. Depois da revisão de texto, que dividiu em dois o parágrafo 7, a correspondência com a numeração atual do validador é esta: parágrafos 1 a 7, iguais; 8 a 11, agora 9 a 12; do 13 em diante, o mesmo número. A reportagem tem hoje 43 parágrafos.
12. Postagem curta (acrescentado nas rodadas finais): as contas da redação que ela usa (64% da distância Terra-Lua, o dobro do fluxo de calor da Terra, 9 watts num apartamento de 50 m², dois dias e meio de luz do Sol) aparecem sem a marca "pelas contas da reportagem", por falta de espaço (842 de 850 palavras contando tudo). Na reportagem, todas estão sinalizadas. Fica a critério do editor.

## 5. Contas refeitas

Constantes: G = 6,674 × 10⁻¹¹ m³ kg⁻¹ s⁻²; Mp = 1,02 × 10²⁶ kg; Rp = 2,46 × 10⁷ m; Ms = 7,3 × 10²² kg; Rs = 1,74 × 10⁶ m; k₂ = 0,024; Q = 100; e = 0,05 (todos da p. 4).

1. Raio da órbita: a = 10 × 2,46 × 10⁷ m = 2,46 × 10⁸ m = 246.000 km. Em relação à distância Terra-Lua: 246.000 ÷ 384.400 = 0,64, ou 64%. Confere.
2. Período: n = √[G (Mp + Ms) / a³] = 2,14 × 10⁻⁵ rad/s; P = 2π / n = 2,94 × 10⁵ s = 3,40 dias. Confere com os 3,4 d do artigo.
3. Dissipação (Eq. 2): Ė = (21/2)(k₂/Q)(G Mp² Rs⁵ / a⁶) n e² = 6,7 × 10¹² W ≈ 7 × 10¹² W. Confere.
4. Fluxo: F = Ė ÷ (4π Rs²) = 6,7 × 10¹² ÷ 3,80 × 10¹³ m² = 0,177 W m⁻² ≈ 0,18. Confere.
5. Escala de circularização (Eq. 3): τe = (2/21)(Q/k₂)(Ms/Mp)(a/Rs)⁵ (1/n) = 2,4 × 10⁷ anos a 10 Rp e 2,2 × 10⁹ anos a 20 Rp. Confere com 2 × 10⁷ e 2 × 10⁹.
6. Aquecimento a 20 Rp (conta da reportagem): Ė ∝ n a⁻⁶ ∝ a⁻⁷·⁵, e 2⁷·⁵ = 181. Logo 6,7 × 10¹² ÷ 181 = 3,7 × 10¹⁰ W ≈ 4 × 10¹⁰ W. Confere com "cerca de 180 vezes" e "uns 4 × 10¹⁰ watts".
7. Comparação com Encélado e Io: 7 × 10¹² ÷ 10¹⁰ = 700 vezes; 7 × 10¹² ÷ 10¹⁴ = 0,07, ou 7%. Confere.
8. Fluxo de Encélado (acréscimo): 10¹⁰ W ÷ [4π × (252 km)²] = 10¹⁰ ÷ 7,99 × 10¹¹ m² = 0,0125 W m⁻² ≈ 0,013. E 0,18 ÷ 0,0125 = 14 vezes.
9. Fluxo da Terra: 44 a 47 TW ÷ 5,10 × 10¹⁴ m² = 0,086 a 0,092 W m⁻² ≈ 0,09. A razão 0,18 ÷ 0,09 = 2 confere com "o dobro".
10. Área da Terra sobre a da lua: (6.371 ÷ 1.740)² = 13,4. Confere com "13 vezes menos área".
11. Apartamento: 0,18 W m⁻² × 50 m² = 9 W. Confere.
12. Temperatura da superfície: σT⁴ = F, logo T = (0,18 ÷ 5,67 × 10⁻⁸)^¼ = 42,2 K = −230,9 °C. Confere com "uns 230 graus abaixo de zero" e "42 kelvins, ou −231 °C".
13. Espessura da crosta (Eq. 5): D = k (Tb − Ts) ÷ F. Com k = 2 e Ts = 42 K, D = 2 × 231 ÷ 0,18 = 2,56 km; com k = 3, D = 3,85 km. Com Ts entre 30 e 50 K, a faixa vai de 2,5 a 4,05 km. Confere com "de 2,5 a 4 quilômetros".
14. Tamanho aparente do planeta (abertura): distância da face voltada ao planeta = 246.000 − 1.740 = 244.260 km; diâmetro angular = 2 arcsen(24.600 ÷ 244.260) = 11,6°. A Lua cheia mede cerca de 0,52°, logo 11,6 ÷ 0,52 = 22 vezes. Confere com "mais de vinte vezes".
15. Variação do tamanho aparente: entre a(1 − e) e a(1 + e), a razão é 1,05 ÷ 0,95 = 1,105, de 11,0° a 12,2°, cerca de 10%. Confere.
16. Variação da força de maré (∝ r⁻³): (1/0,95)³ − 1 = +16,6% e 1 − (1/1,05)³ = −13,6%. Confere com "uns 15% para cima e para baixo".
17. Diâmetro do planeta sobre o da lua: 24.600 ÷ 1.740 = 14,1. Confere com "14 vezes".
18. Massa do planeta em massas terrestres: 1,02 × 10²⁶ ÷ 5,97 × 10²⁴ = 17,1. Confere com "umas 17 vezes".
19. Energia de rotação: Ω = 2π ÷ (16,1 × 3.600 s) = 1,084 × 10⁻⁴ rad/s; C = 0,23 × 1,02 × 10²⁶ × (2,46 × 10⁷)² = 1,42 × 10⁴⁰ kg m²; Erot = ½ C Ω² = 8,3 × 10³¹ J. Confere com "≈ 8 × 10³¹ J".
20. A mesma energia em luz do Sol: 8 × 10³¹ J ÷ 3,83 × 10²⁶ W = 2,09 × 10⁵ s = 2,4 dias (2,5 dias com 8,3 × 10³¹ J). Confere com "uns dois dias e meio".
21. Potência média em 1 bilhão de anos: 8 × 10³¹ J ÷ 3,156 × 10¹⁶ s = 2,5 × 10¹⁵ W (2,6 × 10¹⁵ W com 8,3 × 10³¹ J). O artigo arredonda para 3 × 10¹⁵ W.
22. Razão em relação à perda de calor da Terra: 3 × 10¹⁵ ÷ (44 a 47) × 10¹² = 64 a 68; 2,5 a 2,6 × 10¹⁵ ÷ (44 a 47) × 10¹² = 54 a 60. O texto ficou com "umas 60 vezes" (item 5 da seção 2).
23. Júpiter sobre o análogo de Netuno: 3 × 10³⁴ ÷ 8 × 10³¹ = 375. Confere com "várias centenas de vezes".
24. Duração do reservatório: 10³² J ÷ 10¹⁰ W = 10²² s ÷ 3,156 × 10⁷ s/ano = 3,2 × 10¹⁴ anos, ou uns 300 trilhões. Confere.
25. Pressão no fundo do oceano: g = G Ms ÷ Rs² = 1,61 m/s², ou 0,164 da gravidade terrestre (cerca de 1/6,1). Com 30 km de água doce, p = 1.000 × 1,61 × 30.000 = 4,8 × 10⁷ Pa = 483 bar; com água salgada (1.030 kg/m³), 497 bar. Confere com "uns 480 bar" e com "algumas centenas de bar" do artigo.
26. Fossas: a 10 km na Terra, p = 1.025 × 9,81 × 10.000 = 1,0 × 10⁸ Pa = 1.006 bar. Confere com "passa de mil bar".
27. Escalas de tempo: 2 × 10⁷ ÷ 6,6 × 10⁷ = 0,30, "cerca de um terço" do tempo desde os dinossauros; 2 × 10⁹ ÷ 4,54 × 10⁹ = 0,44, "quase metade" da idade da Terra. Confere.
28. Conversões: 800 K − 273,15 = 526,85 °C ≈ 530 °C; 1 pc = 3,26 anos-luz; 273 K = 0 °C. Confere.
29. Estrelas implícitas na estimativa: 20 bilhões ÷ 0,25 = 80 bilhões de estrelas da sequência principal. É coerente com a conta de Makarov e não foi usada no texto.

## 6. Figuras

- fig01 (Figure 1, p. 3, a única figura do PDF; a listagem de imagens do PDF confirma uma só imagem embutida, na p. 3). A imagem foi comparada com a legenda original e com a legenda_pt. O desenho mostra o planeta roxo com faixas magenta e halo violeta ("NOMADIC PLANET"), a lua cinza ("TIDALLY HEATED MOON") com corte que exibe núcleo marrom com pontos alaranjados ("ROCKY CORE"), camada turquesa ("SUBSURFACE OCEAN") e casca azul-clara ("ICE CRUST"), e a linha tracejada roxa em arco ("ECCENTRIC ORBIT").
- A legenda_pt confere com a imagem e com a legenda original: planeta à esquerda, lua à direita, órbita excêntrica tracejada, corte fora de escala com núcleo rochoso, oceano subterrâneo e crosta espessa de gelo, e calor de maré que sustentaria fontes hidrotermais no fundo do oceano. A leitura dos pontos alaranjados como fontes hidrotermais é da redação e vem corretamente sinalizada com "sugerem". A legenda não cita outra figura pelo número.
- O crédito "Makarov (2026), Geosciences 16(12), 511, arXiv:2612.07878 · CC BY" traz autor, ano, veículo e licença, conforme a ficha. O texto alternativo foi corrigido (item 18 da seção 2).
- A imagem extraída é a do PDF, completa, e não o recorte do post do Astrobiology.com.
- Posição do marcador: [[FIGURA:fig01]] está logo depois do parágrafo 11, que descreve o desenho (planeta arroxeado, lua com fatia recortada, linha tracejada da órbita excêntrica), e antes do parágrafo 13, que começa por "O desenho comprime as distâncias". Está junto do parágrafo que trata da figura; não foi movido.

## 7. Rodadas finais

Auditoria final feita em 10 de dezembro de 2026, depois da revisão de texto, contra o PDF do artigo (arXiv:2612.07878v1, 11 páginas) e o texto extraído dele.

- Numeração e contagens: os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.603 palavras e 42 parágrafos no validador; a numeração das seções 2 a 6 conta também o marcador da figura como bloco). A correspondência com a numeração atual está no item 11 da seção 4. Nesta seção, os parágrafos seguem a numeração atual do validador, sem o marcador da figura.
- O que a revisão de texto mudou: reescreveu trechos de todos os parágrafos e levou a reportagem de 5.603 para 5.956 palavras. Dividiu em dois o antigo parágrafo 7 (a estimativa de 20 bilhões e a inconsistência do artigo passaram ao parágrafo 8). Acrescentou explicações curtas de termos: anã marrom, exolua, espectroscopia e fotometria, os nomes por extenso do MOA, do OGLE e da JUICE, lua retrógrada, joule e watt, momento angular, momento de inércia, fonte hidrotermal, Lost City (Cidade Perdida) e Dorsal Mesoatlântica, olivina, arqueias, piezófilos, extremófilos, material prebiótico e tempo de Hubble. Levou a citação sobre o "tempo de vida habitável" para o fim do parágrafo 27. Trocou verbos de atribuição e o grau de certeza de algumas frases.
- Conferência dessas frases: diff parágrafo por parágrafo entre a versão checada e a revisada, com cada trecho alterado que trouxesse número, unidade, nome, data, citação, relação de causa ou grau de certeza conferido no PDF. As 28 citações diretas continuam palavra por palavra iguais às da versão checada; a única expressão nova entre aspas, "amantes da pressão", é tradução do termo piezófilo, não citação. Nenhum número mudou; mudaram só palavras de arredondamento ("quase 7 × 10¹² watts", "quase 530 °C", "por volta de 3,5 bilhões de anos"), compatíveis com as contas da seção 5 (6,7 × 10¹² W; 526,85 °C). As explicações novas são contexto externo de confiança alta e não contradizem a fonte. Nove trechos tinham mudado de sentido ou perdido a marca de conta da reportagem e foram corrigidos:
  1. Parágrafo 9. Estava: "Tritão, a lua retrógrada de Netuno, é o exemplo clássico." Ficou: "[...] é o exemplo clássico de captura." Motivo: a revisão cortou o complemento, e a frase deixou de dizer de que Tritão é exemplo (p. 1).
  2. Parágrafo 12. Estava: "Tudo passa a depender do balanço de calor das marés e do equilíbrio térmico da casca de gelo." Ficou: "Aqui, a habitabilidade passa a depender [...]". Motivo: o artigo diz "Habitability is set by the tidal heat budget and the thermal balance of the ice shell" (p. 3); "tudo" generalizava demais.
  3. Parágrafo 16. Estava: "o equivalente a 64% da distância entre a Terra e a Lua." Ficou: "[...], pelas contas da reportagem." Motivo: a revisão apagou a marca; os 64% são conta da redação (seção 5, conta 1).
  4. Parágrafo 18. Estava: "equivalem a 0,09 W m⁻², em números redondos." Ficou: "[...], pelas contas da reportagem." Motivo: o artigo dá só os 44 a 47 TW (p. 5); a divisão pela superfície da Terra é da redação (seção 5, conta 9). A marca já faltava na versão checada.
  5. Parágrafo 19. Estava: "ela se apaga em uns 20 milhões de anos (2 × 10⁷)". Ficou: "o tempo característico para ela se apagar é de uns 20 milhões de anos (2 × 10⁷ anos)". Motivo: τe é um tempo característico de amortecimento, "the characteristic timescale" (p. 4), como dizia a versão checada; a frase revisada dava o prazo como fim exato e deixava sem antecedente "a escala" da frase seguinte. O parêntese ganhou a unidade.
  6. Parágrafo 23. Estava: "Para comparar, é o que o Sol irradia em uns dois dias e meio." Ficou: "Pelas contas da reportagem, é o que o Sol irradia em uns dois dias e meio." Motivo: a revisão apagou a marca, e a comparação, que não está no artigo, passava a parecer de Makarov (seção 5, conta 20).
  7. Parágrafo 25. Estava: "Faltam os parâmetros de maré do planeta, um cálculo do tempo de desaceleração [...]". Ficou: "[...] um valor para o tempo de desaceleração [...]". Motivo: o artigo dá a fórmula τspin = CΩp/N e diz que o tempo "can be comparable to or longer than the age of the Universe" (p. 5), mas não dá valor numérico; "um valor", como na versão checada, é o exato.
  8. Parágrafo 31. Estava: "'apenas algumas centenas de bar', calcula o pesquisador." Ficou: "[...], afirma o pesquisador." Motivo: o artigo afirma as "basal pressures of only a few hundred bars" sem mostrar conta (p. 7); quem fez a conta dos 480 bar foi a redação.
  9. Parágrafo 36. Estava: "Uma divisão simples mostra que 10³² joules [...]". Ficou: "Uma divisão simples, feita pela reportagem, mostra [...]". Motivo: a revisão apagou a marca; os 300 trilhões de anos são conta da redação (seção 5, conta 24).
- Postagem curta e kit: conferidos contra a reportagem e o PDF cada número, nome, data e citação de post-blog.md e de kit.json (título SEO, alternativos, linha fina, meta-descrição, chamada, manchete e parágrafos do meta-texto, hashtags e briefing): quase 7 trilhões de watts, 0,18 W/m², 246 mil km, 64%, 3,4 dias, 17 massas terrestres, 0,25 planeta por estrela "no máximo" (Mróz e colegas, 2017), 20 bilhões, 1 parsec ou 3,26 anos-luz, Proxima a 1,3 parsec, 20 milhões de anos, 8 × 10³¹ J, quase três quilômetros, 1830 e 4 de dezembro de 2026. As duas citações ("Nosso habitat não requer atmosfera alguma", p. 3; "O presente argumento trata de habitabilidade, não da existência de uma biosfera", p. 7) são fiéis, curtas e atribuídas como "escreveu Makarov no artigo", com aspas curvas. A linha da revista segue a ficha e o estágio (publicado na Geosciences, disponível no arXiv); o "Saiba mais" é o url_principal de fonte.json. A palavra-chave e três das quatro secundárias aparecem na postagem ("exoluas" não aparece; a regra pede duas). As marcas do briefing estão antes dos parágrafos 1, 12 e 16, como diz kit.json. Correções: (a) postagem, parágrafo 7: "e ninguém observou um planeta errante com lua. Makarov fez uma conta" virou "e Makarov não observou nenhum planeta errante com lua. Ele fez uma conta", porque a afirmação de que ninguém observou não está na fonte e esbarra em candidatos de microlente ainda discutidos; (b) postagem, parágrafo 13: "A saída é renová-lo por ressonância" virou "Uma saída", porque o artigo cita também um perturbador externo e, no parágrafo seguinte da própria postagem, a rotação do planeta (p. 4 e 5); (c) kit.json, meta_descricao: "luas com oceano sob o gelo aquecido só por marés" virou "luas com oceanos sob o gelo, aquecidos só por marés" (152 caracteres), porque a frase lia como se o gelo fosse o aquecido.
- Metadados: tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas, sem repetição. estimativa_palavras passou de 5.956 para 5.980 e seo.contagem_palavras de 822 para 823 (seo.contagem_paragrafos continua 18), os números do validador depois destas correções. veiculo_curto e licenca_curta presentes e publicáveis; o link de licença embutido na p. 1 do PDF aponta para a CC BY 4.0, o que confirma a versão registrada em fonte.json. Crédito da figura com autor, ano, revista, arXiv e licença; a legenda não cita figura pelo número. Nenhum caminho de máquina, endereço de e-mail ou anotação de trabalho nos arquivos da pasta, dossiê incluído.
- Alterado por último sem nova conferência por terceiros: só as correções desta auditoria, listadas acima, cada uma conferida no PDF no momento da troca. Depois delas, rodaram de novo os seis validadores e a conferência de fechamento da edição (`tools/qa/confere_edicao.py`), sem erro nem aviso para esta matéria.
- Estado final: reportagem com 5.980 palavras em 43 parágrafos e 1 figura; postagem curta com 823 palavras em 18 parágrafos no corpo (842 contando o intertítulo, a linha da revista e o "Saiba mais"). Os seis validadores (`fonte`, `figuras`, `materia`, `editorial`, `kit` e `post`) terminam em APROVADO, com 0 erro e 0 aviso.
