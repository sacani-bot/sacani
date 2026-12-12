# VERIFICAÇÃO — matéria 10 (razão de isótopos do carbono em YSES 1 b) · edição de 11 de dezembro de 2026

Checagem feita em 12 de dezembro de 2026 contra o artigo completo de Spezzano et al. (arXiv:2612.15195v1, PDF de 11 páginas, aceito na Astronomy & Astrophysics), a página do arXiv, o post do Astrobiology.com e os resumos do arXiv dos trabalhos de contexto (Bohn et al. 2020a e 2020b, Zhang et al. 2021 e 2024, Hoch et al. 2025); "p. N" é a página N do PDF do arXiv e "§N" é o N-ésimo parágrafo de texto da matéria (os marcadores de figura não contam).

## 1. Quanto foi conferido

- materia.md: cerca de 315 afirmações conferidas (números, unidades, incertezas, datas, nomes, instrumentos, instituições, atribuições, relações de causa e efeito e as 20 citações entre aspas), parágrafo por parágrafo, nos 44 parágrafos.
- figuras.json: 4 legendas (cerca de 36 afirmações), comparadas com a legenda original e com a imagem; 4 créditos; 4 posições de marcador.
- editorial.json: cerca de 25 afirmações (título, linha fina, chamada, 7 fontes listadas).
- fonte.json: cerca de 25 itens (13 autores, 5 afiliações, identificadores, licença, estágio).
- Total: cerca de 400 afirmações.
- Saldo: nenhum número, unidade, data ou nome errado na matéria; 9 imprecisões corrigidas (7 no texto, 2 em legendas); 7 suavizações (5 no texto, 1 em legenda, 1 na linha fina); 2 acréscimos de completude; 1 acréscimo de contexto externo; 1 ajuste de metadado. Todas as 20 citações diretas conferem com frases existentes na fonte.
- Validadores, depois das correções: materia APROVADO (5.764 palavras, 44 parágrafos, 4 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO (4 figuras); fonte APROVADO. Maior parágrafo: 156 palavras.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §11. Estava: "A água imprime suas linhas em toda a faixa até cerca de 2,29 micrômetros." Ficou: "A água domina a absorção em toda a faixa até cerca de 2,29 micrômetros." Motivo: a seta da Fig. 1 marca a região onde a água tem "seu maior impacto", não o limite das linhas de água, que seguem além de 2,29 µm. Fonte: p. 4, legenda da Fig. 1.
2. §20. Estava: "a absorção causada por colisões entre essas moléculas". Ficou: "a absorção causada por colisões de moléculas de hidrogênio entre si e com átomos de hélio". Motivo: a absorção induzida por colisão é H₂–H₂ e H₂–He; o hélio é átomo, não molécula. Fonte: p. 3.
3. §21. Estava: "as seções de choque resultantes, que medem…, não vêm ponderadas pelas razões isotópicas da Terra". Ficou: "as seções de choque produzidas nesse caso, que medem…, não vêm ponderadas…". Motivo: a frase do artigo tem a condição "in this case" (refere-se à rotina nova de extração por isótopo); sem ela, a afirmação parecia geral. Fonte: p. 3.
4. §22. Estava: "velocidade radial (o movimento do sistema na direção da Terra)". Ficou: "velocidade radial (o movimento de aproximação ou afastamento em relação à Terra)". Motivo: velocidade radial é o movimento ao longo da linha de visada, nos dois sentidos. Fonte: p. 4 (definição: contexto).
5. §23. Estava: "dois instrumentos de resolução parecida, 4.500 e 4.000, na mesma faixa do espectro". Ficou: "…em faixas do espectro que se sobrepõem". Motivo: o artigo fala em "overlapping spectroscopic bands"; o GRAVITY cobre 1,98–2,40 µm e o SINFONI, na Fig. 1, cerca de 2,09–2,45 µm. Fonte: p. 4 e Fig. 1.
6. §37. Estava: "A cobertura usada em 2024 para detectar o ¹³CO…". Ficou: "A cobertura usada no estudo de 2024 para detectar o ¹³CO…". Motivo: as observações do CRIRES+ são de 2023; 2024 é o ano do artigo de Zhang et al. Fonte: p. 5 ("CRIRES+ observations of the target in 2023") e p. 7.
7. §39. Estava: "Jensen e colegas acharam de 20 a 30 numa amostra de núcleos". Ficou: "Jensen e colegas acharam valores de apenas 20 a 30 numa amostra de núcleos". Motivo: o artigo diz "as low as 20-30", ou seja, os menores valores da amostra, não a faixa inteira. Fonte: p. 2.
8. figuras.json, fig01. Estava: "A água domina a metade esquerda, o monóxido de carbono comum cava os degraus depois de 2,29 micrômetros,". Ficou: "A água domina até cerca de 2,29 micrômetros, o monóxido de carbono comum cava os degraus a partir daí,". Motivo: a seta da água vai de 1,98 a cerca de 2,285 µm, perto de dois terços do eixo, não metade. Fonte: p. 4, Fig. 1.
9. figuras.json, fig02. Estava: "Os histogramas da esquerda mostram os valores mais prováveis de massa, raio, … e altura das nuvens;" e "a linha cinza marca o valor terrestre, longe dos picos." Ficou: "…mostram a distribuição dos valores plausíveis de massa, raio, … e altura do topo das nuvens (o primeiro bloco aparece em duas versões, com e sem nuvens irregulares);" e "…longe dos picos, e a preta, o resultado de 2021." Motivo: os histogramas são distribuições a posteriori, não valores únicos; o parâmetro é a pressão do topo da nuvem; o bloco "Joint fit" tem duas fileiras; a legenda original cita também a linha de Zhang et al. (2021). Fonte: p. 5, Fig. 2.

### Suavização

10. §1. Estava: "No Sol e nos planetas que giram em torno dele, a proporção é de uma em cada 90." Ficou: "…a proporção fica perto de uma em cada 90." Motivo: 89 é o valor de referência global do Sistema Solar, "aproximadamente constante", não uma medida igual em cada corpo. Fonte: p. 1–2 e p. 6 ("canonical bulk Solar System value of 89").
11. §3. Estava: "O resultado confirma um valor baixo medido em 2021 com o espectrógrafo SINFONI, também do ESO." Ficou: "O resultado, que combina os dados novos com os do espectrógrafo SINFONI, também do ESO, reforça o valor baixo medido com esse instrumento em 2021." Motivo: o valor de 39 vem do ajuste conjunto GRAVITY + SINFONI, que usa os mesmos dados do SINFONI de 2021; o artigo fala em resultado "consistente" que "sustenta a robustez" da razão baixa, não em confirmação. O GRAVITY sozinho dá 26 (+16/−10), compatível só dentro das barras de 90%. Fonte: p. 1, 4, 5 e 6.
12. editorial.json, linha_fina. Estava: "…em YSES 1 b confirma dado de 2021 e contraria medida de 2024". Ficou: "…em YSES 1 b reforça dado de 2021 e contraria medida de 2024". Motivo: o mesmo do item 11.
13. §24. Estava: "A explicação está numa confusão entre a área que emite, que depende do raio, e a intensidade, que depende da atmosfera." Ficou: "Segundo os autores, a discrepância pode nascer de uma confusão entre a área que emite, que depende do raio, e a intensidade, que depende da atmosfera, quando se modela o fluxo absoluto de um objeto que aparece como um ponto." Motivo: o artigo diz que correlações "podem surgir" ("can arise") dessa degenerescência; não afirma que é a explicação. Fonte: p. 5.
14. §30. Estava: "Uma verificação independente veio da correlação cruzada". Ficou: "Uma verificação por outro método veio da correlação cruzada". Motivo: a correlação cruzada usa os mesmos espectros; é outro método, não um conjunto de dados independente. O artigo a apresenta como teste de robustez de poder "consideravelmente menor". Fonte: p. 6 e p. 11.
15. figuras.json, fig04. Estava: "Um teste independente, a correlação cruzada:". Ficou: "Um teste complementar, a correlação cruzada:". Motivo: o mesmo do item 14.
16. §33. Estava: "sinal de que o espectro, sozinho, não pesa o planeta." Ficou: "sinal de que o espectro, sozinho, mal consegue pesar o planeta." Motivo: o artigo diz que as massas a posteriori "em grande parte seguem" as hipóteses iniciais; o posterior (15,6 ± 1,5) é mais estreito que a hipótese (14 ± 3), então o espectro restringe a massa um pouco, não nada. Fonte: p. 6 e Tabela 3, p. 10.

### Completude

17. §15. Acrescentado ao fim do parágrafo: "O tempo de coerência, intervalo em que a turbulência do ar fica praticamente congelada, oscilou entre cerca de 2 e 7 milissegundos ao longo das seis noites." Motivo: a coluna τ₀ da Tabela 1 (1,98 a 6,96 ms; cerca de 2,26 ms na noite de 23 de junho, com medida incerta) era o único dado das condições de observação que faltava. Fonte: Tabela 1, p. 4.
18. §39. Estava: "…só foi relatada em 2026, segundo o artigo, no Júpiter quente WASP-39 b." Ficou: "…no Júpiter quente WASP-39 b, por Gruebel e colegas, num trabalho ainda disponível só no arXiv." Motivo: a lista de referências dá Gruebel et al. 2026 como preprint (arXiv:2607.19579); o leitor precisa saber que essa primeira evidência ainda não passou por revista. Fonte: p. 2 e p. 9.

### Contexto externo acrescentado

19. §15. A definição de tempo de coerência ("intervalo em que a turbulência do ar fica praticamente congelada") não está no artigo; é definição padrão de óptica atmosférica, de confiança alta.

### Metadados

20. editorial.json: estimativa_palavras regravada de 5676 para 5764, o número do validador depois das correções.
21. fonte.json, figuras.json (créditos) e editorial.json (fontes): conferidos sem alteração. Autores, ordem, afiliações, arXiv 2612.15195v1, data de envio (9 de dezembro de 2026), comentário "Accepted for publication in A&A", DOI do arXiv 10.48550/arXiv.2612.15195 e licença CC BY 4.0 conferem com o PDF (p. 1) e com a página do arXiv.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, confirmado no resumo do arXiv do trabalho citado:

1. §5: YSES 1 também catalogada como TYC 8998-760-1 (resumos de Bohn et al. 2020a, 2020b e Zhang et al. 2024).
2. §5: massa da estrela de 1,00 ± 0,02 massa solar no estudo de descoberta e filiação ao subgrupo Lower Centaurus-Crux da associação Escorpião-Centauro (resumos de Bohn et al. 2020a, MNRAS 492, 431, e 2020b).
3. §6: levantamento YSES com 70 estrelas jovens de massa solar, descoberta feita com o SPHERE/IRDIS no VLT (resumo de Bohn et al. 2020a); "primeiro sistema multiplanetário fotografado diretamente em torno de um análogo solar jovem" (resumo de Bohn et al. 2020b, ApJL 898, L16).
4. §7: o James Webb registrou nuvens de silicato em YSES 1 c e emissão de silicato de um disco circumplanetário em torno de YSES 1 b (resumo de Hoch et al. 2025, Nature 643, 938–942). O PDF não cita esse trabalho.
5. §35: na Nature de 2021, Zhang et al. detectaram o ¹³CO com significância acima de 6 sigmas, razão de 31 (+17/−10) a 90% de confiança, e, por o planeta estar a mais de 160 au, além da linha de neve do CO, postularam acreção de gelos enriquecidos em ¹³C (resumo de Zhang et al. 2021). O PDF dá só "∼30".
6. §36: levantamento ESO SupJup e significância de 12,6 sigmas do ¹³CO com o CRIRES+ (resumo de Zhang et al. 2024, AJ 168, 246).

Confiança alta, conhecimento consolidado (conferido pela checagem, sem busca):

7. §1: Cerro Paranal, no deserto do Atacama.
8. §5, §6, §14, §17, §19, §33: equivalências de parsec (3,26 anos-luz), unidade astronômica, segundo de arco (1/3.600 de grau), nanômetro, bar (cerca da pressão ao nível do mar) e kelvin (zero absoluto a −273 °C); idade do Sol (4,6 bilhões de anos); Netuno a cerca de 30,1 au do Sol.
9. §6: VLT como conjunto de quatro grandes telescópios do ESO no Chile.
10. §7: definição de exoplaneta; métodos de trânsito e de velocidade radial; imagem direta favorecida em gigantes jovens e afastados; James Webb operado pela NASA com as agências espaciais europeia e canadense.
11. §8 e §9: prótons e nêutrons do carbono-12 e do carbono-13; 98,9% e 1,1% na Terra; carbono-14 radioativo; definição de isotopólogo e de espectro; linhas do isotopólogo mais pesado deslocadas para comprimentos de onda maiores (coerente com a Fig. 1).
12. §10: explicação física dos dois mecanismos que o artigo nomeia (energia de ponto zero menor no isotopólogo pesado; autoblindagem do ¹²CO contra o ultravioleta).
13. §11: "cabeças de banda" do CO.
14. §13: princípio da interferometria; linhas de base de até cerca de 130 m entre os telescópios principais do VLTI; GRAVITY construído por consórcio liderado pelo MPE; órbitas de estrelas em torno do buraco negro central; Nobel de Física de 2020 dividido por Reinhard Genzel.
15. §14: no modo de campo duplo, a estrela brilhante serve de referência e o planeta é observado em canal separado.
16. §17: banda K como janela de transparência da atmosfera terrestre; R = λ/Δλ.
17. §18 e §22: explicação do *retrieval* e da amostragem aninhada (pontos piores trocados por melhores).
18. §19: definição de metalicidade ("metais" para os astrônomos).
19. §25: qui-quadrado reduzido igual a 1 quando modelo e dados concordam no nível das barras de erro.
20. §26 e §27: leitura do fator de Bayes (e elevado a Δ ln E) como razão de preferência, supondo chances iguais de partida.
21. §32: planetas gigantes jovens esfriam com o tempo (mais velho, mais massa para o mesmo brilho); fusão de deutério acima de cerca de 13 massas de Júpiter como critério usual de anã marrom; THYME usa o satélite TESS, da NASA.
22. §35: Júpiter quente como gigante gasoso muito próximo da estrela.
23. §36 a §38: SINFONI e CRIRES+ como espectrógrafos do VLT; GRAVITY+ como versão modernizada do GRAVITY.
24. §40: linhas de neve da água (cerca de 150 K) e do CO (cerca de 20 K).
25. §42: a fotossíntese prefere o carbono-12.
26. §44: perto de 1 átomo em cada 90 de carbono do corpo humano é carbono-13.

Confiança média:

27. §44: em 1717, "o ouro de Minas Gerais seguia em navios para Lisboa". O ciclo do ouro e as remessas a Lisboa nessa época são fato histórico consolidado; a capitania de Minas Gerais só foi criada em 1720, mas a região já era chamada de Minas Gerais. Não houve busca para confirmar.

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo: os itens 1 a 6 da seção 3 foram conferidos nos resumos das páginas do arXiv, não no texto completo dos artigos. Não houve busca na web nesta etapa, e nenhum endereço foi tentado.
2. Valores lidos em gráficos, apresentados na matéria como leitura da reportagem: §11 (eixo de 1,98 a 2,45 µm; água até cerca de 2,29 µm; linhas mais fortes do ¹³CO perto de 2,35 e 2,38 µm, na Fig. 1); §26 (picos da fração de ¹³CO longe da linha terrestre, na Fig. 2); §33 (de 1.000 a 1.800 K no alto da atmosfera e de 2.700 a 3.500 K perto de 10 bar, nas Figs. 2 e 3). A leitura de temperatura foi conferida por conta (seção 5, item 19) com os parâmetros das Tabelas 2 e 3: medianas de cerca de 970 a 1.780 K a 0,001 bar e de cerca de 2.790 a 3.440 K a 10 bar nos ajustes conjuntos.
3. Inconsistência da fonte (resolução): o resumo chama R = 4.000 de "alta resolução"; o Apêndice A chama R ∼ 4.000 de "resolução média". A matéria segue o apêndice (§17, §31).
4. Inconsistência da fonte (Tabela 2, p. 8): nas colunas "Joint-VMR patchy clouds" e "Joint-VMR cloudy", os valores −1,597 e −1,598 estão impressos na linha "log VMR_H₂O" e a linha "log δ¹³CO" mostra reticências; pela Tabela 3 e pela ordem de grandeza, são valores de δ¹³CO deslocados de linha. Na química livre, VMR de H₂O e de CO aparecem iguais para GRAVITY e SINFONI (provável valor compartilhado impresso duas vezes). A matéria usa −1,60 do texto e −1,595 da química livre.
5. Inconsistências menores da fonte, sem efeito na matéria: números das figuras e das tabelas diferem na última casa (por exemplo, massa 15,5 na Fig. 3 e 15,6 na Tabela 3; 22,3 +1,9/−1,9 e +2,0/−2,0); a discrepância de raio "de cerca de 25%" corresponde a 24% em relação a 1,778 RJup; a diferença de C/O "de 1,6 sigma" sai dos valores da Tabela 2 (0,538 e 0,493), mas com os valores arredondados do texto (0,54 ± 0,02 e 0,49 ± 0,01) daria 2,2 sigmas; o fator de escala de erro "de cerca de 13%" corresponde a 14% pela Tabela 3 (log Sσ = 0,056); as referências GRAVITY Collaboration 2020a e 2020b têm dados idênticos (A&A 633, A110).
6. Dados da fonte que o artigo não comenta e a matéria não usa: no ajuste totalmente independente, o GRAVITY dá C/O = 0,676 ± 0,030 (o texto só discute 0,54 e 0,49); as velocidades radiais diferem muito entre os instrumentos (cerca de 21,7 km/s no GRAVITY e −0,7 km/s no SINFONI), sem explicação no artigo.
7. Atribuição: o artigo não diz quem converteu a idade de 27 milhões de anos na massa de 21,8 ± 3 MJup; a Tabela 3 atribui essa hipótese a Wood et al. (2023). A matéria (§32) diz só "A idade maior leva a…".
8. Estágio de publicação: aceito na Astronomy & Astrophysics, conferido na versão v1 do arXiv (enviada em 9 de dezembro de 2026; PDF "A&A proofs" datado de 10 de dezembro de 2026). Ainda sem volume, páginas e DOI da revista; o DOI do arXiv aparecia como "pending registration" na página. Números e frases podem mudar na versão final.
9. Trabalhos citados ainda em preprint: Gruebel et al. 2026 (HDO em WASP-39 b, arXiv:2607.19579), §39.
10. Licença e direitos: CC BY 4.0, conferida no link de licença da página do arXiv; as 4 figuras são do próprio artigo; crédito no formato da ficha.
11. Contagem de figuras: a ficha fala em "3 figuras"; o PDF tem 3 no corpo e 1 no apêndice (Fig. A.1), e as 4 entram, seguindo a regra de usar todas as figuras da fonte.
12. Inferências da redação, sinalizadas no texto como contas ou leitura da reportagem: 2,3 vezes e 1,7 vez mais carbono-13 (§3); preferência "da ordem de 10 bilhões para um" e "cerca de seis para um" (§26, §27), que tratam o fator de Bayes como razão de chances com chances iguais de partida; luz que partiu "por volta de 1717" (§44); comparações da moeda (§14) e do dia comprimido (§5). Também é leitura da redação a frase "a medida trata da formação do planeta" (§42), coerente com o artigo.
13. Prenome da primeira autora (Silvia) vem do registro de submissão do arXiv; o PDF dá só iniciais.
14. Versão conferida: arXiv:2612.15195v1.
15. Numeração e inferências depois da revisão de texto (acrescentado na auditoria final, seção 7): na versão final, o antigo §39 virou dois parágrafos, e os números citados acima a partir do §40 correspondem ao parágrafo seguinte (o §42 do item 12 é hoje o §43, com a redação "o interesse da medida está na formação do planeta"; o §44 é hoje o §45). A revisão trouxe duas inferências novas da redação, conferidas e mantidas por estarem em tom de hipótese: "E ali a formação talvez nem tenha terminado" (§7, apoiada no disco circumplanetário relatado por Hoch et al. 2025, conferido só no resumo) e "o material que forma um planeta pode chegar com assinaturas bem distintas" (§40, síntese da p. 2 do artigo).
16. Margem da postagem: o total com intertítulo, linha da revista e "Saiba mais" é de 844 palavras, a 6 do teto de 850; qualquer acréscimo pede corte equivalente.
17. dossie.md é documento de apuração, anterior à checagem, e mantém redações que a matéria abandonou (por exemplo, "confirmando o resultado do SINFONI", trocado na matéria por "reforça"); o texto publicável é o da matéria, da postagem e do kit.

## 5. Contas refeitas

1. Distância: 94,2 pc × 3,2616 anos-luz/pc = 307,2 anos-luz → "cerca de 307" e "pouco mais de 300" (§1, §5). Certo.
2. Idade comprimida: 17 milhões ÷ 4,6 bilhões × 1.440 minutos = 5,32 minutos → "pouco mais de cinco minutos" (§5). Certo.
3. Netuno: 160 au ÷ 30,07 au = 5,32 → "5,3 vezes" (§6). Certo.
4. Moeda: 0,025 m ÷ 3.000 m = 8,33 × 10⁻⁶ radiano; × 206.265 segundos de arco por radiano = 1,72 segundo de arco → "moeda de 25 milímetros vista a três quilômetros" para 1,7″ (§14). Certo.
5. Integração: 6 + 2 + 6 + 4 + 6 + 12 = 36 exposições; 36 × 4 quadros × 100 s = 14.400 s = 4,0 horas (§15). Certo.
6. Resolução: 2.200 nm ÷ 4.000 = 0,55 nm; 299.792 km/s ÷ 4.000 = 74,9 km/s → "75 km/s". 2.200 nm ÷ 100.000 = 0,022 nm; 299.792 ÷ 100.000 = 3,0 km/s (§17). Certo.
7. Enriquecimento: 89 ÷ 39 = 2,28 → "cerca de 2,3 vezes"; 66 ÷ 39 = 1,69 → "1,7 vez" (§3). Certo.
8. Frações: razão 39 → 1 ÷ (1 + 39) = 1/40 = 2,5% → "uma em cada 40"; razão 89 → 1/90 = 1,1% → "uma em cada 90" (§1, §44). Certo.
9. Escala logarítmica: log₁₀(1/90) = −1,954 → "cerca de −1,95"; log₁₀(1/40) = −1,602 → "cerca de −1,60" (§21). Volta: δ = 10^−1,61 = 0,0246 → (1 − δ)/δ = 39,7 ≈ 40; 10^−1,44 → 26,5 ≈ 26; 10^−1,60 → 38,8 ≈ 39. Os valores de razão citados do artigo conferem com as frações logarítmicas.
10. Evidência bayesiana: e^23,2 = 1,19 × 10¹⁰ → "da ordem de 10 bilhões para um"; e^1,85 = 6,36 → "cerca de seis para um" (§26, §27). Certo.
11. Raio: 1,799 RJup × 71.492 km (raio equatorial de Júpiter) = 128.614 km → "quase 130 mil quilômetros" (§27). Com o raio médio de Júpiter (69.911 km), 125.770 km; a expressão "quase 130 mil" vale nos dois casos.
12. Massa: 14 MJup × 317,83 massas terrestres = 4.449,6 → "cerca de 4.450" (§32). Certo.
13. Química livre: 10^−3,409 = 3,90 × 10⁻⁴ → 3,9 moléculas de água por 10 mil; 10^−3,360 = 4,37 × 10⁻⁴ → 4,4 de CO por 10 mil → "cerca de quatro e quatro" (§29). Certo.
14. Luz: 2024 − 307 anos = 1717 (§44). Certo.
15. Raio entre instrumentos: 2,200 − 1,778 = 0,422 RJup; 0,422 ÷ 1,778 = 23,7% (o artigo diz "cerca de 25%"; a matéria repete o artigo).
16. C/O: (0,538 − 0,493) ÷ √(0,0235² + 0,0135²) = 0,045 ÷ 0,0271 = 1,66 sigma, como no artigo; com os valores arredondados do texto, 0,05 ÷ √(0,02² + 0,01²) = 2,24 sigmas (pendência 5).
17. Escala de erro: 10^0,056 = 1,138, ou cerca de 14% (o artigo diz "cerca de 13%"; a matéria repete o artigo).
18. Deutério: D/H ∼ 10⁻⁵ = 1 átomo para cada 100 mil de hidrogênio (§39). Certo. Carbono terrestre: 1,1% → 1 em cada 91 (§8, §44). Certo.
19. Temperaturas (conferência da leitura do §33): com o perfil paramétrico de Madhusudhan & Seager adotado pelo artigo e os parâmetros das Tabelas 2 e 3 (P₀ = 10⁻⁸ bar), a 0,001 bar: GRAVITY 1.029 K e SINFONI 1.781 K (hipótese de massa de Bohn), GRAVITY 973 K e SINFONI 1.783 K (hipótese de Wood); a 10 bar: GRAVITY 3.153 K e SINFONI 3.438 K (Bohn), GRAVITY 2.794 K e SINFONI 3.397 K (Wood). A leitura "de 1.000 a 1.800 K" e "de 2.700 a 3.500 K perto de 10 bar" é compatível, contando as faixas de incerteza dos gráficos.

## 6. Figuras

- fig01 (Fig. 1, p. 4; espectro na banda K): a legenda confere com a original e com a imagem (círculos verdes do GRAVITY, vermelhos do SINFONI, curvas azuis do ajuste, faixas cinza do ¹³CO). Corrigido "metade esquerda" (item 8). A diferença de nível entre as séries confere: a figura mostra o GRAVITY antes do fator de 1,53 (cerca de 0,55 contra 0,85 × 10⁻¹⁵ W m⁻² µm⁻¹). Marcador logo depois do §11, que descreve o espectro: posição correta.
- fig02 (Fig. 2, p. 5; resultados das configurações de análise): a legenda confere com a imagem (azul comum, verde GRAVITY, vermelho SINFONI; água em amarelo e CO em roxo; perfis de temperatura). Corrigidos "valores mais prováveis", "altura das nuvens", a omissão das duas fileiras do primeiro bloco e a omissão da linha preta de 2021 (item 9). Marcador entre o §24 (resultados de cada instrumento sozinho, última faixa do painel) e o §25 (ajustes conjuntos, "nas faixas superiores do painel"): posição correta.
- fig03 (Fig. 3, p. 6; teste das duas hipóteses de massa): a legenda confere; a segunda série, que a legenda original chama de preta, aparece em cinza-escuro na imagem, e a legenda em português diz "em cinza", como se vê. A associação de 14 MJup à idade de 17 milhões de anos confere com o resumo de Bohn et al. 2020a (idade de 16,7 ± 1,4 milhões de anos). Marcador logo depois do §33, que trata do teste de massa: posição correta.
- fig04 (Fig. A.1, p. 11; correlação cruzada): a legenda confere com a original e com a imagem (SINFONI à esquerda, GRAVITY à direita; ¹²CO em cima, ¹³CO embaixo; pico nítido do ¹²CO em zero nos dois; pico do ¹³CO em zero no SINFONI cercado de picos de ruído de altura parecida; nenhum pico identificável no GRAVITY). Trocado "independente" por "complementar" (item 15). Marcador entre o §30 (método e resultado da correlação cruzada) e o §31 (comentário dos autores sobre ela): posição correta.
- Créditos: os 4 seguem o formato da ficha, "Crédito: Spezzano et al. (2026), Astronomy & Astrophysics (aceito), arXiv:2612.15195 · CC BY 4.0". Nenhuma legenda cita outra figura pelo número do artigo.

## 7. Rodadas finais

Auditoria final feita em 12 de dezembro de 2026, depois da revisão de texto e do pacote de divulgação, contra o mesmo PDF (arXiv:2612.15195v1).

### Numeração

Os números de parágrafo (§N), as contagens (5.764 palavras, 44 parágrafos) e as posições citadas nas seções 1 a 6 são os da versão conferida na checagem, anterior à revisão de texto. A revisão dividiu o antigo §39 (isótopos nas regiões de formação de estrelas) em dois parágrafos. Do §1 ao §39 a numeração não mudou; do §40 em diante, cada número das seções anteriores corresponde ao seguinte na versão final (o antigo §40 é hoje o §41, e assim por diante, até o fechamento, hoje §45).

### O que a revisão de texto mudou e a conferência dessas frases

- A revisão reescreveu cerca de 167 frases, em todos os parágrafos: ordem das orações, verbos de atribuição, analogias e cortes de "cerca de". Também acrescentou explicações (erro sistemático, sigma e os 68%, definição de R, escala logarítmica do δ¹³CO, distância projetada, quimiossíntese, raios cósmicos, anã marrom), dividiu frases longas e criou poucas frases novas. As 20 citações diretas ficaram intactas; mudaram só os verbos que as introduzem.
- Conferência: comparei frase a frase a cópia anterior à revisão com a matéria final e conferi contra o PDF cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza. Números, unidades, nomes, datas e citações continuam conferindo. Duas frases tinham mudado de sentido e foram corrigidas:
  1. §37. Estava: "somavam por volta de 0,20 micrômetro, menos da metade do intervalo". Ficou: "somavam por volta de 0,20 micrômetro, mais ou menos a metade do intervalo". Motivo: o artigo dá "∼0,20 µm" de um intervalo de "∼0,4 µm" (2,064 a 2,472 µm, ou 0,408 µm); "menos da metade" é uma precisão que a fonte não sustenta. Fonte: p. 7.
  2. §26. Estava: "Para confirmar a presença do carbono-13, os autores compararam modelos". Ficou: "Para testar se o carbono-13 está mesmo lá, os autores compararam modelos". Motivo: a comparação de evidências é o teste da detecção, não uma confirmação dada de antemão, e o artigo ressalva "dados os priors adotados para este modelo". Fonte: p. 5.
- Trechos novos ou alterados conferidos e mantidos: §3, "medida publicada em 2024" (observações de 2023, artigo de 2024; p. 5 e 6); §5, a filiação contestada "com consequências para a massa atribuída ao planeta" (Wood et al. 2023, p. 6); §6, "São distâncias projetadas no céu, que podem ser menores que as reais" (o artigo diz "projected distance", p. 2; a explicação é contexto da redação e está correta, porque a distância projetada nunca passa da real); §7, "E ali a formação talvez nem tenha terminado" (inferência em tom de hipótese, apoiada no disco circumplanetário de Hoch et al. 2025, resumo do arXiv); §13, Genzel "um dos ganhadores do Nobel de Física de 2020"; §17, definição de R e equivalência Doppler (seção 5, item 6); §19, "10⁻⁸ bar, um centésimo de milionésimo de bar"; §21, "−1 significa um décimo e −2, um centésimo"; §23, "o intervalo de 1 sigma concentra 68% da probabilidade" (68,3%); §30, "altura próxima da esperada, cercado por picos de ruído de tamanho parecido" ("about the predicted height but with noise peaks of comparable amplitude", p. 11); §33, "escala logarítmica em que zero equivale ao Sol" ([M/H]); §36, "levantamento ESO SupJup, dedicado a super-Júpiteres" (resumo do arXiv de Zhang et al. 2024), "observações do sistema feitas em 2023" (p. 5) e "25 vezes a do GRAVITY" (100.000 ÷ 4.000); §37, "deixavam lacunas entre si" (leitura de "covering only ∼0.20 µm of this span", p. 7); §38, "variação de brilho ainda não confirmada" ("tentative", p. 7); §40, parágrafo novo com a frase "o material que forma um planeta pode chegar com assinaturas bem distintas, conforme a idade do ambiente, a radiação que recebeu e a região de onde saiu" (síntese da redação, coerente com a p. 2: a razão varia com o tempo e com a ionização por raios cósmicos, as variações podem ser herdadas e mudam mais de quatro vezes no disco de TW Hya); §41, "Na amostra analisada por Hoch e colegas" (p. 2, "see Figure 12 in Hoch et al. 2023"); §44, "O artigo pede que se amplie a amostra […] e que se volte aos alvos já observados com o mesmo instrumento" (p. 2, "larger statistical sample"; p. 6, "repeated observations with the same instrument at different times").
- Cortes de "cerca de" (1,7 segundo de arco, 2,3 vezes, 98,9%, 307 anos-luz, entre outros) deixaram valores que continuam arredondamentos corretos. As contas do §14 ("feitas as contas"), do §17 ("Feita a conta"), do §27 ("convertido") e do §32 ("em números redondos") deixaram de dizer "pelas contas da reportagem"; as contas estão certas (seção 5) e o texto ainda as apresenta como conversões. Mantido.
- Legendas e editorial: figuras.json e editorial.json também foram regravados depois da checagem. Reli as quatro legendas contra as imagens e as legendas originais (na fig03, as linhas "Earth", cinza, e "Z2021", preta, conferem na imagem) e o título, a linha fina e a chamada do editorial. Nenhuma mudança de sentido.

### Auditoria da postagem e do kit

Conferi cada número, nome, data e citação de post-blog.md e kit.json (título SEO, alternativos, linha fina, meta-descrição, chamada, manchete, os três parágrafos do meta-texto e o briefing) contra a matéria e o PDF. Correções:

1. post-blog.md, 2º parágrafo. Estava: "…no disco de gás e poeira em que nasceu. Lá, uma em cada 40 moléculas de monóxido de carbono leva o átomo pesado". Ficou: "…em que nasceu. Em YSES 1 b, uma em cada 40 moléculas…". Motivo: pela posição, "Lá" remetia ao disco natal, mas a proporção de 1 em 40 é a medida na atmosfera do planeta.
2. post-blog.md, 9º parágrafo. Estava: "em resolução média, de 4.000". Ficou: "com resolução de 4.000, nível médio de detalhe". Motivo: o termo resolução aparecia sem explicação.
3. kit.json, seo.titulo. Estava: aspas retas em 'carbono pesado'. Ficou: aspas curvas, “carbono pesado”.
4. kit.json, meta_texto, 2º parágrafo. Estava: "lá, uma em cada 40 moléculas leva carbono-13". Ficou: "no planeta, uma em cada 40 moléculas leva carbono-13". Motivo: clareza, como no item 1.
5. fonte.json. Aspas e apóstrofo retos em "Laboratoire d'Instrumentation" e em "Accepted for publication in A&A" (observações) trocados por curvos.
6. Contagens: editorial.json, estimativa_palavras de 6195 para 6199; kit.json, seo.contagem_palavras de 815 para 821 (contagem_paragrafos segue 17), os números do validador depois das correções.

Conferido sem mudança: lide com "segundo um novo estudo"; estágio "aceito para publicação", sem "publicado na A&A", em todos os arquivos; linha da revista igual à da ficha; "Saiba mais" com https://doi.org/10.48550/arXiv.2612.15195, o mesmo doi_arxiv de fonte.json; as duas citações da postagem (“oferece uma visão nova da formação de planetas” e “permanece incerta”) traduzem frases da p. 7; "pouco mais de seis para um" é a conversão de Δ ln E = 1,85 (seção 5, item 10); "mais que o dobro" (chamada, manchete e um título alternativo) corresponde a 89 ÷ 39 = 2,3, valor central; 39 (+7/−6), 26, 40, 31, 88 ± 13, 66 ± 5, 100.000, 25 vezes, 0,20 micrômetro, 1,7 segundo de arco, 307 anos-luz, 17 milhões de anos, 14 massas de Júpiter, 160 au, 5,3 vezes Netuno, 13 autores, seis noites, quatro horas e 8,2 metros conferem; 12CO e 13CO por extenso na primeira menção, sem sobrescritos nem asteriscos; palavra-chave e as quatro secundárias estão no texto; aspas curvas em toda a postagem e no kit; briefing com imagens antes dos parágrafos 1, 6 e 15, conferido.

### Coerência dos metadados

tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas: 30 itens, todos em maiúsculas, sem repetição. veiculo_curto ("Astronomy & Astrophysics (aceito)") e licenca_curta ("CC BY 4.0") presentes e publicáveis. Os 4 créditos seguem o formato da ficha, com autor, ano, veículo e estágio e licença. Nenhuma legenda em português cita figura pelo número do artigo. Nenhum caminho de máquina nem anotação de trabalho nos arquivos da pasta, inclusive nos metadados das quatro PNG.

### Alterado por último sem nova conferência independente

As correções desta seção (2 frases da matéria, 2 da postagem, 2 do kit, as aspas de fonte.json e as contagens) foram feitas e conferidas pelo próprio auditor, sem segunda leitura.

Estado final: reportagem com 6.199 palavras, 45 parágrafos e 4 figuras; corpo da postagem com 821 palavras e 17 parágrafos; total da postagem de 844 palavras, contando intertítulo (4), linha da revista (16) e "Saiba mais" (3); validadores fonte, figuras, materia, editorial, kit e post: APROVADO, 0 erro e 0 aviso cada.

Revisão final da edição: (1) editorial.json, titulo: "tem mais carbono-13 que o Sistema Solar, indica medida" → "tem proporção de carbono-13 acima da solar, indica medida" (108 caracteres), porque ao pé da letra comparava quantidades absolutas e a fonte compara razões, 39 contra 89 (resumo, p. 1; "significant enrichment in 13C compared with the bulk Solar System composition", p. 6); das duas versões propostas, ficou a escolhida pela coordenação, e a outra ("é mais rico em carbono-13 que o Sistema Solar, indica medida do GRAVITY no Chile") não foi usada. (2) materia.md, §6 e §35: "(au, a distância média…)", "320 au" e "160 au" → "(UA, a distância média…)", "320 UA" e "160 UA", a mesma sigla da matéria 05 desta edição (p. 3 traz "160 au and 320 au"); a contagem não muda. (3) post-blog.md, 4º parágrafo: "tem 17 milhões de anos: se a idade do Sol coubesse num dia, a dela duraria pouco mais de cinco minutos. O planeta, de cerca de 14 massas de Júpiter," → "tem 17 milhões de anos, embora uma análise de 2023 sugira 27 milhões. Com a idade maior, a massa estimada do planeta sobe de cerca de 14 para 21,8 massas de Júpiter. Ele", porque a postagem cravava idade e massa que o artigo dá como contestadas (Wood et al. 2023, MELANGE-4, 27 milhões de anos e 21,8 ± 3 massas de Júpiter, p. 6; priors da Tabela 3, p. 10), como já fazem os §5 e §32 da reportagem; a comparação do dia saiu porque dependia da idade contestada. (4) post-blog.md, 16º parágrafo: "diante de um modelo com a proporção terrestre, a vantagem do carbono-13 extra fica em pouco mais de seis para um. Nuvens e a evolução da atmosfera também mexem" → "contra um modelo com a proporção terrestre, a vantagem do carbono-13 extra, pelas contas da reportagem, fica pouco acima de seis para um. Nuvens e a evolução atmosférica mexem", porque o seis para um é conta da redação (e^1,85 = 6,36, seção 5, item 10) sobre o Δ ln E = 1,85 do artigo (p. 5) e ia sem atribuição; os outros cortes mantêm o parágrafo em 51 palavras e o total abaixo de 850. A outra correção proposta para o mesmo trecho (trocar o número pela classificação do artigo, "de positiva a substancial") não foi usada: a atribuição resolve o problema, mantém o número, como pede o prompt 03, e era a alternativa aceita pelo próprio achado; a classificação do artigo segue no §27 da reportagem. (5) kit.json, seo.titulo: “carbono pesado” → 'carbono pesado', o que desfaz o item 3 da auditoria acima, porque o prompt 03 e formatos.md §9 pedem a analogia do título SEO entre aspas simples retas (as aspas curvas valem para o corpo da postagem; com isso, o "aspas curvas em toda a postagem e no kit" acima passa a excetuar o título SEO); 66 caracteres. (6) figuras.json, fig02, legenda_pt: "nuvens irregulares); azul indica" → "nuvens irregulares). Azul indica", frase de 51 palavras dividida em 41 e 10, sem trocar palavra (Fig. 2, p. 5). (7) editorial.json, fonte.json, figuras.json e kit.json regravados com recuo de dois espaços e quebra de linha no fim (formatos.md §1), sem mudar valor. (8) Contagens: kit.json, seo.contagem_palavras de 821 para 824 (contagem_paragrafos segue 17); editorial.json, estimativa_palavras segue 6199. O olho da capa (edicao.json) é da coordenação e já usa a forma de proporção e a grafia YSES 1 b.

Estado final: reportagem com 6.199 palavras, 45 parágrafos e 4 figuras; corpo da postagem com 824 palavras e 17 parágrafos; total da postagem de 847 palavras, contando intertítulo (4), linha da revista (16) e "Saiba mais" (3); validadores fonte, figuras, materia, editorial, kit e post: APROVADO, 0 erro e 0 aviso cada.
