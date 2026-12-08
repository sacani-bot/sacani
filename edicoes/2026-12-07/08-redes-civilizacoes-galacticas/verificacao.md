# VERIFICAÇÃO — matéria 08 (tempo de vida das civilizações e conectividade da Galáxia) · edição de 7 de dezembro de 2026

Checagem adversarial feita em 8 de dezembro de 2026, por quem não escreveu a matéria, contra o PDF da versão 1 do preprint arXiv:2612.00593 (Kohji Tsumura, 25 páginas, com tabelas, equações e as cinco imagens abertas no próprio PDF), a página do arXiv (data de envio, campo Comments, classificação e licença) e o post do Astrobiology.com de 7 de dezembro de 2026; "p. N" é a página do PDF de 25 páginas (p. 1 = resumo gráfico, p. 2 = Highlights, p. 3 = início do artigo; o número impresso no rodapé é N − 2).

## 1. Quanto foi conferido

- Afirmações conferidas: cerca de 430 no total. `materia.md`: cerca de 330 (222 números, 25 trechos entre aspas, cerca de 45 nomes, datas, instituições e referências bibliográficas, cerca de 40 relações de causa e efeito ou interpretações). `figuras.json`: cerca de 60 (cinco legendas, cinco textos alternativos, créditos, rótulos e páginas). `editorial.json`: cerca de 20 (título, linha fina, chamada, fontes, nível técnico). `fonte.json`: cerca de 18 (autor, afiliações, identificadores, estágio, licença, contagem de páginas e figuras).
- Saldo: 1 erro factual e 6 imprecisões corrigidos; 6 suavizações (5 no texto, 1 na chamada para redes); 11 acréscimos de completude com dados da fonte; nenhum contexto externo novo; 1 metadado atualizado (estimativa de palavras). Legendas: 4 de 5 ajustadas (terminologia e condições), nenhuma com erro numérico.
- As 25 citações diretas foram localizadas no PDF e conferem como tradução fiel; uma delas tinha a condição suprimida e foi corrigida (item 8).
- Nenhum marcador de figura precisou ser movido.
- Validadores ao final: `validar.py materia` APROVADO (5.825 palavras, 45 parágrafos, 5 figuras, nenhum parágrafo acima de 160 palavras); `validar.py editorial` APROVADO (estimativa_palavras regravada para 5.825); `validar.py figuras` APROVADO (5 figuras). Zero erros e zero avisos nos três.

## 2. Correções (como estava → como ficou)

Parágrafos contados só entre os de texto (os marcadores de figura não contam), na numeração do validador.

### Erros e imprecisões

1. Parágrafo 23. Estava: "C = 0 e as contagens repetem as homogêneas." Ficou: "C = 0 e as contagens de escuta e de detecções num instante repetem as homogêneas." Motivo: no exemplo exponencial com alcance comum, o artigo diz que só a contagem de escuta e a de detecções num instante mantêm os valores homogêneos; como a distribuição chega a zero, a condição χmin ≤ 1 falha, e as contagens individuais de audibilidade e de escuta mútua mudam (a própria reciprocidade sobe para 0,459, o que só ocorre se a escuta mútua mudar). p. 9.
2. Parágrafo 21. Estava: "Com o mesmo CV = 1, a exponencial dá C = 2 e a log-normal, C = 3, com quatro vezes mais detectáveis num instante." Ficou: "Com o mesmo CV = 1, a exponencial dá C = 2 e a log-normal contínua, C = 3, o que leva os detectáveis num instante a quatro vezes o caso homogêneo, contra três na exponencial. Nas simulações, a log-normal discretizada em 24 valores tem a cauda encurtada e fica em C = 2,10, daí o fator 3,1 citado no início." Motivo: "quatro vezes mais" era ambíguo (podia ser lido como quatro vezes o da exponencial, ou cinco vezes o homogêneo) e a matéria dava, sem explicar, 3,1 vezes no parágrafo 4 e 4 vezes aqui para a mesma log-normal com CV = 1; a Tabela 1 é a distribuição contínua (⟨k⟩obs = 4η), e o 3,1 vem da discretizada (C = 2,10). p. 10 (Tabela 1), p. 18 (Tabela 5), p. 20 (Apêndice A.1).
3. Parágrafo 31. Estava: "Com alcance variável, a variação chega a 34%; na correlacionada, a 61%, quase toda carregada por C." Ficou: "Quando só o alcance varia, a variação chega a 34%; na correlacionada, a 61%, em boa parte carregada por C." Motivo: o 34% é da família em que só o alcance varia; a correlacionada também tem alcance variável. A parte de "quase toda" está no item 12. p. 14.
4. Parágrafo 15. Estava: "A escuta mútua corresponde à sobreposição das duas janelas, pintada de verde; a audibilidade, à união delas." Ficou: "No painel da direita, a escuta mútua corresponde à sobreposição das duas janelas, pintada de verde; a audibilidade, à união delas." Motivo: o parágrafo começa por "No centro do desenho", mas o retângulo verde e as janelas estão no painel (c), à direita. p. 6.
5. Parágrafo 29. Estava: "Pelas contas da reportagem, com CV = 1, o tempo de vida médio necessário…" Ficou: "Pelas contas da reportagem, na população correlacionada com CV = 1, o tempo de vida médio necessário…" Motivo: os 71% e 58% saem das razões 0,364 e 0,197, que são da população correlacionada; a conversão pela raiz cúbica vale para populações em que o alcance acompanha o tempo de vida. p. 12 (Tabela 2), p. 14 (Eq. 26).
6. Parágrafo 31. Estava: "…de 9% a 11% com CV = 1; o de escuta mútua cai 26%…" Ficou: "…de 9% a 11% com CV = 1; nesse caso, o de escuta mútua cai 26%…" Motivo: os 26% (razão 0,742) valem para CV = 1; com CV = 0,5 a queda é de cerca de 10% (0,904). p. 12, p. 13.
7. Legendas de fig01, fig03 e fig04 (`figuras.json`). Estava: "população uniforme" e "o caso uniforme dos trabalhos anteriores"; em fig03, "na distribuição exponencial, com C = 2". Ficou: "população homogênea" (em fig01, com a explicação "em que todas têm o mesmo tempo de vida e o mesmo alcance") e "na distribuição exponencial com alcance proporcional ao tempo de vida, em que C = 2". Motivo: a matéria chama essa população de homogênea, e "uniforme" se confunde com o "disco uniforme" do modelo; C = 2 na exponencial só vale com alcance proporcional ao tempo de vida (com alcance independente, C = 0). p. 8, p. 11.

### Suavização

8. Parágrafo 19. Estava: "A heterogeneidade "redistribui contatos entre audibilidade e escuta mútua sem mudar o total", resume o artigo." Ficou: "Com η e C fixos, a heterogeneidade "redistribui…"". Motivo: a frase original começa por "At fixed η and C"; a citação suprimia a condição. p. 8.
9. Parágrafo 22. Estava: "No primeiro degrau, a média sozinha fixa a abundância…" Ficou: "No primeiro degrau, dada a taxa de surgimento, a média sozinha fixa a abundância…" Motivo: condição do artigo ("at a given appearance rate"). p. 11.
10. Parágrafo 12. Estava: "podem ser detectados muito depois de a emissora ter silenciado." Ficou: "podem continuar detectáveis depois de a emissora ter silenciado." Motivo: o artigo diz só que os sinais "can still be detected after the civilization has ceased to be active"; "muito depois" depende da distância e não está na fonte. p. 4.
11. Parágrafo 42. Estava: "Ele avisa que isso não prova que tempos de vida de civilizações sejam exponenciais ou log-normais, distribuições usadas só como referência." Ficou: "Ele avisa que isso não deve ser lido como indício de que os tempos de vida de civilizações sejam exponenciais e que as distribuições exponencial e log-normal servem só como referência." Motivo: o artigo diz "should not be interpreted as evidence" (mais forte que "não prova") e fala de exponencial; a log-normal entra na outra metade da frase, como referência. p. 18.
12. Parágrafo 31. Estava: "quase toda carregada por C". Ficou: "em boa parte carregada por C". Motivo: o artigo diz "most of the variation is carried by C". p. 14.
13. `editorial.json`, chamada_redes. Estava: "a densidade mínima para a rede se conectar cai de 63% a 80%." Ficou: "…cai de 63% a 80% no caso de maior dispersão." Motivo: a faixa de 63% a 80% é a da população correlacionada com CV = 1; com CV = 0,5 as quedas são de 9% a 51%. p. 12, p. 13.

### Completude

14. Parágrafo 21. Acréscimo: a explicação da diferença entre C = 3 (contínua) e C = 2,10 (discretizada), ligada ao fator 3,1 do início (ver item 2). p. 20.
15. Parágrafo 23. Acréscimo: "Com alcance comum e média fixa, mostra o autor, espalhar os tempos de vida nunca reduz essa probabilidade." Motivo: resultado geral do artigo (convexidade de (L − d/c)+), que dá alcance ao exemplo numérico. p. 9.
16. Parágrafo 30. Acréscimo: "com CV = 0,5, os dois já ficam em 0,682 e 1,581." Motivo: valores da família em que só o alcance varia, Tabela 2, que faltavam. p. 12.
17. Parágrafo 31. Acréscimo: "Nesta última, os limiares de escuta e retransmissão variam de 18% a 19% entre as famílias, mas a contagem de escuta no ponto de transição, que já leva C em conta, varia só 3%." Motivo: é a evidência que o artigo dá para dizer que C carrega a variação. p. 14.
18. Parágrafo 34. Acréscimo: "Exigindo de novo ao menos 5% de chance para o silêncio, os limites no disco ficam em 2,87, 1,74 e 0,70, valores ilustrativos e distintos do 2,75 do segundo artigo". Motivo: dados da fonte que explicam de onde sai o fator 4,1. p. 15.
19. Parágrafo 35. Acréscimo: "no disco inteiro, de 0,839 para 0,890 e 0,951." Motivo: fração do disco inteiro alcançada por retransmissão (gtot), Tabela 4. p. 16.
20. Parágrafo 36. Estava: "…de cerca de 1,4 comprimento de escala na população homogênea para 1,8 e 2,4. Pelas contas da reportagem, isso equivale a ir de cerca de 3,6 para cerca de 6,3 kpc." Ficou: "…na população homogênea, ou 3,64 kpc, para 1,8 e 2,4 nas correlacionadas; pelas contas da reportagem, a maior equivale a cerca de 6,3 kpc. Mesmo com alcance comum, a dispersão de tempos de vida alarga a fronteira de 1,40 para 1,56 comprimento de escala." Motivo: o 3,64 kpc está escrito na fonte (deixa de ser conta da reportagem); o alargamento na população de alcance comum (Tabela 5) faltava. p. 18, p. 19.
21. Parágrafo 39. Acréscimo: "Com dispersão moderada, a faixa de variação da chance de primeiro contato no raio do Sol nem se estreita." Motivo: ressalva da fonte ao resultado da redução à metade. p. 17.
22. Parágrafo 40. Acréscimo: "Como o limiar de audibilidade cai por um fator 0,20, a razão entre o limite e esse limiar sobe de 2,8 para 4,6, embora a janela se estreite." p. 18.
23. Parágrafo 44. Estava: "Faltam também o efeito de receptores com sensibilidades diferentes, o de civilizações…, a realimentação do contato sobre a longevidade e a classe…" Ficou: "Faltam também os limiares para receptores com sensibilidades diferentes, caso em que o artigo já mostra que a contagem de escuta e a regra da soma continuam valendo, com C somando uma parte de quem transmite e outra de quem recebe. Faltam ainda o efeito de civilizações…, a realimentação do contato sobre a longevidade e o alcance, e a classe…" Motivo: a extensão para receptores diferentes (seção 3.3) não aparecia; a fonte fala em realimentação sobre "lifetimes and ranges". p. 10, p. 19, p. 20.
24. Legendas (`figuras.json`). fig01 ganhou "do centro, 4,1 quiloparsecs mais longe na laranja" (rótulo "+4.1 kpc" do resumo gráfico); fig04 ganhou "para populações log-normais com razão de alcance média de 0,5" (legenda original); fig05 ganhou "da população homogênea (curva preta), com a qual a de alcance comum (azul tracejada) quase coincide" (visível nos painéis a e b e coerente com P1 e r50 da Tabela 5). p. 1, p. 12, p. 15, p. 18.

### Contexto externo acrescentado

Nenhum. A checagem não acrescentou contexto de fora da fonte.

### Metadados

25. `editorial.json`, estimativa_palavras. Estava: 5544. Ficou: 5825 (número do validador depois das correções).

`fonte.json` foi conferido e não precisou de mudança: autor único, afiliações (p. 3), arXiv:2612.00593v1 [astro-ph.IM] com astro-ph.GA e physics.pop-ph, envio em 1 de dezembro de 2026 (00:12:03 UTC), Comments "26 pages, 4 figures, 5 tables, submitted to Acta Astronautica", DOI 10.48550/arXiv.2612.00593, licença não exclusiva do arXiv 1.0, PDF de 25 páginas e 5 imagens.

## 3. Contexto externo mantido (não está na fonte)

Confiança alta (fato consolidado; os marcados com * foram também conferidos por busca na web em 8 de dezembro de 2026):

- Frank Drake escreveu a equação num quadro-negro como roteiro de uma reunião em Green Bank (Virgínia Ocidental), no Observatório Nacional de Radioastronomia, em 1961, com cerca de uma dúzia de participantes*. A data exata está na seção 4.
- Projeto Ozma, 1960: antena de 85 pés (cerca de 26 m), estrelas Tau Ceti e Epsilon Eridani, 1.420 MHz, a linha de 21 cm do hidrogênio*.
- Significado dos sete fatores da equação de Drake; fatores astronômicos melhor medidos com os censos de exoplanetas; fatores biológicos e sociais desconhecidos.
- Lei de Little, demonstrada por John D. C. Little em 1961 (Operations Research, vol. 9)*; exemplo da loja (conta na seção 5).
- Paradoxo de Fermi e a pergunta "onde está todo mundo?" (o título do artigo de Prantzos citado na p. 23 confirma o tema).
- Percolação introduzida por Broadbent e Hammersley em 1957; percolação contínua com discos aleatórios a partir de Edgar Gilbert, 1961*.
- Acta Astronautica é a revista da Academia Internacional de Astronáutica (publicada pela Elsevier)*.
- SKA1-Mid é a parte do SKA em construção na África do Sul (primeiras franjas anunciadas em janeiro de 2026)*.
- Distribuição exponencial como lei do decaimento radioativo; definições de log-normal, gama, covariância, coeficiente de variação; paradoxo da inspeção (ponto de ônibus); componente gigante.
- Radares planetários são usados para estudar asteroides e planetas.
- A medição GRAVITY de 2019 (referência [46], p. 25) usou a órbita de uma estrela (S2) em torno do buraco negro central; a fonte cita só o artigo.
- Zona Habitável Galáctica: formulada por Gonzalez, Brownlee e Ward em 2001 (referência [27], p. 24); a explicação sobre metais e supernovas é contexto, coerente com o fator de habitabilidade descrito na p. 21 (gradiente de metalicidade e esterilização por supernovas).
- Nacionalidades e áreas: Alexander Panov, pesquisador russo; Claudio Maccone, italiano; Nikos Prantzos, astrofísico; Sofia Sheikh, primeira autora do estudo de 2025 (a fonte dá "S. Z. Sheikh"); Kohji Tsumura, pesquisador japonês (a fonte dá só as afiliações no Japão).
- Na tragédia Agamêmnon, de Ésquilo, uma corrente de fogueiras leva de Troia a Argos a notícia da queda da cidade.
- 1 quiloparsec ≈ 3.260 anos-luz.

Confiança média:

- "Em novembro de 1961" e "Frank Drake reuniu": a equação foi escrita em 1º de novembro de 1961, mas as fontes divergem sobre a duração da reunião (de 1º a 3 de novembro, ou de 30 de outubro a 3 de novembro, segundo uma placa no local); a reunião foi convocada pela Academia Nacional de Ciências dos EUA e organizada por Drake em Green Bank. A redação é defensável.
- "A humanidade tem cerca de um século de tecnologia de rádio": aproximação que depende do marco escolhido (transmissões de Marconi no fim do século 19 ou rádio comercial a partir de 1920).
- "Os seis primeiros fatores se juntam numa taxa de surgimento D" (parágrafo 7): o artigo define D como taxa de surgimento e N = D⟨L⟩; a correspondência com os seis fatores é leitura padrão da redação, não frase da fonte.

## 4. Pendências para o editor humano

1. Contexto confirmado só por resumo de busca: data da reunião de Green Bank, dimensões e frequência do Projeto Ozma, vínculo da Acta Astronautica com a Academia Internacional de Astronáutica, situação do SKA1-Mid, lei de Little e as datas de Broadbent e Hammersley e de Gilbert. Nenhuma página primária desses fatos foi aberta.
2. Valores lidos em gráficos: nenhum número da matéria vem só de gráfico. São descrições visuais, coerentes com as tabelas: "as curvas da população correlacionada mais dispersa só caem bem à direita da linha que marca a órbita do Sol" (parágrafo 36; Tabela 4 dá P1 = 0,986 e g = 0,991 no raio do Sol), "triângulos… mais baixos ainda no painel da dispersão forte" (parágrafo 29) e, na legenda de fig05, "muito acima de 1/12" e a quase coincidência das curvas preta e azul tracejada.
3. Inconsistências da fonte, sem efeito no texto: o arXiv fala em 26 páginas e 4 figuras; o PDF tem 25 páginas e 5 imagens (o resumo gráfico mais as Figuras 1 a 4). O "+4.1 kpc" do resumo gráfico é medido a partir da população de alcance comum (8,62 kpc); no texto e na Figura 4(b), a partir da homogênea (8,68 kpc); os dois arredondam para 4,1. A queda de "cerca de 80%" do limiar de audibilidade é relativa à população homogênea; relativa à população de alcance comum com a qual o exemplo central é comparado, seria de 78% (0,197/0,911). O limite 2,87 do disco não bate na terceira casa com ln 20/1,04 = 2,88 (arredondamento do 1,04).
4. Estágio de publicação: preprint versão 1, sem revisão por pares, submetido à Acta Astronautica segundo o campo Comments do arXiv (o PDF não menciona a revista). Números, figuras e conclusões podem mudar na revisão; o terceiro artigo da série (arXiv:2611.12923) também é preprint, e o primeiro está no Zenodo.
5. Licença e direitos das figuras: a versão do arXiv está sob a licença não exclusiva de distribuição do arXiv 1.0, que não é licença aberta. As cinco imagens entram com o crédito "reprodução para fins jornalísticos"; a decisão de uso é do editor. Segundo a declaração de IA do artigo (p. 22), o código do resumo gráfico teve ajuda do ChatGPT, e as figuras, do Claude.
6. Inferências e contas da redação, sinalizadas no texto como "pelas contas da reportagem": tempo de vida médio das ativas igual ao dobro da média (parágrafo 16), tempos de vida críticos de 71% e 58% (parágrafo 29), largura de cerca de 6,3 kpc (parágrafo 36, a partir de 2,41 da Tabela 5; com o 2,4 arredondado daria 6,2) e 6.070 anos (parágrafo 32). A explicação de e⁻ᵏ e ln 20 no parágrafo 25 tem respaldo na p. 15.
7. Declaração de uso de IA: a matéria informa que o autor usou o Claude, o Microsoft 365 Copilot e o ChatGPT (p. 22). Está fiel à fonte; mencionar ou não é decisão editorial.
8. Endereços que não abriram: nenhum. Esta etapa não fez nova consulta ao arXiv; trabalhou com as cópias do PDF e da página do resumo baixadas em 8 de dezembro de 2026.
9. Versão conferida: arXiv:2612.00593v1 (enviada em 1 de dezembro de 2026, 741 KB segundo o arXiv); se surgir uma v2 antes da publicação, os números das Tabelas 2, 4 e 5 devem ser conferidos de novo.
10. Numeração (acrescentada na auditoria final): os parágrafos citados nas seções 1 a 6 são os da versão checada, de 45 parágrafos. A revisão de texto dividiu três parágrafos e a reportagem publicada tem 48; a correspondência está na seção 7.1. Os marcadores de figura continuam junto dos mesmos trechos.
11. Mudanças posteriores à checagem: a revisão de texto mexeu em todos os 45 parágrafos e acrescentou definições e uma inferência (§36 atual, "quase toda civilização na órbita do Sol detectaria ao menos uma outra", leitura de P1 = 0,986 da p. 14, marcada como resultado "do modelo"). O auditor conferiu contra o PDF cada trecho alterado com número, nome, data, citação, causa ou grau de certeza (seção 7.2). As 13 alterações da auditoria (seção 7) foram conferidas pelo próprio auditor, mas não passaram por outra conferência independente.

## 5. Contas refeitas

- Quiloparsec em anos-luz: 1 pc = 3,26156 anos-luz, logo 1 kpc = 3.261,56 anos-luz ≈ 3.260.
- 4 kpc × 3.261,56 = 13.046 anos-luz ≈ 13 mil (parágrafo 4).
- 2,6 kpc × 3.261,56 = 8.480 ≈ 8.500 anos-luz; queda por um fator e = 2,718 ≈ 2,7 a cada comprimento de escala (parágrafo 32).
- 8,178 kpc × 3.261,56 = 26.673 ≈ 26.700 anos-luz (parágrafo 32).
- 20 kpc × 3.261,56 = 65.231 ≈ 65 mil anos-luz (parágrafo 32).
- 1,86 kpc × 3.261,56 = 6.066,5 anos-luz, que a luz percorre em cerca de 6.066 anos ≈ 6.070 (parágrafo 32); coerente com o "L ≃ 6,1 × 10³ anos" da p. 9.
- 9,25 kpc × 3.261,56 = 30.169 ≈ 30.200 anos-luz (parágrafo 33).
- 8,68 kpc × 3.261,56 = 28.310 ≈ 28.300 anos-luz; 12,76 kpc × 3.261,56 = 41.618 ≈ 41.600 anos-luz (parágrafo 35).
- Deslocamentos: 12,76 − 8,68 = 4,08 ≈ 4,1 kpc; 10,04 − 8,68 = 1,36 ≈ 1,4 kpc; 13,11 − 9,25 = 3,86 ≈ 3,9 kpc; 12,76 − 8,62 = 4,14 ≈ 4,1 kpc (resumo gráfico).
- Distância entre as fronteiras de primeiro contato e de retransmissão: 9,25 − 8,68 = 0,57; 10,58 − 10,04 = 0,54; 13,11 − 12,76 = 0,35; 9,25 − 8,62 = 0,63 kpc, dentro de "0,3 a 0,7 kpc".
- Largura da fronteira: 1,40 × 2,6 = 3,64 kpc (igual ao valor escrito na p. 19); 2,41 × 2,6 = 6,27 ≈ 6,3 kpc.
- Tempo de vida médio das ativas: ⟨L⟩(1 + CV²) = ⟨L⟩(1 + 1) = 2⟨L⟩ com CV = 1.
- Coeficiente C pela Eq. 22, C = (2CV² + γ₁CV³)/(1 + CV²): exponencial (CV = 1, γ₁ = 2): (2 + 2)/2 = 2; log-normal CV = 1 (γ₁ = 4): (2 + 4)/2 = 3; gama k = 4 (CV = 0,5, γ₁ = 1): (0,5 + 0,125)/1,25 = 0,500; log-normal CV = 0,5 (γ₁ = 1,625): (0,5 + 0,203)/1,25 = 0,5625 ≈ 0,563.
- Contagens com C = 2: escuta η(2 + 2) = 4η; soma audibilidade + escuta mútua 2η(2 + 2) = 8η; num instante η(1 + 2) = 3η. Log-normal contínua (C = 3): η(1 + 3) = 4η. Discretizada (C = 2,10): 1 + 2,10 = 3,10.
- Limite de não detecção 2,75/(1 + C): C = 2 → 0,917 ≈ 0,92; C = 2,10 → 0,887 ≈ 0,89; C = 3 → 0,6875 ≈ 0,69. Fator 0,89/2,75 = 0,324 ≈ 0,32.
- Teto da contagem de escuta 2,75(2 + C)/(1 + C): C = 0 → 5,5; C = 2 → 2,75 × 4/3 = 3,67 ≈ 3,7.
- Silêncio de Poisson: e⁻ᵏ ≥ 0,05 → k ≤ ln 20 = 2,996 ≈ 3. No disco: 2,996/1,04 = 2,88 (a fonte dá 2,87); 2,996/1,72 = 1,742 ≈ 1,74; 2,996/4,26 = 0,703 ≈ 0,70; 2,87/0,70 = 4,1.
- Probabilidade de a detectada estar ativa: 2(1 − 2/e) = 2(1 − 0,7358) = 0,528; reciprocidade 1 − 4/e² = 1 − 0,5413 = 0,459.
- Radar planetário: 12.000 anos-luz ÷ 6.100 anos-luz ≈ 1,97 ≈ 2.
- Quedas dos limiares (Tabela 2): correlacionada CV = 1: 1 − 0,197 = 80,3%; 1 − 0,363 = 63,7%; 1 − 0,364 = 63,6%; 1 − 0,369 = 63,1% → "entre 63% e 80%". Correlacionada CV = 0,5: 1 − 0,494 = 50,6%; 1 − 0,699 = 30,1%; 1 − 0,703 = 29,7% → "entre 30% e 51%". Só o alcance, CV = 1: 1 − 0,454 = 54,6% ≈ 55%; 2,407 > 2 ("mais que dobra"); escuta 8,6% e retransmissão 7,8% (< 10%). Só o tempo de vida: CV = 0,5, 3,3% e 2,7% ≈ 3%; CV = 1, 11,0% e 8,9% → "9% a 11%"; escuta mútua 1 − 0,742 = 25,8% ≈ 26%.
- Tempo de vida crítico (Eq. 26, razão elevada a 1/3): 0,364^(1/3) = 0,714 ≈ 71%; 0,197^(1/3) = 0,582 ≈ 58%.
- Janela de retransmissão: 1,303 × 0,364 = 0,474 ≈ 0,47; limite 0,89. Audibilidade: 2,75/0,9718 = 2,83 ≈ 2,8; 0,89/(0,9718 × 0,197) = 0,89/0,1914 = 4,65 ≈ 4,6.
- Zona habitável (Tabela 4): faixa de P1(R⊙) entre os modelos, homogênea 0,814 − 0,615 = 0,199, correlacionada CV = 1 1,000 − 0,893 = 0,107 (54%); faixa de gtot 0,982 − 0,762 = 0,220 contra 1,000 − 0,882 = 0,118 (54%), "aproximadamente à metade"; CV = 0,5: 0,976 − 0,738 = 0,238, que não estreita.
- Loja da lei de Little: (1 + 19)/2 = 10 minutos, igual à loja em que todos ficam 10 minutos.
- "Mais de seis décadas": 2026 − 1961 = 65 anos. Ozma "um ano antes": 1960. Balbi e Ćirković "um ano depois" de 2020: 2021.
- Projeto Ozma: 85 pés × 0,3048 = 25,9 m ≈ 26 m.

## 6. Figuras

Todas as imagens foram abertas e comparadas com a legenda original (PDF) e com o que mostram. Todas as cinco são do próprio artigo, recortadas do PDF, com crédito "Crédito: Tsumura (2026), preprint (submetido à Acta Astronautica), arXiv:2612.00593 · reprodução para fins jornalísticos", e nenhuma legenda cita outra figura pelo número do artigo.

- fig01, resumo gráfico (p. 1). A imagem confere com a legenda: azul = alcance comum, laranja = alcance ∝ tempo de vida; 1,00 e 3,10; 0,911 e 0,197; 8,62 e 12,76 kpc, "+4.1 kpc". Ajustes: "uniforme" → "homogênea" e acréscimo dos 4,1 kpc. Marcador depois do parágrafo 4, que apresenta a mesma comparação, e antes do parágrafo 5, que trata do resumo gráfico: posição correta.
- fig02, Figura 1 do artigo (p. 6). Confere: painel (a) com as três situações de distância, i azul de alcance maior e j laranja tracejado; (b) espaço-tempo com cunhas; (c) janelas S deslocadas por 2d/c, sobreposição verde = escuta mútua. Sem mudança. Marcador depois do parágrafo 14 (geometria m e M) e antes do parágrafo 15 (que descreve o desenho, agora com "No painel da direita"): posição correta.
- fig03, Figura 2 do artigo (p. 8). Confere: retas 4→8, 2→4 e 1→3 entre C = 0 e C = 2 (×2, ×2, ×3), linhas até C = 3; à direita, as cinco linhas da Tabela 1, com a homogênea como linha vertical pontilhada em L/⟨L⟩ = 1 e a exponencial reta. Ajustes: "uniforme" → "homogêneo" e a condição do alcance proporcional ao tempo de vida para C = 2. Marcador depois do parágrafo 20 (exponencial) e antes do 21 (que descreve os dois gráficos): posição correta.
- fig04, Figura 3 do artigo (p. 12). Confere com a Tabela 2: triângulos da correlacionada em 0,494, 0,699, 0,703, 0,911 (CV = 0,5) e 0,197, 0,363, 0,364, 0,369 (CV = 1); quadrados em 0,454 e 2,407 com CV = 1. Ajustes: "uniforme" → "homogênea" e o acréscimo de "populações log-normais com razão de alcance média de 0,5". Marcador depois do parágrafo 28 (limiares) e antes do 29 (que descreve o gráfico): posição correta.
- fig05, Figura 4 do artigo (p. 15). Confere: setas "+3.9 kpc" (a) e "+4.1 kpc" (b), linha "Sun", curva marrom da correlacionada CV = 1, linha "1/12" no painel (c), com as curvas em cerca de 0,97, 0,64 e 0,38 no raio do Sol, coerentes com os 97%, 64% e 38% do texto. Ajuste: a referência à curva preta (homogênea) e a quase coincidência com a azul tracejada (alcance comum). Marcador depois do parágrafo 35 (fronteira de retransmissão) e antes do 36 (que descreve os painéis): posição correta.
- Textos alternativos (alt) dos cinco itens conferidos com as imagens: corretos, sem mudança.
- Imagens do post do Astrobiology.com: a ilustração da equação de Drake (sem crédito) não foi usada; a imagem de destaque é cópia reduzida da Figura 1 e foi substituída, corretamente, pela versão extraída do PDF (fig02).

## 7. Rodadas finais

Auditoria de fechamento feita em 8 de dezembro de 2026, depois da revisão de texto e da produção da postagem curta e do kit, por quem não escreveu nenhum dos textos, contra o mesmo PDF da versão 1 do preprint e com a mesma convenção de páginas ("p. N" é a página do PDF de 25 páginas).

### 7.1 Numeração e contagens

Os números de parágrafo e as contagens das seções 1 a 6 são os da versão conferida na checagem (5.825 palavras em 45 parágrafos). A revisão de texto dividiu três parágrafos, e a reportagem tem agora 48. Correspondência (checagem → versão atual): §1–§20 → §1–§20; §21 → §21 e §22 (a descrição dos gráficos, que recebeu do antigo §22 as definições da gama e da log-normal, e a discussão de C); §22–§30 → §23–§31; §31 → §32 e §33; §32–§33 → §34–§35; §34 → §36 e §37 (a frase sobre a normalização 0,1 passou para o fim do §36); §35–§45 → §38–§48. Os marcadores de figura acompanharam os mesmos trechos (fig01 depois do §4, fig02 do §14, fig03 do §20, fig04 do §29 e fig05 do §38). Nesta seção, "§" segue a numeração atual, com a antiga entre parênteses quando ajuda. As contagens atuais estão no "Estado final", no fim.

### 7.2 O que a revisão de texto mudou e o resultado da conferência

A comparação parágrafo a parágrafo da cópia da versão checada com a revisada mostra mudanças em todos os 45 parágrafos. A maior parte é de estilo: troca de arredondamentos por sinônimos ("cerca de" por "uns", "por volta de", "perto de", "aproximadamente"), "só" por "apenas", alternância entre "o autor" e "Tsumura", verbos de atribuição ("avalia", "sintetiza", "alerta"), frases divididas ou reordenadas e três parágrafos divididos. A revisão também acrescentou explicações para o leitor leigo, todas de conhecimento consolidado e conferidas: momentos (§3), estado estacionário (§7), distribuição exponencial (§9), desvio-padrão e variância (§16), assimetria (§20), a base e dos logaritmos naturais, 2,718 (§26), SKA como sigla em inglês de Arranjo de um Quilômetro Quadrado e o SKA1-Mid como sua parte sul-africana (§25), metais no jargão astronômico (§42). Trechos com número, unidade, nome, data, citação, causa ou grau de certeza, todos conferidos contra o PDF:

- Números e unidades: nenhum valor mudou. Mudaram só formulações: "mais de seis décadas" → "mais de sessenta anos" (§1; 2026 − 1961 = 65); "uns 65 mil" → "pouco mais de 65 mil anos-luz" (§34; 20 kpc = 65.231 anos-luz); "de cerca de 1,5%" → "da ordem de 1,5%" (§29; "about 1.5 per cent", p. 12); os quatro limiares homogêneos 0,9718, 1,193, 1,303 e 2,0278 reescritos como lista (§28; Tabela 2, p. 12); 0,821 e 0,986 e 10,58 e 13,11 kpc agora pareados explicitamente com CV = 0,5 e 1 (§36; p. 14); 1,04, 1,72 e 4,26 contra 1, 1,52 e 3,10 rearrumados (§37; p. 15). Tudo confere.
- Datas e nomes: a data de envio, 1º de dezembro de 2026, passou do §3 para o §1; Prantzos 2020 (§8, agora "examinou o papel de L no paradoxo de Fermi", que é o título da referência [5]), Ćirković 2004, Kipping, Frank e Scharf 2020, Balbi e Ćirković (2021), Balbi e Grimaldi 2024, Maccone 2010 e Gonzalez, Brownlee e Ward 2001 conferem com o texto e as referências (p. 3, p. 23 a 25).
- Citações: o texto de nenhuma das 25 citações mudou; mudaram verbos de atribuição e, no §27, a fórmula "como se lê no artigo". Seguem como tradução fiel.
- Grau de certeza: §25, "Há uma condição em que as quatro contagens ficam idênticas" → "só ficam idênticas [...] sob uma condição": confere, a fonte diz "if and only if" (p. 9, Eq. 19). §24, "mostra o autor" → "Tsumura demonstra": é demonstração por convexidade (p. 9). §36, "O deslocamento resiste a uma mudança forte da convenção": confere ("remains nearly unchanged", p. 15). §35, "servem para comparar" → "servem só para comparar": mais forte que a fonte, corrigido (item 1). §27, "Não há fórmula fechada" → "Não há expressão exata": corrigido para o "não se conhece" da fonte (item 6).
- Relações de causa e inferências novas: §17, "Como as cascas das civilizações longevas são mais espessas, a chance de um observador qualquer estar dentro de uma delas é maior": confere (a passagem da casca dura L, p. 8). §30, a desigualdade no número de conexões que favorece o componente gigante: confere ("larger second moment of the degree at fixed mean degree", p. 13). §44, "O efeito seleciona pelo tempo de vida comunicativo total" → "favorece quem tem o maior tempo de vida comunicativo total": confere (p. 19). §36, frase nova "quase toda civilização na órbita do Sol detectaria ao menos uma outra num instante qualquer": leitura correta de P1(R⊙) = 0,986 (p. 14), que recebeu a marca "do modelo" (item 2). §39, "também alarga a fronteira" → "também estende a fronteira" e "medem coisas distintas, a chance de ouvir alguém num instante [...]": corrigidos (itens 3 e 4). §43, "embora a janela se estreite" → "em contraste com o estreitamento da janela de retransmissão": mudou o sentido, corrigido (item 5).

Corrigido na reportagem por esta auditoria:

1. §35 (antigo §33). Estava: "sinal de que os números servem só para comparar populações". Ficou: "servem sobretudo para comparar populações". Motivo: a fonte diz "should therefore be read primarily as comparisons between populations at a common normalization" (p. 15); o "só" entrou na revisão.
2. §36 (antigo §34). Estava: "Na população mais dispersa, portanto, quase toda civilização na órbita do Sol detectaria ao menos uma outra num instante qualquer." Ficou: "Na população mais dispersa do modelo, portanto, [...]". Motivo: frase acrescentada pela revisão; a conta está certa (P1 = 0,986, p. 14), mas sem a marca podia soar como previsão para a Galáxia real, que o autor descarta (p. 14).
3. §39 (antigo §36). Estava: "a dispersão de tempos de vida também estende a fronteira, de 1,40 para 1,56 comprimento de escala". Ficou: "também alarga a fronteira". Motivo: a fonte diz "widens from 1.40 to 1.56 scale lengths" (p. 17; Tabela 5, p. 18); "estende" sugeria que a fronteira avança, quando ela fica em 8,62 kpc.
4. §39. Estava: "a chance de ouvir alguém num instante". Ficou: "a chance de detectar alguém num instante". Motivo: "detection at one epoch" (p. 16); na reportagem, "ouvir" é o vocabulário da rede de escuta, que é outra coisa.
5. §43 (antigo §40). Estava: "a razão entre o limite e o limiar sobe de 2,8 para 4,6, em contraste com o estreitamento da janela de retransmissão". Ficou: "[...] sobe de 2,8 para 4,6, embora a própria janela se estreite". Motivo: a fonte diz "although the window itself narrows" (p. 18), sobre a janela da audibilidade, que vai de 0,97 a 2,75 para 0,19 a 0,89 (0,197 × 0,9718 = 0,19, pelas contas da auditoria); a revisão dava a entender que essa janela não se estreitava. É a redação que a checagem tinha aprovado (item 22 da seção 2).
6. §27 (antigo §26). Estava: "Não há expressão exata para esses limiares". Ficou: "Não se conhece expressão exata para esses limiares". Motivo: "no closed form is known for these thresholds" (p. 11).

A contagem de palavras da reportagem não mudou com esses itens (6.244).

### 7.3 Auditoria da postagem curta e do kit

Postagem (post-blog.md): conferidos contra a reportagem e o PDF todos os números, nomes e datas: 3,1 vezes (Tabela 5, p. 18); 1961 e Frank Drake; uns cem anos de rádio; autor único, Universidade Tohoku (Sendai) e Tokyo City University (Tóquio); envio ao arXiv em 1º de dezembro de 2026 e submissão à Acta Astronautica (campo Comments); a loja de dez minutos, um e dezenove; dispersão típica igual à média (CV = 1); 63% a 80% e "a um quinto" (0,197, Tabela 2, p. 12); 55% e "mais que dobra" (0,454 e 2,407); 8,178 kpc e 3.260 anos-luz; 8,68 kpc; 4,1 kpc, uns 13 mil anos-luz (4,1 × 3.261,56 = 13.372) e metade da distância do Sol ao centro (4,1 ÷ 8,178 = 0,50); fronteira quase parada com alcance comum (8,62 kpc); um doze avos, 99% e 62% (p. 16); alcances das tecnoassinaturas da Terra em muitas potências de dez (p. 18); aviso de que os números não são previsões (p. 14). As duas citações, "não é meramente imprecisa sobre a conectividade, mas silenciosa sobre ela" (p. 20) e "uma população pode ter muitos contatos e continuar fragmentada" (p. 11), são curtas, fiéis e levam "escreveu Tsumura no artigo", com aspas curvas. Termos explicados na primeira menção (SETI, equação de Drake, tempo de vida comunicativo, arXiv, alcance, covariância, limiar de percolação, audibilidade, escuta mútua, fronteira de retransmissão, kpc, tecnoassinaturas); palavra-chave "equação de Drake" e as quatro secundárias presentes; atribuição a um único autor; linha da revista de preprint e "Saiba mais" com o DOI de fonte.json (https://doi.org/10.48550/arXiv.2612.00593), como pede a ficha. Corrigido:

7. §3 da postagem. Estava: "e também o mais incerto". Ficou: "e tido como o mais incerto". Motivo: a fonte diz "generally regarded as the dominant source of uncertainty" (p. 3); a postagem afirmava como fato uma avaliação corrente.
8. §5 da postagem. Estava: "Na versão estável da equação, o número de civilizações é a taxa de surgimento vezes o tempo de vida médio." Ficou: "Numa população estável, a equação dá o número de civilizações como a taxa de surgimento vezes o tempo de vida médio." Motivo: estável é a população (forma de estado estacionário, N = D⟨L⟩, p. 3), não uma "versão" da equação.
9. §15 da postagem. Estava: "O tempo de vida decide quem passa os recados adiante." Ficou: "O tempo de vida decide, sobretudo, quem passa os recados adiante." Motivo: "lifetime mainly determines which civilizations do the connecting" (p. 19).
10. §17 da postagem. Estava: "a escala do disco foi ajustada para pôr o Sol perto de uma fronteira". Ficou: "o número de vizinhas ao alcance foi ajustado para pôr o Sol perto de uma fronteira". Motivo: o que foi fixado é a contatabilidade η(R⊙) = 1, o número médio de civilizações coexistentes dentro do alcance (p. 3 e p. 14); "escala do disco" podia ser lida como o tamanho do disco ou o comprimento de escala de 2,6 kpc.

Kit (kit.json). Corrigido:

11. meta_texto.paragrafos, 1º. Estava: "para testar o que a média da equação de Drake consegue prever". Ficou: "para testar o que o tempo de vida médio da equação de Drake consegue prever". Motivo: a média em questão é a do tempo de vida, ⟨L⟩.
12. meta_texto.paragrafos, 2º. Estava: "Se as longevas alcançam mais longe, as detectáveis num instante ficam 3,1 vezes mais numerosas, a densidade mínima para formar rede cai de 63% a 80% [...]". Ficou: "Com dispersão forte e alcance maior nas longevas, [...]". Motivo: os três números (3,1 vezes, 63% a 80%, uns 13 mil anos-luz) valem para a dispersão forte, CV = 1; com CV = 0,5 seriam 1,52 vez, 30% a 51% e 1,4 kpc (p. 12 e p. 15). A chamada_redes de editorial.json já trazia a ressalva (item 13 da seção 2).
13. seo.contagem_palavras: 819 → 824, contagem do validador depois dos itens 7 a 10; contagem_paragrafos continua 18.

Conferidos sem alteração: manchete, chamada, título SEO (71 caracteres, palavra-chave no começo, 'silenciosa' em aspas simples retas, aceitas pelo blog nesse campo), alternativos, linha fina (com a ressalva "no caso de maior dispersão"), meta-descrição (148 caracteres), hashtags e briefing (cenas plausíveis, sem pessoas, posições iguais às de [IMAGEM 1], [IMAGEM 2] e [IMAGEM 3], antes dos parágrafos 1, 7 e 13). Em editorial.json, título, linha fina e chamada_redes conferem com a fonte; a linha fina reescrita na revisão ("se as longevas alcançam mais longe, a rede se forma com mais facilidade") traduz "Correlated heterogeneity therefore makes large-scale connectivity substantially easier" (p. 13). As legendas de figuras.json mexidas na revisão (fig01, fig02, fig04 e fig05) foram reconferidas: fig05 diz agora que as fronteiras "ficam 3,9 e 4,1 quiloparsecs mais longe do centro que as da população homogênea" (13,11 − 9,25 = 3,86; 12,76 − 8,68 = 4,08), o que confere.

Coerência dos metadados: tags_blog (editorial.json) e tags_maiusculas (kit.json) idênticas, 30 itens em maiúsculas, sem repetição; estimativa_palavras (6.244) e seo.contagem_palavras e contagem_paragrafos (824 e 18) iguais aos números do validador; fonte.json traz veiculo_curto ("arXiv (preprint, submetido à Acta Astronautica)") e licenca_curta ("licença não exclusiva do arXiv; direitos reservados ao autor") publicáveis; as cinco figuras têm crédito com autor, ano, estágio e veículo e a condição de uso ("reprodução para fins jornalísticos"), como manda a ficha; nenhuma legenda cita figura pelo número do artigo. Nenhum arquivo da pasta da matéria traz caminho de máquina; dossie.md, de uso interno, mantém seus alertas à redação, como prevê o formato.

### 7.4 Alterado por último sem nova conferência independente

As treze alterações desta rodada (itens 1 a 13) foram feitas pelo próprio auditor, conferidas contra as páginas citadas em cada item e seguidas da validação abaixo; não passaram por outra conferência independente (pendência 11). Na seção 4, entraram as pendências 10 (numeração) e 11 (mudanças posteriores à checagem).

- Estado final: reportagem com 6.244 palavras em 48 parágrafos e 5 figuras; postagem curta com 824 palavras em 18 parágrafos no corpo (845 contando o intertítulo, a linha da revista e o "Saiba mais"). Os seis validadores (`fonte`, `figuras`, `materia`, `editorial`, `kit` e `post`) terminam em APROVADO, sem erros nem avisos.
