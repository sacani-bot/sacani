# VERIFICAÇÃO — matéria 03 (padrões de DNA ligados à temperatura nos genomas de extremófilos) · edição de 12 de dezembro de 2026

Checagem adversarial feita em 13 de dezembro de 2026 contra o PDF de 19 páginas da versão 2 do preprint de Safari e Kari no bioRxiv (doi:10.64898/2026.06.16.732181, postada em 10 de dezembro de 2026, com Figuras 1 a 3 e Tabelas 1 e 2), contra o post do Astrobiology.com de 12 de dezembro de 2026, contra a ficha de apuração da edição e contra resumos do PubMed e buscas para o contexto externo; "p. N" é a página N desse PDF (igual à página impressa do artigo), e "§N" é o N-ésimo parágrafo de texto da matéria já corrigida, sem contar os marcadores de figura.

## 1. Quanto foi conferido

- materia.md: cerca de 350 afirmações conferidas (números, porcentagens, unidades, datas, nomes de pessoas, espécies, filos e revistas, afiliação, métodos, atribuições, relações de causa e efeito e os 23 trechos entre aspas tirados do artigo ou de títulos citados por ele).
- figuras.json: 3 legendas e 3 textos alternativos comparados com a legenda original e com a imagem (cerca de 55 afirmações, incluindo crédito, página e rótulo original) e 3 marcadores de posição conferidos.
- editorial.json e fonte.json: cerca de 45 afirmações (título, linha fina, chamada, tags, fontes, autoria, afiliação, identificadores, licença, número de páginas e de figuras).
- Total aproximado: 450 afirmações.
- Saldo: 12 erros ou imprecisões corrigidos no texto (nenhum número do artigo estava trocado; os problemas estavam no contexto externo, em condições suprimidas e em formulações mais amplas que a fonte), 3 suavizações, 6 acréscimos de completude (5 no texto, 1 em legenda), 1 contexto externo novo e 1 correção de metadado.
- Todas as contagens do texto foram refeitas a partir das listas da Tabela 2 (p. 7 e 8): ausência de TpA nos 56 hexâmeros termófilos bacterianos, 17 de 30 com GG, 14 de 16 com CTAG, 7 de 16 ricos em G+C. Conferem com o artigo.
- Todas as 20 citações diretas do artigo conferem com frases existentes (p. 1, 2, 3, 7, 8, 9, 10, 11, 12), sem condição suprimida; as três aspas restantes de títulos ("além da filogenia", "A vida nos extremos", "num contexto planetário") traduzem títulos reais.
- Validadores, depois das correções: `validar.py materia` APROVADO (5.818 palavras, 45 parágrafos, 3 figuras no texto, nenhum parágrafo acima de 160 palavras; o maior tem 154); `validar.py editorial` APROVADO; `validar.py figuras` APROVADO; `validar.py fonte` APROVADO. A estimativa de palavras de editorial.json foi regravada com o número do validador (5.818).

## 2. Correções (como estava → como ficou)

Erros e imprecisões

1. §2. Estava: "no bioRxiv, repositório de biologia mantido pelo Cold Spring Harbor Laboratory, dos Estados Unidos." Ficou: "no bioRxiv, repositório de biologia criado em 2013 no Cold Spring Harbor Laboratory, dos Estados Unidos, e administrado desde 2025 pela organização sem fins lucrativos openRxiv." Motivo: contexto externo desatualizado; em março de 2025 o bioRxiv e o medRxiv passaram a ser administrados pela openRxiv, entidade independente sem fins lucrativos (confirmado por busca; ver pendência 6). Não está no PDF.
2. §1. Estava: "vive uma arqueia de células esféricas que medem até meio milésimo de milímetro". Ficou: "vive uma arqueia de células arredondadas e irregulares, de no máximo meio milésimo de milímetro". Motivo: a descrição original de *Geoglobus acetivorans* (Slobodkina et al., 2009, resumo no PubMed) diz "irregular cocci, 0.3-0.5 µm in diameter"; "esféricas" era mais regular do que a fonte. Não está no PDF.
3. §1. Estava: "Do outro lado do planeta, no fluido quente que sobe dos poços do reservatório de petróleo de Kubiki [...] uma bactéria em forma de bastonete se multiplica mais depressa a 80 °C." Ficou: "Do outro lado do planeta, do fluido quente que sobe dos poços do reservatório de petróleo de Kubiki [...] saiu uma bactéria em forma de bastonete que se multiplica mais depressa a 80 °C." Motivo: a linhagem de *Thermotoga petrophila* foi isolada do fluido de produção (Takahata et al., 2001), e os 80 °C são o ótimo em laboratório; o reservatório fica entre 50 °C e 58 °C (Takahata et al., 2000), e a frase antiga sugeria que a bactéria se multiplica ali a 80 °C.
4. §4. Estava: "cresceu a 122 °C em laboratório num trabalho de 2008". Ficou: "cresceu a 122 °C em laboratório, sob pressão elevada, num trabalho de 2008". Motivo: condição suprimida; segundo o resumo de Takai et al. (2008, PNAS), a pressão estende o máximo de proliferação de 116 °C a 0,4 MPa para 122 °C a 20 MPa. Não está no PDF.
5. §4. Estava: "a bactéria *Planococcus halocryophilus*, do permafrost, o solo congelado do Ártico, se multiplica a −15 °C". Ficou: "a bactéria *Planococcus halocryophilus*, isolada do *permafrost* do Ártico canadense, o solo que passa anos seguidos congelado, se multiplica a −15 °C num meio de cultura muito salgado". Motivo: permafrost não é sinônimo de solo do Ártico; e o crescimento a −15 °C foi medido com 18% de NaCl no meio (resumo de Mykytczuk et al., 2013, ISME Journal). Termo em inglês posto em itálico. Não está no PDF.
6. §11. Estava: "tarefa do preprint de dezembro". Ficou: "tarefa do novo preprint". Motivo: o preprint foi depositado em junho de 2026; dezembro é só a data da versão 2 (cabeçalho, p. 1; ficha de apuração).
7. §31. Estava: "Todos os 26 hexâmeros da família do frio são sequências corridas de A, de T ou de AT." Ficou: "O artigo classifica todos os 26 hexâmeros da família do frio como sequências corridas de A, de T ou de AT, e 19 deles, pela conferência da reportagem, não têm nenhum G nem C." Motivo: a classificação é do artigo (p. 10), mas 7 dos 26 da Tabela 2 têm um G ou um C (AAAAGA, AAAGAA, AAGAAA, AATTGT, AATTTC, AGAAAT, TTAGAA; p. 7); dita sem atribuição, a frase era literalmente falsa.
8. §14. Estava: "o estudo usa essa dispersão, somada a um controle estatístico do parentesco, como argumento de que o sinal acompanha a temperatura." Ficou: "o estudo usa a recorrência dos mesmos motivos em linhagens diversas, somada a um controle estatístico do parentesco no nível de gênero, como argumento de que o sinal vai além da filogenia." Motivo: o argumento do artigo é a recorrência das famílias de motivos em muitos filos ("recur across diverse lineages", p. 1; "recovered across 15 phyla", p. 5) e o controle "genus-level" (p. 5), não a dispersão do conjunto de dados mostrada na Figura 1.
9. §39. Estava: "ficou bem abaixo da média dentro de cada domínio." Ficou: "ficou bem abaixo da distância média entre termófilos do mesmo domínio." Motivo: em cada painel a referência é uma só, a média entre termófilos de um domínio (bactérias nos painéis a e b, arqueias no c), definida como "mean pairwise distance between thermophilic genomes within the same domain" (legenda da Figura 3, p. 9).
10. §17. Estava: "foi apresentada em 2014 por Margaret Roberts e colegas, no *American Journal of Political Science*, para analisar respostas abertas de questionários." Ficou: "é a descrita num artigo de 2014 de Margaret Roberts e colegas, no *American Journal of Political Science*, que a aplicou a respostas abertas de questionários." Motivo: o artigo de 2014 é a referência citada (ref. [19], p. 14), mas a STM já circulava em trabalhos anteriores do mesmo grupo; "apresentada em 2014" afirmava uma primazia que a fonte não sustenta.
11. §2. Estava: "O cabeçalho de cada página avisa". Ficou: "O cabeçalho das páginas do artigo avisa". Motivo: as páginas 1 a 17 trazem o aviso "not certified by peer review"; as páginas 18 e 19 (figuras repetidas) não.
12. §37. Estava: "O preprint não informa de qual linhagem veio o genoma analisado." Ficou: "O texto principal do preprint não informa de qual linhagem veio o genoma analisado." Motivo: o material suplementar e os metadados do Zenodo, onde a informação pode estar, não foram consultados.

Suavização

13. §33. Estava: "Bactérias e arqueias teriam chegado, ao que parece, a grafias diferentes para conviver com o mesmo calor". Ficou: "Bactérias e arqueias termófilas parecem usar grafias diferentes sob o mesmo calor". Motivo: "para conviver" atribuía função adaptativa, e o estudo é estatístico, sem demonstração de causa; o artigo diz só que a organização associada a altas temperaturas "may differ between domains" (p. 10).
14. §41. Estava: "Os dois pares entre domínios foram escolhidos por já terem assinaturas parecidas no trabalho anterior, o que limita qualquer generalização." Ficou: "Os dois pares entre domínios, que o próprio artigo trata como estudos de caso, foram escolhidos por já terem assinaturas parecidas no trabalho anterior, o que, na avaliação da reportagem, limita qualquer generalização." Motivo: o parágrafo abre dizendo que os limites "estão expostos no próprio texto"; o artigo chama os pares de "case studies" (p. 11), mas a conclusão sobre viés de seleção é da reportagem e passou a vir marcada.
15. §45. Estava: "Geração após geração, cada uma copia o próprio DNA em temperaturas que cozinhariam a maior parte da vida conhecida." Ficou: "Cada uma copia o próprio DNA em temperaturas que a maior parte da vida conhecida não suportaria." Motivo: no reservatório de Kubiki, a 50 °C a 58 °C, as *Thermotoga* aparecem em populações de menos de 10 células por mililitro e em estado de fome (Takahata et al., 2000); "geração após geração" e "cozinhariam" iam além do que se sabe do ambiente da bactéria.

Completude

16. §3. Acrescentado: "Marcas de adaptação ao calor já foram achadas nas proteínas, nas estruturas de RNA e na composição de nucleotídeos, lembra o texto, mas faltava identificar as famílias específicas de motivos ligadas à temperatura ótima." Fonte: introdução, p. 2.
17. §12. Acrescentado: "Contados sem repetição, os genomas de bactérias cobrem 15 filos e 81 gêneros, e os de arqueias, 6 filos e 101 gêneros." Fonte: linhas de total da Tabela 1, p. 3 e 4.
18. §20. Acrescentado: "A comparação direta entre termófilos e psicrófilos, segundo o texto, deu resultados coerentes com esses." Fonte: p. 6 ("Results for the comparison between thermophiles and psychrophiles are consistent"); antes, só o lado do frio registrava essa comparação (§22).
19. §42. Acrescentado: "Como as famílias diferem muito em composição e estrutura, o artigo considera que seus efeitos sobre a física do DNA também podem diferir e merecem investigação separada." Fonte: p. 12. Para não passar de 160 palavras, o antigo parágrafo dos próximos passos foi dividido em dois (§42 e §43).
20. §43. Acrescentado: a bolsa Discovery do NSERC concedida a Kari, a declaração de contribuições (Safari: investigação, metodologia e primeira redação; Kari, a quem cabe a correspondência: investigação e supervisão; as duas pessoas: validação e revisão) e a ausência de conflitos de interesse declarada. Fonte: p. 13. Redação neutra quanto a gênero, como pede a ficha.
21. figuras.json, fig03. Acrescentado à legenda: "Em a, a conta usa a família de C ou G empilhados; em b, a periódica em CG; em c, a centrada em CTAG. [...] a distância média entre pares de genomas termófilos do mesmo domínio: bactérias em a e b, arqueias em c." Motivo: a legenda não dizia qual família cada painel usa nem que a referência muda de domínio no painel c (legenda original e rótulos dos eixos, p. 9).

Contexto externo acrescentado

22. §37. Acrescentado: "Segundo trabalho do mesmo grupo japonês publicado em 2000, a temperatura no reservatório de Kubiki fica entre 50 °C e 58 °C, abaixo do ótimo medido em laboratório." Fonte: resumo de Takahata, Nishijima, Hoaki e Maruyama (2000, Applied and Environmental Microbiology), os mesmos autores da descrição de 2001. Reforça a ressalva da reportagem sobre a legenda da Figura 3, que chama o ambiente da bactéria do par 2 de hidrotermal.

Metadados

23. editorial.json. "estimativa_palavras" passou de 5563 para 5818 (número do validador), e a lista de fontes ganhou o resumo de Takahata et al. (2000) no PubMed, usado no item 22. fonte.json conferido sem mudança.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta, confirmada nesta checagem por resumos no PubMed:
- *Geoglobus acetivorans*: arqueia anaeróbia que usa ferro(III) como aceptor de elétrons, isolada de amostra do campo hidrotermal de Ashadze, na Dorsal Mesoatlântica, a 4.100 m, descrito como "the deepest of the known World Ocean hydrothermal fields"; cocos irregulares de 0,3 a 0,5 µm; cresce de 50 °C a 85 °C, ótimo de 81 °C (Slobodkina et al., 2009) (§1, §37).
- *Thermotoga petrophila*: bastonetes isolados do fluido de produção do reservatório de Kubiki, em Niigata, no Japão; ótimo de 80 °C; cresce de 47 °C a 88 °C (Takahata et al., 2001) (§1, §37). Temperatura do reservatório, de 50 °C a 58 °C (Takahata et al., 2000) (§37).
- *Caldisphaera lagunensis*: fonte termal ácida no monte Maquiling, nas Filipinas; ótimo de 70 °C a 75 °C e pH ótimo de 3,5 a 4,0 (Itoh et al., 2003) (§36).
- Estudo de 2025 do grupo (Safari et al., NAR Genomics and Bioinformatics): aprendizado de máquina supervisionado com 693 genomas, 6-mers e amostras de 100 kbp como melhor equilíbrio entre acurácia e custo, 15 pares bactéria–arqueia (§11).
- *Methanopyrus kandleri* 116 a 122 °C sob 20 MPa (Takai et al., 2008, PNAS) (§4).
- *Planococcus halocryophilus* Or1, do permafrost do alto Ártico, cresce e se divide a −15 °C com 18% de NaCl (Mykytczuk et al., 2013, ISME Journal) (§4).
- Genoma de *Thermotoga maritima* publicado em 1999, com 24% dos genes mais parecidos com genes de arqueias (Nelson et al., 1999, Nature) (§40).

Confiança alta, fatos consolidados de livro-texto:
- Pareamento A–T e G–C, três e duas ligações de hidrogênio, complemento reverso, ligação de fosfato do "p" (§5, §6, §16, §21); faixa do G+C bacteriano, de menos de 20% a mais de 70% (§6); modelo de vizinhos mais próximos (§7); temperatura do corpo humano, 37 °C (§4).
- Woese e Fox (1977) e Woese, Kandler e Wheelis (1990) (§9); alocação latente de Dirichlet, de Blei, Ng e Jordan (2003) (§17); covariáveis da STM (§18); definições de similaridade de cosseno, divergência de Kullback–Leibler, distâncias de Manhattan e de Jensen–Shannon e coeficiente de variação (§19, §34, §38).
- Logotipos de sequência de Schneider e Stephens (1990, também ref. [22] do artigo) e o máximo de 2 bits por posição no DNA (§24); estrutura do G-quádruplex estabilizada por potássio (§29); estresse torcional na replicação e na transcrição (§30); definição de CDS e DNA intergênico (§35); BLAST e transferência horizontal (§40).
- Genoma de *Escherichia coli* K-12 com cerca de 4,6 milhões de pares de bases (§15).
- Encélado com oceano subterrâneo e indícios de atividade hidrotermal (Cassini, NASA com ESA e ASI) e Europa com oceano sob o gelo indicado pelo magnetômetro da Galileo (§44); a reportagem deixa claro que a ponte com a astrobiologia é dela.

Confiança alta, confirmada por busca (resumos de resultados):
- bioRxiv criado em 2013 no Cold Spring Harbor Laboratory e administrado desde março de 2025 pela openRxiv (§2).
- Origem de *P. halocryophilus* perto de Eureka, na ilha de Ellesmere, no Ártico canadense (§4).

Confiança média:
- "Nesse texto de milhões de letras" (§45): o tamanho dos genomas do par 2 não foi conferido; o genoma do parente *T. maritima* tem 1.860.725 pares de bases (Nelson et al., 1999), compatível com a expressão.
- A caracterização do trabalho de 2018 sobre G-quádruplex como "centrado nas ordens bacterianas Deinococcales e Thermales" (§29) vem do título da ref. [25]; o resumo não foi lido.

## 4. Pendências para o editor humano

1. Estágio de publicação: preprint sem revisão por pares, versão 2 de 10 de dezembro de 2026. A versão 1 (junho de 2026) não foi lida, e não se sabe o que mudou; números e conclusões podem mudar na revisão por pares ou numa versão 3.
2. Material suplementar (Figshare, seções A a M) não consultado: o coeficiente de variação, a análise de CDS e DNA intergênico, a projeção das 8 arqueias psicrófilas e os 9-mers só foram conferidos pelo resumo que o texto principal faz deles; a linhagem do genoma de *T. petrophila* usado (§37) também não foi verificada.
3. Valores lidos em gráficos pela reportagem, apresentados no texto como leitura: filos dos arcos de psicrófilos e termófilos na Figura 1 (§14); cores dominantes e pilha de cerca de 1,3 bit na Figura 2 (§24); distâncias de Manhattan de cerca de 0,21 contra 0,53 e de 0,40 contra 0,48 na Figura 3 (§39). Os percentuais calculados dessas leituras batem com as faixas do texto (seção 5).
4. Inconsistência da fonte: a legenda da Figura 3 (p. 9) diz que os dois micróbios do par 2 vieram de ambientes hidrotermais de alta temperatura, mas *T. petrophila* foi isolada de reservatório de petróleo a 50 °C a 58 °C. A matéria atribui a frase à legenda e registra a diferença (§37).
5. Tensão interna da fonte: a Discussão diz que as quatro famílias se estendem "coherently to the 9-mer scale" (p. 8), mas só quatro 9-mers de arqueias termófilas passaram nos filtros, "a weak motif signal" (p. 8). A matéria aponta a tensão (§26). Também: a família dos psicrófilos é chamada de "A-, T-, or AT-runs" (p. 7 e 10), embora 7 dos 26 hexâmeros tenham um G ou um C (§31).
6. Contexto confirmado só por resumo de busca: a transferência do bioRxiv para a openRxiv em 2025 (§2) e o local exato de coleta de *P. halocryophilus* (§4). Vale um clique de conferência numa fonte primária (página da openRxiv ou comunicado do Cold Spring Harbor Laboratory).
7. Licença e direitos: o cabeçalho do PDF declara CC BY 4.0 (p. 1 a 17); as três figuras são gráficos produzidos pela dupla, sem material de terceiros aparente, e levam o crédito da ficha. Nada a acertar, salvo se a licença mudar numa nova versão.
8. Inferências da redação, marcadas no texto: o raciocínio de que motivos em muitos filos são difíceis de atribuir a herança (§14); a ideia de que o sinal concentrado em poucos genes daria amostras discrepantes (§34); o contraste do CTAG com a "rigidez máxima" (§33, que segue o artigo); a avaliação de que a escolha dos pares limita a generalização (§41); a ponte com a astrobiologia (§44).
9. Endereços que não abriram ou não foram tentados: a página HTML do bioRxiv devolveu verificação antirrobô e, por orientação da ficha, não foi tentada de novo; o Figshare e o Zenodo não foram baixados.
10. Versão conferida: PDF oficial da versão 2, 19 páginas (artigo nas p. 1 a 16; figuras repetidas sem legenda nas p. 17 a 19), cabeçalho "this version posted December 10, 2026".
11. Temperatura do reservatório de Kubiki (§37): medida nos anos 1990 (trabalho publicado em 2000); o texto a dá no presente, como característica do reservatório.
12. Atribuição das citações da postagem curta (acrescentada na auditoria final): a ficha de apuração pede atribuição neutra quanto a gênero ("escreveram Safari e Kari no artigo") e veta "os autores" e "as autoras"; o prompt 03 e o validador pedem a fórmula "escreveram os autores no artigo" e aceitam o sobrenome só em artigo de um único autor. A postagem segue a ficha nas duas citações, e por isso `validar.py post` acusa 1 erro (nenhuma citação na fórmula reconhecida). O editor escolhe: manter assim (o mais exato, já que a forma no masculino supõe o gênero das duas pessoas) ou trocar uma ou as duas atribuições por "escreveram os autores no artigo", o que zera o erro e tira uma palavra da postagem a cada troca (seo.contagem_palavras, em kit.json, teria de ser regravada).

## 5. Contas refeitas

- Totais por temperatura (Tabela 1, p. 3 e 4): termófilos 123 + 137 = 260; mesófilos 106 + 84 = 190; psicrófilos 140 + 8 = 148; 260 + 190 + 148 = 598. Confere.
- Bactérias no conjunto: 369 ÷ 598 = 0,6171, ou 61,7%. Confere.
- Psicrófilos bacterianos: 140 ÷ 148 = 0,9459, ou 94,6%. Confere.
- Hexâmeros: 4⁶ = 4.096; palíndromos de seis letras, 4³ = 64; canônicos, (4.096 + 64) ÷ 2 = 2.080. Confere.
- 9-mers: 4⁹ = 262.144; sem palíndromos (k ímpar), canônicos = 262.144 ÷ 2 = 131.072. Confere. Metade rica em G+C (≥ 5 G/C) e metade rica em A+T: 131.072 ÷ 2 = 65.536, o número do artigo (p. 8).
- Vocabulários menores: k = 3, 64 ÷ 2 = 32; k = 4, (256 + 16) ÷ 2 = 136; k = 5, 1.024 ÷ 2 = 512. Conferem com a p. 5.
- Hexâmeros canônicos ricos em G+C (≥ 4 G/C): hexâmeros com 4, 5 ou 6 G/C = 64 × (15 + 6 + 1) = 1.408; palíndromos nessa condição = 32; (1.408 + 32) ÷ 2 = 720. Confere com o artigo (p. 12); por simetria, 720 ricos em A+T.
- 56 ÷ 720 = 0,0778, ou 7,8% (30 + 26 = 56). Confere com a p. 5.
- 26 ÷ 720 = 0,0361, ou 3,6%. Confere com a p. 7.
- 7 ÷ 16 = 0,4375, ou 43,8%. Confere com a p. 6.
- 30 ÷ 65.536 = 0,000458, ou 0,046%; 21 ÷ 65.536 = 0,000320, ou 0,032%. Conferem com a p. 8.
- 90% de 30 = 0,9 × 30 = 27 9-mers. Conta da reportagem, coerente.
- 460 ÷ 598 = 0,7692, ou 76,9%; 598 − 460 = 138 genomas fora da análise. Conferem.
- Escala da amostra: 100.000 ÷ 4.641.652 (genoma de *E. coli* K-12 MG1655) = 0,0215, ou "pouco mais de 2%". Confere.
- Meio milésimo de milímetro: 0,5 µm = 0,0005 mm. Confere com o máximo de 0,5 µm de *G. acetivorans*.
- Complemento reverso de ACCTAG: inverter dá GATCCA; complementar dá CTAGGT. ACCTAG vem antes em ordem alfabética e é a forma canônica, como na Tabela 2.
- Contagens nas listas da Tabela 2 (refeitas por programa): TpA em 0 dos 30 + 26 hexâmeros termófilos bacterianos; GG em 17 dos 30 do primeiro conjunto; CTAG em 14 dos 16 das arqueias (sem CTAG: AGCCTA e AGGCTA); 7 dos 16 com quatro ou mais G/C; 19 dos 26 psicrófilos sem G nem C. Conferem com o artigo e com a matéria.
- Máximo do logotipo de sequência: log₂ 4 = 2 bits por posição.
- Leituras da Figura 3 (aproximadas) e quedas relativas: Manhattan, painel a, par 1 0,26 e par 2 0,21 contra 0,43 (40% e 51% menores); painel b, 0,325 e 0,403 contra 0,483 (33% e 17%); painel c, 0,208 e 0,407 contra 0,535 (61% e 24%). Faixa de 17% a 61%, como no texto (p. 8). Jensen–Shannon, painel a, 0,14 e 0,12 contra 0,22 (36% e 45%); painel b, 0,18 e 0,22 contra 0,25 (28% e 12%); painel c, 0,11 e 0,22 contra 0,27 (59% e 19%). Faixa de cerca de 12% a 58%, como no texto. O caso mais extremo (par 1, painel c) e o mais modesto (par 2, painel b) citados no §39 conferem.
- *Methanopyrus kandleri*: 116 °C a 0,4 MPa e 122 °C a 20 MPa; 20 MPa equivalem a cerca de 200 vezes a pressão atmosférica ao nível do mar (20 ÷ 0,101). Não usado no texto, só para dimensionar "pressão elevada".

## 6. Figuras

- fig01 (Figura 1, p. 4). Recorte completo, com os três anéis e a legenda de cores. A legenda em português confere com a original (domínio no centro, filo no anel do meio, temperatura no anel externo, largura proporcional ao número de genomas; laranja, verde e azul) e com a imagem (centro amarelo e filos em roxo); os números 369 e 229 vêm da Tabela 1, e as faixas de temperatura, da p. 3. "Quase todos os psicrófilos do conjunto são bactérias" confere (140 de 148). Crédito no formato da ficha. Sem correção. Marcador depois do §13, que apresenta o gráfico de anéis, e antes do §14, que o lê: posição correta.
- fig02 (Figura 2, p. 6). Recorte com os quatro painéis, a a d. A legenda confere com a original (painéis a e b, famílias termófilas bacterianas; c, família CTAG das arqueias; d, família psicrófila bacteriana) e com a imagem (C azul, G amarelo, A verde, T vermelho; eixo em bits até 0,8 nos painéis a a c e até cerca de 1,3 no d). Sem correção. Marcador depois do §23, que fecha a descrição das quatro famílias, e antes do §24, que explica os logotipos: posição correta.
- fig03 (Figura 3, p. 9). Recorte com os três painéis e os rótulos dos pares. A legenda conferia na descrição das barras (azul-escuro, Manhattan normalizada; verde-azulado, Jensen–Shannon) e dos pares, mas não dizia qual família de motivos cada painel usa nem que a referência é a média das bactérias termófilas em a e b e a das arqueias termófilas em c (rótulos "Thermophilic bacteria (mean over pairs)" e "Thermophilic archaea (mean over pairs)"); acrescentado (item 21). A legenda não repete a frase da legenda original sobre ambientes hidrotermais do par 2 (ver pendência 4). Texto alternativo confere (eixo até cerca de 0,5). Marcador depois do §38, que explica as duas distâncias e a linha de base, e antes do §39, que dá os resultados: posição correta.
- Nenhuma legenda cita outra figura pelo número do artigo; os três créditos seguem "Crédito: Safari e Kari (2026), bioRxiv (preprint), doi:10.64898/2026.06.16.732181 · CC BY 4.0"; as páginas e os rótulos originais em figuras.json conferem com o PDF.
