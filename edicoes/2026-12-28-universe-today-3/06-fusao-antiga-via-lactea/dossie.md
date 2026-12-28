# Dossiê — A última grande fusão da Via Láctea e o grupo Tainá

Convenções: "FONTE" é o preprint arXiv:2604.14502v1 (16/4/2026, 11 páginas), com a página entre parênteses. "RESUMO PUBLICADO" é o resumo da versão final da revista, no registro do Crossref (DOI 10.1093/mnras/stag2079). "RAS" é o comunicado da Royal Astronomical Society (16/12/2026). "UT" é o post do Universe Today (19/12/2026). "CONTEXTO" é informação externa ao artigo. "CONTA" é cálculo feito para este dossiê, a apresentar como "pelas contas da reportagem". Gyr = bilhão de anos; dex = unidade logarítmica de abundância.

## ATENÇÃO — A IDADE MUDOU ENTRE O PREPRINT E A REVISTA

- FONTE (p. 1, 4, 7, 8): explosão de formação estelar há **11,2 ± 0,1 Gyr**, sem incerteza sistemática declarada.
- RESUMO PUBLICADO: **11,0 ± 0,1 (estatística) ± 1,5 (sistemática) Gyr**. Texto: "which we constrain to have occurred 11.0 ± 0.1(stat) ± 1.5(sys) Gyr ago. In terms of relative ages, this group points to a short-lived event within a few 100 Myr, as opposed to the generally raised star formation typical at high redshift."
- CONTA: a média ponderada (pesos 1/erro²) das nove idades da Tabela 1 do próprio preprint dá 11,02 ± 0,12 Gyr, ou seja, o valor da revista, não o 11,2 do preprint. Com os três aglomerados adicionais da p. 5, também dá 11,02. O preprint não explica como chegou a 11,2.
- Recomendação: usar como resultado o valor do artigo publicado, 11,0 ± 0,1 ± 1,5, e dizer que o preprint trazia 11,2 ± 0,1. O ±0,1 mede quão bem as idades concordam entre si; o ±1,5 mede quanto a escala inteira pode deslizar (de 9,5 a 12,5 Gyr, CONTA). Não escrever que a data é conhecida com precisão de 100 milhões de anos sem essa ressalva. "Há cerca de 11 bilhões de anos" é seguro em todas as versões.
- Os demais números deste dossiê vêm do preprint; o texto integral da revista não foi lido e pode diferir também neles.
- Outras mudanças visíveis no RESUMO PUBLICADO: some a frase "the most precise dating of this merger event"; some a idade de 10,9 ± 0,1 da GSE e a de 13,0 ± 0,5 (podem continuar no corpo; não verificado); a fusão é definida como a primeira passagem pericêntrica e a explosão que ela dispara; Ômega Centauri passa de "most likely candidate" a "we argue that ω Centauri is the surviving nuclear star cluster of the GSE galaxy"; a evidência da ressonância passa de "may have been affected" a "observational dynamical evidence it was affected by bar resonances explaining its retrograde lower energy orbit". O título ganhou "and its starburst".

## 1. Fato central

Chervin Laporte e Matthew Orkney mostram, combinando idades de estrelas e de aglomerados globulares da Via Láctea, que um grupo de aglomerados nascidos dentro da Galáxia, batizado de Tainá, tem idades concentradas em torno de 11 bilhões de anos, a mesma época em que a galáxia Gaia-Salsicha-Encélado (GSE) teria passado pela primeira vez perto do centro da Via Láctea; interpretam a coincidência como a marca da explosão de formação estelar provocada pela última grande fusão e argumentam que Ômega Centauri é o núcleo sobrevivente da galáxia engolida. Importa porque data o episódio por dois caminhos (estrelas e aglomerados) e indica que o disco já existia antes do choque.

Natureza do trabalho: reanálise de catálogos públicos de observações, com teste do método em simulações cosmológicas. Não houve observação nova, e a explosão de formação estelar é inferida, não vista.

## 2. Inventário de dados (FONTE, ordem do artigo)

### Registro
- Autores: Chervin F. P. Laporte (LIRA, Observatoire de Paris/CNRS; ICCUB, Universitat de Barcelona; IEEC; Kavli IPMU, Universidade de Tóquio) e Matthew D. A. Orkney (ICCUB; IEEC) (p. 1). Dois autores.
- Preprint: título "The Last Galactic Firework: Timing the last significant merger with stars, globular clusters and ωCentauri"; enviado ao arXiv em 16/4/2026; comentário "Submitted to MNRAS, 11 pages, 7 figures"; CC BY 4.0. Há só a versão 1.
- Revista: MNRAS 554(2), stag2079. O Crossref registra 10/12/2026 como data impressa e 16/12/2026 como data on-line, a mesma do comunicado da RAS. CC BY 4.0.
- Financiamento: ERC (Horizon 2020, contrato 852839), ANR (ANR-24-CPJ1-0160-01) e CEX2024-001451-M (p. 8). Supercomputadores MareNostrum 4 (Barcelona) e NYX (Universitat de Barcelona) (p. 8). "CL dedicates this to Thayenne" (p. 8): registro apenas; não especular.

### Introdução (p. 1-2)
- No modelo ΛCDM as galáxias crescem por hierarquia. A maioria das estrelas acretadas do halo de uma galáxia como a Via Láctea viria de poucas satélites maciças, tipicamente 1 a 3 dentro de 20 kpc do centro.
- Corolário usado no método: a relação idade-metalicidade do halo deve ser dominada pela satélite de maior massa, o que fixa a idade-limite da última grande fusão.
- A GSE responde por mais de 50% da massa do halo estelar dentro de 20 kpc ("up to more than 50%"). A contribuinte seguinte é a galáxia de Sagitário, com só 2 × 10^8 M☉ em estrelas.
- Sinais anteriores da GSE nos anos 2000 e em Deason et al. (2013) (nota 1).
- "Spin-up": faixa de metalicidade em que o movimento passa de desordenado a rotação organizada. Os autores sustentam que a transição abrupta reflete a última fusão, e não necessariamente a formação rápida do disco (contra a leitura de Belokurov & Kravtsov 2022).

### Métodos (p. 2)
- Aglomerados: catálogo de VandenBerg et al. (2013), 55 aglomerados com idade e metalicidade; posições, velocidades e movimentos próprios de Vasiliev & Baumgardt (2021), com Gaia eDR3.
- Estrelas: subgigantes de Xiang & Rix (2022), do levantamento LAMOST, com movimentos próprios do Gaia DR3 e idades espectrofotométricas. Corte escrito como "τ/σ_τ ≤ 10" (ver inconsistências). O número de estrelas usado não está na fonte.
- Distância do Sol ao centro: 8,122 kpc; altura do Sol sobre o plano: 20,8 pc; movimento solar (12,9; 245,6; 7,78) km/s.
- Potencial gravitacional de Bovy (2015), modificado.
- Circularidade orbital η = Lz/Lcirc: 1 é órbita circular no sentido da rotação; perto de 0, órbita radial, sem rotação líquida; negativa, sentido contrário.

### Tabela 1 (p. 2) — idade em Gyr, [Fe/H], log da massa em M☉
Tainá (nove, numerados de 0 a 8):
- 0 NGC 5927: 10,75 ± 0,38; -0,29; 5,63
- 1 NGC 6304: 11,25 ± 0,38; -0,37; 5,15
- 2 NGC 6352: 10,75 ± 0,38; -0,62; 4,82
- 3 NGC 6366: 11,00 ± 0,50; -0,59; 4,53
- 4 NGC 6496: 10,75 ± 0,38; -0,46; 5,11
- 5 NGC 6624: 11,25 ± 0,50; -0,42; 5,23
- 6 NGC 6637: 11,00 ± 0,38; -0,59; 5,29
- 7 NGC 6652: 11,25 ± 0,25; -0,76; 4,90
- 8 NGC 6838: 11,00 ± 0,38; -0,82; 4,48

Proto-Via Láctea (seis, 9 a 14):
- 9 NGC 104: 11,75 ± 0,25; -0,76; 6,0
- 10 NGC 6171: 12,00 ± 0,75; -1,03; 5,08
- 11 NGC 6218: 13,00 ± 0,50; -1,33; 5,16
- 12 NGC 6362: 12,5 ± 0,25; -1,07; 5,01
- 13 NGC 6717: 12,5 ± 0,50; -1,26; 4,50
- 14 NGC 6723: 12,5 ± 0,25; -1,10; 5,37

GSE, os quatro mais ricos em metais (0 a 3):
- 0 NGC 362: 10,75 ± 0,25; -1,30; 5,61
- 1 NGC 1261: 10,75 ± 0,25; -1,27; 5,35
- 2 NGC 1851: 11,00 ± 0,25; -1,18; 5,57
- 3 NGC 2808: 11,00 ± 0,38; -1,18; 5,99

Idades e metalicidades de VandenBerg et al. (2013); massas de Kruijssen et al. (2019), com magnitudes de Harris (1996). CONTA: as idades individuais de Tainá vão de 10,75 a 11,25 Gyr, faixa de 0,5 Gyr, compatível com os próprios erros; as massas atuais vão de cerca de 30 mil a 430 mil M☉ e somam cerca de 1,3 milhão.

### Quantos aglomerados tem Tainá
- Tabela 1 e p. 4: nove.
- P. 5: há mais três com idades semelhantes em outros estudos, de fora do catálogo: NGC 6441 (11,26 ± 0,90; Dotter et al. 2011), NGC 6528 e NGC 6553 (11,0 ± 0,5; Ortolani et al. 2025). Aqui a inclusão é condicional: "If we were to consider these...".
- Conclusão (ii), p. 8: lista os doze como Tainá, sem a ressalva.
- Imagem do comunicado: "8 bright compact globular clusters". A contagem na imagem confirma oito pontos. É ilustração feita a partir de simulação; a RAS não explica a diferença. Não confirmado se a versão da revista mudou a lista. Sugestão: "nove aglomerados na tabela do preprint, com três candidatos adicionais".

### Resultados (p. 2-4)
- Duas sequências no plano idade-metalicidade: a de dentro (in situ) e a majoritariamente de fora (ex situ); separam-se em [Fe/H] ≈ -1,5 nas idades mais antigas.
- Curvas de evolução química que só guiam o olhar (modelo leaky-box). Via Láctea: M* = 6 × 10^10 M☉, β = 0,3, início em 13,2 Gyr. GSE: M* = 4 × 10^8 M☉, de 13,1 a 10,0 Gyr.
- Ômega Centauri: a população mais rica em metais tem idade de 11 Gyr e metalicidade mediana -1,3 (Clontz et al. 2024), como os quatro aglomerados mais ricos em metais da GSE; os aglomerados da GSE seguem de perto a relação idade-metalicidade de Ômega Centauri.
- Spin-up (η mediano = 0,5) em [Fe/H] = -1,2. A curva deixa η ≈ 0 em [Fe/H] ≈ -1,33, tomado como limite superior para o início da formação do disco.
- NGC 6218, o aglomerado in situ mais antigo no disco, tem essa mesma metalicidade e 13 ± 0,5 Gyr: "a clue" de um protodisco já em rotação em z = 4.
- Precisão típica: idades de aglomerados, σ/τ ~ 0,05; de estrelas, ~ 0,1. O erro achata artificialmente a relação das estrelas em épocas remotas.
- Estrelas do halo (-0,3 < η < 0,3): a mediana cruza [Fe/H] = -1,2 em cerca de 11 Gyr. É a primeira datação, independente dos aglomerados.
- Tainá: circularidades de 0,0 a 1,0, dispersão de metalicidade de 0,5 dex. Lido na Figura 3: cinco em órbitas de disco (0 a 4) e quatro em órbitas de halo (5 a 8); o texto diz "about half".
- Mecanismo: na colisão, o gás da galáxia hospedeira perde momento angular, cai para o centro e forma estrelas e aglomerados; simulações preveem gás com -0,3 < η < 1,0.
- Média ponderada de Tainá: 11,2 ± 0,1 Gyr, z ~ 2,5 (ver o alerta do topo).
- Quatro aglomerados da GSE: 10,9 ± 0,1 Gyr. CONTA: 10,85 ± 0,13, compatível. A GSE teria tido a própria explosão antes de se desfazer.
- Proto-Via Láctea: 0 < η < 0,8, mais de 11 Gyr: a Galáxia já girava antes da fusão (p. 4).

### Discussão (p. 5-8)
- Só VandenBerg et al. (2013) foi usado, por ser o maior conjunto com idades derivadas de modo uniforme; misturar métodos introduziria vieses.
- Kraken/Heracles: fusão anterior hipotética. Os autores não a testam: as subgigantes do LAMOST não sondam bem a região mais interna. O 4MOST poderá.
- NGC 6121 (M4): Massari et al. (2026) veem três sequências, uma talvez de Kraken. Laporte e Orkney dizem que o resultado depende inteiramente de M4 pertencer a Kraken e contestam: ela ocupa a energia mais alta entre os candidatos, quando deveria estar entre as mais baixas; e sua química é in situ. Carretta et al. (2013): [Fe/H] = -1,17; [Mg/Fe] = 0,55 ± 0,01; [Al/Fe] = 0,58 ± 0,03. Lido na Figura 4 (APOGEE): cerca de -1,05; 0,35; 0,46. É disputa aberta; tratar como argumento dos autores.
- Massa estelar da GSE: 3 × 10^8 a 1 × 10^9 M☉ (p. 6).
- Rivais para a origem de Ômega Centauri: Sequoia (Myeong et al. 2019) e Nephele (Pagnini et al. 2025). Os autores acham improvável que duas ou três galáxias de massa e história parecidas tenham caído ao mesmo tempo; Sequoia seria a parte externa, pobre em metais, da GSE. Pagnini et al. não afirmam que Nephele seja separada da GSE.
- Enigma da órbita: Ômega Centauri é retrógrada, enquanto os destroços da GSE quase não têm rotação líquida, e está mais funda no poço gravitacional. A fricção dinâmica sozinha não explicaria as duas coisas.
- Proposta: ressonância 1:1 com a barra. Na simulação de Tomlinson et al. (2026), leva uma estrela de órbita levemente prógrada a retrógrada em cerca de 1 Gyr. Deslocamento necessário: ΔE ~ 5 × 10^4 km²/s², ΔLz ~ 500 km/s kpc. A barra teria se formado e evoluído nos últimos 10 a 8 Gyr.
- Catálogo de Li et al. (2024), com os cortes da p. 7: paralaxe/erro > 5; magnitude BP < 16,5; temperatura < 5200 (K, unidade não escrita na fonte); log g < 3,5; metalicidade entre -1,9 e -1,3; abundância de elementos alfa > 0,1; distância < 1000 kpc. O centro da GSE é mais rico em metais que o entorno em ≈ 0,25 dex. Uma crista diagonal pobre em metais liga-o à vizinhança de Ômega Centauri. Classificação dos autores: "tentative evidence".
- Cronologia (p. 7): disco de alto-α em 5 < z < 2,5; fusão há 11 Gyr, z ~ 2,5; explosões nas duas galáxias; formação do Splash; barra em ≳ 8 Gyr. A queda na densidade de estrelas com -1 < [Fe/H] < -0,5 mais jovens que 10 Gyr indica crescimento posterior tranquilo.

### Apêndices A e B (p. 9-11)
- Simulações Auriga: 30 galáxias de massa semelhante à da Via Láctea. Mostradas duas: Au-18 (fusão tipo GSE) e Au-24 (tipo Kraken e tipo GSE).
- Nas duas, explosão de formação estelar logo após o pericentro. O método recupera a época mesmo com erro de 10% nas idades. O Auriga não tem resolução para formar aglomerados: Tainá não é reproduzida diretamente.
- Fração das estrelas ex situ selecionadas vinda da última fusão: 49% em Au-18, 36% em Au-24; esperado ~50% na Via Láctea.
- Au-18: pericentro em 8,9 Gyr. Picos de densidade (M☉ kpc^-3): satélite a) 3,0 × 10^7 (9,8 Gyr), b) 6,3 × 10^7 (9,3), c) 1,4 × 10^8 (9,0); hospedeira d) 8,0 × 10^8 (9,0), e) 3,8 × 10^9 (8,8), f) 1,8 × 10^9 (8,5). A satélite tem sua explosão na aproximação final; a hospedeira, uma muito mais intensa logo depois. CONTA: de d) para e), o pico sobe quase cinco vezes.
- As datas da simulação são as da galáxia simulada, não as da Via Láctea.

### Inconsistências internas da fonte (registradas, não resolvidas)
1. 11,2 ± 0,1 contra a média da Tabela 1 (11,02) e a versão publicada (11,0).
2. Tainá com nove ou doze membros (acima).
3. O aglomerado que ancora o disco é NGC 6218 nas p. 2-3 e "NGC 6652" nas p. 7 e 8. NGC 6652 é membro de Tainá, com 11,25 Gyr; 13,0 ± 0,5 só combina com NGC 6218. Usar NGC 6218.
4. A legenda da Figura 3 fala em linha verde; na figura ela é azul.
5. A legenda da Figura 4 escreve "NGC 304"; texto e figura, NGC 6304.
6. Joelho da curva: ~-1,4 na legenda da Figura 2; -1,33 no texto.
7. O corte "τ/σ_τ ≤ 10", ao pé da letra, manteria as idades menos precisas; provável inversão. Não reproduzir a fórmula.
8. P. 9: a densidade do gás da satélite sobe "over half an order of magnitude" até c); vale de a) para c), não de b) para c).
9. Nota 5: metalicidades de Ômega Centauri "as high as ~0.75-0.5", provável perda de sinal de menos. Não usar.

## 3. Citações possíveis

Do artigo (preprint):
1. "To our knowledge, this is the strongest constraint on timing the GSE-merger." (p. 4; frase do preprint, anterior à incerteza sistemática da versão final: usar com cautela)
2. "From the Tupi-Guarani origin word signifying “star” or “morning star”, marking this new rebirth phase in the lifetime of the Galaxy." (p. 2, nota 3)
3. "the present-day distribution is not synonymous with the distribution at birth" (p. 3)
4. "GCs are a porous tracer of Galactic chemical evolution" (p. 3)
5. "Such a distribution clearly testifies that prior to the GSE merger the MW was already a rotationally supported system." (p. 4)
6. "Our method seems to tell a consistent story, but does it hold?" (p. 4)
7. "it seems highly unlikely that two separate galaxies with similar chemical evolutionary tracks could merge with the MW at the exact same time" (p. 5)
8. "This leaves us, however, with an apparent dynamical puzzle." (p. 6)
9. "We suggest this may be tentative evidence for a bar driven resonance in the stellar halo which may have affected ωCen." (p. 7)
10. "A thorough investigation is beyond the scope of this contribution" (p. 7)
11. "Auriga lacks the fidelity to form star clusters of its own, so we cannot compare to the observational data in this case." (p. 9)

Do comunicado da RAS (falas em comunicado, não ao Universe Today):
12. Orkney: "It has long been thought that a massive galactic merger would trigger a fantastic explosion of star formation, but now we have the first direct evidence that this happened in the Milky Way."
13. Laporte: "Omega Centauri's origin has been a mystery and subject of debate for almost 40 years, but we think we might have cracked the code."
14. Laporte: "For the first time, the formation history and the orbital dynamics fit into one coherent picture. Future observations and modelling may firm up the scenario presented here."

O post do Universe Today não traz entrevista própria.

## 4. Ressalvas e limitações

- Escala absoluta das idades: ±1,5 Gyr sistemático (RESUMO PUBLICADO). O preprint não a trata.
- Cada idade de Tainá tem erro de 0,25 a 0,5 Gyr; o ±0,1 é do conjunto e supõe erros independentes entre si (a segunda parte é leitura nossa da média ponderada).
- Aglomerados são poucos e "porosos" como traçadores; a mediana das estrelas é achatada pelos erros.
- As estrelas de campo não servem para datar melhor o disco: os erros disparam com a idade (p. 3).
- Amostra restrita a um catálogo de 55; a região interna é mal amostrada pelo LAMOST.
- [Fe/H] ≈ -1,33 é limite superior; z ≳ 4 vale "at face value" (p. 8). A RAS diz que o disco "may already have been forming" e "If confirmed".
- Ressonância com a barra: evidência "tentative"; há contaminação in situ que não se elimina sem abundâncias de alumínio (p. 7).
- Ligação com Ômega Centauri: argumento por coincidência de idade e química e por parcimônia (navalha de Occam), com hipóteses rivais.
- Leitura de gráfico: em Au-18 a mediana do halo encontra a linha do spin-up por volta de 10 Gyr, e o pericentro está em 8,9; os autores dizem "close to". É aproximação visual nossa.
- "Primeira evidência direta" é fala de Orkney; a mesma dupla já interpretava aglomerados de cerca de 11 Gyr como sinal da explosão em Orkney & Laporte (2025, arXiv:2509.09576). O novo aqui é o nome Tainá, a média do grupo, a simultaneidade com a GSE e a ligação com Ômega Centauri e a barra (síntese nossa).

### Comunicado e post contra o artigo
- RAS: "only a few hundred million years" coincide com o RESUMO PUBLICADO; o preprint não traz essa duração.
- RAS: aglomerados "near the centre". Tabela e Figura 1: quase todos os aglomerados do ramo da Via Láctea têm raio-guia menor que 5 kpc.
- RAS: disco "more than 12 billion years ago". FONTE: z ≳ 4 e 13,0 ± 0,5 Gyr. Compatíveis.
- RAS: "corridor of stars". FONTE: crista no plano energia-momento angular, não trilha visível no céu, feita de estrelas de campo pobres em metais.
- RAS: Laporte fala em "almost 40 years"; o texto do comunicado, em "more than four decades". Não harmonizar; de preferência, "décadas".
- UT, a não repetir: "Cervin" (é Chervin); a Via Láctea "not too different from now" (a fonte só diz que o disco já girava ou se formava); trilha "from the GSE clusters" (liga os destroços da GSE); a barra "kicked" por bilhões de anos (na simulação citada, cerca de 1 Gyr).
- UT: GSE com "a quarter the size". O artigo não dá a razão entre as massas. CONTEXTO: Helmi et al. (2018) estimaram 4:1; Orkney & Laporte (2025) favorecem razões menores que 1:4. As massas da p. 2-3 (6 × 10^10 e 4 × 10^8) não servem para isso, porque a primeira é a da Via Láctea atual.
- UT: fusões menores "as recently as 2.7 billion years ago": não está no artigo; não confirmado. O artigo cita Sagitário e a Grande Nuvem de Magalhães como eventos posteriores.

## 5. Mapa de contexto

- Hierarquia e halo: White & Rees (1978); Bullock & Johnston (2005); Robertson et al. (2005); Fattahi et al. (2020).
- Descoberta da GSE: Belokurov et al. (2018), Helmi et al. (2018), Haywood et al. (2018), após os dados do Gaia; sinais anteriores em Chiba & Beers (2000), Brook et al. (2004), Meza et al. (2005).
- Splash, estrelas do disco antigo jogadas no halo: Di Matteo et al. (2019); Belokurov et al. (2020).
- Ômega Centauri como núcleo de galáxia: Freeman & Bland-Hawthorn (2002), Meza et al. (2005), Limberg et al. (2022). A ideia não é nova, e os autores o dizem.
- Idades de Ômega Centauri: Clontz et al. (2024).
- Terceira fusão, anterior: Kruijssen et al. (2019), Massari et al. (2019), Horta et al. (2021). CONTEXTO: o resumo de Massari et al. (2026, arXiv:2601.18896) situa esse evento cerca de 1,8 bilhão de anos antes da GSE e põe a GSE há 10 bilhões de anos, data diferente da deste estudo.
- Barra: Dillamore et al. (2022, 2023), Tomlinson et al. (2026), Sanders et al. (2024), Haywood et al. (2024).
- Implicações: disco formado mais cedo; aglomerados como relógio de fusões; GSE e Ômega Centauri numa só história.
- Próximos passos: novas liberações do Gaia, 4MOST (barra e região interna), idades estelares melhores (início do disco), e Andrômeda, que segundo trabalhos citados teve fusão maior há 2 a 3 Gyr (Hammer et al. 2018; D'Souza & Bell 2018); com idades de aglomerados do JWST, o método poderia ser aplicado lá.
- CONTEXTO, Andrômeda no futuro: Sawala et al. (arXiv:2408.00064) calculam probabilidade próxima de 50% de não haver fusão com a Via Láctea nos próximos 10 bilhões de anos. Nunca dar a colisão como certa.
- CONTEXTO, Ômega Centauri: Häberle et al. (2024, Nature 631, 285-288) viram sete estrelas rápidas nos 3 segundos de arco centrais e inferiram buraco negro de pelo menos cerca de 8.200 M☉, candidato a massa intermediária. O preprint não trata disso.

## 6. Lacunas para o leitor leigo (CONTEXTO, salvo indicação)

- **Aglomerado globular**: conjunto quase esférico de centenas de milhares de estrelas presas pela própria gravidade, em geral muito antigas. Como a maioria nasce em época próxima, dá para datar o conjunto.
- **Como se data um aglomerado**: estrelas de maior massa esgotam antes o hidrogênio central e saem da sequência principal. O ponto em que isso ocorre no diagrama cor-brilho indica a idade, por comparação com modelos. Distância, composição e física dos modelos deslocam todas as idades juntas: daí a incerteza sistemática.
- **Subgigante**: estrela que acabou de esgotar o hidrogênio do núcleo e caminha para gigante vermelha. A fase é curta e o brilho depende bastante da idade, o que a torna bom relógio.
- **Metalicidade, [Fe/H]**: quantidade de ferro em relação ao hidrogênio, comparada à do Sol, em escala logarítmica: 0 é igual à solar; -1, um décimo. Cada geração de estrelas enriquece o gás. CONTA: -1,33 é cerca de 1/21 do Sol; -1,2, cerca de 1/16.
- **In situ e ex situ**: nascido na própria galáxia ou trazido de fora.
- **Halo e disco**: o disco é achatado e gira de forma organizada; o halo é difuso, com órbitas em todas as direções.
- **Circularidade** (definição da FONTE, p. 2): quanto a órbita se parece com um círculo no sentido da rotação.
- **Energia e momento angular**: grandezas que mudam pouco ao longo da órbita; estrelas de mesma origem ficam agrupadas nesse plano mesmo espalhadas pelo céu.
- **Pericentro**: ponto da órbita mais próximo do centro. A primeira passagem é o choque mais violento para o gás.
- **Explosão de formação estelar**: período em que uma galáxia forma estrelas muito acima do ritmo habitual. Não é explosão de matéria.
- **Gaia-Salsicha-Encélado**: "Salsicha" vem da forma alongada das velocidades das estrelas; "Encélado", do gigante da mitologia grega, filho de Gaia. Os nomes vieram de dois grupos independentes em 2018.
- **Desvio para o vermelho (z)**: mede quanto o Universo se expandiu desde a emissão da luz. CONTA (cosmologia do Planck): z = 2,5 é cerca de 11,2 bilhões de anos atrás; z = 4, cerca de 12,2. Idade do Universo: 13,8 bilhões de anos.
- **Barra e ressonância**: a barra é a estrutura alongada de estrelas no centro da Via Láctea, que gira. Na ressonância, os encontros se repetem no mesmo ritmo e pequenos puxões se acumulam, como empurrar um balanço na hora certa.
- **Órbita retrógrada**: sentido contrário ao da rotação da Galáxia.
- **Fricção dinâmica**: freio gravitacional; um corpo de grande massa atrai estrelas que se acumulam atrás dele e o desaceleram.
- **Elementos alfa e disco de alto-α**: magnésio e afins vêm de supernovas de estrelas de grande massa, que explodem cedo; o ferro chega depois, em boa parte de supernovas tipo Ia. Muito magnésio em relação ao ferro indica formação rápida e antiga.
- **Gaia, LAMOST, APOGEE, 4MOST**: satélite da ESA que mede posições e movimentos; telescópio de levantamento espectroscópico na China; levantamento espectroscópico no infravermelho; instrumento de levantamento no telescópio VISTA, do ESO, no Chile.
- **Tainá** (FONTE, nota 3): os autores dizem que a palavra, de origem tupi-guarani, significa "estrela" ou "estrela da manhã". Atribuir a eles. CONTEXTO: tupi-guarani é família de línguas, não uma língua.
- **Nomes populares** (CONTEXTO): NGC 104 é 47 Tucanae; NGC 6838, M71; NGC 6637, M69; NGC 6121, M4; NGC 6218, M12; NGC 6171, M107.

## 7. Analogias e aberturas

Analogias:
1. Relógios de uma mesma casa: todos podem estar adiantados igual (erro sistemático), mas, se marcam a mesma hora entre si, sabe-se que foram acertados juntos. É a diferença entre ±1,5 e ±0,1.
2. O balanço: empurrões no ritmo certo mudam o movimento, como a barra faria com Ômega Centauri.
3. O caroço da fruta: a polpa (a galáxia) se desfaz e o caroço (o núcleo denso) resiste.

Aberturas:
1. O céu austral: Ômega Centauri, visível a olho nu como mancha em local escuro, talvez seja o que restou de uma galáxia inteira.
2. O nome: uma palavra de origem tupi-guarani agora designa um grupo de aglomerados nascidos juntos há cerca de 11 bilhões de anos.
3. A Via Láctea jovem, antes do Sol e da Terra, com o gás despencando para o centro durante a passagem da vizinha (cena inferida de simulações: dizer isso).

## 8. Inventário visual

Legendas originais do artigo, na íntegra; a transcrição também está em figuras.json.

### fig01 — Figure 1 (p. 3)

Figure 1. Left panel: Age–metallicity relation for the VandenBerg et al. (2013) GCs. Large hexagons and stars correspond to MW-branch GCs while pentagons highlight the most metal-rich GCs associated with the GSE. White pentagons represent other GSE-related candidate GCs identified in the vicinity of the GSE debris of (Belokurov et al. 2020). Other inner-MW GCs with E ≤ −1.5 × 10^5 km2 s2 are highlighted as large filled grey circles while outer GCs (E > −1.5 × 10^5 km2 s2) are represented by smaller filled ones. The cluster sitting at 9 Gyr is Pal 12 which is associated to the Sagittarius dwarf galaxy (Ibata et al. 1994). Age–metallicity relations for the MW and GSE are shown as the thick green and red bands respectively, these are meant to guide the eye on the two sequences. NGC 6121 is highlighted in gold-yellow because its chemistry is consistent with it being in-situ. We will argue that it is most likely a MW-branch GC in section 4. Mean ages of stellar populations of different metallicity bins in the nuclear star cluster ωCentauri (ωCen) from Clontz et al. (2024) are shown as blue stars. Middle panel: Energy versus angular momentum plane. The background density map corresponds to the distribution of subgiants from Xiang & Rix (2022). Despite being a survey in the Northern hemisphere, LAMOST has numerous stars with guiding radii satisfying 0 < Rg < 5, enabling it to probe the formation of the inner MW. MW-branch GCs colour-coded by their ages are mostly confined to the inner MW (Rg < 5 kpc), with the exception of NGC 104 which has a guiding radius of Rg ∼ 8 kpc. The most metal-rich GSE GCs cluster are not surprisingly in the region where the GSE is most prominent in Gaia DR3 (see Belokurov et al. 2020; Orkney & Laporte 2025). We also highlight the other GSE-related GCs as pentagons. ωCen’s location is E − Lz is also highlighted. Right panel: Same as the middle panel, except that the GCs are colour-coded according to their metallicity.

### fig02 — Figure 2 (p. 4)

Figure 2. Circularity versus metallicity diagram for stars and GCs in the MW. The solid black line marks the median curve for the stars. As expected, the curve flattens to η ∼ 0 at the metal-poor end (−2.5 < [Fe/H] < −1.5), consistent with a velocity dispersion dominated system. Around [Fe/H] ∼ −1.4 we notice a sharp inflection point where the curve abruptly rises and reaches η = 0.5 at a metallicity of [Fe/H]spinup = −1.2, which marks the spinup. This eventually plateaus about η ∼ 1 by [Fe/H] = −0.5, at which point the system is fully rotationally supported. The 4 GSE most metal-rich GCs are as expected clustered around η ∼ 0. The starburst MW GCs span a wide range of circularities as expected from galaxy formation models (Orkney & Laporte 2025). The proto-MW GCs with ages τ > 11 Gyr have circularities ranging 0 < η < 0.8. Such a distribution clearly testifies that prior to the GSE merger the MW was already a rotationally supported system.

### fig03 — Figure 3 (p. 5)

Figure 3. Age–metallicity relations for the MW. Left panel: Age–metallicity relation for a sample of stars (background hexabinned data) and GCs (symbols similar to Fig. 1) with halo kinematics defined as −0.3 < η < 0.3. The horizontal dashed line marks the spinup metallicity [Fe/H] = −1.2. The thick green line is the median of the relation and its intersection with the spinup metallicity marks the time of the pericentric passage of the last significant merger (i.e. the GSE) at τperi ∼ 11 Gyr. This time coincides also with the age of the starburst GCs and 4 of the most metal-rich GCs in the GSE (including the age of the most metal-rich populations of ωCen). Right panel: Age–metallicity relation of a sample of disc stars and GCs defined as 0.5 < η < 1. Again, about half the starburst GCs have large circularities suggesting that these were already forming in a rotationally supported system. This is further corroborated by the fact that the pre-starburst GCs also have large circularities suggesting that the high-alpha disc was already in the process of formation at z ≥ 4.

### fig04 — Figure 4 (p. 6)

Figure 4. Top panel: [Mg/Fe] versus [Fe/H] abundance diagram for APOGEE stars with energies E < −1.5 ⋅ 10^5 km2 s−2 and individual cluster abundances for NGC 6121, NGC 6838 and NGC 304 in red, orange and yellow respectively. Bottom panel: [Al/Fe] versus [Fe/H] abundance diagram for APOGEE stars with energies E < −1.5 ⋅ 10^5 km2 s−2 and individual cluster abundances for NGC 6121, NGC 6838 and NGC 304. All three clusters have abundances consistent with them being being in-situ according to the diagnostics from Hawkins et al. (2015); Belokurov & Kravtsov (2022)

### fig05 — Figure 5 (p. 7)

Figure 5. E−Lz plane some with density contours for the GSE where it is most prominently identified in the Gaia data (Belokurov et al. 2023) and location of ωCen (star). Top panel: Logarithmic star counts. Bottom panel: Same plane colour coded by metallicity [M/H]. The core of the GSE is more metal-rich than its surrounding by ≈ 0.25 dex. A diagonal metal-poor ridge connecting back to the GSE debris centroid bound by two more metal-rich regions can be seen with striking qualitative similarity with the prediction of bar driven resonance imprints on stellar halos in Tomlinson et al. (2026). This may be tentative evidence for a bar driven resonance in the stellar halo which may have affected ωCen’s past orbit.

### fig06 — Figure A1 (p. 10)

Figure A1. Top panels: a 2D stellar mass-weighted histogram of the stars in each Auriga galaxy. The top axis includes the normalised 1D star formation rate in bins of 50 Myrs. The black lines shows the running median, determined as the stellar mass-weighted median of ±5 histogram columns (i.e. ±250 Myrs). The black-white dashed lines mark the pericentre time of the last significant merger in each simulation. The red lines mark the characteristic metallicity for which stars have a median orbital circularity of η(z = 0) = 0.5, which we define to be the spin-up. Bottom panels: These panels show the same, but for a limited sample of stars on halo-like orbits −0.3 < η(z = 0) < 0.3 and outside the disc plane Rz > 3 kpc. This selection contains both in- and ex-situ stars, and the ex-situ portion hosts a high fraction of stars that came from the last significant merger (49% for Au-18 and 36% for Au-24, where we would expect ∼ 50% for the MW).

### fig07 — Figure B1 (p. 11)

Figure B1. An illustration of the last significant merger in Au-18. The black-and-white image shows the progression of the gas across a series of simulation snapshots, where the movement of the merger takes place from left-to-right. The simulation frame has been aligned on the orbital trajectory of the merger, such that any deviations above/below the x–y plane are minimised. The final snapshot on the right-side of the image shows the colliding gas between the merger and host galaxies. The full merger path is indicated by the trail of black chevrons, for which the inter-chevron spacing gives an idea of the merger velocity. There are a series of circular zoom-in panels which show the star-forming gas within a 30 kpc window in both the merger (top) and host (bottom) galaxies at a selection of lookback times. Instances where there is an elevated star formation rate are highlighted with an orange sunburst graphic. The peak gas densities achieved, in units of M⊙ kpc−3, are as follows: a) 3.0 × 10^7, b) 6.3 × 10^7, c) 1.4 × 10^8, d) 8.0 × 10^8, e) 3.8 × 10^9, f) 1.8 × 10^9. This demonstrates how the merging galaxy undergoes a starburst during its final approach towards its orbital pericentre, whereas the host galaxy undergoes a much more intense starburst immediately after the merger pericentre.

### fig08 — Imagem do comunicado da RAS (não numerada; fora do artigo)

A simulated image of what the merger between the infant Milky Way and the Gaia-Sausage-Enceladus galaxy - hosting ωCen at its centre - might have looked like, triggering a central star formation burst in the proto-Milky Way (shown by 8 bright compact globular clusters). The images were constructed using simulations run on the Nyx supercomputer at the University of Barcelona. The image creation was achieved with assistance from the ArtPop tool. The image of ωCen is a real image, and it comes from ESA. Their credits are listed as: NASA, ESA and the Hubble Heritage Team (STScI/AURA) Acknowledgement: A. Cool (San Francisco State Univ.) and J. Anderson (STScI).

## 9. Imagens acrescentadas

Total: 11 (7 figuras do artigo, 1 do comunicado da RAS e do post, 3 de acervo). As figuras 1 a 7 não mudaram.

- **fig08** (já presente): trocada pela cópia maior da mesma imagem, do comunicado da RAS, reduzida a 1.800 px. É também a única imagem do post do Universe Today, que por isso não entrou de novo. CC BY 4.0. Rende mais na abertura, junto do fato central.
- **fig09** Ômega Centauri: ESO, eso0844a, https://www.eso.org/public/images/eso0844a/, CC BY 4.0. Lado do trecho sobre Ômega Centauri como possível núcleo da GSE. É argumento dos autores, não fato estabelecido.
- **fig10** NGC 6652, membro 7 do grupo Tainá: ESA/Hubble, potw2331a, https://esahubble.org/images/potw2331a/, CC BY 4.0. Lado da apresentação do grupo Tainá ou da explicação do que é um aglomerado globular.
- **fig11** Céu do Gaia (segunda liberação de dados, 2018): ESA, https://www.esa.int/ESA_Multimedia/Images/2018/04/Gaia_s_sky_in_colour2, CC BY-SA 3.0 IGO. Lado do trecho sobre a descoberta da GSE e os dados do Gaia. O mapa é ilustração do levantamento, não figura do estudo.
