# VERIFICAÇÃO — matéria 03 (o peixe-da-areia que "nada" sem patas) · edição de 22 de dezembro de 2026

Checagem adversarial feita em 24 de dezembro de 2026 contra o PDF de arXiv:2610.24934v1 (15 páginas: texto principal nas p. 1–8 e material suplementar corrigido nas p. 9–15), conferido nas páginas renderizadas e não só no texto extraído, além da página do arXiv, do registro do PubMed (PMID 19608917), dos resumos de arXiv:0910.3248 e arXiv:1306.2065, do post do Astrobiology.com e do Crossref; "p. N" é a página N desse PDF do arXiv, e "§N" é o N-ésimo parágrafo de texto de materia.md, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 270 afirmações (números, unidades, incertezas, datas, nomes, instrumentos, instituições, atribuições, relações de causa, 17 citações diretas e 14 contas da reportagem).
- figuras.json: cerca de 65 afirmações (7 legendas, 7 textos alternativos, 7 créditos, páginas e rótulos originais), com cada imagem aberta e comparada com a página do PDF.
- editorial.json: cerca de 25 afirmações (título, linha fina, chamada, 7 entradas de fontes).
- fonte.json: cerca de 30 campos, conferidos contra a p. 1, a página do arXiv, o PubMed e o Crossref; nenhum erro.
- Saldo: cerca de 390 afirmações conferidas; 10 erros e imprecisões corrigidos, 11 suavizações, 7 acréscimos de completude, 5 legendas corrigidas e 2 ajustes de metadados. Nenhum contexto externo novo foi acrescentado.
- Validadores ao fim: `validar.py materia` APROVADO (5.612 palavras, 44 parágrafos, 7 figuras no texto, 0 erro, 0 aviso); `validar.py editorial` APROVADO (estimativa_palavras regravada em 5.612); `validar.py figuras` APROVADO (7 figuras).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §43. Estava: "Maladen, Ding, Goldman e Adam Kamor descreveram no arXiv". Ficou: "Maladen, Ding, Adam Kamor e Goldman descreveram no arXiv". Motivo: ordem de autoria errada; o registro arXiv:0910.3248 lista Maladen, Ding, Kamor e Goldman.
2. §10. Estava: "O parâmetro que mais pesa na resposta desse material é a fração de volume". Ficou: "Um parâmetro-chave na resposta desse material à entrada de um corpo é a fração de volume". Motivo: superlativo que a fonte não sustenta; o texto diz "A key parameter that controls the response of granular media to intrusion" (p. 1).
3. §21. Estava: "atingiram velocidades de 0,98 ± 0,27" e "Na compacta, chegaram a 2,63 ± 1,13 hertz". Ficou: "avançaram a 0,98 ± 0,27" e "Na compacta, os valores foram de 2,63 ± 1,13 hertz". Motivo: os números são média ± dispersão da faixa usada pelos animais, não valores máximos (legenda da Figura 2, p. 4).
4. §30. Estava: "perto do ângulo em que esses planos internos de deslizamento se formam e se movem, surge uma região sólida". Ficou: "acima de 30 graus, valor próximo do ângulo em que esses planos internos de deslizamento se formam e se movem, surge uma região sólida". Motivo: no artigo, a região sólida se forma acima de 30°, e é esse limite que fica próximo do ângulo das bandas de cisalhamento (p. 6–7).
5. §24. Estava: "sustentada por três observações. Para perturbações lentas o bastante…". Ficou: "sustentada por três argumentos. O primeiro é bem conhecido da física granular: para perturbações lentas o bastante…", com "O segundo vem de uma estimativa" e "O terceiro decorre da dissipação". Motivo: o item (i) é conhecimento da literatura ("It is well known", refs. 14 e 24–26), o (ii) é uma estimativa e o (iii) uma propriedade geral; nenhum é observação do grupo (p. 5).
6. §18. Estava: "cada trecho do corpo só se desloca para os lados". Ficou: "cada trecho do corpo oscila de um lado para o outro". Motivo: o corpo também avança (η ≈ 0,5); "só para os lados" contradiz a velocidade de avanço medida (p. 3–4).
7. §11. Estava: "11 animais comprados de um fornecedor comercial". Ficou: "11 animais obtidos de um fornecedor comercial". Motivo: a fonte diz "obtained from a commercial supplier" (p. 9); compra não está escrita.
8. §7. Estava: "é reconhecida há muito tempo". Ficou: "é bem reconhecida". Motivo: "well recognized" (p. 1); "há muito tempo" foi acréscimo.
9. §10. Estava: "conforme sua história recente, porque o vento e os animais que cavam a remexem o tempo todo". Ficou: "conforme sua história, porque o vento e os animais que se enterram e cavam a remexem". Motivo: "recente" e "o tempo todo" não estão na fonte; ela fala em "animal burying and digging" (p. 1).
10. §24. Estava: "Dois newtons equivalem ao peso de um objeto de 200 gramas". Ficou: "de cerca de 200 gramas". Motivo: a conta dá 0,204 kg (seção 5).

### Suavização

11. §14. Estava: "O tempo não mudou entre a areia frouxa e a compacta". Ficou: "O tempo não diferiu de forma significativa entre a areia frouxa e a compacta". Motivo: o resultado é estatístico (teste t, P > 0,05; p. 3).
12. §16. Estava: "A prova mais direta do abandono das patas está numa medida simples". Ficou: "O abandono das patas foi quantificado com uma medida simples". Motivo: o artigo diz "To quantify the lack of limb use" (p. 3); "prova mais direta" é juízo da redação.
13. §19. Estava: "nenhum dos dois variou com a compactação" e "cuja amplitude cresce em direção à cauda". Ficou: "variou de forma significativa" e "tende a crescer". Motivo: "neither A nor λ varied significantly" e "tend to increase in amplitude posteriorly" (p. 3).
14. §20. Estava: "A semelhança entre o peixe-da-areia e esses nadadores microscópicos é um indício de que a areia… se comporta como um meio sem inércia relevante". Ficou: "A semelhança… com esses nadadores minúsculos antecipa o argumento que os autores desenvolvem adiante, com números, de que a areia…". Motivo: o artigo não usa a semelhança como indício; o argumento da inércia é a estimativa ma/F ≈ 0,2 (p. 3 e p. 5).
15. §21. Estava: "a relação entre velocidade e frequência tinha a mesma inclinação nas duas compactações". Ficou: "a inclinação da relação entre velocidade e frequência não mudou de forma significativa entre as duas compactações". Motivo: teste t, P > 0,05 (p. 3).
16. §31. Estava: "as forças da areia frouxa coincidem com as da compacta". Ficou: "praticamente se sobrepõem às da compacta". Motivo: no gráfico interno da força perpendicular, os pontos reescalados ficam um pouco acima dos da areia compacta (Figura 3C, p. 5).
17. §36. Estava: "O verbo do resumo foi escolhido com cuidado, e a concordância entre os dois 'implica'…". Ficou: "No resumo, os autores escrevem que a concordância entre os dois 'implica'…; não falam em prova." Motivo: intenção dos autores atribuída sem fonte (p. 1).
18. §43. Estava: "O trabalho abriu uma linha de pesquisa no mesmo grupo". Ficou: "O trabalho teve continuação no mesmo grupo". Motivo: nenhuma fonte diz que o artigo inaugurou a linha.
19. §15. Estava: "Para confirmar que as patas estavam paradas". Ficou: "Para confirmar que as patas não eram usadas". Motivo: "to verify the lack of limb use subsurface" (p. 10); patas recolhidas podem se mover passivamente.
20. §39. Estava: "Duas dessas simplificações se apoiam em testes de controle". Ficou: "Duas premissas do modelo se apoiam em testes de controle". Motivo: a independência da velocidade não estava na lista do §38; é premissa do texto principal (p. 5 e p. 12).
21. §39. Estava: "a força mudou só 10%". Ficou: "a força mudou só 10%, relatam os autores". Motivo: atribuição, porque a leitura do gráfico sugere uma variação maior na areia compacta (ver pendência 4; p. 12).

### Completude

22. §2. Estava: "nas páginas 314 a 318 do volume 325". Ficou: "nas páginas 314 a 318 do volume 325, número 5938". Motivo: dado da p. 1, conferido no PubMed e no Crossref.
23. §3. Estava: "pelo programa Physics of Living Systems". Ficou: "pelo programa Physics of Living Systems (bolsa PHY-0749991)". Motivo: número da bolsa na ref. 29 (p. 8).
24. §28. Estava: "Um braço robótico segurava a peça… um sensor de forças de seis eixos, preciso a 0,06 newton, registrava o esforço 140 vezes por segundo." Ficou: "Um braço robótico da CRS Robotics… um sensor de forças de seis eixos da ATI Industrial… 140 vezes por segundo; a força sobre a haste foi medida à parte e descontada." Motivo: fabricantes dos instrumentos e procedimento de subtração (p. 11–12).
25. §30. Acrescentado: o parâmetro ligado ao ângulo interno de deslizamento "saiu em 13,84 graus nas esferas frouxas e 12,21 graus nas compactas". Motivo: Tabela S1 (p. 13). A coluna está em graus, sem a ambiguidade de unidade das outras duas, que não foram citadas.
26. §35. Estava: "por que a velocidade máxima do animal foi cerca de 50% maior na areia compacta, ao contrário do esperado". Ficou: "por que, ao contrário do esperado, o animal alcançou na areia compacta uma faixa maior de frequências e velocidades, com velocidade máxima cerca de 50% maior". Motivo: a frase da fonte tem as duas partes (p. 7).
27. §35. Estava: "grãos já remexidos pela cabeça". Ficou: "grãos já remexidos pela cabeça e pelos outros segmentos". Motivo: "disturbed by the head and other body segments" (p. 7).
28. §43. Estava: "uma simulação de esferas macias". Ficou: "uma simulação de dinâmica molecular de esferas macias, que eles chamam de validada". Motivo: "validated soft sphere Molecular Dynamics granular media simulation" (resumo de arXiv:0910.3248).

### Legendas (figuras.json)

29. fig01. Estava: "com marcadores opacos nas patas" e "a distância entre as patas de cada par, que cai até perto da largura do corpo depois que o animal afunda". Ficou: "com marcadores opacos nas patas e na linha média do corpo" e "que diminui enquanto o animal se enterra e, sob a superfície, fica perto da largura do corpo (linha vermelha tracejada)". Motivo: os marcadores também estavam na linha média, e a queda ocorre durante o enterramento (legenda e painel G, p. 2–3).
30. fig02. Estava: "as faixas de cor descem enquanto o lagarto sobe no gráfico". Ficou: "as setas indicam que o lagarto avança para cima no gráfico enquanto a onda corre no sentido oposto, da cabeça para a cauda". Também foram acrescentados a normalização das barras pelo comprimento do corpo, a unidade da velocidade (comprimentos de onda por segundo), os símbolos e a linha pontilhada de eficiência 1. Motivo: a inclinação das faixas não é legível na imagem; quem informa o sentido são as setas (p. 4).
31. fig03. Acrescentados: o diâmetro de 1,58 cm, a velocidade de 10 cm/s, linhas cheias para a força perpendicular e tracejadas para a paralela, e qual painel é qual (perpendicular em cima, paralela embaixo). "Coincidem" passou a "praticamente coincidem". Motivo: legenda original (p. 5) e gráficos internos.
32. fig06. Estava: "quase não muda quando a velocidade varia". Ficou: "muda pouco quando a velocidade varia". Motivo: na areia compacta, o gráfico vai de cerca de 10 N a cerca de 12 N (leitura aproximada; p. 12).
33. fig07. Estava: "depois quase se estabiliza". Ficou: "depois cresce devagar". Motivo: "increases slowly for A/λ ≳ 0.3" (p. 11).

### Metadados

34. editorial.json, linha_fina. Estava: "governado pelo atrito entre grãos". Ficou: "governado pelo atrito dos grãos". Motivo: no fluido friccional, o atrito grão-grão e grão-animal determina empuxo e arrasto (p. 5).
35. editorial.json, estimativa_palavras. Estava: 5511. Ficou: 5612. Motivo: contagem do validador depois das correções.

### Contexto externo acrescentado

Nenhum.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta:
- arXiv mantido pela Universidade Cornell; Science como revista semanal da AAAS; Georgia Tech como universidade pública de Atlanta (fatos consolidados).
- Burroughs Wellcome Fund como fundação privada de apoio à pesquisa biomédica (confirmado por busca na web: fundação privada e independente, com sede em Durham, Carolina do Norte).
- Duna, de Frank Herbert, publicado em 1965; Arrakis; vermes gigantes sob a areia (fato consolidado).
- Scincidae como uma das famílias de lagartos com mais espécies (fato consolidado).
- Equações de Navier-Stokes, do século XIX, de Claude-Louis Navier (engenheiro francês) e George Gabriel Stokes (físico irlandês) (fato consolidado).
- "The Formation of Vegetable Mould, Through the Action of Worms" (1881) como último livro de Darwin (confirmado por busca na web: publicado em outubro de 1881, seis meses antes da morte do autor).
- Dilatância descrita por Osborne Reynolds em 1885 (confirmado por busca na web: Philosophical Magazine, dezembro de 1885); efeito da areia molhada que "seca" em volta do pé; número de Reynolds batizado em homenagem a ele (fatos consolidados).
- Empacotamento máximo de esferas iguais, cerca de 74% (π/(3√2) = 0,7405).
- Gray e Hancock (1955), sobre a propulsão de espermatozoides de ouriço-do-mar, e James Gray como zoólogo britânico (Crossref: "The Propulsion of Sea-Urchin Spermatozoa", Journal of Experimental Biology 32(4), 802–814).
- Baumgartner et al. (2008), PLoS ONE, com ressonância magnética nuclear (Crossref: "Investigating the Locomotion of the Sandfish in Desert Sand Using NMR-Imaging", PLoS ONE 3(10), e3309).
- Ding, Sharpe, Wiesenfeld e Goldman, PNAS 2013 (Crossref: volume 110, número 25, páginas 10123–10128, 18 de junho de 2013).
- Aparelho de raios X de arco em C como formato comum em medicina; ressonância de hospital detectando núcleos de hidrogênio; ágar feito de algas; leito fluidizado usado na indústria química; marcha diagonal comparada ao trote do cavalo; bandas de cisalhamento; velocimetria por imagem de partículas mapeando a água em volta de um peixe; lei de Stokes (fatos consolidados).
- Cartão de crédito com lado maior de 85,60 mm (padrão ISO/IEC 7810 ID-1).

Confiança média (analogias e aproximações, mantidas porque são qualitativas):
- Café a vácuo, carro atolado, colher no mel contra mão na lata de arroz, régua flexível, ola no estádio.
- "Uma bactéria ou um nematoide… qualquer movimento cessa assim que o esforço para": exato para bactérias; para nematoides, que vivem em número de Reynolds baixo mas não ínfimo, é aproximação.
- "Efeito da pressão que cresce com o peso dos grãos acima" (§39): física granular consolidada, mas o artigo só diz que o arrasto é proporcional à profundidade.
- "Cabe na palma da mão" (§44): inferência; o comprimento total é de cerca de 11 cm (seção 5).

## 4. Pendências para o editor humano

1. Confirmado só por resumo de busca: Darwin (último livro), Burroughs Wellcome Fund (fundação privada) e Reynolds (1885). Os demais itens de contexto vêm de conhecimento consolidado ou do Crossref.
2. Valores lidos em gráficos, e não escritos na fonte, apresentados como leitura da reportagem: §29 (força perpendicular de cerca de 9 N na areia compacta, "quase o dobro" da frouxa, Figura 3B); §32 (barras de erro que se sobrepõem, Figura 4A); §33 (quadrados na região do pico das curvas, Figura 4B); legendas fig01 ("pouco mais de um segundo"), fig04 ("máximo perto de 0,2": é o número do texto, mas no gráfico os picos parecem ficar entre cerca de 0,2 e 0,27) e fig07 ("perto de 0,2… e de 0,5").
3. Inconsistência da fonte: "drag forces… differ by ≈ 80%" contra a razão de 2,1 entre as forças (que equivaleria a 110%). Os dois números estão no §34, cada um no seu contexto, sem conversão.
4. Inconsistência aparente: o texto diz que a força mudou só 10% entre 1 e 30 cm/s (p. 12), mas, na Figura S2B, a areia compacta parece ir de cerca de 10,1 N a 11,9 N (cerca de 18%, leitura aproximada). A matéria atribui o número aos autores.
5. Inconsistência da fonte: no texto, C_F ≈ C_S/2 (p. 7); na Tabela S1, C_F/C_S = 0,55 na areia frouxa e 0,77 na compacta. A matéria diz "Pelo texto do artigo". Na p. 7, a frase sobre a "componente angular de C_S" parece trocar símbolos; não foi resolvida.
6. Inconsistência da fonte: o modelo prevê 0,4 ≤ η ≤ 0,65 (p. 7), mas as barras NH da Figura 4A parecem chegar a 0,67–0,69. A matéria usa o número do texto.
7. Inconsistência da fonte: velocidade de "até ~10 cm/s" (p. 3) contra "regime relevante ao peixe-da-areia (0-40 cm/s)" e "1 a 30 cm/s, que cobre a faixa de velocidades" (p. 12). Não explicada; a faixa de 0 a 40 cm/s ficou fora da matéria. O resumo de 2009 no arXiv (outro documento) fala em "~1.5 body-length/sec"; não foi usado.
8. Inconsistência da fonte: largura do corpo de 1,23 ± 0,51 cm (p. 3) contra diâmetro de 1,75 cm (p. 11 e p. 15). Podem ser medidas diferentes; a matéria cita cada uma no seu lugar.
9. Defeitos das legendas do PDF, registrados e não corrigidos: Figura 1 com "opaque makers" (markers) e "10 animals" contra 11 no texto; Figura 2 truncada em "for loosely and (C)…"; Figura 3 com índices N e L deslocados; Figura S2 cortada em "there is a 94% probability that" (não completada); Tabela S1 com unidade ambígua "N/m² × 10⁻⁴" (não convertida). A imagem da Figura 3 já vem cortada nas bordas no próprio PDF (o "9" do eixo e os títulos de baixo) e foi reproduzida como está.
10. A fonte não define o ± das frequências e velocidades (2,10 ± 0,75 Hz etc.). As barras do gráfico são média ± 2 desvios-padrão; a matéria usa ± sem dar nome.
11. O PDF diz que a profundidade de 2,1 cm não depende da compactação. Para o ângulo de 22,2°, isso não está confirmado, e a matéria não afirma.
12. Estágio de publicação: artigo publicado na Science em 17 de julho de 2009, estável. Foi conferida a versão v1 do arXiv (enviada em 18 de outubro de 2026); uma eventual v2 não mudaria a referência da revista.
13. Licença e direitos: a versão do arXiv é CC BY-NC-ND 4.0. As figuras entram inteiras, sem separar painéis, sem traduzir rótulos e com crédito. A cláusula NC (uso não comercial) precisa ser avaliada se o site ou a newsletter tiverem monetização. A versão da revista é da AAAS, com direitos reservados, e não foi usada. As duas imagens do post do Astrobiology.com (recortes parciais da Figura 1) não foram usadas.
14. Inferências da redação mantidas e sinalizadas no texto ("pelas contas da reportagem" ou equivalente): 5,4 a 5,8 kg de vidro, 168 quadros, um quarto de 1%, 30 vezes, queda de 37%, multiplicação por 30 no fluido viscoso. Sem sinalização explícita: "cabe na palma da mão", "o artigo não relata testes em areia natural do Saara nem observações de campo" (§37, conferido por ausência no PDF).
15. Endereços: astrobiology.com não foi aberto nesta etapa, por instrução da coordenação (o post baixado foi usado). O site da Science não foi aberto. Os filmes S1 a S3 não foram vistos e não são descritos como vistos. A primeira consulta ao Crossref sobre o DOI da PNAS voltou vazia, e a segunda funcionou; nenhum endereço foi recusado pelo proxy.
16. Versão conferida: arXiv:2610.24934v1, 15 páginas, com o suplementar corrigido em 5 de novembro de 2009. O texto extraído perde símbolos e números desenhados como imagem (φ, ±, η, equações), e por isso todos os números foram conferidos nas páginas renderizadas.
17. Regra fixa do validador contra a orientação editorial: `validar.py post` exige "segundo um novo estudo" no lide de toda postagem com artigo, mas o estudo é de 2009 e a orientação desta matéria proíbe "novo estudo". O lide diz "um estudo publicado em 2009 na revista Science, que acaba de ganhar uma versão aberta no arXiv", e por isso `validar.py tudo` termina com esse único ERRO. Com `--sem-artigo`, que dispensa só essa exigência, a linha da revista e a contagem de citações, a postagem é aprovada; a linha da revista (logo antes de "Saiba mais:") e as duas citações "escreveram os autores no artigo" foram conferidas à mão. Cabe ao editor aceitar a exceção; trocar o lide por "segundo um novo estudo" apresentaria como novo um trabalho de 17 anos atrás.
18. Os três títulos SEO usam aspas simples retas (' '), como manda o formato do kit (o blog as aceita) e como fazem as outras edições; o resto do kit e da postagem usa aspas curvas.

## 5. Contas refeitas

- Tempo de enterramento em fração de segundo: 672 ms = 0,672 s; dois terços de segundo = 0,667 s. Confere "cerca de dois terços de segundo".
- Quadros no enterramento: 0,672 s × 250 quadros por segundo = 168 quadros. Confere.
- Intervalo entre quadros: 1 ÷ 250 = 0,004 s = 4 milésimos de segundo. Confere.
- Massa dos marcadores: 0,04 g ÷ 16 g = 0,0025 = 0,25% = um quarto de 1%. Confere.
- Faixa de esferas: 3 mm ÷ 0,1 mm = 30. Confere.
- Queda da distância entre as patas: (2,75 − 1,72) ÷ 2,75 = 1,03 ÷ 2,75 = 0,3745 ≈ 37%. Confere.
- Massa de vidro na caixa: 21,5 × 18 × 10 = 3.870 cm³; 3.870 × 0,58 × 2,4 = 5.387 g ≈ 5,4 kg; 3.870 × 0,62 × 2,4 = 5.759 g ≈ 5,8 kg. Confere "de 5,4 a 5,8 quilos" (com densidade aproximada e camada suposta de 10 cm nos dois estados).
- Diferença de compactação: 0,62 − 0,58 = 0,04 = quatro pontos percentuais. Confere.
- Cartão de crédito: lado maior de 85,60 mm = 8,56 cm, maior que 8,3 cm. Confere "um pouco menos que o lado maior".
- Empacotamento máximo: π ÷ (3 × √2) = 3,1416 ÷ 4,2426 = 0,7405 ≈ 74%. Confere.
- Peso equivalente a 2 N: 2 ÷ 9,81 = 0,204 kg ≈ 200 g. Corrigido para "cerca de 200 gramas".
- Razão inércia/atrito: 0,4 N ÷ 2 N = 0,2. Confere o texto (p. 5).
- Arrasto viscoso no teste de velocidade: 30 cm/s ÷ 1 cm/s = 30; com arrasto proporcional à velocidade, a força seria multiplicada por 30. Confere.
- Correção do comprimento de onda: 1 ÷ cos 22° = 1 ÷ 0,9272 = 1,0785 ≈ 1,08. Confere (p. 15).
- Força na cabeça: 3 cm ÷ 2 cm = 1,5 (arrasto proporcional à profundidade). Confere (p. 15).
- Aproximação analítica (equação S14): η = 1 ÷ [1 + (2 ÷ 4) × (1 ÷ (2π × 0,2))²] = 1 ÷ [1 + 0,5 × 0,7958²] = 1 ÷ [1 + 0,5 × 0,6333] = 1 ÷ 1,3166 = 0,7595 ≈ 0,76. Confere (p. 14).
- Intervalo até o depósito: 2026 − 2009 = 17 anos. Confere "dezessete anos depois".
- Coerência de η (não publicado): 0,98 ÷ 2,10 = 0,467 e 1,28 ÷ 2,63 = 0,487, compatíveis com η ≈ 0,5.
- Razão de 2,1 em porcentagem (não publicado): 2,1 − 1 = 1,1, ou seja, 110%, o que não bate com "≈ 80%" (pendência 3).
- Tabela S1 (não publicado): 0,28 ÷ 0,51 = 0,549; 0,59 ÷ 0,77 = 0,766 (pendência 5).
- Comprimento total estimado (não publicado; só para avaliar o §44): 8,3 cm ÷ 0,75 = 11,1 cm.
- "Quase o dobro" no §29 (leitura de gráfico): 9 N ÷ 5 N ≈ 1,8.
- Figura S2B (leitura de gráfico): 11,9 ÷ 10,1 = 1,18, cerca de 18% (pendência 4).

## 6. Figuras

Todas as sete imagens foram abertas e comparadas com as páginas renderizadas do PDF. Cada uma é a figura inteira, sem painel separado, sem retoque e sem tradução de rótulos, como pede a licença ND. Os créditos estão no formato da ficha ("Crédito: Maladen et al. (2009), Science, arXiv:2610.24934 · CC BY-NC-ND 4.0"), e nenhuma legenda cita outra figura pelo número do artigo.

- fig01 (Figure 1, p. 2), 1429 × 2176 px, painéis A a G completos. Legenda corrigida (item 29). Marcador entre o §15 (patas recolhidas, marcadores) e o §16 (distância entre as patas): posição adequada.
- fig02 (Figure 2, p. 4), 1323 × 1229 px, painéis A a C completos (rótulos encostados na borda, como no PDF). Legenda corrigida (item 30); a truncagem da legenda original não foi completada. Marcador entre o §20 e o §21, depois da descrição da onda (§18–§19) e antes de frequência e velocidade (§21–§22): adequado.
- fig03 (Figure 3, p. 5), 1501 × 795 px, painéis A a D, com o corte de bordas que já existe no PDF. Legenda completada (item 31). Marcador depois do §28, que descreve o cilindro e o protocolo, antes da leitura dos gráficos no §29: adequado.
- fig04 (Figure 4, p. 6), 1111 × 1079 px, painéis A e B completos. Legenda conferida, sem erro ("máximo perto de 0,2" é o número do texto; ver pendência 2). Marcador entre o §32 (eficiência prevista contra medida) e o §33 (avanço por ciclo): adequado.
- fig05 (Figure S1, p. 9), 1261 × 1048 px, esquema completo. Legenda conferida, sem erro (0,3 mm é o arredondamento da própria legenda original para 0,27 ± 0,04 mm). Marcador depois do §37, que descreve a montagem: adequado.
- fig06 (Figure S2, p. 12), 1801 × 594 px, painéis A a C completos. Legenda corrigida (item 32); a frase cortada da legenda original não foi completada. Marcador depois do §39 (testes de velocidade e profundidade): adequado.
- fig07 (Figure S3, p. 14), 1023 × 731 px, gráfico completo. Legenda corrigida (item 33). Marcador depois do §41 (sensibilidade da eficiência à razão amplitude/comprimento de onda): adequado.
- Textos alternativos conferidos contra as imagens: corretos.

## 7. Rodadas finais

Os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.612 palavras, 44 parágrafos). Depois dela, a revisão de texto levou a reportagem a 5.715 palavras e esta rodada final a 5.716; os 44 parágrafos, a ordem e a posição dos sete marcadores de figura não mudaram, e por isso os §N das seções anteriores continuam valendo.

### O que a revisão de texto mudou e a conferência dessas frases

A revisão retocou todos os 44 parágrafos: troca de palavras ("levou" → "levava em média", "Sob a superfície" → "Enterrado"), divisão de frases longas, alternância das atribuições ("os autores", "a equipe", "o grupo", "os pesquisadores", "Maladen e colegas") e explicações curtas acrescentadas (empuxo no §6, sinal ± no §11, senoide no §18, hertz no §21, arrasto no §24, integração numérica no §32, nome do programa da NSF no §3). Cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi conferido contra o PDF. Três tinham mudado de sentido e foram corrigidos:

1. §15. Estava (revisão): "intervalo em que o maior grão é 30 vezes mais largo que o menor". Ficou: "intervalo em que o maior grão tem 30 vezes o diâmetro do menor". Motivo: "N vezes mais largo" admite a leitura de 31 vezes; a conta é 3 mm ÷ 0,1 mm = 30 ("mean diameters ranging from 0.1 mm to 3 mm", p. 3).
2. §24. Estava (revisão): "O terceiro decorre da dissipação. Cada contato entre grãos consome energia, as perturbações se apagam depressa…". Ficou: "Como cada contato entre grãos consome energia, as perturbações se apagam depressa…". Motivo: a revisão desfez a relação de causa do argumento (iii), "Because grain interactions are dissipative, disturbances typically dampen in short times" (p. 5).
3. §35. Estava (revisão): "cheia de picos de tensão bem mais altos". Ficou: "cheia de picos de tensão bem acima da média". Motivo: a comparação tinha sumido; o texto fala em "peak stress significantly greater than the mean" (p. 7).

Conferidos e mantidos: §2 e §3 (datas, volume, número, páginas, bolsa PHY-0749991, afiliações de 2009; p. 1 e p. 8); §4 ("a física de 2009 não dispunha… de uma teoria de forças", coerente com "validated theories… do not exist", p. 1); §5 (cerca de 10 cm, hipótese de trabalhos anteriores sobre mandíbula e escamas, cabeça em pá; p. 3 e p. 7); §7 ("as leis que a governam estão estabelecidas" = "the rules of interaction with fluids are worked out", p. 1); §8 ("quase não têm equivalente" = "nearly nonexistent", p. 1); §11 (o parêntese sobre o ± é genérico e não dá nome à estatística, que o PDF não define para massa e comprimento; p. 3 e p. 9); §12 (φ = 0,58 e 0,62, mais de 200 pulsos; p. 9); §13 (4 milissegundos, contraste dos raios X, 30 a 35 °C; p. 9); §14 ("levava em média 672 ± 239 milissegundos"; p. 3); §15 ("até aproximadamente 10 cm/s", 0,04 g; p. 3 e p. 10); §17 (22,2 ± 3,7°, 2,1 ± 0,5 cm, a independência da compactação dita só para a profundidade; p. 3); §18 e §19 (r² > 0,85; A e λ sem mudança "during a swim"; nadadores de menos de 1 mm; p. 3); §21 e §22 (frequências, velocidades, n = 22 e 24, η = 0,54 e 0,49; p. 3–4); §24 (0,2, 2 N, 0,4 N, "grosso modo" 200 g; p. 5); §28 (1,58 cm, 1,75 cm, atrito próximo de 0,2, 0,06 N, 140 Hz, 7,62 cm, 15,24 cm, 10 cm/s; p. 11–12); §29 e §30 (cosseno, 30°, 20°, simulação preliminar, R² = 0,97, 13,84° e 12,21° da Tabela S1; p. 5–6 e p. 13); §31 a §35 (C_F ≈ C_S/2, fator 2,1, 0,4 ≤ η ≤ 0,65, A/λ ≈ 0,2, "≈ 80%", "at these slow swimming speeds", cerca de 50%; p. 6–7); §36 ("implies"); §38 a §41 (22°, 3 cm e 2 cm, fator 1,5, menos de 2%, 1,08, 1 a 30 cm/s, 10%, 1,27 a 7,62 cm, afinamento de cabeça e cauda no suplementar, razão próxima de 4, η = 0,76 e 0,65; p. 11–15); §42 (conclusão, p. 7); §43 (resumos de arXiv:0910.3248 e arXiv:1306.2065).

### Auditoria da postagem e do kit

Números, nomes, datas e citações de post-blog.md e de kit.json foram conferidos contra a reportagem e o PDF; o link do "Saiba mais" é o url_principal de fonte.json (https://doi.org/10.1126/science.1172490), a linha da revista é a da orientação editorial e as duas citações ("O animal não está se movendo num tubo"; "o mecanismo do arrasto é friccional, e não viscoso") são curtas e fiéis (p. 4 e p. 5). Correções:

1. post-blog.md, 9º parágrafo. Estava: "Para ir mais rápido, o lagarto faz mais ondulações por segundo, sem mudar a amplitude nem o comprimento de onda." Ficou: "…e a forma das curvas fica estável durante cada nado." Motivo: o artigo diz que amplitude e comprimento de onda não mudaram durante cada nado e com a compactação ("During a swim, there was no change…", p. 3), não que fiquem fixos quando o animal acelera; o modelo atribui parte da dispersão das velocidades a pequenas variações deles. A troca também tira dois termos técnicos que a postagem não explicava.
2. post-blog.md, 15º parágrafo. Estava: "avanço máximo a cada ciclo com amplitude de cerca de 0,2 comprimento de onda". Ficou: "avanço máximo a cada ciclo quando o desvio lateral do corpo chega a cerca de 0,2 da distância entre duas cristas". Motivo: termos técnicos sem explicação; o número não muda (A/λ ≈ 0,2, p. 7).
3. post-blog.md, 12º parágrafo. Estava: "uns 0,4 newton" e "equivalente ao peso de 200 gramas". Ficou: "estimada em 0,4 newton" e "equivalente ao peso de uns 200 gramas". Motivo: 2 N correspondem a 0,204 kg (seção 5), e a 0,4 N é uma estimativa do artigo (p. 5).
4. post-blog.md, fecho. Estava: "Agora ao alcance de qualquer leitor, o artigo pode servir de ponto de partida para uma ideia que o próprio grupo apontou em 2013, a de que…". Ficou: "Com a versão aberta, qualquer leitor pode consultar o trabalho que o grupo levou adiante em 2013, ao propor que o nado na areia ajude a projetar e controlar robôs ondulatórios em ambientes complexos." Motivo: a frase antiga punha o artigo de 2009 como ponto de partida de uma ideia já publicada em 2013 e especulava sobre o uso futuro; a nova diz só o que o resumo de 2013 sustenta ("guidance for the design and control of robotic undulatory locomotors in complex environments").
5. kit.json, seo.alternativos (2º). Estava: "…feito de atrito, aponta estudo". Ficou: "…aponta estudo de 2009" (73 caracteres). Motivo: sem a data, o título podia passar por notícia de estudo novo.
6. kit.json, meta_texto, 3º parágrafo. Estava: "O vídeo explica ainda por que, para esse lagarto, a areia funciona como um “fluido friccional”, em que o atrito entre os grãos…". Ficou: "…por que, segundo os autores, a areia se comporta para esse lagarto como um “fluido friccional”, em que o atrito dos grãos…". Motivo: o fluido friccional é hipótese que o artigo diz "indicada" pela concordância entre modelo e experimento, e o atrito que conta é o grão-grão e o grão-animal (p. 1 e p. 5).
7. kit.json, seo.contagem_palavras: 824 → 827 (contagem do validador depois das correções; 18 parágrafos).
8. editorial.json, estimativa_palavras: 5715 → 5716.

Conferidos sem correção: título SEO, primeiro alternativo, linha fina, meta-descrição (140 caracteres), slug, palavra-chave e secundárias (todas presentes na postagem), manchete, chamada, hashtags, briefing (posições "antes do parágrafo 1", "6" e "14" iguais às dos marcadores); tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas, sem repetição; veiculo_curto ("Science (2009)") e licenca_curta ("CC BY-NC-ND 4.0 (versão do arXiv)") presentes em fonte.json; os sete créditos com autor, ano, veículo, arXiv e licença; nenhuma legenda cita figura pelo número do artigo; nenhum caminho de máquina nem anotação de trabalho nos arquivos da pasta.

### Alterado por último sem nova conferência independente

As oito correções desta seção e as três da reportagem foram feitas nesta rodada e conferidas só por este auditor, contra o PDF, sem outra checagem depois delas.

Estado final: reportagem com 5.716 palavras, 44 parágrafos e 7 figuras; postagem com 827 palavras em 18 parágrafos no corpo e 849 palavras contando tudo o que o editor cola (corpo, intertítulo de 5 palavras, linha da revista de 14 e "Saiba mais" de 3); validadores: fonte APROVADO, figuras APROVADO, materia APROVADO, editorial APROVADO, kit APROVADO, post REPROVADO por um único ERRO (lide sem "segundo um novo estudo", exigência que contraria a orientação desta matéria; ver pendência 17), aprovado com `--sem-artigo`.

Revisão final da edição: oito achados confirmados pelos verificadores, aplicados como aprovados. (1) post-blog.md, 11º parágrafo: "Nematoides, vermes de menos de 1 milímetro, ficam em 0,25" → "Vermes nematoides de menos de 1 milímetro ficam em 0,25"; o aposto dava o tamanho como definição dos nematoides, e o artigo fala de "small (<1 mm) swimmers (for example, nematodes)" (p. 3, com o "<1" visível só na página renderizada) e de 0,25 para nematoides em fluidos de baixo Re (p. 4), como já dizia o §19 da reportagem. (2) post-blog.md, 17º parágrafo: "trocar a força de cada instante pela média falha no material compacto" → "trocar a força perpendicular instantânea pela média falha no material compacto"; a aproximação só falha para a força perpendicular na areia compacta ("a good approximation except for F_N in closely packed material", p. 7), como no §35 da reportagem. (3) post-blog.md, 10º parágrafo: "Não anda: a eficiência de onda" → "Mas a eficiência de onda"; tira um dois-pontos de revelação (SKILL, regras consolidadas, Estilo), sem mudar números nem a citação (p. 4). (4) kit.json, briefing, cena 1: "corte transversal de uma duna do Saara… com o corpo dobrado em curva de S" → "vista de cima, em perspectiva, de uma duna do Saara… com um recorte na areia que revela… o corpo dobrado para os lados em curva de S, num plano levemente inclinado em relação à superfície"; o corte visto de lado sugeria ondulação de cima para baixo, e o artigo registra ondulação lateral nos raios X dorsais, num plano a 22,2 ± 3,7° da horizontal (p. 3; legenda da Fig. 2A, p. 4; suplementar, "inclined… relative to the surface"); a cena aprovada saiu numa frase só de 73 palavras (a antiga tinha 54), e a conferência independente a partiu em duas, de 40 e 35 palavras, para respeitar o teto de 50 palavras por frase: "marrom-escuro com o corpo dobrado" → "marrom-escuro. O lagarto tem o corpo dobrado", sem tirar nenhum detalhe, como nas revisões finais de 13/12, 15/12 e 21/12. (5) figuras.json, fig01: "(Scincus scincus)" → "(*Scincus scincus*)", nome científico em itálico, como na reportagem e na ficha. (6) figuras.json, fig02: "comprimento do animal; as setas indicam" → "comprimento do animal. As setas indicam"; frase de 53 palavras partida em 30 e 23, sem trocar palavra. (7) figuras.json, fig06: "(azul, 0,58), e muda pouco quando" → "(azul, 0,58). A força muda pouco quando"; frase de 51 palavras partida em 37 e 15, com os valores conferidos na p. 12. (8) figuras.json regravado com recuo de dois espaços (estava com um), sem mudar nenhum valor (formatos.md §1); kit.json, seo.contagem_palavras: 827 → 825 (contagem do validador, 18 parágrafos). Não aplicado: a mesma marcação em itálico nas legendas fig04 e fig06 de 08-microbios-manganes-haloalcalino, que o achado (5) sugeria por coerência, porque esta rodada só mexe na 03; fica para a coordenação.

Estado final: reportagem com 5.716 palavras, 44 parágrafos e 7 figuras; postagem com 825 palavras em 18 parágrafos no corpo e 847 palavras contando tudo o que o editor cola (corpo, intertítulo de 5 palavras, linha da revista de 14 e "Saiba mais" de 3); validadores: fonte APROVADO, figuras APROVADO, materia APROVADO, editorial APROVADO, kit APROVADO, post REPROVADO por um único ERRO (lide sem "segundo um novo estudo", exigência que contraria a orientação desta matéria; ver pendência 17), aprovado com `--sem-artigo`; confere_edicao.py sem erro nem aviso na 03.
