# VERIFICAÇÃO — matéria 10 (PAHs em discos de perfil, levantamento JEDIce do JWST) · edição de 10 de dezembro de 2026

Checagem adversarial feita em 11 de dezembro de 2026 contra o texto integral do artigo (arXiv:2611.38452v1, 23 páginas, com tabela, apêndices e as 19 figuras abertas no PDF; números impressos nos painéis lidos em ampliação), a página do arXiv e o post do Astrobiology.com; "p. N" é a página do PDF da versão v1 do arXiv. "P N" é o N-ésimo parágrafo de texto da versão final de materia.md, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 310 afirmações conferidas (números, unidades, incertezas, datas, nomes, afiliações, instrumentos, relações de causa, 23 trechos entre aspas traduzidos do artigo e 14 contas da reportagem).
- figuras.json: 19 legendas, cerca de 95 afirmações, cada uma comparada com a legenda original e com a imagem; 19 créditos e 19 posições de marcador.
- editorial.json: cerca de 10 afirmações (título, linha fina, chamada, fontes); fonte.json: cerca de 15 campos (autores, afiliações, identificadores, licença).
- Total aproximado: 430 afirmações.
- Saldo: 8 erros e imprecisões corrigidos, 6 suavizações, 6 acréscimos de completude, nenhum contexto externo novo, 1 marcador de figura movido, 2 legendas corrigidas e 1 metadado atualizado.
- Validadores, depois das correções: materia APROVADO (5.757 palavras, 45 parágrafos, 19 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO (19 figuras); fonte APROVADO. Estimativa de palavras regravada em editorial.json: 5.757.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. P13. Estava: "Em OphE MM3, a do gelo de água chega a 13,42, e só cerca de 1,5 milionésimo da luz atravessa, pelas contas da reportagem." Ficou: "Em OphE MM3, a do gelo de água chega a 13,42, muito acima da de todos os outros alvos, sinal de um objeto profundamente encoberto." Motivo: a conta (e elevado a −13,42) está certa, mas trata um parâmetro do ajuste como transmissão real da luz; o artigo não faz essa leitura, e a própria curva de extinção desenhada na Figure 4 não chega perto de zero. Nos outros alvos, a profundidade óptica do gelo de água vai de 0,09 a 2,60 (Figures 3, 4 e 16 a 19), e a abertura fora da fonte de OphE MM3 marca 4,86 (Figure 8). p. 9, p. 18–20.
2. P22. Estava: "Os discos ficam entre 30 e 90 átomos, com até metade das moléculas ionizada, mas alguns pontos caem fora da grade". Ficou: "No conjunto, escrevem os autores, os tamanhos se agrupam em torno de 20 a 60 átomos e as frações ionizadas vão de zero a 0,5, [...]. Alguns pontos caem fora da grade". Motivo: a frase descrevia a Figure 5 com uma faixa que não é a do artigo; o texto que comenta a figura diz "clustering of PAH size around ∼20-60 carbon atoms, and ionization fractions ranging from 0 to 0.5". p. 9.
3. P12. Estava: "Tudo é ajustado de uma vez, por mínimos quadrados, sobre espectros [...]". Ficou: "Contínuo, bandas e atenuação são ajustados de uma vez, por mínimos quadrados, separadamente para os dados do NIRSpec e do MIRI, sobre espectros [...]". Motivo: "The NIRSpec and MIRI regions are fitted independently"; o ajuste simultâneo vale para contínuo, bandas e extinção dentro de cada faixa. p. 4.
4. P12. Estava: "com o silicato e um modelo próprio para os gelos de água, dióxido de carbono e monóxido de carbono". Ficou: "com uma curva de extinção baseada no silicato e, no infravermelho próximo, um modelo próprio para os gelos [...]". Motivo: a curva KVT, baseada no perfil de silicato de Kemper et al. (2004), é a do MIRI; o componente de gelo foi acrescentado só ao NIRSpec. p. 4, p. 18–20.
5. P44. Estava: "Para eles, “uma fração substancial do reservatório de carbono em grãos pequenos sobrevive desde a nuvem molecular de origem, [...]”". Ficou: "Para eles, os resultados sustentam um cenário em que “uma fração substancial [...]”". Motivo: a citação suprimia a condição; o original é "these results support a scenario in which a substantial fraction of the small-grain carbon reservoir survives [...]". p. 13.
6. P42. Estava: "“Incluindo esses alvos, praticamente dobramos as detecções [...]”". Ficou: "“Incluindo esses alvos, aproximadamente dobramos as detecções [...]”". Motivo: tradução fiel de "roughly doubled", que é aproximação, não quase exatidão. p. 1.
7. P13. Estava: "Em OphE MM3, razões de 0,20 e 0,19 indicam PAHs grandes". Ficou: "Em OphE MM3, o texto do artigo dá razões 11,3/7,7 de 0,20 e 3,3/11,3 de 0,19 (o gráfico do ajuste imprime 0,24 e 0,14), valores que indicam PAHs grandes". Motivo: as razões estavam sem rótulo, e a fonte é inconsistente (texto da p. 8 contra rótulos impressos na Figure 4, p. 9); a mesma rotulagem foi aplicada às razões do Disco Voador (0,86 e 0,67). p. 8–9.
8. Legenda de fig14. Estava: "Quando o resíduo cai abaixo de zero há subtração em excesso, que os autores atribuem à estrutura estendida do próprio disco." Ficou: "[...] há subtração em excesso: nos discos com detecção, os autores a atribuem à estrutura estendida do próprio disco; em LkHα 263C, ela reforça que os PAHs estão na nuvem vizinha." Motivo: a generalização contrariava o caso de LkHα 263C. p. 4, p. 7.

### Suavização

9. P2. Estava: "as detecções [...] praticamente dobraram". Ficou: "aproximadamente dobraram". Motivo: "roughly doubled". p. 1.
10. P3. Estava: "O estudo reúne 14 pesquisadores de seis países." Ficou: "O estudo reúne 14 pesquisadores de instituições de seis países." Motivo: o artigo informa afiliações, não nacionalidades (Taiwan, Estados Unidos, França, Suíça, Japão e Países Baixos). p. 1.
11. P15. Estava: "mostrou que a emissão vem das camadas superficiais quentes, a dezenas de unidades astronômicas (au) da estrela." Ficou: "mostrou que a emissão costuma vir das camadas superficiais quentes, até algumas dezenas de unidades astronômicas (au) da estrela." Motivo: "often originates [...] within tens of AU from the star". p. 2.
12. P14. Estava: "com 1 a 10 milhões de anos". Ficou: "em geral com menos de 10 milhões de anos". Motivo: contexto externo; há estrelas T Tauri com menos de 1 milhão de anos, e o limite inferior não tem respaldo.
13. P30. Estava: "a distribuição de tamanhos é notavelmente constante". Ficou: "a distribuição de tamanhos parece notavelmente constante". Motivo: "appears remarkably constant". p. 13.
14. P33. Estava: "um fóton de luz visível carrega de 2 a 3." Ficou: "carrega cerca de 2 a 3." Motivo: a faixa exata é de cerca de 1,7 a 3,3 elétron-volts (ver seção 5).

### Completude

15. P22. Acrescentado: não há diferenças sistemáticas óbvias entre as populações dentro e fora das fontes, nem entre os discos de Rho Ophiuchi e os de outras regiões. p. 9.
16. P23 (parágrafo novo, separado do antigo P22 para não passar de 160 palavras). Acrescentado: em Oph 163131, o mapa de 7,7 µm tem pico central e o de 11,3 µm, uma depressão, que os autores ligam, na seção de resultados, a um campo ionizante mais forte no centro. É a outra explicação que o artigo dá para o centro escuro, ao lado da blindagem do resumo. p. 5, Figure 1.
17. P25. Estava: "para cerca de 100 por fora". Ficou: "para cerca de 100 nas regiões mais afastadas e mais altas". Motivo: as conclusões dizem "at larger radii and higher altitudes". p. 17.
18. P26. Acrescentado: na mesma região de Rho Ophiuchi, PAHs quase neutros em Oph 163131 e ionizados na direção de OphE MM3 indicam, para os autores, que as propriedades de cada disco pesam mais na carga do que o ambiente comum. p. 13.
19. P31 e P32 (o antigo parágrafo do H₂ foi dividido em dois). Acrescentado: a falta de ligação é entre a emissão do H₂ e a ionização dos PAHs, com mecanismos de excitação diferentes; os mapas não mostram correlação espacial clara entre os dois; em Oph 163131 e ESO-Hα 574 os PAHs se estendem bem mais longe; em HV Tau C a emissão mais forte dos PAHs coincide com um aparente déficit de duas das três linhas do hidrogênio (O(3) e S(3)); as transições descem um degrau de vibração, como mostram os rótulos da Figure 11. p. 15.
20. P33. Acrescentado: a análise detalhada do neônio virá num trabalho de Assani e colegas, ainda em preparação. p. 16.

### Contexto externo acrescentado

Nenhum. As frases novas vêm do artigo.

### Metadados

21. Marcador [[FIGURA:fig03]]: estava depois do parágrafo das bandas vibracionais (P11) e foi para depois do parágrafo do PAHFIT (P12), que descreve os componentes mostrados na figura.
22. Legenda de fig03. Estava: "A linha tracejada é a extinção, com mergulhos dos gelos de água, dióxido de carbono e monóxido de carbono." Ficou: "[...] com os mergulhos dos gelos de água, dióxido de carbono e monóxido de carbono no infravermelho próximo e a banda larga do silicato, perto de 10 micrômetros, no médio." Motivo: os painéis do MIRI mostram a absorção do silicato. p. 8.
23. editorial.json: estimativa_palavras passou de 5493 para 5757, número do validador.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado, conferido com conhecimento de referência):
- James Webb: lançado em 25 de dezembro de 2021; opera perto do ponto L2, a cerca de 1,5 milhão de km; espelho de 6,5 m com 18 segmentos. O artigo confirma a parceria NASA/ESA/CSA (p. 17).
- NIRSpec: contribuição da ESA, cobre de cerca de 0,6 a 5,3 µm. MIRI: consórcio europeu com o JPL, cerca de 5 a 28 µm, opera abaixo de 7 K.
- ALMA: 66 antenas a cerca de 5.000 m de altitude, no Atacama. As frequências (224 a 671 GHz) estão nas legendas das Figures 1 e 2.
- ISO, da ESA, em operação de 1995 a 1998; Spitzer, de 2003 a 2020; VLT, do ESO, no Chile.
- Estrelas Herbig Ae/Be, de 2 a 8 massas solares. T Tauri: nome da estrela de Touro, até cerca de 2 massas solares e em geral menos de 10 milhões de anos (suavizado). Classes de Lada (1987), ampliadas nos anos 1990.
- História das bandas do infravermelho: observadas desde os anos 1970 como bandas não identificadas; Léger e Puget (1984); Allamandola e colegas, da NASA Ames, em 1985. O artigo cita Léger & Puget 1984 e Allamandola et al. 1989.
- Naftaleno (C₁₀H₈, 2 anéis, naftalina), pireno (C₁₆H₁₀, 4) e coroneno (C₂₄H₁₂, 7); PAHs na fuligem, na fumaça e no escapamento; tamanho da ordem de 1 nm.
- Aromático e alifático (grupos CH₂ e CH₃); aquecimento transitório de um PAH por um único fóton UV; luz visível de 0,4 a 0,7 µm.
- PAHFIT, criado por Smith e colegas em 2007 para espectros de galáxias do Spitzer (o artigo cita Smith et al. 2007).
- Bojo de M31 dominado por estrelas velhas e pobre em ultravioleta (o artigo diz "quiescent bulge of M31" e "lowest radiation-field intensity").
- Energias de ionização do neônio (21,6 e 41,0 eV); energia de fóton visível; H₂ como a molécula mais abundante do Universo; ramos O e S com variação de 2 na rotação.
- Bernstein e colegas (1999): PAHs em gelo irradiados com UV produzem álcoois, quinonas e éteres. É o título do artigo citado (Science 283, 1135).
- Meteorito Murchison (Austrália, 1969; PAHs e aminoácidos); missão Stardust e cometa Wild 2 (amostras devolvidas em 2006, com PAHs); idade do Sistema Solar, 4,6 bilhões de anos.
- The Astrophysical Journal, revista da Sociedade Astronômica Americana; arXiv como repositório aberto.
- Sturm et al. (2024) e Arulanantham et al. (2024) têm McClure como coautora: confirmado na lista de referências do artigo (p. 21 e 23).

Confiança média (confirmada por busca na web, só pelo resumo dos resultados):
- Nome completo de "X. J. Yang", coautor de Aigen Li no levantamento de 2023: Xuejuan Yang, que publica com Li sobre PAHs alifáticos e a banda de 3,4 µm.
- LkHα 263C fica na associação jovem MBM 12, na constelação de Áries. Também é coerente com as coordenadas da Figure 2 (AR ≈ 2h56m, Dec ≈ +20°).
- Disco Voador: apelido dado pela aparência na imagem (comunicado do ESO de 2002).
- Distâncias: nuvem de Rho Ophiuchi a cerca de 140 pc (≈ 450 anos-luz); Oph 163131 a cerca de 147 pc (≈ 480 anos-luz, daí "mais de 400 anos-luz"). Constelações de ESO-Hα 574 (Camaleão) e HV Tau C (Touro) conferem com as coordenadas das Figures 1 e 2.

## 4. Pendências para o editor humano

1. Estágio de publicação: o arXiv diz "accepted in ApJ" e lista o DOI 10.3847/1538-4357/aec68c, ainda inativo em 11 de dezembro de 2026, segundo a ficha. Esse DOI não foi testado de novo nesta etapa. Quando a versão da revista sair, convém atualizar o link e a linha de crédito, que hoje diz "(aceito)". Versão conferida: arXiv v1, enviada em 28 de novembro de 2026.
2. Data do PDF: o cabeçalho traz "Draft version December 1, 2026", e o carimbo do arXiv, 28 de novembro de 2026. A matéria usa a data do arXiv.
3. Contagem de figuras: o campo Comments do arXiv fala em "12 main figures, 5 appendix figures" (17), mas o PDF tem Figures 1 a 19 (12 principais e 7 de apêndice, da 13 à 19). As 19 foram usadas, na ordem.
4. Inconsistência da fonte em OphE MM3: o texto (p. 8) dá 11,3/7,7 = 0,20 e 3,3/11,3 = 0,19; a Figure 4 (p. 9) imprime 0,24 ± 0,01 e 0,14 ± 0,03. Na Figure 5, numa leitura aproximada da reportagem, a estrela azul de OphE MM3 fica perto de 0,20 no eixo vertical e de 0,14 a 0,15 no horizontal. A matéria dá o valor do texto e menciona o do gráfico.
5. Inconsistência da fonte nos tamanhos: o resumo e as conclusões falam em 30 a 100 átomos de carbono; a p. 9, em agrupamento de 20 a 60; a p. 13, em discos dominados por PAHs de 20 a 40, o que não bate com os valores de cada disco (Oph 163131 ≈ 30 e ≈ 50; ESO-Hα 574, 50 a 70; HV Tau C, 75 a 90). A matéria usa 30 a 100 na abertura e no resumo, os valores por disco e, ao comentar a Figure 5, a frase da p. 9, atribuída aos autores.
6. Inconsistências da fonte na fração alifática por abertura. ESO-Hα 574: o texto da p. 9 fala em queda a 8% ou 9% "at ≈ 80 AU" e em subida da superfície de cima "to ≈ 20%", mas as aberturas das Figures 6, 15 e 16 vão só até 56 au, e a de cima, a 28 au, marca 36,17%. HV Tau C: o texto da p. 10 atribui cerca de 10% às superfícies de cima e de baixo, mas na Figure 6 quem fica perto de 10% são as direções leste e oeste. A matéria segue os valores impressos nas figuras.
7. Figure 7, painel de cima: as faixas horizontais parecem com as legendas trocadas ("Total Region" perto de 1,4 e "Inner Region" perto de 0,58, o inverso do texto e da Figure 3). A legenda em português não especifica qual faixa é qual.
8. Localização de ESO-Hα 574: a p. 5 diz que o Disco Voador, "like ESO-Hα 574 and OphE MM3", está à frente da nuvem de ρ Ophiuchi, mas as coordenadas de ESO-Hα 574 (Dec ≈ −76°) o põem no Camaleão. A matéria segue as coordenadas.
9. Valores tirados dos rótulos impressos nas figuras, e não do texto: frações alifáticas, incertezas, distâncias e profundidades ópticas por abertura (Figures 15 a 19, nos P37 a P40); profundidades ópticas dos gelos (Figures 3, 4 e 8); o modelo de referência "M31 Bulge NC = 63 Neutral" (Figure 9). São números escritos nas figuras, transcritos em ampliação de 400 dpi, não leituras de escala. Leitura de gráfico propriamente dita há só na pendência 4 e na atribuição das razões do neônio às três regiões de Oph 163131 na legenda de fig12 (o texto dá só a faixa de 0,66 a 0,79).
10. Licença: CC BY 4.0 da versão do arXiv, que autoriza reproduzir as figuras com o crédito usado. A versão da ApJ pode ter outro regime de direitos; as imagens publicadas são as do PDF do arXiv.
11. Inferências da redação, sinalizadas no texto ou de baixo risco: "sinal de revisão por pares concluída" (P4, a partir do agradecimento ao parecerista e do "accepted"); "O JEDIce nasceu para estudar os gelos" (P5, pelo nome e pelo título do artigo de Bergner et al. 2026); "Os espectros do centro de Oph 163131 ainda mostram as bandas" (P23, pela Figure 3); "sinal de quanto muda o material gelado na linha de visada" (P39); o fecho (P45), com planetas que nasceriam "com um pouco de carbono mais velho que suas próprias estrelas, como pode ter acontecido com a Terra", condicionado a "Se a leitura dos autores se confirmar".
12. "Assani et al. (2026)" aparece como base da análise de H₂ (arXiv:2607.09407) e "Assani et al. (2026, in prep)" como análise futura do neônio; podem ser trabalhos diferentes. A matéria trata os dois separadamente.
13. O número 5299 aparece no artigo como "Program number" que recebeu apoio da NASA via STScI. O artigo não diz, nessa frase, que é o número do programa de observação do JEDIce, e a matéria não afirma isso.
14. Endereços: nesta etapa nenhum endereço novo foi aberto além das buscas na web citadas na seção 3. O iopscience.iop.org não está liberado (ficha), e a página da revista não foi consultada.
15. Postagem curta no limite: 849 palavras contando corpo (825), intertítulo, linha da revista e "Saiba mais", para um teto de 850. Qualquer acréscimo do editor precisa sair de outro trecho. Item acrescentado na rodada final (seção 7), que também traz a correspondência entre os números de parágrafo citados aqui e os da versão final.
16. Figure 13: a chave impressa ("Background (<2σ)", "Extended (2–10σ)", "Central (>10σ)") não bate com o sombreamento dos seis painéis, em que o cinza fica entre as linhas de 2σ e 5σ e o amarelo entre 5σ e 10σ; o texto da p. 4 usa 2σ como limite inferior do fundo e 5σ para a emissão estendida. A legenda em português não dá os limites do cinza e do amarelo. Item acrescentado na revisão final da edição.
17. Figure 10: a legenda do artigo diz que vermelho indica PAHs ligados ao disco e azul, fundo, mas a medida "Oph 163131 Off Source" aparece em vermelho, enquanto na Figure 5 a mesma medida é azul e o texto (Sect. 3.5, p. 11) a põe bem fora da nuvem, para medir o fundo. A legenda em português registra a exceção. Item acrescentado na revisão final da edição.

## 5. Contas refeitas

- Profundidade óptica 1: e elevado a −1 = 0,368, ou cerca de 37% da luz. Correto (P13).
- Profundidade óptica 13,42: e elevado a −13,42 = 1,49 × 10⁻⁶, ou 1,5 milionésimo. A aritmética está certa, mas a frase foi retirada (ver correção 1).
- 224 GHz: λ = c/ν = 299.792.458 m/s ÷ 224 × 10⁹ Hz = 1,338 × 10⁻³ m ≈ 1,3 mm. 671 GHz: 299.792.458 ÷ 671 × 10⁹ = 4,468 × 10⁻⁴ m ≈ 0,45 mm. Correto (P19).
- Segundo de arco: 1° = 3.600″, então 1″ é a 3.600ª parte de um grau. A maior correção de apontamento da Tabela 1 é 0,44″ (OphE MM3, NIRSpec, ΔDec). Correto (P19).
- Fatores de escala NIRSpec→MIRI da Tabela 1: 1,26; 0,99; 0,99 e 1,60; 1,25; 1,29, ou seja, de 0,99 a 1,60. Correto (P19); o texto da p. 3 arredonda para "from 1 to 2".
- 100 au ÷ 30,07 au (raio médio da órbita de Netuno) = 3,33, "mais de três vezes". Correto (P25).
- 0,176″ contra a Lua cheia: diâmetro aparente médio ≈ 31′ = 1.860″; 0,176 ÷ 1.860 = 9,5 × 10⁻⁵, cerca de 1/10.600, "cerca de um décimo de milésimo". Com os extremos (29,3′ a 34,1′), dá de 8,6 × 10⁻⁵ a 1,0 × 10⁻⁴. Correto (P36).
- Discos de perfil com PAHs vistos por espectroscopia do JWST: 2 antes, 2 + 3 = 5 agora; 5 ÷ 2 = 2,5, "duas vezes e meia". Correto (P42).
- 1 au = 149,6 milhões de km, "cerca de 150 milhões". Correto (P15).
- 7 K = 7 − 273,15 = −266,15 °C, "perto de 266 graus negativos". Correto (P18).
- Energia do fóton visível: E (eV) = 1.239,84 ÷ λ (nm). Para 380 a 750 nm, dá de 1,65 a 3,26 eV, "cerca de 2 a 3". Aceitável como aproximação, com "cerca de" acrescentado (P33). Ionização do neônio: 21,56 eV e 40,96 eV, "cerca de 21,6" e "cerca de 41". Correto.
- Distâncias: 140 pc × 3,2616 = 456,6 anos-luz, "cerca de 450" (Rho Ophiuchi). 147 pc × 3,2616 = 479 anos-luz, "mais de 400" (Oph 163131). Correto (P6 e P45).
- Unidades: 1 µm = 10⁻³ mm, "milésimo de milímetro"; 1 nm = 10⁻⁶ mm, "milionésimo do milímetro". Correto (P5 e P8).
- Aberturas de Oph 163131: 10 verticais + 13 horizontais = 23. Correto (P25 e P39).
- Frações alifáticas acima de 11% em Oph 163131 (Figure 18): 12,26%, 11,56%, 11,11%, 12,45% e 11,10%, cinco valores, todos em aberturas a menos de 100 au (Figures 6 e 15). Correto (P39). Faixa: mínimo de 4,67% (região #2) e máximo de 12,45% (região #18). Gelo de água: de 0,09 (região #21) a 2,60 (região #6). Correto.
- HV Tau C (Figure 17): nove de dez aberturas entre 7,97% e 9,84%; a exceção, região j, a 64,59 au, tem 14,85% ± 1,51. Correto (P38).
- ESO-Hα 574 (Figures 15 e 16): aberturas a 56,32 au com 9,33%, 14,41%, 8,70% e 15,01%, ou seja, de 8,70% a 15,01%. Centrais: 34,50% ± 9,12 e 20,23% ± 5,65. Superfície de cima a 28,16 au: 36,17% ± 1,02. Gelo de CO₂: de 0,47 a 3,89. Correto (P37).
- Oph 163131, aberturas largas (Figures 15 e 19): centrais a 4,1 au com 3,3/11,3 de 2,22 e 1,54 e 11,3/7,7 de 0,29 e 0,50; externas com 3,3/11,3 de 0,17 a 0,53 e 11,3/7,7 de 0,63 a 0,94, até 181,65 au; fração alifática de 4,35% a 9,72%. Correto (P40).
- Países das afiliações: Taiwan, Estados Unidos, França, Suíça, Japão e Países Baixos, seis no total. Autores: 14. Correto (P3).

## 6. Figuras

Contagem: 19 figuras no PDF (Figures 1 a 19), 19 arquivos em imagens/ e 19 marcadores no texto, na ordem do artigo. Créditos uniformes e de acordo com a ficha: "Crédito: Mentzer et al. (2026), The Astrophysical Journal (aceito), arXiv:2611.38452 · CC BY 4.0". Nenhuma legenda cita outra figura pelo número do artigo.

- fig01 (Figure 1): legenda confere. As linhas estão na ordem Oph 163131, ESO-Hα 574 e HV Tau C, e o centro de Oph 163131 escurece a 3,3 e a 11,3 µm, como se vê na imagem. Marcador depois de P5, que apresenta os mapas, e antes de P6, que os comenta.
- fig02 (Figure 2): confere (OphE MM3 a 3,3 e 7,7 µm, Disco Voador, LkHα 263C, sem ALMA para este). Marcador depois de P7, sobre as não detecções.
- fig03 (Figure 3): legenda corrigida (silicato no infravermelho médio). Marcador movido para depois de P12, o parágrafo do PAHFIT.
- fig04 (Figure 4): confere; o valor de 13,42 para o gelo de água em OphE MM3 está impresso na figura. Marcador depois de P13.
- fig05 (Figure 5): confere; a legenda descreve corretamente os eixos desenhados, que são razões, com as linhas da grade rotuladas de 19 a 209 átomos e de 0 a 1 de fração ionizada. Marcador depois de P21, sobre o modelo de Draine, e antes de P22, sobre a grade.
- fig06 (Figure 6): confere (cores e direções; faixa do disco inteiro; segmentos de resolução). Marcador depois de P24, sobre a fração alifática por direção.
- fig07 (Figure 7): confere; ver a pendência 7 sobre as faixas do painel de cima. Marcador depois de P25, sobre as razões de Oph 163131.
- fig08 (Figure 8): confere (5,87% fora da fonte em Oph 163131; OphE MM3 só no infravermelho próximo). Marcador depois de P26, sobre a abertura externa.
- fig09 (Figure 9): confere ("M31 Bulge NC = 63 Neutral" no quadro de legenda da figura; fluxo com o contínuo subtraído). Marcador depois de P27, sobre a largura da banda.
- fig10 (Figure 10): confere (9,96% e 8,72%; Oph 163131 no limite de cima da faixa de 4% a 6%). Marcador depois de P29, sobre a comparação da fração alifática.
- fig11 (Figure 11): confere (linhas HV Tau C, Oph 163131 e ESO-Hα 574; transições O(2), O(3) e S(3)). Marcador depois de P32, segundo parágrafo do H₂.
- fig12 (Figure 12): confere; a atribuição dos três pontos de Oph 163131 é leitura da figura (pendência 9). Marcador depois de P33, sobre o neônio.
- fig13 (Figure 13): confere (cortes radiais e faixas de 2, 5 e 10σ). Marcador depois de P34.
- fig14 (Figure 14): legenda corrigida (subtração em excesso em LkHα 263C). Marcador depois de P35, sobre o teste de subtração.
- fig15 (Figure 15): confere (fendas de 0,176″; aberturas de 0,60″ em Oph 163131). Marcador depois de P36, sobre as janelas de medida.
- fig16 (Figure 16): confere (de 8,70% a 36,17%). Marcador depois de P37.
- fig17 (Figure 17): confere (de 7,97% a 9,84% em nove regiões; 14,85% na região j). Marcador depois de P38.
- fig18 (Figure 18): confere (23 aberturas; de 4,67% a 12,45%). Marcador depois de P39.
- fig19 (Figure 19): confere (2,22 e 1,54 no centro; de 0,17 a 0,53 fora). Marcador depois de P40.

## 7. Rodadas finais

Auditoria final feita em 11 de dezembro de 2026, depois da revisão de texto, com o PDF do arXiv (v1) ao lado.

- Numeração: os números de parágrafo (P N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.757 palavras, 45 parágrafos). A revisão dividiu dois parágrafos, e a versão final tem 47. Correspondência: P1 a P11 seguem iguais; o P12 da checagem (PAHFIT) virou P12 e P13; P13 a P32 passaram a P14 a P33; o P33 (neônio) virou P34 e P35; P34 a P45 passaram a P36 a P47. O marcador de fig03 continua logo depois da descrição do ajuste, agora depois do P13; os demais marcadores acompanharam os seus parágrafos.
- O que a revisão de texto mudou: reescreveu 42 dos 45 parágrafos (só P1, P3 e P10 ficaram intactos), quase sempre para encurtar frases, trocar ponto e vírgula por ponto e acrescentar explicações para o leigo; mexeu na redação de cinco legendas (fig07, fig08, fig12, fig13 e fig19), sem mudar o sentido; e acrescentou 236 palavras.
- Conferência das frases revisadas contra a fonte (comparação por parágrafo entre a versão checada e a revisada): números, unidades, nomes e citações foram mantidos. Conferidos de novo no PDF: 12 e 4 posições de observação, no NIRSpec e no MIRI (p. 3); perfis de Drude contra gaussianas (p. 4); modelo U = 1, "lowest radiation-field intensity" (p. 7); "reducing the photon hardness even more than in the M31 bulge", que sustenta "radiação ainda menos energética" (p. 13); a frase do centro sem PAHs está mesmo no resumo, como diz o novo "afirma o resumo" (p. 1); "tentatively indicates no link between H2 emission and PAH ionization, implying differing excitation pathways" (p. 15); "relatively soft stellar radiation fields", vertido como "radiação relativamente branda" (p. 15); a citação sobre múltiplas bandas abre a seção 4, de discussão, e cabe no novo "conclui o grupo" (p. 11); "∼50–70%" e "∼8%" (p. 13). Explicações novas, todas de conhecimento consolidado (confiança alta): ponto L2, corpo negro, gaussiana como curva em forma de sino, silicato como mineral dos grãos rochosos e silicato amorfo como sem estrutura cristalina, elétron-volt, bojo de M31, fotoprocessamento, fótons duros e a letra sigma.
- Três frases tinham mudado de sentido e foram corrigidas:
  1. P27 (P26 da checagem). Estava: "Na mesma nuvem de Rho Ophiuchi, [...] indicariam que propriedades de cada disco pesam mais na carga que o ambiente comum." Ficou: "Na mesma região de Rho Ophiuchi, [...] sugerem, para os autores, que [...]". Motivo: a revisão apagou a atribuição acrescentada na checagem (correção 18) e trocou região por nuvem; o artigo diz "same star-forming region" e "This suggests" (p. 13).
  2. P34 (P33 da checagem). Estava: "um fóton de luz visível carrega algo entre 2 e 3". Ficou: "carrega por volta de 2 a 3". Motivo: a revisão desfez a suavização 14; a faixa exata vai de cerca de 1,7 a 3,3 elétron-volts (seção 5).
  3. P47 (P45 da checagem). Estava: "Se essa leitura se confirmar". Ficou: "Se a leitura dos autores se confirmar". Motivo: a revisão tirou a atribuição registrada na pendência 11; sem ela, a hipótese da herança ficava sem dono no fecho.
- Auditoria da postagem curta e do kit (cada número, nome, data e citação comparados com a matéria e com a fonte; estágio "aceito para publicação" correto; "Saiba mais" igual ao DOI de fonte.json; palavra-chave e secundárias presentes no texto; siglas explicadas; aspas curvas). Corrigido:
  1. post-blog.md, parágrafo 12. Estava: "Em ESO-Hα 574 chega a 9,96%, e em HV Tau C, a 8,72%." Ficou: "No conjunto do disco, ESO-Hα 574 marca 9,96%, e HV Tau C, 8,72%." Motivo: "chega a" sugeria valor máximo; são os valores do disco inteiro (p. 7), e aberturas de ESO-Hα 574 vão a 36,17%.
  2. post-blog.md, parágrafo 18 (fecho). Estava: "Se modelos mais completos [...] confirmarem essa leitura". Ficou: "[...] confirmarem a hipótese da herança". Motivo: logo depois do parágrafo dos limites, "essa leitura" ficava ambígua; a herança é a hipótese que a postagem atribui aos autores no parágrafo 15.
  3. kit.json, título SEO: aspas retas em 'fuligem' trocadas por curvas (“fuligem”).
  4. kit.json, briefing da imagem 2: "algumas dezenas de anéis hexagonais" passou a "cerca de duas dezenas de anéis hexagonais". Motivo: PAHs de 30 a 100 átomos de carbono têm de uns 10 a pouco mais de 30 anéis (o coroneno, com 24 carbonos, tem 7).
  5. fonte.json: apóstrofo reto em "d'Orsay" trocado pelo tipográfico (d’Orsay).
  6. Contagens: kit.json, seo.contagem_palavras de 819 para 821; editorial.json, estimativa_palavras de 5993 para 5999, os números do validador.
  Conferidos sem alteração: título SEO e alternativos, linha fina, meta-descrição, chamada, manchete e os três parágrafos do meta-texto, briefing das imagens 1 e 3 e posições dos marcadores, tags (as 30 de tags_blog e de tags_maiusculas são idênticas, em maiúsculas e sem repetição), veiculo_curto e licenca_curta, créditos das 19 figuras (autor, ano, veículo com estágio e licença), nenhuma legenda citando figura pelo número do artigo e nenhum caminho de máquina ou anotação de trabalho nos arquivos da pasta.
- Alterado por último sem nova conferência independente: as oito mudanças de texto desta rodada (três na matéria, duas na postagem, duas no kit e uma em fonte.json) foram feitas com a fonte aberta e validadas, mas não passaram por um segundo checador. A postagem tem folga de só cinco palavras sob o teto de 850: qualquer acréscimo do editor precisa sair de outro trecho.

Estado final: reportagem com 5.999 palavras, 47 parágrafos e 19 figuras; postagem curta com 821 palavras e 18 parágrafos no corpo, e 845 palavras contando também o intertítulo (5), a linha da revista (16) e o "Saiba mais" (3); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso.
- Revisão final da edição (conferência entre as matérias): (1) figuras.json, fig02: "sem se prender ao disco" virou "Em OphE MM3, a 7,7 micrômetros, ela aparece sobre o objeto, mas não dá para separar o disco da nuvem à frente", porque o segundo painel mostra a emissão concentrada sobre a fonte e o artigo só a classifica como não detecção por não separar a nuvem do disco (p. 5). (2) figuras.json, fig13: saíram os limites "(abaixo de 2)" e "(entre 2 e 10)" das faixas cinza e amarela, porque a chave impressa contradiz o sombreamento dos painéis e o texto da p. 4 (pendência 16). (3) figuras.json, fig06: "A faixa horizontal marca o valor do disco inteiro" virou "As faixas marcam o valor da região total e, em Oph 163131, da interna", porque o painel de Oph 163131 tem as faixas "Total Region" e "Inner Region" e ali a região total inclui a nuvem em volta (p. 5 e 7). (4) figuras.json, fig09: "sinal, segundo os autores" virou "possível sinal, segundo os autores", para manter a cautela do artigo ("possible presence", "may indicate", "seem to host", p. 7, 11–12 e 16). (5) figuras.json, fig14: "os autores a atribuem à estrutura estendida do próprio disco" virou "os autores a interpretam como provável sinal da estrutura estendida do disco" ("interpreted as likely belonging", p. 4). (6) figuras.json, fig07: "onde dominam PAHs pequenos" virou "sugerindo predomínio de PAHs pequenos" ("suggests a population dominated by small PAHs", p. 11). (7) figuras.json, fig17: a frase de 56 palavras foi dividida em duas, de 34 e 22, em "a fração alifática. Ela fica entre 7,97%". (8) figuras.json, fig10: a legenda ganhou "embora a medida fora da fonte de Oph 163131 apareça em vermelho", porque a figura pinta esse ponto contra a própria regra de cores e contra a Figure 5 (pendência 17). (9) kit.json, seo.titulo: “fuligem” voltou a 'fuligem', com aspas simples retas, como pedem o prompt 03 e formatos.md (§9), o que desfaz o item 3 da auditoria acima. (10) kit.json (tags_maiusculas) e editorial.json (tags_blog): a 8ª tag passou de "HIDROCARBONETOS AROMÁTICOS POLICÍCLICOS" a "HIDROCARBONETOS POLICÍCLICOS AROMÁTICOS", a forma das tags das edições anteriores, na mesma posição, com as 30 tags ainda idênticas nas duas listas. (11) materia.md, P19: "7 kelvin" virou "7 kelvins", a grafia da edição. (12) post-blog.md, parágrafo 13: saiu "a uns 450 anos-luz" e a comparação com Netuno ganhou ", pelas contas da reportagem", por ser conta da redação (seção 5). (13) post-blog.md, intertítulo: "Moléculas com memória da nuvem" virou "Uma possível memória da nuvem" ("may retain a memory", p. 13). (14) post-blog.md, parágrafo 17: "A atenuação pela poeira pode baixar a razão entre as bandas de 3,3 e 11,3 micrômetros e inflar o tamanho estimado das moléculas." virou "A atenuação pela poeira, se ignorada, baixaria a razão entre 3,3 e 11,3 micrômetros e superestimaria o tamanho; a equipe a corrigiu no ajuste, mas resta incerteza.", porque o artigo dá o efeito só "if extinction is not accounted for", diz que a extinção foi corrigida no ajuste com o PAHFIT e admite a incerteza dessa correção (p. 14–15). (15) Contagens: kit.json, seo.contagem_palavras de 821 para 825 (contagem_paragrafos segue 18); estimativa_palavras segue 5999; pendência 15 atualizada para 849 palavras contando tudo.
- Estado final: reportagem com 5.999 palavras, 47 parágrafos e 19 figuras; postagem curta com 825 palavras e 18 parágrafos no corpo, e 849 palavras contando também o intertítulo (5), a linha da revista (16) e o "Saiba mais" (3); validadores fonte, figuras, materia, editorial, kit e post APROVADOS, com 0 erro e 0 aviso.
