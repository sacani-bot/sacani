# VERIFICAÇÃO — matéria 07 (taxas de formação de H₂ e a nuvem Eos) · edição de 17 de dezembro de 2026

Checagem feita em 18 de dezembro de 2026 contra o texto integral do preprint arXiv:2612.19255v1 (PDF de 27 páginas, cabeçalho "Draft version December 15, 2026"), a página de registro do arXiv, a postagem do Astrobiology.com de 17 de dezembro de 2026 e as 17 imagens extraídas do PDF; "p. N" é a página N desse PDF. Os parágrafos (§) são contados na versão final de materia.md, sem os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 340 afirmações conferidas (números, unidades, incertezas, datas, nomes, instituições, instrumentos, atribuições, relações de causa e efeito e as 14 citações diretas).
- figuras.json: 17 legendas, 17 créditos e 17 textos alternativos comparados com as legendas originais e com as imagens (cerca de 90 afirmações).
- editorial.json e fonte.json: título, linha fina, chamada, tags, fontes, autoria, afiliações, estágio, identificadores e licença (cerca de 45 afirmações).
- Total aproximado: 475 afirmações.
- Saldo: 6 erros ou imprecisões corrigidos, 5 suavizações, 20 acréscimos de completude (14 no texto e 6 nas legendas), 1 contexto externo acrescentado numa legenda, 1 correção de metadados.
- As 14 citações diretas foram comparadas com o original; 13 são traduções fiéis e 1 teve o verbo ajustado (item 6).
- Validadores, depois das correções: materia APROVADO (6.131 palavras, 47 parágrafos, 17 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO; fonte APROVADO.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §12. Estava: "o campo magnético vale 3,8 microgauss, mais de cem mil vezes mais fraco que o da superfície da Terra". Ficou: "da ordem de cem mil vezes mais fraco que o da superfície da Terra". Motivo: o campo na superfície da Terra vai de cerca de 25 a 65 microtesla, o que dá uma razão de 66 mil a 171 mil vezes (conta na seção 5); "mais de cem mil" não vale no equador. O valor de 3,8 µG está na Tabela 1, p. 5.
2. §14. Estava: "Com ultravioleta fraco, [...] boa parte do hidrogênio fica na forma molecular." Ficou: "e há hidrogênio molecular em praticamente toda a caixa". Motivo: no mapa de G₀ = 0,2 da figura de abertura (p. 3) quase todas as linhas de visada têm H₂, mas a fração molecular projetada típica é de uns 17% (mediana lida no mapa, seção 5); "boa parte" exagerava.
3. §14. Estava: "Com G₀ = 3,2, a maior parte do volume fica praticamente sem H₂." Ficou: "pela leitura da reportagem, pouco mais da metade do mapa, que mostra a caixa em projeção, fica praticamente sem H₂". Motivo: a figura mostra projeções, não o volume; cerca de 54% da área do mapa tem fração molecular abaixo de 10⁻⁵ (leitura do gráfico, p. 3).
4. §36. Estava: "e outros dois grupos a estudaram no mesmo ano". Ficou: "e dois outros trabalhos do mesmo ano, também com Burkhart entre os autores, a estudaram". Motivo: as referências Karoly et al. 2025 e Saxena et al. 2025 têm B. Burkhart como coautora (p. 26–27); não são grupos independentes.
5. §43. Estava: "Como quase toda a nuvem fica no ramo frio". Ficou: "Como a maioria das linhas de visada de Eos fica no ramo frio". Motivo: o artigo diz "most Eos sightlines lie on the efficient, CNM-dominated branch" (p. 16).
6. §17 (citação). Estava: "Concluímos que uma única lei de potência não descreve adequadamente toda a faixa de densidades de coluna". Ficou: "Verificamos que [...]". Motivo: o original é "We find that a single power law does not adequately describe the full column-density range" (p. 3).

### Suavização

7. §6. Estava: "e o grão absorve o excesso de energia". Ficou: "e o grão absorve parte da energia liberada na ligação". Motivo: na formação em grãos a energia de ligação se divide entre o grão e a molécula recém-formada; o artigo só descreve adsorção, migração e recombinação (p. 1).
8. §27. Estava: "Nas duas séries, a forma em degrau da relação se mantém, e só a posição do degrau muda." Ficou: "e o que muda é sobretudo a posição do degrau". Motivo: o artigo diz "primarily reflected in shifts of Ntrans" (legenda da figura das séries extras, p. 23).
9. §27. Estava: "Os raios cósmicos também aquecem o gás, o que ajuda a entender por que menos gás frio sobrevive." Ficou: "Uma explicação plausível para o efeito dos raios cósmicos, da reportagem e não do artigo, é que eles também aquecem o gás, aquecimento que as simulações incluem." Motivo: o artigo inclui o aquecimento por raios cósmicos nas simulações (p. 4), mas não usa esse mecanismo para explicar a perda de gás frio (p. 25); a explicação passa a ser atribuída à reportagem.
10. §40. Estava: "detalhes finos não resolvidos pela fluorescência inflariam artificialmente a razão". Ficou: "poderiam inflar artificialmente". Motivo: o original diz "potentially producing an artificially enhanced formation-to-destruction ratio" (p. 15).
11. Legenda fig16. Estava: "A forma em degrau se mantém; só a transição se desloca." Ficou: "o que muda é sobretudo a posição da transição". Motivo: o mesmo do item 8 (p. 23).

### Completude

12. §6. Acrescentado que, na fórmula do artigo, o coeficiente de formação varia com a temperatura do gás (Equação 2, p. 5).
13. §8. Acrescentado que a fluorescência é corrigida pela absorção da poeira antes de virar taxa de destruição (Equação 4, p. 5).
14. §17. Acrescentado que, na análise, a passagem entre os ramos é suavizada numa faixa de 0,05 em escala logarítmica (Equações 5 e 6, p. 6).
15. §20. Acrescentada a exceção do teste dos 50%: com G₀ = 0,2, o ponto de 50% fica perto de 1,2 × 10²⁰ cm⁻², quase três vezes acima da transição ajustada (leitura da figura da probabilidade de gás frio, p. 9).
16. §23. Acrescentada a queda da fração de volume do gás frio, de uns 6% para quase nada (leitura da figura das propriedades do CNM, p. 10; o texto da p. 8 confirma a queda).
17. §25 (parágrafo novo, desmembrado do §24). Acrescentado que as séries de turbulência e de raios cósmicos rodaram em grades de 256 e de 128 células por lado, com a ressalva de que o Apêndice C fala em 128 para as duas (p. 4, Tabela 1 na p. 5, p. 23).
18. §27. Acrescentado que, com mais turbulência, a densidade do gás frio fica perto de 20 cm⁻³ (leitura da figura das propriedades do CNM nas séries extras, p. 24).
19. §29. Acrescentadas as diferenças médias das três projeções: 3%, 11%, 11% e 28% (Tabela 2, p. 11).
20. §31. Acrescentado o intervalo do logaritmo da constante do ramo quente no ajuste de cinco parâmetros, de −17,26 a −16,28, e a atribuição "segundo os autores" para a frase de que só a coluna de transição varia sistematicamente (figura dos ajustes alternativos, p. 19; texto, p. 18).
21. §32. Acrescentado o preço da simplificação: o modelo de um parâmetro tem resíduo de cerca de 0,22 em escala logarítmica com G₀ = 0,2, contra uns 0,12 das outras versões (leitura da figura do BIC, p. 20).
22. §37. Acrescentadas a resolução espectral (λ/Δλ ~ 550) e a resolução de imagem (5 a 10 minutos de arco) do FIMS/SPEAR (p. 13).
23. §38. Acrescentado o fator de conversão das unidades de Draine para as de Mathis, 1,69/1,14 ≈ 1,48 (p. 14).
24. §39. Acrescentados o desvio-padrão de ~0,09 do campo de radiação e a variação de ±0,05 entre as médias por linha de visada (p. 15).
25. §44. Acrescentado que MBM 40 só aparece como foco de formação quando se usa a coluna total, e não só a atômica (p. 16).
26. Legenda fig01. "no meio, a temperatura" passou a "a temperatura média do gás ao longo de cada linha de visada, ponderada pela massa" (eixo T_mw da figura, p. 3).
27. Legenda fig06. Acrescentadas as incertezas dos expoentes (±0,11, ±0,03, ±0,09) e as grades de cada série segundo o artigo (p. 11).
28. Legenda fig11. Acrescentado que as constantes nas caixas estão em logaritmo (p. 19).
29. Legenda fig15. Acrescentado que o texto do artigo dá 0,89 e 0,82 para as duas grades mais grosseiras, contra 1,08 e 0,83 na legenda interna do gráfico (p. 20 e 22).
30. Legenda fig16. Acrescentada a unidade do forçamento turbulento, quiloparsecs por milhão de anos ao quadrado (Tabela 3, p. 23).
31. Legenda fig17. Acrescentado que a turbulência muda pouco as propriedades do gás frio (leitura da figura, p. 24).

### Contexto externo acrescentado

32. Legenda fig09. Estava: "os contornos pretos marcam a região MBM 40". Ficou: "os contornos pretos marcam emissão forte de monóxido de carbono, e o pequeno contorno dentro da nuvem, perto de 38 graus de longitude e 45 de latitude, é a região MBM 40". Motivo: a imagem tem outros contornos pretos fora de Eos, no canto inferior esquerdo; a posição é lida no mapa (p. 14) e coincide com as coordenadas catalogadas de MBM 40 (l ≈ 37,6°, b ≈ 44,7°).

### Metadados

33. editorial.json. Estava: "estimativa_palavras": 5799. Ficou: 6131, o número do validador depois das correções.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados e conferidos pela checagem):
- Eos é a deusa grega da aurora; a atmosfera da Terra absorve o ultravioleta distante (§1, §47).
- O H₂ não tem dipolo elétrico permanente, e seu primeiro nível de rotação que emite (J = 2) fica a ~510 K (§4).
- George Carruthers, do Laboratório de Pesquisa Naval dos EUA, detectou o H₂ interestelar em 1970 com espectrógrafo ultravioleta a bordo de um foguete (§4).
- CO detectado no meio interestelar em 1970 por Wilson, Jefferts e Penzias; autoblindagem do H₂ e gás escuro em CO (§5). O artigo cita a autoblindagem (p. 4) e o gás escuro em CO (p. 12–13).
- Grãos interestelares menores que o comprimento de onda da luz visível; o grão absorve parte da energia de ligação (§6).
- O prenome de M. A. Jura é Michael (§6).
- Modelo de duas fases de Field, Goldsmith e Habing (1969) e de três fases de McKee e Ostriker (1977); CNM ~100 vezes mais denso que o WNM (§11).
- Romain Teyssier como criador do RAMSES; 1 parsec = 3,26 anos-luz; campo da superfície da Terra de 25 a 65 µT (§12).
- Efeito fotoelétrico na poeira; PAHs como moléculas de anéis de carbono (§13).
- Relação gás-poeira de Bohlin, Savage e Drake (1978), N(H)/E(B−V) = 5,8 × 10²¹ cm⁻² mag⁻¹, usada com R_V = 3,1 (§15).
- Explicação do equilíbrio térmico (resfriamento cresce com a densidade) (§23). É física padrão do meio neutro; o artigo só cita equilíbrio e instabilidade térmicos (p. 8).
- A Bolha Local é uma cavidade de gás quente com centenas de anos-luz, escavada por supernovas (§36).
- Arecibo, em Porto Rico, desabou em 2020; Planck é da Agência Espacial Europeia (§38).
- Lua cheia com ~0,5 grau (§40); ano galáctico de ~230 milhões de anos (§42; estimativas variam de 225 a 250 milhões).
- O nome MBM vem do catálogo de Magnani, Blitz e Mundy (1985) (§44).
- STARFORGE são simulações de formação estelar em nuvens moleculares; química do H₃⁺ iniciada pela ionização do H₂ por raios cósmicos (§46).

Confiança alta, confirmada por busca na web (resumo de resultados):
- STSAT-1 é um satélite sul-coreano lançado em 27 de setembro de 2003 (§37).
- A fração de excitações que leva à dissociação é de ~10% a 15% (§8): Draine e Bertoldi (1996) e o artigo I da série (Bialy et al. 2025) dão ~0,15; revisões dão 0,11 a 0,13.

Confiança média:
- "Uma molécula desfeita para cada punhado de fótons" (§47): metáfora coerente com p_diss de ~0,1 a 0,15, valor que o artigo não informa.

## 4. Pendências para o editor humano

1. Estágio de publicação: preprint v1, enviado ao arXiv em 11/12/2026 e submetido ao The Astrophysical Journal em 9/12/2026, sem revisão por pares. O cabeçalho do PDF diz "Draft version December 15, 2026", data posterior às duas; os números podem mudar na versão revisada.
2. DOI: a página do arXiv marca o DOI 10.48550/arXiv.2612.19255 como "pending registration". O link doi.org (fonte.json, editorial.json e a última linha da postagem curta, exigida pela ficha) pode ainda não resolver. Conferir antes de publicar e, se preciso, usar https://arxiv.org/abs/2612.19255.
3. Valores lidos em gráficos, e não escritos no texto da fonte (todos marcados na matéria como leitura da reportagem):
   - figura de abertura: pouco mais da metade do mapa sem H₂ com G₀ = 3,2;
   - figura da probabilidade de gás frio: ponto de 50% em ~1,2 × 10²⁰ com G₀ = 0,2;
   - figura das propriedades do CNM: massa fria 0,6 → ~0, volume 6% → ~0, densidade 8 → 50 cm⁻³, tamanho 3 → 1,7 pc;
   - figura do BIC: menor BIC do modelo de 1 parâmetro e resíduo de 0,22 contra 0,12;
   - figura do CNM nas séries extras: massa fria ~0 com 10 e 100 vezes a ionização, ~30 cm⁻³, ~20 cm⁻³ com mais turbulência.
4. Inconsistências da própria fonte, registradas e não resolvidas:
   - expoentes do estudo de resolução: o texto dá 0,89 e 0,82, a legenda interna do gráfico dá 1,08 e 0,83 (p. 20 e 22);
   - grade da série de turbulência: 256³ na Tabela 1, p. 4 e legendas; 128³ na abertura do Apêndice C (p. 23);
   - fator de 1,54 atribuído à lei F^−0,09, que daria ~1,23 (p. 24);
   - no painel da direita da figura das dependências secundárias (p. 11), os pontos parecem coincidir com os de 128³ (log N21,trans ≈ −1,25, −0,96, −0,46, 0,00), embora a legenda diga "512³ suite";
   - raio de 25,5 pc (p. 12) contra 25 pc nas contas (p. 16);
   - distância de 94–130 pc (p. 12) contra média do LightCube entre 94 e 136 pc (p. 14);
   - notação ⟨Σ̇D/Σ̇F⟩ para uma razão que o texto chama de formação sobre destruição (p. 16);
   - unidade cm³ s⁻¹ no eixo do coeficiente efetivo, que tem unidade s⁻¹ (p. 6);
   - "s⁻¹" após a razão adimensional ζ/ζ☉ (p. 8);
   - m̄ = 4,6 × 10⁻²⁴ g, quando 2 × 1,4 m_H dá 4,68 × 10⁻²⁴ g (p. 5);
   - legenda dos círculos pretos como "observational fit" (p. 9);
   - cores e estilos de linha descritos nas legendas que não batem com as imagens (p. 6 e 11);
   - "CO bright MBM 40" no resumo do PDF contra "dense MBM 40" no resumo do arXiv.
5. Área usada no total de Eos: ṀF = 30 e ṀD = 598 M☉/Myr só fecham com um disco de 25 pc de raio (1.963 pc²), quase quatro vezes a área projetada do contorno (522 pc²). A matéria (§43) diz que o valor exato depende dessa escolha e não dá o número alternativo, de ~23 milhões de anos, porque ele é conta da redação e não resultado do artigo.
6. Inferências da redação que ficaram no texto, todas identificadas como tais:
   - 200 e 10 massas terrestres por ano (§1);
   - explicação do aquecimento por raios cósmicos (§27);
   - dependência do resultado em relação à área (§43);
   - "gás mais rarefeito é o mais sensível ao tamanho das células" (§34);
   - as analogias (pista de dança, tinta fluorescente, cidade com parques, banheira, júri).
7. Licença e direitos das figuras: CC BY 4.0 conforme a página do arXiv da v1. Se a versão publicada na revista tiver outra licença, as 17 figuras devem continuar creditadas ao preprint.
8. Legenda fig09: a identificação do contorno de MBM 40 pela posição é leitura do mapa, apoiada nas coordenadas catalogadas da nuvem.
9. Endereços: por instrução da coordenação, nenhuma página do astrobiology.com foi aberta (foi usado o texto do post salvo antes). A checagem não tentou abrir outros endereços; o DOI não foi testado.
10. Versão conferida: arXiv:2612.19255v1, PDF de 27 páginas e registro do arXiv de 11/12/2026, 19:00:03 UTC.

## 5. Contas refeitas

- Distância de Eos: 94 pc × 3,2616 = 306,6 anos-luz e 130 pc × 3,2616 = 424,0 anos-luz → "310 a 420 anos-luz" (§1). Confere.
- Lado da caixa: 200 pc × 3,2616 = 652 anos-luz → "cerca de 650" (§12). Confere.
- Células: 512 × 512 × 512 = 134.217.728 → "mais de 134 milhões"; 200 pc ÷ 512 = 0,39 pc (§12). Confere.
- Campo magnético: 3,8 µG = 3,8 × 10⁻⁶ G. A superfície da Terra tem 0,25 a 0,65 G: 0,25 ÷ 3,8 × 10⁻⁶ = 65.800 e 0,65 ÷ 3,8 × 10⁻⁶ = 171.000 → "da ordem de cem mil vezes" (§12, corrigido).
- Coluna de 10²¹ cm⁻² em extinção: A_V = 3,1 × (10²¹ ÷ 5,8 × 10²¹) = 0,53 magnitude; 10^(−0,4 × 0,534) = 0,611, ou seja, perda de 38,9% da luz → "cerca de meia magnitude", "pouco mais de um terço" (§15). Confere.
- Massa por molécula: 2 × 1,6726 × 10⁻²⁴ g × 1,4 = 4,68 × 10⁻²⁴ g; o artigo arredonda para 4,6 (§16, ver pendência 4).
- Razão entre os ramos: 3,2 × 10⁻¹⁶ ÷ 7,9 × 10⁻¹⁸ = 40,5 → "cerca de 40 vezes" (§17). Confere; também log 7,9 × 10⁻¹⁸ = −17,10 e log 3,2 × 10⁻¹⁶ = −15,49, coerentes com os valores fixos da p. 19.
- Colunas de transição: 10^−1,35 = 0,0447 → 4,5 × 10¹⁹; 10^−0,79 = 0,162 → 1,6 × 10²⁰; 10^−0,39 = 0,407 → 4,1 × 10²⁰; 10⁰ → 1,0 × 10²¹ (§18). Conferem. Fatores: 3,2 ÷ 0,2 = 16 e 1,0 × 10²¹ ÷ 4,47 × 10¹⁹ = 22,4 → "acima de 20". Confere.
- Teste dos 50% com G₀ = 0,2 (leitura): losango em ~1,19 × 10²⁰ e transição ajustada em 4,48 × 10¹⁹; 1,19 ÷ 0,448 = 2,7 → "quase três vezes" (§20).
- Ionização de referência: 1 ÷ (2 × 10⁻¹⁶ s⁻¹) = 5 × 10¹⁵ s; 5 × 10¹⁵ ÷ 3,156 × 10⁷ s/ano = 1,58 × 10⁸ anos → "uma ionização a cada 160 milhões de anos" (§24). Confere.
- Turbulência: 4,13 ÷ 2,68 = 1,54; uma década com expoente −0,09 dá 10^0,09 = 1,23 (§26). Confere.
- Raios cósmicos: 10^−0,57 = 0,269 → 2,7 × 10²⁰; 10^−0,28 = 0,525 → 5,2 × 10²⁰ (§27). Conferem.
- Tabela 2: G₀ = 0,4 → 0,73/0,84 = 0,869 (13%), 0,91/0,84 = 1,083 (8%), 0,74/0,84 = 0,881 (12%); G₀ = 1 → 0,98/1,09 = 0,899 (10%), 1,01/1,09 = 0,927 (7%), 0,91/1,09 = 0,835 (16%); G₀ = 3,2 → 0,69/0,92 = 0,75 (25%), 0,72/0,92 = 0,78 (22%), 0,57/0,92 = 0,62 (38%). Faixas de §29 conferem com o texto da p. 10.
- Viés: 10^0,84 = 6,9 → "quase sete vezes" (§30). Confere.
- Resíduos (leitura): 10^0,22 = 1,66 → "um fator de 1,7"; 10^0,12 = 1,32 (§32).
- Raio equivalente: 25,5 pc × 3,2616 = 83,2 anos-luz → "uns 83" (§36). Confere.
- Faixas do FIMS: 900 Å = 90 nm, 1.150 Å = 115 nm, 1.350 Å = 135 nm, 1.740 Å = 174 nm (§37). Confere.
- GALFA-HI: 4′ = 4/60 grau = 1/15 de grau (§38). Confere. Convolução: √(4,83² − 4²) = √7,33 = 2,71′, igual ao FWHM do artigo (p. 15).
- Draine → Mathis: 1,69 ÷ 1,14 = 1,482 → "cerca de 1,48" (§38). Confere.
- G₀ = 0,69: 1 − 0,69 = 0,31 → "cerca de 30% mais fraco"; percentis 16–84 = 68% central (§39). Conferem.
- Transição em Eos: 0,69^0,887 = e^(0,887 × ln 0,69) = e^(0,887 × −0,3711) = e^−0,3291 = 0,720; 3,728 × 10²⁰ × 0,720 = 2,68 × 10²⁰ → "cerca de 2,7 × 10²⁰" (§39). Confere.
- Raios de suavização a 94 pc: 94 × tan 6° = 9,9 pc e 94 × tan 9° = 14,9 pc → "10 a 15 parsecs" (§40). Confere para a distância de 94 pc; a 130 pc seriam 13,7 a 20,6 pc.
- Lua cheia: 7° ÷ 0,5° = 14 → "14 luas cheias" (com 0,52°, 13,5) (§40). Confere.
- Área do contorno: um pixel HEALPix de N_side = 64 tem 4π ÷ (12 × 64²) = 2,557 × 10⁻⁴ sr; 231 pixels dão 0,0591 sr; × 94² = 522 pc² (§41). Confere.
- Taxas médias: 0,304 ≈ 0,33 → "quase um terço"; 0,0153 = 15,3 milésimos; 0,0153 ÷ 0,304 = 0,0503 (o artigo dá 0,0502, com valores não arredondados); 1 ÷ 0,0502 = 19,9 → "perto de 1 para 20" (§41). Confere.
- Totais: π × 25² = 1.963,5 pc²; 0,0153 × 1.963,5 = 30,0 M☉/Myr; 0,304 × 1.963,5 = 596,9 ≈ 598 M☉/Myr (§42). Confere.
- Escala de tempo: 3.400 ÷ (598 − 30) = 3.400 ÷ 568 = 5,99 milhões de anos (§42). Confere. Com 522 pc²: 8,0 e 158,7 M☉/Myr, e 3.400 ÷ 150,7 = 22,6 milhões de anos (só na pendência 5, não no texto).
- Massas terrestres: 598 M☉/Myr = 5,98 × 10⁻⁴ M☉/ano; × 332.946 = 199 massas terrestres por ano. 30 M☉/Myr = 3,0 × 10⁻⁵ M☉/ano; × 332.946 = 10,0 (§1). Conferem.
- MBM 40: raio de 8° dá π × 8² = 201 graus²; 0,5 ÷ 201 = 0,25% → "cerca de 0,3%" (§44). Confere com o arredondamento do artigo.
- Datas: submissão em 9/12 e envio ao arXiv em 11/12 → "dois dias depois" (§2). Confere.
- Leituras da figura de abertura (contagem de pixels pela escala de cores): com G₀ = 3,2, 54% da área tem fração molecular abaixo de 10⁻⁵ e 59% abaixo de 10⁻³; com G₀ = 0,2, a mediana é 10^−0,77 = 0,17 e 70% das linhas de visada passam de 0,1.

## 6. Figuras

- fig01 (p. 3): legenda confere com o original e com a imagem. Corrigida a descrição da linha do meio, que é a temperatura ponderada pela massa. Marcador depois do §13 (desenho das simulações), antes do §14, que descreve os mapas. Posição certa.
- fig02 (p. 6): legenda confere. Na imagem as linhas de transição são pretas tracejadas e os ramos pontilhados, como diz a legenda em português (a original fala em vermelho e tracejado). Marcador depois do §17 (lei de potência quebrada). Posição certa.
- fig03 (p. 8): legenda confere (7%, 17%, 37% e 75% lidos na imagem). Marcador depois do §19. Posição certa.
- fig04 (p. 9): legenda confere com a imagem; expoente 0,89. Marcador depois do §21 (Equação 9). Posição certa.
- fig05 (p. 10): legenda confere; os painéis estão empilhados, como diz a legenda em português (a original diz "da esquerda para a direita"). Marcador depois do §23. Posição certa.
- fig06 (p. 11): legenda completada com incertezas e grades. A suspeita sobre os pontos do painel da direita está na pendência 4. Marcador depois do §25 (expoentes). Posição certa.
- fig07 (p. 12): legenda confere (branco para acerto, vermelho para superestimativa, azul para subestimativa). Marcador depois do §28 (validação espacial). Posição certa.
- fig08 (p. 13): legenda confere (vieses de +0,84 e −0,20). Marcador depois do §30. Posição certa.
- fig09 (p. 14): legenda confere em dados, satélites e G₀ = 0,69. Corrigida a descrição dos contornos pretos (item 32). Marcador depois do §39 (papéis dos mapas de coluna). Posição certa.
- fig10 (p. 15): legenda confere; a razão fica entre 10^−2,2 e 10^−0,6 na escala de cores, bem abaixo de 1. Marcador depois do §41 (taxas médias). Posição certa.
- fig11 (p. 19): legenda confere; acrescentado que as constantes estão em logaritmo. Marcador depois do §31. Posição certa.
- fig12 (p. 20): legenda confere (cores azul, laranja e verde; menor BIC e resíduos maiores nos extremos). Marcador depois do §32. Posição certa.
- fig13 (p. 21): legenda confere (cores verde, laranja e roxo). Marcador depois do §33. Posição certa.
- fig14 (p. 22): legenda confere. Marcador depois do §34. Posição certa.
- fig15 (p. 22): legenda completada com os valores do texto do artigo. Marcador depois do §35. Posição certa.
- fig16 (p. 23): legenda suavizada e com unidade; na imagem, as linhas de transição são vermelhas tracejadas, como diz a legenda. Marcador depois do §26 (turbulência e valores de transição, que aparecem nos quadros). Posição aceitável; o §27 também se refere a ela.
- fig17 (p. 24): legenda confere; a coluna da esquerda é a turbulência e a da direita os raios cósmicos, como diz a legenda em português (a original fala em linhas de cima e de baixo). Acrescentada a frase sobre a turbulência. Marcador depois do §27. Posição certa.
- Créditos: todos no formato da ficha, "Crédito: Johnson et al. (2026), arXiv:2612.19255 (preprint) · CC BY 4.0". Nenhuma legenda cita figura pelo número do artigo, e o texto da matéria também não.
