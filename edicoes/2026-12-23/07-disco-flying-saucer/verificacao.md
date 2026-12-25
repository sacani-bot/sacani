# VERIFICAÇÃO — matéria 07 (modelo químico do disco Flying Saucer) · edição de 23 de dezembro de 2026

Checagem feita em 24 de dezembro de 2026 contra o PDF integral de arXiv:2612.33124v1 (26 páginas, cabeçalho "Draft version December 22, 2026"), o registro do arXiv, as 14 figuras extraídas do PDF e, para o contexto atribuído, o EODS III (Dutrey et al. 2025, arXiv:2509.26033) e o resumo de Grosso et al. (2003, arXiv:astro-ph/0211570); "p. N" é a página do PDF do artigo, de 1 a 26.

## 1. Quanto foi conferido

- materia.md: cerca de 280 afirmações conferidas (números, unidades, incertezas, nomes, afiliações, instrumentos, datas, relações de causa, 14 citações diretas e 19 contas da reportagem).
- figuras.json: cerca de 90 afirmações nas 14 legendas, cada legenda comparada com a original e com a imagem.
- editorial.json e fonte.json: cerca de 30 afirmações (título, linha fina, chamada, fontes, autores, afiliações, estágio, licença, identificadores e datas).
- Saldo: 10 erros ou imprecisões corrigidos, 7 suavizações, 9 acréscimos por completude, 1 ajuste de contexto externo e 3 correções de metadados. As 14 citações diretas são traduções fiéis de frases existentes na fonte. Nenhuma das 19 contas da reportagem estava errada.
- Validadores, ao fim: materia APROVADO (5.822 palavras, 45 parágrafos, 14 figuras no texto, nenhum parágrafo acima de 160 palavras); editorial APROVADO (estimativa_palavras regravada para 5.822); figuras APROVADO (14 figuras); fonte APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. Parágrafos 16 e 17. Estava: no parágrafo da distribuição espectral de energia, "Para os autores, a boa concordância sugere uma estrutura térmica da poeira razoável." Ficou: a frase saiu do parágrafo 17 e foi para o parágrafo 16, como "Para os autores, a forte concordância com as imagens do contínuo sugere uma estrutura térmica da poeira razoável." Motivo: a fonte liga essa conclusão às imagens do contínuo (Figura 3), não à distribuição espectral (p. 12).
2. Parágrafo 20. Estava: "A 86 ua, sua densidade superficial é de 0,360 grama por centímetro quadrado". Ficou: "A tabela do artigo dá, para o raio característico de 86 ua, uma densidade superficial de referência de 0,360 grama por centímetro quadrado [...]; pela fórmula do perfil adotado, o valor efetivo nesse raio fica ainda abaixo disso." Motivo: 0,360 é o parâmetro de normalização Σc,g da Tabela 1 (p. 5); pela Equação 1 (p. 3), a densidade em r = rc é Σc multiplicado por um fator exponencial menor que 1 (0,61 com a equação como impressa).
3. Parágrafo 26. Estava: "O CO, seus isotopólogos, o HCN, o CN e o CS desenham duas asas simétricas [...]. O DCN e o N₂D⁺ ficam colados ao plano." Ficou: o formaldeído entrou na lista das asas, e "O DCN fica colado ao plano; o N₂D⁺, de sinal mais fraco, aparece junto dele e, segundo os autores, se estende até z/r de cerca de 0,2." Motivo: o H₂CO observado fica na camada dos isotopólogos do CO, perto de z/r de 0,2 (p. 13, e a Figura 6 mostra duas asas); a extensão vertical do N₂D⁺ vai do plano médio até z/r de cerca de 0,2 (p. 14).
4. Parágrafo 29. Estava: "no modelo, concentra-se junto ao plano médio frio, com pico entre 150 e 190 ua." Ficou: "No disco real, ele brilha [...] perto de z/r de 0,2, com máximo entre 150 e 190 ua, enquanto estudos de outros discos encontraram o formaldeído com pico central; no modelo, concentra-se junto ao plano médio frio." Motivo: na p. 13, "our distribution peaks around 150-190 au" vem em contraste com a distribuição de outros estudos, de pico central; na Figura 6 (observada), o máximo do o-H₂CO fica entre cerca de 150 e 190 ua, e na Figura 7 (modelo), mais para dentro. A frase da fonte é ambígua (ver pendência 4).
5. Parágrafo 3. Estava: "série Edge-On Disk Study (EODS), dedicada a discos vistos de perfil". Ficou: "série Edge-On Disk Study (EODS, algo como estudo de disco visto de perfil), que já dedicou dois trabalhos a este objeto". Motivo: a fonte não descreve a série como dedicada a vários discos; os dois trabalhos citados (Guilloteau et al. 2025 e Dutrey et al. 2025) tratam do Flying Saucer (p. 2–3).
6. Parágrafo 16. Estava: os resíduos "ficam pequenos e sem padrão marcado, com poucas manchas além de três vezes o ruído, de 0,058 e 0,026 milijansky por feixe". Ficou: "ficam em poucos por cento do brilho máximo, embora restem algumas manchas acima de três vezes o ruído ao longo do disco, na leitura da reportagem. O ruído é de 0,058 milijansky por feixe em 341 gigahertz e de 0,026 em 231 gigahertz". Motivo: a Figura 3 mostra manchas de 3σ e 5σ positivas e negativas alinhadas com o disco, o que não é "sem padrão"; a fonte não caracteriza os resíduos, e os dois ruídos correspondem a frequências diferentes (p. 8, legenda da Figura 3).
7. editorial.json, linha_fina e chamada_redes. Estava: "Preprint reproduz nove moléculas do disco em raio e altura..." e "Um modelo ajustado a dados do ALMA reproduz nove moléculas em raio e altura". Ficou: "Preprint testa um modelo contra nove linhas moleculares do disco, em raio e altura, e aponta pouco gás e uma região externa pobre em CO e rica em moléculas deuteradas" e "Um modelo ajustado a dados do ALMA, posto à prova contra nove linhas moleculares em raio e altura, sugere...". Motivo: são 9 linhas de 7 moléculas, e o modelo não reproduz o CO nem o o-H₂CO (p. 1, 9 e 12). "Rica em deutério" virou "rica em moléculas deuteradas", que é o que a fonte descreve (p. 15–16).
8. figuras.json, fig06. Estava: "O CO, seus isótopos, o HCN, o CN e o CS formam duas asas [...]; o DCN e o N2D+ ficam junto ao plano." Ficou: o formaldeído (o-H2CO) entrou nas asas, e o N2D+ "aparece junto dele e se estende até z/r de cerca de 0,2". Motivo: o mesmo do item 3 (p. 9, 13 e 14).
9. figuras.json, fig03. Estava: "os resíduos pequenos e sem estrutura indicam que o modelo reproduz bem a poeira." Ficou: "Os resíduos ficam em poucos por cento do brilho máximo, sinal de que o modelo reproduz bem a poeira, embora restem algumas manchas acima de três vezes o ruído ao longo do disco." Motivo: é o que a imagem mostra (p. 8).
10. figuras.json, fig12. Estava: "abaixo, o CO congela nos grãos". Ficou: "abaixo, até perto de 190 ua, o CO congela nos grãos". Motivo: na Figura B.1 (p. 24), a região sem CO junto ao plano médio termina perto de 185–190 ua; além disso, o CO do modelo chega até o plano.

### Suavização

1. Parágrafo 6. Estava: "Cada linha de visada atravessa o disco inteiro". Ficou: "atravessa uma longa extensão do disco". Motivo: a fonte fala em "a broad range of disk radii" (p. 2); só as linhas de visada centrais cruzam todos os raios.
2. Parágrafo 18. Estava: "E por isso, segundo os autores, a opacidade milimétrica adotada é a maior fonte de incerteza na massa de poeira." Ficou: "Na avaliação do grupo, a opacidade milimétrica adotada é também a maior fonte de incerteza na massa de poeira." Motivo: o nexo causal era da reportagem (p. 18). A troca também evita repetir "segundo os autores" em parágrafos seguidos.
3. Parágrafo 24. Estava: "Funcionou tornar mais íngreme a queda da temperatura". Ficou: "O que melhorou bastante a concordância foi tornar mais íngreme a queda". Motivo: a fonte diz "substantially improves the agreement" (p. 7).
4. Parágrafo 28. Estava: os resíduos "concentram os maiores desvios no CO e no H₂CO." Ficou: "mostram, segundo os autores, as principais discrepâncias de forma no CO e no H₂CO." Motivo: a fonte fala em "principal morphological discrepancies" (p. 12 e 19); em intensidade, o CN e o HCN também têm resíduos fortes (Figura 8).
5. Parágrafo 37. Estava: "o CO é o principal portador gasoso dos dois elementos." Ficou: "um dos principais portadores gasosos". Motivo: a fonte diz "a major gas-phase carrier" (p. 15).
6. Parágrafo 38. Estava: "O realce do N₂D⁺ exige forte depleção de CO [...], e o modelo só o reproduz com C/O de 3,0." Ficou: "indica forte depleção de CO [...], e o modelo o reproduz adotando C/O de 3,0 além de 200 ua." Motivo: a fonte diz "implies" e "We reproduce this in our model by adopting an elevated C/O ratio of 3.0 beyond 200 au", sem exclusividade (p. 15).
7. figuras.json, fig08. Estava: "Os maiores desvios estão no CO". Ficou: "Segundo os autores, as principais discrepâncias estão no CO". Motivo: o mesmo do item 4 (p. 12 e 19).

### Completude

1. Parágrafo 10: acrescentado "em cooperação com o Chile" na parceria do ALMA (agradecimentos, p. 20).
2. Parágrafo 14: acrescentadas as densidades efetivas dos grãos, 2,62 e 2,32 g/cm³, e "opacidades restringidas" no lugar de "opacidade adotada" pela equipe de Guilloteau (p. 4).
3. Parágrafo 17: acrescentado que os comprimentos de onda curtos também não alteram "as abundâncias do gás no disco externo" (p. 12).
4. Parágrafo 22: acrescentadas as inclinações das respostas, 0,54 e 0,51, e os valores absolutos arredondados das incertezas, 10% (1,2 × 10⁻⁵ M☉) e 28% (5,1 × 10⁻⁴ M☉) (p. 25–26).
5. Parágrafo 23: acrescentado que o Flying Saucer fica no extremo inferior da faixa do AGE-PRO (p. 18).
6. Parágrafo 25: acrescentados o índice de abertura de 0,3 da escala de altura térmica e a alternativa admitida pelos autores, um plano médio que esquente rumo à estrela (p. 7).
7. Parágrafo 37: acrescentado que estudos anteriores mostraram C/O de até cerca de 2 sob ultravioleta forte e com poucos grãos pequenos, condições presentes no modelo (p. 15).
8. figuras.json, fig09: acrescentado que, abaixo de 40 ua e além de 260 ua, os dados não restringem a razão; "além da borda" virou "a partir da borda" (p. 12 e gráfico).
9. figuras.json, fig03: acrescentados os valores do ruído por frequência (p. 8).

### Contexto externo acrescentado

1. Parágrafo 35. Estava: "no Sol, fica perto de 0,55." Ficou: "no Sol, fica em torno de 0,55 a 0,6." Motivo: as compilações de abundância solar mais usadas dão de cerca de 0,55 (Asplund et al. 2009) a 0,59 (revisão de 2021). Não está na fonte.

### Metadados

1. editorial.json: linha_fina e chamada_redes corrigidas (ver Erros, item 7).
2. editorial.json: estimativa_palavras de 5.598 para 5.822, o número do validador.
3. editorial.json: em "fontes", acrescentado o registro de Grosso et al. (2003, ApJ 586, 296; arXiv:astro-ph/0211570), usado para confirmar o contexto da primeira imagem do disco. fonte.json conferido sem alteração: autores, afiliações, DOI, arXiv, licença CC BY 4.0 e estágio batem com o PDF e com o registro do arXiv (Comments: "Revised and resubmitted to The Astrophysical Journal").

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado ou conferido em documento primário):
- Distância de cerca de 120 parsecs, inclinação de 87,0 ± 0,1 grau, velocidade de 2,32 ± 0,01 km/s a 100 ua e temperatura de cerca de 7 K dos grãos medida por Guilloteau et al. (2016): lidas no PDF do EODS III (seção 2.1 e Tabela B.1) e atribuídas no texto.
- Primeira imagem do disco no infravermelho próximo por Grosso e colegas (2003), com uma faixa escura de poeira entre duas nebulosas de reflexão: EODS III, seção 2.1, e resumo de arXiv:astro-ph/0211570 (publicado em ApJ 586, março de 2003).
- ALMA: 66 antenas, cerca de 5.000 m no planalto de Chajnantor, inaugurado em 2013; Bandas 6 e 7 em torno de 1,3 e 0,87 mm. A lista de parceiros está na própria fonte (p. 20).
- Temperatura do Sol, cerca de 5.800 K (5.772 K); unidade astronômica; órbita de Netuno a cerca de 30 ua; idade da Terra, cerca de 4,6 bilhões de anos.
- Definições de estrela T Tauri, disco de Classe II, disco protoplanetário, isotopólogo, temperatura de brilho, jansky, efeito Doppler, teoria de Mie, filtragem interferométrica, fotoevaporação, deriva radial (vento contrário sobre os grãos) e razão C/O como pista da formação de planetas.
- Rho Ophiuchi como uma das regiões de formação estelar mais próximas; L1688 como o núcleo mais denso.

Confiança média (confirmado só por resumo de busca, ou aproximação):
- Origem do apelido na aparência do disco nas imagens do infravermelho próximo ("ao que tudo indica", no texto): o resumo de busca do comunicado ESO eso0214 (2002) diz que a equipe deu o apelido ao ver a forma do disco. A página não foi aberta.
- HH 30 fotografado pelo Hubble nos anos 1990: Burrows et al. (1996, ApJ 473, 437), com imagens WFPC2, segundo o resumo de busca e o registro do ADS listado.
- Razão D/H no meio interestelar local de cerca de 1,5 a 2 por 100 mil: valor de literatura; há medidas de até cerca de 2,3 × 10⁻⁵.
- C/O solar de 0,55 a 0,6 (ver seção 2, contexto externo).
- "Ganhou química com o ALMA": inferência da reportagem a partir da cronologia citada na fonte (Guilloteau et al. 2016 e Dutrey et al. 2017, ambos com dados do ALMA).

## 4. Pendências para o editor humano

1. Estágio de publicação: preprint (v1 do arXiv, enviado em 20 de dezembro de 2026), revisado e reenviado à The Astrophysical Journal e ainda não aceito. Pode mudar; se for aceito, números e frases podem mudar na versão final. A versão conferida é a v1.
2. Valores lidos em gráficos (escritos como leitura da reportagem no texto, ou só nas legendas): pontos da distribuição espectral, de cerca de 25 mJy perto de 211 GHz a cerca de 57 mJy perto de 340 GHz (Figura 4); opacidades a 1 mm, cerca de 3,5 e 0,17 cm²/g (Figura 5); degraus do perfil de C/O, com o 3,0 já em 190 ua, enquanto o texto diz "beyond 200 au" (Figura 9); resíduos do contínuo de poucos por cento, com manchas acima de 3σ (Figura 3); máximo do o-H₂CO observado entre 150 e 190 ua (Figura 6); faixas da Figura 10 citadas na legenda (de 0,3 a 0,55, perto de 0,8, abaixo de 0,004 entre 200 e 230 ua); o CO do modelo chegando ao plano médio além de cerca de 190 ua (Figura B.1); descrição das curvas da Figura C.1.
3. Inconsistências da fonte, registradas sem resolver em silêncio: massa da estrela, 0,60 M☉ (p. 2) contra 0,58 M☉ (p. 4), e o texto diz "em torno de 0,6"; "CS (J = 3–2)" na p. 18 contra CS 7–6 nas figuras, dito no texto; legenda da Figura C.1 contraditória com o Apêndice C.2 e com as curvas, e o texto e a legenda seguem o Apêndice e o gráfico; o artigo chama de "EODS I" um trabalho intitulado "EODS II" no arXiv, e o texto não numera; inclinação de cerca de 88 graus (artigo) contra 87,0 graus (EODS III), as duas citadas; vias mornas do DCN "previstas" (p. 7) e de contribuição "desprezível" (p. 14), dito no texto; resumo "does not reflect" contra texto "need not represent", e a matéria usa a forma prudente; a legenda da Figura 9 diz C/O "super-solar throughout", mas o perfil usa 0,5 dentro de 10 ua; a legenda da Figura 6 põe o feixe no canto inferior direito, e a imagem o mostra no esquerdo; a Figura 2 rotula densidades volumétricas com "g cm⁻²"; a faixa da distribuição espectral aparece como 230–345 e 230–350 GHz, mas há ponto perto de 211 GHz no gráfico.
4. Frase ambígua da fonte sobre o formaldeído (p. 13): "our distribution peaks around 150-190 au". A redação atribuiu o máximo ao disco observado, com base na Figura 6. Se os autores se referiam ao modelo, a frase do parágrafo 29 (parágrafo 32 da versão final) precisa voltar a ser ajustada.
5. Conta da checagem com a Tabela 1 e as Equações 1 e 2 (não usada no texto): integrando a Equação 1 sem o fator ½ da exponencial, saem 1,81 × 10⁻³ M☉ de gás e 3,0 × 10⁻⁷ M☉ de grãos pequenos, o que bate com 1,82 × 10⁻³ M☉ e com 0,25% de 1,21 × 10⁻⁴ M☉. Com o fator ½, como está impresso, o gás daria 3,1 × 10⁻³ M☉. Para os grãos grandes, a Equação 2 dá cerca de 9,8 × 10⁻⁵ M☉, contra cerca de 1,21 × 10⁻⁴ M☉ esperados. Possível erro tipográfico ou parâmetro não declarado; vale uma consulta aos autores se o número for usado no futuro.
6. Distância: o artigo não a dá. Os 120 pc vêm do EODS III. Dependem deles a resolução de 22 a 60 ua, os cerca de 390 anos-luz e os "quase quatro séculos" do fecho. Grosso et al. (2003) usaram 140 pc, e a matéria de 10 de dezembro deu cerca de 140 pc para o complexo de Rho Ophiuchi.
7. Licença e direitos das figuras: a versão do arXiv está sob CC BY 4.0 (conferido no registro); as 14 figuras foram recortadas do PDF, com o crédito da ficha. A imagem do post do Astrobiology.com não foi usada.
8. Inferências da redação a conferir no tom: a estrela "se esconde atrás do próprio disco"; "a resolução em velocidade [...] permite a tomografia"; "o gelo teria viajado de carona"; "a matéria-prima disponível para planetas difere de um lado e de outro" da borda (escrita no condicional); as analogias (pista de atletismo, globo de neve, prédio de três andares, camisas vermelhas, ciclista, bola no vale).
9. Endereços que não foram abertos: o comunicado ESO eso0214 (eso.org fora da lista de hosts liberados; só o resumo de busca foi lido); www.aanda.org não foi tentado de novo (antirrobô, segundo a apuração). arxiv.org abriu normalmente.
10. A pista de que Ma et al. (2026) seria arXiv:2610.17136 continua não conferida; a matéria só cita "Ma e colegas, de 2026", como a fonte.
11. Data da primeira imagem do disco: o trabalho de Grosso e colegas foi depositado no arXiv em 26 de novembro de 2002 (astro-ph/0211570) e publicado na ApJ em 2003; o comunicado do ESO sobre o disco (eso0214) também é de 2002, segundo o resumo de busca. A matéria e a postagem falam agora do "trabalho publicado em 2003", sem dizer que a imagem saiu em 2003. Se o editor quiser datar a imagem, a data mais antiga conferida é a do preprint, novembro de 2002.
12. Acréscimos da revisão de texto e da postagem que dão o tom da redação, não da fonte: a comparação com Mercúrio e Netuno (parágrafo 6), "como um bolo visto de lado" (postagem) e "seja qual for a cor da camisa" (parágrafo 46), que completa a analogia das camisas vermelhas.

## 5. Contas refeitas

- 120 pc × 3,2616 anos-luz/pc = 391 anos-luz, "uns 390 anos-luz"; a luz partiu há cerca de 390 anos, "quase quatro séculos". Confere.
- Resolução: a 120 pc, 1″ corresponde a 120 ua; 0,18″ × 120 = 21,6 ua e 0,5″ × 120 = 60 ua, "22 a 60 ua". Confere.
- Velocidade kepleriana a 100 ua: 29,78 km/s × √(0,58/100) = 2,27 km/s (com 0,60 M☉, 2,31 km/s), "2,3 km/s", perto dos 2,32 km/s do EODS III. Confere.
- e^(−0,3) = 0,741, "uns três quartos da radiação". Confere.
- 299,79/231 = 1,298 mm e 299,79/341 = 0,879 mm, "1,3 e 0,88 milímetro". Confere.
- Poeira: 1,21 × 10⁻⁴ × 332.946 = 40,3 massas terrestres, "umas 40". Confere.
- Grãos pequenos: 0,0025 × 1,21 × 10⁻⁴ = 3,03 × 10⁻⁷ M☉ × 332.946 = 0,10 massa terrestre, "um décimo". Confere.
- Gás: 1,82 × 10⁻³ × 1.047,6 = 1,91 massa de Júpiter; × 332.946 = 606 massas terrestres, "cerca de 1,9" e "umas 600". Confere.
- Razão gás-poeira: 1,82 × 10⁻³ / 1,21 × 10⁻⁴ = 15,0. Confere.
- Com razão 100: 1,21 × 10⁻² M☉ × 1.047,6 = 12,7 massas de Júpiter, "perto de 13". Confere.
- Incertezas: 5,05/0,54 = 9,35% (a fonte dá 9,4%); 14,4/0,51 = 28,2% (a fonte dá 28,3%); √(0,283² + 0,094²) = 0,298, "menos de 30%". Confere.
- Opacidades lidas: 3,5/0,17 = 20,6, "perto de vinte vezes". Confere.
- 190 ua / 30,07 ua = 6,3, "mais de seis vezes a órbita de Netuno". Confere.
- arctan(0,1) = 5,71° e arctan(0,2) = 11,31°, "cerca de 5,7 e 11,3 graus". Confere.
- Coluna de ar: 101.325 Pa / 9,80665 m/s² = 10.332 kg/m² = 1.033 g/cm²; 1.033/0,360 = 2.870, "quase 2.900 vezes". Confere; o número de comparação agora vem descrito como valor de referência da tabela.
- Queda de temperatura com expoente 0,8: 2^(−0,8) = 0,574, "cerca de 57% a cada vez que a distância dobra". Confere.
- Enriquecimento de deutério: 0,3/(2 × 10⁻⁵) = 15.000 e 0,8/(1,5 × 10⁻⁵) = 53.000, "dezenas de milhares de vezes". Confere.
- DCN/HCN, EODS III contra este estudo: 0,122/0,012 = 10,2 e 0,096/0,004 = 24, "de dez a mais de vinte vezes". Confere.
- Abundância de CO na camada molecular: 10⁻⁴ por hidrogênio = 1 molécula a cada 10 mil átomos. Confere.

## 6. Figuras

Cada imagem foi aberta e comparada com a legenda original e com a legenda em português. Todas trazem o crédito da ficha, com autores, ano, estágio (preprint revisado e reenviado à The Astrophysical Journal), arXiv e CC BY 4.0. Nenhuma legenda cita outra figura pelo número do artigo.

- fig01 (Figure 1, fluxograma): legenda fiel às três faixas e ao laço de retorno. Marcador logo depois do parágrafo que descreve a cadeia DRive–RADMC-3D–PEGASIS. Adequado.
- fig02 (Figure 2, estrutura física): seis painéis descritos corretamente; o contorno de 20 K aparece nos dois painéis de temperatura. Marcador depois do parágrafo do mapa da estrutura física. Adequado.
- fig03 (Figure 3, contínuo): legenda corrigida (resíduos) e completada (ruído por frequência). Marcador depois do parágrafo das imagens do contínuo e dos resíduos. Adequado.
- fig04 (Figure 4, distribuição espectral): cinco pontos, entre cerca de 211 e 340 GHz, dentro das barras. Marcador depois do parágrafo da distribuição espectral. Adequado.
- fig05 (Figure 5, opacidades): legenda fiel; razão de dezenas de vezes na faixa milimétrica (cerca de 20 a 1 mm, cerca de 75 a 3 mm, pela leitura). Marcador depois do parágrafo das opacidades. Adequado.
- fig06 (Figure 6, tomografias observadas): legenda corrigida (formaldeído nas asas, extensão do N2D+). Marcador depois do parágrafo da comparação observada. Adequado.
- fig07 (Figure 7, tomografias do modelo): legenda fiel (N2D+ do modelo em duas asas perto de z/r 0,15 e máximo perto de 200–220 ua; DCN no plano; H2CO junto ao plano). Marcador depois do parágrafo do modelo. Adequado.
- fig08 (Figure 8, resíduos): legenda suavizada (atribuição aos autores). Marcador depois do parágrafo dos resíduos. Adequado.
- fig09 (Figure 9, perfil de C/O): degraus conferidos (0,5; 1,5; 2,0; 1,5; 1,0; 3,0); legenda completada. Marcador depois do parágrafo do perfil de C/O. Adequado.
- fig10 (Figure 10, fracionamento): valores da legenda conferidos no gráfico. Marcador depois do parágrafo do fracionamento. Adequado.
- fig11 (Figure A.1, temperatura do gás): legenda fiel (atmosfera mais quente perto da estrela, queda mais rápida, camada morna mais baixa no disco interno). Marcador depois do parágrafo da temperatura e das moléculas deuteradas. Adequado.
- fig12 (Figure B.1, abundância de CO): legenda corrigida (congelamento só até perto de 190 ua). Marcador depois do parágrafo do "prédio de três andares". Adequado.
- fig13 (Figure C.1, teste de sensibilidade): a legenda segue o Apêndice C.2 e as curvas, e não a legenda original contraditória; descrições conferidas (CO cai a 0,5–0,6 e volta com o dobro de gás; N2H+, N2D+, HCN e DCN sobem na maior parte do disco; H2CO cai; CN muda com o raio). Marcador depois do parágrafo da degenerescência. Adequado.
- fig14 (Figure D.1, sensibilidade dos fluxos): S = 0,54 e 0,51; 9,4% e 28,3%. Marcador depois do parágrafo das incertezas de massa. Adequado.

## 7. Rodadas finais

Auditoria de fechamento feita em 24 de dezembro de 2026, depois da revisão de texto, da postagem curta e do kit, de novo contra o PDF de arXiv:2612.33124v1.

### Numeração das seções anteriores

Os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.822 palavras, 45 parágrafos). A revisão de texto levou a reportagem a 49 parágrafos e trocou dois de lugar. Correspondência (versão conferida → versão final): 1→1; 2→3; 3→2; 4 a 9 sem mudança; 10→10 e 11; 11→11 e 12; 12→13; 13→14; 14→15; 15→16; 16→17 e 18; 17→19; 18→20; 19→21; 20→22; 21→23; 22→24; 23→25 e 26; 24→27; 25→28; 26→29; 27→30; 28→31; 29→32; 30→33; 31→34; 32→35; 33→36; 34→37; 35→38; 36→39; 37→40; 38→41; 39→42; 40→43; 41→44; 42→45; 43→46; 44→47 e 48; 45→49. Nesta seção, os números são os da versão final.

### O que a revisão de texto mudou

- Reportagem: de 5.822 para 6.482 palavras e de 45 para 49 parágrafos, com 55 trechos alterados na comparação frase a frase. A maior parte foi de estilo: frases longas partidas, sinônimos, troca de "escrevem os autores" por outras atribuições e parágrafos longos divididos (os antigos 10 e 11 viraram três parágrafos; os antigos 16, 23 e 44, dois cada um). O parágrafo "A equipe não fez observações novas" passou para antes do parágrafo dos autores.
- Explicações novas (contexto geral, conferido): opacidade, profundidade óptica, contínuo, ruído, densidade superficial, escala de altura, z/r, densidade de coluna, D/H, voláteis, degenerescência, extinção, acreção, corpo negro; a faixa milimétrica do ALMA; a ua em quilômetros (quase 150 milhões); o zero absoluto (–273,15 °C); 2MASS como levantamento infravermelho; HC₃N como cianoacetileno; Mercúrio mais rápido que Netuno; o total de reações (38.177 + 19.911 = 58.088, "mais de 58 mil").
- Dados que ganharam precisão: no parágrafo 37, os valores de AS 209 passaram a dizer a que razão pertencem (0,3 a 0,5 para N₂D⁺/N₂H⁺ e 0,03 a 0,05 para DCN/HCN); conferido na Tabela 2 (p. 16). No parágrafo 48, a frase do "próximo passo" passou a seguir a conclusão do artigo (p. 20), e confere.
- figuras.json: só redação, sem mudança de sentido, em fig01, fig02, fig03, fig04, fig05, fig06 ("isótopos" virou "isotopólogos"), fig07, fig09, fig12 e fig13 ("coluna" virou "densidade de coluna"). editorial.json: cartola ("ASTROQUÍMICA · DISCOS PROTOPLANETÁRIOS"), linha fina e chamada para redes reescritas; conferidas, sem promessa além da fonte.

### Conferência das frases reescritas contra a fonte

Todos os trechos alterados com número, unidade, nome, data, citação, relação de causa ou grau de certeza foram relidos contra o PDF. As citações diretas continuam fiéis (a da geometria de perfil, p. 2; a de primazia e a do banco de provas, p. 3; a da exploração "computacionalmente proibitiva", p. 6; a da solução "não única" e a do perfil de C/O, p. 12; a dos indicadores de D/H, p. 15; a do C¹⁸O "várias vezes" acima, p. 7; as da borda da poeira, p. 16 e 19; a do CN, p. 17; as da razão gás-poeira, da degenerescência e das observações futuras, p. 18). Números conferidos sem mudança: resolução em velocidade de 0,04 a 0,2 km/s (p. 3), 0,58 e 0,60 massa solar, 87,0 e cerca de 88 graus, 5,09 e 14,14 ua, 0,360 g/cm², 1,21 × 10⁻⁴ e 1,82 × 10⁻³ massa solar, 5,05% e 14,4%, 0,54 e 0,51, 9,4% e 28,3%, 27 e 9 kelvins, expoente 0,8, índice 0,3, 80 e 220 ua, os degraus de C/O e as razões de deutério. Cinco frases tinham mudado de sentido e foram corrigidas:

1. Parágrafo 23. Estava: "contra o valor "canônico" de 100 medido no espaço entre as estrelas". Ficou: "contra o valor "canônico" de 100 adotado para o meio interestelar, o gás e a poeira entre as estrelas". Motivo: a fonte fala em "canonical ISM value" (p. 7); "medido" dava ao 100 um grau de certeza que o texto não dá.
2. Parágrafo 26. Estava: "Continua incerto o papel de outros processos, como a acreção [...] e os ventos que sopram do próprio disco." Ficou: "Continua incerto, ressalva o grupo, quanto da perda se deve à acreção, o fluxo de gás que o disco vai entregando à estrela, e quanto se deve aos ventos." Motivo: a fonte diz "the relative contributions of stellar accretion and winds remain uncertain" (p. 18). A fotoevaporação já é um vento, de modo que "outros processos" contradizia a frase anterior, e a fonte não diz de onde sopram os ventos.
3. Parágrafo 28. Estava: "o índice de abertura da escala de altura térmica, que regula o alargamento dessa camada com a distância". Ficou: "que regula quanto essa camada sobe com a distância". Motivo: o índice é o expoente da lei de potência da escala de altura térmica (Equações 4 e 7, p. 4 e 5); baixá-lo "lowers the height of the warm layer" (p. 7). "Alargamento" sugeria espessura.
4. Parágrafo 31. Estava: "O ¹³CO e o C¹⁸O, menos afetados, são bem reproduzidos de modo geral." Ficou: "são reproduzidos em linhas gerais". Motivo: a fonte diz "broadly reproduced" (p. 13); "bem" reforçava a concordância.
5. Parágrafo 36. Estava: "densidades de coluna previstas, o número de moléculas contido numa coluna vertical do disco". Ficou: "o número de moléculas por centímetro quadrado ao longo da vertical". Motivo: densidade de coluna é por unidade de área; a primeira forma de corrigir passou de 165 palavras no parágrafo 28 e foi encurtada.

### Auditoria da postagem curta e do kit

Conferidos contra a matéria e a fonte cada número, nome, data e citação de post-blog.md e de kit.json (título SEO, dois alternativos, linha fina, meta-descrição, chamada, manchete, os três parágrafos do meta-texto, hashtags e as três cenas do briefing). Estágio de publicação certo nos dois (preprint revisado e reenviado à The Astrophysical Journal, não aceito); modelo apresentado como modelo, e o perfil de C/O como parâmetro; aspas curvas; nenhuma sigla sem explicação na primeira vez; "Saiba mais" igual ao DOI do arXiv de fonte.json; palavra-chave e as quatro secundárias presentes; posições do briefing certas (antes dos parágrafos 1, 9 e 13); tags_blog e tags_maiusculas idênticas, 30 itens em maiúsculas. Correções:

1. post-blog.md, parágrafo 3. Estava: "Sua primeira imagem saiu em 2003, num trabalho de Grosso e colegas." Ficou: "Grosso e colegas descreveram a primeira imagem do disco num trabalho publicado em 2003." Motivo: o trabalho foi ao arXiv em 26 de novembro de 2002 e saiu na ApJ em 2003; a imagem não "saiu" em 2003 (ver pendência 11).
2. post-blog.md, fecho. Estava: "[...] em outros discos vistos de perfil, para saber se outras bordas de poeira também desenham fronteiras químicas nos berçários de planetas." Ficou: "[...] para entender como a poeira molda o gás e o gelo à disposição dos futuros planetas." Motivo: a finalidade posta na boca da equipe não está na fonte; as observações com várias linhas servem para quebrar a degenerescência entre massa de gás e depleção (p. 18), e a amostra maior, para investigar como a evolução da poeira e a estrutura do disco moldam "the gas and ice reservoirs available for planet formation" (p. 20).
3. kit.json: seo.contagem_palavras de 814 para 817 (contagem_paragrafos segue 17). editorial.json: estimativa_palavras de 6.482 para 6.489. São os números do validador depois das correções.

Conferidos sem alteração: fonte.json (veiculo_curto "arXiv · preprint reenviado à ApJ" e licenca_curta "CC BY 4.0 (Creative Commons Atribuição 4.0)", publicáveis); os 14 créditos das figuras, com autores, ano, estágio, arXiv e licença; nenhuma legenda cita figura pelo número do artigo; nenhum caminho de máquina nem anotação de trabalho nos arquivos da matéria, inclusive nos metadados dos PNG.

### O que foi alterado por último

As cinco correções da reportagem, as duas da postagem e as contagens desta rodada foram conferidas contra o PDF no momento da troca, mas não passaram por outra leitura independente. Os parágrafos 3 e 8 da reportagem têm 162 e 161 palavras, acima das 160 da seção 1 e abaixo do limite de aviso do validador (165).

Estado final: reportagem com 6.489 palavras, 49 parágrafos e 14 figuras; postagem curta com 817 palavras em 17 parágrafos no corpo e 849 contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, sem erro e sem aviso.

Revisão final da edição: (1) post-blog.md, parágrafo 10: "1,2 × 10⁻⁴ massa solar de poeira, umas 40 Terras, e 1,8 × 10⁻³ massa solar de gás, perto de 1,9 Júpiter. A razão gás-poeira fica perto de 15" → "1,2 × 10⁻⁴ massa solar de poeira e 1,8 × 10⁻³ de gás, umas 40 Terras e 1,9 Júpiter, pelas contas da reportagem. A razão gás-poeira beira 15"; as equivalências são contas da redação (seção 5) e o artigo só dá massas solares (p. 6, 7 e 18); "tenha evaporado" ficou, para manter o tom de hipótese ("One possible mechanism", p. 18). (2) post-blog.md, parágrafo 12: "gás frio e sem monóxido de carbono" → "gás frio pobre em monóxido de carbono"; a fonte diz "CO-depleted" (resumo, p. 1; p. 14; conclusão 2, p. 19). (3) post-blog.md, parágrafo 5: "Os sete autores são liderados por Parashmoni Kashyap e Liton Majumdar [...] chegou ao arXiv em 20 de dezembro" → "Parashmoni Kashyap e Liton Majumdar [...] lideram os sete autores [...] chegou ao arXiv, repositório aberto, em 20 de dezembro"; termo explicado na primeira vez (prompt 03; formatos.md §10), fatos sem mudança (p. 1; registro do arXiv). (4) post-blog.md, parágrafo 6: "mapeia em distância à estrela e em altura a emissão de sete moléculas, em nove linhas espectrais" → "mapeia em distância à estrela e altura sete moléculas, em nove linhas espectrais, frequências em que brilham"; termo técnico explicado ("molecular-line tomography of 9 tracers", p. 1; nove linhas de sete moléculas nas tomografias, p. 9 a 11). (5) kit.json, cena 1 do briefing: "visto exatamente de perfil" → "visto quase exatamente de perfil"; inclinação de cerca de 88 graus (p. 2) e de 87,0 graus no EODS III (seção 2.1 e Tabela B.1). (6) kit.json, cena 3: "só um gás tênue continua para fora" → "só gás tênue e poeira fina continuam para fora"; gás e grãos pequenos vão até 300 ua e os grandes ficam dentro de 190 ua (p. 3; Tabela 1, p. 5). (7) figuras.json, legenda de fig06: "o N2D+, de sinal mais fraco, ocupa a mesma região" do DCN → "O DCN fica colado ao plano, com pico perto de 100 ua; o N₂D⁺, de sinal mais fraco, tem o pico principal mais longe, perto de 200 ua, e se estende do plano até z/r de cerca de 0,2"; as duas espécies "probe distinct regions", com os picos observados perto de 100 e de 200 ua (seção 4.1, p. 7; seção 5.2, p. 14). (8) figuras.json, legenda_pt de fig06, fig07, fig08, fig10, fig12, fig13 e fig14: fórmulas em ASCII (o-H2CO, N2D+, H2CO, N2H+, 13CO) → Unicode (o-H₂CO, N₂D⁺, H₂CO, N₂H⁺, ¹³CO), como na reportagem e na postagem, para a página sair com subscrito e sobrescrito; legenda_original, alt e créditos sem mudança. (9) kit.json: seo.contagem_palavras de 817 para 816 (contagem_paragrafos segue 17); editorial.json sem mudança (reportagem intacta). As duas propostas para o parágrafo 10 da postagem (lentes kit-07 e prompts-b) foram conciliadas numa troca só; nenhum achado confirmado ficou de fora.

Estado final: reportagem com 6.489 palavras, 49 parágrafos e 14 figuras; postagem curta com 816 palavras em 17 parágrafos no corpo e 848 contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, sem erro e sem aviso.

Revisão final da edição: na coordenação, em 25 de dezembro de 2026, a reportagem passou a dizer "A primeira domina no gás frio e pobre em CO" no lugar de "no gás frio e sem CO", como a fonte ("cold, CO-depleted gas", p. 14) e como a postagem; estimativa_palavras regravada em editorial.json (6.489 → 6.490).

Estado final: reportagem com 6.490 palavras, 49 parágrafos e 14 figuras; postagem curta com 816 palavras em 17 parágrafos no corpo e 848 contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, sem erro e sem aviso.
