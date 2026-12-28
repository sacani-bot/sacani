# DOSSIÊ — DESI 1917, a estrela quase sem ferro e com estrôncio e bário em excesso

Convenções: "p. N" é a página do artigo (Aguado et al. 2026, ApJL 1013, L48); "ESO" é o comunicado eso2616, de 18 de dezembro de 2026; "UT" é o post do Universe Today de 19 de dezembro de 2026. "Conta da redação" marca cálculo que não está na fonte.

## 1. Fato central em uma frase

Uma equipe liderada por David Aguado (Instituto de Astrofísica de Canarias, Espanha) descreveu em The Astrophysical Journal Letters, em 18 de dezembro de 2026, a estrela DESI 1917, achada nos dados do instrumento DESI (Arizona) e analisada com o Gran Telescopio Canarias e o VLT: nenhuma linha de ferro aparece no espectro ([Fe/H] < −5,6, limite superior), e ainda assim ela traz carbono, nitrogênio e oxigênio em excesso extremo e, o que é inédito nesse regime, estrôncio e bário muito altos em relação ao ferro, combinação que os modelos de supernovas fracas das primeiras estrelas não explicam sozinhos.

Natureza do trabalho: descoberta observacional, com análise espectroscópica de uma única estrela, comparação com modelos teóricos de nucleossíntese e cálculo de órbita. A química é medida; a origem dela é interpretação e segue em aberto.

## 2. Inventário de dados

### Publicação e autoria (p. 1, 2, 9)
- Título: "DESI 1917: A Stellar Messenger from the Early Universe". ApJL 1013:L48 (15 p.), número de 20 de dezembro de 2026. DOI 10.3847/2041-8213/aec841.
- Recebido em 15 de outubro de 2026; revisado em 21 de novembro; aceito em 25 de novembro; publicado em 18 de dezembro de 2026 (p. 2).
- 61 autores (contagem da redação na lista da p. 1) e 57 afiliações numeradas. "This Letter is a DESI Collaboration publication" (p. 2).
- Licença CC BY 4.0 (p. 2).
- Brasil: L. Beraldo e Silva, afiliação 9, só o Observatório Nacional, Rio de Janeiro; K. Cunha, afiliações 11 e 12, Steward Observatory (University of Arizona) e Observatório Nacional, Rio de Janeiro (p. 1; confirmado no ESO). A seção de contribuições (p. 9) não individualiza o papel de nenhum dos dois: não atribuir tarefa a eles.
- Contribuições (p. 9): D. Aguado reduziu e analisou os dados do GTC e do VLT e liderou a redação; C. Allende Prieto analisou os dados do DESI e escolheu os alvos; S. Koposov refinou a órbita e fez as análises RVS e RVJ; R. Rebolo ajudou a conceber e coordenar o programa no GTC; J. I. González Hernández, R. Ezzeddine, A. Burgasser, M. Heiger, R. Zhang, V. Belokurov e A. Ruiz del Pozo aparecem com funções específicas.
- Financiamento: projeto OUTLIERS, do Conselho Europeu de Pesquisa (ERC), nº 101221278, entre outros (p. 9).
- Uso declarado de IA (p. 9): ChatGPT para edição linguística limitada; Codex para formatar a Figura 1 e instalar e executar o StarFit; decisões científicas e texto final dos autores.
- Dados das figuras no Zenodo, doi:10.5281/zenodo.23362121; espectros VLT e GTC a pedido (p. 9).
- Kitt Peak: I'oligam Du'ag, montanha de significado especial para a nação Tohono O'odham (p. 9).
- Epígrafe dos agradecimentos: "From the ashes of the first stars, a whisper of the Universe remains." (p. 9)

### Introdução (p. 2)
- As primeiras gerações guardam a assinatura química do gás primordial de que nasceram. Achá-las exige mapeamentos fotométricos (Pristine, SkyMapper) e levantamentos espectroscópicos (WEAVE, 4MOST, DESI).
- A origem dos elementos de captura de nêutrons nas metalicidades mais baixas é "an open question".
- Processo s: bem compreendido em estrelas AGB de baixa massa, mas limitado nas gerações iniciais pelo longo tempo de evolução dessas estrelas.
- Processo r: associado a supernovas magnetorrotacionais ou fusões de binárias; mal delimitado no regime ultrapobre em metais.
- Processo i: densidades de nêutrons de ~10¹¹ a 10¹⁵ cm⁻³; pode surgir da ingestão de prótons. Locais possíveis: estrelas super-AGB e estrelas massivas de População III.
- Estrelas com [Fe/H] < −3,5 são na maioria ricas em carbono e sem captura de nêutrons ("CEMP-no").
- Dois achados abalaram esse quadro: HE 0107−5240 ([Fe/H] ~ −5,56) é binária, embora sem transferência de massa, dado o baixo ¹³C; HE 1327−2326 ([Fe/H] ~ −5,60) tem Sr e Ba altos (Molaro et al. 2023).

### Observações (p. 2-3)
- DESI: telescópio Mayall, de 4 m, Kitt Peak. Coordenadas: 01h56m03,3s, +07°16′50″ (p. 2). Constelação de Peixes (ESO, eso2616e).
- A estrela foi observada como **calibradora de fluxo**, ou seja, não como alvo de uma busca por estrelas antigas, nos programas Dark (S/N ~40 a 5.000 Å) e Bright (S/N ~25), de 2021 a 2023; dados no DR1 (p. 2).
- Candidata identificada pelo método de Allende Prieto et al. (2023); confirmada com o espectrógrafo OSIRIS, do GTC (programa GTC1-24GLP, 2023-2024): 3.440-4.610 Å, R ≈ 2.400, nove exposições de 1.600 s, S/N ~200 por pixel (p. 2-3). Conta da redação: 4 horas de exposição.
- UVES, no VLT (unidade Kueyen), fim de 2024, programa 114.27KE.001: 14 × 3.009 s e 7 × 3.009 s em duas configurações, 3.300-9.400 Å, R = 35.000 (~33.000 perto de 3.900 Å); *seeing* de 0,4″ a 1,1″ (média 0,69″ ± 0,16″). S/N por pixel de 0,018 Å: ~10, 40, 60, 80 e 45 a 3.350, 3.900, 5.100, 6.600 e 8.000 Å (p. 3). Conta da redação: 11,7 h e 5,9 h de exposição nas duas configurações; não somar sem dizer que são configurações distintas.

### Parâmetros da estrela (p. 3-6 e 10-11)
- Primeiras estimativas automáticas do DESI: RVS deu Teff ≈ 6.580 K e [Fe/H] ≈ −4,0 (preso à borda da grade de modelos); SP deu [Fe/H] = −4,86 ± 1,33 (Bright) e −4,86 ± 0,92 (Dark). Com o carbono livre, a reanálise do espectro Dark deu Teff = 6.446 ± 108 K, log g = 4,3 ± 0,5, [Fe/H] = −5,63 ± 0,11 e [C/Fe] = +4,9 ± 0,15. Lição: a banda G do carbono (molécula CH) mascara linhas fracas de metais (p. 3).
- OSIRIS: Teff = 6.228 ± 100 K; log g = 4,51 ± 0,25; [Fe/H] = −5,83 ± 0,10; [C/Fe] = +4,77 ± 0,20 (p. 3). São ajustes de espectro de baixa resolução, não detecção de ferro.
- Adotados: Teff = 6.228 ± 100 K, log g = 4,51 ± 0,25, microturbulência 1,55 ± 0,20 km/s, [Fe/H] = −6,0 de referência (p. 5). ESO: "about 6000 ºC, somewhat hotter than the Sun".
- Conferências da temperatura: Hα com modelos 3D NLTE, ≈ 6.300 K; fotometria SDSS, 6.423 ± 71 K; Gaia + UKIDSS, 6.380 ± 77 K (p. 3, 11).
- log g independente = 4,16 ± 0,15, com massa **adotada** de 0,6 M☉ (p. 3, 5). A massa é premissa do cálculo, não medida.
- Estrela de sequência principal, talvez perto do ponto de saída dela (p. 5): "unevolved" (não evoluída).
- Magnitude Gaia G = 17,79 (p. 6). Conta da redação: cerca de 50 mil vezes mais fraca que o limite aproximado do olho nu (magnitude 6).
- Distância: o artigo dá o módulo de distância 13,24 ± 0,17 (p. 6, 12). Conta da redação: cerca de 4.450 parsecs, ou uns 14.500 anos-luz (intervalo de 1σ: uns 13.400 a 15.700). ESO: "about 14000 light-years". Paralaxe Gaia: 0,423 ± 0,124 milissegundo de arco.

### Ferro (p. 3, 5, 6, 11, 12)
- Nenhuma linha de Fe I nem Fe II mensurável.
- Três das linhas mais fortes (3.820, 3.859 e 4.045 Å): [Fe/H] < −5,5. Análise MCMC do espectro azul (3.800-4.300 Å; dez cadeias de 5.000 passos, 500 descartados em cada): limite superior de 3σ [Fe/H] < −5,6; preferência estatística por −6,08 (+0,20/−0,36).
- Os autores não leem o pico como detecção: "we do not interpret the posterior peak as a line-by-line detection of iron" (p. 11).
- **Tradução do limite (conta da redação):** 10^−5,6 = 2,5 milionésimos da razão ferro/hidrogênio do Sol, ou ao menos 400 mil vezes menos. O valor de referência −6,0 equivale a 1 milionésimo; a moda −6,08, a 0,83 milionésimo. O "menos de um milionésimo" do ESO e do UT corresponde à referência/preferência, não ao limite formal.
- Os [X/Fe] usam a referência −6,0 e são dados como limites inferiores. Conta da redação: se o ferro estivesse no teto de −5,6, cada [X/Fe] cairia 0,4 dex: Sr/Fe seria ~140 vezes o solar (em vez de ~360) e Ba/Fe ~650 (em vez de ~1.600). O excesso permanece.

### Composição química, em LTE 1D (Tabela 1, p. 6)
[X/H] compara com o hidrogênio; [X/Fe], com o ferro; ambos em relação ao Sol (Asplund et al. 2009).

| Elemento | A(X) | [X/H] | [X/Fe] | Correção |
|---|---|---|---|---|
| Li | < 1,35 | < +0,30 | – | – |
| C (CH) | 7,43 ± 0,11 | −1,00 | > +5,00 | −0,93 (3D) |
| ¹²C/¹³C | > 20 (Sol: 89) | – | – | – |
| N (NH) | 7,20 ± 0,17 | −0,63 | > +5,37 | – |
| O I | 7,53 ± 0,29 | −1,17 | > +4,83 | – |
| Na I | 3,46 ± 0,11 | −2,79 | > +3,21 | – |
| Mg I | 4,47 ± 0,13 | −3,14 | > +2,86 | +0,12 |
| Al I | 2,58 ± 0,17 | −3,88 | > +2,12 | +0,41 |
| Si I | < 3,65 | < −3,87 | – | – |
| Ca II | 0,50 ± 0,11 | −5,85 | > +0,16 | – |
| Sc II | −0,81 ± 0,23 | −3,96 | > +2,04 | – |
| Ti II | 0,62 ± 0,11 | −4,34 | > +1,67 | – |
| Cr I | < 1,37 | < −4,28 | – | – |
| Mn I | < 1,59 | < −3,85 | – | – |
| Fe I | < 1,50 | ≲ −6,00 | – | +0,16 |
| Ni I | < 1,08 | < −5,15 | – | – |
| Sr II | −0,57 ± 0,13 | −3,45 | > +2,56 | +0,15 |
| Y II | < −0,49 | < −2,71 | – | – |
| Ba II | −0,61 ± 0,15 | −2,79 | > +3,21 | – |
| La II | < −0,67 | < −1,78 | – | – |
| Ce II | < 0,68 | < −0,91 | – | – |
| Eu II | < −0,87 | < −1,40 | – | – |
| Pb I | < 1,50 | < −0,25 | – | – |

- [Ba/Sr] = +0,65 (p. 2, 8). Conta da redação: razão bário/estrôncio ~4,5 vezes a solar.
- Contas da redação, em relação ao **ferro**: Sr/Fe > ~360 vezes o solar; Ba/Fe > ~1.600 (os números do diagrama do ESO); C/Fe > 100 mil; N/Fe > ~230 mil; O/Fe > ~68 mil.
- Contas da redação, em relação ao **hidrogênio**: carbono, 1/10 do solar (perto de 1/85 com a correção 3D isolada); nitrogênio, ~1/4; oxigênio, ~1/15; bário, ~1/600; estrôncio, ~1/2.800. **A estrela não tem mais estrôncio nem mais bário que o Sol em termos absolutos.**
- Correção 3D do carbono: −0,93 dex; cálculos NLTE 1D sugerem até +0,2 dex no sentido oposto, de aplicação incerta; faltam correções comparáveis para NH e O. Por isso os autores mantêm LTE em todas as comparações (p. 5, 6).

### Lítio (p. 5-6)
- Não detectado: A(Li) < 1,35, abaixo do "platô" das anãs pobres em metais. J0023+0307 tem A(Li) ≈ 2,02; HE 1327−2326, < 0,70.
- A destruição de lítio não é esperada nos modelos padrão nessa metalicidade. Hipóteses: o excesso de CNO alterou a estrutura e a mistura interna; ou material de uma ex-companheira AGB, pobre em lítio, diluiu a superfície e provocou mistura termoalina.

### Carbono, nitrogênio e oxigênio (p. 6-7)
- No ápice da distribuição de carbono, junto de SMSS J0313−6708; mais de 1 dex acima de HE 0233−0343 e J1313−0019. Oxigênio ~1,5 dex acima de HE 1327−2326; [O/Fe] maior que o de qualquer outra estrela ultrapobre em metais.
- Faltam estrelas com [Fe/H] ≲ −4,5 e pouco C e O ao mesmo tempo: coerente com o papel desses elementos no resfriamento do gás que permite formar estrelas de pouca massa.
- log(N/O) = −0,33 (≈ 0,5 dex acima do solar), a 12 + log(O/H) = 7,53: parecido com galáxias ricas em nitrogênio vistas pelo JWST a z ≳ 4, perto de GHZ2 (z = 12,34); C/O na ponta alta dessa faixa. Comparação com ressalva: mistura abundâncias estelares e nebulares. Tema de artigo futuro.

### Modelos e elementos pesados (p. 7-8)
- Os elementos leves combinam com uma supernova fraca de População III; o StarFit favorece progenitoras de 27 a 50 M☉ (p. 7).
- Modelos do gráfico (p. 7): supernova fraca, 50 M☉, 9 × 10⁵⁰ erg; supernova + processo r, 27 M☉, 6 × 10⁵⁰ erg; supernova + processo i, 22 M☉, 1,2 × 10⁵¹ erg. Resumo e conclusão: ~22-50 M☉.
- Só a supernova fraca subestima os elementos pesados "by orders of magnitude" (p. 8).
- Somar processo r (Wu et al. 2019) melhora; trocar pelo processo i (Clarkson et al. 2018, 2019; τ ≈ 8,75 mbarn⁻¹) melhora mais. Os autores chamam isso de "an appealing possibility rather than a definitive identification" (p. 8).
- Processo r continua possível (supernovas de colapso, fusões de estrelas de nêutrons). Processo s não pode ser excluído: [Ba/Sr] alto pode surgir em modelos de AGB de baixa metalicidade; mas a falta de "sementes" de ferro o torna muito incerto em progenitoras quase sem metais.
- [Ba/Sr] = +0,65 não distingue os processos. Európio não detectado, limite fraco.
- HE 1327−2326: [Sr/Fe] = +1,27 e [Ba/Fe] = +1,3; única das estrelas de comparação com captura de nêutrons detectada; explicável por doadora AGB de ~3 M☉ (Gil-Pons et al. 2025). Conta da redação: DESI 1917 tem ao menos ~20 vezes mais Sr/Fe e ~80 vezes mais Ba/Fe que ela.

### Cenários de origem (p. 8)
1. **Progenitora única:** estrela massiva de População III ingere prótons na queima de hélio em camada, fabrica elementos leves e pesados e morre em supernova fraca, com grande queda de material de volta (*fallback*). Exige ejetar o material rico em captura de nêutrons enquanto a maior parte do ferro cai no remanescente.
2. **Várias fontes no gás natal:** supernova fraca e, depois, fusão de estrelas de nêutrons. Problema: o atraso até a fusão e a mistura dificultam manter o ferro tão baixo.
3. **Companheira:** transferência de massa de uma super-AGB com ingestão de prótons, depois do nascimento de DESI 1917.
Nenhum é escolhido pelos autores.

### Há companheira? (p. 3, 9-10)
- Onze medidas UVES: média −137,75 ± 1,40 km/s, dispersão 0,43 km/s em 62 dias. DESI: −136,26 ± 1,87 e −133,97 ± 2,97 km/s. O sinal negativo indica aproximação.
- Base total: ~1.102 dias, quase 3 anos (conversão da redação: fim de novembro de 2021 a início de dezembro de 2024). Sem variação além de 2σ.
- Não descarta binária: sistemas com transferência de massa têm períodos de ~10³ a 10⁴ dias e semiamplitudes ≲ 2-5 km/s.

### Órbita (p. 6, 8, 12-14)
- 2.000 realizações Monte Carlo, 5 bilhões de anos à frente, potencial MilkyWayPotential2022, código gala.
- Excentricidade 0,41 (+0,04/−0,05); pericentro 4,78 (+0,80/−0,56) kpc; apocentro 11,35 (+0,31/−0,28) kpc; altura máxima 11,19 (+0,06/−0,11) kpc; Lz = 0,25 (+0,22/−0,19) × 10³ kpc km/s; |L| = 1,60 (+0,14/−0,10) × 10³; energia −1,38 ± 0,01 × 10⁵ km²/s². Sol a 8,122 kpc do centro.
- Contas da redação: pericentro ~15.600 anos-luz, apocentro ~37.000, altura máxima ~36.500. Lz/|L| indica plano orbital muito inclinado, a ~80° do disco: quase polar.
- Halo interno, energia baixa, leve rotação no sentido do disco. **Compatível** com Aurora, população formada na própria Via Láctea antes do disco e da fusão Gaia-Salsicha-Encélado. "Although an accreted origin cannot be excluded" (p. 8). As incertezas não incluem as do potencial galáctico (p. 14).

### Do comunicado do ESO
- "More than 13 billion years old" é sugestão de Aguado a partir da química; ele abre com "we cannot yet determine exactly". Universo: cerca de 13,8 bilhões de anos.
- 4MOST, no telescópio VISTA (Chile), já coleta dados toda noite; com DESI e WEAVE pode achar mais casos.
- Números do diagrama eso2616c: 1.000.000 vezes menos Fe/H, 360 vezes mais Sr/Fe, 1.600 vezes mais Ba/Fe.

## 3. Citações possíveis

Do artigo:
1. "No iron lines are detected in the spectrum" (p. 2)
2. "The discovery of DESI 1917 reveals an unprecedented chemical signature at extremely low metallicity." (p. 5)
3. "none combines such extreme light-element and n-capture enhancements" (p. 5)
4. "they underpredict the heavy elements in DESI 1917 by orders of magnitude" (p. 8)
5. "the improved agreement makes an i-process contribution an appealing possibility rather than a definitive identification" (p. 8)
6. "Although no significant RV variations have been detected, the available observations cannot exclude a long-period binary companion" (p. 8)
7. "Distinguishing among these scenarios will require further observations and self-consistent models of nucleosynthesis and supernova ejecta." (p. 8)
8. "we do not interpret the posterior peak as a line-by-line detection of iron" (p. 11)
9. "DESI 1917 is more likely associated with the ancient in situ population than with an accreted dwarf galaxy, although an accreted origin cannot be excluded" (p. 8)
10. "From the ashes of the first stars, a whisper of the Universe remains." (p. 9, agradecimentos)

Do comunicado do ESO (atribuir ao comunicado, não a entrevista):
11. Aguado: "We cannot yet determine exactly when DESI 1917 was born, but its extraordinary chemical composition suggests that it may be more than 13 billion years old"
12. Primas (ESO, não participou): "I never saw a star with such chemical signatures" / "This result is super exciting!"
13. Allende Prieto: "What makes stars like DESI 1917 so amazing is that their atmospheres may still preserve the chemical fingerprints of the first stars in the Universe"
14. Koposov: "Only a handful of stars are known with as little iron as DESI 1917. In the future, we will almost certainly find more, perhaps even more extreme ones"
15. Koposov: "Many of these will be very faint and [analysing them] will require telescopes even bigger than the VLT, such as ESO's Extremely Large Telescope"

## 4. Ressalvas e limitações declaradas pela fonte

- Ferro não detectado: só há limite superior; as razões ao ferro dependem do valor de referência −6,0.
- Abundâncias em 1D-LTE; correções 3D/NLTE incompletas ou calculadas para [Fe/H] = −4,0. Corrigir só o carbono distorceria C/N e C/O.
- Calibrações fotométricas de temperatura extrapoladas além do domínio delas.
- Sem linhas de ferro, a gravidade superficial não pôde ser conferida pelo equilíbrio de ionização.
- Razão ¹²C/¹³C > 20 não discrimina cenários.
- Bário medido em uma única linha (4.934 Å) e estrôncio em uma (4.077 Å) (p. 5).
- O modelo de processo i prevê rendimentos relativamente baixos além do ferro; o ajuste se aproxima do observado por causa do CNO extremo, o que "highlights the limitations of the available models".
- Binariedade em aberto; órbita sem incerteza do potencial; origem em galáxia anexada não excluída.

## 5. Mapa de contexto

FONTE (autor e ano na lista de referências):
- Marcos: HE 0107−5240 (Christlieb et al. 2002), HE 1327−2326 (Frebel et al. 2005), J0815+4729 (González Hernández et al. 2020), J0023+0307 (Aguado et al. 2019).
- Explicações já propostas para estrelas assim: supernovas fracas com mistura e *fallback* (Umeda & Nomoto 2003), explosões assimétricas (Ezzeddine et al. 2019), separação entre poeira e gás (Bonifacio et al. 2012).
- Processo i proposto por Cowan & Rose (1977). Aurora: Belokurov & Kravtsov (2022). Gaia-Salsicha-Encélado: Belokurov et al. (2018), Helmi et al. (2018). Platô do lítio: Spite & Spite (1982), Rebolo et al. (1988) — R. Rebolo também assina o artigo atual.
- Próximos passos: medir Pb, Y/La, Zr/Ce e európio; acompanhar a velocidade radial por mais tempo; correções 3D/NLTE para NH e O; artigo sobre a ligação com as galáxias ricas em nitrogênio.

CONTEXTO (externo, consolidado):
- O DESI usa 5 mil fibras ópticas posicionadas por robôs e foi concebido para mapear galáxias e quasares e estudar a energia escura; a colaboração também observa estrelas da Via Láctea.
- O GTC, em La Palma, tem espelho segmentado de 10,4 m; cada telescópio principal do VLT tem 8,2 m.
- Burbidge, Burbidge, Fowler e Hoyle sistematizaram em 1957 a origem estelar dos elementos, com os processos s e r.
- Em 1952, Paul Merrill identificou tecnécio, elemento radioativo, em estrelas gigantes: prova de que a captura lenta de nêutrons ocorre dentro delas.
- Estrôncio foi identificado em 2019 no brilho da fusão de estrelas de nêutrons de 2017 (GW170817).
- Nenhuma estrela de População III foi observada diretamente com confirmação.
- Primeira luz do ELT: data não confirmada (as páginas do telescópio não abriram). Omitir a data do UT.

## 6. Lacunas para o leitor leigo

- **Metal, em astronomia.** CONTEXTO: todo elemento mais pesado que o hélio. O Big Bang deixou essencialmente hidrogênio, hélio e traços de lítio; o resto veio das estrelas. Por isso pouco metal costuma indicar nascimento antigo, embora não seja um relógio.
- **[Fe/H] e dex.** CONTEXTO: escala logarítmica em que o Sol vale zero e cada unidade é um fator dez. −1 é um décimo; −6, um milionésimo. FONTE: limite < −5,6, referência −6,0.
- **Limite superior.** CONTEXTO: não ver a linha não significa zero ferro; significa que, acima de certo teor, ela teria aparecido acima do ruído. 3σ é o grau de confiança desse teto.
- **Linhas espectrais.** CONTEXTO: cada elemento absorve luz em comprimentos de onda próprios, e a profundidade da linha ajuda a medir a quantidade. A luz vem da atmosfera da estrela, não do núcleo.
- **População III.** CONTEXTO: as primeiras estrelas, feitas só do gás primordial; deviam ser em geral massivas e de vida curta. DESI 1917 não é uma delas: já tem carbono, oxigênio etc. FONTE: "second-generation" (p. 6).
- **Supernova fraca com *fallback*.** FONTE + CONTEXTO: explosão de pouca energia em que as camadas internas, ricas em ferro, caem de volta no objeto compacto, enquanto as externas, ricas em carbono e oxigênio, escapam. Explica pouco ferro com muito CNO.
- **Por que o ferro é um limite.** CONTEXTO: fundir núcleos até o grupo do ferro libera energia; além dele, a fusão consome. Elementos pesados surgem sobretudo por captura de nêutrons, que não têm carga e não são repelidos pelo núcleo; depois, um nêutron vira próton por decaimento beta.
- **Processos s, i e r.** CONTEXTO: diferem na oferta de nêutrons. No s, lento, o núcleo costuma decair antes da captura seguinte; ocorre em gigantes AGB e também em estrelas massivas. No r, rápido, captura muitos em sequência; exige ambiente extremo, como fusões de estrelas de nêutrons e supernovas raras. O i fica no meio. FONTE: densidade do i de ~10¹¹-10¹⁵ nêutrons por cm³.
- **Ingestão de prótons.** CONTEXTO: hidrogênio é arrastado para uma camada quente onde queima hélio; reage com ¹²C, forma ¹³C, e deste saem nêutrons ao reagir com hélio.
- **AGB e super-AGB.** CONTEXTO: fase final, inchada e instável, de estrelas de massa baixa e intermediária; as super-AGB são as mais massivas do grupo, cerca de 6,5 a 10 massas solares (faixa que depende do modelo). Perdem muito gás, que pode cair numa companheira.
- **Velocidade radial e binárias.** CONTEXTO: uma companheira faz a estrela oscilar, e o efeito Doppler denuncia o vaivém. Órbita larga produz oscilação lenta e pequena.
- **1D-LTE e 3D-NLTE.** CONTEXTO: modelos simplificados tratam a atmosfera como camadas lisas em equilíbrio local; os realistas incluem o borbulhar do gás em três dimensões. A escolha muda o teor inferido.
- **Problema do lítio.** CONTEXTO: estrelas antigas têm cerca de três vezes menos lítio que o previsto para o Big Bang. FONTE: DESI 1917 tem menos ainda.
- **Aurora.** FONTE: população nascida na própria Via Láctea, antes do disco. CONTEXTO: o nome remete ao amanhecer da galáxia, não às auroras polares.
- **Calibradora de fluxo.** CONTEXTO: estrela de brilho e cor bem conhecidos usada para corrigir a resposta do instrumento.

## 7. Analogias e cenas de abertura

Analogias:
1. **Receita sem o ingrediente comum:** uma sopa em que falta o sal que há em toda cozinha, mas sobra açafrão. (Deixar claro que o "açafrão" é muito em relação ao sal, não em quantidade total.)
2. **Teto do ferro:** procurar um sussurro num salão barulhento. Não ouvir não prova silêncio, mas prova que ninguém falou acima de certo volume.
3. **Captura de nêutrons:** bolas de neve rolando. No processo s, um floco por vez, com tempo de assentar; no r, uma avalanche; no i, uma nevasca intermediária.

Cenas:
1. A estrela que servia de régua: no Arizona, entre milhares de alvos do DESI, um ponto de magnitude 18 observado só para calibrar o instrumento guardava a anomalia.
2. O lugar vazio: no espectro do VLT, os pesquisadores olham para a posição exata em que o ferro deveria deixar um sulco, 3.820 ângströms, e só há ruído. (Mostrar pelo gráfico; não inventar reação das pessoas.)
3. Bilhões de anos atrás, uma das primeiras estrelas explode sem força, engole quase todo o próprio ferro e solta o resto. (Marcar como cenário proposto.)

## 8. Inventário visual

As legendas originais integrais estão em figuras.json. O artigo tem oito figuras (fig01 a fig08); as três seguintes são do comunicado do ESO, e as quatro restantes estão na seção 10.

| id | Rótulo original | Página | Conteúdo |
|---|---|---|---|
| fig01 | Figure 1 | 4 | Figure 1. Photometric and spectroscopic data for DESI 1917. From top to bottom, the first three panels show the J-PLUS filters and photometry, the low-resolution DESIdark spectrum, and the OSIRIS spectrum, with the latter compared to its best-fitting synthetic spectrum (cyan). The bottom panels show selected UVES regions used for the abundance analysis and the adopted synple synthetic spectrum based on an ATLAS9 model atmosphere. For Fe I 4045 Å, models with [Fe/H] = −5.5 and −5.0 are also shown. The spectra reveal the extreme iron deficiency of DESI 1917, together with strong CNO and detectable neutron-capture features, particularly Sr and Ba. |
| fig02 | Figure 2 | 5 | Figure 2. Upper panel: comparison of theoretical 3D NLTE Hα profiles for DESI 1917 using the grid of A. M. Amarsi et al. (2018). The observed UVES profile (black steps) is compared with the Teff = 6300 K template (red line), while the shaded regions indicate the ranges spanned by models within ± 200 K and ± 400 K of this value. Lower panel: zoom in of the red wing of Hα, illustrating that the observed broadening is best matched by a template near Teff ≈ 6300 K. |
| fig03 | Figure 3 | 7 | Figure 3. Top: 1D-LTE [C/Fe] versus [Fe/H] for metal-poor stars from the updated JINAbase compilation, color-coded by [Ba/Fe]. Middle: same as the top panel, but for [O/Fe]. Bottom: [Ba/Sr] versus [Ba/Fe] for stars with measured Ba, Sr, Fe, and C abundances. DESI 1917 and HE 1327−2326 are highlighted in all panels using the abundances adopted in this work. In the bottom panel, the comparison sample is divided at [C/Fe] = 1.0. |
| fig04 | Figure 4 | 7 | Figure 4. Top: [X/H] versus atomic number for DESI 1917 (purple star) and four ultra-metal-poor stars: HE 1327−2326 (magenta circle), HE 0107−5240 (blue square), J0815+4729 (green triangle), and J1029+1729 (gray diamond). Measurements and upper limits are distinguished, with additional Sr and Ba upper limits for the comparison stars. Lower: DESI 1917 abundances compared with the best single-component StarFit solutions and two-component models combining a Pop III supernova (A. Heger & S. E. Woosley 2010) with either an r-process component (M.-R. Wu et al. 2019) or an i-process model (O. Clarkson et al. 2018). |
| fig05 | Figure A1 | 10 | Figure A1. Radial velocity measurements of DESI 1917 as a function of time (MJD−60000). Data points correspond to DESI discovery spectra (blue circles), GTC/OSIRIS observations (red), and high-resolution VLT/UVES epochs (green). Shaded regions demarcate the distinct observing seasons. While the 62 days UVES baseline exhibits a highly stable profile (σ = 0.43 km s−1), the full multiyear baseline remains consistent with a constant velocity within 2σ uncertainties. Given the expected long periods and small semiamplitudes of mass-transfer binaries, long-term binarity cannot be excluded without further high-resolution monitoring. |
| fig06 | Figure C1 | 12 | Figure C1. Posterior probability density for [Fe/H] and A(C) derived from our MCMC analysis of DESI 1917. Contours indicate the 1σ, 2σ, and 3σ confidence regions. The MCMC analysis yields [Fe/H] = −6.08 (+0.20/−0.36) and A(C) = 7.43 (+0.02/−0.03). |
| fig07 | Figure D1 | 12 | Figure D1. Representative orbit of DESI 1917 integrated in MilkyWayPotential2022, shown in X–Y, X–Z, and Y–Z Galactocentric projections. The red circle marks the current position of the star, the yellow star marks the Galactic center, and the open black circle marks the Sun. The figure illustrates the global morphology of the orbit in a fixed Milky Way potential and is not intended to represent the full uncertainty envelope. |
| fig08 | Figure D2 | 13 | Figure D2. Corner diagram for DESI 1917 showing the distributions of eccentricity, pericenter, apocenter, maximum vertical excursion, vertical angular momentum, and total orbital energy obtained from 2000 Monte Carlo realizations in the adopted static, axisymmetric Galactic potential. The orbital extrema and eccentricity were derived from integrations over 5 Gyr, while the energy and angular momentum were evaluated at the initial phase-space coordinates. The diagonal panels show the marginalized 1D distributions, with dashed lines marking the 16th, 50th, and 84th percentiles; the titles give the medians and the corresponding asymmetric uncertainties. The off-diagonal panels show smoothed joint distributions, with filled contours enclosing 39.3% and 86.5% of the probability. |
| fig09 | eso2616a | 1 | This image shows DESI 1917, a star with a unique chemical composition. It has less than one-millionth of the Sun’s iron, making it one of the most iron-poor stars ever observed. But it also has unusually high levels of heavy elements like strontium and barium. DESI 1917 is thought to have formed out material expelled by the first stars in the universe, but current models struggle to explain its high abundance of heavy elements. The star is located about 14000 light-years away from Earth. The image was taken with the Dark Energy Spectroscopic Instrument (DESI), mounted on NOIRLab’s Nicholas U. Mayall 4-meter Telescope at Kitt Peak National Observatory in the US. Follow-up observations, including with ESO’s Very Large Telescope (VLT) in Chile, unveiled the star’s unique chemical pattern. Credit: DESI |
| fig10 | eso2616b | 1 | This illustration shows how the star DESI 1917 may appear up close. Its surface temperature is about 6000 ºC, somewhat hotter than the Sun; it would appear almost white with a yellow tint. Credit: ESO/M. Kornmesser |
| fig11 | eso2616c | 1 | This diagram shows an illustration of the star DESI 1917, together with its chemical composition, measured with the UVES instrument on ESO’s Very Large Telescope (VLT). UVES is a spectrograph: it decomposes the light of astronomical objects into its constituent colours or wavelengths. Different chemical elements absorb light at very specific wavelengths, leaving a characteristic fingerprint in the spectrum. The UVES spectrum of DESI 1917 shows no clear signs of iron, indicating that the star must contain less than one-millionth of the Sun’s iron. It does have, however, significantly more strontium and barium than the Sun, –– a very unique composition. Here, the abundance of each element is expressed relative to the abundance of a different element. The iron content is quoted relative to the amount of hydrogen (the most common chemical element in stars and the Universe), whereas the abundance of strontium and barium is expressed relative to that of iron. Credit: ESO/M. Kornmesser |

As outras duas imagens do comunicado do ESO (eso2616d e eso2616e) entraram depois; ver "Imagens acrescentadas".

## 9. Dúvidas de apuração e alertas para a redação

**Cuidados de redação**
1. Não escrever que a estrela tem "mais estrôncio e bário que o Sol". A legenda do eso2616c diz isso ("significantly more strontium and barium than the Sun"), mas o excesso é em relação ao ferro; em relação ao hidrogênio há ~2.800 vezes menos estrôncio e ~600 vezes menos bário que no Sol (contas da redação a partir da Tabela 1).
2. O limite formal é de 2,5 milionésimos da razão solar; "menos de um milionésimo" é formulação do ESO.
3. Idade: "pode ter mais de 13 bilhões de anos", como sugestão de Aguado. Não há datação no artigo.
4. Origem do Sr e do Ba em aberto. O UT afirma que, segundo os autores, o processo i ocorreu numa companheira AGB, e não na progenitora: o artigo mantém as duas possibilidades. O UT também restringe a captura de nêutrons às supernovas: errado, o processo s ocorre em gigantes AGB. O ESO diz que ela "can occur" em supernovas, sem exclusividade.
5. Sem variação de velocidade não quer dizer "sem companheira".
6. Aurora: "compatível com", não "pertence a".
7. "Inédito" vale para a combinação nesse teor de ferro, segundo os autores; Sr e Ba altos são conhecidos em estrelas menos pobres em ferro. DESI 1917 não é a estrela com menor [Fe/H]: SMSS J0313−6708 aparece bem abaixo, por volta de −7,2 (lido no gráfico, p. 7).
8. O ESO resume que elementos mais pesados que o ferro não se formam no núcleo das estrelas; é simplificação. Prefira "não se formam pela fusão que sustenta a estrela".

**Inconsistências da fonte (registradas, não resolvidas)**
- S/N dos espectros do DESI: ~40 (Dark) e ~25 (Bright), a 5.000 Å, na p. 2; 30 e 19 na p. 3 (talvez definições diferentes; o texto não explica).
- Moda do ferro: −6,08 no texto (p. 5, 11, 12), mas a linha e a estrela rotuladas "Mode (2D KDE)" no gráfico ficam perto de −6,01 (leitura no gráfico).
- Ferro: < −5,5 pelas linhas individuais e < −5,6 pelo espectro completo (métodos diferentes); a Tabela 1 traz ≲ −6,00.
- Progenitora: 27-50 M☉ (p. 7, supernova fraca e elementos leves) e ~22-50 M☉ (resumo e conclusões). O 22 vem do modelo com processo i.
- Doadora: "massive asymptotic giant branch companion" no resumo; "super-AGB" no corpo.
- [Fe/H] de HE 0107−5240 e HE 1327−2326: −5,56 e −5,60 no texto; por volta de −5,3 e −5,75 no gráfico.
- A legenda original do gráfico de Hα fala em ampliação da asa vermelha, mas o painel mostra os dois lados da linha.
- Zircônio: limite superior aparece no gráfico de composição, mas não na Tabela 1.
- Observações Bright de dezembro de 2023 (Tabela A1) e texto que situa os dados de 2021-2023 no DR1: a cobertura exata do DR1 não foi conferida.

**Não confirmado**
- O significado do número "1917": a fonte não explica. O UT só diz que "DESI" vem do instrumento.
- O ESO e a legenda do eso2616a dizem que a imagem foi feita com o DESI, que é um espectrógrafo; pode vir dos levantamentos de imagem associados. Manter o crédito "DESI" e evitar explicar como a foto foi feita.
- Nomes de batismo dos coautores não constam do artigo (só iniciais); os de Aguado, Allende Prieto, Koposov e Primas estão no ESO; os de Leandro Beraldo e Silva e Katia Cunha vêm da apuração da redação.
- Versão brasileira do comunicado do ESO: não estava no ar em 28 de dezembro de 2026.

## 10. Imagens acrescentadas

| id | O que é | Origem | Licença | Rende mais ao lado de |
|---|---|---|---|---|
| fig12 | Campo amplo em torno da estrela (eso2616d) | Comunicado do ESO, https://www.eso.org/public/images/eso2616d/ | CC BY 4.0 (DESI) | a dificuldade de achar uma estrela tão comum na aparência entre tantas outras |
| fig13 | Mapa da constelação de Peixes (eso2616e) | Comunicado do ESO, https://www.eso.org/public/images/eso2616e/ | CC BY 4.0 (ESO, IAU e Sky & Telescope) | a localização e a distância da estrela |
| fig14 | Telescópio Mayall, onde está o DESI | Acervo do NOIRLab, https://noirlab.edu/public/images/DESI-004-2-11-24-CC/ | CC BY 4.0 (KPNO/NOIRLab/NSF/AURA/M. Sargent, Berkeley Lab) | a descoberta com o DESI |
| fig15 | Espectrógrafo UVES aberto, 1999 | Acervo do ESO, https://www.eso.org/public/images/eso9951e/ | CC BY 4.0 (ESO/H. Zodet) | as observações no VLT e a explicação de como um espectro revela a composição |

- Imagens do post do Universe Today: as quatro repetem figuras já presentes em cópia maior: a ilustração da estrela (fig10), a Figure 3 do artigo (fig03), o infográfico (fig11) e o campo com a estrela indicada (fig09). O post credita a ilustração ao DESI; o crédito certo é ESO/M. Kornmesser.
- fig14 e fig15 são fotos de arquivo dos instrumentos, não registros das observações de DESI 1917.
- A fig12 não traz marcação sobre a estrela; a que a indica com um traço é a fig09.
