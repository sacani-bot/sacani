# VERIFICAÇÃO — matéria 07 (carbono amorfo liberado em discos protoplanetários) · edição de 16 de dezembro de 2026

Checagem feita em 18 de dezembro de 2026 contra o PDF integral da versão v1 do preprint arXiv:2612.22639 (24 páginas, 14 figuras), a página de resumo do arXiv e o post do Astrobiology.com já baixados; "p. N" é a página N desse PDF, e "§N" é o N-ésimo parágrafo de texto da versão final de materia.md (sem contar os marcadores de figura).

## 1. Quanto foi conferido

- materia.md: cerca de 250 afirmações conferidas (números, unidades, datas, nomes, afiliações, citações diretas, relações de causa e efeito e leituras de gráfico), parágrafo por parágrafo, contra o texto, as tabelas e as figuras do PDF.
- figuras.json: 14 legendas (cerca de 70 afirmações) comparadas com as legendas originais e com as imagens; 14 créditos e 14 marcadores conferidos.
- editorial.json e fonte.json: cerca de 20 afirmações (título, linha fina, chamada, autores, afiliações, estágio, identificadores, licença).
- Saldo: 17 erros ou imprecisões corrigidos, 9 suavizações, 14 acréscimos de completude, 3 trechos de contexto externo acrescentados, 4 ajustes de metadados. Quatro parágrafos longos foram divididos (o texto passou de 45 para 49 parágrafos).
- Validadores, depois das correções: `validar.py materia` APROVADO (6.050 palavras, 49 parágrafos, 14 figuras, 0 erro, 0 aviso); `validar.py editorial` APROVADO (0 erro, 0 aviso; estimativa_palavras regravada com 6.050); `validar.py figuras` APROVADO (14 figuras, 0 erro, 0 aviso).

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §5. Estava: "Os PAHs [...] somam pelo menos 5% a 10% desse carbono." Ficou: "Os hidrocarbonetos policíclicos aromáticos (PAHs) [...] somam pelo menos 5% a 10% do carbono interestelar." Motivo: "desse" remetia ao reservatório refratário; a fonte fala do carbono total ("at least 5-10 % of the carbon"). p. 2.
2. §6. Estava: "Parte do déficit da Terra pode ter nascido na diferenciação". Ficou: "Boa parte do déficit [...]". Motivo: a fonte diz "may largely be attributed". p. 2.
3. §14. Estava: "abaixo de 700 kelvin, mais de um milhão de anos". Ficou: "abaixo de 700 kelvin, da ordem de um milhão de anos ou mais". Motivo: na Fig. 1, a curva adotada fica em torno da marca de 10⁶ anos entre 600 e 700 K (um pouco acima dela) e só passa claramente de 10⁶ anos mais abaixo. Fig. 1, p. 7.
4. §15. Estava: "A mudança de inclinação perto de 850 kelvin, na curva do hidrogênio, pede cautela, porque abaixo dela faltam dados de laboratório." Ficou: as medidas rareiam, a mais fria fica perto de 600 K (leitura do gráfico), e a mudança perto de 850 K foi tratada em 1970 só como indício tentativo de mudança na energia de ativação. Motivo: a Fig. 1 mostra pontos de laboratório abaixo de 850 K (perto de 840 K e de 600 K); o texto fala em dados que se tornam indisponíveis no regime de baixa temperatura e em "tentative indication for a change in activation energy". p. 7, 12 e 15.
5. §18. Estava: seixos "que cresceram até milímetros". Ficou: "até milímetros ou centímetros". Motivo: a fonte dá "of order centimeter" no disco interno (p. 7) e tamanho máximo de cerca de 0,1 cm (p. 14).
6. §18. Estava: grãos de 0,1 micrômetro "cerca de mil vezes mais finos que um fio de cabelo". Ficou: "de 500 a mil vezes". Motivo: conta refeita com fio de 50 a 100 micrômetros (seção 5).
7. §23. Estava: "a turbulência extra eleva α a 1,58 milésimo no início". Ficou: "soma ao α, no início, um termo de 1,58 milésimo, aumento moderado sobre o valor-base de um milésimo". Motivo: α_infall é descrito como "additional viscosity", e o valor de 1,58 × 10⁻³ é apresentado como "a moderate increase over the base 1 × 10⁻³". p. 4.
8. §23. Estava: a receita segue "trabalhos de Morbidelli e colegas, de 2022, e de Marschall e Morbidelli, de 2023, sobre planetesimais nascidos cedo". Ficou: a proposta de planetesimais precoces atribuída só a Morbidelli e colegas (2022). Motivo: a fonte atribui essa proposta a Morbidelli et al. (2022) e não descreve o tema do trabalho de 2023. p. 2 e 4.
9. §27. Estava: "No quarto, sobram as espécies mais voláteis [...], nessa ordem. O CO sai por último". Ficou: "que vão sendo engolidas nessa ordem. Entre as moléculas com carbono, o CO sai por último". Motivo: a ordem é a da evolução ("gradual evolution in that order"), e o "por último" vale para as espécies com carbono. p. 11.
10. §31. Estava: condritos enstatíticos, "meteoritos muito pobres em oxigênio". Ficou: "meteoritos muito reduzidos, formados num ambiente pobre em oxigênio". Motivo: esses condritos contêm muito oxigênio nos silicatos; o que os define é a formação em condições muito redutoras (contexto externo consolidado).
11. §42. Estava: CO "quase todo em gás no início". Ficou: "das quais umas 50 em gás no início". Motivo: na Fig. F.1, o gás começa com cerca de 50 das 65 massas terrestres, e o gelo com cerca de 15; a legenda diz só que o gás é "the biggest early reservoir". Fig. F.1, p. 23.
12. §42. Estava: o disco de teste rodou "por 20 milhões de anos". Ficou: "pelos gráficos, por cerca de 20 milhões de anos". Motivo: o número não está no texto; vem do fim das curvas das Figs. F.1 a F.3. p. 23 e 24.
13. §46. Estava: "os 0,5 massa solar somados devem ser lidos como limite superior". Ficou: a queda de 0,5 massa solar somados ao disco mudaria a massa da estrela, "e o cenário deve ser lido como o limite superior até onde os modelos podem ser levados". Motivo: na fonte, o limite superior é o próprio cenário ("an upper limit to which we can push the models"). p. 14.
14. §47. Estava: a erosão por hidrogênio "define a linha do carbono nos cenários de deriva lenta". Ficou: "domina a posição da linha do carbono abaixo de 750 kelvin, como nos cenários de deriva lenta". Motivo: a frase da fonte é ambígua ("at low radial drift timescales", p. 15); a afirmação ficou ancorada no que a p. 12 diz sem ambiguidade (abaixo de 750 K domina a reação com H₂). Ver pendência 6.
15. §49. Estava: "o carbono arrancado acabou engolido pela estrela ou levado pelos ventos". Ficou: "o carbono arrancado teria passado ao gás". Motivo: o destino citado não está na fonte para esse cenário (parte do acetileno volta a congelar a 2 ou 3 au, p. 8), e o verbo no indicativo afirmava como fato um cenário hipotético.
16. §49. Estava: "ainda falta medir o que o hidrogênio faz com o carbono abaixo de 850 kelvin". Ficou: "ainda falta medir bem [...] em temperaturas mais baixas". Motivo: há medidas antigas abaixo de 850 K (à pressão atmosférica ou acima); a fonte fala em falta de taxas medidas a baixas temperaturas, não num corte em 850 K. p. 15.
17. Legenda da fig08. Estava: "A curva rosa supõe reações com hidrogênio atômico na superfície." Ficou: reações "na fotosfera, a camada do disco exposta à radiação", supondo, de forma otimista, que não há autoblindagem. Motivo: "na superfície" podia ser lido como a superfície dos grãos; a legenda original fala em fotosfera e em "no self-shielding". p. 13.

### Suavização

1. §8. "ritmo que perde para a reposição" → "ritmo que em geral perde". Motivo: "usually occurring on a shorter timescale". p. 2.
2. §10. "As razões altas aparecem sobretudo em estrelas de pouca massa, e só um disco [...]" → "As observações sugerem preferência por razões altas em estrelas de pouca massa, e até agora só um disco [...]". Motivo: "The observations hint at a preference [...] so far". p. 2.
3. §27. "regime provavelmente mais comum com acreção abaixo de 10⁻⁹" → "regime que talvez seja o mais comum de observar [...], a depender da viscosidade". Motivo: "might be most commonly observable [...] but it depends on viscosity". p. 11.
4. §28. "Os picos estreitos dos casos de baixa viscosidade são passageiros" → marcado como leitura do gráfico, com o valor lido (acima de 5). Motivo: a frase não está no texto; vem da Fig. 6. p. 11.
5. §29. "outra modelagem de 2026 os reproduza com carbono só moderadamente elevado" → "sugira que carbono só moderadamente elevado talvez baste para reproduzi-los". Motivo: "might provide a match". p. 11.
6. §36. "Minerais como a oldhamita [...] indicam" → "Na interpretação clássica, que supõe equilíbrio químico durante a condensação, minerais como a oldhamita [...] indicam". Motivo: "classically inferred [...] under the assumption of equilibrium chemistry". p. 13.
7. §44. "Esses testes sustentam o resto, porque um modelo que vazasse [...] produziria" → "Esses testes importam porque um modelo que vazasse [...] poderia produzir". Motivo: inferência da redação, não dos autores.
8. §49. "o disco do Sol jovem recebeu" → "teria recebido". Motivo: o parágrafo descreve um cenário condicional.
9. Título (editorial.json). "Simulações sugerem que um disco jovem muito quente liberou o carbono que falta às rochas do Sistema Solar" → "Simulações sugerem que um disco jovem e quente pode ter tirado o carbono que falta às rochas do Sistema Solar". Motivo: os autores não afirmam reprodução quantitativa do Sistema Solar e admitem outros mecanismos (p. 15); o título também ficou abaixo do limite de 110 caracteres do validador.

### Completude

1. §6. Acrescentada a autoria da comparação entre meteoritos de ferro e condritos (Hirschmann e colegas, 2021) e a implicação: a Terra teria se formado de planetesimais grandes e diferenciados, com pouca mistura de material intacto. p. 2.
2. §10. Acrescentada a proposta de Colmenares e colegas de que a tendência acompanhe a taxa de acreção, com apoio das observações de Escorpião Superior. p. 3.
3. §13. Acrescentado o resultado de Borderies e colegas (2025): destruição rápida só a 1.400 K, com cauda promissora rumo ao frio. p. 3.
4. §17. Acrescentadas a borda interna (0,055 au), o corte exponencial (62,59 au) e a densidade dos grãos (1,675 g/cm³). Tabela 1, p. 7; p. 5.
5. §19. Acrescentados a semelhança com o quadro de Houge e colegas, que os autores consideram otimista demais por supor carbono mais volátil (p. 8 e 15), e o fato de o acetileno chegar perto da água mais tarde (p. 8).
6. §20. Acrescentado que, com ou sem erosão química, a proporção de água em relação ao CO no disco interno cresce entre 1 e 2,5 milhões de anos, porque os ventos arrastam mal o gelo. p. 8.
7. §29. Acrescentado que valores de C/O acima de 1,5 não seriam reproduzíveis no modelo. p. 15.
8. §32. Acrescentados a comparação da fração de carbono dos cometas com a do meio interestelar e o argumento da razão deutério/hidrogênio dos orgânicos refratários. p. 12.
9. §34. Acrescentada a ressalva dos autores de que a queda maciça talvez empobreça demais o disco externo. p. 13.
10. §36. Acrescentados o risco de o C/O de 1,5 ser rico demais para os condritos enstatíticos e o pedido de estudos sobre a formação de minerais num disco em evolução. p. 13.
11. §37. Acrescentadas as consequências da autoblindagem (produção muito menor e mistura uma ordem de grandeza mais lenta). p. 14.
12. §41. O limite numérico vale para a sublimação e para a condensação (antes, só sublimação). p. 6.
13. §43. Acrescentado, como leitura, o total de cerca de 100 massas terrestres de água do teste. Fig. F.2, p. 23.
14. §48. Acrescentada a conclusão de que as fases de C/O elevado em discos de estrelas como o Sol concordam em linhas gerais com o JWST. p. 15.

### Contexto externo acrescentado

1. §5. Expansão da sigla PAH (hidrocarbonetos policíclicos aromáticos). Fato consolidado.
2. §15. Definição de energia de ativação ("o empurrão mínimo para a reação acontecer"). Fato consolidado.
3. §31. Condritos enstatíticos como meteoritos muito reduzidos, formados em ambiente pobre em oxigênio. Fato consolidado.

### Metadados

1. §23. Removido "Pelas contas da reportagem" antes do total de 0,1 massa solar do caso com queda: a fonte afirma que a massa total (queda mais disco inicial) é igual à do caso de referência. p. 8 e 9.
2. §26. "pelas contas da reportagem, 7,26 átomos de carbono para 9,36 de oxigênio" → "pela tabela de abundâncias do artigo, [...] a cada 10 mil moléculas de hidrogênio". Motivo: os dois totais estão na Tabela A.1. p. 18.
3. figuras.json, fig01: a frase sobre tempos de limpeza passou a ser leitura da reportagem e a dizer "da ordem de um milhão de anos ou mais"; fig11: "Perto de 500 mil anos" → "A partir de 500 mil anos" (a legenda original diz "after 500 kyr", p. 23).
4. editorial.json: estimativa_palavras de 5.565 para 6.050 (contagem do validador); título trocado (suavização 9).

## 3. Contexto externo mantido (não está na fonte)

Nenhuma busca na web foi feita; os itens abaixo foram mantidos por serem fatos consolidados, conferidos contra conhecimento de referência.

Confiança alta:
- Queda do meteorito Murchison em 28 de setembro de 1969, perto de Murchison, Victoria, Austrália (§1).
- Carbono como quarto elemento mais abundante do Universo (§2).
- JWST como observatório infravermelho da NASA com as agências espaciais europeia e canadense; Spitzer como telescópio infravermelho da NASA (§2, §9).
- Unidade astronômica de cerca de 149,6 milhões de quilômetros (§4).
- Partículas CHON identificadas nos grãos do cometa Halley em 1986 (§5).
- Descrição de diferenciação, condritos e côndrulos (§6).
- Gaseificação do carvão em brasa com vapor (gás d'água, C + H₂O → CO + H₂) e origem do termo chemisputtering na física de materiais e de reatores de fusão (§12).
- Modelo de Berna criado na Universidade de Berna, na Suíça (§16); a fonte confirma "Bern model" (p. 15).
- Explicação da deriva radial pelo vento contrário do gás (§18).
- Órbita de Mercúrio a 0,39 au (§19).
- Descrição do infall como queda do envoltório da nuvem natal (§22).
- Anãs M como as estrelas mais comuns da Via Láctea (§29).
- Composição isotópica dos condritos enstatíticos muito parecida com a da Terra; CAIs como os sólidos mais antigos do Sistema Solar, com cerca de 4,567 bilhões de anos (§31).
- Rosetta no 67P de 2014 a 2016; Stardust, da NASA, trouxe poeira do 81P/Wild 2 em 2006 (§32).
- Alumínio-26 com meia-vida de cerca de 717 mil anos, fonte de calor dos primeiros corpos (§38).
- Subnetunos como planetas entre a Terra e Netuno em tamanho, comuns na Galáxia e ausentes no Sistema Solar (§39).
- Razões de massa usadas nas conversões (Sol/Júpiter ≈ 1.047,6; Sol/Terra ≈ 332.946) (§17, §23).

Confiança média:
- Espessura de um fio de cabelo entre 50 e 100 micrômetros, usada na comparação do §18 (a faixa real dos fios humanos é mais larga).
- Carbono amorfo "aparentado à fuligem de uma vela" (§5): analogia aceitável, não da fonte.
- Cerca de 150 kelvin como "temperatura típica da linha de gelo da água" (§41): valores típicos citados ficam entre 150 e 170 K.
- Ultravioleta externo atribuído a "estrelas vizinhas" (§16): a fonte fala em campo FUV externo medido em unidades de G₀, que na prática vem de estrelas vizinhas.
- Meia-vida do alumínio-26 (§38): 717 mil anos é o valor mais citado; há determinações em torno de 705 mil anos.

## 4. Pendências para o editor humano

1. Estágio de publicação: preprint v1 enviado ao arXiv em 14 de dezembro de 2026, "under review at A&A"; o cabeçalho do PDF traz 15 de dezembro de 2026 e datas de recebimento e aceite em branco. O estágio pode mudar (aceite, revisão, nova versão); reconferir antes de republicar.
2. Licença e direitos das figuras: a versão do arXiv está sob a licença não exclusiva de distribuição do arXiv 1.0 (não é Creative Commons). As 14 figuras entram como reprodução para fins jornalísticos, com crédito; cabe ao editor decidir se pede autorização aos autores.
3. Estágio do artigo II: o artigo I o cita como "submitted" (p. 1); a matéria segue a ficha da coordenação e a matéria 08 desta edição, que o dão como aceito na A&A (20 de novembro de 2026). Não há contradição de fato (o artigo I foi escrito antes), mas o leitor que abrir o PDF verá "submitted".
4. Inconsistência da fonte (C/O aos 100 mil anos, deriva rápida): o texto diz "C/O∼1.5" (p. 8), mas na Fig. 3 a curva do gás aos 100 mil anos sai do topo da escala (acima de 2,5) por dentro de cerca de 1 au. A matéria não atribui valor de C/O a esse instante.
5. Inconsistência da fonte: "The peak in C-destruction distance is shifted to 200-300 Myr" (p. 12) não bate com a Fig. 8, cujo eixo vai até cerca de 4 milhões de anos; provável erro por "kyr". Número não usado.
6. Ambiguidade da fonte: "at low radial drift timescales, the carbon depletion location found here is dominated by this process" (p. 15) pode ser lido como deriva rápida; a lógica da p. 12 (reação com H₂ domina abaixo de 750 K; deriva rápida exige temperaturas maiores) aponta para a deriva lenta. A matéria ancorou a frase no limite de 750 K; vale confirmar com os autores.
7. Ambiguidade da fonte: não fica claro se o α_infall de 1,58 × 10⁻³ (p. 4) é somado ao α-base ou se é o novo total; a matéria seguiu o texto ("additional viscosity").
8. Inconsistência da fonte: o teste de conservação da água fala em aumento de 3% (p. 23), mas o painel inferior da Fig. F.2 estabiliza perto de 4% (leitura). A matéria diz "alguns porcento" e cita os 3% como estimativa do artigo.
9. Inconsistências menores da fonte, sem uso na matéria: tamanho dos grãos grandes ("of order centimeter", p. 7, contra máximo de 0,1 cm, p. 14; a matéria diz "milímetros ou centímetros"); eixos das Figs. 2 e 4 em "g/cm3" (deveria ser g/cm²; as legendas falam em "massa por área"); taxa de 9 × 10⁻⁸ massa solar por ano atribuída na p. 8 a uma rodada com decaimento mais longo e, na Tabela 1, à anã M com queda; sítios de ligação em "cm⁻¹" na p. 21 e "cm⁻²" na legenda da Fig. C.1.
10. Nome do disco observado por Colmenares e colegas (2024): o artigo o chama de DoAr 30 (p. 10 e 11); não foi possível confirmar de forma independente (há lembrança de que o alvo daquele trabalho seria DoAr 33). A matéria não nomeia o objeto.
11. Valores lidos em gráficos (apresentados como leitura da reportagem): Fig. 1 (cerca de um ano a 1.250 K, centenas de anos a 1.000 K, da ordem de um milhão de anos ou mais abaixo de 700 K; ponto de laboratório mais frio perto de 600 K); Fig. 3 (acetileno com quase 90% do carbono gasoso interno aos 100 mil anos; CO com cerca de 64% e metano com cerca de 32% aos 2,5 milhões de anos; C/O do gás perto de 1,4 até 2 au; estrela perto de 0,6); Fig. 4, legenda (carbono amorfo sólido reduzido a traço até 1 a 3 au aos 100 mil anos); Fig. 6 (picos de baixa viscosidade acima de 5); Fig. 8 (referência de cerca de 0,55 para menos de 0,4 au no primeiro milhão de anos; queda comum perto de 1,5 au por volta de 70 mil anos; queda maciça com cerca de 2,5 au perto de 130 mil anos e 1,1 au com 1 milhão de anos; fotosfera de 0,6 para 1,25 au por volta de 1,6 milhão de anos); Fig. C.2 (faixas de evaporação: CO de 20 a 50 K, CO₂ de 60 a pouco mais de 100 K, água acima de 110 K); Fig. F.1 (65 massas terrestres de CO, 50 em gás no início, cerca de 20 milhões de anos de simulação, desvio abaixo de 1%); Fig. F.2 (cerca de 100 massas terrestres de água); Fig. F.3 (45 massas terrestres de ferro, 41 acretadas, quase 4 nos ventos, perda de pouco mais de 1%).
12. Inferências da redação a conferir: analogias (crosta de panela, fuligem de vela, água que arredonda a pedra, cota de neve); "Esses testes importam porque [...]" (§44); "tema do segundo artigo da série" ligando os subnetunos ao artigo II (§39, a fonte cita Burn et al. 2024 para essa ligação); o parágrafo final em forma de cenário condicional.
13. Contexto externo confirmado só por conhecimento de referência (nenhuma busca na web foi feita nesta checagem): itens da seção 3, em especial os de confiança média.
14. Endereços: o site astrobiology.com não foi aberto nesta etapa, por instrução da coordenação; usou-se a cópia já baixada do post. Nenhum outro endereço foi acessado; a página de resumo do arXiv foi lida na cópia baixada.
15. Versão conferida: PDF da versão v1 (arXiv:2612.22639v1, 24 páginas). Uma versão nova no arXiv pode mudar números e figuras.

## 5. Contas refeitas

1. 793 K − 273,15 = 519,85 °C → "perto de 520 graus Celsius". Confere.
2. 8,5 × 10⁴ = 85.000 → "fator de 150 a 85 mil". Confere.
3. 400 K − 273,15 = 126,85 °C ≈ 127 °C; 500 K − 273,15 = 226,85 °C ≈ 227 °C. Confere.
4. 1.200 K − 273,15 = 926,85 °C → "perto de 930 °C". Confere.
5. 1 au = 149.597.870,7 km ≈ 149,6 milhões de km. Confere.
6. 1 × 10⁻⁸ = 1 / 100.000.000 → "menos de uma parte em 100 milhões". Confere.
7. Eixo direito da Fig. 1: a régua de tempo é a inversa do rendimento, deslocada (rendimento de cerca de 10⁻¹³·⁶ corresponde a 10⁶ anos; 10⁻⁷·⁵ a cerca de 1 ano). Leituras: 1.250 K → cerca de 0,8 ano ("da ordem de um ano"); 1.000 K → cerca de 4 × 10² anos ("centenas de anos"); 600 a 700 K → em torno de 10⁶ anos; 250 K → cerca de 2 × 10⁶ anos. Daí "da ordem de um milhão de anos ou mais".
8. 0,1 massa solar × 1.047,6 massas de Júpiter por massa solar = 104,8 ≈ 105 massas de Júpiter. Confere.
9. 391,6 g/cm² × 10.000 cm²/m² = 3.916.000 g/m² = 3,916 t/m² → "quase 4 toneladas por metro quadrado". Confere.
10. 3,802 × 10²⁹ erg/s × 10⁻⁷ W/(erg/s) = 3,802 × 10²² W. Confere.
11. Razão poeira/gás 0,0158 = 1,58%. Confere.
12. Fio de cabelo de 50 a 100 µm ÷ 0,1 µm = 500 a 1.000 vezes → "de 500 a mil vezes mais finos" (antes, "cerca de mil vezes").
13. 9 × 10⁻⁷ massa solar/ano × 332.946 massas terrestres por massa solar = 0,2997 massa terrestre/ano → "quase um terço da massa da Terra por ano". Confere.
14. Massa total da queda comum: Ṁ₀ × τ = 9 × 10⁻⁷ × 10⁵ = 0,09 massa solar; somada ao disco inicial de 0,01 → 0,10 massa solar, igual ao caso de referência. Confere.
15. Queda maciça: 5 × 10⁻⁶ × 10⁵ = 0,5 massa solar (mais 0,01 do disco) → "0,5 massa solar somados". 5 × 10⁻⁶ × 332.946 = 1,66 massa terrestre/ano → "mais de uma Terra e meia por ano". Confere.
16. Estrela de 0,1 massa solar: raio de corte 62,59 ÷ 19,79 = 3,16 = √10 → "cerca de três vezes menor em raio"; raios X 3,802 × 10²⁹ ÷ 3,802 × 10²⁸ = 10 e ultravioleta 10,9 ÷ 1,09 = 10 → "dez vezes mais fracos"; disco de 0,1 → 0,01 massa solar. Confere.
17. Teto de C/O no disco realista: carbono total 7,262 × 10⁻⁴ ÷ oxigênio nos gelos 9,359 × 10⁻⁴ = 0,776 ≈ 0,78. Soma de conferência: carbono = 3,631 (amorfo) + 1,501 (CO) + 1,465 (CO₂) + 0,417 (CH₃OH) + 0,250 (CH₄) + 0,001 (C₂H₂) = 7,265 × 10⁻⁴; oxigênio = 4,516 (H₂O) + 1,501 (CO) + 2 × 1,465 (CO₂) + 0,417 (CH₃OH) = 9,364 × 10⁻⁴. Confere (diferença de arredondamento na quarta casa).
18. Abundâncias iniciais: 3,631 × 10⁻⁴ por H₂ = 3,6 átomos de carbono amorfo por 10 mil H₂; 4,516 × 10⁻⁴ = 4,5 moléculas de água por 10 mil H₂. Confere.
19. Fração de carbono dos condritos enstatíticos: 0,001 a 0,004 = 0,1% a 0,4%; linha da Fig. 8 em 0,002 = 0,2%. Confere.
20. Limite de sublimação e condensação: γ ≤ 0,05 Ω → τ ≥ 1/(0,05 Ω) = 20/Ω; como o período é P = 2π/Ω, τ ≥ (20/2π) P = 3,18 P → "cerca de 3,2 órbitas". Confere.
21. Grãos pequenos contra seixos: taxa proporcional a 1/s e à massa; (0,1 cm ÷ 10⁻⁵ cm) × (0,03 ÷ 0,97) = 10⁴ × 0,0309 = 309 ≈ 300 vezes. Confere.
22. Coerência da Fig. 3 aos 2,5 milhões de anos: se quase todo o oxigênio do gás interno está no CO, que leva 64% do carbono, C/O ≈ 1 ÷ 0,64 ≈ 1,56, compatível com o patamar lido de 1,4 a 1,5.
23. Autoblindagem: tempo de mistura t = H²/ν; percorrer 4 H em vez de 1 H multiplica o tempo por 4² = 16 → "uma ordem de grandeza mais tempo". Confere.
24. Conservação de massa (leituras): CO, desvio final de cerca de 0,75% (< 1%); água, cerca de 3,9% (texto: 3%); ferro, cerca de −1,3% ("pouco mais de 1%").

## 6. Figuras

- fig01 (Fig. 1, p. 7): cores, curvas e eixos conferem com a imagem e a legenda original. Corrigida a frase sobre tempos de limpeza (agora leitura da reportagem, "da ordem de um milhão de anos ou mais"). Marcador depois do §13, que apresenta as taxas; os §14 e §15 comentam o gráfico. Posição correta.
- fig02 (Fig. 2, p. 9): colunas, cores, traços e épocas conferem; a leitura de que o carbono amorfo some a poucos décimos de au confere com o painel da referência. Marcador depois dos §19 e §20 (disco de referência e comparação). Correta.
- fig03 (Fig. 3, p. 9): curvas e valores lidos conferem (quase 90% de acetileno aos 100 mil anos; CO dominante e metano em segundo aos 2,5 milhões; C/O do gás perto de 1,4). Marcador depois do §21 (deriva rápida). Correta.
- fig04 (Fig. 4, p. 10): cenários, taxa de 5 × 10⁻⁶ e leitura de "traço até 1 a 3 au" conferem. Marcador depois do §24 (efeito da queda). Correta.
- fig05 (Fig. 5, p. 10): cenários e símbolos conferem; a escala do painel de cima começa perto de 6 × 10⁴ anos, a do de baixo em 10⁴; a legenda ("de 10 mil a 10 milhões de anos") é aceitável. Marcador depois do §25 (taxa de acreção). Correta.
- fig06 (Fig. 6, p. 11): faixa de 300 a 1.000 K, linha em 600 K e retângulo de Colmenares et al. conferem. Marcador depois dos §26 e §27 (quatro estágios). Correta.
- fig07 (Fig. 7, p. 12): cenários, estilos de traço (0,01%, 0,1%, 1%) e faixa de 400 a 1.000 K conferem (a curva de 1% da baixa viscosidade desce a cerca de 365 K). Marcador depois do §30 (linha do carbono). Correta.
- fig08 (Fig. 8, p. 13): faixas de 0,1% a 0,4%, linha em 0,2% e caixa dos condritos enstatíticos (1,5 a 2 au, 0,9 a 2,3 milhões de anos) conferem; corrigida a descrição da curva rosa (fotosfera, sem autoblindagem). Marcador depois do §32 e antes do §33, que lê o gráfico. Correta.
- fig09 (Fig. C.1, p. 19): curvas Hertz e ISM, cruzamento perto de 150 K e eixo direito de tempo de evaporação conferem. Marcador depois do §40 (as duas receitas). Correta.
- fig10 (Fig. C.2, p. 20): cores por espécie, curva de Owen para o CO e faixas de temperatura lidas conferem. Marcador depois do §41 (CO e CO₂). Correta.
- fig11 (Fig. F.1, p. 23): reservatórios, cores e desvio abaixo de 1% conferem; ajustado "Perto de" para "A partir de 500 mil anos". Marcador depois do §42 (teste do CO). Correta.
- fig12 (Fig. F.2, p. 23): reservatórios e crescimento da soma conferem (a imagem mostra perto de 4%; a legenda diz "alguns porcento"). Marcador depois do §43 (água). Correta.
- fig13 (Fig. F.3, p. 24): ferro acretado, ferro nos ventos e perda de pouco mais de 1% conferem. Marcador depois do §44 (ferro). Correta.
- fig14 (Fig. G.1, p. 24): intervalo de 2 a 5 au, épocas de 10 mil e 30 mil anos, estilos (contínuo para gelo, tracejado para vapor) e cores conferem. Detalhe não citado: o teste usa velocidade de fragmentação de 1 m/s, não os 2 m/s do caso de referência. Marcador depois do §45 (linhas de gelo e limitador de fluxo). Correta.
- Créditos: as 14 legendas trazem "Crédito: Burn et al. (2026), arXiv:2612.22639 (preprint) · reprodução para fins jornalísticos", como manda a ficha. Nenhuma legenda cita outra figura pelo número do artigo.
