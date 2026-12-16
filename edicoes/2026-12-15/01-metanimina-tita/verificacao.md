# VERIFICAÇÃO — matéria 01 (metanimina detectada em Titã pelo ALMA) · edição de 15 de dezembro de 2026

Checagem adversarial feita em 16 de dezembro de 2026 contra o PDF de 23 páginas do artigo de Thelen et al., "Detection of CH2NH on Titan" (arXiv:2611.19063v1, "Draft version November 17, 2026", com Tabelas 1 a 3, Figuras 1 a 6 e Apêndices A e B), contra a página de resumo do arXiv, contra o comunicado da NRAO "Stepping Stone to Amino Acids Discovered on Titan" (14 de dezembro de 2026) reproduzido pelo Astrobiology.com, contra as sete imagens entregues e contra a ficha de apuração da edição; "p. N" é a página N do PDF do artigo (quando a fonte é outra, ela vem nomeada), e "§N" é o N-ésimo parágrafo de texto da matéria já corrigida, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 400 afirmações conferidas (cerca de 300 números, unidades, incertezas e datas, mais nomes, afiliações, instrumentos, instituições, atribuições, relações de causa e efeito e os 34 trechos entre aspas).
- figuras.json: 7 legendas comparadas com a legenda original e com a imagem aberta (cerca de 60 afirmações, incluindo crédito, página e rótulo original de cada figura) e 7 marcadores conferidos.
- editorial.json e fonte.json: cerca de 45 afirmações (título, linha fina, chamada, fontes, 15 autores, 11 afiliações, identificadores, estágio, licença, número de páginas e de figuras).
- Total aproximado: 505 afirmações.
- Saldo: 12 erros ou imprecisões corrigidos (9 no texto, 2 em legendas, 1 na linha fina), 8 suavizações, 6 acréscimos de completude, 1 contexto externo acrescentado (item 27) e 1 metadado regravado. Nenhum parágrafo precisou ser dividido.
- Todas as citações diretas conferem com frases existentes no artigo ou no comunicado da NRAO, sem condição suprimida; as falas de Thelen estão atribuídas ao comunicado.
- Validadores, depois das correções: `validar.py materia` APROVADO (5.882 palavras, 45 parágrafos, 7 figuras no texto, maior parágrafo com 164 palavras); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO; `validar.py fonte` APROVADO. A estimativa de palavras de editorial.json foi regravada com o número do validador (5.882).

## 2. Correções (como estava → como ficou)

Erros e imprecisões

1. §1. Estava: "miraram, em sessões de quase cinquenta minutos, um ponto de luz". Ficou: "miraram, por quase cinquenta minutos de integração em cada sessão, um ponto de luz". Motivo: a Tabela 1 dá o tempo de integração (2.994 e 2.996 segundos), não a duração das sessões, que incluem calibradores (p. 4).
2. §2. Estava: "entre 0,1 e 1 parte por bilhão na mesosfera da lua, acima de 400 quilômetros de altitude". Ficou: "entre 0,1 e 1 parte por bilhão na baixa mesosfera da lua, a partir de uns 400 quilômetros de altitude". Motivo: a faixa de 0,1 a 1 ppb vale na baixa mesosfera (">400 km; <0.01 mbar"); acima dela a abundância cresce até cerca de 10 ppm perto de 1.000 km; "acima de 400 km" sugeria a mesma faixa em toda a coluna (p. 9).
3. §5. Estava: "um degrau discreto perto de 245,13 GHz". Ficou: "um pico baixo e discreto perto de 245,13 GHz". Motivo: no quadro roxo da Figura 1 a linha da metanimina é um pico estreito, não um degrau (Figura 1, p. 5).
4. §14. Estava: "uma moeda de um real, de 27 milímetros, a uns 6 ou 7 quilômetros". Ficou: "uma moeda de um real, de 27 milímetros, vista de 5,6 a 7 quilômetros de distância". Motivo: refeita a conta (seção 5, item 4), 1 segundo de arco corresponde a 5,6 km e 0,8 segundo a 7,0 km (p. 4 para o tamanho de Titã).
5. §17. Estava: "e suavizar a calibração em intervalos de 10 a 30 canais deu “ganhos modestos”". Ficou: "e uma pequena mudança no procedimento, que ampliou para 10 a 30 canais os intervalos de suavização na calibração da resposta do instrumento em cada frequência, a chamada banda passante, deu “ganhos modestos”". Motivo: o artigo fala em modificação do procedimento padrão para aumentar os intervalos de suavização da calibração de banda passante, não em suavizar a calibração inteira (p. 5).
6. §18. Estava: "O HC₃N se concentra perto do polo sul, então no inverno, estação que em Titã dura uns sete anos terrestres." Ficou: "O HC₃N se concentra perto do polo sul, que o artigo trata como o polo de inverno na época das observações; em Titã, cada estação dura uns sete anos terrestres." Motivo: "polo de inverno" é a caracterização do artigo (p. 17); o mapa do HC₃N vem do P2 (dezembro de 2025 e abril de 2026), posterior ao equinócio de Saturno de 6 de maio de 2025, que encerra o inverno astronômico do sul; a afirmação ficou atribuída (ver pendência 5).
7. §26. Estava: "Com a população da Terra perto de 8,2 bilhões de pessoas". Ficou: "Com a população da Terra acima de 8,2 bilhões de pessoas". Motivo: em dezembro de 2026 a população mundial já passa de 8,2 bilhões; a conta de "umas oito pessoas" se mantém (seção 5, item 12).
8. §29. Estava: "tem como vizinha, a 2 megahertz, uma transição da propionitrila" e "duas outras bandas do gás, em 317,616 e 317,796 GHz, aparecem limpas". Ficou: "a cerca de 2 megahertz" e "aparecem sem a metanimina por perto". Motivo: a Tabela 3 dá as frequências com três casas decimais em GHz, de modo que a distância de 2 MHz é arredondada (p. 17); e as bandas do propano no P2/SPW1 dividem a janela com linhas de variantes do HC₃N com carbono-13 (a de 317,783 GHz fica a 13 MHz da banda de 317,796), modeladas juntas (Figura 2B, p. 8; Tabela 3, p. 17).
9. §31. Estava: "Reações bem mais lentas juntam dois radicais H₂CN". Ficou: "Com produção bem menor, outras reações juntam dois radicais H₂CN". Motivo: o artigo fala em "much lower production rates", não em reações mais lentas (p. 12).
10. §37. Estava: "Nesses ambientes frios" e "Aminoácidos já foram achados no meteorito de Murchison, caído na Austrália em 1969, no cometa 67P/Churyumov-Gerasimenko e em amostras do asteroide Bennu [...], mas ainda não foram detectados de forma definitiva no espaço interestelar." Ficou: "Nesses ambientes, relativamente frios" e "Aminoácidos já foram achados no meteorito de Murchison, caído na Austrália em 1969, e em amostras do asteroide Bennu [...], e a glicina apareceu no cometa 67P/Churyumov-Gerasimenko, estudado pela sonda europeia Rosetta, mas nenhum aminoácido foi detectado de forma definitiva no espaço interestelar." Motivo: o artigo diz "(relatively) low-temperature environments" (p. 13); no cometa 67P o aminoácido detectado foi a glicina (Altwegg et al., 2016, citado na p. 14).
11. figuras.json, fig04. Estava: "A elipse hachurada indica o tamanho do feixe do ALMA, comparável ao de Titã" e "concentrado perto do polo sul, em inverno". Ficou: "do porte do disco de Titã ou maior" e "concentrado perto do polo sul, que o artigo chama de polo de inverno". Motivo: os mapas usam ponderação "natural", com feixe maior que o de Briggs; no painel A a elipse passa de 7.000 km de eixo maior, contra um disco de cerca de 5.150 km (Figura 4, p. 18); a segunda mudança segue o item 6.
12. editorial.json, linha_fina. Estava: "e sugerem que os modelos superestimam os raios cósmicos". Ficou: "e indicam que os modelos exageram a produção da molécula por raios cósmicos". Motivo: o que está superestimado é a formação de CH₂NH pela química dos raios cósmicos, não os raios cósmicos ("the formation of CH2NH through GCR chemistry is over-predicted in the current models", p. 12).

Suavização

13. §4. Estava: "Três picos nas posições previstas, em dois programas e em duas faixas do espectro, sustentam a palavra “definitiva” usada pelos autores." Ficou: "Na leitura da reportagem, são os três picos nas posições previstas, [...] que sustentam a palavra “definitiva” usada pelos autores." Motivo: o artigo não explica por que chama a detecção de definitiva; a ligação é da redação (p. 1, 4 e 6).
14. §9. Estava: "O INMS contava muitos íons de massa 30". Ficou: "O INMS registrava íons de massa 30". Motivo: o artigo fala em contagens de m/z = 30, sem quantificar (p. 11–12).
15. §21. Estava: "Os dados se mostraram mais sensíveis entre 100 e 450 quilômetros." Ficou: "As margens foram apertadas entre 100 e 450 quilômetros, faixa em que esses dados são mais sensíveis à temperatura, segundo um trabalho do grupo de 2018." Motivo: a faixa de sensibilidade vem de Thelen et al. (2018), citada pelo artigo, não de um resultado novo (p. 7).
16. §28. Estava: "o metilcianoacetileno tem coluna igual à da metanimina ou com metade desse valor". Ficou: "pode ter coluna igual". Motivo: o artigo diz "CH2NH may be at similar or ∼2× the column density of CH3C3N" (p. 11).
17. §35. Estava: "Com alta afinidade por prótons". Ficou: "Com afinidade relativamente alta por prótons". Motivo: "relatively high proton affinity" (p. 13).
18. §37. Estava: "e a rota proposta para a glicina começa pela metanimina". Ficou: "e uma das rotas propostas para a glicina começa pela metanimina". Motivo: o artigo descreve uma rota prevista para o meio interestelar, não a única (p. 14).
19. §39. Estava: "É essa comparação, feita com a razão e restrita a uma altitude, que o comunicado resume". Ficou: "Ao que tudo indica, é essa comparação, [...] que o comunicado resume". Motivo: a correspondência entre a frase do comunicado e a razão CH₂NH/HCN do artigo é inferência da redação (comunicado; p. 14).
20. §44. Estava: "a abundância medida servirá para calibrar a química dos raios cósmicos nos modelos e prever moléculas aparentadas". Ficou: "a abundância medida pode ajudar, em comparação com os modelos fotoquímicos, a entender melhor a química dos raios cósmicos e a prever moléculas aparentadas". Motivo: o artigo diz "can be used in the short-term to further inform our understanding of GCR chemistry" (p. 15).

Completude

21. §4. Acrescentado: "em comprimento de onda de cerca de 1,22 milímetro" e "perto de 0,94 milímetro" e "São três saltos de rotação diferentes, que partem de níveis de energia equivalentes a temperaturas de 37, 46 e 78 kelvin." Motivo: comprimentos de onda dados no artigo (p. 4) e energias dos níveis superiores das três transições, 37,31, 45,85 e 77,56 K (Tabela 3, p. 17).
22. §17. A correção do item 5 incorpora que a mudança foi pequena e feita sobre o procedimento padrão ("minor modifications to the standard ALMA pipeline procedures", p. 5).
23. §22. Estava: "Fatores multiplicativos corrigiram as incertezas de calibração do fluxo do ALMA, de 5% a 10% nas Bandas 6 e 7." Ficou: "Fatores multiplicativos corrigiram, em cada espectro, os desvios causados pelas incertezas de calibração do fluxo do ALMA, de 5% a 10% nas Bandas 6 e 7, e pela média dos dados sobre um feixe relativamente grande." Motivo: o artigo atribui os desvios às duas causas (p. 7).
24. §35. Acrescentado: "No resumo, os autores afirmam que o resultado confirma as vias previstas de formação e de destruição da metanimina na alta atmosfera." Motivo: conclusão do resumo que faltava no texto (p. 1–2).
25. §43. Acrescentado: "Na introdução, o texto lembra, com base num estudo de 2018, que crateras de impacto são locais viáveis de síntese abiótica, porque o calor e o processamento ali aceleram as reações dos orgânicos com a água líquida." Motivo: o artigo trata das crateras como locais de síntese (Neish et al., 2018), o que dá ao leitor a versão dos autores ao lado da fala de Thelen (p. 3).
26. figuras.json, fig01. Estava: "e em 319,631 GHz, ao lado do pico intenso do HC₃N". Ficou: "e em 319,631 GHz, ampliada no quadro roxo de baixo, no mesmo trecho do pico intenso do HC₃N". Motivo: a legenda original diz que os quadros roxos dos painéis de cima e de baixo mostram a metanimina (Figura 1, p. 5).

Contexto externo acrescentado

27. §37. "a glicina apareceu no cometa 67P/Churyumov-Gerasimenko, estudado pela sonda europeia Rosetta". Confiança alta: a detecção de glicina na coma do 67P pelo espectrômetro da Rosetta é o trabalho de Altwegg et al. (2016), que o próprio artigo cita (p. 13–14).

Metadados

28. editorial.json: estimativa_palavras de 5.681 para 5.882, número do validador depois das correções. A linha fina está no item 12.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fatos consolidados, conferidos pelo conhecimento enciclopédico da checagem; os marcados com asterisco também por busca na web):

- ALMA a cerca de 5.000 metros no planalto de Chajnantor, inaugurado em 2013, com 66 antenas (54 de 12 metros e 12 de 7 metros); princípio da interferometria; ar seco reduz a absorção pelo vapor de água (§1, §13). A lista de parceiros vem do próprio artigo (p. 15).
- Titã: descoberta por Christiaan Huygens em 1655; cerca de 5.150 km de diâmetro; maior que Mercúrio (4.879 km) e menor só que Ganimedes; única lua com atmosfera densa, de nitrogênio com alguns por cento de metano; pressão na superfície de cerca de 1,5 vez a da Terra; cerca de −179 °C; ciclo do metano com nuvens, chuva, lagos e mares; órbita a cerca de 1,2 milhão de km de Saturno, em geral dentro da magnetosfera (§6, §7).
- Voyager 1 passou por Titã em novembro de 1980; Cassini-Huygens (NASA, ESA e Agência Espacial Italiana) chegou em 2004 e operou até 2017; a Huygens desceu em janeiro de 2005 (§8).
- Definição do jansky (10⁻²⁶ W m⁻² Hz⁻¹) e convenção de 5 sigmas da física de partículas (§4, §5).
- The Astrophysical Journal Letters como revista de artigos curtos da Sociedade Astronômica Americana (§3).
- Princípio da espectroscopia rotacional e da forma das ligações em nitrilas, iminas e aminas; alargamento das linhas por colisões em camadas densas (§11, §12, §22, §32).
- Estação de Titã de uns sete anos terrestres* (um quarto do período orbital de Saturno, 29,5 anos).
- Camada de ozônio de cerca de 3 mm nas condições padrão (cerca de 300 unidades Dobson) (§27).
- População mundial acima de 8,2 bilhões (§26).
- Metanimina conhecida no meio interestelar há décadas (primeira detecção em Sagitário B2, na década de 1970); Sagitário B2 perto do centro da Via Láctea (§36).
- Síntese de Strecker, descrita pelo químico alemão Adolph Strecker em 1850 (§37).
- Meteorito de Murchison, caído na Austrália em 1969; amostras de Bennu trazidas pela OSIRIS-REx; glicina no 67P pela Rosetta (§37; as três detecções são citadas no artigo, p. 13–14).
- Joan Oró, bioquímico catalão; fórmula da adenina equivalente a cinco HCN (§38).
- Tolinas: termo cunhado por Carl Sagan e Bishun Khare em 1979, de uma palavra grega para lamacento (§40; a referência Sagan & Khare, 1979, está no artigo, p. 3).
- Dragonfly: selecionada em 2019 no programa New Frontiers, do tamanho de um carro, com oito rotores* (§43).
- L1544 como núcleo pré-estelar, condensação de gás a caminho de formar uma estrela (§39).

Confiança média:

- §15: descrição do tempo discricionário do diretor como "cota para propostas que não podem esperar a seleção anual" (descrição geral do mecanismo do ALMA, não conferida em documento do observatório).
- §26: "Quanto mais alto o degrau, mais rarefeito o ar acima dele e maior a fração exigida para o mesmo sinal" (raciocínio físico da redação, coerente com a Tabela 2, p. 11).

## 4. Pendências para o editor humano

1. Estágio de publicação: o registro do arXiv diz "Accepted to ApJ Letters"; o comunicado da NRAO (14 de dezembro de 2026) diz que os resultados "have been published in The Astrophysical Journal letters" e o botão "Scientific Paper" aponta para o DOI 10.3847/2041-8213/aec21c, que, segundo o dossiê, foi registrado em 14 de dezembro de 2026 e redireciona para o site da editora (não aberto: verificação antirrobô). Título, volume, número do artigo e licença da versão da revista não foram conferidos. Seguindo a ficha, a matéria diz "aceito para publicação [...] segundo o registro do arXiv" e registra a divergência com o comunicado (§3). Se a publicação for confirmada, atualizar §3, fonte.json e o crédito das seis figuras.
2. Licença e direitos das figuras: a versão do arXiv está sob a licença não exclusiva de distribuição 1.0 (não é Creative Commons); as Figuras 1 a 6 entram como "reprodução para fins jornalísticos". As revistas da Sociedade Astronômica Americana são de acesso aberto desde 2022, de modo que a versão da revista talvez saia sob CC BY 4.0 (não conferido). A ilustração da NRAO (M. Weiss) tem direitos reservados e entra como reprodução jornalística com crédito.
3. DOI do arXiv: a página do resumo, na captura da apuração, marcava o DOI 10.48550/arXiv.2611.19063 como "pending registration"; em 16 de dezembro de 2026 o endereço do doi.org já respondia com redirecionamento. Conferir de novo antes de publicar a postagem curta, que termina com esse link.
4. Inferência da redação (§1 e §15): que a linha de 245,126 GHz veio das sessões de 31 de dezembro de 2024 e 1º de janeiro de 2025 é conclusão tirada da nota (a) da Tabela 1 (janelas a até 4 GHz da frequência central; p. 4) e do eixo da Figura 1. A cena de abertura depende dela; o §15 a apresenta como conclusão da reportagem.
5. Polo de inverno (§18 e legenda da fig04): o artigo diz que o polo sul era o polo de inverno "at the time of observations" (p. 17). O equinócio de Saturno, que encerra o inverno astronômico do sul de Titã, foi em 6 de maio de 2025 (página da NASA sobre o Hubble, confirmada só por resumo de busca), e o mapa do HC₃N (Figura 4D) vem do P2, posterior a essa data. O texto agora atribui o termo ao artigo; a persistência de condições de inverno na atmosfera polar depois do equinócio é provável, mas não foi conferida.
6. Valores lidos em gráficos, apresentados como leitura da reportagem: §30, pico da metanimina cerca de 2% acima do contínuo de quase 1,78 Jy (Figura 5B: pico perto de 1,810 Jy sobre 1,778 Jy); §30, excesso acima de 3 sigmas nos resíduos quando falta um gás (Figura 5A); §33, maior sensibilidade "por volta de 400 quilômetros" (Figura 6C: máximo perto de 380 a 390 km para o P1 e de 430 a 440 km para o P2/SPW0); §5, descrição dos picos da Figura 1.
7. Outras inferências da redação: §4 (os três picos sustentam a palavra "definitiva"); §39 (a frase do comunicado sobre abundâncias "similares às de ambientes interestelares" resume a razão CH₂NH/HCN a 600 km, que é mesosfera, não alta atmosfera); §26 (raciocínio sobre os degraus). Todas estão marcadas no texto.
8. Afirmações do comunicado, atribuídas a ele e não ao artigo: hipótese de oceano levantada pela Cassini em 2008 e "reanálise de 2025" com interior gelado e semiderretido (§42; provavelmente Petricca et al., 2025, Nature 648, 556, citado no artigo como contestação ao oceano, mas a correspondência não foi confirmada); financiamento pelo programa de Observações do Sistema Solar da NASA (§17); "potencialmente a primeira detecção de metanimina em fase gasosa no Sistema Solar" (§36), mais forte que a formulação do artigo ("yet to be detected in extraterrestrial atmospheres", p. 3).
9. Inconsistências da fonte: o comunicado chama Thelen de "Principle Investigator" (erro de grafia de "Principal"; a matéria usa "pesquisador principal do estudo"); o registro do arXiv diz "6 figures, 2 tables", mas o PDF tem três tabelas (a Tabela 3 está no apêndice).
10. Contexto confirmado só por resumo de busca: equinócio de Saturno em 6 de maio de 2025 e estações de cerca de sete anos (página da NASA sobre o Hubble); Dragonfly selecionada em 2019, do tamanho de um carro e com oito rotores (páginas da NASA sobre a missão). As páginas não foram abertas diretamente.
11. Endereços que não abriram: o site da editora (iopscience), com verificação antirrobô, não foi tentado; o serviço de metadados do Crossref foi recusado pelo proxy na apuração (segundo o dossiê).
12. Versão conferida: arXiv:2611.19063v1, enviada em 14 de novembro de 2026 (PDF "Draft version November 17, 2026", 23 páginas). A versão final da revista pode trazer mudanças de números, figuras ou texto.

## 5. Contas refeitas

1. Tempo do P1: 787 + 2.994 + 2.996 = 6.777 s; 6.777 / 60 = 112,95 min = 1 h 52 min 57 s ≈ 1 h 53 min (§15). Confere.
2. Tempo do P2: 2.904 + 2.905 + 5.804 = 11.613 s; 11.613 / 60 = 193,55 min = 3 h 13 min 33 s ≈ 3 h 14 min (§16). Confere.
3. "Quase cinquenta minutos": 2.994 / 60 = 49,9 min; 2.996 / 60 = 49,93 min (§1). Confere.
4. Moeda de um real: 1 segundo de arco = π / (180 × 3.600) rad = 4,848 × 10⁻⁶ rad. Distância = 0,027 m / ângulo. Para 0,8″: 0,027 / 3,878 × 10⁻⁶ = 6.961 m ≈ 7,0 km; para 1″: 0,027 / 4,848 × 10⁻⁶ = 5.569 m ≈ 5,6 km (§14). Estava "6 ou 7 km"; corrigido para "5,6 a 7 km".
5. Banda 6: λ = c / ν = 299.792.458 m/s / 211 GHz = 1,421 mm e / 275 GHz = 1,090 mm, ou seja, de 1,1 a 1,4 mm (§14). Banda 7: / 275 GHz = 1,090 mm e / 373 GHz = 0,804 mm, de 0,8 a 1,1 mm (§15). Conferem.
6. Linhas da metanimina: c / 245,126 GHz = 1,223 mm ("cerca de 1,22"); c / 317,405 GHz = 0,9445 mm e c / 319,631 GHz = 0,9379 mm ("perto de 0,94") (§4). O artigo dá ∼1,22 mm e ∼0,944 mm (p. 4).
7. Energias dos níveis superiores: 37,31 → 37 K; 45,85 → 46 K; 77,56 → 78 K (Tabela 3, p. 17; §4).
8. Temperatura: 160 K − 273,15 = −113,15 °C ≈ −113 °C (§21). Superfície: 94 K − 273,15 = −179,15 °C ≈ −179 °C (§6).
9. Pressão na baixa mesosfera: 1.013,25 mbar / 0,01 mbar = 101.325; abaixo de 0,01 mbar a razão passa de cem mil (§25). Confere.
10. Pressão na superfície de Titã: 1,467 bar / 1,013 bar = 1,45 ≈ 1,5 vez (§6). Confere.
11. Jansky: 1 Jy = 10⁻²⁶ W m⁻² Hz⁻¹ (§5). Confere.
12. Partes por bilhão em pessoas: 8,2 × 10⁹ × 10⁻⁹ = 8,2 pessoas ("umas oito"); 0,1 ppb → 0,82 pessoa ("menos de uma") (§26). Com 8,3 bilhões, 8,3 e 0,83: a frase continua valendo.
13. Perfis em degrau (Tabela 2, p. 11): 1,38 × 10⁻⁹ = 1,38 ppb; 5,98 × 10⁻⁹ = 5,98 ppb; 3,91 × 10⁻⁸ = 39,1 ppb; 2,22 × 10⁻⁷ = 222 ppb. Incertezas relativas: 0,12 / 1,38 = 8,7%; 0,52 / 5,98 = 8,7%; 0,33 / 3,91 = 8,4%; 0,19 / 2,22 = 8,6%, "perto de 9%" (§26). Conferem.
14. Gradiente: 8,01 × 10⁻¹⁰ = 0,80 ppb a 417,6 km; 1,05 × 10⁻⁵ = 10,5 ppm a 1.039 km (§26). Conferem.
15. Densidades de coluna (Tabela 2): 1,95, 1,32 e 1,12 × 10¹³; 9,92 × 10¹² = 0,99 × 10¹³; 9,28 × 10¹² = 0,93 × 10¹³; mínimo 9,09 × 10¹² = 0,91 × 10¹³ (Dobrijevic [N]) e máximo 2,93 × 10¹³ (Vuitton [N]), ambos de modelos fotoquímicos reescalonados (§27). Conferem.
16. Película de metanimina: número de Loschmidt n₀ = 2,687 × 10¹⁹ moléculas/cm³ a 0 °C e 1 atm. 0,91 × 10¹³ / 2,687 × 10¹⁹ = 3,39 × 10⁻⁷ cm = 3,4 nm; 2,93 × 10¹³ / 2,687 × 10¹⁹ = 1,09 × 10⁻⁶ cm = 10,9 nm, "de 3 a 11 nanômetros" (§27). Ozônio: 300 unidades Dobson × 0,01 mm = 3 mm (§27). Conferem.
17. Colunas de outras nitrilas: (1 a 5 × 10¹⁴) / (0,91 a 2,93 × 10¹³) dá de 3 a 55 vezes, que o artigo resume como "roughly an order of magnitude larger" (p. 11); "cerca de dez vezes acima" (§28) segue o artigo.
18. Distância entre propano e propionitrila na linha de 317,405 GHz: 317,405 − 317,403 = 0,002 GHz = 2 MHz, com frequências arredondadas a 1 MHz na Tabela 3 ("cerca de 2 megahertz", §29).
19. Pico da metanimina na Figura 5B (leitura): (1,810 − 1,778) / 1,778 = 1,8%, "cerca de 2%" (§30).
20. Estação de Titã: 29,46 anos / 4 = 7,4 anos, "uns sete anos terrestres" (§18).
21. "Quase meio século": 2026 − 1980 = 46 anos (§8). "Quase duas décadas": da inferência do INMS (2006–2007) à detecção (2024–2025), 17 a 19 anos (§45).
22. Distância de Saturno: a menor distância Terra–Saturno é de cerca de 8 unidades astronômicas, 8 × 1,496 × 10⁸ km ≈ 1,2 bilhão de km, "mais de um bilhão de quilômetros" (§1, §45).
23. Feixe da Figura 4A (leitura): eixo maior da elipse de cerca de 7.500 km contra o disco de Titã de cerca de 5.150 km (item 11 da seção 2).

## 6. Figuras

- fig01 (Figura 1, p. 5): legenda confere com a original e com a imagem (três painéis; HC¹³CCN e HCC¹³CN à esquerda, C₂H₃CN no meio, quadro roxo com a metanimina perto de 245,126 GHz; linha de 317,405 GHz sobre a banda do propano; linha de 319,631 GHz no painel de baixo com o HC₃N ν₇ = 1 em 319,576 GHz). Acrescentada a menção ao segundo quadro roxo (item 26). Marcador depois do §4 (as três linhas) e antes do §5, que descreve a figura: correto.
- fig02 (Figura 2, p. 8): confere (CO em A com modelo vermelho; propano e variantes do HC₃N em B, modelo dourado; HC₃N ν₇ = 1 em C, ciano; perfis em D, com temperatura em vermelho na escala de cima e altitude de 0 a 1.000 km). Marcador depois do §21 (perfil de temperatura) e antes do §22, que descreve a figura: correto.
- fig03 (Figura 3, p. 10): confere (três linhas em A, B e C, com frequências certas; degraus de 300, 400, 500 e 600 km em dourado, gradiente em roxo e seta vermelha do limite de Teanby et al., 2018, em D; previsões tracejadas e reescalonadas em ciano em E). Marcador depois do §24 e antes do §25, que descreve o resultado central: correto.
- fig04 (Figura 4, p. 18): duas correções (item 11). O resto confere (eixos em km a partir do centro, globo de grade branca, barra de intensidade integrada, A e B metanimina, C propano, D HC₃N concentrado ao sul). Marcador depois do §17 ("renderam os mapas abaixo") e antes do §18, que descreve os mapas: correto pelo assunto. Ele aparece no texto antes das Figuras 2 e 3 porque a Figura 4 está no Apêndice A e trata das observações da Seção 2; figuras.json mantém a ordem do artigo.
- fig05 (Figura 5, p. 19): confere (A: dados em preto, propionitrila em ciano, propano em dourado, metanimina em roxo e soma em vermelho, com linhas de 1, 3 e 5 sigmas nos resíduos; B: linha isolada ajustada pelo gradiente). Marcador depois do §29 (linha misturada de 317,405 GHz) e antes do §30, que descreve a figura: correto.
- fig06 (Figura 6, p. 20): confere (modelos A a F com as atribuições certas; só C e F, com raios cósmicos, deixam resíduos acima de 1 sigma; derivadas funcionais pontilhadas em preto e azul, com máximo perto de 400 km pela leitura). Marcador depois do §32 (raios cósmicos) e antes do §33, que descreve a figura: correto.
- fig07 (ilustração do comunicado da NRAO): imagem aberta; mostra montanhas sob névoa alaranjada, um lago em primeiro plano, Saturno com anéis no céu e, no canto superior esquerdo, um quadro com moléculas em bolas e bastões. A legenda diz "concepção artística" e "não uma fotografia"; o crédito segue a ficha. Marcador depois do §42 (fala de Thelen sobre a "sopa orgânica") e antes do §43, que descreve a ilustração: correto. As imagens Prebiotic.jpg e Prebiotic1.jpg do post do Astrobiology.com foram abertas: são as versões só com a paisagem e só com as moléculas da mesma ilustração, e ficaram de fora, como manda a ficha.
- Créditos: as seis figuras do artigo trazem "Crédito: Thelen et al. (2026), The Astrophysical Journal Letters (aceito), arXiv:2611.19063 · reprodução para fins jornalísticos", e a ilustração, "Crédito: NSF/AUI/NSF NRAO/M. Weiss (2026) · direitos reservados, reprodução jornalística com crédito", como pede a ficha. Nenhuma legenda cita outra figura pelo número do artigo.
