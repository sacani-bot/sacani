# VERIFICAÇÃO — matéria 04 (Nebulosa da Lagoa, flutuações de temperatura e a discrepância de abundâncias) · edição de 26 de dezembro de 2026

Checagem feita em 27 de dezembro de 2026 contra o PDF integral da versão aceita dos autores no arXiv (arXiv:2610.40045v1, 12 páginas, 6 figuras, tabelas e figuras conferidas também como imagem), o registro do arXiv, os registros da Crossref deste artigo e do artigo anterior do grupo (Singh et al. 2026, ApJ 1001, 238; arXiv:2603.22382, citado aqui como "companheiro", páginas 1 a 8 e Tabela 1), o resumo do arXiv da visão técnica do LVM (arXiv:2610.31936) e o texto do comunicado do SDSS republicado pelo Astrobiology.com; "p. N" é a página do PDF do arXiv, e "companheiro, p. N" é a página do PDF do artigo anterior.

## 1. Quanto foi conferido

- materia.md: cerca de 340 afirmações (números com unidade e incerteza, datas, nomes, afiliações, instrumentos, relações de causa e efeito, as contas da reportagem e os 31 trechos entre aspas, entre falas do comunicado, citações do artigo e termos).
- figuras.json: cerca de 60 afirmações (6 legendas em português, 6 textos alternativos, 6 créditos, páginas, rótulos e legendas originais).
- editorial.json: cerca de 45 afirmações (cartola, título, linha fina, chamada, 30 tags, 5 fontes).
- fonte.json: cerca de 45 campos (21 autores na ordem, 15 instituições, veículo, identificadores, licença, páginas e figuras).
- Saldo: 10 erros ou imprecisões corrigidos, 2 suavizações, 2 acréscimos de completude (além da oração restaurada no item 3), nenhum contexto externo acrescentado, 2 correções de metadados. Nenhum número central da fonte estava trocado (0,93; 10⁻⁶; 4,4 × 10⁻⁸; 6.240 K; 8.025 K; 0,47 e −0,04 dex; 22%, 24% e 20% conferem). Os erros mais graves: a posição de Chen e colegas (2023) amolecida para "argumento contra", quando o artigo diz que eles a interpretaram como descartando as flutuações em Mrk 71; a "versão aceita pelos autores", quando é a versão dos autores aceita pela revista; e um corte na citação sobre galáxias distantes que suprimia a oração principal do original.
- Validadores, depois das correções: materia APROVADO (5.760 palavras, 44 parágrafos, 6 figuras no texto, 0 erro, 0 aviso); editorial APROVADO; figuras APROVADO; fonte APROVADO. estimativa_palavras regravada com 5760.

## 2. Correções (como estava → como ficou)

Os parágrafos seguem a numeração final, que é a mesma de antes (nenhum parágrafo foi dividido); os marcadores de figura não contam.

Erros e imprecisões

1. Debate sobre Mrk 71 (parágrafo 37). Estava: «e o grupo viu nisso um argumento contra as flutuações naquele objeto». Ficou: «e o grupo interpretou isso como um resultado que descartava as flutuações de temperatura naquele objeto». Motivo: o artigo diz que Chen et al. (2023) «interpreted as ruling out temperature fluctuation in that object»; "argumento contra" enfraquecia a posição contestada e desequilibrava o debate. p. 9.
2. Versão do arXiv (parágrafo 3). Estava: «A versão aceita pelos autores foi enviada ao repositório arXiv em 29 de outubro». Ficou: «A versão dos autores, já aceita pela revista, foi enviada ao repositório arXiv em 29 de outubro». Motivo: é o manuscrito dos autores aceito pelo ApJ (campo Comments do registro: «Accepted to ApJ»; PDF: «Draft version October 30, 2026»), não um texto "aceito pelos autores". Registro do arXiv; p. 1.
3. Galáxias do meio-dia cósmico e da reionização (parágrafo 41). Estava: a citação «podem diferir substancialmente das que existem em galáxias do meio-dia cósmico ou da época da reionização», escrevem. Ficou: a mesma citação, seguida de «mas o efeito delas sobre os mecanismos de emissão é o mesmo, hoje ignorado nas medidas de metalicidade de galáxias inteiras feitas com linhas de colisão». Motivo: a frase original é concessiva («While the magnitudes [...] may differ substantially [...], their impact on the emission mechanisms constrained here is the same one that is currently ignored in galaxy-scale CEL-based metallicity measurements»); o corte deixava só a concessão e invertia a ênfase dos autores. p. 10.
4. Critério de sinal das linhas fortes (parágrafo 23). Estava: «e as linhas fortes de colisão e do hidrogênio, de cinco vezes» (como exigência). Ficou: «e as linhas fortes de colisão e do hidrogênio usadas no estudo têm sinal mais de cinco vezes maior que o ruído». Motivo: o artigo descreve, não exige: «All strong CELs and HI lines used in this study have a S/N > 5». p. 3.
5. Atribuição sobre a zona habitável galáctica (parágrafo 42). Estava: «Uma escala de abundâncias enviesada mudaria, nas palavras do artigo, “nossas expectativas [...]”». Ficou: «Por esse caminho, diz o artigo, a metalicidade desloca “nossas expectativas [...]”». Motivo: no original é a metalicidade, pelas implicações para os modelos da zona habitável galáctica, que está «shifting our expectations of where and when a galaxy like the Milky Way, is most likely to form life-hosting planets like Earth»; o artigo não diz com essas palavras que uma escala enviesada mudaria as expectativas. A citação em si não mudou. p. 2.
6. Fator da Figura 3 (parágrafo 26). Estava: «cerca de 0,6 dex abaixo, valor lido no gráfico pela reportagem, um fator de quase quatro». Ficou: «[...] um fator da ordem de quatro». Motivo: a leitura refeita da reta de t² = 0,10 dá cerca de 0,64 dex abaixo da diagonal, um fator de cerca de 4,4 (10^0,64), acima de quatro; "quase quatro" só vale para 0,60 dex exatos. p. 6 (Figura 3).
7. Escalas de cor da Figura 5 (parágrafo 30). Estava: «As escalas de cor vão de 7.200 a 8.800 kelvins [...] e de 5.600 a 7.200 kelvins para a híbrida». Ficou: «As escalas de cor trazem marcas de 7.200 a 8.800 kelvins [...] e de 5.600 a 7.200 kelvins para a híbrida». Motivo: os números são as marcas das barras; as barras se estendem um pouco além delas (cerca de 200 K de cada lado, pela leitura da imagem). p. 7 (Figura 5).
8. Autoria (parágrafo 2). Estava: «Liderados por Amrita Singh, da Universidade do Chile, 21 pesquisadores mapearam». Ficou: «Uma equipe de 21 pesquisadores liderada por Amrita Singh, da Universidade do Chile, mapeou». Motivo: a construção anterior podia ser lida como 21 pessoas além de Singh; são 21 autores com ela. p. 1.
9. "Por oito décadas, essa luz" (parágrafo 44). Estava: «Por oito décadas, essa luz foi lida por dois métodos que não se entendiam». Ficou: «Por mais de oito décadas, a luz de nebulosas como essa foi lida por dois métodos que não se entendiam». Motivo: a discrepância de «more than 80 years» vale para regiões ionizadas em geral, desde Wyse (1942), e não para a luz da Lagoa em particular; e são «mais de» 80 anos. p. 1 e 2.

10. "Sigla" (parágrafo 5). Estava: «é uma região H II, sigla do hidrogênio ionizado». Ficou: «[...] notação do hidrogênio ionizado». Motivo: "H II" é notação espectroscópica (elemento e algarismo romano), não sigla; o parágrafo 6 explica a mesma notação para [O III]. Contexto, confiança alta.

Suavização

11. Limitações (parágrafo 36). Estava: «Há outros limites, e o próprio artigo os registra». Ficou: «Há outros limites, alguns registrados pelo próprio artigo». Motivo: o artigo registra a restrição à região central (p. 3), os vieses da temperatura híbrida (p. 8) e o indício de T0 maior nos anéis externos (p. 8), mas a dependência do modelo, o fato de T0 e t² virem de ajuste e a ausência de mecanismo para as flutuações são leitura da reportagem (corretas, mas não declaradas como limites pelos autores).
12. Conta da reportagem (parágrafo 16). Estava: «e 200 deles somam pouco mais de um décimo do diâmetro aparente da Lua cheia». Ficou: «e 200 deles somam, pelas contas da reportagem, pouco mais de um décimo [...]». Motivo: a comparação não está na fonte; ganhou a marca de conta da redação. Conta na seção 5.

Completude

13. Conclusão da seção de resultados (parágrafo 35). Acrescentado, depois da frase sobre o resumo: «Nos resultados, escrevem que os achados estabelecem essas inomogeneidades de temperatura como a origem dominante da discrepância na Lagoa e que modelar juntos os efeitos das flutuações em vários diagnósticos é o caminho mais confiável para medir temperatura e abundância sem viés». Motivo: «These findings establish that temperature inhomogeneities as the dominant origin of the abundance discrepancy in M8. They further demonstrate that jointly modeling the effects of temperature fluctuations across multiple diagnostics is the most reliable path to obtain unbiased temperature and abundance measurements»; a segunda conclusão, metodológica, faltava, e a primeira mostra que a formulação forte não está só no resumo. p. 9.
14. Número da revista (parágrafo 3). Estava: «no volume 1013, como artigo 239». Ficou: «no volume 1013, número 2, como artigo 239». Motivo: dado do registro da Crossref (issue "2").

Contexto externo acrescentado

Nenhum.

Metadados

15. figuras.json, legendas de fig02, fig04 e fig06. Estava: «cada cor corresponde a uma amplitude de flutuação t²» (fig02); «cresce em linha reta com a amplitude das flutuações t²» (fig04); «converte ΔTe em amplitude t²» (fig06). Ficou: «um valor do parâmetro de flutuação t²»; «com o parâmetro das flutuações t² (o quadrado da amplitude relativa)»; «converte ΔTe no parâmetro de flutuação t²». Motivo: t² é a variância relativa (p. 4, eq. 3), «the corresponding temperature fluctuation parameter, t2» na legenda da Figura 6 (p. 8), e a conclusão 2 diz que ΔTe cresce «with the square of the amplitude of the temperature fluctuations (t2)» (p. 10); a amplitude é √t² (22%, p. 8).
16. editorial.json: estimativa_palavras de 5660 para 5760, o número do validador depois dos acréscimos.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (conhecimento consolidado, conferido de memória contra referências-padrão; os dois itens marcados com asterisco foram conferidos também por busca na web):

- Sagitário na direção do centro da Galáxia, alta no céu das noites de inverno no Brasil; a Lagoa visível a olho nu sob céu escuro (coerente com a magnitude aparente 6,0 da Tabela 1 do companheiro) (parágrafos 1 e 44).
- Catálogo de Charles Messier, do século XVIII; M8 é o oitavo objeto (parágrafo 5).
- Notação H II, O²⁺/[O III], colchetes para linhas proibidas; 1 ångström = 10⁻¹⁰ m; Hβ em 4.861 Å; multiplete O II V1 nasce da recombinação do O²⁺ (parágrafos 5, 6, 9).
- William Huggins viu as linhas verdes do "nebúlio" em 1864, e Ira Bowen as identificou em 1927 como linhas proibidas do oxigênio duas vezes ionizado (Nature 120, 473)* (parágrafo 7).
- Excitação por colisão com fator de Boltzmann; recombinação em cascata (parágrafos 8 e 9; coerente com as eqs. 4 a 7 da p. 4).
- Escala 12 + log(O/H); valor solar 8,69 (Asplund et al. 2009), cerca de cinco oxigênios por 10.000 hidrogênios; analogia com a escala de magnitude dos terremotos (parágrafo 11).
- Manuel Peimbert, astrônomo mexicano (o artigo cita só "Peimbert, M. 1967") (parágrafo 13).
- SDSS em operação desde 2000 no Observatório Apache Point, Novo México (o artigo confirma os telescópios em Apache Point e Las Campanas, p. 11); Las Campanas nos Andes chilenos, na borda sul do Atacama (parágrafo 17).
- Telescópio de 16,1 cm comparável a um bom telescópio amador; Lua cheia com cerca de 30 minutos de arco; parsec de 3,26 anos-luz; Proxima Centauri a 4,24 anos-luz (parágrafos 16, 18, 20).
- Spaxel como "spatial pixel"; definições de coeficiente de Pearson e de valor-p (parágrafos 18 e 31).
- O núcleo branco-azulado da Figura 1 coincide com a posição de Herschel 36 (ascensão reta cerca de 18h03m40s, 270,92°; declinação cerca de −24°22′43″)*; o companheiro marca Her 36 no centro do mosaico (parágrafo 20).
- Markarian 71 fora da Via Láctea; linhas de estrutura fina do O²⁺ no infravermelho distante quase independentes da temperatura (parágrafo 37).
- COS-Halos feito com o espectrógrafo COS do Hubble; definições de meio circungaláctico e intergaláctico (parágrafo 39).
- JWST lançado em 25 de dezembro de 2021 (NASA, ESA e CSA); z ≈ 10 corresponde a cerca de meio bilhão de anos depois do Big Bang (parágrafo 40).
- Meio-dia cósmico há cerca de 10 bilhões de anos; definição de reionização (parágrafo 41).
- Ideia da zona habitável galáctica (Lineweaver et al. 2004, citado pelo artigo) (parágrafo 42).
- Nuvens de Magalhães visíveis a olho nu no hemisfério sul; oxigênio produzido em estrelas de grande massa (parágrafos 43 e 44).

Confiança média (inferência da redação coerente com a fonte):

- «Em gás frio, a emissão auroral é ainda mais sensível a cada grau de diferença» (parágrafo 28): decorre da eq. 6 (a sensibilidade logarítmica 61.170/T − 0,12 cresce quando T cai) e do termo 91.300/T0 da eq. 9, mas o artigo não escreve a frase.
- «Até aqui, o modelo repete o que a literatura já estabelecera, e os autores reconhecem isso» (parágrafo 27): os autores dizem isso explicitamente só para a relação entre ADF e t² («As it has been long established in the literature», p. 6); para o viés da temperatura das CELs, citam Peimbert (1967) e Méndez-Delgado et al. (2023) na p. 2.

## 4. Pendências para o editor humano

1. Versão conferida: a versão aceita dos autores no arXiv (v1). A diagramação do The Astrophysical Journal não foi aberta (o IOPscience pede verificação antirrobô e não foi tentado). A imagem do post sugere pequena diferença na Figura 1 da revista (eixo de ascensão reta até 270, contra 270,4 no PDF do arXiv).
2. Comunicado não conferido com o original: as falas de Singh, Blanc e Kollmeier, os cargos (estudante de pós-graduação; diretor do Observatório Las Campanas; diretora do SDSS), os "três anos" de coleta e os "milhões de pontos" do LVM-I, a distância de "cerca de 4.000 anos-luz" e o plano de observar as Nuvens de Magalhães vêm do texto republicado pelo Astrobiology.com. Segundo a ficha, o EurekAlert bloqueia acesso automatizado e o sdss.org foi recusado pelo proxy. A data do comunicado não foi escrita.
3. Valores lidos em gráficos, todos apresentados no texto como leitura aproximada: cerca de 8.000 K na Figura 2 (confirmado pela eq. 9: 8.029 K); cerca de 0,6 dex na Figura 3 (a leitura desta checagem dá cerca de 0,64 dex; o T0 adotado nessa figura não é informado); cerca de 3.200 K na Figura 4 (eqs. 9 e 10: de 3.179 a 3.268 K); ADF de cerca de 1,35 e 0,3 dex na Figura 4; as marcas das barras de cor da Figura 5.
4. Inconsistências da fonte (registradas, não resolvidas): grade do modelo descrita com T0 de 5.000 a 12.000 K (p. 5), mas as Figuras 2 e 4 trazem curvas de 4.000 K; valor-p das medidas resolvidas (10⁻⁶) maior que o dos anéis (4,4 × 10⁻⁸), apesar de haver muito mais spaxels; «6364 ± 49» e «T0 = 6000» sem unidade (p. 7 e 8), e a matéria escreve "kelvins" em 6.364 ± 49 por inferência; legendas das Figuras 2 a 4 citam painéis (a) e (b) sem rótulo; resumo com «unequivocal evidence» e discussão com «the most direct observational evidence to date»; o resumo apresenta como «first» as observações IFU que vêm do artigo de abril; Herschel 36 é «O7.5+» na p. 3 e «O7.5» no companheiro; o companheiro fala em 17.492 fibras (legenda da Figura 1 e conjunto final) e em 17.540 espectros antes da máscara de estrelas.
5. Estágio de publicação: publicado (Crossref: edição de 20 de dezembro de 2026, online em 21 de dezembro). O registro do arXiv ainda não traz referência de revista nem DOI do periódico; pode ser atualizado.
6. Licença e direitos das figuras: as seis figuras vêm do PDF do arXiv, sob CC BY 4.0; a Crossref registra a mesma licença para a versão publicada. Crédito conforme a ficha.
7. Inferências da redação a conferir, se o editor quiser: as duas da seção 3 (confiança média); as contas com as emissividades do artigo nos parágrafos 14 e 15 (pipoca), refeitas e corretas; a leitura de que o resultado depende do modelo (parágrafo 36), que é da reportagem.
8. Contexto confirmado só por resumo de busca na web: o ano e a revista do trabalho de Bowen (1927, Nature 120, 473) e a posição de Herschel 36. As páginas não foram abertas.
9. Endereços que não abriram: nenhum endereço novo foi tentado nesta checagem. Ficam os da ficha: IOPscience (antirrobô), EurekAlert (bloqueio do próprio site) e sdss.org (recusado pelo proxy).

## 5. Contas refeitas

1. 6.240 K em Celsius (parágrafo 2): 6.240 − 273,15 = 5.966,85 °C, "perto de 5.970 graus Celsius". Confere.
2. Dex em fator (parágrafos 2, 11 e 34): 10^0,47 = 2,951 ("cerca de 2,95", "quase 3"); 10^−0,04 = 0,912 ("cerca de 0,91", "próximo de 1"). Confere.
3. Ordens de grandeza (parágrafo 10): 3 a 4 ordens = 10³ a 10⁴, "de mil a dez mil vezes". Confere.
4. Anos (parágrafo 10): 2026 − 1942 = 84 anos, compatível com «more than 80 years». Confere.
5. Oxigênio solar (parágrafo 11): 10^(8,69 − 12) = 10^−3,31 = 4,9 × 10⁻⁴, ou 4,9 oxigênios por 10.000 hidrogênios, "uns cinco". Confere.
6. Linha de 4.363 Å, pipoca (parágrafo 14): ε4363 ∝ T^−0,12 exp(−61.170/T); razão entre 7.200 K e 4.800 K = 1,5^−0,12 × exp(61.170/4.800 − 61.170/7.200) = 0,9525 × exp(12,744 − 8,496) = 0,9525 × 69,97 = 66,6, "cerca de 67 vezes". 7.200 = 1,2 × 6.000 e 4.800 = 0,8 × 6.000, "20% acima e abaixo". Confere.
7. Linhas de 4.959/5.007 Å (parágrafo 14): ε4959 ∝ T^−0,34 exp(−29.160/T); razão = 1,5^−0,34 × exp(29.160/4.800 − 29.160/7.200) = 0,8711 × exp(6,075 − 4,050) = 0,8711 × 7,576 = 6,60, "cerca de 6,6 vezes". Confere.
8. Recombinação (parágrafo 15): εV1 ∝ T^−0,85, razão entre 4.800 K e 7.200 K = 1,5^0,85 = 1,411, "cerca de 1,4 vez"; Hβ ∝ T^−0,86, 1,5^0,86 = 1,417; a razão V1/Hβ muda 0,4%. Confere.
9. 200 segundos de arco (parágrafo 16): 1″ = 1/3.600 de grau; 200″ = 3,33′; Lua cheia com cerca de 31′ (1.865″); 200/1.865 = 0,107, "pouco mais de um décimo". Confere.
10. Campo do LVM (parágrafo 18): 30,2′ contra 29,3′ a 34,1′ da Lua cheia (média de cerca de 31′), "quase o tamanho aparente da Lua cheia". Confere.
11. Spaxel (parágrafo 20): 35,3″/206.265 × 1.250 pc = 0,214 pc, "0,21 parsec" (o artigo diz 0,21 pc por spaxel, p. 3); 0,214 × 3,2616 = 0,70 ano-luz, "uns 0,7 ano-luz"; 0,70/4,24 = 0,165, "um sexto" da distância até Proxima Centauri. Confere.
12. Distância (parágrafos 20 e 44): 1.250 pc × 3,2616 = 4.077 anos-luz, "cerca de 4.080"; a luz viaja há cerca de 4.000 anos. Confere.
13. Anel de 1′ (parágrafo 23): 60″/206.265 × 1.250 = 0,364 pc (o artigo diz 0,36 pc, p. 3); 0,364 × 3,2616 = 1,19 ano-luz, "cerca de 1,2". Confere.
14. Raio de 17′ (parágrafo 30): 1.020″/206.265 × 1.250 = 6,18 pc, "cerca de 6,2 parsecs"; 6,18 × 3,2616 = 20,2 anos-luz, "20 anos-luz". Confere.
15. Temperatura das CELs no modelo (parágrafo 26): eq. 9 com T0 = 4.000 K e t² = 0,10: 4.000 × [1 + (91.300/4.000 − 2,68) × 0,05] = 4.000 × 2,007 = 8.029 K, "cerca de 8.000 kelvins, o dobro". Pela eq. 10, a híbrida dá 4.850 K. Confere.
16. Figura 3 (parágrafo 26): a reta de t² = 0,10 passa por cerca de 8,86 quando a abundância verdadeira é 9,5, cerca de 0,64 dex abaixo; 10^0,60 = 3,98 e 10^0,64 = 4,4. Corrigido para "da ordem de quatro" (item 6 da seção 2).
17. ΔTe no modelo (parágrafo 27 e legenda de fig04): pelas eqs. 9 e 10, ΔTe = (t²/2) × [62.140 + 0,415 T0 − 0,415 T0/(29.160/T0 + 0,415)]; com t² = 0,10, T0 = 4.000 K dá 3.179 K e T0 = 12.000 K dá 3.268 K, "cerca de 3.200 kelvins". Em T0 = 6.000 K e t² = 0,05, 1.604 K. Confere.
18. ADF na Figura 4 (parágrafo 28): leitura de cerca de 1,35 dex (T0 = 4.000 K) e cerca de 0,29 dex (T0 = 12.000 K) em t² = 0,10. Confere com o texto ("cerca de 1,35" e "cerca de 0,3").
19. Diferença de temperaturas (parágrafo 33): 8.025 − 6.240 = 1.785 K (o artigo diz «∼ 1800 K», p. 8); 8.025/6.240 = 1,286, 28,6% acima, "quase 30%"; 6.364 − 6.240 = 124 K, dentro da incerteza de +310/−360 K. Confere.
20. Amplitudes (parágrafo 33): √0,050 = 0,224; √0,056 = 0,237; √0,043 = 0,207, coerentes com 22 ± 1%, 24 ± 0,4% e 20 ± 3% (p. 8). Confere.
21. Variação típica em kelvins (parágrafo 34): 0,22 × 6.240 = 1.373 K, "uns 1.370 kelvins" (com √0,050 exato, 1.395 K). Confere.
22. Valor-p (parágrafo 31): 10⁻⁶ = 1/1.000.000, "uma em um milhão". Confere.
23. Comprimento de onda (parágrafo 6): 5.007 Å = 500,7 nm, "perto de 500 nanômetros". Confere.
24. Desvio para o vermelho (parágrafo 40): com a cosmologia-padrão, z ≈ 10 corresponde a cerca de 0,47 bilhão de anos depois do Big Bang, "cerca de meio bilhão". Confere (contexto).

## 6. Figuras

Todas as seis figuras do PDF entram, na ordem, com o crédito «Crédito: Singh et al. (2026), The Astrophysical Journal, arXiv:2610.40045 · CC BY 4.0». As legendas originais em figuras.json conferem palavra por palavra com o PDF, e as páginas (4, 5, 6, 6, 7 e 8) estão certas. Nenhuma legenda em português cita outra figura pelo número do artigo.

- fig01 (Figura 1, p. 4): mosaico de 10 hexágonos com [S II] em vermelho, Hβ em verde e [O III] em azul, barra de 1 pc, pontos pretos mascarados e retângulo cinza. Legenda e texto alternativo conferem com a imagem e com a legenda original. Sem mudança. Marcador depois do parágrafo 19 (observações do LVM) e antes do parágrafo 20, que descreve o mosaico. Posição correta.
- fig02 (Figura 2, p. 5): T_e^CEL e T_e^RLs/CEL contra T0 (4.000 a 12.000 K), seis valores de t² e linha 1:1. Legenda confere; trocada "amplitude de flutuação t²" por "valor do parâmetro de flutuação t²". Marcador depois do parágrafo 25 (modelo) e antes do parágrafo 26, que lê a figura. Posição correta.
- fig03 (Figura 3, p. 6, à esquerda): abundâncias de O²⁺ por CELs (retas abaixo da 1:1) e por RLs (sobre a 1:1), eixos de 6,5 a 9,5. Legenda e texto alternativo conferem. Sem mudança. Marcador depois do parágrafo 26, cuja segunda metade trata desta figura. Posição correta.
- fig04 (Figura 4, p. 6, à direita): ΔTe contra t² (nove retas quase sobrepostas até cerca de 3.200 K) e ADF contra t² (leque, maior para gás mais frio). Legenda confere; trocada "amplitude das flutuações t²" por "parâmetro das flutuações t² (o quadrado da amplitude relativa)". O valor de 3.200 K está marcado como lido no gráfico. Marcador depois do parágrafo 28, e os parágrafos 27 e 28 tratam da figura. Posição correta.
- fig05 (Figura 5, p. 7): seis mapas com anéis ciano; colunas e ordem dos painéis conferem com a legenda original. Legenda e texto alternativo conferem; as barras de cor têm marcas de 7,5 a 9,0, 7.200 a 8.800 K, 8,0 a 9,2, 5.600 a 7.200 K, 0,0 a 0,6 dex e 800 a 2.400 K. Sem mudança. Marcador depois do parágrafo 29 (mapas) e antes do parágrafo 30 (os seis painéis). Posição correta.
- fig06 (Figura 6, p. 8): ADF contra ΔTe, contornos cinza, quadrados coloridos pelo raio (0 a cerca de 17′), losango ciano, curvas rosa de 4.000 a 12.000 K, eixo de cima com t² para T0 = 6.000 K. Legenda confere (os percentuais 50%, 75% e 90% vêm do texto da p. 7); trocada "converte ΔTe em amplitude t²" por "converte ΔTe no parâmetro de flutuação t²". Marcador depois do parágrafo 31 (correlação) e antes do parágrafo 32, que descreve o gráfico. Posição correta.

## 7. Rodadas finais

Auditoria final feita em 27 de dezembro de 2026, contra o mesmo PDF (arXiv:2610.40045v1), o artigo companheiro e o resumo da visão técnica do LVM usados na checagem.

Numeração e contagens. Os números de parágrafo e as contagens das seções 1 a 6 (5.760 palavras, 44 parágrafos) são os da versão conferida na checagem. A revisão de texto não dividiu nem juntou parágrafos, e a numeração continua valendo para a versão final (os marcadores de figura não contam). As contagens finais estão na linha "Estado final", no fim desta seção.

O que a revisão de texto mudou. Reescreveu frases nos 44 parágrafos e levou a reportagem de 5.760 para 5.979 palavras. As mudanças foram de quatro tipos:

- explicações curtas acrescentadas: íon (parágrafo 6), temperatura eletrônica (8), multiplete (9), logaritmo decimal e o 12 da escala (11), nucleossíntese (12), plasma e linha de visada (13), emissividade (14), preprint (17), ângulo de posição (19), margem de incerteza (21), ruído (23), letra delta (27), fluxos (37), metalicidade (38) e dureza da radiação (41);
- trechos reordenados: García-Rojas e colegas (2007) antes de Mesa-Delgado e colegas (2008) (16), detalhes da unidade de campo integral (18), parsec e distância (20), definição do coeficiente de Pearson antes dos valores (31) e data de lançamento do JWST (40);
- verbos de atribuição trocados ("escrevem" por "afirmam", "explicam", "resumem", "observam", "alertam" e "ponderam"), sem mudar quem diz o quê;
- "cerca de" retirado ou trocado em alguns números: "quase 67 vezes" e "6,6 vezes" (14), "pouco mais de 1,4 vez" (15), "2,95 vezes mais" (11), "0,3 dex" (28), "a curva de 6.000 kelvins" (32) e "de quase 3 para 0,91" (34).

Resultado da conferência dessas frases. O diff palavra a palavra foi lido inteiro, e cada trecho alterado com número, unidade, nome, data, citação, relação de causa ou grau de certeza foi relido contra a fonte. Os números conferem com as contas da seção 5 (66,6 vezes, "quase 67"; 6,60; 1,411, "pouco mais de 1,4"; 2,951; 0,29 dex lido no gráfico, "0,3"; 0,698 ano-luz, "quase 0,7"; 1,19 ano-luz, "quase 1,2"). Datas e nomes não mudaram. As citações com verbo novo continuam fiéis ao original (p. 2, 5, 6, 7, 9 e 10). Quatro frases tinham mudado de sentido ou perdido precisão e foram corrigidas:

1. Divulgação (parágrafo 3). A revisão escreveu: «O resultado chegou ao público num comunicado do SDSS». Ficou: «O resultado também foi divulgado num comunicado do SDSS», como na versão checada. Motivo: o resultado já era público desde o envio ao arXiv, em 29 de outubro, e a publicação na revista; o comunicado não foi a primeira divulgação.
2. Brilho (parágrafo 10). A revisão escreveu: «Só as regiões H II mais luminosas e próximas». Ficou: «mais brilhantes e próximas». Motivo: o artigo fala em «the brightest and nearest H II regions» (p. 2), isto é, brilho aparente; "luminosas" sugere luminosidade intrínseca.
3. Conta do spaxel (parágrafo 20). A revisão escreveu: «Cada spaxel cobre 0,21 parsec, valor que o artigo também informa, ou quase 0,7 ano-luz». Ficou: «Cada spaxel cobre 0,21 parsec, como informa o artigo, ou, pelas mesmas contas, quase 0,7 ano-luz». Motivo: a revisão tirou a marca de conta da reportagem da conversão para anos-luz e da comparação com Proxima Centauri, e o "também" ficou sem referente; os 0,21 pc são do artigo (p. 3).
4. Artefato (parágrafo 29). A revisão escreveu, depois da citação «muito provavelmente um artefato associado a flutuações de temperatura mais intensas»: «isto é, uma distorção produzida pela própria medida». Ficou: «isto é, uma distorção do próprio termômetro clássico». Motivo: o artefato é do diagnóstico das linhas de colisão, pelo peso que o gás mais quente ganha no brilho dessas linhas («and their effect on the luminosity weighting of CELs toward the central region», p. 7), e não um erro de medida ou de instrumento.

Auditoria da postagem curta e do kit. Foram conferidos contra a matéria e a fonte cada número da postagem (cerca de 4.000 anos-luz, 1942, fatores de até 3, 0,47 dex, 21 pesquisadores, 16,1 centímetros, 1.801 fibras, agosto a outubro de 2023, julho de 2024, 10 apontamentos, 17.492 fibras, abril de 2026, 0,93, 6.240 K, 5.970 °C, 1.800 K, 8.025 K, 22%, −0,04 dex, 0,91, 35% a 90%), os nomes e as duas citações do artigo («o aspecto novo deste trabalho», p. 6; «resolvendo efetivamente o problema da discrepância de abundância», p. 9). As aspas são curvas, as siglas e os termos técnicos vêm explicados (dex, LVM, SDSS-V, região H II, M8, metal), a linha da revista diz "publicado", como o estágio da ficha, e o "Saiba mais" é o url_principal de fonte.json. A palavra-chave e as quatro secundárias aparecem no texto, e o briefing de imagens aponta as posições certas. No kit foram conferidos título SEO, alternativos, linha fina, meta-descrição, manchete, chamada, os três parágrafos do meta-texto e o briefing. Correções:

1. post-blog.md, lide. Estava: «o que explica uma discrepância conhecida há mais de 80 anos». Ficou: «o que explica ali uma discrepância conhecida há mais de 80 anos». Motivo: o resultado vale para a Lagoa; sem "ali", a frase podia ser lida como solução geral do problema, e os autores tratam a generalização como «a critical next step» (p. 10).
2. post-blog.md, parágrafo 11 (o primeiro depois do intertítulo). Estava: «um híbrido, que mistura linhas de recombinação e de colisão e quase não se engana». Ficou: «[...] e se engana bem menos». Motivo: a temperatura híbrida é «much less sensitive» às heterogeneidades (p. 5), mas «remains subject to measurable biases» (p. 8).
3. kit.json, meta_texto.chamada. Estava: «Por mais de 80 anos, dois métodos discordaram sobre quanto oxigênio existe nas nebulosas, e a Nebulosa da Lagoa acaba de mostrar por quê». Ficou: «[...], e na Nebulosa da Lagoa um novo estudo acaba de mostrar por quê». Motivo: a frase dava à Lagoa a explicação de todas as nebulosas; o estudo mostra a causa ali.
4. kit.json, seo.contagem_palavras de 822 para 823, depois da correção 1.

Metadados. tags_blog (editorial.json) e tags_maiusculas (kit.json) são a mesma lista de 30 itens em maiúsculas, sem repetição. estimativa_palavras foi regravada de 5.979 para 5.980, depois das correções 3 e 4 da matéria. seo.contagem_palavras (823) e seo.contagem_paragrafos (18) batem com o validador. veiculo_curto («The Astrophysical Journal») e licenca_curta («CC BY 4.0») estão presentes e são publicáveis. Os seis créditos trazem autores, ano, revista, identificador do arXiv e licença. Nenhuma legenda em português cita figura pelo número do artigo. Nenhum arquivo da pasta tem caminho de máquina ou anotação de trabalho. O apóstrofo reto de «O'Higgins», em fonte.json, faz parte do nome da universidade e não aparece na postagem.

Alterado por último sem nova conferência: nada. As nove alterações desta rodada (quatro na matéria, duas na postagem, duas no kit e uma em editorial.json) foram conferidas contra a fonte antes de gravadas, e os validadores rodaram depois delas.

Pendências: nenhuma nova; a seção 4 continua valendo.

Estado final: reportagem com 5.980 palavras, 44 parágrafos e 6 figuras; postagem com 823 palavras e 18 parágrafos no corpo e 844 palavras contando corpo, intertítulo, linha da revista e "Saiba mais"; validar.py tudo com os seis validadores (fonte, figuras, materia, editorial, kit e post) APROVADOS, com 0 erro e 0 aviso.

Revisão final da edição: seis mudanças, todas de achados confirmados. (1) post-blog.md, parágrafo das ressalvas: «e os autores lembram que as flutuações podem ser bem diferentes em galáxias distantes» → «. Em galáxias distantes, dizem os autores, as flutuações podem ter tamanho bem diferente, mas têm o mesmo efeito». Motivo: a frase ficava só com a concessão e invertia a ênfase dos autores; para eles, o tamanho («magnitudes») pode diferir em galáxias do meio-dia cósmico ou da reionização, mas o efeito sobre a emissão é o mesmo, hoje ignorado nas metalicidades de galáxias inteiras (p. 10, seção 5), como já diz a reportagem (parágrafo 41). (2) kit.json, meta_texto.chamada: «Por mais de 80 anos, dois métodos discordaram» → «Há mais de 80 anos, dois métodos discordam». Motivo: o pretérito dava a disputa por encerrada em geral; o artigo a trata como situação que continua («for more than 80 years», p. 1) e resolve só a da M8 («a critical next step», p. 10). (3) figuras.json, legenda_pt: «T0» → «T₀» (uma vez) e «ΔTe» → «ΔTₑ» (cinco vezes). Motivo: a notação das legendas passa a bater com a da reportagem e com o subscrito do PDF (Figuras 2, 4, 5 e 6, p. 5 a 8); legenda_original ficou como está. (4) fonte.json: acrescentado titulo_astrobiology, «Astrochemistry: New Map Solves Old Mystery». Motivo: é o título do post do Astrobiology.com, que republica o comunicado do SDSS, e sem ele a linha "Pauta" do rodapé atribuía ao post o título do artigo (formatos.md, campo titulo_astrobiology). (5) kit.json, seo.alternativos, de 89 e 99 caracteres para «Bolsões quentes explicam enigma de mais de 80 anos na Nebulosa da Lagoa» (71) e «Mapa do SDSS-V e modelo praticamente igualam medidas de oxigênio na Lagoa» (73). Motivo: os alternativos substituem o título SEO e ficam na faixa de 55 a 75 caracteres do prompt 03; o primeiro mantém a palavra-chave e o "mais de 80 anos" da manchete, e o segundo mantém o modelo e o "praticamente" (de 0,47 para −0,04 ± 0,02 dex, p. 9). (6) kit.json, seo.contagem_palavras de 823 para 827, depois da troca 1. Nenhum achado confirmado ficou de fora. As páginas geradas (index.html e kit.html da matéria e a página única) precisam ser remontadas para mostrar as trocas.

Estado final: reportagem com 5.980 palavras, 44 parágrafos e 6 figuras; postagem com 827 palavras e 18 parágrafos no corpo e 848 palavras contando corpo, intertítulo, linha da revista e "Saiba mais"; validar.py tudo com os seis validadores (fonte, figuras, materia, editorial, kit e post) APROVADOS, com 0 erro e 0 aviso.

Revisão final da edição: a coordenação, depois da rodada de aplicação, em figuras.json, a primeira frase do texto alternativo da fig01 (57 palavras) e a segunda frase da legenda em português da fig04 (55 palavras) viraram duas cada, acima do teto de 50; a legenda da fig04 continua com 100 palavras; sem mudança de conteúdo.

Estado final: reportagem com 5.980 palavras, 44 parágrafos e 6 figuras; postagem com 827 palavras e 18 parágrafos no corpo e 848 palavras contando corpo, intertítulo, linha da revista e "Saiba mais"; validar.py tudo com os seis validadores (fonte, figuras, materia, editorial, kit e post) APROVADOS, com 0 erro e 0 aviso.
