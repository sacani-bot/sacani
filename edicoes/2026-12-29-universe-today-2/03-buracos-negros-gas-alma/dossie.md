# Dossiê — galáxias com buraco negro ativo têm tanto gás no centro quanto as outras

Fontes e siglas de referência usadas abaixo:

- **[A, p. N]**: artigo principal, Wilkinson et al. (2026), SALVAGE II, MNRAS 552(3), stag1796, lido na versão arXiv:2609.25371v1 (20 páginas, 11 figuras).
- **[S1, p. N]**: SALVAGE I, Wilkinson et al. (2026), MNRAS 545, staf1980, lido em arXiv:2511.06775 (o catálogo).
- **[NRAO]**: comunicado do NRAO, lido na republicação da Newswise.
- **[UT]**: post de Matthew Williams no Universe Today, 12/12/2026.
- **[conta]**: conta da redação; na matéria, marcar como "pelas contas da reportagem".

Estágio: PUBLICADO. O registro da revista no Crossref dá MNRAS, volume 552, número 3, publicado on-line em 23/09/2026 (data de impressão no registro: 02/10/2026), licença CC BY 4.0. O arXiv, de 21/09/2026, informa "20 pages, 11 figures, accepted by MNRAS" e usa a licença não exclusiva do arXiv. A página da revista recusa robôs: o texto lido é o do arXiv, e podem existir pequenas diferenças na versão final.

## 1. Fato central

Reaproveitando observações do ALMA já guardadas em arquivo, uma equipe liderada por Scott Wilkinson comparou 70 galáxias próximas de núcleo ativo com galáxias parecidas sem núcleo ativo e não achou falta sistemática de gás molecular (o combustível das estrelas) nos 0,5 a 2 quiloparsecs centrais. Isso limita a escala em que o buraco negro poderia esvaziar a galáxia enquanto está visivelmente ativo, processo de que as simulações dependem para explicar por que galáxias param de formar estrelas.

**O que o estudo NÃO diz:** que buracos negros não freiam a formação de estrelas, nem que nunca expulsam gás. O título do post exagera. Natureza do trabalho: análise estatística de observações de arquivo.

## 2. Inventário de dados

### Resumo e introdução [A, p. 1-2]

- Autores: Scott Wilkinson, Chiara Circosta, Toby Brown, Sara L. Ellison, Shoshannah Byrne-Mamahit, Almudena Alonso-Herrero, Santiago Garcia-Burillo, Federico Esposito (8). [p. 1]
- Afiliação de Wilkinson no artigo: Universidade de Victoria, Canadá. No comunicado: pós-doutorando na Queen's University [NRAO]; o post acrescenta Kingston, Ontário, e que o trabalho foi parte do doutorado em Victoria [UT]. O artigo agradece bolsa de pós-graduação do NSERC [p. 16].
- Resumo: 70 AGN a z < 0,07; região interna r < 0,5-2 kpc; frações de gás iguais e densidades superficiais de gás aumentadas; duas classes ópticas com sinal "tentative" de ~1,5σ e ~1,8σ de esvaziamento central. [p. 1]
- Simulações: no modo cinético, jatos e ventos removem gás e o depositam no meio circungaláctico; a cavidade central varia de ~0,1 a 1 kpc conforme a massa do buraco negro e a taxa de acreção (Torrey et al. 2020). Os jatos também aquecem o meio circungaláctico e impedem a reposição do gás (Zinger et al. 2020). O modo radiativo aquece o gás no lugar (Cielo et al. 2018). [p. 1]
- Observações: a alto desvio para o vermelho há AGN com reservatórios globais esvaziados; a baixo, reservatórios normais ou aumentados, embora jatos individuais expulsem gás a vários kpc (Blandford et al. 2019). [p. 1-2]
- Três fatores de confusão: (1) força do AGN e seu acoplamento ao gás; (2) escala espacial; (3) escala de tempo. [p. 2]
- García-Burillo et al. (2024): forte esvaziamento em r < 50 pc, só nos AGN mais luminosos. [p. 2]
- Medidas anteriores na escala de kpc: amostras pequenas, N < 20. [p. 2 e 15]
- SALVAGE: 277 galáxias a 0,02 ≲ z ≲ 0,25. [p. 2]
- Cosmologia: ΛCDM plana, ΩM = 0,3, ΩΛ = 0,7, H0 = 70 km/s/Mpc. [p. 2]

### Dados [A, p. 2-6]

- Óptico: SDSS DR7, catálogos MPA-JHU. Fibra de 3 segundos de arco de diâmetro (raio de 1,5"): define a região interna. A externa é o anel daí até a borda. [p. 2-3]
- Massas estelares: incerteza típica ~0,1 dex. [p. 3]
- Taxa de formação estelar: Hα e outras linhas; quando há contaminação do AGN, quebra de 4000 Å. [p. 3]
- Galaxy Zoo DESI: exclui galáxias vistas de perfil (fração de votos > 0,5). [p. 3]
- ALMA: linha CO(1-0). 298 galáxias passaram nos critérios; 277 ficaram depois do controle de qualidade. Processamento com o PHANGS-ALMA. [p. 3]
- Empilhamento espectral com o código stackarator: cada espectro é deslocado para a mesma velocidade de repouso antes da soma. 200 galáxias com mapa de velocidade bem amostrado (ao menos 50 spaxels detectados, "caso 1"); 77 com modelo de disco em rotação feito com o KinMS ("caso 2"), testado nos dois sentidos de rotação. [p. 3-4]
- Galáxia de exemplo, SDSS ObjID 587741490891325518: log da massa de gás ~10,1 a 10,2; o modelo com rotação errada produz dois picos. [p. 4-5, Figura 1]
- Corte de qualidade S/N > 10; o método recupera 17 galáxias a mais. Diferença mediana em relação ao método anterior: −0,013 dex, dispersão de 0,13 dex; em relação a xCOLD GASS (12 galáxias) e MASCOT (5): 0,026 dex, dispersão de 0,06 dex. [p. 4]
- Conversão da luz em massa: αCO constante = 4,35 M⊙ (K km/s pc²)⁻¹. [p. 4]
- Três métricas: densidade superficial de gás no centro (Σmol, massa por área); fração de gás no centro (fgas = massa de gás molecular / massa em estrelas); razão entre fração interna e externa (∇fgas). [p. 4-5]
- Infravermelho médio: WISE (3,4; 4,6; 12; 22 mícrons). [p. 5]
- Raios X: eROSITA (~70% da amostra coberta, 7 coincidências), Chandra (3), XMM-Newton (21). [p. 5-6]
- Rádio: 6 AGN de rádio no SALVAGE, todos distantes demais ou inclinados demais; ficaram fora. [p. 6]

### Seleção da amostra [A, p. 6-8]

- Funil: 277 → 242 (sem as de perfil) → 199 (r interno < 2 kpc, ou z ≤ 0,0698) → 159 (detecção forte de CO). [p. 6]
- 23 das 159 ainda sem detecção interna ou externa acima de S/N 10; entram como limites. [p. 6]
- 159 = 81 com AGN + 78 sem AGN. Dos 81, 70 encontraram controles. [p. 8]

| Classe | Método | Antes do pareamento [p. 7-8] | Com controles [Fig. 8, p. 13; p. 15] |
|---|---|---|---|
| K01 | diagrama BPT, critério estrito (Kewley et al. 2001) | 12 | 12 |
| Composto | BPT, critério inclusivo (Kauffmann et al. 2003) | 36 | 33 |
| sAGN (forte) | diagrama WHaN (Cid Fernandes et al. 2011) | 61 | 52 |
| wAGN (fraco) | WHaN | 15 | 15 |
| Infravermelho médio | cor WISE W1−W2 > 0,5 | 3 | 2 |
| Raios X | excesso sobre o esperado da formação estelar | 5 | 4 |

- As classes se sobrepõem: a soma passa de 70. Quatro galáxias são K01 e wAGN ao mesmo tempo [Fig. 2, p. 7], logo os dois sinais fracos não são independentes [observação da redação].
- Diferença entre sAGN e wAGN: só a largura equivalente de Hα (mais forte que 6 Å; entre 3 e 6 Å). [p. 7]
- Controles: tolerância de 0,1 dex em massa estelar total e em formação estelar e 20% no raio da fibra; ao menos 3 controles; pode crescer até 0,3 dex e 40%. O raio parecido leva a |Δz| < 0,01. Variações no método não mudam o resultado qualitativo. [p. 8]

### Resultados [A, p. 9-13]

- 20 exemplos em imagem: alguns com sinais de interação, outros com espirais intactas; muitos com barra. Na maioria, centro brilhante em CO; há emissão uniforme e até queda no centro. [p. 9-10]
- Nos 81 AGN, log(fgas) interno mediano = −1,05 ± 0,05; externo = −1,11 ± 0,04; razão = 0,00 ± 0,04 dex. [p. 9-11] São ~9% e ~8% da massa em estrelas [conta: 10^−1,05 = 0,089; 10^−1,11 = 0,078].
- Extremos: razão abaixo de −0,5 dex e acima de +0,5 dex. [p. 11]

| Medida (AGN menos controles) | Corpo e figuras [p. 11-12] | Sumário [p. 15] | Em porcentagem [conta], faixa de 1σ |
|---|---|---|---|
| Fração de gás central | −0,01 ± 0,05 dex | −0,02 ± 0,04 dex | −0,01: cerca de −2% (−13% a +10%); −0,02: cerca de −5% (−13% a +5%) |
| Densidade de gás central | 0,11 ± 0,05 dex (2,2σ, "tentative") | 0,12 ± 0,05 dex | 0,11: cerca de +29% (+15% a +45%); 0,12: cerca de +32% (+17% a +48%) |
| Razão centro/periferia | 0,15 ± 0,05 dex (3σ, "statistically significant") | não citada | cerca de +41% (+26% a +58%) |

- A razão centro/periferia tem o sentido OPOSTO ao de um esvaziamento; o resumo do artigo não a destaca. [p. 11]
- AGN com desvios de ±0,5 dex não são especiais: galáxias inativas variam até ~1 dex entre si. [p. 11]
- Por classe, fração de gás central: K01 −0,17 ± 0,11 dex (1,5σ); wAGN −0,16 ± 0,09 dex (1,8σ). [p. 11] Valores centrais equivalem a cerca de −32% e −31%, com faixas de 1σ de −48% a −13% e de −44% a −15% [conta]. NÃO são detecções.
- Nas mesmas classes, a densidade de gás é igual à dos controles: 0,04 ± 0,12 e −0,05 ± 0,09 dex. [p. 15]
- sAGN (74% da amostra): densidade 0,14 ± 0,06 dex. [p. 11] Infravermelho médio: densidade −0,44 ± 0,12 dex, mas N = 2; os autores evitam interpretar. [p. 11]
- Correlações da diferença na fração de gás central [p. 12-15, Fig. 9]: massa estelar r = −0,024, p = 0,845 (nenhuma); fração de gás externa r = 0,252, p = 0,036 (fraca); eficiência de formação estelar externa r = −0,486, p = 2,3 × 10⁻⁵ (moderada, negativa); raio medido r = 0,040, p = 0,744; luminosidade bolométrica r = 0,329, p = 0,297 (só K01); largura de Hα r = 0,181, p = 0,138. Uma galáxia muito discrepante (−1,73 dex) foi retirada deste teste. [p. 12]
- Curva em U com a posição na sequência principal: r = +0,512 (p = 2,7 × 10⁻⁴) acima de −0,25 dex e r = −0,489 (p = 0,018) abaixo. O limite é arbitrário, dizem os autores. "There is no evidence that gas removal by AGN leads to quenching". [p. 12]

### Discussão, sumário e apêndices [A, p. 13-19]

- Rosario et al. (2018): 18 AGN de raios X, sem diferença no kpc central. Ramos Almeida et al. (2022): 7 quasares, resolução de 370 pc, mistura de perfis. O SALVAGE preenche 0,5 a 2 kpc, com AGN de luminosidade em geral menor: só um acima de 10⁴² erg/s em raios X e um K01 acima de 10⁴⁵ erg/s em luminosidade bolométrica. [p. 13-14]
- Esvaziamento claro só foi visto em luminosidades altas e na escala de 50 pc (cerca de 160 anos-luz). [p. 13]
- Os AGN "piscam" em ~10⁵ anos (Hickox et al. 2014; Schawinski et al. 2015); fala-se em vazões "fósseis". [p. 14-15]
- Limite superior: r ≲ 1 kpc para o esvaziamento amplo durante a fase observável. [p. 15]
- Primeira comparação interna de vários métodos de seleção de AGN com gás molecular resolvido; AGN de infravermelho médio nunca tinham sido estudados em CO(1-0), segundo os autores. [p. 15]
- Um αCO de ~3,4 no centro dos AGN (superestimativa de 0,11 dex, ou 29%) bastaria para explicar o excesso de densidade. [p. 15]
- Com αCO variável (Schinnerer & Leroy 2024): medianas internas de 0,76 (AGN) e 0,83 (controles); densidade cai para 0,07 ± 0,05 dex; fração −0,02 ± 0,05; razão 0,14 ± 0,05. [p. 15, 19-20] Nesse teste os sinais de K01 e wAGN sobem para 1,9σ e 2,3σ. [p. 19]
- Apêndice A: desvio máximo de 40,4 km/s (~2 canais) entre modelo e medida; rotação de 200 a 300 km/s. [p. 19]
- 40 códigos de projeto do ALMA nos agradecimentos, de 2011.0.00374.S a 2022.1.00482.S. [p. 16; contagem da redação]
- Dados públicos no repositório canadense CANFAR. [p. 17]

### Catálogo SALVAGE I [S1]

- 568.876 galáxias do SDSS ao alcance do ALMA; 739 coincidências; 517 com a linha de CO; 324 com resolução suficiente; 307; 298. [seção 2.2.2, p. 4-5]
- 13 versões do CASA, da v4.2.2 à v6.5.4. [seção 2.2.3, p. 5]
- O ALMA gera ~1 TB por dia; em 16/10/2024 o arquivo tinha 40.934 alvos distintos. [seção 2.2.1, p. 4]
- Cerca de 55% da amostra vem de três programas (PI Cortese; ALMaQUEST; CO-CAVITY); há viés para massas altas e galáxias próximas. [seção 2.3, p. 6]
- Raio interno mediano: 1,3 kpc. Resultado do primeiro artigo: o gás central, mais que o total, governa a situação global da formação de estrelas. [p. 16]

### Comunicado [NRAO]

- Mais de 13 anos de dados; 13 versões do CASA; mais de 100 terabytes de armazenamento temporário.
- 70 galáxias a menos de cerca de 900 milhões de anos-luz. Confere com z < 0,07 como tempo de viagem da luz (~930 milhões de anos) [conta].
- Região: 1.600 a 6.500 anos-luz (0,5 a 2 kpc).

## 3. Citações possíveis

Do artigo (atribuir a "os autores"):

1. "In general, AGN hosts do not have depleted molecular gas reservoirs in the central 0.5-2 kpc." [p. 15]
2. "Taken together, we find no clear evidence that AGN systematically lead to molecular gas depletion at scales of 0.5-2 kpc." [p. 16]
3. "This may be a result of several observational limitations." [p. 16]
4. "For one, we may be observing AGN that are actually off" [p. 15; a frase continua com "as was observed in a case study by Ichikawa et al. (2019)"]
5. "Lastly, we do not have a reliable way of knowing if the inactive galaxies themselves are recent AGN that since shut off." [p. 2]
6. "Must we conclude that AGN do not have an impact on the molecular gas reservoirs, or can we reconcile our results with the impact of these factors?" [p. 13]
7. "This indicates that the reason for their depletion is not captured in the properties to which we have access." [p. 14]
8. "The mid-IR and X-ray AGN samples are too small to make conclusions representative of their AGN subpopulations." [p. 11]
9. "wide-spread central gas depletion is unlikely while the AGN is “on” and after the AGN has removed gas, AGN-like emission may no longer be observable" [p. 16]

De Scott Wilkinson, no comunicado do NRAO (não é entrevista ao Universe Today):

10. "If the central black holes were routinely clearing out the centers of their galaxies, we would expect to see galaxies with active black holes running low on gas. We don’t."
11. "If active black holes do clear out gas, our result tells us they can’t be doing it across the central few thousand light-years while they are still shining."
12. "The archive is a treasure trove. Each observation was made to answer a question about one galaxy, but pooled together they let us ask questions about galaxies as a population." [no original, "Wilkinson said" separa as duas frases]

## 4. Ressalvas e limitações declaradas

- A região esvaziada pode ser menor que a resolução dos dados. [p. 16]
- O gás pode sumir só depois que o AGN se apaga; e galáxias "inativas" podem ser AGN recentes. [p. 2, 14-16]
- αCO suposto constante; é preciso medir várias linhas de CO e isótopos. [p. 15]
- Raios X incompletos: não se pode descartar AGN de raios X entre as demais. [p. 8]
- Amostra puxada para galáxias de grande massa e formadoras de estrelas, preferidas pelos usuários do ALMA. [p. 8]
- Classes de infravermelho médio (2) e raios X (4) pequenas demais. [p. 11]
- AGN pouco luminosos em geral; nenhum AGN de rádio na análise. [p. 6, 13-14]
- 23 das 159 galáxias com alguma não detecção. [p. 6]

### Inconsistências da fonte (não resolvidas)

1. Corpo e Figura 7: 0,11 ± 0,05 e −0,01 ± 0,05; sumário: 0,12 ± 0,05 e −0,02 ± 0,04. Mesmas grandezas. Escolher um par, indicar no relatório e não misturar. A discussão (p. 15) também usa 0,11.
2. Texto da p. 11 dá −0,01 ± 0,05 para a densidade dos não AGN; a Figura 7 mostra ±0,06.
3. Raios X: o texto (p. 8) diz que dois AGN não são achados por outro método; o diagrama (p. 7) mostra três.
4. P. 11: o valor externo −1,11 ± 0,04 aparece rotulado como "inner" (erro de digitação evidente; a Figura 6 confirma que é o externo).
5. A discussão (p. 15) diz que K01, wAGN e infravermelho "have depleted" frações de gás, linguagem mais forte que o "tentative" do resumo e que o "hinting" da p. 11. Seguir a cautela do resumo.
6. O texto da p. 11 chama de significativo o aumento da razão centro/periferia em K01; pela Figura 8 a barra de erro é larga (~0,23 ± 0,16, leitura aproximada no gráfico).
7. Figura 9: a legenda fala em triângulos laranja; o gráfico e o texto trazem losangos.
8. O limite de escala é "r ≲ 1 kpc" (p. 15), embora a região medida vá de 0,5 a 2 kpc.

### Deslizes do post a não repetir

- "Ventos (pressão de radiação)": são coisas diferentes; o artigo fala em jatos, ventos e aquecimento radiativo.
- "Duas possíveis exceções" são duas CLASSES de AGN, não duas galáxias.
- O trecho sobre o momento errado está truncado: o que pode ter sido flagrado antes da limpeza ou depois do apagamento são as galáxias, não "observações que apoiam a ideia".

## 5. Mapa de contexto

- Simulações que pedem o freio do AGN: Hopkins et al. 2008, 2009; Dubois et al. 2013; Terrazas et al. 2020; Zinger et al. 2020. [p. 1]
- Indícios observacionais a favor: Sánchez et al. 2018; Piotrowska et al. 2022; Bluck et al. 2022, 2023. [p. 1]
- Alto desvio para o vermelho, gás esvaziado: Fiore et al. 2017; Kakkad et al. 2017; Circosta et al. 2021 (coautora deste artigo); Bertola et al. 2024. [p. 2]
- Baixo, gás normal ou aumentado: Maiolino et al. 1997; Scoville et al. 2003; Saintonge et al. 2017; Rosario et al. 2018; Koss et al. 2021. [p. 2]
- Conflito na escala de kpc: Ellison et al. 2021 (esvaziamento, da coautora Sara Ellison) contra Yu et al. 2022 e Rosario et al. 2018. Os mesmos dados do EDGE-CALIFA levaram a conclusões opostas conforme a metodologia. [p. 2, 13]
- Casos individuais: Ichikawa et al. 2019 (AGN já apagado); Veronese et al. 2025 (efeito que persiste depois do apagamento). [p. 15]
- Implicação: se o AGN esvazia a galáxia em larga escala, não o faz enquanto está visível; o efeito pode ser menor, posterior, ou passar por aquecimento em vez de remoção (este último ponto é CONTEXTO, coerente com a introdução; o estudo mede quantidade de gás, não o testa).
- Próximos passos: amostras grandes e diversas, resolução maior nos 500 pc centrais (~1.600 anos-luz) e várias linhas de CO. [p. 15-16]
- Ligação com edições anteriores do Space Today: há matérias sobre grupos de galáxias e o fim da formação de estrelas e sobre uma galáxia distante com gás e sem estrelas novas. Não repetir as aberturas (Subaru no Maunakea; ponto vermelho do Webb).

## 6. Lacunas para o leitor leigo

- **Núcleo galáctico ativo (AGN).** FONTE: processo de acreção de gás no buraco negro supermassivo central [p. 1]. CONTEXTO: o gás forma um disco, aquece por atrito e brilha; a luz vem do disco e do entorno, não do buraco negro.
- **Gás molecular e monóxido de carbono.** FONTE: é o combustível das estrelas; a luz do CO(1-0) é convertida em massa por um fator suposto [p. 1, 4]. CONTEXTO: o hidrogênio molecular frio quase não emite; o CO, misturado a ele, emite em 115,27 GHz, comprimento de onda de cerca de 2,6 mm.
- **Fração de gás e densidade superficial.** FONTE: gás dividido por estrelas; gás dividido por área [p. 4-5]. As duas podem divergir: se o centro tem mais gás e também mais estrelas, a densidade sobe e a fração fica igual. É a leitura dos autores: normalizado pela massa em estrelas, o excesso desaparece [p. 11].
- **Dex.** CONTEXTO: unidade logarítmica de base 10; 1 dex é um fator 10, 0,3 dex cerca de 2, 0,1 dex cerca de 26%. A incerteza convertida não é simétrica.
- **Sigma.** CONTEXTO: distância entre o resultado e o zero em unidades de incerteza. Para distribuição normal, desvio de 1,5σ ou mais, em qualquer sentido, surge por acaso em ~13% das vezes; 1,8σ, ~7%; 2,2σ, ~3%; 3σ, ~0,3%. Em física, a convenção para descoberta costuma ser 5σ.
- **Galáxias de controle.** FONTE: cada AGN é comparado à mediana de ao menos três galáxias parecidas em massa, formação estelar e tamanho da região [p. 8]. CONTEXTO: lógica semelhante à do grupo de controle em medicina, mas sem sorteio.
- **Desvio para o vermelho e quiloparsec.** CONTEXTO: z mede o quanto a expansão esticou a luz; z = 0,07 corresponde a ~930 milhões de anos de viagem [conta]. Um quiloparsec são cerca de 3.260 anos-luz.
- **Diagramas BPT e WHaN.** FONTE: razões entre linhas de nitrogênio, oxigênio e hidrogênio separam gás iluminado por estrelas jovens de gás iluminado por AGN [p. 6-7]. O WHaN foi proposto por Cid Fernandes et al. (2011). CONTEXTO: Roberto Cid Fernandes é astrônomo da Universidade Federal de Santa Catarina, gancho brasileiro; afiliação de memória, não consta do artigo: conferir antes de usar.
- **Sequência principal de formação estelar.** FONTE: faixa em que se alinham massa e ritmo de formação [p. 8]; "quenching" é cair mais de 0,3 dex abaixo dela [p. 12].
- **ALMA.** CONTEXTO: 66 antenas a cerca de 5.000 m de altitude, no Chajnantor, Chile; funciona como interferômetro. Primeiras observações científicas em 2011.
- **SDSS e a fibra.** FONTE: cada fibra cobre 3 segundos de arco no céu e define o que é "centro" [p. 2-3]. Por isso o tamanho físico muda com a distância.
- **Retroalimentação (*feedback*).** FONTE: aquecimento ou remoção do gás por radiação, ventos e jatos [p. 1]. Aquecer sem expulsar também impede estrelas.
- **Empilhamento espectral.** FONTE: alinhar os sinais pela velocidade e somar, para o ruído se diluir [p. 3-4].
- **Vazão fóssil.** FONTE: gás ainda em fuga quando o AGN já se apagou [p. 14-15].

## 7. Analogias e cenas de abertura

Analogias:

1. Tanque e motor: a região central é o tanque; se o núcleo ativo o esvaziasse sempre, os carros com motor ligado apareceriam na reserva. Não aparecem. (Limite: o AGN também consome uma parcela desse gás.)
2. Coro desafinado: somar os espectros sem corrigir a rotação é gravar um coro em que cada um entra num tempo; alinhar as vozes faz a nota surgir do ruído.
3. Lâmpada que pisca: procurar o culpado pelo gás sumido só entre as lâmpadas acesas falha se cada uma apaga antes de o efeito aparecer.

Cenas de abertura:

1. O arquivo: mais de cem terabytes temporários e 13 versões do mesmo programa para reler observações que outros pediram com outros objetivos.
2. O mosaico de vinte galáxias (Figura 5): em luz visível, espirais e barras; em CO, quase sempre um ponto amarelo aceso justamente onde se esperaria um buraco.
3. O suspeito habitual: décadas de simulações apontam o buraco negro como responsável pelo fim da formação de estrelas; a perícia chega ao centro da galáxia e encontra o gás no lugar.

## 8. Inventário visual

O artigo tem 11 figuras (9 no corpo, 2 em apêndices); todas foram extraídas (fig01 a fig11). As fig12 a fig14 são complementares: duas ilustrações do post e uma fotografia do ALMA. A colagem de mapas do comunicado do NRAO ficou de fora por não trazer crédito claro.

### fig01 · Figure 1 · p. 5 do artigo

Legenda original: Figure 1. A summary of the spectral stacking input data and resulting spectra for SDSS ObjID 587741490891325518. The top row shows the original moment 1 map (left) and the three options for moment maps used as input to stackarator. Proceeding from left to right, the options are the moment 1 map extrapolated to non-detected spaxels using a best-fit exponential disk model, the model moment 1 map generated using only the morphology data from the optical imaging, and the same model moment 1 map but rotated by 180 degrees. Along the bottom row are the resulting stacked spectra for the inner (red), outer (blue), and total (green) regions. In the top right corner of the bottom panels is the total molecular gas mass reported for this galaxy, along with its S/N and difference from the molecular gas mass measured using co-add methods in Wilkinson et al. (2026). When available (like this case), the extrapolated moment 1 map measures reasonable molecular gas mass, with a strong S/N. In cases where the moment 1 map is not available, the model moment 1 map with the better S/N (in this case, the rotated model) produces a consistent molecular gas mass measurement, albeit with a larger line width indicating small errors in the spaxel velocity estimates.


### fig02 · Figure 2 · p. 7 do artigo

Legenda original: Figure 2. An Euler diagram representing the relative size and overlap of the six AGN classes used in this work. The area of each ellipse is proportional to number of targets classified by that AGN class, and the area of overlapping regions is approximately proportional to the overlap between each category (gray numbers). Regions with no quantity label (gray number) can be assumed to be zero.


### fig03 · Figure 3 · p. 9 do artigo

Legenda original: Figure 3. Left: BPT diagram of SALVAGE AGN (pink diamonds) and non-AGN (blue circles) that meet the parent sample selection (e.g., CO detections and not viewed edge-on) and any of the AGN selection criteria, compared with all of SDSS (grey shading). The black dot-dash line represents the Kauffmann et al. (2003a) AGN/SF demarcation and the black dashed line represents the Kewley et al. (2001) AGN criterion. Centre: WHaN diagram of SALVAGE AGN and non-AGN with the Cid Fernandes et al. (2011) star forming, sAGN, wAGN, and retired classifications represented by black dashed lines. Right: SFR-X-ray relation for the SALVAGE sample. The black dot-dashed line represents the Ranalli et al. (2003) SFR-X-ray relation and the black dashed line represents 0.6 dex higher X-ray luminosity than expected from star formation. Pink diamonds show SALVAGE AGN and no non-AGN are detected in X-ray. Arrows represent AGN and non-AGN with upper limits from eROSITA. ∼ 30% of SALVAGE does not have any X-ray information and is not included in this plot.


### fig04 · Figure 4 · p. 9 do artigo

Legenda original: Figure 4. The positions of SALVAGE AGN (pink diamonds) and non-AGN (blue circles) on the SFMS before control matching is conducted. All of SDSS DR7 (z < 0.1) is shown as a black 2D histogram in the background for context. The solid red line shows a linear fit to all star forming galaxies as classified by the Kauffmann et al. (2003b) criterion on the BPT diagram to guide the eye and the dashed red lines show ±0.3 dex above and below the SFMS. Both the AGN and non-AGN samples in SALVAGE tend to have high stellar masses as they are easier to observe with ALMA (see Wilkinson et al. 2026, for a full discussion). However, the AGN span a range of stellar masses and SFRs with many similar non-AGN controls available.


### fig05 · Figure 5 · p. 10 do artigo

Legenda original: Figure 5. Images for 20 example AGN with strong global CO detections. On the left are the 1’ × 1’ cutouts from the DESI-LS (centred on the SDSS fibre) and on the right are the CO moment 0 maps (centred on the ALMA observation RA and Dec. and with a scale matched to the 1 arcmin optical cutouts). The galaxies are ordered according to their ΔSFR, which is listed in the bottom left of the optical images. At the top of the CO maps we show the beam size and a 5 kpc scale bar and along the bottom of the CO moment 0 maps, we report the value of log(∇fgas). The distribution of the full sample of log(∇fgas) is presented in Figure 6.


### fig06 · Figure 6 · p. 10 do artigo

Legenda original: Figure 6. Left: The distribution of log(fgas, inner) (top panel) and log(fgas, outer) (bottom panel) for all AGN in SALVAGE (including all AGN selection methods and before requiring successful control matching). The black dashed line represents the median of the distribution, excluding upper limits (yellow dotted distribution). Right: The distribution of log(∇fgas), equivalent to log(fgas, inner/fgas, outer), for all AGN in SALVAGE. The black dashed line shows the median of the AGN population (log(∇fgas) = 0) excluding upper limits (yellow dotted distribution) and lower limits (green dotted distribution). Approximately equal numbers of AGN have higher/lower gas fractions in the central regions compared to their outer regions, and in general, there is a large diversity of molecular gas profiles.


### fig07 · Figure 7 · p. 12 do artigo

Legenda original: Figure 7. The distributions of ΔΣmol, inner (left panel), Δfgas, inner (middle panel), and Δ∇fgas (right panel), each quantifying the difference between the central molecular gas reservoir of the AGN from the controls, are shown as pink histograms. Grey histograms represent the same metrics for non-AGN matched to their own non-AGN controls to demonstrate the typical variance of this metric for non-AGN. The median of the AGN distributions are shown as pink dashed lines and the non-AGN distributions are black, with the values of these median reported in the top right corner. Upper limits and lower limits are included in the histograms, but also shown separately as yellow and green dotted lines, respectively.


### fig08 · Figure 8 · p. 13 do artigo

Legenda original: Figure 8. The median difference between AGN and their controls in Σmol, inner (top panel), fgas, inner (middle panel), and ∇fgas (bottom panel), split across the different AGN classification methods. The errorbars represent the standard error on the median and the black dashed line is set at zero to guide the eye. Above each point is the number of AGN classified by the method and successfully matched to controls. Regardless of the AGN classification method and measure of central gas, AGN typically have normal or enhanced central molecular gas compared to their controls.


### fig09 · Figure 9 · p. 14 do artigo

Legenda original: Figure 9. The difference between the central gas fraction of AGN and their controls, Δfgas, inner, as a function of various host galaxies properties. In each panel, the AGN sample is shown as pink circles, except for K01 AGN (blue stars) and wAGN (orange triangles) to identify any reason these AGN classifications have a negative median Δfgas, inner. To guide the eye, there is a black dotted line at Δfgas, inner (representing no difference from matched controls) and the running median of the AGN sample is shown as black squares. The Pearson correlation coefficient (r) and its associated p-value is given at the top of each panel.


### fig10 · Figure A1 · p. 20 do artigo

Legenda original: Figure A1. A comparison between the real and synthetic moment 1 map for SDSS Object 587727220865040712. The left panel shows the moment 1 map from the PHANGS pipeline. The centre panel shows the moment 1 map created using KinMS and the optical morphology measurements from SDSS. The right panel shows the difference between these two maps.


### fig11 · Figure B1 · p. 20 do artigo

Legenda original: Figure B1. The distributions of ΔΣmol, inner (left panel), Δfgas, inner (middle panel), and Δ∇fgas (right panel) when using the αCO prescription from Schinnerer & Leroy (2024). Grey histograms represent the same metrics for non-AGN matched to their own non-AGN controls to demonstrate the typical variance of this metric for non-AGN. The median of the AGN distributions are shown as pink dashed lines and the non-AGN distributions are black, with the values of these median reported in the top right corner. Upper limits and lower limits are included in the histograms, but also shown separately as yellow and green dotted lines, respectively.


### fig12 · Ilustração do post do Universe Today (1) · fora do artigo

Legenda original: This artist's illustration shows an AGN emitting jets and radiation as it accretes gas. Credit: NASA/ESA/CSA/Joseph Olmsted (STScI)

Crédito a usar: Crédito: NASA, ESA, CSA, Joseph Olmsted (STScI) (sem data na legenda) · ilustração, reprodução com crédito, via Universe Today

### fig13 · Ilustração do post do Universe Today (2) · fora do artigo

Legenda original: Artist's depiction of a pair of active black holes at the heart of two merging galaxies, each with its own disk and jet. Credit: NASA, ESA, Joseph Olmsted (STScI)

Crédito a usar: Crédito: NASA, ESA, Joseph Olmsted (STScI) (2024) · ilustração, reprodução com crédito, via Universe Today

### fig14 · ann13016a (ESO) · fora do artigo

Legenda original: Antennas of the Atacama Large Millimeter/submillimeter Array (ALMA), on the Chajnantor Plateau in the Chilean Andes. The Large and Small Magellanic Clouds, two companion galaxies to our own Milky Way galaxy, can be seen as bright smudges in the night sky, in the centre of the photograph. Credit: ESO/C. Malin (christophmalin.com)

Crédito a usar: Crédito: ESO/C. Malin (2013), imagem ann13016a · CC BY 4.0

## 9. Imagens acrescentadas

O total é de 14 imagens: 11 figuras do artigo, 2 ilustrações do post do Universe Today e 1 fotografia de acervo. Todas foram abertas e conferidas; nenhum recorte do artigo precisou ser refeito.

| Imagem | Origem | Licença | Onde rende mais |
|---|---|---|---|
| fig12 | post do Universe Today; crédito NASA, ESA, CSA, Joseph Olmsted (STScI), sem data na legenda; ilustração, 1.000 px de largura (não foi encontrada cópia maior) | reprodução com crédito | na explicação do que é um núcleo ativo e de como radiação, ventos e jatos poderiam mexer no gás |
| fig13 | a mesma ilustração usada no post, trocada pela cópia maior do comunicado da NASA de setembro de 2024 (https://science.nasa.gov/missions/hubble/nasas-hubble-chandra-find-supermassive-black-hole-duo/); crédito NASA, ESA, Joseph Olmsted (STScI) | reprodução com crédito | no trecho sobre o combustível do buraco negro e o gás que também forma estrelas; deixar claro que não retrata a amostra |
| fig14 | ESO, imagem ann13016a (https://www.eso.org/public/images/ann13016a/); crédito ESO/C. Malin; cópia ampla, reduzida para 2.400 px | CC BY 4.0 | na apresentação do ALMA e do arquivo público de observações |

Ficou de fora a colagem de mapas do comunicado do NRAO, por não trazer crédito claro; a fig05 já mostra mapas de gás do mesmo tipo.
