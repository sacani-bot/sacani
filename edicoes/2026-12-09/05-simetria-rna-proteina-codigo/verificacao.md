# VERIFICAÇÃO — matéria 05 (simetria RNA/proteína e origem do código genético) · edição de 9 de dezembro de 2026

Checagem feita em 10 de dezembro de 2026 contra o PDF do artigo publicado na Life (versão de 20 de novembro de 2026, 10 páginas), o material suplementar (12 páginas, Figuras S1 a S6 e Tabela S1), o XML e os metadados do PubMed Central (PMC13805563), as quatro figuras originais da editora e os registros do PubMed das obras citadas na matéria; "p. N" é a página do PDF do artigo e "§N" é o parágrafo N da matéria, contando só os parágrafos de texto (os marcadores de figura não entram na conta).

## 1. Quanto foi conferido

- materia.md: cerca de 270 afirmações conferidas (números, unidades, datas, nomes, instituições, sequências de códons, citações entre aspas, relações de causa e efeito e atribuições), nos 45 parágrafos de texto.
- figuras.json: cerca de 45 afirmações (quatro legendas em português, quatro textos alternativos, créditos, rótulos e páginas), comparadas com as legendas originais e com as imagens.
- editorial.json: cerca de 15 afirmações (título, linha fina, chamada para redes, níveis e fontes).
- fonte.json: cerca de 40 dados de identificação (autoria, afiliação, datas, volume, DOI, PMCID, PMID, licença, financiamento e conflito de interesses).
- Saldo: nenhum número errado encontrado no texto; todos os coeficientes de correlação, valores p, datas e sequências de códons batem com a fonte. Foram corrigidas 3 imprecisões, feitas 2 suavizações, 1 reenquadramento de dado (de "leitura de gráfico" para valor exato por definição), 2 acréscimos de completude no texto, 3 acréscimos nas legendas e 1 correção de metadado.
- Validadores (materia, editorial, figuras): os três APROVADOS, com 0 erro e 0 aviso. A matéria ficou com 5.709 palavras e 45 parágrafos de texto, valor regravado em estimativa_palavras.

## 2. Correções (como estava → como ficou)

### Erros e imprecisões

1. §4. Estava: "É uma hipótese apoiada numa correlação, ainda sem demonstração experimental." Ficou: "É uma hipótese apoiada numa correlação; das reações que o modelo supõe, só a transferência de códon já foi demonstrada em laboratório." Motivo: o próprio artigo diz que a reação de transferência de códon foi demonstrada experimentalmente (refs. 11 e 12) e que as demais reações específicas ainda não foram verificadas (p. 4); a frase anterior sugeria que nada havia sido testado.
2. §25. Estava: "O resultado funciona como um controle, porque mostra que a estabilidade do pareamento acompanha o volume do aminoácido e ignora sua relação com a água." Ficou: "Na leitura da reportagem, o resultado funciona como uma espécie de controle, porque indica que a estabilidade do pareamento acompanha o tamanho do aminoácido, e não sua afinidade pela água." Motivo: o artigo mede tamanho pela massa molecular, não pelo volume (p. 4 e p. 5); "mostra" era forte demais para uma correlação; e o artigo não chama o gráfico de hidropatia de controle, o que agora aparece como leitura da reportagem (p. 5).
3. §45. Estava: "A correlação, porém, está publicada, com dados e gráficos abertos a quem quiser derrubá-la ou reforçá-la." Ficou: "A correlação, porém, está publicada em acesso aberto, com gráficos e diagnósticos estatísticos à disposição de quem quiser derrubá-la ou reforçá-la, e os parâmetros usados no cálculo são públicos." Motivo: nem o artigo nem o suplemento trazem em tabela os valores de ΔG por aminoácido ou por códon, nem as massas moleculares usadas; só os gráficos e a Tabela S1 de diagnósticos (p. 4, p. 6 e suplemento). Os parâmetros de Turner usados estão em página pública (p. 4).

### Suavização

4. §28. Estava: "O artigo não informa que critério numérico usou para declarar um ponto atípico, o que faz da exclusão da arginina a escolha mais aberta a questionamento em toda a análise." Ficou: "Os métodos informam apenas que as contas foram feitas no programa Microsoft Excel, sem dizer que critério numérico definiu um ponto atípico, o que faz da exclusão da arginina, na avaliação da reportagem, a escolha mais aberta a questionamento em toda a análise." Motivo: a conclusão é juízo da redação, agora marcado como tal (p. 4 e Tabela S1).
5. §21. Estava: "com valores medidos em laboratório pelo grupo de Douglas Turner e tabelados para 37 °C." Ficou: "com valores medidos em laboratório, em grande parte pelo grupo de Douglas Turner, e tabelados para 37 °C." Motivo: o conjunto Turner 2004 reúne medidas de vários grupos, compiladas pelo laboratório de Turner; a frase atribuía tudo a um só grupo (contexto externo; o artigo só cita "Turner 2004 parameters", p. 4).

### Completude

6. §32. Acrescentado: "Nas ligações de hidrogênio, as correlações dos dez saíram ligeiramente mais fracas que as dos 18." Motivo: o artigo dá esse resultado da seção 3.3 e a matéria só trazia a parte do ΔG (p. 6; Figuras S3, S4 e S6).
7. §28. Acrescentado que os cálculos estatísticos foram feitos no Microsoft Excel (ver item 4). Motivo: especificação de método da fonte (p. 4).
8. §31. Estava: "com valores entre 6 e 9 pela leitura dos gráficos feita pela reportagem." Ficou: "que num dúplex de três pares só pode variar de 6 a 9." Motivo: o intervalo não depende de leitura de gráfico; sai da conta de três pares com duas ou três ligações cada (seção 5), o que confere com o eixo das Figuras S3, S4 e S6.

### Contexto externo acrescentado

Nenhum. O contexto externo já presente foi conferido (seção 3).

### Metadados

9. editorial.json: estimativa_palavras passou de 5.647 para 5.709, número do validador depois das correções.
10. figuras.json: três legendas completadas (ver seção 6): fig01 ganhou a informação de que o esquema foi redesenhado, com modificações, a partir do artigo de 2001; fig03, a de que as contas incluem os pares oscilantes G-U; fig04, o atalho do primeiro ao terceiro estágio que a Figura 4B mostra.

## 3. Contexto externo mantido (não está na fonte)

### Confiança alta, confirmado nesta checagem em registro do PubMed

- Artigo de 2001 (§5, §10, §13, §29): Journal of Theoretical Biology, volume 209, número 2, páginas 181 a 187, de 21 de março de 2001; afiliação do autor na época: Departamento de Química e Bioquímica da Universidade Brigham Young, em Provo, Utah; proposta de "pelo menos 20" rtRNAs; "vários passos básicos" demonstrados com o rtRNA da arginina. A fonte de 2026 confirma o título, a revista e as páginas (p. 10) e os passos com o rtRNA da arginina (p. 2).
- Shi e colaboradores (§13): PNAS 123(9), e2534387123, edição de 3 de março de 2026 (on-line em 26 de fevereiro); Universidade de Tecnologia Chalmers (Gotemburgo, Suécia) e Universidade Técnica da Dinamarca (há ainda um coautor da empresa MathWorks, na Suécia); aminopeptidase processiva que libera aminoácidos um a um, aptazimas que reconhecem cada aminoácido, se autoclivam e liberam a trinca de códon, ligação das trincas em RNAs que podem ser retrotranscritos em DNA; conclusão de que a tradução reversa na evolução inicial "não deve ser descartada".
- Koonin (§41): Biology Direct 10:52, de 16 de setembro de 2015; Centro Nacional de Informação Biotecnológica, da Biblioteca Nacional de Medicina dos Institutos Nacionais de Saúde dos EUA; impossibilidade da tradução reversa como princípio físico de exclusão ligado à passagem de portadores digitais (ácidos nucleicos) a analógicos (proteínas), com supressão irreversível da informação digital.
- Bennu (§1, §44): Glavin e colaboradores, Nature Astronomy 9, 199 a 210 (on-line em 29 de janeiro de 2025): 14 dos 20 aminoácidos usados pela biologia terrestre e as cinco bases nitrogenadas do DNA e do RNA.

### Confiança alta, fato consolidado

- Pouso da cápsula da OSIRIS-REx no deserto de Utah em 24 de setembro de 2023 (§1).
- Código genético: 64 trincas, 61 de aminoácidos e 3 de parada (UAA, UAG, UGA); seis códons para leucina, serina e arginina; um para triptofano e metionina; universalidade com pequenas variações (§2). Atribuições citadas: GGU glicina, AAA lisina, GCN alanina, CCN prolina, AAA/AAG lisina, AAU/AAC asparagina, UUU/UUC fenilalanina, UGG triptofano, CGN arginina (§3, §22, §29), e as da Figura 4 (GUG valina, UUU fenilalanina, AAC asparagina, UGC cisteína, GGU glicina, AAA lisina, GAA glutamato), conferidas também contra a própria figura (§38).
- Nirenberg e Matthaei, 1961, Institutos Nacionais de Saúde, UUU para fenilalanina; código completo em 1966 (§3).
- tRNA de cerca de 76 nucleotídeos em forma de L, com CCA na ponta 3′; carga com gasto de ATP; leitura 5′→3′; proteína crescendo da ponta N para a C (§6).
- Dogma central (Crick, 1958; reafirmado na Nature em 1970); transcriptase reversa (Temin e Baltimore, 1970); nenhum ser vivo conhecido faz tradução reversa (§7). O artigo não usa a palavra "dogma" (conferido no texto inteiro), como a matéria diz.
- Ribozimas (Cech e Altman, Nobel de Química de 1989); "mundo de RNA" (Gilbert, 1986); estruturas do ribossomo de 2000 e Nobel de Química de 2009 a Ramakrishnan, Steitz e Yonath (§8).
- Acidente congelado (Crick, 1968), estereoquímica (Woese, anos 1960), "um em um milhão" (Freeland e Hurst, 1998), coevolução (Wong, 1975) (§9). O artigo cita Crick 1968 e Woese 1966 nas referências 5 e 6 (p. 10).
- Termo Watson–Crick–Franklin e homenagem a Rosalind Franklin (§14).
- Modelo do vizinho mais próximo, NNDB da Universidade de Rochester, parâmetros tabelados para 37 °C; pareamento oscilante proposto por Crick em 1966 (§21).
- Ligações de hidrogênio: G-C três, A-U duas, G-U duas (§22).
- Massas moleculares: glicina 75 Da, triptofano 204 Da, arginina 174 Da; dálton aproximadamente igual à massa de um átomo de hidrogênio (§23).
- Escala de Kyte e Doolittle de +4,5 (isoleucina) a −4,5 (arginina) (§25). O artigo cita Kyte e Doolittle, 1982 (p. 4 e p. 10).
- Definições de coeficiente de Pearson, valor p, r² e diagnósticos de regressão (§24, §27, §28).
- Experimento de Miller (1953) e grupo de Miller no trabalho de 1972 citado (§32); meteorito de Murchison, Austrália, 1969 (§44).
- Aminopeptidases removem aminoácidos pela ponta N (§13).
- Uma quilocaloria equivale a 4,184 quilojoules (§20).

### Confiança média

- Reconstruções da ordem de entrada dos aminoácidos no código costumam pôr o triptofano entre os últimos (§29): confirmado por resumo de busca (cronologia de consenso de Trifonov, 2000, que termina no triptofano; análise de Fournier e Alm, 2015, que também o põe por último). Um estudo de 2024 na PNAS contesta o método da cronologia de consenso; a palavra "costumam" cobre a divergência.
- "Pesquisador japonês" (§3): inferência a partir do nome e da afiliação atual em Niigata; a nacionalidade não está na fonte.
- "Aposta contrária à corrente dominante" (§5): coerente com o resumo de 2001, que apresenta o mundo de RNA como teoria "renomada" e a simetria como alternativa.

## 4. Pendências para o editor humano

1. Valores lidos no gráfico (§26): triptofano perto de −3,8 kcal/mol, arginina perto de −4,3, glicina em torno de −5,5 e lisina em torno de −1,4 foram lidos pela reportagem na Figura 3A, conferida na imagem original. O texto já os apresenta como leitura aproximada; o artigo não publica esses números.
2. Inconsistência da fonte: na Figura S6A do suplemento (médias de ligações de hidrogênio dos dez aminoácidos), r = −0,69 com 10 pontos dá p ≈ 0,027, e não os 0,0027 impressos; o painel vizinho (r = −0,68, p = 0,031) é coerente com a conta. Provável erro de digitação do suplemento. O número não aparece na matéria.
3. Coincidência da fonte: a Figura S2A (sem pares oscilantes, 18 aminoácidos) traz r = 0,77 e p = 0,00019, os mesmos da Figura 3D, embora os gráficos sejam diferentes. É numericamente possível (com 18 pontos o p depende só de r), mas fica registrado. A matéria diz apenas que a correlação "volta a r = 0,77" (§30), o que está correto.
4. Critério de atípico: o artigo remete à Tabela S1, mas não declara o limiar numérico usado para chamar o triptofano e a arginina de atípicos. A matéria trata a exclusão da arginina como a decisão mais discutível, marcada como avaliação da reportagem (§28).
5. Contexto confirmado só por resumo: Shi e colaboradores (2026), Koonin (2015), Glavin e colaboradores (2025) e o artigo de 2001 foram conferidos pelos resumos e registros do PubMed; os textos integrais não foram lidos. A ordem de entrada do triptofano no código (§29) foi confirmada só por resumo de busca.
6. Data do estudo de Shi: on-line em 26 de fevereiro de 2026, na edição de 3 de março. A matéria diz "março de 2026", que corresponde à edição.
7. Inferências e juízos da redação, todos sinalizados no texto ou de caráter evidente: a "razão geométrica" do sentido 3′→5′ (§11), as analogias (receita e bolo, ingresso com canhoto, zíper, bola de gude e laranja, gravador de fita), a contagem de 33 coeficientes (§35), os limites não discutidos pelo artigo (§37), o contraponto de Koonin (§41), a leitura de que as teorias rivais "não previam" a correlação (§36) e a extrapolação astrobiológica (§44).
8. Cálculo do ΔG: o artigo não diz se os valores somam só os empilhamentos ou incluem termos de iniciação e de pontas, nem a temperatura e o sal adotados (a matéria diz que o artigo não informa esses detalhes, §21). A explicação geral de que ΔG negativo indica pareamento espontâneo (§20) é termodinâmica padrão.
9. Estágio de publicação: artigo publicado, revisado por pares, versão 1 no PubMed Central; não há correção nem retratação registrada nos metadados consultados.
10. Licença e direitos das figuras: o PDF diz "Creative Commons Attribution (CC BY)", sem número de versão; o XML do PubMed Central aponta para a CC BY 4.0, adotada no crédito. As quatro imagens são as versões originais da editora depositadas no PubMed Central.
11. Conflito de interesses: o original diz "advisor" da Veritas In Silico Inc.; a matéria traduz como "consultor" (§37).
12. Etiqueta "biosignature" do post do Astrobiology.com: sem respaldo no artigo; a matéria não a usa.
13. Endereços: nenhum endereço foi recusado nesta checagem. O site da MDPI não foi consultado diretamente; o suplemento foi lido na cópia obtida pela apuração. Versão conferida: PDF de 10 páginas da versão publicada em 20 de novembro de 2026.
14. (Auditoria final) Contexto acrescentado pela revisão de texto, depois desta checagem: a sigla NNDB por extenso, *Nearest Neighbor Database* (§21); a *PNAS* como revista da Academia Nacional de Ciências dos Estados Unidos (§13); os pares Watson–Crick–Franklin como os pares clássicos de A com U e de G com C (§14); e definições curtas de ligação de hidrogênio, cadeia lateral, mol, ΔG e astrobiologia (§20, §22, §23, §44). Todos conferidos na auditoria; a sigla do NNDB foi confirmada pelos resumos do PubMed de Turner e Mathews (2010) e de Mittal e colaboradores (2024), porque o endereço do NNDB na Universidade de Rochester foi recusado pelo proxy desta sessão.
15. (Auditoria final) "Pesquisador japonês" aparece também na chamada do meta-texto (kit.json): é a mesma inferência registrada na seção 3 (a nacionalidade não está na fonte; a afiliação no Japão está).

## 5. Contas refeitas

- Trincas possíveis: 4 × 4 × 4 = 64; 64 − 3 códons de parada = 61 códons de aminoácidos (§2).
- Decifração do código: 1966 − 1961 = 5 anos (§3).
- "Vinte e cinco anos depois": 2026 − 2001 = 25 anos (§13; citação da p. 2).
- Triptofano contra glicina: 204,23 ÷ 75,07 = 2,72, "quase três vezes" (§23).
- "Os outros dezessete": 20 − 3 (glicina, triptofano, arginina) = 17 (§23).
- Subconjuntos: 20 − 1 (triptofano) = 19; 20 − 2 (triptofano e arginina) = 18 (§26).
- Fração da variação explicada: 0,49² = 0,2401, cerca de 24% (§24 e §27); 0,77² = 0,5929, cerca de 59% (§27).
- p = 0,028 equivale a 2,8%, "menos de 3%" (§24).
- p = 0,00019: 1 ÷ 0,00019 = 5.263, "cerca de uma chance em 5.000" (§27).
- Valores p recalculados a partir de r e do número de pontos (teste t de Pearson, bicaudal, n − 2 graus de liberdade): r = 0,49 e n = 20 dão p = 0,0283 (publicado 0,028); r = 0,079 e n = 20 dão 0,741 (0,74); r = 0,63 e n = 19 dão 0,00384 (0,0038); r = 0,77 e n = 18 dão 0,000186 (0,00019); r = 0,40 e n = 20 dão 0,0806 (0,081); r = −0,43 e n = 20 dão 0,0584 (0,058); r = −0,74 e n = 18 dão 0,000447 (0,00045); r = 0,78 e n = 10 dão 0,00778 (0,0078); r = −0,68 e n = 10 dão 0,0305 (0,031); r = −0,69 e n = 10 dão 0,0272 (publicado 0,0027, ver pendência 2).
- Limiar de significância: 0,081 > 0,05 e 0,058 > 0,05, por isso os dois resultados com 20 aminoácidos citados (sem pares oscilantes no ΔG; ligações de hidrogênio) não são significativos ao nível usual (§30 e §31).
- Coeficientes de correlação no artigo e no suplemento: Figura 3 (4) + S1 (3) + S2 (3 + 3) + S3 (3 + 3) + S4 (3 + 3) + S5 (2 + 2) + S6 (2 + 2) = 33 (§35).
- Ligações de hidrogênio num dúplex de três pares: mínimo 3 × 2 = 6, máximo 3 × 3 = 9 (§31).
- Códons da arginina iniciados por C e G: CGU, CGC, CGA e CGG = 4 de 6 (§29).
- Diagnósticos da Tabela S1 para a Figura 3A, em valor absoluto: resíduo, triptofano 1,8284 > lisina 1,74587 > arginina 1,7257; resíduo estudentizado, triptofano 1,7196 > lisina 1,5093 > arginina 1,4725; distância de Cook, triptofano 0,82775 > arginina 0,1998 > glicina 0,1842; alavancagem, triptofano 0,30048 > glicina 0,26118 (a arginina tem 0,12685). Arredondamentos da matéria: 0,83 e 0,30 (§28).
- Energia: 1 kcal = 4,184 kJ (§20); nenhuma outra conversão de unidade no texto.

## 6. Figuras

- fig01 (Figure 1, p. 2). A legenda em português confere com a original e com a imagem: fluxo simétrico RNA⇄proteína no alto; proteína Gly-Val…Leu-Ile-Ala ligada pela ponta C a um pré-mRNA 5′-UGA UAG…CCA-3′; rtRNA em vermelho que entrega o códon e sai levando o aminoácido; quadro vermelho na etapa de reconhecimento. Acrescentado que o esquema foi redesenhado, com modificações, a partir da Figura 2 do artigo de 2001, como diz a legenda original. A descrição do §12 (trincas GCC, AUC, CUG, GGC e GUG no mRNA final) confere com a imagem. Marcador depois do §11, que descreve o modelo de 2001, e antes do §12, que descreve a figura: posição correta.
- fig02 (Figure 2, p. 3). A legenda confere: anticódon em verde na ponta 5′, códon em vermelho na 3′ e UGG em dourado no meio, pareado com uma CCA interna (azul), como diz o §14; quadro vermelho da tradução reversa, quadro azul-claro da tradução, recarga e reparo de códon, círculos azuis como fosfatos. Na imagem, o rtRNA da isoleucina tem anticódon GAU e códon AUC, e o da alanina, GGC e GCC, como no §14; no quadro central, os códons lidos são AUC e GCC, como no §19. Marcador depois do §18 e antes do §19, que descreve o diagrama: posição correta.
- fig03 (Figure 3, p. 6). Os valores de r da legenda (0,49; 0,079; 0,63; 0,77) e os eixos (massa molecular em Da, índice de hidropatia, ΔG de 0 a −6 kcal/mol) conferem com a imagem. Acrescentado que as contas incluem os pares oscilantes G-U, informação da legenda original. Marcador depois do §25 (hidropatia) e antes do §26, que interpreta os gráficos: posição correta.
- fig04 (Figure 4, p. 8). A legenda confere: Val-Phe-Asn-Cys em verde, Gly-Lys-Glu em amarelo, mRNA fundido GGU AAA GAA GUG UUU AAC UGC UGA UAG; três estágios em B. Acrescentado o atalho do primeiro ao terceiro estágio, que a imagem e a legenda original mostram. Os quatro painéis de A (as duas proteínas combinadas, repetidas ou em ordem trocada) conferem com o §39. Marcador depois do §38 e antes do §39, que descreve a figura: posição correta.
- Créditos das quatro figuras: "Crédito: Nashimoto (2026), Life 16(11), 1967 · CC BY 4.0", conforme a ficha. Páginas e rótulos originais conferem com o PDF. Nenhuma legenda cita outra figura pelo número do artigo.

## 7. Rodadas finais

Auditoria feita em 10 de dezembro de 2026, depois da revisão de texto e do pacote de divulgação, contra o mesmo PDF de 10 páginas, o material suplementar e os registros do PubMed.

- Numeração e contagens: os números de parágrafo (§N) e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.709 palavras em 45 parágrafos de texto). A revisão de texto não juntou nem dividiu parágrafos, de modo que a numeração continua valendo; só as contagens de palavras mudaram.
- O que a revisão de texto mudou: reescreveu frases em 44 dos 45 parágrafos (só o §45 ficou igual) e acrescentou 147 palavras (de 5.709 para 5.856), quase todas em explicações para o leigo: o que é tradução (§6), o ribossomo como fábrica de proteínas (§6), o nome por extenso de rtRNA, *reverse transfer RNA* (§10), a *PNAS* (§13), os pares Watson–Crick–Franklin (§14), o domínio de reconhecimento (§16), o ΔG e o mol (§20), a sigla NNDB (§21), as ligações de hidrogênio (§22), a cadeia lateral (§23), as condições prebióticas (§32), o bolsão de reconhecimento (§33) e a astrobiologia (§44).
- Conferência dessas frases contra a fonte: todos os trechos alterados com número, unidade, nome, data, citação, relação de causa ou grau de certeza foram comparados com o PDF e o suplemento. Sem mudança de sentido, entre outros: §4 ("há 25 anos"; das reações do modelo, "só uma, a transferência de códon", foi demonstrada, p. 4), §10 (*reverse transfer RNA*, p. 1 e p. 2), §17 e §18 (passo a passo e proto-ribossomo, p. 4 e p. 5), §19 (a forma dos rtRNAs modificados "inspirou" a pergunta, p. 3 e p. 5), §25 ("Embora o artigo não use esse termo" mantém marcada como da reportagem a leitura de controle), §27 (59% e uma chance em 5.000, contas da seção 5), §31 (sem os pares oscilantes, correlações um pouco mais fracas: Figura S4, −0,36, −0,54 e −0,72 nas médias e −0,29, −0,34 e −0,59 com todos os pares, contra −0,43, −0,56 e −0,74 e −0,31, −0,35 e −0,61 na Figura S3), §33 (p. 6 e p. 7), §34 (a regra vale para "todos os aminoácidos, com exceção do triptofano e da arginina", p. 7), §40 ("superioridade" vem do título da seção 3.7; "pouco serviriam" traduz "would hardly have been advantageous", p. 7) e §43 (p. 9). Três frases tinham mudado de sentido e foram corrigidas:
  1. §14. Estava: "afirma o pesquisador, que no artigo usa a primeira pessoa do plural". Ficou: "escreve Nashimoto, que no artigo usa a primeira pessoa do plural". Motivo: a citação é do texto do artigo (p. 3); "afirma" sugere declaração dada fora dele, e a versão checada dizia "escreve Nashimoto", como pede a regra de atribuição desta matéria.
  2. §29. Estava: "A ideia combina com reconstruções da ordem de chegada dos aminoácidos ao código […] que costumam pôr o triptofano entre as últimas aquisições da tabela." Ficou: "No caso do triptofano, a ideia combina com reconstruções da ordem de chegada dos aminoácidos ao código […] que costumam pôr esse aminoácido entre as últimas aquisições da tabela." Motivo: a revisão trocou "conversa com" por "combina com", grau de certeza maior; a proposta do autor vale para triptofano e arginina (p. 7), mas as reconstruções citadas como contexto (seção 3, confiança média) põem entre as últimas só o triptofano.
  3. §36. Estava: "Nessa parte, o artigo não menciona o acidente congelado." Ficou: "Nessa parte, o artigo não discute o acidente congelado." Motivo: a seção 3.5 remete às referências 5 a 10, entre elas o artigo de Crick de 1968 sobre o acidente congelado (p. 7 e p. 10); o artigo não discute a teoria, mas a cita, e "não discute" era a forma checada.
- Auditoria da postagem curta e do kit: conferidos contra a matéria e a fonte todos os números (1961 a 1966, 64 códons, 2001, 1958, 20 de novembro de 2026, 75, 204 e 174 dáltons, r = 0,49, 24%, 0,63, 0,77, 59%, 0,079, 18 dos 20 aminoácidos), nomes, datas e as duas citações ("rtRNAs para aminoácidos maiores precisam de pares códon/anticódon mais fracos", p. 7; "parece um tanto forçado", p. 9), além de título SEO, alternativos, linha fina, meta-descrição, manchete, chamada, parágrafos do meta-texto e briefing. Aspas curvas; palavra-chave "código genético" e as quatro secundárias presentes na postagem; linha da revista certa para artigo publicado e revisado por pares; "Saiba mais" igual ao DOI de fonte.json; briefing nas posições reais dos marcadores. Nenhum título promete mais que a fonte: todos falam em tendência, correlação ou possibilidade. Corrigido:
  1. post-blog.md, 3º parágrafo. Estava: "lê essas trincas, cada uma reconhecida por um RNA transportador". Ficou: "lê essas trincas, quase todas reconhecidas por um RNA transportador". Motivo: os três códons de parada não são lidos por tRNA (§2).
  2. post-blog.md, 14º parágrafo. Estava: "a correlação sumiu, com coeficiente de 0,079. A firmeza do par acompanha o tamanho, e não a afinidade pela água." Ficou: "não houve correlação significativa, com coeficiente de 0,079. Sinal de que a firmeza do par acompanha o tamanho, e não a afinidade pela água." Motivo: o artigo diz que não houve correlação significativa com a hidropatia (p. 5), e não que uma correlação desapareceu; e a conclusão, que a matéria marca como leitura da reportagem (§25), aparecia como fato demonstrado.
- Metadados: estimativa_palavras passou de 5.856 para 5.859 e seo.contagem_palavras de 829 para 833 (contagem_paragrafos continua 18), números do validador depois das correções. tags_blog e tags_maiusculas idênticas, 30 itens em maiúsculas. veiculo_curto ("Life (MDPI), revisado por pares") e licenca_curta ("CC BY 4.0") presentes e publicáveis. Créditos das quatro figuras com autor, ano, revista com volume e licença; nenhuma legenda em português cita figura pelo número do artigo; nenhum caminho de máquina, e-mail ou anotação de trabalho nos arquivos da pasta (o dossiê traz, por desenho, os alertas de apuração para a redação).
- Alterado por último sem nova conferência: nada. As cinco frases corrigidas nesta rodada foram conferidas contra a fonte na hora; depois delas só mudaram as contagens gravadas e esta seção, e as pendências 14 e 15 da seção 4.

Estado final: reportagem com 5.859 palavras, 45 parágrafos e 4 figuras; postagem curta com 833 palavras em 18 parágrafos no corpo e 847 palavras contando tudo (corpo, intertítulo, linha da revista e "Saiba mais"); os seis validadores (fonte.json, figuras.json, materia.md, editorial.json, kit.json e post-blog.md) APROVADOS, com 0 erro e 0 aviso.
