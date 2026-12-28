# Dossiê — abrigo lunar em pirâmide, de blocos que se travam sem argamassa

Fonte principal: Schnelle, Schröder, Niemeyer e Estrin (2026), arXiv:2610.01770v1 [cs.CE], 13 páginas, enviado em 1º de outubro de 2026. PREPRINT, sem indicação de aceite nem de submissão a revista no registro do arXiv. Páginas citadas: as do PDF.
Pauta e apoio: post de Andy Tomaswick no Universe Today, 19 de dezembro de 2026.

## 1. Fato central

Pesquisadores da RWTH Aachen (Alemanha) e da Universidade Monash (Austrália) propuseram, em preprint enviado ao arXiv em 1º de outubro de 2026, um abrigo lunar em forma de pirâmide, feito de 361 blocos de solo lunar sinterizado que se travam pela própria forma, sem argamassa nem conectores; em simulação de computador, a estrutura pressurizada se manteve de pé mesmo sem um dos blocos. Importa porque o material pesado sairia do próprio chão da Lua, e não de um foguete.

Natureza do trabalho: projeto geométrico mais simulação numérica (elementos finitos). Os autores o chamam de "framing study". Nenhum bloco foi fabricado, montado ou ensaiado neste trabalho.

## 2. Inventário de dados

### Introdução (p. 1-2)
- Contexto citado: Apollo 11, 1969; programa Artemis (NASA), Moon Village (ESA), Estação Internacional de Pesquisa Lunar (China e Rússia); SpaceX e Blue Origin (p. 1).
- Levar material de construção da Terra é "prohibitively expensive and logistically impractical" (p. 1).
- Regolito: pó fino que pode ser sinterizado em blocos; o resultado é comparável a uma cerâmica porosa, com variação maior conforme o solo local (p. 1).
- Regolito simulado e sinterizado já resistiu, em laboratório, às condições ambientais da superfície lunar (ref. 7, Ginés-Palomares et al., 2023) (p. 1).
- Energia para sinterizar: luz solar (p. 1). O artigo NÃO fala em micro-ondas no texto (só nos títulos das refs. 42 e 46); micro-ondas estão no post.
- Construção modular: permite expansão, montagem por robôs, reaproveitamento e atenua a fragilidade do material. Convém ter poucos tipos de bloco e tamanho manejável (p. 1).
- Por que não argamassa ou cola: a pressão atmosférica muito baixa dificulta a cura; falta água; junta colada não pode ser testada sem destruí-la. Conectores concentram tensões (p. 2).
- Travamento topológico: conceito proposto nas refs. 15 e 16 (Dyskin, Estrin, Kanel-Belov e Pasternak, 2001; Sahouryeh, Dyskin e Germanovich, 2002, conforme a lista). Yuri Estrin, coautor deste trabalho, é coautor do artigo de 2001 (p. 2, 12).
- Uso fora da Terra proposto primeiro na ref. 24 (Dyskin, Estrin, Pasternak, Khor e Kanel-Belov, 2005, Acta Astronautica) (p. 2, 12).
- A maioria das soluções publicadas é plana; habitação precisa de volume (p. 2).
- Alternativa diferente: domos do grupo de Chiara Daraio, no Caltech, com estruturas inspiradas em kirigami (ref. 27, Niloy et al., 2025) (p. 2).

### Projeto geral (seção 2.1, p. 2-3)
- Duas cargas principais: pressão interna (perpendicular às paredes) e gravidade (para baixo). O ideal é que se compensem (p. 2).
- Parede vertical é desfavorável: a pressão sobre ela não tem componente para cima, e o peso não compensa nada (p. 3).
- Domo ou hemisfério suporta bem a pressão, mas revesti-lo com peças iguais fixa o número de peças e o tamanho; não dá para ampliar com os mesmos blocos (p. 3).
- Candidatas com faces de triângulos equiláteros: base triangular (alta demais), quadrada (escolhida) e pentagonal (muita área baixa, sem uso) (p. 3).
- Base escolhida: lado de aproximadamente 7,5 m (p. 3).
- Ampliação ou redução acrescentando ou retirando blocos iguais (p. 3).
- Membrana estanque por dentro para segurar o ar (p. 3).

### O bloco (seção 2.2, p. 3-4)
- Dimensão máxima de 1 m em qualquer direção, por manuseio; pode ser reduzida se o equipamento exigir (p. 3-4).
- Construção: triângulo equilátero; cada lado dividido em quatro partes iguais; os dois pontos externos deslocados 120 mm, um para dentro e outro para fora (p. 4).
- Três planos paralelos separados por 200 mm; espessura total de 400 mm (p. 4).
- Simetria cristalográfica p6 (p. 3-4).
- Nome: double-Starfish, derivado do bloco Starfish da ref. 33 (Schnelle et al., 2026, Procedia CIRP) (p. 4).
- O travamento desta versão é SUPOSTO, com base em casos conhecidos do método e em ensaios da ref. 33, em que todas as configurações tiveram rigidez positiva (p. 4).
- A configuração de referência tinha 6 mm de deslocamento; aqui, 120 mm (p. 4). Fator de escala de 20 (conta da redação).

### Arestas, ápice e conjunto (seção 2.3, p. 5-6)
- Quatro faces iguais, como a metade superior de um octaedro regular; nove blocos na base de cada face; 81 por face (p. 5).
- 36 blocos de aresta e um de ápice (p. 6). Total de 361 (p. 7). Conta: 4 × 81 + 36 + 1 = 361, confere.
- Três tipos de bloco (p. 9).
- Base externa ≈ 8,6 m; altura externa ≈ 6,1 m (p. 6); o corte desenhado traz 6,08 m (p. 7).
- Volume utilizável declarado ≈ 198,87 m³, com base interna de 7,5 m (p. 6). NÃO FECHA; ver seção 9.
- Área habitável ≈ 29,19 m² pela norma alemã de cálculo de área de moradia (WoFlV, 2003), dos quais ≈ 21,16 m² com mais de 2 m de altura livre (p. 6).

### Simulação (seções 3 a 3.3, p. 6-8)
- As faces travam se as peças da periferia estiverem fixas. A fileira da base pode ser ancorada no chão; arestas e ápice ficam soltos. A simulação testa se ainda assim o conjunto se mantém (p. 6).
- Abaqus 2024 Explicit, plasticidade de Drucker-Prager; geometria no Fusion 360 (p. 7).
- 2 s de tempo simulado; cargas aplicadas gradualmente até 1 s (p. 7).
- Contato rígido, atrito ZERO (p. 7).
- Gravidade: 1,62 m/s², cerca de 1/6 da terrestre (p. 7).
- Atmosfera lunar ≈ 10⁴ moléculas/cm³, contra ≈ 2,5 × 10¹⁹ na Terra; nenhuma carga atmosférica externa (p. 7).
- Pressão interna ≈ 0,8 atm = 81.060 Pa, inspirada na cabine de aviões comerciais em cruzeiro (ref. 40) (p. 7).
- Sobrecarga externa: camada de regolito solto que exerce 0,15 N/mm² (150.000 Pa). Os autores dizem que ela é necessária à integridade estrutural (p. 7). A espessura NÃO é informada.
- Módulo de Young 15 GPa; coeficiente de Poisson 0,17; densidade 1,5 g/cm³; ângulo de atrito interno 58,5°; razão de tensão de escoamento 1; dilatância 0°; limite de tração 5 MPa (p. 7-8). O atrito interno é do material, não do contato entre blocos.
- Dois modos de falha: perda da estrutura inteira (blocos empurrados para fora) e quebra local de um bloco (p. 8).

### Resultados (p. 8-9)
- Quatro simulações: intacta e com UM bloco retirado perto da base, à meia altura e perto do ápice, sempre na mesma face (p. 8).
- Equilíbrio: as energias interna e cinética se estabilizaram depois de 1 s (p. 8).
- Deslocamento vertical máximo no texto: −0,071 mm (intacta); −1,56 mm (base); −1,61 mm (meia altura); −1,60 mm (ápice) (p. 8). O primeiro número DESTOA da figura; ver seção 9.
- Escala de cor da figura de deslocamento: até −1,700 mm nos quatro quadros (p. 9).
- Deformação plástica só nos blocos double-Starfish, em regiões muito pequenas (p. 8); as regiões ficam em três planos, as duas superfícies e o plano médio, e o miolo permanece intacto (p. 9).
- Dano e área afetada maiores nos três casos com bloco ausente (p. 9).
- Máximos lidos nas escalas da figura de PEEQ, p. 10: 9,794 × 10⁻⁴ (intacta); 8,613 × 10⁻¹ (base); 6,676 × 10⁻² (meia altura); 5,099 × 10⁻³ (ápice). Leitura da redação: a retirada perto da base é a que mais danifica localmente.
- Limiar para contar uma região como danificada: PEEQ acima de 1 × 10⁻⁷ (p. 8).

### Discussão e financiamento (p. 9-11)
- "demonstrates numerically that it is feasible" (p. 10): demonstração numérica, não experimental.
- Financiamento: Deutsche Forschungsgemeinschaft (DFG), CRC/TRR 280, projeto 417002380, sobre estruturas de concreto reforçado com carbono (p. 10-11).
- O texto diz que o arquivo da montagem e os scripts acompanham o artigo (p. 7-8), mas o PDF não traz endereço para eles.

## 3. Citações possíveis (tradução deve preservar as condições)

1. "Topological interlocking structures are assemblies of building blocks that hold together through their geometry and mutual arrangement, rather than through binders or connectors." (p. 2)
2. "An atmosphere inside the habitat exerts pressure normal to the enclosing surfaces, while gravity always acts downward." (p. 2)
3. "The choice of pyramidal construction was also motivated by the millenia-long architectural tradition as evident both in the ancient Egyptian pyramids and in modern structures, such as the Louvre Pyramid" (p. 2)
4. "many aspects of manufacturing and assembly on the lunar surface are still unknown." (p. 4)
5. "We do not explicitly address radiation shielding in this work, but for structural integrity we do need an additional overburden on the outer surface." (p. 7)
6. "We do not evaluate the level of radiation protection this layer would provide." (p. 7)
7. "the resulting material properties may differ substantially from those of actual lunar regolith." (p. 10)
8. "the habitat proposed in this work does not yet incorporate provisions for entry and exit" (p. 10)
9. "The authors are not aware of existing research on the gas-tightness of TIA-based structures, and this aspect of habitat design will need to be addressed in future work." (p. 10)
10. "an individual block may be completely lost, yet the overall structure will withstand such an event." (p. 3; expectativa de projeto, escrita antes dos resultados)

São frases do artigo, assinadas pelos quatro autores; não há entrevista nem comunicado.

## 4. Ressalvas e limitações

Declaradas pelos autores:
- As propriedades do material vêm da literatura sobre solo simulado; as do regolito real podem ser bem diferentes (p. 10).
- Não há porta nem eclusa; talvez tenham de vir da Terra (p. 10).
- Há frestas entre os blocos, que podem mudar sob carga; a membrana estanque é suposta (p. 10).
- Radiação não avaliada (p. 7).
- Contato sem atrito, em primeira aproximação (p. 7).
- Geometria adaptada de uma já existente, não otimizada para a Lua (p. 10).
- Fabricação e montagem na Lua ainda pouco conhecidas (p. 4).

Ausências notadas na leitura (o artigo não trata delas):
- Variação de temperatura, sismos lunares, fadiga e ciclos de pressurização.
- Impacto propriamente dito: o bloco foi retirado do modelo, sem choque simulado.
- Falta de mais de um bloco, de um bloco de aresta ou do ápice.
- Situação sem pressão interna, com a sobrecarga externa sozinha.
- Espessura da camada de regolito e modo de colocá-la.
- Sequência de montagem, sustentação durante a obra, piso, massa total, energia e tempo de fabricação.

## 5. Mapa de contexto

- FONTE. Antecedentes: travamento topológico (Dyskin et al., 2001); proposta para construção extraterrestre (Dyskin et al., 2005); método por simetria (Goertzen, Niemeyer e Plesken, 2022); efeito do arranjo dos blocos (Goertzen et al., 2025); bloco Starfish (Schnelle et al., 2026).
- FONTE. Sinterização solar e impressão 3D: Meurisse et al., 2018; Fateri et al., 2019; revisão de Suhaizan et al., 2023.
- FONTE. Tolerância à perda de blocos já mostrada em montagens planas (Khor et al., 2004).
- FONTE. Próximos passos: vedação, acesso, otimização do bloco. Os autores não dão cronograma nem anunciam protótipo.
- CONTEXTO (página da ESA, 3 de maio de 2017). Tijolos de solo simulado feitos com luz solar concentrada na instalação do DLR em Colônia: camadas de 0,1 mm a 1.000 °C; um tijolo de 20 × 10 × 3 cm em cerca de cinco horas; resistência equivalente à do gesso; ensaio em atmosfera comum, não no vácuo.
- CONTEXTO (página da ESA, 15 de janeiro de 2013). Conceito com Foster + Partners: cúpula inflável coberta por casca de regolito impressa por robô.
- CONTEXTO (ficha da foto S89-26097, março de 1989). Concepção da NASA de habitat inflável, com sacos de regolito contra a radiação, do Lunar Base Systems Study (1986 a 1988), Centro Espacial Johnson. O artista não é nomeado na ficha.

## 6. Lacunas para o leitor leigo

- **Regolito.** FONTE: pó fino da superfície lunar. CONTEXTO: camada de rocha triturada por bilhões de anos de impactos; os grãos são angulosos porque não há vento nem água que os arredondem.
- **Sinterização.** FONTE: o pó vira blocos parecidos com cerâmica porosa. CONTEXTO: aquecer um pó, em geral abaixo da fusão completa, até os grãos se soldarem nos pontos de contato. É o princípio da cerâmica no forno.
- **ISRU.** FONTE: uso de recursos do próprio local. CONTEXTO: sigla de *in-situ resource utilisation*; reduz a massa lançada da Terra.
- **Travamento topológico.** FONTE: cada bloco é impedido de sair pelos vizinhos. CONTEXTO: funciona enquanto a borda do conjunto estiver contida; daí a importância de base, arestas e ápice.
- **Por que a pressão é o problema.** FONTE: 81.060 Pa dentro, quase vácuo fora. CONTEXTO: equivale a pouco mais de 8 toneladas-força por metro quadrado. Na Lua, a parede tem de impedir que o abrigo se abra, mais do que evitar que caia.
- **Elementos finitos.** CONTEXTO: o objeto é dividido em pedaços pequenos e o computador calcula forças e deformações em cada um. O resultado vale tanto quanto as propriedades e cargas informadas.
- **Material frágil.** CONTEXTO: resiste bem à compressão e mal à tração, e quebra sem ceder antes, como cerâmica ou giz.
- **Deformação plástica (PEEQ).** FONTE: usada como sinal de quebra local. CONTEXTO: deformação que não se desfaz quando a carga sai.
- **Por que não um domo de blocos iguais.** FONTE: superfície de dupla curvatura exige peças ligeiramente diferentes (teorema egrégio de Gauss). CONTEXTO: pela mesma razão, não se embrulha uma bola com papel sem amassar.
- **Área pela norma alemã.** FONTE: 29,19 m² no total, 21,16 m² acima de 2 m. CONTEXTO: a norma conta por inteiro a área com pelo menos 2 m de altura e pela metade a que fica entre 1 e 2 m. Por isso 29,19 m² não é a área do piso, que seria de 56,25 m² com lado de 7,5 m (conta da redação).

## 7. Analogias e cenas de abertura

Analogias:
1. Quebra-cabeça em pé: a peça não sai porque as vizinhas ocupam o espaço por onde ela passaria.
2. Balão dentro de uma caixa de blocos: o ar empurra para fora em todas as direções, e a parede tem de responder.
3. Bola embrulhada em papel: por que uma superfície plana de peças iguais não vira cúpula sem deformar.

Cenas (as duas últimas têm de ser apresentadas como hipotéticas):
1. A pegada da Apollo 11, de 1969: o pó que guardou a sola da bota é o material de construção proposto.
2. Um robô encaixa o último dos 361 blocos no topo de uma pirâmide de seis metros.
3. Um bloco some da parede; em volta, a estrutura desce pouco mais de um milímetro e meio e para. Foi o que a simulação indicou.

## 8. Inventário visual

Figuras do artigo (nove; CC BY-NC-ND 4.0, inteiras e sem alteração). As legendas originais integrais estão em figuras.json.
- fig01, Figure 1, p. 4: geração do bloco Starfish; contorno do triângulo e revestimento do plano. Os autores a tiraram da ref. 33.
- fig02, Figure 2, p. 5: "Different views of the individual double-Starfish block".
- fig03, Figure 3, p. 5: "Two views of the blocks arranged to form the upper half of an octahedron".
- fig04, Figure 4, p. 6: bloco de aresta isolado e encaixado.
- fig05, Figure 5, p. 6: "Different views of the apex block".
- fig06, Figure 6, p. 7: pirâmide montada e corte com marcas de 1 m e 2 m.
- fig07, Figure 7, p. 9: deslocamento vertical nas quatro variantes; mesma escala nos quatro quadros.
- fig08, Figure 8, p. 10: PEEQ nas quatro variantes; escala própria em cada quadro.
- fig09, Figure 9, p. 11: PEEQ reunida no contorno de um bloco; escala própria em cada quadro. Os fragmentos de texto no canto inferior direito já vêm no original.

Imagens de apoio (não são do artigo):
- fig10: concepção da NASA de março de 1989, S89-26097 (a do post).
- fig11: abrigo de 2013, ESA/Foster + Partners.
- fig12: peça de solo simulado, ESA–G. Porter, 2017.
- fig13: pegada da Apollo 11, NASA, AS11-40-5878.

## 9. Dúvidas de apuração e alertas para a redação

### Números que não fecham
1. **Volume de 198,87 m³ (p. 6).** Pirâmide de base quadrada e faces equiláteras com lado de 7,5 m tem altura de 5,30 m e volume de 99,4 m³. A pirâmide externa inteira, paredes incluídas (8,6 m por 6,08 m), tem 149,9 m³, menos que o "volume utilizável" declarado. O valor do artigo é exatamente o do octaedro COMPLETO de lado 7,5 m (a³√2/3 = 198,87), isto é, o dobro da pirâmide. A coincidência sugere que faltou dividir por dois; é inferência da redação. Não usar 198,87 m³ como fato.
2. **Deslocamento de −0,071 mm na pirâmide intacta (p. 8).** Na figura correspondente (p. 9), o topo da pirâmide intacta está na faixa de cor entre −0,567 e −0,708 mm, cerca de dez vezes mais. Um valor de −0,71 mm combinaria com a figura; pode ser erro de casa decimal, o que não está confirmado. Não escrever que a deformação ficou "mais de 20 vezes maior" sem um bloco: pela figura, seria pouco mais que o dobro. Os valores de cerca de 1,6 mm cabem na escala da figura.
3. **PEEQ máxima sem o bloco da base.** A escala da p. 10 chega a 0,861; a da p. 11, para o mesmo caso, a cerca de 0,06. Nos outros três casos as duas figuras também diferem, por um fator de cerca de 2,3. O artigo não explica. Evitar valor absoluto; a ordem dos casos (base, meia altura, ápice, intacta) é a mesma nas duas.
4. **Tensão e deformação.** Na p. 8 o texto compara a figura de PEEQ, que é deformação, com o limite de tração de 5 MPa, que é tensão. Não atribuir à figura um mapa de tensões.
5. **Área.** Refeita pela redação para a pirâmide ideal de lado 7,5 m: 21,8 m² acima de 2 m e 29,4 m² pela norma. Fica a cerca de 3% ou menos do artigo; pode ser usada.

### A ressalva mais importante: a sobrecarga externa
- A carga externa adotada (150.000 Pa) é quase o dobro da pressão interna (81.060 Pa). A parede simulada trabalha, no saldo, empurrada para dentro.
- Conta da reportagem: com 1,5 g/cm³ e 1,62 m/s², 150.000 ÷ (1.500 × 1,62) ≈ 62 m de regolito. Com 1,9 g/cm³ (hipótese de solo mais compactado), ≈ 49 m. Só para igualar a pressão interna seriam ≈ 33 m. A pirâmide tem 6,1 m de altura.
- A densidade de 1,5 g/cm³ é a que o artigo usa para os blocos; aplicá-la ao solo solto é hipótese da redação. O artigo não informa espessura nem densidade da camada.
- O peso próprio da parede contribui pouco: 0,4 m de espessura dá ≈ 970 Pa por metro quadrado de bloco, pouco mais de 1% da pressão interna. Logo, o equilíbrio entre pressão e peso depende da camada externa.
- Apresentar como conta da reportagem, com as parcelas, sem acusar erro: é uma pergunta em aberto do projeto.

### Outras contas da redação (opcionais, marcar como tais)
- Massa de um bloco de face: ≈ 180 kg, supondo triângulo de lado 7,5/9 m, espessura de 0,4 m e 1,5 g/cm³. Na Lua pesaria como cerca de 30 kg na Terra. O artigo não dá massa.
- Material das paredes: ≈ 50 m³, ou ≈ 76 toneladas, pela diferença entre as pirâmides externa e interna. Aproximação grosseira.

### Post contra artigo
- "Quatro astronautas": só no post; o artigo não fala em número de ocupantes. Atribuir ou omitir.
- "Um metro de largura": o artigo diz dimensão MÁXIMA de 1 m em qualquer direção.
- "Vários blocos" e "meteoro": o artigo retirou UM bloco por vez, em três posições, sem simular impacto. Micrometeorito e equipamento aparecem só como exemplos de causa (p. 3).
- Variação de temperatura como problema: observação do post; o artigo não trata dela.
- Micro-ondas: no post; o texto do artigo fala em luz solar.
- Ampliar colocando blocos por fora e retirando os de dentro: descrição do post. O artigo diz só que se acrescentam ou retiram blocos.
- Proteção contra micrometeoritos pela camada de regolito: no post. O artigo cita estabilização estrutural e radiação.

### Estágio, direitos e imagens
- Preprint: dizer no começo da matéria. "Enviado ao arXiv em 1º de outubro", não "publicado".
- CC BY-NC-ND 4.0: figuras inteiras, sem retoque; a cláusula NC vai para as pendências do editor.
- fig10: a ficha do Wikimedia Commons confirma número, data e domínio público. O original maior não baixou (limite de acessos do site), e ficou a versão de 960 px do post.
- fig12: a página própria da foto na ESA não abriu. Autoria (Genevieve Porter) e direitos (ESA) vêm dos metadados do arquivo; a licença citada é a padrão da agência, não confirmada na página da foto.

## 10. Imagens acrescentadas

(O número 9 já estava em uso neste dossiê.) Total: 13 imagens, sendo nove do artigo, uma do post e três de acervo.

- fig10, do post do Universe Today: concepção da NASA de março de 1989, S89-26097. Origem conferida no Wikimedia Commons; domínio público. Rende mais na abertura ou no histórico das propostas de base lunar. Ficou a versão de 960 px do post: o original de 5.102 px existe no Commons, mas o site recusou o download por limite de acessos.
- fig11, acervo da ESA: abrigo impresso com solo lunar, ESA/Foster + Partners, 2013. Licença lida na página da imagem: ESA Standard Licence. Rende mais na comparação com outras formas de construir na Lua.
- fig12, acervo da ESA: peça de solo lunar simulado, foto de G. Porter, 2017. A página própria da foto não abriu; autoria e direitos vêm dos metadados do arquivo, e valem os termos gerais do site da ESA. Rende mais no trecho sobre a sinterização e a resistência do material.
- fig13, acervo da NASA: pegada da Apollo 11, AS11-40-5878, 1969; domínio público. Rende mais na explicação do que é o regolito.

Pendência para o editor: os termos gerais da ESA, lidos nesta etapa, permitem uso editorial e informativo com crédito, inclusive em matéria jornalística, e excluem uso comercial sem autorização. Não é licença Creative Commons. Na fig11, que tem coautoria de Foster + Partners, os termos avisam que pode ser necessária autorização do outro titular.
